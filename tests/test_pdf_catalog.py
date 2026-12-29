"""Regression checks for PDF publication boundaries and canonical inventory."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_article_catalog import render
from compile_manuscripts import local_plans, compile_all
from validate_pages import reviewed_pdf, valid_pdf_registry


class PdfCatalogTests(unittest.TestCase):
    def test_catalog_matches_committed_page(self):
        self.assertEqual(render(ROOT), (ROOT / "site/articles.md").read_text(encoding="utf-8"))

    def test_local_inventory_is_dynamic(self):
        program = json.loads((ROOT / "program.json").read_text(encoding="utf-8"))
        owners = json.loads((ROOT / "config/manuscript-owners.json").read_text(encoding="utf-8"))
        expected = {ROOT / row["local_plan_path"] for row in owners["papers"]
                    if row.get("owner_repository") == program["repository_full_name"]}
        self.assertEqual(expected, set(local_plans(ROOT)))

    def test_export_cannot_target_site(self):
        with self.assertRaisesRegex(ValueError, "Export requires"):
            compile_all(ROOT, ROOT / "build/site")

    def test_exact_hash_is_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pdf").mkdir()
            name = "pdf/MSC-TEST-P01.pdf"
            path = root / name
            path.write_bytes(b"%PDF-1.4 synthetic")
            policy = {"public_files": [name], "approved_pdf_sha256": {name: hashlib.sha256(path.read_bytes()).hexdigest()}}
            self.assertTrue(valid_pdf_registry(policy))
            self.assertTrue(reviewed_pdf(root, name, policy))
            path.write_bytes(b"%PDF-1.4 modified")
            self.assertFalse(reviewed_pdf(root, name, policy))
            self.assertFalse(valid_pdf_registry({"public_files": [name]}))


if __name__ == "__main__":
    unittest.main()
