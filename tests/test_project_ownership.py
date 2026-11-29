"""Ensure every local plan has exactly one registered source owner."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ProjectOwnershipTests(unittest.TestCase):
    def test_inventory_and_pins(self):
        projects = json.loads((ROOT / "config/public-projects.json").read_text())["projects"]
        owners = json.loads((ROOT / "config/manuscript-owners.json").read_text())["papers"]
        by_repo = {p["repository"]: p for p in projects}
        self.assertEqual(set(by_repo), {"MatPomGit/" + name for name in ("msc-hri-safety", "msc-rgbt", "msc-rvi", "msc-s4d-tam")})
        self.assertEqual(len(owners), len({p["id"] for p in owners}))
        self.assertEqual({p["local_plan_path"] for p in owners}, {p.relative_to(ROOT).as_posix() for p in (ROOT / "manuscripts").glob("MSC-*/main.tex")})
        for p in owners:
            if p["owner_repository"] == "MatPomGit/arc-robo":
                self.assertIsNone(p["submodule_path"])
                self.assertEqual(p["source_path"], p["local_plan_path"])
            else:
                project = by_repo[p["owner_repository"]]
                self.assertEqual(p["submodule_path"], project["submodule_path"])
                self.assertEqual(p["source_snapshot_sha"], project["snapshot_sha"])
                checkout = ROOT / p["submodule_path"]
                if (checkout / ".git").exists():
                    self.assertTrue((checkout / p["source_path"]).is_file(), p["id"])
