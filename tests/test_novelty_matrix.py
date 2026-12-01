"""Validate historical literature matrix references without prescribing manuscript prose."""
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class NoveltyCoverageTests(unittest.TestCase):
    def test_matrix_has_unique_known_historical_references(self):
        source = (ROOT / "manuscripts/literature/novelty_matrix.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| \[(MSC-[A-Z0-9]+-P\d{2})\]", source, flags=re.MULTILINE)
        manifest = json.loads((ROOT / "manuscripts/source_manifest.json").read_text())
        known = {p["id"] for p in manifest["papers"] + manifest["local_only_plans"]}
        known.update(p["id"] for p in json.loads((ROOT / "config/manuscript-owners.json").read_text())["papers"])
        self.assertTrue(rows)
        self.assertEqual(len(rows), len(set(rows)))
        self.assertFalse(set(rows) - known)
