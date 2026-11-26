#!/usr/bin/env python3
"""Validate the Mechanism Design playground data.

The playground is a live page beside its case file; the page computes the
outcomes and property checks, so the checker validates the data the page
reads: the formal vocabulary, the mechanisms, the cases and their parameters.

Part of ``make check``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CASES = REPO / "src" / "corpus" / "notes" / "epistemica" / "playground" / "mechanism-design-cases.json"
PAGE = CASES.parent / "mechanism-design.html"

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CASE_TYPES = {"auction", "bilateral", "public-good", "matching"}
PAGE_PROPERTIES = {"dsic", "ir", "efficient", "budget", "stable", "strategy-proof"}

errors: list[str] = []


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    data = load(CASES)

    if not PAGE.is_file():
        errors.append(f"page missing beside the data: {PAGE.name}")

    meta = data.get("meta") or {}
    for key in ("title", "version", "description"):
        if not meta.get(key):
            errors.append(f"meta: missing {key}")

    formal = data.get("formal") or {}
    def_ids: set[str] = set()
    for d in formal.get("definitions") or []:
        did = d.get("id")
        if not did or not ID_RE.match(did):
            errors.append(f"definition: invalid id {did!r}")
        elif did in def_ids:
            errors.append(f"definition: duplicate id {did!r}")
        else:
            def_ids.add(did)
        for key in ("term", "statement"):
            if not d.get(key):
                errors.append(f"definition {did!r}: missing {key}")

    prop_ids: set[str] = set()
    for p in formal.get("properties") or []:
        pid = p.get("id")
        if not pid or not ID_RE.match(pid):
            errors.append(f"property: invalid id {pid!r}")
        elif pid in prop_ids:
            errors.append(f"property: duplicate id {pid!r}")
        else:
            prop_ids.add(pid)
        for key in ("name", "statement", "test"):
            if not p.get(key):
                errors.append(f"property {pid!r}: missing {key}")
    for pid in sorted(PAGE_PROPERTIES - prop_ids):
        errors.append(f"property: the page computes {pid!r} but it is not defined")

    prims = data.get("primitives") or {}
    for family in ("allocation", "transfers", "utility", "scf"):
        ids = {x.get("id") for x in prims.get(family) or []}
        if not ids:
            errors.append(f"primitives: no {family} primitives")
        for x in prims.get(family) or []:
            if not x.get("statement"):
                errors.append(f"primitives.{family} {x.get('id')!r}: missing statement")

    def prim_ids(family: str) -> set[str]:
        return {x.get("id") for x in prims.get(family) or []}

    for dfn in formal.get("definitions") or []:
        if not dfn.get("semantics"):
            errors.append(f"definition {dfn.get('id')!r}: missing semantics")

    mech_ids: set[str] = set()
    mech_types: dict[str, set[str]] = {}
    for m in data.get("mechanisms") or []:
        mid = m.get("id")
        if not mid or not ID_RE.match(mid):
            errors.append(f"mechanism: invalid id {mid!r}")
        elif mid in mech_ids:
            errors.append(f"mechanism: duplicate id {mid!r}")
        else:
            mech_ids.add(mid)
        types = set(m.get("caseTypes") or [])
        if not types:
            errors.append(f"mechanism {mid!r}: no caseTypes")
        for t in types:
            if t not in CASE_TYPES:
                errors.append(f"mechanism {mid!r}: unknown case type {t!r}")
        mech_types[mid] = types
        for key in ("description", "assumptions"):
            if not m.get(key):
                errors.append(f"mechanism {mid!r}: missing {key}")
        for pid in m.get("known") or []:
            if pid not in prop_ids and pid not in PAGE_PROPERTIES:
                errors.append(f"mechanism {mid!r}: unknown known-property {pid!r}")
        if not m.get("messageSpace"):
            errors.append(f"mechanism {mid!r}: missing messageSpace")
        for slot, family in (("allocation", "allocation"), ("transfers", "transfers"), ("utility", "utility")):
            block = m.get(slot) or {}
            if block.get("primitive") not in prim_ids(family):
                errors.append(f"mechanism {mid!r}: unknown {slot} primitive {block.get('primitive')!r}")
        if m.get("solution") not in ("dominant-strategy", "theorem", "not-applicable"):
            errors.append(f"mechanism {mid!r}: unknown solution {m.get('solution')!r}")

    case_ids: set[str] = set()
    for c in data.get("cases") or []:
        cid = c.get("id")
        if not cid or not ID_RE.match(cid):
            errors.append(f"case: invalid id {cid!r}")
        elif cid in case_ids:
            errors.append(f"case: duplicate id {cid!r}")
        else:
            case_ids.add(cid)
        ctype = c.get("type")
        if ctype not in CASE_TYPES:
            errors.append(f"case {cid!r}: unknown type {ctype!r}")
            continue
        for mid in c.get("mechanisms") or []:
            if mid not in mech_ids:
                errors.append(f"case {cid!r}: unknown mechanism {mid!r}")
            elif ctype not in mech_types.get(mid, set()):
                errors.append(f"case {cid!r}: mechanism {mid!r} does not apply to {ctype!r}")
        if not c.get("mechanisms"):
            errors.append(f"case {cid!r}: no mechanisms")
        if not c.get("paramHelp"):
            errors.append(f"case {cid!r}: missing paramHelp")
        params = c.get("params") or {}
        agents = c.get("agents") or []
        if not agents:
            errors.append(f"case {cid!r}: no agents")
        for a in agents:
            if not a.get("id") or not a.get("name"):
                errors.append(f"case {cid!r}: an agent lacks id or name")
        if ctype == "matching" and agents and len(agents) != len(params.get("students") or []):
            errors.append(f"case {cid!r}: agents and students differ in length")
        if ctype in ("auction", "public-good") and agents and len(agents) != len(params.get("values") or []):
            errors.append(f"case {cid!r}: agents and values differ in length")
        if c.get("scf") not in prim_ids("scf"):
            errors.append(f"case {cid!r}: unknown scf {c.get('scf')!r}")
        p = c.get("params") or {}
        if ctype in ("auction", "public-good"):
            values = p.get("values")
            if not isinstance(values, list) or not values or any(not isinstance(v, (int, float)) for v in values):
                errors.append(f"case {cid!r}: invalid values")
        if ctype == "auction" and not isinstance(p.get("postedPrice"), (int, float)):
            errors.append(f"case {cid!r}: missing postedPrice")
        if ctype == "bilateral":
            for key in ("value", "cost", "price"):
                if not isinstance(p.get(key), (int, float)):
                    errors.append(f"case {cid!r}: missing {key}")
        if ctype == "public-good" and not isinstance(p.get("cost"), (int, float)):
            errors.append(f"case {cid!r}: missing cost")
        if ctype == "matching":
            students, schools = p.get("students") or [], p.get("schools") or []
            if len(students) != len(schools) or not students:
                errors.append(f"case {cid!r}: students and schools must be equal non-empty lists")
            for key, universe in (("studentPrefs", schools), ("schoolPrefs", students)):
                prefs = p.get(key) or []
                if len(prefs) != len(students):
                    errors.append(f"case {cid!r}: {key} must have one row per agent")
                for row in prefs:
                    if sorted(row) != sorted(universe):
                        errors.append(f"case {cid!r}: {key} row is not a permutation of the universe")

    if not data.get("references"):
        errors.append("references: none")

    for e in errors:
        print(f"[mechanism-playground] ERROR: {e}")
    if errors:
        print(f"[mechanism-playground] {len(errors)} error(s)")
        return 1
    print(
        f"[mechanism-playground] ok: {len(def_ids)} definition(s), {len(prop_ids)} propert(ies), "
        f"{len(mech_ids)} mechanism(s), {len(case_ids)} case(s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
