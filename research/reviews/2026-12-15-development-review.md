# Development review of D01 and D03

Codex reviewed the two open submissions against main `41e86bb` on 15 December 2026. This record supplies technical checks for discussion. Team review and advisor acceptance remain open.

## D01 navigation replay

Checked the [generator](https://github.com/mathissdupont/swarm-rejoin/blob/c60adfa1c6882c9af339b707ff03f64b39c659df/experiments/d01_traces.py) and [report §§6–11](https://github.com/mathissdupont/swarm-rejoin/blob/c60adfa1c6882c9af339b707ff03f64b39c659df/research/reports/D01_GNSS_IMU_Navigation_Model_Review.md) in [PR #31](https://github.com/mathissdupont/swarm-rejoin/pull/31). The repository workflow does not run the generator. Ran `python experiments/d01_traces.py` twice on that clean revision using Windows 11 x64, Python 3.12.10 and NumPy 2.3.5. Both runs used seeds 0–31 and produced 512 groups of 301 rows. The script digest matches the report.

| File | SHA-256 in both local runs |
| --- | --- |
| trace.csv | `1b02a71f3adc1de63320847573699f7974eb2170227cbebb67711536f395c5df` |
| summary.csv | `eb59504ca52bb20b7296acd6a6615c4db00654be48a97e0b48029aff740bcf92` |

The Linux trace digest in §9 differs. The cause is unknown. The reported clean first-readiness medians reproduce at 4 s for U and 2 s for V with lost monitor history, and 0 s for both with live history. In this code, `lost` resets the consecutive pass count at tick zero. The estimator continues in both branches. Neither branch demonstrates checkpoint restoration or a producer reboot.

Recomputed horizontal error from estimated and true coordinates on every row. The independent two-metre check matched the supplied eligibility labels. For lost history and ready rows only, ramp violations were 262/5850 for U and 273/6510 for V. Six and 23 respectively occurred at age zero. These 29 samples can be correlated. There are no grant events in this file. Use the following check from a generated run directory.

```python
import csv
import math
from collections import Counter

ready, wrong, fresh = Counter(), Counter(), Counter()
with open("trace.csv", newline="") as stream:
    for row in csv.DictReader(stream):
        error = math.hypot(float(row["estx"]) - float(row["px"]),
                           float(row["esty"]) - float(row["py"]))
        assert (error <= 2) == (row["eligible"] == "True")
        if row["history"] == "lost" and row["ready"] == "True":
            key = row["case"], row["vehicle"]
            ready[key] += 1
            if error > 2:
                wrong[key] += 1
                fresh[key] += int(float(row["age"]) == 0)
print(ready, wrong, fresh)
```

## D01 software boundary

Inspected [lifecycle transitions](../../src/swarm_rejoin/lifecycle.py) against the [behavioral tests](../../tests/test_lifecycle.py). The fixture can support the following statements for [#12](https://github.com/mathissdupont/swarm-rejoin/issues/12).

| Path | Application and evidence behavior |
| --- | --- |
| Incomplete staging | The active image and session survive. Existing permissions remain subject to ordinary expiry and reappraisal. |
| Activation | Revalidate the staged image on the ground. Retain the previous active image, clear the grant and change the application session. Successful health still requires current authorization and a new role appraisal. |
| Failed candidate | Revalidate retained bytes and current release policy, including compatibility, revocation and epoch floor. A usable fallback gets another session and health check. An unusable image or failed fallback health leads to isolation. |
| Continuing producer | The producer identifier can persist. A prior report remains bound to its old session. Rebinding it cannot refresh its original sample time. A boot, configuration or frame change clears the report and grant. |

The fixture stores no estimator covariance, innovation history or monitor streak. A shared monotonic clock, honest context, retained state and the ground interlock are modeled assumptions. The implementation cannot establish which estimator records survive a real restart. Keep both history branches until ownership, clock continuity and compatibility are demonstrated. Walk through clean, joint-fault and infeasible-capacity cases with all three authors.

## D03 accounting

Checked [PR #32](https://github.com/mathissdupont/swarm-rejoin/pull/32) at [4fae21f](https://github.com/mathissdupont/swarm-rejoin/blob/4fae21f938deca67045071aa4200889d657212eb/research/reviews/D03_Evaluation_Cross_Review_Ceren_Tolunay.md) against [protocol §§3–6](../reports/Research_Protocol_2026-12-02.md). The original plan used fixed priority as the main comparison and conditioned recovery on attempts. Both differences affect interpretation. The [revised development plan](../../docs/06-evaluation-plan.md) names the three comparators separately and retains all three recovery denominators. The [tests](../../tests/test_evaluation.py) reproduce the review's hand cases. No planner or comparative mission result follows from those checks.

Before freezing [#13](https://github.com/mathissdupont/swarm-rejoin/issues/13), review the proposed mapping, independent truth generation, sustained-service window, terminal failures, tolerance, effect margin and precision target. The separate [source review](https://github.com/mathissdupont/swarm-rejoin/issues/1) and [advisor decision](https://github.com/mathissdupont/swarm-rejoin/issues/11) remain outstanding.
