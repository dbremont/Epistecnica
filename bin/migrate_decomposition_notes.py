#!/usr/bin/env python3
"""Migrate corpus notes using a guide decomposition template.

Detects notes whose body `## Formulation` carries the standard question
headings of the technical, epistemic, social, natural or moral guides, and
moves that whole section into a hidden front-matter block:

    decomposition: BEGIN
      ### What is this ... instance?
      ...
    END

leaving the body as `## Formulation` + `(TBD)`.

Usage:
    python3 bin/migrate_decomposition_notes.py --list PATH
    python3 bin/migrate_decomposition_notes.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NOTES = REPO / "src/corpus/notes"
CHANGELOG = REPO / "src/app/data/changelog.notes.json"

TEMPLATES = {
    "technical": [
        "What is this technical instance?",
        "What technical element type does this technical instance belong to?",
        "What is the recursive instance decomposition of this technical instance?",
    ],
    "epistemic": [
        "What is this epistemic instance?",
        "What epistemic element type does this epistemic instance belong to?",
        "Is the type of this `epistemic element instance` ambiguous?",
        "What is the recursive instance decomposition of this epistemic instance?",
    ],
    "social": [
        "What is this social instance?",
        "What social element type does this social instance belong to?",
        "What type of social element does this instance belong to?",
    ],
    "natural": [
        "What natural element type does this natural instance belong to?",
        "What is this natural instance?",
        "What is the recursive instance decomposition of this natural instance?",
        "What is this ontic instance?",
        "What ontic element type does this ontic instance belong to?",
    ],
    "moral": [
        "What is this moral instance?",
        "What moral element type does this moral instance belong to?",
    ],
}
SUMMARY = (
    "Migrate the formulation into the hidden decomposition front-matter "
    "block; leave the body Formulation as (TBD)."
)

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
FORM_RE = re.compile(r"^## Formulation[ \t]*\n(.*?)(?=^## |\Z)", re.M | re.S)


def classify(path: Path) -> str | None:
    text = path.read_text(encoding="utf-8")
    fm = FM_RE.match(text)
    if not fm:
        return None
    if re.search(r"^decomposition:\s*BEGIN\s*$", fm.group(1), re.M):
        return None
    m = FORM_RE.search(text[fm.end():])
    if not m:
        return None
    section = m.group(1)
    for name, questions in TEMPLATES.items():
        if any(f"### {q}" in section for q in questions):
            return name
    return None


def candidates() -> list[tuple[Path, str]]:
    found = []
    for path in sorted(NOTES.rglob("*.md")):
        if path.parent == NOTES and path.name.startswith("philosophia-"):
            continue
        kind = classify(path)
        if kind:
            found.append((path, kind))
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

    found = candidates()
    paths = [p for p, _ in found]
    if args.list:
        out = Path(args.list)
        out.parent.mkdir(parents=True, exist_ok=True)
        kinds = Counter(k for _, k in found)
        by_dir = Counter(p.relative_to(NOTES).parts[0] for p in paths)
        lines = [
            "# Decomposition note migration candidates",
            "",
            f"Generated {date.today().isoformat()}. {len(paths)} notes use a guide decomposition template.",
            "",
            "By template: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())),
            "By corpus: " + ", ".join(f"{k} {v}" for k, v in sorted(by_dir.items())),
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
