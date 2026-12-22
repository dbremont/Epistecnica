---
tags: [note, technica, finance, quantitative-finance, technique, catalog]
---

# Technique

> The technique catalogue of the quantitative-finance shelf. The **Technique Space** fixes the vocabulary and the classes; the **Quantitative Methods** are the method families the field actually uses. They are techniques, not a separate domain, so they are catalogued here rather than in a separate note.

## Catalog

- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) — the factor-model family, its evidence and its failure modes.
- [Technique Space](/view.html?p=notes/technica/finance/modelling/technique/readme.md#sec-technique-space) — terminology, classes and the space of techniques.
- [Quantitative Methods](/view.html?p=notes/technica/finance/modelling/technique/readme.md#sec-quantitative-methods) — statistical, stochastic, machine-learning, optimization, signal-extraction, alternative-data and cyclicality methods.
- [Market Microstructure Models](/view.html?p=notes/technica/finance/modelling/technique/readme.md#sec-market-microstructure-models)
- [Technical Analysis Tooling](/view.html?p=notes/technica/finance/modelling/technique/readme.md#sec-technical-analysis-tooling)
- [Signal Validation](/view.html?p=notes/technica/finance/modelling/technique/readme.md#sec-signal-validation)

## Technique Space

> Which techniques are used in finance? What is the structure of this space?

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

> Which are the investment-finance technique classes?

> How to use a technique? When to use it? How effective is it?

| **Class** | **Description** | **Technique Set** |
| --- | --- | --- |
| **Fundamental Analysis** | Evaluates securities by analyzing underlying economic, financial, and qualitative factors to determine intrinsic value. | Financial Statement Analysis<br>Ratio Analysis (P/E, P/B, ROE, etc.)<br>Industry & Sector Analysis<br>Management & ESG Analysis<br>DCF Valuation<br>Economic Moats Analysis |
| **Technical Analysis** | Studies price movements, volume, and market statistics to forecast future price trends using historical data. | Chart Patterns (Head & Shoulders, Triangles, Flags)<br>Technical Indicators (RSI, MACD, Bollinger Bands)<br>Candlestick Patterns<br>Trendlines & Support/Resistance<br>Market Profile & Volume Analysis |
| **Quantitative Analysis** | Uses mathematical and statistical models to identify trading opportunities and evaluate risk. | Statistical Arbitrage<br>Factor Investing (Value, Momentum, Quality)<br>Algorithmic Execution<br>Machine Learning Models<br>Stochastic Calculus (Options Pricing) |
| **Behavioral Finance** | Examines how psychological influences and biases affect investor behavior and market outcomes. | Sentiment Analysis (Fear & Greed Index, Surveys)<br>Overconfidence & Herding Analysis<br>Prospect Theory Applications<br>Anomaly Detection (January Effect, Weekend Effect) |
| **Risk Management** | Identifies, assesses, and prioritizes risks followed by application of resources to minimize or control their impact. | Position Sizing (Kelly Criterion, Fixed Fractional)<br>Stop-Loss Strategies<br>Value at Risk (VaR)<br>Stress Testing & Scenario Analysis<br>Correlation & Diversification Analysis |
| **Testing Technique** | Systematic methods to validate trading strategies, models, or hypotheses using historical or simulated data. | Backtesting<br>Walk-Forward Analysis<br>Monte Carlo Simulation<br>Sensitivity Analysis<br>Paper Trading<br>Out-of-Sample Testing |
| **Macroeconomic Analysis** | Studies large-scale economic factors to understand their impact on markets and asset classes. | Interest Rate & Monetary Policy Analysis<br>Geopolitical Risk Assessment<br>Business Cycle Analysis<br>Currency & Commodity Trends<br>Global Macro Themes (Inflation, Growth) |
| **Alternative Data Analysis** | Uses non-traditional data sources to gain unique investment insights. | Satellite & Geolocation Data<br>Credit Card Transaction Trends<br>Web Traffic & Social Sentiment<br>Supply Chain & Logistics Data<br>ESG & Climate Data |

### Space of Techniques

> We have x options; pick the one to invest?

The space is the set of available techniques and the mapping from a market problem to the technique class that can act on it. A technique is chosen for the object it transforms and the question it answers, not for the school it belongs to.

## Quantitative Methods

> The methods below are technique families, not a separate domain. They are the vocabulary with which the [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md) problem space is solved.

### Methodological Families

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

### Statistical Methods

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

### Stochastic Process Models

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

### Machine Learning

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

### Optimization Methods

- Quadratic programming
- Convex optimization
- Stochastic optimization
- Dynamic programming
- Robust optimization
- Multi-objective optimization
- Bayesian optimization

### Fixed-Point Methods

Methods for states left invariant by a map or correspondence, distinct from minimizing an objective:

- Fixed-point iteration and contraction methods
- Extra-gradient methods
- Equilibrium and market-clearing computation
- [Fixed-Point Methods](/view.html?p=notes/epistemica/mathematical/fixed-point/fixed-point-methods.md) — the mathematical formulation, Michael I. Jordan's contrast with optimization, and finance applications

### Signal Extraction

Methods for identifying structure in noisy financial data.

- Moving averages
- Exponential smoothing
- Fourier transform
- Wavelet transform
- Hilbert transform
- Singular Spectrum Analysis
- Empirical Mode Decomposition
- Hodrick–Prescott filter

### Alternative Data

Modern quantitative funds increasingly incorporate nontraditional data sources.

- Satellite imagery
- Credit-card transactions
- Web traffic
- Supply-chain data
- Earnings-call transcripts
- News sentiment
- Social media
- Options-implied information

### The Most Successful Approaches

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

### A Research Perspective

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

$$
\text{Future Return} = f(\text{Expectation Gap}, \text{Risk}, \text{Liquidity}, \text{Market Regime}, \text{New Information})
$$

This shifts the focus from identifying geometric price patterns to modeling how new information changes the market's expectations—a framework that aligns more closely with modern empirical asset pricing and quantitative investing.

### Cyclicality Methods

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

### Market Microstructure Models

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

### Technical Analysis Tooling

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

### Signal Reliability

| Signal | Reliability |
| --- | --- |
| Chart pattern | Low |
| Fourier cycle | Low-medium |
| Technical indicator | Medium-low |
| Momentum | Medium |
| Earnings growth | Medium-high |
| Competitive advantage | High |
| Economic moat | High |

### Simulation and Filtering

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

| Operator | Question answered |
| --- | --- |
| Filter | "What part of the signal is noise?" |
| Estimator | "What is the value of an unknown variable?" |
| Predictor | "What happens next?" |
| HMM | "What hidden regime generated this observation?" |
| Classifier | "Which category does this belong to?" |
| PCA | "What dimensions explain the variation?" |
| Regression | "What relationship explains the data?" |

HMM is similar to clustering, but it has dynamics: you give it the data and the number of `hidden states`, it groups the data, and then you interpret the hidden states.

The choice of filter follows the objective:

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

### Signal Validation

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

## References

- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md)
- [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md)
- [Financial Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md)
- [Bibliography](/view.html?p=notes/technica/finance/modelling.md#sec-bibliography)
