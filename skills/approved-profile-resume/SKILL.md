---
name: approved-profile-resume
description: Draft a baseline experience resume from approved profile facts preserved at their supplied date precision, with a separate local evidence map for the candidate.
---

# Approved Profile Resume

1. Use the approved normalized profile. Follow the [input guide](references/profile-format.md) if the user still needs to confirm facts. Ask for explicit approval on any role or statement where it is missing.
2. Run `python3 <skill-directory>/scripts/draft_resume.py <profile.json>` with Python 3.9 or newer. Resolve the script relative to this skill folder. Return the entire output unchanged when requested.
3. Review the Experience section with the user. Keep the evidence map for their review and share the Experience section only after they confirm it. If they request tailoring to a specific role, start from this approved baseline as a separate task.

Retain exact approved wording and date precision. Leave out unapproved roles and facts. Keep unknown dates explicit and use the user's as-of month for ongoing work. Use supplied files locally.
