---
tags: [note, social, collective, actor, social-element, public-organization, council, scientific-council, research]
qa:
 - Is a scientific council an advisory body or a funding body, and does the difference change its authority?
 - Who appoints the scientists, and how does the appointment rule shape the advice?
 - When scientific advice and political choice conflict, which body is accountable for the outcome?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Scientific Council belongs to the `Public Organization` social element type, Kind of `Council`** — a deliberative and advisory body of appointed members issuing opinions, coordination or oversight without executive command. Its layer is **Ontic** where the members, the secretariat, the meetings and the reports exist extra-mentally, and **Synontic** where its authority rests on the recognition of scientific standing and the mandate conferred. Its facet is **political first, research second**: it is constituted by public authority to bring scientific judgement into policy, not to produce research itself.

  Readable secondarily as a `Research Actor` where it allocates research resources or governs a research system — the funding-council form. That is a reading, not a second root; the tree below is typed once as the public organization it is.

  It is not an **Academy** — the academy is a self-governing learned society, its membership an honour, its authority collegial and independent of government appointment. Not a **Research Council** — the funding council is an arm's-length agency with a budget and grant programmes; the advisory council has no budget to allocate. Not a **Committee** — a committee is drawn from a parent assembly and reports into a decision that assembly will take; a scientific council is a standing advisory body appointed from outside the assembly. Not a **Ministry** — it holds no executive authority and no programme.

  ### What is this social instance?

  > A scientific council fixes *who advises on science and how*: the appointing authority and mandate, the appointed scientists and ex officio officials, the chair and secretariat, the plenary and working groups, the peer-review and priority-setting practices, the opinions and reports it issues, and the relations to government, academies and agencies.

  > Its mandate is the whole constitution of the body. A council asked to set research priorities, a council asked to assess scientific quality, a council asked to advise on ethics, and a council asked to allocate grants are different institutions with the same name; the first three advise, the fourth decides.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one scientific-council type, decomposed at middle depth — its warrant, membership, activity, products, relations and the forms the council takes. Particular councils are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names a kind, a part, a role, an activity, a product or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council | Collegial body of appointed scientists advising public authority on scientific matters. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Warrant | The instrument that constitutes the council and bounds it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Warrant `(→ Part)` Mandate | The subject on which the council is asked to advise: priorities, quality, ethics, evidence, or resource allocation. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Warrant `(→ Part)` Appointing Authority | The government, minister, academy or peer body that appoints the members and receives the advice. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Warrant `(→ Part)` Terms Of Reference | The scope, duration and reporting obligations of the council. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Membership | Grouping: who sits. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Membership `(→ Part)` Appointed Scientist | The scientist appointed for disciplinary standing and judgement. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Membership `(→ Part)` Ex Officio Official | The official who sits by office, connecting the council to the administration. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Membership `(→ Part)` Chair | The member who convenes, frames the agenda and speaks for the council. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Membership `(→ Part)` Secretariat | The staff that prepares the agenda, evidence and drafts. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` | Grouping: the work of the council. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` `(→ Kind)` Plenary Deliberation | The full council's discussion and decision on its advice. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` `(→ Kind)` Working Group | A smaller group preparing a question for the plenary. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` `(→ Kind)` Priority Setting | The ranking of research fields, questions or infrastructure. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` `(→ Kind)` Peer Review | The assessment of scientific quality and proposals. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` `Activity` `(→ Kind)` Advice Drafting | The conversion of deliberation into an opinion or report. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Product | Grouping: what the council issues. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Product `(→ Part)` Opinion | Formal advice on a question, with reasons. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Product `(→ Part)` Priority Report | A ranked agenda for research or infrastructure. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Product `(→ Part)` Evaluation Report | An assessment of scientific quality or programme performance. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Product `(→ Part)` Funding Decision | The allocation of research resources, where the council is also a funding body. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Relation | Grouping: the ties that give the advice force and limits. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Relation `(→ Part)` Government | The receiving authority: adoption, rejection or silence. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Relation `(→ Part)` Academy | The learned societies whose standing overlaps and sometimes competes with the council's. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Relation `(→ Part)` Agency | The ministries and agencies that use the advice or run the programmes. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Council `(→ Kind)` Scientific Council `(→ Part)` Relation `(→ Part)` International Body | The cross-border scientific and policy bodies that set standards or compare practice. |
END
---

# Scientific Council

> A **Scientific Council** is a collegial body of appointed scientists that advises public authority on scientific matters — research priorities, scientific quality, ethics, or the use of evidence — and, in some constitutions, allocates research resources. It is a `Council` kind of [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md): deliberative and advisory, appointed rather than elected, issuing opinions and oversight without executive command.

> It is not an academy, a research council or a ministry. The **academy** is a self-governing learned society whose membership is a mark of standing; the **research council** is a funding agency that allocates grants; the **ministry** holds executive authority. The scientific council advises, and its authority is epistemic — it persuades the body that appointed it.

## Formulation

(TBD)

## Forms

| Form | Mandate | Output | Example |
|---|---|---|---|
| **Advisory scientific council** | Advise government on science policy, priorities and evidence | Opinions, reports | Ministerial science councils |
| **Governing scientific council** | Set the scientific strategy of a research body and appoint its panels | Strategy, appointments, evaluations | [ERC Scientific Council](https://erc.europa.eu/about-erc/erc-president-scientific-council) |
| **Research funding council** | Allocate grants and manage research programmes | Funding decisions, programme strategy | [Research Council of Finland](https://www.aka.fi/en/) · [NWO](https://www.nwo.nl/en) |
| **Ethics council** | Advise on research ethics and scientific conduct | Guidelines, opinions | National research-ethics councils |
| **Strategic scientific council** | Set long-term research and innovation priorities | Foresight, strategy | National science and innovation councils |
| **Scientific advisory committee** | Advise a specific agency or programme on a bounded question | Report, recommendations | Agency advisory committees |

> The **academy** and the **research council** are the nearest neighbours. The academy is a self-governing learned society; its authority is independent and honorific. The research council is a funding agency; its authority is budgetary. The scientific council is appointed to advise or govern, and its authority is the standing of its members plus the mandate it was given.

## Reading

The scientific council is a **boundary organisation** between science and politics. It exists because the state needs scientific judgement that it cannot produce in-house and cannot simply buy, and because the scientific community needs a channel into decisions it does not control. Its advice is authoritative without being binding: it persuades the body that appointed it, and it can be ignored.

Design variables decide what kind of boundary it is:

- **Composition.** Disciplinary balance, gender, geography, early-career representation, and the mix of scientists and officials. A council of the same four disciplines will give the same four answers.
- **Appointment.** Government appointment ties the council to the executive; peer nomination ties it to the scientific community; a mixed rule trades legitimacy against independence.
- **Mandate.** Advisory, funding, ethics or strategy. The mandate fixes whether the council produces opinions or allocations, and therefore whether its authority is epistemic or budgetary.
- **Transparency.** Published agendas, evidence and opinions make the advice contestable; confidential advice protects candour and weakens accountability.
- **Conflict of interest.** Members who are also grant-holders, institution heads or company advisers sit in judgement on their own field. Declarations and recusal are the minimum.
- **Rotation.** Fixed terms and renewal limits prevent entrenchment and refresh the disciplinary base.
- **Secretariat.** A council without analytical capacity depends on the ministry it advises for its own evidence.

The recurring risks are the mirror of those variables: **politicisation** (the council becomes a legitimacy device for decisions already taken), **capture** (a discipline or institution dominates), **tokenism** (the advice is heard and not used), **groupthink** (the council converges on the consensus of its own membership), and **the accountability gap** (appointed experts bear no electoral consequence for the advice they give).

The distinction that matters most is between the **advisory** and the **funding** council. The first produces legitimacy; the second produces allocation. A body that does both — advises on priorities and then funds them — concentrates authority that is usually kept apart.

## References

- [ERC President and Scientific Council](https://erc.europa.eu/about-erc/erc-president-scientific-council) — the European Research Council's governing scientific council.
- [Research Council of Finland](https://www.aka.fi/en/) · [Dutch Research Council (NWO)](https://www.nwo.nl/en) — the funding-council neighbours.
- [INGSA — International Network for Governmental Science Advice](https://ingsa.org/) — the practice network for science advice.
- OECD. (2015). *Scientific advice for policy making: The role and responsibility of expert bodies and individual scientists.* OECD Science, Technology and Industry Policy Papers No. 21. [DOI](https://doi.org/10.1787/5js33l1jcpwb-en)
- Guston, D. H. (2001). Boundary organizations in environmental policy and science: An introduction. *Science, Technology, & Human Values*, 26(4), 399–408.
- Jasanoff, S. (1990). *The fifth branch: Science advisers as policymakers.* Harvard University Press.
- Pielke, R. A. (2007). *The honest broker: Making sense of science in policy and politics.* Cambridge University Press.
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) — the public-actor shelf this type belongs to.
- [Research Actor](/view.html?p=notes/social/actor/research.md) — the research-actor reading of the funding-council form.
- [Policy Institute](/view.html?p=notes/social/actor/policy-institute.md) — the research-advice organisation next to the council.
- [Public Inquiry](/view.html?p=notes/social/collective/governance/actor/type/public-inquiry.md) — the temporary advice body; the council is the standing one.
- [Public Technical Research Promotion Organization (PTRPO)](/view.html?p=notes/social/collective/governance/actor/type/public-technical-research-promotion-organization.md) — the promotion type: programme, commission, assessment and publication without owning the laboratories
- [Public Technical Advisory Body (PTAB)](/view.html?p=notes/social/collective/governance/actor/type/public-technical-advisory-body.md) — the technical-advice type: domain judgement without executive power
