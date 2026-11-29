import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run import COMPONENTS, missing_software


class SoftwareBootstrapTests(unittest.TestCase):
    def test_only_missing_public_software(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "config").mkdir()
            records = [{"id": name, "visibility": "public", "submodule_path": "software/" + name}
                       for name in COMPONENTS]
            records.append({"id": "private", "visibility": "private", "submodule_path": "manuscripts/private"})
            registry = root / "config/legacy-dependencies.json"
            registry.write_text(json.dumps({"program_tools": records}))
            existing = root / "software" / COMPONENTS[0]
            existing.mkdir(parents=True)
            (existing / ".git").touch()
            self.assertEqual(missing_software(root), ["software/" + name for name in COMPONENTS[1:]])
            records[0]["visibility"] = "private"
            registry.write_text(json.dumps({"program_tools": records}))
            with self.assertRaises(ValueError):
                missing_software(root)
