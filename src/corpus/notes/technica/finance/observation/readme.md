---
tags: [note, finance, quantitative-finance, observation]
---

# Observation

> **Observation** in finance is the production of the record a model stands on: the tape records prices, sizes and quotes; filings record fundamentals; and everything else — returns, yields, indices, ratios, adjusted prices — is computed from them. This note fixes what is observed, how it is represented, and why each representation is chosen.

> The practice itself is the [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) shelf: an observation is what the instrument registers, and everything computed from observations is a derived measurement that inherits its sources' errors, adds its own, and must carry its provenance chain. This note is that rule read in finance.

> This is the shelf master: it fixes what is observed and how it is represented, and it indexes the techniques filed below it.

> The price the field models is [Price](/view.html?p=notes/technica/finance/phenomenology/price.md); the models that consume the representation are on the [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md) shelf; the institutions that produce the tape are on the [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) shelf.

## What Is Observed

> Finance observes a market that is already instrumented: every trade and quote is a record, every filing a datum, every macro series a publication. The first question is not which model to fit but which record, at which grain, produced by whom.

| Record | What it carries | Grain | Producer | What it silently assumes |
| --- | --- | --- | --- | --- |
| **Trade print** | Price, size, side, venue, timestamp | Event (ms–µs) | Exchange matching engine | That the trade is *a* price — it is one transaction, and size, venue and latency make it one |
| **Quote (NBBO)** | Best bid and ask with size | Event | Venues plus consolidator | That the quotes were simultaneously live and firm |
| **Reference data** | Symbol, split factor, corporate actions, delisting | Daily | Exchange or vendor | That history was adjusted consistently and once |
| **Filings and fundamentals** | Revenue, earnings, balance sheet, guidance | Quarterly or annual, point-in-time | Issuer, regulator, vendor | That the filing date is the knowledge date |
| **Holdings and flows** | Positions, fund NAV, 13F filings | Quarterly or monthly | Filer | That the reporting lag is ignorable |
| **Macro and alternative series** | Rates, CPI, card spend, satellite, text | Monthly, daily or event | Agency, vendor | That the revision history is the series |

> None of these is a number in the abstract. Each is a record with a grain (event, day, quarter), a producer, and a set of conventions baked in — consolidated versus primary venue, adjusted versus raw, as-reported versus restated. The conventions are part of the datum: a price series is not the market, it is one vendor's settled reading of the market.

> **Observed versus derived.** A price is registered; a return, a yield, an index level, an adjusted price and a ratio are computed. The distinction is not pedantic: an error in the record propagates, and a derived series adds its own. The rule and its consequences are stated once, on the [observation shelf](/view.html?p=notes/epistemica/observation/readme.md#sec-observation-and-derived-measurement); this note applies it.

## From Price to Return

> The price level is the wrong modelling object for almost every purpose, and the reasons are structural:

- **Non-stationary.** The mean and variance drift; a regression on levels is a regression on the sample period, and the coefficient is a statement about the window, not the asset.
- **Unit-bound.** A one-dollar move means different things on a $5 stock and a $500 stock, and nothing at all across assets.
- **Unbounded above, floored at zero.** The distribution is whatever the price level is; there is no common scale to compare, pool or average across.
- **Not comparable.** Across assets, across time, across currencies, the level is a different object each time.

> The return removes all four. It is scale-free, dimensionless and comparable, and it is the quantity capital actually earns: a unit of capital grows to $1 + R_t$. The price is what happened; the return is what it meant to a holder.

> But there are two returns, and choosing one is choosing which operations remain meaningful.

## Why Log Returns

> The price process is multiplicative. Over $T$ periods a unit of capital compounds as

$$1 + R_{0 \to T} = \prod_{t=1}^{T} \left(1 + R_t\right)$$

> Take logarithms and the product becomes a sum:

$$r_t = \ln\!\left(1 + R_t\right) = \ln\!\left(\frac{P_t}{P_{t-1}}\right), \qquad r_{0 \to T} = \sum_{t=1}^{T} r_t$$

> That single identity is the reason log returns exist: they make **time aggregation addition**. Everything else follows from it or from the properties of the logarithm.

| Property | Simple return $R$ | Log return $r$ |
| --- | --- | --- |
| Aggregation over time | Product $\prod (1+R_t)$ | **Sum** $\sum r_t$ |
| Aggregation across assets | **Weighted sum** $\sum w_i R_i$ | $\ln\!\left(\sum w_i e^{r_i}\right) \ge \sum w_i r_i$ |
| Symmetry of a move | $+100\%$ versus $-50\%$ | $+r$ versus $-r$ |
| Compounding | $\prod (1+R_t)$ | $e^{\sum r_t}$ |
| Small moves | $R$ | $r \approx R - R^2/2$ |
| Domain | $R > -1$ | $P > 0$ |
| Reading | Growth of one unit of capital | Continuously compounded rate |

> **Continuous compounding.** A log return is the constant force of growth: $P_T = P_0 e^{r}$, so $r$ is the rate that, compounded continuously, takes $P_0$ to $P_T$ in one step. Summing log returns is summing those forces.

> **The Itô step.** Model the price as geometric Brownian motion, $dS = \mu S\,dt + \sigma S\,dW$. Itô's lemma on $\ln S$ gives

$$d\ln S = \left(\mu - \tfrac{\sigma^2}{2}\right) dt + \sigma\, dW$$

> Two consequences. The log price is a Brownian motion with drift $\mu - \sigma^2/2$ — the correction is why the expected log return sits below the expected simple return by about $\sigma^2/2$. And every model stated on the log price — Black–Scholes, stochastic volatility, the ARMA and GARCH families fitted to returns — inherits the additivity that made it tractable. This is the machinery reason log returns dominate derivatives pricing and risk modelling.

> **The approximation.** Expanding the logarithm, $r = \ln(1+R) = R - R^2/2 + R^3/3 - \cdots$. At daily equity volatility of 1–2% the gap is in the fourth decimal; at a 20% move it is about 2%, and over a long horizon it compounds. The two are nearly interchangeable exactly where the horizon is short and the volatility is low — which is also where the choice costs least.

> **The chart.** Cumulative log return grows linearly under constant growth, so a log-scale price chart shows constant growth as a straight line and a linear chart shows an exponential. The representation is also a reading instrument: a straight line on a log chart is the visual signature of a constant rate.

## When — and When Not

> The representation is chosen by the operation it has to survive. Aggregating *over time* and aggregating *across assets* are the two operations that pull in opposite directions.

| Operation | Representation |
| --- | --- |
| Total return over many periods | Sum of log returns |
| Portfolio return from asset returns | Weighted sum of simple returns |
| Money P&L on a position | $\text{capital} \times R$, or $\text{capital} \times (e^{r} - 1)$ |
| Comparing returns across assets | Either — both are scale-free — but the same one throughout |
| Volatility and its $\sqrt{t}$ scaling | Log returns, from variance additivity |
| Diffusion, option pricing, continuous-time models | Log price |
| Symmetric treatment of up and down moves | Log return |
| The realized return shown to an investor | Simple return |
| An instrument quoted as a rate (yield, spread, policy rate) | A difference in basis points, not a return |
| A series that can be zero or negative (spreads, balances, short P&L below $-100\%$) | A difference, not a log return |

> **The counter-case.** Two assets, equal weights, one doubles and the other halves. The portfolio is $0.5 \cdot 2 + 0.5 \cdot 0.5 = 1.25$: a **$+25\%$** simple return. The log returns are $\ln 2 = 0.693$ and $\ln 0.5 = -0.693$, so their weighted average is **$0$**. The log of the portfolio is $\ln(1.25) = 0.223$, not $0$:

$$\ln\!\left(\sum_i w_i e^{r_i}\right) \ge \sum_i w_i r_i$$

> The inequality is Jensen's, and it is strict whenever the asset returns differ. Use logs to aggregate over *time*; use simple returns to aggregate across *assets*. A backtest that compounds log returns and then reports the total as a simple return, or a portfolio built from averaged log returns, is off by exactly this gap.

> **The rate case.** A yield is not a price: it can be small, zero or negative, and a 10-basis-point move in a yield is a difference, not a return. Credit spreads, policy rates, implied volatilities and balances share the problem. Taking their logarithm is a category error — and a common one in code that treats every series as a price.

## The Rest of the Representation

> A return is the first node of the representation tree, not the whole tree. Each branch below changes what a later number means, and each has to be recorded as part of the chain.

- **Total versus price return.** `R_total = (P_t + D_t)/P_{t−1} − 1`; the price return drops the dividend. A *total-return index* reinvests dividends and is the right object for a long-horizon comparison; a *price index* is the right object when the question is the quote itself.
- **Adjusted close, worked.** On a 2-for-1 split the quoted price halves overnight. The raw series then shows a $-50\%$ return on the split date that no holder experienced. Adjustment divides the pre-split history by the cumulative split factor, so the return series is preserved and the level is rewritten. Adjusted close is therefore a **derived level**: nobody traded at it, and it must not be used as a price (for a strike, a limit or a multiple) without un-adjusting it. Dividend adjustment goes further and folds the payout into the history.
- **Index versus rebased series.** A price index aggregates constituents by a weighting rule (price, cap, equal); a total-return index adds dividends. Rebasing to 100 at $t_0$ makes two series comparable but says nothing about their composition — the level is a convention, the return is the object.
- **Nominal versus real.** `(1 + R_nominal)/(1 + \pi) - 1 \approx R - \pi`; in logs the deflation is a subtraction. Which $\pi$ (CPI, PCE, a sectoral deflator, a currency basket) is a choice, and it is part of the chain.
- **Ratios.** $P/E$ is dimensionless and comparable across firms and time; $E/P$, the earnings yield, is bounded and better behaved as earnings approach zero. A ratio of two positive quantities is not a return, and its denominator is a derived series with its own errors.
- **Excess return.** $r - r_f$, or $R - R_f$: the risk-free must match the horizon, the currency and the compounding convention of the return it is subtracted from. Mixing an annual bond yield with a daily log return produces a number with no meaning.
- **Volatility and $\sqrt{t}$.** For independent returns, $\mathrm{Var}\!\left(\sum_{t=1}^{n} r_t\right) = n\,\sigma^2$, hence $\sigma_n = \sigma\sqrt{n}$: $\sigma_{\text{annual}} = \sigma_{\text{daily}}\sqrt{252}$ for trading days, $\sqrt{12}$ for months. The scaling is a consequence of **independence**, not of returns — autocorrelation and volatility clustering break it, which is why GARCH and realised-volatility estimators exist.
- **Drawdown.** `DD_t = P_t / \max_{s \le t} P_s - 1`: path-dependent, defined on the level, and not improved by a log transform.
- **Currency.** A return in dollars and a return in euros differ by the FX return: `1 + R_usd = (1 + R_local)(1 + R_fx)`, which in logs is a sum. A "global" portfolio's return depends on the numeraire, and the numeraire is a choice.

## The Representation Is the Model's Premise

> Every model states assumptions about the **series**, not about the market: independent, identically distributed, normal, stationary, arbitrage-free. The transformation decides which of those can be true. The log returns of a geometric Brownian motion are exactly normal; its simple returns are log-normal, never negative and heteroskedastic in level. Choose the representation and the model's domain is already chosen.

> Transformations are not neutral. Correlation and higher moments change with the transform; a Sharpe ratio computed on log returns is not the one computed on simple returns (the gap is small at short horizons, but the two must not be mixed); and the expected log return is not the expected simple return:

$$\mathbb{E}[r] = \ln\!\left(1 + \mathbb{E}[R]\right) - \tfrac{\sigma^2}{2}$$

> approximately, from the log-normal relation. A number carried from one representation to the other has to be converted, never copied.

> **Provenance.** The chain — source, adjustment, frequency, transform, window — belongs next to the datum. A return without its chain is not reproducible, and the failure modes below are exactly what an unrecorded chain hides.

## Failure Modes

| Failure | What it does | Where it bites |
| --- | --- | --- |
| **Survivorship** | Drops delisted, failed and merged names | Upward bias in backtests, fund studies and index history |
| **Look-ahead** | Uses information before it was knowable | Restated fundamentals, index membership, announcement and filing dates |
| **Point-in-time** | Uses the latest revision instead of the as-reported value | Earnings, GDP, CPI — revisions are the series |
| **Unadjusted corporate actions** | Splits and dividends appear as returns | A fake $-50\%$ on every split date; unearned dividend yield |
| **Time zones and asynchronous closes** | Returns are measured over non-overlapping windows | Understated correlation at high frequency (the Epps effect) |
| **Stale prices** | Illiquid names quote infrequently | Zero returns, understated volatility and correlation |
| **Bid–ask bounce** | Trade prices alternate between bid and ask | Negative autocorrelation and inflated volatility at tick grain |
| **Missing delisting returns** | The final return is absent | Survivorship again, concentrated at the end of the series |
| **Consolidated versus primary venue** | "The" price differs by vendor | Reproducibility: two studies, two markets |

## QA

- **Is a return an observation?** No. The tape is the observation; a return is a derived measurement that inherits the tape's errors — and adds rounding, adjustment and window choices of its own.
- **Why do risk models use log returns while portfolios use simple returns?** Because they aggregate along different axes. The model aggregates over time (logs add); the portfolio aggregates across assets (simple returns weight). The two are correct for their own axis and wrong for the other.
- **When is the level the right object?** When the question is about the price itself — a limit order, a strike, a threshold, a valuation multiple — and when the unit is the point. Then the level is the datum, and the return is the derived quantity.
- **What breaks first at tick frequency?** The trade price as a price. Bid–ask bounce, asynchronous quotes and venue fragmentation make tick returns mostly microstructure noise; the observation has to step back to a coarser grain, or move to a model of the microstructure itself.

## The Shelf

| Member | What it carries |
| --- | --- |
| [Relational Observation](/view.html?p=notes/technica/finance/observation/relational-observation.md) | Reading a construct that has no instrument of its own through its relations with observable phenomena — risk appetite, liquidity, stress, expectations, positioning — and the assumptions that make the reading valid. |

## References

- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the practice this note applies, and the derived-measurement rule.
- [Time Series](/view.html?p=notes/epistemica/inference/practice/time-series.md) — the inference side: the models fitted to the represented series.
- [Price](/view.html?p=notes/technica/finance/phenomenology/price.md) — the observable the field is about.
- [Stock Price](/view.html?p=notes/technica/finance/phenomenology/stock-price.md) — the equity case.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the practice that consumes the signals derived from these representations.
- [EDGAR Database](/view.html?p=notes/epistemica/observation/dataset/edgar-database.md) — the filing side of the record.
- [Measurement Theory](/view.html?p=notes/epistemica/quantification/measurement-theory.md) — why a representation is a commitment about admissible operations.
- [Metrology](/view.html?p=notes/technica/general/metrology.md) — traceability and calibration, the instrument side of the same question.
- Campbell, J. Y., Lo, A. W., & MacKinlay, A. C. (1997). *The Econometrics of Financial Markets*. Princeton University Press.
- Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. *Quantitative Finance*, 1(2), 223–236.
- Tsay, R. S. (2010). *Analysis of Financial Time Series* (3rd ed.). Wiley.
- Aït-Sahalia, Y., & Jacod, J. (2014). *High-Frequency Financial Econometrics*. Princeton University Press.
- Roberts, F. S. (1979). *Measurement Theory: With Applications to Decisionmaking, Utility, and the Social Sciences*. Addison-Wesley. [Corpus entry](/view.html?p=documents/books/roberts-1979-measurement-theory-addison-wesley.md).
- Hand, D. J. (2004). *Measurement Theory and Practice: The World Through Quantification*. Hodder.
