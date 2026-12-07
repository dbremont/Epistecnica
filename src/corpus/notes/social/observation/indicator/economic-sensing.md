---
tags: [note, social, observation, indicator, economic-sensing, business-cycle]
qa:
  - What is the difference between sensing the economy and forecasting it?
  - Which indicators lead, which coincide, and which lag?
  - When does a composite index hide more than it reveals?
  - How should revisions and publication lags change the reading?
---

# Economic Sensing

> **Economic sensing** is the practice of reading a set of indicators to detect the current state and direction of an economy. It is detection and diagnosis, not prophecy: the aim is to say what is happening, where the economy is in the cycle, and which signals are inconsistent.

> A single indicator is a measurement with a definition and a delay. A dashboard is a set of measurements read together. Sensing is the discipline that keeps the dashboard from becoming a false oracle.

## What sensing is

Economic sensing combines four operations:

1. **Detection** — is the economy expanding, contracting, or slowing?
2. **Diagnosis** — which component is moving: demand, output, labour, investment, credit, prices or the external sector?
3. **Nowcasting** — what is the current quarter or month likely to be, before the official estimate arrives?
4. **Risk reading** — which imbalances or turning points are visible in the data?

It is not the same as forecasting. A forecast projects a path; sensing establishes a current state and a direction. The two use the same data, but they answer different questions and carry different errors.

## The indicator ladder

| Position | What it does | Examples | Main weakness |
| --- | --- | --- | --- |
| **Leading** | Moves before output and employment | Yield curve, credit spreads, PMI, building permits, jobless claims, consumer and business confidence, new orders, equity prices, financial conditions | False signals; long and variable leads |
| **Coincident** | Moves with current activity | Industrial production, retail sales, employment, personal income, GDP | Published with a lag; revised |
| **Lagging** | Confirms after the turn | CPI, unemployment duration, inventories, bank rates, corporate profits, unit labour costs | Too late to act on |

The classification is empirical, not fixed. An indicator that leads in one cycle can coincide or lag in another. The yield curve, for example, has preceded several US recessions, but the lead time and the reliability vary.

## The dashboard by question

| Question | Indicator family | Existing or proposed note |
| --- | --- | --- |
| Is output growing? | GDP, industrial production, retail sales | [GDP](/view.html?p=notes/social/observation/indicator/gross-domestic-product.md) |
| Is demand holding? | Consumption, retail sales, consumer confidence | [Consumer Confidence](/view.html?p=notes/social/observation/indicator/consumer-confidence.md) |
| Is the labour market tight? | Employment, unemployment, participation, vacancies, claims, wages | [Labor Market Statistics](/view.html?p=notes/social/observation/indicator/labor-market-statistics.md) |
| Is investment expanding? | GFCF, investment rate, capacity utilization, orders, business confidence, PMI | [Investment Statistics](/view.html?p=notes/social/observation/indicator/investment-statistics.md) |
| Is credit flowing? | Credit growth, spreads, lending standards, yield curve | [Financial Conditions](/view.html?p=notes/social/observation/indicator/financial-conditions.md) |
| Are prices stable? | CPI, PPI, PCE, inflation expectations | [Consumer Price Index](/view.html?p=notes/social/coordinator/price/indicator/consumer-price-index.md) |
| Is the external sector balanced? | Trade, current account, terms of trade, exchange rate | [Trade Balance](/view.html?p=notes/social/observation/indicator/trade-balance.md) |
| Is the public sector sustainable? | Deficit, debt, fiscal impulse | — |
| Is distribution improving? | Gini, labour share, real wages | — |
| Is uncertainty rising? | EPU, VIX, forecast dispersion, financial conditions | [Financial Conditions](/view.html?p=notes/social/observation/indicator/financial-conditions.md) |

The table is a map, not a checklist. A dashboard with thirty series can be as misleading as a dashboard with one; the discipline is to choose the smallest set that answers the question and to know what each series does not see.

## Composite indicators

Composite indicators combine several series into one number:

- **OECD Composite Leading Indicator (CLI)** — designed to anticipate turning points in industrial production.
- **Conference Board Leading Economic Index (LEI)** — a weighted composite of US leading series.
- **Purchasing Managers' Index (PMI)** — a diffusion index from business surveys, with a headline and subindices.
- **Economic Sentiment Indicator (ESI)** — a European Commission composite of business and consumer surveys.
- **Economic Policy Uncertainty (EPU) index** — a text-based measure of policy uncertainty.
- **VIX** — the market's implied volatility of US equity index options.
- **Financial conditions indices** — weighted composites of rates, spreads, credit and asset prices.

A composite is only as good as its weights, its components and its vintage. It can hide which component moved, and it can be revised when the components are revised. Use it as a summary, then open the components.

## Nowcasting

Nowcasting estimates the present before the official statistics arrive. The data are higher-frequency and often unconventional:

- **Card transactions and scanner data** — household spending.
- **Mobility data** — movement and activity.
- **Electricity consumption and industrial production** — activity.
- **Freight, rail and port traffic** — goods movement.
- **Job postings** — labour demand.
- **Google Trends and search data** — attention and intentions.
- **Satellite imagery** — construction, agriculture, night lights, shipping.
- **Survey and market data** — PMI, confidence, prices, spreads.

The models are mixed-frequency: dynamic factor models, MIDAS regressions, bridge equations and nowcasting systems such as the Atlanta Fed GDPNow and the New York Fed Nowcast. They are useful for direction and magnitude, not for precise levels; they are revised as official data arrive.

## Reading rules

- **Growth versus level** — a high level can coexist with a negative growth rate.
- **Real versus nominal** — nominal series mix prices and quantities.
- **Per capita versus aggregate** — population growth can hide a falling living standard.
- **Revisions** — the first print is a noisy estimate; the revised series is the better history.
- **Seasonal adjustment** — raw and adjusted series answer different questions.
- **Base effects** — a low base can make a weak recovery look strong.
- **Cross-country harmonisation** — definitions, coverage and vintage differ.
- **Correlation versus causation** — an indicator can lead without causing.
- **Regime shifts** — relationships estimated in one regime can fail in another.
- **Dashboard overload** — more series can mean more noise, not more signal.

## Sources

- **FRED** — a large repository of US and international series. https://fred.stlouisfed.org/
- **OECD Data** — harmonised indicators, CLIs and economic outlook. https://data.oecd.org/
- **Eurostat** — European statistics. https://ec.europa.eu/eurostat
- **U.S. Bureau of Labor Statistics** — employment, prices, productivity. https://www.bls.gov/
- **U.S. Bureau of Economic Analysis** — GDP, income, investment. https://www.bea.gov/
- **IMF** — World Economic Outlook, financial soundness, international statistics. https://www.imf.org/en/Data
- **World Bank** — World Development Indicators. https://databank.worldbank.org/source/world-development-indicators
- **Central banks** — policy rates, credit, financial conditions, surveys.
- **ISM and S&P Global** — PMI surveys. https://www.ismworld.org/ · https://www.pmi.spglobal.com/
- **Conference Board** — consumer confidence and leading indicators. https://www.conference-board.org/
- **NBER Business Cycle Dating Committee** — official US cycle dates. https://www.nber.org/research/business-cycle-dating

## Limitations

- **False precision** — a composite index with two decimals is not more accurate than its components.
- **Publication lags** — the data that describe the present arrive in the future.
- **Revisions** — the history changes; a signal can disappear.
- **Model risk** — nowcasting models are only as good as their specification and data.
- **Narrative risk** — a story can make a noisy series look like a turning point.
- **Coverage** — informal, subsistence and digital activity are poorly measured.
- **Non-stationarity** — the relationships between indicators change across regimes.

## In the corpus

- [Indicators](/view.html?p=notes/social/observation/indicator/readme.md) — the indicator shelf.
- [Labor Market Statistics](/view.html?p=notes/social/observation/indicator/labor-market-statistics.md) — the labour measurement system.
- [Investment Statistics](/view.html?p=notes/social/observation/indicator/investment-statistics.md) — the investment measurement system.
- [Business Confidence](/view.html?p=notes/social/observation/indicator/business-confidence.md) — firms' expectations.
- [Purchasing Managers' Index](/view.html?p=notes/social/observation/indicator/purchasing-managers-index.md) — the monthly business survey.
- [Capacity Utilization](/view.html?p=notes/social/observation/indicator/capacity-utilization.md) — the slack signal.
- [Financial Conditions](/view.html?p=notes/social/observation/indicator/financial-conditions.md) — the cost and availability of finance.
- [Economic Expectation](/view.html?p=notes/social/synontic/economic-expectation.md) — the beliefs the surveys try to measure.
- [Economic Cycle](/view.html?p=notes/social/dynamic/phenomena/cycle.md) — the cycle the indicators date.

## References

- OECD. *Composite Leading Indicator (CLI)*. https://www.oecd.org/en/data/indicators/composite-leading-indicator-cli.html
- The Conference Board. *Leading Economic Index*. https://www.conference-board.org/topics/us-leading-indicators
- NBER. *Business Cycle Dating*. https://www.nber.org/research/business-cycle-dating
- Federal Reserve Bank of Atlanta. *GDPNow*. https://www.atlantafed.org/cqer/research/gdpnow
- Federal Reserve Bank of New York. *Nowcast*. https://www.newyorkfed.org/research/policy/nowcast
- Economic Policy Uncertainty. https://www.policyuncertainty.com/
- Cboe. *VIX*. https://www.cboe.com/tradable_products/vix/
- Federal Reserve Bank of Chicago. *National Financial Conditions Index*. https://www.chicagofed.org/research/data/nfci/current-data
- Stock, J. H., & Watson, M. W. (2002). Macroeconomic forecasting using diffusion indexes. *Journal of Business & Economic Statistics*, 20(2), 147–162.
- Bańbura, M., Giannone, D., & Reichlin, L. (2010). Nowcasting. *ECB Working Paper*.
