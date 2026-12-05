#!/usr/bin/env python3
"""Validate the Atlas of Social Reality store (social/representation/atlas.json).

Checks the social-element type tree against its schema contract: unique ids,
resolving parents, exactly one root, no cycles, a non-empty prime-generator
factorization on every node, a closed generator vocabulary, and a reference
note that exists in the corpus.

Part of ``make check``.
"""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NOTES = REPO / "src" / "corpus" / "notes"
ATLAS = NOTES / "social" / "representation" / "atlas.json"

NODE_TYPES = {
    "root", "meta", "agent", "cognitive", "normative", "action",
    "relation", "structural", "dynamic", "coordinator",
}

errors: list[str] = []
warnings: list[str] = []


def load() -> dict:
    return json.loads(ATLAS.read_text(encoding="utf-8"))


def resolve_note(note: str) -> Path | None:
    if not note or not note.endswith(".md"):
        return None
    path = (NOTES / note).resolve()
    try:
        path.relative_to(NOTES.resolve())
    except ValueError:
        return None
    return path if path.is_file() else None


def main() -> int:
    data = load()

    meta = data.get("meta") or {}
    if not meta.get("description"):
        errors.append("meta: missing description")
    if not isinstance(meta.get("version"), int) or meta["version"] < 2:
        errors.append("meta: version must be an integer >= 2")

    generators = data.get("generators") or []
    generator_ids: set[str] = set()
    for gen in generators:
        gid = gen.get("id")
        if not gid:
            errors.append("generators: an entry has no id")
            continue
        if gid in generator_ids:
            errors.append(f"generators: duplicate id {gid!r}")
        generator_ids.add(gid)
        for key in ("label", "description"):
            if not str(gen.get(key) or "").strip():
                errors.append(f"generators: {gid!r} has empty {key}")

    categories = data.get("categories") or []
    category_ids: set[str] = set()
    for cat in categories:
        cid = cat.get("id")
        if not cid:
            errors.append("categories: an entry has no id")
            continue
        if cid in category_ids:
            errors.append(f"categories: duplicate id {cid!r}")
        category_ids.add(cid)
        for key in ("label", "plural"):
            if not str(cat.get(key) or "").strip():
                errors.append(f"categories: {cid!r} has empty {key}")

    nodes = data.get("nodes") or []
    if not nodes:
        errors.append("nodes: empty store")
        return finish()

    by_id: dict[str, dict] = {}
    for node in nodes:
        nid = node.get("id")
        if not nid:
            errors.append("nodes: an entry has no id")
            continue
        if nid in by_id:
            errors.append(f"nodes: duplicate id {nid!r}")
        by_id[nid] = node
        if node.get("type") not in NODE_TYPES:
            errors.append(f"nodes: {nid!r} has unknown type {node.get('type')!r}")
        if not str(node.get("name") or "").strip():
            errors.append(f"nodes: {nid!r} has empty name")
        if not str(node.get("def") or "").strip():
            errors.append(f"nodes: {nid!r} has empty definition")

        factors = node.get("factors")
        if not isinstance(factors, list) or not factors:
            errors.append(f"nodes: {nid!r} has no factors")
        else:
            for fid in factors:
                if fid not in generator_ids:
                    errors.append(f"nodes: {nid!r} cites unknown generator {fid!r}")

        note = node.get("note")
        if not note:
            errors.append(f"nodes: {nid!r} has no reference note")
        elif resolve_note(note) is None:
            errors.append(f"nodes: {nid!r} names missing note {note!r}")

    roots = [n for n in nodes if n.get("parent") is None]
    if len(roots) != 1:
        errors.append(f"nodes: expected exactly one root, found {len(roots)}")
    for node in nodes:
        parent = node.get("parent")
        if parent is not None and parent not in by_id:
            errors.append(f"nodes: {node.get('id')!r} names missing parent {parent!r}")

    # Cycle check.
    state: dict[str, int] = {}
    def visit(nid: str) -> None:
        mark = state.get(nid, 0)
        if mark == 1:
            errors.append(f"nodes: cycle through {nid!r}")
            return
        if mark == 2:
            return
        state[nid] = 1
        parent = by_id[nid].get("parent")
        if parent in by_id:
            visit(parent)
        state[nid] = 2
    for nid in by_id:
        visit(nid)

    factored = sum(1 for n in nodes if n.get("factors"))
    linked = sum(1 for n in nodes if n.get("note") and resolve_note(n["note"]))
    print(
        f"[social-atlas] ok: {len(nodes)} nodes, {len(generators)} prime generators, "
        f"{factored} factored, {linked} linked to corpus notes"
    )
    return finish()


def finish() -> int:
    for warning in warnings:
        print(f"[social-atlas] warning: {warning}")
    for error in errors:
        print(f"[social-atlas] ERROR: {error}")
    if errors:
        print(f"[social-atlas] {len(errors)} error(s)")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
