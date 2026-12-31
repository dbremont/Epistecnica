---
tags: [note, social, collective, actor, social-element, committee, public-organization, legislature, governance]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Committee belongs to the `Public Organization` social element type (Collective / Organization branch), Kind of `Committee`** — an organization wielding delegated public authority under law, whose specific warrant is a reference from a parent assembly and whose product is a recommendation back to it.

  It is not a `Council` — appointed from outside to advise or coordinate, whereas a committee is drawn *from* its parent and holds a defined slice of the parent's business; not a `Commission` — constituted to investigate or regulate with its own standing powers; not a `Task Group` — which dissolves on delivery, whereas a committee's standing form persists across sessions and outlives its members; not a `Board` — which decides an organization's direction rather than preparing a matter for someone else's decision. [Board](/view.html?p=notes/social/actor/board.md) already carries this contrast from the other side, and this note gives the category it names its own decomposition.

  Readable secondarily as an `Agency` of its parent — the structured capacity through which the chamber weighs a matter before committing to it — and, when it takes evidence, as a `Forum` in which the administration, industry, and the public are made to appear and account. Those readings are prose, not second roots.

  The kind is not one thing: **standing**, **select**, **joint**, **conference**, and **ad hoc** committees differ in how they are warranted, how long they live, and whether their members come from one chamber or several — differences that change the body's behaviour without changing what it is.

  ### What is this social instance?

  > The body at work. A standing order or a term of reference constitutes it and fixes its jurisdiction; membership is allocated by the parent — by election, by appointment, or by party proportion — and the chair, deputy, and rapporteur hold the offices that make it function; the referral power determines what comes before it and the initiative power, where it exists, lets it call for matters nobody sent it; hearings, evidence, markup, and deliberation convert an open question into a text; and the report carries that text back to the chamber, with minutes that make the work citable and dissent recordable.
  >
  > A committee's authority is *derivative and bounded*, and both halves matter. Derivative: it cannot bind anyone outside its reference, and its findings have whatever weight the parent gives them. Bounded: its jurisdiction is a domain — finance, foreign affairs, taxation, the constitution — and a matter outside that domain, however urgent, has to be referred elsewhere. Within the boundaries, though, it is the place where a chamber's collective ignorance is converted into something it can vote on, which is why the composition of committees and the allocation of chairs is itself a political settlement.
  >
  > Lineage: the ad hoc body convened for one matter and dissolved → the standing committee holding a domain across sessions → the joint and conference forms that reconcile two chambers → and the counter-current, the committee-centric legislature in which the chamber's plenary role shrinks to ratifying what the committees have agreed.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one committee family, decomposed at middle depth — its warrant, membership, remit, work, products, support, and relations. The parent assembly is cross-linked as [Legislature](/view.html?p=notes/social/actor/legislature.md); individual committees are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names a committee kind, a role, a power, a work form, a product, or a support structure.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Public Organization `(→ Kind)` Committee | Body of members drawn from a larger assembly, charged with preparing matters in a domain and reporting to that assembly. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Standing Committee | Permanent committee holding a domain jurisdiction for the life of the parent assembly, reconstituted each session with new members but continuing the office. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Select Committee | Committee constituted for a defined inquiry or matter, with its own reference, reporting and then ceasing. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Joint Committee | Committee whose membership is drawn from two chambers, used where both must consider the same matter. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Conference Committee | Committee convened to reconcile divergent texts passed by two chambers into one. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Ad Hoc Committee | Committee created outside the standing structure for a single purpose, without a continuing jurisdiction. |
  | Public Organization `(→ Kind)` Committee `(→ Kind)` Subcommittee | Committee constituted by another committee from its own members, holding a slice of the parent's reference and reporting to it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Warrant | The authority that constitutes the body and bounds it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Warrant `(→ Part)` Standing Order | The rule of the parent assembly that creates the committee and fixes its composition and powers. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Warrant `(→ Part)` Terms Of Reference | The instrument defining a particular committee's jurisdiction and the matter referred to it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership | Who sits, and how the seats are allocated. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership `(→ Part)` Committee Member | Member of the parent assembly seated on the committee, carrying its vote and its confidentiality where the work is closed. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership `(→ Part)` Committee Chair | Member who convenes, orders the proceedings, rules on admissibility, and speaks for the committee's report. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership `(→ Part)` Deputy Chair | Member who substitutes for the chair and, in some systems, is drawn from the opposition by rule. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership `(→ Part)` Rapporteur | Member charged with drafting the text and presenting the committee's conclusions to the parent. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Membership `(→ Part)` Alternate Member | Member seated in place of an absent member without holding the seat in their own right. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Remit | What the committee may take up. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Remit `(→ Part)` Jurisdiction | The domain the committee holds — a policy field, a spending portfolio, a code, a tax. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Remit `(→ Part)` Referral Power | The rule fixing what the parent must send to the committee before deciding it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Remit `(→ Part)` Initiative Power | The right, where granted, to take up a matter nobody referred, and to propose measures within the jurisdiction. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` `Activity` | The work the committee does. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` `Activity` `(→ Kind)` Evidence Taking | Hearings, testimony, documents, and site visits through which the committee learns what the administration and the public know. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` `Activity` `(→ Kind)` Markup And Amendment | The clause-by-clause construction of the text the committee will recommend. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` `Activity` `(→ Kind)` Deliberation And Vote | The closed or open argument and division by which the committee settles its recommendation. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Product | What the committee issues. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Product `(→ Part)` Report | The findings and recommendation presented to the parent assembly, carrying whatever weight that assembly gives it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Product `(→ Part)` Draft Text | The amended bill, resolution, or instrument the parent is asked to adopt. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Product `(→ Part)` Minutes And Record | The record of attendance, evidence, dissent, and division that makes the committee's work citable. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Support | The apparatus that keeps the committee running. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Support `(→ Part)` Committee Secretariat | The clerks and analysts serving the committee, usually supplied by the parent assembly rather than by the executive. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Relation | The ties that give the committee its force. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Relation `(→ Part)` Parent Assembly | The chamber that constitutes the committee, refers its matters, and alone can decide on its report. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Relation `(→ Part)` Witnesses And Public | The administration, firms, experts, and citizens who appear before it and whose appearance is itself an accountability relation. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Composite Structure | The forms the committee has taken. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Composite Structure `(→ Kind)` Ad Hoc Body | The earliest form: convened for one matter, dissolved on reporting. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Composite Structure `(→ Kind)` Standing Body | The form in which the jurisdiction persists and only the members rotate. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Composite Structure `(→ Kind)` Unified Committee | The form in which one body holds a whole domain, refusing proposals to divide it. |
  | Public Organization `(→ Kind)` Committee `(→ Part)` Composite Structure `(→ Kind)` Divided Committee | The form in which a domain is split across two or more bodies for throughput or for separation of powers. |
END
---

# Committee

> A **Committee** is a body of members drawn from a larger assembly, charged with preparing matters in a domain and reporting to that assembly: the standing or select group in which the real drafting, evidence-taking, and amendment of a legislature's business happens, and which carries its recommendations back to the chamber that alone can decide. It holds delegated authority, not original authority — and that is exactly what makes it powerful, because the chamber mostly ratifies what its committees have settled.

## Formulation

(TBD)

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) (note schema, layer test, decomposition contract)
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) (the genus whose kind this is)
- [Legislature](/view.html?p=notes/social/actor/legislature.md) (the parent assembly whose business the committee prepares)
- [Board](/view.html?p=notes/social/actor/board.md) (the governing-body contrast: a board decides, a committee prepares and reports)
- [Charter](/view.html?p=notes/social/dynamic/action/organization/charter.md) (the instrument form a committee's terms of reference take)
- [Rule](/view.html?p=notes/social/dynamic/action/guidance/rule.md) (the standing orders under which a committee is constituted)
- [Social Role](/view.html?p=notes/social/synontic/role.md) (member, chair, deputy, and rapporteur roles)
