---
tags: [note, technica, finance, quantitative-finance, observation]
---

# Observation

> **Observation** in finance is the production of the record a model stands on: the tape records prices, sizes and quotes; filings record fundamentals; and everything else — returns, yields, indices, ratios, adjusted prices — is computed from them. This note fixes what is observed, how it is represented, and why each representation is chosen.

> The practice itself is the [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) shelf: an observation is what the instrument registers, and everything computed from observations is a derived measurement that inherits its sources' errors, adds its own, and must carry its provenance chain. This note is that rule read in finance.

> This is the shelf master: it fixes what is observed and how it is represented, and it indexes the techniques filed below it.

> The price the field models is [Price](/view.html?p=notes/technica/finance/phenomenology/price.md); the models that consume the representation are on the [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md) shelf; the institutions that produce the tape are on the [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) shelf.

## What Is Observed

> Finance observes a market that is already instrumented: every trade and quote is a record, every filing a datum, every published series a publication. The first question is not which model to fit but which record exists, at which grain, produced by whom, under which reporting rule.

### The Record Map

> One row per observable. **Observable** names the raw thing; **Description** says what it carries, its grain, its producer and the convention or assumption baked into it; **Instance** gives concrete examples.

#### Exchange and Market Records

| Observable | Description | Instance |
| --- | --- | --- |
| **Trade print** | Price, size, side, venue and timestamp of one execution (event; exchange matching engine) — assumes one print is *a* price, not the market | NYSE or Nasdaq consolidated trade tape; LSE trade report; CME futures trade |
| **Quote / NBBO** | Best bid and ask with size (event; venues plus consolidator) — assumes quotes were simultaneously live and firm | SIP NBBO quote; exchange Level 1 quote; dealer indicative quote |
| **Order and cancel message** | Order submission, modification and cancellation (event; exchange) — assumes message sequence reconstructs intent | ITCH/OUCH order message; FIX order entry; cancel/replace record |
| **Order-book snapshot** | Resting bids and offers by price level (event/tick; exchange or vendor) — assumes visible depth is the available liquidity | Level 2/Level 3 book snapshot; depth-of-book feed |
| **Auction result** | Clearing price, allocation and bid-to-cover (event; exchange or auction facility) — assumes the auction cleared at a single fair price | NYSE opening/closing auction; Treasury auction result; ECB main refinancing operation result |
| **Official close / settlement price** | Exchange or clearing-house closing or settlement price (daily; exchange/clearing house) — assumes the close is representative and final | NYSE official close; CME settlement price; LME official price |
| **Benchmark fixing** | Published reference rate from contributed or transaction quotes (daily; benchmark administrator) — assumes the panel and waterfall are representative | LIBOR (historic); EURIBOR; ICE BofA benchmark; WM/Reuters FX fix |
| **Dark-pool / ATS print** | Off-exchange trade report with venue and timestamp (event; ATS or TRF) — assumes reporting delay and venue attribution are known | FINRA TRF print; ATS trade report |
| **Short interest** | Shares short over float (settlement period; exchange/regulator) — assumes reporting lag is ignorable and hedges are not separated | FINRA short interest; exchange short-interest report |
| **Margin debt** | Brokerage loans collateralized by securities (monthly; FINRA) — assumes margin conventions are stable | FINRA margin statistics; exchange margin debt balance |

#### Instrument and Reference Records

| Observable | Description | Instance |
| --- | --- | --- |
| **Security identifier** | Ticker, ISIN, CUSIP, SEDOL, FIGI (static/reference; exchange, depository or vendor) — assumes identifiers map cleanly across venues and time | ISIN on a Bloomberg security record; CUSIP in a 13F filing |
| **Security master / reference data** | Instrument type, issuer, currency, market, lot size, trading calendar (static; exchange or vendor) — assumes the record is point-in-time and complete | Exchange security master; vendor reference-data file |
| **Contract specification** | Underlying, multiplier, expiry, settlement, exercise style, tick size (static; exchange) — assumes terms are fixed for the contract's life | CME E-mini S&P 500 futures spec; listed option contract terms |
| **Corporate action** | Split, dividend, merger, spin-off, rights issue, ticker change (event; issuer/depository) — assumes adjustment factor and effective date are correct | NYSE ex-dividend notice; split adjustment factor; merger consideration record |
| **Listing and delisting record** | Admission, suspension, transfer and delisting events (event; exchange) — assumes delisting dates and reasons are complete | Exchange listing notice; delisting announcement |
| **Index membership and weight** | Constituents and weights at a date (daily/quarterly; index provider) — assumes membership is point-in-time and the rule is stable | S&P 500 constituent list; MSCI index weight file |
| **Margin and settlement terms** | Initial and maintenance margin, haircut, settlement cycle (reference; exchange/clearing house/regulator) — assumes terms apply uniformly to the position | Clearing-house margin schedule; T+1 settlement rule |

#### Issuer Disclosures

| Observable | Description | Instance |
| --- | --- | --- |
| **Periodic filing** | Financial statements, notes and management discussion (quarterly/annual, point-in-time; issuer/regulator) — assumes filing date is the knowledge date and accounting is comparable | SEC Form 10-K or 10-Q on EDGAR; annual report; ESEF filing |
| **Event filing** | Material event, current report, prospectus or offering document (event; issuer/regulator) — assumes the disclosure is timely and complete | SEC Form 8-K; S-1 prospectus; prospectus supplement; 6-K |
| **Earnings release** | Headline results, guidance and reconciliation (quarterly; issuer) — assumes unaudited figures reconcile to the filing | Company earnings press release; Regulation FD filing |
| **Earnings-call transcript** | Management commentary and analyst Q&A (quarterly; issuer/vendor) — assumes the transcript is accurate and complete | Company earnings-call transcript; webcast transcript |
| **Investor presentation** | Management narrative, segment and guidance slides (event; issuer) — assumes selective disclosure is captured elsewhere | Investor day deck; quarterly results presentation |
| **Proxy statement** | Board, compensation, governance and shareholder proposals (annual; issuer/regulator) — assumes ownership and remuneration disclosure is complete | SEC DEF 14A proxy statement |
| **Insider transaction** | Officer, director or large-holder trades (event; issuer/regulator) — assumes the filing captures the whole beneficial position | SEC Form 4; Form 144 notice |
| **Ownership filing** | Beneficial ownership stake and intent (event; investor/regulator) — assumes the threshold and group attribution are correct | SEC Schedule 13D/13G |
| **Restatement or guidance update** | Revised figures or revised outlook (event; issuer) — assumes prior figures are superseded on the stated date | 10-K/A restatement; 8-K guidance update |

#### Estimates and Assessments

| Observable | Description | Instance |
| --- | --- | --- |
| **Analyst forecast** | Estimate of earnings, revenue or target (event/quarterly; broker/analyst) — assumes the forecaster is independent and the timestamp is the revision date | Broker EPS estimate; revenue forecast |
| **Consensus estimate** | Average or median of analyst forecasts (daily/quarterly; data vendor) — assumes the contributing panel is representative and stale estimates are handled | FactSet or Bloomberg consensus EPS |
| **Estimate revision** | Change in a forecast or consensus (event; analyst/vendor) — assumes the change is attributable to new information | Upgrade/downgrade note; revision history |
| **Price target and recommendation** | Analyst target price and buy/hold/sell rating (event; broker) — assumes the rating is comparable across houses and conflicts are disclosed | Sell-side rating action; price-target revision |
| **Credit rating and outlook** | Issuer or issue rating, outlook and watch status (event; rating agency) — assumes the rating scale and methodology are comparable | S&P/Moody's/Fitch issuer rating; CreditWatch/outlook action |
| **Index classification** | Sector, country, size or ESG classification (periodic; index provider) — assumes the classification rule is stable and disclosed | GICS sector assignment; MSCI ESG rating |
| **Sell-side research** | Narrative research and models (event; broker) — assumes restricted distribution and conflicts are accounted for | Broker initiation report; sector strategy note |

#### Ownership, Positioning and Flows

| Observable | Description | Instance |
| --- | --- | --- |
| **Institutional holdings** | Long equity positions and changes (quarterly; filer/regulator) — assumes reporting lag is ignorable and shorts/derivatives are omitted | SEC Form 13F holdings report |
| **Fund holdings and NAV** | Portfolio positions and net asset value (monthly/quarterly; fund) — assumes marks are current and holdings are complete | Mutual-fund holdings filing; ETF daily basket; fund NAV statement |
| **ETF creation and redemption** | Primary-market basket creations/redemptions and shares outstanding (daily; ETF issuer/authorized participant) — assumes the basket is representative | ETF creation-unit file; shares-outstanding record |
| **Fund flow** | Net subscriptions or redemptions (daily/monthly; fund, distributor or vendor) — assumes the reporting universe and lag are known | Mutual-fund flow estimate; ETF flow report |
| **Central-bank reserves and FX holdings** | Official reserve assets and currency composition (monthly/quarterly; central bank) — assumes valuation and reporting conventions are consistent | IMF COFER; central-bank reserve statement |
| **Commitments of Traders** | Reportable futures positions by trader category (weekly; CFTC/exchange) — assumes the category thresholds and reporting lag are understood | CFTC Commitments of Traders report |
| **Open interest** | Outstanding derivative contracts by strike or expiry (daily; exchange/clearing house) — assumes expiry and roll conventions are known | CME open-interest report; exchange option open interest |
| **Insider and institutional ownership register** | Beneficial ownership and shareholder register (periodic; registry/company) — assumes holdings are current and the register is complete | Company share register; proxy ownership table |

#### Derivatives and Fixed-Income Records

| Observable | Description | Instance |
| --- | --- | --- |
| **Option chain quote** | Bid, ask, volume, open interest and implied inputs by strike and expiry (tick/day; exchange) — assumes quotes are executable or indicative consistently | Cboe options chain; OCC series quote |
| **Futures price and curve** | Contract prices across expiries (tick/day; exchange) — assumes the curve is built from comparable settlement or trade prices | CME futures settlement curve; ICE Brent curve |
| **Swap rate and curve** | Fixed or floating swap rates by tenor (intraday/day; dealer/market) — assumes the quotes are executable and the curve construction is documented | USD SOFR swap curve; EURIBOR swap rate |
| **Repo and secured funding rate** | Rate and collateral for secured borrowing (intraday/day; market/central bank) — assumes collateral haircut and counterparty are comparable | SOFR; GCF repo rate; ECB repo operation rate |
| **CDS quote** | Spread and upfront for credit protection by tenor and reference entity (intraday/day; dealer/market) — assumes contract terms and liquidity are comparable | CDX IG spread; single-name CDS quote |
| **Bond price and quote** | Clean/dirty price, yield and spread by issue (intraday/day; dealer/exchange) — assumes conventions and accrued interest are handled | TRACE corporate bond print; Treasury yield quote |
| **Auction result and issuance calendar** | Bid-to-cover, high yield, allocation and scheduled issuance (event; treasury/auction facility) — assumes the auction cleared at a single price | US Treasury auction result; sovereign syndication calendar |
| **Policy and term rate** | Administered or benchmark rate set by a central bank or administrator (event/daily; central bank/administrator) — assumes the rate applies to the stated corridor, term and collateral | Federal funds target range; EFFR; IORB; ECB deposit facility rate; SOFR |
| **Credit spread quote** | Yield or CDS spread over a matched reference (intraday/day; dealer/index provider) — assumes the two legs are matched in maturity, currency and seniority | ICE BofA high-yield OAS; G-spread |

#### Official and Macro-Financial Publications

| Observable | Description | Instance |
| --- | --- | --- |
| **Central-bank decision** | Policy rate decision and statement (event; central bank) — assumes the statement is the complete policy communication | FOMC statement; ECB Governing Council decision; BoJ statement |
| **Central-bank minutes and speech** | Deliberation record or official communication (event; central bank) — assumes the release lag and speaker authority are known | FOMC minutes; ECB account; central-bank speech |
| **Government statistic** | Official inflation, output, employment, trade or production series (monthly/quarterly; statistics agency) — assumes the release date is the knowledge date and revisions are the series | BLS CPI; BEA GDP; Eurostat HICP; OECD industrial production |
| **Regulatory call report** | Bank balance sheet, capital and income data (quarterly; regulator) — assumes the reporting definitions and consolidation scope are uniform | FFIEC Call Report; ECB supervisory reporting |
| **Treasury issuance and debt record** | Auction, issuance, redemption and outstanding debt (event/monthly; treasury) — assumes the maturity and ownership conventions are consistent | US Treasury Daily Treasury Statement; debt-to-the-penny |
| **Flow-of-funds account** | Sectoral financial assets and liabilities (quarterly; central bank/statistics agency) — assumes the sector and instrument classification is comparable | Federal Reserve Z.1 Financial Accounts; Eurostat financial accounts |
| **Balance-of-payments record** | Cross-border flows and positions (quarterly; central bank/statistics agency) — assumes the residence and valuation conventions are consistent | IMF BPM6 balance-of-payments table; central-bank external accounts |
| **Payment and credit aggregate** | Credit, money and payment-system totals (monthly/quarterly; central bank/regulator) — assumes the reporting panel and definitions are stable | Federal Reserve H.8 bank credit; M2 money stock; BIS credit-to-GDP |

#### Alternative and Operational Records

| Observable | Description | Instance |
| --- | --- | --- |
| **Card and payment transaction** | Transaction value, count, merchant and location (event/day; processor/panel) — assumes the panel is representative and consent-valid | Card-processor panel; bank transaction tape; POS authorization record |
| **Bank statement and loan tape** | Account balances, payments and loan performance (monthly/quarterly; bank/borrower) — assumes the sampling frame and reporting lag are known | Loan-level tape; bank statement feed; credit-card repayment record |
| **Invoice and ERP record** | Orders, invoices, receivables and inventory (event/day; firm) — assumes the system's counterparty and date conventions are understood | ERP invoice table; accounts-receivable ledger; purchase order |
| **POS / scanner data** | Retail sales by product, store and price (weekly; panel/vendor) — assumes store coverage and channel coverage are representative | Nielsen scanner data; retailer POS feed |
| **App, web and search activity** | Downloads, usage, traffic, search interest and job postings (daily/weekly; vendor/platform) — assumes the digital proxy maps to the financial construct | App-store download panel; Similarweb traffic; Google Trends; job-listing panel |
| **Shipping, port and supply-chain record** | Vessel movements, port calls, container and cargo flows (event/day; port/vendor) — assumes the coverage and attribution are complete | AIS vessel tracking; port call log; container throughput |
| **Satellite, geolocation, weather and sensor reading** | Physical activity, footfall, temperature, precipitation or IoT measurement (daily/event; satellite/sensor network) — assumes the geospatial proxy and sensor calibration are valid | Satellite imagery of parking lots; cell-phone footfall; weather-station reading |
| **Patent and trademark record** | Filings, grants and assignments (event; patent office) — assumes the classification and applicant identity are reliable | USPTO patent grant; EPO filing; trademark register |
| **Court and bankruptcy filing** | Claims, dockets and insolvency events (event; court) — assumes the court record is complete and the case link is correct | PACER docket; bankruptcy petition; civil judgment |
| **Corporate-registry record** | Incorporation, directors, filings and ownership (event/static; registry) — assumes the registry and filing lag are known | Companies House filing; state business registration; local company registry |
| **Sanctions, enforcement and regulatory action** | Designations, fines, orders and investigations (event; regulator/agency) — assumes the list and action are current and attributable | OFAC SDN list; SEC enforcement order; FCA fine |
| **Lobbying and political contribution** | Reported lobbying spend and campaign contributions (periodic; disclosure registry) — assumes disclosure thresholds and attribution rules | LDA lobbying filing; FEC contribution record |
| **Sustainability and climate disclosure** | Emissions, transition plans, targets and physical-risk disclosure (annual; company/framework) — assumes the standard and scope are comparable | CSRD report; ISSB/TCFD disclosure; CDP response |
| **Controversy and incident record** | Incidents, scandals and operational disruptions (event; NGO/vendor/company) — assumes the incident classification and coverage are consistent | NGO controversy log; operational incident report |
| **News and social-media record** | Published text, posts and sentiment (event; publisher/platform) — assumes the source, timestamp and sampling are recorded and representative | Newswire article; exchange announcement; social-media post archive |

> None of these is a number in the abstract. Each is a record with a grain (event, day, quarter), a producer and a set of conventions baked in — consolidated versus primary venue, adjusted versus raw, as-reported versus restated, point-in-time versus latest, surveyed versus administrative. The conventions are part of the datum: a price series is not the market, it is one venue's or vendor's settled reading of the market; a macro series is not the economy, it is one agency's vintage.

### Observed versus Derived

> A trade print, a quote, a filing line, a rating action, an auction result and a survey response are observed records. A return, a yield, a spread, an adjusted close, an index level, an implied volatility, a volatility surface, a ratio, a multiple, a z-score, a composite index, a factor exposure and a nowcast are **derived**: each is computed from records and inherits their errors, conventions and reporting lags while adding its own choices — window, frequency, adjustment, weighting, deflator, currency.

> The distinction is not pedantic. An error in the record propagates, a derived series adds its own, and a reading built on a derived series cannot be more valid than the chain behind it. The rule and its consequences are stated once on the [observation shelf](/view.html?p=notes/epistemica/observation/readme.md#sec-observation-and-derived-measurement); this note applies it to finance. The general indicator scheme that turns these records into readings is [Indicator](/view.html?p=notes/epistemica/observation/indicator.md); the finance catalog of those readings is [Financial Indicator](/view.html?p=notes/technica/finance/observation/indicator/readme.md).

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
| [Financial Indicator](/view.html?p=notes/technica/finance/observation/indicator/readme.md) | The finance reading of the indicator scheme — construct, indicator variable, bridge claim, validity scope and failure modes — and the catalog of market, valuation, profitability, leverage, risk, rate, credit and system indicators. |
| [Relational Observation](/view.html?p=notes/technica/finance/observation/relational-observation.md) | Reading a construct that has no instrument of its own through its relations with observable phenomena — risk appetite, liquidity, stress, expectations, positioning — and the assumptions that make the reading valid. |

## References

- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the practice this note applies, and the derived-measurement rule.
- [Indicator](/view.html?p=notes/epistemica/observation/indicator.md) — the general indicator scheme the finance indicators instantiate.
- [Financial Indicator](/view.html?p=notes/technica/finance/observation/indicator/readme.md) — the finance-domain reading of that scheme and its catalog.
- [Time Series](/view.html?p=notes/epistemica/inference/practice/time-series.md) — the inference side: the models fitted to the represented series.
- [Price](/view.html?p=notes/technica/finance/phenomenology/price.md) — the observable the field is about.
- [Stock Price](/view.html?p=notes/technica/finance/phenomenology/stock-price.md) — the equity case.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the practice that consumes the signals derived from these representations.
- [EDGAR Database](/view.html?p=notes/epistemica/observation/dataset/edgar-database.md) — the filing side of the record.
- [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — why a representation is a commitment about admissible operations.
- [Metrology](/view.html?p=notes/technica/general/metrology.md) — traceability and calibration, the instrument side of the same question.
- Campbell, J. Y., Lo, A. W., & MacKinlay, A. C. (1997). *The Econometrics of Financial Markets*. Princeton University Press.
- Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. *Quantitative Finance*, 1(2), 223–236.
- Tsay, R. S. (2010). *Analysis of Financial Time Series* (3rd ed.). Wiley.
- Aït-Sahalia, Y., & Jacod, J. (2014). *High-Frequency Financial Econometrics*. Princeton University Press.
- Roberts, F. S. (1979). *Measurement Theory: With Applications to Decisionmaking, Utility, and the Social Sciences*. Addison-Wesley. [Corpus entry](/view.html?p=documents/books/roberts-1979-measurement-theory-addison-wesley.md).
- Hand, D. J. (2004). *Measurement Theory and Practice: The World Through Quantification*. Hodder.
