# D01 GNSS/IMU navigation model review

**Working draft 0.1 · 12 December 2026 · [Issue #12](https://github.com/mathissdupont/swarm-rejoin/issues/12)**

**Recommendation — retain the six-state model for synthetic development, subject to the frame and timing conditions below.** The proposed matrices are consistent with one discrete model. They do not establish calibrated uncertainty, safe flight, or a difference in U/V readiness. Ceren Tolunay's decision and another author's review remain pending.

Scope: [protocol §2](Research_Protocol_2026-12-02.md), [D01 v0.1](../../docs/14-recovery-and-role-contract.md) and [R03](R03_GNSS_IMU_Integrity_Research_Report.md), reviewed against revision `41e86bb`. This document records a mathematical review and a test plan. No simulation results are reported.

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

## 5. Remaining D01 work

These are review questions and planned evidence. None is a completed experiment.

- [ ] **Monitor.** Compute innovation before correction. Define PASS, ALERT and UNKNOWN, calibration targets and handling of missing components. Compare clean coverage with independent truth. A PASS cannot certify position.
- [ ] **Restart.** Contrast an uninterrupted compatible estimator with producer reboot or unknown continuity. Track estimate, covariance, calibration, clock mapping and monitor history separately.
- [ ] **Buffered history.** Verify producer boot, frame, configuration, sample order and original timestamps. Avoid replaying measurements already incorporated in a checkpoint. Preserve evidence age.
- [ ] **U/V.** Revisit the [worked example](Originality_Assessment_2026-11-27.md). Compare elapsed time from the same recovery event to first sustained role eligibility under a predeclared rule. Report navigation readiness separately from software and mission gates. Include equal histories and uninterrupted buffering. Retain zero differences and unrecovered cases.
- [ ] **Independent traces.** Log true horizontal error, estimated uncertainty, original evidence age, monitor outcome, true role eligibility and granted role. Distinguish a false grant from a service shortfall. Review clean, joint-fault and infeasible-capacity cases with all three contributors.
- [ ] **Decision record.** Record the actual author decision, peer feedback, outstanding assumptions and any agreed protocol edits. Keep #12 open until the joint review is complete.

## 6. Source notes

Consulted 2026-12-12. These are targeted reading notes for this draft. No new full-text archive or completed systematic inclusion review is claimed. Redistribution rights and archival intake remain to be checked before formal inclusion.

1. [Kok, Hol and Schön, *Using Inertial Sensors for Position and Orientation Estimation*](https://arxiv.org/pdf/1704.06053#page=25). Selected section 3.4.2, equations 3.46–3.47 and surrounding text. Supports the specific-force model, Gaussian approximation and constant or random-walk bias choices.
2. [ETH Zürich ASL, *IMU Noise Model*](https://github.com/ethz-asl/kalibr/wiki/IMU-Noise-Model). Technical documentation, selected white-noise and bias discretization sections. Used for scaling conventions only.
3. [*Performance Analysis of Constrained Loosely Coupled GPS/INS Integration Solutions*](https://www.mdpi.com/1424-8220/12/11/15983). Selected equations 20–22. Precedent for a diagonal measurement covariance with distinct component variances.
4. [*Time Correlation in GNSS Positioning over Short Baselines*](https://doi.org/10.1061/%28ASCE%29SU.1943-5428.0000057). Abstract excerpt only. Motivation for a temporal control. No UAV-specific error magnitude or correlation time inferred.
