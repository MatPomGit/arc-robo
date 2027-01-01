"""Offline regression for the HRI/RVI metadata refresh using disposable Git repos."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class SyncManuscriptsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in ("scripts", "config", "manuscripts"):
            (self.root / directory).mkdir()
        for name in ("sync_submodules.py", "update_programme_state.py",
                     "build_manuscripts_index.py"):
            shutil.copyfile(SCRIPTS / name, self.root / "scripts" / name)
        self.git(self.root, "init", "-q")
        self.gitmodules = []
        self.projects, self.papers = [], []
        self.old = {}
        for name, private in (("msc-rvi", False), ("msc-hri-safety", True)):
            path = f"manuscripts/{name}"
            sub = self.root / path
            sub.mkdir()
            self.git(sub, "init", "-q")
            (sub / "PROJECT_STATE.yaml").write_text("unchanged", encoding="utf-8")
            (sub / "article.yaml").write_text("first", encoding="utf-8")
            self.git(sub, "add", ".")
            self.commit(sub, "old")
            sha = self.git(sub, "rev-parse", "HEAD")
            self.old[name] = sha
            self.pin(path, sha)
            repo = f"MatPomGit/{name}"
            self.gitmodules.append(f'[submodule "{path}"]\n\tpath = {path}\n\turl = https://github.com/{repo}.git\n')
            project = dict(id=name, repository=repo, snapshot_sha=sha,
                           submodule_path=path, visibility="private" if private else "public",
                           status="active")
            paper = dict(id="MSC-RVI-P01" if not private else "MSC-HRI-P01",
                         owner_repository=repo, submodule_path=path,
                         source_snapshot_sha=sha, source_path="main.tex", status="planned")
            if not private:
                project["source_state"] = dict(commit=sha, source_path="PROJECT_STATE.yaml")
                paper["source_state"] = dict(commit=sha, path="article.yaml", stage="planned")
            self.projects.append(project)
            self.papers.append(paper)
        (self.root / ".gitmodules").write_text("".join(self.gitmodules), encoding="utf-8")
        self.write("config/public-projects.json", {"projects": self.projects})
        self.write("config/manuscript-owners.json", {"papers": self.papers})
        self.write("config/legacy-dependencies.json", {"program_tools": []})
        self.write("program.json", {"programme": "arc-robo", "owner": "test", "pages_status": "off"})

    @staticmethod
    def git(path, *args):
        return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()

    def commit(self, path, message):
        self.git(path, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", message)

    def pin(self, path, sha):
        self.git(self.root, "update-index", "--add", "--cacheinfo", f"160000,{sha},{path}")

    def write(self, path, value):
        (self.root / path).write_text(json.dumps(value), encoding="utf-8")

    def read(self, path):
        return json.loads((self.root / path).read_text(encoding="utf-8"))

    def run_sync(self, name):
        return subprocess.run([sys.executable, str(self.root / "scripts/sync_submodules.py"),
                               "--project", name], capture_output=True, text=True)

    def advance(self, name, changed_file):
        path = f"manuscripts/{name}"
        sub = self.root / path
        (sub / changed_file).write_text("new revision", encoding="utf-8")
        self.git(sub, "add", ".")
        self.commit(sub, "new")
        sha = self.git(sub, "rev-parse", "HEAD")
        self.pin(path, sha)
        return sha

    def test_selected_refresh_preserves_only_unchanged_source(self):
        new = self.advance("msc-rvi", "article.yaml")
        result = self.run_sync("msc-rvi")
        self.assertEqual(result.returncode, 0, result.stderr)
        projects = self.read("config/public-projects.json")["projects"]
        papers = self.read("config/manuscript-owners.json")["papers"]
        self.assertEqual(projects[0]["snapshot_sha"], new)
        self.assertEqual(projects[0]["source_state"]["commit"], new)
        self.assertEqual(papers[0]["source_snapshot_sha"], new)
        self.assertIsNone(papers[0]["source_state"])
        self.assertEqual(papers[0]["status"], "planned")
        self.assertEqual(projects[1], self.projects[1])
        self.assertEqual(papers[1], self.papers[1])
        self.assertIn("Source summary needs review", result.stdout)
        state = self.read("PROJECT_STATE.yaml")
        self.assertEqual(state["papers"][0]["source_snapshot_sha"], new)
        self.assertIn(new[:7], (self.root / "manuscripts/INDEX.md").read_text())
        self.assertEqual(self.run_sync("msc-rvi").returncode, 0)
        self.assertEqual(self.read("config/manuscript-owners.json")["papers"], papers)

    def test_changed_project_summary_and_unchanged_article(self):
        new = self.advance("msc-rvi", "PROJECT_STATE.yaml")
        result = self.run_sync("msc-rvi")
        self.assertEqual(result.returncode, 0, result.stderr)
        projects = self.read("config/public-projects.json")["projects"]
        papers = self.read("config/manuscript-owners.json")["papers"]
        self.assertIsNone(projects[0]["source_state"])
        self.assertEqual(papers[0]["source_state"]["commit"], new)
        self.assertEqual(papers[0]["source_state"]["stage"], "planned")

    def test_private_refresh_never_copies_source_state(self):
        new = self.advance("msc-hri-safety", "article.yaml")
        result = self.run_sync("msc-hri-safety")
        self.assertEqual(result.returncode, 0, result.stderr)
        projects = self.read("config/public-projects.json")["projects"]
        papers = self.read("config/manuscript-owners.json")["papers"]
        self.assertEqual(projects[1]["snapshot_sha"], new)
        self.assertEqual(papers[1]["source_snapshot_sha"], new)
        self.assertIsNone(papers[1].get("source_state"))
        self.assertEqual(projects[0], self.projects[0])
        self.assertEqual(papers[0], self.papers[0])

    def test_private_state_is_rejected_before_writes(self):
        self.papers[1]["source_state"] = {"commit": self.old["msc-hri-safety"], "path": "article.yaml"}
        self.write("config/manuscript-owners.json", {"papers": self.papers})
        self.advance("msc-hri-safety", "article.yaml")
        before = (self.root / "config/public-projects.json").read_bytes()
        result = self.run_sync("msc-hri-safety")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.root / "config/public-projects.json").read_bytes(), before)
        self.assertEqual(self.read("config/manuscript-owners.json")["papers"], self.papers)

    def test_unselected_staged_change_fails_before_write(self):
        self.advance("msc-rvi", "article.yaml")
        self.advance("msc-hri-safety", "article.yaml")
        before = (self.root / "config/public-projects.json").read_bytes()
        result = self.run_sync("msc-rvi")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unselected gitlink", result.stderr)
        self.assertEqual((self.root / "config/public-projects.json").read_bytes(), before)

    def test_missing_gitlink_commit_fails_before_write(self):
        self.pin("manuscripts/msc-rvi", "a" * 40)
        projects = (self.root / "config/public-projects.json").read_bytes()
        result = self.run_sync("msc-rvi")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.root / "config/public-projects.json").read_bytes(), projects)


if __name__ == "__main__":
    unittest.main()
