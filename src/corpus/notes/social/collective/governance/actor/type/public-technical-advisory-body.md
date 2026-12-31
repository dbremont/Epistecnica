---
tags: [note, social, collective, actor, social-element, public-organization, council, technical-advisory]
qa:
  - A ministry can list fifty technical committees with seven hundred members. At what point does the advisory network become a substitute for deciding?
  - The Permanent Commission of the Navy Department had three members. The Ministry of Technology had fifty bodies. What does scale do to the quality of technical advice?
  - A technical advisory body has no executive power. What makes a minister take its advice when the operational bureau disagrees?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **A PTAB belongs to the `Public Organization` social element type, Kind of `Council`** — a collegial body of appointed members issuing advice and coordination without executive command. Its layer is **Ontic** where the committee, its members and its reports exist extra-mentally, and **Synontic** where its authority rests on the mandate and the standing of its members. Its facet is **technical and political**: it is constituted by public authority to bring domain technique into a decision.

  Readable secondarily as a **Government Policy Advisory Body** (it advises the executive), a **Scientific Council** (it applies scientific judgement) and a **Committee** (it prepares matters for a decision). Those are readings, not second roots; the tree below types it once as the technical advisory body it is.

  ### What is this social instance?

  > A committee or council attached to a ministry or agency, with a domain mandate and a technical membership. It reviews proposals, assesses technologies, recommends standards and tests, and reports. It does not run programmes, own facilities or allocate grants: its instrument is the opinion, the assessment and the recommendation.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one technical advisory body type, decomposed at middle depth — its warrant, its membership, its activity, its products and its relations. Particular committees are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names a function, a role, a product or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body | Public body giving technical advice in a domain. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Warrant | The instrument that constitutes the body and bounds it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Warrant `(→ Part)` Domain Mandate | The technical domain on which the body advises: a technology, a standard, a safety question, a sector. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Warrant `(→ Part)` Sponsoring Authority | The ministry, agency or service that appoints it and receives the advice. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Warrant `(→ Part)` Terms Of Reference | The scope, duration and reporting duty fixed by the instrument. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Membership | Grouping: who sits. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Membership `(→ Part)` Technical Expert | The engineer or scientist appointed for domain judgement. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Membership `(→ Part)` Industry Practitioner | The firm or association representative who knows the practice. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Membership `(→ Part)` Official | The ministry or service official who connects the body to the decision. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Membership `(→ Part)` Secretariat | The staff that prepares the agenda, evidence and drafts. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` `Activity` | Grouping: the work of the body. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` `Activity` `(→ Kind)` Technology Assessment | What a technology can do, at what cost, with what risk. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` `Activity` `(→ Kind)` Standards Review | Whether a standard or test method is adequate for the domain. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` `Activity` `(→ Kind)` Safety Assessment | The hazards, failure modes and controls of a technique or installation. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` `Activity` `(→ Kind)` Programme Review | The technical judgement of a proposed programme or project. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Product | Grouping: what the body issues. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Product `(→ Part)` Opinion | Formal technical advice on a question. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Product `(→ Part)` Assessment Report | The evidence and judgement behind the advice. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Product `(→ Part)` Standards Recommendation | A proposed standard, test method or specification. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Relation | Grouping: the ties that give the advice force and limits. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Relation `(→ Part)` Ministry | The receiving authority: adoption, rejection or silence. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Relation `(→ Part)` Operational Bureau | The delivery side whose programmes and standards the advice concerns. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Relation `(→ Part)` Industry | The firms whose practice the advice must be usable by. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Public Technical Advisory Body `(→ Part)` Relation `(→ Part)` Research Body | The laboratory or establishment that supplies the evidence. |
END
---

# Public Technical Advisory Body (PTAB)

> A **Public Technical Advisory Body** is a public body constituted to give **technical advice in a domain** — engineering, standards, measurement, safety, a sector technology — to a ministry, an agency or a service. Its members are technical experts and industry practitioners; its output is advice, assessment and standards recommendations; it holds no executive power, no laboratories and no grant budget.

> It is the state's **domain-expertise layer**: the committee that tells the ministry what the technology is, what the options are and what the consequences would be. It is not the policy advisory body (which advises on policy), not the scientific council (which brings scientific judgement to science policy), and not the research promotion organization (which makes research happen). It advises on technique.

## Formulation

(TBD)

## Forms

| Form | Mandate | Membership | Output | Example |
| --- | --- | --- | --- | --- |
| **Advisory committee** | Advise a ministry on one technology or sector | Experts, industry, officials | Opinions, assessments | Advisory Committee for Machine Tools and Numerical Control |
| **Technical committee** | Prepare technical standards and test methods | Technical specialists | Standards, test methods | Machine Tool Technical Committee |
| **Advisory council** | Advise on a broad technical field | Senior experts and officials | Council opinions | Advisory Council on Calibration and Measurement |
| **Steering committee** | Guide a laboratory or programme | Officials, scientists, users | Programme guidance | NPL Advisory Board |
| **Expert commission** | Assess a question and report | Appointed experts | Report, recommendations | Permanent Commission of the Navy Department |

## The 1969 Hansard case

> The clearest evidence of the form's scale is a single parliamentary answer. On 19 December 1969 the Minister of Technology, Tony Benn, listed the bodies on which his ministry mainly relied for advice: about **fifty advisory committees, councils and boards**, with a combined membership of nearly **700** people drawn from industry, science and technology.

| Group | Examples from the list |
| --- | --- |
| **Technology committees** | Advanced Computer Technology Project Advisory Committee; Advisory Committee for Chemicals and Process Engineering; Advisory Committee for Hovercraft; Advisory Committee for Machine Tools and Numerical Control; Advisory Committee for Mechanical Engineering; Advisory Committee for Shipbuilding and Shipping |
| **Measurement and standards** | Advisory Committee for Research on Measurements and Standards; Advisory Council on Calibration and Measurement; Metrication Board; Laboratory of the Government Chemist Steering Committee |
| **Research councils and boards** | Aeronautical Research Council; Electronics Research Council; National Physical Laboratory Advisory Board; National Engineering Laboratory Advisory Board; Hydraulics Research Station Steering Committee |
| **Sector and consumer councils** | National Advisory Council for the Motor Manufacturing Industry; Domestic Coal Consumers Council; Iron and Steel Consumers Council; Furniture Development Council |
| **Safety and health** | Explosives in Mines Committee; National Joint Pneumoconiosis Committee; Committee on Quality Assurance; Advisory Committee on Tip Safety |

> The list is the point: a technical ministry does not have one advisory body, it has a network — one per technology, one per measurement problem, one per sector — and the network is how the ministry knows what the technology is. It also shows the failure mode: fifty bodies is a large administrative surface, and advice proliferates more easily than it is used.

## The Permanent Commission case

> The earliest American form is smaller and sharper. In February 1863 Secretary of the Navy Gideon Welles appointed a three-member **Permanent Commission of the Navy Department** — Joseph Henry of the Smithsonian, Alexander Dallas Bache of the Coast Survey, and Charles Henry Davis — to advise on scientific matters and to examine and test new weapons and devices. It is the technical advisory body at its minimum: a handful of experts, a defined domain (naval technology), and a direct line to the deciding authority.

## Design

| Dimension | Question |
| --- | --- |
| **Mandate** | Is the body asked to assess, to recommend a standard, to certify, or to review a programme? |
| **Membership** | Are the members technical experts, industry practitioners, officials — and who appoints them? |
| **Permanence** | Standing committee, recurring body, or ad hoc commission? |
| **Reporting line** | Which official receives the advice, and is there a duty to answer it? |
| **Evidence** | Does the body have access to the laboratory, the data and the operational experience it needs? |
| **Transparency** | Are membership, minutes and advice published? |
| **Independence** | Can the body disagree with the ministry that appointed it and survive? |

## Risks

| Risk | What it looks like |
| --- | --- |
| **Advice without authority** | Reports are produced and not read; the decision was already taken. |
| **Capture** | The dominant firm or the sponsoring bureau sets the agenda. |
| **Proliferation** | One committee per question; the network grows faster than the decisions it serves. |
| **Technical drift** | The body outlives its technology and keeps advising on the old one. |
| **Secrecy** | Advice given in private cannot be challenged and cannot be used by outsiders. |

## Distinctions

| | **PTAB** | **Government Policy Advisory Body** | **Scientific Council** | **PTRPO** | **GIRE / RBPO** |
| --- | --- | --- | --- | --- | --- |
| **Advises on** | Technique in a domain | General policy | Scientific judgement and science policy | Research programme | — |
| **Executes** | No | No | No | Through others | Yes |
| **Facilities** | No | No | No | Usually none | Yes |
| **Output** | Technical opinion, assessment, standard | Policy advice | Scientific opinion | Programme, reports | Capability, mission |

## Reading

> The technical advisory body is the state's answer to a simple problem: the minister must decide about a technology he does not practise. The committee supplies the domain judgement, and its authority is the standing of its members plus the mandate to be heard.

> The form's strength is proximity: the experts are close to the decision, and the ministry can ask the question it actually has. Its weakness is the same proximity: the body can become the ministry's technical alibi, and the network of committees can substitute for a decision rather than inform it. The 1969 list is both the proof of the form's usefulness and the warning about its scale.

## References

- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) — the actor type this note belongs to
- [Government Policy Advisory Body](/view.html?p=notes/social/collective/governance/actor/type/government-policy-advisory-body.md) — the policy-advice sibling
- [Scientific Council](/view.html?p=notes/social/collective/governance/actor/type/scientific-council.md) — the scientific-judgement sibling
- [Public Technical Research Promotion Organization (PTRPO)](/view.html?p=notes/social/collective/governance/actor/type/public-technical-research-promotion-organization.md) — the research-promotion type
- [Government Industrial Research Establishment (GIRE)](/view.html?p=notes/social/collective/governance/actor/type/government-industrial-research-establishment.md) — the facilities-owning type
- [Research-Bearing Public Organization (RBPO)](/view.html?p=notes/social/collective/governance/actor/type/research-bearing-public-organization.md) — the mission type
- [Hansard, 19 December 1969 — “Subordinate Bodies”](https://hansard.parliament.uk/commons/1969-12-19/debates/cac02e91-e12d-4875-b351-2cde14528b98/SubordinateBodies) — the Ministry of Technology's list of advisory committees, councils and boards
- [Permanent Commission of the Navy Department](https://davidjkent-writer.com/2024/05/15/lincoln-and-the-permanent-commission-of-the-navy/) — the 1863 three-member board (Henry, Bache, Davis)
- Reingold, Nathan. 1958. “Science in the Civil War: The Permanent Commission of the Navy Department.” *Isis* 49(3), 307–318.
- Flanagan, K., Clarke, S., Agar, J., Edgerton, D., & Craig, C. 2019. *Lessons from the History of UK Science Policy*. London: British Academy / Department for Business, Energy and Industrial Strategy. [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10105737/1/Lessons-History-UK-science-policy.pdf)
- Dupree, A. Hunter. *Science in the Federal Government: A History of Policies and Activities*. Johns Hopkins University Press.
