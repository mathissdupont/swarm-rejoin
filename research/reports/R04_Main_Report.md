# R04 — Related Work and Fair Baseline Definition

**Project** SWARM-REJOIN · **Issue** [#4](https://github.com/mathissdupont/swarm-rejoin/issues/4) · **Date** 2026-12-01

**Author** Halil Abacı · **Status** Author-stage literature review and proposed comparators. Independent team cross-review is pending.

Companion documents: [Reading Notes](R04_Reading_Notes.md) and [Search Log](../literature/R04_Search_Log.md).

## 1. Research question and scope

Which existing swarm or multi-robot methods constitute fair comparators for joint navigation trust and software-state decisions, including secure re-admission, update scheduling, recovery, and operational role assignment?

Halil Abacı prioritizes mission continuity during update and recovery within the mandatory security constraints. Update and recovery duration remain secondary costs. He supports investigating the five design candidates below. The objective and candidates are submitted for independent team review.

Project boundaries come from [ADR 0002](../../docs/decisions/0002-update-mvp-requirements.md), [ADR 0003](../../docs/decisions/0003-companion-deployment-and-ground-activation.md), the [evaluation plan](../../docs/06-evaluation-plan.md) and the [D01 recovery and role contract](../../docs/14-recovery-and-role-contract.md). The update target is the Linux companion mission/coordination application. Activation and fallback require verified landed/disarmed conditions and the prescribed physical/operational lock. In-flight software changes are out of scope. In-air re-admission without a software change is a separate case. Connectivity, a version report, and a fresh trustworthy navigation observation are distinct events. An estimator may remain running in another process during companion restart; wrapping an old observation in a fresh response does not renew its production timestamp.

## 2. Review method and evidence boundary

This review uses five core papers [1–5]. The submission check inspected the relevant original passages on 2026-12-01 and checked the Dong pre-proof and RobOTAP evaluation in the rendered PDFs. The [search log](../literature/R04_Search_Log.md) distinguishes discovery recorded during the study session from the follow-up checks for this submission. The intended publication window is 2020–2026, with justified older exceptions [6,7]. Supplementary sources [6–12] cover swarm script updates, workload readiness, fault evaluation and task planning. Database-native screening, full counts and complete citation chasing remain open.

## 3. Method and assumption matrix

| Source and evidence | Trust and observations | Failure/rejoin model | Update target and version compatibility | Objective and role assumptions | Experiment and independent truth | Comparator fit / estimated adaptation burden |
|---|---|---|---|---|---|---|
| [1] NeRTA, §§3.1–3.3, 5, 7–8 | Known release times, guaranteed inter-arrival times and bounded stage WCET; secure coordinator/admission not evaluated | Task timing and criticality; not swarm re-admission | Low-level controller code/state; staged validity conditions; swarm mixed-version policy not shown | Preserve scheduling of relevant jobs; mixed criticality can sacrifice lower-criticality jobs | Physical controller timing; simulated BRC robustness; no actual software update in evaluation | Conceptual scheduling comparator; high burden to transfer to application-level swarm planning |
| [2] Yan et al., §§II–IV, Algorithm 1, Remark 2 | Planar robots, relative range/bearing, odometry/orientation, covariance and cross-covariance; adversarial trust not evaluated | Measurement restrictions; joining/departure discussed for underlying IMDCL; no secure rejoin experiment | Outside scope | Reduce estimation uncertainty with bounded measurement resources; no mission-role allocation | UTIAS dataset replay with ground-truth positions; 50 Monte Carlo runs with synthetic truth | Conditional navigation subsystem comparator if sensors, estimator and information match; otherwise conceptual |
| [3] RobOTAP, §§III–VI | Trusted OTAP controller and developer/controller/gateway links; signed metadata and whole-image hash | Transfer/verification and reboot; watchdog/trusted backup future work | MCU firmware, separate partitions; fleet compatibility and rollback policy not demonstrated | Lightweight OTA and cryptographic/resource overhead | Physical controller-to-one-robot measurements; timer ends at hash verification; no role-readiness truth | Conditional update subsystem comparator; high burden to transfer MCU timing to the Linux companion |
| [4] Dong et al., §§4–8 | Honest base station and active heads, Raft; physical fingerprint, keys, program hash, behavioral checks | Disconnection, membership re-admission, leader replacement and task-result backups; strong assumptions about disconnections | Key rotation, not application update; no app-version compatibility/fallback | Identity management and task-result integrity; reconnected members excluded from head candidacy | Jetson experimental environment, simulated network/task events, modeled energy; independent physical navigation/security truth not established | Conceptual or conditional reconnection comparator; high adaptation burden |
| [5] Notomista et al., §§III–VI, Eqs. 5, 11, 16 | Robot features, capabilities and state feedback; cryptographic trust and freshness not modeled | Detectable feature loss or observed performance degradation; reactive reallocation | Outside scope | Capability and robot-count constraints, control effort and task relaxation; pointwise-in-time assignment | Simulations and five physical Robotarium ground robots; simulated cameras and flight capability; controlled disturbances | Conditional allocation comparator if task/control assumptions match; medium–high adaptation burden |

Adaptation burden is a qualitative engineering judgment. Unknown marks an unexamined or inaccessible property.

### Security and admission evidence

| Source | Device identity | Update authorization | Package integrity | Running-state evidence | Mission-role eligibility |
|---|---|---|---|---|---|
| NeRTA [1, §§3.2, 8] | Unknown | Release authority policy is unknown. Section 3.2 discusses diff authenticity checking | Section 3.2 discusses integrity checking before controller loading. Evaluation uses a modeled update task | Unknown. Stage validity is a planning assumption | Scope is scheduler tasks |
| Yan et al. [2, §§II–IV] | Unknown | Outside localization scope | Outside localization scope | Outside localization scope | Estimator participation and measurement availability |
| RobOTAP [3, §§III–VI] | Source assumes secure developer/controller and controller/gateway links | Preprovisioned signing authority for update metadata | Signed metadata and verified whole-image hash | Separate reboot after verification. Runtime appraisal is unknown | Unknown |
| Dong et al. [4, §§4, 6] | Identity checked during reconnection | Key-management changes described. Application release authorization is unknown | Program hash checked at reconnection. Update package integrity is unknown | Program-integrity and behavioral checks under the stated trust model | Reconnected members face leadership restrictions. Navigation-based role fitness is unknown |
| Notomista et al. [5, §§III–IV] | Unknown | Outside allocation scope | Outside allocation scope | Unknown. Capability and progress are allocation inputs | Task capability and robot-count constraints |
| SWARM-REJOIN (proposed) | Device identity gate | Current release authority and fallback policy | Complete staged image verification | Current application session, health and appraisal | Fresh navigation plus compatibility and operational requirements |

**Finding.** The examined papers establish subsystem comparators. Yan is conditional on compatible relative sensors and estimator inputs. RobOTAP is conditional on a matching update target and measurement boundary. Dong supports a feature-level admission comparison under different coordinator assumptions. Notomista supports capability-based reallocation if task and state assumptions match. No examined method establishes a directly executable end-to-end comparison on the same inputs and security boundary.

The supplementary evidence sets two important limits. Faruq et al. [9, §§5.3, 6] already plan ahead for probable reallocation states in a probabilistic model with independent single-robot tasks. Yang et al. [10, §§2–4] reassess target assignments when an externally reported partial capability loss leaves a UAV operational, with evaluation in planar simulation. Their roles, fault observations and objectives differ from a ground activation and secure recovery comparison. They constrain claims about generic lookahead and event-triggered reallocation and can inform a matched subsystem study.

Varadharajan et al. [6, pp. 3, 5–6] and St-Onge et al. [11, §2.4.2, Fig. 4 and §3] establish swarm behavior-script updates with a standby and agreement step. St-Onge et al. describe the same update lineage, so the descriptions do not provide independent replications. Hopf et al. [12, §§3.2.1 and 4.4] show workload-aware rolling replacements in ROS/Kubernetes with reported disruption in some communication patterns. These are useful comparators for version coordination and application readiness. Matching them to current release authorization, permission to activate on the ground and navigation-role eligibility requires further work.

## 4. Literature-supported design candidates

### Dynamic role eligibility

Membership and eligibility for a particular role may be evaluated separately. Yan et al. distinguish team membership from estimator participation requirements [2, §III, Remark 2]. Notomista et al. recompute capabilities and specialization after feature loss [5, §§III-F, IV-C]. Dong et al. distinguish reconnected membership from leadership eligibility [4, §§4.1, 6.1]. The project adaptation is to permit only roles whose own requirements and all mandatory safety/security predicates are satisfied by current evidence. A robot cannot compensate for another robot's mandatory identity, integrity or navigation checks. No assumption is made that degraded navigation permits flight.

### Role unavailability time

RobOTAP measures OTA duration only through image hash verification [3, §V]; NeRTA studies update timing rather than end-to-end re-entry [1, §8]; Yan et al. describe estimator membership conditions [2, Remark 2]. These distinctions motivate measuring technical update completion separately from operational role readiness. Timestamp transfer, verification, activation, restart, health checks and any authorized fallback as distinct events. For each role, also record when current evidence restores eligibility, when the vehicle is operationally ready, and when it is assigned. Start an unavailability interval when a previously ready robot can no longer serve that role. End it when both current eligibility and operational readiness return, including any required ground wait, activation, verification, launch and transit. A ready robot held in reserve contributes to the pool of feasible options. Its contribution to delivered service begins on assignment and effective service. Right-censor unresolved intervals at the evaluation horizon. This is a proposed project metric, not a published metric attributed to these papers.

### Evidence-based dynamic re-admission

Dong et al.'s hybrid checks and leadership restriction [4, §§4.1, 6] motivate distinguishing network re-entry from authorization. Notomista et al. [5, §IV-C] and Yan et al. [2, Remark 2] provide related capability/estimator reassessment principles. For benign or otherwise permitted cases, reassess when current identity, software and navigation evidence meets the relevant role contract. Preserve any role restrictions imposed by the project policy. Confirmed compromise, revoked credentials and mandatory exclusion/recovery policies remain binding. The restoration mechanism is a project proposal; the loss-only performance update in [5, Eq. 16] does not itself demonstrate secure restoration.

### Capability-aware mission capacity

Use role-specific demand and valid available capability rather than connected/active robot count alone. Notomista et al.'s capability and robot-count constraints [5, Eqs. 5, 11e–f] motivate demand modeling; Yan et al. [2, §§II–IV] highlight measurement availability; NeRTA [1, §5] distinguishes task criticality. Excess capacity for one role should not automatically cancel deficits for another. Report critical role deficit duration separately. Task demand can be unmet under safe degradation; it is distinct from non-relaxable safety constraints. Count actual assigned, eligible capacity, without double-counting incompatible roles.

### Contingency-aware lookahead planning

Halil supports investigating bounded lookahead. Choudhury et al. [8, RSS abstract] combine individual policy tree search with multi-robot conflict resolution. Faruq et al. [9, §§5.3, 6] build contingent allocations for probable reallocation states. Notomista et al. [5, §V-B] motivate measuring computation costs. The proposed comparison examines update success and permitted recovery branches, commits only the first action and reassesses after an observed change. Two decision steps are an initial engineering candidate. MILP/MIQP is a later implementation option. Exact equivalence to published planning algorithms remains untested.

## 5. Fair baseline specification

### Common contract

B3 and P use the same admission, health, freshness, software compatibility, role, ground-activation and fallback constraints. They share evidence sources, costs, task demand and permitted opportunities. The generic contingency-aware variant also receives P's complete branch predictions. Both enforce runtime safety independently of the planner. Only currently valid evidence can justify keeping a role. Future realized faults and independent ground truth are excluded from decision inputs. A fresh envelope does not refresh old observation content. Ground waiting and launch time count toward lost operational capacity.

### B3 fixed order, nominal planning and generic contingency planning

- **B3 fixed order** is the static comparator requested by this issue. It uses predeclared role and robot priorities. It ranks currently permitted updates in fixed robot order and uses the common recovery rules if an update fails.
- **B3 nominal role-aware** uses a successful-update projection to evaluate role readiness. It uses the same current inputs and safe recovery after an observed failure.
- **B3 generic contingency-aware** is the stronger comparator required by [D01](../../docs/14-recovery-and-role-contract.md#comparator-contract). Exhaustively enumerate feasible first actions and assignments in the same small, bounded action space as P. Evaluate the same success and authorized-recovery branches using the same evidence, role forecasts, risk criterion, costs, horizon, terminal rule and resource budget as P. Use the same deterministic tie-break. If this generic search and P produce the same choices or objective values, retain that result. A win over fixed or nominal B3 alone supports the value of accounting for contingencies.

Proposed deterministic ordering is ascending robot ID, with a predeclared role-priority list and a deterministic tie-break. Preserve existing assignments only while valid. Include permitted waiting, recovery and role reallocation in the action set; specify any deadline/urgency or update-progress rule identically for both methods before testing, so indefinite deferral is not a hidden advantage. An unmet non-safety mission demand is recorded, not treated automatically as a safety violation. If no permitted action exists, follow the common safe-state policy and record the deficit. The exact priority list, concurrency rules, and progress/deadline policy remain open; fix them before collecting results.

```text
B3-fixed-order (current evidence, common model):
    derive current eligibility using common rules
    retain only still-eligible existing assignments
    use fixed role priority and deterministic tie-break
    inspect permitted actions in predeclared order
    choose the first permitted update in fixed robot order when progress policy permits
    otherwise wait in a permitted current state or perform the permitted recovery
    if no permitted continuation exists: invoke common safe-state policy
    recheck mandatory constraints immediately before execution
    observe result; reassess on state/evidence change
```

The static ranking stays fixed while appraised state and feasible actions can change. To make the first desk comparison reproducible, start with at most one activation in progress, ascending stable robot ID among eligible candidates, and a role-priority order supplied by the mission trace. Use the same waiting and security deadline in all variants. With an observed candidate failure, all variants use the same currently authorized recovery options.

### Worked comparison on the same forecasts

In this designed example, two grounded vehicles are eligible to start an update. The shared progress rule requires one start in the current maintenance window. A future mission phase needs one navigation-qualified role, and only the lower-ID vehicle can serve it. If that vehicle updates successfully, it can meet the role deadline. If it takes its permitted recovery branch, fresh appraisal and launch take until the following phase. Updating the other vehicle leaves the qualified vehicle able to serve on time in both modeled outcomes. Both alternatives use the same mandatory gates.

| Policy | First update | Mission implication in the modeled failure branch |
|---|---|---|
| Fixed B3, ascending ID | Lower-ID vehicle | The next role phase has a service shortfall |
| Generic contingency-aware B3, worst-branch shortfall | Other vehicle | The qualified vehicle remains available |
| P with the same actions, risk criterion and tie-break | Other vehicle | Same first decision and modeled result as generic B3 |

This is a hand trace with stipulated forecasts. The generic-policy equivalence is part of the comparison. The six-vehicle interactive study illustration uses equal-weight role positions and trial durations chosen for explanation. Its displayed percentages and delays are illustrative calculations. Use the [additional D01 trace](../../docs/14-recovery-and-role-contract.md#branch-aware-planning-rule) to check how the assumed role, freshness and readiness inputs are supplied.

### P-Lookahead (proposed)

Evaluate admissible action sequences and contingent continuations within a bounded horizon using only available forecasts. Exclude prohibited actions in every modeled branch; a branch with no recovery must lead to the shared safe-state policy, not fabricated re-admission. At each decision share the same first action across outcomes that are still indistinguishable. A later action may depend on an outcome only after it has been observed. Execute only the first permitted action after runtime checks, then replan. Waiting must be evaluated under the same horizon and progress constraints as updating. A two-decision-step horizon is an initial candidate; compare one, two and three steps if feasible, subject to resource budget. Common horizon and terminal treatment are necessary to avoid favoring plans that defer losses beyond the horizon.

For role r, demand d_r(t) and delivered capacity a_r(t) from ready, eligible and assigned robots, a candidate performance measure is shown below. Report feasible capacity separately to identify cases where allocation leaves usable capacity idle.

`J_mission = integral over [0,T] of sum_r w_r * max(0, d_r(t) - a_r(t)) dt`.

Weights, units and time discretization must be declared before experiments. Critical role deficits are separate outcomes. If reliable branch probabilities are unavailable, a candidate risk criterion is maximum mission loss over modeled branches (not over omniscient realized failures). Use a secondary update/recovery cost and deterministic tie-break after mission loss. The exact risk aggregation, horizon, weights and progress constraints are open decisions. Mandatory security conditions are hard constraints rather than finite penalties.

## 6. Evaluation plan (proposed, not executed)

| Scenario | Question |
|---|---|
| E01: equally ready candidates with identical branch costs | Retain the expected tie between generic contingency planning and P when feasible actions, forecasts and objective are identical. Measure computational cost only after implementation. |
| E02: benign disconnect and re-admission | Does authorization follow fresh evidence rather than mere connectivity? |
| E03: navigation evidence invalid or stale | Are ineligible roles removed and deficits correctly measured? |
| E04: successful update | How do candidate selection and operational readiness affect capacity? |
| E05: unsuccessful update; recovery success or failure | Are both outcomes represented, including no safe recovery? |
| E06: restart with old observation in a fresh message | Does the observation retain its original production time? |
| E07: overlapping update and navigation loss | What is the joint effect on eligible capacity? |
| E08: new valid evidence after recovery | Is reassessment conditional on the full role contract? |
| E09: competing eligible update opportunities | Is lookahead beneficial relative to fixed ranking, including ties or worse outcomes? |
| E10: varying horizon and resource budget | How do planning latency, CPU and memory change? |

Use paired runs with the same initial state and exogenous scenario definitions, fault-injection schedules and random seeds where appropriate. Actual observed trajectories may differ as actions differ. Avoid leaking realized fault schedules or independent labels into either planner. Report per-role deficits and cumulative capacity loss, role unavailability (including censored intervals), update completion and recovery times, update progress/deadline outcomes, planning latency, CPU/RAM and energy when actually measured, policy violations, false acceptance/rejection under independently defined truth. Define denominators and uncertainty before trials; no accuracy or energy result is claimed here. Tarapore et al. [7] motivate separating false alarms from detection latency. Report equality and adverse results, not only scenarios favoring P.

## 7. Limitations and decision register

- This submission is desk research. Future scenario identifiers E01–E10 are examples for mapping to the existing scenario catalog. No scenario run or hardware result is reported.
- Core source versions and reported experiments differ. Dong is a journal pre-proof with missing figure graphics in the supplied copy; RobOTAP and Notomista contain source inconsistencies described in Reading Notes.
- No whole-literature novelty claim or direct numeric cross-platform speed comparison is supported.
- The study discussion records Halil's support for prioritizing mission continuity and investigating all five candidates: dynamic role eligibility, separating update completion from role readiness, evidence-based re-admission, capability-aware capacity and bounded contingency lookahead. Fixed ID tie-breaking, two-step horizon, risk criterion, example scenarios and hardware budget require team decisions. Independent cross-review is pending.
- Targeted supplementary search remains open. The search log records access limits and provisional exclusions. Teammates should review screening decisions, the nearest source claims and the fair comparator assumptions.

## References

1. El Yaacoub, A., Mottola, L., Voigt, T., & Rümmer, P. (2023). Scheduling Dynamic Software Updates in Mobile Robots. ACM TECS 22(6), Article 99. https://doi.org/10.1145/3623676 ; institutional record: https://epub.uni-regensburg.de/55328/
2. Yan, Q., Jiang, L., & Kia, S. S. (2020). Measurement Scheduling for Cooperative Localization in Resource-Constrained Conditions. IEEE RA-L. https://doi.org/10.1109/LRA.2020.2969916 ; https://arxiv.org/abs/1912.04709
3. Abadie et al. (2024). RobOTAP: Over-the-Air Programming of Robotic Swarms. https://doi.org/10.1109/CrystalFreeIoT62484.2024.00012 ; https://hal.science/hal-04581750
4. Dong, Z., Tong, W., Zhong, A., Guo, X., Xue, L., & Dong, X. (2026). A Secure and Robust Blockchain-Based Identity Management Scheme Oriented to UAV Network. https://doi.org/10.1016/j.bcra.2026.100439 (supplied journal pre-proof).
5. Notomista et al. (2021 preprint). A Resilient and Energy-Aware Task Allocation Framework for Heterogeneous Multi-Robot Systems. https://arxiv.org/abs/2105.05586v1 ; published DOI https://doi.org/10.1109/TRO.2021.3102379
6. Varadharajan et al. (2018). Over-the-Air Updates for Robotic Swarms. IEEE Software 35(2), 44–50. https://doi.org/10.1109/MS.2018.111095718 ; https://espace2.etsmtl.ca/id/eprint/18907/
7. Tarapore, D., Christensen, A. L., & Timmis, J. (2017). Generic, scalable and decentralized fault detection for robot swarms. PLOS ONE. https://doi.org/10.1371/journal.pone.0182058
8. Choudhury, S., Gupta, J., Kochenderfer, M., Sadigh, D., & Bohg, J. (2020). Dynamic Multi-Robot Task Allocation under Uncertainty and Temporal Constraints. RSS. https://roboticsconference.org/2020/program/papers/68.html ; https://arxiv.org/abs/2005.13109
9. Faruq, F., Lacerda, B., Hawes, N., & Parker, D. (2024). A Framework for Simultaneous Task Allocation and Planning under Uncertainty. DOI https://doi.org/10.1145/3665499. See the [library record](../library/faruq2024/README.md) for versions and access.

10. Yang, Q., Zhang, Y., Yang, K., Xu, Z., & Shao, S. (2026). Resilient Multi-UAV Mission Execution Under Partial Capability Degradation via Event-Triggered Task Reallocation. Machines 14(11), 1326. [DOI](https://doi.org/10.3390/machines14111326) and [library record](../library/yang2026/README.md).

11. St-Onge, D., Varadharajan, V. S., Švogor, I., & Beltrame, G. (2020). From Design to Deployment: Decentralized Coordination of Heterogeneous Robotic Teams. Frontiers in Robotics and AI 7, 51. [DOI](https://doi.org/10.3389/frobt.2020.00051) and [library record](../library/stonge2020/README.md).
12. Hopf, N., Arrais, R., Melo, P., Sousa, A., Castro, D. J., & Estela, P. (2026). Container Orchestration with Kubernetes for ROS-Based Robot Software. Applied Sciences 16(17), 8761. [DOI](https://doi.org/10.3390/app16178761) and [library record](../library/ros-kubernetes2026/README.md).
