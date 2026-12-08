"""Validate the normalized profile shared by the independent skill packages."""

import json
import re
from itertools import combinations

DATE = re.compile(r"(\d{4})(?:-(0[1-9]|1[0-2]))?", re.ASCII)
ID = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_object(path):
    value = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    if not isinstance(value, dict):
        raise ValueError("the profile must be an object")
    return value


def line(record, key):
    value = record.get(key)
    if not isinstance(value, str) or not value.strip() or len(value.strip().splitlines()) != 1:
        raise ValueError(f"{key} must be a nonempty single line")
    return value.strip()


def identifier(record, key, seen):
    value = line(record, key)
    if not ID.fullmatch(value) or value in seen:
        raise ValueError(f"invalid or repeated {key} {value!r}")
    seen.add(value)
    return value


def flag(record, key):
    value = record.get(key)
    if type(value) is not bool:
        raise ValueError(f"{key} must be explicitly true or false")
    return value


def date_window(value, key):
    if value is None:
        return None
    match = DATE.fullmatch(value) if isinstance(value, str) else None
    if not match or match[1] == "0000":
        raise ValueError(f"{key} must be YYYY, YYYY-MM or null")
    year = int(match[1]) * 12
    if match[2]:
        month = year + int(match[2]) - 1
        return month, month
    return year, year + 11


def read_profile(data):
    as_of = line(data, "as_of")
    if len(as_of) != 7:
        raise ValueError("as_of must be YYYY-MM")
    cutoff, _ = date_window(as_of, "as_of")
    candidate = line(data, "candidate")
    raw_roles = data.get("roles")
    if not isinstance(raw_roles, list) or not raw_roles:
        raise ValueError("roles must contain at least one role")
    seen_ids = set()
    roles = []
    for row in raw_roles:
        if not isinstance(row, dict):
            raise ValueError("each role must be an object")
        role_id = identifier(row, "id", seen_ids)
        start = date_window(row.get("start"), f"{role_id} start")
        end = date_window(row.get("end"), f"{role_id} end")
        ongoing = flag(row, "ongoing")
        if ongoing and end is not None:
            raise ValueError(f"{role_id} is ongoing and has a supplied end date")
        if any(window and window[0] > cutoff for window in (start, end)):
            raise ValueError(f"{role_id} has a date after as_of")
        if start is not None and end is not None and start[0] > end[1]:
            raise ValueError(f"{role_id} ends before it starts")

        raw_facts = row.get("facts")
        if not isinstance(raw_facts, list):
            raise ValueError(f"{role_id} facts must be a list")
        facts = []
        for fact in raw_facts:
            if not isinstance(fact, dict):
                raise ValueError(f"{role_id} facts must be objects")
            facts.append({
                "id": identifier(fact, "id", seen_ids),
                "text": line(fact, "text"),
                "source": line(fact, "source"),
                "approved": flag(fact, "approved"),
            })
        roles.append({
            "id": role_id,
            "title": line(row, "title"),
            "organization": line(row, "organization"),
            "source": line(row, "source"),
            "approved": flag(row, "approved"),
            "start": row.get("start"),
            "end": row.get("end"),
            "start_window": start,
            "end_window": (cutoff, cutoff) if ongoing else end,
            "ongoing": ongoing,
            "facts": facts,
        })
    return candidate, as_of, roles


def dated_overlaps(roles):
    complete = [role for role in roles if role["start_window"] and role["end_window"]]
    for first, second in combinations(complete, 2):
        shared_start = max(first["start_window"][0], second["start_window"][0])
        shared_end = min(first["end_window"][1], second["end_window"][1])
        if shared_start <= shared_end:
            yield first["id"], second["id"]


def md(value):
    return re.sub(r"([\\`*_{}\[\]<>|])", r"\\\1", value)


def dates(role, as_of):
    end = f"Present (as of {as_of})" if role["ongoing"] else role["end"] or "end not supplied"
    return f"{role['start'] or 'start not supplied'} to {end}"
