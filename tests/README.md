# Verification

From the repository root, run these checks with Python 3.9 or newer.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B .github/scripts/validate_repo.py
```

[Profile Chronology Check](profile-chronology-check/runs.md) and [Approved Profile Resume](approved-profile-resume/runs.md) each contain an isolated Claude Code run with its prompt and expected result. The four exact-output cases cover the full synthetic profile and the profile with a missing start date.
