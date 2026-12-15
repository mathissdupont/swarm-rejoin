# Experiment specifications

## Fleet scheduling and pilot runs

From the repository root with the [simulation extra](../README.md#start-here) installed, try the following commands.

```powershell
.venv/Scripts/python.exe -m experiments.mission --fleet --case joint --seed 0 --demand 6
.venv/Scripts/python.exe -m experiments.mission --fleet --case joint --seed 0 --demand 5 --activation-s 2 --recovery-s 4 --fault-scale 2
.venv/Scripts/python.exe -m experiments.pilot --seeds 0 1 2 3 4 5 6 7 --demands 5 6 --scales 1 2
```

Each command creates a fresh ignored output directory. Pass `--output` to specify a new path. A single fleet mission produces three traces per policy, a manifest and a shared timeline. A pilot also produces `report.html`, `missions.csv` and `summary.csv`. Open the report locally. All durations and error limits are synthetic development parameters.

### One slot, three returning vehicles

The [fleet scheduler](fleet.py) uses the same signed repository, role checks and D01 sensor streams as the original runner. U1, U2 and U3 start on the ground with verified staged candidates. U4–U6 start airborne. U1 is the subject of configured faults. Only U1's transfer is interrupted in the relevant cases. A health failure occurs only if that vehicle actually activates. Under the prohibited case, U1's old release is revoked at mission time `activation_s` even under deferral.

The three returning members are scheduled to start departure at seconds 3, 5 and 7. Until its departure deadline each may begin at most one activation. Each successful dispatch costs a further second before airborne service. Activation occupies the slot for two seconds by default. A failed candidate with a permitted fallback holds the slot for four additional seconds. Other vehicles can depart while it recovers. Late health delays the affected departure. Isolation supplies no service. The ground interlock, revalidation and health checks remain mandatory. Recovery has its own new application session. A continuing producer keeps its estimator history. A separate producer reset reinitializes U1 at mission second zero.

Every second, process revocation, due health and dispatch first. Read current observations, then plan if the slot is free, then appraise actual role requests. Record ground truth every 0.1 seconds. Dispatch and health times in fleet events use mission seconds, including negative staging times. As in single mode, role and fix timestamps use the clock starting six seconds before mission time zero. The same seed selects the same per-vehicle sensor noise. Different launch times can change true motion and the observations resulting from that noise.

### Policy comparison

All three methods have the same admission rules and available actions. At each decision, score deferral and each staged, available candidate against remaining unmet role-seconds. The projection keeps the current navigation appraisal constant, assumes no other later update and uses scheduled dispatch plus the launch cost. Missing readiness contributes no projected capacity. The planner does not consume future faults, true positions, or future eligibility. It repeats this calculation at the next free slot with fresh observations. A predicted service unit cannot grant a role.

- **B3-fixed** chooses the first available ID in order.
- **B3-nominal** minimizes shortfall assuming successful activation.
- **B3-contingency** minimizes worst shortfall over success, authorized recovery and isolation. The two optimizing methods prefer an update on equal cost. Contingency then prefers the lower recovery-branch deficit. Vehicle ID breaks remaining ties.

Inspect `projected_unmet_seconds` in the decision events and `activation_order`, `updated`, `unfinished` and `recovery` in each summary. The original `phase` and `final_release` summary fields still refer to U1. Always check completions alongside shortfall. Conservative planning can defer all updates. This is a bounded comparison with one role, one staged release per candidate and a constant-readiness approximation. There is no calibrated readiness forecast, global sequence optimization, or distinct new P.

### Reading the pilot

The [pilot runner](pilot.py) crosses demand and mission seeds with clean, ramp only, interrupted transfer plus activation failure, and joint conditions. Interrupted transfer is a proxy for a link fault. The grouped condition cannot separate link and activation effects. Scale multiplies the injected position error. A scale of two doubles the nominal 0.5 m/s ramp. Only the ramp and joint cells vary by scale. Clean and fallback controls run once for each seed and demand. Changing recovery or activation times requires a separate pilot invocation.

Each row of `missions.csv` identifies the relative directory of the complete matched run. Each row of `summary.csv` is one policy in a case, demand and scale group. It includes mean shortfall as a fraction, completed updates, unsafe issuance counts and invalid grant ticks. Divide ticks by ten for vehicle-seconds. Differences use policy minus B3-nominal within each seed. The HTML chart expresses shortfall differences in percentage points.

Intervals use the 2.5th and 97.5th percentiles of 2,000 bootstrap means of matched mission differences by default. Resampling uses a separate recorded seed. Single-seed intervals and zero-demand shortfalls are undefined. A failed matched run is logged in `failures.csv`, its whole group is excluded from aggregates and the process exits unsuccessfully. A censored recovery within a successful simulation remains in the metrics. Retain all raw traces and use the manifest hashes for verification. Small pilots, repeated conditions on a seed and zero observed errors cannot establish safety, a required sample size or method superiority.

## Interactive dashboard

Install the simulation extra using the [root setup](../README.md#start-here). Run `python -m experiments.dashboard` with that environment from the repository root, then open [the local dashboard](http://127.0.0.1:8765/). Use `--port` to change the port. Only the loopback interface is used. The browser needs no build step or external map service.

Opening the page starts a joint-fault fleet run and pauses at mission second six. Each page load, **Run simulation** or **Inject and replay** creates a new ignored directory under `experiments/results/`. The browser reads completed traces. It sends no vehicle commands. Use **Export replay** to download a JSON copy with the selected policies. The on-disk manifest also records provenance and artifact hashes.

- Set the scenario, seed, demand and queue. Fleet compares three policies. Single preserves the original U1 comparison. **Run simulation** clears added faults. In single mode a demand of five exercises the equal-action control. Try seven for insufficient capacity.
- Press Space to play or pause. Drag the slider or click a service chart to seek. The maps, telemetry and charts share the same mission time. The policy switch selects which trace drives the map, telemetry and event log. All comparison cards stay visible.
- Select a vehicle on the map or in the fleet list. Solid paths show past local motion and dotted paths show future replay positions. Display origins are offset to separate overlapping traces. Contours are decorative. The map cannot establish physical spacing, terrain height or collision risk. Positions and error labels come from evaluator truth and remain unavailable to the planners.
- **Inject fault** schedules one U1 GNSS input fault at an even mission second from 0 through 22. This reruns the selected methods with the form settings, replacing the base GNSS condition during the selected eight-second window or until mission end. Each injection replaces the previous addition. Outage drops fixes, step adds 8 m to x, and ramp starts at zero and adds 0.5 m/s to x. A ramp starting at second 22 has no later scheduled fix to show its growth. Amber bands identify GNSS fault windows. Report holding, producer restarts and update outcomes remain separate.
- The current serving count in each card is capped at demand. The other metrics summarize the full run. The dashed line marks demand. **Event log** separates maintenance time from mission time. A PASS on one observation does not imply the monitor has accumulated the required consecutive passes.

For example, reproduce a single-mode dashboard run with a new outage at mission second four using `python -m experiments.mission --case clean --seed 14 --demand 5 --fault outage --fault-second 4`. The manifest stores the added fault as its name and starting tick at 10 Hz.

## Paired development simulation

This section describes the original single-member control, selected without the `--fleet` flag.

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
| `navigation` | Clean update with only a position ramp on U1 |
| `fallback` | Reject a truncated transfer, verify the retry and inject candidate health failure only if activated |
| `joint` | Fallback case plus the D01 position ramp during the first eight seconds |
| `outage` | Fallback case plus missing GNSS observations for eight seconds |
| `stale` | Fallback case with the tick-zero navigation report held from mission seconds 1 through 5 |
| `prohibited` | Revoke U1's old release at maintenance second 5 under both policies, including deferral |
| `reset` | Fallback case plus an independent producer reboot at the known origin, with fresh filter state, covariance and monitor history |

### What the runner does

1. Verify initial images for six modeled vehicles using actual Python-TUF signatures and artifact checks. U1 reconnects on the ground. Stage the candidate before the decision at maintenance second 3. If chosen, activate at second 4, check health at second 5 and complete any authorized fallback health check at second 6. Revocation precedes the health check. The other five vehicles remain airborne. The application interlock is modeled.
2. Compare two simplified B3 variants at this single opportunity. Both can defer or activate. B3-nominal projects six units on success. B3-contingency also considers losing U1 to isolation and ranks by worst projected deficit. Both assume six available units if they defer and prefer update progress on ties. Both use planned capacity, without access to the realized faults, future navigation or true eligibility. At demand five they choose the same action. This exercises integration and equality controls. For repeated opportunities and fixed-order context, select fleet mode.
3. Generate [D01](d01_traces.py) trajectories with six seconds of history. The vehicle index and seed determine each noise stream. Motion is expressed in individual local frames. U1 stays stationary through maintenance and a one-second launch interval, or throughout isolation. The other vehicles share the reference motion law with independent noise. The model counts search capacity without simulating spatial coverage or separation.
4. Mission tick zero is maintenance second 6. The 240 intervals each span 0.1 s. Demand applies on mission seconds [1,24). Coordinate GNSS observations every two seconds for U1 and every second for the others. Calculate the D01 monitor at 10 Hz and send the latest report once per second. The role requires a current session and producer, readiness, a fix strictly younger than two seconds, a directional standard deviation of at most two metres and an airborne healthy authorized vehicle. Standard deviation is a provisional input to the fixture's error gate. It cannot bound actual position error. Grants last at most one second. There is no demand before launch or at `--demand 0`.
5. Assign all granted vehicles to search, cap delivered service at demand and evaluate eligibility on every tick. The evaluator checks known image bytes and expected release against injected health and revocation outcomes, airborne state and independent horizontal error at most two metres. Excess demand remains unmet. The runner assumes trusted observations, a modeled software state and a common clock. It does not measure hardware execution or real-world timing.

### Reading the output

- `timeline.svg` shows both policies at 100 ms resolution. An invalid interval may begin after a valid issuance.
- `manifest.json` records command, configuration, source hashes, revision, environment, run status, trace hashes and paired summaries. A role-tick is 0.1 vehicle-seconds. Divide unmet by required role-ticks for shortfall. Zero demand and zero grants produce null rates. Counts of recovery outcomes follow the [D03 definitions](../docs/06-evaluation-plan.md#executable-accounting-checks).
- Each policy writes `events.jsonl`, `decisions.jsonl` and `truth.jsonl` with the policy name prefixed. Maintenance events, fix times and grant timestamps use seconds since reconnect. Decision and truth ticks use mission time. Grant IDs join each assignment to its vehicle and issuance time in deciseconds since reconnect. Hidden trajectory errors stay out of the decision records.

The [original D01 script](d01_traces.py) still runs independently with `python experiments/d01_traces.py`. Its lost-history case clears the monitor streak only. The mission's reset control reinitializes the estimator as well. Neither implies that a companion application restart must reset navigation.

## Scenario catalog

[scenarios.json](scenarios.json) remains a design catalog. The eight development cases exercise selected mechanisms without completing the full catalog. The separate [executable integration fixture](../docs/16-prototype-quickstart.md) uses authored evidence and can save ignored run outputs under `results/`.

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
