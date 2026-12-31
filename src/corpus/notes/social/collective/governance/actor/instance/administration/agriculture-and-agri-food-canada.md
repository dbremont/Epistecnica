---
tags: [note, social, actor, ministry, agriculture, canada]
qa:
  - AAFC combines policy, delivery, science and inspection in one department. Which of those functions would be better at arm's length?
  - The research centres sit inside a policy ministry. Does that make the science more relevant or less independent?
  - CFIA inspects and AAFC promotes. Is the split between promotion and enforcement clean enough?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Agriculture and Agri-Food Canada belongs to the `Public Organization` social element type, Kind of `Ministry`** — the central department of state directing a policy domain, holding the budget vote and answering to the executive. Its layer is **Ontic** where the department, its staff and its research centres exist extra-mentally, and **Synontic** where its authority rests on the statute and the minister's mandate. Its facet is **political and administrative**, with agriculture and agri-food as the policy domain.

  Readable secondarily as a **research organization** through its research branch, and as a **programme delivery organization** through its cost-shared programmes with the provinces. Those are readings, not second roots; the tree below types the body once as the ministry it is.

  It is not the **Canadian Food Inspection Agency** — the CFIA is a separate agency that reports to the same minister and does the inspection and enforcement. Not a **Crown corporation** such as Farm Credit Canada — those are arm's-length lenders, not departments. Not the **industry** — the producers, processors and associations are private actors the department serves and regulates.

  ### What is this social instance?

  > A federal department with a wide portfolio: the minister's policy advice; the programme suite that transfers money to farmers and processors; the market and trade analysis that supports negotiation and export; the research centres that produce the science; and the relations with the provinces, the industry and the international bodies. The department is the sector's counterpart inside the federal state.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one department, decomposed at shallow depth — its mandate, its branches, its portfolio, and the relations that give it force.
  >
  > Stopping rule: a row is terminal when it names a branch, a programme class, a function or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada | The federal department directing the agriculture and agri-food policy domain. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Part)` Policy Branch | The minister's advice: strategy, regulation design, trade positions and intergovernmental relations. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Part)` Programmes Branch | The transfer suite: income support, insurance, investment and cost-shared programmes with the provinces. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Part)` Research Branch | The network of research and development centres: crop, livestock, soil, agri-environmental and food science. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Part)` Market and Trade Branch | Market information, sector analysis and the analytical support for trade negotiations. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Relation)` Minister | The political head who answers for the department in Parliament. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Relation)` Provincial Governments | The cost-shared programme counterparts and the owners of much of the delivery. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Relation)` Industry | The producers, processors and associations the department serves and consults. |
  | `Public Organization` `(→ Kind)` `Ministry` `(→ Instance)` Agriculture and Agri-Food Canada `(→ Relation)` Canadian Food Inspection Agency | The separate agency that inspects and enforces under the same minister. |
END
---

# Agriculture and Agri-Food Canada

> **Agriculture and Agri-Food Canada** (AAFC; French: *Agriculture et Agroalimentaire Canada*) is the federal department of the Government of Canada responsible for agriculture and agri-food: policy, programmes, market and trade analysis, and a national network of research centres. It is a **sectoral ministry** — a department that combines policy, delivery, science and regulation in one organisation — which is why it does not fit a single actor kind.

> It is not a research institute. Its research centres are a **branch** of the department, and the whole department is the policy actor: it advises the minister, designs the programmes, transfers the money and represents the sector in trade negotiations. Reading it as a research actor captures the branch and loses the ministry.

## Formulation

(TBD)

## Identity

| Item | Detail |
| --- | --- |
| **Legal form** | Federal department of the Government of Canada |
| **Minister** | Minister of Agriculture and Agri-Food |
| **Headquarters** | Ottawa, Ontario |
| **Origin** | Department of Agriculture, 1868; renamed Agriculture and Agri-Food Canada in 1994 |
| **Portfolio** | Policy, programmes, research, market and trade analysis |
| **Research network** | Research and development centres across the provinces, from the Atlantic to the Pacific |
| **Related bodies** | Canadian Food Inspection Agency (inspection, separate agency); Farm Credit Canada (Crown lender) |

## What it does

| Function | Content |
| --- | --- |
| **Policy** | Strategy, regulation design, trade positions, federal–provincial agreements |
| **Programmes** | Income support, insurance, investment and cost-shared programmes with the provinces |
| **Research** | Crop and livestock science, soil health, agri-environmental science, food science |
| **Market and trade** | Market information, sector analysis, support for trade negotiations and export |
| **Relations** | Provinces, industry associations, international bodies |

## The research branch

> The research centres are the reason the note was filed as a research institute. They are a real and large part of the department — Ottawa's Central Experimental Farm dates from 1886 — and they produce the agronomic and food science the sector uses. But they are a **branch**, funded and directed inside a policy ministry.

> That placement is the design question the note records: a research branch inside a promotion ministry is close to the sector's problems and close to the minister's priorities; it is also less independent than a research council. The corpus's [agricultural science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md) note keeps the epistemic side separate, and the [agricultural research organisations](/view.html?p=notes/technica/agrotecnica/agrotecnica.md#sec-research-organisations) register lists AAFC among the public research providers.

## Reading

> Three things follow from the type.
>
> **The department is a portfolio, not a function.** Policy, programmes, research and trade analysis sit in one organisation, which is efficient for the minister and confusing for anyone who wants to type the actor. The correct type is the ministry; the branches are parts.
>
> **The research is close to the policy.** AAFC's science is commissioned and used by the same department that promotes the sector. That is a strength for relevance and a weakness for independence — the trade-off every sectoral ministry with a research branch carries.
>
> **Inspection was separated for a reason.** The CFIA was split out in 1997 so that enforcement would not sit inside the promotion department. The split is the acknowledgement that the catch-all department had become too broad.

## References

- [Agriculture and Agri-Food Canada](https://agriculture.canada.ca/en)
- [Canadian Food Inspection Agency](https://inspection.canada.ca/en)
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) — the actor type this note belongs to
- [Agricultural Research Organisations](/view.html?p=notes/technica/agrotecnica/agrotecnica.md#sec-research-organisations) — the register of public research providers
- [Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md) — the discipline the research branch practises
- [Canada](/view.html?p=notes/social/collective/polity/instance/can/canada.md) — the polity
