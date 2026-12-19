---
tags: [note, social, governance, domain, mechanism-design, incentive, institution]
qa:
  - Who is the principal when ministries, agencies, legislatures and courts each control part of the rule?
  - Can a mechanism be incentive-compatible and still fail because the state cannot verify what it pays for?
  - Why does a rule that reimburses costs reward the costs it was meant to reduce?
---

# Mechanism Design (Governance)

> **Mechanism design in governance** is the design of rules, allocation procedures, contracts and information requirements through which a public authority induces firms, households, agencies and intermediaries to reveal private information and act toward a collective objective.

> It is the governance-domain reading of [Static Mechanism Design](/view.html?p=notes/epistemica/mechanism/mechanism.md): the formal apparatus is epistemic; here the designer is a public body with multiple principals, legal constraints, administrative capacity and several domains to act on.

> The design problem is not to announce an objective. It is to choose the rule under which agents, pursuing their own objectives, produce the information and behaviour the objective requires.

## The design problem

| Element | Governance question |
| --- | --- |
| **Designer / principal** | Which ministry, agency, legislature or combination writes and enforces the rule, and whose objective binds? |
| **Agents** | Firms, households, agencies, intermediaries, banks or local governments whose actions produce the outcome. |
| **Hidden information** | What does the agent know about its type, cost, capability, risk or local conditions that the state does not? |
| **Hidden action** | What effort, diligence, quality or compliance can the agent vary after the rule is set? |
| **Messages and instruments** | What reports, applications, bids, audits, contracts, prices, subsidies, mandates or disclosure rules carry information and action? |
| **Constraints** | Incentive compatibility, individual rationality, budget balance, feasibility, legal authority, administrative capacity, political feasibility and privacy. |
| **Outcome rule** | How messages and actions become allocations, payments, permissions, services or sanctions. |
| **Objective** | Social welfare, productivity, additionality, distribution, resilience or another collective criterion. |

## Distinctions

| Against | The difference |
| --- | --- |
| [Static Mechanism Design](/view.html?p=notes/epistemica/mechanism/mechanism.md) | The formal account of types, message spaces, outcome functions and equilibrium; this note is its governance-domain application. |
| [Policy and Instrument](/view.html?p=notes/social/collective/governance/domain/instrument.md) | A policy states an intention; an instrument is a means; mechanism design is the design discipline that chooses the rule and its incentive structure. |
| [Market Design](/view.html?p=notes/social/collective/governance/domain/market/market-design.md) | Market design is one application — the rules of an exchange or matching market; governance mechanism design also covers grants, regulation, procurement, insurance and administrative delegation. |
| [Incentive Structure](/view.html?p=notes/epistemica/mechanism/incentive-structure.md) | An incentive structure is what a rule installs; mechanism design asks which rule to install and on what information and constraints. |
| [Government–Private Sector Interaction](/view.html?p=notes/social/collective/governance/domain/government-private-sector-interaction.md) | The organisational relation through which state and firms engage; mechanism design supplies the contract and rule logic the relation carries. |

## Incentive compatibility and direct mechanisms

Myerson's (1979) revelation principle gives the analytical starting point: an application, bidding, auditing or reporting procedure can be represented as a **direct mechanism** in which agents report their private type or conditions, and the design question is whether truthful reporting and participation are optimal for them. If an indirect procedure can achieve an outcome in equilibrium, an incentive-compatible direct mechanism can achieve the same outcome. This does not make the direct form administratively natural; it is a way to test whether the rule's information requirements are compatible with the behaviour the rule relies on.

In governance the qualification matters. The authority may have **multiple principals**, weak commitment, limited verification capacity and legal or privacy constraints, so the incentive-compatibility conditions must be checked against what the state can actually observe and enforce. A reporting requirement is not incentive-compatible merely because it is mandatory; the agent must prefer truthful reporting, honest effort and participation to the alternatives the rule leaves open.

## Screening and adverse selection

Screening responds to **adverse selection**: the informed agent knows its risk, cost or need, while the principal sees only the distribution of types. A menu of options can separate types through self-selection — a co-payment, coverage limit, audit probability or risk classification makes different types choose differently. Rothschild and Stiglitz (1976) show the mechanism in insurance: informed risk types select from a menu of contracts, a pooled contract is vulnerable to cream-skimming, and the resulting separating contracts may leave low-risk agents partly insured or produce no competitive equilibrium at all. In governance the same logic appears in guarantees, export credit insurance, matching grants and any programme whose applicants know more about their own likelihood of success than the agency does. See [Market Failure](/view.html?p=notes/social/coordinator/market/market-failure.md#sec-adverse-selection-the-insurance-case) for the insurance case and [Insurance and Risk](/view.html?p=notes/social/collective/governance/domain/finance/insurance-and-risk.md) for the instrument shelf.

## Mechanism families

| Family | Design logic | Governance examples |
| --- | --- | --- |
| **Screening / self-selection** | Offer a menu that different types select differently | Eligibility menus, co-financing tiers, matching grants |
| **Signaling / certification** | Let the informed party certify quality or readiness | Export-readiness certification, quality marks, standards |
| **Auctions / scoring** | Allocate scarce funds or slots by competitive rule | Research funding calls, procurement, mission slots |
| **Contests / tournaments** | Pay for relative performance when effort is unobservable | Innovation prizes, regional scorecards |
| **Incentive contracts** | Tie payment to verified effort, cost or outcome | Performance grants, cost-based reimbursement, fixed-price contracts, target-cost sharing |
| **Risk-sharing / insurance** | Transfer risk the private market will not carry | Loan guarantees, export credit insurance, R&D risk finance |
| **Matching** | Solve two-sided search directly | Buyer–seller matchmaking, matching markets |
| **Club goods / consortia** | Let members finance an excludable shared asset | Export consortia, shared facilities, clusters |
| **Public-good information** | Supply non-rival intelligence the market underproduces | Market reports, technology foresight, public databases |
| **Delegation / agency** | Buy local information from an intermediary | Chambers, development agencies, delegated funds |
| **Reputation / rating** | Use repeated interaction instead of direct monitoring | Public scorecards, accreditation, registries |
| **Dynamic / sunset** | Make support temporary and conditional | Sunset clauses, graduation, declining support |

## Design sequence

1. **Name the binding constraint** — hidden information, hidden action, coordination, risk or commitment.
2. **Match the mechanism to the information problem** — screen types, certify quality, price effort, share risk or match sides.
3. **Choose the payment rule** — price the service; make the agent bear the cost of its claims where it can.
4. **Allocate scarce resources competitively** — publish criteria and preserve contestability.
5. **Limit moral hazard explicitly** — deductibles, co-insurance, milestones and audit are part of the incentive core.
6. **Use local information and audit it** — delegation buys knowledge and loses control; design the oversight with the delegation.
7. **Sunset and graduate** — an instrument that cannot end becomes a transfer.
8. **Evaluate additionality** — compare with the counterfactual, not the envelope.

## Failure modes

| Failure | What it looks like |
| --- | --- |
| **Capture / rent capture** | Incumbents shape the rule or become the only eligible applicants. |
| **Perverse incentive** | The reward is attached to a proxy that diverges from the objective. |
| **Creaming** | The instrument selects the easiest or wealthiest applicants. |
| **Ratchet effect** | Success raises next period's targets or cuts future support. |
| **Non-additionality** | The state pays for what the firm would have done anyway. |
| **Commitment failure** | The rule is not credible after the agent has acted. |
| **Multi-principal conflict** | Overlapping mandates produce inconsistent incentives. |
| **Audit burden** | Verification costs crowd out the value of the instrument. |

## Cost-Based Reinforcement

> **Cost-Based Reinforcement** is a payment or contracting rule that ties reimbursement, price or support to documented costs rather than to verified outputs or outcomes. Revenue rises with every admissible cost, so economising earns nothing, gold-plating and padded overheads become rational, and the buyer pays for inputs rather than for the result.

The pathological form is [Cost-Plus Reimbursement](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/cost-plus-reimbursement); the instrument entry is [Cost-Based Reinforcement · #370](/corpus/notes/social/representation/collective-action-instruments.html#instrument/370).

## Applied notes

- [Mechanism Design Models for Promoting R&D in Firms](/view.html?p=notes/social/collective/governance/domain/research/mechanism/readme.md) — contracts and screening for R&D support.
- [Export Promotion](/view.html?p=notes/social/collective/governance/domain/market/export-promotion.md) — screening, signaling and matching for export entry.
- [United States Small Business Administration](/view.html?p=notes/social/collective/governance/actor/instance/development/united-states-small-business-administration.md) — guarantees as risk-sharing contracts.
- [Tax-Increment-Linked Compensation](/view.html?p=notes/social/collective/governance/domain/tax-increment-linked-compensation.md) — outcome-contingent compensation.
- [Industry–State Interaction for Technical-Production Advancement](/view.html?p=notes/social/collective/governance/domain/industry-state-interaction-for-technical-production-advancement.md) — the institutional relations these mechanisms carry.
- [Atlas of Incentive Structure](/corpus/notes/social/representation/collective-action-incentive-atlas.html) — the incentive-system lens over the problem × instrument atlas.
- [Collective Action Instruments](/corpus/notes/social/representation/collective-action-instruments.html) — the instrument library.

## References

- Hurwicz, L. (1973). The design of mechanisms for resource allocation. *The American Economic Review, 63*(2), 1–30.
- Myerson, R. B. (1979). Incentive compatibility and the bargaining problem. *Econometrica, 47*(1), 61–73.
- Rothschild, M., & Stiglitz, J. (1976). Equilibrium in competitive insurance markets: An essay on the economics of imperfect information. *Quarterly Journal of Economics, 90*(4), 629–649.
- Myerson, R. B. (1981). Optimal auction design. *Mathematics of Operations Research, 6*(1), 58–73.
- Maskin, E. (1999). Nash equilibrium and welfare optimality. *The Review of Economic Studies, 66*(1), 23–38.
- Myerson, R. B. (1991). *Game theory: Analysis of conflict*. Harvard University Press.
- Bergemann, D., & Välimäki, J. (2019). Dynamic mechanism design: An introduction. *Journal of Economic Literature, 57*(2), 235–274.
- Laffont, J.-J., & Tirole, J. (1993). *A theory of incentives in procurement and regulation*. MIT Press.
- Laffont, J.-J., & Martimort, D. (2002). *The theory of incentives: The principal-agent model*. Princeton University Press.
- Williamson, O. E. (1985). *The economic institutions of capitalism*. Free Press.
- Shleifer, A. (1985). A theory of yardstick competition. *The RAND Journal of Economics, 16*(3), 319–327.
