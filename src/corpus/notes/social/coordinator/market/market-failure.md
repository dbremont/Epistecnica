---
tags: [note, social, market, economics, market-failure]
---

# Market Failure

> **Market failure** is a situation in which the price mechanism clears but the allocation it produces is not efficient — or in which the market the allocation requires does not exist at all. The diagnosis is always relative to a welfare criterion: it says that the outcome is worse than a feasible alternative, not that the market is broken.

## The standard taxonomy

| Failure | Mechanism | Signature |
| --- | --- | --- |
| **Public goods** | Non-rival and non-excludable goods cannot be sold to individual beneficiaries | Under-provision, free-riding, the good has to be financed collectively |
| **Externalities** | A cost or a benefit escapes the price | Over-production of the negative case, under-production of the positive |
| **Market power** | A seller or a buyer sets price away from marginal cost | Output below the efficient level, deadweight loss, rent |
| **Information asymmetry** | One side knows more than the other before or after the contract | Adverse selection, moral hazard, the market thins or disappears |
| **Incomplete markets** | No instrument exists for a risk that could be shared | Missing insurance, credit rationing, under-investment |
| **Coordination failure** | Each actor is worse off unless the others move first | Multiple equilibria, thin markets, lock-in, under-supplied complements |
| **Merit goods** | Consumption is judged too low for reasons other than efficiency | A normative claim, not an efficiency one — flagged, not smuggled in |

The rows are not independent. Information asymmetry produces incomplete markets, incomplete markets produce coordination failures, and market power distorts the prices that would otherwise reveal where the other failures are. A diagnosis that names one row is usually naming the most visible one.

## The welfare criterion

The first fundamental theorem of welfare economics says that a competitive equilibrium is Pareto efficient when markets are complete, there are no externalities, every actor is a price-taker, and information is symmetric. Market failure is the name for what the theorem does not cover: each row of the table drops one of its assumptions. This is why the diagnosis has to name the assumption — "the market failed" alone says nothing about what would correct it, and a different failure calls for a different instrument.

Efficiency is also not the only criterion, and not the only failure. A market can be efficient and still produce an outcome a polity rejects on distributional grounds; that is a different argument, made in [welfare economics](/view.html?p=notes/miscellanea/discipline/economy/welfare.md), and it does not become a market failure by being urgent.

## Adverse selection: the insurance case

Information asymmetry before contracting produces **adverse selection**: the informed side knows a characteristic that changes the cost or value of the exchange, and the uninformed side cannot price it directly. Akerlof's lemons model shows the mechanism in a goods market. Rothschild and Stiglitz (1976) give the canonical competitive-insurance analysis. Suppose buyers differ in risk type — their probability of loss — and each buyer knows its own type while the insurer knows only the distribution. A single pooled premium must cover the average loss, so low-risk buyers pay more than their actuarial cost and high-risk buyers pay less. Low-risk buyers may then prefer less coverage or leave the pool, which raises the average risk of those who remain.

The insurer cannot simply charge each buyer its true cost because the type is hidden. It can instead offer a **menu of contracts** — different combinations of premium, coverage and deductible — and let buyers self-select. High-risk buyers value additional coverage more, so they tend to choose fuller coverage at a higher price; low-risk buyers are more willing to accept a deductible in exchange for a lower premium. In the separating equilibrium, the two types receive different contracts and the low-risk type is only partially insured. A pooled contract is vulnerable to **cream-skimming**: a rival can offer a contract that is profitable only for low-risk buyers and break the pool. Because of that entry threat, the separating menu is the candidate equilibrium, and in some configurations of tastes and risk proportions no pure-strategy competitive equilibrium exists at all.

The failure is therefore not simply that premiums are high or competition is weak. It is that competitive contracts may be unable to sustain the cross-subsidy that a pooled price requires, and the market may thin or unravel. Responses include risk classification and underwriting, compulsory participation, community rating, risk adjustment, reinsurance and public risk pools; each addresses the information problem while creating its own trade-offs in redistribution, risk selection and moral hazard. See [Insurance](/view.html?p=notes/technica/finance/risk/insurance.md) and [Insurance and Risk](/view.html?p=notes/social/collective/governance/domain/finance/insurance-and-risk.md).

## What the diagnosis does not establish

The step from "the market fails" to "the state should fix it" is not contained in the diagnosis. Coase's boundary condition and Demsetz's nirvana fallacy make the same point from two directions: the comparison is not between an imperfect market and an ideal intervention, but between two imperfect arrangements, and the relevant question is which one fails less at the margin. Where property rights are clear and transaction costs low, the parties may correct the externality themselves; where they are not, the correction has to be administered by actors with their own information problems and incentives — the subject of [government failure](/view.html?p=notes/social/collective/governance/failure/government-failure.md).

The empirical question is therefore comparative: the size of the deadweight loss against the cost of the instrument that would remove it. That is measurable in principle and rarely measured in practice, which is why the label is used more often as a justification than as a finding.

## References

- Bator, F. M. (1958). The anatomy of market failure. *Quarterly Journal of Economics*, 72(3), 351–379. https://doi.org/10.2307/1882231
- Samuelson, P. A. (1954). The pure theory of public expenditure. *Review of Economics and Statistics*, 36(4), 387–389. https://doi.org/10.2307/1925895
- Akerlof, G. A. (1970). The market for "lemons": Quality uncertainty and the market mechanism. *Quarterly Journal of Economics*, 84(3), 488–500. https://doi.org/10.2307/1879431
- Rothschild, M., & Stiglitz, J. (1976). Equilibrium in competitive insurance markets: An essay on the economics of imperfect information. *Quarterly Journal of Economics*, 90(4), 629–649.
- Arrow, K. J. (1969). The organization of economic activity: Issues pertinent to the choice of market versus nonmarket allocation. In *The Analysis and Evaluation of Public Expenditure: The PPB System* (Vol. 1, pp. 47–64). U.S. Government Printing Office.
- Coase, R. H. (1960). The problem of social cost. *Journal of Law and Economics*, 3, 1–44. https://doi.org/10.1086/466560
- Demsetz, H. (1969). Information and efficiency: Another viewpoint. *Journal of Law and Economics*, 12(1), 1–22. https://doi.org/10.1086/466657
- [Economic Externality](/view.html?p=notes/social/coordinator/market/externality.md) — the mechanism behind the second row
- [Public Good](/view.html?p=notes/social/good/public-good.md) — the good the first row is about
- [Market System](/view.html?p=notes/social/coordinator/market/market-system.md) — the coordinator whose failure this names
- [Government Failure](/view.html?p=notes/social/collective/governance/failure/government-failure.md) — the other side of the comparison
- [Public Economics](/view.html?p=notes/miscellanea/discipline/economy/public.md) — the branch that designs the corrections
