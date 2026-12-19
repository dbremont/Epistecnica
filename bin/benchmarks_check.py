#!/usr/bin/env python3
"""
Benchmark catalog validator.

Validates src/corpus/notes/technica/cybernetic/evaluation/benchmarks.json:
required top-level keys, unique kebab-case benchmark ids, category/status
enums, non-empty descriptions/caveats/metrics, http(s) sources, resolving
corpus note links, and the companion benchmarks.html page beside the store.
Stdlib only.

Usage: python3 bin/benchmarks_check.py
"""

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NOTES = REPO / "src" / "corpus" / "notes"
STORE = NOTES / "technica" / "cybernetic" / "evaluation" / "benchmarks.json"
PAGE = STORE.with_suffix(".html")

ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TOP_KEYS = ("title", "version", "intro", "source", "sourceLabel",
            "categories", "statuses", "benchmarks")


def fail(errors: list) -> int:
    for e in errors:
        print(f"  ! {e}", file=sys.stderr)
    return 1


def text(errors: list, where: str, field: str, value) -> None:
    if not isinstance(value, str) or not value.strip():
        errors.append(f"{where}: missing/empty {field}")


def text_list(errors: list, where: str, field: str, value) -> None:
    if not isinstance(value, list) or not value:
        errors.append(f"{where}: {field} must be a non-empty list")
        return
    for i, item in enumerate(value):
        if not isinstance(item, str) or not item.strip():
            errors.append(f"{where}: {field}[{i}] is empty")


def main() -> int:
    if not STORE.is_file():
        return fail([f"missing store: {STORE}"])
    try:
        data = json.loads(STORE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return fail([f"{STORE.name}: invalid JSON — {exc}"])

    if not isinstance(data, dict):
        return fail(["store must be a JSON object"])

    errors: list = []
    for key in TOP_KEYS:
        if key not in data:
            errors.append(f"missing top-level key: {key}")
    if errors:
        return fail(errors)

    text(errors, "store", "title", data["title"])
    text(errors, "store", "version", data["version"])
    text(errors, "store", "intro", data["intro"])
    text(errors, "store", "source", data["source"])
    text(errors, "store", "sourceLabel", data["sourceLabel"])
    if isinstance(data["source"], str) and not (REPO / "src" / "corpus" / data["source"]).is_file():
        errors.append(f"source note does not exist: {data['source']}")

    category_ids = []
    category_by_id = {}
    for i, c in enumerate(data["categories"]):
        where = f"categories[{i}]"
        if not isinstance(c, dict):
            errors.append(f"{where} is not an object")
            continue
        cid = c.get("id")
        if not isinstance(cid, str) or not ID_RE.match(cid):
            errors.append(f"{where}: bad id {cid!r}")
        else:
            category_ids.append(cid)
            category_by_id[cid] = c
        text(errors, where, "label", c.get("label"))
        text(errors, where, "desc", c.get("desc"))
    if len(set(category_ids)) != len(category_ids):
        errors.append("category ids are not unique")
    if not category_ids:
        errors.append("categories must not be empty")

    status_ids = []
    status_by_id = {}
    for i, s in enumerate(data["statuses"]):
        where = f"statuses[{i}]"
        if not isinstance(s, dict):
            errors.append(f"{where} is not an object")
            continue
        sid = s.get("id")
        if not isinstance(sid, str) or not ID_RE.match(sid):
            errors.append(f"{where}: bad id {sid!r}")
        else:
            status_ids.append(sid)
            status_by_id[sid] = s
        text(errors, where, "label", s.get("label"))
        text(errors, where, "desc", s.get("desc"))
    if len(set(status_ids)) != len(status_ids):
        errors.append("status ids are not unique")
    if not status_ids:
        errors.append("statuses must not be empty")

    benchmarks = data["benchmarks"]
    if not isinstance(benchmarks, list) or not benchmarks:
        return fail(errors + ["benchmarks must be a non-empty list"])

    ids = []
    per_category = {cid: 0 for cid in category_ids}
    per_status = {sid: 0 for sid in status_ids}
    for i, b in enumerate(benchmarks):
        where = f"benchmarks[{i}] ({b.get('id', '?') if isinstance(b, dict) else '?'})"
        if not isinstance(b, dict):
            errors.append(f"{where} is not an object")
            continue
        bid = b.get("id")
        if not isinstance(bid, str) or not ID_RE.match(bid):
            errors.append(f"{where}: bad id {bid!r}")
        else:
            ids.append(bid)
        text(errors, where, "name", b.get("name"))
        text(errors, where, "task", b.get("task"))
        text(errors, where, "description", b.get("description"))
        text(errors, where, "caveats", b.get("caveats"))
        year = b.get("year")
        if not isinstance(year, int) or isinstance(year, bool) or not (1900 <= year <= 2100):
            errors.append(f"{where}: year must be an integer in 1900..2100")
        cat = b.get("category")
        if cat not in per_category:
            errors.append(f"{where}: unknown category {cat!r}")
        else:
            per_category[cat] += 1
        status = b.get("status")
        if status not in per_status:
            errors.append(f"{where}: unknown status {status!r}")
        else:
            per_status[status] += 1
        text_list(errors, where, "metrics", b.get("metrics"))
        if "aliases" in b:
            aliases = b.get("aliases")
            if not isinstance(aliases, list) or not aliases or any(not isinstance(a, str) or not a.strip() for a in aliases):
                errors.append(f"{where}: aliases must be a non-empty list of strings")
        sources = b.get("sources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{where}: sources must be a non-empty list")
        else:
            for src in sources:
                if not isinstance(src, dict) or not isinstance(src.get("label"), str) or not src["label"].strip():
                    errors.append(f"{where}: source needs a non-empty label")
                    continue
                url = src.get("url")
                if not isinstance(url, str) or not re.match(r"^https?://", url):
                    errors.append(f"{where}: source url must be http(s): {url!r}")
        notes = b.get("notes", [])
        if not isinstance(notes, list):
            errors.append(f"{where}: notes must be a list")
        else:
            for note in notes:
                if not isinstance(note, str) or not note.strip():
                    errors.append(f"{where}: empty note path")
                elif not (NOTES / note).is_file():
                    errors.append(f"{where}: note not found: {note}")
    if len(set(ids)) != len(ids):
        errors.append("benchmark ids are not unique")
    for cid, n in per_category.items():
        if n == 0:
            errors.append(f"category {cid!r} has no benchmarks")
    for sid, n in per_status.items():
        if n == 0:
            errors.append(f"status {sid!r} has no benchmarks")

    if not PAGE.is_file():
        errors.append(f"missing companion page: {PAGE.relative_to(REPO)}")
    else:
        page = PAGE.read_text(encoding="utf-8")
        if "fetch(\"benchmarks.json\")" not in page and "fetch('benchmarks.json')" not in page:
            errors.append("benchmarks.html does not fetch benchmarks.json")

    if errors:
        return fail(errors)

    print(f"[benchmarks] ok: {len(benchmarks)} benchmarks, "
          f"{len(category_ids)} categories, {len(status_ids)} statuses -> "
          f"{STORE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
