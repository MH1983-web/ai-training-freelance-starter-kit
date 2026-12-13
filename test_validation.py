"""Regression checks for invalid exercise data and optimized Python runs."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from validate import validate_dataset

ROOT = Path(__file__).resolve().parent


class DatasetValidationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "exercises.json").read_text(encoding="utf-8"))

    def test_original_dataset_is_valid(self):
        validate_dataset(self.data)

    def test_duplicate_task_id_rejected(self):
        self.data["tasks"][1]["id"] = self.data["tasks"][0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate task IDs"):
            validate_dataset(self.data)

    def test_bad_labels_and_nontext_options_rejected(self):
        for value in (["A", "B"], ["A", 2], ["", "B"]):
            data = deepcopy(self.data)
            data["tasks"][0]["options"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_dataset(data)

    def test_missing_field_rejected(self):
        del self.data["tasks"][0]["rationale"]
        with self.assertRaisesRegex(ValueError, "rationale"):
            validate_dataset(self.data)

    def test_checks_still_run_with_python_optimization(self):
        code = "from validate import validate_dataset; validate_dataset({'schema':'wrong','tasks':[]})"
        result = subprocess.run([sys.executable, "-O", "-c", code], cwd=ROOT,
                                capture_output=True, text=True, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsupported dataset schema", result.stderr)


if __name__ == "__main__":
    unittest.main()
