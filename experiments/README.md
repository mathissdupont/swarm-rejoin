# Experiment specifications

## Paired development simulation

Use the [root setup](../README.md#start-here) to install the simulation extra. Run from the repository root. On Linux substitute `.venv/bin/python` for `.venv/Scripts/python.exe`.

```powershell
.venv/Scripts/python.exe -m experiments.mission --case joint --seed 0 --demand 6
.venv/Scripts/python.exe -m experiments.mission --case reset --seed 0 --demand 5
.venv/Scripts/python.exe -m experiments.mission --case prohibited --seed 0 --demand 7
.venv/Scripts/python.exe -m unittest discover -s tests -p "test_mission.py"
```

Each invocation writes a unique directory in `experiments/results/`. Pass `--output` for a specific new directory. The runner refuses to overwrite an existing run. Use the same seed to pair sensor noise across cases. The metrics are development checks, with no claim of calibrated safety or policy superiority.

| Case | Returning vehicle U1 |
| --- | --- |
| `clean` | Complete transfer and healthy activation if chosen |
| `fallback` | Reject a truncated transfer, verify the retry and inject candidate health failure only if activated |
| `joint` | Fallback case plus the D01 position ramp during the first eight seconds |
| `outage` | Fallback case plus missing GNSS observations for eight seconds |
| `stale` | Fallback case with the tick-zero navigation report held from mission seconds 1 through 5 |
| `prohibited` | Revoke U1's old release at maintenance second 5 under both policies, including deferral |
| `reset` | Fallback case plus an independent producer reboot at the known origin, with fresh filter state, covariance and monitor history |

### What the runner does

1. Verify initial images for six modeled vehicles using actual Python-TUF signatures and artifact checks. U1 reconnects on the ground. Stage the candidate before the decision at maintenance second 3. If chosen, activate at second 4, check health at second 5 and complete any authorized fallback health check at second 6. Revocation precedes the health check. The other five vehicles remain airborne. The application interlock is modeled.
2. Compare two simplified B3 variants at this single opportunity. Both can defer or activate. B3-nominal projects six units on success. B3-contingency also considers losing U1 to isolation and ranks by worst projected deficit. Both assume six available units if they defer and prefer update progress on ties. Both use planned capacity, without access to the realized faults, future navigation or true eligibility. At demand five they choose the same action. This exercises integration and equality controls. A full branch planner, navigation forecasts, repeated opportunities, fixed-order context and P remain open.
3. Generate [D01](d01_traces.py) trajectories with six seconds of history. The vehicle index and seed determine each noise stream. Motion is expressed in individual local frames. U1 stays stationary through maintenance and a one-second launch interval, or throughout isolation. The other vehicles share the reference motion law with independent noise. The model counts search capacity without simulating spatial coverage or separation.
4. Mission tick zero is maintenance second 6. The 240 intervals each span 0.1 s. Demand applies on mission seconds [1,24). Coordinate GNSS observations every two seconds for U1 and every second for the others. Calculate the D01 monitor at 10 Hz and send the latest report once per second. The role requires a current session and producer, readiness, a fix strictly younger than two seconds, a directional standard deviation of at most two metres and an airborne healthy authorized vehicle. Standard deviation is a provisional input to the fixture's error gate. It cannot bound actual position error. Grants last at most one second. There is no demand before launch or at `--demand 0`.
5. Assign all granted vehicles to search, cap delivered service at demand and evaluate eligibility on every tick. The evaluator checks known image bytes and expected release against injected health and revocation outcomes, airborne state and independent horizontal error at most two metres. Excess demand remains unmet. The runner assumes trusted observations, a modeled software state and a common clock. It does not measure hardware execution or real-world timing.

### Reading the output

- `timeline.svg` shows both policies at 100 ms resolution. An invalid interval may begin after a valid issuance.
- `manifest.json` records command, configuration, source hashes, revision, environment, run status, trace hashes and paired summaries. A role-tick is 0.1 vehicle-seconds. Divide unmet by required role-ticks for shortfall. Zero demand and zero grants produce null rates. Counts of recovery outcomes follow the [D03 definitions](../docs/06-evaluation-plan.md#executable-accounting-checks).
- Each policy writes `events.jsonl`, `decisions.jsonl` and `truth.jsonl` with the policy name prefixed. Maintenance events, fix times and grant timestamps use seconds since reconnect. Decision and truth ticks use mission time. Grant IDs join each assignment to its vehicle and issuance time in deciseconds since reconnect. Hidden trajectory errors stay out of the decision records.

The [original D01 script](d01_traces.py) still runs independently with `python experiments/d01_traces.py`. Its lost-history case clears the monitor streak only. The mission's reset control reinitializes the estimator as well. Neither implies that a companion application restart must reset navigation.

## Scenario catalog

[scenarios.json](scenarios.json) remains a design catalog. The seven development cases exercise selected mechanisms without completing the full catalog. The separate [executable integration fixture](../docs/16-prototype-quickstart.md) uses authored evidence and can save ignored run outputs under `results/`.

Begin with the [evaluation plan](../docs/06-evaluation-plan.md). Every implemented scenario needs a ground-truth generator, observations visible to policies, precise fault timing/severity, role requirements, and an independently evaluated outcome.

## Scenario conventions

- The default six-agent mission is provisional. Evaluate five and eight agents after the model works.
- Baselines B0/B1 deliberately lack security checks; use them for context only. B3 is the main fair comparator for P.
- `required_invariants` applies to the intended secure implementation (B2/B3/P as relevant), not to intentionally insecure context baselines.
- `questions` lists outcomes to measure. It does not preassign a winning policy or guaranteed result.
- Do not infer spoofing from every GNSS outage or infer compromise from every update failure.
- Navigation fault magnitudes, thresholds, update sizes, and clock bounds remain unspecified until a justified model and pilots exist.

## Future run contract

Each run must record: run ID; source revision and dirty state; policy/configuration version; exact command; environment; seed set; scenario parameters; independent truth trace; observed evidence; decision/transition trace; metrics; failure/censoring status; and artifact hashes.

Raw run output belongs under `results/<unique-run-id>/` and is ignored by default. Retain large runs in agreed external storage with content hashes and a manifest committed separately. Publish only aggregate results that can be traced to retained runs. Do not commit downloaded papers or signing keys alongside results.
