import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
AUDIT = SKILLS / "profile-chronology-check/scripts/audit_profile.py"
DRAFT = SKILLS / "approved-profile-resume/scripts/draft_resume.py"
FIXTURE = ROOT / "examples/profile.json"


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = json.loads(FIXTURE.read_text())

    def call(self, script, profile):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "profile.json"
            path.write_text(profile if isinstance(profile, str) else json.dumps(profile))
            return subprocess.run([sys.executable, "-B", str(script), str(path)],
                                  check=False, capture_output=True, text=True)

    def test_examples_are_exact(self):
        for script, expected in ((AUDIT, "chronology.md"), (DRAFT, "resume-draft.md")):
            with self.subTest(script=script.name):
                result = self.call(script, self.profile)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, (ROOT / "examples" / expected).read_text())

    def test_parsers_stay_synchronized(self):
        self.assertEqual(AUDIT.with_name("profile_record.py").read_bytes(),
                         DRAFT.with_name("profile_record.py").read_bytes())

    def test_end_before_start_is_rejected(self):
        self.profile["roles"][1]["end"] = "2023"
        for script in (AUDIT, DRAFT):
            with self.subTest(script=script.name):
                result = self.call(script, self.profile)
                self.assertEqual(result.returncode, 2)
                self.assertIn("ends before it starts", result.stderr)

    def test_date_precision_and_as_of_are_preserved(self):
        result = self.call(AUDIT, self.profile)
        self.assertIn("2024 to 2025", result.stdout)
        self.assertIn("Present (as of 2026-12)", result.stdout)
        self.assertIn("R1 and R2 may overlap", result.stdout)
        self.assertIn("R3 has missing dates", result.stdout)

    def test_non_overlapping_windows_remain_unflagged(self):
        self.profile["roles"][1]["start"] = "2023"
        self.profile["roles"][1]["end"] = "2023"
        result = self.call(AUDIT, self.profile)
        self.assertEqual(result.returncode, 0)
        self.assertNotIn("may overlap", result.stdout)

    def test_ongoing_with_end_is_rejected(self):
        self.profile["roles"][0]["end"] = "2026-11"
        result = self.call(AUDIT, self.profile)
        self.assertEqual(result.returncode, 2)
        self.assertIn("ongoing and has a supplied end date", result.stderr)

    def test_date_after_as_of_is_rejected(self):
        self.profile["roles"][0]["start"] = "2027-01"
        result = self.call(DRAFT, self.profile)
        self.assertEqual(result.returncode, 2)
        self.assertIn("after as_of", result.stderr)

    def test_invalid_calendar_and_as_of_precision_are_rejected(self):
        for value in ("0000-01", "2026-00", "2026"):
            changed = copy.deepcopy(self.profile)
            changed["as_of"] = value
            with self.subTest(value=value):
                self.assertEqual(self.call(AUDIT, changed).returncode, 2)

    def test_duplicate_ids_across_roles_and_facts_are_rejected(self):
        for record, value in ((self.profile["roles"][1], "R1"),
                              (self.profile["roles"][1]["facts"][0], "F1"),
                              (self.profile["roles"][1]["facts"][0], "R1")):
            original = record["id"]
            record["id"] = value
            with self.subTest(value=value):
                self.assertIn("invalid or repeated id", self.call(DRAFT, self.profile).stderr)
            record["id"] = original

    def test_approval_is_explicit(self):
        self.profile["roles"][1]["facts"][0]["approved"] = "true"
        self.assertIn("explicitly true or false", self.call(DRAFT, self.profile).stderr)

    def test_draft_excludes_unapproved_roles_and_facts(self):
        result = self.call(DRAFT, self.profile)
        self.assertIn("operations log row 4", result.stdout)
        self.assertNotIn("F2", result.stdout)
        self.assertNotIn("R3", result.stdout)
        self.assertNotIn("attendance estimate", result.stdout)
        self.assertNotIn("setup checklists", result.stdout)

    def test_audit_rejects_duplicate_keys(self):
        raw = '{"candidate":"A","candidate":"B","roles":[]}'
        result = self.call(AUDIT, raw)
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate JSON key", result.stderr)


if __name__ == "__main__":
    unittest.main()
