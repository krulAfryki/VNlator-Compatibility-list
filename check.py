#!/usr/bin/env python3
"""Checks tested.json and reports/*.json. Prints every problem; exit code 1 if there is one."""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
STATUS = {"works", "minor", "broken", "untested"}
MOVIES = {"works", "broken", "none", "unknown"}
FIELDS = {"title", "aliases", "vndb", "status", "movies", "note", "build", "date"}
problems = []


def load(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        problems.append(f"{path.name}: not readable as JSON: {e}")
        return None
    if not isinstance(data, dict) or data.get("schema") != 1 or not isinstance(data.get("games"), list):
        problems.append(f'{path.name}: needs "schema": 1 and a list "games"')
        return None
    return data


def check_game(game, where, titles, ids):
    def bad(text):
        problems.append(f"{where}: {text}")

    if not isinstance(game, dict):
        return bad("is not an entry")
    for field in sorted(set(game) - FIELDS):
        bad(f'unknown field "{field}"')
    texts = {}
    for field, limit in (("title", 200), ("vndb", 12), ("status", 12), ("movies", 12), ("note", 300), ("build", 40), ("date", 10)):
        value = game.get(field, "")
        if not isinstance(value, str):
            bad(f'"{field}" must be text')
            value = ""
        elif len(value) > limit:
            bad(f'"{field}" is longer than {limit} characters')
        texts[field] = value
    title = texts["title"].strip()
    if not title:
        bad("has no title")
    elif title.casefold() in titles:
        bad(f"is in the list twice (also {titles[title.casefold()]})")
    else:
        titles[title.casefold()] = where
    if texts["status"] not in STATUS:
        bad(f'status "{texts["status"]}" is not one of {", ".join(sorted(STATUS))}')
    if texts["movies"] not in MOVIES:
        bad(f'movies "{texts["movies"]}" is not one of {", ".join(sorted(MOVIES))}')
    if texts["vndb"]:
        if not re.fullmatch(r"v[1-9][0-9]{0,6}", texts["vndb"]):
            bad(f'vndb "{texts["vndb"]}" does not look like v17')
        elif texts["vndb"] in ids:
            bad(f'has the same VNDB id as {ids[texts["vndb"]]}')
        else:
            ids[texts["vndb"]] = where
    if texts["date"]:
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", texts["date"]):
                raise ValueError
            # One day of room for time zones: the app ignores dates in the future.
            if datetime.date.fromisoformat(texts["date"]) > datetime.datetime.now(datetime.timezone.utc).date() + datetime.timedelta(days=1):
                bad(f'date "{texts["date"]}" is in the future')
        except ValueError:
            bad(f'date "{texts["date"]}" is not a day like 2026-12-23')
    aliases = game.get("aliases", [])
    if not isinstance(aliases, list) or len(aliases) > 20 or not all(isinstance(a, str) and a.strip() for a in aliases):
        bad("aliases must be a list of up to 20 names")


tested = load(ROOT / "tested.json")
count = 0
if tested:
    titles, ids = {}, {}
    count = len(tested["games"])
    if not 1 <= count <= 3000:
        problems.append("tested.json: needs 1 to 3000 games")
    for number, entry in enumerate(tested["games"], 1):
        name = entry.get("title") if isinstance(entry, dict) else None
        check_game(entry, f"entry {number} ({name})", titles, ids)
reports = sorted((ROOT / "reports").glob("*.json"))
for report in reports:
    if report.stat().st_size > 256 * 1024:
        problems.append(f"{report.name}: larger than 256 KB")
    load(report)
for problem in problems:
    print(problem)
print(f"{count} games, {len(reports)} reports, {len(problems)} problems")
sys.exit(1 if problems else 0)
