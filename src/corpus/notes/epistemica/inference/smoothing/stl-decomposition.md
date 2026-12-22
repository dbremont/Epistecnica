---
order: 28
tags: [note, smoothing, time-series, decomposition]
---

# STL Decomposition

> **STL (Seasonal-Trend decomposition using LOESS)** decomposes a series into trend, seasonal and remainder components with a sequence of LOESS smoothers. It handles changing seasonality and is interpretable as three additive components.

## Definition

The series is written as

$$
y_t = T_t + S_t + R_t,
$$

where $T_t$ is the trend, $S_t$ the seasonal component and $R_t$ the remainder. The STL algorithm alternates LOESS smoothing of the trend from the deseasonalised series with LOESS smoothing of subseries at each seasonal position; an inner loop updates the decomposition and an outer loop down-weights outliers in the remainder.

## Parameters

- **Seasonal period** — the length of the seasonal cycle.
- **Seasonal smoother window** — LOESS span for the seasonal subseries; larger values make seasonality more stable across years.
- **Trend smoother window** — LOESS span for the trend; larger values give a smoother trend.
- **Robustness iterations** — outer loops that reduce the influence of outliers.

## Scope and limits

- **Preserves:** changing seasonality, trend and seasonal components separately; robust to outliers with the outer loop.
- **Distorts:** the remainder absorbs structural change and irregular dynamics; the decomposition is additive (multiplicative data need a log transform).
- **Limits:** LOESS span parameters need tuning; needs at least two full seasonal cycles for a stable seasonal component.

## See also

- [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/holt-winters.md) — exponential-smoothing seasonal forecasting.
- [X-13ARIMA-SEATS](/view.html?p=notes/epistemica/inference/smoothing/x-13arima-seats.md) — the model-based official seasonal adjustment.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Cleveland, R. B., Cleveland, W. S., McRae, J. E., & Terpenning, I. (1990). STL: A seasonal-trend decomposition procedure based on loess. *Journal of Official Statistics*, 6(1), 3–73.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Time series decomposition](https://otexts.com/fpp3/stl.html).
