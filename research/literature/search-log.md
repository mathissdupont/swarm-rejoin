# Search log

## Initial discovery pass — 2026-10-24

Method: general web discovery with follow-up opening of primary publisher, institutional, specification, and official documentation pages. This was not a direct exported IEEE/ACM/Scopus database search. Counts and rankings were not recorded, so none are reported. The seed registry is not an inclusion count.

The user's supplied DOI and PX4 guide were investigated first. The DOI's direct browser open failed, but publisher-indexed text and Crossref metadata were retrievable. Record this limitation instead of claiming a full paper review.

Representative exact discovery queries issued in this pass:

```text
"10.1016/j.bcra.2026.100439"
Uptane secure software updates vehicles 2016 paper rollback freeze mix and match attack
IETF SUIT RFC 9019 RFC 9124 firmware update manifest architecture
secure swarm UAV rejoining software update GNSS authentication rejoin
UAV swarm secure firmware update rejoining version compatibility interrupted update
robot fleet software update scheduling mission continuity rolling update research
UAV secure over the air update rollback recovery firmware research
"Scheduling Dynamic Software Updates in Mobile Robots" "10.1145"
site.ietf.org RFC 9334 remote attestation procedures architecture
site.nist.gov SP 800-193 platform firmware resiliency guidelines
site.ion.org "An INS Monitor" spoofers
"rejoining" "software update" swarm
"UAV" "re-admission" "update"
"UAV" "firmware" "recovery" "swarm"
```

Follow-ups included the official TUF specification, Uptane 2.1.0, RFCs 9019/9124/9334, the RASUES publisher page, the NeRTA institutional record, the ION abstract, and MAVLink documentation. Crossref bibliographic metadata was checked for Dong 2026, RASUES, NeRTA, the 2018 Uptane article, and a SEDA discovery candidate. SEDA was not retained in the initial registry because a directly useful full-text comparison was not performed.

The official Datatracker BibTeX exports for RFCs 9019, 9124, and 9334 were also retrieved to check citation metadata. This does not constitute reading their full technical content.

Some discoveries concerned UAVs delivering updates to other IoT devices, rather than updates to swarm members. These require transferability screening before inclusion. Search hits and unverified preprints were not promoted to supporting evidence merely because their titles appeared close.

## Next search round — not yet performed

Prioritize GNSS-aware update/rejoining interactions and swarms, not generic OTA security alone. Run the six streams in the [protocol](../../docs/03-literature-review-protocol.md), capture actual result exports/counts where available, deduplicate, and record inclusion/exclusion decisions.

## Alternative-topic discovery pass — 2026-10-24

Additional exact general-web queries:

```text
UAV swarm GNSS secure software update attestation rejoining navigation integrity firmware
robot fleet rolling software updates localization uncertainty mission scheduling
GNSS spoofing secure time firmware update freshness Uptane
site.gsc-europa.eu OSNMA service navigation message authentication position spoofing limitations
site.gsc-europa.eu OSNMA receiver software updates firmware
```

Retained three additional seed references: Uptane Deployment Best Practices 2.1.0 (selected secure-time passages), Yan et al. 2020 (institutional indexed abstract; direct opening returned HTTP 429), and the European GNSS Service Centre FAQ (selected OSNMA passages). The six-topic shortlist is a set of proposals informed by this discovery pass, not a completed gap analysis.

Crossref title, author, and publication metadata was additionally checked for Yan et al. 2020.

No database exports, full review counts, or novelty scores were produced in this pass.

## R03 verification pass - 2026-11-01

Purpose: inspect the research added in PR #14 and commit `5b63595`, rather than infer completion from issue closure. This was a targeted verification pass, not a new systematic search or completed full-text review.

Sources: three supplied PDFs, their provenance records, primary publisher/author pages, the ION 2016 abstract, and Crossref records for `10.3390/s25020358`, `10.3390/app13084819`, `10.1007/s41315-026-00528-9`, and `10.1109/TAES.2017.2739924`.

Representative exact queries:

```text
"A Comprehensive Survey on the Integrity of Localization Systems" 358
"An INS Monitor to Detect GNSS Spoofers" pdf
"A Comprehensive Review of GNSS/INS Integration Techniques" loosely coupled
"Tanil" "2739924" filetype:pdf
"An INS Monitor to Detect GNSS" site:illinoistech.edu
"An INS Monitor to Detect GNSS" site:vt.edu
```

Selected local-PDF passages and publisher material were checked; recorded file hashes and page counts were confirmed. MDPI browsing was rate-limited. The inherited Tanil 2018 author-PDF fetch returned 404 while indexed abstract text remained discoverable. Access limitations were retained rather than upgraded to a full review.

Four records and reading notes were added. No source was marked as a completed full-text review. See the [review record](../reviews/2026-11-01-r03-review.md) for source locations, independent arithmetic checks, and follow-up requirements. No database export or screened-study count was produced.

## Source-library capture and R02 foundations - 2026-11-10

Purpose: centralize all retained source records and capture permitted full text/PDFs, then prepare a source-based answer to the first R02 reading questions. This was not a new systematic review or a transcription of private handwritten notes.

All 20 retained sources now have local records. Fourteen have complete textual captures and eleven have original PDFs; Ceren's three supplied PDF/Markdown pairs are indexed in place. The [library manifest](../library/manifest.json) records exact paths, retrieval dates/versions, rights evidence, transformations, and hashes. Six record-only items retain observed access or redistribution gaps instead of claiming missing full text.

Checked official RFC Editor PDFs, NIST SP 800-series rights guidance, Uptane's official 2.1.0 PDFs and website license, permissive publisher/institutional article copies, and pinned upstream TUF/PX4/MAVLink Markdown/licenses. Ordinary HTTP retrieval produced access failures for some sources; no paywall or access-control bypass was used. Downloaded PDF bytes and page counts were verified. Conversion uses every PDF page and preserves original PDFs for layout-sensitive reading.

R02 re-examined selected RFC 9019, RFC 9124, Uptane Standard 2.1.0, and Uptane Deployment 2.1.0 passages. Its [starting note](../reports/R02_Secure_Update_Foundations.md) distinguishes established mechanisms, project choices, and two designed failure traces. Uptane section 7.10 already covers location-based updates, so no broad novelty claim about location-aware updating is introduced. No source was promoted to a completed full-text review by the archive operation.

## R02 synthesis and research closeout assessment - 2026-11-16

Purpose: finish the desk evidence for secure-update mechanisms and reference-library fit, deepen the nearest-work comparison, and identify actual research acceptance gaps. This was a targeted source/API review and issue audit, not a systematic search or an implementation study.

Accessed the official versioned Python-TUF 7.0.1 API/README, pinned upstream source at `49eb1da48c58cf0cbb0f2e490f7ad39fbd8c1f15`, and PyPI release metadata. Inspected `Updater` bootstrap/refresh/download responsibilities, its constructor, cache/concurrency conditions and configuration limits. The public constructor exposes no reference-clock argument; GNSS fault/independent-time integration therefore remains explicit follow-up work. Checked the cryptography 50.0.2 Ed25519 API and complete upstream RST source to distinguish a signing primitive from an update protocol.

Retained `python-tuf` and `cryptography-ed25519` as official references. The source library now has 22 records and 16 complete source-text captures, including the pinned Python-TUF README and the original Ed25519 RST file wrapped in Markdown. The RST's generated autodoc content is not expanded; direct versioned HTML retrieval returned HTTP 403. No standalone official PDF was located for these two references. Rights, exact versions, transformations and checksums are recorded; neither capture is labeled a complete API-manual review.

Read selected archived RASUES sections 3/3.1, 5.1-5.5, 6.1, 7 and 8-9, and NeRTA introduction/related-work, sections 3.1-3.2 and 8-9. Expanded both comparative notes with source sections/pages and remaining unknowns; no source was promoted to `full_review`. The checked passages clarify software-state/update overlap, low-level scheduling assumptions and the distinction between a modeled update task and an applied update. Dong's unresolved complete-text access remains a comparison limitation; no absence/novelty conclusion follows.

Checked live GitHub issues #1, #2, #3, #4, #10, #11 and #12 against local reports. R02 now has a mechanism/threat table, designed failure traces, explicit fallback/downgrade examples and a library desk assessment. Another-author review remains unrecorded. The [closeout assessment](../reports/Research_Closeout_Assessment_2026-11-16.md) records a proposed main question/fallback and finite acceptance gaps without closing research issues or claiming an advisor meeting.

A local ignored environment was installed only for package/API inspection; no project runtime dependency, verifier, simulator, signing/recovery experiment or benchmark was added. No study-screening count, reviewer approval or measured performance is inferred from these checks.

## Samet's remaining candidate assessments and literature acquisition - 2026-11-27

Purpose: deliver the authored T3/T5 candidate investigations, deepen the RASUES comparison, and prepare the shared topic/benchmark discussion. PR #18 was merged at Samet's explicit request. Its merge is not evidence of Ceren/Halil acceptance; the only submitted review at merge time was an automated quota-failure notice, not a substantive review.

Discovery used the web search tool with default returned ordering and no explicit year/domain filter. Exact queries:

```text
robot navigation configuration updates canary deployment regression testing software
robot localization estimator restart stale state recovery software update attestation
GNSS fault injection UAV benchmark software update recovery
```

This targeted pass did not generate a systematic database export, total screened-result count or saturation claim. Retained sources were checked against original publisher/arXiv pages, Crossref metadata where applicable, and official project source/license files. Technical claims were not taken from commercial guidance pages. Dagmont robot regression guidance and Service Robot Co. rollout guidance were not retained as technical evidence; unrelated change-control/regulatory and service-advertising hits were excluded. Other navigation surveys were not added merely to increase reference count.

| Retained record | Reason and reading depth | Acquisition result |
| --- | --- | --- |
| `pant2024` | Sensor-fault test-framework overlap; comparative main-text desk review I-VI, original figures/pages 2, 4, 5 and 6 checked | CC BY 4.0 confirmed via arXiv's license link. Original v1 PDF and all-page Markdown transcription archived; seven actual PDF pages, despite six-page submission commentary |
| `flagger-canary` | Existing staged promotion/rollback practice; official Canary analysis section | Complete Markdown and Apache-2.0 license archived at pinned commit `2a102257913e7267b229e3d8fd36c1a77dc96f6e`; no standalone official PDF located |
| `px4-local-position` | Timestamp/validity/reset semantics relevant to recovery evidence | Complete native message definition wrapped as Markdown plus BSD license, pinned commit `5819a3e0d748bb8631d8f528e1283ac20da9915d`; not a generated API manual or hardware result |
| `aljaafreh2026` | Navigation-reintegration overlap; selected publisher mode-management/discussion text | Publisher/Crossref confirm CC BY 4.0. Direct publisher and official CDN PDF requests returned HTTP 403. Record-only acquisition gap, not a full-text capture |
| `rodriguez2025` | Formation-state/fault-analysis overlap; abstract and selected CoFI/ConOps passages | Publisher/Crossref confirm CC BY 4.0. Publisher/CDN PDF retrieval returned HTTP 403. Record-only gap; no unexamined result treated as verified |

Previously archived RASUES material was reused in place, not downloaded/duplicated again. Main text sections 1-9 and Appendix A were read for the comparative desk note, with original protocol/evaluation/limitation PDF pages 7, 11 and 14 rendered and inspected. This completes an authored paper review, not experiment/proof reproduction or independent team review. Referenced neighboring schemes are leads rather than independently verified findings; forward/backward checking of the full nearest-work family remains limited. The source registry records this reading-depth change explicitly.

MIXED-SENSE's main text was also reviewed comparatively, including the constant-delay feasibility condition, physical setup and the future-work distinction. RASUES and MIXED-SENSE are the two author-stage deep-reading artifacts in this pass; neither status implies another author's approval, reproduced results or a completed systematic search.

The library now contains 27 source records, 19 complete source-text captures and 12 original PDFs. Complete capture describes a retained document/file, not every linked API expansion or a completed review of every source. Existing access/rights gaps, including Tanil/Dong, remain explicit. See the [topic comparison](../reports/R05_Topic_Comparison.md), [T3](../reports/R08_T3_Navigation_Configuration_Assessment.md), [T5](../reports/R10_T5_Navigation_Recovery_Assessment.md), [T6](../reports/R11_T6_Joint_Fault_Benchmark_Assessment.md) and [nearest-work table](../reports/R01_Closest_Work_Comparison.md). No simulator, detector, updater, physical flight or benchmark result was created.

## Entry template

Use this entry format:

```text
Date and reviewer:
Platform and exact query:
Filters, time range, and ordering:
Recorded results / export location:
Candidate identifier and duplicate family:
Screening decision and reason:
Full-text access and reviewed version:
Claims or table cells changed:
Next citation-chasing step:
```

## Targeted originality follow-up - 2026-11-27

Purpose: respond to the request for a defensible contribution and concrete roadmap, challenging the T1/T5 proposal rather than claiming novelty. Assisted preparation for Samet Ünsal. Web search used default ordering without date/domain filters. Exact queries from this follow-up:

```text
robot swarm software update recovery navigation evidence rejoining attestation state freshness
robot software rollback localization state reinitialization mission rejoining
"RobOTAP" swarm programming paper
"s41598-026-78674-0"
"OpenSwarm" "D2.4" firmware
"Over-the-Air Updates for Robotic Swarms" "rollback"
site:hal.science/hal-04581750 "RobOTAP"
"D2.4" "OpenSwarm" "2024" author
site:espace2.etsmtl.ca/id/eprint/18907 "Personal use" permission
site:inria.hal.science/hal-04581750 "Creative Commons"
```

| Retained ID | Selection / reading depth | Acquisition |
| --- | --- | --- |
| `varadharajan2018` | Closest swarm-OTA overlap; indexed update-strategy page | Record only: IEEE rights restriction, local timeout |
| `robotap2024` | Primary HAL protocol/implementation/conclusion passages; archive cover and protocol figure visually inspected | Original seven-page PDF plus complete Markdown; cover grants CC BY 4.0 |
| `openswarm-d24` | Official cover and executive summary, selected reading | Distribution restricted; record only |
| `shagor2026` | Publisher title/abstract and original Article in Press limitations | NC/ND workflow restriction recorded; no published full-text capture |

RobOTAP was also found in Inria's official 2024 AIO activity report; the HAL manuscript, not an unrelated DeepMind RoboTAP result, is the retained study. The Nature DOI resolves to the firmware-policy title recorded in the registry; the inconsistent earlier discovery label is not treated as another paper. Source versions and reading limits are explicit in the individual notes. ROSBuzz's 2020 follow-up (DOI 10.3389/frobt.2020.00051) is a citation-chasing lead, not a completed comparison. Commercial rollback guidance, bibliography aggregators and unrelated patent results were not used as mechanism evidence. Rights searches returning unrelated PDFs did not establish rights for our sources.

This is a targeted pass, not a systematic screening export or saturation finding. No total-screened count is asserted. Existing sources are reused in place. The library now has 31 records, 20 full-source Markdown captures and 13 original PDFs; these are storage counts, not reading completions. Three newly retained items are record-only. Full text is not mislabeled as archived when permissions or acquisition are unresolved.

The [bounded contribution gate](../../docs/12-contribution-and-decision-gate.md) and [roadmap](../../docs/07-roadmap-and-team.md) replace an open-ended research loop with a proposed 11 December decision. Ordinary freshness/invalidation is not automatically a research contribution. Final comparison must allow a competent static baseline to preserve a continuously running estimator. No code, model check, experiment, cross-review approval or advisor meeting was completed in this follow-up.

## Schedule acceleration requested on 2026-11-27

Samet requested a faster schedule after reviewing the initial roadmap. The working contribution/contract gate moves from 11 December to **2 December 2026**, using existing notes and designed traces rather than restarting research. The revised [roadmap](../../docs/07-roadmap-and-team.md) targets the first vertical prototype on 11 December and the core technical report/reproducibility package on **22 January 2027**. Later SITL is optional; the complete first thesis draft target is 26 February, with revisions before the provisional May deadline. This is a planning change, not additional research, a confirmed team-capacity estimate, advisor approval or completed work. The preceding search entry preserves the original target as history.

## Team explanation and originality challenge - 2026-11-27

Samet requested an explanation for the other authors and explicitly emphasized originality. Prepared the [team briefing](../../docs/13-team-brief.md), distinguishing routine engineering from a possible method or empirical contribution. No message was sent, meeting held or approval inferred. The 2 December working gate and accelerated roadmap are unchanged.

Targeted web searches used default ordering and no date/domain filters:

```text
"swarm" "software update" "navigation" "rejoining"
robot software update localization state continuity revalidation evidence
"Over-the-Air Updates for Robotic Swarms" rollback
"RobOTAP" "Over-the-Air Programming"
```

Reused the existing swarm-OTA, RobOTAP and RASUES records. The [institutional OTA publication page](https://pure.etsmtl.ca/en/publications/over-the-air-updates-for-robotic-swarms/) and Inria's official activity report corroborated the established swarm-update context; they were discovery/corroboration locations for existing studies, not additional retained papers. ROSBuzz remains a citation-chasing lead. An Internet-Draft, an evolving teaching page, commercial revalidation guidance and community posts appeared in the broad search; their original claims, status and dependencies were not reviewed and they were not used to substantiate originality or technical guarantees. No systematic result count or search-saturation claim is made.

No new source family or full-text capture was added. The briefing requires a justified difference against competent B3, actual observable evidence, section-specific nearest-work distinctions, held-out consequences and a refutation condition before claiming a new method. Routine stale-sample rejection alone is insufficient. Originality remains unresolved.

## Recovery-to-navigation readiness investigation - 2026-11-27

Purpose: respond to Samet's request to find a concrete originality candidate and perform the necessary research handoff. Assisted author-stage work; no independent approval. Web search used default ordering without date filters; explicit exclusions are part of the queries below.

```text
"cooperative localization" "software update"
"rolling updates" "multi-robot"
"swarm" "software updates" scheduling failure
robot software update scheduling mission capabilities recovery
"robot" "software updates" "scheduling" "swarm" -site:dev.to -site:academia.edu -site:patents.google.com
"rolling upgrade" "failure" "planning" paper
"multi-robot" "capability" "resilient" task allocation
"GNSS" "update scheduling" UAV
"secure updates" "task allocation" robots
"software updates" "recoverability" "robot"
"robot" "updates" "capability" "rollback" scheduling -site:dev.to -site:patents.google.com -site:github.com
```

Retained `notomista2021` from its original arXiv abstract, license link and Crossref metadata. Its v1 is dated 2021, while Crossref's journal publication is February 2022; do not silently conflate versions. The arXiv license grants distribution to arXiv, with no repository republication permission established. Record-only source, not an archived or fully reviewed paper. Its feature/capability resilience makes a generic contingency-aware comparator necessary.

Retained `swarmada-rollouts` as an official implementation/design reference, not a peer-reviewed evaluation. GitHub API resolved commit `8415495eff904b5d03c47ffdb263d895c0ed752a`. Captured the complete rollout API and two controller files as Markdown plus the unchanged Apache-2.0 license. Selected maximum-unavailability, failure pause and recovery sections were inspected, without building/running the code or auditing the full project. Three-file capture is not a whole-project archive. No official PDF was located for these source files.

Kubernetes' official disruption guide was inspected as context for existing count-based disruption budgets; no claim that those budgets model all rollout or involuntary failures was adopted. It is a contextual lead, not a retained new study or our implementation. Earlier NeRTA and cooperative-localization references were reused; the EWSN NeRTA version is a related-version lead rather than an additional independently reviewed study. Broader results included patents, commercial/blog guidance, general resilience work and unrelated news. They were not used as experimental evidence or to claim novelty; no numerical search-screening total or saturation is asserted.

Delivered the [D01 contract draft](../../docs/14-recovery-and-role-contract.md) and [originality/decision analysis](../reports/Originality_Assessment_2026-11-27.md). The worked table is an explicitly designed projected-capability fixture, not sensor simulation or measured performance. It distinguishes nominal from branch-aware choices and explicitly records that a generic contingency-aware planner can equal P. Navigation-readiness calibration and full adjacent-method review remain scientific blockers; no new-algorithm claim follows.

Storage totals: 33 source/library records, 21 complete named-source Markdown captures, 13 original PDFs. No new PDF was archived in this pass. The accelerated dates remain targets; no source review, model check, experiment, meeting or issue closure is fabricated.

## Implementation handoff and platform verification - 2026-11-27

At Samet's explicit request, merged PR #20 after checking its current head, passing CI, review submissions and inline threads. The only submitted review was a Copilot quota-failure notice; merge does not establish substantive peer approval or scientific acceptance. Merge revision: `807731f044472942e95d32fe3b9c11581d338439`.

Prepared [owners, implementation entry conditions and three simulation layers](../../docs/15-implementation-handoff.md). Platform verification used direct official PX4 Ubuntu, WSL2 and multi-vehicle guide URLs, not a new literature database search. Retained two setup records, with complete native Markdown at PX4-user_guide commit `2fa62338099f18fc3092197e856615eca94d2975`. Indexed the unchanged existing same-commit PX4 license in place; no duplicate license or old multi-vehicle capture was substituted.

The currently rendered Ubuntu guide and captured source differ in their listed Ubuntu versions. This discrepancy is explicit in the registry, source records and [selected-source note](notes/px4-setup.md); no unified tested toolchain is inferred. Choose and pin a matching toolchain at SITL entry. No official standalone setup PDFs were located.

Read-only local checks found Python 3.14.2 on Windows and registered Ubuntu/docker-desktop WSL2 distributions, both stopped. Their presence does not validate the Ubuntu release, packages, graphics, networking or SITL execution. No distribution, simulator or project runtime was installed or launched for this handoff.

Storage totals: 35 records, 23 complete named-source Markdown captures, 13 original PDFs. No new completed paper review, experiment, prototype or performance result is claimed. Reusable infrastructure may start now; integrated-model work targets 3 December after the shared 2 December contract/model decision. The existing novelty and independent-review gaps remain explicit.

## R07 time/freshness evidence pass - 2026-11-29

Owner context: Ceren Tolunay's supplied 2026-11-27 working document, prepared with source-based assistance; proposed joint lead Samet Ünsal. This is a bounded retrieval/screening pass, not a systematic-review completion or an independent cross-review. No database result count, citation-saturation claim or empirical result is recorded.

### Exact discovery queries

Platform: web search, default ranking, no year/domain restriction unless stated in the query; checked 2026-11-29. The search engine does not expose stable completeness or screened-result counts here.

- `"Time-based GNSS attack detection" Spanghero DOI`
- `"Towards Formal Security Verification" "UpKit" Ponsard full text`
- `"UpKit" Langiu 2019 pdf`
- `secure update disconnected clock uncertainty freeze attack Mercury TUF`
- `site.usenix.org Mercury Bandwidth-Effective Prevention Rollback Attacks 2017`
- `site.rfc-editor.org "offline" "firmware" "9124"`
- `"disconnected" "secure update" "time"`
- `"secure update" "clock" "uncertainty"`
- `"Trusted GNSS-Based Time Synchronization for Industry 4.0 Applications" DOI`
- `"Detecting GNSS Misbehavior" "10.1109"`

### Retrieval and screening

| Candidate / action | Decision and reason |
| --- | --- |
| RFC Editor 5905, 8915, 9124; TUF 1.0.37; Uptane deployment 2.1.0 | Retain normative/official time, freshness and offline-threat references. Existing captures reused; new RFC records created. RFC 5905 PDF endpoint returned 404; complete official plain text captured instead |
| Supplied NTP, TUF 2010, MUP, GNSS-family and UniSUF PDFs | Retain selected original passages; claims and publication identities checked. No complete formal proof/experiment rerun |
| UpKit author-hosted manuscript | Retain; original retrieved successfully. Request/device-bound double signature and current responding-server assumption make it a strong adjacent comparator, not a bare-nonce straw baseline |
| Ponsard/Darquennes publisher PDF | Retain; original retrieved successfully, section 4/Listings 2-3 checked. Partial verification scope recorded; Crossref DOI lookup unresolved, printed publisher DOI retained |
| Spanghero2025 and Spanghero2023 | Retain as related same-author study family, not independent replication. arXiv/ION/Crossref identify proceedings/journal links; supplied edition checksums retained |
| Mercury USENIX official abstract and BibTeX | Retain as nearest bandwidth/persistent-state lead; exact full method and performance not reviewed, no numeric result imported |
| Catuogno/Galdi survey, Margaria/Vesco industrial timing, existing RASUES | Retain at explicitly recorded scope/selected reading. Reuse existing RASUES PDF, whose hash matches supplied bytes; no duplicate archive |
| Generic how-to, commercial firmware blogs, patents and off-topic search hits | Do not promote to technical evidence; primary standards/papers used instead. No feature-absence or novelty inference from these hits |
| Trust-boundary smart-irrigation search hit | Not retained for R07 comparison in this pass: different application and not independently screened beyond discovery. Do not use its apparent clock-uncertainty wording to claim a literature gap is closed or absent |

Metadata matching: original PDF covers plus official RFC/arXiv/publisher/author/ION/USENIX records; Crossref queries for the retained DOI list. Crossref failed to resolve formal-UpKit and Margaria records in this pass; their direct publisher/PDF evidence is identified. No negative bibliographic existence claim follows from failed lookup.

Reference chasing was bounded to the supplied research bibliography and directly retrieved nearest update/time papers. A complete forward/backward citation closure has not been established. The [R07 assessment](../reports/R07_Secure_Update_Freshness_Research_Report.md) therefore retains a conditional characterization question and explicitly rejects any first-work or inherent hybrid-novelty claim.

## R04 swarm rejoining and mission-aware updates - 2026-12-01

The [R04 search log](R04_Search_Log.md) records actual study-session queries, a separate submission follow-up, candidate decisions and access limits. See the [comparative report](../reports/R04_Main_Report.md) and [full-text reading notes](../reports/R04_Reading_Notes.md) for assumptions and claim-level evidence. Native-database hit counts and comprehensive citation tracing remain unknown or incomplete.

## R09 — Cooperative localization and rolling updates — 2026-12-01

The candidate review started from five PDFs supplied for the R09 reading sessions. The dialogue then followed citations on intermittent cooperative localization, measurement scheduling and robot rollouts. The dialogue preserved example query strings but did not record exact per-query dates, filters, rankings or counts. On 2026-12-01 the handoff rechecked selected primary passages in the author manuscripts, publisher material and supplied IEEE journal PDF. It matched the PDF versions to the article records before extracting claims. This was a targeted web and citation follow-up with default web ordering and no date or language filters. Counts were not collected.

Exact queries from the 2026-12-01 follow-up include:

```text
robot fleet rolling software update cooperative localization measurement graph estimator uncertainty observability outage software maintenance multi robot swarm scheduling
"rolling updates" "cooperative localization" robots localization service version compatibility
"observer" "range-bearing" cooperative localization multirobot estimator software updates time sync robotics observability
"Container Orchestration with Kubernetes for ROS-Based Robot Software" Hopf MDPI DOI
"Energy-Efficient Distributed Cooperative Localization by Sensor and Communication Link Scheduling" 3562271 PDF full Hanyu Wang
"Energy-Efficient Multi-UAV Cooperative Localization by Measurement Scheduling" Wang Zhan ION DOI
```

| Candidate or study family | Disposition and access |
| --- | --- |
| Zhu and Kia DMV; Kia, Rounds and Martínez IMDCL; Kia et al. server-assisted method | Include selected author full-text sections. The original method and the imperfect-link alternatives answer different dependency questions. Keep one record per published study; each author manuscript is a version of its corresponding published article. |
| Huang et al.; Yan et al. | Include selected author full text for observability/consistency and measurement-selection assumptions. Keep Huang's relative-pose gauge analysis separate from the known-heading case evaluated here. |
| IEEE IoT Journal Wang et al. | Include selected passages from the supplied 15-page publisher PDF. The author's institutional access and the copy supplied for this work support reading. The publisher's rights notice restricts republication. Keep a [record only](../library/wang2025-cls/README.md). |
| ION GNSS+ Wang and Zhan | Exclude from evidence at this stage. The [publisher's abstract](https://www.ion.org/publications/abstract.cfm?articleID=20356) is accessible, and full text was not obtained. This is a different study from the IEEE IoT Journal paper. Method and results remain unverified for R09. |
| Varadharajan et al.; St-Onge et al. | Include the accepted manuscript and publisher text as related swarm update evidence. The shared ROSBuzz update lineage is not independent replication. The accepted IEEE paper has restricted redistribution. |
| Hopf et al.; El Yaacoub et al. | Include selected sections on ROS application readiness and controller scheduling, respectively. Preserve the distinction between the layer being updated and the validation environment. |
| Zhang and Shen, [Task-Oriented Network Ranging via Joint Graph and Schedule Design](https://arxiv.org/abs/2611.24702), and [Nonlinear observability analysis of multi-robot cooperative localization](https://www.sciencedirect.com/science/article/pii/S0167691122001323) | Uncertain adjacent leads from the follow-up. The preprint abstract and publisher landing page identify ranging and observability questions. They were not used as evidence for the update interface or ordering. Inspect their full models if the measurement/rank assumptions change. |

The [candidate assessment](../reports/R09_T4_Cooperative_Localization_Rollout_Assessment.md#3-nearest-work-and-transfer-limits) records exact passages, transfer limits and the smallest matched comparison. An independent screening review and broader forward citation search are pending. A targeted search cannot establish feature absence or a priority claim.

## R11 / T6 source preparation — 2026-12-01

Purpose was to obtain reading material and identify artifact leads for [Issue #9](https://github.com/mathissdupont/swarm-rejoin/issues/9). The preparation used general web discovery followed by publisher, author and repository landing pages. Default ordering, no date or language filters, no measured hit counts. Example queries actually issued:

```text
CoFI Rodriguez 2025 collective fault identification UAV swarm GNSS communication energy formation fault injection pdf DOI
RASUES Usman bridging remote attestation secure software updates embedded systems 2026 open access pdf
ALFA A Dataset for UAV Fault and Anomaly Detection Keipour primary arxiv exact ground truth logs NASA Carnegie Mellon dataset
robotics reproducible benchmark gazebo multi robot swarm fault injection communication localization code benchmark fault scenarios UAV swarm CoFI experimental artifact
UAV swarm GNSS communication loss simulated benchmark dataset open reproducible software update recovery SITL signed OTA RobotAP comparative simulation
```

- [CoFI publisher text](https://www.mdpi.com/2504-446X/9/2/133) and [publisher PDF](https://www.mdpi.com/2504-446X/9/2/133/pdf). Retain for selected reading. The PDF endpoint served a valid 15-page publisher PDF during this pass. Its notice verifies CC BY 4.0. See the [library record](../library/rodriguez2025/README.md) for version and checksums. The data-availability statement describes access on request. No underlying dataset or repeatable code package was verified.
- [ALFA author manuscript v2](https://arxiv.org/html/1907.06268v2) and [author dataset record](https://doi.org/10.1184/R1/12707963). Keep as a lead for trace formats and fault labels. The author manuscript and tool repository landing page were available. No dataset files were downloaded or run. Its fixed-wing actuator fault labels do not establish coverage of the R11 navigation, update and team-service combination.
- Reuse the existing MIXED-SENSE, RASUES, RobOTAP and NeRTA PDF captures for the reading sequence. The prepared readings provide hypotheses and comparison points. No output from a third-party benchmark was reproduced in this source preparation.

The [R11 search and artifact access log](R11_Search_Log.md) records the subsequent 2 December reading-session queries and repository handoff verification.

## Executable exploratory fixture - 2026-11-27

Samet instructed the implementation work to proceed and then to continue. Delivered the [verification/lifecycle fixture](../../docs/16-prototype-quickstart.md) and [exploratory implementation decision](../../docs/decisions/0004-exploratory-verification-fixture.md). The shared navigation/mission gate remains open; this fixture uses authored evidence and modeled operational/health observations.

Consulted the official [Python-TUF 7.0.1 Updater API](https://theupdateframework.readthedocs.io/en/v7.0.1/api/tuf.ngclient.updater.html) directly, plus installed matching Updater, FetcherInterface, Metadata/Root/Targets/Snapshot/Timestamp/TargetFile declarations and the securesystemslib signing API. The implementation uses the actual client refresh/download flow and real library-generated Ed25519 signatures. Existing `python-tuf` and signing-library records are reused; there is no new paper or archived full API manual. Storage totals are unchanged.

The local editable installation and a clean non-editable installation in a temporary environment both passed the 55-test suite (44 prototype tests plus 11 source-library tests) and the CLI scenario on Windows/Python 3.14.2. A Windows/Linux, Python 3.12/3.14 CI matrix is configured; its results must be checked separately. The clean environment used `requirements-runtime.txt` constraints. No private key was written to disk or version control. These are integration-test observations, not navigation experiments, comparative policy measurements or scientific evidence of novelty.

The nine-event scenario includes incomplete-download rejection, modeled candidate failure, authorized fallback, refusal of old-session navigation evidence, a current-fixture-evidence grant after modeled departure, and expiry. Repeated executions produced identical event/label traces despite fresh cryptographic keys. Authored independent labels are stored separately from policy inputs; they are not true physical position/error measurements. Runtime output records revision/dirty state, configuration/seed, dependencies/platform, source/artifact hashes and public metadata. Real process recovery, protected persistence, GNSS/IMU generation, mission allocation and PX4 remain unimplemented.
