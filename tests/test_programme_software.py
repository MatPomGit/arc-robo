"""Offline integrity checks for optional public programme software references."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ProgrammeSoftwareTests(unittest.TestCase):
    def test_registered_tools_are_linked_in_software_index(self):
        manifest = json.loads((ROOT / "config/legacy-dependencies.json").read_text())
        records = manifest["program_tools"]
        ids = {x["id"] for x in records}
        self.assertTrue({"lib-ros", "app-ros-sim", "app-ros-monitor", "lib-prct", "app-robo-perception"}.issubset(ids))
        self.assertEqual(len(ids), len(records))
        excluded = {"robo-vision", "alf-vis"}
        self.assertFalse(ids & excluded)
        for record in records:
            self.assertFalse(set(record["declared_consumers"]) & excluded)
        planned = manifest["planned_components"]
        self.assertFalse(planned)
        self.assertFalse(ids & {x["id"] for x in planned})
        for item in planned:
            self.assertEqual(item["state"], "repository_pending")
            self.assertIsNone(item["snapshot_sha"])
            self.assertFalse(set(item["dependencies"]) & excluded)

        docs = (ROOT / "software/README.md").read_text()
        for record in records:
            self.assertEqual("public", record["visibility"])
            self.assertEqual("Apache-2.0", record["license_spdx"])
            self.assertEqual("candidate", record["relation"])
            self.assertEqual(record["submodule_path"], "software/" + record["id"])
            self.assertEqual(record["source_state"]["commit"], record["snapshot_sha"])
            self.assertIn(record["url"], docs)
            self.assertIn(record["snapshot_sha"], docs)
            self.assertRegex(record["snapshot_sha"], r"^[0-9a-f]{40}$")
        for record in records:
            self.assertNotIn("project_id", record, "Programme candidates are separate from project-level runtime dependencies")

if __name__ == "__main__":
    unittest.main()
