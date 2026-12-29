---
tags: [note, finance]
---

# ETF (Exchange-Traded Fund)

> An **ETF (Exchange-Traded Fund)** is a financial instrument that aggregates multiple underlying assets into a single tradable security, allowing investors to obtain diversified exposure to a collection of assets through one transaction.

## Characterization

> How to characterize a given ETF?

| Category | Characteristic Element | Description |
|---|---|---|
| **Identification** | Name | Official name of the ETF. |
| | Ticker | Exchange trading symbol. |
| | Issuer | Financial institution responsible for creating and managing the ETF. |
| | Inception Date | Date the ETF was established. |
| **Investment Mandate** | Investment Objective | What the ETF intends to achieve (e.g., track the S&P 500, generate income, preserve capital). |
| | Benchmark | Index or reference portfolio against which performance is measured. |
| | Asset Class | Underlying asset category: equities, bonds, commodities, currencies, etc. |
| | Investment Strategy | Passive indexing, active management, factor investing, momentum, etc. |
| **Portfolio Composition** | Holdings | Individual underlying assets held by the ETF. |
| | Number of Holdings | Total number of underlying positions. |
| | Asset Allocation | Distribution of portfolio value across asset classes. |
| | Sector Allocation | Distribution of exposure across economic sectors. |
| | Geographic Allocation | Distribution of exposure across countries and regions. |
| | Concentration | Degree to which portfolio exposure is concentrated in particular holdings, sectors, or regions. |
| **Construction Methodology** | Weighting Method | How portfolio weights are assigned: market capitalization, equal weighting, price weighting, fundamental weighting, etc. |
| | Selection Criteria | Rules determining which assets qualify for inclusion. |
| | Rebalancing Frequency | How frequently portfolio composition and weights are adjusted.

## QA

### What Is the Logic Behind ETF Gains? How Does an ETF's Aggregation Mechanism Facilitate Revenue Aggregation?

> ...

### Why does an ETF's market price stay close to its NAV?

> Because authorized participants can **create or redeem** large blocks of shares against the underlying portfolio. If the ETF trades above NAV, an authorized participant buys the underlying basket, creates new ETF shares and sells them, pushing the price down toward NAV. If it trades below NAV, the participant buys low-priced ETF shares, redeems them for the underlying assets and sells those, pushing the price up toward NAV.

The mechanism is an arbitrage, not a guarantee: when the underlying basket is illiquid, short-selling is costly, the basket is hard to replicate, or the creation/redemption window is impaired during a stressed market, the premium or discount can persist or widen.

### Is an ETF a security, a fund, or a derivative?

> The answer depends on the layer being named. The ETF is a **fund (investment vehicle)** — its portfolio holds assets. Its listed shares are a **security (ETF interest)** sold to investors and regulated as securities. For a physical ETF the fund owns the underlying assets, so the product is not itself a derivative; for a synthetic ETF the fund holds swaps with a counterparty to obtain the exposure, so a derivative is the **replication mechanism** inside the fund. An exchange-traded note is a different case: it is a debt security, not a fund.

### How do ETFs shape market dynamics?

> ETFs are a **transmission and liquidity layer**, not just passive containers.

- **Flow and rebalancing.** Creation and redemption pass investor inflows and outflows through to the underlying basket, and index funds execute index changes across the close — concentrated demand around rebalance dates.
- **Price discovery.** The ETF often trades more frequently and at tighter spreads than its underlying, especially where the basket includes illiquid bonds or foreign shares; the ETF price can therefore lead the pricing of the underlying.
- **Arbitrage and liquidity transformation.** Authorized participants supply arbitrage liquidity between primary and secondary markets; when hedging or shorting the underlying is expensive, the ETF becomes the cheaper route to a position, and liquidity migrates into the ETF.
- **Stress amplification.** Leveraged and inverse ETFs must rebalance toward the target exposure after large moves, so they can trade with the market's move (sell into declines, buy into rallies). In dislocations, premiums/discounts and heavy index-driven flows can transmit shocks across the market.
- **Concentration and index effects.** Inclusion in a major index determines ETF demand for a security; index-provider decisions and fund flows can move prices and change the shareholder base.

### What makes an ETF riskier than the index it tracks?

> Several distinct sources: **leverage and daily reset** (compounding and volatility decay make holding-period returns path-dependent), **counterparty exposure** in synthetic structures, **securities-lending risk**, **premium/discount and spread risk** when arbitrage breaks down, and **liquidity mismatch** when the underlying assets are less liquid than the ETF's exchange listing implies. An ETF is a wrapper; its risk is the portfolio plus the wrapper's mechanism.


## References

- [Exchange-traded fund — Wikipedia](https://en.wikipedia.org/wiki/Exchange-traded_fund)
- [Net asset value — Wikipedia](https://en.wikipedia.org/wiki/Net_asset_value)
- [Authorized participant — Wikipedia](https://en.wikipedia.org/wiki/Authorized_participant)
- [Exchange-Traded Funds (ETFs) — U.S. Securities and Exchange Commission](https://www.sec.gov/resources-for-investors/investor-alerts-bulletins/ib_exchangetradedfunds)
- [Exchange-Traded Funds — Investment Company Institute](https://www.ici.org/etf)
- [Mutual Fund](mutual-fund.md) — the pooled fund family the ETF belongs to
- [Security](asset/security.md) · [Share](asset/share.md) · [Derivative](asset/derivative.md) · [Bond](asset/bond.md)
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) — the industry this asset sits in
- [Investment](/view.html?p=notes/technica/finance/investment/readme.md) — the investment shelf covering funds, portfolios and asset allocation
