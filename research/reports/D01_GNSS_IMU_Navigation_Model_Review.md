# D01 GNSS/IMU navigation model review

**Working draft 0.7 · 12 December 2026 · [Issue #12](https://github.com/mathissdupont/swarm-rejoin/issues/12)**

**Recommendation — retain the six-state model for synthetic development, subject to the frame and timing conditions below.** The proposed matrices are consistent with one discrete model. They do not establish calibrated uncertainty, safe flight, or a difference in U/V readiness. Ceren Tolunay's decision and another author's review remain pending.

Scope: [protocol §2](Research_Protocol_2026-12-02.md), [D01 v0.1](../../docs/14-recovery-and-role-contract.md) and [R03](R03_GNSS_IMU_Integrity_Research_Report.md), reviewed against revision `41e86bb`. This document records a mathematical review and a test plan. Sections 8–9 report synthetic development checks.

## 1. What to keep and what to clarify

| Assumption | Recommendation | Consequence for the experiment |
|---|---|---|
| Planar motion | Keep for horizontal roles | Exclude altitude and attitude-dependent eligibility claims. |
| Known orientation | Keep conditionally | Use gravity-compensated horizontal acceleration in a fixed local frame. Record the origin, axes and frame identity. |
| Bias coordinates | Clarify before implementation | Define bias as an effective navigation-frame error for the baseline. A constant body-fixed bias generally rotates in navigation coordinates. |
| Loose coupling | Keep | Consume receiver position and velocity. Raw observations and RF effects are outside scope. |
| Independent, equal-axis noise | Keep as a baseline | Compare with unequal variances, contemporaneous correlation and time correlation separately. |
| Bias random walk | Keep for development | Declare initial bias uncertainty separately from drift intensity. Compare with constant bias. |

**Proposed wording for §2.** Use a fixed local east–north frame. The input is the horizontal component of measured specific force after known rotation into that frame and gravity compensation. The two bias states represent effective errors in this frame. For a turning vehicle with a persistent body-frame bias, either transform the bias contribution using known attitude or restrict claims to the effective-error model. Known orientation alone does not make a body-fixed bias constant in world coordinates.

## 2. State, timing and units

| Quantity | Meaning | Unit |
|---|---|---|
| p, v, b | Two horizontal components each, ordered x then y | m, m/s, m/s² |
| a_m, σ_a | Measured input and per-sample acceleration noise standard deviation | m/s² |
| σ_b | Bias random-walk intensity | (m/s²)/√s |
| σ_p, σ_v | GNSS position and velocity standard deviations | m, m/s |
| Δt | Elapsed time between propagation epochs | s |

Use positive elapsed sample time in a common clock domain. Hold the input constant over each interval. Recompute the transition and noise mapping for that interval. A gap does not justify reusing stale acceleration indefinitely. Define a maximum supported gap and a delayed-sample policy before trials. Apply each new GNSS observation once at its measurement epoch. Do not count repeated receipt as new evidence.

The earlier 100 Hz IMU and 10 Hz GNSS example illustrates scheduling only. No rate, noise value, role limit or warm-up time has been selected. Record the sensor bandwidth and sampling convention before converting a noise density. A change in delivery latency alone does not change the sensor bandwidth.

## 3. Algebraic check

Let I be the 2×2 identity, h = Δt and x = [p, v, b]ᵀ in two-component blocks. With a_m = a_true + b + n, the predicted means are

```text
p⁻ = p + h v + ½ h² (a_m − b)
v⁻ = v + h (a_m − b)
b⁻ = b
```

The true bias receives a zero-mean increment at the end of the interval. The mean stays unchanged while its uncertainty grows.

| Matrix | Shape | Check against the protocol |
|---|---|---|
| F | 6×6 | Block rows [I, hI, −½h²I], [0, I, −hI], [0, 0, I] subtract the estimated bias. |
| B | 6×2 | [½h²I, hI, 0]ᵀ maps acceleration to metres and m/s. |
| G | 6×4 | Block rows [−½h²I, 0], [−hI, 0], [0, I] map input noise and the end-step bias increment. |
| Q | 6×6 | G diag(σ_a² I, σ_b² h I) Gᵀ is positive semidefinite for nonnegative variances. |
| H | 4×6 | [I₄, 0] selects position and velocity. A position-only observation needs a reduced measurement model. |
| R | 4×4 | diag(σ_p² I, σ_v² I) has position variances in m² and velocity variances in m²/s². |

**Independent cross-check.** Multiplication gives the following per-axis process covariance in [p, v, b] order.

```text
Q_axis = [ σ_a² h⁴/4   σ_a² h³/2   0       ]
         [ σ_a² h³/2   σ_a² h²     0       ]
         [ 0           0           σ_b² h  ]
```

The position–velocity term is positive because both errors share the same input noise. Its unit is m²/s. Zero bias cross-terms here follow from end-step injection. They need not vanish in the propagated state covariance F P Fᵀ + Q. A continuous within-step bias diffusion model would require a different discretization.

## 4. Noise assumptions and evidence

- **Accelerometer.** A zero-mean Gaussian residual and slowly changing bias are defensible starting assumptions [1]. Diagonal covariance does not imply equal variances. The standard deviation of the bias increment is σ_b √h [2]. Over N independent equal steps, accumulated bias variance is N σ_b² h, a useful fixed-duration check.
- **Sampling.** The protocol uses an already discrete σ_a. Under the ideal filtering convention in [2], density divided by √h gives the sample standard deviation. Do not apply this conversion again to a discrete value or assume it holds for arbitrary subsampling.
- **GNSS.** A published loose-coupling example uses diagonal R with separate component variances [3]. This supports a modeling choice, not empirical independence for our receiver. R describes one epoch. Cross-time dependence is a separate question [4]. A diagonal R alone cannot establish temporal whiteness.

### Proposed controls

Keep the trajectory, observation schedule and paired random seeds fixed across comparisons. Change one factor at a time. Record the generating covariance separately from the filter assumption.

| Control | Change from baseline | What to compare |
|---|---|---|
| Unequal axes | Vary one axis variance | Per-axis error and uncertainty coverage |
| Same-epoch dependence | Add a position–velocity covariance ρ σ_p σ_v on one axis with absolute ρ below one | Matched versus diagonal filter R |
| Temporal dependence | Use correlated residuals with unchanged marginal variance | Innovation autocorrelation, false PASS intervals and readiness time |
| Bias persistence | Compare zero drift intensity with nonzero drift at equal initial uncertainty | Error growth during GNSS gaps and after restart |

Log configuration, seed, revision, environment and independent truth. Choose parameters on development traces, document their origin and freeze them before held-out evaluation.

## 5. Navigation monitor and NIS review

**Proposed rule.** Check each usable GNSS observation against the prediction at its original epoch before applying that observation. PASS describes measurement consistency only. The role decision separately checks uncertainty, evidence age, continuity and the remaining D01 conditions.

### Why the order matters

For a prior estimate x⁻ and covariance P⁻, compute

```text
r = z − H x⁻
S = H P⁻ Hᵀ + R
solve S y = r
NIS = rᵀ y
```

H selects the two positions and two velocities. S combines their predicted uncertainty with independent current measurement noise. Use a positive-definite solve and validate the inputs and result. Keep the prior untouched until the verdict. After a correction with gain K, the residual for the same observation becomes (I − HK)r. Testing that residual against the original S would reuse the measurement and change the reference distribution.

**Hand check, not a run.** In one dimension a 5 m difference gives NIS 25 for S = 1 m² and NIS 1 for S = 25 m². Thus a small score can coexist with uncertainty too large for a role. For the four-component example, r = [3 m, −2 m, 0.2 m/s, −0.1 m/s] and diagonal S with entries [4, 4, 0.04, 0.04] in the corresponding squared units give NIS = 2.25 + 1 + 1 + 0.25 = 4.5.

### Threshold and false alarms

Under the clean, correctly specified linear Gaussian model, whitening the zero-mean innovation with nonsingular S gives m independent standard normal components. Their squared norm follows χ² with m degrees of freedom [5]. Use the upper quantile γ = χ²ₘ(1 − α), where α targets false alarms per eligible test. The full observation has m = 4, even though the state has six components. A supported position-only mode needs reduced z, H and R and m = 2. Otherwise treat incomplete observations as UNKNOWN.

| Candidate α | Upper threshold for m = 4 [6] | Expected exceedances per 600 clean tests |
|---|---:|---:|
| 0.05 | 9.488 | 30 |
| 0.01 | 13.277 | 6 |
| 0.001 | 18.467 | 0.6 |

These are theoretical counts (600α), not measured interruptions. At an illustrative 10 Hz, 600 tests span one minute. **13.277 is a development example only.** Set a false-alarm objective before selecting a threshold. Check empirical clean coverage, including post-reset intervals, because gating changes subsequent predictions. Report unavailable intervals separately. Freeze the threshold and recovery rule before held-out evaluation.

### Proposed verdicts and actions

| Verdict | Condition | Action |
|---|---|---|
| PASS | Valid, timely evidence and finite NIS ≤ γ | Apply one correction with a numerically stable covariance update. Recheck role conditions. |
| ALERT | Valid test and NIS > γ | Reject this correction. Log the inconsistency without attributing its cause. |
| UNKNOWN | Expected observation overdue, untrusted time or incompatible context, uninitialized prediction, unsupported missing fields or invalid solve | Skip correction. Record the reason and reacquire missing evidence. |

Between scheduled observations, do not issue a new verdict merely because an IMU sample arrived. Continue aging the original evidence. After ALERT or UNKNOWN propagate only a valid prior, account for accumulated uncertainty and withhold any role whose required evidence is unavailable. Without a valid prior, reinitialize. A new PASS does not automatically reinstate an expired grant.

### What a single test can miss

| Case | Interpretation and evaluation |
|---|---|
| Abrupt offset | May raise NIS. Detection depends on magnitude relative to S. Measure misses and delay. |
| Gradual drift | Successive accepted corrections can move the estimate with the observations. Compare against independent truth. |
| Shared error | A 145 m prediction and 147 m observation differ by only 2 m even when truth is 100 m. Log false PASS intervals. |
| Large predicted uncertainty | A large S can suppress the score. Enforce a separate role uncertainty limit. |
| Stale or repeated sample | Numerical agreement cannot establish age. Check original timestamps and continuity before the test. |

Track clean ALERTs per valid clean test, UNKNOWN duration, fault detection and misses, detection delay, true role eligibility, time to readiness and service lost. Separate measurement alarms from role interruptions. Define the observation deadline, recovery after ALERT, any consecutive-PASS requirement and false-PASS truth criterion before experiments. No physical safety conclusion follows from a PASS.

## 6. Navigation evidence after restart

**Proposed decision.** Identify which component restarted before choosing an initialization path. Under D01 the previous application grant expires on application restart. A current navigation assessment and a fresh role grant are separate decisions.

| Evidence | Application restarts, compatible producer continues | Producer restarts or continuity is unknown |
|---|---|---|
| Position, velocity and full covariance | Request the live estimate and covariance at the same epoch. Do not overwrite them with the application's cache. | Treat a verified checkpoint as a candidate prior only. Otherwise initialize from current observations with justified uncertainty. |
| Estimated bias | Keep the live estimate and its uncertainty if the sensor and frame still match. | Reassess sensor identity, frame, elapsed time and any power-cycle offset. Reinitialize if the old bias model no longer applies. |
| Stored calibration | Check device, axes, units, configuration and calibration revision. | Compatible coefficients may survive. Avoid applying a stored offset twice when loading a residual bias. |
| History and monitor | Retain only proven continuous producer history. Rebuild lost application-owned history as needed. | Re-establish the clock mapping and monitor context. An old PASS cannot establish current consistency. |

### Hand trace and checkpoint rule

Suppose the last saved estimate used a sample at t = 10 s and the application returns at t = 15 s, in a common clock domain. With a continuing producer and a usable sample at 14.9 s, sample age is 0.1 s. With only the saved sample it is 5 s, even if the file was read at 15 s. If clock mapping is lost, age is unknown. These are illustrative ages, not measured recovery times.

Bind a checkpoint to producer and boot provenance, sensor, frame, reset generation, configuration, calibration, model version, original epoch and last processed sample. Verify integrity, freshness and state/covariance consistency. For a supported gap with complete compatible inputs, propagate the state and full covariance together, step by step, using P⁻ = F P Fᵀ + Q. Apply eligible observations once in time order. Under the unchanged random-walk model the bias variance increment over a gap T without corrections is σ_b² T per axis. This does not model an abrupt bias change at power-up. Missing IMU input needs a separately justified gap model or reinitialization. Never silently assume zero acceleration.

### Proposed readiness rule

For a role requiring monitored GNSS, record the first epoch when all of the following hold together, or report no recovery within the observation window.

1. The new session is bound to a compatible current producer, with trusted time mapping and a valid initialization or continuity path.
2. The original evidence age and horizontal uncertainty satisfy predeclared role limits. A candidate uncertainty metric is the square root of the largest eigenvalue of the horizontal position covariance, in metres. This is a directional standard deviation, not a guaranteed error bound.
3. The required monitor history is available and current under the frozen recovery rule. A single archived PASS is insufficient.

Measure latency from the same declared recovery event. A continuing producer incurs no artificial wait. Unknown required evidence blocks the affected role. Software authorization, operational checks and a fresh grant still apply. The limits, allowed gap, persistence rule and empirical coverage remain open.

**Evidence boundary.** [7] motivates accounting for observation gaps. [8–9] illustrate available metadata. The checkpoint checks and readiness rule above are project proposals. No source establishes safe restoration of this estimator or a U/V difference.

## 7. Retained history and buffered measurements

**Finding.** Saving the estimate preserves a starting point. A separate recorder that survives the outage can preserve the intervening observations. Neither guarantees earlier role eligibility. Compare the following branches at the same recovery event and keep the live-producer case as a control.

| Available evidence | Action after restart | What can delay readiness |
|---|---|---|
| No usable record | Initialize from fresh observations and a justified prior | Initialization, uncertainty and monitor history |
| Verified checkpoint only | Restore the paired estimate and covariance at their original epoch under §6 | Unobserved motion. Without an adequate gap model, reinitialize. |
| Checkpoint plus IMU | Propagate each supported interval and covariance | Drift and age of the last independent position observation |
| Checkpoint plus IMU and GNSS | Replay eligible events in original order, including each pre-update decision | Backlog, rejected observations and current role limits |
| Compatible live producer | Read current output and bind it to the new session | Current evidence and role checks. Do not rewind a live estimator merely because the application restarted. |

### Replay contract

1. Validate the checkpoint under §6. Keep per-stream sequence boundaries, original sample times, clock mapping, filter configuration and required monitor state. A recorder in the failed process cannot be assumed to have captured the gap.
2. Check for missing intervals, duplicates, time resets and buffer overflow. Split at incompatible calibration or frame changes. If the missing interval has no justified model, stop that replay path and reacquire. If only GNSS is missing, valid IMU propagation can continue while GNSS evidence ages.
3. Start just after the last incorporated event. Merge buffered and incoming records exactly once. For simultaneous samples use the uninterrupted run's order: propagate to the epoch, test GNSS against the prior, then correct only on PASS. Preserve historical decisions for audit. Never issue retroactive role grants.
4. Compare reconstructed state, covariance and verdicts with a continuous reference at matching epochs. At the actual decision time, recompute evidence age from the original samples. A recent IMU timestamp cannot refresh an older GNSS fix.

### Reproducible arithmetic checks

**Motion only.** Start at rest at position zero. Use 500 intervals of 0.01 s with acceleration 1 m/s² for intervals 1–200 and zero thereafter. Applying §3 with zero bias and noise gives 2 m and 2 m/s after two seconds, then 8 m and 2 m/s at five seconds. Splitting the exact-rational recurrence after interval 100 and resuming with intervals 101–500 gives the same endpoint. This checks indexing and motion only. It does not validate covariance, GNSS gating, storage integrity or role eligibility.

**Backlog only.** For B queued propagation steps, incoming rate λ and total processing rate μ, ideal time to drain the queue is B/(μ − λ) when μ > λ. Assume constant rates, no drops and negligible startup cost. With B = 500 and λ = 100 steps/s, μ = 600 gives 1 s while μ = 150 gives 10 s. At μ ≤ λ the queue cannot drain under these assumptions. These synthetic rates are not benchmarks. A role allowing bounded lag might qualify before full catch-up.

### Comparison for the U/V review

Measure elapsed wall time from the common event to the first qualifying decision under §6, including startup and replay. Record backlog, oldest missing interval, last accepted GNSS age, uncertainty, monitor status and time to first valid role grant separately. Hold the trajectory, sensor stream, fault schedule and role constraints fixed. Include duplicate, missing and stale records, clock reset, overflow and equal live histories. Retain faster, equal, slower and unrecovered outcomes. Reprocessing prior observations has precedents [10–11]. Restart trust and readiness remain project-specific hypotheses.

## 8. U/V readiness comparison

**Conditional result.** In the [worked example](Originality_Assessment_2026-11-27.md), U and V are two grounded vehicles competing for one update slot. Both have to supply precision search P by dispatch D. The same fallback can leave U late and V on time **if** the application loses required monitor history and U receives observations less frequently. A restart alone gives no reason to prefer V.

### Common rule and event timeline

- Compare separate runs updating U or V. The unchanged peer stays qualified. Software fallback, health and session binding complete at t = 0, just before a scheduled observation. Both estimators continue. Successful activation is assumed to preserve compatible history, as does deferral. Loss on fallback is a test condition only. If successful activation loses it too, reassess the success branch.
- Assume known schedules of one GNSS fix every 2 s for U and every 1 s for V. Both have a fix at zero. These are synthetic schedules, not measured facts about the vehicles. No future fault labels enter the decision.
- Require three consecutive scheduled PASS results, evidence age ≤ 2 s and horizontal standard deviation ≤ 2 m. Three tests represent a proposed persistence check, not a calibrated safety threshold. Two seconds accommodates the slower cadence. The loose uncertainty limit isolates history effects. Vary the count below.
- Record first qualifying time and check persistence through 8 s. The code reports the start of the final uninterrupted qualifying interval for retrospective verification. No future samples are used to grant a role. Reserve 1 s after readiness for dispatch, with D = 4 s inclusive. This gives a 3 s navigation budget chosen to expose the branch boundary. Other operational conditions and flight transition are assumed feasible, not simulated.

| Fallback history | U ready | V ready | U / V completion including dispatch | P capacity by D if updating U / V |
|---|---:|---:|---:|---:|
| Lost on both respective fallback paths | 4 s | 2 s | 5 / 3 s | 1 / 2 |
| Live compatible history | 0 s | 0 s | 1 / 1 s | 2 / 2 |
| Verified history released after an assumed 0.5 s | 0.5 s | 0.5 s | 1.5 / 1.5 s | 2 / 2 |

U collects post-restart passes at 0, 2 and 4 s. V collects them at 0, 1 and 2 s. Both producer histories already contain enough observations when retained. The release delay models availability of reconstructed monitor history only. Buffer I/O and reconstruction are not benchmarked.

### What changes the decision?

For n passes starting at zero with period T, the history-only delay is (n − 1)T if other gates hold. For n = 1, 2, 3, 4 the measured synthetic U/V pairs in seconds are (0,0), (2,1), (4,2), (6,3). Equal periods give equal readiness. Swapping periods swaps the lag. With three passes, only V meets a navigation budget from 2 s inclusive to 4 s exclusive. Below 2 s neither fallback qualifies. At 4 s or above both do. A delay difference need not change the decision.

Under the stated mandatory gates, defer if neither fallback meets demand and deferral remains authorized. Prefer V if only its branch meets demand. If both qualify, the original higher success value favors U, all else equal. A generic planner given the same branches can reach the same decision. No superiority claim follows. Real schedules, history ownership, allowable retention, dispatch cost and the persistence rule still require evidence.

### Reproducible deterministic check

Run the following block with Python 3.12.16 and NumPy 2.3.5. Base model revision `41e86bb`, review v0.5. No random draws or seed. Independent stationary truth is zero on both axes, with zero input and exact observations. Nominal nonzero filter covariances exercise propagation and correction. All innovations are zero by construction. This tests timing, not detection or calibration. Each column of X is one axis [position, velocity, bias]. Time advances in 0.1 s ticks from −6 s. Values use §2 units.

```python
import numpy as np

def ready(period, history, required=3):
    # Two independent axes with identical per-axis covariance.
    h = 0.1
    F = np.array([[1,h,-h*h/2],[0,1,-h],[0,0,1]])
    G = np.array([[-h*h/2,0],[-h,0],[0,1]])
    Q = G @ np.diag([0.1**2,0.01**2*h]) @ G.T
    H = np.eye(3)[:2]
    R = np.diag([1.,0.2**2])
    P = np.diag([1.,0.04,0.01])
    X = np.zeros((3,2))
    J = np.eye(3)
    passes, last, start = 0, -1000, None
    for i in range(-60,81):
        if i == 0 and history == "lost":
            passes = 0
        if i > -60:
            X = F @ X
            P = F @ P @ F.T + Q
        if i % (10*period) == 0:
            r = np.zeros((2,2)) - H @ X
            S = H @ P @ H.T + R
            nis = np.sum(r * np.linalg.solve(S,r))
            assert nis <= 13.277  # fixture has no injected errors
            K = np.linalg.solve(S,H @ P).T
            X += K @ r
            A = J - K @ H
            P = A @ P @ A.T + K @ R @ K.T
            passes, last = passes+1, i
        if i >= 0:
            ok = passes >= required and i-last <= 20 and P[0,0] <= 4
            if history == "replay" and i < 5:
                ok = False  # verified history available at 0.5 s
            if not ok:
                start = None
            elif start is None:
                start = i/10
    return start

for mode in ("lost","live","replay"):
    print(mode, [ready(p,mode) for p in (2,1)])
for n in (1,2,3,4):
    print(n, [ready(p,"lost",n) for p in (2,1)])
```

## 9. Paired development traces

Run [d01_traces.py](../../experiments/d01_traces.py) with `python experiments/d01_traces.py` from the root. Each ignored run directory contains a trace, summary and manifest with hashes. Python 3.12.16, NumPy 2.3.5, Linux x86-64, clean local run, script SHA-256 `63b2f0548ecb6f93e736ddef69a668cbed920af5fbc18564cf385d96469da0d3`. A repeated run produced byte-identical trace CSV (SHA-256 `b657191a0a89e17c04288e4640a6cbae4da85e8a61cda65c6b5d66de6d6716f7`).

**Design.** Seeds 0–31 provide paired development cases, not a power calculation. Each seed uses a common smooth horizontal truth trajectory and noise stream across 4 conditions × 2 schedules × 2 histories. The filter sees only IMU and scheduled GNSS. Motion here exercises a navigation estimator in isolation, not a grounded update or flight authorization. From −6 s through 24 s use §8 cadence, gates and prior scales. Reset only the PASS streak at zero for lost history. For live history keep it. Sample at 10 Hz with discrete acceleration SD 0.1 m/s², initial bias SD 0.1 m/s² and random-walk intensity 0.01 (m/s²)/√s. GNSS SDs are 1 m and 0.2 m/s. These round scales preserve §8 and keep one-second drift small relative to position noise. No hardware calibration is implied.

From 0 inclusive to 8 s exclusive, compare clean observations, an 8 m x offset (eight position SDs), a 0.5 m/s x-error ramp (one SD per U interval), and absent GNSS. This spans four U and eight V opportunities. At 8 s nominal sampling resumes. Only an accepted fix refreshes age. Missing scheduled data yields UNKNOWN. Other ticks retain the verdict.

**Outcomes.** First readiness is the first online qualifying tick, not sustained readiness. Return is the first tick at or after 8 s satisfying both readiness and true horizontal error ≤ 2 m, timed from 8 s. Zero means both hold at that instant. Neither requires a prior loss. The independent 2 m tolerance deliberately tests whether a same-number standard deviation gate bounds error. It does not. False-ready counts seeds with any ready tick outside tolerance, not unsafe mission grants. RMSE pools horizontal errors at all ticks from 0 to 24 s. Times are medians among observed cases.

| Case | Vehicle | First ready, lost / live (s) | Return, lost (s) | False-ready runs, lost | RMSE (m) |
|---|---|---:|---:|---:|---:|
| Clean | U | 4 / 0 | 0 | 7/32 | 0.943 |
| Clean | V | 2 / 0 | 0 | 0/32 | 0.629 |
| Step | U | 12 / 12 | 4 | 4/32 | 8.276 |
| Step | V | 10 / 10 | 2 | 0/32 | 1.367 |
| Ramp | U | 4 / 0 | 0 | 17/32 | 1.196 |
| Ramp | V | 2 / 0 | 0 | 15/32 | 1.099 |
| Outage | U | 12 / 12 | 4 | 4/32 | 8.276 |
| Outage | V | 10 / 10 | 2 | 0/32 | 1.367 |

One U run in each step and outage condition remained unready at 24 s under both histories. All other first and return times were observed. Every scheduled step observation during the fault triggered ALERT. Outage produced UNKNOWN instead. Neither corrected the state, explaining identical error traces. For lost history, clean ALERT counts were 5/416 (U) and 4/800 (V) valid tests. These correlated samples do not establish calibration.

**Counterexample.** V, lost history, ramp, seed 0 at 7 s: NIS 6.914, PASS, age 0 s, estimated directional SD 0.413 m, true error 2.375 m. The navigation rule accepted a state outside tolerance. Retaining history can remove a startup delay without solving this error. Keep role thresholds provisional. Test independent trajectories and persistent recovery before any confirmatory claim.

## 10. Advisor discussion: when does readiness mislead?

**Recommendation.** Keep the six-state model as a development baseline. Preserve compatible history where justified. The timing advantage depends on observation cadence and continuity. Do not claim that earlier readiness implies correct position or that one vehicle is intrinsically preferable.

### Audit of false readiness

Using the §9 trace hash, select lost-history rows with ready = True. Count a violation when independently generated horizontal error exceeds 2 m. Each row is a 0.1 s sample, so adjacent rows can describe the same episode. Section 9 counts affected runs instead. Neither statistic counts actual mission grants.

| Condition | Violations / ready samples | At accepted fix (age zero) | During 0 ≤ t < 8 s |
|---|---:|---:|---:|
| Clean U | 61 / 6250 | 0 | 28 |
| Clean V | 0 / 7010 | 0 | 0 |
| Step U | 27 / 3549 | 0 | 0 |
| Step V | 0 / 4440 | 0 | 0 |
| Ramp U | 262 / 5850 | 6 | 203 |
| Ramp V | 273 / 6510 | 23 | 203 |
| Outage U | 27 / 3549 | 0 | 0 |
| Outage V | 0 / 4440 | 0 | 0 |

- **Between fixes.** All 61 clean U violations occur between observations, with 47 at age ≥ 1 s. The current directional standard deviation does not bound realized two-dimensional error. Compare equal schedules and evaluate empirical coverage before attributing the difference to cadence alone.
- **Gradual bias.** Even zero-age observations yield 29 violating samples across U and V. Estimated x exceeds true x in 260/262 U and 273/273 V ramp violations, consistent with the imposed positive offset. Freshness alone cannot resolve this failure.
- **Recovery.** Every step and outage violation occurs after the fault window. A first return metric may conceal later loss of eligibility. Report sustained recovery and subsequent violations alongside first return.

### Decisions requested before confirmation

1. Agree on the role's physical error tolerance, permitted false-ready exposure and service interruption budget. Define the uncertainty coverage target separately.
2. Choose whether to require sustained readiness and for how long. Compare availability costs with false-ready exposure on development data before freezing the rule.
3. Verify the ownership and survival of monitor history and justify the two schedules. Repeat with matched rates, independent trajectories and held-out seeds. Keep equal outcomes. Record another author's review before accepting the contract.

## 11. Remaining D01 work

These are review questions and planned evidence. Development traces do not establish mission-level results.

- [x] **Monitor design review.** Document the pre-update statistic, candidate quantiles, proposed verdicts and limitations in §5.
- [ ] **Monitor validation.** Set the alarm budget and recovery policy, calibrate on development traces and assess held-out coverage and false PASS against independent truth.
- [x] **Restart review.** Separate live continuity, conditional checkpoint reuse and reinitialization in §6.
- [ ] **Restart validation.** Test clock loss, changed calibration, incomplete history and role-specific recovery thresholds.
- [x] **Buffered history review.** Define retention branches, replay ordering and timing controls in §7.
- [ ] **Replay validation.** Compare uninterrupted and restored filter trajectories, including covariance, monitor state, age and wall-clock readiness.
- [x] **U/V conditional comparison.** Reproduce the deadline split and retained-history equality under §8 assumptions.
- [ ] **U/V external validity.** Test noisy and faulty traces, actual replay costs and justified operating limits before generalizing.
- [x] **Independent navigation traces.** See §9 for errors, age, uncertainty, monitor and eligibility.
- [ ] **Mission integration.** Log actual grants and independent role truth. Distinguish a false grant from a service shortfall. Review clean, joint-fault and infeasible-capacity cases with all three contributors.
- [ ] **Decision record.** Record the actual author decision, peer feedback, outstanding assumptions and any agreed protocol edits. Keep #12 open until the joint review is complete.

## 12. Source notes

Consulted 2026-12-12. These are targeted reading notes for this draft. No new full-text archive or completed systematic inclusion review is claimed. Redistribution rights and archival intake remain to be checked before formal inclusion.

1. [Kok, Hol and Schön, *Using Inertial Sensors for Position and Orientation Estimation*](https://arxiv.org/pdf/1704.06053#page=25). Selected section 3.4.2, equations 3.46–3.47 and surrounding text. Supports the specific-force model, Gaussian approximation and constant or random-walk bias choices.
2. [ETH Zürich ASL, *IMU Noise Model*](https://github.com/ethz-asl/kalibr/wiki/IMU-Noise-Model). Technical documentation, selected white-noise and bias discretization sections. Used for scaling conventions only.
3. [*Performance Analysis of Constrained Loosely Coupled GPS/INS Integration Solutions*](https://www.mdpi.com/1424-8220/12/11/15983). Selected equations 20–22. Precedent for a diagonal measurement covariance with distinct component variances.
4. [*Time Correlation in GNSS Positioning over Short Baselines*](https://doi.org/10.1061/%28ASCE%29SU.1943-5428.0000057). Abstract excerpt only. Motivation for a temporal control. No UAV-specific error magnitude or correlation time inferred.
5. [*Impact Assessment of GNSS Spoofing Attacks on INS/GNSS Integrated Navigation System*](https://www.mdpi.com/1424-8220/18/5/1433). Equation 20 and surrounding discussion. Supports the measurement dimension and nominal false-alarm approach.
6. [NIST/SEMATECH, *Critical Values of the Chi-Square Distribution*](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3674.htm). Upper-tail table, row 4. Source of rounded candidate quantiles only.
7. [Sinopoli et al., *Kalman Filtering With Intermittent Observations*](https://eceweb.ucsd.edu/~massimo/Papers_files/Kalman.pdf). Abstract and selected covariance passages. Observation loss only, not process restart.
8. [PX4, EstimatorSensorBias](https://docs.px4.io/v1.18/en/msg_docs/EstimatorSensorBias). Selected fields for accelerometer identity, body-frame bias, variance, validity and stability.
9. [PX4, VehicleLocalPosition](https://docs.px4.io/main/en/msg_docs/VehicleLocalPosition). Selected timestamp_sample field for original data timing.
10. [*Exploring the Exponentially Decaying Merit of an Out-of-Sequence Observation*](https://www.mdpi.com/1424-8220/18/6/1947). Selected discussion and conclusion on reprocessing newer observations as a reference for delayed observations.
11. [ROS robot_localization, state estimation nodes](https://raw.githubusercontent.com/cra-ros-pkg/robot_localization/rolling-devel/doc/state_estimation_nodes.rst). Selected smooth_lagged_data and history_length documentation. Technical precedent for reverting to an earlier state and reprocessing measurements.
