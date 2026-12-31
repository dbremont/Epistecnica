#!/usr/bin/env python3
"""Migrate technica notes using the decomposition template.

The old template keeps the technical formulation in the body under
`## Formulation` (the standard questions as `###` headings). The modern
schema moves that whole section into a hidden front-matter block:

    decomposition: BEGIN
      ### What is this technical instance?
      ...
    END

and leaves the body formulation as `(TBD)`.

Usage:
    python3 bin/migrate_technica_decomposition.py --list PATH
    python3 bin/migrate_technica_decomposition.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TECH = REPO / "src/corpus/notes/technica"
NOTES = REPO / "src/corpus/notes"
CHANGELOG = REPO / "src/app/data/changelog.notes.json"

QUESTIONS = (
    "What is this technical instance?",
    "What technical element type does this technical instance belong to?",
    "What is the recursive instance decomposition of this technical instance?",
)
SUMMARY = (
    "Migrate the technical formulation into the hidden decomposition "
    "front-matter block; leave the body Formulation as (TBD)."
)

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
FORM_RE = re.compile(r"^## Formulation[ \t]*\n(.*?)(?=^## |\Z)", re.M | re.S)


def candidates() -> list[Path]:
    found = []
    for path in sorted(TECH.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        fm = FM_RE.match(text)
        if not fm:
            continue
        if re.search(r"^decomposition:\s*BEGIN\s*$", fm.group(1), re.M):
            continue
        m = FORM_RE.search(text[fm.end():])
        if not m:
            continue
        section = m.group(1)
        if not any(f"### {q}" in section for q in QUESTIONS):
            continue
        found.append(path)
    return found


def migrate(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    fm = FM_RE.match(text)
    if not fm:
        raise ValueError("no front matter")
    body = text[fm.end():]
    m = FORM_RE.search(body)
    if not m:
        raise ValueError("no Formulation section")
    content = m.group(1).strip("\n")
    for line in content.splitlines():
        if line.strip() in {"END", "---"}:
            raise ValueError(f"refusing line {line.strip()!r} in formulation block")
    indented = "\n".join(("  " + line) if line.strip() else "" for line in content.splitlines())
    block = f"decomposition: BEGIN\n{indented}\nEND"
    new_fm = fm.group(1).rstrip("\n") + "\n" + block
    new_body = body[:m.start()] + "## Formulation\n\n(TBD)\n\n" + body[m.end():]
    path.write_text("---\n" + new_fm + "\n---\n" + new_body, encoding="utf-8")


def update_changelog(paths: list[Path]) -> None:
    data = json.loads(CHANGELOG.read_text(encoding="utf-8"))
    by_path = {e.get("file_path"): e for e in data}
    today = date.today().isoformat()
    for path in paths:
        rel = path.relative_to(NOTES).as_posix()
        entry = by_path.get(rel)
        if entry is None:
            entry = {"file_path": rel, "logs": []}
            data.append(entry)
            by_path[rel] = entry
        logs = entry.setdefault("logs", [])
        if not any(l.get("summary") == SUMMARY for l in logs):
            logs.append({"date": today, "kind": "refactor", "summary": SUMMARY})
    CHANGELOG.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", metavar="PATH", help="write the candidate list markdown to PATH")
    ap.add_argument("--apply", action="store_true", help="migrate the candidates in place")
    args = ap.parse_args(argv)

    paths = candidates()
    if args.list:
        out = Path(args.list)
        out.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# Technica decomposition migration candidates",
            "",
            f"Generated {date.today().isoformat()}. {len(paths)} notes use the technica decomposition template.",
            "",
        ]
        lines += [f"- `{p.relative_to(REPO).as_posix()}`" for p in paths]
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"wrote {len(paths)} candidates to {out}")

    if args.apply:
        migrated = []
        for path in paths:
            try:
                migrate(path)
            except Exception as exc:  # noqa: BLE001
                print(f"ERROR {path}: {exc}", file=sys.stderr)
                return 1
            migrated.append(path)
        update_changelog(migrated)
        print(f"migrated {len(migrated)} notes")

    if not args.list and not args.apply:
        for p in paths:
            print(p.relative_to(REPO).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
