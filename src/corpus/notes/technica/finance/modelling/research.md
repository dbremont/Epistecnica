---
tags: [note, technica, finance, quantitative-finance, research]
---

# Research

> The open questions and raw working notes of the quantitative-finance shelf. The core note states the formulation and the problem space; this note keeps the agenda, the hypotheses and the loose ends that are not yet a settled note.

## Themes

- Price and valuation
- Market structure and actors
- Signal research and alpha
- Data and infrastructure
- Trading-system design

## Price and Valuation

- https://en.wikipedia.org/wiki/Financial_economics
- https://en.wikipedia.org/wiki/Mathematical_finance

- [ ]  Is only way to resudce the probalby of loss in a portafoloio is with some kind of insurance? Is there is a way to make the stop loss work?

- [ ]  https://en.wikipedia.org/wiki/Moving_average
- [ ]  Which data helps us to understand future revenes of a firm?
    - [ ]  Long Term Agreements (LTA),
    - [ ]  …?
- [ ]  https://en.wikipedia.org/wiki/Prime_brokerage
- [ ]  Why, in finance, when trying to model what the stock price encodes, don't researchers perform empirical analysis and instead come up with a theoretical explanation (which is unfortunately taken as the definition)?
    - [ ]  The issue with this is more of a communication failure - when definition (that can be used to AB test) - what explain the most - are taken as definition - and quite frankly they can be a ‘definition’  of almost anything - in a analytical sense in a complex adaptative system.
    - [ ]  A definition - is also a hypothesis - a definition from latin - definire - or something - means - accertain somethign that cahracterized an object - that accertion needs to match realaity in oder to be valid - when cannot be saying it's reasonable to say such and such and think that's a definition.
    - [ ]  Term- that refere to the real world - are empirical they - need to match the or capture it. If they not (they make creaet a sense of security while interating with other humans -= we speak in teh same langauge ) - but a dissster while itneracting with reality.
    - [ ]  So finance terminoloy has this problem - lacks empirical basis (some of them) - and the reason for that is methodological (historical of the epistemology practice in finance) - but  also - reality - finance operation on complex adaptative system - when nothing is constant.
    - [ ]  Stable, non-growth firms often distribute cash because distributions transform uncertain expectations about future cash flows into observable shareholder returns. This can reduce uncertainty about the firm's value and help sustain valuation multiples, although the stock price ultimately depends on expected future cash flows, risk, and alternative uses of capital.
    - [ ]  P/E (especially normalized measures like CAPE or long-term earnings multiples) is one of the most informative variables for studying long-term market behavior because it links market valuation to realized economic performance. However, it is not a direct measure of intrinsic value; it is an observable proxy for the expectations embedded in price.
    - [ ]  how to test empiriccally the definition of a stock price in finance?
        - [ ]  **H₀:** A stock price encodes the discounted expectation of all future cash flows.
        - [ ]  https://companiesmarketcap.com/coca-cola/pe-ratio/#google_vignette  **(PE Ratio)**
        - [ ]  Research that has been done:
            - Does price predict future dividends?
            - Does price predict future earnings?
            - Does price predict future returns?
            - Does price reflect public information?
            - Do prices overreact or underreact?
            - How much of price variation is due to cash-flow news versus discount-rate news?
            - Which valuation model best fits the data?
            - 'Does price predict future returns?' the isseu with this is what price - becase we hve a sequences of prices - let say day 1 - to day 1000  - how can this even be testable - because they will be a set of repracing according to the financial reports came in?
            - Should we create a new abstract concept - the `Price Event Stream`?
            - The future state -in  a 10 year period is a irreducible process. Holding a position for to long is almost gambling.
            - If an investor pays a high P/E today, what future earnings path is required for the investment to eventually make sense?

            | Question | Broad empirical conclusion |
            | --- | --- |
            | Does price predict future dividends? | **Weakly.** Prices contain information about future dividends, but most price variation cannot be explained by subsequent dividend changes alone. |
            | Does price predict future earnings? | **Moderately.** Valuation ratios (e.g., P/E, P/B) have some ability to predict long-run earnings growth, but with substantial uncertainty. |
            | Does price predict future returns? | **Yes, somewhat.** Valuation ratios have predictive power over long horizons (5–10 years), but little over short horizons. |
            | Does price reflect public information? | **Mostly yes.** Public information is incorporated quickly, but not perfectly. |
            | Do prices overreact or underreact? | **Both.** Markets exhibit short-term underreaction (momentum) and long-term overreaction (reversals). |
            | Cash-flow news vs. discount-rate news | **Discount-rate news explains a surprisingly large fraction of price movements.** |
            | Which valuation model fits best? | **None perfectly.** Every major valuation model explains part of the data but leaves substantial unexplained variation. |
- [ ]  What shaould be the P/E rationof a non growth - non cyclical firm?

```sql
Spectral Method of Stock Market Signals:

- Which are the different forms of the spectra? Which are the decomposititiosn? Which are the uses? Which are the blindspot?
- Fourier Transform - Stock Returns - ...

- The Idea of Market Mechanism -> Take the case of a propagationo of margin called pattern - what is the mechanism behind.
- The Idea of an Event Stream - That Adhear to A Certain Pseuso Process - Pattern.

- We  need to add the sections of Periodogram, detrended log-price series, Hann window to reduce spectral leakage, spectral density (https://en.wikipedia.org/wiki/Spectral_density),
- SPECTROGRAM · TIME-FREQUENCY REPRESENTATION
-

How to frame market signal pipeline?

- Model of the Fundamentals
- Model of the Market Actors
- Model of the Current Statistical Regime (Does the term current statistical regime even makes sense?) How do we know that there is even one?
- ...

Goal:

- Find a way - to create a mechanism to remove losses. Volatility, Volume, etc.
- Is there a way to filter a set of stocks - that have a probably of more than 98% of not loosing money?  It's hard because the market is not fully observable. Take the case on the state of agent (debt, cash needs, etc) - but we always needs to take care on - on the fundamentals -that support this price.
- Does this price - is accorig to the fundamentals? Which future cashflow - should this firm generates in order to be accord to the stock valuation?
- ...

[] https://en.wikipedia.org/wiki/Spectral_method
[] https://en.wikipedia.org/wiki/Periodogram
[] https://www.st-andrews.ac.uk/~wjh/dataview/tutorials/sonogram.html#spectral-analysis
```

## Market Structure and Actors

TODO:

![What is the use of this for market data?](../assets/note/technica/finance/modelling/image.png)

What is the use of this for market data?

![image.png](../assets/note/technica/finance/modelling/image-1.png)

- What is the meaning of ‘margin call’? How is the pre-market trading used to fix that? https://www.youtube.com/watch?v=gh6CjVgIia8
- How to reason about correlations between `stock markets`?
- How to reason infere  leverage? amont of debt in to the econmoy,  whcih debt is record, bank deb, broker based leverage etc?
- How to reason about stock market liquidity?
- How to reason about stock volatility?
    - Do patterns in stock return volatility reveal deviations between market prices and the present value of expected future cash flows?
    - …
- Are all stock price  future cashflows `ajustment corrections`? If the  fundamntal have not changed - probably not.
    - Momentum trading.
    - Options hedging (gamma hedging).
    - ETF inflows and outflows.
    - Margin calls.
    - Large institutional portfolio rebalancing.
    - Changes in investor sentiment.
    - …
    - What specific information increased the present value of expected future cash flows by 25%?
        - This observation underlies influential work by economists like Robert J. Shiller.
        - Shiller argued that **stock prices fluctuate much more than can be justified by subsequent changes in dividends or cash flows alone**. This is known as the **excess volatility puzzle**.
    - Let take TSLA as a example:
        - Market structure - Tesla has characteristics that amplify volatility:
        - Heavy retail ownership.
        - Active options trading.
        - High liquidity.
        - Frequent momentum trading.
        - Large ETF ownership.
    - …
- How to create a powerful ontology to map out the (Security) Stock Market?
- How to model big players like (Citadel LLC)?
- How the `Stock Price`  of cyclical cashflow firms behaves?
- What are the limitse of PE rations? When capex incresess? How to account - and we have a rise on cash flow? How to account from futures earnigns - that will be affected by depresentiation?
- What are cyclycal companies?  What is the nature of firms fundamentals?
- How to rason about leverage? How fin find lleverage data?
- Hopw does capital flow betwen stocks works? Are  they pattern here? Is this is asource of pattern mining?
- What is a redemption notice period for a hedge fund?
- How to model the actors in teh market?
    - How long does they hold?
    - How leverage they are?
    - Trader Leverage and Liquidity → [https://www.stern.nyu.edu/sites/default/files/assets/documents/Kahraman Tookes 2017 JF - Trader Leverage and Liquidity.pdf](https://www.stern.nyu.edu/sites/default/files/assets/documents/Kahraman%20Tookes%202017%20JF%20-%20Trader%20Leverage%20and%20Liquidity.pdf)
    - Leveraged trading and stock returns: Evidence from international stock markets ([https://www.sciencedirect.com/science/article/abs/pii/S1386418124000259?utm_source=chatgpt.com](https://www.sciencedirect.com/science/article/abs/pii/S1386418124000259?utm_source=chatgpt.com))
- [https://web.mit.edu/jcstein/www/ms6389.pdf](https://web.mit.edu/jcstein/www/ms6389.pdf)  **(A Unified Theory of Underreaction, Momentum Trading and Overreaction in Asset Markets)**
- Market Modelling:
    - Where to fidn the long , and short posititions?
- https://en.wikipedia.org/wiki/Kelly_criterion
- The **science of reguliarity finding**  → testing, deployment and monitoring.
- A **Lot of Issues** with this pattern - is that people fix the window - so this is more than pattern - `pattern invention`.
- What is the structure of a trade? What are the componetne?  Ticket, Time, Position Size, …

## Signal Research

- **Momentum:** assets that have been moving in one direction tend to continue moving in that direction.
- **Pair trading:** assets that have temporarily diverged from a stable relationship tend to converge back toward that relationship.
- Is **momentun an pattern template**? What differential a signal, mechanism, signal (patterm) template?
    - the moementun ggenetes 'signals' are extreamly hard to validat e - because - thery are very visible to almost al traders - how trime to time it also
    - How to generate momentung based signals?
    - Which are teh specifics filter that one should aply to a given moementung based signal? Which of this signals are worth persuing?
    - **Regime-dependent momentum:** activate the signal only in environments where it has historically worked (e.g., low volatility or strong trends).
    - Momentun is a phenomenan (a pattern ina process) - but the proceses maybe warever - it does not matter - mechans, etc.
    - Momentum is a transient phenomenon whose observed behavior may arise from multiple latent mechanisms operating simultaneously. The dominant mechanism can change over time, causing the statistical properties and predictive power of momentum signals to vary across market regimes.
- which are the conditions that a hypothetical signal must meet in order to become a viable candicate for research and deplyment? . In fact, quantitative firms have an implicit or explicit signal acceptance pipeline. A hypothetical signal must satisfy several conditions before it is worth investing research and engineering effort.
    - Maybe we shoudl not evaluaet the signals - maybe the signal pipeline - because to some extend - the an economic rational - is just another level of cmopression taht could be wrong.
        - Well - its find to evluaet the singal pipelien, but the econmic rational - can be anotehr layer of validation (always good) - but it can serve to generate data, and do simulation to test the singal.
    - You then hypothesize a mechanism: Retail investors react slowly, institutions provide liquidity, and order-flow persistence creates temporary price pressure.
        - ….

        That mechanism may be wrong in detail, but it is useful because it allows you to build an agent-based or microstructure simulation:

        - retail agents,
        - institutional agents,
        - market makers,
        - order book dynamics.

        Then you ask:

        > **If this mechanism were true, would it reproduce the statistical properties of the observed signal?**
        >
        - Findign alpha has to do with exploting mechanisms - the mechanism space - clases of mechanisms - and their relation
    - Also the most abstract compression (mechanism) - if the mechanism is tru - which is teh nature of the state of afrsi of the world (piece of reality under investation ) at theat moemnt - (this provides also more validation mechanisms)
    - if you take sample observational - or a interactoin field - in this case a market - you can always ffind expalnation (comrpessinos) like for everything thing -  in since we judge good explanation - by several parameters - because the proceses, etc thath they uncover are permaent - by  in finance - th eprocess that generates the patterns may be transcient.
    - In physics, we judge explanations by how well they uncover stable, invariant processes. In financial markets, the underlying processes themselves may be transient, so an explanation can be "correct" only for a limited period of time.
    - Alpha life cycle:
    -
        - **Emergence** — why the inefficiency appears.
        - **Growth** — when it becomes measurable.
        - **Exploitation** — when capital begins trading it.
        - **Decay** — why profitability falls.
        - **Extinction** — when the mechanism no longer produces alpha.

    | Criterion | Question | Why it matters |
    | --- | --- | --- |
    | **Economic rationale** | Is there a plausible mechanism? | Reduces the chance of pure data mining. |
    | **Statistical significance** | Is the effect unlikely to be due to chance? | Avoids false discoveries. |
    | **Out-of-sample performance** | Does it work on unseen data? | Tests generalization. |
    | **Robustness** | Does it survive changes in parameters? | Prevents overfitting. |
    | **Persistence** | Does it last long enough to exploit? | A signal that disappears immediately has little value. |
    | **Capacity** | Can enough capital be deployed? | Tiny opportunities may not scale. |
    | **Transaction costs** | Is the net profit positive after costs? | Gross alpha is not enough. |
    | **Latency compatibility** | Can the firm act before the signal expires? | Critical for short-lived signals. |
    | **Operational feasibility** | Can it be implemented reliably? | Some ideas are too complex or fragile. |
    | **Risk contribution** | Does it improve the overall portfolio? | A mediocre standalone signal may diversify the portfolio well. |
- Does regimes matter? Are they even regimes? How do we know it?
    - The concept  of the regime will depend on the time in window - and even data time-index, minutes data, months data, we can be a bull in a weak - but in the month berish.
    - In trading we must probably say - a pattern is only interesting to us - let say if it persist for 3 months - o rn months at least.
- You can always find patterns in data - specially when you increase the number of parameters, or ignore data - or include data - that fit makes up a pattern → so finding truth signals is hard - and some signals - that can not be separated from just fake patterns - should be disregarded.
    - does quant funds use short term signals ?  becuase this signals are almost imposible  to validate?    (transient alpha)
    - Seems testing on historical data - is not possible - because the signal is short lived -  than
    - Mechanism validation - A transient signal needs an explanation.
    - Cross-sectional replication  (does it appeart on mnay many type of  stocks)
    - It needs an explanation (connect the observation with a deep generating structure) - which is super hard?
    - For some transient signals, there is **no way to know with certainty** that they are real before trading.
- (**signal horizon**) (alpha horizon)
- https://en.wikipedia.org/wiki/Multiple_comparisons_problem
- Many reported market patterns are conditional on researcher-defined parameters (lookback windows, thresholds, smoothing methods, etc.). As a result, the observed pattern may be an artifact of those choices rather than an intrinsic property of the market.
- Which are the different types of alpha  (signals)? See [Alpha Sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md) for the catalogue of alpha origins and strategy families.
    - Trend Alpha
    - Mean Reversion Alpha
    - Value Alpha
    - Quality Alpha
    - Growth Alpha
    - Earnings / Fundamental Revision Alpha
    - Market Microstructure Alpha
    - Alternative Data Alpha
    - Sentiment Alpha
    - Macro Alpha
    - Event Alpha
    - Risk Premium Alpha
    - Machine Learning Alpha
    -

    | Horizon | Typical alpha |
    | --- | --- |
    | milliseconds | market microstructure |
    | minutes-hours | order flow |
    | days-weeks | mean reversion, news |
    | months | momentum, revisions |
    | years | value, quality |
- Finding Alpha:
    - Alpha Decay
    - rolling Sharpe ratio
    - information coefficient (IC)
    - signal correlation decay
    - turnover changes
    - capacity
    - crowding
    - transaction costs
    - …
- **Support**: A price level where buying pressure has historically been strong enough to stop or slow a decline.
- **Resistance**: A price level where selling pressure has historically been strong enough to stop or slow an advance.
- https://en.wikipedia.org/wiki/Price%E2%80%93earnings_ratio
- https://en.wikipedia.org/wiki/Market_correction —
- Are there recurring patterns in market corrections? Specifically, can market corrections be understood as a repricing process triggered by a mismatch between investors' expectations and subsequent reality?
- How to raeson about market corrections?
- Catalog of Documetned Patterns
- Efficiency Market Hypothesis.
- Stock Action Calendar - https://www.tradingview.com/earnings-calendar/
- Earning Reports Will move is  the market - model this - so trading on the same days -  is something very risky.
- How can we test the idea that - the stock reflect - future cashflwos? https://en.wikipedia.org/wiki/Joint_hypothesis_problem
- Bitcoin
- How fast and deep can a stock fall? Dose stop lossses works?
    - It protects you from **gradual price declines**, but it **cannot eliminate gap risk or liquidity risk**. If a stock collapses overnight or there are no buyers near your stop price, your execution price may be dramatically worse than expected.
    - How do professionals manage this? Large investors rarely rely solely on stop-losses. They use a combination of:
        - **Position sizing:** Never risk too much on one investment.
        - **Diversification:** Avoid concentrating wealth in one stock.
        - **Options (protective puts):** Can provide a contractual floor on losses, though they have a cost.
        - **Fundamental risk management:** Exit positions before major deterioration in the business.
        - **Portfolio-level risk limits:** Manage total exposure rather than each position in isolation.
    - …
    - https://en.wikipedia.org/wiki/Prime_brokerage
- **In modern electronic markets, the price can change in microseconds—not just milliseconds.** There are two different questions:
    1. **How fast can the quoted price change?**
    2. **How fast can the stock lose a large fraction of its value?**
    3.  Price update : On exchanges like the NYSE or Nasdaq:
    - Order matching occurs in approximately **10–100 microseconds (μs)**.
    - High-frequency trading (HFT) systems react in **tens of microseconds**.
    - Thousands of trades can occur within **one millisecond (1 ms)**.
- Trader to Study:
    - https://en.wikipedia.org/wiki/Bill_Hwang
    - https://en.wikipedia.org/wiki/Leopold_Aschenbrenner
- how fast in seconds or milliseconds  can the stock price goes  down?
- Risk Return Ratio.
- How to simulate market regimes?
    - How to test the models on those simulations?
- Uncorrelated Return Stream. (Uncorrelated Assets) (Correlation Regime Change)
- What do we mean when we say - variable x (Price of a Stock) contains information?
    - Predictive Power
    - Reduction of Uncertainty
    - Signal Relevant to Decision-Making
- How do large firms behave?
- How do large firms gain informational advantages, and how does internal information leak?
- What incentives make insider trading a common or normalized practice?
- Which are the unfair advanced that exists in financial markets?
- How does owning a large stake in a company change the type of access or information a firm receives?
- Can a firm of this size realistically compete without leveraging every possible edge, including subtle informational advantages?
- What types of non-public or indirect information can large investors access?
- How do indirect signals — tone, emphasis, or informal hints — affect decision-making for insiders?
- Can regulators effectively monitor or prevent the use of these “soft” informational advantages?
- How to think `technical analysis`? The term `technical analysis`  is related with a trading school - and their technical arsenal (methods, techniques, tools) to aid trading.
    - Technical analysis is a family of methods that attempt to extract actionable trading information from market-generated data, mainly prices, volumes, and transaction patterns.
    - Note: I Should Never Called Myself a Technical Analyisis - but a `Stock Market Modeller`.
    - https://www.youtube.com/watch?v=JJcPvR3tteU https://en.wikipedia.org/wiki/Fourier_transform
    - https://en.wikipedia.org/wiki/Moving_average   (Filter) (Data Smoothing)
    - https://www.youtube.com/watch?v=3L26jGUz0g4
    - Dynamic Stop Loss
    - How to build a Automatic Trading System.
    - How to evaluate a trading system?  Win - Loss Rate, …
    - The strongest parts of technical analysis are those that can be reformulated as quantitative signal extraction from a stochastic dynamical system. The weakest parts are those based on subjective visual interpretation and untestable pattern claims.
- https://arxiv.org/abs/1404.3274
- https://en.wikipedia.org/wiki/Sharpe_ratio
- https://en.wikipedia.org/wiki/Sharpe_ratio  (Concrete Epistemic Artifact)
- Practice
    - Epistemic Artifact
    - Concrete Epistemic Artifact
    - **Technical Operation:** Execution, Infrastructure, etc.
- https://en.wikipedia.org/wiki/Alpha
- What kind of epistemic artifact is a metric?
- https://en.wikipedia.org/wiki/Dow_Jones_Industrial_Average
- https://en.wikipedia.org/wiki/Dow_Jones_Industrial_Average
- https://en.wikipedia.org/wiki/Bond_vigilante
- Earning Estimations: Industry, Firm, etc.
- Tendencia Alsista.
- https://www.investing.com/equities/tesla-motors-historical-data
- [https://stockanalysis.com/stocks/tsla/](https://stockanalysis.com/stocks/tsla/)
- [https://finviz.com/](https://finviz.com/)
- [https://www.tradingview.com/](https://www.tradingview.com/)
- How to used **dimensionality reduction techniques**?
- https://www.tradingview.com/symbols/AMEX-EGG/
- https://en.wikipedia.org/wiki/Factor_investing
- https://en.wikipedia.org/wiki/Beta_(finance)
- https://en.wikipedia.org/wiki/Credit_default_swap   (Insurance)  (Legally is a Derivative)
    - This are private - products - so the data of this is not free.
- Which other data is useful? Corporate Bonds, CDS of the firms, etc.
- Which are the valuations **models of stocks**?
- How to we test the validity of the pattern - or trading hypotehsis?
- How to structure a trading agent?
- ….
- Wha tis the cmopositionof actors in the market - with repesct to the trading activity? Long Holder, Short Holders, etc.
- https://en.wikipedia.org/wiki/Radon%E2%80%93Nikodym_theorem
- *GSCO* (GOLDMAN SACHS AND CO.).
- What *GSCO* (GOLDMAN SACHS AND CO.). has liquitdaed some positions even mean?
- [https://web.mit.edu/jcstein/www/badnews.pdf](https://web.mit.edu/jcstein/www/badnews.pdf)
- [https://www.pm-research.com/content/iijjfds/4/1/111](https://www.pm-research.com/content/iijjfds/4/1/111)

## Data and Infrastructure

How to open foreign accounts?

| Broker | Opens accounts for DR residents | Typical documents | Minimum deposit | Comments |
| --- | --- | --- | --- | --- |
| Interactive Brokers | Yes | Passport + proof of address + tax residency | $0 | Widest market access; industry standard. |
| TradeStation Global | Yes (many countries) | Passport + address proof | Varies | Uses Interactive Brokers infrastructure. |
| Charles Schwab | Yes (International) | Passport, address proof, tax forms | Often around $25,000 minimum | Excellent service but high minimum. |
| Saxo Bank | Yes | Passport + address proof | Usually a few thousand USD depending on region | Good global access. |

— Funding the brokerage account —

You normally do **not** send money directly to a stock exchange. You transfer money to the broker's **custody account**.

Typical flow:

```
Your Dominican bank account
        |
        | international wire (SWIFT)
        ↓
Broker's client money account
        |
        ↓
Your brokerage account balance
        |
        ↓
Buy U.S. stocks (NYSE/NASDAQ)
```

| Time | Possible decline |
| --- | --- |
| 1 microsecond | Tiny (one or a few ticks) |
| 1 millisecond | A few basis points to several percent (during extreme volatility) |
| 100 milliseconds | 5–20% is possible in stressed markets |
| 1 second | 10–30% has occurred in flash crashes |
| Minutes | 50–90% is possible after catastrophic news |
| Overnight | 50–95% due to a gap at the open |

## Status

The settled tables and taxonomies were split into [Financial Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md), [Technique](/view.html?p=notes/technica/finance/modelling/technique/readme.md), [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) and the [Computational Financial Agent](/view.html?p=notes/technica/finance/computational-financial-agent.md). What remains here is the research agenda: questions, hypotheses, data sources and loose mechanisms.
