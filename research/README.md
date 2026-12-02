# Research workspace

Begin with the [literature protocol](../docs/03-literature-review-protocol.md). The registry and matrix track starting references; they do not represent completed team reviews.

Use the [paper note](templates/paper-note.md), [experiment report](templates/experiment-report.md), [meeting note](templates/meeting-note.md), and [decision record](templates/decision-record.md) templates. Copy a template into a dated/topic-specific file and replace placeholders with evidence. Never turn a planned meeting or experiment into a completed record without doing it.

Keep all research and source records in this repository. The [central source library](library/README.md) indexes full Markdown text and original PDFs where archiving is permitted and retrieval succeeds. It also records missing files, access failures, and unresolved redistribution rights. Preserve provenance, original licenses, retrieval dates, versions, and checksums. Downloading or converting a file does not change its reading status. Keep all authored research notes in English.

## R03 navigation evidence report

See the [GNSS/IMU integrity research report](reports/R03_GNSS_IMU_Integrity_Research_Report.md) for the proposed monitor, navigation evidence contract, primary-source note drafts, and calibration/fault plan. Imported on 2026-10-31; full-text confirmation and sensor-specific parameter justification remain pending. No experimental results are claimed.

The [2026-11-01 independent review](reviews/2026-11-01-r03-review.md) checks selected source passages, bibliographic metadata, file identity, and theoretical threshold arithmetic. It identifies remaining primary-source, sensor-model, schema, and recovery-integration work. The review does not certify empirical performance or change issue #3's administrative closure.

## R02 secure-update foundations

The [source-based R02 starting note](reports/R02_Secure_Update_Foundations.md), prepared 2026-11-10, answers the initial update-authority, manifest, verification, recovery, and GNSS-time questions and includes two designed failure traces. It is an assisted draft with explicit remaining work; no handwritten material, implementation results, or independent cross-review are claimed.

The [2026-11-16 verification-library desk assessment](reports/R02_Verification_Library_Assessment.md) compares responsibility levels and recommends Python-TUF 7.0.1 as a first reference for later evaluation. R02 now also includes a mechanism/threat table and explicit fallback/downgrade examples. [Halil Abacı's cross-review](reviews/2026-11-30-r02-halil-review.md) covers the source interpretations, mechanism/threat table and both failure traces. The [2 December integration review](reviews/2026-12-02-integration-review.md) accepts this desk deliverable; topic/model/experiment acceptance remains separate.

**Author-stage handoff checked 2026-11-27:** all four R02 authored research deliverables are linked in section 11 of the foundations report. Another-author acceptance remains separate. Numerical budgets, a final executable schema and behavioral experiments belong to subsequent design/implementation work, not an indefinite extension of Samet's initial literature task.

## R04 swarm rejoining and mission-aware updates

Halil Abacı's [R04 report](reports/R04_Main_Report.md), [five reading notes](reports/R04_Reading_Notes.md), and [targeted search and screening log](literature/R04_Search_Log.md) provide author-stage evidence for [issue #4](https://github.com/mathissdupont/swarm-rejoin/issues/4). The report proposes a deterministic static comparator, nominal planning and a stronger generic contingency-aware comparison under the same project constraints. Independent team cross-review is pending.

## Research closeout

The [2026-11-16 closeout assessment](reports/Research_Closeout_Assessment_2026-11-16.md) records checked issue/artifact status, a main-question/fallback recommendation, nearest-work evidence and exact remaining research acceptance gaps. It is not a completed team meeting, advisor decision or implementation report.

For current status, use the [2 December integration review](reviews/2026-12-02-integration-review.md) and [research-closeout technical review](reviews/2026-12-02-research-closeout-review.md). The latter checks selected R07 and nearest-work source claims, re-derives the holdover bound, and separates remaining literature acceptance from topic/advisor and model/evaluation decisions. The research stage and final synthesis are still pending; missing experiments do not indefinitely reopen completed candidate assessments.

The [single-question decision proposal](../docs/decisions/0005-research-closeout-proposal.md) and [concrete model/evaluation protocol](reports/Research_Protocol_2026-12-02.md) consolidate the next review into one inspectable package. R07, the six-topic comparison and the benchmark candidate have maintainer-authorized assisted desk acceptance; no human cross-review, advisor answer or completed research gate is invented. The advisor question is tracked in #11; #1/#12/#13 retain their unsatisfied source/team-review requirements.

## Additional assigned research - 2026-11-27

Samet's authored candidate deliverables are in [R08/T3](reports/R08_T3_Navigation_Configuration_Assessment.md) and [R10/T5](reports/R10_T5_Navigation_Recovery_Assessment.md). A [six-topic comparison](reports/R05_Topic_Comparison.md) prepares the advisor decision without claiming it occurred. The [T6 assessment](reports/R11_T6_Joint_Fault_Benchmark_Assessment.md) compares existing coverage and proposes a minimal reusable study; the advisor question is still unanswered.

The [nearest-work comparison](reports/R01_Closest_Work_Comparison.md) links the RASUES author-stage review and the additional Dong pre-proof and NeRTA method/evaluation evidence. It records the remaining validation and cross-review work. The new source records include a permitted original MIXED-SENSE PDF/Markdown pair, pinned Flagger/PX4 source documents, and honest access-blocked records for two additional papers. Archiving and authored review do not replace independent team acceptance.

## Supplied survey texts

[Ceren Tolunay's literature folder](literature/cerentolunay/README.md) contains three original PDFs and their full-document Markdown transcriptions. These imports are reading material, not completed scientific reviews.

## R07 update freshness under GNSS time faults

The [R07 research report](reports/R07_Secure_Update_Freshness_Research_Report.md), [claim/evidence and literature matrix](reports/R07_Claim_Evidence_and_Literature_Matrix.md), and [review handoff](reports/R07_Review_Handoff.md) provide an authored candidate assessment dated 2026-11-29. The [contributor working PDF](reports/supporting/r07/README.md) is preserved with notebook images. Strong baselines, explicit defer/censor semantics and refutation conditions are specified; no experiment, independent acceptance, merge or Issue #5 closure is implied.

## R09 cooperative localization during rolling updates

The [T4 candidate assessment](reports/R09_T4_Cooperative_Localization_Rollout_Assessment.md) specifies a pairwise DMV estimator, directional release and role compatibility, a checked four-vehicle sequence and a matched evaluation plan. The [R09 search log](literature/search-log.md#r09--cooperative-localization-and-rolling-updates--2026-12-01) records source access and screening. Physical service dependencies, measured performance and independent review remain open.

## R11 joint-fault benchmark follow-up

The [R11 candidate assessment](reports/R11_Candidate_Assessment.md) extends the original T6 assessment with a staged design, an independent outcome-labeling plan and a minimal reproducibility package. The [search and access log](literature/R11_Search_Log.md) records overlap, reading depth and artifact availability. The study and advisor decision remain pending.
