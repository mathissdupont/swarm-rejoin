# R11 / T6 — Targeted literature and artifact search log

**Date:** 2026-12-02

**Companion:** [R11 candidate assessment](../reports/R11_Candidate_Assessment.md)

**Purpose:** Record the evidence search used in the R11 candidate assessment; distinguish search screening, full-text inspection, artifact access and reproduction.

## 1. Scope and limitations

This log consolidates the query and access records reported in the completed research sessions, rather than claiming a new search in the final drafting session. The reading sessions recorded sixteen query strings. The recorded platform was general web search and the recorded date was 2026-12-02. These queries were not rerun as a systematic search during the repository handoff. Filters: no additional date, language or domain filters were recorded; quoted terms and Boolean operators are retained as reported. Result counts were not measured. No independent IEEE Xplore, Scopus or Web of Science database search was performed. This is a targeted search, not an exhaustive review. Screened or inaccessible sources do not support the comparison claims. No artifact was executed and no experiment was reproduced.

## 2. Search queries

| ID | Exact recorded query | Access depth / result | Inclusion or exclusion and DOI/URL |
|---|---|---|---|
| Q01 | `"MIXED-SENSE" "motion capture" "PX4" sensor emulation source code dataset` | Previously supplied full text plus public repository listing/README | Include for sensor emulation and artifact availability: https://arxiv.org/pdf/2407.09342v1 ; https://github.com/CogniPilot/mixed_sense |
| Q02 | `("CoFI" OR "conformance and fault injection") "multi-RPAS" formation GNSS "communication" data` | Publisher full text, data availability | Include event/state modeling; request-only data, not verified open package. https://doi.org/10.3390/drones9020133 |
| Q03 | `("ROS 2" OR "PX4 SITL") "multi-UAV" "GNSS degradation" "link loss" "ground truth" benchmark artifact` | Search screening of PX4-related test environments; full match not verified | Exclude from evidence matrix pending full-text reading. Candidate locator: https://doi.org/10.3390/s26103188 |
| Q04 | `("safe rejoining" OR "swarm re-admission") ("failed activation" OR "authorized fallback") GNSS update fault` | Screening; direct match not verified | No included source; URL unknown. Not evidence of absence or priority. |
| Q05 | `("OTA" OR "over-the-air") ("interrupted download" OR "failed activation") signed update recovery fault-injection test repository` | Screening of OTA specifications and technical resources | Exclude unreviewed material from evidence matrix. Candidate locator: https://www.autosar.org/fileadmin/standards/R26-11/CP/AUTOSAR_CP_RS_FirmwareOverTheAir.pdf |
| Q06 | `("role eligibility" OR "mission service") "contingency-aware" robot fleet maintenance outage fault traces` | Screening; direct match not verified | No included source; URL unknown. Keep coverage question open. |
| Q07 | `"UAV" "fault dataset" "ground truth" "raw" "evaluation metrics" ALFA` | Author PDF §§3–4, relevant figures/tables, public README | Include ALFA for labels/data organization and metrics, not S14 equivalence: https://doi.org/10.1177/0278364920966642 |
| Q08 | `("swarm" OR "multi-robot") reusable benchmark "fault injection" "scenario configuration" seed coverage` | Screening; followed by broader query Q10 | No additional standalone full-text source selected; URL unknown. |
| Q09 | `ALFA dataset Keipour 12707963 figshare Carnegie Mellon files raw processed` | Full paper and README available; dataset archive access error | Include dataset description only; actual raw archive access unknown. https://doi.org/10.1184/R1/12707963 |
| Q10 | `multi robot swarm fault injection benchmark simulation reproducibility dataset fault tolerance robot swarm ARGoS` | Tarapore et al. full text; Zenodo archive listing | Include swarm fault evaluation and publicly listed artifacts. https://doi.org/10.1371/journal.pone.0182058 ; https://zenodo.org/records/831471 |
| Q11 | `UAV swarm network simulator benchmark communication failures GNSS fault open source simulation` | Screening; publisher page for *Network analysis of decentralized fault-tolerant UAV swarm coordination in critical missions* returned 403 | Exclude because full text was not verified/read. https://www.sciencedirect.com/org/science/article/pii/S2564493924000274 |
| Q12 | `secure OTA update recovery test suite open source Uptane A/B rollback integration tests` | Screening of OTA test/recovery repositories | No additional academically validated match; exclude from evidence matrix. Candidate locator: https://github.com/prasanth-vedula/Secure-Bootloader-OTA |
| Q13 | `NIST engineering statistics handbook full factorial designs two level factors interactions sequential experimentation screening design` | Full handbook §§5.3.3 and 5.3.3.3.1 | Include design selection and two-level factorial combinations. https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm |
| Q14 | `pilot experiments sequential experimentation factorial design simulation experiments interactions open access paper design of experiments simulation Kleijnen` | Chipman and Bingham full text, especially §§3, 6.2 | Include methodology for planned factorial simulation and pilot studies. https://doi.org/10.1002/cjs.11719 |
| Q15 | `factorial experiments interaction effects pilot experiment sequential design open access Montgomery NIST` | Screening of further methodology sources | NIST and Chipman/Bingham retained; no additional source used. https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm |
| Q16 | `Chipman Bingham Let's practice what we preach Planning and interpreting simulation studies design analysis experiments pilot study 10.1002/cjs.11719` | Follow-up verification of open full text and NIST guidance | Include as confirmation of Q13/Q14, not an independent new study. https://onlinelibrary.wiley.com/doi/full/10.1002/cjs.11719 |

## 3. Direct source and artifact access records (not search queries)

The five supplied PDFs were verified as readable in the early sessions. The recorded preparation/access date in the supplied context is 2026-12-01; sessions span 1–2 December. Public artifact checks below were reported on 2026-12-02. Exact experiment commits remain unknown unless subsequently established. Direct opens are not counted as additional search queries; the log records source-level access rather than asserting every individual page-open action is recoverable.

| Source / locator | Reading/access depth | Files and availability / decision |
|---|---|---|
| MIXED-SENSE arXiv v1 — https://arxiv.org/pdf/2407.09342v1 | Supplied 7-page PDF, §§III–VI, Figs. 2–5; same version also accessed online during figure discussion | Include independent motion-capture reference and emulation; one physical UAV, swarm evaluation future work. |
| https://github.com/CogniPilot/mixed_sense | Public listing/README | `Dockerfile`, `docker-compose.yml`, `mixed_sense_repos.yaml`, install/work directories reported accessible. Raw results and paper commit unknown. |
| CoFI — https://doi.org/10.3390/drones9020133 | Supplied 15-page publisher PDF, §§2–5, Table 5/Figs. 4–7; publisher data statement checked | Include state-transition methods. Data on request subject to restrictions, not verified open data. Code and raw records unknown. |
| RASUES — https://doi.org/10.1007/s10207-026-01233-1 | Supplied 18-page publisher PDF, §§4–7, Fig. 4/§5.4/Figs. 7–9 | Include separate update/evidence/recovery semantics. AWDT not implemented on selected TPM; rollback prevention outside scope. |
| https://github.com/abusm4n/rasues | Public listing/README | Docker/compose/Makefile/PCR reference files; legacy TPM container dependencies reported unavailable. Paper commit and raw timings unknown. |
| RobOTAP — https://hal.science/hal-04581750 ; https://doi.org/10.1109/CrystalFreeIoT62484.2024.00012 | Supplied 7-page HAL v1 PDF including cover, §§III–VI, Figs. 1–7/Table I | Include staged transfer and separate cost metrics. Single-robot MCU experiment, automatic recovery future work; Table I and Fig. 7 differ on one total. |
| https://github.com/dotbots/DotBot-firmware | Public listing/README and referenced firmware/config/build files | Paper-matched version and raw measurements unknown. |
| NeRTA — https://doi.org/10.1145/3623676 ; https://epub.uni-regensburg.de/55328/ | Supplied 27-page ACM PDF, §§3.1–3.3, 6–8, Fig. 15/Table 3 | Include timing-stage distinctions and component comparisons. Actual update not executed in authors' evaluation. |
| https://github.com/ahmadadam96/NeRTA-TECS-replication-package | Public replication-package listing and instructions | Hackflight, MulticopterSim, dependencies and implementation notes; environment requirements documented. Exact commit and raw data completeness unknown. |
| ALFA — https://arxiv.org/pdf/1907.06268v2 ; https://doi.org/10.1177/0278364920966642 | Author full text §§3–4, Figs. 4–5/Tables 1–2 | Include data labels and evaluation ideas; not a GNSS/update fault dataset. |
| https://github.com/castacks/alfa-dataset ; https://doi.org/10.1184/R1/12707963 | README accessible; data DOI/archive returned access error (403 reported for CMU Kilthub) | Raw data was not downloaded or inspected. The source is used only for dataset organization and labels. |
| TUF — https://theupdateframework.github.io/specification/latest/ | Full specification §§2, 5; version 1.0.37 (2026-10-08) observed on access date | Include verification semantics. Latest URL can change; freeze exact version for experiments. |
| https://github.com/theupdateframework/python-tuf | Public repository listing/README | `tests`, `examples`, `tuf`, documentation; R11 dependency version not chosen. No local test executed. |
| Tarapore et al. — https://doi.org/10.1371/journal.pone.0182058 | Full text, experimental setup/faults/results/data availability; figure descriptions inspected, original graph images not verified separately | Include systematic simulated swarm fault comparison. |
| https://zenodo.org/records/831471 | Archive listing with download links/checksums | Publicly listed archive (~2.3 GB); contents not downloaded or executed. |
| Chipman and Bingham — https://doi.org/10.1002/cjs.11719 ; https://onlinelibrary.wiley.com/doi/full/10.1002/cjs.11719 | Publisher full text and author manuscript §3 | Include pilot and factorial design rationale. The R11 staged plan is a project adaptation. |
| NIST — https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm ; https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm | Full relevant handbook sections | Include choice of design and three-factor, two-level combinations. |

**Execution status for every row:** Not run by this review. Source-level claims describe authors' methods/results or accessible listings, not independently reproduced experiments. The study sessions used an offline project snapshot. The repository handoff checked the live issue and the corresponding reference documents.

## 4. Search conclusion and next steps

The reviewed literature establishes substantial overlap in sensor fault emulation, state-machine fault analysis, secure updates and attestation, timing, and multi-robot fault benchmarks. No complete match to the proposed R11 role/recovery/evaluation contract was verified in this bounded review. This is not proof that none exists. Broader database and citation-chain searches, closer artifact inspection, paper-version pinning and execution are remaining work where justified. Do not cite abstract-only or inaccessible candidates as support. The advisor question remains open.


## 5. Repository handoff verification — 2026-12-02

- Rechecked the original CoFI PDF and data-availability statement. The [library capture](../library/rodriguez2025/README.md) records the PDF version and checksum. The publication offers underlying data on request.
- Cross-checked the [Tarapore publisher PDF](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0182058&type=printable) and the paper's [Zenodo 831593 link](https://zenodo.org/records/831593) against the session's [831471 record](https://zenodo.org/records/831471). Both listings connect the data to the paper. Archive identity and complete contents were not checked. [Publisher-PDF archive record](../library/tarapore2017-swarm-faults/README.md).
- Rechecked the [ALFA author manuscript](https://arxiv.org/html/1907.06268v2), the [Chipman and Bingham author manuscript §3](https://arxiv.org/html/2111.13737) and the [NIST two-level design guidance](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm). Published Wiley PDF retrieval returned HTTP 403. The author manuscript supplied the pilot-method check. [Chipman and Bingham access record](../library/chipman-bingham2022-doe/README.md).
- Rechecked [TUF v1.0.37](../library/tuf-spec/README.md) and the project policy references. The baseline controls, ground-only activation boundary and seven existing catalog IDs match the current assessment base.
