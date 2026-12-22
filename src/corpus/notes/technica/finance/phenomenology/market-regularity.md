---
tags: [note, technica, finance, quantitative-finance, market]
---

# Market Regularity

> A **market regularity** is a recurring pattern in prices, returns, volatility, volume or market structure. It states what the market has been observed to do; a trading signal, strategy or indicator is a technique built on that regularity, not the regularity itself.

> The catalog pairs each regularity with its type, description, trading signal, trading strategy, indicator, trigger condition, expected future outcome and a heuristic quality rating. Evidence-based status belongs to [Financial Market → Documented Market Regularities](/view.html?p=notes/technica/finance/phenomenology/financial-market.md#sec-documented-market-regularities), not to this table.

| Market Regularity | Type | Description | Trading Signal | Trading Strategy | Indicator | Condition | Future Outcome | Future Outcome Determinacy | Market Regularity Quality |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Momentum** | Price persistence | Assets that have performed well tend to continue outperforming over intermediate horizons. | Positive momentum | Trend following | RSI, ROC, moving averages | Positive returns over a lookback period | Continued positive returns | — | High |
| **Mean Reversion** | Price reversal | Extreme price deviations tend to revert toward historical averages. | Oversold / overbought | Mean reversion | Z-score, Bollinger Bands, RSI | Price deviates significantly from its mean | Price moves toward mean | — | Medium–High |
| **Breakout Persistence** | Volatility / price | Prices breaking established trading ranges may continue in the breakout direction. | Range breakout | Breakout trading | Donchian Channels, ATR | Price closes beyond resistance/support with confirmation | Directional price expansion | — | Medium–High |
| **Volatility Clustering** | Volatility | Periods of high volatility tend to be followed by high volatility, and low by low. | Volatility expansion / contraction | Volatility trading | ATR, GARCH, realized volatility | Recent volatility deviates from its baseline | Persistence of volatility regime | — | High |
| **Volume-Price Confirmation** | Volume / price | Price movements accompanied by increased volume tend to have stronger participation. | Volume-confirmed movement | Volume-based trend following | OBV, VWAP, relative volume | Price movement accompanied by abnormal volume | Greater probability of continuation | — | Medium |
| **Post-Earnings Drift** | Fundamental / behavioral | Prices may continue adjusting after earnings announcements. | Earnings surprise continuation | Event-driven momentum | EPS surprise, earnings revisions | Earnings exceed or miss expectations | Continued price adjustment | — | High |
| **Overnight Effect** | Temporal | Returns differ systematically between overnight and regular trading sessions. | Overnight return anomaly | Session-based trading | Overnight gap, session returns | Specific session conditions | Systematic return differential | — | Medium |
| **Sector Momentum** | Cross-sectional | Stocks in stronger sectors tend to outperform stocks in weaker sectors. | Sector relative strength | Sector rotation | Relative strength ratio | Sector outperforms benchmark | Continued relative outperformance | — | High |
| **Cross-Asset Correlation** | Intermarket | Certain assets exhibit recurring relationships with other assets. | Intermarket divergence / confirmation | Relative-value trading | Rolling correlation, beta | Relationship deviates from historical behavior | Convergence or renewed correlation | — | Medium |
| **Liquidity Imbalance** | Order flow | Imbalances between buying and selling pressure can predict short-term price movements. | Order-flow imbalance | Order-flow trading | Bid-ask imbalance, order book depth | Persistent imbalance | Short-term directional pressure | — | Medium–High |
| **Short Squeeze** | Positioning | Heavily shorted assets can experience rapid upward movements when short positions are forced to close. | Short-interest / price acceleration | Squeeze trading | Short interest, days to cover | Positive catalyst and rising price | Accelerated upward movement | — | Medium |
| **[Market Regime Persistence](/view.html?p=notes/technica/finance/phenomenology/market-regime.md)** | Regime | Markets tend to remain in certain behavioral regimes for some time. | Regime identification | Regime-dependent allocation | VIX, realized volatility, trend filters | Identified regime remains stable | Persistence of market regime | — | High |
| **Calendar Effects** | Temporal | Certain calendar periods exhibit recurring return patterns. | Seasonal anomaly | Seasonal trading | Calendar returns | Historical seasonal conditions recur | Statistical return differential | — | Low–Medium |
| **Price-Volume Divergence** | Price / volume | Divergence between price movement and volume-based indicators may signal weakening momentum. | Divergence | Reversal / exit strategy | OBV, RSI, MACD | Price makes a new extreme without indicator confirmation | Potential reversal | — | Medium |
| **Insider / Institutional Activity** | Positioning | Certain disclosed institutional or insider transactions may contain information about future asset performance. | Ownership accumulation | Fundamental / positioning strategy | 13F, insider transactions | Significant accumulation under relevant conditions | Potential future outperformance | — | Low–Medium |

> The source table supplies one rating per regularity; it is recorded as **Market Regularity Quality**, and **Future Outcome Determinacy** is left unspecified (`—`).

## Boundaries

> **Regularity is not strategy.** This shelf states what has been observed to recur. The signal, indicator, condition and strategy columns point to the techniques that act on it, which belong to [Technique](/view.html?p=notes/technica/finance/technique/readme.md) and [Trading](/view.html?p=notes/technica/finance/trading/readme.md).

> **Quality is not evidence.** The heuristic ratings here rank how well-defined and tradable a regularity appears; they are not a substitute for the papers and status recorded in [Documented Market Regularities](/view.html?p=notes/technica/finance/phenomenology/financial-market.md#sec-documented-market-regularities). Entries without a documented counterpart remain working candidates.

## References

- [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) — the shelf of market phenomena this catalog belongs to.
- [Market Regime](/view.html?p=notes/technica/finance/phenomenology/market-regime.md) — the temporally persistent modes the Market Regime Persistence regularity refers to.
- [Financial Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md) — the market ontology and the documented regularities with their evidence and status.
- [Technical Analysis](/view.html?p=notes/technica/finance/technique/technical-analysis.md) — the chart and indicator toolkit the signals draw on.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the systematic strategy and signal-evaluation practice.
- [Momentum Investing](/view.html?p=notes/technica/finance/technique/momentum-investing.md) — the best-documented technical regularity and the strategy built on it.
- [Trading](/view.html?p=notes/technica/finance/trading/readme.md) — the execution practice the strategies feed.
