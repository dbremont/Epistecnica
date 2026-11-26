#!/usr/bin/env python3
"""Validate the incentive-structure layer of the collective-action atlas.

The Atlas of Incentive Structure is a view over the problem × instrument
store, not a separate store: it reads ``collective-action-atlas.json`` and
renders the pair-level ``incentiveStructure`` and ``expectedOutcomes``
carried by the problem→instrument relationships. The problem keeps its own
outcomes only when it has no relationships to carry them.

Part of ``make check``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REP = REPO / "src" / "corpus" / "notes" / "social" / "representation"
ATLAS = REP / "collective-action-atlas.json"
ANTIPATTERNS = REP / "collective-action-antipatterns.json"

STRUCTURE_KEYS = ("actors", "actions", "payoffs", "information", "enforcement", "distortions")

errors: list[str] = []
warnings: list[str] = []


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    atlas = load(ATLAS)
    antipatterns = load(ANTIPATTERNS)

    pathology_ids = {entry.get("id") for entry in antipatterns.get("pathologies", [])}
    antipattern_ids = {entry.get("id") for entry in antipatterns.get("antipatterns", [])}
    risk_ids = pathology_ids | antipattern_ids

    problems = atlas.get("problems") or []
    relationships = atlas.get("relationships") or []
    problem_ids = {str(p.get("id")) for p in problems}
    instrument_ids = {str(i.get("id")) for i in atlas.get("instruments") or []}

    pairs: set[tuple[str, str]] = set()
    structured_pairs: set[tuple[str, str]] = set()
    pair_structures = 0
    pair_outcomes = 0
    for rel in relationships:
        pid = str(rel.get("problem"))
        iid = str(rel.get("instrument"))
        if pid not in problem_ids:
            errors.append(f"relationship ({pid}, {iid}): unknown problem id")
        if iid not in instrument_ids:
            errors.append(f"relationship ({pid}, {iid}): unknown instrument id")
        key = (pid, iid)
        pairs.add(key)

        outcomes = rel.get("expectedOutcomes")
        if not isinstance(outcomes, list) or not outcomes:
            errors.append(f"relationship ({pid}, {iid}): missing or empty expectedOutcomes")
        else:
            pair_outcomes += 1
            if any(not isinstance(v, str) or not v.strip() for v in outcomes):
                errors.append(f"relationship ({pid}, {iid}): empty or non-string value in expectedOutcomes")

        structure = rel.get("incentiveStructure")
        if structure is None:
            continue
        if key in structured_pairs:
            warnings.append(f"pair ({pid}, {iid}): more than one relationship carries an incentiveStructure")
        structured_pairs.add(key)
        pair_structures += 1
        if not isinstance(structure, dict):
            errors.append(f"relationship ({pid}, {iid}): incentiveStructure is not an object")
            continue
        extra = set(structure) - set(STRUCTURE_KEYS)
        if extra:
            errors.append(f"relationship ({pid}, {iid}): unknown incentiveStructure keys {sorted(extra)}")
        for field in STRUCTURE_KEYS:
            values = structure.get(field)
            if not isinstance(values, list) or not values:
                errors.append(f"relationship ({pid}, {iid}): missing or empty incentiveStructure.{field}")
                continue
            if any(not isinstance(v, str) or not v.strip() for v in values):
                errors.append(f"relationship ({pid}, {iid}): empty or non-string value in incentiveStructure.{field}")
        for risk in structure.get("distortions") or []:
            if risk not in risk_ids:
                errors.append(f"relationship ({pid}, {iid}): unknown distortion {risk!r}")

    linked = {str(rel.get("problem")) for rel in relationships}
    problem_structures = 0
    for prob in problems:
        pid = str(prob.get("id"))
        has_rel = pid in linked
        if prob.get("incentiveStructure") is not None:
            problem_structures += 1
            if has_rel:
                errors.append(f"problem {pid!r}: incentiveStructure belongs on its relationships, not the problem")
        if prob.get("expectedOutcomes") is not None and has_rel:
            errors.append(f"problem {pid!r}: expectedOutcomes belongs on its relationships, not the problem")

    # Roots: warn when no pair anywhere in the subtree carries a structure.
    by_id = {str(p.get("id")): p for p in problems}

    def root_of(pid: str) -> str | None:
        cur = by_id.get(pid)
        while cur and cur.get("parent") is not None:
            cur = by_id.get(str(cur.get("parent")))
        return str(cur.get("id")) if cur else None

    structured_roots = {root_of(str(rel.get("problem"))) for rel in relationships if rel.get("incentiveStructure")}
    for prob in problems:
        if prob.get("parent") is not None:
            continue
        pid = str(prob.get("id"))
        if pid not in structured_roots:
            warnings.append(f"root problem {pid!r} ({prob.get('name')}): no pair carries an incentiveStructure")

    for warning in warnings:
        print(f"[incentive-atlas] warning: {warning}")
    for error in errors:
        print(f"[incentive-atlas] ERROR: {error}")
    if errors:
        print(f"[incentive-atlas] {len(errors)} error(s)")
        return 1
    print(
        f"[incentive-atlas] ok: {pair_structures} structure(s) over {len(pairs)} pair(s), "
        f"{pair_outcomes} pair outcome list(s), {problem_structures} problem-level structure(s), "
        f"{len(risk_ids)} risk id(s)"
        + (f"; {len(warnings)} warning(s)" if warnings else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
