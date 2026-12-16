#!/usr/bin/env python3
"""Validate that References sections are flat lists.

A `## References` section must be one flat list. No subheadings (`###` or
deeper) are allowed inside it — group by ordering, never by headings.

Metadata-only: this checker never writes.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REF_RE = re.compile(r"^##\s+References?\s*$", re.I)
H2_RE = re.compile(r"^##\s")
SUB_RE = re.compile(r"^###+\s")


def main() -> int:
    problems = []
    checked = 0
    for f in sorted(REPO.rglob("*.md")):
        if any(part.startswith(".") for part in f.relative_to(REPO).parts):
            continue
        checked += 1
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        in_refs = False
        for lineno, line in enumerate(lines, 1):
            if REF_RE.match(line.strip()):
                in_refs = True
                continue
            if in_refs and H2_RE.match(line):
                in_refs = False
            if in_refs and SUB_RE.match(line):
                problems.append((f, lineno, line.strip()))
    print(f"[references] {checked} files checked")
    if problems:
        for f, lineno, line in problems[:20]:
            print(f"  ! {f.relative_to(REPO)}:{lineno}: subheading inside References: {line}")
        print(f"[references] FAIL: {len(problems)} subheading(s) inside References")
        return 1
    print("[references] ok: every References section is a flat list")
    return 0


if __name__ == "__main__":
    sys.exit(main())
