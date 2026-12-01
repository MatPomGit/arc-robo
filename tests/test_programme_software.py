"""Validate optional software registry integrity, not a fixed inventory."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProgrammeSoftwareTests(unittest.TestCase):
    def test_planned_tools_are_distinct_from_registered_tools(self):
        manifest = json.loads((ROOT / "config/legacy-dependencies.json").read_text())
        records = manifest["program_tools"]
        ids = {x["id"] for x in records}
        planned = manifest["planned_components"]
        self.assertEqual(len({x["id"] for x in planned}), len(planned))
        self.assertFalse(ids & {x["id"] for x in planned})
        for item in planned:
            self.assertEqual(item["state"], "repository_pending")
            self.assertIsNone(item["snapshot_sha"])
        for record in records:
            self.assertNotIn("project_id", record, "Programme candidates are separate from project-level runtime dependencies")
