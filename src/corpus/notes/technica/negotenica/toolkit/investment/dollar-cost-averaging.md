---
tags: [note, firm, finance, investment, technique]
qa:
 - If dollar-cost averaging lowers the average price paid per share, why does it not raise the expected return?
 - When is a fixed-amount purchase plan the only available strategy rather than a chosen one?
 - Does automating contributions change the investor's behaviour, or only the timing of the same decision?
---

# Dollar-Cost Averaging

> **Dollar-cost averaging (DCA)** is an investment technique that buys a fixed monetary amount of an asset at fixed intervals, whatever the price is at the time. The investor chooses two parameters — the amount and the frequency — and nothing else.

> Its claim on the investor's attention comes from a small arithmetic fact: because a fixed sum buys more shares when the price is low, the average cost per share is the harmonic mean of the purchase prices, which is below the arithmetic mean. What that fact does and does not imply is the whole subject of this note.

## Definition and Mechanics

The technique was named by Benjamin Graham in *The Intelligent Investor* (1949): the practitioner invests the same number of dollars in common stocks each month or each quarter, so that more shares are bought when prices are low than when they are high (Graham, 1949). It is also called pound-cost averaging, unit-cost averaging or the cost-average effect.

Let `A` be the fixed amount, `P_t` the price at purchase `t`, and `N` the number of purchases. The shares bought at `t` are `A / P_t`, so:

```
total shares   = A · Σ (1 / P_t)
total invested = N · A
average cost   = total invested / total shares = N / Σ (1 / P_t)
```

That last expression is the **harmonic mean** of the prices. Since the harmonic mean is never above the arithmetic mean, the average cost of the shares bought is never above the average price observed — the "cost average effect". The return on the total amount invested, measured against the final price `P_F`, is:

```
r = P_F / harmonic_mean(P) − 1
```

The effect is easiest to see in a round trip. Investing $1,000 at each of five prices — 100, 80, 60, 80, 100 — buys 10, 12.5, 16.67, 12.5 and 10 shares, 61.67 shares in total. The arithmetic mean price is 84; the average cost is 5,000 / 61.67 = **81.08**. If the final price is 100, the position is worth $6,167 and the return is 23.3%. A fixed-share plan buying 10 shares at each price would have bought 50 shares at an average cost of 100, and would have made nothing.

> The comparison is deliberately against a **fixed-share** plan, not against a lump sum. Buying a fixed number of shares is the alternative that DCA mathematically dominates; buying everything at the start is a different decision, taken under a different information set.

## What It Does Not Do

DCA does not create return out of volatility. It converts a single entry decision into an average of entries, and the price of that averaging is that the money not yet invested sits in cash. In a market that rises over the purchase period, DCA buys fewer shares than an immediate lump sum and ends with less; in a market that falls, it does better. The expected result therefore depends on the drift of the asset, not on the averaging itself.

Under standard expected-utility assumptions with a known lump sum available today, DCA is **sub-optimal**: it delays exposure to an asset with a positive expected return, and the delay is a cost, not a benefit (Constantinides, 1979). The empirical work reaches the same conclusion: staged entry underperforms immediate investment in most periods (Knight & Mandell, 1992/93; Rozeff, 1994). The technical name for the correct framing is that DCA is a way of **taking risk later**, not a way of taking less risk.

## The Windfall Confusion

Most of the modern argument about DCA is about a different strategy. When an investor receives a lump sum — an inheritance, a bonus, an insurance payout — and spreads its investment over months, that is a **systematic implementation plan**, not DCA. Vanguard makes the distinction explicitly, and its modelling found that investing the lump sum immediately beat staged entry in roughly two-thirds of the periods tested (Vanguard, 2012). The result is unsurprising: if the asset is expected to rise, waiting is expected to cost.

The confusion matters because the two strategies answer different questions. For a saver whose money arrives as income, there is no lump sum to invest: the choice is between investing each period's surplus now and accumulating it in cash until some later date. DCA is simply the decision to invest it now, on a schedule. The critique of delayed lump-sum deployment does not apply, and citing it as a reason to stop periodic contributions during a decline is a misreading.

What remains true is that **a lump sum that already exists should not be called DCA in order to justify delay**. If the delay is chosen, it should be justified as what it is: a purchase of regret insurance, paid for with expected return.

## Costs and Frequency

The frequency is an optimisation, not a ritual. Each purchase has a fixed cost — brokerage, spreads, administrative charges — and the cost per dollar invested falls as the interval lengthens, while the cost of holding cash rises with it. The trade-off has an interior optimum.

The standard worked example: a $20 brokerage charge on a $500 fortnightly contribution is 4% of the amount invested, against an expected fortnightly return of about 0.23% on an asset yielding 6% a year. Moving to a four-week interval halves the charge to 2% and doubles the expected return to 0.46%. The optimum in that example falls around ten weeks, where the charge is about 0.8% and the expected return about 1.15%.

The problem disappears where the fee is a flat proportion of the amount, or where the vehicle — an index fund, a retirement plan, a payroll deduction — charges no transaction fee. In those cases the frequency is set by the income cycle, and the default should be as soon as the money is available.

Tax adds a second constraint in some jurisdictions: many purchases create many tax lots, and the ordering rules for disposals can turn a simple plan into a bookkeeping problem. That is a reason to consolidate, not a reason to stop.

## Variants and Neighbours

- **Value averaging** targets a portfolio-value path rather than a fixed contribution: the investor buys more after a fall and may sell after a rise. It is a stronger intervention, and it can require capital or sales that DCA never does (Edleson, 2007).
- **The constant-dollar plan** rebalances a portfolio back to fixed weights. It is a rebalancing rule, not a contribution rule; the two are often confused because both trade against price movements.
- **Dip buying** is discretionary market timing. It has no schedule and no rule, and it is what DCA exists to replace.
- **Automatic contribution** is the operational form: a payroll deduction or a standing transfer. Its value is that it removes the decision, not that it improves the arithmetic.

## The Behavioural Reading

The technique survives because it solves a behavioural problem, not an arithmetic one. Investors evaluate outcomes frequently and dislike losses more than they like equivalent gains (Benartzi & Thaler, 1995); a single entry into a volatile asset exposes them to one drawdown at one date, and the regret of that date can end the plan. Spreading the entry spreads the regret, and a rule that runs without a decision removes the moment at which the investor would have to choose.

That is a real benefit, and it is not measured by the return formula. The right comparison for a behavioural device is not "DCA versus the optimal policy" but "DCA versus what this investor would actually do otherwise" — which is often nothing, or a purchase abandoned after the first fall. On that comparison DCA can win even when it loses on expected return.

## Where It Applies

Dollar-cost averaging is the correct default for an investor whose investable money arrives periodically as income, who wants the plan to run without intervention, and whose vehicle has low or proportional transaction costs. It is the wrong tool for deploying an existing lump sum, where immediate investment is the better expected policy and staged entry should be defended as insurance rather than described as averaging. And it is not a substitute for the decisions that actually determine the outcome: what to hold, how much risk to take, and how the portfolio is diversified.

## References

- Graham, B. (1949). *The intelligent investor*. Harper & Brothers.
- Constantinides, G. M. (1979). A note on the suboptimality of dollar-cost averaging as an investment policy. *Journal of Financial and Quantitative Analysis, 14*(2), 443–450.
- Knight, J. R., & Mandell, L. (1992/93). Nobody gains from dollar cost averaging: Analytical, numerical and empirical results. *Financial Services Review, 2*(1), 51–61.
- Rozeff, M. S. (1994). Lump-sum investing versus dollar-averaging. *Journal of Portfolio Management, 20*(2), 45–50.
- Benartzi, S., & Thaler, R. H. (1995). Myopic loss aversion and the equity premium puzzle. *Quarterly Journal of Economics, 110*(1), 73–92.
- Edleson, M. E. (2007). *Value averaging: The safe and easy strategy for higher investment returns*. Wiley.
- Vanguard. (2012). *Dollar-cost averaging just means taking risk later*. Vanguard Research.
- Wikipedia. (2026). [Dollar-cost averaging](https://en.wikipedia.org/wiki/Dollar-cost_averaging).
- [Investment toolkit](/view.html?p=notes/technica/negotenica/toolkit/investment/readme.md) — the shelf this technique belongs to.
- [A Guide to Wealth Preservation](/view.html?p=notes/technica/autoregia/personal/a-guide-to-wealth-preservation.md) — the personal-finance frame.
