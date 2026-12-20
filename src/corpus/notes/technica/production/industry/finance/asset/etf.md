---
tags: [note, finance]
---

# ETF (Exchange-Traded Fund)

> An **ETF (Exchange-Traded Fund)** is an exchange-traded pooled investment vehicle whose shares give a pro-rata claim on a portfolio — usually an index, basket or commodity — and trade intraday on an exchange like a stock. It is a **financial product** and fund vehicle, not a company or a service.

## Structure and mechanism

- **The fund** — a trust or investment company holds the portfolio (equities, bonds, commodities, futures or derivatives) and issues shares against it.
- **Creation and redemption** — only **authorized participants** (typically large broker-dealers) transact directly with the fund, in large blocks called creation units. They deliver a basket of the underlying assets (in-kind) or cash and receive ETF shares, and reverse the operation to redeem.
- **The secondary market** — investors buy and sell the listed shares on an exchange at a market price set by supply and demand, not at the fund's NAV.
- **NAV** — the per-share net asset value of the fund's holdings. The two prices are tied together by creation/redemption arbitrage.
- **ETF interest** — the investor owns a share in the fund; in a physical ETF the fund owns the underlying assets, so the direct claim is on the pooled vehicle.

## Replication and types

| Dimension | Forms |
| --- | --- |
| **Exposure** | Equity, bond, commodity, currency, real estate, commodity futures, crypto |
| **Replication** | **Physical** — holds the assets directly, by full replication or sampling; **Synthetic** — gets exposure through a total-return swap with a counterparty |
| **Management** | **Passive/index** tracks a published index; **Active** lets a manager select holdings; **Smart beta** rules-based factor tilts |
| **Coverage** | Broad market, sector, industry, thematic, country/region, factor, ESG |
| **Payoff** | **Leveraged** and **inverse** ETFs target a multiple or negative multiple of the daily return of an index or asset |
| **Structure** | Open-end ETF (the standard US form); grantor trust, unit investment trust or commodity pool; exchange-traded note (ETN, a debt obligation rather than a fund) and exchange-traded commodity |

## Costs, pricing and risks

- **Expense ratio** — the annual management charge deducted from the fund.
- **Tracking difference** — the gap between the ETF's return and its index, from fees, sampling, cash drag, rebalancing and withholding taxes.
- **Bid-ask spread and premium/discount** — trading costs and the gap between market price and NAV.
- **Securities lending** — the fund may lend portfolio securities for a fee and bears the borrower-default risk.
- **Counterparty risk** — synthetic ETFs depend on the swap provider, mitigated by collateral but not eliminated.
- **Leverage and path dependence** — leveraged and inverse ETFs reset daily, so their return over longer periods can differ sharply from the multiple of the underlying's cumulative return.
- **Underlying liquidity** — in stress, a portfolio of illiquid bonds or small caps can trade at a wide discount to NAV while arbitrage is impaired.
- **Closure** — the issuer can close a fund and liquidate the shares, forcing a taxable exit.

## ETF versus mutual fund

| Feature | Open-end mutual fund | ETF |
| --- | --- | --- |
| Trading | Once daily at the end-of-day NAV | Intraday on an exchange at market price |
| Primary-market access | Investors buy/redeem with the fund at NAV | Only authorized participants create/redeem in kind |
| Pricing | NAV | Market price, arbitraged toward NAV |
| Costs | Expense ratio, often a sales load | Expense ratio, brokerage commission and spread |
| Tax treatment (US) | Redemptions by the fund can realize capital gains for remaining holders | In-kind creation/redemption typically avoids realization of capital gains in the fund |
| Minimum | Often a minimum investment | One share |

See [Mutual Fund](mutual-fund.md) for the wider family, including closed-end funds and unit trusts.

## Why they matter

ETFs package an index, sector, factor or commodity into one exchange-traded line: low cost, transparency, intraday liquidity and tax efficiency in a single vehicle. That same structure links primary-market arbitrage, index flows, securities lending and derivative exposure — so an ETF is both a simple access product and a transmission channel between its underlying assets and the trading venues where it is bought and sold.

## QA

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

## Related

- [Mutual Fund](mutual-fund.md) — the pooled fund family the ETF belongs to
- [Security](security.md) · [Share](share.md) · [Derivative](derivative.md) · [Bond](bond.md)
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) — the industry this asset sits in
- [Investment](/view.html?p=notes/technica/finance/investment/readme.md) — the investment shelf covering funds, portfolios and asset allocation

## References

- [Exchange-traded fund — Wikipedia](https://en.wikipedia.org/wiki/Exchange-traded_fund)
- [Net asset value — Wikipedia](https://en.wikipedia.org/wiki/Net_asset_value)
- [Authorized participant — Wikipedia](https://en.wikipedia.org/wiki/Authorized_participant)
- [Exchange-Traded Funds (ETFs) — U.S. Securities and Exchange Commission](https://www.sec.gov/resources-for-investors/investor-alerts-bulletins/ib_exchangetradedfunds)
- [Exchange-Traded Funds — Investment Company Institute](https://www.ici.org/etf)
