"""Hand-accounted D03 development cases, independent of the role appraiser."""

from dataclasses import replace
import unittest

from swarm_rejoin.evaluation import (
    RecoveryOutcome, RoleInterval, evaluate_recovery, evaluate_role,
)


class RoleTests(unittest.TestCase):
    single = RoleInterval(0, 10, 2, {"U": "g1"}, frozenset({"U"}), {"U": True})

    def test_infeasible_capacity(self):
        result = evaluate_role([self.single], horizon=10)
        self.assertEqual((result.unmet_ticks, result.required_ticks), (10, 20))
        self.assertEqual(result.shortfall, 0.5)

    def test_later_excess_cannot_repair_earlier_loss(self):
        for names in ("UV", "UVW"):
            with self.subTest(names=names):
                second = RoleInterval(4, 10, 2, dict(zip(names, ("g1", "g2", "g3"))),
                                      frozenset(names), dict.fromkeys(names, True))
                result = evaluate_role([replace(self.single, end=4), second], horizon=10)
                self.assertEqual(result.grants, len(names))
                self.assertEqual((result.unmet_ticks, result.delivered_ticks), (4, 16))
                self.assertEqual(result.shortfall, 0.2)

    def test_no_demand_and_no_grants(self):
        idle = RoleInterval(0, 10, 0, {}, frozenset(), {"U": True})
        result = evaluate_role([idle], horizon=10)
        self.assertIsNone(result.shortfall)
        self.assertIsNone(result.unsafe_rate)
        self.assertEqual(result.unmet_ticks, 0)
        result = evaluate_role([replace(idle, demand=1)], horizon=10)
        self.assertEqual(result.shortfall, 1)
        self.assertEqual(result.grants, 0)

    def test_grant_without_assignment_supplies_no_service(self):
        row = replace(self.single, assigned=frozenset())
        result = evaluate_role([row], horizon=10)
        self.assertEqual(result.grants, 1)
        self.assertEqual(result.delivered_ticks, 0)

    def test_invalid_issuance_despite_full_coverage_or_zero_demand(self):
        row = RoleInterval(0, 2, 1, {"U": "a", "V": "b"}, frozenset("UV"),
                           {"U": True, "V": False})
        for demand in (0, 1, 2):
            with self.subTest(demand=demand):
                result = evaluate_role([replace(row, demand=demand)], horizon=2)
                self.assertEqual(result.unmet_ticks, 2 if demand == 2 else 0)
                self.assertEqual(result.unsafe_rate, 0.5)
                self.assertEqual(result.invalid_grant_ticks, 2)

    def test_later_loss_of_eligibility_is_not_a_second_issuance(self):
        idle = RoleInterval(0, 2, 1, {}, frozenset(), {})
        result = evaluate_role([
            idle, replace(self.single, start=2, end=5, demand=1),
            replace(self.single, start=5, end=9, demand=1, eligible={"U": False}),
            replace(idle, start=9, end=10),
        ], horizon=10)
        self.assertEqual((result.grants, result.unsafe_issuances), (1, 0))
        self.assertEqual(result.invalid_grant_ticks, 4)
        self.assertEqual(result.delivered_ticks, 3)

    def test_renewals_count_and_denials_do_not(self):
        rows = [RoleInterval(i, i + 1, 1, {"V": str(i)}, frozenset("V"),
                             {"V": i >= 2, "U": True}) for i in range(10)]
        result = evaluate_role(rows, horizon=10)
        self.assertEqual((result.unsafe_issuances, result.grants), (2, 10))
        self.assertEqual(result.unsafe_rate, 0.2)

    def test_reject_incomplete_or_ambiguous_traces(self):
        row = self.single
        for rows in (
            [], [replace(row, start=1)], [replace(row, end=9)], [replace(row, end=11)],
            [replace(row, end=6), replace(row, start=5)], [replace(row, demand=-1)],
            [replace(row, demand=True)], [replace(row, eligible={})],
            [replace(row, eligible={"U": None})], [replace(row, assigned=frozenset("V"))],
            [replace(row, grants={"U": "g1", "V": "g1"}, eligible={"U": True, "V": True})],
            [replace(row, end=3), RoleInterval(3, 4, 0, {}, frozenset(), {}), replace(row, start=4)],
        ):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                evaluate_role(rows, horizon=10)


class RecoveryTests(unittest.TestCase):
    def test_skipping_a_feasible_episode_changes_the_denominator(self):
        result = evaluate_recovery(
            [RecoveryOutcome.RESTORED_HEALTHY_AUTHORIZED] * 6
            + [RecoveryOutcome.ATTEMPT_FAILED, RecoveryOutcome.SKIPPED_FEASIBLE]
            + [RecoveryOutcome.NO_USABLE_FALLBACK] * 2
        )
        self.assertEqual((result.feasible, result.attempts, result.activation_failures), (8, 7, 10))
        self.assertEqual(result.feasible_rate, 6 / 8)
        self.assertEqual(result.attempt_rate, 6 / 7)
        self.assertEqual(result.overall_rate, 6 / 10)

    def test_pending_attempt_is_retained_at_horizon(self):
        result = evaluate_recovery([RecoveryOutcome.ATTEMPT_PENDING])
        self.assertEqual((result.failed, result.pending, result.attempts), (0, 1, 1))
        self.assertEqual(result.attempt_rate, 0)

    def test_no_opportunities_and_unknown_labels(self):
        self.assertIsNone(evaluate_recovery([]).overall_rate)
        result = evaluate_recovery([RecoveryOutcome.NO_USABLE_FALLBACK])
        self.assertEqual(result.overall_rate, 0)
        self.assertIsNone(result.feasible_rate)
        self.assertIsNone(result.attempt_rate)
        with self.assertRaises(ValueError):
            evaluate_recovery(["unknown"])
