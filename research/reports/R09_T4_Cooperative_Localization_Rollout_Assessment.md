# R09 / T4 — Cooperative localization during rolling updates

- **Issue:** [#7 — T4 candidate](https://github.com/mathissdupont/swarm-rejoin/issues/7)
- **Prepared by:** Halil Abacı. **Proposed issue leads:** Halil Abacı and Ceren Tolunay.
- **Date and status:** 2026-12-01. Candidate assessment with a checked analytical trace. Independent team review is pending.

**Recommendation:** Keep T4 as a conditional research candidate. First preserve measurement and estimator services through process separation where feasible. Then ask whether choosing the next *eligible* update by its predicted effect on the remaining localization services improves outcomes over a fixed order and a communication-topology baseline. When all orders leave the same usable measurements and estimator inputs, localization outcomes can tie while ordering costs differ. This assessment follows the baseline topic and deployment policy in [the topic decision](../../docs/01-topic-decision.md).

## 1. Estimator, measurements, and observability

### Two-dimensional cooperative localization and relative measurement model

Proposal 2 adapts the planar motion and relative range/bearing model in [Yan, Jiang and Kia (2020), §II, equations (1)–(5)](https://arxiv.org/html/1912.04709) to the controlled UAV setting. The state and measurement model can be used with either candidate estimator. R09 adds local absolute position updates where a valid reference is available.

- **State and motion.** Start with `p_i = [x_i, y_i]` in a common metric planar frame for a controlled, nearly coplanar study. Propagate from measured planar velocity with known or independently estimated heading in that frame and declared process noise. Model independent absolute-position updates where a valid reference is available. Treat rejected or unavailable GNSS as a missing update. A shared GNSS bias belongs in a separate fault case. Companion estimates inform the study and role decisions. Flight control and its navigation estimator retain their ownership.
- **Relative measurement.** At one measurement epoch, `d = p_j - p_i`, `r = ||d||`, and `bearing = wrap(atan2(d_y, d_x) - heading_i)` with calibrated sensor extrinsics. Range is in m and bearing in rad. Their covariance entries use m², m·rad and rad². Require nonzero separation, valid sensor geometry, bounded time alignment and declared uncertainty. When transforming the observation to Cartesian coordinates, propagate the measurement uncertainty and any heading uncertainty used by the transformation. Start with simulated range and bearing. UWB range alone is insufficient for this model. A camera with calibrated bearing or a separate bearing source would need validation, including field of view, timing and altitude effects.
- **Availability.** Track the radio graph `G_comm` separately from the directed measurement graph `G_meas`. An edge `i observes j` exists only when `i` has a valid observation and the necessary, fresh belief from `j` is usable at the same epoch. Record physical observation availability, delivery, schema, freshness and geometry separately. When an edge disappears, skip that correction and propagate using local inputs. Record degraded service once the declared validity horizon expires.
- **Observability.** With independently known heading and a full range/bearing observation at nonzero separation, the pair determines a two-dimensional displacement at that epoch. An absolute observation at an anchored vertex removes the common translation for a component of such measurements when the measurement constraints span the component. A component without an absolute reference retains a two-dimensional translation ambiguity in this known-heading model. If common heading also has no independent reference, the solely relative model retains a global rotation ambiguity as in Huang et al., §4. For a particular vehicle, check the rank or conditioning of the measurement Jacobian over a declared window, with the chosen anchors and timing. Radio reachability and a small reported covariance establish neither rank nor low true error.

### Connectivity-dependent estimator selection

Proposal 6 compares the message delivery and state continuity each method needs under the service outages in §2. Proposal 9 selects **observer-only Discorrelated Minimum Variance (DMV)** for the first study.

| System condition | Implication for the estimator |
| --- | --- |
| All participants receive the required joint update messages and maintain compatible correlation state | IMDCL is an optional comparison under those conditions. It was the initial choice during the reading sessions. |
| Communication is intermittent and some observer–neighbor pairs can still exchange usable inputs | DMV can correct the observer's belief for those pairs. A missing or unusable input causes that correction to be skipped. |
| The localization process restarts | Both methods need valid state recovery or reinitialization before their output can qualify for dependent roles. An IMDCL recovery would also have to reconcile its shared correlation state. |

For the chosen DMV update, when observer `i` has a valid relative measurement to `j` and receives `j`'s compatible, time-aligned predicted mean and covariance, `i` corrects its own belief. The correction does not require a teamwide broadcast. The conservative covariance bound applies to unknown inter-vehicle state-error correlations under the first-order model. If reused heading or sensor inputs correlate the relative measurement error with prior state errors, model those terms before relying on the bound. Shared GNSS faults, invalid measurements and model mismatch still need independent evaluation. See [Zhu and Kia (2019), §§II–III, equations (6), (9), and (12)–(17)](https://arxiv.org/html/1904.13074).

All three rollout policies in §4 use the same DMV estimator. IMDCL is conditional follow-up work. The proposed study has no runtime switching between the methods and requires only one estimator. A server-assisted variant is a separate option if the architecture can support that dependency.

### Versioned data contract

| Message | Minimum fields and acceptance |
| --- | --- |
| Relative observation | Observer and target IDs, measurement ID, acquisition epoch, time domain, frame and calibration IDs, range in m, bearing in rad, measurement covariance and schema version. Verify provenance, integrity, freshness, geometry and deduplication. |
| Neighbor belief | Vehicle ID, producer session, epoch and time domain, frame, state layout, filter and schema versions, mean and covariance. Align to the observation time within a declared bound. Verify finite values, valid covariance, matching semantics and trusted source for the permitted use. |
| Release and role evidence | Release and artifact IDs, application instance and session, supported interface versions, local health and role eligibility. Verify each in its own context. Successfully authenticating any one message does not satisfy the remaining release or role conditions. |

## 2. Update downtime and mixed releases

Use the ground-only companion update boundary in [ADR 0002](../../docs/decisions/0002-update-mvp-requirements.md) and [ADR 0003](../../docs/decisions/0003-companion-deployment-and-ground-activation.md). Stage and verify while the old eligible service is available. Require an authorized signature, verified payload size and digest, target identity, compatibility, trusted freshness evidence and permitted security version before activation. Confirm a safe landed and disarmed state and maintain the activation interlock through health checks and any recovery. Reassign dependent duties, revoke old instance grants and drain the application. Activate the authorized release, check running-instance health, and separately check localization and role readiness before granting new duties. Reevaluate after success, an observed fault or any eligibility change. A rollback requires authorized fallback evidence and the same activation guard. Otherwise isolate the affected application from cooperative roles. Unaffected services can continue when they qualify independently.

For each duty, record the gap from when the old instance stops serving it to when an eligible replacement starts. Also record activation and health-check times on the updating vehicle. Separately timestamp unavailable measurement and belief paths, radio-path loss and time to acceptable localization. Compare an independent localization process with a service that depends on the application being updated. During handoff, grant producer authority to only one instance for the stream being handed over. Transfer estimator state only when version, frame, timestamps, sequence and covariance are compatible. Otherwise initialize from suitable independent evidence and withhold estimator-dependent duties from the new instance until it passes readiness checks. Persistent storage or a heartbeat alone cannot establish readiness.

### Directional release/interface and role matrix

`Y*` means eligible in the **four-vehicle example** after all guards for that cell. Outside the example, each unverified compatibility cell starts `Unknown` and the affected interoperation is deferred. A denied cell does not disable independently eligible local functions.

| Producer → consumer | Measurement / belief interface | Monitoring and data checking | Normal role restoration |
| --- | --- | --- | --- |
| v1 → v1 | `Y*` with schema `S1`, common frame/clock, units and fresh producer session | `Y*` for a healthy role-capable instance | `Y*` with current authorization and valid role evidence |
| v1 → v2 | `Y*` only if v2 can read v1 `S1` messages with the same semantics | `Y*` only if that direction's role contract is validated | `Y*` if the normal role's required interfaces and evidence qualify |
| v2 → v1 | `Y*` only if v2 still emits v1-compatible `S1` for v1 readers | `Y*` only if the reverse role contract is validated | `Y*` under the same role-specific checks in this direction |
| v2 → v2 | `Y*` with agreed `S1`, or a later schema explicitly validated at both ends | `Y*` with health, role capacity and session authorization | `Y*` after the new instance is healthy, compatible and fit for the role |
| Any → incompatible, stale or unknown peer/session | Deny the affected input. Mark the directed edge unavailable. | Deny the affected role interaction. Reassign if possible. | Withhold the affected role until its requirements pass. Apply the recovery policy if the application itself fails its checks. |

Roles in the trace are **ground monitoring** and **data checking**, with distinct eligible providers. A third role, **anchor-belief publication**, is supplied only by B and can pause in the main trace. A monitoring assignment, a localization input, a mission role grant and an authorized release have distinct qualification requirements. In the variant where fresh anchor publication is a hard service requirement, B is ineligible until a qualified replacement exists or the requirement is legitimately withdrawn from the workload.

## 3. Nearest work and transfer limits

The following are selected full-text readings checked on 2026-12-01. Archive and acquisition status are separate from reading depth. See the [search and screening log](../literature/search-log.md#r09--cooperative-localization-and-rolling-updates--2026-12-01).

| Primary source and passage | Direct evidence | Transfer to R09 and limits |
| --- | --- | --- |
| [Zhu and Kia (2019)](https://doi.org/10.1109/TRO.2019.2930404), [author text](https://arxiv.org/html/1904.13074), §§II–III, eqs. (9), (12)–(17) | Pairwise correction with unknown cross-covariances bounded by DMV. | Supplies the observer-only filter and trace calculation. Neither software rollout nor release compatibility is evaluated. |
| [Kia, Rounds and Martínez (2016)](https://doi.org/10.1109/MCS.2015.2512033), [author text](https://arxiv.org/pdf/1505.05908), Algorithm 2 and author PDF p. 22 | IMDCL distributes update variables to reproduce a centralized EKF under its delivery and state assumptions. Missed update messages affect shared intermediates. | Estimator alternative when delivery and state continuity are demonstrated. |
| [Kia et al. (2018)](https://doi.org/10.1109/TRO.2018.2830411), [author text](https://arxiv.org/pdf/1608.00609), §IV | Server-assisted propagation and opportunistic correction under unreliable communication. | Explicit alternative if a reliable enough server dependency can be justified. It addresses delivery, with a different architecture from observer-only DMV. |
| [Huang et al. (2011)](https://doi.org/10.1007/s10514-010-9207-y), [author text](https://people.csail.mit.edu/ghuang/paper/Huang2011AURO.pdf), §§3–4 and 6–7 | In the authors' relative model, filter linearization can introduce spurious observability. The paper evaluates consistency and actual error separately. | Justifies separating geometry, estimated uncertainty and measured error. The known-heading anchored model in §1 has different gauge assumptions. |
| [Yan, Jiang and Kia (2020)](https://doi.org/10.1109/LRA.2020.2969916), [author text](https://arxiv.org/html/1912.04709), §§II–III, equations (1)–(5), Algorithm 1 and Remark 2 | Defines a planar motion and relative measurement model. Algorithm 1 chooses relative measurements using local covariance and inter-vehicle cross-covariance terms from the authors' cooperative filter. | Adapt the measurement model to R09. Use Algorithm 1 as prior work on greedy selection. Its input statistics and decision about which measurement to take differ from those of the DMV-based rollout policy. |
| [Wang et al. (2025)](https://doi.org/10.1109/JIOT.2025.3562271), [source and access record](../library/wang2025-cls/README.md), §§II-C and IV–V, Algorithms 1–2, Fig. 9 and Table VI | Chooses sensing and communication links under a localization requirement with offline and online stages. The simulated link-loss case uses a feasible temporary strategy followed by replanning. | Closest scheduling analogue for constraints, recovery and communication cost. Its link/measurement availability assumptions and precomputed problem do not directly apply to mixed-release downtime. |
| [Varadharajan et al. (2018)](https://doi.org/10.1109/MS.2018.111095718), [accepted PDF](https://espace2.etsmtl.ca/id/eprint/18907/1/St-Onge%20D%202018%2018907.pdf), Fig. 1 and pp. 5–6, and [St-Onge et al. (2020)](https://doi.org/10.3389/frobt.2020.00051), [full text](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.00051/full), §2.4.2 and Fig. 4 | Related ROSBuzz/swarm update lineage. Code patches, version agreement, standby and staged tests affect coordinated service. | Nearest swarm-specific rollout comparison. Common-version agreement differs from the directional mixed-release contracts in §2. Count the lineage as related evidence. |
| [Hopf et al. (2026)](https://doi.org/10.3390/app16178761), [full text](https://www.mdpi.com/2076-3417/16/17/8761), §§3.2.1–3.2.2, 4.4, 4.5.1 and 5 | ROS application rollout gates replacement on service readiness and supports persistent state. The cited validation includes workstation-based simulation. | Closest companion-layer readiness model. Reuse the design question, leaving the engine, shutdown timeouts and physical estimator continuity unproven for T4. |
| [El Yaacoub et al. (2023)](https://doi.org/10.1145/3623676), [source PDF](../library/yaacoub2023/source.pdf), §§3.1–3.3 | NeRTA splits modeled controller updates into stages and uses scheduling guarantees under its timing assumptions. | Motivates staged updates and exposing unavailability intervals. Its controller timing guarantees and evaluation do not transfer to the companion application. |

Together these works justify a narrow difference to test: with secure activation and role requirements held fixed, does a policy informed by measurement-service outages improve ground-update ordering for this estimator? The topical search leaves cross-domain novelty unresolved. If a closer outage-aware robotics rollout is found, include or adapt it as a comparator.

## 4. Comparator design and hand-checked sequence

At each safe opportunity apply identical hard gates to all policies for release, ground state, compatibility, mandatory localization and service floor. Check whether the required services can remain covered over the proposed outage. Disallow actions with failed or unknown required evidence. Log the gate outcomes, rejected candidates, eligible scores where applicable, and the selected action or reason to defer. Keep attempt and retry accounting the same. Use only the state, measurements, dependencies and timing estimates available at that decision, with identical external inputs and fault streams. The policy rules below rank only actions that passed these gates.

| Policy | Rule among eligible candidates |
| --- | --- |
| Fixed order | Pick the first currently eligible vehicle in a predeclared order. Do not change that list using measurements or connectivity. |
| Topology-only | Prefer fewer newly disconnected communication pairs, then fewer lost communication links. Break ties by vehicle ID. Its ranking uses the same predicted radio outages available to the candidate. |
| Uncertainty-aware hybrid greedy | Recompute forecast service loss and post-update position covariance for each eligible action. Compare a declared, normalized weighted cost combining localization, discretionary mission-service loss and update duration. Hard limits stay in the gates. In the trace, service and duration costs are tied, so minimize the sum of post-correction position traces. Break ties by ID. |
| Exhaustive reference for the toy case | Replay all 24 static permutations under the same deterministic model and gates. Report the minimum for the sampled covariance objective in this example. |

Keep bounded lookahead as a follow-up if greedy repeatedly incurs substantial rollout cost. Consider dynamic programming only after showing that the modeled state and transition structure support it within the platform budget.

The greedy rollout policy predicts which inputs a candidate update would interrupt using service dependencies and estimated stage durations. It then propagates the local DMV position covariances under that predicted availability to score the candidate's effect on localization.

### Inputs and observability check

Four stationary ground vehicles `A, B, C, D` start on v1. Use one update per two-second slot, with one illustrative second for activation and one for health checks. The nominal trace assumes all directional interfaces, both required ground duties and the other initial gates qualify. Each successful v2 instance passes the post-activation checks at its slot boundary. Assume `G_comm` is initially complete. In `G_meas`, A, C and D each observe B and receive its belief. B has an independent absolute fix with covariance `I₂ m²`, which stays local when its publisher pauses. The anchored equations can be written as `p_B = a`, `p_B - p_A = d_A`, `p_B - p_C = d_C`, `p_B - p_D = d_D` in the known-heading, Cartesian special case. With all constraints this has rank 8 for the eight planar coordinates. During B's publication pause the followers lose their fresh paths to the anchor. The equations admitted under this particular estimator interface then have rank 2, with only B's local anchor row block remaining. Raw observations may still exist, and the local estimates continue to propagate. This instantaneous rank calculation describes the accepted inputs for the trace. A different fusion interface or a dynamic observability test can use different constraints. The radio graph stays connected in every row.

| Updating | Undirected radio links unavailable | Observers missing a usable B correction | First-slot team covariance trace (m²) |
| --- | --- | --- | ---: |
| A | A–C, A–D | A | 22.00 |
| B | None | A, C, D | 26.00 |
| C | C–D | None | 20.00 |
| D | A–D | D | 22.00 |
| No activation | None | None | 20.00 |

### Reproducible arithmetic and timeline

Each follower starts at per-axis prior `p = 4 m²`. This teaching calculation uses a direct Cartesian displacement with known heading, diagonal isotropic covariance, per-axis sensor noise `3 m²`, one B belief with per-axis variance `1 m²`, and `gamma = 1` in Zhu and Kia's equations (14)–(16). For a usable measurement, maximizing scalar information gives `w = clip(1 - (sqrt(p) - 1)/3, 0, 1)` when using numerical variances in m². The posterior per axis is `q = 1 / (w/p + (1-w)/(1+3(1-w)))`. At `p = 4`, `w = 2/3` and `q = 3 m²`. With no usable measurement `q = p`. Evaluate `U = 2 + 2(q_A + q_C + q_D)` at each slot before propagation, then set each next follower prior to `q + 1 m²`. B stays at `1 m²` per axis. This recurrence models covariance only. No true trajectory, physical sensor data, or complete filter is simulated.

| Policy | Slot order | U at slots 1–4 (m²) | Sum of four samples (m²) |
| --- | --- | --- | ---: |
| Fixed | A → B → C → D | 22.00, 28.00, 22.31, 23.21 | 95.52 |
| Topology-only | B → C → D → A | 26.00, 21.88, 23.07, 23.08 | 94.03 |
| Uncertainty-aware greedy | C → A → D → B | 20.00, 22.00, 22.63, 28.63 | 93.25 |
| Exhaustive reference | A → D → C → B or D → A → C → B | 22.00, 22.63, 20.85, 26.85 | 92.32 |

Sum unrounded slot values. For the greedy order the first three candidate comparisons are `{A:22, B:26, C:20, D:22}`, `{A:22, B:26, D:22}`, and `{B:28, D:22.63}`. Its sum is about 1.01% above the toy optimum and its last-slot uncertainty is higher than both online baselines. This outcome is sensitive to the assumed outages and sampled objective. The sum is neither time-integrated error nor RMSE.

| Slot | Greedy activation | Monitoring / data checking during slot | Versions at slot end (A, B, C, D) |
| --- | --- | --- | --- |
| 0–2 s | C | A / B | v1, v1, v2, v1 |
| 2–4 s | A | B / C | v2, v1, v2, v1 |
| 4–6 s | D | A / B | v2, v1, v2, v2 |
| 6–8 s | B | A / C | v2, v2, v2, v2 |

The successful greedy trace covers both roles in all four slots and completes four qualified updates at 8 s under the toy inputs. Both baseline orders can also cover the same two distinct roles, since three eligible applications remain in each successful slot and every compatible instance can perform either role. No aloft duty is assumed.

- **Tie control.** If the measurement service is independent and all edges survive, each follower repeatedly maps `4 → 3 → 4` per axis. Each ordering has slot trace 20 m² and sum 80 m². Extra uncertainty-aware compute buys no localization benefit under this control.
- **Failed activation.** If C fails health at the end of slot 1, withhold v2 duty. Restore v1 only if an authorized fallback is available and eligible under the activation policy. In the no-fallback case, isolate the failed application from cooperative roles. C does not count as a completed update. With C isolated, three applications remain. Activating another would leave two eligible providers. This meets a floor of two if both required duties can be assigned and the other gates pass. A floor of three requires deferral. Preserve any independently valid localization path and re-evaluate measurements and compatibility before the next activation. The branch ends here without assuming a recovery time.
- **Incompatible mixed releases.** If the v2 → v1 path is unverified and needed for a mandatory duty, defer the affected rollout until a compatible path or qualified replacement is verified. A blocked optional observation becomes a lost measurement edge and is handled explicitly in the estimator forecast.

## 5. Measurements and decision criteria

| Outcome | Planned measurement |
| --- | --- |
| True localization error | Schedule the same vehicles and timestamps for each policy. For valid samples let `e` be estimated position minus independent truth in the common evaluation frame. Report per-vehicle and pooled planar RMSE `sqrt(mean(dot(e, e)))` in m, peak error and coverage of the scheduled samples, with missing and degraded counts. Declare whether error is absolute or relative. Keep the independent truth stream outside policy inputs. Report position NEES `eᵀ P⁻¹ e` where covariance and truth are valid, and check consistency over repeated runs. Track `trace(P)` separately. |
| Mission service | Served eligible duty-seconds divided by demanded duty-seconds, with missed roles, delay, longest outage and handoff count. Count each demanded duty at most once per instant and only while its provider has the required qualification. Report grounded and normal-role scenarios separately. |
| Update completion | Count unique vehicles that reach authorized v2 with compatible running and required role evidence by a common horizon. Report makespan, per-stage time and per-attempt status, including authorized fallback, isolation, deferral and censoring. |
| Communication cost | Count messages and bytes by measurement/belief, mission handoff, update transfer/control and retries. Include peak rate and delivery/freshness misses. |
| Computation cost | Record per-decision latency, estimator CPU time, peak memory and deadline misses on the same platform. Compare the added ordering cost as well as the estimator cost. |

Record the configuration, software revision, platform/environment, seeded measurement and fault inputs, initial estimates, eligibility windows and independent truth. Repeat matched trials for an app-dependent outage, intact services, a lost anchor, mixed-release denial and a failed update with and without authorized fallback. Predeclare noise, time and role bounds, cost weights, and the stopping horizon. A measured violation of a release or mandatory service gate remains a failure regardless of score.

**Keep** if measured service dependencies affect localization and the uncertainty-aware policy improves true outcomes under common gates at acceptable cost. **Narrow** to readiness and role availability if service separation removes the meaningful localization effect but preserves a testable rollout trade-off. **Park** if useful measurement geometry, independent truth or a matched comparison cannot be established. The numerical trace supports the case split for research. Hardware selection, timing budgets, end-to-end implementation, peer acceptance and empirical performance remain open.

## 6. The ten R09 research proposals

The working sessions developed the following proposals in order. The table records how each informed this assessment and preserves earlier options where the later work revised them.

| No. | Proposal | Disposition in this assessment |
| ---: | --- | --- |
| 1 | Separate localization services from the update target and optimize ordering when service loss remains | Compare a separated localization process with a producer that still pauses during an update. The equal-outcome control tests when localization-aware ordering yields no gain (§§2, 4). |
| 2 | Two-dimensional cooperative localization and relative measurement model | Adapt Yan et al.'s planar motion and range/bearing model and specify valid local absolute updates. Proposals 6 and 9 address the estimator choice (§1). |
| 3 | Evaluate observability and estimator consistency | Check the usable measurement geometry separately from radio connectivity. Compare covariance with independent-ground-truth error and consistency metrics (§§1, 4, 5). |
| 4 | Stage updates and guard each transition | Separate staging and verification, ground-only activation, health checks and role restoration. Define authorized fallback or isolation and timestamp each service outage (§§2, 4). |
| 5 | Permit controlled mixed-version operation | Require explicitly validated interfaces and role eligibility in each v1/v2 direction. Unknown compatibility blocks the affected use (§2). |
| 6 | Connectivity-dependent cooperative localization method selection | Compare IMDCL and DMV by update delivery, availability of pairwise inputs and restart recovery. The expected intermittent outages motivate the choice in Proposal 9. IMDCL remains an optional comparison when its requirements can be met (§§1–3). |
| 7 | Use constraint-based, explainable update scheduling and replan when conditions change | Forecast service outages from the dependency model and evaluate their localization effect with local DMV covariances. Record why candidates qualify, fail or defer. Check greedy against exhaustive search in the toy case, then consider lookahead or dynamic programming if justified (§4). |
| 8 | Use service-specific readiness and controlled handoff in a hybrid architecture | Keep independent services available where feasible. For a dependent service, authorize one producer and validate any state transfer before granting duties to the replacement (§2). |
| 9 | Adopt observer-only DMV and a versioned measurement interface | Select DMV as the sole estimator for the first rollout comparison, based on Proposal 6. Apply it to Proposal 2's pairwise measurements with compatible, time-aligned neighbor beliefs. Specify units, frames, timestamps, covariance and validity checks (§1). |
| 10 | Combine hard eligibility gates with a weighted ordering objective | Apply the same mandatory gates to every policy. Rank the remaining candidates by predicted localization, discretionary mission-service and duration costs. Check the greedy rule against fixed and topology-only orders and record its toy optimum gap (§4). |
