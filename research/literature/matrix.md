# Literature matrix

Updated on 2026-12-01. The registry contains **58 references**, including eight entries added for R09. Reading depth differs by source. This is a registry count. `Unknown` indicates an unexamined feature.

Metadata, access details, and proposed leads are in [sources.json](sources.json); citation records are in [references.bib](references.bib).

Full-text/PDF storage and acquisition gaps are indexed separately in the [source library](../library/README.md), established 2026-11-10. A later capture does not retroactively change the reading depth recorded in this matrix.

| ID | Type / reviewed material | Directly supported relevance | Still to check |
| --- | --- | --- | --- |
| `dong2026` | Journal; abstract and retrieved reconnection sections | Reconnection includes identity, program integrity, and task-behavior checks | GNSS confidence, update lifecycle/recovery, version dependencies, role decisions, exact trust assumptions |
| `usman2026` | Journal; comparative author-stage desk review of main text/appendix, selected original figures inspected | Update/attestation phases, A/B recovery, measured protocol-operation context and explicit security limits | No result/proof reproduction or independent cross-review; matched trust/navigation/mission assumptions still needed |
| `yaacoub2023` | Journal; selected full-text target/update-model/limitation passages | Scheduler-dependent idle-time scheduling; evaluation models update duration rather than applying an actual update | Full algorithm/proof/experiment review and matched comparison to ground-only companion updates |
| `kuppusamy2018` | Journal; publisher abstract/metadata | Compromise-resilient vehicle update framework | Mechanisms and experiments in the full article; distinguish article from normative specification |
| `tuf-spec` | Official specification; version and overview | Secure update reference, observed version 1.0.37 | Exact expiration, metadata consistency, rollback, and key-rotation requirements for any reused implementation |
| `uptane-standard` | Official versioned specification; selected passages | Vehicle update procedures and secure time requirements | Target/role compatibility mapping, offline behavior, recovery details, and full conformance obligations |
| `rfc9019` | Informational RFC; selected architecture passages | Update architecture and actors; transport-independent manifest concept | Detailed deployment constraints and how to adapt without claiming conformance |
| `rfc9124` | Informational RFC; abstract/element outline | Manifest information model includes sequence, targeting, digests, dependencies and expiration | Exact semantics relevant to the MVP, including safe recovery authorizations |
| `rfc9334` | Informational RFC; vocabulary passages | Separates attester, verifier, relying party and appraisal | What trust anchor could support running-state evidence in this project |
| `nist193` | Technical guideline; official abstract | Firmware resiliency framed around protection, detection and recovery | Requirements applicable beyond the abstract; hardware/platform limitations |
| `tanil2016` | Conference paper; publisher abstract | INS/GNSS innovation-based spoofing monitoring | Full access, estimator assumptions, false-alarm behavior, and transfer limits from aircraft approaches to small UAV scenarios |
| `px4-multi` | Official guide; selected passages | Multi-vehicle simulation starting point | Tested environment, pinned revision, resource use, and chosen integration interfaces |
| `mavlink-signing` | Official guide; selected passages | Message authentication mechanism to inspect during integration | Actual support/configuration in the chosen stack; it does not replace artifact or runtime checks |
| `uptane-deployment` | Official versioned guide; section 3.1 | Discusses secure-time requirements, ahead/behind clocks, and risks of civilian GPS time | Applicability to bounded swarm disconnections and exact policy comparison |
| `yan2020` | Journal, author full text §§II–III, Algorithm 1 and Remark 2, selected §IV | Measurement scheduling under resource constraints with a cooperative EKF | Transfer to DMV software rollout, which this paper does not evaluate |
| `galileo-faq` | Official FAQ; selected passages | Distinguishes OSNMA navigation-data authentication from full PVT authentication | Receiver requirements and feasibility; no receiver implementation is implied |
| `maharmeh2025` | Survey; selected supplied-PDF passages and metadata | Supports R03's error taxonomy and separation of monitoring from error bounds | Full review and original-method follow-up remain pending |
| `boguspayev2023` | Survey; selected supplied-PDF integration passages | Supports loose/tight measurement-interface background; detailed deep-coupling treatment is excluded | No demonstrated optimality of the proposed UAV estimator |
| `alipour2026` | Survey; selected publisher/PDF passages | Supports the estimator/map/sensor taxonomy | No validation of a secure-update or swarm-rejoining policy |
| `tanil2018` | Original journal method; metadata and indexed abstract | Tightly coupled innovation monitoring in an aircraft example | Exact detector/window parameters and original equations remain unverified; candidate PDF fetch failed |

| `python-tuf` | Official v7.0.1 README/API and selected source | Native TUF client workflow, bootstrap trust, metadata verification and verified target download | GNSS-independent time integration, installer/recovery behavior and target-board feasibility remain untested |
| `cryptography-ed25519` | Official 50.0.2 sign/verify passages and upstream RST | Signature primitive API, not a complete updater | Authorization/freshness/persistence/installation policies would still need a separate design |
| `pant2024` | Author preprint; comparative main-text desk review and selected original figures | Mixed-reality sensor-fault framework, timing assumptions and single-real-UAV demonstration | Future swarm use is distinct from demonstrated scope; update-security coverage unconfirmed; no replication or independent review |
| `flagger-canary` | Pinned official guide; canary-analysis section | Metric/webhook-based promotion and rollback are existing deployment practice | Kubernetes traffic gating does not establish navigation-specific validation |
| `px4-local-position` | Pinned native message definition | Producer timestamps, validity/reset indicators and error estimates | No automatic trusted boot/session binding, authentication or calibration guarantee |
| `aljaafreh2026` | Selected publisher mode-management/discussion passages; original PDF blocked | Navigation source quarantine and reintegration already have related work | Full method/claims not reviewed; software-update/swarm-role coverage unknown |
| `rodriguez2025` | Abstract and selected CoFI/ConOps passages; original PDF blocked | Formation-state/fault modeling involving navigation, link and energy faults | Exact reproducibility and update-security coverage not confirmed |

| `varadharajan2018` | Selected indexed manuscript, page 3 / Figure 1 | Swarm OTA, rollback and membership handling | Local PDF timeout, redistribution unconfirmed; complete navigation-role comparison pending |
| `robotap2024` | HAL v1 PDF archived; selected III-IV/VI | Signed/hash-checked robot-swarm image transfer | MCU timings not transferable; planned recovery extensions differ from implemented behavior; later implementations unchecked |
| `openswarm-d24` | Official cover/executive summary only | Attested firmware state before network admission | Distribution restricted, methods unreviewed; public label is not a reuse license |
| `shagor2026` | Article in Press abstract and limitations | Software admission and rollback/persistence boundary | No full-paper review or hardware assurance; NC/ND conversion not published |

| `notomista2021` | Original arXiv abstract/license and Crossref metadata only | Feature/capability-aware resilient allocation under environmental/component changes | Full model may subsume our planner; method unreviewed; redistribution unconfirmed |
| `swarmada-rollouts` | Three complete pinned source files archived; selected API/batch/recovery inspection | Robot rollout limits, failure pauses and model-recovery/capability context | No build/tests/full audit; firmware rollback field explicitly differs from implemented model recovery |

The [R03 review](../reviews/2026-11-01-r03-review.md) records what was checked and what still blocks scientific acceptance. Survey availability and automatic transcription do not complete the primary-method reading requirement.

Additional setup records: `px4-ubuntu-setup` and `px4-wsl-setup`. Official platform overviews were inspected and complete pinned Markdown retained; see the [setup note](notes/px4-setup.md) for rendered/captured-version differences. No toolchain or simulator execution is claimed.

## Current interpretation

Reconnection with integrity checks, secure software updating, and robot update scheduling all have prior work. That observation does not settle whether **GNSS-aware secure update and rejoining decisions in a swarm** can support a useful contribution. Compare exact assumptions and operations before making the claim.

The evidence base is currently uneven: navigation/swarm-specific secure-update studies need further targeted search. Do not treat the larger number of update references as evidence that GNSS is secondary. Every retained candidate must preserve the team's three-area scope.

## Feature comparison to complete

For the nearest studies, add section-level evidence for: navigation integrity/age, GNSS time, update authenticity, running-state assurance, release compatibility, interrupted activation, permitted recovery, mission role restrictions, team capacity, and reproducibility. Do not fill this table with binary "no" entries based only on abstracts.

## R07 additions - 2026-11-29

Selected passages and acquisition status are audited in the [R07 evidence appendix](../reports/R07_Claim_Evidence_and_Literature_Matrix.md). These are retained references, not completed independent reviews.

| ID | Examined material | R07 relevance | Remaining limitation |
| --- | --- | --- | --- |
| `rfc5905` | Sections 8, 10-11 and 15; time-transfer equations and uncertainty definitions | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `rfc8915` | Sections 4-6, 8.5-8.7; authentication, replay, bootstrap and delay limits | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `malhotra2016` | Supplied 18-page preprint; sections II-III and attack-class discussion IV-VIII; historical NTP assumptions | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `spanghero2020` | Supplied 9-page preprint; sections II-IV, hash-chain/Wi-Fi/NTS design and evaluation limitations | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `spanghero2023` | Supplied 11-page preprint; sections III-VI, figures 4-9 and clock-reference limits | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `spanghero2025` | Supplied author copy, methods and evaluation passages; arXiv:2502.03868 identifies related journal DOI; exact supplied edition not independently matched | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `sahlmann2021` | Supplied 21-page PDF; sections 1-4, Table 2 and implementation/evaluation scope in sections 5-7 | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `langiu2019` | Author-hosted full text retrieved; selected sections III-IV, double signature, token, verification and storage design; not executed | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `ponsard2021` | Publisher 9-page PDF; sections 2-4 and Listings 2-3 checked; partial Tamarin verification, not a rerun | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `samuel2010` | Sections 3.1-3.2 and TUF security architecture; timeliness and repository-state distinctions | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `hagen2026` | Supplied 39-page PDF; sections 3.1, 3.5, 4.2-4.3 and conclusions; synchronous universal-time model; proof artifacts not executed | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `radovici2020` | Supplied 34-page PDF; abstract, model/implementation, section 5 evaluation and 5.7 limitations; distinguish 100-machine abstract from 110-device table | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `catuogno2023` | Supplied PDF; abstract and scope screening only; survey, not independent R07 empirical validation | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `margaria2021` | Supplied 18-page PDF; abstract and scope screening only; trusted software/time-distribution boundary | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |
| `mercury2017` | Official USENIX abstract/metadata only; no full-method review or R07 performance transfer | Time/freshness assumptions and limits | No independent review or reproduced result; see source record |

## R09 cooperative localization and rolling updates

See the [R09 candidate assessment](../reports/R09_T4_Cooperative_Localization_Rollout_Assessment.md#3-nearest-work-and-transfer-limits) for claims and transfer limits. Its search log also records screened leads.

| ID | Type / reviewed material | Directly supported relevance | Still to check |
| --- | --- | --- | --- |
| `zhu2019-dmv` | Selected author full text, §§II–III and eqs. (9), (12)–(17), checked for the observer-only DMV update and its covariance bound. | Pairwise estimation with uncertain cross-covariances and a covariance bound. | Validity, compute costs and outage continuity on the proposed platform. |
| `kia2016-imdcl` | Selected author PDF, Algorithm 2 and p. 22 on broadcast and missed updates. | Centralized-equivalent decentralized EKF under the stated assumptions. | State continuity and reliable updates under companion downtime. |
| `kia2018-unreliable` | Selected author PDF, §IV on server-assisted relative updates and limited delivery. | A server-assisted alternative that permits opportunistic corrections. | Admissibility and availability of the server under the project boundary. |
| `huang2011-oc-ekf` | Selected author PDF, §§3–4 and 6–7 on relative-pose observability, filter consistency and evaluation. | Observability and linearization limits under a relative-pose model. | Windowed rank, conditioning and error in the R09 sensor model. |
| `wang2025-cls` | Selected supplied publisher full text, §§II-C and IV–V, Algorithms 1–2, Fig. 9 and Table VI. | Performance-constrained link scheduling and a simulated interruption/replanning case. | An estimator-aware software rollout and mixed-release evaluation under separate availability graphs. |
| `stonge2020` | Selected publisher full text, §2.4.2 and Fig. 4 on ROSBuzz standby, agreement and behavior update. | Swarm-specific companion coordination and staged common-version transition. | Directional mixed-release eligibility and estimator continuity. |
| `ros-kubernetes2026` | Selected publisher full text, §§3.2.1–3.2.2, 4.4, 4.5.1 and 5 on ROS-aware readiness, persistent state and limits. | Readiness-gated ROS workload replacement and validation scope. | Estimator state continuity and representative companion resource overhead. |
| `wang-zhan2025-ion` | Publisher abstract and metadata only. Full text unavailable to the reading sessions and not obtained during the handoff. | Screened as a measurement-scheduling lead. Excluded from R09 claim evidence. | Full methods, assumptions and results are unknown in this review. |
