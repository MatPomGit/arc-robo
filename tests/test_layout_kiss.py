from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class LayoutTests(unittest.TestCase):
    def test_layout(self):
        self.assertTrue((ROOT / "site/index.md").is_file())
        self.assertIn("site_dir: build/site", (ROOT / "mkdocs.yml").read_text())
        self.assertTrue((ROOT / "docs/equipment.md").is_file())
        self.assertTrue((ROOT / "software/README.md").is_file())

if __name__ == "__main__":
    unittest.main()
