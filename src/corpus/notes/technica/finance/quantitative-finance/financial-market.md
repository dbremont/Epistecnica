---
tags: [note, finance, quantitative-finance, market]
---

# Financial Market

> The market ontology of the quantitative-finance shelf: the market space, the mechanisms through which positions are taken, the actors whose positions are observable, the processes that generate phenomena, and the documented regularities. The social-instance reading is [Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md).

## Market Space

> Which are the types of financial markets?

| **Category** | **Market Type** | **Market(s)** | **Asset(s)** | **Description** |
| --- | --- | --- | --- | --- |
| **Equities** | Cash Equity Markets | NYSE, NASDAQ, LSE, TSE | Common stock, preferred stock | Markets where ownership claims in companies are issued and traded. |
|  | Equity Derivatives | CBOE, Eurex | Equity options, index options, dividend futures | Derivatives on individual equities or equity indexes for hedging, leverage, or volatility trading. |
| **Fixed Income** | Government Bond Markets | U.S. Treasury, JGB, Bund | Bills, notes, bonds | Sovereign debt markets providing benchmark yields and risk-free curves. |
|  | Corporate Bond Markets | USD IG/HY, Eurobond market | IG bonds, HY bonds | Markets for corporate borrowing via publicly issued debt. |
|  | Municipal & Agency Debt | Muni markets, Agencies | Municipal bonds, supranational debt | Debt issued by local governments or global institutions. |
|  | FI Derivatives | CME, OTC swaps | Interest-rate swaps, bond futures | Markets for hedging or speculating on interest rates, duration, and yield curves. |
| **FX** | Spot FX | Interbank FX market | Currency pairs (EUR/USD, USD/JPY) | Global OTC market for immediate exchange of currencies. |
|  | FX Derivatives | CME, OTC | FX forwards, futures, options, NDFs | Markets for hedging currency exposure or trading FX volatility. |
| **Commodities** | Physical Commodity Markets | Metals and energy hubs | Gold, oil, natural gas, grains | Markets for real goods used in production or consumption. |
|  | Commodity Derivatives | CME, ICE | Commodity futures, options | Financial contracts that track commodity prices without physical delivery. |
| **Money Markets** | Interbank Markets | LIBOR/SOFR-linked markets | Overnight funds, repo | Short-term liquidity markets between banks and institutions. |
|  | Short-term Instruments | Treasury bills, CP markets | T-bills, commercial paper, CDs | Very short-term, low-risk debt instruments for cash management. |
|  | Repo & Reverse Repo | U.S. repo market | Collateralized loans (Treasuries, MBS) | Secured short-term funding markets enabling liquidity and leverage. |
| **Derivatives** | Exchange-Traded Derivatives | CME, CBOE, Eurex | Futures, options | Standardized contracts traded on regulated venues with central clearing. |
|  | OTC Derivatives | Interdealer markets | Swaps, forwards, structured notes | Customized bilateral contracts for hedging or structured exposures. |
|  | Private Equity & VC | PE/VC funds | Private company equity | Non-public markets for ownership stakes in private firms. |
|  | Private Credit | Direct lenders | Senior loans, mezzanine debt | Lending outside public debt markets, often bespoke and illiquid. |
|  | Real Estate Markets | REITs, property exchanges | Residential, commercial real estate | Markets for real assets producing rental cash flows or appreciation. |
|  | Infrastructure | Infra funds, SWFs | Toll roads, utilities, concessions | Long-lived cash-flow assets owned by institutional investors. |
| **Digital Assets** | Crypto Spot Markets | Binance, Coinbase, DEXes | BTC, ETH, L1/L2 tokens | Markets for decentralized digital currencies and tokens. |
|  | Crypto Derivatives | Deribit, CME | Perpetual swaps, futures, options | Highly leveraged derivatives with novel mechanisms (funding rates). |
|  | Tokenized Asset Markets | On-chain RWA platforms | Tokenized bonds, equities, RWAs | Blockchain-based tokens representing real-world financial assets. |

## Investment Mechanism

| Market | Asset | Investment Mechanism | Description |
| --- | --- | --- | --- |
| Stock Market | Stocks | Long Position | Buying shares to profit from price appreciation and dividends. |
|  | Stocks | Short Selling | Borrowing and selling shares to profit from price declines; obligation to return shares. |
|  | Stocks / ETFs | Derivatives (Options) | Contracts giving the right or obligation to buy/sell assets at a set price in the future. |
|  | Stocks / ETFs | Margin Trading | Using borrowed funds to amplify potential returns (and risks). |
|  | Bonds | Long Position | Buying bonds to earn interest and potential price appreciation. |
|  | Bonds | Bond Futures / Swaps | Derivative contracts to hedge or speculate on interest rate movements. |
| Commodity Market | Commodities | Futures / Options | Contracts to buy or sell physical commodities at a future date and price. |
| Forex Market | Currencies | Spot Trading | Buying and selling currency pairs for profit from exchange rate fluctuations. |
| Forex Market | Currencies | Forward / Futures | Contracts to exchange currencies at a predetermined rate in the future. |
| Any Market | Multiple Assets | Arbitrage | Exploiting price differences across markets or instruments for risk-free profit. |
|  | Multiple Assets | ETFs / Mutual Funds | Pooled investment vehicles providing diversified exposure to selected assets. |
|  | Multiple Assets | Hedge Funds / Funds of Funds | Investment vehicles using advanced strategies, often including leverage and derivatives. |

## Market Actors

> Who participates, and what does the public record actually reveal about their positions?

### 13F Filings

A 13F institutional portfolio is primarily a snapshot of state, not an observation of the trading dynamics.

- [Form 13F](https://en.wikipedia.org/wiki/Form_13F)
- [Situational Awareness LP portfolio](https://www.nasdaq.com/market-activity/institutional-portfolio/situational-awareness-lp-1324715)

What is covered by the 13F report and law? What must funds tell the SEC, and what do they not tell?

13F does not cover every financial asset. It primarily includes:

- U.S.-exchange-traded stocks
- certain ETFs
- closed-end funds
- certain convertible securities
- certain equity options
- certain warrants

| Question | 13F? |
| --- | --- |
| Does the fund own NVDA? | **Yes, if reportable** |
| How many shares at quarter-end? | **Yes** |
| Approximate market value? | **Yes** |
| Which class of security? | **Yes** |
| Long stock position? | **Yes** |
| Exact purchase date? | **No** |
| Exact purchase price? | **No** |
| Exact sale date? | **No** |
| Individual trades during quarter? | **No** |
| Trading frequency? | **No** |
| Intraday activity? | **No** |
| Short stock positions? | **No** |
| Net long/short exposure? | **No** |
| Written options? | **No** |
| Complete derivatives exposure? | **No** |
| Cash balance? | **No** |
| Private investments? | **No** |
| Investment thesis? | **No** |
| Stop losses / entry rules? | **No** |
| Position changes between quarter-ends? | **No** |

## Market Process Catalog

| Level | Fundamental process | Observable phenomena it can generate |
| --- | --- | --- |
| **1** | **Order flow / trading** | price changes, volume, spreads, impact |
| **2** | **Liquidity provision** | bid-ask spread, depth, price impact, liquidity crises |
| **3** | **Information arrival & incorporation** | jumps, volatility, post-event drift, reversals |
| **4** | **Belief formation / updating** | trends, disagreement, over/underreaction |
| **5** | **Position formation** | accumulation, crowded trades, momentum, reversals |
| **6** | **Leverage & financing** | forced selling, deleveraging, volatility amplification |
| **7** | **Risk transfer / hedging** | derivatives flows, volatility dynamics, dealer effects |
| **8** | **Arbitrage / relative-value activity** | convergence, mean reversion, price relationships |
| **9** | **Portfolio rebalancing** | predictable flows, closing/opening effects, cross-asset effects |
| **10** | **Strategic interaction** | squeezes, liquidity withdrawal, adverse selection |
| **11** | **Institutional constraints** | benchmark effects, mandates, limits, regulatory flows |
| **12** | **Macro/real-economy adjustment** | rates, earnings, inflation, credit, currencies, risk premia |

### Cycles

> How do cycles work?

Cycles are the temporal structure of the processes above. The methods used to detect them are catalogued in [Technique: Cyclicality Methods](/view.html?p=notes/technica/finance/quantitative-finance/technique/readme.md#sec-cyclicality-methods).

## Market Phenomena

### Forced Selling

A forced-selling cascade is the canonical phenomenon generated by the leverage-and-financing process: a leveraged position meets a margin call, the broker liquidates, the liquidation pushes prices further, and the next position is marked against the new price. The following case is a concrete instance.

```jsx
Leopold Aschenbrenner's Situational Awareness LP sold its entire public equity portfolio to Ken Griffin's Citadel after steep losses, ending one of the most dramatic hedge fund stories of the year. The fund had grown from $225 million at its September 2024 launch to roughly $45 billion at peak in July 2026, posting gains of approximately 439% in the first half of the year. Running 4x leverage, long AI hardware names including $SKHY, $MU, $SNDK, and $NBIS while short software stocks, the fund was hit from both sides when AI hardware crashed and software squeezed simultaneously. Goldman, BofA, and JPMorgan issued margin calls. The fund retains an estimated $5 billion Anthropic stake and will continue as a private investment vehicle.

This is the single most important structural explanation for July's memory selloff. A fund that peaked at $45 billion, leveraged 4x across the exact same names that retail and institutional AI bulls owned, became the largest forced seller in the market over the past month. The waterfall declines in $SNDK, $SKHY, and $MU were not purely sentiment driven. They were mechanically driven by one of the biggest margin calls in recent hedge fund history hitting the most concentrated corner of the AI trade simultaneously.

The fact that Citadel absorbed the entire public equity book in a single transaction is the clearing event the market needed. The largest identifiable source of forced selling pressure is now gone, which directly explains today's relief bounce. Citadel bought these positions at distressed prices, effectively transferring ownership from a forced seller to one of the most sophisticated buyers on the street. Whether that marks a durable bottom depends on what comes next in fundamentals, but the structural overhang that made every bounce fail in July has now been removed.
```

## Documented Market Regularities

| Category | Pattern | Representative Paper | Current Status (2026) |
| --- | --- | --- | --- |
| Valuation | **Value** (low P/E, low P/B, low EV/EBITDA) | Security Analysis; Eugene Fama & Kenneth French (1992) | **Robust**, but substantially weaker since ~2007; still widely used in multi-factor investing. |
| Momentum | **Price Momentum** | Narasimhan Jegadeesh & Sheridan Titman (1993) | **One of the strongest and most persistent anomalies.** |
| Reversal | **Long-term Reversal** | Werner De Bondt & Richard Thaler (1985) | **Supported**, although sensitive to methodology and horizon. |
| Size | **Small-Cap Effect** | Rolf Banz (1981) | **Much weaker today**; many consider it largely disappeared. |
| Profitability | **Quality / Profitability** | Eugene Fama & Kenneth French (2015) | **Very robust.** |
| Investment | **Conservative Investment** | Fama & French (2015) | **Robust**; now part of the five-factor model. |
| Volatility | **Low-Volatility Anomaly** | Robert Haugen & Nardin Baker (1991) | **Still robust** across many markets. |
| Beta | **Low-Beta Anomaly** | Fischer Black, Jensen & Scholes (1972) | **Well documented**; inconsistent with the CAPM. |
| Earnings | **Post-Earnings Announcement Drift (PEAD)** | Victor Bernard & Jacob Thomas (1989) | **Very robust**, although somewhat reduced after publication. |
| Analyst Forecasts | **Revision Effect** | Louis Chan et al. | **Still supported.** |
| Accruals | **Accrual Anomaly** | Richard Sloan (1996) | **Robust**, though smaller after transaction costs. |
| Share Issuance | **Net Equity Issuance** | Jay Ritter (1991); Pontiff & Woodgate (2008) | **Generally supported.** |
| Buybacks | **Share Repurchases** | Josef Lakonishok & Vermaelen (1990) | **Supported.** |
| Insider Trading | **Insider Purchases** | H. Nejat Seyhun (1986) | **Still predictive**, though weaker. |
| Short Interest | **Short Interest Effect** | Asquith et al. (2005) | **Supported.** |
| Liquidity | **Liquidity Premium** | Yakov Amihud (2002) | **Very robust.** |
| Calendar | **January Effect** | Keim (1983) | **Mostly disappeared.** |
| Calendar | **Day-of-the-Week Effect** | French (1980) | **Largely disappeared.** |
| Calendar | **Turn-of-the-Month Effect** | Ariel (1987) | **Still observable**, but much weaker. |
| Macro | **Dividend Yield Predictability** | Campbell & Shiller (1988) | **Supported for long horizons.** |
| Macro | **CAPE Ratio** | Campbell & Shiller (1998) | **Useful for 10–15 year forecasts**, weak for short horizons. |
| Macro | **Term Spread** | Fama & French (1989) | **Still important** in macro-finance. |
| Macro | **Credit Spread** | Fama & French (1989) | **Robust** predictor of business cycles and expected returns. |
| Volatility | **Volatility Clustering** | Robert Engle (ARCH, 1982); Tim Bollerslev (GARCH, 1986) | **Universally accepted stylized fact.** |
| Distribution | **Fat Tails** | Benoit Mandelbrot (1963) | **Universally accepted.** |
| Distribution | **Leverage Effect** | Black (1976); Christie (1982) | **Very robust.** |
| Correlation | **Correlation Increases During Crises** | Longin & Solnik (2001) | **Well established.** |
| Microstructure | **Bid–Ask Bounce** | Roll (1984) | **Universally accepted.** |
| Microstructure | **Order Flow Persistence** | Hasbrouck (1991) | **Core result** in market microstructure. |
| Behavioral | **Underreaction** | Bernard & Thomas (1989) | **Supported**, especially around earnings. |
| Behavioral | **Overreaction** | De Bondt & Thaler (1985) | **Supported**, especially over long horizons. |

## Observed Reality

```jsx
Observed Reality
│
├── Price Trend (Observable)
│
├── Momentum Pattern (Statistical Phenomenon)
│
└── Underlying Mechanisms (Hidden)
    ├── Herding
    ├── Underreaction to news
    ├── Trend-following funds
    ├── Liquidity shocks
    ├── Dealer hedging
    ├── Forced liquidations
    ├── Market microstructure
    ├── Risk-parity rebalancing
    └── ...
```

## References

- [Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md) — the social-instance reading.
- [Stock Market](/view.html?p=notes/technica/finance/quantitative-finance/stock-market.md) — the equity market.
- [Bond Market](/view.html?p=notes/technica/finance/quantitative-finance/bond-market.md) — the fixed-income market.
- [Quantitative Finance](/view.html?p=notes/technica/finance/quantitative-finance/quantitative-finance.md) — the core domain note.
- [Technique](/view.html?p=notes/technica/finance/quantitative-finance/technique/readme.md) — the technique catalogue.
- [Form 13F](https://en.wikipedia.org/wiki/Form_13F) — the filing behind the actor snapshot.
