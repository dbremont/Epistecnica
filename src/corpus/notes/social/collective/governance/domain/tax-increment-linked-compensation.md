---
tags: [note, social, governance, domain, instrument, finance, tax, mechanism, compensation]
---

# Tax-Increment-Linked Compensation

> **Tax-increment-linked compensation (TILC)** is a contract in which a public actor compensates an agent — a firm, an investor, or an intermediary — by an amount tied to the increment in tax revenue attributable to that agent's action, over a defined base, baseline, horizon and attribution rule. It is a **contract for difference on the tax base**: the state pays a share of the increment if it materialises, and the agent bears the shortfall — or the state bears it, by design.

> TILC is a proposed name for a mechanism whose parts the literature treats separately: **tax increment financing** supplies the area-level metric, **pay for success** supplies the outcome-based contract, and **contracts for difference** supply the settlement logic. This note puts the parts together and states the design problem.

> Fiscal-Return-Linked Collective Action Intervention Principle (FRLICAIP)

## The mechanism

A TILC contract has the form:

$$
C = \alpha \cdot \max(0, T_{\text{observed}} - T_{\text{baseline}})
$$

over a horizon $[t_0, t_1]$, with a cap on the payment and, in the symmetric form, a clawback if the observed revenue falls below the baseline:

$$
C = \alpha \cdot (T_{\text{observed}} - T_{\text{baseline}})
$$

The mechanism separates two things that are usually conflated:

- **The measure.** The increment is how the agent's contribution is *measured*.
- **The funding.** The increment may or may not be the *source* of the payment. A revenue bond pledges the increment; a TILC can pay from the general budget and use the increment only as the metric.

That distinction is what makes TILC a compensation mechanism rather than a financing instrument. The financing structures — bonds, funds, guarantees, securitisations — sit underneath; the compensation contract sits on top.

## The three attribution levels

The same mechanism can be applied at three levels, and the level decides most of the design:

| Level | Agent | Increment measured on | Operational analogue | Main problem |
|---|---|---|---|---|
| **Firm** | The firm or its investor | The firm's tax liability | Option B in [Tax Revenue-Backed Financing](/view.html?p=notes/social/collective/governance/writing/informe/tax-revenue-backed-financing.md) | Attribution, transfer pricing, counterfactual |
| **Portfolio** | A fund, bank or mother fund | The portfolio's tax liability | Organized intermediation | Portfolio selection, baseline, diversification |
| **Area** | A district or development authority | The district's tax base | Tax increment financing (TIF) | Diversion, cannibalisation, baseline manipulation |

The three are not separate instruments. They are the same compensation mechanism at different resolutions. TIF is the area-level case; the firm-level revenue share is the firm-level case; the portfolio level is the missing middle — and the one that fits organized intermediation.

## Organized intermediation

The delivery form for a portfolio-level TILC is **organized intermediation**: a public actor creates or contracts an intermediary — a mother fund, a fund of funds, a development bank, a guarantee facility — which selects and finances firms, and is compensated against the tax increment of its portfolio.

The chain is:

```text
   PUBLIC ACTOR
        │  mandate + TILC contract
        ▼
   INTERMEDIARY  ── selects, funds, monitors ──► firms
        ▲                                          │
        └──── α × portfolio tax increment ◄────────┘
```

The intermediary's return is $\alpha$ times the portfolio increment. Its investors bear the performance risk; the state shares the upside and avoids the upfront cost. The intermediary has the information to select firms that the state does not have, which is the same reason the [mother fund](/view.html?p=notes/social/collective/governance/domain/finance/instrument/mother-fund.md) and the [fund of funds](/view.html?p=notes/social/collective/governance/domain/finance/instrument/fund-of-funds.md) exist.

Portfolio attribution is easier than firm attribution: the baseline can be set on the portfolio's pre-investment tax payments, the increment can be measured by the tax authority on the portfolio's firms, and diversification reduces the variance of the increment. The cost is that the intermediary can select firms that would have grown anyway — the additionality problem moves from the firm to the portfolio.

## Applications

TILC is a candidate wherever a public actor can (a) name an agent whose action changes a tax base, (b) measure the increment, and (c) commit to pay against it. The sector does not decide the fit; the measurability of the increment and the agent's control over it do.

| Application | Level | Base | Agent | Compensated for | Main risk |
|---|---|---|---|---|---|
| [R&D finance and support](/view.html?p=notes/social/collective/governance/domain/research/mechanism/readme.md) | Firm or portfolio | Corporate income, VAT | Firm, R&D fund, innovation agency | Increment from new products, processes or capabilities | Attribution; the payoff arrives after the horizon |
| [Industrial upgrading](/view.html?p=notes/social/collective/governance/domain/production/upgrading.md) | Firm or portfolio | Corporate income, VAT | Firm, [upgrading fund](/view.html?p=notes/social/collective/governance/domain/production/enterprise-development-services.md), SME agency | Increment from productivity, quality or technology adoption | The firm may have upgraded anyway |
| [New industry formation and development](/view.html?p=notes/social/collective/governance/domain/finance/development-finance.md) | Portfolio or area | Corporate income, VAT, payroll | Development bank, [mother fund](/view.html?p=notes/social/collective/governance/domain/finance/instrument/mother-fund.md), regional agency | Increment from firms and activities that did not exist | Baseline and cannibalisation |
| [Cluster development](/view.html?p=notes/social/collective/governance/domain/production/cluster-instruments.md) | Area or portfolio | Property, business, corporate income | Cluster organization, cluster fund | Increment in the cluster's tax base | Diversion from the wider jurisdiction |
| [Technology indigenization](/view.html?p=notes/social/collective/governance/domain/research/technology-indigenization.md) | Firm or portfolio | Corporate income, VAT | Absorption fund, transfer hub | Increment from localised production and capability | Long horizon; the increment may be captured abroad |
| [Export promotion and FDI](/view.html?p=notes/social/collective/governance/domain/market/export-promotion.md) | Firm or portfolio | Corporate income, payroll, property | Export fund, [promotion agency](/view.html?p=notes/social/collective/governance/actor/instance/development/promotion-agency.md) | Increment from new exports or retained FDI | Firm mobility; transfer pricing; exports are VAT zero-rated |
| [Skills and human capital](/view.html?p=notes/social/collective/governance/domain/education/skills-and-placements.md) | Firm or portfolio | Payroll, income tax | Training fund, employer consortium | Increment from employment and wage growth | Weak link between training and the tax base |
| [Infrastructure and urban development](/view.html?p=notes/social/collective/governance/writing/informe/tax-revenue-backed-financing.md) | Area | Property, business tax | District authority, development corporation | The TIF increment | Baseline manipulation, diversion |
| [Regional development](/view.html?p=notes/social/collective/governance/domain/urbanism/regional-development-agency.md) | Area | Property, business tax | Regional development agency | Increment in the region's tax base | Cannibalisation across regions |
| [Agricultural and agro-industrial development](/view.html?p=notes/social/collective/governance/domain/production/agricultural-instruments.md) | Area or portfolio | Property, income, VAT | Agricultural fund, producer organization | Increment from processing and market integration | Seasonality; informality |
| [Health security and local manufacturing](/view.html?p=notes/social/collective/governance/domain/health/health-security-instruments.md) | Firm or portfolio | Corporate income, VAT | Health manufacturing fund, mission agency | Increment from local production | Emergency procurement distorts the baseline |
| [Digital adoption and computation](/view.html?p=notes/social/collective/governance/domain/computation/computation-policy.md) | Firm or portfolio | Corporate income, VAT | Digital fund, innovation agency | Increment from digital adoption and new services | Measurement; the base shifts across jurisdictions |

These are candidate designs, not documented TILC contracts. The closest operational cases are TIF (area) and pay for success (contracting); the closest finance instruments are the [mother fund](/view.html?p=notes/social/collective/governance/domain/finance/instrument/mother-fund.md) and the [fund of funds](/view.html?p=notes/social/collective/governance/domain/finance/instrument/fund-of-funds.md).

### Where it does not fit

- **Basic research.** The payoff is too distant and the attribution too diffuse for a tax-increment metric; a grant, an endowment or a research council is the right instrument.
- **Pure public goods.** If the activity produces no taxable increment, there is nothing to measure.
- **Redistribution and emergency relief.** The objective is not a tax increment, and linking compensation to one would pervert the purpose.
- **Activities the state cannot measure.** If the tax base is informal or the liability is not traceable, the verification cost exceeds the benefit.

## Design variables

| Variable | Question | Failure mode |
|---|---|---|
| **Base** | Which tax — corporate income, VAT, payroll, property? | A base the agent can shift or the state can redefine |
| **Baseline** | What would have been collected without the action? | A low baseline inflates the increment; a high one kills participation |
| **Attribution** | Firm, portfolio or area? | Attribution disputes, transfer pricing, cannibalisation |
| **Share α** | How much of the increment goes to the agent? | Too high: the state gives away the social return; too low: no participation |
| **Horizon** | Five, ten, twenty years? | Too short: misses the payoff; too long: the commitment outlives the government |
| **Cap and collar** | Windfall cap? Shortfall floor? | Uncapped upside; unbounded state liability |
| **Verification** | Tax authority, independent audit, both? | The agent and the state both have an interest in the number |
| **Legal vehicle** | Contract, statute, appropriation, SPV? | A promise that a future budget can repudiate |
| **Risk bearer** | Who bears the shortfall? | Hidden state liability, or no participation |

## Governance problems

- **Baseline manipulation.** The agent wants a low baseline; the state wants a high one. The number is contestable and often estimated by consultants paid by one side.
- **Attribution.** A firm's tax payment is not separable from its group structure, transfer pricing and other activities. The portfolio level softens this; the firm level does not.
- **Additionality.** The compensation is justified only if the increment would not have occurred otherwise. Without a counterfactual, TILC pays for growth that was coming anyway.
- **Time consistency.** A future government can renegotiate or repudiate the contract. The longer the horizon, the larger the political risk, and the higher the discount the agent applies.
- **Legal authority.** Tax revenue is a general claim of the state. Pledging a share to a private agent requires legislation, an appropriation mechanism and a commitment that survives budgets.
- **State-aid and subsidy review.** A payment linked to a firm's tax contribution can be a disguised subsidy. The compensation must be for a measurable incremental effect, not for the act of investing.
- **Measurement and audit.** The tax authority is the natural meter, but it is also the payer. Independent verification is necessary and expensive.
- **Capture.** The intermediary that selects firms and the evaluator that measures them can converge. The contract needs separation of functions.

## What it is not

| Instrument | Difference |
|---|---|
| **TIF** | Area-level TILC: the increment is captured by a district and used to repay debt |
| **Revenue bond** | The increment is pledged to bondholders; TILC pays the agent |
| **Tax credit** | Ex ante, forgone revenue; TILC is ex post, linked to the realised increment |
| **Subsidy** | Paid for the act, not for the measured fiscal effect |
| **Tax-revenue future** | A traded derivative on an aggregate; TILC is a bilateral contract on an attributable increment |
| **Development finance** | The intermediation layer; TILC is the compensation layer on top of it |
| **Pay for success** | The outcome is a social result, not a tax increment; the state pays for the outcome, not a share of it |

## Relation to pay for success

Pay for success (PFS), and its most common form the social impact bond (SIB), is the closest operational analogue for the **contracting** form. In a PFS arrangement, the government agrees to pay for a verified social outcome, investors provide the upfront capital, an intermediary delivers the service, and an independent evaluator decides whether the outcome was achieved. If it was not, the government does not pay and the investors lose their capital.

TILC borrows that structure and changes the metric:

- **Same:** ex post payment, outcome measurement, independent verification, risk transfer to private capital, an intermediary between the state and the producers.
- **Different:** the outcome is a **fiscal increment**, not a social outcome; the payer is the beneficiary of the metric; the metric is controlled by the payer; and the legal authority to pledge tax revenue is the binding constraint.

The PFS literature is therefore the right place to look for the contracting, verification and risk-allocation lessons. The TIF literature is the right place to look for the metric. Neither supplies the combination.

## Design checklist

1. **Define the base.** One tax, one jurisdiction, one liability rule.
2. **Fix the baseline.** Independent estimate, published, with a control group or a pre-period.
3. **Choose the attribution level.** Firm only when the tax is traceable; portfolio when the intermediary is the agent; area when the target is territorial.
4. **Set α, horizon, cap and collar.** State the social return the state retains.
5. **Specify verification.** Tax authority plus independent audit; publish the method.
6. **Establish legal authority.** Statute or appropriation; no promise a future budget can ignore.
7. **Test additionality.** A counterfactual and a "but for" finding that is more than pro forma.
8. **Separate the functions.** Selection, delivery, measurement and payment in different hands.
9. **Provide for renegotiation and termination.** A change of government is a design condition, not an exception.
10. **Publish the results.** The evidence base for TILC is thin; every contract is a case.

## References

- Urban Institute. *What is Pay for Success (PFS)?* [Link](https://pfs.urban.org/discover/content/what-pay-success-pfs.html)
- Urban Institute. *Foundational concepts and terms of pay for success.* [PDF](https://urban.org/sites/default/files/publication/76521/2000562-foundational-concepts-and-terms-of-pay-for-success.pdf)
- OECD. (2016). *Social impact bonds: State of play and lessons learnt.* OECD Publishing. [PDF](https://www.oecd.org/content/dam/oecd/en/publications/reports/2016/06/social-impact-bonds_1c905def/3064b396-en.pdf)
- Gustafsson-Wright, E., Gardiner, S., & Putcha, V. (2015). *The potential and limitations of impact bonds: Lessons from the first five years of experience worldwide.* Brookings Institution.
- Liebman, J. B., & Sellman, A. (2013). *Social impact bonds: A guide for state and local governments.* Harvard Kennedy School.
- Dye, R. F., & Merriman, D. F. (2000). The effects of tax increment financing on economic development. *Journal of Urban Economics*, 47(2), 306–328.
- Briffault, R. (2010). The most popular tool: Tax increment financing and the political economy of local government. *University of Chicago Law Review*, 77(1), 65–95.
- Weber, R. (2003). Tax increment financing in theory and practice. In S. B. White & R. D. Bingham (Eds.), *Financing economic development in the 21st century.* M.E. Sharpe.
- Lach, S., Neeman, Z., & Schankerman, M. (2021). Government financing of R&D: A mechanism design approach. *American Economic Journal: Microeconomics*, 13(3), 238–272. [IDEAS](https://ideas.repec.org/a/aea/aejmic/v13y2021i3p238-72.html)
- Ugur, M., & Trushin, E. (2023). Information asymmetry, risk aversion and R&D subsidies. *Economics of Innovation and New Technology.* [DOI](https://www.tandfonline.com/doi/full/10.1080/10438599.2022.2119563)
- Hopenhayn, H., Llobet, G., & Mitchell, M. (2006). Rewarding sequential innovators: Prizes, patents, and buyouts. *Journal of Political Economy*, 114(6), 1041–1068. [DOI](https://www.journals.uchicago.edu/doi/10.1086/510562)
- Zhou, X. (2013, September 10). 资本市场的多层次特性 [The multi-layered nature of capital markets]. *People's Daily Finance*. [Article](https://finance.people.com.cn/n/2013/0910/c1004-22863683-3.html)
