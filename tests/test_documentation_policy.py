import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_documentation", ROOT / "scripts/validate_documentation.py")
assert SPEC and SPEC.loader
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

class DocumentationPolicyTests(unittest.TestCase):
    def test_documentation_budgets(self):
        self.assertEqual([], validator.check_documentation(ROOT))
