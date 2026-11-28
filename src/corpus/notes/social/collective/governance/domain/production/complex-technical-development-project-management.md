---
tags: [note, social, governance, domain, production, project-management, systems-engineering, complex-projects, technology-development]
qa:
 - A complex development project is a bet made before the answer is known. What should management control when the technical scope cannot be fixed in advance?
 - The schedule is the most visible variable and the least reliable. Why do projects cut testing before they cut scope, and what does that reveal about the incentives?
 - The project delivers an artifact and a capability. Which one does the management system actually measure?
---

# Complex Technical Development Project Management

> **Complex technical development project management** is the management of a project whose technical scope is uncertain, whose subsystems are tightly coupled, whose requirements evolve as the work reveals them, and whose failure is costly. It is not routine project management with a longer schedule: the object being managed is a **system that does not yet exist**, built by organisations that do not yet know how to build it.

> The management problem is therefore **integration under uncertainty**. The project must fix enough of the architecture to let work proceed, keep the interfaces coherent while the parts change, test early enough to learn, and leave behind a capability rather than only an artifact. Cost and schedule are real, but they are outputs of those decisions, not the decisions themselves.

## What makes a development project complex

| Source of complexity | What it does to management |
| --- | --- |
| **Novelty** | The plan cannot be derived from a previous project; estimates are guesses with error bars |
| **Coupling** | A change in one subsystem propagates through interfaces, software, tests and suppliers |
| **Concurrency** | Design, production and test overlap; decisions are made before the evidence arrives |
| **Long horizon** | Requirements, technology and politics change during the project |
| **Multiple principals** | The customer, the funder, the regulator and the consortium each hold a veto |
| **Supplier network** | The prime integrates firms it does not control, across countries and contracts |
| **Security and regulation** | Certification, export control and classification constrain design and disclosure |
| **Unknown unknowns** | The failure modes appear only in test, and the test is late |

## The management functions

| Function | What it does | Typical instrument |
| --- | --- | --- |
| **Systems engineering** | Defines the architecture, requirements and interfaces before the parts are built | Requirements baseline, interface control documents, architecture reviews |
| **Phased reviews** | Forces evidence before the next commitment | Preliminary/critical design reviews, gate criteria |
| **Concurrent engineering** | Overlaps design and manufacture to shorten the cycle | Integrated product teams, digital mock-up, prototyping |
| **Configuration and change control** | Keeps the as-built system identical to the as-designed system | Change board, baseline, traceability |
| **Risk management** | Makes uncertainty visible and assigns an owner | Risk register, technical readiness levels, probabilistic estimates |
| **Supplier governance** | Coordinates the firms that build the subsystems | Workshare, audits, joint reviews, contract incentives |
| **Test and verification** | Produces the evidence that the system works | Test campaign, qualification, acceptance |
| **Earned value and milestones** | Tracks cost and schedule against the plan | Earned value management, milestone payments |

> The **test campaign is the real control**. A review can be passed with a document; a test cannot. The project that defers test to the end has deferred learning to the point where it can no longer change the design.

## Failure modes

- **Optimism bias.** The estimate is built from the best case, and the reserve is spent before the hard problems appear.
- **Requirement creep.** The customer adds capability during development, and the baseline moves without a matching schedule or budget.
- **Concurrency without integration.** Production starts before the design is stable; the rework is designed in.
- **Interface debt.** Subsystems meet at interfaces nobody owns; the mismatch appears at integration.
- **Supplier coordination failure.** The prime outsources the work but not the integration, and the interfaces are discovered late.
- **Cost-plus capture.** The contract pays for effort rather than outcome; the incentive is to continue, not to converge.
- **Schedule pressure on test.** The first thing cut is the verification that would reveal the problem.
- **The artifact without the capability.** The system is delivered, the design authority and supplier base are not.

## Metrics

- **Cost and schedule variance** — against a baseline that is itself an estimate.
- **Technical readiness level** — how mature each critical technology is.
- **Interface maturity** — how many interfaces are defined, agreed and tested.
- **Change rate** — how many requirements and interfaces are still moving.
- **Defect and yield** — what the test and production data show.
- **Test coverage** — what has been verified, and what is still assumed.
- **Capability left behind** — design authority, supplier qualification, skills.

## Case studies

| Project | What it shows | Lesson |
| --- | --- | --- |
| **Apollo** | A system of unprecedented scale delivered on a political schedule | Systems engineering, integration and test can be managed as a single discipline; the programme office owns the architecture and the test |
| **Boeing 787** | A global supply chain and an aggressive concurrency strategy | Outsourcing the work is not outsourcing the integration; late interface discovery turns into rework and delay |
| **F-35** | Concurrency between development and production at scale | Starting production before testing converges buys schedule early and pays for it in rework and retrofit |
| **ITER** | An international consortium building one machine | Governance and interface management are the project; the technical problem is inseparable from the contractual one |
| **Japan's F-2 / GCAP** | Co-development across states and firms | Design authority is the management boundary; a workshare is not an integration capability |

### Apollo

Apollo is the canonical case of **systems engineering as management**. NASA created a programme office with authority over the architecture, the interfaces and the test programme; the prime contractors built to that architecture, and the programme office retained the integration and the decision rights. The schedule was political and fixed; the technical risk was retired by test, not by optimism. The lesson is not that Apollo was easy — it was not — but that the integration function was staffed, authorised and held to evidence.

### Boeing 787

The 787 was designed to outsource a large share of the airframe and systems to global partners, with a smaller prime and a shorter development cycle. The architecture was modular on paper; the interfaces were not mature in practice. Partners delivered parts that did not fit, the test aircraft were late, and the programme absorbed years of rework. The lesson: **modularity is an interface discipline, not an org chart**. A prime that outsources the work but not the integration has outsourced the schedule risk to itself.

### F-35

The F-35 is the large-scale case of **concurrency**: production and development overlap, so aircraft are built before the test programme has converged. Concurrency buys early deliveries and pays in retrofits, concurrency-related rework and a test fleet that is itself part of the production problem. The lesson is not that concurrency is always wrong; it is that concurrency is a **bet on the maturity of the design**, and the bet must be priced and governed.

### ITER

ITER is a single machine built by a consortium of states, each contributing components in kind. The technical interfaces are also contractual interfaces: a change in one partner's component is a change in another partner's scope, schedule and cost. The lesson: in a consortium, **the governance is the architecture**. Interface control, change control and decision rights have to be designed before the technical design can converge.

### Japan's F-2 / GCAP

The F-2 was a co-development in which Japan shared the design work but not the full design authority; GCAP is the attempt to move from a bounded share to a genuine partnership. The management lesson is that **design authority is the boundary of the project**: a workshare can be managed with contracts and reviews, but integration authority has to be negotiated at the start.

## What the cases show

- **Integration is the scarce function.** The projects that fail are usually not short of component capability; they are short of an owner for the interfaces.
- **Test is the learning loop.** The earlier the test, the more the design can still change; the later the test, the more the project pays for what it learns.
- **Concurrency is a priced bet.** It can buy schedule, but the price is rework; the project must decide who pays and when.
- **Governance is part of the technical design.** In a consortium, the contract and the interface are the same object.
- **The capability is the output.** A project that delivers the system and loses the design authority has managed the artifact and not the development.

## See also

- [Joint Industry Research Development Project](/view.html?p=notes/social/collective/governance/domain/research/joint-industry-research-development-project.md) — the project type this note manages
- [Case Study: Japan's Defense Buildups as a Learning Ladder](/view.html?p=notes/social/collective/governance/writing/case/case-study-japanese-defense-buildup.md) — the co-development case
- [Cluster Bootstrapping](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster-bootstrapping.md) — the industrial capability the project leaves behind
- [Licensed Production](/view.html?p=notes/social/collective/governance/domain/production/licensed-production.md) — the production boundary
- [The Defense Industry as Catalyst of General Technical Progress](/view.html?p=notes/social/collective/governance/writing/informe/the-defense-industry-as-catalyst-of-general-technical-progress.md) — the transmission channel
- [Supply Chain Security](/view.html?p=notes/social/collective/governance/domain/production/supply-chain-security.md) — the supplier-network risk

## References

- NASA. (2016). *NASA Systems Engineering Handbook* (NASA/SP-2016-6105 Rev. 2).
- INCOSE. (2023). *Systems Engineering Handbook* (5th ed.). Wiley.
- Project Management Institute. (2021). *A Guide to the Project Management Body of Knowledge (PMBOK Guide)* (7th ed.).
- Flyvbjerg, B., Bruzelius, N., & Rothengatter, W. (2003). *Megaprojects and Risk: An Anatomy of Ambition*. Cambridge University Press.
- Shenhar, A. J., & Dvir, D. (2007). *Reinventing Project Management: The Diamond Approach to Successful Growth and Innovation*. Harvard Business School Press.
- United States Government Accountability Office. (2024). *F-35 Joint Strike Fighter: Costs and Challenges*.
- Tang, C. S., & Zimmerman, J. D. (2009). Managing new product development and supply chain risks: The Boeing 787 case. *Supply Chain Forum*, 10(2), 74–86.
- [ITER — official site](https://www.iter.org/) — the consortium, the machine and the interface structure.
