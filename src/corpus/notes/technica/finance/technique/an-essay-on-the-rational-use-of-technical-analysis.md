---
tags: [note, technica, finance, technique, trading, essay, epistemology, methodology]
---

# On the Rational Use of Technical Analysis

> *How Not to Become an Astrologer*

> Charts are not constellations. A support level is not a horoscope, a moving average is not a natal chart, and a Fibonacci retracement is not a planetary epicycle. But the charge of astrology lands, and it lands for a reason: much of what travels under the name of technical analysis asks the chart to do the work of prophecy, and then arranges its evidence so that prophecy can never be wrong.

> The argument of this essay is narrow. Technical analysis is not irrational in itself. It becomes astrology at the moment it is asked to predict prices and is insulated from falsification. Its rational use is not forecasting at all; it is the disciplined reading of price as a record of collective action — a tool for structuring uncertainty, locating liquidity, sizing risk, and generating hypotheses that are then tested like any other claim.

## The Charge

The astrologer and the chartist share a surface grammar. Both read a patterned record of the past, both draw lines and assign meaning to shapes, both speak in a vocabulary of levels, cycles, and turning points, and both are tempted to explain every outcome after the fact. The astrologer has the zodiac; the chartist has the head-and-shoulders, the Elliott wave, the Gann angle, the golden ratio. When a practitioner claims that a pattern *predicts* the future and then treats every failure as a misread chart rather than a refuted rule, the resemblance stops being an insult and becomes a diagnosis.

Yet the surface is not the substance. Astrology's object is a domain with no causal path to the phenomenon it claims to explain. Technical analysis's object — the price and the order book — is a real, causally dense record of what buyers and sellers actually did, in what size, at what time, against what liquidity. The chart is not a sky of arbitrary symbols. It is a compressed trace of executed intentions. The question is not whether price data contains structure; the question is what kind of structure, and what an honest reader is entitled to conclude from it.

## What the Chart Actually Records

A price series is not a neutral fact. It is an aggregation: every trade is a meeting of a buyer and a seller, and the series records only the last agreed price, the volume, and the time. Behind it sit the order book, the participants, the venues, the latency, and the constraints that forced each side to trade. The chart is a low-dimensional projection of a high-dimensional process. That projection throws away almost everything, and what it keeps is precisely what technical analysis reads.

Three things survive the projection and are worth reading.

**Liquidity and its geography.** Prices do not move continuously; they move through a landscape of resting orders. Support and resistance are not mystical barriers. They are regions where liquidity has clustered before, where market makers and stop orders sit, and where a large order can be absorbed or must push through. A prior high matters because people remember it, because stops are placed behind it, and because options and structured products are hedged around it. That is a coordination effect, not a celestial one — and it is observable, at least in part, in depth and volume.

**Trend and momentum.** Prices exhibit serial dependence over some horizons. The momentum anomaly — recent winners continuing to outperform recent losers — is one of the most replicated findings in empirical finance, explained variously by underreaction, slow information diffusion, and flows. It is regime-dependent, it decays, it crashes, and it is not a law. But it is not nothing, and it is not astrology.

**Volatility clustering.** Large moves are followed by large moves, and quiet by quiet. This is one of the most robust regularities in financial time series, captured by ARCH and GARCH models and visible to the naked eye in any chart. It says nothing about direction, but a great deal about risk, and risk is where technical analysis earns its keep.

The classical trio of TA beliefs needs to be read against this. *Price discounts everything* is a statement about aggregation, not omniscience: the price incorporates the information that has been traded on, not the information that has not. *Price moves in trends* is true often enough to be a useful prior and false often enough to ruin anyone who treats it as a law. *History repeats itself* is the most dangerous of the three, because it slides easily from a psychological observation into an unfalsifiable analogy: any pattern can be matched to some past episode once the analyst is allowed to choose the episode after the fact.

## The Anatomy of the Astrologer's Error

The difference between a chartist and an astrologer is not the object of study. It is the epistemic contract. The astrologer's error has a recognizable anatomy, and technical analysis reproduces it whenever it forgets its own limits.

**Post-hoc pattern fitting.** The chart is a continuum, and the human eye is a superb pattern-completion machine. Given enough squinting, any series contains a head and shoulders, a triangle, a flag, or a wave count. The pattern is chosen after the move, the boundaries are drawn to fit, and the successful instances are remembered while the failures are reinterpreted. This is not analysis; it is narration.

**Unfalsifiable claims.** "The pattern failed" and "the market changed regime" cannot both be available after every loss. A rule that can never be wrong is not a rule. The astrologer's escape hatch is the same: the stars were right, the reading was wrong, or the influence was blocked. A rational technical rule must state, in advance, what outcome would count as refutation.

**Precision without accuracy.** Fibonacci levels quoted to four decimal places, Gann angles measured to the degree, wave counts numbered to the sub-sub-degree. Precision is cheap; accuracy is expensive. The notation's fineness is not evidence of the phenomenon's reality. This is the chartist's version of the epicycle: when the model misses, add another circle.

**Multiple comparisons and the garden of forking paths.** Try enough indicators, windows, thresholds, and assets, and something will look profitable. The human propensity to keep the winner and forget the losers is the engine of most backtest illusions. Without a correction for the number of trials, the reported edge is a statement about the search, not about the market.

**The guru and the secret.** Proprietary systems, paid signal groups, and charismatic forecasters are social technologies for converting uncertainty into authority. The astrologer sells certainty about a domain that does not permit it; the trading guru sells the same product. The tell is the same in both cases: the claim is not exposed to independent replication, and the fee is charged before the outcome.

**Map–territory confusion.** A pattern is a property of a notation applied to a series, not a property of the series itself. The chart is a model, and the model's categories are ours. When the analyst forgets this, the pattern becomes a thing in the world, and the world is then judged by whether it conforms to the drawing.

None of these errors is unique to technical analysis. They are ordinary failures of inference. What makes them astrology is their combination: an unfalsifiable predictive claim, supported by retrospective pattern-matching, protected by authority, and never tested out of sample at cost.

## The Conditions of Rational Use

If technical analysis is to be more than astrology, it must accept the same licence as any empirical technique: pre-specification, falsifiability, out-of-sample testing, cost-awareness, and replication.

**Pre-specify the rule.** The entry, the exit, the universe, the horizon, and the invalidation condition must be written before the data are examined. A rule that is allowed to change after each loss is not a rule but a mood. Pre-registration is not bureaucracy; it is the only defence against the garden of forking paths.

**Make it falsifiable.** State what would count as failure: a drawdown, a hit rate, an out-of-sample sign reversal, a collapse after costs. A claim that survives every outcome is not supported; it is unfalsifiable.

**Test out of sample, and walk forward.** In-sample fit is a description of the past. The only relevant question is whether the rule continues to work on data it has never seen. Walk-forward testing, holdout periods, and paper trading before capital are the minimum. The corpus's [validation](/view.html?p=notes/epistemica/validation/validation.md) shelf owns the general grammar; the trading desk owns its application.

**Charge the rule for its costs.** A signal that survives gross but dies net is not a signal. Spreads, commissions, slippage, market impact, borrow, and taxes are part of the phenomenon. Many celebrated chart rules live entirely inside the spread.

**Correct for the search.** Count the trials. Deflate the Sharpe ratio for the number of variants tested, or use a reality check that controls the family-wise error rate. A backtest is a search over strategies, and the best of a large search is biased upward by construction.

**Demand an effect size, not a p-value.** Statistical significance is cheap at high frequency. The question is whether the edge is large enough to survive costs, capacity, and the risk taken. A strategy that earns a basis point per trade is a market-microstructure business, not a prophecy, and it must be run like one.

**Ask for a mechanism.** A pattern with no plausible causal channel is a candidate for coincidence. Momentum has flow and underreaction; support has liquidity and coordination; volatility clustering has feedback and information arrival. A mechanism is not proof, but the absence of one raises the prior that the pattern is an artefact.

**Monitor and retire.** A live edge decays. Regime change, crowding, and competition erode it. Rational use includes a kill criterion and a schedule for re-testing, not just an entry rule.

## What Technical Analysis Is Good For

Once prediction is demoted from the centre, the legitimate jobs become visible.

**Execution.** Where is liquidity? How much can be traded without moving the price? Should the order be worked with VWAP, participation, or a limit? The chart and the book answer execution questions far better than they answer directional ones. The [Trading](/view.html?p=notes/technica/finance/trading/readme.md) shelf is the natural home of this reading.

**Risk framing.** Stops belong at the point where the thesis is wrong, not at an arbitrary percentage. Volatility scaling, ATR-based sizing, and drawdown limits are technical analysis doing what it does best: converting a view into a bounded exposure.

**Position management.** Rules for entry, scaling, and exit impose discipline on a process that is otherwise dominated by fear and greed. The value is behavioural as much as statistical, and that value is real.

**Regime description.** Trend versus range, high versus low volatility, liquid versus illiquid. A regime label is a conditioning variable, not a forecast. It tells the trader which playbook is admissible, not what will happen next.

**Hypothesis generation.** The chart is a fertile source of candidate regularities. That is a virtue, provided the candidates are then handed to the validation machinery rather than promoted to beliefs.

**A shared notation.** Practitioners need a compact language for price behaviour. "It broke the prior high and held the retest" communicates a great deal in a sentence. The notation is a tool of coordination, and like any notation it should not be mistaken for the territory.

## The Astrology Test

Before trusting any technical claim — yours or someone else's — put it through the following. A single failure is a warning; several failures make the claim astrology.

| Question | What a rational answer looks like |
| --- | --- |
| What exactly is predicted, over what horizon, in what universe? | A precise, bounded claim, not a vibe. |
| What outcome would refute it? | A stated invalidation condition and sample. |
| Was the rule fixed before the data were seen? | Yes, with a timestamp or a pre-registration. |
| How many variants were tried? | Known and corrected for. |
| What is the after-cost, out-of-sample result? | Positive, robust, and reported with its drawdown. |
| Does it survive other assets, periods, and regimes? | Broadly, or the scope is explicitly limited. |
| Is the effect economically meaningful? | Large relative to costs and risk. |
| Can an independent party replicate it? | Yes, from code, data, and configuration. |
| Is there a plausible mechanism? | Yes, or the claim is labelled a curiosity. |
| Is it robust to small perturbations of its parameters? | Yes; a cliff-edge parameter is a fitted artefact. |

## Conclusion

Technical analysis is the discipline of reading the record of collective action in price. That record is real, and it contains structure: liquidity, momentum, volatility clustering, coordination points. The chart is a measuring instrument, and a good one, provided it is used to measure rather than to prophesy.

The astrologer is not the person who looks at the sky. The astrologer is the person who asks the sky to answer a question it cannot answer, and then protects the answer from evidence. The chartist becomes an astrologer at the same threshold: when the chart is asked to predict, when the rule is allowed to change after the fact, when costs are ignored, when the search is hidden, and when the guru is paid before the outcome.

The rational use of technical analysis is therefore an ethical and methodological discipline as much as a technical one. Pre-specify, falsify, test out of sample, charge for costs, correct for the search, demand a mechanism, size the risk, and retire the rule when it dies. Do that, and the chart is an instrument. Skip it, and the chart is a horoscope with candlesticks.

The stars do not move the price. The order book does. Read the order book, and make the chart pay rent.

## See Also

- [Technical Analysis (TA)](/view.html?p=notes/technica/finance/technique/technical-analysis.md) — the catalogue of tools this essay reads critically.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the systematic counterpart that subjects signals to testing.
- [Momentum Investing](/view.html?p=notes/technica/finance/technique/momentum-investing.md) — the best-documented technical regularity.
- [Trading](/view.html?p=notes/technica/finance/trading/readme.md) — the execution practice the chart serves.
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — the general grammar of testing a claim against reality.
- [Information Value Score (IVS)](/view.html?p=notes/epistemica/inference/decision/information-value-score.md) — scoring an information artifact's value, applied here to signals and claims.

## References

- Bailey, D. H., & López de Prado, M. (2014). The deflated Sharpe ratio: Correcting for selection bias, backtest overfitting, and non-normality. *Journal of Portfolio Management, 40*(5), 94–107.
- Brock, W., Lakonishok, J., & LeBaron, B. (1992). Simple technical trading rules and the stochastic properties of stock returns. *Journal of Finance, 47*(5), 1731–1764.
- Fama, E. F. (1970). Efficient capital markets: A review of theory and empirical work. *Journal of Finance, 25*(2), 383–417.
- Harvey, C. R., Liu, Y., & Zhu, H. (2016). …and the cross-section of expected returns. *Review of Financial Studies, 29*(1), 5–68.
- Jegadeesh, N., & Titman, S. (1993). Returns to buying winners and selling losers: Implications for stock market efficiency. *Journal of Finance, 48*(1), 65–91.
- Lo, A. W. (2004). The adaptive markets hypothesis. *Journal of Portfolio Management, 30*(5), 15–29.
- Lo, A. W., & MacKinlay, A. C. (1999). *A non-random walk down Wall Street*. Princeton University Press.
- Malkiel, B. G. (1973). *A random walk down Wall Street*. W. W. Norton.
- Mandelbrot, B. B. (1963). The variation of certain speculative prices. *Journal of Business, 36*(4), 394–419.
- Murphy, J. J. (1999). *Technical analysis of the financial markets*. New York Institute of Finance.
- Popper, K. R. (1959). *The logic of scientific discovery*. Hutchinson.
- Sullivan, R., Timmermann, A., & White, H. (1999). Data-snooping, technical trading rule performance, and the bootstrap. *Journal of Finance, 54*(5), 1647–1691.
- White, H. (2000). A reality check for data snooping. *Econometrica, 68*(5), 1097–1126.
