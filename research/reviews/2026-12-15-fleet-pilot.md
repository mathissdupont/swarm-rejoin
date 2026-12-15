# Fleet pilot · 15 December 2026

This is a local development check of the [serial maintenance model](../../experiments/README.md#fleet-scheduling-and-pilot-runs). It uses synthetic data with a two-metre horizontal error tolerance. No thresholds or contribution claims have been approved by this run.

## Reproduction

Code revision `e5c795cfea09199d9b05a49d3da9f4d33abc4cde`, clean worktree, Windows 11 x64, Python 3.12.10, NumPy 2.3.5. Run from the repository root using the simulation extra.

```powershell
.venv/Scripts/python.exe -m experiments.pilot --seeds 0 1 2 3 4 5 6 7 --demands 5 6 --scales 1 2 --output experiments/results/fleet-pilot-e5c795c
```

Select a fresh output path for a repeat. The 12 conditions comprise two demands crossed with clean, interrupted transfer plus conditional activation failure, two navigation ramp magnitudes and two joint cases. Each condition uses the same eight development seeds. There were 96 matched sets, 288 policy traces, 36 summary rows and no failed runs. Only the eight seeds vary within a condition. Reusing seeds across conditions does not increase the independent sample count.

### Local output SHA-256 values

| File | Digest |
| --- | --- |
| missions.csv | `28a32e72f2eab11a0968efe6c78b624b7191b515d2bbbfdb369eb382a21229ba` |
| summary.csv | `e2c393b9b37d3c35c192a7a6340506e34a9e665702c2c6e651af9dee4f12b97b` |
| report.html | `d465fce1f9fe00c7d0e1c86befa19a79411cb3135103abad5340f7f55a5fc3e2` |

Checked child manifests and trace hashes. Recomputed demand, unmet capacity, grant counts, unsafe issuances and invalid duration from the tick records. Checked all summary means and paired mean differences against mission rows. These checks cover internal accounting. They cannot establish the validity of the world model.

## Selected contrast

For joint faults, demand six and scale one, U1 experiences a 0.5 m/s position ramp for the first eight mission seconds. Its update fails only if attempted. All three policies see the same exogenous noise. Each mission needs 1,380 role-ticks across the search window. Counts in the last two columns are totals over eight missions.

| Policy | Mean shortfall | Mean completed updates out of three | Unsafe issuances / grants | Invalid vehicle-seconds |
| --- | ---: | ---: | ---: | ---: |
| B3-nominal | 15.65% | 0 | 2 / 935 | 3.8 |
| B3-contingency | 13.76% | 0 | 3 / 958 | 5.9 |
| B3-fixed | 16.38% | 1 | 2 / 927 | 3.8 |

Contingency deferred every update in this condition. Its mean shortfall difference from nominal was −1.89 percentage points, with an exploratory paired 95% percentile interval of −2.09 to −1.64 points. Nominal attempted U1 and recovered the retained application. Fixed also updated U3. The shorter service gap under full deferral occurred alongside more invalid grant exposure. In the clean demand-six control the three mean shortfalls were equal at 12.77%, while nominal and fixed completed three updates each and contingency completed none.

## Replay and interpretation

In the [dashboard](../../experiments/README.md#interactive-dashboard) choose **Fleet**, **Joint fault**, seed **7**, demand **6**, then **Contingency**. Inspect U1 at mission second **6.0**. Its fresh report recorded PASS and readiness with directional standard deviation about 0.546 m. Independent position error was about 2.019 m. The grant exceeded the declared tolerance at issuance. At second 7.0 all three methods issued a grant outside tolerance on this seed. Consecutive issuances within the same mission can be correlated.

This pilot cannot rank the methods for deployment. The isolation envelope can favor indefinite deferral, the earliest dispatch times are fixed, and the readiness projection holds current status constant. The next comparison should include an explicit update deadline and a justified treatment of pending updates, with identical hard gates and new evaluation seeds. Keep this counterexample in the development set.
