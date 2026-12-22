---
order: 29
tags: [note, smoothing, time-series, decomposition]
---

# X-13ARIMA-SEATS

> **X-13ARIMA-SEATS** is the model-based seasonal-adjustment procedure that combines an ARIMA regARIMA model with the SEATS signal-extraction method. It produces an official seasonal adjustment with diagnostics.

## Definition

A regARIMA model with calendar and outlier regressors is estimated for the series, and the seasonal, trend and irregular components are extracted from the fitted structural model by the SEATS filter. The adjusted series is the series less the estimated seasonal (and calendar) component.

## Parameters

- **ARIMA model order** — selected automatically or specified by the analyst.
- **Trading-day, holiday and outlier regressors** — calendar and intervention effects included in the regARIMA step.
- **SEATS filter settings** — component extraction and revision settings, chosen to match the data's frequency and revisions.

## Scope and limits

- **Preserves:** model-based seasonal and calendar adjustment with formal diagnostics and quality measures.
- **Distorts:** results are sensitive to model order, outliers and revision choices; the procedure is designed for official series with stable seasonality.
- **Limits:** model and regressor selection matter; revisions can change recent estimates; not a general-purpose smoother.

## See also

- [STL Decomposition](/view.html?p=notes/epistemica/inference/smoothing/stl-decomposition.md) — the LOESS-based decomposition alternative.
- [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/holt-winters.md) — the exponential-smoothing seasonal method.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Findley, D. F., Monsell, B. C., Bell, W. R., Otto, M. C., & Chen, B.-C. (1998). New capabilities and methods of the X-12-ARIMA seasonal-adjustment program. *Journal of Business & Economic Statistics*, 16(2), 127–152.
- U.S. Census Bureau. (2024). *X-13ARIMA-SEATS Reference Manual*. https://www.census.gov/data/software/x13as.html
