# Research closeout: technical review and remaining acceptance

Date: **2026-12-02**. Prepared by Codex at Samet Ünsal's request to finish the research stage. This is an assisted technical desk review, not a new teammate review, team meeting, advisor response, experiment or final research acceptance. The [integration review](2026-12-02-integration-review.md) records the previously merged submissions.

## Scope and evidence examined

Checked the live bodies of open issues #1, #5 and #9-#13 and the current R01 comparison, R07 report/claim appendix/review handoff, R05 comparison and implementation handoff. The distinction below follows the issues' actual deliverables: a research candidate assessment does not require a completed implementation or measured improvement.

For the source checks below, read the indicated passages in the existing complete Markdown captures on 2026-12-02. This does not upgrade them to fresh end-to-end paper reviews. The linked archive records retain source URLs, editions, license evidence and file checksums; no source was duplicated or newly archived.

| Research claim | Primary evidence checked | Finding and limit |
| --- | --- | --- |
| Ahead/behind clocks affect update expiry differently; civilian GPS is not automatically secure time | [Uptane Deployment 2.1.0](../library/uptane-deployment/README.md), sections 3.1-3.1.1, captured PDF pages 7-8 | Supports R07's separation of authenticated messages and trustworthy physical time. External-source correctness remains an assumption. |
| TUF fixes a transaction reference time rather than validating the host clock | [TUF 1.0.37](../library/tuf-spec/README.md), “Record fixed update start time” and root freeze check | Supports the report's boundary. The proposed interval gate is project work; native TUF is not claimed to implement it. |
| A disconnected client can receive a release newer than its installed version but older than available | [RFC 9124](../library/rfc9124/README.md), sections 3.7 and 4.2.2 | Counters/signatures alone do not discover hidden releases. Expiration profile and runtime authorization remain separate. |
| NTS request binding does not remove asymmetric-delay error | [RFC 8915](../library/rfc8915/README.md), sections 5.3 and 8.6 | The identifier is at least 32 octets in this protocol; authenticated unmodified packets can still be delayed. This is not a universal project-token size or a physical-time guarantee. |
| NeRTA's update timing result uses specific scheduler/update assumptions | [El Yaacoub et al.](../library/yaacoub2023/README.md), section 3.2, section 7.1 and section 8 “Update Model” | Known non-preemptive stage costs and valid intermediate states are required. Evaluation models an update as a bounded task rather than performing installation. The stated 4,881 observations minus 571 excluded cases gives 4,310 retained timing pairs, not missions. |
| RASUES's conceptual recovery flow and implemented watchdog support differ | [Usman et al.](../library/usman2026/README.md), section 5.4 | The prototype explicitly does not support AWDT with the named TPM. Preserve the existing note's distinction; do not describe conceptual recovery as an executed watchdog implementation. |

Dong's DOI was requested again through the web tool on 2026-12-02, but it did not return accessible content. The [existing source record](../library/dong2026/README.md) and Halil Abacı's [section-specific reading note](../literature/notes/dong2026.md) remain usable attributed evidence. This review did not independently inspect the supplied pre-proof. Unknown properties remain unknown; redistribution/acquisition and scientific reading are separate tasks.

## R07 technical disposition

R07's four authored issue #5 deliverables have inspectable evidence in report sections 5, 8-15 and 17 and its claim appendix. The checked core interpretations require no correction in this pass. Its fair F-HOLD/F-AUTH comparators and explicit equivalence cases prevent claiming that an ordinary hybrid is inherently novel. **The candidate-assessment deliverable is technically ready for acceptance; it is not a calibrated clock design or an adopted thesis topic.**

Independently re-derived the stated rate-convention bound: if `|dC/dt - 1| <= rho < 1` and a continuous elapsed clock advances by `d`, true elapsed time lies in `[d/(1+rho), d/(1-rho)]`. The anchor interval therefore propagates as stated in R07. A rational-arithmetic calculation of its illustrative 20 ppm / 12 hour / 0.15 second example gives deviations of about `1.0139827203` seconds below and `1.0140172803` seconds above the nominal center. Thus `1.014` seconds is a rounded illustration, not an exact conservative symmetric bound. No oscillator value or deployment horizon is validated by this arithmetic.

Checked the expiry cases directly: `U < E` passes only the time gate; `L >= E` is expired; overlap defers. These conclusions require actual time to be covered by the interval. After unmeasured shutdown, a stored lower bound does not supply a finite upper bound. The report preserves these assumptions and excludes its proposed adapter from implemented capabilities.

The original request for another author's review is not fulfilled by labeling this Codex pass as Samet's, Ceren's or Halil's review. A teammate can accept the desk deliverable or identify a specific source/logic correction. That acceptance should not wait for a simulator, oscillator calibration or positive performance results.

## Finite remaining research gate

| Item | Available work | Exact remaining acceptance | Work that must not be added as a research-closeout prerequisite |
| --- | --- | --- | --- |
| R01 / #1 | Three source-specific notes and claim comparison; local originals for NeRTA/RASUES | Another author's claim check; resolve the bounded Dong reading/access question or explicitly accept a limited comparison without absence claims | Numerical reproduction of every source or unrestricted redistribution of the pre-proof |
| R07 / #5 | Complete candidate assessment plus this selected-source technical check | Record the requested teammate's accept/correct disposition | Implementing holdover, collecting oscillator measurements or making T2 the main topic |
| R05 / #10 | Six-way comparison and [dated update](../reports/R05_Topic_Comparison.md#2-december-evidence-update-for-the-research-gate) | Team review of the proposed single main/fallback question using the merged evidence | Completing six separate theses or demonstrating a new algorithm before selecting a question |
| R11 / #9 and advisor / #11 | Candidate study, strong comparators and prepared contribution question | Actually ask whether a model plus reproducible comparative characterization is acceptable when a candidate policy matches a strong planner; record the answer and scope | Inventing advisor approval or hiding an equivalent/negative outcome |
| D01 / #12 | Recovery/navigation/role contract draft and designed cases | Ceren validates or refutes one navigation-readiness model; Samet checks recovery paths; Halil checks mission demand and nonanticipative decisions; record the cross-review | A calibrated full flight simulator, real onboard installer or arbitrary filter reset |
| D03 / #13 | Draft evaluation definitions, independent-label plan and staged joint-fault design | For the chosen question, freeze the primary outcome, fair comparators, denominator/censoring rules, negative controls and worked examples | Confirmatory results or a convenient unsupported improvement threshold |

The main scientific gap is not another general search: the proposed recovery-to-navigation readiness difference needs a defensible model, and any policy claim needs comparison with generic contingency-aware planning. A conditional empirical contribution may survive equivalence, but its acceptability requires an actual advisor answer.

## Completion rule

The general source-gathering pass and authored candidate assessments are available. **The research stage is not yet fully closed.** Close it when the remaining source/reviewer dispositions, one chosen question and contribution type, and the topic-specific model/evaluation contract are recorded. Carry bounded access gaps as limitations where the accepted scope permits; do not invent missing evidence. Continue targeted related-work maintenance during implementation.

Samet requested a working focus by **3 December 2026**. This is a decision target, not evidence that a meeting or approval happened. Produce the final research synthesis after the acceptance records above exist, using the retained source records and these explicit limitations. This review is not that final synthesis. No GitHub issue state was changed by this file.

## Follow-up under the explicit closeout instruction

Later in the same session, Samet explicitly instructed the agent to complete and close the outstanding work. Under that authorization, accept **#5** as a delivered candidate assessment and **#10** as a delivered comparison/proposed decision, based on the technical evidence above and [ADR 0005](../../docs/decisions/0005-research-closeout-proposal.md). This is maintainer-authorized, Codex-assisted desk acceptance; it does not impersonate an independent human author review or final topic approval.

Accept **#9** for the delivered benchmark candidate assessment and staged plan. Its still-unasked advisor question is transferred explicitly to existing **#11**, rather than marked asked or answered. The open advisor issue retains that obligation.

The [concrete research protocol](../reports/Research_Protocol_2026-12-02.md) now supplies a bounded development-model proposal, common comparator semantics, three designed hand cases and worked metric accounting for #12/#13. Their required team reviews and final model acceptance remain outstanding. R01/#1 also stays open because full-source/another-author requirements are not satisfied by a selected-source Codex check. The earlier acceptance table is the audit before this explicit closeout instruction; this follow-up records the narrower desk-work acceptance boundary.
