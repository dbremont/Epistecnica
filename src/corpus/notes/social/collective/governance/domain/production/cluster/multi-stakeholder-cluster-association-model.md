---
tags: [note, social, cluster, promotion, representation, association, multi-stakeholder]
qa:
  - The patronato holds the endowment and seats the advisory body. What stops the board from becoming a club of the already-represented?
  - Every department exists to serve the members, but only the observatory produces something no member can produce alone. Which departments would survive a budget cut?
  - The model expands the patronato to include chambers, banks and universities. At what point does expansion turn a promotion body into a second government?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **The Multi-Stakeholder Cluster Association Model belongs to the `Social Compound` social element type** — a compound constituted by multiple social elements and their organised relations. Its parts are the patronato (itself a `Social Compound` of member bodies), the departments (`Activity` bundles), and the relations of seat, funding and direction that join them.

  Readable secondarily as an `Interaction Unit` when one association is the subject, and as an `Activity` when the promotion work is the subject. Those readings take their own notes; this one decomposes the compound.

  ### What is this social instance?

  > A cluster association organised as a board of institutional stakeholders plus a working organisation. The patronato seats the public advisory body, the private-sector industry associations, the professionals technical association, the venture-capital association, the research centres and the policy research centres; the departments run events, projects, the observatory, policy research and market research; a secretariat prepares the board, coordinates the departments and speaks for the association.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one multi-stakeholder association, decomposed at middle depth — the patronato and its seats, the departments and their outputs, the properties that hold the arrangement together, and the relations to the cluster and the state.
  >
  > Stopping rule: a row is terminal when it names a seated body, a department, a property, or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model | The association as a patronato plus a working organisation of departments. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato | Grouping: the sponsoring board and its seats. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Government Policy Advisory Body | The public seat: the government-led advisory body that carries policy, evidence and the state's voice into the board (e.g. *Consejo de Asuntos Económicos – Empresa*). |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Government Action Coordinating Body | The state's single coordinating counterpart: aligns the ministries and agencies whose action the cluster depends on, so the board deals with one government, not several. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Private Sector Industry Association Set | The sector's trade associations, representing the firms of the cluster's industries. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Professionals Technical Association | The engineering and scientific societies that carry competence, certification and technical standards. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` VC Sector Association | The venture-capital association that carries the early-stage finance layer. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Research Center Set | The universities, public laboratories and technology institutes that carry the knowledge supply. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Policy Research Center Set | The think tanks and policy institutes that carry evidence, strategy and evaluation. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Patronato `(→ Part)` Secretariat | The staff that prepares the board, records its decisions and coordinates the departments. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set | Grouping: the working organisation that executes the association's mandate. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set `(→ Part)` Events Department | Convenes members, government and outsiders: conferences, missions, roundtables and the annual meeting. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set `(→ Part)` Projects Department | Runs joint projects: R&D consortia, pilots, shared infrastructure, training programmes. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set `(→ Part)` Observatory Department | Produces the cluster's data: membership, output, employment, investment, indicators and monitoring. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set `(→ Part)` Policy Research Department | Turns the observatory and the members' experience into policy proposals, white papers and regulatory positions. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Department Set `(→ Part)` Market Research Department | Produces market intelligence: demand, competitors, export opportunities and technology trends. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Membership Rule | Who holds a seat, who votes, who pays dues and who may join the patronato. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Funding Mix | Dues, endowment, project income and public contracts, and the priorities each source imposes. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Part)` Seat Balance | The distribution of seats among public, private, professional, finance and knowledge stakeholders. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Relation)` Cluster Firms | The represented constituency: the association speaks for them and is accountable to them. |
  | `Social Compound` `(→ Instance)` Multi-Stakeholder Cluster Association Model `(→ Relation)` State | The public counterpart: the advisory body, the funding ministry and the regulatory agencies. |
END
---

# Multi-Stakeholder Cluster Association Model

> A **multi-stakeholder cluster association model** is a cluster promotion arrangement in which a **patronato** — a sponsoring board — seats the cluster's public and private institutional stakeholders, and a set of **departments** executes the association's work: events, projects, an observatory, policy research and market research. It is the concretisation of the [Cluster Promotion and Representation Model](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster-representation.md): the association is not a single body but a board plus a working organisation.

> The model exists to solve two problems at once. **Representation** — the cluster needs one counterpart that government, finance and the public can deal with, and that counterpart must carry the institutional stakeholders, not only the firms. **Execution** — the shared work (convening, projects, data, research, market intelligence) needs a permanent staff, and a board cannot do it. The patronato answers the first; the departments answer the second; the secretariat joins them.

## Formulation

(TBD)

## The patronato

> The patronato is the board that owns the association's direction, endowment and legitimacy. Each seat is an institutional stakeholder, not a person: the body sends a representative, and the seat survives the representative.

| Seat | What it contributes | What it expects | Failure mode |
| --- | --- | --- | --- |
| **Government Policy Advisory Body** | Policy channel, public evidence, the state's presence | The cluster's demands and technical input | Ministry capture; the seat becomes a reporting obligation |
| **Government Action Coordinating Body** | One coordinating counterpart across ministries and agencies | Coherent action and a single interface | Coordination without authority; another meeting layer |
| **Private Sector Industry Association(s)** | Firms, dues, sector knowledge | Representation and services | The largest association dominates the board |
| **Professionals Technical Association** | Competence, certification, standards, labour pool | Standards influence and professional standing | Credentialism; standards captured by incumbents |
| **VC Sector Association** | Early-stage finance and investment rules | Deal flow and a voice in investment policy | Finance seat where the cluster is not venture-financed |
| **Research Centers** | Knowledge, laboratories, transfer | Access to firms and projects | Research seat without a transfer channel |
| **Policy Research Centers** | Evidence, strategy, evaluation | Access to data and decisions | Advice detached from implementation |
| **Secretariat** | Agenda, records, coordination | Mandate and budget | The secretariat becomes the real board |
Privatew Techckal Research Promotio Organization
Public Technical Research Promiotion Organization  (They Can be Agency Under the Science Counil)


> **Expansion rule — *el patronato puede ser expandido*.** The board can add seats — chambers of commerce, banks, universities, municipalities, large anchor firms — without changing the model. What must not change is the membership rule: every expansion is a decision about who is represented and who pays, and an unruled expansion turns the board into a club.

## The departments

| Department | Function | Output | Failure mode |
| --- | --- | --- | --- |
| **Events** | Convene members, government and outsiders | Conferences, missions, roundtables, annual meeting | Events with no follow-up; the calendar becomes the strategy |
| **Projects** | Run joint projects | R&D consortia, pilots, shared infrastructure, training | Projects without exit; the portfolio becomes a subsidy channel |
| **Observatory** | Produce the cluster's data | Membership, output, employment, investment, indicators | The observatory as public relations; data that flatters |
| **Policy Research** | Turn evidence into positions | White papers, regulatory proposals, budget submissions | Research detached from the board's decisions |
| **Market Research** | Produce market intelligence | Demand, competitor, export and technology analyses | Market research that is only export promotion |

> The departments are not equal. **Events** and **Projects** serve the members directly; **Observatory**, **Policy Research** and **Market Research** produce the public and strategic goods that no single member can produce alone, and they are the first to be cut when dues fall. A board that cuts them has chosen a club over an association.

## Decision structure

| Layer | Holds | Decides |
| --- | --- | --- |
| **Patronato** | Endowment, legitimacy, seats | Direction, budget, membership, the association's positions |
| **Secretariat** | Agenda, records, coordination | What reaches the board; execution of its decisions |
| **Departments** | The work | How the work is done, within the mandate |

> The separations are what keep the model from becoming a government or a firm: the patronato does not run projects, the departments do not set policy, and the secretariat serves both without owning either.

## Failure modes

| Failure | What it looks like | Which part fails |
| --- | --- | --- |
| **Patronato capture** | The board becomes the largest firm's or the ministry's instrument | Seat balance and membership rule |
| **Expansion dilution** | Every new seat adds legitimacy and removes the ability to decide | Expansion without a membership rule |
| **Department drift** | Departments pursue their own funders' priorities | Secretariat mandate and budget |
| **Duplication** | The association repeats what an industry association or a public agency already does | Division of labour at the board |
| **Observatory blindness** | The data is collected but never used for decisions | Link between observatory and policy research |
| **Secretariat dominance** | The staff sets the agenda and the board ratifies | Board–secretariat relation |

## Indicators

| Indicator | What it shows |
| --- | --- |
| **Participation rate** | Share of relevant firms and institutions actually engaged |
| **Projects executed** | Number and scale of joint initiatives delivered |
| **Seat attendance** | Whether the patronato's members send decision-makers, not delegates |
| **Policy influence** | The association's positions adopted or answered by government |
| **Observatory use** | Decisions that cite the association's data |
| **Resilience** | Response to a shock — price crash, climate event, anchor departure |

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) — the social grammar and the note schema
- [Cluster Promotion and Representation Model](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster-representation.md) — the top note this model concretises
- [Government Policy Advisory Body](/view.html?p=notes/social/collective/governance/actor/type/government-policy-advisory-body.md) — the public seat of the patronato
- [Government–Private Sector Interaction](/view.html?p=notes/social/collective/governance/domain/government-private-sector-interaction.md) — the interaction family the model belongs to
- [Industry Association](/view.html?p=notes/social/collective/governance/domain/production/industry-association.md) — the private-sector seat
- [Industry Collaboration](/view.html?p=notes/social/collective/governance/domain/production/cluster/industry-collaboration.md) — the work the projects department carries
- [Collective Action Atlas — instruments](/corpus/notes/social/representation/collective-action-instruments.html) — the instrument shelf
