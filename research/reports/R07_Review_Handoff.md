# R07 - Review handoff and proposed Issue #5 completion comment

Date: **2026-11-29**. Author-stage assisted deliverable for Ceren Tolunay with Samet Ünsal. This file prepares review material; it does not claim a completed independent review, post a message, merge a PR or close an issue.

## Changed evidence

- [Research report](R07_Secure_Update_Freshness_Research_Report.md): precise question; literature synthesis; assumptions; A-E strategies; interval/holdover and ACCEPT/DEFER/REJECT model; independently controlled faults; strong baseline/metrics/refutation; architecture alignment and actual Issue #5 acceptance mapping.
- [Evidence appendix](R07_Claim_Evidence_and_Literature_Matrix.md): source locators, input-page mapping, corrections, full three-part literature matrix, reading depth and publication gaps.
- [Contributor original](supporting/r07/README.md): unchanged 24-page research PDF including notebook images; English provenance record.
- Registry/BibTeX/matrix/search log and source library: fifteen additional retained records, permitted originals/all-page Markdown and explicit record-only statuses; reuse existing RASUES archive.
- Research index and R07 backlog row: links to this inspectable authored deliverable. No accepted ADR, implementation module, joint scenario catalog or unrelated issue state changed.

## Validation record

The recorded checks below validate repository/storage consistency, not science, clock bounds, peer acceptance or measured mission benefit. Exact final results are filled after running the checks:

- `python tools/check_repo.py`: passed with 50 source/library records, 15 planned scenarios and 531 local links (offline consistency only).
- `python -m unittest discover -s tests -p test_source_library.py`: all 11 existing archive-integrity tests passed.
- `git diff --check` and staged whitespace checks: passed.
- New PDF checksums and per-page Markdown heading counts: passed for seven original PDFs (171 pages); RFC 5905 complete plain-text checksum verified. Contributor PDF is byte-identical and existing RASUES matches the supplied file. Three pre-existing Ceren Markdown checkouts were restored from CRLF to their already-declared LF hashes, without content/index changes.

## Independent review questions

1. Samet: confirm current-authorization/revocation semantics, persistent-state transition points, TUF clock adapter boundaries and ground-only recovery. Can the live-authority comparator already match the hybrid?
2. Ceren: justify elapsed-clock rate convention, boot/reset behavior, reference independence and time interval coverage; ensure all paper numeric observations remain excluded from uncalibrated parameters.
3. Halil: review trial/cohort denominators, defer-to-expiry and censoring/competing failures, TTSS start/role conditions, paired traces and equal-information F-HOLD/F-AUTH comparison.
4. Team/advisor: accept T2 as a supporting/fallback comparative characterization, reject it, or consider it as the main question only through #10/#11. Is a negative/equivalence characterization sufficient contribution? No answer is inferred.

## Proposed Issue #5 completion comment

Prepared text only; replace the PR placeholder after submission and post only following the team's explicit completion decision:

> R07's authored research-stage candidate assessment is available in [PR #25](https://github.com/mathissdupont/swarm-rejoin/pull/25), with a detailed English report, claim/source audit, three-part comparison matrix and preserved contributor working PDF.
>
> The assessment specifies independent position/time/connectivity faults, offline duration and time-source availability; compares authenticated external time, justified local holdover, persistent state and request-bound authority evidence; defines SMAR, LURR and TTSS with denominators, defer and censoring rules; and supplies strong equal-information baselines and explicit refutation/equivalence conditions. It retains T2 conditionally as a bounded characterization candidate and rejects a generic hybrid-novelty claim.
>
> The proposed interval-expiration model is conditional on coverage of actual time. A nonce is not proof of global newest-release knowledge. Current release authorization, complete artifact verification, permitted recovery, landed/disarmed interlock, health and navigation-role admission remain separate gates.
>
> Author-stage evidence is ready for review. No experiment, implemented time adapter, formal-proof rerun, independent teammate/advisor acceptance or final topic choice is claimed. Source reading and redistribution gaps and uncalibrated parameters remain explicit. Review this PR before any merge or Issue #5 closure.

## Completion boundary

All four authored Issue #5 research deliverables have report/appendix evidence; no simulation result is required for that desk-work acceptance. The PR is to remain open and Issue #5 unchanged, as requested in the task text. Independent review and an explicit completion decision are next. Implementation/calibration should have their own later acceptance criteria rather than being reported as completed now.

## Contributor folder follow-up

The seven supplied papers with archived PDF/Markdown pairs are now stored under `research/literature/cerentolunay/` at the contributor's request, including the previously existing RASUES pair. Central library records and the manifest index the unchanged relocated bytes; no duplicate originals were introduced. Repository checks passed with 531 local links and all 11 archive tests.
