"""Hand checks for scheduling, shared inputs, recovery costs and pilot reporting."""

import csv
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

if importlib.util.find_spec("numpy") is None:
    raise unittest.SkipTest("Install the simulation extra for fleet tests")

import numpy as np

from experiments.dashboard import run_request
from experiments.fleet import FleetConfig, POLICIES, plan
from experiments.mission import SCENARIOS, simulate
from experiments.pilot import paired_mean, pilot


class FleetTests(unittest.TestCase):
    def mission(self, case, policy="B3-nominal", demand=6, **settings):
        with TemporaryDirectory() as folder:
            return simulate(0, SCENARIOS[case], policy, demand, Path(folder),
                            fleet_config=FleetConfig(**settings))

    def test_projection_uses_ready_evidence_and_stable_tie_break(self):
        schedule = {"U1": 4, "U2": 6, "U3": 8, "U4": 0, "U5": 0, "U6": 0}
        def choose(policy, demand):
            return plan(policy, 0, 24, demand, schedule, ["U3", "U2", "U1"], FleetConfig())
        choice, scores = choose("B3-nominal", 6)
        self.assertEqual(choice, "U1")
        # Baseline losses: 3 units for 3 s, 2 for 2 s, 1 for 2 s.
        self.assertEqual(scores["U1"], {"success": 15, "fallback": 18, "isolation": 35})
        self.assertEqual(choose("B3-contingency", 6)[0], "defer")
        self.assertEqual(choose("B3-contingency", 5)[0], "U3")
        self.assertEqual(choose("B3-fixed", 5)[0], "U1")
        schedule["U2"] = None
        self.assertEqual(choose("B3-contingency", 6)[0], "U2")

    def test_clean_serial_slots_and_no_ground_service(self):
        summary, traces = self.mission("clean")
        self.assertEqual(summary["updated"], ["U1", "U2", "U3"])
        activates = [e for e in traces["events"] if e["event"] == "activation"]
        self.assertEqual([e["second"] for e in activates], [0, 2, 4])
        self.assertTrue(all(not r["assignment"] for r in traces["truth"] if not r["airborne"]))
        for e in activates:
            row = next(r for r in traces["truth"]
                       if r["tick"] == e["second"] * 10 and r["vehicle"] == e["vehicle"])
            self.assertFalse(row["airborne"])
            self.assertFalse(row["software_ok"])

    def test_no_lookahead_and_recovery_consumes_the_slot(self):
        _, clean = self.mission("navigation")
        recovered, joint = self.mission("joint")
        first = lambda traces: next(e for e in traces["events"] if e["event"] == "decision")
        self.assertEqual(first(clean), first(joint))
        self.assertEqual(recovered["recovery"]["restored"], 1)
        self.assertEqual(recovered["completions"], 0)
        def departure(traces):
            return next(e["airborne_at"] for e in traces["events"]
                        if e["event"] == "launch" and e["vehicle"] == "U1")
        self.assertEqual((departure(clean), departure(joint)), (4, 7))
        self.assertFalse(any(e["event"] == "activation" and 0 < e["second"] < 6
                             for e in joint["events"]))

    def test_revoked_fallback_and_pending_recovery(self):
        blocked, traces = self.mission("prohibited", policy="B3-fixed")
        self.assertEqual(blocked["recovery"]["unavailable"], 1)
        self.assertTrue(all(not row["assignment"] for row in traces["truth"] if row["vehicle"] == "U1"))
        self.assertEqual(blocked["updated"], ["U2", "U3"])
        pending, traces = self.mission("fallback", recovery_s=30)
        self.assertEqual(pending["recovery"]["pending"], 1)
        self.assertEqual(pending["unfinished"], "U1")
        self.assertEqual(pending["attempts"], 1)

    def test_dashboard_fleet_replays_all_policies(self):
        with TemporaryDirectory() as path:
            replay = run_request(dict(case="joint", mode="fleet", demand=6, seed=0,
                                      fault=None, fault_second=0), Path(path))
            summaries = [p["summary"] for p in replay["policies"]]
            self.assertEqual([s["policy"] for s in summaries], list(POLICIES))
            self.assertEqual(summaries[1]["attempts"], 0)
            self.assertEqual(summaries[1]["completions"], 0)
            self.assertEqual(summaries[2]["activation_order"], ["U1", "U3"])


class PilotTests(unittest.TestCase):
    def test_paired_resampling_and_undefined_rates(self):
        draws = np.array([[0, 0], [1, 1], [0, 1]])
        self.assertEqual(paired_mean([2, 103], [1, 102], draws), (52.5, 1.0, 1.0, 1.0))
        self.assertEqual(paired_mean([None], [None], draws), (None,) * 4)
        self.assertEqual(paired_mean([1], [2], draws), (1.0, -1.0, None, None))

    def test_duplicate_seeds_cannot_inflate_mission_count(self):
        with TemporaryDirectory() as folder, self.assertRaises(ValueError):
            pilot(Path(folder) / "pilot", [1, 1], [6], [1])

    def test_failed_cell_excluded_from_aggregates_but_kept_on_disk(self):
        # Exercise the real simulator for successful rows. Interrupt one run before provisioning.
        from experiments.mission import run_pair
        def interrupt(output, case, seed, demand, **kwargs):
            if case == "joint":
                raise RuntimeError("Interrupted test run")
            return run_pair(output, case, seed, demand, **kwargs)
        with TemporaryDirectory() as folder, patch("experiments.pilot.run_pair", interrupt):
            root = Path(folder) / "pilot"
            result = pilot(root, [0], [5], [1.0], resamples=50)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(result["policy_runs"], 9)
            self.assertIn("Interrupted test run", (root / "failures.csv").read_text())
            with (root / "summary.csv").open(newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 9)
            self.assertFalse(any(r["case"] == "joint" for r in rows))
            self.assertTrue(all(r["shortfall_lo"] == "" for r in rows))
            with self.assertRaises(FileExistsError):
                pilot(root, [0], [5], [1.0])
