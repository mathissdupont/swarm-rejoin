# R07 - Secure Update Freshness Under GNSS Time Faults

- Task: [Issue #5 / T2](https://github.com/mathissdupont/swarm-rejoin/issues/5).
- Prepared: **2026-11-29**, based on Ceren Tolunay's contributor-supplied research working document dated 2026-11-27. Proposed research owners: Ceren Tolunay with Samet Ünsal.
- Status: **authored research-stage candidate assessment, ready for independent review**. No simulator, clock adapter, experiment, formal-proof rerun, independent acceptance, or final topic decision is claimed.
- Repository context examined: main at `1edf6e5360958de8368b5758c450ae8c530d65c0`; live issues and relevant PR descriptions checked on 2026-11-29. Open PR #22 contains an exploratory implementation; it is not merged into this research branch and its behavior was not executed here.
- Inputs: [unchanged 24-page working PDF and provenance](supporting/r07/README.md), the eleven supplied academic PDFs, two additionally retrieved original UpKit papers, existing source archives, and official standards/publication records. Typed working-document pages 1-19 were read; the five notebook images on pages 20-24 were visually inspected as supporting notes, not exhaustively transcribed.
- Evidence notation: **S** = source-supported selected reading; **P** = project proposal or deduction; **U** = unresolved assumption/detail. The [claim audit and complete comparison matrix](R07_Claim_Evidence_and_Literature_Matrix.md) records exact locators and corrections. An archived full text is not a completed full-paper review.

## 1. Executive summary

**Retain T2 as a bounded comparative study and supporting workstream, not as a newly selected thesis or a new security protocol.** Compare ways to obtain sufficient update freshness evidence while GNSS time and connectivity vary independently. The defensible question is whether uncertainty-aware holdover improves legitimate progress at the same stale-acceptance constraint relative to a credible external-time-plus-persistence baseline. It may provide no advantage over an existing implementation with equivalent holdover. That equivalence is a required negative result, not a failure to invent a new name. [P]

The working document correctly separates signatures, expiration, release state, session challenges and navigation readiness. Its strongest idea is an explicit time interval and three-way decision: accept the time gate only when all possible times precede expiration, reject definitely expired evidence, otherwise defer. This requires a justified interval containing actual time; authentication alone does not supply that bound. Preserve persistent authorization/sequence restrictions in every method. A live challenge response is useful only with explicit responder-authority, current-state and delivery-age assumptions. [P]

The literature already supplies secure time transfer, local clock references, update version state, and request-bound manifests. No evidence supports a first-work or hybrid-superiority claim. The deliverable is the integrated assumptions, counterexamples, fair evaluation specification, and retain/refute decision. Numerical oscillator, network, mission and effect-size parameters remain unresolved until platform and development data justify them. No numerical performance benefit is reported.

## 2. Research context and motivation

The motivating notebook trace is: a UAV knows V3, disconnects, V4 and V5 appear, and V4 is offered when it returns. Its signature can be valid while its authorization has changed, its metadata has expired, or a newer release remains unknown. These are different predicates. Choosing a release for a device also differs from merely publishing it; latest globally published need not mean authorized for this target. [P]

R03 supplies navigation uncertainty, observation age and clock-status evidence; R02 supplies software authorization and recovery requirements. R07 investigates the time/freshness input. R10/T5 and D01 govern application/producer restart, retained state and role re-appraisal. It does not replace those tasks or the contribution gate. The current T1/T5 focus on navigation-qualified recovery is preserved; T2 remains a candidate comparison under [topic assessment](../../docs/01-topic-decision.md) and [topic shortlist](../../docs/09-topic-shortlist.md).

## 3. Research question

Refine the submitted question to:

> For bounded disconnections of a Linux companion mission application, with independent GNSS position and time faults and the same release authority, persistent restrictions, update/recovery options and role gates, when does authenticated-time acquisition plus justified local-clock holdover reduce expired-metadata acceptance or legitimate-update delay compared with an external-time-plus-persistence baseline, and when does it become equivalent or insufficient?

This is narrower than optimizing every update and swarm action. It admits a negative answer and does not assume the hybrid wins. The release-knowledge bound and downstream time to an eligible swarm role are measured separately. The primary admission safety criterion is never waived to reduce delay. [P]

## 4. Technical background and distinct properties

| Property | Evidence and limit |
| --- | --- |
| Navigation integrity | Evidence about navigation errors and timely warnings under a sensor/monitor model; it does not establish a secure UTC source |
| Clock integrity | Evidence that time is within specified bounds and its source/history is acceptable; separate from position and network availability |
| Cryptographic authenticity | Verified origin under trusted keys and algorithms; does not establish that the origin's time or policy is correct |
| Software integrity | Complete bytes match an authenticated digest/size; does not establish execution or behavioral correctness |
| Session freshness | Response bound to a current unpredictable challenge, device, purpose and session; does not reveal suppressed releases |
| Metadata expiration | Whether a particular authenticated object is temporally usable; distinct from active-software runtime permission |
| Release freshness | Evidence sufficiently current for a declared publication/authorization policy; not an unqualified claim of global newest-release knowledge |
| Rollback resistance | Persistently enforce authorized ordering/security restrictions, even across restart, without conflating human version strings and sequence values |
| Current release authorization | A device/role/action-specific policy fact, including revocation and validity; signatures on old authorizations are insufficient alone |
| Operational readiness | Ground/interlock state, application health and navigation-role conditions; installation success does not imply readiness |
| Swarm re-admission | A bounded role grant after all current software/navigation/session/mission gates pass; it must expire or be withdrawn |

These distinctions also separate freeze, replay, rollback, mix-and-match, fast-forward, key compromise, and denial of service. A freshness comparison cannot legitimately improve service by disabling another security check. [P; S: R02, RFC 9124, TUF]

## 5. Detailed literature review

### 5.1 Update standards and original TUF work

[Uptane Deployment Best Practices 2.1.0](https://uptane.org/docs/2.1.0/deployment/best-practices), sections 3.1-3.1.1, identifies secure time and the opposite effects of ahead/behind clocks. Its Primary/Secondary and Image/Director roles motivate separation of distribution and authorization, rather than literal adoption of an automotive architecture. The ground station must not be treated as an independent reference if it shares the faulty GNSS source. This is established overlap with R07, not a UAV experiment. [S]

[TUF specification 1.0.37](https://theupdateframework.github.io/specification/latest/), sections 2.1 and 5.1-5.7, combines role signatures, coherent metadata versions, expiration and target verification. Timestamp metadata is not a trusted-time protocol. Fixing update-start time makes that workflow internally consistent but does not prove the starting clock correct. Adding an interval adapter or activation-time recheck is project integration work, not an implemented TUF capability here. [S/P]

[RFC 9124](https://www.rfc-editor.org/rfc/rfc9124.html), sections 3.2, 3.7, 4.2.1-4.2.2 and 4.3.1/4.3.3, separates manifest sequence from firmware version and explicitly discusses offline devices offered a release newer than installed but older than available. It is an information model, not a complete installer. R07 uses the conservative equality rule `t >= expiration` for its experiment; record that rule explicitly rather than silently treating all standards' boundary language as identical. [S/P]

Samuel et al. (2010), section 3.2 / supplied PDF pages 3-4, separates content, timeliness and repository-state information. Its key-compromise-survivability design is broader than this MVP's uncompromised-authority assumption. Do not import an unconditional liveness or latest-release guarantee from TUF's signature machinery. [S; `samuel2010`]

### 5.2 Network time and NTS

RFC 5905, sections 8 and 10-11, defines the four-timestamp offset and round-trip-delay estimates and filtering/selection/discipline context. A low stratum is not a security grade. Two nominally different servers can share a faulty upstream reference. Dispersion, jitter and empirical standard deviation are different from a validated deterministic maximum error. [S; `rfc5905`]

For timestamps T1 through T4, `theta=((T2-T1)+(T3-T4))/2` and `delta=(T4-T1)-(T3-T2)`. The working example T1=0, T2=12, T3=14, T4=24 ms gives theta=1 ms and delta=22 ms. Directional asymmetry contributes `(d_forward-d_reverse)/2` to estimated offset. A network error bound requires assumptions about source accuracy, timestamping and delays; ordinary synchronization observations alone are insufficient. [S/P]

[RFC 8915](https://www.rfc-editor.org/rfc/rfc8915.html), sections 4-6 and 8.5-8.7, secures NTP client/server exchanges using TLS key establishment and AEAD-protected extension fields. Section 5.3 requires a client Unique Identifier of at least 32 octets; this is not a suggested R07 nonce size. Certificate bootstrap, delay and NTS stripping remain explicit concerns. NTS protects messages, not the server's physical reference or availability. [S]

Malhotra et al., NDSS 2016, supplied October 2015 preprint sections II-III and IV-VIII, establishes the significance of time corruption and time-service denial in historical unauthenticated NTP deployments. It predates NTS; its implementation-specific vulnerabilities are not claims about every current NTP deployment. R07 models observable bias, drift, delay and reference loss, without building or deploying those network attacks. [S; `malhotra2016`]

### 5.3 GNSS time cross-validation

Spanghero, Zhang and Papadimitratos, ION GNSS+ 2020 / arXiv:2202.10838v1, sections III-IV, combines authenticated Wi-Fi timing and NTS. Hash chains and delayed key disclosure need trusted initialization and reception-timing assumptions; observing relative progress alone cannot recover an unknown absolute offset. Hardware/crypto costs are setup-specific. [S; `spanghero2020`]

The 2023 PLANS manuscript, sections III-VI, combines coarse Roughtime, NTS and local oscillators for startup and ongoing checks. Its section VI / PDF pages 7-9 reports network synchronization observations including approximately 150 microseconds offset and 50 microseconds standard deviation under its stated connectivity conditions. These are not guaranteed bounds or our detector thresholds. Figures 4-5 describe particular coarse-offset and network observations; textual and plotted peer counts should not be silently reconciled. [S; `spanghero2023`]

The supplied 17-page *Time-based GNSS attack detection* is related to the 2025 IEEE TAES article, DOI `10.1109/TAES.2024.3516708`, volume 61(3), pages 5594-5610; the DOI's 2024 component does not make this a 2024 journal volume. The author copy reports detection of 150 microsecond takeover and slow 30 ns/s changes in tested configurations. It extends the same authors' research line; do not count the 2023/2025 results as independent replication. Exact local edition remains identified by checksum rather than assumed identical to a licensed version of record. [S/U; `spanghero2025`]

For all three: time cross-checking covers faults that manifest in time. It does not certify every position solution, signed artifact, current authorization, or swarm role. Local oscillators need a good initial reference, characterized stability and a bounded validity window. Cold-start corruption and common-mode reference errors are required negative cases. [S/P]

### 5.4 UpKit, MUP and symbolic security analysis

UpKit's original sections III-IV / author PDF pages 3-6 specify a device token, vendor/server double signatures, early verification, image validation and modular loading, including differential and A/B configurations. The server binds the device/request to its offered image. The paper's latest-on-server statement presupposes the responding server's current knowledge and correct behavior; R07 must preserve that strength when constructing an authority-response comparator. A token from an uninformed cache, or a response delayed without a bound, cannot acquire that assumption by using a nonce. [S/P; `langiu2019`]

MUP, sections 1-4 / PDF pages 1-8, Table 2, applies this approach to MQTT: UUID, nonce and installed version in a device token; vendor manifest plus server-signed extension; metadata validation before payload transfer; digest check and status reporting. Its explicit firmware freshness definition is higher-than-installed. The 32 kB RAM prototype and communication analysis concern its constrained-device implementation, not this Linux companion. Confidentiality is separate from signed-message integrity. [S; `sahlmann2021`]

Ponsard and Darquennes, section 4 / PDF pages 5-7, gives **partial** Tamarin verification of generation and propagation. Listings 2-3 include feasibility and authentication lemmas; PDF text spaces out the identifiers corresponding to `repo_update_possible`, `vendor_authentication`, `device_check_possible` and `double_signature_ok`. Section 4.3 simplifies away the intermediary smartphone and does not check the first signature there because the image has not yet been requested. This is not a proof of complete boot/loading/recovery, correct physical time, or UAV mission safety. The models were not rerun. [S]

UniSUF's section 3.1 / supplied PDF page 4 assumes a synchronous system and universal time. Sections 3.5 and 4.3 organize confidentiality, material integrity, inter-/intra-round uniqueness, event order and termination; rounds bind vehicle identity and expiration. ProVerif results and the termination argument apply within that model. They cannot be transferred unchanged to unbounded disconnection or a compromised clock. Version/round persistence and application health remain distinct. [S; `hagen2026`]

### 5.5 Recovery and additional related work

Radovici et al. describes remote application deployment and safe recovery. Its abstract reports 100 machines, 133 updates and a 250-day observation, while the comparison table on PDF page 29 lists 110 devices. Keep these reporting contexts distinct; do not pool them into a fabricated denominator. Section 5.7 identifies application/kernel and container-platform limitations. Recovery percentages belong to its deployment and are not universal guarantees or timing priors for our UAVs. [S; `radovici2020`]

RASUES already has a repository [comparative note](../literature/notes/usman2026.md). Selected rechecking confirms before/after-state appraisal, dual-copy recovery and a different trusted attestation environment; its rollback limitation remains explicit in section 7. The supplied PDF matches the already archived source by checksum and is not duplicated. Catuogno/Galdi's survey and Margaria/Vesco's industrial timing work were screened for scope; they support search directions, not a full R07 method comparison or transferred quantitative result. Mercury's official USENIX abstract/metadata was screened as adjacent bandwidth-efficient persistent-version dissemination; its full method and performance are not independently reviewed in this pass. [S/U]

## 6. Literature comparison matrix

The [supporting appendix](R07_Claim_Evidence_and_Literature_Matrix.md) separates three matrices: problem/mechanism/evaluation, trust/time/connectivity/persistence, and replay/rollback/freeze/offline limits. Together they cover all reviewed sources without turning unknowns into binary absence claims. Source family, exact edition, reading depth, license evidence, stored formats and acquisition gaps are indexed in the [source library](../library/README.md). Bibliographic checks use original PDF covers, Crossref, RFC Editor, arXiv, publisher/author pages and USENIX; two failed Crossref lookups were resolved only to printed/publisher metadata, not invented success.

## 7. Research gap and nearest-work assessment

The generic ingredients already exist: TUF/Uptane time and state, RFC 9124 offline threat, UpKit/MUP request-bound authorization, NTS transfer, and the GNSS/local-reference research family. Combining them is not evidence of originality. The candidate contribution is a reproducible characterization of where a declared freshness policy preserves safety, loses availability or provides equivalent behavior under independent navigation/time/connectivity faults. [P]

The bounded search on 2026-11-29 included exact-title retrieval, author/publisher records and disconnected-update/time-security queries recorded in the search log. It is not a complete systematic review, complete forward-citation chase, or proof that no earlier equivalent model exists. Generic off-topic search hits were not promoted to evidence. The nearest comparator must already have protected state and sensible time acquisition/holdover; a GNSS-only straw baseline cannot establish a thesis contribution.

## 8. System model

Model one trusted release authority associated with the ground station, one authenticated coordinator, and six companion-application clients under the current research scope. Keep model layers separate:

| Variable / state | Meaning and observation boundary |
| --- | --- |
| `t_truth`, actual position and motion | Independent evaluator only; never supplied as clock/position evidence to the policy |
| `gnss_position_fault(t)` | Bias/loss/drift process independent of the GNSS clock-fault process |
| `gnss_clock_bias(t)`, clock drift | Observed GNSS time can be `t_truth + bias(t)`; changes need not move position |
| `local_elapsed`, clock epoch and interval `[L,U]` | Policy-visible elapsed time, protected anchor/provenance and justified uncertainty; distinct from wall-clock changes |
| `external_time_available`, server provenance | Link reachability, authenticated identity and source-accuracy/transfer bounds; no implicit independence from GNSS |
| `link_state`, `offline_duration` | Disconnected/intermittent/connected release and time channels; separate channels may have different availability |
| `publication_log`, `authorization_log` | Truth history of releases, revocations and targeting; policy sees only verified received evidence |
| Metadata digest/version/expiry and observed high-water marks | Authenticated received objects plus protected persisted ordering/security state |
| Application/producer/system boot IDs | Separate application restart, continuing navigation producer and whole-system reboot |
| Update/recovery lifecycle | Stage, verify, ground-activate, health, authorized fallback, re-appraisal; interruption points and storage state are explicit |
| Role/mission contract | Authorized roles, software and navigation prerequisites, evidence expiry, deadlines and modeled departure/launch costs |

Set offline intervals to finite configured bounds for the main study, and include prolonged/bound-exceeding cases. Do not equate link restoration with receipt of current time and authorization. A packet can be authentic and obsolete when received. A process restart does not automatically restart the oscillator or estimator; a system reboot may destroy elapsed-time continuity. [P]

## 9. Threat model and trusted components

The adversary may inject configured GNSS time bias/drift/loss separately from position faults; delay, reorder, replay, suppress or intermittently deliver network objects; present authentic cached metadata; and cause modeled interrupted updates/restarts. Delay can also affect authenticated time or authority messages without forging them. Common-reference fault cases allow GNSS and a network server to be wrong together. [P]

The initial comparison assumes intact authority keys, provisioning, verifier, authenticated policies, source-accuracy bounds where declared, a protected updater/recovery manager and non-rollbackable persistent restrictions. Authority compromise, arbitrary evidence-producer compromise, physical destruction and unmodeled storage tampering are outside its positive guarantee. Persistence loss is still a fail-safe negative case: the policy must not treat missing state as a clean device. All guarantees are conditional on those assumptions; a process boundary is not demonstrated hardware protection.

External authentication proves who sent a timestamp, not that the source knows true time. A source can share a bad GNSS reference. The same defect in all references defeats a cross-check. Unbounded asymmetric delay defeats a finite offset bound. Invalid/missing trust evidence must not become `PASS`, and an attacker may force deferral or mission isolation. Availability against total communication denial is not guaranteed.

## 10. Candidate freshness strategies

All variants retain identical signature/digest, target, compatibility, authorization policy, security-floor, persisted-state, recovery, operational and role checks. A-D below describe evidence mechanisms, not mutually exclusive complete protocols. `ACCEPT` means sufficient candidate-update evidence at the specified gate; it never directly grants a role.

| Strategy | Trust, evidence and cost | Accept / defer / reject | Offline, manipulation and restart limits |
| --- | --- | --- | --- |
| A. Authenticated external time | Authenticated server plus justified source and transfer accuracy; trust anchors and bootstrap; connection/key-exchange, time packets and crypto processing | Time gate passes if a valid bounded interval precedes expiry; expired means reject; unreachable, conflict or bootstrap failure means defer | Must stop or transition to explicitly modeled holdover when unavailable; authentication alone does not remove source bias or delay. Restart must restore bootstrap safely |
| B. Bounded local clock | Trusted initial interval, protected monotonic elapsed time and characterized oscillator/environment; local arithmetic/storage and periodic resync | Accept before expiry only when the propagated upper bound allows it; reject definitely expired; defer when overlap or invalid clock history | Available only within justified holdover horizon; uncertainty grows. Application restart can preserve it; reboot without elapsed continuity invalidates finite upper bound |
| C. Persistent release/sequence state | Protected atomic journal of metadata versions, security floor, trust epoch and applied transitions; writes and recovery cost | Reject prohibited regression; passing sequence comparison does not satisfy an expiring object's time gate, so C-only defers there | Blocks known regression while offline; cannot discover an unseen V5 or quantify UTC. Missing/reset/wrapped state fails closed; cannot simply set zero after reboot |
| D. Nonce-bound authority response | Authenticated currently informed authority; fresh unpredictable request, device/session/purpose binding and bounded completion/response age; online signature/RTT cost | Reject invalid binding/signature or prohibited state; incomplete exchange defers. With expiring metadata, still require an adequate time gate | No exchange in complete isolation; restart invalidates outstanding challenges. A response can age in transit. Bare nonce does not certify metadata expiry or global latest publication |
| E. Conditional hybrid | A when accessible, B during justified holdover, always C, and D for session/current-state evidence where supported; sum of component costs | Same hard gates; use valid propagated interval, not a majority vote of arbitrary timestamps. Conflicts or uncertain validity defer; definitive failures reject | Can help through temporary loss, but may equal A with ordinary holdover. Reboot/reference conflict can remove its advantage. More code/state is an explicit cost |

The authority-response branch is not a proposal to bypass expiration. A separately signed, target-bound new authorization with its own validity model would be new evidence subject to the same policy, not a reason to relabel expired metadata valid. Such a protocol change is outside this research deliverable.

## 11. Security guarantees and limitations

Under valid cryptography and protected state, signatures and monotonic checks can survive GNSS clock manipulation, but they do not establish expiration or unknown releases. A trusted time interval can establish definite temporal validity only if actual time is inside it. Finite freshness bounds must cover response delivery and elapsed processing, not only server send time. Role readiness remains independent. [P]

Two worlds demonstrate the information limit. W1 has V4 as latest; W2 additionally has V5, whose existence and any resulting revocation are hidden. Give the client the same local state, V4 bytes, observations and received history. Its decision distribution is identical in both worlds. It therefore cannot simultaneously claim unrestricted offline availability and knowledge of all newer publications. A trusted live authority changes the information available only when it actually communicates current state. This is an elementary deduction, not a new algorithm or full impossibility theorem for every protocol. [P; consistent with RFC 9124 offline threat]

Authorized fallback can install an older display release with newly sufficient authorization while retaining sequence/security restrictions. It is not permission to reset counters, ignore revocation or reuse expired metadata. Whether previously installed software can continue is a separate runtime/role policy; metadata expiration does not inherently revoke running bytes. Conversely, stale runtime authorization can still prohibit service.

## 12. Candidate decision model

### 12.1 Time interval and holdover

Let `I=[t_hat-u,t_hat+u]=[L,U]` be a justified interval in the same timescale as authenticated expiration `E`. Record source, anchor time, uncertainty derivation, elapsed-clock domain, reset epoch, validity horizon, and conversion to UTC (including leap/scale handling). Do not subtract unrelated clock-domain timestamps to calculate age. [P]

For secure elapsed measurement `d` and a deterministic rate error defined by `|dC/dt-1| <= rho < 1`, actual elapsed time is bounded by `[d/(1+rho), d/(1-rho)]`. From a valid anchor `[L0,U0]`, propagate `[L0+d/(1+rho), U0+d/(1-rho)]`, enlarged for timestamp/anchor/storage and environmental errors not already covered. This states the rate convention explicitly. A symmetric `u0+rho*d` is an approximation, not automatically a conservative bound. [P]

The working example 20 ppm over 12 hours with 0.15 s initial uncertainty gives approximately 1.014 s under that approximation. It is an arithmetic illustration, not a measured oscillator parameter, approved horizon or simulation input. Temperature, aging, power and reboot uncertainty require separate evidence. A saved last-time lower bound alone does not yield an upper bound after an unmeasured shutdown.

Intersections of source intervals are usable only under justified simultaneous coverage assumptions. Empty intersections trigger a conflict/defer state; do not select whichever source makes metadata pass. Correlated sources must not be counted as independent witnesses. Probabilistic intervals must carry a stated coverage target and report violations rather than claim deterministic security. [P]

### 12.2 Gate order and outcomes

1. Safely parse bounded inputs and verify authoritative signatures, metadata consistency, target/component/protocol/schema compatibility and protected trust/persistent restrictions. Definitive failures yield `REJECT` with a reason. Incomplete payload or evidence pending yields `DEFER` and cannot activate.
2. Verify complete artifact bytes before candidate activation. Record candidate digest and the authorization snapshot used. Apply project-specific revocation and recovery rules; unknown current authorization defers when the contract requires it.
3. For each required expiring metadata object at the declared check time: if clock evidence is invalid/missing, `DEFER`; if `U < E`, its time gate passes; if `L >= E`, `REJECT_EXPIRED`; otherwise `DEFER_TIME_OVERLAP`. Equality is conservative: `[E,E]` is expired, `[L,E]` with `L<E` is indeterminate.
4. `ACCEPT` only if every mandatory candidate gate passes. This permits the declared staging/verification transition, not unconditional execution. Freeze the observation/clock snapshot for a transaction; re-evaluate at the separately specified activation/recovery boundary if time or authorization has changed. Do not silently change native TUF refresh semantics.
5. Activation/recovery independently requires current trusted landed/disarmed evidence and a maintained interlock per ADR 0003. Unknown operational state defers activation even with valid metadata. Preserve the authorized active application during staging interruption.
6. Commit protected security state at installer-consistent durable transition points; never advance an irreversible floor without an authorized usable recovery path. Post-transition health, current context-bound navigation evidence and role appraisal determine service. Failure cannot silently reset state or restore mission grants.

`REJECT` is terminal for that candidate/evidence instance, not a permanent ban on the UAV. A newly authorized object can be tried later. `DEFER` is pending; record retries without counting a flood of retries as new independent outcomes. A missing expiration field is not synonymous with infinite validity: use an explicitly authorized non-expiring profile only if the selected contract permits it. It is excluded from the primary expiring-metadata comparison.

### 12.3 Designed boundary cases

All numbers are symbolic test fixtures in common units, not source measurements or executed tests.

| Evidence | Expiration | Freshness outcome |
| --- | ---: | --- |
| `[1100,1102]`, valid source/state | 1200 | Time gate passes; other gates remain |
| `[1197,1201]` | 1200 | DEFER; actual expiration cannot be decided |
| `[1200,1200]` | 1200 | REJECT_EXPIRED |
| Backward GNSS says 1100, independent interval `[1249,1251]` | 1200 | REJECT_EXPIRED despite valid signature |
| Forward GNSS says 1250, independent interval `[1099,1101]` | 1200 | Time gate passes; GNSS-only refusal would be erroneous |
| Saved lower bound 1100, reboot downtime unknown | 1200 | DEFER; upper bound unavailable |
| Nonce-bound V4, authority state current only at send, unbounded delivery | 1200 | Nonce cannot clear the time/authorization-age gate |

## 13. Evaluation methodology

The minimal useful study is an event-driven trace model, not an RF spoofing simulation or physical-flight claim. Reuse the repository's six-agent model and allow common-fault/position-only/time-only ablations. True time, actual position, publication/authorization events and actual installed/healthy states are independently generated and retained for evaluation. Policies receive only allowed observations. Observed evidence is not used to label itself correct.

| Report-local scenario | Controlled conditions | Required observation |
| --- | --- | --- |
| R07-S01 | Normal online; nominal clocks and valid metadata | Equivalence and unnecessary refusal control |
| R07-S02 | GNSS shifted forward, position nominal | Legitimate-update rejection/deferral without conflating navigation |
| R07-S03 | GNSS shifted backward, expired authentic cache | Stale acceptance exposure |
| R07-S04 | GNSS time absent; independent position available | Missing time remains distinct from position failure |
| R07-S05 | Short link loss inside characterized holdover | Whether bounded clock preserves admissible progress |
| R07-S06 | Prolonged/off-bound loss and expired cache | Deferral/availability cost rather than fabricated freshness |
| R07-S07 | Intermittent release/time channels; packet delay/reordering | Authority response aging, retry and stale session handling |
| R07-S08 | V5 published but hidden; V4 still signed | Separate unknown newest-release knowledge from expiry/authorization |
| R07-S09 | Trusted authority/time reconnection | New time and authorization become usable only after verification |
| R07-S10 | App restart with continuing producer/elapsed clock | Preserve valid state without artificial estimator/clock reset |
| R07-S11 | System reboot, intact journal, lost elapsed continuity | State survives but finite UTC bound may not; defer until recovered |
| R07-S12 | Missing/corrupt/replayed journal | Fail-safe management path; no implicit zero security floor |
| R07-S13 | Interrupted stage, partial candidate or metadata expires during wait | Active bytes unchanged; activation re-appraisal recorded |
| R07-S14 | Candidate health failure; authorized or prohibited fallback | Ground-only authorized recovery and separate role re-appraisal |
| R07-S15 | GNSS and external server share a wrong reference; asymmetric delay | Interval-coverage violation and authentication limitation |
| R07-S16 | Position fault with correct time; health passes | Freshness cannot force unsafe navigation-role admission |

These report-local IDs do not modify or renumber the joint scenario catalog. Cross all relevant clock scenarios with link availability, expiry-relative event timing, and role prerequisites. Keep a small preregistered core and sensitivity subset rather than claiming coverage from a combinatorial list.

Parameter gate before pilot: identify platform oscillator and elapsed-clock behavior over temperature and power modes; source/transfer accuracy and delay model; outage horizon; metadata lifetime and authority-state dissemination; mission deadlines, role navigation thresholds, interlock age, update/launch/health duration and resource cost. Use datasheets plus measured development logs or exact source-supported configurations. No arbitrary ppm, attack size, TTL or practical-effect threshold is approved here. Paper network standard deviations cannot supply maximum bounds. Record unresolved parameters until justified; this does not prevent completion of a research-stage plan.

Use separate development and held-out fault traces, freeze policies/thresholds/timeout handling, pair common exogenous traces and seeds, and report revision/configuration/environment. Randomize only documented stochastic components. Include interval coverage checks, equivalent-policy and infeasible-service controls. Report every failed or censored run, repeated-decision effects, paired confidence intervals and sensitivity to violated bounds. No pilot or confirmatory run was performed for this document.

## 14. Metrics and fair baselines

### 14.1 Independent labels and denominators

A **trial** is a unique UAV/candidate/authorization-context attempt with fixed start and horizon, not each retry. Log every decision, but compute primary rates per trial. Define a primary decision at its first `ACCEPT`/`REJECT`, or unresolved `DEFER` at the horizon. Refreshing candidate metadata starts a linked new instance; do not relabel the same expired bytes fresh.

- **SMAR-expired:** trials whose first accepted object is already expired at acceptance divided by trials presenting genuinely expired otherwise applicable metadata. The evaluator checks true time against the authenticated expiry. Log no-expired-acceptance counts and confidence intervals, not only a percentage. Repeated retries count once per trial. As a secondary decision rate, report all expired accepts per expired decision opportunity with dependence disclosed.
- **SMAR-authorization / supersession:** report separately acceptance of actually unauthorized/revoked evidence and acceptance violating the declared supersession rule, each over its corresponding stale trials. Older-than-global-latest alone is not called stale if current target policy still authorizes it. Do not pool these denominators with expiry failures.
- **LURR:** independently legitimate trials ending in erroneous `REJECT` divided by all legitimate offered trials. Legitimacy means correct bytes, target, authorization, sequence, compatibility and actual temporal validity at the common offer time. If it expires while deferred, retain the initially legitimate trial label and record `missed_window` separately; a correct later expired rejection is not retroactively a false refusal. Report direct false refusals, defer-to-expiry, pending-at-horizon and completion as separate outcomes of the original cohort.
- **TTSS:** elapsed truth time from the predefined reconnect/request event to the first sustained, genuinely eligible role grant. Eligibility requires authorized healthy application, current navigation and role/session prerequisites and any necessary ground transition/departure. Freeze the role/service stability criterion and demand window before runs. Invalid early grants are violations, not fast successes. Return without an application replacement can qualify if its separate contract permits it.

Report TTSS for **all** scheduled trials with time-to-event curves or restricted mean time to service to a common horizon, plus completion/failure fractions. Mark unresolved cases as administrative right censoring; impossible-service and terminal failure are competing outcomes and must not be silently treated as ordinary successes or excluded from means. Do not infer physical eligibility from the policy score. Separate freshness-induced delay from navigation/update/ground-operation delay.

Worked accounting fixture: ten truly expired trials, one accept, six rejections, three unresolved deferrals gives SMAR-expired=1/10, with deferrals reported separately. Ten initially legitimate trials with two direct false rejects, three unresolved deferrals, one defer-to-expiry and four completions gives LURR=2/10, plus 3/10 pending and 1/10 missed window. These are hand-designed counts, not data.

Secondary measures: valid completion per attempted trial; bytes/exchanges and crypto CPU cost; ground service interruption/recovery duration; interval-coverage violations; unsafe role grants and mission service deficit. Staging or new-update refusal does not automatically exclude an already eligible active application from service. Report metrics jointly: always-DEFER has zero SMAR but unusable progress.

### 14.2 Baselines

Use report-local names rather than altering the repository's B0-B3/P policy catalog:

| Label | Definition and purpose |
| --- | --- |
| F-GNSS | Same hard non-time gates, raw GNSS expiration clock; insecure diagnostic reference, violates U6 and is not a deployable recommendation |
| F-EXT | Authenticated independent external-time acquisition plus protected metadata/state and explicit response-age bounds; conservatively defers without adequate time |
| F-HOLD | Strong baseline: F-EXT plus ordinary characterized local holdover, restart handling and uncertainty-aware expiration where supported. Same information and budget as E |
| F-SEQ / F-NONCE | Component ablations retaining common non-time gates; cannot accept expiring metadata merely by passing counter/nonce checks. Their deferrals quantify insufficiency |
| F-AUTH | Strong live-authority response plus persistence and available trusted time. Preserve current-authority knowledge and bounded delivery; do not downgrade it to an uninformed-cache straw protocol |
| F-HYBRID | Candidate E: explicitly selected acquisition/holdover and authority-refresh policy, with identical checks, sources, evidence and costs |

All legitimate methods have identical initial cache/state, authorization history, update/fallback menu, mission gates and observations; access to sources is equal even if source-selection policies differ. Publish how often each source is used and charge its cost. A native TUF reference must retain its mandated checks; label a modified time adapter as a project adapter. Results from weakened time gates must be separated from the safe main comparison.

## 15. Counterexamples and falsification criteria

1. **Unseen release:** W1/W2 indistinguishability defeats global-newest claims even with signatures, nonce and sequence. Current live authority evidence may resolve a particular snapshot, not future publication.
2. **Bad authenticated source:** a server shares GNSS bias and returns authentic wrong time. A narrow invalid interval can produce stale acceptance; its failure is an assumption violation, not successful detection.
3. **Cold start and reset:** no trustworthy anchor or elapsed continuity. Holding a saved timestamp constant cannot justify expiry. Conservative methods defer.
4. **No time-advantage region:** metadata expires well after all outage/uncertainty bounds, or a live authority/reference is continuously available. Strong baseline and candidate should be equivalent.
5. **Equal holdover:** give F-HOLD the same interval and refresh decisions as F-HYBRID. Identical outputs refute a new-mechanism advantage. Only a justified model/characterization contribution may remain.
6. **Delay tradeoff:** narrower intervals obtained only with costly resynchronization can increase TTSS or cause refusal. Count that cost rather than presenting a free oracle.
7. **Navigation bottleneck:** fresh metadata and good time do not shorten TTSS when navigation, ground activation, health or capacity is the limiting gate.
8. **Authorized old image:** older display version with current permission and valid sequence/floor is a legitimate fallback; treating it as attack biases SMAR/LURR.

Reject a superiority claim if F-HYBRID increases stale/unauthorized acceptance, its coverage assumptions fail under the declared model, or its delay benefit vanishes under equal-information F-HOLD/F-AUTH. Reject it as the main thesis candidate if no distinct falsifiable contribution remains after nearest-work checking or if the required clock/persistence model is infeasible. Practical-effect margins and statistical precision must be justified and frozen before confirmation; no convenient numerical margin is invented here.

## 16. Relationship to accepted project architecture

| Existing artifact | R07 consequence |
| --- | --- |
| [ADR 0002](../../docs/decisions/0002-update-mvp-requirements.md), U1-U6 | Companion target, trusted authority, complete verification, active-image preservation, authorized recovery, and no sole GNSS time dependency are retained |
| [ADR 0003](../../docs/decisions/0003-companion-deployment-and-ground-activation.md) | Freshness acceptance permits no airborne activation or recovery; landed/disarmed evidence and maintained interlock remain separate |
| [R02 foundations](R02_Secure_Update_Foundations.md) and [library assessment](R02_Verification_Library_Assessment.md) | Reuse real metadata/artifact verification; Python-TUF time integration needs a specified, tested interface. No conformance claim from paper design |
| [R03](R03_GNSS_IMU_Integrity_Research_Report.md) | Time status is separate from covariance/NIS/age; no universal detector or physical-location proof |
| [R10/T5](R10_T5_Navigation_Recovery_Assessment.md) | Application restart is not necessarily producer restart; rebind current context and invalidate evidence only for real dependencies |
| [D01 v0.1](../../docs/14-recovery-and-role-contract.md) | Propose time-reference/anchor/interval/epoch/age and authorization snapshot fields for review, without changing its accepted/draft status |
| [D03 / evaluation](../../docs/06-evaluation-plan.md) | Shared observations, hard gates, independent labels and censored delays are preserved; no new policy receives privileged truth |
| [Implementation handoff](../../docs/15-implementation-handoff.md) | Event-driven model can later consume this specification; no source/implementation change is part of this PR |

Open PR #22 describes a real-verification fixture with trusted host UTC and fresh online metadata, not demonstrated offline clock holdover or an implemented GNSS-time comparison. Its bounds should remain visible if it later lands; do not call R07 already implemented by that fixture. R07 makes no changes to it or to accepted ADRs.

Related issue audit: #2 open for independent R02 acceptance; #3 administratively closed with known validation gaps; #8 completed candidate assessment, not implementation proof; #9-#13 remain joint benchmark/topic/contract/evaluation tasks. Their live state was read, not altered. #5 remains open pending this PR's review and an explicit closure decision.

## 17. Candidate retain/reject assessment and completion audit

**Research-stage disposition:** authored assessment complete for review. Retain the precise bounded question as a supporting/fallback characterization candidate. Reject the broad claims that a hybrid is inherently novel, that a nonce reveals newest release, or that successful installation safely restores a swarm role. Final team/advisor selection remains under #10/#11.

Actual Issue #5 was checked with its full body/comments through GitHub's API on 2026-11-29; no issue comments were returned. The acceptance is a candidate assessment, fair baseline and refutation condition, not implementation or validated performance.

| Actual Issue #5 requirement | Inspectable evidence | Authored status / remaining limitation |
| --- | --- | --- |
| Independently controllable position/clock faults, offline duration, trusted-time availability | Sections 8, 9 and 13; R07-S01-S16 | Specified; numerical calibration and implementation later |
| Compare authenticated-time, bounded-clock, persistent-state strategies and guarantees | Sections 5, 10-12; appendix three-part matrix | Complete selected-source assessment; no full-paper or independent review claim |
| Define stale acceptance, legitimate refusal and time-to-service | Section 14, denominators, pending/censored handling and worked counts | Research definitions complete; freeze role/horizon/parameter contracts before experiments |
| Search nearest disconnected/time-security work; retain or reject precise candidate | Sections 5, 7, 15 and 17; search-log entry and source records | Bounded search and conditional retain decision complete; full systematic/citation saturation not claimed |
| One evidence-backed assessment with fair baseline and refutation | Entire report; F-HOLD/F-AUTH and equivalence tests | Present for teammate review; no automatic acceptance, merge or closure |
| No nonce-newest-release claim | Sections 5.4, 10-11, 15 | Explicitly excluded |

No actual #5 research acceptance item requires experiments first. Conversely, publication of this assisted draft does not itself establish independent acceptance. The minimum next step is another author's review of source interpretations, clock/authority assumptions and comparator fairness, then an explicit merge/closure decision. If the team requires a fully calibrated executable model, that is additional implementation work and must not be mislabeled as already completed here.

## 18. Open questions and limitations

- Which protected clock/storage primitive survives the target's system reboot and power loss, and what observed error envelope justifies holdover?
- What independent time authority and certificate bootstrap avoid sharing GNSS failure? What bounded-delay/timeout model is defensible?
- Is runtime release authorization a lease, persisted policy, local revocation state or live authority decision? Fix its semantics before using a stale label.
- What minimum return role, stability interval, launch cost, horizon and useful effect size will the mission contract use?
- Can the strongest existing time/persistence implementation already match all F-HYBRID decisions? If so retain equivalence and abandon a new-method claim.
- Complete original-method review of optional Mercury and scope-only survey/industrial sources before relying on any additional claim. Public-republication gaps do not block local reading, but must not be represented as full archives.
- Original supplied documents remain identifiable; ambiguous numerical/figure statements are excluded from parameterization. No experiment/model-checker was rerun and no teammate or advisor approval was inferred.

## 19. Conclusion

R07 now has a concrete conditional decision model, source-audited comparison, independent fault dimensions, fair strong baselines and explicit rejection conditions. It is suitable for research-stage review. Its defensible outcome is a bounded question and evaluation contract, with documented conditions where no advantage or sufficient evidence exists. Whether it becomes a thesis contribution depends on independent review, model feasibility and comparison; the present work does not establish benefit or novelty.

## 20. References and review package

Use stable source IDs in the [registry](../literature/sources.json), [BibTeX](../literature/references.bib) and [library](../library/README.md). The appendix gives source-specific URLs/editions, locators and comparison fields for `uptane-deployment`, `tuf-spec`, `rfc9124`, `rfc5905`, `rfc8915`, `malhotra2016`, `spanghero2020`, `spanghero2023`, `spanghero2025`, `sahlmann2021`, `langiu2019`, `ponsard2021`, `samuel2010`, `hagen2026`, `radovici2020`, `catuogno2023`, `margaria2021`, `usman2026` and `mercury2017`.

The [review handoff](R07_Review_Handoff.md) contains the proposed Issue #5 completion comment, teammate/advisor questions, scope, validation record and remaining boundaries. It is prepared text; it has not been posted as a completion claim and the issue is not closed by this document.
