#!/usr/bin/env python3
"""Draft a resume from approved profile facts and retain a separate source map."""

import argparse
import sys
from pathlib import Path

from profile_record import dates, md, read_object, read_profile


def render(candidate, as_of, roles):
    approved = [role for role in roles if role["approved"]]
    if not approved:
        raise ValueError("at least one role must be approved for a resume draft")
    approved.sort(key=lambda role: (role["start_window"] or (0, 0))[0], reverse=True)
    lines = [f"# {md(candidate)}", "", "## Experience"]
    sources = []
    for role in approved:
        title = md(role["title"])
        organization = md(role["organization"])
        lines.extend(["", f"### {title} · {organization}", "", dates(role, as_of)])
        sources.append(f"- {role['id']} · {title} at {organization} · {md(role['source'])}")
        for fact in role["facts"]:
            if fact["approved"]:
                lines.append(f"- {md(fact['text'])}")
                sources.append(f"- {fact['id']} · {md(fact['text'])} · {md(fact['source'])}")
    lines.extend(["", "---", "", "## Evidence map for review", ""])
    lines.extend(sources)
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    args = parser.parse_args()
    try:
        draft = render(*read_profile(read_object(args.profile)))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(draft)


if __name__ == "__main__":
    main()
