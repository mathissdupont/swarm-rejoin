# ADR 0005: One research question and a bounded comparative study

- Date: **2026-12-02**.
- Status: **Proposed decision; research comparison delivered.** This is not a recorded team or advisor approval.
- Preparation: Codex, under Samet Ünsal's instruction to complete and close deliverable research tasks. No acceptance is attributed to Ceren Tolunay or Halil Abacı.
- Evidence: [updated T1-T6 comparison](../../research/reports/R05_Topic_Comparison.md), [originality assessment](../../research/reports/Originality_Assessment_2026-11-27.md), [integration review](../../research/reviews/2026-12-02-integration-review.md), [source/closeout review](../../research/reviews/2026-12-02-research-closeout-review.md).

## Decision proposed for the remaining acceptance gate

Working title: **Navigation-Qualified Recovery for Secure Updates in UAV Swarms**.

> Under identical release authorization, ground-only activation, navigation evidence and role constraints, how does accounting for post-recovery navigation readiness affect mission-capability shortfalls compared with nominal and generic contingency-aware update planning?

Retain T1 with T5's application-recovery boundary and use T6's joint-fault characterization as the evaluation method. T2 is a supporting time-security assumption/alternative, not a second compulsory thesis. Park T3 and T4 unless the selected model or contribution is rejected. T4 now has a specified candidate estimator; it is not rejected because the earlier comparison lacked one.

Investigate **C1, a joint state/evidence model**, and **C3, a reproducible comparative characterization**. Treat C2, a distinct improved policy, as conditional. Do not promise a new algorithm or first-work claim. A generic contingency-aware planner may already make the candidate's decisions.

## Minimum study

- Six modeled vehicles and one coordinator; one 2D search mission with explicit demand windows and launch/landing costs.
- Update only the Linux companion mission application. Keep the flight controller and navigation producer separate where the architecture permits.
- Real artifact/metadata verification; synthetic sensor/motion/link conditions and modeled activation/recovery until separately validated.
- Stage, ground-activate, check health, use a currently authorized compatible fallback or isolate. Reappraise present navigation evidence before role grants.
- Static-order context, nominal planning and generic contingency-aware planning receive the same observations, actions, branches, resource budgets and mandatory gates. Add P only if it is specified differently.
- Use the [research protocol and hand cases](../../research/reports/Research_Protocol_2026-12-02.md). It supplies proposed definitions; the outstanding team review is visible.

## Contribution and refutation

Test which joint-fault conditions produce capability loss, unsafe grants, prolonged exclusion or equality between competent methods. Separate current evidence from physical truth. Never obtain service improvements by weakening security gates, arbitrarily resetting an uninterrupted filter or giving a policy knowledge of future faults.

If generic contingency-aware planning equals P, report equality and withdraw C2. If application restart leaves the producer and useful history intact, preserve that continuity equally for all policies. If no justified recovery/navigation interaction remains, narrow to the joint-fault characterization only if the advisor accepts it; otherwise revisit the already studied alternatives.

## Remaining actual decisions

The proposal completes the authored recommendation required by #10; final topic/advisor acceptance remains in #11. Ceren must review the navigation model/readiness assumptions, Samet the software recovery semantics, and Halil the mission/comparator/metric definitions in #12/#13. These reviews have not happened merely because this record exists.

The advisor question is: **Is a bounded joint model and reproducible comparative evaluation an acceptable undergraduate thesis contribution if the proposed policy has no advantage over a competent generic planner?** Record the real answer; also confirm the official deadline, first-semester output and hardware requirement. No message has been sent by this record.
