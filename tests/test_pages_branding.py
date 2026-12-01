"""Approved ARC Robo logo in isolated Pages, with text-only fallback."""
from __future__ import annotations
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from site_branding import expected_config
from validate_pages import check_pages


class BrandingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "robo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(
            ".git", ".venv", "__pycache__", "build"))
        # Isolate logo fixtures from the current approved production branding.
        policy_path = self.root / "config/pages-policy.json"
        policy = json.loads(policy_path.read_text())
        for ext in (".png", ".webp", ".jpg", ".jpeg"):
            rel = "assets/brand/logo" + ext
            (self.root / "site" / rel).unlink(missing_ok=True)
            if rel in policy["public_files"]:
                policy["public_files"].remove(rel)
            policy["approved_image_sha256"].pop(rel, None)
        policy_path.write_text(json.dumps(policy))
        config = self.root / "mkdocs.yml"
        import re
        config.write_text(re.sub(r"(?m)^  logo: [^\n]+\n", "", config.read_text()))

    def tearDown(self):
        self.tmp.cleanup()

    def test_current_header_matches_approved_policy(self):
        actual = (ROOT / "mkdocs.yml").read_text()
        expected, _ = expected_config(ROOT)
        self.assertEqual(actual, expected)
        self.assertEqual([], check_pages(ROOT))

    def test_hash_approved_logo_activates_mkdocs_header(self):
        image = self.root / "site/assets/brand/logo.png"
        image.parent.mkdir(parents=True, exist_ok=True)
        image.write_bytes(b"\x89PNG\r\n\x1a\n" + b"reviewed-test-logo")
        policy = self.root / "config/pages-policy.json"
        obj = json.loads(policy.read_text())
        obj["public_files"].append("assets/brand/logo.png")
        obj["approved_image_sha256"]["assets/brand/logo.png"] = hashlib.sha256(
            image.read_bytes()).hexdigest()
        policy.write_text(json.dumps(obj))
        expected, logo = expected_config(self.root)
        self.assertEqual("assets/brand/logo.png", logo)
        (self.root / "mkdocs.yml").write_text(expected)
        self.assertEqual([], check_pages(self.root))

    def test_public_site_isolated_from_internal_docs(self):
        mkdocs = (self.root / "mkdocs.yml").read_text()
        self.assertIn("docs_dir: site", mkdocs)
        self.assertNotIn("docs_dir: docs", mkdocs)

    def test_readme_contains_no_editorial_instructions(self):
        readme = (ROOT / "README.md").read_text()
        self.assertNotIn("Nie publikować", readme)
        self.assertNotIn("Jeśli skonfigurowano", readme)
        self.assertNotIn("NOT_CONFIGURED", readme)

    def test_public_pages_reject_agent_and_editorial_notes(self):
        page = self.root / "site/index.md"
        original = page.read_text(encoding="utf-8")
        for note in ("Instrukcje dla agentów: popraw stronę",
                     "Uwagi edytorskie: zmienić opis",
                     "Uwagi dla właściciela: uzupełnij",
                     "<!-- Autor: dodaj opis -->",
                     "TODO: wstaw tutaj"):
            with self.subTest(note=note):
                page.write_text(original + "\n" + note, encoding="utf-8")
                self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md",
                              check_pages(self.root))
        page.write_text(original, encoding="utf-8")
        self.assertEqual([], check_pages(self.root))

    def test_unapproved_logo_is_rejected(self):
        image = self.root / "site/assets/brand/logo.png"
        image.parent.mkdir(parents=True, exist_ok=True)
        image.write_bytes(b"not-reviewed")
        with self.assertRaisesRegex(ValueError, "Unapproved"):
            expected_config(self.root)
        self.assertTrue(any("PAGES LOGO:" in error for error in check_pages(self.root)))


if __name__ == "__main__":
    unittest.main()
