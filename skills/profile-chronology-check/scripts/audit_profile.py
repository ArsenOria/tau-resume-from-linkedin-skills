#!/usr/bin/env python3
"""Audit the chronology and approvals in a supplied normalized profile."""

import argparse
import sys
from pathlib import Path

from profile_record import dated_overlaps, dates, md, read_object, read_profile


def render(candidate, as_of, roles):
    lines = [
        f"# Profile chronology audit for {md(candidate)}", "",
        f"Profile date · {as_of}", f"Roles reviewed · {len(roles)}", "",
        "| Role | Supplied chronology | Role approved | Approved facts | Source |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for role in roles:
        approval = "Yes" if role["approved"] else "No"
        count = sum(fact["approved"] for fact in role["facts"])
        lines.append(
            f"| {role['id']} · {md(role['title'])} at {md(role['organization'])} "
            f"| {dates(role, as_of)} | {approval} | {count} | {md(role['source'])} |"
        )
    lines.extend(["", "## Chronology review", ""])
    issues = []
    for role in roles:
        if role["start"] is None or role["end"] is None and not role["ongoing"]:
            issues.append(f"- {role['id']} has missing dates. Confirm the original record.")
        if any(value is not None and len(value) == 4 for value in (role["start"], role["end"])):
            issues.append(f"- {role['id']} includes a year-only date. Keep the supplied precision.")
    for first, second in dated_overlaps(roles):
        issues.append(f"- {first} and {second} may overlap at the supplied precision. Confirm whether they ran concurrently.")
    lines.extend(issues or ["- No date issues found in the supplied rows."])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    args = parser.parse_args()
    try:
        report = render(*read_profile(read_object(args.profile)))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(report)


if __name__ == "__main__":
    main()
