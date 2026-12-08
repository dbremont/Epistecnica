---
tags: [note, finance, quantitative-finance, investment]
---

# Quantitative Finance

> A note on Quantitative Finance and Investment.
> 

> There are many vague ideas in finance. Always ask how precise a claim is. What looks like mysticism often reflects incomplete reasoning—so keep asking *why*.
> 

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

Finance:

| Area | Core object | Main question |
| --- | --- | --- |
| **Asset Pricing** | Securities | What determines equilibrium prices and expected returns? |
| **Valuation** | Firms/assets | What is this worth given future cash flows? |
| **Portfolio Theory** | Collections of assets | How should capital be allocated under risk? |
| **Corporate Finance** | Firms | How do firms make investment and financing decisions? |
| **Derivatives Pricing** | Contingent claims | How price contracts whose value depends on future states? |
| **Risk Management** | Uncertainty/exposure | How measure and control financial risk? |
| **Market Microstructure** | Trading process | How do orders, liquidity, and information create prices? |
| **General Equilibrium Finance** | Economy + markets | How are asset prices determined when all agents interact? |
| **Intertemporal Asset Pricing** | Dynamic economies | How do prices evolve through time under changing opportunities? |
| **Consumption-Based Asset Pricing** | Investor preferences | How does marginal utility determine asset prices? |
| **Information Economics** | Information asymmetry | How does private information affect markets and prices? |
| **Behavioral Finance** | Investor psychology | How do biases and limits to rationality affect prices? |
| **Financial Econometrics** | Financial data | How infer models and test theories from market data? |
| **Stochastic Processes in Finance** | Random evolution of prices | How mathematically model uncertainty over time? |
| **Mathematical Finance** | Probability + markets | What mathematical structures describe financial systems? |
| **Financial Networks** | Interconnected institutions | How does systemic risk emerge from connections? |
| **Banking Theory** | Financial intermediaries | Why do banks exist and how do they create credit? |
| **Monetary Finance** | Money and liquidity | How do money, interest rates, and central banks affect assets? |
| **Information-Based Asset Pricing** | Signals/news | How does information become incorporated into prices? |
| **Experimental Finance** | Human decision-making | How do real agents behave in financial environments? |
| **Computational Finance** | Algorithms/models | How simulate and solve complex financial systems? |

TODO:

![What is the use of this for market data?](../assets/note/technica/finance/quantitative-finance/image.png)

What is the use of this for market data?

![image.png](../assets/note/technica/finance/quantitative-finance/image-1.png)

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
- Which are the different types of alpha  (signals)?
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
- Validation List for Momentum Signal Hypothesis

| Criterion | Question |
| --- | --- |
| **Observability** | Can I precisely define the precursor? |
| **Temporality** | Does the hypothesis make a prediction about a future window? |
| **Plausibility** | Is there a credible mechanism or market constraint? |
| **Recurrence** | Does the phenomenon appear repeatedly? |
| **Magnitude** | Could the effect plausibly survive costs? |
| **Robustness** | Does it survive reasonable parameter definitions? |
| **Independence** | Is it distinct from known factors? |
| **Domain** | Can I identify when/where it should operate? |
| **Falsifiability** | Can I state conditions under which the hypothesis is wrong? |
| **Prior specification** | Can I define the hypothesis before looking at the final result? |
- which are the criteras - that inform - us - when to pay attention to momentun signal hypothesis?
- 13F:
    - https://en.wikipedia.org/wiki/Form_13F
    - https://www.nasdaq.com/market-activity/institutional-portfolio/situational-awareness-lp-1324715
    - A `13F` institutional portfolio is primarily a snapshot of state, not an observation of the trading dynamics.
    - What is cover bu the 13f Report and Law? What funds needs to tell to the SEC?  What it does not  tell?
        - 13F does not cover every financial asset.
        - It primarily includes:
            - U.S.-exchange-traded stocks
            - certain ETFs
            - closed-end funds
            - certain convertible securities
            - certain equity options
            - certain warrants
        - `…`
        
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

Simulation:

The most advanced firms—such as quantitative hedge funds and major investment banks—combine several disciplines:

- stochastic processes,
- market microstructure,
- statistical learning,
- optimization,
- reinforcement learning,
- graph-based models,
- network contagion models,
- agent-based simulations.

This is why modern quantitative finance places great emphasis on:

- out-of-sample testing,
- cross-validation,
- robustness across parameter choices,
- replication in different markets and time periods,
- economic mechanisms that could plausibly generate the observed pattern.

`...`

| Operator | Question answered |
| --- | --- |
| Filter | "What part of the signal is noise?" |
| Estimator | "What is the value of an unknown variable?" |
| Predictor | "What happens next?" |
| HMM | "What hidden regime generated this observation?" |
| Classifier | "Which category does this belong to?" |
| PCA | "What dimensions explain the variation?" |
| Regression | "What relationship explains the data?" |

HMM -is  similar to a clustering - buyt it has dynamics.

- You give the data, the number of `hidden states`, and it sort of group it - then you need to interpret the hidden states.

**`…`**

| Objective | Recommended filters | What they extract |
| --- | --- | --- |
| Remove market noise | Kalman Filter, EMA, Gaussian filter | Smoothed price estimate |
| Estimate trend | HP filter, Kalman local trend model, LOESS | Long-term component |
| Detect regimes | Hidden Markov Model, Kalman switching model | Market states |
| Estimate volatility | EWMA, GARCH, stochastic volatility filters | Risk dynamics |
| Detect cycles | Fourier, Wavelet, Band-pass filters | Periodic structures |
| Real-time trading signals | EMA, Kalman filter, adaptive filters | Online estimates |
| Mean reversion | Bollinger bands, Kalman spread filter | Deviations from equilibrium |
| Momentum | Moving averages, exponential filters | Persistent direction |

Documented Market Regularities:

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

| Technical analysis tool | Description | Evaluation from a physicist PhD perspective |
| --- | --- | --- |
| **Price charts (candlesticks, OHLC)** | Visual representation of price evolution over time | **Useful measurement instrument, not a predictive model.** Similar to looking at a raw experimental signal. Valuable for visualization, weak as inference. |
| **Trend lines** | Drawing lines connecting highs/lows to identify direction | Mostly **subjective curve fitting**. Similar to manually fitting a model after seeing the data. High risk of confirmation bias. |
| **Support and resistance** | Price levels where buying/selling pressure supposedly appears | Could have some behavioral basis (human reference points), but classical versions lack a rigorous mechanism. Better interpreted as **market memory / order clustering hypothesis**. |
| **Moving averages** | Smoothing price data to estimate trend | Mathematically legitimate. Equivalent to a **low-pass filter** in signal processing. Can detect persistent trends, but introduces lag. |
| **Moving average crossover** | Buy/sell signals when short and long averages cross | Simple dynamical filter. Some evidence exists in trend-following systems, but many versions are overfit. The question is not the crossover itself but statistical validation. |
| **Momentum indicators (ROC, RSI, MACD)** | Measure recent price velocity or strength | Reasonable as transformations of time series. Momentum has empirical support, but individual indicators are often arbitrary parameterizations. |
| **Relative Strength Index (RSI)** | Measures magnitude of recent gains vs losses | A nonlinear transformation of returns. Useful as a state variable, but "overbought/oversold" interpretation is weak unless supported by statistical testing. |
| **MACD** | Difference between two exponential moving averages | Essentially a band-pass filter. Scientifically interpretable as extracting certain frequencies from a signal. Predictive value depends on regime. |
| **Bollinger Bands** | Price deviations from moving average using volatility bands | More rigorous. Related to volatility estimation and statistical dispersion. Misused when people assume prices must return to the mean. |
| **Chart patterns (head-and-shoulders, flags, triangles)** | Visual geometric configurations believed to predict movement | Weak scientific foundation. High risk of pattern recognition illusion. Humans are excellent at finding patterns in noise. |
| **Elliott Wave Theory** | Claims markets follow fractal wave structures | Very weak from a physics/statistics perspective. Lack of falsifiable rules and strong predictive evidence. |
| **Fibonacci retracement** | Uses Fibonacci ratios as possible reversal levels | Mostly numerological unless tied to measurable behavioral mechanisms. No known physical law supports it. |
| **Volume analysis** | Uses trading volume to interpret conviction | More defensible. Volume represents participation and liquidity. Needs careful modeling because causality is unclear. |
| **On-balance volume (OBV)** | Combines price direction and volume | Simple information aggregation. Plausible but usually weak alone. |
| **Volatility indicators (ATR, volatility bands)** | Measure market fluctuation | Strong scientific basis. Volatility is a measurable stochastic property. Useful for risk modeling. |
| **Market breadth indicators** | Measure participation across many assets | Stronger. Similar to statistical ensemble methods. Aggregated variables often contain more information than individual prices. |
| **Seasonality patterns** | Detect recurring calendar effects | Testable scientifically. Some effects exist, but many disappear after publication due to arbitrage. |
| **Volume-price patterns** | Study relationship between trading activity and price changes | Related to market microstructure. More rigorous when modeled statistically. |
| **Order flow analysis** | Studies bid/ask imbalance and transaction dynamics | Among the strongest technical approaches. Connected to physics-like concepts: flow, liquidity, impact, and non-equilibrium systems. |
| **Market microstructure models** | Analyze how trades create price movement | Scientifically respectable. Uses stochastic processes, agent models, and statistical mechanics ideas. |
| **Machine-learning technical signals** | Use algorithms to discover patterns in market data | Powerful but dangerous. Main risks: overfitting, data leakage, and false discovery. Requires rigorous validation. |
| **Algorithmic trend following** | Systematically exploit persistent price movements | One of the more credible areas. Has empirical evidence across markets, but returns vary over time. |
| **Statistical arbitrage** | Finds temporary deviations between related assets | Strong quantitative foundation. Uses statistics, stochastic modeling, and optimization. |

| Signal | Reliability |
| --- | --- |
| Chart pattern | Low |
| Fourier cycle | Low-medium |
| Technical indicator | Medium-low |
| Momentum | Medium |
| Earnings growth | Medium-high |
| Competitive advantage | High |
| Economic moat | High |

| Factor Model | Return Model / Portfolio Construction | Annual Return | S&P 500 Approx. Return | Alpha (Excess Return) |
| --- | --- | --- | --- | --- |
| CAPM (Market Model) | (R = R_f+\beta(R_m-R_f)) | ~10.0% | ~10.0% | 0.0% |
| Fama-French 3 Factor | Market + Size + Value | ~11.0% | ~10.0% | +1.0% |
| Fama-French 5 Factor | Market + Size + Value + Profitability + Investment | ~11.5% | ~10.0% | +1.5% |
| Carhart 4 Factor | FF3 + Momentum | ~12.0% | ~10.0% | +2.0% |
| Quality Factor Model | High ROE + High margins + Low leverage | ~11.5% | ~10.0% | +1.5% |
| Value Factor Model | Low P/E + Low P/B + High FCF yield | ~11.0% | ~10.0% | +1.0% |
| Momentum Factor Model | Past 12-month winners | ~12.5% | ~10.0% | +2.5% |
| Low Volatility Factor Model | Lowest beta/volatility stocks | ~11.0% | ~10.0% | +1.0% |
| Multi-Factor Model | Value + Quality + Momentum + Low Risk | ~12.0% | ~10.0% | +2.0% |

| Period / Event | Factor Model | Expected Behavior | What Happened | Result |
| --- | --- | --- | --- | --- |
| 1998–2000 Dot-com bubble | Value (HML) | Cheap stocks outperform expensive stocks | Investors preferred internet/growth companies regardless of valuation | Value had one of its worst historical periods |
| 2010–2021 Growth dominance | Value + Quality | Cheap profitable companies should outperform | Low interest rates increased value of future growth cash flows | Growth stocks dominated |
| 2020 COVID crash | Low volatility | Stable companies should fall less | Market panic affected almost everything | Many low-volatility strategies underperformed temporarily |
| 2020–2021 Momentum crash | Momentum | Winners continue winning | Extreme reversal: previous winners collapsed | Momentum portfolios suffered large losses |
| 2008 Financial Crisis | Many factors | Diversification should reduce risk | Systemic financial shock hit many assets together | Factor correlations increased |
| 2022 Inflation shock | Growth/value models | Historical relationships persist | Interest rates rose rapidly | Long-duration growth stocks crashed |
| 2023–2024 AI rally | Value / traditional factors | Fundamentals dominate | Investors paid extreme premiums for AI expectations | Expensive technology stocks outperformed |

Market Micro Structure Models:

| Model | Main Idea | Explains | Typical Use |
| --- | --- | --- | --- |
| **Kyle Model (1985)** | Informed traders trade against noise traders | Price impact of informed orders | Institutional execution |
| **Glosten-Milgrom Model (1985)** | Bid-ask spread compensates market makers for adverse selection | Why spreads exist | Liquidity analysis |
| **Roll Model (1984)** | Spread creates negative autocorrelation in returns | Estimating transaction costs | Historical markets |
| **Amihud Illiquidity Model** | Large price movement per dollar traded indicates low liquidity | Liquidity risk | Asset pricing |
| **Almgren-Chriss Model** | Trading large orders moves prices | Optimal execution | Algorithmic trading |
| **Bouchaud Order Flow Model** | Persistent order flow creates price dynamics | Market impact | Quant trading |
| **Hawkes Process Models** | Trades trigger more trades | Order clustering, volatility | High-frequency trading |
| **LOB (Limit Order Book) Models** | Price emerges from limit orders and cancellations | Short-term prediction | Market making |

A complete trading system needs multiple layers:

| Layer | Question |
| --- | --- |
| Fundamental model | What is the company worth? |
| Factor model | What characteristics have historically worked? |
| Valuation model | Is the price reasonable? |
| Market regime model | Is the environment favorable? |
| Risk model | What can destroy the position? |
| Timing model | When to enter/exit? |

## Index

## Meta

> A note about the note.
> 

## Formulation

> What is the fundamental problem of Quantitative Finance? **The fundamental problem of Quantitative Finance is the *valuation and risk management of uncertain future cash flows in an arbitrage-free, stochastic, and incomplete market.***
> 

> What is the fundamental problem of Investment? **The fundamental problem of Investment is the *optimal  allocation of scarce capital across a universe of risky assets over  time, with the goal of maximizing future utility, under uncertainty,  constraints, and competition from other agents.***
> 

| Concept | Nature | Function / Role |
| --- | --- | --- |
| Financial Product | Packaged offering | Provides access to investment, risk, or savings in a ready-to-use form |
| Financial Instrument | Legal/contractual unit | Represents specific financial claims or obligations; building block of products |
| Financial Mechanism | Process/system | Enables functioning of products/instruments; guides allocation or risk transfer |

## Environment

> This is the unifying perspective for a Computational Financial Agent. It frames the entire endeavor as a **sequential decision-making problem under uncertainty, played against nature and other strategic agents.**
> 

Elements:

- **The Agent (Our CFA):** A goal-directed, learning system. Its "brain" is the **Intelligence** and **Action Generation** layers.
- **The Market (The Environment):** A complex, adaptive, stochastic system that generates price and information streams.

## Market Space

> Which are the types of financial markets?
> 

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

## Problem Space Meta Structure

> We need a model of the world (**Financial Markets, …**) - and a toolbox to act on that model to aid financial decisions - with  an integrated feedback loop - under constraint a risk management model.
> 

> The *meta-structure* frames the universal components across all quantitative finance problems:
> 
1. **State Space:** Prices, cash flows, volatilities, liquidity, states of the world, financial market states, ….
2. **Uncertainty Structure**
    - Stochastic processes (GBM, jump processes, stochastic volatility).
    - Probability measures (real-world (P), risk-neutral (Q)).
3. **Objective Function**
    - Utility maximization
    - Risk minimization
    - Sharpe ratio
    - Tracking error
    - Hedging error
    - Pricing consistency
4. **Constraints:** Capital, leverage, risk limits, liquidity, regulations.
5. **Instruments & Actions**
    - Buy, sell, hedge, rebalance, borrow, lend.
    - Use of derivatives, structured products, funding decisions.
6. **Feedback Loop**
    - New information → update model → update positions → repeat.

## Technique

> Which techniques are used in finance? What is the structure of this space?
> 

### Terminology

| **Term** | **Description** | **Tag(s)** |
| --- | --- | --- |
| Trading Technique | Techniques or methods used in trading financial instruments. | Trading |
| Financial Technique | General techniques applied in finance, including risk management, portfolio optimization, and pricing methods. | Finance |
| Investment Technique | Methods and approaches used to allocate capital for returns, e.g., value investing, momentum strategies. | Investment |
| Investment Principle | Core rules or guidelines that inform investment decisions, e.g., capital preservation, diversification. | Investment |
| Financial Model | Mathematical or computational models used to represent financial processes, assets, or markets. | Modeling |
| Indicator | Metrics or signals used to guide trading or investment decisions, e.g., moving averages, RSI. | Analysis |
| Arbitrage | Exploiting price differences across markets or instruments for risk-free profit. | Trading / Strategy |
| Trade Signal | A specific alert or trigger indicating a potential trading opportunity based on technical, fundamental, or quantitative criteria. | Trading / Signal |
| Asset Allocation | The process of dividing investments among different asset classes to balance risk and return. | Investment / Portfolio |
| Portfolio | A collection of financial assets held by an individual or institution. | Investment / Portfolio |
| Risk Management | Techniques and strategies used to identify, assess, and mitigate financial risk. | Finance / Risk |
| Derivative | A financial instrument whose value depends on the value of an underlying asset, index, or rate. | Trading / Investment |
| Hedge Fund | An investment fund that employs advanced strategies to maximize returns, often with higher risk. | Investment / Fund |
| Mutual Fund | A pooled investment vehicle that collects money from multiple investors to invest in a diversified portfolio. | Investment / Fund |
| Exchange-Traded Fund (ETF) | A type of investment fund traded on stock exchanges, holding assets like stocks or bonds. | Investment / Fund |
| Dividend | A portion of a company’s earnings distributed to shareholders. | Investment / Returns |
| Capital Gain | Profit realized from the sale of an asset at a price higher than its purchase price. | Investment / Returns |
| Liquidity | The ease with which an asset can be converted into cash without significant loss of value. | Finance / Market |
| Volatility | A statistical measure of the dispersion of returns for a given security or market index. | Finance / Risk |
| Leverage | Using borrowed capital to increase the potential return of an investment. | Finance / Strategy |
| Short Selling | Selling a security that the seller does not own, intending to buy it back later at a lower price. | Trading / Strategy |
| Fundamental Analysis | Analyzing a company’s financial statements, industry, and economy to make investment decisions. | Analysis / Investment |
| Technical Analysis | Evaluating securities using historical price and volume data to forecast future price movements. | Analysis / Trading |
| Market Capitalization | The total market value of a company’s outstanding shares. | Investment / Market |
| Yield | The income return on an investment, typically expressed as a percentage of the investment’s cost. | Investment / Returns |
| Beta | A measure of a security’s volatility in relation to the overall market. | Finance / Risk |
| Alpha | The excess return of an investment relative to a benchmark or market index. | Finance / Performance |
| Sharpe Ratio | A measure of risk-adjusted return, calculated as excess return per unit of volatility. | Finance / Performance |
| Sortino Ratio | Similar to Sharpe Ratio but only penalizes downside volatility. | Finance / Performance |
| Rho | Sensitivity of a derivative’s price to changes in interest rates. | Derivative / Risk |
| Theta | Sensitivity of an option’s price to the passage of time (time decay). | Derivative / Risk |
| Vega | Sensitivity of an option’s price to changes in volatility of the underlying asset. | Derivative / Risk |
| Delta | Sensitivity of an option’s price to changes in the price of the underlying asset. | Derivative / Risk |
| Efficient Market Hypothesis (EMH) | The theory that asset prices fully reflect all available information. | Theory / Finance |
| Capital Asset Pricing Model (CAPM) | A model that describes the relationship between expected return and risk of an asset. | Modeling / Finance |
| Black-Scholes Model | A mathematical model for pricing European-style options. | Modeling / Derivative |
| Risk-Adjusted Return | Investment return measured relative to the risk taken. | Finance / Performance |

### Technique Class

> Which are the of Investment Finance Techniques?
> 

> How to use the technique? When to used it? How effective is the technique?
> 

| **Class** | **Description** | **Technique Set** |
| --- | --- | --- |
| **Fundamental Analysis** | Evaluates securities by analyzing underlying economic, financial, and qualitative factors to determine intrinsic value. | - Financial Statement Analysis
- Ratio Analysis (P/E, P/B, ROE, etc.)
- Industry & Sector Analysis
- Management & ESG Analysis
- DCF Valuation
- Economic Moats Analysis |
| **Technical Analysis** | Studies price movements, volume, and market statistics to forecast future price trends using historical data. | - Chart Patterns (Head & Shoulders, Triangles, Flags)
- Technical Indicators (RSI, MACD, Bollinger Bands)
- Candlestick Patterns
- Trendlines & Support/Resistance
- Market Profile & Volume Analysis |
| **Quantitative Analysis** | Uses mathematical and statistical models to identify trading opportunities and evaluate risk. | - Statistical Arbitrage
- Factor Investing (Value, Momentum, Quality)
- Algorithmic Execution
- Machine Learning Models
- Stochastic Calculus (Options Pricing) |
| **Behavioral Finance** | Examines how psychological influences and biases affect investor behavior and market outcomes. | - Sentiment Analysis (Fear & Greed Index, Surveys)
- Overconfidence & Herding Analysis
- Prospect Theory Applications
- Anomaly Detection (January Effect, Weekend Effect) |
| **Risk Management** | Identifies, assesses, and prioritizes risks followed by application of resources to minimize or control their impact. | - Position Sizing (Kelly Criterion, Fixed Fractional)
- Stop-Loss Strategies
- Value at Risk (VaR)
- Stress Testing & Scenario Analysis
- Correlation & Diversification Analysis |
| **Testing Technique** | Systematic methods to validate trading strategies, models, or hypotheses using historical or simulated data. | - Backtesting
- Walk-Forward Analysis
- Monte Carlo Simulation
- Sensitivity Analysis
- Paper Trading
- Out-of-Sample Testing |
| **Macroeconomic Analysis** | Studies large-scale economic factors to understand their impact on markets and asset classes. | - Interest Rate & Monetary Policy Analysis
- Geopolitical Risk Assessment
- Business Cycle Analysis
- Currency & Commodity Trends
- Global Macro Themes (Inflation, Growth) |
| **Alternative Data Analysis** | Uses non-traditional data sources to gain unique investment insights. | - Satellite & Geolocation Data
- Credit Card Transaction Trends
- Web Traffic & Social Sentiment
- Supply Chain & Logistics Data
- ESG & Climate Data |

### Technique Space

> 

We have x options; pick the one to invest?

## Financial Agent

> How do we integrate all financial techniques into a unified system—a *synthetic financial agent* capable of handling the full decision cycle?
> 

> We integrate the techniques of quantitative finance by embedding them into a **single, coherent computational architecture**—a *Financial Agent*—where each method (forecasting, optimization, risk management, execution, evaluation) becomes a **module** within an end-to-end decision pipeline.
> 

> Note: An Alternative Name for this is “Trading System” - “Trading Bot”.
> 

> Where to find trading data?
> 

### Principle

> How to protect the capital?
> 

> How to protect utilities?
> 

> How can I detect when my investment strategy or Financial Agent formulation is breaking down or losing its edge?
> 

> Since no two markets behave the same, how can we design and adapt a model so that it remains valid when applied to a different market?
> 

| **Principle** | **Description** |
| --- | --- |
| **Principles Anchoring** | Every CFA must be grounded in a small set of non-negotiable guiding principles (risk limits, capital preservation thresholds, data integrity rules) that constrain all downstream decisions and prevent drift into dangerous parameter spaces. |
| **Capital Protection Principle** | The most important goal of any CFA is to protect capital: avoid ruin, preserve liquidity, and enforce hard limits on losses before pursuing returns. |
| **Utility Proterction Principle** | Beyond capital, the CFA must protect the investor’s utility or objectives: avoid outcomes that reduce long-term expected utility, account for risk preferences, and prevent strategies that maximize short-term gains at the expense of long-term goals. |
| **Dynamic Adaptation** | The system should adjust parameters, models, and priors as market regimes change—*but under controlled rates* and with guardrails that avoid oscillatory or runaway adaptation. |
| **Layered Defense Against Overfitting** | Overfitting must be attacked at multiple layers: model selection, regularization, cross-regime testing, rolling validation, live paper trading, and adversarial stress testing; no single defense is sufficient. |
| **The Sandbox-to-Production Continuum** | Every CFA operates across environments—research, sandbox, staging, production—with strict promotion criteria, diagnostic parity across environments, and continuous monitoring for divergence. |
| **Pre-Mortem & Anti-Fragility Engineering** | Before deployment, simulate failure modes (“pre-mortems”) and design mechanisms so the system *benefits* from volatility or model stress—capital protection through convexity. |
| **Principle of Explicable Actions** | The CFA must produce *audit-ready* explanations for signals, actions, and state transitions; no opaque internal processes whose outputs cannot be traced to inputs. |
| **Principle of Explicit Assumptions (No Mysticism)** | All assumptions—market microstructure, liquidity, stationarity, alpha decay, execution costs—must be explicitly documented, testable, and version-controlled; no implicit reasoning. |
| **Principle of Uncertainty Calibration** | Forecasts must express uncertainty correctly (probabilistic calibration, entropy measures, risk-of-ruin estimates) to prevent overconfident allocation. |
| **Principle of Non-Stationarity Awareness** | The CFA should treat non-stationarity as the *default* market property: regime shifts, structural breaks, alpha decay, volatility clustering; tests for instability must run continuously. |
| **Principle of Robustness Over Optimality** | Prefer models that maintain performance across market regimes to models that maximize backtest performance; robust > optimal. |
| **Principle of Evaluation in Adversarial Conditions** | Evaluate the CFA against conditions *designed to break it*: liquidity droughts, slippage shocks, delayed data, random noise injections, adversarial price paths. |
| **Principle of Causal Neutrality** | CFAs should avoid claiming causal structure unless supported by strong evidence; strategies must operate correctly under causally ambiguous or purely correlational environments. |
| **Principle of Continuous Diagnostics** | Implement continuous, real-time checks: PnL decomposition, feature drift, execution quality, model health indicators, correlation shifts, regime change detectors. |
| **Principle of Modular Replaceability** | Each CFA module (feature extractor, forecaster, execution engine) should be independently replaceable without system-wide redesign; enables rapid iteration and safe upgrades. |
| **Principle of Separation of Epistemic and Action Layers** | Keep *world modeling* (what you believe) separate from *decision making* (what you do with beliefs); enforces clarity, reduces hidden coupling, and supports safer model tuning. |
| **Principle of Data Provenance and Integrity** | All data must have verifiable lineage, timestamping, filtering, and patch notes; corrupted or stale data should be automatically quarantined. |
| **Principle of Controlled Adaptation** | Adaptation rates (learning rates, parameter decay, signal updates) must be bounded, supervised, and subject to rate limiters to prevent model destabilization. |
| **Principle of Safety-First Risk Management** | Always model *ruin* before *return*: enforce capital floors, stop-loss logic, loss-of-signal protection, and convex exposure limits. |
| **Principle of Explainability and Auditability** | The CFA should produce interpretable logs of decisions, feature states, model outputs, and risk changes—enabling audits, debugging, and post-mortems. |
| **Principle of Comparative Benchmarking** | Every CFA should be evaluated relative to multiple baselines: buy-and-hold, random strategies, simple technical rules, cross-market tests; good results must *beat naive baselines*. |

### Overview

- Data & Infrastructure Layer
- Intelligence Layer
- Action Generation Layer
- Portfolio Management Layer
- Risk Management Layer
- Execution Engine
- Learning, Evaluation & Adaptation
- Monitoring & Operations
- Governance & Compliance

### World Model

> How should we model the world to design better agents? What inductive biases should we embed into those agents?
> 

> What is a regime? How to model the regime change?
> 

### Design

> What is the structure of a CFA?
> 

> See more in [CFA: Design](/view.html?p=notes/technica/finance/quantitative-finance/computational-financial-agent/cfa-design.md).
> 

### Validation

> How to validate my CFA? How to make sure that I am not being fool by randomness?
> 

> See more in [CFA: Validation](/view.html?p=notes/technica/finance/quantitative-finance/computational-financial-agent/cfa-validation.md).
> 
- Robustness Validation
- Statistical Reliability
- Overfitting Detection
- Anti-Randomness Diagnostics

### Implementation

> How to evaluate the  CFA?
> 

> See more in [CFA: Implementation](/view.html?p=notes/technica/finance/quantitative-finance/computational-financial-agent/cfa-implementation.md).
> 

### Evaluation

> How to evaluate the  CFA?
> 

| **Category** | **Metric (Criteria)** | **Description** | **Metric Evaluation Note** |
| --- | --- | --- | --- |
| **Return Performance** | **Absolute Return** | Measures total profit/loss over a period. | Must be risk-adjusted; absolute return alone is misleading. |
|  | **Annualized Return** | Standardizes returns to yearly comparison. | Good for comparing agents with different time horizons. |
|  | **Win Rate** | % of trades that are profitable. | Naive: does not account for profit magnitude; can be high but unprofitable. |
|  | **Profit Factor** | Total gross profit / total gross loss. | More informative than win rate; >1.3 generally decent. |
|  | **Expectancy** | Average return per trade adjusted for probabilities. | Strong metric for strategy robustness. |
| **Risk & Stability** | **Max Drawdown (MDD)** | Largest peak-to-trough loss. | Critical; high returns with high MDD = unstable agent. |
|  | **Volatility (Std. Dev.)** | Variability of returns. | Lower volatility → more stable agent. |
|  | **Sharpe Ratio** | Excess return per unit of volatility. | Widely used; penalizes volatility. |
|  | **Sortino Ratio** | Like Sharpe but penalizes only downside volatility. | Better for asymmetric strategies. |
|  | **Value at Risk (VaR)** | Worst expected loss at a given probability. | Needs careful interpretation; often misused. |
|  | **Conditional VaR (CVaR)** | Expected loss *beyond* VaR level. | More conservative and informative than VaR. |
| **Execution & Market Interaction** | **Slippage Rate** | Difference between expected and actual execution price. | Reveals real-world viability; backtests must account for it. |
|  | **Latency Sensitivity** | How performance changes as execution latency increases. | Required for HFT or fast-reactive agents. |
|  | **Order Fill Rate** | % of orders fully or partially filled. | Low fill rate strategies may be unrealistic. |
|  | **Market Impact Cost** | Price changes caused by the agent's trades. | Crucial for agents with large order sizes. |
| **Robustness & Generalization** | **Overfitting Score (e.g., Train/Test Split Drift)** | Measures divergence between in-sample and out-of-sample performance. | High divergence = overfit agent. |
|  | **Regime Robustness** | Performance across market regimes (bull, bear, sideways, high-vol). | Essential for long-term viability. |
|  | **Parameter Sensitivity** | How sensitive agent performance is to small changes in parameters. | High sensitivity = fragile agent. |
|  | **Walk-Forward Stability** | Performance consistency across walk-forward periods. | Key metric for systematic agents. |
| **Operational Efficiency** | **Compute Efficiency** | Required compute resources (CPU, GPU, RAM). | Important for production deployment and scaling. |
|  | **Energy Cost** | Particularly relevant for large-scale ML agents. | Increasingly relevant in production environments. |
|  | **Training Time** | Time needed to train or retrain the agent. | Determines adaptability to changing market conditions. |
|  | **Inference Time** | Time needed to produce a trading decision. | Critical for high-frequency or reactive agents. |
| **Behavioral & Structural Properties** | **Exploration vs. Exploitation Balance** | Whether the agent explores new strategies or exploits known ones. | Poor balance reduces adaptability or stability. |
|  | **Policy Stability** | Consistency of decisions under similar market states. | Too unstable may imply noise-driven behavior. |
|  | **Interpretability** | How easy it is to explain agent rationale. | Critical for risk and compliance teams. |
| **Compliance & Safety** | **Regulatory Constraints Respect** | Adherence to position limits, reporting, market rules. | Mandatory for real-world institutional deployment. |
|  | **Risk Limit Compliance** | Whether the agent respects internal risk limits. | Must be zero-tolerance for production. |
|  | **Black Swan Sensitivity** | Behavior in tail-risk events. | Stress-testing essential. |

### Evolution

> How can the CFA be strengthened, and what levels of intervention exist—from deep structural redesigns to shallow, incremental or parametric adjustments?
> 

> When Should I Deprecated the CFA?
> 

> See more in [CFA: Evolution](/view.html?p=notes/technica/finance/quantitative-finance/computational-financial-agent/cfa-evolution.md).
> 

### Pitfalls

> Which are the pitfalls in the CFA Design?
> 

| **Pitfall** | **Description** |
| --- | --- |
| **Vague or Unstated Assumptions** | Building models without explicitly defining the market structure, behavioral assumptions, or data-generating process; leads to untestable or mystical reasoning. |
| **Overfitting to Noise** | Designing models that memorize idiosyncrasies of historical data rather than capturing persistent structure; typically caused by too much complexity or weak validation. |
| **Data Leakage (Lookahead Bias)** | Using future information in training, feature construction, or labeling; produces unrealistically good backtests and immediate failure in live trading. |
| **Mis-specified Data Pipeline** | Poor handling of timestamps, corporate actions, survivorship bias, missing data, and asynchronous feeds; results in a corrupted “view” of the market. |
| **Confusing Correlation with Causation** | Assuming predictive signals have causal meaning; leads to fragile strategies, story-telling, and regime-dependent breakdowns. |
| **Ignoring Market Microstructure** | Designing signals or execution logic without accounting for spreads, slippage, queue position, liquidity, and latency; leads to PnL erosion in production. |
| **Model–Action Mixing** | Tangling prediction with decision logic; prevents clean evaluation, creates feedback loops, and obscures which component is responsible for failure. |
| **No Uncertainty Modeling** | Using point-estimates instead of distributions; produces oversized positions, overconfidence, and catastrophic drawdowns. |
| **Assuming Stationarity** | Treating markets as stable; ignoring regime changes, structural breaks, volatility shifts, and time-varying relationships. |
| **Over-Optimizing Objective Functions** | Designing portfolio or trading logic that becomes excessively tuned to historical conditions; fragile under live conditions. |
| **Ignoring Tail Risk** | Failing to consider rare events, liquidity crises, or correlated crashes; creates strategies with high Sharpe until they blow up. |
| **Poor Risk Constraints** | Weak or nonexistent leverage, exposure, or drawdown constraints; CFA becomes unbounded and can self-destruct. |
| **Lack of Modular Design** | Tight coupling between models, data sources, and execution; makes replacing or upgrading components slow and error-prone. |
| **No Drift or Regime Monitoring** | Not detecting when the CFA’s assumptions break, signals decay, or market structure changes; results in silent degradation. |
| **Overreliance on Backtests** | Assuming strong backtest results imply future performance; ignoring live experiments, forward tests, and robustness checks. |
| **Ignoring Execution & Costs** | Designing strategies that appear profitable before accounting for transaction costs, fees, settlement constraints, and liquidity. |
| **Insufficient Stress Testing** | Not testing across historical crises, synthetic shocks, volatility spikes, and model-breaking scenarios; leads to fragile CFAs. |
| **Bad Incentive Structures** | Researchers optimizing for backtest performance, not robustness; leads to deception, hidden assumptions, and model gaming. |
| **Missing Governance & Monitoring** | No versioning, approvals, explainability, or kill-switches; dangerous in regulated or institutional environments. |
| **Lack of Scientific Discipline** | Designing without a clear hypothesis, mechanism, falsification plan, or alternative explanations; leads to pseudo-scientific “edge hunting.” |

## Does factor models failed in a predictable way - or at least - are they pattern behind them?

Excellent question. Yes, factor failures do exhibit recurring patterns, and understanding them can make you a much more disciplined investor—even if they are difficult to exploit predictably.

I’ll break down the most important patterns, what causes them, and why they don’t offer an easy escape hatch.

---

### 1. Macro‑regime patterns

Each factor tends to struggle in specific economic environments. The relationships are intuitive and fairly consistent:

| Factor | Typically struggles when… | Recent example |
| --- | --- | --- |
| **Value** | Long periods of falling interest rates, low inflation, and slow GDP growth. Growth stocks get bid up on distant cash flows. | 2017–2020: lowest rates in history, value massively underperformed. |
| **Momentum** | Sharp market regime shifts—especially rapid reversals from a bear market low or a sector rotation. Momentum gets whipsawed. | March–April 2020: value stocks suddenly ripped higher, momentum crashed. |
| **Low Volatility** | Strong, broad-based bull markets driven by speculative risk appetite (often after recessions). Low‑vol stocks get left behind. | 2020–2021: “meme stock” mania, low‑vol underperformed. |
| **Quality** | When highly profitable companies become very expensive and mean‑revert, or when low‑quality junk rallies hardest (early cycle). | 2009: lowest-quality stocks roared back from the financial crisis. |

**Pattern:** Factor failures are often clustered in specific macro backdrops. A value crash rarely happens in a high‑inflation, rising‑rate world; momentum rarely crashes outside of sharp turning points.

---

### 2. Factor “crowding” and valuation extremes

Every factor can become a victim of its own success. As a factor becomes popular (e.g., through ETFs, quant funds), its valuations get stretched, and forward returns decline. This shows up as:

- **Spread extremes**: The valuation gap between the cheapest and most expensive stocks widens far beyond historical norms (Value). Momentum stocks’ price trends become parabolic. Low‑vol stocks trade at P/E premiums.
- **Flows and fund concentration**: Academic research shows that when a factor becomes heavily owned by active managers, its subsequent returns are significantly lower (crowding effect).
- **Reversal after extreme drawdowns/run‑ups**: A factor that has suffered a 10‑year drought (like Value in 2020) often delivers strong recovery, while one with a decade of outperformance (Growth) often cools off.

**Pattern:** Long periods of poor performance often follow periods of extreme popularity and stretched valuations. The *duration* of the failure is correlated with how extreme the starting point was.

---

### 3. Factor momentum and factor reversal

Factors themselves exhibit momentum over intermediate horizons (6–12 months) and reversal over long horizons (3–5 years). That means:

- **Factor momentum**: A factor that has worked well recently tends to keep working for a while, and a failing factor tends to keep failing. This makes drawdowns persistent.
- **Factor reversal**: Over multi‑year periods, extreme factor returns tend to mean‑revert. This creates the classic “value investor capitulation” moment just before a rebound.

Many quant funds actually use **factor momentum** as a signal to tilt their portfolios, but this is a different layer on top of a stock‑selection model and comes with its own whipsaw risks.

---

### 4. Volatility‑regime patterns

Factor failures often coincide with volatility spikes. For example:

- Momentum and Low Vol both tend to suffer when the VIX jumps suddenly, because correlations go to 1 and the market moves violently against previous trends.
- Quality and Value sometimes hold up better during such spikes (depending on the nature of the shock), but not always.

The “Quant Quake” of August 2007 and the March 2020 crash are textbook cases: multi‑factor portfolios got hit hard as leverage was unwound and correlations surged. This is a pattern: factor failures cluster around **liquidity crises**.

---

### 5. Can you use these patterns to avoid failures?

This is the million‑dollar question. The patterns are real but *ex‑ante* timing is extremely difficult for a few reasons:

- **Small sample size**: There have been only a few true regime shifts (2000, 2008, 2020, 2022). Fitting a timing model to a handful of events is a recipe for overfitting.
- **Fuzzy boundaries**: You can see that “value struggles when rates fall,” but rates can fall for a decade, and you’d have been out of value the whole time—missed the eventual snapback. The pattern is directionally correct, but not precise enough to trade on.
- **Lags and false signals**: Factor valuations can stay extreme for years before mean‑reverting. Crowding can unwind slowly, then violently. A timing signal that gets you out too early (or too late) often does more harm than good.

Most successful practitioners therefore **accept factor failures as a cost of doing business** and rely on:

- **Factor diversification**: Combining uncorrelated factors ensures you’re rarely losing on all fronts at once.
- **Equal‑weight/symmetric rebalancing**: Automatically buys factors when they are down, which embeds a mild implicit timing benefit without explicit forecasting.
- **Discipline**: Knowing these patterns exist helps you stay invested during drawdowns, because you understand *why* your portfolio is underperforming and that it’s historically normal.

---

### Bottom line

Factor failures are not random; they follow regimes of macro, valuation, and volatility. But those patterns are far easier to describe in hindsight than to forecast in real time. The 4‑factor model already protects you by spreading bets across factors that tend to fail at different times. Adding a factor‑timing overlay is possible but often introduces more problems than it solves. If you want, I can show you the historical drawdown profile of a multi‑factor portfolio versus the S&P 500, highlighting exactly when and why it lagged, so you can internalize what a failure period actually feels like.

## Forrest

---

- [ ]  https://afajof.org/most-cited-articles/

| # | **Paper (Year)** | **Author(s)** | **Core Contribution** | **Field / Tags** |
| --- | --- | --- | --- | --- |
| **Foundations & Portfolio Theory** |  |  |  |  |
| 1 | [**Portfolio Selection**](https://www.math.ust.hk/~maykwok/courses/ma362/07F/markowitz_JF.pdf) (1952) | Harry Markowitz | Introduces **mean-variance optimization** and the concept of the **efficient frontier**. | Portfolio Theory, Foundations |
| 2 | [**The Valuation of Risk Assets and the Selection of Risky Investments in Stock Portfolios and Capital Budgets**](https://www.csun.edu/~zz1802/Finance%20403/Web%20Stuffs/Important%20Papers/Lintner-The-Valuation-of-Risk-Assets.pdf) (1965) | John Lintner | Independent derivation of the **Capital Asset Pricing Model (CAPM)**. | Asset Pricing, CAPM |
| 3 | [**Capital Asset Prices: A Theory of Market Equilibrium Under Conditions of Risk**](https://efinance.org.cn/cn/fm/Sharpe%20Capital%20Asset%20Prices%20A%20Theory%20of%20Market%20Equilibrium%20under%20Conditions%20of%20Risk.pdf) (1964) | William Sharpe | Seminal paper on the **CAPM**, linking risk and expected return via **beta**. | Asset Pricing, CAPM, Equilibrium |
| 4 | [**Liquidity Preference as Behavior Towards Risk**](https://cowles.yale.edu/sites/default/files/files/pub/mon/m25-all.pdf) (1958) | James Tobin | **Separation Theorem** – the choice of the optimal risky portfolio is separate from the investor's risk preference. | Portfolio Theory, Monetary Economics |
| 5 | [**Optimal Consumption and Portfolio Rules in a Continuous-Time Model**](https://www.math.nyu.edu/~avellane/Vol.51.No.3.0031-0155.pdf) (1971) | Robert C. Merton | Extends portfolio theory to continuous time, laying groundwork for intertemporal models and stochastic calculus in finance. | Continuous-Time Finance, ICAPM |
| **Asset Pricing & Factor Models** |  |  |  |  |
| 6 | [**The Arbitrage Theory of Capital Asset Pricing**](https://www.ems.bbk.ac.uk/for_students/msc_economics/financial_economics/2015/ross.pdf) (1976) | Stephen A. Ross | Develops the **Arbitrage Pricing Theory (APT)**, a multi-factor alternative to CAPM. | Asset Pricing, APT, Factor Models |
| 7 | [**Common Risk Factors in the Returns on Stocks and Bonds**](https://www.sciencedirect.com/science/article/pii/0304405X93900235) (1993) | Eugene F. Fama & Kenneth R. French | Introduces the **Fama-French Three-Factor Model** (Market, Size, Value). | Asset Pricing, Factor Models, Empirical |
| 8 | [**Multifactor Explanations of Asset Pricing Anomalies**](http://rady.ucsd.edu/faculty/directory/valkanov/pub/classes/mfe/docs/fama_french_1996.pdf) (1996) | Eugene F. Fama & Kenneth R. French | Extends the three-factor model to explain many cross-sectional anomalies. | Asset Pricing, Anomalies |
| 9 | [**On Persistence in Mutual Fund Performance**](http://rady.ucsd.edu/faculty/directory/valkanov/pub/classes/mfe/docs/carhart_1997_jf.pdf) (1997) | Mark M. Carhart | Adds a **momentum factor (WML)** to create the **Carhart Four-Factor Model**. | Asset Pricing, Factor Models, Performance |
| 10 | [**The Cross-Section of Expected Stock Returns**](http://pages.stern.nyu.edu/~lpederse/courses/LAP/papers/Fama,%20French%20J%20F%201992.pdf) (1992) | Eugene F. Fama & Kenneth R. French | Landmark empirical paper establishing the power of size and book-to-market in explaining returns. | Asset Pricing, Empirical, Cross-Section |
| 11 | [**Value and Momentum Everywhere**](https://www.jstor.org/stable/23345494) (2013) | Clifford S. Asness, Tobias J. Moskowitz, Lasse Heje Pedersen | Demonstrates the **global pervasiveness** of value and momentum premiums across diverse asset classes. | Factor Investing, Global, Momentum, Value |
| 12 | [**A Critique of the Asset Pricing Theory's Tests**](https://www0.gsb.columbia.edu/faculty/michaelbrandt/teaching/fall2005/b_readings/roll_critique.pdf) (1977) | Richard Roll | The "Roll Critique" – argues the true market portfolio is unobservable, making CAPM inherently untestable. | Asset Pricing, Theory |
| 13 | [**Bad Beta, Good Beta**](https://scholar.harvard.edu/campbell/files/cv_beta.pdf) (2004) | John Y. Campbell & Tuomo Vuolteenaho | Decomposes beta into **cash-flow beta** (bad) and **discount-rate beta** (good). | Asset Pricing, Beta Decomposition |
| 14 | [**Production-Based Asset Pricing**](https://faculty.chicagobooth.edu/-/media/faculty/john-cochrane/research/papers/production_based_asset_pricing.pdf) (1991) | John H. Cochrane | Links asset prices to real economic activity through firm investment decisions. | Asset Pricing, Macro-Finance |
| 15 | [**The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors**](http://pages.stern.nyu.edu/~dbackus/Exotic_1/Campbell_Shiller_RFS_88_dp_ratio.pdf) (1988) | John Y. Campbell & Robert J. Shiller | Develops the **Campbell-Shiller variance decomposition** and popularizes the Shiller P/E ratio. | Equity Premium, Valuation |
| **Corporate Finance** |  |  |  |  |
| 16 | [**The Cost of Capital, Corporation Finance and the Theory of Investment**](https://www.iei.liu.se/fek/frist/723g18/miller_modigliani_1958.pdf) (1958) | Franco Modigliani & Merton Miller | **MM Theorem I:** In perfect markets, capital structure is irrelevant to firm value. | Corporate Finance, Capital Structure, Foundations |
| 17 | [**Corporate Income Taxes and the Cost of Capital: A Correction**](http://www.jstor.org/stable/1809167) (1963) | Franco Modigliani & Merton Miller | **MM Theorem II:** With corporate taxes, debt financing increases firm value due to the tax shield. | Corporate Finance, Taxes |
| 18 | [**Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure**](https://www.sfu.ca/~wainwrig/Econ400/jensen-meckling.pdf) (1976) | Michael C. Jensen & William H. Meckling | Foundational **agency theory** paper defining the principal-agent problem in corporations. | Corporate Finance, Governance, Agency Theory |
| 19 | [**Corporate Financing and Investment Decisions When Firms Have Information That Investors Do Not Have**](https://www.nber.org/system/files/working_papers/w1396/w1396.pdf) (1984) | Stewart C. Myers & Nicholas S. Majluf | Introduces the **pecking order theory** of financing (internal > debt > equity). | Corporate Finance, Information Asymmetry |
| 20 | [**Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers**](https://www.sciencedirect.com/science/article/abs/pii/0304405X86900298) (1986) | Michael C. Jensen | Argues that debt disciplines managers by reducing "free cash flow" they can waste. | Corporate Finance, Governance, Leverage |
| 21 | [**The Pricing of Options and Corporate Liabilities**](https://www.cs.princeton.edu/courses/archive/fall09/cos323/papers/black_scholes73.pdf) (1973) | Fischer Black & Myron Scholes | While famous for options, it also provides the **Black-Scholes-Merton model for risky debt**. | Corporate Finance, Credit Risk, Derivatives |
| 22 | [**The Determinants of Corporate Leverage**](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1967.tb00290.x) (1967) | David Durand | Early, clear empirical test of capital structure theories (Net Income vs. Net Operating Income approaches). | Corporate Finance, Empirical |
| **Market Microstructure & Liquidity** |  |  |  |  |
| 23 | [**Continuous Auctions and Insider Trading**](https://www.jstor.org/stable/1913210) (1985) | Albert S. "Pete" Kyle | Introduces the **Kyle Model**, defining market impact (λ) and the concept of price informativeness. | Microstructure, Informed Trading, Price Impact |
| 24 | [**Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders**](https://www.jstor.org/stable/2328013) (1985) | Lawrence R. Glosten & Paul R. Milgrom | Sequential trade model where the bid-ask spread is driven purely by **asymmetric information**. | Microstructure, Bid-Ask Spread, Information |
| 25 | [**A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market**](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1984.tb03897.x) (1984) | Richard Roll | **The Roll Model** – estimates the effective bid-ask spread from the serial covariance of price changes. | Microstructure, Liquidity Measurement |
| 26 | [**The Measurement of Information from Financial Markets**](https://www.jstor.org/stable/2328882) (1992) | Joel Hasbrouck | Introduces **Hasbrouck's Vector Autoregression (VAR)** model to measure price impact and information shares. | Microstructure, Price Discovery |
| 27 | [**Price, Trade Size, and Information in Securities Markets**](http://rady.ucsd.edu/faculty/directory/valkanov/pub/classes/mfe/docs/easley_ohara_1987_jfe.pdf) (1987) | David Easley & Maureen O'Hara | Introduces the **Easley-O'Hara model** linking trade size to information content. | Microstructure, Information Asymmetry |
| **Derivatives & Fixed Income** |  |  |  |  |
| 28 | [**The Pricing of Options and Corporate Liabilities**](https://www.cs.princeton.edu/courses/archive/fall09/cos323/papers/black_scholes73.pdf) (1973) | Fischer Black & Myron Scholes | **Black-Scholes-Merton Option Pricing Model** – provides a closed-form solution for European option prices. | Derivatives, Continuous-Time, Hedging |
| 29 | [**Theory of Rational Option Pricing**](http://people.stern.nyu.edu/adamodar/pdfiles/eqnotes/papers/optionpricing.pdf) (1973) | Robert C. Merton | Generalizes Black-Scholes, introduces continuous-time arbitrage reasoning, and treats dividends. | Derivatives, Continuous-Time, Theory |
| 30 | [**A Theory of the Term Structure of Interest Rates**](https://people.duke.edu/~charvey/Teaching/BA453_2004/cox_ingersoll_ross.pdf) (1985) | John C. Cox, Jonathan E. Ingersoll, Stephen A. Ross | The **CIR model** – a foundational equilibrium model for the term structure. | Fixed Income, Term Structure Models |
| 31 | [**Pricing Interest-Rate-Derivative Securities**](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp393.pdf?73f5f8a2e7f7a7df341f4d7b3d4f1cfb) (1990) | David Heath, Robert Jarrow, Andrew Morton | Introduces the **Heath-Jarrow-Morton (HJM) framework** for modeling the entire forward rate curve. | Fixed Income, Derivatives, HJM Framework |
| 32 | [**Modeling Term Structures of Defaultable Bonds**](https://www.darrellduffie.com/uploads/pubs/duffiesingleton1999.pdf) (1999) | Darrell Duffie & Kenneth Singleton | Key **reduced-form model** for pricing credit-risky bonds and credit derivatives. | Credit Risk, Fixed Income, Reduced-Form Models |
| **Behavioral Finance & Limits to Arbitrage** |  |  |  |  |
| 33 | [**Does the Stock Market Overreact?**](https://www.jstor.org/stable/2327804) (1985) | Werner F. M. De Bondt & Richard Thaler | Pioneering paper documenting **long-term reversals**, attributed to investor overreaction. | Behavioral Finance, Anomalies, Contrarian |
| 34 | [**The Limits of Arbitrage**](https://www.nber.org/system/files/working_papers/w5162/w5162.pdf) (1997) | Andrei Shleifer & Robert W. Vishny | Explains why rational arbitrageurs may fail to correct mispricing due to **agency problems and funding constraints**. | Behavioral Finance, Limits to Arbitrage, Theory |
| 35 | [**Contrarian Investment, Extrapolation, and Risk**](https://www.nber.org/system/files/working_papers/w4368/w4368.pdf) (1994) | Josef Lakonishok, Andrei Shleifer, Robert W. Vishny | Argues the **value premium** is a result of investor behavioral errors (extrapolation), not risk. | Behavioral Finance, Value Investing |
| 36 | [**Investor Sentiment and the Cross-Section of Stock Returns**](https://www.jstor.org/stable/10.1086/503645) (2006) | Malcolm Baker & Jeffrey Wurgler | Constructs a sentiment index and shows its influence is strongest on stocks that are hard to arbitrage. | Behavioral Finance, Sentiment, Cross-Section |
| 37 | [**A Model of Investor Sentiment**](https://www.nber.org/system/files/working_papers/w5926/w5926.pdf) (1998) | Nicholas Barberis, Andrei Shleifer, Robert Vishny | Formal model with **representativeness** and **conservatism** biases to explain under/overreaction. | Behavioral Finance, Theory, Models |
| **Empirical Anomalies & Investment Strategies** |  |  |  |  |
| 38 | [**Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency**](https://www.jstor.org/stable/2328882) (1993) | Narasimhan Jegadeesh & Sheridan Titman | Definitive paper documenting **intermediate-horizon momentum** in stock returns. | Momentum, Anomalies, Empirical |
| 39 | [**Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends?**](https://www.jstor.org/stable/1882391) (1981) | Robert J. Shiller | Challenges market efficiency by showing excess volatility of prices relative to fundamentals. | Volatility, Market Efficiency, Anomalies |
| 40 | [**The Cross-Section of Volatility and Expected Returns**](http://rady.ucsd.edu/faculty/directory/valkanov/pub/classes/mfe/docs/ang_etal_2006_jf.pdf) (2006) | Andrew Ang, Robert J. Hodrick, Yuhang Xing, Xiaoyan Zhang | Documents the **low-volatility anomaly** (low-beta/vol stocks have high risk-adjusted returns). | Anomalies, Volatility, Asset Pricing |
| 41 | [**Do Stock Prices Fully Reflect Information in Accruals and Cash Flows About Future Earnings?**](http://rady.ucsd.edu/faculty/directory/valkanov/pub/classes/mfe/docs/sloan_1996_The_accounting_review.pdf) (1996) | Richard G. Sloan | Discovers the **accrual anomaly** – high accruals predict low future returns. | Accounting & Finance, Anomalies, Mispricing |
| 42 | [**The January Effect and Other Seasonal Anomalies**](https://www.jstor.org/stable/2330769) (1987) | Michael S. Rozeff & William R. Kinney | Early, clear documentation of the **January effect** (small-cap outperformance). | Seasonality, Anomalies, Empirical |
| **Risk & Return** |  |  |  |  |
| 43 | [**On the Impossibility of Informationally Efficient Markets**](https://www.jstor.org/stable/1803468) (1980) | Sanford J. Grossman & Joseph E. Stiglitz | The **Grossman-Stiglitz Paradox** – if markets are perfectly efficient, no one has incentive to gather costly information, so they cannot be efficient. | Market Efficiency, Information, Theory |
| 44 | [**By Force of Habit: A Consumption-Based Model of Aggregate Stock Market Behavior**](https://www.jstor.org/stable/2999742) (1999) | John Y. Campbell & John H. Cochrane | **Habit formation model** to explain high equity premium and volatility. | Asset Pricing, Equity Premium Puzzle, Consumption |
| 45 | [**The Equity Premium: A Puzzle**](https://www.jstor.org/stable/1912498) (1985) | Rajnish Mehra & Edward C. Prescott | Formally identifies the **equity premium puzzle** – historical stock returns are too high relative to bonds under standard models. | Asset Pricing, Equity Premium Puzzle |
| **Performance & Mutual Funds** |  |  |  |  |
| 46 | [**Can Stock Market Forecasters Forecast?**](https://www.jstor.org/stable/2976952) (1933) | Alfred Cowles III | One of the first rigorous statistical studies showing that professional forecasts fail to beat the market. | Performance Measurement, Market Efficiency |
| 47 | [**Luck versus Skill in the Cross-Section of Mutual Fund Returns**](https://www.jstor.org/stable/27896194) (2010) | Eugene F. Fama & Kenneth R. French | Applies false discovery rate analysis to show that **very few active managers exhibit genuine skill**. | Performance, Mutual Funds, Active Management |
| 48 | [**A Five-Factor Asset Pricing Model**](https://www.sciencedirect.com/science/article/abs/pii/S0304405X14002323) (2015) | Eugene F. Fama & Kenneth R. French | Introduces the **Fama-French Five-Factor Model** (adding Profitability and Investment factors to Market, Size, Value). | Asset Pricing, Factor Models, Empirical |
| **Methodology & Econometrics** |  |  |  |  |
| 49 | [**Econometric Issues in the Analysis of Regressions with Generated Regressors**](https://www.jstor.org/stable/1912773) (1984) | Adrian Pagan | Influential methodological paper on handling **generated regressors** (like betas) in finance tests. | Econometrics, Methodology |
| 50 | [**The Myth of Long-Horizon Predictability**](https://onlinelibrary.wiley.com/doi/abs/10.1111/1540-6261.00444) (2005) | Jacob Boudoukh, Matthew Richardson, Robert F. Whitelaw | Critically examines claims of long-horizon return predictability, highlighting statistical pitfalls. | Predictability, Econometrics, Methodology |

- - https://archive.org/details/bondmarketsanaly0000fabo_w4n1/mode/2up
- "The Little Book of Valuation: How to Value a Company, Pick a Stock, and Profit" by Aswath Damodaran
- "Financial Shenanigans: How to Detect Accounting Gimmicks & Fraud in Financial Reports" by Howard M. Schilit
- HBR Guide to Buying a Small Business: Think Big, Buy Small, Own Your Own Company (HBR Guide Series)
- https://www.amazon.com/Big-Book-Dashboards-Visualizing-Real-World/dp/1119282713/146-9073955-0494202?psc=1
- "Theory of Investment Value" by John Burr Williams (1938)
- "Asset Pricing" by John H. Cochrane (Revised Edition, 2005)
- "The Econometrics of Financial Markets" by Campbell, Lo, and MacKinlay (1997)
- O'Hara's "Market Microstructure Theory" is the classic.
- "Fractals and Scaling in Finance: Discontinuity, Concentration, Risk" by Benoit B. Mandelbrot (1997)
- https://www.amazon.com/Analysis-Financial-Time-Ruey-Tsay/dp/0470414359
- The Econometrics of Financial Markets 2nd ed. Edition
- [https://www.amazon.com/Asset-Pricing-John-H-Cochrane/dp/0691121370/146-9073955-0494202?psc=1](https://www.amazon.com/Asset-Pricing-John-H-Cochrane/dp/0691121370/146-9073955-0494202?psc=1)
- [https://www.amazon.com/Market-Wizards-Updated-Interviews-Traders/dp/1118273052](https://www.amazon.com/Market-Wizards-Updated-Interviews-Traders/dp/1118273052)
- [https://www.amazon.com/Technical-Analysis-Financial-Markets-Comprehensive/dp/0735200661?](https://www.amazon.com/Technical-Analysis-Financial-Markets-Comprehensive/dp/0735200661?)
- https://zbib.org/687f3c1ee01e4a0787211d8135d89f52
- https://www.amazon.com/Security-Analysis-Foreword-Buffett-Editions/dp/0071592539

— 

Quantitative finance on the stock market spans several broad methodological families. Each addresses a different question: forecasting returns, valuing assets, managing risk, or optimizing execution.

| Area | Main Question | Representative Methods |
| --- | --- | --- |
| **Asset Pricing** | What determines expected returns? | CAPM, Arbitrage Pricing Theory (APT), Fama–French factor models, stochastic discount factor models |
| **Factor Investing** | Which characteristics predict returns? | Value, momentum, quality, profitability, investment, low volatility, liquidity factors |
| **Time Series Modeling** | How do prices evolve over time? | ARIMA, VAR, state-space models, Hidden Markov Models, Kalman filters |
| **Volatility Modeling** | How does risk evolve? | ARCH, GARCH, EGARCH, stochastic volatility models, realized volatility |
| **Market Microstructure** | How do trades affect prices? | Order book models, price impact models, Hawkes processes, execution algorithms |
| **Statistical Arbitrage** | Can temporary mispricings be exploited? | Cointegration, pairs trading, mean reversion, PCA, clustering |
| **Machine Learning** | Can nonlinear relationships improve forecasts? | Random forests, gradient boosting, support vector machines, neural networks, transformers |
| **Bayesian Finance** | How should beliefs be updated? | Bayesian regression, Bayesian portfolio optimization, particle filters |
| **Portfolio Theory** | How should capital be allocated? | Mean-variance optimization, Black-Litterman, risk parity, CVaR optimization |
| **Derivative Pricing** | How should options and other derivatives be valued? | Black–Scholes, binomial trees, Monte Carlo, finite difference methods |
| **Risk Management** | How much risk is being taken? | Value-at-Risk, Expected Shortfall, stress testing, scenario analysis |
| **Optimization** | How should trades be executed? | Dynamic programming, convex optimization, reinforcement learning |
| **Behavioral Quant Finance** | Can behavioral biases be measured quantitatively? | Sentiment models, analyst revisions, earnings surprise models, attention measures |

---

## Statistical methods

These methods try to estimate relationships from historical data.

- Linear regression
- Logistic regression
- Generalized linear models
- ARIMA
- Vector autoregression (VAR)
- Cointegration (Engle–Granger, Johansen)
- Principal Component Analysis (PCA)
- Independent Component Analysis (ICA)
- Canonical Correlation Analysis (CCA)
- Hidden Markov Models
- Kalman filters
- Gaussian Processes
- Bayesian inference

---

## Stochastic process models

These attempt to describe how prices evolve probabilistically.

- Random walk
- Geometric Brownian Motion
- Lévy processes
- Jump–diffusion models
- Ornstein–Uhlenbeck process
- CIR interest-rate model
- Heston stochastic volatility model
- Hawkes processes
- Fractional Brownian motion

---

## Machine learning

Increasingly used for cross-sectional prediction rather than long-term forecasting.

- Linear models
- LASSO / Ridge / Elastic Net
- Decision trees
- Random forests
- XGBoost / LightGBM / CatBoost
- Support Vector Machines
- k-Nearest Neighbors
- Neural networks
- LSTMs
- Transformers
- Graph Neural Networks
- Reinforcement learning

---

## Optimization methods

- Quadratic programming
- Convex optimization
- Stochastic optimization
- Dynamic programming
- Robust optimization
- Multi-objective optimization
- Bayesian optimization

---

## Signal extraction

Methods for identifying structure in noisy financial data.

- Moving averages
- Exponential smoothing
- Fourier transform
- Wavelet transform
- Hilbert transform
- Singular Spectrum Analysis
- Empirical Mode Decomposition
- Hodrick–Prescott filter

---

## Alternative data

Modern quantitative funds increasingly incorporate nontraditional data sources.

- Satellite imagery
- Credit-card transactions
- Web traffic
- Supply-chain data
- Earnings-call transcripts
- News sentiment
- Social media
- Options-implied information

---

## The most successful approaches

While there is no universally best method, many successful quantitative strategies combine multiple techniques rather than relying on a single model. A typical institutional workflow looks like:

1. **Feature Engineering**
    - Fundamental factors
    - Price and volume
    - Macroeconomic variables
    - Alternative data
2. **Prediction**
    - Cross-sectional regression
    - Gradient boosting
    - Bayesian models
    - Neural networks
3. **Portfolio Construction**
    - Risk models
    - Factor neutrality
    - Position sizing
    - Transaction cost modeling
4. **Execution**
    - Market microstructure models
    - Optimal execution algorithms
    - Slippage estimation

---

### A research perspective

Based on your previous questions about expectations, market corrections, and empirical regularities, a promising research direction is not to search for fixed chart patterns (e.g., "head and shoulders" or "support at 50 days"), but to model the **market's evolving expectations**. That involves estimating quantities such as:

- Expected future earnings
- Expected revenue growth
- Valuation multiples
- Analyst forecast revisions
- Investor sentiment
- Implied volatility
- Credit spreads
- Liquidity
- Order flow

The central hypothesis becomes:

$\text{Future Return} =$ $f(\text{Expectation Gap}, \text{Risk}, \text{Liquidity}, \text{Market Regime}, \text{New Information})]$

This shifts the focus from identifying geometric price patterns to modeling how new information changes the market's expectations—a framework that aligns more closely with modern empirical asset pricing and quantitative investing.

## Which are the methods — used to analyze cyclicality?

| Method | What it detects | Main weakness |
| --- | --- | --- |
| **Autocorrelation / ACF** | Repetition at lags | Can confuse persistence with cycles |
| **PACF** | Direct lag relationships | Model-dependent |
| **Fourier / spectral analysis** | Frequencies / periodicities | Assumes relatively stable frequencies |
| **Periodogram** | Dominant frequencies | Noise can create peaks |
| **Lomb–Scargle periodogram** | Frequencies with irregular observations | Still assumes oscillatory structure |
| **Wavelets** | Cycles whose frequency changes over time | More complex interpretation |
| **Hilbert transform** | Instantaneous phase/frequency | Very sensitive to filtering |
| **STFT** | Frequency changing through time | Time-frequency resolution tradeoff |
| **Hodrick–Prescott filter** | Trend vs cyclical component | Endpoint and smoothing problems |
| **Band-pass filters** | Isolate specified cycle lengths | Can manufacture cycles |
| **State-space / Kalman filter** | Latent trend/cycle dynamics | Requires model specification |
| **ARIMA / AR models** | Temporal dependence | Not necessarily economically meaningful cycles |
| **Markov-switching models** | Regime-dependent dynamics | Regimes are model-dependent |
| **Turning-point algorithms** | Peaks/troughs and cycle durations | Segmentation can be arbitrary |
| **Empirical Mode Decomposition (EMD)** | Data-adaptive oscillatory components | Mode mixing / instability |
| **SSA (Singular Spectrum Analysis)** | Trend + oscillatory components | Window/parameter selection |
| **Recurrence analysis** | Repeated states/trajectories | More exploratory than predictive |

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

> How cycles works?
> 

## Market Phenomena Catalog

### Force Seling

```jsx
Leopold Aschenbrenner's Situational Awareness LP sold its entire public 
equity portfolio to Ken Griffin's Citadel after steep losses, ending one
 of the most dramatic hedge fund stories of the year. The fund had grown
 from $225 million at its September 2024 launch to roughly $45 billion 
at peak in July 2026, posting gains of approximately 439% in the first 
half of the year. Running 4x leverage, long AI hardware names including $SKHY, $MU, $SNDK, and $NBIS
 while short software stocks, the fund was hit from both sides when AI 
hardware crashed and software squeezed simultaneously. Goldman, BofA, 
and JPMorgan issued margin calls. The fund retains an estimated $5 
billion Anthropic stake and will continue as a private investment 
vehicle.

This is the single most important structural explanation for July's 
memory selloff. A fund that peaked at $45 billion, leveraged 4x across 
the exact same names that retail and institutional AI bulls owned, 
became the largest forced seller in the market over the past month. The 
waterfall declines in $SNDK, $SKHY, and $MU
 were not purely sentiment driven. They were mechanically driven by one 
of the biggest margin calls in recent hedge fund history hitting the 
most concentrated corner of the AI trade simultaneously.

The fact that Citadel absorbed the entire public equity book in a single
 transaction is the clearing event the market needed. The largest 
identifiable source of forced selling pressure is now gone, which 
directly explains today's relief bounce. Citadel bought these positions 
at distressed prices, effectively transferring ownership from a forced 
seller to one of the most sophisticated buyers on the street. Whether 
that marks a durable bottom depends on what comes next in fundamentals, 
but the structural overhang that made every bounce fail in July has now 
been removed.
```

## QA

### What is the relation between Finance and Investment?

> Investments is a subdomain of Finance that deals with allocating capital into assets, instruments, or ventures with the objective of generating future returns, while Finance is a broader domain that deals with the creation, management, pricing, transfer, and governance of money, capital, and risk across an entire economic or organizational system.
> 

### Why a Formal Financial Agent (and not a human) as the Core Agential Construct to Handle Financial Decision?

A **formal Financial Agent** is a *conceptual and/or computational architecture* designed to make financial decisions that are:

- **explicit** — all assumptions and rules are formally specified
- **measurable** — performance and errors can be quantified
- **auditable** — decisions can be traced and justified
- **systematic** — consistent across time and conditions
- **reproducible** — the same inputs yield the same actions
- **stress-testable** — behaviors can be evaluated under extreme scenarios
- **improvable** — models and policies can be upgraded using evidence
- **risk-disciplined** — constraints and limits are enforced mechanically

The primary role of humans should not be to act as financial agents themselves, but to **design, supervise, evaluate, and evolve** formal Financial Agents that *do* meet these requirements.

## References

- https://www.bremontix.xyz/lab/ar/Locus-Meliorandis/Toolkit/Finance/
- https://www.youtube.com/@Quantopianvideos/videos
- https://en.wikipedia.org/wiki/Quantitative_analysis_(finance)
- https://gist.github.com/ih2502mk/50d8f7feb614c8676383431b056f4291
- https://community.quantopian.com/feed
- https://github.com/scumabo/AI-for-Trading/tree/master
- https://www.nasdaq.com/
- https://finance.yahoo.com/
- https://www.tradingview.com/
- https://numer.ai/
- https://en.wikipedia.org/wiki/Technical_analysis
- ‣
- **Modern Portfolio Theory** (Markowitz, 1952)
- **Capital Asset Pricing Model** (Sharpe, 1964)
- **Arbitrage Pricing Theory** (Ross, 1976)
- **Black-Scholes-Merton** options pricing
- **Fama-French factor models**
- https://www.bremontix.xyz/lab/ar/Locus-Social-Realitatis/Intersection/Market/Finantial/Stock/
- [Historical Returns on Stocks, Bonds and Bills: 1928-2024](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html)
- https://www.bremontix.xyz/lab/pro/Production/Industry/Toolkit/
- https://www.rbcpa.com/warren-e-buffett/buffett-letters-1959-present/
- https://www.berkshirehathaway.com/letters/letters.html
- https://www.minervini.com/
- https://www.investopedia.com/
- https://www.youtube.com/watch?v=TMvQeH9oo2w
- Information
- https://arxiv.org/archive/q-fin
- https://www.amazon.com/Flash-Boys-Wall-Street-Revolt-ebook/dp/B00HVJB4VM
- [Financial Research Publishers](https://scholar.google.com/citations?view_op=top_venues&hl=en&vq=bus_finance)
    - [Finance Research Letters](https://www.sciencedirect.com/journal/finance-research-letters)
    - [Journal of Financial Economics](https://www.sciencedirect.com/journal/journal-of-financial-economics)
    - [The Review of Financial Studies](https://academic.oup.com/rfs)
    - [International Review of Financial Analysis](https://www.sciencedirect.com/journal/international-review-of-financial-analysis)
    - [The Journal of Finance](https://onlinelibrary.wiley.com/journal/15406261)
    - [Journal of Risk and Financial Management](https://www.mdpi.com/journal/jrfm)
    - [Review of Finance](https://academic.oup.com/rof)
    - [The Review of Asset Pricing Studies](https://academic.oup.com/raps)
    - [The Review of Corporate Finance Studies](https://academic.oup.com/rcfs)
- [https://polymarket.com/](https://polymarket.com/)
- https://www.amazon.com/One-Up-Wall-Street-Already/dp/0743200403
- https://www.youtube.com/watch?v=hoGm61I52YQ
- https://www.ark-invest.com/
- https://www.youtube.com/watch?v=fmlPJBxzpMo
- https://www.youtube.com/@BenFelixCSI/featured
- https://www.bancentral.gov.do/a/d/2598-subasta
- https://www.cevaldom.com/
- Filter
- (HMM) Hidden Markov Model
- Spectral Method Toolbox
- https://en.wikipedia.org/wiki/Black%E2%80%93Scholes_model
- Price Dynamics Analysis
