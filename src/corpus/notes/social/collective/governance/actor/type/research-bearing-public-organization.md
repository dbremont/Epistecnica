---
tags: [note, social, collective, actor, social-element, public-organization, research, science-policy]
qa:
  - A department bears a research function because its mission needs knowledge. What stops the research from becoming a justification for the mission rather than a check on it?
  - USDA was founded to acquire and disseminate useful agricultural information. Is dissemination part of research, or a separate mission function that research serves?
  - The National Academy of Sciences advises government without being part of it. Which problems are better served by an embedded research function, and which by an independent academy?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **A Research-Bearing Public Organization belongs to the `Public Organization` social element type** — a public body wielding delegated authority for a defined mission. Its Kind depends on the body: a **`Ministry`** where it is a department (USDA, USGS, the Bureau of Mines), a **`Public Agency`** where it is an arm's-length establishment (NBS/NIST, NACA). What defines the type is not the Kind but the **constitutional position of research**: it is a first-class function of the mission, not a separate institute and not a staff service.

  Its layer is **Ontic** where the department, its laboratories, field stations and publications exist extra-mentally, and **Synontic** where its authority rests on the statutory mission and the standing of its scientific work. Its facet is **political, technical and epistemic at once**: the state constitutes it to deliver a mission, and the mission is delivered through knowledge.

  Readable secondarily as a **Research Organization** or a **Policy Research Organization**, and as an **Implementation Organization** where the mission is delivered. Those are readings, not second roots; the tree below types it once as the public organization it is.

  ### What is this social instance?

  > A department or agency with a dual constitution: the **mission** (a sector, a territory, a standard, a resource) and the **knowledge function** that the mission requires — survey, measurement, experiment, testing, investigation, classification and dissemination. The research function has its own staff, facilities and publications; it reports into the same mandate as the operational side; and its results are used by the operational side, the industry and the public.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one research-bearing public organization type, decomposed at middle depth — its warrant, its mission and research functions, its organization and its relations. Particular departments are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names a function, an organizational part, a product or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization | Public organization whose mission carries research as a first-class function. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Warrant | The instrument that constitutes the organization and binds research to the mission. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Warrant `(→ Part)` Mission Mandate | The operational purpose: agriculture, geology, standards, mines, aeronautics. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Warrant `(→ Part)` Research Mandate | The statutory charge to investigate, measure, test, classify or experiment as a means of the mission. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Warrant `(→ Part)` Reporting Line | The minister or office to which the organization answers. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Mission Function | Grouping: the operational work the research serves. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Mission Function `(→ Part)` Regulation | Rules, standards and enforcement in the mission domain. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Mission Function `(→ Part)` Service Delivery | Surveys, maps, forecasts, extension and public services. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Mission Function `(→ Part)` Resource Administration | Management of lands, minerals, waters or other mission resources. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Research Function | Grouping: the knowledge work that the mission requires. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Research Function `(→ Part)` Investigation | Systematic inquiry into the mission's problems. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Research Function `(→ Part)` Measurement And Standards | Metrology, testing and the standards the mission depends on. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Research Function `(→ Part)` Classification And Survey | Mapping, classification and the systematic description of the mission's territory or resources. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Research Function `(→ Part)` Dissemination | Publication, extension and the transfer of results to users. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Organization | Grouping: how the dual function is structured. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Organization `(→ Part)` Research Division | The bureau, service or laboratory that carries the research function. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Organization `(→ Part)` Field Station | The dispersed facilities where the mission's conditions are observed. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Organization `(→ Part)` Operational Bureau | The delivery side the research advises and supplies. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Relation | Grouping: the ties that make the knowledge usable. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Relation `(→ Part)` Industry | The firms and producers the mission regulates, serves and supplies with knowledge. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Relation `(→ Part)` University | The academic partners and the training ground for the research staff. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Relation `(→ Part)` Government | The executive, the legislature and the other departments that use the results. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Research-Bearing Public Organization `(→ Part)` Relation `(→ Part)` Public | The farmers, miners, consumers and citizens the mission ultimately serves. |
END
---

# Research-Bearing Public Organization (RBPO)

> A **Research-Bearing Public Organization** is a public organization whose primary mandate is an operational mission — agriculture, geology, standards, mines, aeronautics — and which carries **research as a first-class function** of that mandate. It does not exist to do research; it does research because the mission cannot be delivered without it.

> Also called a **mission-oriented government research organization** (MOGRO). The research is funded from the mission, organized around the mission's problems, and transferred into the mission's operations. That is what makes it different from a research institute: the institute's mandate *is* research; the RBPO's mandate is the mission, and research is one of the means.

## Formulation

(TBD)

## The principle

> The organization is constituted for a mission, and the mission cannot be delivered without knowledge that the market will not produce at the required scale, in the required form, or with the required publicness. So the state builds the knowledge function **into the mission organization** rather than buying it from a university or a contractor.

| Step | What it means | Example |
| --- | --- | --- |
| **Mission first** | The mandate is operational; research is instrumental | USDA is an agriculture department, not a research council |
| **Research as a line function** | The research has its own staff, budget and facilities, and reports into the mission | USGS's geology and mapping divisions |
| **Mission sets the agenda** | The questions come from the mission's problems | Bureau of Mines studies mining safety because mines are the mission |
| **Results return to the mission** | The research feeds regulation, service, standards and operations | NBS measures what industry and the state must agree on |
| **Dissemination is part of the function** | The knowledge must reach the users, not only the archive | USDA's extension and publications |

## The US cases

| Institution | Established | Original research mandate / institutional rationale |
| --- | ---: | --- |
| **Department of Agriculture (USDA)** | 1862 | Acquire and disseminate useful agricultural information through books, correspondence and practical and scientific experiments. |
| **National Academy of Sciences (NAS)** | 1863 | Investigate, examine, experiment and report on scientific or technical questions submitted by government departments. |
| **US Geological Survey (USGS)** | 1879 | Classify public lands and examine geological structures, mineral resources and national territory. |
| **National Bureau of Standards (NBS)** | 1901 | Solve problems arising in connection with standards, including scientific and technical measurement problems. |
| **Bureau of Mines** | 1910 | Conduct investigations to improve mining methods, safety, health and economic efficiency. |
| **National Advisory Committee for Aeronautics (NACA)** | 1915 | Supervise and direct the scientific study of aeronautical problems. |

## The NAS caveat

> The National Academy of Sciences is in the table but not in the type. It is a **chartered independent academy** — a private, self-governing body created by Congress to advise the government, not a department that delivers a mission. It is the contrast case: the state can either **embed** the knowledge function in the mission organization (USDA, USGS, NBS, Bureau of Mines, NACA) or **procure** it from an independent body (NAS). Both are public knowledge arrangements; only the first is a research-bearing public organization.

## Why research is first-class

> Four properties make the research function constitutive rather than decorative.

1. **The mission needs measurement.** A department that classifies land, sets a standard, inspects a mine or certifies an aircraft cannot act without its own measurement and testing.
2. **The knowledge is public.** The market underproduces surveys, maps, standards and safety science because the benefits are diffuse and the data are a public good.
3. **The mission needs the capability in-house.** Contracting every investigation would leave the department unable to specify, judge or use the work.
4. **The research and the operations learn from each other.** The field staff see the problems; the researchers explain them; the operational side applies the answer. The loop is the point.

## The risks

| Risk | What it looks like |
| --- | --- |
| **Mission capture** | The research agenda becomes whatever the operational bureau needs to justify a decision already taken. |
| **Short-termism** | The research budget is raided for delivery; the long-horizon work disappears first. |
| **Political direction** | A finding that contradicts the minister's policy is delayed, softened or buried. |
| **Weak peer review** | The internal science is judged by the same hierarchy that commissioned it. |
| **Dissemination failure** | The results are published in a form the users cannot use, and the mission never learns. |
| **Drift** | The organization becomes a research institute with a regulatory appendix, or a regulator with a research appendix, and loses the integration that justified it. |

## Relation to the GIRE

| | **Research-Bearing Public Organization** | **Government Industrial Research Establishment (GIRE)** |
| --- | --- | --- |
| **Mandate** | An operational mission | National capability in a strategic technical domain |
| **Research** | A first-class *function* of the mission | The *whole* mandate |
| **Typical body** | Department or agency with a research division | Public agency or establishment |
| **Test** | Does the research serve the mission? | Does the establishment hold the capability? |
| **Example** | USDA, USGS, NBS, Bureau of Mines, NACA | RAE, NACA-as-establishment, TsAGI, ONERA, DLR |

> NACA sits in both tables, and that is the honest boundary case: it was constituted to study aeronautical problems (research) for a national mission (aeronautics), and it grew into the establishment that held the capability. The type is a matter of which function is constitutive, and at NACA the two converged.

## Reading

> The RBPO is the American answer to a nineteenth-century problem. The state needed knowledge — about farms, lands, minerals, standards, flight — that no university, firm or academy would produce in the form and at the scale the mission required. The solution was not to create a ministry of science; it was to build the knowledge function into the department that needed it.

> That choice has consequences. It ties research to use, which is its strength, and it ties research to the mission's politics, which is its weakness. The establishments that lasted are those that kept a recognizable scientific standard alongside the operational mandate; the ones that lost it became either service bureaus or captive laboratories.

## References

- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) — the actor type this note belongs to
- [Government Industrial Research Establishment (GIRE)](/view.html?p=notes/social/collective/governance/actor/type/government-industrial-research-establishment.md) — the research-first establishment type
- [Government Policy Advisory Body](/view.html?p=notes/social/collective/governance/actor/type/government-policy-advisory-body.md) — the advisory body type
- [Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md) — the discipline USDA's research served
- [USDA](https://www.usda.gov/)
- [USGS](https://www.usgs.gov/)
- [NIST — history of the National Bureau of Standards](https://www.nist.gov/history)
- [National Academy of Sciences](https://www.nasonline.org/)
- [NASA — the NACA heritage](https://www.nasa.gov/history/naca/)
- [Bureau of Mines — records](https://www.archives.gov/)
- Dupree, A. Hunter. *Science in the Federal Government: A History of Policies and Activities*. Johns Hopkins University Press.
- Aberg, J. *Science in the Federal Government*; and the agency histories above.
- [Public Technical Research Promotion Organization (PTRPO)](/view.html?p=notes/social/collective/governance/actor/type/public-technical-research-promotion-organization.md) — the promotion type: programme, commission, assessment and publication without owning the laboratories
