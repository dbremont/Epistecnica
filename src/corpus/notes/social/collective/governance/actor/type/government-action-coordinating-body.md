---
tags: [note, social, collective, actor, social-element, public-organization, committee, coordination]
qa:
  - A coordinating body has a mandate but no money and no staff of its own. What makes ministries and agencies actually align?
  - The body is the state's single counterpart to a cluster or a sector. What stops it from becoming another layer between the firms and the ministries it was meant to join?
  - Coordination is a process, not an organisation. When is a standing body the right form, and when is a temporary task group enough?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Government Action Coordinating Body belongs to the `Public Organization` social element type, Kind of `Committee`** — a body of members drawn from a larger whole, charged with preparing matters in a domain and reporting into the authority that constituted it. Its layer is **Ontic** where the members, the meetings and the action plans exist extra-mentally, and **Synontic** where its authority rests on the mandate and the recognition of the units it coordinates. Its facet is **political and administrative**: it is constituted to overcome the fragmentation of government action.

  Readable secondarily as a `Task Group` when it is temporary and dissolves on delivery, and as an `Implementation Organization` when it carries its own delivery staff. Those are readings, not second roots; the tree below types the body once as the committee it is.

  ### What is this social instance?

  > A government-constituted coordinating body fixes *who makes the state act as one and how*: the convening authority and mandate, the ministries, agencies and subnational units that sit on it, the chair and secretariat, the working groups, the planning and conflict-resolution practices, the action plans and delivery reports it issues, and the relations to the executive, to the units it coordinates, and to the outside counterpart.

  > Its whole constitution is its mandate and its membership. A body asked to coordinate a national strategy, a body asked to unblock a single project, a body asked to align a cluster's public services, and a body asked to track a cross-ministerial programme are different institutions with the same name; the first sets direction, the second removes a blockage, the third aligns services, the fourth monitors delivery.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one government action coordinating body type, decomposed at middle depth — its warrant, membership, activity, products and relations. Particular bodies are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names a kind, a part, a role, an activity, a product or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body | Government body that aligns several public units around one action. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Warrant | The instrument that constitutes the body and bounds it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Warrant `(→ Part)` Mandate | The cross-cutting action the body is asked to coordinate: a strategy, a programme, a project, a place or a service. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Warrant `(→ Part)` Convening Authority | The executive office, minister or cabinet that constitutes the body and receives its reports. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Warrant `(→ Part)` Terms Of Reference | The scope, duration, decision powers and reporting duty of the body. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership | Grouping: which units sit. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership `(→ Part)` Chair | The official who convenes, sets the agenda and speaks for the body; the level of the chair is the body's real authority. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership `(→ Part)` Ministry Representative | The official empowered to commit a ministry's action, not merely to report it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership `(→ Part)` Agency Representative | The official from the delivery or regulatory agency whose action the programme depends on. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership `(→ Part)` Subnational Representative | The regional or municipal official whose jurisdiction carries part of the action. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Membership `(→ Part)` Secretariat | The staff that prepares the agenda, tracks commitments and drafts the reports. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` `Activity` | Grouping: the work of the body. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` `Activity` `(→ Kind)` Joint Planning | Turning the mandate into a shared action plan with owners and dates. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` `Activity` `(→ Kind)` Conflict Resolution | Deciding or escalating when two units' actions collide. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` `Activity` `(→ Kind)` Delivery Tracking | Monitoring commitments against the plan and naming what slipped. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` `Activity` `(→ Kind)` Counterpart Engagement | Hearing the cluster, sector or investor the action serves and feeding it back into the plan. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Product | Grouping: what the body issues. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Product `(→ Part)` Action Plan | The shared plan: actions, owners, dates and dependencies. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Product `(→ Part)` Coordination Decision | A ruling that binds the participating units, where the mandate grants one. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Product `(→ Part)` Delivery Report | The account of what was done, what slipped and who is answerable. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Relation | Grouping: the ties that give coordination force and limits. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Relation `(→ Part)` Executive | The office that constituted it and to which it reports. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Relation `(→ Part)` Coordinated Units | The ministries, agencies and subnational governments whose action is aligned. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Relation `(→ Part)` Outside Counterpart | The cluster, sector, firm or investor that deals with one government instead of several. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Committee `(→ Kind)` Government Action Coordinating Body `(→ Part)` Relation `(→ Part)` Legislature | The budget and oversight relation, where the body's programme needs appropriation or answers to a committee. |
END
---

# Government Action Coordinating Body

> A **Government Action Coordinating Body** is a public organization constituted to make several government units act as one: it aligns ministries, agencies and subnational governments around a policy, a programme or a place, resolves the conflicts between them, tracks delivery, and gives the outside counterpart — a cluster, a sector, an investor — a single government to deal with.

> It is a `Committee` kind of [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md): its members are drawn from the units it coordinates, its authority is delegated rather than original, and it reports into the executive that constituted it. Its product is **coordinated action**, not advice and not delivery: the units keep their budgets and mandates; the body makes them line up.

> It is not a **Government Policy Advisory Body** — that body advises and has no power over action; the coordinating body has action as its object. Not a **Government–Business Deliberation Council** — that council is joint with the private sector; this body is internal to government, and private actors appear only as the counterpart it serves. Not a **Lead Agency** — the lead agency owns a programme and answers for it; the coordinating body owns no programme and answers for coherence across the units that do. Not the **Government-Wide Administrative System** — that is the standing architecture; this is the instrument created to make a particular cross-cutting action happen.

## Formulation

(TBD)

## Forms

| Form | Mandate | Membership | Output | Example |
| --- | --- | --- | --- | --- |
| **Interministerial committee** | Align several ministries on a cross-cutting policy | Deputy ministers or directors-general, secretariat | Action plan, agreed positions | Cabinet subcommittees; interministerial councils |
| **Delivery unit** | Track and unblock the delivery of a priority programme | Programme staff, liaison officials | Delivery reports, escalation | UK Prime Minister's Delivery Unit |
| **Programme management office** | Coordinate a multi-agency programme | Programme director, agency liaisons | Plan, schedule, risk register | Cross-agency development programmes |
| **Lead agency with coordination mandate** | One agency coordinates the others for a bounded action | Lead agency plus liaison officials | Coordination decisions | Designated lead agency for a cluster or corridor |
| **Cluster or place coordination council** | Align public services and investment for a place | Ministries, regional and municipal officials | Joint action plan for the place | Place-based coordination councils |
| **Joint inter-agency task force** | Handle a time-bound cross-agency problem | Officials seconded from the units | Decisions, unblocking actions | Emergency and reform task forces |

## Reading

> Three things follow from the direction of authority.
>
> **Coordination is not command.** The units keep their budgets, mandates and accountability. The body's power is the chair's level, the mandate's decision rights and the executive's attention — not ownership of the units' resources. A coordinating body chaired below the level of the units it coordinates has already failed.
>
> **The single counterpart is the product.** To a cluster, a sector or an investor, the value of the body is that it turns several government windows into one. If the counterpart still has to visit each ministry, the body is another meeting, not a coordination instrument.
>
> **A temporary task group may be the honest form.** Where the action is bounded, a task group that dissolves on delivery avoids adding a permanent layer. A standing body is justified only where the coordination is recurrent and the conflicts are structural.

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) — the social grammar and the note schema
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) — the actor type this note belongs to
- [Government Policy Advisory Body](/view.html?p=notes/social/collective/governance/actor/type/government-policy-advisory-body.md) — the sibling public body: advice rather than action
- [Government-Wide Administrative System](/view.html?p=notes/social/collective/governance/system/gov-wide-administration.md) — the standing coordination architecture
- [Lead Agency Designation](/view.html?p=notes/social/collective/governance/system/lead-agency-designation.md) — the single-agency form
- [Government–Private Sector Interaction](/view.html?p=notes/social/collective/governance/domain/government-private-sector-interaction.md) — the interaction family the body serves
- [Multi-Stakeholder Cluster Association Model](/view.html?p=notes/social/collective/governance/domain/production/cluster/multi-stakeholder-cluster-association-model.md) — the cluster board on which the body holds a seat
- [Collective Action Atlas — instruments](/corpus/notes/social/representation/collective-action-instruments.html) — the instrument shelf
