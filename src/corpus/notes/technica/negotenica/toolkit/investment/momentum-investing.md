---
tags: [note, firm, finance, investment, technique, strategy]
qa:
  - Is momentum a risk premium, an anomaly, or a data-mined pattern?
  - Why does momentum crash when a falling market rebounds?
  - Is time-series momentum the same strategy as cross-sectional momentum?
  - How much of the historical premium survives transaction costs and capacity?
---

# Momentum Investing

> **Momentum investing** buys assets whose recent relative performance has been strong and sells or shorts those whose performance has been weak, on the premise that relative performance persists over intermediate horizons. It is a systematic bet on continuation, not a claim that the asset is good, cheap, or fairly valued.

> The strategy is usually a **factor**: a ranking across a universe, a long-short portfolio, and a holding period measured in months. Its most important feature is not the direction of the trade but the horizon. Momentum is documented mainly at three to twelve months, weakens at very short horizons, and tends to reverse over years.

## Two forms of momentum

The word covers two related but distinct constructions.

| Form | Signal | Portfolio | What it assumes |
| --- | --- | --- | --- |
| **Cross-sectional momentum** | An asset's return relative to the other assets in the universe | Long the top-ranked winners, short the bottom-ranked losers | Relative performance persists; winners keep beating losers |
| **Time-series momentum** | An asset's own past return | Long if the past return is positive, short or flat if it is negative | The asset's own direction persists; trend following is the practical form |

Cross-sectional momentum is the version behind the academic **winners-minus-losers (WML)** or **up-minus-down (UMD)** factor. Time-series momentum is the version behind many trend-following and managed-futures programs, where each market is traded on its own signal rather than ranked against the others.

A long-only momentum fund is a tilt, not the factor. It can hold the market and overweight recent winners, but its return also depends on the market's direction and on the other risks it carries. The long-short construction isolates the momentum spread more cleanly, at the cost of shorting, borrow and crowding risk.

> "Momentum" here is the market regularity and the strategy built on it, not physical momentum or technological momentum. The names are false friends.

## Construction

For cross-sectional momentum, a common signal is the cumulative return over a lookback window, with the most recent month skipped:

$$
MOM_{i,t} = \frac{P_{i,t-s}}{P_{i,t-s-L}} - 1,
$$

where $L$ is the lookback in months and $s$ is the skip. The skip avoids the short-term reversal and bid–ask bounce that contaminate the first month after formation. A typical specification uses $L = 3$ to $12$ months, $s = 1$ month, a monthly rebalance, and a holding period of three to twelve months.

The portfolio is then formed by ranking the signal. If $N_t$ is the number of assets in the top and bottom groups, a simple equal-weighted long-short portfolio is

$$
w_{i,t} =
\begin{cases}
+1/N_t, & i \in \text{top decile},\\
-1/N_t, & i \in \text{bottom decile},\\
0, & \text{otherwise}.
\end{cases}
$$

Time-series momentum replaces the ranking with a sign:

$$
w_{i,t} = \operatorname{sign}\left(R_{i,t-L,t-s}\right),
$$

often scaled by volatility so that each position contributes a comparable risk. A moving-average crossover is one implementation of this idea: go long when the price is above a chosen average and short or flat when it is below.

| Implementation choice | Why it matters |
| --- | --- |
| **Universe** | Large caps, small caps, countries, sectors, futures and currencies produce different signals and costs |
| **Lookback** | Short windows capture faster reversals and more noise; long windows are slower and more crowded |
| **Skip month** | Removes short-term reversal, bid–ask bounce and microstructure effects |
| **Holding period** | Overlapping portfolios smooth turnover but blur the signal |
| **Weighting** | Equal, volatility-scaled, liquidity-weighted or risk-parity weights change the risk profile |
| **Rebalancing** | Monthly, quarterly or threshold-based rules trade signal freshness against costs |
| **Constraints** | Shorting, borrow, leverage, liquidity and position limits determine what is implementable |

The parameter choices are not innocent. A backtest that searches many lookbacks, holding periods, weighting schemes and universes will find a profitable combination even when the underlying effect is weak. The strategy has to be specified before the search, or the search has to be corrected for multiple testing.

## Evidence

The modern reference is Jegadeesh and Titman (1993), who found that portfolios of past three- to twelve-month winners outperformed past losers over the following three to twelve months in U.S. equities. The result was strong enough to become one of the central anomalies in empirical asset pricing, and it survived a long series of out-of-sample and international tests.

Carhart (1997) added the momentum factor to the Fama–French three-factor model, producing the **Carhart four-factor model**: market, size, value and momentum. Asness, Moskowitz and Pedersen (2013) found value and momentum premia across countries and asset classes, which makes pure data mining a less adequate explanation than it once was. Moskowitz, Ooi and Pedersen (2012) documented time-series momentum across equity index, currency, commodity and bond futures.

The evidence is not uniform. Momentum returns vary by asset class, region and period; they are sensitive to formation and holding choices; and they are reduced, sometimes substantially, by realistic trading costs. The honest summary is that momentum is a robust empirical regularity, not a free lunch.

> Momentum is one of the strongest and most persistent anomalies in the historical record. It is also one of the most uncomfortable: it has negative skew, it crashes at the worst moments, and its mechanism is still disputed.

## Why it might work

There are several families of explanation, and none is settled.

- **Underreaction and gradual diffusion.** Investors may update too slowly when news arrives, especially when the news is bad or the firm is less covered. Prices then continue in the direction of the surprise. Hong, Lim and Stein (2000) connect this to analyst coverage and the speed of information diffusion.
- **Herding and flows.** Trend followers, risk-parity rebalancing, stop-loss rules and dealer hedging can all buy after prices rise and sell after they fall. Their flows can reinforce the pattern, at least for a while.
- **Risk-based explanations.** Momentum may be compensation for a common risk, such as exposure to a state variable that performs badly in market rebounds. This reading explains the negative skew, but it does not make the strategy safe.
- **Behavioral models.** Barberis, Shleifer and Vishny (1998) show how conservatism and representativeness can generate both underreaction and overreaction, and therefore both momentum and long-horizon reversal.
- **Data mining and publication bias.** The original result appeared before many of the later variants, and the effect has been replicated across markets. That reduces, but does not eliminate, the concern that some reported momentum strategies are artifacts of researcher choice.

The strategy does not require agreement on the mechanism. It does require enough evidence that the pattern is not merely a historical accident, and enough understanding of the mechanism to know when it is likely to fail.

## Risks and failure modes

| Risk | What happens | Consequence |
| --- | --- | --- |
| **Momentum crash** | A sharp market rebound after a bear market; previous losers rally hardest and the short leg loses | Large, abrupt drawdowns, especially in a long-short portfolio |
| **Whipsaw** | The trend reverses just after the position is taken | Repeated small losses and high turnover |
| **Crowding** | Many investors run similar signals and exit together | Liquidation spirals and unstable correlations |
| **Transaction costs** | High turnover, spreads, market impact, borrow fees | The gross premium can shrink or disappear net of costs |
| **Shorting constraints** | Some assets cannot be shorted or are expensive to borrow | The implementable strategy differs from the academic factor |
| **Regime dependence** | Momentum works in trending markets and suffers in choppy or mean-reverting ones | Time-varying returns and long dry spells |
| **Capacity** | Large assets under management move prices against the strategy | Diminishing returns as the strategy scales |
| **Negative skew** | Many small gains and occasional large losses | A high Sharpe ratio can hide a dangerous tail |
| **Leverage** | Borrowing to amplify the spread also amplifies the crash | Ruin risk that the historical average does not reveal |

Daniel and Moskowitz (2016) give the canonical account of **momentum crashes**: in a market rebound after a decline, the short leg of the momentum portfolio is often high-beta and rises sharply, while the long leg lags. The 2009 rebound after the global financial crisis is the canonical example: the short leg rallied violently as the market recovered. The result is a sudden, large loss that is difficult to diversify because it tends to occur when other risk assets are also moving. Volatility scaling and dynamic weighting can reduce the damage, but they do not make the strategy safe.

The crash risk is the reason momentum cannot be evaluated by its average return alone. A strategy with a long record of small gains and one catastrophic loss can look excellent on a Sharpe ratio and still be unsuitable for an investor who cannot survive the loss.

## Momentum and moving averages

A moving average is a **filter**, not a strategy. It replaces each price with a local average, and a crossover rule uses that filtered series to decide whether to be long or short. That makes a moving-average crossover one implementation of time-series momentum, but it does not make all momentum investing technical analysis, and it does not make every moving average a momentum signal.

The distinction matters because the moving average introduces its own choices — window length, centered versus trailing, lag and endpoint effects — while momentum investing introduces portfolio choices — universe, ranking, long-short construction, costs and risk controls. The filter and the portfolio are different layers.

## Evaluation

A momentum strategy is judged on more than its headline return. The relevant questions are:

- **Factor exposure.** Does the return survive the market, size, value and other known factors? A Carhart regression is the minimum, not the end.
- **Out-of-sample and cross-market evidence.** Does the result hold in other countries, asset classes and periods, or only in the sample where it was discovered?
- **Net-of-cost performance.** What happens after spreads, commissions, market impact, borrow and financing?
- **Turnover and capacity.** How much trading does the signal require, and how much capital can it absorb before the edge erodes?
- **Tail and drawdown.** What is the worst loss, and when does it happen? A momentum crash is not a tail that can be ignored.
- **Regime dependence.** In which market environments does the strategy work, and can those environments be identified in advance without overfitting?
- **Implementation constraints.** What is the difference between the theoretical long-short factor and the portfolio that can actually be held?

The correct comparison is not "momentum versus doing nothing" in a backtest. It is "momentum versus the investor's alternative allocations, after costs, taxes, constraints and the risk of the crash."

## In the corpus

- [Investment toolkit](/view.html?p=notes/technica/negotenica/toolkit/investment/readme.md) — the shelf this strategy belongs to.
- [Quantitative Finance](/view.html?p=notes/technica/finantecnica/quantitative-finance/quantitative-finance.md) — the statistical and modelling reading of momentum as a market regularity.
- [Moving Average](/view.html?p=notes/epistemica/observational/filter/moving-average.md) — the filter behind moving-average trend signals.
- [Dollar-Cost Averaging](/view.html?p=notes/technica/negotenica/toolkit/investment/dollar-cost-averaging.md) — a contribution technique, not a return signal.
- [Barbell Strategy](/view.html?p=notes/technica/negotenica/toolkit/investment/barbell-strategy.md) — a different allocation rule built around tail risk.
- [Risk](/view.html?p=notes/epistemica/observational/decision/risk.md) — the risk and uncertainty vocabulary the crash discussion assumes.
- [Investment](/view.html?p=notes/social/dynamic/finance/investment.md) — the economic reading of investment as capital formation, distinct from portfolio allocation.

## References

- Jegadeesh, N., & Titman, S. (1993). Returns to buying winners and selling losers: Implications for stock market efficiency. *Journal of Finance, 48*(1), 65–91.
- Carhart, M. M. (1997). On persistence in mutual fund performance. *Journal of Finance, 52*(1), 57–82.
- Moskowitz, T. J., Ooi, Y. H., & Pedersen, L. H. (2012). Time series momentum. *Journal of Financial Economics, 104*(2), 228–250.
- Asness, C. S., Moskowitz, T. J., & Pedersen, L. H. (2013). Value and momentum everywhere. *Journal of Finance, 68*(3), 929–985.
- Daniel, K., & Moskowitz, T. J. (2016). Momentum crashes. *Journal of Financial Economics, 122*(2), 221–247.
- Hong, H., Lim, T., & Stein, J. C. (2000). Bad news travels slowly: Size, analyst coverage, and the profitability of momentum strategies. *Journal of Finance, 55*(1), 265–295.
- Barberis, N., Shleifer, A., & Vishny, R. (1998). A model of investor sentiment. *Journal of Financial Economics, 49*(3), 307–343.
- Wikipedia. (2026). [Momentum investing](https://en.wikipedia.org/wiki/Momentum_investing).
- Wikipedia. (2026). [Momentum (finance)](https://en.wikipedia.org/wiki/Momentum_(finance)).
