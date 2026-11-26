#!/usr/bin/env python3
"""Validate the Atlas of Failure Action store.

Checks the failure atlas against itself and against the Atlas of Collective
Action: unique ids, type/mode/outcome/confidence enums, instrument and problem
ids that resolve, non-empty causes/warnings/lessons, and sourced cases.

Part of ``make check``.
"""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REP = REPO / "src" / "corpus" / "notes" / "social" / "representation"
FAILURE = REP / "failure-atlas.json"
ATLAS = REP / "collective-action-atlas.json"

TYPES = {
    "policy", "program", "initiative", "firm", "project", "institution",
    "law", "fund", "zone", "mission", "partnership", "instrument",
}
OUTCOMES = {"failure", "partial", "mixed"}
CONFIDENCE = {"high", "medium", "low"}

errors: list[str] = []
warnings: list[str] = []


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    failure = load(FAILURE)
    atlas = load(ATLAS)

    instrument_ids = {entry.get("id") for entry in atlas.get("instruments", [])}
    problem_ids = {entry.get("id") for entry in atlas.get("problems", [])}

    meta = failure.get("meta") or {}
    for key in ("title", "description", "version"):
        if not meta.get(key):
            errors.append(f"meta: missing {key}")

    types = failure.get("types") or []
    type_ids: set[str] = set()
    for entry in types:
        tid = entry.get("id")
        if not tid:
            errors.append("types: an entry has no id")
            continue
        if tid not in TYPES:
            errors.append(f"types: unknown id {tid!r}")
        if tid in type_ids:
            errors.append(f"types: duplicate id {tid!r}")
        type_ids.add(tid)
        for key in ("name", "definition"):
            if not entry.get(key):
                errors.append(f"types: {tid!r} has no {key}")

    modes = failure.get("modes") or []
    mode_ids: set[str] = set()
    for entry in modes:
        mid = entry.get("id")
        if not mid:
            errors.append("modes: an entry has no id")
            continue
        if mid in mode_ids:
            errors.append(f"modes: duplicate id {mid!r}")
        mode_ids.add(mid)
        for key in ("name", "definition"):
            if not entry.get(key):
                errors.append(f"modes: {mid!r} has no {key}")
        if not entry.get("warningSigns"):
            errors.append(f"modes: {mid!r} has no warningSigns")

    cases = failure.get("cases") or []
    case_ids: set[str] = set()
    used_types: set[str] = set()
    used_modes: set[str] = set()
    for case in cases:
        cid = case.get("id")
        if not cid:
            errors.append("cases: an entry has no id")
            continue
        if cid in case_ids:
            errors.append(f"cases: duplicate id {cid!r}")
        case_ids.add(cid)

        ctype = case.get("type")
        if ctype not in type_ids:
            errors.append(f"case {cid!r}: unknown type {ctype!r}")
        else:
            used_types.add(ctype)

        if case.get("outcome") not in OUTCOMES:
            errors.append(f"case {cid!r}: invalid outcome {case.get('outcome')!r}")
        if case.get("confidence") not in CONFIDENCE:
            errors.append(f"case {cid!r}: invalid confidence {case.get('confidence')!r}")

        for key in ("name", "country", "period", "summary", "whatHappened"):
            if not case.get(key):
                errors.append(f"case {cid!r}: missing {key}")

        for key in ("whyItFailed", "warningSigns", "lessons"):
            if not case.get(key):
                errors.append(f"case {cid!r}: missing {key}")

        instruments = case.get("instrumentIds") or []
        if not instruments:
            errors.append(f"case {cid!r}: no instrumentIds")
        for iid in instruments:
            if iid not in instrument_ids:
                errors.append(f"case {cid!r}: unknown instrument {iid!r}")

        problems = case.get("problemIds") or []
        if not problems:
            errors.append(f"case {cid!r}: no problemIds")
        for pid in problems:
            if pid not in problem_ids:
                errors.append(f"case {cid!r}: unknown problem {pid!r}")

        case_modes = case.get("modes") or []
        if not case_modes:
            errors.append(f"case {cid!r}: no modes")
        for mid in case_modes:
            if mid not in mode_ids:
                errors.append(f"case {cid!r}: unknown mode {mid!r}")
            else:
                used_modes.add(mid)

        sources = case.get("sources") or []
        if not sources:
            errors.append(f"case {cid!r}: no sources")
        for source in sources:
            if not source.get("label"):
                errors.append(f"case {cid!r}: a source has no label")

        for key in ("instrumentIds", "problemIds", "modes"):
            values = case.get(key) or []
            if len(values) != len(set(values)):
                errors.append(f"case {cid!r}: duplicate values in {key}")

    refs = failure.get("references") or []
    ref_labels: set[str] = set()
    for ref in refs:
        label = ref.get("label")
        if not label:
            errors.append("references: an entry has no label")
            continue
        if label in ref_labels:
            errors.append(f"references: duplicate label {label!r}")
        ref_labels.add(label)

    for tid in sorted(type_ids - used_types):
        warnings.append(f"types: no case uses {tid!r}")
    for mid in sorted(mode_ids - used_modes):
        warnings.append(f"modes: no case uses {mid!r}")

    for warning in warnings:
        print(f"[failure] warning: {warning}")
    for error in errors:
        print(f"[failure] ERROR: {error}")
    if errors:
        print(f"[failure] {len(errors)} error(s)")
        return 1
    print(
        f"[failure] ok: {len(cases)} case(s), {len(modes)} mode(s), "
        f"{len(types)} type(s), {len(refs)} reference(s)"
        + (f"; {len(warnings)} warning(s)" if warnings else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
