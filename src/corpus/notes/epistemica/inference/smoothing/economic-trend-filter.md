---
tags: [note, smoothing, time-series]
order: 10
---

# Economic Trend Filter

> **Economic trend filters** extract a smooth trend or cyclical component from a macroeconomic or financial time series while leaving the short-run fluctuations as a residual.

## Variants

| Filter | What it isolates | Character |
| --- | --- | --- |
| Hodrick–Prescott (HP) filter | Smooth trend | Minimises squared deviations plus a penalty on second differences; endpoint bias |
| Baxter–King filter | Band-pass (business-cycle) component | Symmetric moving-average approximation to an ideal band-pass filter |
| Christiano–Fitzgerald filter | Band-pass component | Asymmetric finite-length approximation; handles endpoints better |
| Hamilton filter | Trend and cycle regression residual | Regression on recent lags; avoids future-data leakage |
| Moving-average trend | Trend at a chosen window | Transparent and causal, but fixes a single scale |
| STL / seasonal decomposition | Trend, seasonality and remainder | LOESS-based; handles changing seasonality |

## Scope and limits

- **Scope:** business-cycle extraction, trend-cycle decomposition, seasonal adjustment, and macro-financial analysis.
- **Limits:** different filters isolate different frequency bands; endpoint observations are poorly determined; HP and band-pass filters can create spurious cycles and are sensitive to data revisions.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master.
- [Hodrick–Prescott Filter](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md) — the HP filter as a concrete second-difference smoother.
- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — HP and Whittaker as penalized smoothers.
- [Spline Smoother](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) — spline-basis and smoothing-spline counterparts.
- [Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — windowed trend smoothing.
- [Time Series](/view.html?p=notes/epistemica/inference/practice/time-series.md) — the object being filtered.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- Hodrick, R. J., & Prescott, E. C. (1997). Postwar U.S. business cycles: An empirical investigation. *Journal of Money, Credit and Banking*, 29(1), 1–16.
- Baxter, M., & King, R. G. (1999). Measuring business cycles: Approximate band-pass filters for economic time series. *Review of Economics and Statistics*, 81(4), 575–593.
- Hamilton, J. D. (2018). Why you should never use the Hodrick–Prescott filter. *Review of Economics and Statistics*, 100(5), 831–843.
- https://en.wikipedia.org/wiki/Hodrick%E2%80%93Prescott_filter
