---
tags: [note, social, collective, actor, social-element, public-organization, legislature, assembly, governance]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Legislature belongs to the `Public Organization` social element type (Collective / Organization branch), Kind of `Legislature`** — an organization wielding delegated public authority under law, whose specific warrant is the enactment of binding rules for a polity.

  It is not a `Polity` — the political community whose authority the assembly exercises, not the assembly itself; not `Government` — the executive organ, which in parliamentary systems arises *from* the legislature and in presidential ones is separately constituted, so the two must not be collapsed; not a `Council` or a `Commission` — bodies appointed to advise, coordinate, investigate, or regulate without the power to enact; and not a `Party` — the electoral organization that fields candidates into it.

  Readable secondarily as a `Deliberative Agency` — the assembly is the structured capacity in which a polity weighs alternatives and commits to a course, and that is the right reading of what it does — and, for an assembly of estates, as a `Collegial Body` of orders rather than of persons. Those readings are prose, not second roots.

  The type is also not uniform in structure: a **unicameral** and a **bicameral** legislature are the same kind under two compositions, and the difference (a second chamber that revises, or that represents territories, or that blocks) changes procedure without changing what the organization is.

  ### What is this social instance?

  > The assembly at work. A constitutional or statutory warrant fixes that this body, and no other, may make law; an electoral mandate seats its members for a term and grants them immunity in the exercise of the office; a presiding officer and a business committee order its time; standing committees hold the domain jurisdictions in which most of the actual drafting, evidence-taking, and amendment happens; procedure — agenda, debate, quorum, vote — converts argument into decision; and the products are the statute, the appropriation, the ratification, and the confirmation, alongside the less visible output of oversight: the question, the inquiry, the audit, the confidence vote.
  >
  > The anatomy has to carry the two things a legislature is often confused about. It is a **place of speech**, and the record of that speech is an institution of its own — the official record, the library, and the research service that let a member speak with something behind the speech. And it is a **place of numbers**: the budget and the tax schedule are legislative products, which is why the finance and revenue committees of a legislature carry weight out of proportion to their membership.
  >
  > Lineage: the assembly of estates, where orders deliberate and vote as orders → the representative assembly, where districts and populations are represented by number → the committee-centric legislature, in which the chamber ratifies what its committees have already settled → and, in the other direction, the delegating legislature, which transfers rule-making to executives and agencies and keeps only the frame. The direction of travel is not one-way, and the committee-centred form is what makes a modern assembly able to legislate at all.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one legislature family, decomposed at middle depth — the kind, its composition, its anatomy, its products, and the structures it has taken. Committees are expanded at [Committee](/view.html?p=notes/social/actor/committee.md), not duplicated here.
  >
  > Stopping rule: a row is terminal when it names a legislative kind, an organ, a role, a procedure, a product, or a support structure.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Public Organization `(→ Kind)` Legislature | Assembly of a polity that deliberates and enacts binding rules and holds the executive to account. |
  | Public Organization `(→ Kind)` Legislature `(→ Kind)` Unicameral Legislature | Single-chamber assembly, in which the whole legislative power sits in one room. |
  | Public Organization `(→ Kind)` Legislature `(→ Kind)` Bicameral Legislature | Two-chamber assembly, in which a second chamber revises, represents territory, or checks the first. |
  | Public Organization `(→ Kind)` Legislature `(→ Kind)` Bicameral Legislature `(→ Part)` Lower Chamber | The chamber of direct representation, usually holding the initiating power and the confidence relation to the executive. |
  | Public Organization `(→ Kind)` Legislature `(→ Kind)` Bicameral Legislature `(→ Part)` Upper Chamber | The revising or territorial chamber, with a narrower mandate and a longer or differently constituted term. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Warrant | The authority that makes the assembly the law-maker. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Warrant `(→ Part)` Constitutional Basis | The constitutional or statutory provision vesting legislative power in the assembly, and its limits. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Warrant `(→ Part)` Electoral Mandate | The election through which members are seated, and the term for which they hold the seat. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Membership | Who sits, and on what title. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Membership `(→ Part)` Representative | The member: a person holding a seat, a vote, and the freedom of the chamber's speech. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Membership `(→ Part)` Constituency | The district or list through which a seat is allocated, and the relation between member and represented. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Membership `(→ Part)` Parliamentary Immunity | The protection of members from suit or arrest for what they say and do in the exercise of the office. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Leadership | The offices that order the assembly's time and speak for it. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Leadership `(→ Part)` Presiding Officer | Speaker, president, or chair: the member who convenes, rules on procedure, and speaks for the chamber. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Leadership `(→ Part)` Business Committee | The body that fixes the agenda and the order of business, and so controls what can be decided. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Committee System | Grouping: the bodies through which the chamber prepares what it decides; each is a [Committee](/view.html?p=notes/social/actor/committee.md). |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Committee System `(→ Part)` Standing Committee | Permanent committee holding a domain jurisdiction for the life of the assembly. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Committee System `(→ Part)` Select Committee | Committee constituted for a defined inquiry or matter, reporting and then ceasing. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Committee System `(→ Part)` Committee Of The Whole | The chamber sitting as its own committee, under relaxed procedure, to consider a text in detail. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Procedure | The rules that turn argument into decision. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Procedure `(→ Part)` Agenda | The order of business, and the rules by which items enter and leave it. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Procedure `(→ Part)` Debate | The forms of speech — reading, amendment, reply, closure — through which a text is contested. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Procedure `(→ Part)` Quorum And Vote | The rules fixing how many must be present and how many must agree for a decision to bind. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Product | What the assembly issues. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Product `(→ Part)` Statute | The enacted rule, and the form through which it becomes binding. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Product `(→ Part)` Appropriation | The budget and the tax schedule, which are legislative acts and not administrative ones. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Product `(→ Part)` Ratification | The approval of treaties and other acts concluded elsewhere but binding only on approval. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Product `(→ Part)` Confirmation | The approval of appointments to offices the executive proposes. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Oversight | The work of constraining the executive without legislating. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Oversight `(→ Part)` Question | The formal demand that a minister account for the conduct of the administration. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Oversight `(→ Part)` Inquiry | The investigation of a matter, by committee, with the power to call evidence. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Oversight `(→ Part)` Confidence Vote | The motion on which a parliamentary executive stands or falls. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Support | The apparatus that lets the assembly work. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Support `(→ Part)` Clerk And Secretariat | The permanent staff who keep procedure, records, and the institution's continuity across members. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Support `(→ Part)` Research Service | The in-house analytical capacity supplying members with evidence independent of the executive. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Support `(→ Part)` Official Record | The published verbatim record of proceedings, which makes the deliberation citable and accountable. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Composite Structure | The forms the assembly has taken. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Composite Structure `(→ Kind)` Assembly Of Estates | The pre-representative form: orders of the realm deliberating and voting as orders. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Composite Structure `(→ Kind)` Representative Assembly | The form in which seats are allocated to districts or populations and votes are counted per member. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Composite Structure `(→ Kind)` Committee-Centric Legislature | The form in which the chamber ratifies the settled output of its committees, and the committees hold the real drafting power. |
  | Public Organization `(→ Kind)` Legislature `(→ Part)` Composite Structure `(→ Kind)` Delegating Legislature | The form in which rule-making is transferred to executives and agencies and the chamber keeps only the frame and the veto. |
END
---

# Legislature

> A **Legislature** is the assembly through which a polity deliberates and enacts the binding rules it will live under: the public organization whose warrant is election rather than appointment or inheritance, whose procedure *is* the making of law, and whose votes fix the budget, authorize taxation, ratify treaties, confirm officers, and hold the executive to account. It is the organ in which a political community's authority is exercised as deliberation and decision rather than as command.

## Formulation

(TBD)

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) (note schema, layer test, decomposition contract)
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) (the genus whose kind this is)
- [Committee](/view.html?p=notes/social/actor/committee.md) (the body through which the assembly prepares what it decides)
- [Government](/view.html?p=notes/social/collective/governance/actor/type/government.md) (the executive organ the assembly constitutes or constrains)
- [Rule](/view.html?p=notes/social/dynamic/action/guidance/rule.md) (the normative form a statute carries)
- [Charter](/view.html?p=notes/social/dynamic/action/organization/charter.md) (the instrument through which a legislature's own warrant is conferred)
- [Social Role](/view.html?p=notes/social/synontic/role.md) (the representative, presiding officer, and member roles)
- [Representative](/view.html?p=notes/social/collective/governance/actor/representative.md) (the representative figures and their administrative loads)
- [Board](/view.html?p=notes/social/actor/board.md) (the collegial-body contrast: governance of an organization, not rule-making for a polity)
