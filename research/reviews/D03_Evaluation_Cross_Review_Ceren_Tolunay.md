# D03 evaluation cross-review — Ceren Tolunay

12 December 2026 · [Issue #13](https://github.com/mathissdupont/swarm-rejoin/issues/13) · main revision `41e86bb`

**Recommendation.** Retain the role-specific shortfall measure and independent eligibility checks for development. Reconcile the recovery denominator and primary comparator before freezing the evaluation. A low shortfall cannot excuse an unauthorized grant.

This assistant-supported review compares the [evaluation plan](../../docs/06-evaluation-plan.md), [December protocol §§3–6](../reports/Research_Protocol_2026-12-02.md), [D01 contract](../../docs/14-recovery-and-role-contract.md) and [scenario catalog](../../experiments/scenarios.json). The calculations below are constructed checks. This record does not establish team approval, adviser confirmation, or experimental performance.

## 1. Resolve two specification differences

### Recovery success

The plan conditions on an attempted recovery. The protocol conditions on the existence of a usable authorized fallback. A policy that skips hard cases can improve the first rate without restoring any additional vehicle.

Consider 10 failed activations. Two have no usable fallback. Of the remaining eight, seven attempt recovery and six restore authorized healthy operation by the common horizon.

| Proposed output | Numerator / denominator | Result |
|---|---|---:|
| Recovery when feasible, primary recovery diagnostic | Restored among feasible episodes / feasible episodes | 6/8 = 75% |
| Attempt success | Restored among attempts / attempts | 6/7 ≈ 85.7% |
| Overall restoration | Restored among all failed activations / all failed activations | 6/10 = 60% |

Determine feasibility independently at the failure epoch using the same authorization, compatibility, availability and timing rules. Keep the skipped feasible episode in the first denominator. Report infeasible, skipped, attempted but failed, and still pending counts separately. Preserve all episodes in mission accounting. Use N/A for an empty denominator.

### Comparator identity

The plan describes B3 as fixed priority. The protocol separately defines static order, nominal planning and a generic contingency-aware planner. The [worked U/V example](../reports/Originality_Assessment_2026-11-27.md) admits equivalence between generic planning and P.

**Proposed resolution.** Keep fixed priority as a named context baseline. Give the generic contingency-aware comparator a distinct identifier and use it for the main test of any claimed new rule. Document the mapping before runs. Include P only if its decision rule differs. With identical rules, retain the equality finding and evaluate the benchmark or problem formulation on its own merits.

## 2. Validate mission-capability accounting

For role r over the same fixed horizon, let d be required capacity and c count actual assignments satisfying independent software, navigation and operational requirements. A grounded vehicle supplies no airborne service.

```text
N = integral d(t) dt
D = integral max(0, d(t) - c(t)) dt
S = integral min(d(t), c(t)) dt
shortfall = D/N = 1 - S/N   when N > 0
```

For nonnegative d and c, max(0,d−c) + min(d,c) = d pointwise. Integrating gives D + S = N and 0 ≤ D/N ≤ 1. Split intervals at every change in demand, assignment or true eligibility. Weight by elapsed time. Report each role separately and return N/A when N = 0.

| Hand check | D | N | Shortfall |
|---|---:|---:|---:|
| Demand 2 for 10 units, one valid assignment | 10 | 20 | 0.50 |
| Same demand, one valid for 4 units then two for 6 | 4 | 20 | 0.20 |
| Demand 2 for 10 units, one valid for 4 then three for 6 | 4 | 20 | 0.20 |
| No demand throughout | 0 | 0 | N/A |

The third case checks that later excess cannot repair earlier loss. The first two differ by 0.30, an arithmetic example only. Even with zero shortfall, an extra invalid grant remains a violation.

## 3. Keep the evaluator independent

The policy sees available evidence and current estimates. The evaluator additionally sees true trajectory, actual software and authorization state, operational state and realized outcomes. Never expose future faults or truth-derived labels to a planner.

| Measure | Proposed counting rule |
|---|---|
| False readiness | Count ready samples outside independent navigation tolerance. Also report affected episodes and exposure duration. |
| Unsafe grant | Count invalid grants at issuance / all grants for the same role. Two invalid grants among ten give 20%, even with a further denial. Zero grants give N/A. |
| Invalid duration | Accumulate only intervals where the grant remains active while requirements fail, including later loss of eligibility. |
| False exclusion | Count denied, truly eligible requests / all truly eligible requests in the shared demand cohort. Distinguish pending, missed windows and no-demand nonassignment. |
| Service delay | Freeze reconnect or request origin, required continuous service duration and failure rules. Report restricted and full service separately. |
| Update progress and cost | Count completions by the common deadline, interruptions, actions, transferred bytes and measured verification cost. Keep always-defer visible. |

The [D01 development review, PR #31](https://github.com/mathissdupont/swarm-rejoin/pull/31) illustrates the distinction. Its 29 zero-age violating ticks across paired ramp traces are correlated navigation samples. Counting them as 29 unsafe mission grants would require grant events that the experiment never generated.

**Timing check.** A valid grant at t = 2 that loses eligibility at t = 5 and expires at t = 9 contributes zero unsafe issuances and four invalid time units if eligibility never returns. If service remains possible at the administrative horizon, record right censoring. If isolation permanently prevents service, record a competing failure. Report fixed-horizon nonservice for the initial eligible cohort as well. A successful-only average discards both types of unsuccessful episode.

## 4. Review the three protocol cases

- **Clean.** Expire the old session grant. Preserve a compatible continuing estimator and require fresh appraisal before granting the new role. Allow identical decisions.
- **Joint fault.** Never activate partial bytes. Authorized fallback does not refresh embedded navigation time. Defer the age-dependent role. A later false PASS becomes an unsafe issuance only if a grant occurs while the independent requirements fail.
- **Infeasible capacity.** Keep prohibited software excluded. Report the 50% shortfall above. The planner cannot trade authorization for coverage.

## 5. Fair comparison and pre-run decisions

1. Match available observations, role menu, authorized recovery choices, landing and launch costs, horizon, computational limits and security gates. Record timeouts. Apply the same tie-breaking rule where applicable.
2. Pair missions by external scenario and seed. Key sensor and link streams by vehicle and time, separate planner randomness, and trigger activation failure only for an affected action. Never force an update failure on a deferring policy.
3. Exercise S01, S06, S10, S11, S12, S14 and S15 before the pilot. With bits ordered navigation, link, activation, the contrast Y111 − Y100 − Y011 + Y000 measures navigation versus the combined link/activation condition. The other four cells are needed to estimate unrestricted three-factor effects.
4. Keep hand checks and tuning seeds outside confirmation. Freeze revisions, generators, thresholds, delay origin, sustained-service rule, time limits, meaningful effect margin and precision target before held-out runs. Select mission count from the target precision. Resample paired mission differences, never individual sensor ticks.
5. Preserve matched histories, equal cadence, no demand, zero grants, unavailable fallback, benign degradation and always-defer as controls. Report null and adverse outcomes.

**Questions for team review.** Which comparator identifier will the protocol and plan share? Which recovery rate is primary? What sustained-service duration, physical error tolerance and practical effect margin can the team justify? Record the answers before treating the design as frozen.

## 6. Methodological reading notes

Accessed 12 December 2026. These targeted checks distinguish methodological analogies from project decisions. No new full-text archive or systematic inclusion is claimed. External links 1–4 and 6 remain screening references pending repository intake and redistribution checks.

1. [Saito and Rehmsmeier (2015)](https://doi.org/10.1371/journal.pone.0118432), selected precision discussion. Unsafe-grant rate equals 1 − precision only on the same binary decision set with admission positive. False exclusion equals 1 − recall under the analogous eligible-request conditions.
2. [Austin, Lee and Fine (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4741409/), introductory competing-risk definitions. Supports separating terminal events from administrative censoring. The UAV event definitions are ours.
3. [Glasserman and Yao (1992)](https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf), introductory discussion of common random numbers. Motivates paired external streams without guaranteeing variance reduction.
4. [Cawley and Talbot (2010)](https://jmlr.org/papers/v11/cawley10a.html), abstract. Selection bias motivates independent confirmation after tuning.
5. [NIST/SEMATECH factorial design record](../library/nist-factorial-design/README.md), two-level factorial design. Supports the eight-cell reference design. The grouped contrast follows from the protocol.
6. [Resource adequacy study](https://www.mdpi.com/2071-1050/18/5/2300), selected expected energy not served discussion. Unserved demand is an analogy only. The normalized role-specific formula is derived in §2.
