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

    def second_local(self, root):
        second = root / "manuscripts/MSC-TEST-P03"
        second.mkdir()
        (second / "main.tex").write_text("Synthetic local plan", encoding="utf-8")
        registry = root / "config/manuscript-owners.json"
        owners = json.loads(registry.read_text(encoding="utf-8"))
        owners["papers"].append({"id": second.name, "owner_repository": "example/arc",
                                 "local_plan_path": f"manuscripts/{second.name}/main.tex"})
        registry.write_text(json.dumps(owners), encoding="utf-8")
        return second

    def test_repeat_exports_only_canonical_local_plan(self):
        with tempfile.TemporaryDirectory(prefix="arc space ") as tmp:
            root = Path(tmp).resolve()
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

    def test_install_replaces_canonical_pdf_only_after_success(self):
        with tempfile.TemporaryDirectory(prefix="arc space ") as tmp:
            root = Path(tmp).resolve()
            local = self.fixture(root)
            old = b"%PDF-1.4 old " + b"o" * 300
            new = b"%PDF-1.4 new " + b"n" * 300
            target = local / (local.name + ".pdf")
            target.write_bytes(old)
            release = local / (local.name + "-v1.pdf")
            release.write_bytes(old)
            external = root / "manuscripts/MSC-TEST-P02/MSC-TEST-P02.pdf"
            external.write_bytes(old)
            build = root / "build/pdf-test"

            def fake_latex(command, *, cwd, timeout, check):
                self.assertTrue(cwd.is_relative_to(build))
                self.assertFalse((cwd / target.name).exists())
                self.assertEqual(old, target.read_bytes())
                (cwd / "main.pdf").write_bytes(new)

            with patch("compile_manuscripts.shutil.which", return_value="pdfinfo"), \
                 patch("compile_manuscripts.validate_install_pdf"), \
                 patch("compile_manuscripts.subprocess.run", side_effect=fake_latex):
                compile_all(root, build, install_pdfs=True)
            self.assertEqual(new, target.read_bytes())
            self.assertEqual(old, release.read_bytes())
            self.assertEqual(old, external.read_bytes())
            self.assertFalse((local / "main.pdf").exists())
            self.assertEqual([], list(build.iterdir()))

    def test_install_failure_preserves_old_pdf_and_continues(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            first = self.fixture(root)
            second = self.second_local(root)
            old = b"%PDF-1.4 old " + b"o" * 300
            new = b"%PDF-1.4 new " + b"n" * 300
            for folder in (first, second):
                (folder / (folder.name + ".pdf")).write_bytes(old)
            build = root / "build/pdf-test"

            def fake_latex(command, *, cwd, timeout, check):
                self.assertTrue(cwd.is_relative_to(build))
                if cwd.name == first.name:
                    raise subprocess.CalledProcessError(1, command)
                (cwd / "main.pdf").write_bytes(new)

            with patch("compile_manuscripts.shutil.which", return_value="pdfinfo"), \
                 patch("compile_manuscripts.validate_install_pdf"), \
                 patch("compile_manuscripts.subprocess.run", side_effect=fake_latex) as run:
                with self.assertRaisesRegex(ValueError, "1 local PDF updates failed"):
                    compile_all(root, build, install_pdfs=True)
                self.assertEqual(2, run.call_count)
            self.assertEqual(old, (first / (first.name + ".pdf")).read_bytes())
            self.assertEqual(new, (second / (second.name + ".pdf")).read_bytes())

    def test_invalid_pdf_and_failed_replace_preserve_original(self):
        for failure in ("invalid-pdf", "locked-target"):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                local = self.fixture(root)
                old = b"%PDF-1.4 old " + b"o" * 300
                target = local / (local.name + ".pdf")
                target.write_bytes(old)
                build = root / "build/pdf-test"
                new = b"%PDF-1.4 new " + b"n" * 300

                def fake_latex(command, *, cwd, timeout, check):
                    (cwd / "main.pdf").write_bytes(b"invalid" if failure == "invalid-pdf" else new)

                original_replace = Path.replace

                def replace(path, destination):
                    if failure == "locked-target" and destination == target:
                        raise PermissionError("locked fixture")
                    return original_replace(path, destination)

                with patch("compile_manuscripts.shutil.which", return_value="pdfinfo"), \
                     patch("compile_manuscripts.validate_install_pdf"), \
                     patch("compile_manuscripts.subprocess.run", side_effect=fake_latex):
                    with patch.object(Path, "replace", replace):
                        with self.assertRaisesRegex(ValueError, "1 local PDF updates failed"):
                            compile_all(root, build, install_pdfs=True)
                self.assertEqual(old, target.read_bytes())
                if failure == "locked-target":
                    self.assertEqual(new, (build / target.name).read_bytes())

    def test_missing_local_plan_is_a_per_file_install_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            first = self.fixture(root)
            second = self.second_local(root)
            (first / "main.tex").unlink()
            old = b"old"
            new = b"%PDF-1.4 synthetic " + b"x" * 300
            for folder in (first, second):
                (folder / (folder.name + ".pdf")).write_bytes(old)
            with self.assertRaisesRegex(ValueError, "inventory mismatch"):
                local_plans(root)
            self.assertEqual([first / "main.tex", second / "main.tex"],
                             local_plans(root, allow_missing=True))

            def fake_latex(command, *, cwd, timeout, check):
                self.assertEqual(second.name, cwd.name)
                (cwd / "main.pdf").write_bytes(new)

            with patch("compile_manuscripts.shutil.which", return_value="pdfinfo"), \
                 patch("compile_manuscripts.validate_install_pdf"), \
                 patch("compile_manuscripts.subprocess.run", side_effect=fake_latex) as run:
                with self.assertRaisesRegex(ValueError, "1 local PDF updates failed"):
                    compile_all(root, root / "build/pdf-test", install_pdfs=True)
                self.assertEqual(1, run.call_count)
            self.assertEqual(old, (first / (first.name + ".pdf")).read_bytes())
            self.assertEqual(new, (second / (second.name + ".pdf")).read_bytes())

    def test_missing_pdfinfo_fails_before_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.fixture(root)
            with patch("compile_manuscripts.shutil.which", return_value=None), \
                 patch("compile_manuscripts.subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "install Poppler"):
                    compile_all(root, root / "build/pdf-test", install_pdfs=True)
                run.assert_not_called()
            self.assertFalse((root / "build").exists())

    def test_resolved_path_escape_rejected_before_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            local = self.fixture(root)
            original = Path.resolve

            def resolved(path, *args, **kwargs):
                if path == local:
                    return root / "elsewhere"
                return original(path, *args, **kwargs)

            with patch.object(Path, "resolve", resolved), \
                 patch("compile_manuscripts.subprocess.run") as run:
                with self.assertRaisesRegex(ValueError, "Unsafe local manuscript path"):
                    compile_all(root, root / "build/pdf-test", install_pdfs=True)
                run.assert_not_called()

    @unittest.skipUnless(shutil.which("pdfinfo"), "Poppler is not installed")
    def test_pdfinfo_accepts_complete_pdf_and_rejects_truncated_header(self):
        # A minimal, anonymous PDF with one page and a real xref table.
        pdf = bytearray(b"%PDF-1.4\n")
        objects = (b"<< /Type /Catalog /Pages 2 0 R >>",
                   b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
                   b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 100 100] /Resources << >> >>")
        offsets = [0]
        for number, content in enumerate(objects, 1):
            offsets.append(len(pdf))
            pdf.extend(f"{number} 0 obj\n".encode() + content + b"\nendobj\n")
        xref = len(pdf)
        pdf.extend(b"xref\n0 4\n0000000000 65535 f \n")
        for offset in offsets[1:]:
            pdf.extend(f"{offset:010d} 00000 n \n".encode())
        pdf.extend(f"trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
        truncated = b"%PDF-1.4\n" + b"x" * 400
        actual_run = subprocess.run
        for generated, valid in ((bytes(pdf), True), (truncated, False)):
            with self.subTest(valid=valid), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                local = self.fixture(root)
                old = b"old"
                target = local / (local.name + ".pdf")
                target.write_bytes(old)

                def fake_run(command, **kwargs):
                    if command[0] == "pdfinfo":
                        return actual_run(command, **kwargs)
                    (kwargs["cwd"] / "main.pdf").write_bytes(generated)

                with patch("compile_manuscripts.subprocess.run", side_effect=fake_run):
                    if valid:
                        compile_all(root, root / "build/pdf-test", install_pdfs=True)
                    else:
                        with self.assertRaisesRegex(ValueError, "1 local PDF updates failed"):
                            compile_all(root, root / "build/pdf-test", install_pdfs=True)
                self.assertEqual(generated if valid else old, target.read_bytes())

    def test_ci_export_preserves_existing_canonical_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            local = self.fixture(root)
            target = local / (local.name + ".pdf")
            target.write_bytes(b"old")
            new = b"%PDF-1.4 new " + b"n" * 300

            def fake_latex(command, *, cwd, timeout, check):
                (cwd / "main.pdf").write_bytes(new)

            with patch("compile_manuscripts.subprocess.run", side_effect=fake_latex):
                compile_all(root, root / "build/pdf-test")
            self.assertEqual(b"old", target.read_bytes())
            self.assertEqual(new, (root / "build/pdf-test" / target.name).read_bytes())

    def test_unknown_local_plan_rejected_before_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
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
                "assert sys.argv[3:] == ['--install-pdfs']\n"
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
