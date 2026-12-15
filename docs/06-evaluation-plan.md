# Evaluation plan

Proposed development plan, updated 15 December 2026 for [D03 review](https://github.com/mathissdupont/swarm-rejoin/pull/32). The [protocol](../research/reports/Research_Protocol_2026-12-02.md) and the hand checks below inform implementation. The team still needs to approve the comparison, thresholds and study design before confirmation.

## Fair comparisons

| ID | Policy | Purpose |
| --- | --- | --- |
| B0 | Identity-only full admission | Weak contextual baseline from the initial idea |
| B1 | Identity plus navigation threshold | Shows the effect of navigation checks without secure update controls |
| B2 | Static secure-update admission with a fixed full-role navigation gate | Established security mechanisms; no adaptive role assignment or update timing |
| B3-fixed | Fixed order and concurrency cap under the common gates | Static context |
| B3-nominal | Rank feasible actions by projected successful transitions | Reference for the cost of ignoring recovery branches |
| **B3-contingency** | Generic planning over the shared recovery branches with no knowledge of future outcomes | Main comparator for B3-nominal and any distinct P |
| P | Conditional candidate | Include only after specifying a rule distinct from B3-contingency |

B0/B1 intentionally lack controls and are inadequate evidence for the main contribution. B3 denotes the family above. Use explicit variant IDs for new traces. Match cryptography, release metadata, available observations, external fault schedules, update costs, role eligibility rules, fallback options and computational budgets across B3 and P. A policy that defers activation cannot experience that activation's failure. Freeze tie breaks before evaluation and retain equivalent outcomes.

Apply the [ADR 0003 deployment boundary](decisions/0003-companion-deployment-and-ground-activation.md) equally to B3 and P: activate or restart into a fallback only while confirmed landed and disarmed, with an arming/takeoff interlock through the transition. Include waiting for a permitted activation opportunity in service-delay and mission metrics. This study does not compare airborne activation strategies. A policy may still decide roles for an airborne reconnect that requires no application replacement.

Do not describe B2/B3 as implementations of published protocols unless their requirements are actually implemented. A comparison with Dong/RASUES/NeRTA needs careful assumption matching; otherwise use a feature/assumption comparison and label it accordingly.

## Staged experiments

1. **Unit and state-machine validation:** Known transition traces, hard invariants, invalid inputs, replay, and every update crash point. Use real signature checks in the update component when implemented.
2. **Pilot simulation:** Six agents, a small set of deterministic fault traces, and manual label inspection. Use pilots to find modeling bugs and choose measurement scales, not to claim benefits.
3. **Controlled comparative study:** Paired seeded traces across policies, predeclared scenario families, held-out configurations, and uncertainty estimates.
4. **PX4 SITL case study:** Two or three vehicles, repeatable disconnect/reconnect and companion-service update cases. Report integration limits and observed timing separately from abstract simulation.

## Independent ground truth

Separate the world model from the evidence visible to the policies. Ground truth includes actual position, true artifact/running state, authorization/revocation state, protocol compatibility, link events, and mission progress. Fault generators alter observations without overwriting truth. The evaluator labels the selected action against the actual role requirements and current authorization.

Check prerequisites at issuance and throughout each active interval. Count later loss of eligibility in invalid duration without retroactively changing the issuance label. False readiness can occur without any grant. Include hidden faults that evade the monitor.

## Metrics and denominators

| Metric | Definition |
| --- | --- |
| Role shortfall (primary) | Required role-time left unmet / required role-time, with delivered capacity capped at demand at every instant |
| Unsafe issuance rate | Grants invalid at issuance / all grants for that role. Report invalid active vehicle-time separately, including unassigned grants |
| False exclusion at decision | Denials of an actually eligible requested role / all requests actually eligible for that role; evaluate every policy on the same request set |
| Eventual service failure | Reconnection episodes eligible for some permitted useful role that never reach it within a fixed horizon / all such episodes |
| Time to useful service | Reconnect-to-first-permitted-useful-role interval; retain never-admitted cases as failures/censored observations |
| Time to full role | Reconnect-to-full-role interval, reported separately from restricted service |
| Recovery when feasible | Authorized healthy restorations by the horizon / failed activations with a usable fallback at failure. Include skipped opportunities. Also divide restorations by attempts and by all activation failures separately |
| Useful-service fraction | Time integral of capped useful mission capability / time integral of required mission capability; report requirement shortfalls separately |
| Mission completion | Missions meeting the fixed task/coverage goal by the deadline / all missions |
| Cost | Transferred bytes, verification time, controller time, retries, update downtime, and peak memory where measured |

Restricted roles count only toward capabilities they can actually supply. A relay role does not create search coverage. Do not confuse communication reconnection, authenticated admission, useful service, and full formation participation.

### Executable accounting checks

The [offline evaluator](../src/swarm_rejoin/evaluation.py) implements role shortfall, grant accounting and the three recovery fractions. Run `python -m unittest discover -s tests -p test_evaluation.py` after installing the project. The [hand cases](../tests/test_evaluation.py) include excess capacity, zero demand, delayed invalidity and skipped recovery. Empty denominators yield `None` (N/A). Other metrics remain planned.

For each role, supply `evaluate_role` with a complete partition of the common horizon in integer ticks, starting at zero with no prior grants. Split at every change, including expiry. Use one unique ID per issuance across vehicles for that role. Repeat it while active. Each assigned vehicle must have an active grant. Supply independent boolean eligibility for every grant, even when demand is zero. Exclude invalid assignments from service. A trace with demand two throughout ten ticks, one valid assignment for four ticks and three for six has four unmet out of twenty required role-ticks.

For `evaluate_recovery`, classify each failed activation once. Check fallback authorization, compatibility, availability and timing independently at failure. The bounded model permits attempts only when feasible. Classify the episode as unavailable, skipped, restored, failed or still pending at the horizon. Six restorations, one failed attempt, one skipped opportunity and two unavailable fallbacks give 6/8 when feasible, 6/7 per attempt and 6/10 overall. Keep every episode in mission accounting.

The nine-event smoke fixture lacks continuous demand and assignment histories. The D01 navigation traces lack grant events. Neither alone supplies these metric inputs. The hand checks establish arithmetic only.

## Scenario families and controls

Use the [scenario catalog](../experiments/scenarios.json) as the initial specification. Include clean reconnects, temporary GNSS loss, step/ramp errors, IMU drift, stale evidence, incompatible versions, tampering, replay, partial updates, activation failure, recovery failure, untrusted time, and combinations. Label synthetic distributions explicitly.

Vary team size (5, 6, 8), outage duration, link bandwidth/loss, update size/duration, agent battery budget, role demand, evidence age, fault prevalence, and detector calibration. Choose pilot ranges first; freeze final ranges with justification. Include benign degradation to measure false exclusions. Do not run an enormous Cartesian product before verifying the models.

## Ablations and negative cases

Compare P against variants with fixed update timing, fixed role selection, and no recovery option, keeping all remaining hard security constraints. To isolate the GNSS contribution, compare against a version using a fixed conservative navigation gate with no navigation-dependent timing/role adaptation. Report detector accuracy separately from decision quality. Do not disable signature or epoch gates as a supposed safe variant of P.

Include cases where all vehicles are compatible and healthy, where updates always fail, where no fallback is authorized, where navigation confidence is falsely high, and where mission requirements are infeasible. P should not be expected to dominate everywhere. If benefits vanish with credible baselines, report the negative result and revise the contribution.

## Statistical and reproducibility plan

- Use a mission run, rather than every correlated sensor sample, as the main independent unit. Pair policies on exogenous fault/mission seeds; keep policy-internal randomness separately recorded.
- Start with a provisional 30 independent seeds per selected configuration for pilot stability, then choose final counts based on precision requirements and cost. Thirty is not a guarantee of statistical power.
- Compare B3-contingency with B3-nominal and, if distinct, P with B3-contingency. Report paired effect sizes and a paired bootstrap interval over independent missions. Handle rate denominators and censored delays explicitly and predeclare the exact analysis before final runs.
- Report unsafe counts even when zero, with an appropriate upper confidence bound. Zero observed violations is not proof of zero risk.
- Separate development scenarios from confirmatory runs, and retain raw traces, failed runs, exact revisions, dependency/environment records, and configuration hashes.
- Freeze practical improvement margins and any tolerable risk criterion with the advisor before confirmatory testing. Do not invent those thresholds after seeing results.

Avoid comparing abstract simulated seconds with measured cryptographic or PX4 timing as if they came from one calibrated system. Report the fidelity and limits of each experiment layer.

## Deployment feasibility checks to plan

Choose and record a representative Linux companion target before making hardware-feasibility claims. Measure candidate verification time, peak memory, application interruption, and contention with mission/communication workloads for stated artifact sizes and link conditions. Assess storage, power, weight, and cost against the intended vehicle. Acceptance budgets and the target board are not yet selected; no performance result exists.

Include planned cases for airborne activation deferral, stale landed/arming evidence, interlock enforcement during activation/recovery, and successful installation followed by denied navigation-dependent admission. SITL may check integration logic, but does not establish physical interlock enforcement, electrical power-loss recovery, or target-board resource sufficiency.

## Continuity-contract comparison proposed on 2026-11-27

The [recovery/role contract](14-recovery-and-role-contract.md) further requires a generic contingency-aware variant of B3 with the same branch descriptions, navigation-readiness predictions, options and resource budget as P. Compare it alongside nominal B3 and a contextual count-limited rollout rule. The [worked example](../research/reports/Originality_Assessment_2026-11-27.md) distinguishes nominal and branch-aware choices but also shows that generic branch-aware search can equal P; it is not a benchmark result. These are B3 variants, not new implemented policy IDs or reproductions of published algorithms.

The [contribution gate](12-contribution-and-decision-gate.md) specifies traces A-F and separates contract correctness from service benefit. A competent B3 may reacquire current output, preserve a continuing estimator and use the same safe dependency checks as P. Full filter reset or arbitrary warm-up after every companion-only restart is not the main comparator. If these rules make P and B3 equivalent, report equivalence and drop the new-policy advantage claim; isolate a remaining scheduling/role difference only if operationally justified.

For future bounded state exploration, state the event alphabet, finite state/queue bounds and fairness/delivery assumptions. Check current authorization, session-bound grants, original sample age and changed dependencies at commit/grant boundaries. Bounded invariant checking does not establish universal security or physical navigation safety. True navigation failures remain evaluated independently, including valid-looking but wrong evidence and delayed invalidation events. This is a planned validation method, not an implemented model checker or proof.
