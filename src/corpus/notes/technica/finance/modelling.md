---
tags: [note, finance, quantitative-finance, investment, catalog]
---

# Quantitative Finance

> A note on Quantitative Finance and Investment.

> There are many vague ideas in finance. Always ask how precise a claim is. What looks like mysticism often reflects incomplete reasoning—so keep asking *why*.

> This page is the shelf master: the domain formulation and QA, the child notes, and the bibliography.

## Notes

### Data

- [Observation](/view.html?p=notes/technica/finance/observation.md) — what the tape records, what is derived from it, and why each representation is chosen.

### Phenomenology

- [Phenomenology](/view.html?p=notes/technica/finance/modelling/phenomenology/readme.md) — the shelf of the phenomena these models are about: the market, its instances and the price, with the documented regularities a model must reproduce.
- [Financial Market](/view.html?p=notes/technica/finance/modelling/phenomenology/financial-market.md) — market space, investment mechanisms, actors, processes, cycles, phenomena and documented regularities.
- [Stock Market](/view.html?p=notes/technica/finance/modelling/phenomenology/stock-market.md) — the equity market: index, alpha generation, ontological decomposition and representation.
- [Bond Market](/view.html?p=notes/technica/finance/modelling/phenomenology/bond-market.md) — the market where the fixed-income instrument trades: state, dynamics, events, process and phenomena.
- [Price](/view.html?p=notes/technica/finance/modelling/phenomenology/price.md) — the observable the whole field is about.
- [Stock Price](/view.html?p=notes/technica/finance/modelling/phenomenology/stock-price.md) — the equity case.

### Instrument

- [Bond](/view.html?p=notes/technica/production/industry/finance/asset/bond.md) — the fixed-income instrument itself, on the industry shelf.

### Technique

- [Technique](/view.html?p=notes/technica/finance/modelling/technique/readme.md) — the technique space, the quantitative method families and the technique catalogue.
- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) — factor-model families, evidence and failure modes.

### Agent

- [Computational Financial Agent (CFA)](/view.html?p=notes/technica/finance/modelling/computational-financial-agent.md) — principles, design, validation, implementation, evaluation, evolution and pitfalls.

### Research

- [Research](/view.html?p=notes/technica/finance/modelling/research.md) — the open questions and raw agenda.

### Practice

- [Fixed-Income Modelling](/view.html?p=notes/technica/finance/modelling/fixed-income-modelling.md) — the practice that prices, measures and stresses a debt position.

## Formulation

> What is the fundamental problem of Quantitative Finance? **The fundamental problem of Quantitative Finance is the *valuation and risk management of uncertain future cash flows in an arbitrage-free, stochastic, and incomplete market.***
>
> What is the fundamental problem of Investment? **The fundamental problem of Investment is the *optimal  allocation of scarce capital across a universe of risky assets over  time, with the goal of maximizing future utility, under uncertainty,  constraints, and competition from other agents.***

| Concept | Nature | Function / Role |
| --- | --- | --- |
| Financial Product | Packaged offering | Provides access to investment, risk, or savings in a ready-to-use form |
| Financial Instrument | Legal/contractual unit | Represents specific financial claims or obligations; building block of products |
| Financial Mechanism | Process/system | Enables functioning of products/instruments; guides allocation or risk transfer |

## Environment

> This is the unifying perspective for a Computational Financial Agent. It frames the entire endeavor as a **sequential decision-making problem under uncertainty, played against nature and other strategic agents.**

Elements:

- **The Agent (Our CFA):** A goal-directed, learning system. Its "brain" is the **Intelligence** and **Action Generation** layers.
- **The Market (The Environment):** A complex, adaptive, stochastic system that generates price and information streams.

## Problem Space Meta Structure

> We need a model of the world (**Financial Markets, …**) - and a toolbox to act on that model to aid financial decisions - with  an integrated feedback loop - under constraint a risk management model.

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

## Finance Areas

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

## QA

### What is the relation between Finance and Investment?

> Investments is a subdomain of Finance that deals with allocating capital into assets, instruments, or ventures with the objective of generating future returns, while Finance is a broader domain that deals with the creation, management, pricing, transfer, and governance of money, capital, and risk across an entire economic or organizational system.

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

## Bibliography

### Most-Cited Papers

- [ ] https://afajof.org/most-cited-articles/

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

### Books and Reading

- https://archive.org/details/bondmarketsanaly0000fabo_w4n1/mode/2up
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

## References

### External

- https://en.wikipedia.org/wiki/Financial_economics
- https://en.wikipedia.org/wiki/Mathematical_finance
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
- https://en.wikipedia.org/wiki/Black%E2%80%93Scholes_model

### Related shelves

- [Finance Technique](/view.html?p=notes/technica/finance/readme.md) — the technique shelf this note belongs to.
- [Technique](/view.html?p=notes/technica/finance/technique/readme.md) — the techniques shared across the activity shelves.
- [Derivative](/view.html?p=notes/technica/finance/derivative/readme.md) — the contracts the models price.
- [Investment](/view.html?p=notes/technica/finance/investment/readme.md) — the instruments and mechanisms the note assumes.
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) — the industry whose objects the models describe.
- [Financial Economics](/view.html?p=notes/miscellanea/discipline/economy/financial.md) — the discipline behind the modelling.
