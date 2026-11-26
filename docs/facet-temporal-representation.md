# Facet temporal representation

The page at
[`src/corpus/notes/social/representation/technical-scientific-facet-temporal-representation.html`](../src/corpus/notes/social/representation/technical-scientific-facet-temporal-representation.html)
is a **derived country view** over the two facet representation stores. There is
no `temporalRepresentation` block and no per-period content block: time lives on
the entities, and the page builds the periods from them.

## Files

| File | Role |
| --- | --- |
| `technical-facet-representation.json` | technical facets and actors; each country’s technical facet owns its period list and the shared/joint entities |
| `scientific-facet-representation.json` | scientific facets and actors; each country’s scientific facet carries scientific-only time-tagged entities and references the technical periodisation |
| `technical-scientific-facet-temporal-representation.html` | derived country view; selects a country and a `joint`/`technical`/`scientific` facet |
| `bin/temporal_representation_check.py` | validates the time-tagged entities; part of `make check` |

No new JSON store, vocabulary file, schema file or template file is used.

## Entities and time

| Entity | Where | Time | View derives |
| --- | --- | --- | --- |
| Period | `facet.periods` | `from`, `to` | Period tabs and grouping |
| Stat | `facet.stats` | `from`, `to` (and optional `year`) | Period panels |
| Indicator | `facet.indicators` | `points[].x`; computed `inputs` | KPI strip, sparkline cards, selected chart |
| Domain assessment | `facet.domainAssessments` | `from`, `to` | Domain matrix |
| Actor | top-level `actors` | `activeSpans`, `sampleSpans`, `status` | Actor cards, period samples and lineage |
| Actor relation | top-level `actorRelations` | `from`, `to`, `kind` | Status and lineage links on actor cards; Lineage tab on actor detail |
| Output / policy document | top-level `outputs` | `year`, `from`, `to` | Period output list and timeline |
| Institute | top-level `institutes` | `staffYear`, `staffBand` | Institutes directory table |
| Action | top-level `actions` | `from`, `to` | Action Guidance + Organization section and period block |

The China, United States and Japan technical facets also carry a top-level
`actions` directory. An action is a collective undertaking that pairs **guidance**
(policy, strategy, doctrine, rule, framework) with **organization** (program,
plan, initiative, project, charter, agenda, roadmap, schedule, workflow);
`operatedBy` lists the actor IDs that carry it. Actions are not actors and not
outputs. The temporal page renders the joint scheme as **Action Guidance + Organization**
and shows an action block in each period panel. The base technical and
scientific facet pages keep top-level **Facets / Actors / Compare** tabs; each
facet's detail tabs are **Overview**, **Actor**, **Action**, **Activity**,
**Domain** and **Indicator**. The **Activity** tab renders the **Technical
Element Production Activity Set** as a div-based diagram (no SVG) with the
Genesis, Diffusion and Metabole regimes, activity cards, outcomes and subtle
level tinting. Bars, the 0–10 scale, the actor-set-average note and **Expand**
live in a separate interaction-aids strip. References are a section inside
**Overview**, not a separate tab. Actions are not
a top-level library on the base pages. The Action tab renders a compact
polity-grouped timeline: period on the left, Title Case action title,
guidance/organization tags, a short description, and the polity and operators
below. Each action carries an explicit `polity`.

The China technical facet also carries a top-level `institutes` directory. These are
research-institute records under the `cas` and `china-academy-of-engineering-physics`
parent actors. Staff counts are shown only when published; otherwise the >50
band is an explicit inference from the academy-wide total. Institutes are not
actions and not outputs; they are a specialised actor directory.

Indicators live in both the technical and scientific facets. A stored indicator
carries `points`; a computed indicator carries a `computed` block with
`formula`, `inputs` and `operation`, and the page derives its points from the
stored series. The facet detail **Indicator** tab shows a KPI strip,
explicit/computed cards, a reference-year selector and a selected chart, plus
implicit counts derived from the facet data itself (research centres, actors,
active actors, actions, outputs, domains). The temporal page keeps the same
dashboard with a period-based reference year and marker.

Narrative lives in `facet.detail` (`formulation`, `limits`, `domainNote`,
`glance`, report title/subtitle) and facet metadata lives in `facet.profile`
(`status`, `coverage`, `updated`, `countryCode`). Sources, definitions,
references and see-also entries live at facet root.

The technical store owns the joint/shared entities, the outputs and the period
list for each country. The scientific store keeps scientific-only entities and
references the technical periodisation:

```json
"periodisationRef": "technical-facet-representation.json#us-technical-research"
```

## Countries

| Country | Range | Technical owner | Scientific lens |
| --- | --- | --- | --- |
| China | c. 2070 BCE–2026 (22 periods, era-grouped); 113 CAS + 8 CAEP institutes | `china-technical-research` | `china-scientific-research` |
| United States | 1600–2026 (9 periods) | `us-technical-research` | `us-scientific-research` |
| Japan | 1600–2026 (11 periods, era-grouped) | `japan-technical-research` | `japan-scientific-research` |

The Chinese view now starts at the traditional Xia date and runs through the
imperial, Republican and PRC periods. Ancient and imperial dates use
astronomical year numbering internally (1 BCE = 0), while labels keep the
historical `BCE`/`CE` form. The Chinese period tabs are grouped by era:
Ancient, Imperial, Late imperial, Republican and People's Republic.

The United States view includes the colonial and pre-founding period. Its
pre-1900 entries are historical estimates with explicit gaps, not a continuous
national R&D series.

The Japanese view runs from the Edo period through the 2026 strategic-technology
agenda. Its technical facet owns an 11-period list (1600–1867, 1868–1885,
1886–1911, 1912–1930, 1931–1945, 1946–1955, 1956–1973, 1974–1985, 1986–2000,
2001–2012, 2013–2026) and the scientific facet references it. It includes the
Central Aeronautical Research Institute and the Railway Technical Research
Institute, plus dead and merged predecessors (ISAS, NASDA, NAL, JAERI, JNC,
ETL, NRL, the Imperial University of Tokyo). Actor-to-actor evolution is stored
separately from the actors:

```json
"actorRelations": [
  {
    "id": "rel-jp-jnr-rtri",
    "country": "JP",
    "sourceActor": "japanese-national-railways-technical-research-institute",
    "targetActor": "railway-technical-research-institute",
    "kind": "succeeded-by",
    "from": 1987,
    "to": 1987,
    "facets": ["technical"],
    "note": "The JNR technical research organisation became RTRI on railway privatisation.",
    "sources": ["src-rtri-history"]
  }
]
```

Kinds are `succeeded-by`, `merged-into`, `split-from`, `parent-of`,
`renamed-to`, `spun-off-from`, `funded-by`, `operated-by`, `absorbed` and
`predecessor-of`. Actors carry `status` (`active`, `deceased`, `dissolved`, `merged`,
`renamed`, `succeeded`); non-active actors must have a closed active span. The
temporal page shows the status on the actor card and predecessor/successor
links; each base facet page adds a **Lineage** tab to actor detail.

The base **Actor** tab groups by `facet.detail.composition`, not by the
temporal actor `group`. Every temporal actor must therefore be listed once
under `universities`, `research-institutes`, `industry-partners`,
`government-programs`, `people` or `other`; otherwise it falls through to
**Other**. The Actor toolbar has search and an active/closed filter but no
section index. Section labels are singular and title case — `University`,
`Research Institute`, `Industry Center`, `Government Agency`, `Researcher` — and are
not uppercased. Actor cards show a `since <year>` tag for institutions and a
`born <year>` tag for people. The tag's `title` names the kind of year:
`Founded <year>` or `Born <year>`. Status is always visible as a chip
(`active`, `deceased 1981`, `dissolved 1945`, `merged 2003`, `renamed 2001`,
`succeeded 1987`).

The page root is a country chooser: no `country` query opens the chooser;
`?country=china`, `?country=US` or `?country=JP` opens that country's
representation. The chooser indexes every country in the two stores, not only
the three with temporal data; it has a country search and separates **Temporal views available** from
**Other countries** (which link to their technical/scientific facet pages). The
country view has a **Choose country** link back to the chooser.

## Shape

```json
"periods": [
  {
    "id": "1949-1957",
    "label": "1949–1957",
    "from": 1949,
    "to": 1957,
    "title": "Soviet-model foundation",
    "tagline": "Academy, plan, and 156 projects",
    "approach": "…",
    "sourceNote": "…"
  }
],

"stats": [
  {
    "id": "stat-public-rd-institutes-1",
    "series": "public-rd-institutes",
    "label": "Public R&D institutes",
    "display": "840",
    "from": 1949,
    "to": 1957,
    "year": 1955,
    "source": "src-chinese-embassy",
    "confidence": "official",
    "facets": ["technical"]
  }
],

"domainAssessments": [
  {
    "id": "dom-nuclear-space-technical-1949",
    "domain": "nuclear-space",
    "level": "emerging",
    "from": 1949,
    "to": 1957,
    "facets": ["technical"]
  }
],

"actors": [
  {
    "id": "cas",
    "name": "Chinese Academy of Sciences",
    "facets": ["technical", "scientific"],
    "activeSpans": [{"from": 1949, "to": null}],
    "sampleSpans": [{"from": 1949, "to": 1957, "facets": ["joint"]}],
    "group": "Institution builders",
    "kind": "institution"
  }
],

"outputs": [
  {
    "id": "1956-twelve-year-science-plan",
    "year": 1956,
    "from": 1949,
    "to": 1957,
    "title": "Twelve-Year Science Plan",
    "kind": "policy",
    "facets": ["joint"],
    "showInTimeline": true
  }
]
```

The page merges by facet:

- **Joint** → joint + technical + scientific entities
- **Technical** → joint + technical
- **Scientific** → joint + scientific

Period panels are computed by filtering stats, assessments, actors and outputs
against the period range. Nothing per-period is stored.

## Data rules

- **No new JSONs.** The two representation stores are the only data files.
- **No invented counts.** A numeric stat or indicator point carries a
  `source`; estimates set `estimate: true`; qualitative judgments set
  `confidence: "qualitative"`.
- **Gaps are explicit.** Use `display: "n.a."` plus `missingReason`, or the
  `unknown` domain level.
- **Dedupe where safe.** Identical stats with different period notes are merged
  into one time range; identical outputs and shared registries live once in the
  technical store. If a merge would change meaning, keep the records separate.
- **Actors are one registry.** `activeSpans` says when an actor existed;
  `sampleSpans` says when the actor is featured in a period panel. Both are
  time on the actor, not per-period blocks.
- **Period definitions only.** `facet.periods` carries the grouping scheme and
  narrative. It never carries stats, domains, actors or output lists.

## Adding a country

1. Add `periods` to the country's owning facet (or keep `periodisationRef` for a lens facet). Periods may use negative astronomical years for BCE; labels are historical. Add `era`/`eraLabel` to group long-run tabs.
2. Add time-tagged `stats`, `domainAssessments` and `indicators` to each facet.
3. Add `actors` with `activeSpans`/`sampleSpans` and `outputs` with
   `year`/`from`/`to`.
4. If a facet only contributes a lens, keep `periodisationRef` instead of a
   duplicate period list.
5. Run `make temporal-representation-check`.
6. Run the page with
   `technical-scientific-facet-temporal-representation.html?country=<code>&facet=joint`;
   `US` and `china` are the current country keys.

The page supports `?country=`, `?facet=joint|technical|scientific`,
`?period=YYYY-YYYY` and `?view=matrix`.
