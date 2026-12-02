# Research and prototype integration review - 2 December 2026

Prepared by the assistant acting on Samet Ünsal's request to inspect and merge the submitted PRs. This is a maintainer-assisted artifact/integration review, not a completed team meeting, advisor approval, full re-audit of every cited paper or a final research report.

## Disposition and exact scope

| PR | Accepted artifact and checks | Acceptance limit |
| --- | --- | --- |
| [#26](https://github.com/mathissdupont/swarm-rejoin/pull/26) | Halil's R02 cross-review and citation clarifications. Checked the report/trace changes and archived RFC 9334 nonce/claim-time distinction against the cited passages | R02 desk deliverables and the requested another-author review are supplied. No new conformance, hardware or runtime assurance follows |
| [#27](https://github.com/mathissdupont/swarm-rejoin/pull/27) | R04 search log, reading notes and assumption/comparator matrices. Checked common evidence/gates, role capacity, nonanticipative recourse, horizon/progress assumptions and the retained generic-B3 equivalence case. Inspected archive rights/provenance and the original-source boundaries | Accepts the authored literature/comparator package. Generic lookahead, role reassignment and swarm updating are prior art. No new-policy benefit or full-source replication is accepted |
| [#28](https://github.com/mathissdupont/swarm-rejoin/pull/28) | R09's selected DMV candidate, directional interfaces and modeled ground-duty trace. Independently recomputed all 24 permutations of its stated covariance recurrence; checked its scalar specialization against Zhu/Kia equations 14-16 | The example is an analytical fixture, not true localization error or a flight result. It does not adopt T4 as the final thesis or validate sensor/heading assumptions |
| [#29](https://github.com/mathissdupont/swarm-rejoin/pull/29) | R11 staged design, grouped contrast, optional factorial expansion, conditional fault triggers, independent labels, censoring/denominators and equal-information baselines | Grouped G versus L/A comparisons do not identify separate three-factor effects. Implementation, parameters, sample size and advisor acceptance remain pending |
| [#24](https://github.com/mathissdupont/swarm-rejoin/pull/24) | Authored Dong/NeRTA reading extensions, comparator limits and edition-specific acquisition record. Checked NeRTA's retained timing-sample interpretation against original PDF pages 19-20 and its update-model limitation. The original page 20 plot was inspected | The supplied Dong pre-proof is not independently available in this checkout for a full-source recheck. Its NC/ND rights are not replaced by the VOR's Crossref license. R01 remains open; notes are accepted with their explicit reading limits |
| [#22](https://github.com/mathissdupont/swarm-rejoin/pull/22) | Real TUF verification plus modeled lifecycle/evidence smoke fixture. Reconciled current research and reran the 55-test suite, dependency consistency, CLI smoke and repository checker in a fresh integration environment | Authored observations are not a GNSS estimator, real process installer, comparative experiment, remote attestation or originality finding. Final CI is checked at the reconciled PR head before merge |

The authors' source-reading records remain their attributed, assisted submissions. This review checks selected claims and integration boundaries; it does not retroactively upgrade every source's reading depth or fabricate an independent reproduction.

## Arithmetic check for R09

Using exactly the submitted per-axis recurrence, fixed `ABCD` gives 95.5154292203, topology order `BCDA` gives 94.0261484931, and greedy `CADB` gives 93.2512812672 for the sum of four sampled team covariance traces. Exhaustively enumerating 24 permutations gives 92.3196815307 for `ADCB` and `DACB`. These reproduce the rounded table. They are neither RMSE nor a time-integrated physical error measurement. The mean-state update, actual noise, consistency under faults and deployment timing were not executed or validated here.

## Reconciliation and archive preservation

- Merged shared registry/BibTeX/matrix records without dropping either R04 or R09 reading trail. Kept established source locations and byte identities rather than reimporting the same papers.
- R11's `tarapore2017-swarm-faults` PDF and all-page Markdown were byte-identical to existing `tarapore2017`. Consolidated the ID and references into the existing archive, preserving both reading histories. Original files retain their hashes.
- Dong's actually supplied Journal Pre-proof is recorded under its NC/ND terms with redistribution unconfirmed. The distinct VOR metadata remains documented separately. No restricted full text was added.
- Preserved Ceren's relocated RASUES source location and current archive inventory when integrating the older code branch.
- Corrected source-count/status text to reflect the combined registry. Storage now comprises 65 records, 37 complete named-source Markdown captures and 25 original PDFs; storage counts are not completed reviews.

## Checks performed

After each research reconciliation, `python tools/check_repo.py`, the 11 source-library tests and whitespace checks passed. The combined code/research tree also passed `pip check`, all 55 tests (44 prototype plus 11 archive) and the nine-event CLI fixture on Windows/Python 3.14.2. The fresh environment used the constrained dependencies. Repository consistency validates hashes/links/status structure, not truth of every scientific claim.

## Issue acceptance and remaining gate

Close **#2** for delivered R02 research and Halil's source/trace cross-review, **#4** for the authored search/reading/comparator package, and **#7** for the conditional T4 candidate assessment and checked sequence. These are desk-work acceptance decisions made under Samet's integration request. They do not mark the final topic, experimental method or sensor calibration accepted. Separate remaining work must not indefinitely reopen completed authored literature deliverables.

Keep **#1** open for the stated primary-source/independent-reading gaps, **#5** for the outstanding R07 acceptance review, **#9** for the actual advisor discussion about empirical contribution, **#10/#11** for final topic/contribution and advisor decisions, and **#12/#13** for the shared validated model and final evaluation contract. No advisor response or three-author agreement has been recorded by this review. The 2 December gate is a target, not a meeting that can be invented retrospectively.

Next: choose the main question using the delivered alternatives, validate one navigation/recovery model, fix the mission/role contract and strong nominal/contingency comparator, then build the real Linux service lifecycle and research simulation. Prepare the final research synthesis only after these remaining acceptance decisions are recorded.
