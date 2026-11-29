"""Check the generated programme state and its privacy and pinning boundaries."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from update_programme_state import render

class ProgrammeStateTests(unittest.TestCase):
    def test_exact_generated_state(self):
        actual = (ROOT / "PROJECT_STATE.yaml").read_text(encoding="utf-8")
        self.assertEqual(actual, render(ROOT))
        data = json.loads(actual)
        self.assertEqual(len(data["papers"]), data["local_papers"] + data["external_papers"])
        self.assertEqual(len(data["software"]), data["applications"] + data["libraries"])
        self.assertEqual(len({p["id"] for p in data["papers"]}), len(data["papers"]))
        self.assertEqual(len({p["id"] for p in data["software"]}), len(data["software"]))
        private = {p["repository"] for p in data["projects"] if p["visibility"] == "private"}
        for p in data["projects"]:
            if p["repository"] in private:
                self.assertIsNone(p["source_state"])
        for p in data["papers"]:
            if p["owner_repository"] in private:
                self.assertIsNone(p["source_state"])
        for p in data["software"]:
            self.assertEqual(p["source_state"]["commit"], p["snapshot_sha"])
            self.assertEqual(p["source_state"]["source_version"], p["declared_version"])
