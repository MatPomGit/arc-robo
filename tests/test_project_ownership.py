"""Validate one canonical owner, pinned sources and verified transfer receipts."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def plan_path(ident):
    owner = next(p for p in read("config/manuscript-owners.json")["papers"] if p["id"] == ident)
    if owner["local_plan_path"]:
        return ROOT / owner["local_plan_path"]
    checkout = ROOT / owner["submodule_path"]
    return checkout / owner["study_plan_path"] if (checkout / ".git").exists() else None

class ProjectOwnershipTests(unittest.TestCase):
    def test_inventory_and_pins(self):
        projects = read("config/public-projects.json")["projects"]
        owners = read("config/manuscript-owners.json")["papers"]
        manifest = read("manuscripts/source_manifest.json")
        by_repo = {p["repository"]: p for p in projects}
        self.assertEqual(set(by_repo), {"MatPomGit/" + name for name in ("msc-hri-safety", "msc-rgbt", "msc-rvi", "msc-s4d-tam")})
        self.assertEqual(len(owners), 32)
        self.assertEqual({p["id"] for p in owners}, {p["id"] for p in manifest["papers"] + manifest["local_only_plans"]})
        local = [p for p in owners if p["local_plan_path"]]
        self.assertEqual({p["id"] for p in local}, {"MSC-AFFECT-P07", "MSC-RVI-P09", "MSC-ZAH-P05"})
        self.assertEqual({p["local_plan_path"] for p in local}, {p.relative_to(ROOT).as_posix() for p in (ROOT / "manuscripts").glob("MSC-*/main.tex")})
        receipts = 0
        for p in owners:
            self.assertEqual(p["source_path"], "manuscripts/" + p["id"] + "/main.tex")
            if p["owner_repository"] == "MatPomGit/arc-robo":
                self.assertIsNone(p["submodule_path"])
                self.assertEqual(p["source_path"], p["local_plan_path"])
                continue
            project = by_repo[p["owner_repository"]]
            self.assertIsNone(p["local_plan_path"])
            self.assertEqual(p["submodule_path"], project["submodule_path"])
            self.assertEqual(p["source_snapshot_sha"], project["snapshot_sha"])
            self.assertFalse((ROOT / p["source_path"]).exists())
            transfer = p["transfer"]
            self.assertEqual(transfer["origin_repository"], "MatPomGit/arc-robo")
            self.assertRegex(transfer["origin_commit_sha"], r"^[0-9a-f]{40}$")
            files = transfer["files"]
            self.assertEqual(len(files), 8)
            self.assertEqual(len({f["path"] for f in files}), 8)
            self.assertIn(p["study_plan_path"], {f["path"] for f in files})
            receipts += len(files)
            checkout = ROOT / p["submodule_path"]
            for f in files:
                self.assertRegex(f["blob_sha"], r"^[0-9a-f]{40}$")
                self.assertTrue(f["path"].startswith("manuscripts/" + p["id"] + "/"))
                if (checkout / ".git").exists():
                    data = (checkout / f["path"]).read_bytes()
                    digest = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                    self.assertEqual(digest, f["blob_sha"], f["path"])
            if (checkout / ".git").exists():
                self.assertTrue((checkout / p["source_path"]).is_file(), p["id"])
        self.assertEqual(receipts, 232)
