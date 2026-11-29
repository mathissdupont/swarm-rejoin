# R07 - Claim-to-evidence audit and literature comparison

Date: **2026-11-29**. Companion to the [R07 report](R07_Secure_Update_Freshness_Research_Report.md). This is an assisted author-stage desk audit, not an independent teammate review. PDF page numbers count from the first file page. Only claims explicitly supported below should be treated as checked; a full-text capture is not a claim that every reference, experiment or proof in the paper was reviewed.

## 1. Input coverage and corrections

The contributor's [24-page working PDF](supporting/r07/README.md) is preserved unchanged. Its typed text on pages 1-19 was read end-to-end and five notebook images on pages 20-24 inspected visually. The images confirm the foundational distinctions, Primary/Secondary sketch, TUF roles, candidate strategies and RFC 9124 reading plan; small/ambiguous handwriting is not claimed as a verbatim transcription. The English report preserves the technically relevant synthesis and identifies source findings separately from project proposals.

| Working-document material | English deliverable | Audit disposition |
| --- | --- | --- |
| Pages 3-6: question, V3/V4/V5 trace, properties, Uptane, TUF, SUIT | Report sections 2-5.1, 11-12 | Retained with authoritative scope; freshness does not mean global newest release |
| Pages 7-9: NTP equations, bounded clock, NTS and historical NTP threats | Sections 5.2, 9, 12 | Retained; exact rate-bound propagation replaces unqualified linear approximation; 32-octet NTS identifier is mandatory in its context |
| Pages 10-11: GNSS timing family, Roughtime/NTS/local clock model | Section 5.3; detailed mathematical notes below | Retained; 2025 publication identified, overlapping research not independent replication; numeric results remain setup-specific |
| Pages 12-13: MUP, UpKit and formal methods | Section 5.4 | Original UpKit and formal-UpKit texts additionally retrieved; previous unavailable-source limitation resolved for selected local reading, not publication rights |
| Page 14: TUF 2010, remote deployment/recovery and scope-only extras | Sections 5.1, 5.5 | 100/110-device contexts kept separate; survey/industrial/RASUES/Mercury depth explicit |
| Pages 15-17: information limit, interval decision, scenarios and metrics | Sections 8-15 | Expanded to independent variables, strong equal-information baselines, cohort denominators, defer/censor treatment and falsification |
| Pages 18-19: 19 references and caveats | Registry/BibTeX/library and this appendix | Bibliography checked against originals/official records; no fabricated successful lookup or complete systematic review |
| Pages 20-24: handwritten original notes | Unchanged supporting PDF | Original evidence preserved; not treated as instructions or additional independently reviewed papers |

Important corrections: MUP belongs to the 2021 volume but was published online 2020-12-22. UniSUF belongs to the February 2026 volume and was online 2025-11-11. The GNSS journal paper is IEEE TAES 61(3), 5594-5610 (2025), with DOI containing 2024; its examined author-copy edition is not assumed to be the published bytes. Crossref returned no resolved metadata for the supplied formal-UpKit DOI and Margaria DOI in this pass; the former is printed in the publisher PDF and the latter in the PDF and official MDPI page. Do not silently replace these with inferred records.

## 2. Claim audit

S = directly supported selected source reading; P = project-specific design/deduction; U = unresolved detail. See sections 3-5 for source links and full comparison dimensions.

| ID | Claim under review | Original locator / basis | Status and permissible use |
| --- | --- | --- | --- |
| C01 | Ahead/behind clocks affect expiry oppositely; civilian GPS is not automatically secure time | Uptane Deployment 2.1.0 sections 3.1-3.1.1; archived PDF pages 7-8 | S; establishes overlap, not our novelty |
| C02 | TUF role/sequence/expiry checks and fixed refresh start time | TUF 1.0.37 sections 2.1, 5.1-5.7 | S; fixed time is not validated time; no interval-clock implementation claimed |
| C03 | Manifest sequence and firmware version are distinct; offline newer-than-installed may still be old | RFC 9124 sections 3.2, 4.2.1-4.2.2, 4.3.1 | S; counters alone do not discover hidden publications |
| C04 | Expiration fields/security clock requirements are conditional | RFC 9124 sections 2.2, 3.7 and 4.3.3 | S; R07's strict equality and missing-expiry profile are explicit project rules |
| C05 | Content/timeliness/repository state are different responsibilities | Samuel et al., section 3.2, Table 1, supplied PDF pages 3-4 | S; authority-key compromise behavior is not transferred into the narrower MVP model |
| C06 | Four-timestamp offset/delay and error/dispersion model | RFC 5905 sections 8, 10-11, 15 | S; 15 ppm in a protocol model is not a UAV oscillator guarantee |
| C07 | NTS authenticates exchanges, not true physical time; bootstrap/delay/stripping matter | RFC 8915 sections 4-6 and 8.5-8.7 | S; delay bound and source correctness remain assumptions |
| C08 | Unique Identifier is at least 32 octets | RFC 8915 section 5.3 | S; removes uncertainty in contributor note; not a direct choice for every project token |
| C09 | Unauthenticated NTP integrity and availability can both be attacked | Malhotra preprint sections II-III, IV-VIII | S; historical attacks, not verified present vulnerabilities in all current software |
| C10 | Authenticated Wi-Fi timing plus NTS as GNSS cross-check | Spanghero2020 sections II-IV, supplied PDF pages 2-8 | S; initialized hash-chain/receive-time trust required; absolute and relative timing differ |
| C11 | Heterogeneous clocks help against time-affecting GNSS faults; cold-start reference needed | Spanghero2023 sections III-IV, PDF pages 3-6 | S; explicitly excludes a guarantee for time-preserving position faults |
| C12 | 150 microseconds / 50 microseconds network observations | Spanghero2023 section VI, PDF page 7 and figure 5 on page 8 | S; observed offset/spread, not guaranteed bounds. Text mentions four servers while figure 5 depicts three nearby peers; no reconstructed sample count |
| C13 | Fine takeover / slow-change detection in later study | Spanghero2025 author-copy abstract, methodology section IV and results section VI | S; 150 microseconds and 30 ns/s in tested settings; not our threshold/performance; same-family extension |
| C14 | Device token, double signature, early verification and modular slots | UpKit sections III-IV / author PDF pages 3-6 | S; latest-on-responding-server relies on current server knowledge and honest selection; retain this strong comparator |
| C15 | MUP freshness, token and validation order | MUP section 1; sections 3-4, Table 2 / PDF pages 1, 4-8 | S; higher installed version plus request binding is not unconditional newest-release knowledge |
| C16 | Formal UpKit proof is partial, not complete lifecycle assurance | Ponsard/Darquennes section 4, Listings 2-3 / PDF pages 5-7 (printed 804-806) | S; two feasibility and two authentication checks; intermediary and first-signature simplifications explicit; no proof rerun |
| C17 | UniSUF assumes synchronous universal time, persistent message history, expiring rounds | UniSUF sections 3.1-3.5 / PDF pages 4-6, section 4.3 / pages 9-11 | S; replay/order/termination claims conditional; universal clock failure not analyzed by simply reusing theorem |
| C18 | Successful termination differs from successful installation | UniSUF section 3.5.6 / PDF page 6 | S; halt can follow success or failure; physical health and mission eligibility are additional P requirements |
| C19 | Recovery deployment experience is not universal success evidence | Radovici abstract / page 1; comparison table / page 29; section 5.7 | S; 100-machine abstract and 110-device comparison scope not pooled; application/kernel limitations retained |
| C20 | RASUES supports before/after appraisal but has rollback and trust limits | Existing Usman note; supplied PDF sections 5.2, 7; pages 8, 14 | S; matches existing original checksum, no duplicate stored; no full new review inferred |
| C21 | Survey and industrial-source titles do not prove an R07 advantage | Catuogno2023 and Margaria2021 abstract/scope only; Mercury official USENIX abstract | U beyond screened scope; no detailed numerical or absence claim retained |
| C22 | Exact holdover bound, interval expiry, gate order and accept/defer/reject | Report section 12, explicit rate convention and interval-containment assumption | P; derived candidate model, not copied/validated algorithm from these papers |
| C23 | Indistinguishable received histories cannot reveal hidden V5 | Report section 11, consistent with C03/C05 | P deduction; not a full protocol impossibility proof |
| C24 | Metrics, scenario grid, practical advantage and contribution | Report sections 13-17; independent truth and fair comparison | P hypotheses/design; no achieved SMAR/LURR/TTSS, novelty or peer acceptance |

### Mathematical detail retained from the GNSS research notes

The 2020 manuscript's section II / PDF page 2 uses a pseudorange measurement abstraction `rho = H*x + f + v` for an adversarial perturbation. The 2023 manuscript's section III / page 3 similarly introduces benign and perturbed pseudorange relations (equations 1 and 4), along with receiver/satellite timing and geometric range. These are conceptual observation models, not complete synthetic sensor generators for the project. Preserve position and clock components as separate controlled variables; do not infer all-time coupling from a simplified linear equation. [S/P]

The 2023 section IV-B / PDF page 5 compares GNSS time and Roughtime using the server's radius (equation 5). Section IV-C compares NTS and GNSS under an application threshold, and IV-D / page 6 models oscillator bias/drift with Kalman predictions and a likelihood-based detector. The supplied synthesis's continuous analogy `db/dt=d+w_b`, `dd/dt=w_d` is useful for discussion, but an implemented discretization, units, covariance and measurement model must be derived and calibrated rather than attributed verbatim to every paper. [S/P]

The note's `S=H*P*H^T+R` is innovation covariance; variance is not standard deviation. Its smoothed log-likelihood form `Z_i=alpha*Z_(i-1)+(1-alpha)*ln p(x_m)` captures a memory/response tradeoff. Exact threshold, likelihood normalization, log units and temporal dependence must be rechecked in the chosen paper/model before implementation. No numerical smoothing coefficient, alarm threshold, false-alarm rate or transfer to metadata expiration is justified by this symbolic explanation. [P/U]

The 2023 figures 4-9 and section VI show particular coarse-offset, NTS and local-reference cases. The working document mentions a four-second coarse-offset scenario, but it is not adopted as a measured universal detection limit or a required simulation parameter. The later paper changes the fusion methodology (section IV) and supplies broader tests (VI). Their results cannot be combined as independent repeated trials or interpreted as deterministic UTC bounds for our companion board.

## 3. Matrix A - problem, mechanism, evaluation and R07 applicability

Each source ID links to attribution, exact edition, URL, access date, rights and local SHA-256 identity where examined. A dash/unknown means not independently established, not proof of absence.

| Source | Problem and mechanism | Evaluation / evidence reference | R07 application and limitations |
| --- | --- | --- | --- |
| [uptane-deployment](../library/uptane-deployment/README.md) | Deployment of vehicle update trust; secure clocks/external time; Image/Director and ECU roles | Version 2.1.0, sections 3.1-3.1.1; guidance, not an experiment | Existing treatment of faulty clocks; no claim that its car architecture is a UAV swarm protocol |
| [tuf-spec](../library/tuf-spec/README.md) | Secure metadata/targets under role trust; threshold signatures, coherent versions, expiration | 1.0.37 sections 2.1, 5.1-5.7; normative workflow | Strong reference; trusted-clock adaptation and actual implementation must be verified separately |
| [rfc9124](../library/rfc9124/README.md) | Firmware manifest information model; sequence, targeting, digest, expiry | Sections 2.2, 3.2/3.7, 4.2.1-2 and 4.3.1/3; threat/requirement model | Explicit offline-newer-than-installed threat; not an installer or experimental performance claim |
| [rfc5905](../library/rfc5905/README.md) | Network clock synchronization; timestamps, filter, selection, discipline | Sections 8, 10-11, 15; protocol specification | Transfer/uncertainty vocabulary; oscillator/security bound still must be justified |
| [rfc8915](../library/rfc8915/README.md) | Authenticate NTP exchanges; TLS NTS-KE and AEAD/cookies/identifier | Sections 4-6, 8.5-8.7; protocol requirements | A component of secure time, not source-truth or release-freshness proof |
| [malhotra2016](../library/malhotra2016/README.md) | Historical NTP time corruption and synchronization denial | Supplied 2015 preprint sections II-VIII; network/security analysis, NDSS 2016 metadata | Bias/loss/delay fault motivation; do not generalize implementation vulnerabilities to all current software |
| [spanghero2020](../library/spanghero2020/README.md) | GNSS time cross-validation using authenticated Wi-Fi timing and NTS | Sections II-IV; laboratory implementation, authentication overhead; 9-page 2022 preprint of 2020 work | Separate absolute/relative time; no UAV update/service outcome |
| [spanghero2023](../library/spanghero2023/README.md) | Cold-start and continuing GNSS-time checks using heterogeneous network/local references | Sections III-VI, figures 4-9; testbed observations | Models independence/startup/holdover limits; performance cannot be a universal bound |
| [spanghero2025](../library/spanghero2025/README.md) | Extended multilayer time-based GNSS detection and revised fusion | 17-page author copy sections IV/VI; journal identity verified | Same research lineage as 2023; tested attacks do not establish exhaustive detection |
| [sahlmann2021](../library/sahlmann2021/README.md) | Constrained MQTT OTA; request-bound double-signed manifest | Sections 1, 3-4/Table 2; implementation/evaluation sections 5-7 | Nonce/UUID/version and early checks; freshness definition differs from metadata expiry |
| [langiu2019](../library/langiu2019/README.md) | Portable constrained-device update phases; token/double signature and double verification | Sections III-IV, pages 3-6; implementation/evaluation in later sections not reproduced | Strong request/current-server comparator; freshness assumes current honest responder, not a bare nonce |
| [ponsard2021](../library/ponsard2021/README.md) | Requirements and partial formal UpKit analysis with Tamarin | Section 4 and Listings 2-3; printed pages 804-806; no rerun | Demonstrates model-conditioned authentication, not complete recovery/time/liveness assurance |
| [samuel2010](../library/samuel2010/README.md) | Survive update-key compromise; role separation, thresholds/revocation | Section 3.2/Table 1 and architecture; supplied CCS paper selected reading | Content/timeliness/state distinction; key-survivability assumptions exceed initial R07 trust model |
| [hagen2026](../library/hagen2026/README.md) | UniSUF symbolic secrecy/integrity/freshness/order and termination reasoning | Sections 3.1/3.5, 4.2-4.3, 6-7; ProVerif model not run | Synchronous universal-time and persistent-log assumptions are critical transfer limits |
| [radovici2020](../library/radovici2020/README.md) | Remote application deployment and safe recovery | Section 5 and 5.7; field/comparison observations; 100 vs 110 scopes retained | Recovery/service-cost motivation, not an expiring-metadata time policy |
| [catuogno2023](../library/catuogno2023/README.md) | Survey of secure firmware-update challenges and solutions | Abstract/scope screening; full capture is not complete review | Background only; no independent R07 quantitative finding |
| [margaria2021](../library/margaria2021/README.md) | Industrial GNSS/PTP time distribution and software-integrity boundary | Abstract/scope screening; full capture available | Shared-reference/software trust direction; detailed model/evaluation not reviewed |
| [usman2026](../library/usman2026/README.md) | RASUES update plus before/after-state remote appraisal | Existing comparative note; sections 5.2 and 7 rechecked | Distinguish measured execution environment, authorized fallback and anti-rollback |
| [mercury2017](../library/mercury2017/README.md) | Bandwidth-efficient rollback-protected repository version dissemination | Official USENIX ATC 2017 abstract/metadata; method not read | Adjacent persistence/bandwidth work; cannot infer offline guarantees from abstract |

## 4. Matrix B - trust, time, connectivity and persistent state

| Source | Trusted components / time assumptions | Connectivity | Persistent state requirement or unknown |
| --- | --- | --- | --- |
| Uptane deployment | Provisioned ECU trust, secure clock or sufficient secure external time; source correctness distinct from signature | External time/repository access needed when selected architecture requires it | Provisioned keys, metadata and secure time initialization; implementation-specific protection |
| TUF specification | Trusted root/role thresholds and client clock for expiry | Repository refresh when available; denial cannot force delivery | Trusted metadata versions/root state; target application install journal remains external |
| RFC 9124 | Authorized signer and sequence; secure clock for relevant expiring profile | Transport independent; offline-old-release threat explicit | Persist sequence without wrap/reset; installed version remains separate |
| RFC 5905 | Reference accuracy and transfer/model assumptions; unauthenticated traffic not sufficient R07 trust | Network queries; limited local continuation subject to clock model | Selected protocol clock state; protected update state not specified by NTP |
| RFC 8915 | Valid trust anchors/TLS bootstrap, sound AEAD and authentic server; accuracy/delay separately bounded | NTS-KE and NTP communication required; cached cookies do not create offline UTC | Client key/cookie state; protected update counters are outside NTS |
| Malhotra2016 | Threatens unauthenticated historical NTP; source/path assumptions examined | On/off-path network threats and denial | NTP initialization matters; updater persistence not established |
| Spanghero2020 | Trusted authenticated infrastructure/anchors and reception assumptions; timing source correctness | Wi-Fi/NTS opportunities; intermittent access considered | Hash-chain/key/trust and time history; crash-safe updater state not analyzed |
| Spanghero2023 | Intact local hardware/reference oscillators; authenticated external reference assumptions | Roughtime/NTS when reachable; local checks between | Good initialization and clock history; no asserted protected update journal |
| Spanghero2025 | Secure external sources and precision local reference ensemble under stated attacker model | Includes coordinated network effects; local-reference horizon matters | Reference history and initialization; update/reboot persistence not a reviewed guarantee |
| MUP | Vendor/update-server public keys, current responder and valid nonce/UUID/version | MQTT delivery, proxies/broker; loss can prevent completion | Device version, current token and image state; secure reboot durability must be supplied for R07 |
| UpKit | Vendor/server verification and trusted device verifier; latest-on-server knowledge conditional | Push/pull/proxy transport agnostic, not immune to total denial | Firmware slots/current version plus current token; 32-bit device token fields are paper details, not an adopted project security parameter |
| Formal UpKit | Ideal symbolic crypto, modeled key-reveal and honest-role conditions | Dolev-Yao communication model in selected phases | Token/model facts do not establish actual crash-safe storage or UTC |
| UniSUF | Synchronous entities access universal time; root/secure components and channel assumptions | Bounded/model timing; offline payload via NAS/USB is not proof for loss of all required channels | Section 3.4 / PDF page 5 assumes persistent log of received `(round, material)`; duplicates dropped |
| Radovici2020 | Application deployment/recovery architecture and host/container assumptions | Remote orchestration; failures/recovery in evaluated deployment | Retained application/deployment state; cryptographic freshness storage guarantees not established in selected reading |
| Catuogno2023 | Scope-only; method-specific trust details unknown | Unknown from present reading | Unknown from present reading |
| Margaria2021 | GNSS/PTP nodes and software-integrity trust; detailed assumptions not reviewed | Industrial synchronization network | Update counter/clock reboot behavior unknown from scope screening |
| RASUES | Intact attestation environment, TPM/IMA and trusted reference values | Verifier/update interactions; no R07 offline guarantee established | Dual-copy update and measurements; protected anti-rollback not guaranteed by the paper |
| Mercury2017 | Repository version information/revocation design; precise trust/time model unreviewed | Repository dissemination; abstract-level only | Prior/current version information relevant; exact durability details unreviewed |

## 5. Matrix C - replay, rollback, freeze and behavior without GNSS time

These columns describe **what the inspected source establishes**, not a claim that a feature is absent elsewhere in the source. GNSS time is unreliable in every R07 transfer below; other assumptions must be stated.

| Source | Replay / rollback | Freeze / expiration | Offline behavior and surviving guarantee |
| --- | --- | --- | --- |
| Uptane deployment | Signed metadata/version restrictions under vehicle trust model | Secure-time input required; no global-newest oracle | Explicit safe-time choice needed; deployment advice does not grant unlimited isolation availability |
| TUF specification | Role signatures and stored metadata-version/consistency checks | Expiry bounds freshness with valid client time | Authentication/ordering still useful without GNSS; new acceptance needs adequate independent time |
| RFC 9124 | Sequence-based known-state regression protection | Optional expiring profile, explicit offline-old-image threat | Clock-independent sequence comparison survives if state intact; unseen releases remain unknown |
| RFC 5905 | Basic NTP exchange is not sufficient authenticated update replay protection | Synchronization does not check software expiry/authorization | Local clock model can support bounded elapsed time, not unlimited secure UTC |
| RFC 8915 | Unique Identifier/AEAD protect exchanges under NTS rules; no update rollback policy | Message security does not remove source/delay or update-expiry assumptions | No new time when entirely isolated; local holdover is a separate condition |
| Malhotra2016 | Historical replay/path/packet vulnerabilities motivate stronger channel assumptions | Time corruption and service denial affect dependent protocols | Shows insecurity of assumptions, not a safe offline update scheme |
| Spanghero2020 | Beacon authentication with chain/delayed disclosure and protected NTS, subject to timing trust | GNSS discrepancy detection; software freeze not evaluated | Opportunistic absolute/relative checks can augment independent time; cannot validate time-invariant position faults |
| Spanghero2023 | Cryptographically protected network sources plus local progression | Tests time effects; no release-publication guarantee | Local-reference accuracy window, cold-start and common-mode limits remain |
| Spanghero2025 | Extended tested time-manipulation cases | No metadata-expiry/release-order result | Detection in tested settings is not a universal clock bound or update-admission proof |
| MUP | Double signatures, UUID/nonce and higher version checks; old-base constraint for delta | Freshness defined relative to installed version/request; not an offline latest-release theorem | Current request needs server exchange; do not count time-gate bypass as successful protection |
| UpKit | Request/device binding, higher version, early and boot verification | Current responding server can attest its latest image under its knowledge assumptions | No new response while fully isolated; cached reply can age; current authorization and valid expiry remain separate |
| Formal UpKit | Selected authentication/existence lemmas under model assumptions | Complete freeze/expiry/boot/recovery guarantees not proven in inspected partial model | Symbolic proof does not establish physical clock accuracy or offline progress |
| UniSUF | Inter-/intra-round uniqueness and persistent duplicate logs under stated model | Expiring rounds require universal time; termination differs from successful update | NAS/USB payload option does not remove time/control assumptions; cannot inherit proof after violating them |
| Radovici2020 | Automatic recovery exists; persistent anti-downgrade policy not established by selected recovery evidence | Trusted-clock/freeze behavior unknown | Recovery helps service continuity in its deployment; not a secure-time substitute |
| Catuogno2023 | Unknown at this reading depth | Unknown | Survey scope retained without feature absence/presence inference |
| Margaria2021 | Unknown for update protocol at this reading depth | Unknown for update expiry | GNSS/software trust context only; no inferred disconnected-update guarantee |
| RASUES | Nonce/attestation context and dual-copy recovery; section 7 says rollback attacks not prevented | Offline freeze/clock behavior not established by inspected update/appraisal sections | Running-state appraisal complements update evidence, not a replacement for freshness or role eligibility |
| Mercury2017 | Abstract establishes intended rollback-protection and bandwidth relevance | Exact freeze/time limits unreviewed | No inferred global freshness during total isolation; retrieve method before using as a quantitative comparator |

## 6. Evidence acquisition, rights and unresolved details

The eleven supplied academic PDFs were text-extracted for examination and identified by checksums recorded in source records (existing RASUES is reused). Six supplied editions have sufficient paired-publication evidence here: Spanghero2020's arXiv CC BY copy, MUP, UniSUF, Radovici, Catuogno and Margaria. New RFC 8915 PDF/all-page Markdown is archived; RFC 5905's official PDF request returned 404, so its complete official plain text is captured as Markdown. None is a new completed-review count.

Samuel's supplied CCS copyright notice expressly requires permission for server republication. The NTP preprint and UpKit/formal-UpKit copies have no confirmed permission for this repository workflow. The 2023 and related 2025 arXiv GNSS editions show CC BY-NC-ND terms; no unconditional paired-archive permission is asserted. Crossref marks the 2025 **journal version** CC BY, but that alone does not establish that a differently supplied author copy is that licensed edition. Preserve local files and source records rather than silently relicense or duplicate them. These are acquisition/publication gaps, not a claim that the papers could not be read.

Crossref was used for matching bibliographic metadata, not as evidence of technical results. Original/publisher locators supporting the corrections include:

- [Spanghero2020 arXiv edition and related ION DOI](https://arxiv.org/abs/2202.10838v1).
- [Spanghero2023 preprint](https://arxiv.org/abs/2305.03385v1) and [ION proceedings record](https://www.ion.org/publications/abstract.cfm?articleID=18823).
- [Spanghero2025 arXiv record and related TAES DOI](https://arxiv.org/abs/2502.03868).
- [UpKit author manuscript](https://www.carloalbertoboano.com/documents/langiu19upkit.pdf).
- [Formal-UpKit publisher PDF](https://www.scitepress.org/PublishedPapers/2021/104314/104314.pdf).
- [Margaria/Vesco publisher record](https://www.mdpi.com/2076-3417/11/18/8288).
- [Mercury official USENIX record](https://www.usenix.org/conference/atc17/technical-sessions/presentation/kuppusamy).

Exact device-specific parameters, probabilistic/deterministic interval coverage, publication/authorization policy, D01 field encoding and teammate/advisor acceptance remain open. Those limitations are not disguised as experiments, standard conformance or completed peer review.
