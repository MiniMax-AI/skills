"""Tests for validate_skills.py path handling."""

import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "validate_skills.py")


def run_validator(path):
    return subprocess.run(
        [sys.executable, SCRIPT, "--path", path],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
    )


class ValidateSkillsPathTests(unittest.TestCase):
    def test_missing_path_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = os.path.join(tmp, "does-not-exist")
            result = run_validator(missing)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not exist", result.stdout)

    def test_empty_directory_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_validator(tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No skill directories found", result.stdout)

    def test_valid_skill_still_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = os.path.join(tmp, "test-skill")
            os.makedirs(skill)
            with open(os.path.join(skill, "SKILL.md"), "w") as f:
                f.write(
                    "---\n"
                    "name: test-skill\n"
                    "description: A test skill for validation.\n"
                    "---\n"
                    "\n"
                    "# Test skill\n"
                )
            result = run_validator(tmp)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("Validation PASSED", result.stdout)


if __name__ == "__main__":
    unittest.main()
