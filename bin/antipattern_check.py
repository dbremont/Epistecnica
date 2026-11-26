#!/usr/bin/env python3
"""Validate the Atlas of Collective Action Pathology and Antipattern store.

Checks the store against itself and against the Atlas of Collective Action and
the Atlas of Failure Action: unique ids, known families and phases, complete
diagnostic fields, antipattern coverage by the pathologies, resolving
instrument/problem/failure-mode/case/related/antipattern links, and sourced
entries. Antipatterns are the causes; pathologies are the consequences.

Part of ``make check``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REP = REPO / "src" / "corpus" / "notes" / "social" / "representation"
STORE = REP / "collective-action-antipatterns.json"
ATLAS = REP / "collective-action-atlas.json"
FAILURE = REP / "failure-atlas.json"

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

errors: list[str] = []
warnings: list[str] = []


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    store = load(STORE)
    atlas = load(ATLAS)
    failure = load(FAILURE)

    instrument_ids = {entry.get("id") for entry in atlas.get("instruments", [])}
    problem_ids = {entry.get("id") for entry in atlas.get("problems", [])}
    failure_mode_ids = {entry.get("id") for entry in failure.get("modes", [])}
    case_ids = {entry.get("id") for entry in failure.get("cases", [])}

    meta = store.get("meta") or {}
    for key in ("title", "description", "version", "definition", "pathologyDefinition", "origin"):
        if not meta.get(key):
            errors.append(f"meta: missing {key}")

    families = store.get("families") or []
    family_ids: set[str] = set()
    for entry in families:
        fid = entry.get("id")
        if not fid:
            errors.append("families: an entry has no id")
            continue
        if not ID_RE.match(fid):
            errors.append(f"families: invalid id {fid!r}")
        if fid in family_ids:
            errors.append(f"families: duplicate id {fid!r}")
        family_ids.add(fid)
        for key in ("name", "definition"):
            if not entry.get(key):
                errors.append(f"families: {fid!r} has no {key}")

    phases = store.get("phases") or []
    phase_ids: set[str] = set()
    for entry in phases:
        pid = entry.get("id")
        if not pid:
            errors.append("phases: an entry has no id")
            continue
        if not ID_RE.match(pid):
            errors.append(f"phases: invalid id {pid!r}")
        if pid in phase_ids:
            errors.append(f"phases: duplicate id {pid!r}")
        phase_ids.add(pid)
        for key in ("name", "definition"):
            if not entry.get(key):
                errors.append(f"phases: {pid!r} has no {key}")

    refs = store.get("references") or []
    ref_ids: set[str] = set()
    for ref in refs:
        rid = ref.get("id")
        if not rid:
            errors.append("references: an entry has no id")
            continue
        if not ID_RE.match(rid):
            errors.append(f"references: invalid id {rid!r}")
        if rid in ref_ids:
            errors.append(f"references: duplicate id {rid!r}")
        ref_ids.add(rid)
        if not ref.get("label"):
            errors.append(f"references: {rid!r} has no label")
        if ref.get("url") is not None and not isinstance(ref["url"], str):
            errors.append(f"references: {rid!r} has a non-string url")

    antipatterns = store.get("antipatterns") or []
    ap_ids = {entry.get("id") for entry in antipatterns if entry.get("id")}

    used_refs: set[str] = set()

    pathologies = store.get("pathologies") or []
    if not pathologies:
        errors.append("pathologies: no entries")
    pathology_ids: set[str] = set()
    covered_aps: set[str] = set()
    for entry in pathologies:
        pid = entry.get("id")
        if not pid:
            errors.append("pathologies: an entry has no id")
            continue
        if not ID_RE.match(pid):
            errors.append(f"pathology: invalid id {pid!r}")
        if pid in pathology_ids:
            errors.append(f"pathologies: duplicate id {pid!r}")
        pathology_ids.add(pid)

        for key in ("name", "definition", "course"):
            if not entry.get(key):
                errors.append(f"pathology {pid!r}: missing {key}")

        for key in ("signs", "antipatternIds", "sources"):
            values = entry.get(key) or []
            if not values:
                errors.append(f"pathology {pid!r}: missing {key}")
            if any(not isinstance(v, str) or not v.strip() for v in values):
                errors.append(f"pathology {pid!r}: empty or non-string value in {key}")

        causes = entry.get("antipatternIds") or []
        if len(causes) != len(set(causes)):
            errors.append(f"pathology {pid!r}: duplicate values in antipatternIds")
        for aid in causes:
            if aid not in ap_ids:
                errors.append(f"pathology {pid!r}: unknown antipatternId {aid!r}")
            else:
                covered_aps.add(aid)

        for rid in entry.get("sources") or []:
            if rid not in ref_ids:
                errors.append(f"pathology {pid!r}: unknown source {rid!r}")
            else:
                used_refs.add(rid)

    seen_ap_ids: set[str] = set()
    used_families: set[str] = set()
    used_phases: set[str] = set()
    for entry in antipatterns:
        aid = entry.get("id")
        if not aid:
            errors.append("antipatterns: an entry has no id")
            continue
        if not ID_RE.match(aid):
            errors.append(f"antipattern: invalid id {aid!r}")
        if aid in seen_ap_ids:
            errors.append(f"antipatterns: duplicate id {aid!r}")
        seen_ap_ids.add(aid)

        family = entry.get("family")
        if family not in family_ids:
            errors.append(f"antipattern {aid!r}: unknown family {family!r}")
        else:
            used_families.add(family)

        phase = entry.get("phase")
        if phase not in phase_ids:
            errors.append(f"antipattern {aid!r}: unknown phase {phase!r}")
        else:
            used_phases.add(phase)

        for key in ("name", "definition", "context", "temptingResponse"):
            if not entry.get(key):
                errors.append(f"antipattern {aid!r}: missing {key}")

        for key in ("whyItFails", "symptoms", "consequences", "refactorings"):
            values = entry.get(key) or []
            if not values:
                errors.append(f"antipattern {aid!r}: missing {key}")
            if any(not isinstance(v, str) or not v.strip() for v in values):
                errors.append(f"antipattern {aid!r}: empty or non-string value in {key}")

        for key, valid in (
            ("instrumentIds", instrument_ids),
            ("problemIds", problem_ids),
            ("failureModeIds", failure_mode_ids),
            ("caseIds", case_ids),
            ("relatedIds", ap_ids),
        ):
            values = entry.get(key) or []
            if len(values) != len(set(values)):
                errors.append(f"antipattern {aid!r}: duplicate values in {key}")
            for value in values:
                if value not in valid:
                    errors.append(f"antipattern {aid!r}: unknown {key} value {value!r}")

        if aid in (entry.get("relatedIds") or []):
            errors.append(f"antipattern {aid!r}: relatedIds contains itself")

        source_ids = entry.get("sources") or []
        if not source_ids:
            errors.append(f"antipattern {aid!r}: no sources")
        for rid in source_ids:
            if rid not in ref_ids:
                errors.append(f"antipattern {aid!r}: unknown source {rid!r}")
            else:
                used_refs.add(rid)

    for fid in sorted(family_ids - used_families):
        warnings.append(f"families: no antipattern uses {fid!r}")
    for pid in sorted(phase_ids - used_phases):
        warnings.append(f"phases: no antipattern uses {pid!r}")
    for aid in sorted(ap_ids - covered_aps):
        warnings.append(f"antipattern {aid!r} is not a cause of any pathology")
    for rid in sorted(ref_ids - used_refs):
        warnings.append(f"references: unused reference {rid!r}")

    for warning in warnings:
        print(f"[antipattern] warning: {warning}")
    for error in errors:
        print(f"[antipattern] ERROR: {error}")
    if errors:
        print(f"[antipattern] {len(errors)} error(s)")
        return 1
    print(
        f"[antipattern] ok: {len(antipatterns)} antipattern(s), "
        f"{len(pathologies)} patholog(ies), "
        f"{len(families)} famil(ies), {len(phases)} phase(s), "
        f"{len(refs)} reference(s)"
        + (f"; {len(warnings)} warning(s)" if warnings else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
