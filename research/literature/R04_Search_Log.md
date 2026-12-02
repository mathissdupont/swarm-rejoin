# R04 — Literature Search Log

**Project:** SWARM-REJOIN · **Issue:** #4 · **Date:** 2026-12-01 (Europe/Istanbul)

## 1. Scope and provenance

This is a targeted discovery and screening log, not a completed systematic review. Five core papers were supplied as full-text attachments before the discovery pass. The opening NeRTA session checked the attached sources and records no external query. The original acquisition history is unknown. Sections 2–4 preserve discovery recorded in the supplied R04 study-session log. The submission check independently verified selected sources in section 5. Section 6 retains a separate query list recovered from the earlier study conversation and records checks of two related publications. No IEEE Xplore/ACM DL/Google Scholar native search was performed. Public web search returned a merged result set per batch, so exact per-query hit counts, ranks and attribution are unknown. No count is invented. Search-engine default relevance order; no explicit date/domain filter. Intended manual publication window 2020–2026; close 2017/2018 exceptions allowed. No language filter applied; English search terms used. Duplicate titles/DOIs are consolidated below. The study-session search was performed outside the repository. This copy is the author-stage submission.

## 2. Executed query log

All rows: date 2026-12-01; platform ChatGPT public web search (fast search); filters none; ordering provider default; total count `unknown`; per-query result ordering and exact attribution `unknown` (batched retrieval). Q01–Q09 were one batch, Q10–Q14 another batch. These are exact input strings.

| ID | Exact query | Purpose |
|---|---|---|
| Q01 | `("UAV swarm" OR "multi-robot") reconnection identity management role eligibility task reassignment` | Re-admission and role authorization |
| Q02 | `("robotic swarm" OR "robot fleet") ("rolling update" OR "over-the-air programming" OR "dynamic software update") rollback mission continuity` | Update continuity and rollback |
| Q03 | `"cooperative localization" "measurement scheduling" resource-constrained intermittent measurements` | Navigation measurement availability |
| Q04 | `"multi-robot task allocation" capability loss component failures contingency planning` | Resilient task allocation |
| Q05 | `"robot swarm" fault detection false positives ground truth fault injection` | Controlled fault experiments |
| Q06 | `"Dynamic Multi-Robot Task Allocation under Uncertainty and Temporal Constraints" Choudhury` | Verify D05 supporting source |
| Q07 | `"A Framework for Simultaneous Task Allocation and Planning under Uncertainty" Faruq` | Verify D05 supporting source |
| Q08 | `"Over-the-Air Updates for Robotic Swarms" Varadharajan` | Older update candidate |
| Q09 | `"Generic, scalable and decentralized fault detection for robot swarms" Tarapore` | Older fault-method candidate |
| Q10 | `"Scheduling Dynamic Software Updates in Mobile Robots" NeRTA El Yaacoub` | Core bibliographic verification |
| Q11 | `"RobOTAP" Abadie over-the-air programming robotic swarms` | Core bibliographic verification |
| Q12 | `"A Resilient and Energy-Aware Task Allocation Framework" Notomista` | Core bibliographic verification |
| Q13 | `"multi-robot task allocation" "capability" failure reallocation heterogeneous robots` | Additional resilient allocation candidates |
| Q14 | `"robot fleet" "rolling update" ROS software update` | Additional fleet update candidates |

## 3. Deduplicated screening register

This register is a selected set of relevant surfaced records, not a census of all returned hits. Inclusion denotes inclusion in the review or as a supplementary reference, not executable comparison status. Where only a result snippet or publication abstract was accessible, do not infer full-text findings. The exact query-to-hit mapping is not available from the merged output; batch provenance is recorded instead.

| Source / persistent ID | Provenance | Decision | Reason | Access / review depth |
|---|---|---|---|---|
| NeRTA — 10.1145/3623676; https://epub.uni-regensburg.de/55328/ | Supplied PDF; batch 2 | Include — core | Update opportunity selection; different target and scheduling model | Supplied full text; institutional record surfaced |
| Yan et al. — 10.1109/LRA.2020.2969916; arXiv:1912.04709; https://escholarship.org/uc/item/0b158460 | Supplied PDF; batch 1 | Include — core | Measurement scheduling and estimator membership; not security | Supplied full text; repository record surfaced |
| RobOTAP — 10.1109/CrystalFreeIoT62484.2024.00012; https://hal.science/hal-04581750 | Supplied PDF; batch 2 | Include — core | Stage costs and secure MCU update | Supplied full text; Inria activity record surfaced (https://rex-radar.inria.fr/report/2024/aio/index.html) |
| Dong et al. — 10.1016/j.bcra.2026.100439 | Supplied PDF; batch 1 | Include — core | Secure reconnection under differing trust assumptions | Supplied pre-proof; DOI result surfaced; figure graphics missing in supplied rendering |
| Notomista et al. — 10.1109/TRO.2021.3102379; arXiv:2105.05586v1; https://ieeexplore.ieee.org/document/9531464/ | Supplied PDF; batch 2 | Include — core | Capability-aware task allocation and reallocation | Supplied full text; IEEE/arXiv record surfaced |
| Varadharajan et al. — 10.1109/MS.2018.111095718; https://espace2.etsmtl.ca/id/eprint/18907/ | Batch 1 | Include — supplementary | 2018 exception; swarm version transitions, patches and physical small-swarm experiment | Institutional accepted-version record opened; accepted PDF linked, not re-read in this pass |
| Tarapore et al. — 10.1371/journal.pone.0182058 | Batch 1 | Include — supplementary | 2017 exception; fault detection, independent scenario labels, false alarms and latency | Publisher HTML opened, relevant Methods/Results/Discussion inspected |
| Choudhury et al. — arXiv:2005.13109; https://roboticsconference.org/2020/program/papers/68.html | Batch 1 | Include — supplementary | Planning under uncertainty; tree-search overview | RSS abstract and preprint metadata surfaced; full method not re-read |
| Faruq et al. — 10.1145/3665499 | Batch 1 | Include — supplementary, initial screening | Task allocation and planning under potential failure | Institutional abstract surfaced; direct open returned HTTP 403; author PDF linked; detailed method not revalidated |
| A Measurement Scheduling Method for Multi-vehicle Cooperative Localization Considering State Correlation — https://www.sciencedirect.com/science/article/pii/S2214209623001122 | Batch 1 | Uncertain — screen further | Related estimator scheduling; exact assumptions not yet compared | Search snippet only; DOI not verified |
| Yang et al. — 10.3390/machines14111326 | Batch 2 | Initially uncertain; now included as supplementary | Capability-aware event-triggered allocation with different sensors and objectives | Initial snippet. Publisher §§2–4 and DOI checked during submission follow-up |
| Should we get involved? impact of human collaboration and intervention on multi-robot teams — https://doi.org/10.3389/frobt.2025.1526287 | Batch 2 | Exclude from current core, provisional | Human intervention is a different emphasis; no matching joint update/navigation mechanism established at snippet level | Search snippet only; not a definitive full-text exclusion |
| Tarapore dataset — https://zenodo.org/records/831471 | Batch 1 | Supplementary data record, not an independent paper | Potentially useful independent fault-evaluation data provenance | Repository metadata surfaced; data not downloaded or analyzed |
| Choudhury journal version — https://iliad.stanford.edu/pdfs/publications/choudhury2022dynamic.pdf | Batch 1 | Related version, not counted as independent evidence | Same research line; avoid double counting | Search metadata only; version differences not analyzed |

Public mirrors and secondary bibliographic aggregators of included studies are not counted as separate papers. The ROS/Kubernetes lead was verified in the follow-up below. The 2025 hindsight-optimization lead remains pending.

## 4. Access checks and negative/contrary findings

- Varadharajan institutional record confirms an accepted version and an explicit 2018 publication date; the update mechanism differs from project Linux companion ground-activation policy. Detailed earlier timing claims are not reused until the accepted PDF is checked.
- Tarapore publisher HTML: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0182058, Methods and Discussion. Longer accumulation windows lower false-positive incidents but increase detection delay; experiments are simulated. Behavioral abnormality does not establish all security or sensor states.
- Faruq institutional record direct fetch: HTTP 403. Search abstract/author PDF link available; method-level claims remain pending.
- NeRTA §8: actual update not performed, high utilization and time slicing limit transfer.
- Yan §IV: processing all measurements improves performance at higher resource cost; greedy method is suboptimal; covariance is not adversarial trust.
- RobOTAP §V: acceleration trades off footprint; different binaries confound total times; role readiness not measured; fallback is future work.
- Dong §§8.3, 8.5: throughput declines as ledger grows; other ledgers may have lower latency; modeled energy rises with size. Strong trust assumptions and missing figure graphics limit interpretation.
- Notomista §§V-B, VI: MIQP has substantial relative solving cost; delayed allocations can affect control inputs; experiment uses simulated camera/flight features. Reactive allocation does not show the proposed lookahead benefit.

## 5. Submission follow-up — 2026-12-01

Platform: public web search through Codex. Provider default ordering and no date/domain filter. Returned counts, ranks and exact query-to-hit attribution are unknown. The searches below are a bounded check of the prior log and supplement, rather than a database-native search.

| Exact executed query | Follow-up purpose |
|---|---|
| `"A Framework for Simultaneous Task Allocation and Planning under Uncertainty" Faruq Lacerda Hawes Parker publication` | Verify Faruq publication and reach author PDF |
| `"Dynamic Multi-Robot Task Allocation under Uncertainty and Temporal Constraints" Choudhury RSS` | Verify conference paper |
| `"10.1016/j.bcra.2026.100439" "Creative Commons" Dong PDF` | Check accessible publication version and rights |
| `"Generic, scalable and decentralized fault detection for robot swarms" Tarapore controlled faults dataset PLOS` | Verify fault evaluation and dataset context |
| `"A Framework for Simultaneous Task Allocation and Planning under Uncertainty" Faruq cites multi robot planning contingencies reallocation reference 2025 2026` | Look for neighboring and citing methods |
| `"RobOTAP" "Over-the-Air Programming of Robotic Swarms" references Varadharajan later distributed programming update swarm publication` | Check related and subsequent swarm update work |
| `"Simulation of Multi-Robot Task Allocation and Planning" "Faruq" STAPU 2025 2026 citing` | Probe later planning work |
| `"RobOTAP: Over-the-Air Programming of Robotic Swarms" cites DotBot 2025 2026 firmware update` | Probe subsequent implementations |
| `"10.1016/j.bcra.2026.100439" Dong pdf downloadable version of record ScienceDirect 100439 Zhejiang` | Attempt to locate version of record |

| Source or link | Outcome and confidence |
|---|---|
| [Yang et al., DOI 10.3390/machines14111326](https://doi.org/10.3390/machines14111326) | Include as supplementary allocation evidence. Resolved the previously uncertain publisher hit. Publisher §§2–4 confirm reactive reassignment from supplied capability changes and evaluation in planar simulations. The method could inform a matched allocation subproblem. |
| [Faruq et al., DOI 10.1145/3665499](https://doi.org/10.1145/3665499) | Include. Author PDF was accessible and §5.3 verifies preemptive planning for likely reallocation states. Read §6 for the evaluation assumptions. Generic lookahead and recovery reallocation have established antecedents. |
| [Choudhury et al., RSS 2020](https://roboticsconference.org/2020/program/papers/68.html) | Include at abstract/overview depth. Crossref confirmed DOI 10.15607/RSS.2020.XVI.068. Related journal version remains the same study family for screening purposes. |
| [Dong pre-proof and acquisition record](../library/dong2026/README.md) | Local publisher pre-proof verified. The publication PDF route returned HTTP 403. Differences in rights and missing figure graphics are recorded. |
| [Inria AIO 2024 activity report, RobOTAP and DotBot entries](https://rex-radar.inria.fr/report/2024/aio/index.html) | A follow-on lead. The report discusses fallback in the broader platform. It cannot convert future work in the RobOTAP paper into that paper's tested result. Exact implemented recovery assumptions remain open. |
| [Faruq et al. author PDF references](https://www.cs.ox.ac.uk/david.parker/papers/taas-stapu.pdf) | Backward check followed the prior multi-robot temporal-logic task allocation line cited in its related work. Kept as a lead because activity/task assumptions must be verified before transferring comparisons. The forward title/citation searches surfaced project publication lists and related methods, with no verified direct end-to-end match. This limited check cannot establish absence. |
| [State-correlation measurement scheduling candidate](https://www.sciencedirect.com/science/article/pii/S2214209623001122) | Uncertain. Direct publication access returned HTTP 403; exact method remains unknown. |

## 6. Query trail recovered from study session 6 — 2026-12-01

The study conversation reports an initial ChatGPT public-web pass with the following exact query strings. It reports default relevance order, no platform date filter, an intended manual 2020–2026 window, with justified older exceptions, and English search terms. Independent tool-level results, exact counts and per-query provenance for this earlier pass are unknown. These rows document the reported search and do not add result counts or double-count duplicate queries from section 2.

| Earlier query | Exact string |
|---|---|
| S6-Q01 | `("UAV swarm" OR "multi-robot") ("verified reconnection" OR "re-admission" OR "reconnection") ("task reassignment" OR "role eligibility" OR "state synchronization" OR "identity management")` |
| S6-Q02 | `("robotic swarm" OR "robot fleet") ("rolling update" OR "over-the-air programming" OR "dynamic software update") ("mission continuity" OR "mixed versions" OR "rollback")` |
| S6-Q03 | `"cooperative localization" ("relative measurement scheduling" OR "landmark selection") ("intermittent measurements" OR "resource-constrained" OR observability)` |
| S6-Q04 | `"multi-robot task allocation" ("capability loss" OR "component failures") ("contingency planning" OR "task reassignment") heterogeneous` |
| S6-Q05 | `("robot swarm" OR "multi-robot") ("fault injection" OR "fault diagnosis") ("ground truth" OR "false positives" OR "hardware experiments")` |
| S6-Q06 | `"Over-the-Air Updates for Robotic Swarms" Varadharajan Buzz rollback` |
| S6-Q07 | `"Generic, scalable and decentralized fault detection for robot swarms" Tarapore` |
| S6-Q08 | `"Scheduling Dynamic Software Updates in Mobile Robots" NeRTA citing related robotic software update scheduling` |
| S6-Q09 | `"RobOTAP" "Over-the-Air Updates for Robotic Swarms" citation` |
| S6-Q10 | `"Measurement Scheduling for Cooperative Localization in Resource-Constrained Conditions" citing measurement selection` |

The following title checks were independently run on 2026-12-01 using Codex public web search with default ordering and no filters. Counts and per-query result ranks are unknown.

| Exact verification query | Decision and evidence |
|---|---|
| `"From Design to Deployment: Decentralized Coordination of Heterogeneous Robotic Teams" ROSBuzz St-Onge rolling updates version consensus runtime verification` | Include as supplementary. [St-Onge et al.](../library/stonge2020/README.md) §2.4.2 explicitly refers back to Varadharajan et al. for the update mechanism. §3 covers field task-allocation and coverage demonstrations. |
| `"Container Orchestration with Kubernetes for ROS-Based Robot Software" 2026 Applied Sciences readiness rolling update` | Include as supplementary. [Hopf et al.](../library/ros-kubernetes2026/README.md) §§3.2.1 and 4.4 cover workload-aware readiness and measured interruptions. Treat ROS/Kubernetes as a subsystem comparison. |
| `St-Onge Varadharajan "Over-the-Air Updates for Robotic Swarms" field experiments 30 robots ROSBuzz institutional accepted manuscript` | Confirm [Varadharajan et al.](../library/varadharajan2018/README.md). The field study uses four UAVs and thirty repetitions per configuration. Keep repetitions, vehicle count and simulated scale separate. |

The [Yang et al. publisher copy](../library/yang2026/README.md) lists Notomista et al. in reference 11. This verifies a citation connection and does not establish equivalence of the two methods.

## 7. Outstanding work and validity statement

Native IEEE Xplore, ACM DL and Scholar searches, exact result counts and ranked lists, full-text screening of pending candidates, exhaustive forward/backward citation tracking, deduplication across full result exports, and date-filtered reproducible screening are not complete. No PRISMA flow/count is claimed. Original supplied-paper discovery dates and historical search counts are unknown. No method was executed or validated here. The five core sources support the reading notes and comparator analysis. The remaining screening, source comparisons and proposed project choices await independent team review. The scope is a targeted search.
