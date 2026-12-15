"""Dashboard requests exercise the same simulation and on-disk replay as the CLI."""

import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

if importlib.util.find_spec("numpy") is None:
    raise unittest.SkipTest("Install the simulation extra to run dashboard tests")

from experiments import d01_traces as d01
from experiments.dashboard import run_request


class DashboardTests(unittest.TestCase):
    request = dict(case="clean", seed=0, demand=6, fault="outage", fault_second=6)

    def test_injection_preserves_prior_trajectory_and_other_vehicles(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            clean = run_request(dict(self.request, fault=None, fault_second=0), root)
            replay = run_request(self.request, root)
            self.assertNotEqual(replay["run"], clean["run"])
            self.assertEqual(replay["config"]["scenario"]["injection"], ["outage", 60])
            self.assertEqual(len(replay["policies"]), 2)
            for baseline, affected in zip(clean["policies"], replay["policies"], strict=True):
                self.assertEqual(baseline["events"], affected["events"])
                for before, after in zip(baseline["decisions"], affected["decisions"], strict=True):
                    if after["vehicle"] != "U1" or after["tick"] < 60:
                        self.assertEqual(before, after)
                    elif after["tick"] < 140:
                        self.assertEqual(after["report"]["verdict"], "UNKNOWN")
                        self.assertIsNone(after["grant"])
                name = affected["summary"]["policy"]
                file = root / replay["run"] / f"{name}-truth.jsonl"
                self.assertEqual(affected["truth"], [json.loads(row) for row in file.read_text().splitlines()])

    def test_fault_timing_override_and_end(self):
        data = list(d01.generate(0))
        normal = list(d01.observations(data, "clean", 20))
        for fault, delta in (("step", 8), ("ramp", 1)):
            with self.subTest(fault=fault):
                affected = list(d01.observations(data, "outage", 20, injection=(fault, 20)))
                # The generator begins 60 ticks before mission time zero.
                self.assertIsNone(affected[60][1])
                self.assertAlmostEqual(affected[100][1][0] - normal[100][1][0], delta)
                self.assertEqual(affected[160][1].tolist(), normal[160][1].tolist())

    def test_reject_invalid_parameters_before_creating_runs(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for changes in ({"fault_second": 3}, {"fault_second": 24}, {"case": "unknown"},
                            {"demand": -1}, {"seed": True}, {"fault": "unknown"},
                            {"fault": None}, {"output": "user-path"}):
                with self.subTest(changes=changes), self.assertRaises(ValueError):
                    run_request(dict(self.request, **changes), root)
            self.assertEqual(list(root.iterdir()), [])
