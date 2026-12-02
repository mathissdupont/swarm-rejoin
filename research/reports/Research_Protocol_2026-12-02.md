# Research protocol: navigation-qualified update recovery

Version **0.1, 2026-12-02**. Authored closeout specification for #12/#13 under the [single-question proposal](../../docs/decisions/0005-research-closeout-proposal.md). This is a concrete model/evaluation proposal with manually checked designed cases, not an implemented simulation, completed three-author review, calibrated estimator or experiment result.

## 1. Evidence and contribution boundary

Reuse [R02](R02_Secure_Update_Foundations.md), [R03 and its limitations](R03_GNSS_IMU_Integrity_Research_Report.md), [R04 comparators](R04_Main_Report.md), [R07 time assumptions](R07_Secure_Update_Freshness_Research_Report.md), [R09's separate T4 model](R09_T4_Cooperative_Localization_Rollout_Assessment.md), [R11 staged design](R11_Candidate_Assessment.md), and the [D01 contract](../../docs/14-recovery-and-role-contract.md). Their source records carry original URLs, reading depths, editions, license evidence and checksums. No new paper finding, numerical calibration or full-source reading is asserted here.

Authentication, release authorization, exact bytes, execution/health evidence and navigation/mission fitness remain separate. The software fixture implements real verification but models the later lifecycle. Trusted collection, honest measurement producers, coordinator integrity and protected persistent restrictions are assumptions, not demonstrated hardware properties.

The primary research question concerns mission-capability shortfalls under joint faults and equally constrained planning. A method improvement is conditional on a distinct P and a strong comparison. Mere freshness invalidation or mixing three research areas is not the contribution.

## 2. One explicit navigation-model proposal

For the first development model, propose a **planar, known-orientation, loosely coupled linear GNSS/inertial Kalman model with a pre-update innovation monitor**. This is a deliberately restricted project abstraction, not an implementation of R03's full 3D error-state EKF or R09's cooperative DMV. Ceren's acceptance or correction is required before calling this the selected navigation model. Do not silently substitute a supplied quality score for sensor-derived evidence.

Let the local Cartesian state be `x=[p_x,p_y,v_x,v_y,b_ax,b_ay]`; positions use metres, velocities metres/second and accelerometer biases metres/second squared. The known orientation assumption permits world-frame acceleration measurements. It excludes attitude uncertainty, full UAV dynamics, Earth/transport-rate effects and RF-level GNSS simulation.

For sample interval `dt > 0`, propose the following discrete generative/estimation model, with each block two-dimensional:

```text
F = [[I, dt*I, -0.5*dt^2*I],
     [0,    I,         -dt*I],
     [0,    0,             I]]
B = [[0.5*dt^2*I], [dt*I], [0]]
x_pred = F*x + B*a_measured
G = [[-0.5*dt^2*I, 0], [-dt*I, 0], [0, I]]
Q = G*diag(sigma_a^2*I, sigma_b^2*dt*I)*G^T
P_pred = F*P*F^T + Q
z_gnss = [p_x,p_y,v_x,v_y] + measurement_noise + injected_fault
H = [I_4 | 0_(4x2)]
R = diag(sigma_p^2*I, sigma_v^2*I)
r = z_gnss - H*x_pred
S = H*P_pred*H^T + R
NIS = r^T * solve(S,r)
```

Here `sigma_a` is the standard deviation of the discrete acceleration measurement error; `sigma_b` is bias random-walk intensity in acceleration units per square-root second. Bias increments are applied at the end of this discrete step. These conventions are project choices, not claimed equations or calibrated values from a cited paper. Continuous-time noise densities require conversion; they cannot be pasted into `sigma_a`. Independent isotropic blocks are an initial assumption that must be challenged by correlated-error controls.

Calculate the innovation **before** using the same GNSS observation to correct the state. Under the ideal clean linear-Gaussian assumptions, four-component NIS has the corresponding chi-squared reference; this is not a universal spoofing guarantee. Choose the nominal significance level from the stated false-alarm objective and validate clean coverage before confirmatory use. Record the action on ALERT/UNKNOWN explicitly: reject the affected correction, propagate with growing uncertainty, and withhold roles requiring unavailable evidence. Use a numerically stable covariance update when implemented.

Maintain separate hidden trajectory/error truth and policy-visible estimates. Inject GNSS position/velocity bias, outages and link faults independently. A valid signature, low covariance or NIS PASS cannot certify true position. Keep false PASS and monitor-unavailable intervals in evaluation.

### Readiness after recovery

- Application-only restart with an uninterrupted compatible producer: keep its estimator state; obtain current output and bind it to the new application session. No imposed filter reset or arbitrary warm-up.
- Producer restart, changed frame/configuration or unproven history continuity: invalidate dependent evidence. Initialization/reacquisition follows the specified model, not a fixed delay chosen to favor P.
- Distinct vehicles can have different current covariance, GNSS availability and compatible history. These may support different readiness projections, but the model must demonstrate that difference. Include equal-history/equal-readiness controls.
- Projections use present observations and declared uncertainty/failure envelopes. Hidden future faults are evaluator inputs only. Unknown forecasts cannot be treated as guaranteed capacity.

Parameters still requiring evidence are sensor sampling/noise/bias assumptions, clock mapping and age bounds, role error/age requirements, monitor calibration and initialization. Begin with explicitly synthetic development configurations and sensitivity checks; no number is authorized as a real UAV safety threshold here.

## 3. Mission, software and policy contract

Use six vehicles, at most one activation at once, and a common observation/update opportunity trace. During a ground maintenance phase airborne search demand can be zero. In a declared later search window the mission requires `d(t)` units of one mutually exclusive airborne search role. Grounded/recovering vehicles contribute zero airborne capacity. A second role may be added only with a real mission need and its own prerequisites; it must not pad search coverage.

For each granted role, log vehicle/session, release identity, current authorization context, producer/boot/configuration/frame, original sample time and clock domain, validity deadline, monitor result, uncertainty appraisal and operational state. Revocation, session/dependency changes and expiry invalidate the affected grants. A prediction never issues a grant.

Use one shared compatibility table and explicit current-authorized fallback options. A floor increase must not leave only a prohibited retained image as a claimed recovery path. Missing complete bytes preserve the authorized active image; failed activation permits only current authorized, verified, compatible fallback followed by health/context checks. If none is usable, isolate and retain the unmet mission demand. Persisting these decisions safely through power loss is a later implementation task, not a completed research result.

Freeze these policy definitions for the first comparison:

1. **Static-order context:** fixed vehicle order and concurrency cap, with all common gates.
2. **Nominal:** rank feasible actions using successful-transition role projections; when failure occurs, apply the common actual recovery/reappraisal rules.
3. **Generic contingency-aware:** enumerate feasible defer/one-vehicle activation actions and the same declared branch envelopes; use nonanticipative recourse and rank by the same mission objective, update progress and frozen vehicle-ID tie break. A failed mission-demand constraint cannot authorize an unsafe role. If all actions are inadequate, record infeasibility and curtail service according to the declared priorities.
4. **P, conditional:** include only after specifying a decision rule that differs from item 3. If it is the same search/rule, there are three policies, not an invented fourth method.

Give every policy the same observations, recovery options, ground/launch costs, branch predictions and computational budget. They may choose differently how to use available evidence, but no policy receives future labels. These are project comparators, not claimed reproductions of Dong, RASUES, NeRTA or a published MRTA algorithm.

## 4. Three manually checked designed cases

The quantities below are small accounting fixtures chosen for hand inspection, not physical timings, model calibration or recorded runs. Use common abstract time units until justified parameters are selected. A six-vehicle system may include grounded/ineligible members; do not count them toward airborne demand.

| Case | Shared supplied conditions | Required reasoning and check |
| --- | --- | --- |
| Clean | Valid candidate, active and retained images; known continuing producer; activation and health succeed while landed/disarmed; later fresh navigation and departure satisfy the role | Old-session grants end at activation. Current producer state can be reused without reset, but a new role grant needs current context and operational eligibility. Clean nominal/contingency equivalence is expected where choices are otherwise identical. |
| Joint fault | Partial transfer first, then complete verified staging; activation later fails; fallback is authorized; producer continues but only an old inner navigation sample is initially delivered | Partial bytes never activate. A healthy fallback does not refresh the sample. Defer the age-dependent role until a current valid sample is appraised. If a hidden navigation bias later yields a false PASS, any physically invalid grant is an unsafe grant even though the policy passed its observed checks. No claimed detector success follows from this trace. |
| Infeasible capacity | Search demand is two during `[0,10)`; only one vehicle is physically eligible and granted throughout; another image is prohibited; remaining members cannot perform this role | Delivered true capacity is one; deficit is `(2-1)*10 = 10` role-time units and demanded service is `2*10 = 20`. Normalized shortfall is `0.5`. Keep the prohibited vehicle excluded. Mission infeasibility is a result to report, not permission to bypass authorization. |

These hand checks use the declared transitions/accounting, not an executed state machine or a team walkthrough. The U/V candidate example has an additional equality test: with the same recovery-readiness branches, generic contingency-aware planning may choose exactly what P chooses. Also test the case where a continuing buffered producer removes the assumed U/V asymmetry.

## 5. Independent outcomes and worked accounting

Primary outcome: **normalized mission-capability shortfall** over a common fixed mission horizon. For role `r`, let `d_r(t)` be required capacity and `c_r(t)` the number of actual assignments with independently true eligibility, capped at demand for delivered service. Compute:

```text
D_r = integral max(0, d_r(t) - c_r(t)) dt
N_r = integral d_r(t) dt
shortfall_r = D_r / N_r, if N_r > 0; otherwise undefined/not applicable
```

Report each role separately; do not cancel one capability's loss with excess unrelated capacity. An invalid grant contributes zero delivered service and is also a violation. Never change the horizon to drop failed cases.

For the designed infeasible trace above, `D=10`, `N=20`, shortfall `0.5`. If the same one-unit shortfall lasts only `[0,4)` and valid capacity is two for `[4,10)`, `D=4`, `N=20`, shortfall `0.2`. The paired difference is `0.3`; it is arithmetic, not a policy benefit or experimental effect size.

Secondary outcomes and denominators:

- **Unsafe grants:** count role-grant events violating independent software/navigation/operational requirements at issuance, divided by all grant events for the matching role. If no grants occur, the rate is undefined; retain numerator and denominator. Also report invalid granted duration after issuance until withdrawal/expiry, so missing invalidations are visible.
- **Eligible-service delay:** from a frozen reconnect/request origin to first sustained physically eligible service in the requested role. A premature unsafe grant is not a success. Keep every scheduled episode; administrative horizon censoring differs from terminal isolation or impossible service. Report competing failure fractions rather than averaging only successful episodes.
- **Refusal/exclusion:** distinguish rejection for observed gates, genuinely eligible but unserved opportunities and mission-driven nonassignment. A correct lack-of-demand decision is not a false refusal. Report pending and missed windows separately, with a common initially eligible cohort.
- **Recovery:** successful authorized healthy recovery divided by activation-failure episodes offering an actually usable authorized fallback. Separately report no-fallback failures, attempted fallback failures and censored attempts. Do not omit no-fallback episodes from overall mission outcomes.
- **Update progress/cost:** completions by the common horizon, action count, interruption, bytes and measured verification cost where actually instrumented. Always-defer must not appear successful from low violation counts alone.

Example grant accounting: 10 grants including two physically invalid grants gives `2/10`; a further denied request is not added to that denominator. Report its exclusion reason separately. A zero-grant run has no estimated grant rate but remains in mission/delay outcomes.

## 6. Scenario split and inference boundary

Reuse R11's design: first validate S01/S06/S10/S11/S12/S14/S15; then the matched pilot cells clean `000`, navigation `100`, link-plus-activation `011` and joint `111`. Activation failure is conditional on a policy actually taking the affected action; do not force every policy to realize the same action. Share exogenous opportunities, not counterfactual observations.

The grouped contrast `Y111 - Y100 - Y011 + Y000` tests navigation versus the grouped link/activation condition only. It cannot identify a full three-factor interaction. Expand to eight cells only if the final question needs it and the pilot supports feasibility.

Keep hand traces and development/calibration scenarios out of confirmatory evaluation. Pair common exogenous seeds across methods and keep policy-internal randomness separate. Freeze scenario generators, revisions, configuration, role/monitor thresholds, horizons, timeouts and analysis before held-out runs. Resample paired differences at independent mission level, not correlated sensor samples.

No practical effect margin, final run count or risk tolerance is justified yet. Use development data and an actual advisor-approved claim to choose them before confirmation; record that gate explicitly. Do not treat an arbitrary 30 seeds as a power guarantee or pick a favorable threshold from final results. Report interval coverage, estimator consistency, false PASS, UNKNOWN duration, failure/censoring and architecture-continuity sensitivity.

## 7. Exact review requests

| Owner | Review the existing concrete artifact | Acceptance to record |
| --- | --- | --- |
| Samet Ünsal | R07 technical review; section 3 and D01 authorization/active/retained paths; cases in section 4 | Accept or identify a specific source/logic correction; state which persistence/interlock assumptions are modeled |
| Ceren Tolunay | Section 2 model/noise units/monitor ordering, continuing-producer and restart branches, independent true eligibility | Accept this bounded development model or supply one corrected model; explain whether U/V readiness differences survive retained history. Do not certify physical safety from NIS |
| Halil Abacı | Sections 3-6 mission demand, generic comparator, nonanticipation, manual accounting, denominators and staged design | Accept or correct the contract; preserve equality/negative cases and choose an outcome tied to the accepted question |
| Team/advisor | ADR 0005 question and C1/C3 versus conditional C2 | Record the real contribution/scope decision in #11; no generated text substitutes for that conversation |

Authored material is now concrete enough for review. #12/#13 remain open until the specified cross-review and selected-scope requirements are actually satisfied. Sensor calibration, simulator implementation and confirmatory results are later tasks, not fictitiously completed here.
