# Research issues and backlog

The live research issues were created on **2026-10-24**. Leads below are proposed research owners. GitHub contains the current completion state and formal assignments; pending collaborator invitations can delay assignment without changing the proposed lead.

## Live research issues

| ID | GitHub issue | Proposed lead | Completion artifact |
| --- | --- | --- | --- |
| R01 | [#1 — Closest reconnection, attestation, and update studies](https://github.com/mathissdupont/swarm-rejoin/issues/1) | All | [Claim/evidence comparison](../research/reports/R01_Closest_Work_Comparison.md) and RASUES author review available; Dong pre-proof and NeRTA method/evaluation evidence added at author stage; further checks and independent cross-review remain pending |
| R02 | [#2 — Secure-update requirements and clock assumptions](https://github.com/mathissdupont/swarm-rejoin/issues/2) | Samet | Author research deliverables complete, checked 2026-11-27: [requirements, mechanism/threat table and designed traces](../research/reports/R02_Secure_Update_Foundations.md), [library assessment](../research/reports/R02_Verification_Library_Assessment.md); Ceren/Halil acceptance review pending in [PR #18](https://github.com/mathissdupont/swarm-rejoin/pull/18) |
| R03 | [#3 — GNSS/IMU integrity evidence](https://github.com/mathissdupont/swarm-rejoin/issues/3) | Ceren | [Consolidated draft report](../research/reports/R03_GNSS_IMU_Integrity_Research_Report.md), administratively closed; [2026-11-01 review](../research/reviews/2026-11-01-r03-review.md) records checks and remaining acceptance work |
| R04 | [#4 — Swarm, localization, and update literature](https://github.com/mathissdupont/swarm-rejoin/issues/4) | Halil | Search log, reading notes, and comparator table |
| R07 | [#5 — T2: update freshness under GNSS time faults](https://github.com/mathissdupont/swarm-rejoin/issues/5) | Ceren + Samet | [Authored R07 assessment](../research/reports/R07_Secure_Update_Freshness_Research_Report.md) and [evidence matrix](../research/reports/R07_Claim_Evidence_and_Literature_Matrix.md), 2026-11-29; strong baselines/refutation documented, independent review pending |
| R08 | [#6 — T3: signed navigation configuration rollout](https://github.com/mathissdupont/swarm-rejoin/issues/6) | Samet + Ceren | [Authored candidate assessment](../research/reports/R08_T3_Navigation_Configuration_Assessment.md) delivered 2026-11-27; not an adopted target change or validated rollout |
| R09 | [#7 — T4: updates and cooperative localization](https://github.com/mathissdupont/swarm-rejoin/issues/7) | Halil + Ceren | [Candidate assessment and checked update sequence](../research/reports/R09_T4_Cooperative_Localization_Rollout_Assessment.md), 2026-12-01. Independent review pending. |
| R10 | [#8 — T5: navigation recovery after rollback](https://github.com/mathissdupont/swarm-rejoin/issues/8) | Samet + Ceren + Halil | [Authored counterexample/model/comparison](../research/reports/R10_T5_Navigation_Recovery_Assessment.md) delivered 2026-11-27; sensor parameters and independent acceptance remain separate |
| R11 | [#9 — T6: joint fault benchmark](https://github.com/mathissdupont/swarm-rejoin/issues/9) | All | [Original T6 assessment](../research/reports/R11_T6_Joint_Fault_Benchmark_Assessment.md) and [staged follow-up](../research/reports/R11_Candidate_Assessment.md). Advisor question prepared. Independent review and advisor decision pending. |
| R05 | [#10 — Compare T1–T6](https://github.com/mathissdupont/swarm-rejoin/issues/10) | All | [Comparison and proposed main/fallback question](../research/reports/R05_Topic_Comparison.md) available; final team/advisor topic gate remains open |
| R06 | [#11 — Confirm the main question with the advisor](https://github.com/mathissdupont/swarm-rejoin/issues/11) | All | Accepted decision record and revised scope |
| D01 | [#12 — Shared evidence and role contracts](https://github.com/mathissdupont/swarm-rejoin/issues/12) | All | Versioned contract and three checked traces |
| D03 | [#13 — Baselines, independent truth, and metrics](https://github.com/mathissdupont/swarm-rejoin/issues/13) | Halil + team | Evaluation specification and worked metric examples |

Start with [milestone 1: research scope and topic selection](https://github.com/mathissdupont/swarm-rejoin/milestone/1). Its 7 November date is a provisional review target. [Milestone 2](https://github.com/mathissdupont/swarm-rejoin/milestone/2) covers shared models after the topic decision; it has no fixed due date.

The [2026-11-16 research closeout assessment](../research/reports/Research_Closeout_Assessment_2026-11-16.md) checks current acceptance gaps and proposes a bounded question. It does not mark the literature/topic gate complete or require implementation to pretend that research review has finished.

## Later implementation scope

The table below keeps the larger scope visible. It is not a claim that every implementation task already has a GitHub issue. Do not mark work complete without an inspectable artifact.

| ID | Priority | Lead | Task | Acceptance evidence |
| --- | --- | --- | --- | --- |
| R01 | Now | All | Review the three nearest studies together | Section-level notes for Dong, RASUES, NeRTA; overlapping claims corrected |
| R02 | Review | Samet | Authored standards/reference-library research complete; obtain another author's acceptance review | Requirements, section-cited threat/mechanism table, failure and recovery traces, library assessment; no implementation result required for desk-work completion |
| R03 | Now | Ceren | Define navigation evidence and its limits | A monitor design, uncertainty/time-source assumptions, and benign/faulted trace examples |
| R04 | Now | Halil | Find team-level update/recovery and benchmark literature | Logged queries, candidate screening, and nearest comparator analysis |
| R05 | Now | All | Compare the six candidate topics T1–T6 | Evidence-backed overlap assessment, feasible minimum study, and refutation criterion; no automatic novelty score |
| R06 | Now | All | Decide topic with advisor | Decision record with accepted contribution type, chosen question, scope, and reasons |
| D01 | Next | All | Freeze mission/role and evidence contracts | Versioned definitions consumed by all three workstreams; resolve the [manifest discussion draft](11-update-manifest-draft.md), exact protocol compatibility, and runtime-evidence boundaries |
| D02 | Next | Samet | Design security floor and permitted fallback transitions | Failure traces including no-authorized-recovery and persistent-state crash points; landed/disarmed evidence and maintained activation/recovery interlock under [ADR 0003](decisions/0003-companion-deployment-and-ground-activation.md) |
| D03 | Next | Halil | Specify B3 and independent evaluator | Fixed priority rules; hidden truth cannot leak into policy inputs |
| I01 | Later | Samet | Implement actual artifact/manifest verification | Invalid signature, digest, target, freshness, and epoch cases fail correctly |
| I02 | Later | Ceren | Implement sensor/fault model and estimator validation | Calibration plots and false-alarm/missed-detection results with known truth |
| I03 | Later | Halil | Implement baselines and candidate controller | Identical hard constraints and resources in B3/P; bounded runtime and infeasible-case traces |
| I04 | Later | All | Integrate staged update/recovery simulation | End-to-end interruption, activation failure, recovery failure, and reconnect traces |
| E01 | Later | All | Pilot and freeze confirmatory analysis | Reproducible pilot report, final margins, held-out configurations, precision justification |
| E02 | Later | All | Execute main experiments and ablations | Revision/seed/configuration records, raw traces, failures, intervals, negative cases |
| S01 | Optional | All | Build two/three-vehicle PX4 case study | Pinned environment and measured reconnect/update-service traces; fidelity limits stated |
| W01 | Ongoing | All | Write thesis and maintain bibliography | Claims linked to sources or run IDs; peer-reviewed draft sections |
| O01 | Setup | Samet | Publish the public repository and invite the team | Public repository created; write invitations sent to the verified accounts; acceptance checked separately; license remains a team decision |

Use [research issue templates](../.github/ISSUE_TEMPLATE/research_task.md) and [decision records](../research/templates/decision-record.md) as work begins. Live task state and assignments belong in [GitHub issues](https://github.com/mathissdupont/swarm-rejoin/issues). The table above is a scope map, not an automatically synchronized issue-status report.

## Bounded next gate - 2026-11-27 replan

An initial [D01 contract](14-recovery-and-role-contract.md) and [originality/decision analysis](../research/reports/Originality_Assessment_2026-11-27.md) are now authored. D01/#12 remains open: Ceren must validate navigation-readiness branches, Samet must check installer-consistent fallback paths, and Halil must check generic contingency-aware B3 and recourse. This replaces asking for another blank dependency table; it does not imply independent acceptance or implementation.

**Exploratory implementation follow-up:** The [executable fixture](16-prototype-quickstart.md) supplies real TUF verification, modeled lifecycle/fallback, navigation-context role gates and tests. It does not close D01/D03 or implement the full scenario catalog. Samet's next work is an actual process/persistent-state installer; Ceren's is a justified sensor/truth generator; Halil's is mission/nominal/contingency evaluation. Do not mark those complete from the fixture's authored reports.

Use the [30 November-2 December contribution gate](12-contribution-and-decision-gate.md) and [dated roadmap with owners](07-roadmap-and-team.md). Deliver the update/navigation dependency contract, justified monitor assumptions and B3/P hand traces through existing R01/R02/R03/R04/D01/D03 tasks. R05/R06 record the contribution decision and actual advisor response; they are not complete merely because this plan exists. Park optional candidate work unless the gate requires it. No issue state or peer acceptance is changed by this local roadmap.

## Integration acceptance - 2 December 2026

The [maintainer-assisted integration review](../research/reviews/2026-12-02-integration-review.md) accepts the authored R02, R04 and R09/T4 desk deliverables and defines the corresponding #2/#4/#7 completion boundary. The older table above is a historical task index, not a synchronized status feed. R01/R07 acceptance, the R11 advisor question, final topic/contribution decision, and validated D01/D03 contracts remain open. All integrated reports preserve their source-reading and empirical limits; no final research report or advisor approval is inferred.

## Research deliverable closeout - 2 December 2026

Under Samet's subsequent explicit instruction to close deliverable research work, the [technical closeout review](../research/reviews/2026-12-02-research-closeout-review.md) accepts R07/#5, R05/#10 and R11/#9 as assisted desk deliverables. The still-unasked R11 advisor question is transferred to existing R06/#11, not marked answered. The [ADR 0005 proposal](decisions/0005-research-closeout-proposal.md) and [research protocol](../research/reports/Research_Protocol_2026-12-02.md) supply a single question, a bounded navigation-model proposal, strong comparators, three designed hand cases and metric accounting.

Keep #1 open for its required source/another-author review; #11 for the actual advisor/scope decision; #12/#13 for actual model/contract cross-review and final topic-specific acceptance. Do not recreate the delivered research notes or require experimental success before accepting authored candidate assessments. This does not declare the entire research stage complete or invent teammate acceptance.
