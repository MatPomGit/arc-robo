"""Offline tests for ARC template structure, privacy and data ownership."""
from __future__ import annotations
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from bootstrap import main as bootstrap_main
from validate_repository import validate, github_repo_url, safe_public_page_url
from build_public_catalog import render
from check_freshness import inspect_project


def candidate():
    return {
        "id":"msc-example", "title":"Private project", "repository":"MatPomGit/msc-example",
        "url":"https://github.com/MatPomGit/msc-example", "role":"primary",
        "primary_program":"arc-neuro", "line":"ndd", "status":"active",
        "visibility":"private", "public_listing":False, "default_branch":"main",
        "snapshot_sha":"a"*40, "pages_url":None, "submodule_path":None
    }

class ARCContractTests(unittest.TestCase):
    def test_scaffold_passes(self):
        self.assertEqual(validate(ROOT,"scaffold"),[])

    def test_unconfigured_publish_is_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            import shutil
            dst = Path(d)
            shutil.copytree(ROOT, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", ".venv", "build", "__pycache__", "software", "manuscripts"))
            meta = json.loads((dst / "program.json").read_text())
            meta["pages_status"] = "unconfigured"
            meta["pages_url"] = None
            (dst / "program.json").write_text(json.dumps(meta))
            self.assertIn("No reviewed public Pages configuration", validate(dst, "publish"))

    def test_private_submodule_is_not_public_or_fetched_by_default(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "config").mkdir()
            (root / ".git").mkdir()
            (root / ".gitmodules").touch()
            private = {**candidate(), "submodule_path": "manuscripts/msc-example"}
            public = {**candidate(), "id": "msc-public", "visibility": "public",
                      "repository": "MatPomGit/msc-public", "submodule_path": "manuscripts/msc-public"}
            projects = [private, public]
            (root / "config/public-projects.json").write_text(json.dumps({"projects": projects}))
            (root / "config/legacy-dependencies.json").write_text(json.dumps({"program_tools": []}))
            with patch("bootstrap.subprocess.run") as run, patch("validate_repository.validate", return_value=[]):
                run.return_value.returncode = 0
                self.assertEqual(bootstrap_main(["--root", str(root), "--mode", "reproduce"]), 0)
                self.assertEqual(run.call_args.args[0][-1], public["submodule_path"])
                self.assertNotIn(private["submodule_path"], run.call_args.args[0])
                self.assertEqual(bootstrap_main(["--root", str(root), "--mode", "reproduce", "--include-private"]), 0)
                args = run.call_args.args[0]
                self.assertEqual(args[-2:], [p["submodule_path"] for p in projects])
                self.assertNotIn("--recursive", args)

    def test_template_version_accepts_future_release(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "program.json").write_text(json.dumps({"template_version": "2.3.4"}))
            self.assertNotIn("Invalid program template version format", validate(root))
            (root / "program.json").write_text(json.dumps({"template_version": "invalid"}))
            self.assertIn("Invalid program template version format", validate(root))

    def test_github_url_forbids_token_and_untrusted_host(self):
        self.assertTrue(github_repo_url("MatPomGit/example","https://github.com/MatPomGit/example"))
        self.assertFalse(github_repo_url("MatPomGit/example","https://token@github.com/MatPomGit/example"))
        self.assertFalse(github_repo_url("MatPomGit/example","https://example.org/MatPomGit/example"))

    def test_private_project_never_in_public_pages(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"config").mkdir(exist_ok=True)
            (root/"config/public-projects.json").write_text(json.dumps({"projects":[{
                **candidate(),"public_listing":True,"pages_url":"https://internal.example/private"
            }]}),encoding="utf-8")
            result=render(root)
            self.assertNotIn("Private project",result)
            self.assertNotIn("internal.example",result)

    def test_duplicate_project_ids_blocked(self):
        with tempfile.TemporaryDirectory() as d:
            # Clone only required lightweight fixture files to the temporary root.
            import shutil
            dst=Path(d)
            for f in ROOT.rglob("*"):
                if f.is_file() and "__pycache__" not in f.parts:
                    dest=dst/f.relative_to(ROOT)
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(f,dest)
            meta=json.loads((dst/"program.json").read_text(encoding="utf-8"))
            meta["programme"]="arc-neuro"
            (dst/"program.json").write_text(json.dumps(meta),encoding="utf-8")
            (dst/"config/research-lines.json").write_text(json.dumps({"lines":[{"id":"ndd","title":"NDD"}]}),encoding="utf-8")
            (dst/"config/public-projects.json").write_text(json.dumps({"projects":[candidate(),candidate()]}),encoding="utf-8")
            self.assertTrue(any("duplicate project" in x.lower() for x in validate(dst,"scaffold")))

    def test_public_pages_urls_reject_markup_injection(self):
        self.assertTrue(safe_public_page_url("https://matpomgit.github.io/msc-example/"))
        self.assertFalse(safe_public_page_url("https://host.example/)[malicious](x"))
        self.assertFalse(safe_public_page_url("https://user:pw@host.example/path"))

    def test_freshness_produces_stale_without_modification(self):
        fake=type("Result", (),{"returncode":0,"stdout": "b"*40+"\trefs/heads/main\n"})
        with patch("check_freshness.subprocess.run",return_value=fake):
            r=inspect_project(candidate())
        self.assertEqual(r["status"],"STALE")
        self.assertEqual(r["snapshot_sha"],"a"*40)

    def test_remote_unavailable_not_success(self):
        fake=type("Result", (),{"returncode":128,"stdout":"","stderr":"TOKEN MUST NOT BE LOGGED"})
        with patch("check_freshness.subprocess.run",return_value=fake):
            r=inspect_project(candidate())
        self.assertEqual(r["status"],"UNAVAILABLE")
        self.assertNotIn("TOKEN",json.dumps(r))

if __name__=="__main__": unittest.main()
