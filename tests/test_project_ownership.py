"""Check active canonical ownership and historical transfer receipt metadata."""
import json
from pathlib import Path, PurePosixPath
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class ProjectOwnershipTests(unittest.TestCase):
    def test_inventory_and_pins(self):
        projects = read("config/public-projects.json")["projects"]
        owners = read("config/manuscript-owners.json")["papers"]
        by_repo = {p["repository"]: p for p in projects}
        self.assertEqual(len(by_repo), len(projects))
        self.assertEqual(len({p["id"] for p in owners}), len(owners))
        local_repo = read("program.json")["repository_full_name"]
        for p in owners:
            with self.subTest(id=p["id"]):
                self.assertEqual(p["source_path"], "manuscripts/" + p["id"] + "/main.tex")
                if p["owner_repository"] == local_repo:
                    self.assertIsNone(p["submodule_path"])
                    self.assertEqual(p["source_path"], p["local_plan_path"])
                    self.assertTrue((ROOT / p["source_path"]).is_file())
                else:
                    project = by_repo[p["owner_repository"]]
                    self.assertIsNone(p["local_plan_path"])
                    self.assertEqual(p["submodule_path"], project["submodule_path"])
                    self.assertEqual(p["source_snapshot_sha"], project["snapshot_sha"])
                    self.assertFalse((ROOT / p["source_path"]).exists())
                    checkout = ROOT / p["submodule_path"]
                    if (checkout / ".git").exists():
                        self.assertTrue((checkout / p["source_path"]).is_file())

    def test_transfer_receipts_describe_historical_blobs(self):
        # A receipt is evidence of a past transfer, not a checksum of active files.
        for p in read("config/manuscript-owners.json")["papers"]:
            transfer = p.get("transfer")
            study_plan = p.get("study_plan_path")
            if study_plan is not None:
                self.assertIsNotNone(transfer, p["id"])
            if transfer is None:
                continue
            with self.subTest(id=p["id"]):
                self.assertRegex(transfer["origin_repository"], r"^MatPomGit/[A-Za-z0-9_.-]+$")
                self.assertRegex(transfer["origin_commit_sha"], r"^[0-9a-f]{40}$")
                files = transfer["files"]
                self.assertTrue(files)
                paths = {f["path"] for f in files}
                self.assertEqual(len(paths), len(files))
                if study_plan is not None:
                    self.assertIn(study_plan, paths)
                for f in files:
                    self.assertRegex(f["blob_sha"], r"^[0-9a-f]{40}$")
                    self.assertTrue(f["path"].startswith("manuscripts/" + p["id"] + "/"))
                    self.assertNotIn("..", PurePosixPath(f["path"]).parts)
                    self.assertEqual(f["path"], PurePosixPath(f["path"]).as_posix())
                    self.assertNotIn("\\", f["path"])
                    self.assertNotIn("\x00", f["path"])
