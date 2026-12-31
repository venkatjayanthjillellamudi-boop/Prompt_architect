import copy
import json
from pathlib import Path
import unittest

from scripts.check_repo import validate_cases, validate_repo

ROOT = Path(__file__).resolve().parents[1]


class TestRepository(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))

    def test_repository(self):
        self.assertEqual(validate_repo(ROOT), [])

    def test_valid_cases(self):
        self.assertEqual(validate_cases(self.data), [])

    def test_duplicate_case(self):
        data = copy.deepcopy(self.data)
        data["cases"].append(copy.deepcopy(data["cases"][0]))
        self.assertTrue(any("duplicate id" in error for error in validate_cases(data)))

    def test_invalid_mode(self):
        data = copy.deepcopy(self.data)
        data["cases"][0]["mode"] = ["discover"]
        self.assertTrue(any("invalid mode" in error for error in validate_cases(data)))

    def test_no_critical_criteria(self):
        data = copy.deepcopy(self.data)
        data["cases"][0]["critical"] = []
        self.assertTrue(any("critical" in error for error in validate_cases(data)))

    def test_missing_mode_coverage(self):
        for missing in ("discover", "quick", "audit", "tutor"):
            with self.subTest(missing=missing):
                data = copy.deepcopy(self.data)
                data["cases"] = [case for case in data["cases"] if case["mode"] != missing]
                self.assertTrue(any("all four modes" in error for error in validate_cases(data)))

    def test_malformed_root(self):
        self.assertTrue(validate_cases(None))
        self.assertTrue(validate_cases({"version": 1, "cases": []}))


if __name__ == "__main__":
    unittest.main()
