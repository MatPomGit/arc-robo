"""Offline panel report mapping; Tk is not required in CI."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from integration_panel import metrics, run_offline


class PanelTests(unittest.TestCase):
    def test_metrics(self):
        report = {"perception": {"frames": [
            {"sensor_id": "depth", "modality": "depth", "quality": {"valid_fraction": 0.5}}],
            "pairing": {"matched": 1}}}
        self.assertEqual(metrics(report), ([("depth (depth)", 50.0)], 1))

    @patch("integration_panel.subprocess.run")
    def test_launcher_failure(self, run):
        run.return_value = subprocess.CompletedProcess([], 1, "", "missing checkout")
        with self.assertRaisesRegex(RuntimeError, "missing checkout"):
            run_offline()
        self.assertIn("offline", run.call_args.args[0])
        self.assertEqual(run.call_args.kwargs["timeout"], 60)
