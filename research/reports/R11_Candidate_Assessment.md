# R11 / T6 — Joint GNSS, update and swarm-fault benchmark: candidate assessment

**Issue:** [#9 — Assess T6: a joint GNSS/update/swarm fault benchmark](https://github.com/mathissdupont/swarm-rejoin/issues/9)

**Date:** 2026-12-02

**Prepared by:** Halil Abacı, extending Samet Ünsal's authored assessment.

**Status:** Research design for team review. Implementation, experiments and advisor review remain pending.

**Project reference:** Project material reviewed at `89fe45dc8fd1ff883770e6fa3f8c30c980772dfc`.

**Companion document:** [R11 search and access log](../literature/R11_Search_Log.md).

## 1. Research question and decision

Can a reproducible comparative characterization of joint navigation, communication and secure software update/recovery faults provide a useful thesis contribution even if no new controller or adaptive-policy advantage can be justified?

**Recommendation:** Retain T6 as a conditional candidate. The potentially valuable contribution is a small, rerunnable benchmark with explicit role eligibility, authorization and recovery semantics, independently labeled outcomes, credible baselines and negative cases. Neither novelty nor the adequacy of this contribution for the degree has been established.

This assessment extends [Samet Ünsal's 27 November assessment](R11_T6_Joint_Fault_Benchmark_Assessment.md), merged in [PR #19](https://github.com/mathissdupont/swarm-rejoin/pull/19). That assessment provides the first overlap comparison, seven candidate scenarios, an artifact plan and an advisor question. This follow-up keeps the seven cases for validation, adds source and artifact evidence, and develops the staged study design selected by Halil Abacı on 2 December. The advisor question remains open.

| Issue #9 requirement | Deliverable in this assessment | Remaining work |
|---|---|---|
| Survey existing GNSS, OTA/recovery and multi-robot benchmarks and artifacts | Sections 2–3 and search log | Broader scholarly database search, exact artifact revisions and runnable verification |
| Select a small justified joint-fault subset and distinguish modeled/verified elements | Sections 4–5 | Model selection, parameter justification and pilot implementation |
| Define common traces, independent truth, credible policies, outputs and failure handling | Sections 6–10 | Implementation, manual label checks and frozen confirmatory protocol |
| Explain reuse and ask whether characterization is a sufficient thesis contribution | Sections 11–12 | Independent review and advisor decision |

## 2. Existing work and evidence boundaries

This targeted comparison draws on selected sections of five supplied papers and follow-up inspection of additional full text and public artifact listings on 1–2 December 2026. Source identifiers below refer to Section 13. “Not demonstrated” means not established by the inspected material; it does not establish absence from all related work. Unknown is used when evidence is insufficient.

| Source / inspected locations | Navigation or fault type | Link / update / recovery | Role admission | Independent reference and evidence level | Reuse relevance |
|---|---|---|---|---|---|
| [1] MIXED-SENSE, §§III–VI, Figs. 2–5 | Controlled GNSS and other sensor emulation; physical/virtual measurement chain | Network latency in emulation; secure activation and fallback not demonstrated | Swarm experiments future work; no demonstrated R11 role contract | Motion-capture reference separated from emulated sensor readings; one real UAV demonstration | Separate truth, emulated observations and timing; possible future simulation integration |
| [2] CoFI, §§2–5, Figs. 4–7, Table 5, Data Availability | GNSS and formation/operational faults, including combined conditions | Communication delays/loss and operational fault transitions; authorized software recovery not demonstrated | Formation states and safe mode, not R11 software/navigation role permissions | Two-aircraft state-machine and fault-route analyses. Raw evidence and repeatable setup remain unverified | Event/state matrices, overlooked transitions, failure and safe-isolation branches |
| [3] RASUES, §§4–7, Fig. 4, §5.4, Figs. 7–9 | GNSS not studied in inspected evaluation | Secure update, TPM/IMA evidence, A/B approach; proposed authenticated watchdog (AWDT) not implemented on selected TPM; study reports rollback-attack prevention as a limitation | No demonstrated swarm role admission | Embedded Linux/TPM prototype and attestation timings; reference measurements under the paper's trust assumptions | Separate signed artifacts, actual running-state evidence, current authorization and recovery |
| [4] RobOTAP, §§III–VI, Figs. 1–5, 7, Table I | GNSS not studied | Wireless staged firmware transfer, signature/hash verification; automatic recovery and freshness improvements proposed | No demonstrated navigation-dependent role admission | Actual microcontroller measurements for controller-to-single-robot transfer; no swarm-scale recovery experiment | Separate transfer, verification, activation and recovery costs |
| [5] NeRTA, §§3.1–3.3, 6–8, Fig. 3, Fig. 15, Table 3 | Low-level control timing; BRC robustness simulation | Download/load/apply phases; scheduling a time-bounded update job, not an actual update during evaluation | No demonstrated swarm role admission | Actual idle-time and overhead measurements on Hackflight hardware; robustness simulation separate | Update-stage timing, waiting, component comparisons, modeled versus measured costs |
| [6] ALFA, §§3–4, Figs. 4–5, Tables 1–2 | Fixed-wing actuator faults, not S14 GNSS/update faults | Telemetry logs; secure update/recovery not demonstrated | Fault detection, not role admission | Physical flight records; fault onset/type labels with finite sampling resolution | Raw/processed records, fault labels and shared evaluation definitions |
| [7] TUF, v1.0.37, §§2, 5 | No navigation model | Metadata and target verification, signature/version/expiry/hash controls; installer and fallback authorization separate | Outside scope | Specification and reference implementation, not a swarm experiment or runtime attestation | Reuse mature verification mechanisms for isolated tests when implemented |
| [8] Tarapore et al., Experimental Setup, Faulty Behaviors, Results, Data Availability | Sensor/actuator faults in simulated e-puck swarms | Local robot observations; secure update/recovery not demonstrated | Decentralized fault detection, not R11 role contract | ARGoS simulation with designated faulty robot and repeated behavior/fault combinations | Systematic swarm fault experiments and reusable dataset organization |

### Artifact and access audit (2 December 2026)

| Source | Accessible files or material inspected | Exact experiment revision / raw data | Run status |
|---|---|---|---|
| [1] MIXED-SENSE | Supplied arXiv v1 PDF; public [mixed_sense repository](https://github.com/CogniPilot/mixed_sense), README, Dockerfile, compose and dependency repository list | Paper-matched commit and raw experimental data unknown | Not run |
| [2] CoFI | Supplied publisher PDF; Data Availability Statement says data may be requested from corresponding author subject to restrictions | Open downloadable dataset and code unknown; request-only is not open data | Not run; no data requested |
| [3] RASUES | Supplied publisher PDF; [rasues repository](https://github.com/abusm4n/rasues), README, Docker/Makefile/reference-PCR files | Exact paper revision and raw timings unknown; README reports removed legacy TPM container dependencies | Not run |
| [4] RobOTAP | Supplied HAL v1 PDF; [DotBot-firmware repository](https://github.com/dotbots/DotBot-firmware), firmware/configuration/build/documentation files | Paper-matched version and raw logic-analyzer data unknown | Not run |
| [5] NeRTA | Supplied ACM PDF; [replication package](https://github.com/ahmadadam96/NeRTA-TECS-replication-package), Hackflight, simulator, dependencies and instructions | Exact commit and completeness of raw measurements unknown | Not run |
| [6] ALFA | Author PDF v2 and [dataset README](https://github.com/castacks/alfa-dataset); dataset DOI and file-format descriptions | Data archive returned an access error (403); actual raw files not inspected/downloaded | Not run |
| [7] TUF | Full specification v1.0.37 and [python-tuf repository](https://github.com/theupdateframework/python-tuf), tests/examples/API files | Client version for R11 not selected; project snapshot's earlier 7.0.1 desk recommendation is not adoption | Not run |
| [8] Tarapore et al. | Full-text paper and checksummed archive listings. The paper cites [Zenodo 831593](https://zenodo.org/records/831593). The reviewed [831471 listing](https://zenodo.org/records/831471) describes the same paper's data, with no archive identity comparison performed | Archive contents not downloaded or executed; exact runnable code/version unknown | Not run |

Reading notes: RobOTAP Table I and Fig. 7 disagree on the nRF5340 software-security total (4.145 s vs 4.415 s); no value is imported into R11. NeRTA explicitly states in §8 that its evaluation models update work instead of applying an actual software update. ALFA's abstract and detailed fault-count table differ in their category counts; the detailed table was used for the reading discussion, not for R11 parameters. ALFA is an example of data organization only, and acquiring its full archive is not necessary for the current synthetic design. These papers' hardware timings, fault magnitudes and sample counts are not calibration values for the proposed benchmark.

## 3. Overlap and limits of a novelty claim

Fault injection, GNSS emulation, multi-robot fault detection, secure update verification, recovery concepts and update scheduling are already established topics. Combining existing components is not automatically a research contribution. The inspected sources did not establish a complete match to the specific R11 contract: joint GNSS position degradation, intermittent communication, conditional activation failure and currently authorized recovery, with role-specific re-admission, a shared external-event model and independent outcomes for strong baseline comparisons.

This is a limited coverage finding, not proof of a literature gap or a “first benchmark” claim. Search limitations and excluded results are documented in the companion log. If a closer artifact is found, prefer reuse, extension or a narrower comparison over duplication. No security, performance or flight-safety benefit has been demonstrated.

## 4. Agreed staged experimental design (Option C)

The project catalog contains 15 design-only scenarios. Samet's R11 assessment selected seven for this candidate. Halil Abacı selected a staged design and kept all seven of Samet's cases for system validation. They need not all become large statistical comparison families.

### Stage 1 — Validate the model and mandatory transitions

| Existing catalog ID | Purpose / expected validation question (not result) |
|---|---|
| S01 — Clean reconnect | Normal admission and overhead; establish a clean reference |
| S06 — Stale/replayed evidence | Reject or withdraw permissions based on stale original samples or old application/session context; a fresh response does not make an old sample fresh |
| S10 — Interrupted download | Preserve authorized active bytes; reject incomplete staging; retry/resume only under valid metadata |
| S11 — Failed activation, permitted fallback | Recover only to an authorized, verified working image; reappraise health, navigation and role eligibility |
| S12 — Failed activation, no usable authorized fallback | Distinguish corrupt/unusable from revoked fallback; preserve cooperative-role isolation and record unmet demand; only bounded authorized remediation where permitted |
| S14 — Joint navigation/link/update failure | Exercise slow GNSS position ramp, intermittent link and conditional activation failure with consistent lifecycle/evidence transitions |
| S15 — No feasible swarm capacity | Report infeasible mission capability rather than relax security gates or count unavailable vehicles |

Use small deterministic synthetic traces with manually checked expected labels. The [scenario catalog](../../experiments/scenarios.json) defines the original cases. S02–S05, S07–S09 and S13 remain in the project catalog but are not newly selected for this R11 initial package. S13 is GNSS-derived time freshness, not S14 position error. Isolated cryptographic rejection tests may be added as component validation without claiming a new catalog scope.

### Stage 2 — Matched grouped-factor pilot

| Proposed pilot variant (not new catalog ID) | GNSS ramp G | Intermittent link L | Activation failure condition A |
|---|---:|---:|---:|
| S14-C0 — matched clean control | 0 | 0 | 0 |
| S14-C1 — navigation only | 1 | 0 | 0 |
| S14-C2 — link + activation | 0 | 1 | 1 |
| S14 joint | 1 | 1 | 1 |

All four cases must share the same initial state, update request/need, role demand, release authorization, fallback configuration, declared ground-activation opportunity and other external conditions except the factors being changed. S01 remains a normal reconnect reference; it is not automatically the matched no-fault update control. S11/S12 test two distinct recovery branches; fallback authorization/availability should not silently change within the four matched conditions. Factor A describes a conditional fault opportunity, not a realized failure in every policy run. Fix its trigger semantics before testing (e.g., a declared eligible activation attempt or time window); no failed-activation event is realized if activation is not attempted.

For a predeclared response Y (e.g., mission capability shortfall), the grouped interaction contrast is `Y11 - Y10 - Y01 + Y00`, with G and the combined L/A group as factors. Estimate within policy on paired external scenarios and report uncertainty across independent missions. The grouped contrast cannot estimate the separate two-factor or three-factor terms. Estimate it across all assigned missions under each policy, including those with no realized activation failure. Conditioning on realized failure would select missions partly by policy behavior. A zero grouped contrast can hide offsetting component effects. A worse outcome in S14 alone is not interaction evidence.

### Stage 3 — Conditional full factorial expansion

If the model is valid, implementation and analysis cost are feasible, and separate component effects are needed, extend to `2^3` conditions (G,L,A): `000, 100, 010, 001, 110, 101, 011, 111`. This enables estimation of individual and interaction contrasts at the selected factor levels, subject to adequate independent replication, validity of the conditional fault model and correct analysis. It does not establish effects for every fault intensity, time or real deployment. Keep recovery availability fixed within the factorial set; use S11/S12 as branch checks or explicitly declare a separate factor if later justified.

Before confirmatory work, define expansion criteria: transition/label correctness, defensible GNSS and lifecycle models, resource feasibility, and whether the research question requires individually identifiable effects. Do not expand or select cases solely because P performs well. A small full-factorial pilot is also permissible if implementation is straightforward. If only the grouped design is feasible, narrow claims accordingly. If the model fails validation, revise or halt rather than proceed.

### Stage 4 — Confirmatory comparative characterization

Freeze scenarios, parameters, policy rules, effect estimands, denominators and analysis before independent confirmatory runs. Keep development/pilot traces separate. Use paired external-event seeds and independent missions as the statistical unit, not correlated sensor messages. The snapshot's provisional 30 seeds is not an accepted sample size or power guarantee; choose final counts based on precision, pilot variability and cost. Report paired effect sizes and suitable uncertainty intervals, with a predeclared plan for zero counts, censored outcomes and infrastructure failures.

**Methodological justification:** Chipman and Bingham [9], §3, motivate planned factorial simulation studies and pilot checks; NIST [10], §§5.3.3 and 5.3.3.3.1, explains the selection of designs and two-level full factorial combinations; NeRTA [5], §7.2/Fig. 15, illustrates separate and combined component comparisons (MC and BRC); CoFI [2], §§2–3/Table 5, motivates systematic normal/fault transitions. The four-stage R11 plan is our adaptation, not a design prescribed by those sources.

No final fault magnitudes, durations, probability distributions, thresholds, time horizon, sample size, risk limit, effect margin or mission scale have been agreed. Six vehicles are a catalog starting assumption, not a finalized experimental scale.

## 5. Scope and evidence fidelity

| Layer | Proposed treatment | What may be claimed only after execution |
|---|---|---|
| Isolated synthetic simulation (initial scope) | Movement, GNSS/IMU observations, link conditions, application lifecycle and health, permission evidence, recovery, task demand | Behavior within the declared model, not real flight safety or verified attestation |
| Optional actual local TUF verification | Harmless local artifacts and metadata; valid case, signature/hash rejection, expired and obsolete metadata; record client/version/trust/clock configuration and actual outputs | Specific real signature/metadata/hash checks only; no inference that actual software is running or safe |
| Later PX4 SITL/companion integration | Limited integration case study and separately measured verification/runtime costs if approved | Tested integration under recorded environment; not physical interlock, power-loss atomicity or flight-safety proof |

No layer has been executed for R11. A simulated `trusted`, `healthy` or `landed` flag is a model assumption, not physical or cryptographic evidence. RASUES's TPM timings, RobOTAP's MCU timings and NeRTA's modeled update durations cannot substitute for measured companion performance. Do not claim PQC performance without actual PQC evaluation. The initial scope is the Linux mission/coordination companion application, not airborne flight-controller updates.

## 6. Common scenario and independent evaluation architecture

```text
Versioned scenario + shared external events + independent seeds
                         |
                    World model <--------- chosen actions
                     |       |
        observation/evidence | hidden truth (read only)
                     v       v
                  Policy --> Independent evaluator
                     |       |
                decisions   outcome labels / metrics
```

For each paired mission, share the exogenous inputs: initial conditions, fault process/trigger rules, task demand, release/authorization changes, permissible external operational opportunities, resource model and clock assumptions. A policy action can change its own world state, observations and realized failure/transition history. Do not force identical observed messages or realized activation failures across policies. Use separate random streams for external processes and policy-internal randomness; avoid action-dependent consumption shifting the common fault stream. Do not expose future event schedules, hidden truth or another policy's actions to a policy. Nonanticipative decisions must be functions of the available history; after a branch is observed, recourse may respond to it.

The independent evaluator reads each run's actual simulated position, software and health state, authorization/revocation, compatibility, link state, evidence context/age and mission requirements. Check grants at issuance and over their valid intervals, including apparently valid but incorrect observations. It must use the role contract, not the policy's confidence score or self-reported success. The evaluation oracle is independent of the policy, not a claim of physically measured ground truth. Preserve original measurement time, receipt time and clock domain, producer boot/configuration/frame/reset identity and application session separately. If continuity cannot be established, restrict dependent claims; a companion restart need not imply a flight-controller estimator reset.

### Illustrative trace (paper exercise only)

| Step | Shared external condition | Possible realized transition / evaluation |
|---|---|---|
| t0 | Reconnect and common update request | Evaluate current identity/evidence and permissible roles |
| t1 | GNSS position ramp begins | Observation may appear acceptable even when true position prerequisite is unmet |
| t2 | Intermittent link interval | Transfer pauses if it was underway; a deferred transfer is not an interrupted download |
| t3 | Ground operational opportunity | Activate only if landed/disarmed evidence, interlock and all mandatory update gates hold; otherwise defer |
| t4 | Declared activation-failure opportunity | Failed activation only if eligible attempt triggers it; otherwise record not attempted |
| t5 | Recovery branch if failure realized | Recheck current fallback authorization, integrity, bootability, compatibility, operational conditions; S12-style unavailable option means isolation |
| t6 | New evidence becomes available if recovery succeeds | Reappraise role eligibility; healthy software alone does not authorize search or prove position |

Symbols are ordering labels, not measured durations. A grounded vehicle contributes no airborne search capacity; launch/landing, reassignment and reacquisition costs must be included if modeled. No action is assigned to a real vehicle.

## 7. Fair policy comparison

| Policy | Definition and role |
|---|---|
| Nominal B3 | Same appraised inputs, role menu, constraints, permitted fallback and costs; frozen fixed priorities and nominal transition projection; recover after observed failures using shared mechanisms |
| Contingency-aware B3 | Strong generic small assignment/action search with the same declared success/failure branches, navigation-readiness predictions, recourse options, time/resource budget and role constraints as P |
| P (conditional candidate) | Navigation-aware joint timing/role selection only if a distinct, operationally justified decision mechanism can be specified under the same information and resources; otherwise omit redundant new-policy claim |
| B2 (optional), B0/B1 (context only) | B2 may clarify static secure-update behavior. B0/B1 intentionally omit controls and are not credible main comparators |

All credible policies receive the same permissible candidate actions (defer, activate an eligible staged application, choose another eligible vehicle, allowed role assignment and recovery), branch descriptions, uncertainty/readiness bounds, security checks, cost model, task demand and decision budget. Initially allow one activation at a time. Fix rules before final runs. Do not give P oracle knowledge or a better estimator, extra role choices, recovery options, instantaneous reassignment, extra compute, or favorable costs. A continuing estimator and current evidence can be used by competent B3 as well as P. Predictions of future eligibility are not actual grants. Branch outcomes may affect recourse only after observation. A fixed-priority baseline may know the branch descriptions but uses nominal projection for selection; it must still obey all failure-handling constraints. These are project-specific baselines, not implementations of published protocols.

## 8. Shared security and role contract

Separate identity authentication, current update authorization, content integrity, evidence of the actual running state, and role eligibility. ADR 0002 U1–U6 and ADR 0003 apply to all credible comparisons. Mandatory target/component, compatibility, freshness/persistent restrictions, complete payload size/digest/signature and authority checks precede activation. Current release/health and navigation evidence are reappraised after activation or fallback; invalidate old application/session grants and dependency-sensitive claims. A retained image is not necessarily currently authorized, intact, bootable or compatible. Preserve the security floor and never use revoked fallback to meet demand. Unknown mandatory evidence blocks the affected action; finite grants expire or are reappraised on relevant changes. Do not rely solely on GNSS time for update freshness.

Activation or restart into fallback is permitted only when independent, sufficiently current operational evidence confirms landed and disarmed state, with arming/takeoff interlock maintained throughout the transition. GNSS quality does not replace that proof. A role for an airborne reconnect that does not require application replacement may be considered only under its own current prerequisites. No feasible recovery: isolate from inappropriate cooperative mission roles; record loss and permit only bounded authorized remediation as specified. No optimization benefit compensates for a failed mandatory gate. These are proposed benchmark checks of accepted project requirements, not verified enforcement.

## 9. Outcomes and measurement plan

| Metric | Definition / denominator and interpretation |
|---|---|
| Unsafe role grant rate | Number of grants with unmet true prerequisites at issuance or during their valid interval / all grants; also counts and by-role breakdown. Zero grants means undefined rate, not zero risk. Zero observed violations is not proof of zero risk. |
| False exclusion | Denials of an actually eligible requested role / all requests actually eligible for that role. Use shared request opportunities; eligibility is independently labeled per run. Report counts and empty denominators. |
| Time to first safe useful role | Reconnect to first actual permitted, useful role; separately record time to full role. At the common horizon, record episodes still waiting as right-censored for this time measure and retain their horizon outcomes. A terminal impossibility has its own reason code. Include counts and censoring when summarizing delay. |
| Eventual service failure | Episodes eligible for some permitted useful role that never reach it by the common horizon / all such episodes; predeclare eligibility window and report episodes with no feasible role separately. |
| Authorized recovery success | Failed-activation episodes restored to an authorized healthy state by horizon / episodes where recovery attempted; also all failed activations, no usable option, not attempted and unsuccessful counts. Recovery success alone is not role recovery. |
| Capability shortfall | Per-role integral over time of `max(0, required capability - safely supplied capability)`; e.g., one missing search UAV for 20 illustrative seconds = 20 UAV-seconds. Do not treat relay duty as search coverage or count unsafe grants as useful service. |
| Useful-service fraction | Integral of capped safely supplied required capability / integral of demand, per role or predeclared aggregation; undefined if demand is zero. |
| Mission completion | Missions meeting the fixed task/coverage goal by deadline / evaluable missions. Include policy failures and mission shortfalls in this denominator. Record infrastructure failures and any reruns separately. |
| Cost | Transfer bytes, verification time, retries, policy computation, application downtime, waiting for activation, recovery and peak memory where actually measured. Clearly mark modeled versus measured units. |

Fix the common time horizon and counting conventions before runs. Report paired comparisons using independent missions, include uncertainty for rates and effect sizes, and distinguish contract correctness from operational benefit. Store safe deferral, no feasible recovery, timeout/right-censoring, unsafe permission, successful service, and infrastructure crash as distinct events/outcomes (not necessarily exclusive). Retain all attempted runs and denominator eligibility, reasons for exclusions, and any rerun links. Never silently discard bad runs or label an infrastructure failure as a policy violation without evidence. Record not-applicable/not-attempted stages separately from failures.

## 10. Proposed reproducibility package

| File | Required content |
|---|---|
| `scenario.json` | Version, catalog ID and pilot variant, model assumptions, fault semantics, role contract and demand, initial state, horizon, parameter provenance |
| `external-events.jsonl` | Shared exogenous trace or conditional trigger specification; scenario/seed/event identity, timestamps and sequence |
| `world-truth.jsonl` | Per-run hidden actual state, lifecycle, authorization, role prerequisites and realized consequences; inaccessible to policy |
| `observations.jsonl` | Per-policy available evidence, original sample time and receipt/clock/age bounds, context revisions, missing/stale status |
| `decisions.jsonl` | Candidate/chosen actions, reasons, policy/context revisions, transitions, grants/expiry, failures and recourse |
| `metrics.csv` | Run-level raw counts/denominators, durations, role demand/shortfalls, censoring flags, termination and cost/fidelity fields |
| `run-manifest.json` | Scenario/run/policy IDs, revision and dirty state, exact command, dependency/environment versions, config/artifact hashes, independent seeds, evaluator version, status and rerun provenance |

Every event should have a clock domain, event time, actor, run/scenario identifiers, order and reason code. Include a schema, evaluator tests, dependency locks, minimal example, run instructions and license/provenance documentation when building the package. Preserve raw logs separately from derived metrics. Independently rerun at least one trace and check its label/output consistency before describing the package as usable. No such package or files have been implemented yet; filenames are proposals.

## 11. Reuse value, refutation and decision criteria

A third party should eventually be able to replace the policy while keeping the same external traces and role contract, replay negative cases, inspect why a grant was judged unsafe, and recompute metrics without using the candidate's score. Reuse existing verification or simulation infrastructure where practical rather than reinventing it. The value lies in exact combined-fault semantics, independently checked role outcomes, fair comparisons and reproducible negative cases, not in the count of scenario names.

If P beats nominal B3 but equals contingency-aware B3, report that generic branch-aware planning may suffice; no new algorithm advantage is established. If P is slower or worse, report it. If policies are equivalent, claim only defensible characterization or reusable artifact value, subject to advisor acceptance. If the same work already exists, reuse it or narrow the question. If labels are circular, the model cannot justify the inference, or joint conditions add no useful characterization, revise or reject the candidate. A modeled comparison cannot establish physical safety. An infeasible mission is a valid outcome, not a reason to weaken security.

## 12. Open advisor question and next steps

> Would a reproducible comparative study of joint navigation, update and recovery faults satisfy the thesis contribution requirement if a strong baseline matches the candidate policy and no new controller advantage is found?

This question is prepared, not asked or answered. Obtain teammate review of the GNSS/IMU model and evidence continuity, installer/recovery semantics, and nonanticipative role/assignment comparison. Then agree the scope, metrics and acceptable risk/improvement criteria with the advisor. Implement and manually validate traces before selecting confirmatory conditions and sample size. The issue must not be closed as an accepted thesis contribution on the basis of this document alone.

## 13. References and provenance

[1] Pant et al. (2024). *MIXED-SENSE: A Mixed Reality Sensor Emulation Framework for Test and Evaluation of UAVs Against False Data Injection Attacks*. [arXiv:2407.09342v1](https://arxiv.org/pdf/2407.09342v1). Supplied PDF, §§III–VI. [Source record](../library/pant2024/README.md).

[2] Rodríguez et al. (2025). *Application of the Fault Injection Method for the Verification of the Behavior of Multiple Unmanned Aircraft Systems Flying in Formation*. Drones 9(2), 133. [DOI](https://doi.org/10.3390/drones9020133). Supplied publisher PDF. [Source record](../library/rodriguez2025/README.md).

[3] Usman, Afzal & Asplund (2026). *Bridging remote attestation and secure software updates in embedded systems*. [DOI](https://doi.org/10.1007/s10207-026-01233-1). Supplied publisher PDF. [Source record](../library/usman2026/README.md).

[4] Abadie et al. (2024). *RobOTAP: Over-the-Air Programming of Robotic Swarms*. [HAL v1](https://hal.science/hal-04581750), [DOI](https://doi.org/10.1109/CrystalFreeIoT62484.2024.00012). Supplied author PDF. [Source record](../library/robotap2024/README.md).

[5] El Yaacoub, Mottola, Voigt & Rümmer (2023). *Scheduling Dynamic Software Updates in Mobile Robots*. [DOI](https://doi.org/10.1145/3623676). Supplied ACM PDF. [Source record](../library/yaacoub2023/README.md).

[6] Keipour, Mousaei & Scherer (2021; online 2020). *ALFA: A Dataset for UAV Fault and Anomaly Detection*. [DOI](https://doi.org/10.1177/0278364920966642), [author PDF v2](https://arxiv.org/pdf/1907.06268v2), [dataset DOI](https://doi.org/10.1184/R1/12707963). [Source record](../library/keipour2021-alfa/README.md).

[7] The Update Framework, [Specification v1.0.37 as observed on 2026-12-02](https://theupdateframework.github.io/specification/latest/), §§2, 5. The URL tracks latest; preserve the exact version in any implementation manifest. [Source record](../library/tuf-spec/README.md).

[8] Tarapore, Christensen & Timmis (2017). *Generic, scalable and decentralized fault detection for robot swarms*. [DOI](https://doi.org/10.1371/journal.pone.0182058), [paper-cited data DOI](https://doi.org/10.5281/zenodo.831593), [archive listing checked in the sessions](https://zenodo.org/records/831471). [Source record](../library/tarapore2017-swarm-faults/README.md).

[9] Chipman & Bingham (2022). *Let's practice what we preach: Planning and interpreting simulation studies with design and analysis of experiments*. [DOI](https://doi.org/10.1002/cjs.11719), [full text](https://onlinelibrary.wiley.com/doi/full/10.1002/cjs.11719), [author manuscript](https://arxiv.org/html/2111.13737), §3. [Source record](../library/chipman-bingham2022-doe/README.md).

[10] NIST/SEMATECH, *Engineering Statistics Handbook*, [§5.3.3 Choosing an experimental design](https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm), [§5.3.3.3.1 Two-level full factorial designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm). [Source record](../library/nist-factorial-design/README.md).

Project provenance: source and design discussions used the complete R11 reading handoff. The final repository check used the [scenario catalog](../../experiments/scenarios.json), [evaluation plan](../../docs/06-evaluation-plan.md), [D01 recovery and role contract](../../docs/14-recovery-and-role-contract.md), [ADR 0002](../../docs/decisions/0002-update-mvp-requirements.md), and [ADR 0003](../../docs/decisions/0003-companion-deployment-and-ground-activation.md). The [search log](../literature/R11_Search_Log.md) distinguishes session findings from verification during this handoff.
