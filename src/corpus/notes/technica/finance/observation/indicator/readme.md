---
tags: [note, technica, finance, quantitative-finance, observation, indicator, catalog]
---

# Financial Indicator

> A **financial indicator** is an observable, or a quantity derived from observables, that is taken to stand for a financial construct — the state of a market, the value of an asset, the performance or risk of a firm, the price or availability of credit, or the condition of the financial system. The price, the filing and the published series are the records; the indicator is the reading taken from them.

> The general scheme — construct, indicator variable, bridge claim, validity scope — is [Indicator](/view.html?p=notes/epistemica/observation/indicator.md). This note is that scheme read in finance: the financial constructs it is used to read, the records indicators are built from, and the specific ways a financial indicator fails. Its second half is the catalog: the indicators themselves, grouped by the construct each is read against.

> A financial indicator is not the market and not the firm. A price-to-earnings ratio does not stand for a company's worth the way a thermometer stands for the temperature of the sensor; a yield spread does not stand for credit risk; a volatility index does not stand for fear. Each is a reading whose warrant is a construction — an accounting identity, a pricing model, a market equilibrium — and that warrant is what every row of the catalog records.

## What It Is

> A financial indicator binds three things:

| Component | In finance | Example |
| --- | --- | --- |
| **Construct** | A financial property or state that is not registered directly | Firm profitability, market risk appetite, default risk, liquidity |
| **Indicator variable** | A price, a filing line, a rate, a flow, or a derived ratio/spread/index | Net income, share price, credit spread, bid–ask spread |
| **Bridge claim** | The accounting, pricing, or behavioural relation that licenses reading the variable as evidence about the construct, with its direction and conditions | "Earnings per share measures current equity earnings attributable to one share, under the stated accounting rules" |

> Finance observes a market that is already instrumented: every trade, quote and filing is a record, and every rate, yield, ratio and index is computed from those records. That makes financial indicators cheap to produce and easy to mistake for direct measurements. The design question is always the same as for any indicator — which construct, which bridge, under what scope — and the finance-specific difficulty is that the construct is usually a *valuation, expectation or risk* whose bridge is a model or an accounting convention rather than an instrument's response.

> The bridge in finance takes four recurring forms:
>
> 1. **Accounting identity** — a ratio drawn from the statements, where the denominator and numerator are defined by reporting standards (P/E, ROE, leverage). Its validity is the validity of the accounting and the comparability of the periods.
> 2. **Price relation** — a quantity read from traded prices under a pricing model or an equilibrium assumption (yield, implied volatility, credit spread, risk premium). Its validity is the model's and the market's depth.
> 3. **Behavioural or statistical relation** — a pattern fitted across time or assets (momentum, beta, factor loading, leading indicator). Its validity is stability out of sample.
> 4. **Aggregate composition** — a composite of several indicators with declared weights (financial conditions index, purchasing managers' index, sentiment index). Its validity belongs to the aggregate and its weights, not to every component.

## Classes

> The catalog groups financial indicators by the financial construct they are read against. The groups are the field's own partition of financial life, not separate measurement schemes.

| Class | Construct it reads | Typical indicators |
| --- | --- | --- |
| **Market and price** | How an asset or market is priced, how it moved, how liquid it is | Return, excess return, realized and implied volatility, bid–ask spread, turnover, market breadth, drawdown |
| **Valuation** | What an asset or firm is worth relative to its fundamentals or price | P/E, earnings yield, P/B, EV/EBITDA, dividend yield, CAPE |
| **Profitability and growth** | How much value a firm generates from its capital and how it grows | ROE, ROA, ROIC, margins, EPS, revenue and earnings growth |
| **Leverage and liquidity** | A firm's obligations and its ability to meet them | Debt/equity, net debt/EBITDA, interest coverage, current ratio, free cash flow yield |
| **Risk and performance** | The dispersion, sensitivity, and risk-adjusted return of a position or portfolio | Beta, volatility, VaR, expected shortfall, duration, convexity, Sharpe, Sortino, alpha, max drawdown, tracking error |
| **Rates, credit and money** | The price and availability of finance, default and liquidity conditions, the monetary stance | Policy rate, yield, term spread, credit spread, OIS/repo basis, money growth, financial conditions index, credit-to-GDP gap |
| **Bank and system soundness** | The solvency, liquidity and profitability of banks and the financial system | CET1 ratio, NPL ratio, net interest margin, LCR, NSFR, credit growth, debt service ratio |
| **Sentiment and positioning** | Expectations, risk appetite and crowding in the market | Implied volatility, put–call ratio, fund flows, short interest, margin debt, surveys |

> The boundaries are crossed by design: the VIX is a risk indicator, an implied-volatility measure and a sentiment indicator; a credit spread is a price, a credit-risk indicator and a financial-conditions component; the money supply is a monetary aggregate and a liquidity indicator. A single series belongs to several classes because it carries several constructs, and each reading requires its own bridge claim. The catalog cross-references the classes rather than forcing one home.

## Construction and Provenance

> A financial indicator inherits the provenance of its inputs and adds its own construction choices. The chain is part of the datum:

- **Source record.** Trade print, quote, filing, published series, survey response. Grain (trade, daily, quarterly), venue, consolidation and reporting lag all matter.
- **Point-in-time versus latest.** Fundamentals and macro series are revised; a backtest on the latest revision has already used information the market did not have. Indicators built from revisions must carry the vintage.
- **Adjustment.** Splits, dividends, stock compensation, accounting changes, currency and inflation. An adjusted series is a derived level, not a traded price.
- **Denominator and window.** Earnings can be trailing, forward or normalized; ratios use a chosen period; volatility uses a window; growth uses a base period. The choice is part of the indicator.
- **Currency and units.** A "global" value has a numeraire; a rate is not a return; a percentage point and a percent change are different objects.
- **Aggregation and weighting.** Composite and index indicators carry weights, normalization and revision conventions; a change in weights can change the reading with no change in any component.

> The rule is the observation shelf's: an observation is what the instrument registers, and everything computed is a derived measurement that inherits its sources' errors, adds its own, and must carry its provenance chain. See [Observation in Finance](/view.html?p=notes/technica/finance/observation/readme.md) for the record-to-representation account this note extends.

## Validity and Scope

> A financial indicator is valid when its bridge claim holds for the construct, population, period and aggregation it is used on. Validity is not reliability: a spread can be measured with perfect precision and still fail to indicate default risk because it is driven by liquidity or a flight to safety. Nor is validity permanent: market microstructure, accounting standards, regulation and monetary regimes change, and an indicator validated in one regime becomes a hypothesis in the next.

> The recurring scope conditions are:

- **Market or sample.** A ratio calibrated on listed, surviving, large-cap firms is not automatically valid for private firms, small caps or a different exchange.
- **Period and regime.** Pre- and post-2008 liquidity, pre- and post-IFRS accounting, or zero- and positive-rate regimes need not share the same indicator relation.
- **Expectations versus realizations.** Forward-looking multiples and implied measures assume a model of expectations; realized measures summarize the past. The two answer different questions.
- **Level versus change.** An indicator can be a valid level reading and a poor change reading, or the reverse — the yield curve's level and its inversion carry different information.
- **Aggregate versus distribution.** An aggregate indicator can be stable while the distribution beneath it shifts; a financial-conditions index can look loose while small firms face tight credit.

> When a reading is used outside the stated scope, the indicator is not measuring the construct; it is being extrapolated.

## Failure Modes

| Failure | What it does | Where it bites |
| --- | --- | --- |
| **Accounting mismatch** | Mixes numerators and denominators from different periods, currencies or standards | Cross-firm comparisons, restatements, non-recurring items |
| **Look-ahead and restatement** | Uses later revisions or survivorship-biased samples | Backtests, valuation histories, fundamentals-based factors |
| **Denominator pathology** | A near-zero or negative earnings/equity denominator distorts the ratio | P/E with negative earnings, ROE with negative equity |
| **Price versus total return** | Ignores dividends, splits and corporate actions | Long-horizon returns, index comparisons, total-return charts |
| **Stale or marked-to-model prices** | Private, illiquid or thinly traded assets show smooth values | Private equity, real estate, OTC credit, stale NAVs |
| **Model dependence** | An implied or model-constructed indicator inherits the model's assumptions | Implied volatility, VaR, option-implied distributions, fair-value estimates |
| **Liquidity confounding** | A spread or price is read as credit, risk or value when it reflects trading conditions | Credit spreads, bond yields, small-cap multiples |
| **Aggregation fallacy** | Treats a composite or aggregate as a direct measure of each component or of the whole | Financial conditions indices, sentiment indices, sector aggregates |
| **Regime break** | A historical relation stops holding after a policy, structural or technological change | Leading indicators, factor exposures, correlation-based risk measures |
| **Reification** | Treats the indicator as the construct itself — "the market believes," "the ratio shows the company is worth" | Valuation, sentiment and risk narratives |

## Reading a Financial Indicator

> Six questions should be answerable before a financial indicator is used as evidence:

1. **What construct is it claimed to read?** Name it, and state whether it is a level, change, risk or expectation construct.
2. **What is the bridge claim?** Accounting identity, price model, statistical relation or composite aggregation — and is the bridge stated or assumed?
3. **How is it constructed?** Inputs, grain, adjustments, denominator, window, currency, weights and revision policy.
4. **Under what scope does the bridge hold?** Market, population, time period, regime and aggregation level.
5. **What are the known failure modes?** Which of the table above apply, and is there evidence they are present in this use?
6. **What does the reading not license?** A ratio is not a price target; a spread is not default risk; a composite is not a direct measure of every channel; an indicator is not the construct.

> An indicator lacking answers to the first three is a number, not a reading. One lacking the fourth is a claim wider than its evidence.

## The Catalog

> The categories below are the field's own partition of financial life, not separate measurement schemes. The boundaries are crossed by design: the VIX is a risk indicator, an implied-volatility measure and a sentiment indicator; a credit spread is a price, a credit-risk indicator and a financial-conditions component; the money supply is a monetary aggregate and a liquidity indicator. A single series belongs to several classes because it carries several constructs, and each reading requires its own bridge claim.

> The general indicator scheme is [Indicator](/view.html?p=notes/epistemica/observation/indicator.md); the record-to-representation account that produces the inputs is [Observation in Finance](/view.html?p=notes/technica/finance/observation/readme.md). Macro-economic indicators of the wider economy live in the [Social Indicators](/view.html?p=notes/social/observation/indicator/readme.md) catalog; the social reading of the market these indicators are drawn from is [Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md).

## How to Read a Row

| Column | What it says |
| --- | --- |
| **Indicator** | The named measure, with a link where the corpus has a dedicated note. |
| **Construction** | The formula or procedure in its common form; conventions differ by provider and period. |
| **Reads** | The construct the indicator is taken to be evidence about — the bridge claim in brief. |
| **Limit** | The main way the reading fails, and the scope condition it assumes. |

> Every row assumes the six questions of [Reading a Financial Indicator](#sec-reading-a-financial-indicator): construct, bridge, construction, scope, failure modes, and what the reading does not license. The catalog is a map of candidates, not a validation of any one use.

## Market and Price

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Price** | Last traded price or official close | The market's current valuation of the asset | One transaction at one venue; close conventions differ; stale for illiquid names |
| **Simple return** | $R_t = (P_t + D_t)/P_{t-1} - 1$ | The growth of one unit of capital over the period | Aggregates across assets by weighted sum, not across time; sensitive to dividends |
| **Log return** | $r_t = \ln(P_t/P_{t-1})$ | Continuously compounded growth; adds over time | Undefined for non-positive prices; does not aggregate across assets; not a rate |
| **Excess return** | $R - R_f$ at matching horizon and currency | Return above the risk-free alternative | Risk-free must match horizon, currency and compounding; mixes conventions otherwise |
| **Cumulative return** | $\prod (1+R_t) - 1$ | Total growth over a window | Depends on the window and endpoint; hides path and interim drawdown |
| **Real return** | $(1+R)/(1+\pi)-1$ | Return net of inflation | Deflator choice and timing; realized versus expected inflation |
| **Moving average** | Mean of the last $n$ closes | Trend or smoothed level | A filter, not a forecast; lag and lookback choice; regime breaks |
| **Realized volatility** | Standard deviation of returns over a window, annualized by $\sqrt{252}$ | Dispersion of returns | Depends on window and frequency; scales only under independence; ignores jumps and clustering |
| **Implied volatility** | Inverted from option prices via a pricing model | The market's forward-looking dispersion price | Model-dependent; smile/skew; a price of options, not a forecast outcome |
| **VIX / volatility index** | Model-free model of 30-day S&P 500 option variance | Near-term market uncertainty and hedging demand | One index, one market and horizon; a risk-premium and sentiment component; not "fear" |
| **Bid–ask spread** | Ask minus bid, absolute or in basis points | Liquidity and transaction cost | Varies with size, venue and time; wide spreads can reflect volatility or inventory |
| **Amihud illiquidity** | Average $|R|$/dollar volume | Price impact per unit of trading | Small-volume days; doesn't separate information from noise |
| **Turnover / volume** | Shares or value traded over float or market cap | Trading activity and liquidity | Activity is not liquidity; high turnover can accompany stress or a bubble |
| **Market breadth** | Share of constituents above a moving average or advancing | Participation of the market in a move | Index composition and sector concentration; breadth can diverge for long stretches |
| **Open interest** | Outstanding derivative contracts | Positioning and hedged exposure | Not directional; expiry and roll effects; reporting lag |
| **Put–call ratio** | Put volume or open interest over call's | Relative hedging or bearish positioning | Driven by market makers and index rebalancing; not a clean sentiment reading |
| **Short interest** | Shares short over float | Bearish positioning or hedging | Settlement lag; shorting is also market-making and hedging |
| **Fund flows** | Net creations/redemptions or subscriptions of a fund or asset class | Allocation behaviour and demand | Flows follow returns; reporting frequency and vendor coverage vary |
| **Drawdown** | $P_t / \max_{s\le t} P_s - 1$ | Loss from the running peak | Path-dependent; depends on start date and frequency; not a risk forecast |

## Valuation

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Price-to-earnings (P/E)** | Price per share / earnings per share | Price paid per unit of current or expected earnings | Earnings can be negative or non-recurring; trailing versus forward; accounting and cyclicality |
| **Earnings yield** | $E/P$ | Earnings returned per unit of price | The inverse of P/E; bounded better as earnings approach zero, still negative if E < 0 |
| **Price-to-book (P/B)** | Market cap / book equity | Price relative to accounting net assets | Book value depends on accounting and intangibles; weak for asset-light firms |
| **Price-to-sales (P/S)** | Market cap / revenue | Price relative to the top line | Revenue says little about margins or capital intensity; not comparable across business models |
| **EV/EBITDA** | (Market cap + debt − cash) / EBITDA | Enterprise value relative to gross operating earnings | EBITDA ignores capex, depreciation, taxes and working capital; leases and compensation choices |
| **EV/EBIT** | Enterprise value / operating income | Enterprise value relative to operating profit after depreciation | Still ignores taxes and capex; comparability across capital structures |
| **Dividend yield** | Annual dividends per share / price | Current cash return to shareholders | Payout not guaranteed; price drop on ex-date; traps where yield signals distress |
| **Payout ratio** | Dividends / net income | Share of earnings distributed | Meaningless with negative earnings; buybacks excluded; accounting earnings differ from cash |
| **Earnings growth** | Growth of EPS over a period, often CAGR | Change in attributable earnings | Base effects; buybacks lift EPS without growth; accounting and one-offs |
| **PEG ratio** | P/E / expected earnings growth | Valuation relative to expected growth | Growth forecast is the bridge; linearizes a relation that is not linear; not comparable across horizons |
| **CAPE (Shiller P/E)** | Price / 10-year average real earnings | Long-horizon valuation relative to detrended earnings | Slow-moving and regime-dependent; a valuation indicator, never a timing signal |
| **Book value per share** | Common equity / shares outstanding | Accounting net asset value per share | Historical cost and intangible treatment; not liquidation value |
| **Net asset value (NAV)** | Market value of assets minus liabilities, per unit | Mark-to-market value of a fund or holding | Mark-to-model for illiquid assets; stale marks smooth returns |
| **Price target / fair value** | Analyst or model output | A valuation claim, not an observation | Anchored to assumptions, often lagged or conflicted; a forecast, not a reading |
| **FCF yield** | Free cash flow / enterprise value or market cap | Cash generation relative to price | Capex definition and working-capital seasonality; cyclical denominator |

## Profitability and Growth

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Gross margin** | (Revenue − cost of goods sold) / revenue | Pricing power and production efficiency | Cost classification differs; excludes operating overhead and R&D |
| **Operating margin** | Operating income / revenue | Profit from core operations before financing and tax | Depends on depreciation and non-recurring classification |
| **Net margin** | Net income / revenue | Bottom-line profit per unit of sales | Includes one-offs, tax and financial income; not operating performance alone |
| **Return on equity (ROE)** | Net income / average shareholders' equity | Return generated on owners' capital | Leverage inflates ROE; negative or thin equity distorts it; accounting basis |
| **Return on assets (ROA)** | Net income (or NOPAT) / average total assets | Efficiency in using the asset base | Asset-heavy industries differ; off-balance-sheet assets; definitions vary |
| **Return on invested capital (ROIC)** | NOPAT / invested capital | Return on the capital actually invested | Invested capital definition (leases, goodwill, cash); negative-base distortions |
| **Return on capital employed (ROCE)** | EBIT / capital employed | Pre-tax return on long-term capital | Same definitional sensitivity as ROIC |
| **EPS** | Net income attributable to common / diluted shares | Earnings per unit of ownership | Dilution, buybacks, accounting changes; not cash flow and not a level of value |
| **Diluted EPS** | EPS using diluted share count | EPS under option and convertible exercise | If-converted and treasury-stock methods vary; dilution effects can be conditional |
| **Revenue growth** | $(R_t - R_{t-1})/R_{t-1}$ | Change in scale of the business | Base effects, acquisitions, currency, seasonality; organic growth is a different series |
| **Same-store / comparable sales growth** | Revenue growth of a fixed store or unit cohort | Organic operating growth of existing units | Cohort definition and selection; new units excluded; matters mostly in retail |
| **Operating leverage** | Change in operating income over change in revenue | Sensitivity of profit to volume | Depends on fixed-cost structure; asymmetric in downturns |
| **Economic value added (EVA)** | NOPAT − cost of capital × invested capital | Value created above the cost of capital | Capital charge and WACC assumptions; accounting adjustments |
| **ROE–ROIC spread** | ROIC − cost of capital | Economic profit spread | Both terms are estimates; a level reading, not a forecast |

## Leverage and Liquidity

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Debt-to-equity** | Total or net debt / shareholders' equity | Financial leverage | Book versus market values; operating versus financial liabilities; industry baseline differs |
| **Net debt / EBITDA** | (Debt − cash) / EBITDA | Years of gross earnings needed to repay net debt | EBITDA ignores capex, taxes and working capital; cash can be trapped or needed for operations |
| **Interest coverage** | EBIT or EBITDA / interest expense | Ability to service interest from earnings | EBITDA overstates cash; floating-rate and hedged debt; near-zero interest distorts |
| **Debt service coverage ratio (DSCR)** | Cash flow available for debt service / debt service | Cash capacity to meet scheduled payments | Project-finance definition; cash flow definition and reserve accounts |
| **Current ratio** | Current assets / current liabilities | Short-term liquidity buffer | Current assets include slow inventory and receivables; seasonality; window dressing |
| **Quick ratio** | (Current assets − inventory) / current liabilities | Near-cash liquidity | Excludes inventory without regard to its liquidity; payables timing |
| **Cash ratio** | Cash and equivalents / current liabilities | Strictest short-term coverage | Cash could be held for other purposes; facilities can replace cash |
| **Working capital** | Current assets − current liabilities | Operating liquidity tied up in the cycle | Negative can be efficient (retail) or distress; definition includes items differently |
| **Cash conversion cycle** | Days inventory + days receivable − days payable | Time from outlay to collection | Payment and collection terms vary; averages hide intra-year swings |
| **Free cash flow** | Operating cash flow − capex | Cash available after maintaining the asset base | Capex definition (maintenance versus growth); working capital and one-offs |
| **Debt maturity profile** | Scheduled debt by year, net of cash | Refinancing wall and rollover need | Off-balance-sheet and committed facilities; assumes lines stay available |
| **Undrawn credit capacity** | Committed facilities minus drawings | Access to liquidity outside cash | Availability conditions (covenants, MAC clauses); lines can be withdrawn |
| **Cash burn / runway** | Net cash used in operations / cash balance | Time to funding need | Seasonality and capex; assumes no new financing and stable burn |

## Risk and Performance

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Beta** | Covariance of asset and market returns / market variance | Sensitivity to market moves | Depends on benchmark, window and frequency; unstable across regimes; omits idiosyncratic risk |
| **Sharpe ratio** | $(R - R_f)/\sigma$ | Excess return per unit of total volatility | Assumes normal, independent returns; penalizes upside; horizon and risk-free choice |
| **Sortino ratio** | $(R - \text{target})/\text{downside deviation}$ | Excess return per unit of downside risk | Target and downside window are choices; still sample-dependent |
| **Treynor ratio** | $(R - R_f)/\beta$ | Excess return per unit of systematic risk | Beta estimation and benchmark; misses non-systematic risk |
| **Information ratio** | Active return / tracking error | Active return per unit of benchmark-relative risk | Benchmark choice; sampling noise; good ratios with few independent bets |
| **Alpha** | Return not explained by factor model | Manager or strategy value added | Entirely model-dependent; specification, factors and estimation error |
| **Tracking error** | Standard deviation of active returns | Consistency relative to a benchmark | Window and frequency; benchmark mismatch |
| **Maximum drawdown** | Largest peak-to-trough decline | Worst loss an investor would have suffered | Path and sample dependent; one path, not a distribution |
| **Calmar / MAR ratio** | Annualized return / maximum drawdown | Return per unit of worst realized loss | Single-path statistic; sensitive to the sample window |
| **Value at risk (VaR)** | Quantile of the loss distribution over horizon and confidence | Loss not expected to be exceeded at a stated probability | Model and distribution assumptions; says nothing beyond the quantile; understates tails |
| **Expected shortfall (CVaR)** | Mean loss beyond the VaR quantile | Tail loss conditional on exceeding VaR | Still model-dependent; backtesting tail events is data-poor |
| **Stress loss** | Loss under a specified scenario | Exposure to a chosen adverse state | Scenario choice is the result; misses unmodelled channels |
| **GARCH volatility** | Conditional variance model fitted to returns | Time-varying volatility clustering | Model selection and estimation; regime breaks; no direction |
| **Correlation** | Pairwise comovement of returns | Co-movement between assets | Window- and regime-dependent; rises toward one in crises |
| **Duration** | Weighted average time to cash flows | Price sensitivity to interest rates | Assumes small parallel shifts; ignores convexity for large moves |
| **Modified duration** | Macaulay duration / (1 + yield/k) | Percentage price change per unit yield change | Linear approximation; larger error for large moves and long maturities |
| **Convexity** | Second-order price sensitivity to yield | Curvature of the price–yield relation | Estimation requires the cash-flow model; not a standalone risk measure |
| **DV01 / PV01** | Price change for a one-basis-point yield move | Dollar rate sensitivity of a position | Sign conventions; curve and instrument assumptions; does not capture spread risk |
| **Credit spread duration** | Sensitivity to spread changes | Price sensitivity to credit spread | Spread and rate risk interact; illiquid quotes |

## Rates, Credit and Money

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Policy rate** | Central bank target or corridor rate | The monetary stance at the shortest safe end | One point on the curve; transmission depends on markets and lending |
| **Yield** | Discount rate equating a bond's price to its cash flows | Expected return holding to maturity under assumptions | Assumes cash flows and reinvestment; credit and liquidity premia; yield is not a return |
| **Yield curve** | Yields across maturities of the same issuer | Term structure and expectations plus term premia | Issuer and curve fit; premia move; not only rate expectations |
| **Term spread** | Long-term minus short-term government yield | Curve slope; growth and policy expectations | Inversions have preceded recessions but lead time is variable and samples few |
| **Credit spread** | Corporate yield minus matched risk-free yield | Compensation for credit risk and liquidity | Liquidity, tax and risk-premium components; spreads can widen without default risk rising |
| **High-yield spread** | Below-investment-grade yield minus risk-free | Distress and risk appetite among weaker borrowers | Composition changes; default and recovery cycle; illiquidity |
| **OIS–repo / basis** | Difference between two funding or swap rates | Funding stress and collateral scarcity | Market segmentation and balance-sheet effects; sign conventions |
| **TED / interbank spread** | Interbank rate minus Treasury bill rate | Bank funding stress | Post-crisis benchmarks and regulatory changes altered the market |
| **Real interest rate** | Nominal yield minus expected inflation | Real cost of borrowing | Expected inflation is unobserved; uses breakeven or survey proxies |
| **Breakeven inflation** | Nominal minus inflation-linked yield | Market-implied inflation compensation | Includes inflation risk and liquidity premia; indexation lags |
| **Money supply (M1/M2/M3)** | Sum of currency, deposits and near-money aggregates | Liquidity and nominal demand | Definitions and institutional changes; endogenous to demand and credit |
| **Credit growth** | Growth of bank credit or total credit | Leverage and financing expansion | Can fund bubbles; composition matters; cross-border and shadow credit |
| **Credit-to-GDP gap** | Credit-to-GDP minus its long-run trend | Financial-cycle leverage build-up | Trend method choice; revises with GDP and credit revisions |
| **Debt service ratio** | Debt payments / income | Household or corporate debt-servicing burden | Income definition and coverage; rates resets change future burden |
| **Financial conditions index** | Weighted composite of rates, spreads, credit and asset prices | Price and availability of finance | Weights and components; country coverage; regime and market dependence |
| **[Financial Conditions](/view.html?p=notes/social/observation/indicator/financial-conditions.md)** | Composite of rates, spreads, lending standards and asset prices | Ease of financing spending | Same composite limits; can loosen in markets while credit stays tight |
| **[Interest Rate](/view.html?p=notes/social/coordinator/money/interest-rate.md)** | Price of borrowing across maturities and risks | Intertemporal price of money | Term, risk and liquidity premia; policy rate is one input |
| **Yield spread decomposition** | Spread split into credit, liquidity and term components | Sources of a spread reading | Decomposition model-dependent; components not separately observed |

## Bank and System Soundness

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **CET1 ratio** | Common equity tier 1 capital / risk-weighted assets | Bank capital adequacy under regulation | Risk weights and internal models; regulatory changes; not market solvency |
| **Tier 1 / total capital ratio** | Regulatory capital / risk-weighted assets | Loss-absorbing capacity by layer | Rules change; hybrid instruments; ratio definitions differ by jurisdiction |
| **Leverage ratio** | Tier 1 capital / exposure measure | Non-risk-weighted capital backing | Exposure measure and exemptions vary; does not capture risk composition |
| **NPL ratio** | Non-performing loans / total loans | Asset quality of a loan book | Definition of non-performing and forbearance; recognition lags |
| **Loan-loss coverage** | Provisions / non-performing loans | Buffer against recognized losses | Provisioning rules and model overlays; coverage can lag deterioration |
| **Net interest margin (NIM)** | Net interest income / average earning assets | Profitability of intermediation | Rate environment and asset mix; hedge accounting |
| **Cost-to-income ratio** | Operating expenses / operating income | Operating efficiency | One-offs and business model; not profitability alone |
| **Liquidity coverage ratio (LCR)** | High-quality liquid assets / 30-day net outflows | Short-term liquidity resilience | Regulatory stress assumptions; doesn't cover longer runs |
| **Net stable funding ratio (NSFR)** | Available stable funding / required stable funding | One-year funding resilience | Regulatory definitions; stable-funding labels can shift |
| **Loan-to-deposit ratio** | Loans / deposits | Funding reliance on deposits versus wholesale markets | Wholesale funding and off-balance-sheet items; deposit definitions |
| **Credit default swap spread** | Market premium for protection on a reference entity | Market-implied default risk | Liquidity, counterparty and contract conventions; not a probability alone |
| **Recovery rate** | Share of exposure recovered in default | Loss severity | Depends on instrument, seniority and jurisdiction; estimated on scarce defaults |

## Sentiment and Expectations

| Indicator | Construction | Reads | Limit |
| --- | --- | --- | --- |
| **Consumer confidence index** | Survey balance of optimistic versus pessimistic responses | Household expectations and spending inclination | Survey framing and sample; expectations versus realized spending |
| **Business confidence** | Survey of firms' outlook and activity | Investment and hiring inclination | Sector composition and survey timing; not a direct activity measure |
| **Purchasing managers' index (PMI)** | Diffusion index of survey responses above/below 50 | Expansion or contraction of activity | Diffusion is not magnitude; survey sample; services and manufacturing differ |
| **Economic sentiment indicator** | Composite of surveys across sectors | Aggregate confidence | Weights and composition; political and seasonal effects |
| **Implied-volatility skew** | Difference in implied vol across strikes or maturities | Relative demand for downside/upside protection | Option market structure and supply; model inputs |
| **Put–call open-interest ratio** | Put open interest / call open interest | Positioning and hedging stock | Expiry, market making and index composition |
| **Fund-flow momentum** | Persistence of flows into an asset class | Herding or allocation trend | Flows are endogenous to returns and reporting |
| **Margin debt** | Brokerage loans collateralized by securities | Leverage in the equity market | Reporting lag; margin conventions; a stock not a flow |
| **Short interest ratio** | Short interest / average daily volume | Days to cover short positions | Settlement and reporting lag; hedges obscure directional bets |
| **Analyst dispersion** | Dispersion of earnings forecasts | Uncertainty and disagreement about fundamentals | Coverage bias; forecasts are stale and herding can compress dispersion |
| **Economic policy uncertainty index** | News and forecast-based text measure | Policy uncertainty priced by the market | Language and newspaper coverage bias; not directly financial |

## Neighbours and Boundaries

- [Observation in Finance](/view.html?p=notes/technica/finance/observation/readme.md) — what is observed, and the rule that observed versus derived determines what the representation can support.
- [Relational Observation](/view.html?p=notes/technica/finance/observation/relational-observation.md) — reading constructs with no tape of their own (risk appetite, liquidity, stress, positioning).
- [Financial Conditions](/view.html?p=notes/social/observation/indicator/financial-conditions.md) — the macro-financial composite reading of the price and availability of finance.
- [Social Indicators](/view.html?p=notes/social/observation/indicator/readme.md) — macro-economic indicators (GDP, employment, CPI, trade, confidence, business climate).
- [Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md) — the social reading of the market whose records feed these indicators.
- [Valuation](/view.html?p=notes/technica/finance/valuation/readme.md) — the valuation techniques the multiples feed.
- [Risk](/view.html?p=notes/technica/finance/risk/readme.md) — the risk techniques the risk indicators feed.
- [Money Market](/view.html?p=notes/social/coordinator/market/instance/finantial/money-market.md) — the short-term funding market behind the rate indicators.
- [Stock Market](/view.html?p=notes/social/coordinator/market/instance/finantial/stock-market.md) — the equity market behind price and valuation indicators.

## References

- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md)
- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the derived-measurement rule and provenance chain.
- [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — scales, admissible transformations, and what a valid reading requires.
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — whether a construction, including an indicator reading, holds against reality.
- [Indicator](/view.html?p=notes/epistemica/observation/indicator.md) — the general indicator scheme.
- Bollen, K. A. (1989). *Structural Equations with Latent Variables*. Wiley.
- Campbell, J. Y., Lo, A. W., & MacKinlay, A. C. (1997). *The Econometrics of Financial Markets*. Princeton University Press.
- Nardo, M., Saisana, M., Saltelli, A., & Tarantola, S. (2005). *Tools for Composite Indicators Building*. European Commission, Joint Research Centre.
- OECD (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing.
- Penman, S. H. (2013). *Financial Statement Analysis and Security Valuation* (5th ed.). McGraw-Hill.
- Tsay, R. S. (2010). *Analysis of Financial Time Series* (3rd ed.). Wiley.
