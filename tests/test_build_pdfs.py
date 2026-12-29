"""Offline regression checks for local PDF exports and the Windows entry point."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compile_manuscripts import compile_all, local_plans


class LocalPdfExportTests(unittest.TestCase):
    def fixture(self, root):
        (root / "config").mkdir()
        (root / "program.json").write_text(json.dumps({
            "repository_full_name": "example/arc"
        }), encoding="utf-8")
        (root / "config/manuscript-owners.json").write_text(json.dumps({"papers": [
            {"id": "MSC-TEST-P01", "owner_repository": "example/arc",
             "local_plan_path": "manuscripts/MSC-TEST-P01/main.tex"},
            {"id": "MSC-TEST-P02", "owner_repository": "example/external"},
        ]}), encoding="utf-8")
        local = root / "manuscripts/MSC-TEST-P01"
        local.mkdir(parents=True)
        (local / "main.tex").write_text("Synthetic local plan", encoding="utf-8")
        external = root / "manuscripts/msc-external"
        external.mkdir()
        (external / "main.tex").write_text("Excluded fixture", encoding="utf-8")
        registered_external = root / "manuscripts/MSC-TEST-P02"
        registered_external.mkdir()
        (registered_external / "main.tex").write_text("Excluded registered fixture", encoding="utf-8")
        return local

    def test_repeat_exports_only_canonical_local_plan(self):
        with tempfile.TemporaryDirectory(prefix="arc space ") as tmp:
            root = Path(tmp)
            local = self.fixture(root)
            pdf = b"%PDF-1.4 synthetic " + b"x" * 300

            def fake_latex(command, *, cwd, timeout, check):
                self.assertEqual(local.name, cwd.name)
                self.assertIn("-latexoption=-no-shell-escape", command)
                self.assertEqual("main.tex", command[-1])
                (cwd / "main.pdf").write_bytes(pdf)

            self.assertEqual([local / "main.tex"], local_plans(root))
            with patch("compile_manuscripts.subprocess.run", side_effect=fake_latex) as run:
                for name in ("pdf-test-1", "pdf-test-2"):
                    target = root / "build" / name
                    compile_all(root, target)
                    self.assertEqual([local.name + ".pdf"], [p.name for p in target.iterdir()])
                    self.assertEqual(pdf, (target / (local.name + ".pdf")).read_bytes())
                with self.assertRaisesRegex(ValueError, "Export requires"):
                    compile_all(root, root / "build/pdf-test-1")
                self.assertEqual(2, run.call_count)
            self.assertFalse((local / "main.pdf").exists())

    def test_unknown_local_plan_rejected_before_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            other = root / "manuscripts/MSC-TEST-P03"
            other.mkdir()
            (other / "main.tex").write_text("Excluded fixture", encoding="utf-8")
            with patch("compile_manuscripts.subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "inventory mismatch"):
                    compile_all(root, root / "build/pdf-test")
                run.assert_not_called()


@unittest.skipUnless(os.name == "nt", "Windows batch launcher")
class WindowsBatchTests(unittest.TestCase):
    def test_batch_keeps_cwd_returns_status_and_uses_fresh_output(self):
        with tempfile.TemporaryDirectory(prefix="arc space ") as tmp:
            root = Path(tmp) / "project with spaces"
            root.mkdir()
            shutil.copyfile(ROOT / "build-pdfs.bat", root / "build-pdfs.bat")
            (root / "scripts").mkdir()
            (root / "scripts/compile_manuscripts.py").write_text(
                "import os, pathlib, sys\n"
                "assert sys.argv[1] == '--pdf-dir'\n"
                "p = pathlib.Path(sys.argv[2])\n"
                "assert p.parent == pathlib.Path('build')\n"
                "p.mkdir(parents=True, exist_ok=False)\n"
                "(p / 'where.txt').write_text(os.getcwd())\n"
                "sys.exit(int(os.environ.get('TEST_PDF_EXIT', '0')))\n",
                encoding="utf-8",
            )
            for status in ("0", "7"):
                result = subprocess.run(
                    ["cmd.exe", "/d", "/c", str(root / "build-pdfs.bat")],
                    cwd=tmp, env={**os.environ, "TEST_PDF_EXIT": status},
                    text=True, capture_output=True, timeout=30,
                )
                self.assertEqual(int(status), result.returncode, result.stdout + result.stderr)
            exports = list((root / "build").glob("pdf-*"))
            self.assertEqual(2, len(exports))
            for export in exports:
                self.assertEqual(str(root.resolve()), (export / "where.txt").read_text())
