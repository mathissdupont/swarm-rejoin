# SWARM-REJOIN

**An undergraduate thesis workspace connecting GNSS integrity, secure software updates, and UAV swarm rejoining.**

**Team:** [Samet Ünsal](https://github.com/mathissdupont) · [Ceren Tolunay](https://github.com/cerentolunay) · [Halil Abacı](https://github.com/halilabaci)

**Status** — A six-vehicle development simulation now connects the D01 navigation model, signed updates and independent D03 accounting. Topic approval and the novelty assessment remain open.

**Planning target:** May 2027, subject to the university's official deadline.

The team's research direction is to combine **GNSS reliability, secure software updates, and UAV swarms**, using safe rejoining and mission continuity as the starting scenario. The first literature pass found relevant overlapping mechanisms, but it does not establish whether this specific joint problem has already been solved. This repository starts with a **research question and scope assessment**, rather than a claim of proven novelty.

The working title is **GNSS-Aware Secure Updates and Rejoining in UAV Swarms**. The candidate question is whether navigation integrity evidence can inform secure update/recovery and re-admission decisions while preserving mission service. The mechanism, scientific contribution, and benefit remain to be investigated. GNSS is a central research input, not an optional feature.

## Start here

Run the [paired simulation](experiments/README.md#paired-development-simulation) from the repository root with Python 3.12 or later.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -c requirements-runtime.txt -e ".[simulation]"
.venv/Scripts/python.exe -m experiments.dashboard
```

Open [the local simulator](http://127.0.0.1:8765/) to compare three fleet policies, inspect a vehicle or schedule a GNSS fault. See the [dashboard guide](experiments/README.md#interactive-dashboard) for controls and interpretation. Stop the server with Ctrl+C.

For a standalone run without the dashboard, use the same environment.

```powershell
.venv/Scripts/python.exe -m experiments.mission --fleet --case joint --seed 0 --demand 6
.venv/Scripts/python.exe -m experiments.pilot
```

The [fleet pilot](experiments/README.md#fleet-scheduling-and-pilot-runs) produces a chart in `report.html`, matched mission rows and paired bootstrap summaries in CSV.

For an individual mission, open `timeline.svg` in the printed output directory to inspect assignments and invalid intervals across policies. Check `manifest.json` for parameters, metrics and file hashes.

The [first fleet pilot note](research/reviews/2026-12-15-fleet-pilot.md) documents the matched grid, an unsafe grant replay and the update cost of deferral.

See the [15 December development review](research/reviews/2026-12-15-development-review.md) for the D01 navigation replay, software recovery boundaries and proposed D03 accounting changes.

For the accepted submissions, validation and remaining research gates, read the [2 December integration review](research/reviews/2026-12-02-integration-review.md).
For the research closeout, use the [source/acceptance review](research/reviews/2026-12-02-research-closeout-review.md), [single-question proposal](docs/decisions/0005-research-closeout-proposal.md) and [concrete model/evaluation protocol](research/reports/Research_Protocol_2026-12-02.md). Remaining source/team/advisor decisions are explicit; these documents do not claim experiments or final approval.
For the team discussion, begin with the [plain-language idea and originality test](docs/13-team-brief.md).
For the next work assignments, coding entry criteria and Windows/Linux simulation setup, use the [implementation handoff](docs/15-implementation-handoff.md).
To run the first executable fixture, follow the [prototype quickstart](docs/16-prototype-quickstart.md).

1. Read the [topic assessment and alternatives](docs/01-topic-decision.md).
   Compare the [six candidate thesis topics](docs/09-topic-shortlist.md) before committing to a final question.
2. Follow the [literature review protocol](docs/03-literature-review-protocol.md) and inspect the [source matrix](research/literature/matrix.md).
3. Use the [research brief](docs/02-research-brief.md), [system design](docs/04-system-design.md), and [threat model](docs/05-threat-model.md) to challenge the candidate.
4. Examine the [specific contribution candidate and 2 December gate](docs/12-contribution-and-decision-gate.md).
5. Agree on the [evaluation plan](docs/06-evaluation-plan.md), then work from the [team roadmap](docs/07-roadmap-and-team.md) and [backlog](docs/08-backlog.md).

## What exists today

- An evidence-based topic assessment, six candidate thesis topics, and a keep/pivot gate.
- Sixty-five tracked references with access and reading status, BibTeX, search records, and review templates.
- An [originality assessment with a worked decision example](research/reports/Originality_Assessment_2026-11-27.md) and [D01 recovery/navigation/role contract draft](docs/14-recovery-and-role-contract.md). The candidate now checks navigation readiness after authorized recovery before activation; ordinary stale-evidence handling is shared baseline behavior, and a generic contingency-aware comparator may match the proposal.
- A [central source library](research/library/README.md) with full Markdown/original PDFs where obtainable and redistributable, plus explicit records for missing material. Follow the [archive workflow](docs/10-source-archive.md) for future research.
- Ceren's [R03 navigation research draft](research/reports/R03_GNSS_IMU_Integrity_Research_Report.md) and an [independent review dated 2026-11-01](research/reviews/2026-11-01-r03-review.md), with remaining work stated explicitly.
- A [source-based R02 starting note](research/reports/R02_Secure_Update_Foundations.md) covering update authority, manifests, recovery, GNSS time, and two designed failure traces.
- A [versioned R02 library desk assessment](research/reports/R02_Verification_Library_Assessment.md) and [research closeout assessment](research/reports/Research_Closeout_Assessment_2026-11-16.md), distinguishing available source evidence from pending cross-review, topic selection and implementation.
- R02's [authored research handoff](research/reports/R02_Secure_Update_Foundations.md) and [Halil Abacı's cross-review](research/reviews/2026-11-30-r02-halil-review.md) are accepted for desk-work completion in the [2 December integration review](research/reviews/2026-12-02-integration-review.md). Research-topic and experimental acceptance remain separate.
- Samet's [T3 configuration-rollout](research/reports/R08_T3_Navigation_Configuration_Assessment.md) and [T5 recovery/evidence](research/reports/R10_T5_Navigation_Recovery_Assessment.md) candidate assessments, plus a [six-topic comparison](research/reports/R05_Topic_Comparison.md), [benchmark candidate](research/reports/R11_T6_Joint_Fault_Benchmark_Assessment.md) and [nearest-work evidence table](research/reports/R01_Closest_Work_Comparison.md). These are research artifacts, not adopted replacement topics or experiment results.
- [Six accepted update requirements](docs/decisions/0002-update-mvp-requirements.md) for the mission/coordination application prototype, with remaining library, contract, and review work identified.
- An [accepted companion deployment boundary](docs/decisions/0003-companion-deployment-and-ground-activation.md): target an onboard Linux mission application and activate only while confirmed landed and disarmed. The exploratory fixture uses Python-TUF; hardware and production-installer choices remain open.
- A [draft update-manifest information model](docs/11-update-manifest-draft.md) separating release authorization, artifact binding, compatibility, runtime evidence, and a possible TUF mapping; this is not an implemented schema or verifier.
- A proposed architecture, explicit trust assumptions, baseline comparisons, and a fault scenario catalog.
- A [replanned calendar through May 2027](docs/07-roadmap-and-team.md), with owners, exit criteria, a contribution gate and an early stop/pivot rule.
- A dependency-free repository checker and a GitHub Actions workflow.
- An [offline evaluator](src/swarm_rejoin/evaluation.py) for [role shortfall, grant violations and recovery fractions](docs/06-evaluation-plan.md#executable-accounting-checks) with hand-accounted tests. It requires independent truth and complete intervals.
- A [Python-TUF verification and modeled lifecycle fixture](docs/16-prototype-quickstart.md), with real signed metadata/payload checks, authorized fallback, navigation-context role gates and behavioral tests. This is exploratory infrastructure under [ADR 0004](docs/decisions/0004-exploratory-verification-fixture.md), not the final research simulator or evidence of novelty.

The [mission runner](experiments/mission.py) supports a single returning vehicle or a serial queue for three returning vehicles. The queue compares fixed order, nominal and contingency planning using synthetic planar observations. The separate smoke fixture uses authored evidence. A distinct P, full assignment planning, a real process installer, PX4 integration and confirmatory results remain open. A signed release manifest cannot by itself prove what software is running on a remote UAV.

## Run the exploratory fixture

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -c requirements-runtime.txt -e .
.venv/Scripts/python.exe -m swarm_rejoin.demo
.venv/Scripts/python.exe -m unittest discover -s tests -p "test_*.py"
```

The [quickstart](docs/16-prototype-quickstart.md) includes Linux commands, saved run artifacts and exact trust/model limits. The fixture's nine deterministic events are an integration check, not an experiment measuring GNSS integrity or a policy advantage.

## Repository layout

```text
docs/                    Research questions, architecture, evaluation, and decisions
research/literature/     Source registry, bibliography, matrix, searches, initial notes
research/library/        Source captures, original PDFs, rights/provenance, acquisition gaps
research/templates/      Paper reviews, experiment reports, meetings, decisions
experiments/             D01 traces, paired mission simulation and planned scenario catalog
src/swarm_rejoin/        Exploratory verification, modeled lifecycle and authored evidence fixture
tests/                   Behavioral verification/lifecycle/fixture tests and source-library tests
tools/check_repo.py      Offline checks for references, links, and scenario metadata
.github/                 Review templates and repository checks
```

## Check the workspace

Python 3.12 or newer is sufficient; no third-party package is required for these checks.

```powershell
python tools/check_repo.py
```

The checker validates repository consistency. It does not verify scientific claims, live URLs, cryptographic signatures, or flight safety.

## Research principles

- Keep all repository documentation, code, issues, and commit messages in English.
- Separate observed evidence, proposed mechanisms, assumptions, and unresolved questions.
- Compare against a credible secure-update baseline as well as simple identity baselines.
- Determine unsafe admissions from independent simulation truth, never from the policy's own score.
- Treat negative results and failed recovery attempts as data.
- Record the conditions under which a claim holds; do not claim that simulation establishes hardware security.

The public repository is [mathissdupont/swarm-rejoin](https://github.com/mathissdupont/swarm-rejoin). Use [GitHub issues](https://github.com/mathissdupont/swarm-rejoin/issues) for research tasks and the [backlog index](docs/08-backlog.md) to find each proposed lead. See [CONTRIBUTORS.md](CONTRIBUTORS.md) for team accounts and [CONTRIBUTING.md](CONTRIBUTING.md) for collaboration and licensing. Public visibility does not by itself grant an open-source license; a redistribution license has not been selected.
