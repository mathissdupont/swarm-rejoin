"""Paired simulation checks with actual TUF verification and D01 observations."""

import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

if importlib.util.find_spec("numpy") is None:
    raise unittest.SkipTest("Install the simulation extra to run mission tests")

from experiments.mission import POLICIES, SCENARIOS, run_pair, simulate


def subject_decisions(traces):
    return {r["tick"]: r for r in traces["decisions"] if r["vehicle"] == "U1"}


class MissionTests(unittest.TestCase):
    def mission(self, case, policy=POLICIES[0], demand=6):
        with TemporaryDirectory() as directory:
            return simulate(0, SCENARIOS[case], policy, demand, Path(directory))

    def test_joint_fault_and_defer_share_inputs_but_only_activation_fails(self):
        nominal, a = self.mission("joint")
        conservative, b = self.mission("joint", POLICIES[1])
        self.assertEqual([e["event"] for e in a["events"]], [
            "reconnect", "partial_transfer_rejected", "verified", "decision",
            "activation", "candidate_health", "fallback_health", "launch",
        ])
        self.assertEqual(a["events"][1]["release"], "old")
        self.assertEqual(nominal["recovery"]["restored"], 1)
        self.assertEqual(conservative["action"], "defer")
        self.assertFalse(any(conservative["recovery"].values()))
        self.assertNotIn("activation", [e["event"] for e in b["events"]])
        self.assertEqual([r["report"] for r in a["decisions"]], [r["report"] for r in b["decisions"]])
        self.assertEqual(a["truth"], b["truth"])
        self.assertEqual(nominal["shortfall"], conservative["shortfall"])
        self.assertEqual(nominal["required_ticks"], 6 * 230)
        self.assertEqual(len(a["truth"]), 6 * 240)
        self.assertEqual(len(a["decisions"]), 6 * 24)
        decisions = subject_decisions(a)
        self.assertNotEqual(decisions[10]["session"], a["events"][0]["session"])
        self.assertEqual(decisions[10]["grant"]["application_session"], decisions[10]["session"])
        self.assertTrue(all("eligible" not in r and "error_m" not in r for r in a["decisions"]))
        invalid = sum(bool(r["assignment"]) and not r["eligible"] for r in a["truth"])
        self.assertEqual(nominal["invalid_grant_ticks"], invalid)

    def test_spare_capacity_and_success(self):
        for policy in POLICIES:
            result, traces = self.mission("clean", policy, demand=5)
            self.assertEqual(result["action"], "activate")
            self.assertEqual(result["final_release"], "new")
            self.assertFalse(any(result["recovery"].values()))
            self.assertNotIn("partial_transfer_rejected", [e["event"] for e in traces["events"]])

    def test_no_fallback_never_supplies_service_under_excess_demand(self):
        result, traces = self.mission("prohibited", demand=7)
        self.assertEqual(result["phase"], "FAILED")
        self.assertEqual(result["recovery"]["unavailable"], 1)
        self.assertGreaterEqual(result["unmet_ticks"], 2 * 230)
        self.assertTrue(all(not r["assignment"] and not r["airborne"] and not r["software_ok"]
                            for r in traces["truth"] if r["vehicle"] == "U1"))
        deferred, other = self.mission("prohibited", POLICIES[1])
        self.assertEqual(deferred["action"], "defer")
        self.assertTrue(all(r["grant"] is None for r in subject_decisions(other).values()))

    def test_continuity_reset_staleness_and_outage(self):
        live = subject_decisions(self.mission("fallback")[1])
        reset = subject_decisions(self.mission("reset")[1])
        stale = subject_decisions(self.mission("stale")[1])
        outage = subject_decisions(self.mission("outage")[1])
        self.assertIsNotNone(live[10]["grant"])
        self.assertNotEqual(live[10]["producer"]["boot"], reset[10]["producer"]["boot"])
        self.assertIsNone(reset[10]["grant"])
        self.assertIsNotNone(reset[40]["grant"])
        self.assertEqual(stale[20]["report"], stale[0]["report"])
        self.assertEqual(stale[20]["reason"], "NAVIGATION_STALE")
        self.assertIsNone(stale[20]["grant"])
        self.assertFalse(stale[60]["held"])
        self.assertTrue(all(outage[t]["grant"] is None for t in range(10, 80, 10)))

    def test_no_demand_and_replayable_output(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "first"
            summaries = run_pair(path, "fallback", 3, 0)
            manifest = json.loads((path / "manifest.json").read_text(encoding="utf8"))
            self.assertEqual(manifest["status"], "completed")
            self.assertEqual(manifest["configuration"]["seed"], 3)
            self.assertEqual(len(manifest["files"]), 7)
            self.assertTrue(ElementTree.parse(path / "timeline.svg").getroot().tag.endswith("svg"))
            for result in summaries:
                self.assertIsNone(result["shortfall"])
                self.assertIsNone(result["unsafe_rate"])
            with self.assertRaises(FileExistsError):
                run_pair(path, "fallback", 3, 0)
            replay = Path(directory) / "second"
            self.assertEqual(run_pair(replay, "fallback", 3, 0), summaries)
            for name, expected in manifest["files"].items():
                for root in (path, replay):
                    self.assertEqual(hashlib.sha256((root / name).read_bytes()).hexdigest(), expected)
