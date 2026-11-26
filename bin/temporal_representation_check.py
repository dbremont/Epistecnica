#!/usr/bin/env python3
"""Validate the technical/scientific temporal representations.

The temporal view is derived from entities in the two representation stores:
periods, stats, indicators, domain assessments, actors and outputs.  Time lives
on those entities; there is no parallel ``temporalRepresentation`` block.

Part of ``make check``.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REP = REPO / "src" / "corpus" / "notes" / "social" / "representation"
TECH = REP / "technical-facet-representation.json"
SCI = REP / "scientific-facet-representation.json"

FACETS = {"joint", "technical", "scientific"}
CONFIDENCE = {"official", "scholarly", "estimate", "qualitative"}
LEVELS = {"core", "strong", "emerging", "limited", "absent", "unknown"}
ACTOR_STATUSES = {"active", "deceased", "dissolved", "merged", "renamed", "succeeded"}
RELATION_KINDS = {"succeeded-by", "merged-into", "split-from", "parent-of", "renamed-to", "spun-off-from", "funded-by", "operated-by", "absorbed", "predecessor-of"}
ERAS = {"ancient", "edo", "meiji", "imperial", "late-imperial", "republican", "postwar", "modern", "contemporary"}
GUIDANCE_NOTES = {
    "policy": "social/dynamic/action/guidance/policy.md",
    "strategy": "social/dynamic/action/guidance/strategy.md",
    "doctrine": "social/dynamic/action/guidance/doctrine.md",
    "rule": "social/dynamic/action/guidance/rule.md",
    "framework": "social/dynamic/action/guidance/framework.md",
    "social-action-principle": "social/dynamic/action/guidance/social-action-principle.md",
    "change-framework": "social/dynamic/action/guidance/change-framework.md",
    "interaction-models": "social/dynamic/action/guidance/interaction-models.md",
}
ORGANIZATION_NOTES = {
    "agenda": "social/dynamic/action/organization/agenda.md",
    "charter": "social/dynamic/action/organization/charter.md",
    "initiative": "social/dynamic/action/organization/initiative.md",
    "plan": "social/dynamic/action/organization/plan.md",
    "program": "social/dynamic/action/organization/program.md",
    "project": "social/dynamic/action/organization/project.md",
    "research-project": "social/dynamic/action/organization/research-project.md",
    "roadmap": "social/dynamic/action/organization/roadmap.md",
    "schedule": "social/dynamic/action/organization/schedule.md",
    "workflow": "social/dynamic/action/organization/workflow.md",
}
DOMAINS = {
    "nuclear-space": "technical",
    "computing-ai": "technical",
    "semiconductors-electronics": "technical",
    "biotechnology-medicine": "scientific",
    "energy-environment": "technical",
    "materials-chemistry": "technical",
    "agriculture-food": "technical",
    "manufacturing-robotics": "technical",
    "transport-infrastructure": "technical",
    "basic-science-mathematics": "scientific",
}
FORBIDDEN = {
    "facet-informe.json",
    "facet-informe.vocabulary.json",
    "facet-informe.schema.json",
    "facet-informe.template.json",
}

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        err(f"{path.name}: cannot parse: {exc}")
        return {}


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def check_time(obj: dict, label: str, allow_open=False):
    frm, to = obj.get("from"), obj.get("to")
    if not is_int(frm) or not (is_int(to) or (allow_open and to is None)):
        err(f"{label}: from/to must be integers" + (" (to may be null)" if allow_open else ""))
        return False
    if to is not None and frm > to:
        err(f"{label}: from {frm} > to {to}")
        return False
    return True


def check_facets(facets, label: str, allow_empty=False):
    if not isinstance(facets, list) or (not facets and not allow_empty):
        err(f"{label}: facets must be a non-empty array")
        return
    for f in facets:
        if f not in FACETS:
            err(f"{label}: unknown facet {f!r}")


def facet_ids(facet: dict):
    return set(facet.get("facets", []) or [])


def check_periods(facet: dict, label: str):
    periods = facet.get("periods")
    if not isinstance(periods, list) or not periods:
        err(f"{label}: no periods")
        return []
    seen = set()
    prev = None
    for p in periods:
        pid = p.get("id")
        if not pid or pid in seen:
            err(f"{label}: period id missing/duplicate: {pid!r}")
        seen.add(pid)
        if not p.get("label") or not p.get("title"):
            err(f"{label}/{pid}: label and title are required")
        era = p.get("era")
        if era is not None and era not in ERAS:
            err(f"{label}/{pid}: unknown era {era!r}")
        if era is not None and not p.get("eraLabel"):
            warn(f"{label}/{pid}: era {era!r} has no eraLabel")
        if not check_time(p, f"{label}/{pid}"):
            continue
        if prev and p["from"] != prev["to"] + 1:
            err(f"{label}/{pid}: period does not continue {prev['id']}")
        prev = p
    return periods


def check_stats(facet: dict, label: str, periods: list[dict], source_ids: set[str]):
    stats = facet.get("stats")
    if not isinstance(stats, list):
        err(f"{label}: stats must be an array")
        return
    if not periods:
        return
    lo, hi = periods[0]["from"], periods[-1]["to"]
    seen = set()
    for s in stats:
        sid = s.get("id")
        if not sid or sid in seen:
            err(f"{label}: stat id missing/duplicate: {sid!r}")
        seen.add(sid)
        sl = f"{label}/{sid}"
        if not s.get("series") or not s.get("label") or not s.get("display"):
            err(f"{sl}: series, label and display are required")
        if not check_time(s, sl):
            continue
        if s["from"] < lo or s["to"] > hi:
            err(f"{sl}: time range outside the periodisation")
        check_facets(s.get("facets"), sl)
        conf = s.get("confidence")
        if conf is not None and conf not in CONFIDENCE:
            err(f"{sl}: unknown confidence {conf!r}")
        if s.get("source") and s["source"] not in source_ids:
            err(f"{sl}: source {s['source']!r} does not resolve")
        if s.get("display") == "n.a." and not s.get("missingReason"):
            err(f"{sl}: n.a. needs missingReason")
        if s.get("value") is not None and not s.get("source"):
            warn(f"{sl}: numeric value without a source")
        if s.get("estimate") and not s.get("source"):
            warn(f"{sl}: estimate without a source")


def check_indicators(facet: dict, label: str, source_ids: set[str]):
    indicators = facet.get("indicators")
    if indicators is None:
        return
    if not isinstance(indicators, list):
        err(f"{label}: indicators must be an array")
        return
    seen = set()
    for ind in indicators:
        iid = ind.get("id")
        if not iid or iid in seen:
            err(f"{label}: indicator id missing/duplicate: {iid!r}")
        seen.add(iid)
        il = f"{label}/{iid}"
        if ind.get("facet") not in FACETS:
            err(f"{il}: facet must be joint|technical|scientific")
        if not ind.get("label"):
            err(f"{il}: label is required")
        for p in ind.get("points", []) or []:
            if "x" not in p:
                err(f"{il}: point has no x")
            if p.get("y") is None and not p.get("missingReason"):
                err(f"{il}: point has no y and no missingReason")
            if p.get("source") and p["source"] not in source_ids:
                err(f"{il}: point source {p['source']!r} does not resolve")
            if p.get("confidence") and p["confidence"] not in CONFIDENCE:
                err(f"{il}: point confidence {p['confidence']!r} is unknown")
    # Computed indicators: validate formula, inputs, operation and cycles.
    ids = {i.get("id") for i in indicators if i.get("id")}
    for ind in indicators:
        comp = ind.get("computed")
        if not comp:
            continue
        il = f"{label}/{ind.get('id')}"
        if not isinstance(comp, dict):
            err(f"{il}: computed must be an object")
            continue
        if not comp.get("formula"):
            err(f"{il}: computed.formula is required")
        if comp.get("operation") not in ("ratio", "ratio_scaled", "difference", "growth"):
            err(f"{il}: unknown computed operation {comp.get('operation')!r}")
        inputs = comp.get("inputs")
        if not isinstance(inputs, list) or not inputs:
            err(f"{il}: computed.inputs must be a non-empty array")
            continue
        for inp in inputs:
            if inp not in ids:
                err(f"{il}: computed input {inp!r} does not resolve in this facet")
        if comp.get("align") not in ("same-x", "series"):
            warn(f"{il}: computed.align should be same-x|series")

    def visit(node, stack):
        if node in stack:
            err(f"{label}: computed indicator cycle: {' -> '.join(stack + [node])}")
            return
        ind = next((x for x in indicators if x.get("id") == node), None)
        if not ind or not ind.get("computed"):
            return
        for inp in ind["computed"].get("inputs", []) or []:
            visit(inp, stack + [node])

    for ind in indicators:
        if ind.get("computed"):
            visit(ind.get("id"), [])


def check_domains(facet: dict, label: str, periods: list[dict]):
    assessments = facet.get("domainAssessments")
    if not isinstance(assessments, list):
        err(f"{label}: domainAssessments must be an array")
        return
    if not periods:
        return
    lo, hi = periods[0]["from"], periods[-1]["to"]
    seen = set()
    by_domain: dict[tuple[str, tuple[str, ...]], list[dict]] = {}
    for a in assessments:
        aid = a.get("id")
        if not aid or aid in seen:
            err(f"{label}: domain assessment id missing/duplicate: {aid!r}")
        seen.add(aid)
        al = f"{label}/{aid}"
        dom = a.get("domain")
        if dom not in DOMAINS:
            err(f"{al}: unknown domain {dom!r}")
        if a.get("level") not in LEVELS:
            err(f"{al}: unknown level {a.get('level')!r}")
        if not check_time(a, al):
            continue
        if a["from"] < lo or a["to"] > hi:
            err(f"{al}: time range outside the periodisation")
        facets = a.get("facets") or []
        check_facets(facets, al)
        if dom in DOMAINS and DOMAINS[dom] not in facets and "joint" not in facets:
            err(f"{al}: domain {dom!r} should carry its facet ({DOMAINS[dom]})")
        by_domain.setdefault((dom, tuple(sorted(facets))), []).append(a)

    for (dom, facets), items in by_domain.items():
        items.sort(key=lambda x: x["from"])
        prev = None
        for a in items:
            if prev and a["from"] <= prev["to"]:
                err(f"{label}: overlapping assessments for {dom} {facets}: {prev['from']}-{prev['to']} / {a['from']}-{a['to']}")
            prev = a
        if items and items[0]["from"] > lo:
            err(f"{label}: {dom} {facets} does not cover the start ({lo})")
        if items and items[-1]["to"] < hi:
            err(f"{label}: {dom} {facets} does not cover the end ({hi})")


def check_actors(store: dict, label: str, periods_by_country: dict[str, list[dict]]):
    actors = store.get("actors")
    if not isinstance(actors, list):
        err(f"{label}: actors must be an array")
        return
    seen = set()
    for a in actors:
        aid = a.get("id")
        if not aid or aid in seen:
            err(f"{label}: actor id missing/duplicate: {aid!r}")
        seen.add(aid)
        al = f"{label}/{aid}"
        facets = a.get("facets")
        if not facets:
            continue
        periods = periods_by_country.get(a.get("country"))
        lo, hi = (periods[0]["from"], periods[-1]["to"]) if periods else (None, None)
        check_facets(facets, al)
        spans = a.get("activeSpans")
        if not isinstance(spans, list) or not spans:
            err(f"{al}: temporal actor has no activeSpans")
        for s in spans or []:
            if not check_time(s, f"{al}/activeSpan", allow_open=True):
                continue
            if lo is not None and (s["from"] < lo or (s["to"] is not None and s["to"] > hi)):
                err(f"{al}: active span outside the periodisation")
        samples = a.get("sampleSpans") or []
        for s in samples:
            if not check_time(s, f"{al}/sampleSpan"):
                continue
            check_facets(s.get("facets"), f"{al}/sampleSpan")
            if lo is not None and (s["from"] < lo or s["to"] > hi):
                err(f"{al}: sample span outside the periodisation")
        if not a.get("group"):
            warn(f"{al}: temporal actor has no group")
        if not a.get("kind"):
            warn(f"{al}: temporal actor has no kind")
        status = a.get("status")
        if status is not None and status not in ACTOR_STATUSES:
            err(f"{al}: unknown status {status!r}")
        if status and status != "active":
            if not spans or any(s.get("to") is None for s in spans):
                err(f"{al}: status {status!r} requires a closed active span")


def check_actor_relations(store: dict, label: str, periods_by_country: dict[str, list[dict]], source_ids: set[str]):
    relations = store.get("actorRelations")
    if relations is None:
        return
    if not isinstance(relations, list):
        err(f"{label}: actorRelations must be an array")
        return
    actor_ids = {a.get("id") for a in store.get("actors", []) or [] if a.get("id")}
    seen = set()
    for r in relations:
        rid = r.get("id")
        if not rid or rid in seen:
            err(f"{label}: actor relation id missing/duplicate: {rid!r}")
        seen.add(rid)
        rl = f"{label}/{rid}"
        for key in ("sourceActor", "targetActor"):
            aid = r.get(key)
            if aid not in actor_ids:
                err(f"{rl}: {key} {aid!r} does not resolve to an actor")
        if r.get("sourceActor") == r.get("targetActor"):
            err(f"{rl}: relation cannot be a self-link")
        if r.get("kind") not in RELATION_KINDS:
            err(f"{rl}: unknown relation kind {r.get('kind')!r}")
        check_facets(r.get("facets"), rl)
        code = r.get("country")
        periods = periods_by_country.get(code)
        if not periods:
            err(f"{rl}: country {code!r} has no periodisation")
        if periods and check_time(r, rl):
            lo, hi = periods[0]["from"], periods[-1]["to"]
            if r["from"] < lo or r["to"] > hi:
                err(f"{rl}: time range outside the {code} periodisation")
            if r["from"] > r["to"]:
                err(f"{rl}: from > to")
        if not r.get("note"):
            warn(f"{rl}: relation has no note")
        for src in r.get("sources", []) or []:
            if src not in source_ids:
                err(f"{rl}: source {src!r} does not resolve")

def check_actions(store: dict, label: str, periods_by_country: dict[str, list[dict]], source_ids: set[str]):
    actions = store.get("actions")
    if actions is None:
        return
    if not isinstance(actions, list):
        err(f"{label}: actions must be an array")
        return
    actor_ids = {a.get("id") for a in store.get("actors", []) or [] if a.get("id")}
    seen = set()
    for a in actions:
        aid = a.get("id")
        if not aid or aid in seen:
            err(f"{label}: action id missing/duplicate: {aid!r}")
        seen.add(aid)
        al = f"{label}/{aid}"
        if not a.get("label"):
            err(f"{al}: label is required")
        if not a.get("polity"):
            err(f"{al}: polity is required")
        code = a.get("country")
        periods = periods_by_country.get(code)
        if not periods:
            err(f"{al}: country {code!r} has no periodisation")
        if periods and check_time(a, al):
            lo, hi = periods[0]["from"], periods[-1]["to"]
            if a["from"] < lo or a["to"] > hi:
                err(f"{al}: time range outside the {code} periodisation")
        check_facets(a.get("facets"), al)
        guidance = a.get("guidance")
        if not isinstance(guidance, list) or not guidance:
            err(f"{al}: guidance must be a non-empty array")
            guidance = []
        for g in guidance:
            gt = g.get("type")
            if gt not in GUIDANCE_NOTES:
                err(f"{al}: unknown guidance type {gt!r}")
            elif g.get("note") != GUIDANCE_NOTES[gt]:
                err(f"{al}: guidance {gt!r} note should be {GUIDANCE_NOTES[gt]!r}")
            if not g.get("label"):
                err(f"{al}: guidance {gt!r} needs a label")
        org = a.get("organization")
        if not isinstance(org, dict):
            err(f"{al}: organization object is required")
        else:
            ot = org.get("type")
            if ot not in ORGANIZATION_NOTES:
                err(f"{al}: unknown organization type {ot!r}")
            elif org.get("note") != ORGANIZATION_NOTES[ot]:
                err(f"{al}: organization {ot!r} note should be {ORGANIZATION_NOTES[ot]!r}")
            if not org.get("label"):
                err(f"{al}: organization {ot!r} needs a label")
        ops = a.get("operatedBy")
        if not isinstance(ops, list) or not ops:
            err(f"{al}: operatedBy must be a non-empty array")
        for op in ops or []:
            if op not in actor_ids:
                err(f"{al}: operator {op!r} does not resolve to an actor")
        if not isinstance(a.get("instruments"), list):
            err(f"{al}: instruments must be an array")
        if a.get("status") not in ("ongoing", "ended"):
            warn(f"{al}: status should be ongoing|ended")
        for src in a.get("sources", []) or []:
            if src not in source_ids:
                err(f"{al}: source {src!r} does not resolve")


def check_institutes(store: dict, label: str, source_ids: set[str]):
    institutes = store.get("institutes")
    if institutes is None:
        return
    if not isinstance(institutes, list):
        err(f"{label}: institutes must be an array")
        return
    actors = {a.get("id") for a in store.get("actors", []) or [] if a.get("id")}
    seen = set()
    for i in institutes:
        iid = i.get("id")
        if not iid or iid in seen:
            err(f"{label}: institute id missing/duplicate: {iid!r}")
        seen.add(iid)
        il = f"{label}/{iid}"
        if not i.get("name") or not i.get("field"):
            err(f"{il}: name and field are required")
        if i.get("kind") != "research-institute":
            err(f"{il}: kind must be research-institute")
        if i.get("parentActor") not in actors:
            err(f"{il}: parentActor {i.get('parentActor')!r} does not resolve")
        if i.get("country") not in ("CN", "US"):
            warn(f"{il}: country {i.get('country')!r} is not a temporal country")
        band = i.get("staffBand")
        if band not in (">50", ">50 (inferred)", "unknown", "<=50", None):
            err(f"{il}: unknown staffBand {band!r}")
        total = i.get("staffTotal")
        if total is not None and (not isinstance(total, int) or isinstance(total, bool) or total <= 0):
            err(f"{il}: staffTotal must be a positive integer or null")
        if band and band.startswith(">50") and isinstance(total, int) and total <= 50:
            err(f"{il}: staffBand >50 but staffTotal is {total}")
        if i.get("staffStatus") in ("inferred", "not_published") and not i.get("staffBasis"):
            err(f"{il}: staffStatus {i.get('staffStatus')!r} needs staffBasis")
        for src in i.get("sources", []) or []:
            if src not in source_ids:
                err(f"{il}: source {src!r} does not resolve")


def check_outputs(outputs: list[dict], label: str, periods: list[dict], source_ids: set[str], country_code: str):
    if not isinstance(outputs, list):
        err(f"{label}: outputs must be an array")
        return
    if not periods:
        return
    lo, hi = periods[0]["from"], periods[-1]["to"]
    seen = set()
    for o in outputs:
        oid = o.get("id")
        if not oid or oid in seen:
            err(f"{label}: output id missing/duplicate: {oid!r}")
        seen.add(oid)
        ol = f"{label}/{oid}"
        if not o.get("title") or not o.get("kind"):
            err(f"{ol}: title and kind are required")
        if not check_time(o, ol):
            continue
        if o["from"] < lo or o["to"] > hi:
            err(f"{ol}: time range outside the periodisation")
        check_facets(o.get("facets"), ol)
        if o.get("country") != country_code:
            err(f"{ol}: country must be {country_code}")
        for src in o.get("sources", []) or []:
            if src not in source_ids:
                err(f"{ol}: source {src!r} does not resolve")
        if not o.get("sources") and not o.get("sourceNote"):
            warn(f"{ol}: no source and no sourceNote")
        if o.get("showInTimeline") not in (True, False):
            warn(f"{ol}: showInTimeline should be boolean")


def check_registries(store: dict, label: str):
    for f in store.get("facets", []) or []:
        fl = f.get("id", "?")
        for key in ("sources", "definitions"):
            ids = set()
            for item in f.get(key, []) or []:
                iid = item.get("id")
                if not iid or iid in ids:
                    err(f"{label}/{fl}/{key}: id missing/duplicate: {iid!r}")
                ids.add(iid)
        for key in ("references", "seeAlso"):
            for item in f.get(key, []) or []:
                if not (item.get("text") or item.get("label")):
                    err(f"{label}/{fl}/{key}: item needs text or label")


def check_no_blob(store: dict, label: str):
    for f in store.get("facets", []) or []:
        if "temporalRepresentation" in f:
            err(f"{label}/{f.get('id')}: temporalRepresentation still present")
        for p in f.get("periods", []) or []:
            for key in ("joint", "technical", "scientific"):
                if key in p:
                    err(f"{label}/{f.get('id')}/{p.get('id')}: per-period {key} block still present")


def main() -> int:
    for name in FORBIDDEN:
        if (REP / name).exists():
            err(f"forbidden new JSON present: {name}")

    tech = load(TECH)
    sci = load(SCI)
    check_no_blob(tech, "technical")
    check_no_blob(sci, "scientific")

    groups: dict[str, dict[str, dict]] = {}
    for store_label, store in (("technical", tech), ("scientific", sci)):
        for f in store.get("facets", []) or []:
            code = ((f.get("profile") or {}).get("countryCode") or "").upper()
            if not code:
                continue
            groups.setdefault(code, {})[store_label] = f

    source_ids = set()
    for store in (tech, sci):
        for f in store.get("facets", []) or []:
            for s in f.get("sources", []) or []:
                if s.get("id"):
                    source_ids.add(s["id"])

    periods_by_country: dict[str, list[dict]] = {}
    for code, group in sorted(groups.items()):
        owner_label = None
        for label in ("technical", "scientific"):
            f = group.get(label)
            if f and f.get("periods"):
                owner_label = label
                break
        if not owner_label:
            continue
        owner = group[owner_label]
        periods = check_periods(owner, f"{code}/{owner.get('id')}")
        if not periods:
            continue
        periods_by_country[code] = periods

        for label, f in group.items():
            if not f:
                continue
            fl = f"{code}/{f.get('id')}"
            check_stats(f, fl, periods, source_ids)
            check_indicators(f, fl, source_ids)
            check_domains(f, fl, periods)

        for label, f in group.items():
            if not f or f is owner:
                continue
            expected = f"{owner_label}-facet-representation.json#{owner.get('id')}"
            ref = f.get("periodisationRef")
            if ref != expected:
                err(f"{code}/{f.get('id')}: bad periodisationRef {ref!r}; expected {expected!r}")

        outs = [o for o in tech.get("outputs", []) or [] if o.get("country") == code]
        check_outputs(outs, f"technical/outputs/{code}", periods, source_ids, code)
        sout = [o for o in sci.get("outputs", []) or [] if o.get("country") == code]
        check_outputs(sout, f"scientific/outputs/{code}", periods, source_ids, code)

    if not periods_by_country:
        err("no temporal country with a period list was found")

    check_actors(tech, "technical", periods_by_country)
    check_actors(sci, "scientific", periods_by_country)
    check_actor_relations(tech, "technical", periods_by_country, source_ids)
    check_actor_relations(sci, "scientific", periods_by_country, source_ids)
    check_institutes(tech, "technical", source_ids)
    check_institutes(sci, "scientific", source_ids)
    check_actions(tech, "technical", periods_by_country, source_ids)
    check_actions(sci, "scientific", periods_by_country, source_ids)

    # Cross-store indicators: overlapping ids must agree.
    tech_by_country = {}
    for f in tech.get("facets", []) or []:
        code = ((f.get("profile") or {}).get("countryCode") or "").upper()
        if code:
            tech_by_country.setdefault(code, {})
            for ind in f.get("indicators", []) or []:
                if ind.get("id"):
                    tech_by_country[code][ind["id"]] = ind
    for f in sci.get("facets", []) or []:
        code = ((f.get("profile") or {}).get("countryCode") or "").upper()
        for ind in f.get("indicators", []) or []:
            iid = ind.get("id")
            if code and iid in tech_by_country.get(code, {}) and tech_by_country[code][iid] != ind:
                err(f"indicator {iid!r} differs between the technical and scientific stores for {code}")

    # Cross-store actor relations: identical records are required.
    tech_rels = {r["id"]: r for r in tech.get("actorRelations", []) or [] if r.get("id")}
    for r in sci.get("actorRelations", []) or []:
        rid = r.get("id")
        if rid not in tech_rels:
            err(f"scientific actor relation {rid!r} is missing from the technical store")
        elif tech_rels[rid] != r:
            err(f"scientific actor relation {rid!r} differs from the technical store")

    # The scientific store carries the scientific/joint action subset, identical to the technical store.
    tech_actions = {a["id"]: a for a in tech.get("actions", []) or [] if a.get("id")}
    for a in sci.get("actions", []) or []:
        aid = a.get("id")
        if aid not in tech_actions:
            err(f"scientific action {aid!r} is missing from the technical store")
        elif tech_actions[aid] != a:
            err(f"scientific action {aid!r} differs from the technical store")
    check_registries(tech, "technical")
    check_registries(sci, "scientific")

    # Cross-store duplicates: identical temporal actors are fine, different is not.
    tech_actors = {a["id"]: a for a in tech.get("actors", []) if a.get("id")}
    for a in sci.get("actors", []) or []:
        aid = a.get("id")
        if a.get("facets") and aid in tech_actors and tech_actors[aid] != a:
            err(f"actor {aid!r} differs between the technical and scientific stores")

    for key in ("sources", "definitions"):
        tech_ids = {}
        for f in tech.get("facets", []) or []:
            for item in f.get(key, []) or []:
                if item.get("id"):
                    tech_ids[item["id"]] = item
        for f in sci.get("facets", []) or []:
            for item in f.get(key, []) or []:
                iid = item.get("id")
                if iid in tech_ids and tech_ids[iid] != item:
                    err(f"{key} {iid!r} differs between the technical and scientific stores")

    return report()

def report() -> int:
    for w in warnings:
        print(f"warning: {w}")
    if errors:
        for e in errors:
            print(f"error: {e}")
        print(f"FAILED: {len(errors)} error(s)")
        return 1
    print(f"ok: temporal entities validated ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
