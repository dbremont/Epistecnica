---
tags: [note, social, observation, indicator, pmi, survey]
qa:
  - What does a diffusion index measure that a growth rate does not?
  - Why is 50 the neutral line, and when is it misleading?
  - Which PMI subindex leads the headline?
---

# Purchasing Managers' Index (PMI)

> The **Purchasing Managers' Index (PMI)** is a diffusion index built from a monthly survey of purchasing managers. A reading above 50 signals that more firms report expansion than contraction; below 50 signals the reverse. It is one of the most closely watched high-frequency indicators of business activity.

> The PMI is a *diffusion* measure, not a volume measure. It says how broad the change is across firms, not how large it is. That is why it leads output and why it cannot be read as a growth rate.

## What it measures

The headline PMI combines several subindices:

| Subindex | What it captures | Why it matters |
| --- | --- | --- |
| **New orders** | Demand for goods and services | The usual leading component |
| **Output / business activity** | Current production or activity | The coincident component |
| **Employment** | Hiring and staffing | Labour demand |
| **Suppliers' delivery times** | Supply-chain pressure | Longer times can signal demand or disruption |
| **Inventories** | Stocks of inputs and finished goods | Stockbuilding or destocking |
| **Prices** | Input and output prices | Inflation pressure |
| **New export orders** | External demand | Trade sensitivity |
| **Backlogs of work** | Unfilled orders | Capacity pressure |

The surveys cover **manufacturing**, **services** and sometimes **construction**; the **composite PMI** weights manufacturing and services by their share of GDP.

## The diffusion index

A simple diffusion index is:

$$
DI = \%\text{ reporting increase} + 0.5 \times \%\text{ reporting no change}
$$

A value of 50 means the share reporting improvement equals the share reporting deterioration. A value above 50 means expansion is broader than contraction; below 50 means contraction is broader than expansion.

The index is not a percentage change. A PMI of 55 does not mean 5% growth; it means the balance of respondents is positive. The distance from 50 is a measure of breadth, not magnitude.

## Providers

- **ISM** — the US manufacturing and services Report on Business.
- **S&P Global** — PMI surveys across many economies, including the global composite.
- **Caixin** — China manufacturing and services PMI.
- **National institutes** — many countries publish their own PMI or business surveys.

The providers differ in sample, sector coverage, question wording, seasonal adjustment and headline construction. A US ISM reading and a European S&P Global reading are not directly comparable in level.

## Interpretation

- **Above 50** — expansion; **below 50** — contraction.
- **The change** matters as much as the level: a falling 55 can signal a slowdown before a falling 50.
- **New orders** usually lead output and employment; watch the new-orders-to-inventories ratio.
- **Prices paid** can signal input-cost pressure before consumer prices.
- **Services versus manufacturing** — the composition matters; a manufacturing-led slowdown differs from a services-led one.
- **Composite** — the weighted headline can hide a divergence between sectors.
- **Global PMI** — a useful cross-country signal, but it is a survey, not a census.

## Limitations

- **Diffusion, not magnitude** — the index says breadth, not size.
- **Survey sample** — respondents may not represent the whole economy.
- **Sector coverage** — manufacturing is often overrepresented relative to its GDP share.
- **Regional coverage** — S&P Global and national surveys differ.
- **Revisions** — seasonal adjustment and data revisions can change the series.
- **Not official** — the PMI is a private survey, not a statistical office release.
- **Divergence from hard data** — surveys can be optimistic or pessimistic relative to production, trade and investment.
- **Neutral line** — 50 is a convention; a reading of 49 can still be consistent with growth if the underlying trend is strong.

## In the corpus

- [Business Confidence](/view.html?p=notes/social/observation/indicator/business-confidence.md) — the wider sentiment family.
- [Business Climate](/view.html?p=notes/social/observation/state/business-climate.md) — the state reading of business conditions.
- [Capacity Utilization](/view.html?p=notes/social/observation/indicator/capacity-utilization.md) — the slack signal.
- [Investment Statistics](/view.html?p=notes/social/observation/indicator/investment-statistics.md) — the investment family the PMI leads.
- [Economic Sensing](/view.html?p=notes/social/observation/indicator/economic-sensing.md) — how the PMI fits the dashboard.
- [Industrial Production](/view.html?p=notes/social/observation/indicator/industrial-production.md) — the hard output series the PMI is read against.

## References

- Institute for Supply Management. *ISM Report on Business*. https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/
- S&P Global. *Purchasing Managers' Index*. https://www.pmi.spglobal.com/
- Caixin. *Caixin China Manufacturing PMI*. https://www.caixinglobal.com/caixin-manufacturing-pmi/
- OECD. *Business confidence index*. https://www.oecd.org/en/data/indicators/business-confidence-index-bci.html
- European Commission. *Business and consumer surveys*. https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys_en
