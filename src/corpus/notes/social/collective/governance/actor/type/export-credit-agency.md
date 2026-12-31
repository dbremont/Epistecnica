---
tags: [note, social, collective, actor, social-element, public-organization, public-agency, export-credit]
qa:
  - The state guarantees the risk the market refuses. Who prices that guarantee, and what stops it from becoming an export subsidy by another name?
  - The commercial book has to be priced like insurance and the state book is a policy instrument with a ceiling. Which book is the institution really managed for?
  - The OECD Arrangement sets floors on premia and ceilings on repayment terms. Is it a cartel that limits competition, or the only thing standing between export credit and a subsidy race?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **An ECA belongs to the `Public Organization` social element type, Kind of `Public Agency`** — the operational arm that carries a trade-support mandate at arm's length from the ministry that owns the policy. Its layer is **Ontic** where the agency, its capital, its loan book and its insurance portfolio exist extra-mentally, and **Synontic** where its authority rests on the statutory mandate, the state guarantee and the annual ceiling voted for it. Its facet is **economic and political**: the state constitutes it to make cross-border trade happen where private finance stops.

  The **legal form** varies and does not change the type: a ministerial department (UK Export Finance), an independent agency (US EXIM), a Crown corporation (EDC), a statutory body, a state-owned joint-stock company (KUKE) or a licensed private insurer writing on state account are all shells for the same arm's-length mandate.

  Readable secondarily as a **Development Finance Institution** (it lends and guarantees), an **Insurer** (it underwrites receivables and political risk) and a **Policy Instrument** (its ceiling is a budget line). Those are readings, not second roots; the tree below types it once as the public agency it is.

  ### What is this social instance?

  > An agency with two books and a ceiling: it lends to exporters and foreign buyers, guarantees the loans private banks would not make, insures the receivables and the political risks that private insurers decline, and does so within an annual limit on guaranteed or insured liabilities set by the budget. The mandate is narrow — trade support, not development, not industrial policy — and the credibility of the institution depends on its being read as an insurer in the commercial book and as the state's balance sheet in the other.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one export credit agency type, decomposed at middle depth — its warrant, its books, its instruments, its exposures and its relations. Particular agencies are instances, not rows here.
  >
  > Stopping rule: a row is terminal when it names an instrument, an exposure class or a relation.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency | State-backed body financing and insuring cross-border trade on a public mandate. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Warrant | Grouping: the instrument that constitutes the agency and bounds it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Warrant `(→ Part)` Mandate | The trade-support purpose, the risks the agency may carry and the markets it may serve. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Warrant `(→ Part)` Ownership | The state's ownership or control, and the ministry that exercises it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Warrant `(→ Part)` Legal Form | The department, agency, statutory body, state-owned company or licensed insurer through which the mandate is exercised. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Warrant `(→ Part)` Ceiling | The annual limit on guaranteed or insured liabilities, set in the budget or by the sponsor. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Book | Grouping: the accounts the agency runs. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Book `(→ Part)` Commercial Book | Risks priced and carried for the agency's own account. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Book `(→ Part)` State Book | Non-market risks carried on account of the state under the guarantee. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument | Grouping: what the agency provides. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Direct Loan | Credit to the exporter or the buyer from the agency's own funds. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Buyer Credit | A loan to the foreign buyer, repaid from the project or the purchase it finances. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Supplier Credit | Discounting or refinancing the exporter's receivable so the seller is paid at shipment. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Guarantee | Cover for a bank loan, a bond or a performance obligation. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Insurance | Cover of the receivable or the investment against commercial and political risk. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Working-Capital Line | Short-term finance for producing the export order. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Instrument `(→ Part)` Interest Make-Up | A payment that brings the financing rate to the reference rate the discipline allows. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Portfolio | Grouping: the exposures the agency holds. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Portfolio `(→ Part)` Exporter | The domestic seller whose sale is supported. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Portfolio `(→ Part)` Foreign Buyer | The debtor, and the political jurisdiction whose risk is being carried. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Portfolio `(→ Part)` Lending Bank | The private bank whose loan the agency guarantees or insures. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation | Grouping: the bodies that discipline it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation `(→ Part)` Sponsor Ministry | The ministry that sets the mandate and answers for it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation `(→ Part)` Budget Authority | The body that votes the ceiling and the capital behind it. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation `(→ Part)` OECD Arrangement | The participants' discipline on repayment terms, minimum premia and tied aid. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation `(→ Part)` Berne Union | The industry association that pools data and norms. |
  | Collective / Organization `(→ Part)` Public Organization `(→ Kind)` Public Agency `(→ Kind)` Export Credit Agency `(→ Part)` Relation `(→ Part)` Reinsurer | The private or state reinsurer that carries part of the risk. |
END
---

# Export Credit Agency (ECA)

> An **Export Credit Agency** is a public or state-backed body that finances and insures cross-border trade on a mandate the private market will not carry at that tenor or that risk: buyer credits, supplier credits, guarantees, export credit insurance and working-capital lines. It exists to make an export bankable, not to make it profitable.

> It carries two instruments in one institution — **credit** (lending, guaranteeing, refinancing) and **insurance** (covering the receivable or the investment against commercial and political risk). Some ECAs are banks, some are insurers, some do both; the legal form varies and does not change the type.

> It is not a **development bank** (which finances investment and structural change at home), not an **export promotion agency** (which sells information, contacts and grants), and not a **private insurer** (which prices the risks it can hold and declines the rest). It is the risk-bearing member of the export-promotion ecosystem: the one that takes the exposure the others will not.

## Formulation

(TBD)

## The two books

> The split is the whole design. The commercial book has to be priced like insurance; the state book is a policy instrument with a ceiling voted by parliament. The agency is credible in the first because it is an insurer, and useful in the second because it is the state's balance sheet.

| | Commercial book | State book |
| --- | --- | --- |
| **Legal base** | Insurance or banking law, ordinary underwriting | A dedicated export-credit act and the state guarantee |
| **Risks** | Short-term trade receivables, guarantees, marketable risks | Non-market risks: long tenors, high-risk markets, political risk |
| **Account** | The agency's own | The state's, under the guarantee |
| **Limit** | Solvency and underwriting policy | An annual ceiling voted in the budget |
| **Purpose** | A working insurance or credit market | Export support where the market stops |

An agency that runs only one book is either an insurer with a public shareholder or a subsidy with a balance sheet. The two-book structure is what lets the same institution be both, and what makes its accounts hard to read: the subsidy is in the second book, the evidence of competence in the first.

## Instruments and who bears the risk

| Instrument | Who provides it | Risk bearer | Typical use |
| --- | --- | --- | --- |
| **Direct loan** | The agency, from its own funds | The agency (or the state under the guarantee) | Large capital goods, project finance |
| **Buyer credit** | The agency or a bank with agency cover | The agency or the guaranteeing state | The buyer cannot borrow at the tenor |
| **Supplier credit** | A bank, refinanced or guaranteed by the agency | The agency on the guaranteed share | The exporter needs cash at shipment |
| **Guarantee** | The agency, for a bank's exposure | The agency on the guaranteed share | Performance bonds, advance-payment bonds |
| **Insurance** | The agency or a private insurer on state account | The insurer, or the state on the guaranteed share | Receivables, political risk, investment |
| **Working-capital line** | The agency or a bank with agency cover | The agency on the guaranteed share | Producing the export order |
| **Interest make-up** | The state, through the agency | The state | Fixing the rate at the reference rate |

The distinction that matters is not bank versus insurer but **who carries the risk after the instrument is written**. A guarantee moves the risk to the guarantor; insurance moves it to the insurer; a loan keeps it on the lender's book. The agency's mandate is defined by how much of each it may carry, and the ceiling is the aggregate limit on that.

## The discipline

> Export credit is the one trade instrument with a written international price floor, because without one every state would undercut the next and the subsidy would be general.

- **The OECD Arrangement on Officially Supported Export Credits** is a participants' agreement — not an OECD legal instrument — among the main providers. It sets maximum repayment terms, minimum premium rates by buyer risk category and tenor, the reference rate for fixed-rate financing, rules on tied aid, and sector understandings for aircraft, ships, rail and nuclear. Its 2023 revision lengthened tenors and lowered minimum premia for climate-friendly exports. The Arrangement is the reason an ECA's terms are comparable across countries.
- **The WTO Agreement on Subsidies and Countervailing Measures** prohibits export subsidies, and its illustrative list covers export credits. The safe harbour is the Arrangement: support that conforms to it is not treated as a prohibited export subsidy, which is why the Arrangement is enforced less by the OECD than by the WTO.
- **The Berne Union**, the international association of export credit and investment insurers since 1934, pools data and norms across public and private underwriters and is the closest thing the industry has to a statistical commons.

## Bank form and insurer form

- **The bank form** lends and guarantees: [KEXIM](/view.html?p=notes/social/actor/private/firm/korea-export-import-bank-kexim.md) in Korea, UK Export Finance, the US Export-Import Bank, Export Development Canada. The balance sheet is a loan book, the mandate is credit, and the state's exposure is direct.
- **The insurer form** covers: [KUKE](/view.html?p=notes/social/collective/governance/actor/instance/finance/export-credit-insurance-corporation-kuke.md) in Poland, NEXI in Japan, SACE in Italy. The balance sheet is an insurance portfolio, the mandate is risk cover, and the state's exposure is the guarantee behind the policies.
- **The private comparators** — Allianz Trade (formerly Euler Hermes), Coface, Atradius — write the short-term marketable risk the public agencies are usually required to leave to them. The boundary between the two is the definition of "marketable risk", and it moves with the cycle.

## Design questions

- **Additionality.** The mandate is justified by a market gap: the tenor, the risk or the buyer the private market will not carry. An ECA that competes with private insurers on risks they would take is a subsidy with an insurance licence.
- **Pricing the guarantee.** The premium has to cover expected loss and the cost of capital, or the subsidy is hidden in the price rather than voted in the budget. The Arrangement's minimum premia are a floor, not a test of adequacy.
- **The ceiling as risk control or spending limit.** A ceiling voted annually is a political instrument as much as a prudential one; the question is whether it binds on exposure or on the sponsor's appetite.
- **Moral hazard in the bank and the exporter.** Cover changes the lender's incentive to screen and the exporter's incentive to chase the buyer. Deductibles, co-insurance and eligibility rules are the incentive core, not administrative detail.
- **The subsidy race.** Terms are the currency of competition between ECAs; the Arrangement exists because the race has no natural stopping point.
- **Transparency.** Exposure, claims and recovery are the data that make the mandate auditable, and they are rarely published at the level that would allow it.

## Instances

- [KUKE](/view.html?p=notes/social/collective/governance/actor/instance/finance/export-credit-insurance-corporation-kuke.md) — Poland, the insurer form with a state-guaranteed book
- [KEXIM](/view.html?p=notes/social/actor/private/firm/korea-export-import-bank-kexim.md) — Korea, the bank form (corpus stub)
- [BGK](/view.html?p=notes/social/collective/governance/actor/instance/finance/national-development-bank-bgk.md) — the development bank that co-owns KUKE and lends alongside it
- UK Export Finance, US Export-Import Bank, Export Development Canada, NEXI, SACE — the national agencies named above

## References

- OECD. (2023). *Arrangement on Officially Supported Export Credits*. Organisation for Economic Co-operation and Development.
- World Trade Organization. (1994). *Agreement on Subsidies and Countervailing Measures*. https://www.wto.org/english/docs_e/legal_e/24-scm.pdf
- Berne Union. (n.d.). *About the Berne Union*. https://www.berneunion.org/Stub/Display/8
- KUKE. (n.d.). *Korporacja Ubezpieczeń Kredytów Eksportowych*. https://kuke.com.pl
- UK Export Finance. (n.d.). *UK Export Finance*. https://www.ukexportfinance.gov.uk
- Export-Import Bank of the United States. (n.d.). *EXIM*. https://www.exim.gov
- Export Development Canada. (n.d.). *EDC*. https://www.edc.ca
- NEXI. (n.d.). *Nippon Export and Investment Insurance*. https://www.nexi.go.jp
- [Export Promotion](/view.html?p=notes/social/collective/governance/domain/market/export-promotion.md) — the policy family the ECA is the risk-bearing member of
- [Export Finance](/view.html?p=notes/social/collective/governance/domain/finance/export-finance.md) — the instrument family
- [Finance Actor](/view.html?p=notes/social/actor/finance.md) — the actor family, with the Export–Import Bank kind
- [Insurance and Risk](/view.html?p=notes/social/collective/governance/domain/finance/insurance-and-risk.md) — the cover instruments in the corpus
- [Development Bank](/view.html?p=notes/social/collective/governance/actor/instance/finance/national-development-bank-bgk.md) — the neighbouring form, distinguished by purpose rather than by instrument
