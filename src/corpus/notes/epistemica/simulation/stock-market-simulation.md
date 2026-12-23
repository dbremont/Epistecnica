---
tags: [note, epistemica, simulation, finance]
---

# Stock Market Simulation

> A **stock market simulation** generates the joint evolution of many stocks, their sectors and sub-sectors, and the aggregate market — here as a seeded synthetic US equity market that runs in the browser in the [Stock Market Simulation Playground](/corpus/notes/epistemica/playground/stock-market-simulation-playground.html). No real market data is used; the point is to watch the market, the sectors and the sub-sectors rotate day by day.

## Aspects

The model carries the market's structure and its observables at three levels:

| Aspect | What the simulation carries |
| --- | --- |
| **Market** | Total-market index, cap-weighted across all stocks, from 100 at the start date; daily return; VIX proxy from 20-day realised volatility; breadth (share of stocks above their 50-day average); advancers and decliners. |
| **Sectors** | Eleven GICS sectors as disjoint, exhaustive bundles of stocks, each with an indicative market weight, a sector ETF ticker and a sector return. Together they partition the market, so the index return is the weighted sum of the sector returns. |
| **Sub-sectors** | Thirty-two sub-industries (the GICS industry/sub-industry level, approximated) nested inside the sectors, each holding a cap-weighted set of representative stocks. |
| **Stocks** | Individual simulated stocks — the minimal elements — with market beta, sector loading, sub-industry loading and idiosyncratic volatility. |
| **Rotation** | Sectors and sub-sectors change leadership over time: the sector factor's drift follows a slow cycle, so ranking sectors by trailing return shows a moving order rather than a fixed one. |
| **Time** | Trading days from a fixed calendar, played at daily (minimum) resolution, with weekly or monthly steps available; playback speed, pause, step, restart and a timeline scrubber. |

## Strategies

Strategies here are the **generation strategies** of the simulation, not investment strategies. Investment strategies (momentum, contrarian rotation, a defensive relocation overlay, transaction costs, allocations) were deliberately left out: the page simulates the market, not a portfolio.

| Strategy | How it works |
| --- | --- |
| **Hierarchical factor generation** | Each stock's daily return is a linear combination of a common market factor, its sector factor, its sub-industry factor and an idiosyncratic term, so co-movement rises as the level widens. |
| **Regime-switching market** | The market factor follows a two-state Markov chain — calm and stress — with different drift and volatility in each, plus rare negative jumps. It produces volatility clustering and drawdowns without a fixed schedule. |
| **Rotation cycles** | Each sector's drift carries a slow cosine cycle with its own period, amplitude and phase; sectors therefore lead and lag in turn, and the sector-ranking chart shows the rotation. |
| **Cap-weighted aggregation** | Stock returns aggregate by market-cap weight into sub-industries, sectors and the index, keeping the index as the weighted sum of its sector bundles. |
| **No-look-ahead playback** | The whole path is generated up front from the seed, then revealed one step at a time; every statistic and chart uses only days up to the cursor. |

## Techniques

- **Seeded randomness** — `mulberry32` for uniform draws and Box–Muller transforms for normal draws, so a seed reproduces the whole market.
- **Markov regime transitions** — constant daily switch probabilities between the calm and stress states; stress adds negative drift, higher volatility and a VIX premium.
- **Sector rotation term** — `drift_s + amp_s · cos(2π t / (period_s · 252) + phase_s)` in annual units, scaled to days.
- **Volatility proxy** — 20-day realised index volatility annualised and mapped to a VIX-like scale; unlike the true VIX it uses realised rather than option-implied volatility.
- **Breadth and advancers/decliners** — for each stock, whether its price is above its rolling 50-day average (prefix sums make this linear in the horizon), and the daily count of up versus down stocks.
- **Rotation ranks** — every day each sector is ranked by its trailing 21-trading-day return; the rank lines form a bump chart.
- **Live boards** — DOM tiles for sectors and sub-sectors, tinted by the sign and size of the day's return.
- **Playback loop** — `requestAnimationFrame` with a time accumulator; resolution sets the step in trading days (1, 5 or 21), speed sets steps per second, and the drawing is throttled while the simulation clock advances.

## Limits

- The GICS tree, weights and ETF mapping are approximate and synthetic; the market is not calibrated to historical data.
- Sectors are a *partition* (disjoint and exhaustive), not statistically orthogonal factors; sector returns remain correlated.
- The VIX proxy is realised-volatility based, not option-implied, and the model has no options market.
- Parameters (regime probabilities, rotation periods, sector vols, jumps) are chosen for a legible simulation; changing them changes the story.
- The simulation is an epistemic instrument for watching structure and rotation, not a forecast, a valuation model or investment advice.

## See also

- [Stock Market Simulation Playground](/corpus/notes/epistemica/playground/stock-market-simulation-playground.html) — the live notebook.
- [Simulation](/view.html?p=notes/epistemica/simulation/simulation.md) — the epistemic reading of simulation (ontology, dynamics, execution).
- [Playground](/corpus/notes/epistemica/playground/index.html) — the notebook index.
- [Financial Data Visualization Catalog](/view.html?p=notes/technica/finance/visual-projection/readme.md) — graph forms for financial data (line, area, rank-change, drawdown, breadth).
- [Relative Rotation Graph](/view.html?p=notes/technica/finance/visual-projection/relative-rotation-graph.md) — the benchmark-based rotation picture this simulation mirrors.

## References

- S&P Dow Jones Indices & MSCI. *Global Industry Classification Standard (GICS)*. https://www.msci.com/our-solutions/indexes/gics
- Cboe Global Indices. *VIX Index Methodology White Paper*. https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf
- Hamilton, J. D. (1989). A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle. *Econometrica*, 57(2), 357–384. https://doi.org/10.2307/1912559
- Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*, 33(1), 3–56. https://doi.org/10.1016/0304-405X(93)90023-5
- Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity. *Journal of Econometrics*, 31(3), 307–327. https://doi.org/10.1016/0304-4076(86)90063-1
