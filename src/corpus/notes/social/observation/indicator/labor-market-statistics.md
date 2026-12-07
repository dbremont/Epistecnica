---
tags: [note, social, observation, indicator, labor, statistics]
qa:
  - Is the unemployment rate a measure of joblessness or of active search?
  - Why can participation and unemployment move in the same direction?
  - What does a labour-force survey miss that administrative data captures, and vice versa?
  - When is a labour-market statistic comparable across countries?
---

# Labor Market Statistics

> **Labor market statistics** are the surveys and administrative records that classify a population into employed, unemployed and outside the labour force, and the indicators built from those classifications. They are the measurement system behind the employment, unemployment and participation rates.

> The statistics are not the labour market. They are a set of definitions, a reference period, a sampling frame and a questionnaire; each choice changes the number. Reading them well means knowing which choice produced the series.

## What it measures

The core classification is a partition of the working-age population:

$$
\text{Working-age population} = \text{Employed} + \text{Unemployed} + \text{Outside the labour force}
$$

The **labour force** is the first two groups:

$$
LF = E + U
$$

The three headline rates follow:

$$
u = \frac{U}{LF}, \qquad
lfp = \frac{LF}{POP}, \qquad
e = \frac{E}{POP}
$$

and they are linked by an identity:

$$
e = lfp \times (1 - u)
$$

The identity is the reason the three rates must be read together. A falling unemployment rate can coexist with a falling employment rate if participation falls faster. A rising participation rate can raise unemployment even while hiring improves.

## The indicator family

| Indicator | Numerator | Denominator | What it reveals | What it hides |
| --- | --- | --- | --- | --- |
| **Employment rate** | Employed | Working-age population | How much of the population is working | Hours, part-time, underemployment, informality |
| **Unemployment rate** | Unemployed | Labour force | The share of active job-seekers without work | Discouraged workers, duration, quality |
| **Participation rate** | Labour force | Working-age population | How many people offer their labour | Why they are outside the labour force |
| **Employment-to-population ratio** | Employed | Population | The same as the employment rate when the age bound is the same | Age structure, retirement |
| **Hours worked** | Total hours | Workers or population | The intensive margin | Unpaid overtime, informal hours |
| **Underemployment rate** | Underemployed | Labour force or employed | People working less than they want or below their skill | Informal and subsistence work |
| **Long-term unemployment** | Unemployed 12+ months | Unemployed | Persistence and scarring | The recently unemployed |
| **Job openings** | Vacancies | Labour force or jobs | Demand for labour and matching | Unfilled vacancies that are not real |
| **Hires and separations** | Flows | Employment | Churn and reallocation | Informal and small-firm hiring |
| **Wage growth** | Earnings | Hours or workers | Pressure on labour costs | Composition and overtime |
| **Unit labour costs** | Labour compensation | Output | Cost pressure per unit produced | Productivity measurement error |
| **Labour share** | Labour compensation | Output or income | Distribution between labour and capital | Self-employment and imputation |

The **tightness** of the labour market is often read as vacancies over unemployment:

$$
\text{tightness} = \frac{V}{U}
$$

A high ratio means employers are competing for scarce workers; a low ratio means workers are competing for scarce jobs. The ratio is a better summary than either series alone, but it still depends on how vacancies and unemployment are measured.

## Measurement instruments

| Instrument | What it captures | Strength | Limitation |
| --- | --- | --- | --- |
| **Labour Force Survey (LFS)** | Household labour-force status, hours, search, duration | The international standard; captures people outside administrative systems | Sampling error; costly; definitions vary |
| **Current Population Survey (CPS)** | The US LFS | Long history; detailed demographics | US-specific; survey design changes |
| **Establishment or payroll survey** | Jobs, hours, earnings at employers | Timely; good for employment and wages | Counts jobs, not people; excludes self-employment |
| **Administrative records** | Registered unemployed, social-insurance contributors, tax records | Broad coverage; low respondent burden | Misses informal work; changes with eligibility rules |
| **Census** | Population and work status | Complete coverage at a point in time | Infrequent; limited detail |
| **Job vacancy survey** | Vacancies, hires, separations | Demand-side signal | Response rates; vacancy definitions |

The international reference is the **ILO definition**: employed persons worked for pay or profit for at least one hour in the reference week, or were temporarily absent from a job; unemployed persons were without work, available for work and actively seeking work. National definitions differ on the one-hour boundary, the reference period, active search, availability, age bounds and treatment of unpaid family work.

## What the headline rates hide

- **Discouraged workers** — people who want work but have stopped searching are outside the labour force, so they lower participation and can lower unemployment at the same time.
- **Marginal attachment** — people who are neither employed nor actively searching but would take a job if offered are not counted as unemployed.
- **Underemployment** — part-time workers who want more hours, and workers in jobs below their skill level, count as employed.
- **Informality** — informal, subsistence and gig work may be outside both payroll records and social insurance.
- **Duration** — a low unemployment rate with a large long-term unemployed share is a different labour market from a high rate with short spells.
- **Composition** — the aggregate can move because the age, gender, education or regional mix changed, not because the labour market changed.
- **Quality** — the statistics say whether people work, not whether the work is secure, safe, well paid or productive.

## Comparability and quality

A defensible comparison states:

1. **Definition** — ILO, national, or a harmonised series; employed, unemployed and labour-force boundaries.
2. **Instrument** — survey, payroll, administrative record or census.
3. **Reference period** — a week, a month, a quarter, a year; the survey date.
4. **Age bound** — 15+, 15–64, 16+, or another convention.
5. **Coverage** — employees, self-employed, informal, agricultural, institutional population.
6. **Seasonal adjustment** — raw, seasonally adjusted, or trend-cycle.
7. **Vintage** — preliminary, revised, benchmarked.

Survey series carry sampling error and are revised; administrative series change when eligibility rules change. Harmonised OECD, Eurostat and ILO series adjust definitions but cannot remove differences in the underlying data.

## Reading the statistics

- Start with the **three rates together**; no single rate identifies the state of the labour market.
- Read **flows**, not only stocks: hires, separations, quits and openings show whether the market is churning or frozen.
- Check **duration and composition**: a stable headline can hide rising long-term unemployment or a falling participation rate.
- Use **wage and unit labour cost** series to read pressure, but adjust for composition and productivity.
- Treat **tightness** as a signal, not a cause: vacancies and unemployment are both measured with error.
- Place the labour market in the wider dashboard: [Economic Sensing](/view.html?p=notes/social/observation/indicator/economic-sensing.md) explains how labour series combine with output, prices, investment and credit.

The main theoretical uses are the **Phillips curve** (unemployment and wage/price inflation), **Okun's law** (unemployment and output gaps) and the **NAIRU** (the unemployment rate consistent with stable inflation). Each is a model, not a measurement; the statistic identifies the variable, not the causal relation.

## In the corpus

- [Employment Rate](/view.html?p=notes/social/observation/indicator/employment-rate.md) — the employed share of the working-age population.
- [Unemployment Rate](/view.html?p=notes/social/observation/indicator/unemployment-rate.md) — the unemployed share of the labour force.
- [Labor Force Participation Rate](/view.html?p=notes/social/observation/indicator/labor-force-participation-rate.md) — the share of the working-age population in the labour force.
- [Labor Market](/view.html?p=notes/social/collective/governance/domain/labor/labor-market.md) — the governance reading of the market these statistics measure.
- [Labor Market](/view.html?p=notes/social/coordinator/market/instance/labor/labor-market.md) — the market-instance reading.
- [Productivity](/view.html?p=notes/social/observation/state/productivity.md) — output per worker or per hour, the denominator of unit labour costs.
- [Income](/view.html?p=notes/social/dynamic/finance/income.md) — the flow that wages and employment generate.
- [Investment Statistics](/view.html?p=notes/social/observation/indicator/investment-statistics.md) — the parallel measurement system for capital formation.

## References

- ILO. (2013). *Resolution concerning statistics of work, employment and labour underutilization*. https://www.ilo.org/wcmsp5/groups/public/---dgreports/---stat/documents/normativeinstrument/wcms_230304.pdf
- ILO. *ILOSTAT — Employment*. https://ilostat.ilo.org/topics/employment/
- ILO. *ILOSTAT — Unemployment and underemployment*. https://ilostat.ilo.org/topics/unemployment-and-underemployment/
- OECD. *Employment rate*. https://www.oecd.org/en/data/indicators/employment-rate.html
- OECD. *Unemployment rate*. https://www.oecd.org/en/data/indicators/unemployment-rate.html
- Eurostat. *Labour Force Survey*. https://ec.europa.eu/eurostat/web/lfs
- U.S. Bureau of Labor Statistics. *Current Population Survey*. https://www.bls.gov/cps/
- U.S. Bureau of Labor Statistics. *Job Openings and Labor Turnover Survey*. https://www.bls.gov/jlt/
- Ehrenberg, R. G., & Smith, R. S. *Modern labor economics: Theory and public policy*. Pearson.
- Ashenfelter, O., & Layard, R. (Eds.). *Handbook of labor economics*. Elsevier.
