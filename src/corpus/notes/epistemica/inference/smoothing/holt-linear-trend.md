---
order: 14
tags: [note, smoothing, exponential, forecasting, time-series]
---

# Holt Linear Trend

> **Holt's linear trend method** extends exponential smoothing with a trend component, so the level and slope are updated recursively. It tracks a local linear trend and extrapolates it.

## Definition

$$
\ell_t = \alpha y_t + (1-\alpha)(\ell_{t-1} + b_{t-1}),
$$
$$
b_t = \beta^*(\ell_t - \ell_{t-1}) + (1-\beta^*)b_{t-1},
$$

with forecast $\hat y_{t+h \mid t} = \ell_t + h\, b_t$.

## Parameters

- **Level smoothing $\alpha$** — weight on the current observation.
- **Trend smoothing $\beta^*$** — weight on the most recent slope change.

## Scope and limits

- **Preserves:** a smoothly updated local level and slope.
- **Distorts:** turning points — a linear trend overshoots when the slope changes sign and keeps extrapolating the old slope.
- **Limits:** no seasonality; unstable for long horizons; parameter estimation needs history.

## See also

- [Simple Exponential Smoothing](/view.html?p=notes/epistemica/inference/smoothing/simple-exponential-smoothing.md) — no trend component.
- [Damped Trend Smoothing](/view.html?p=notes/epistemica/inference/smoothing/damped-trend-smoothing.md) — damps the extrapolated slope.
- [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/holt-winters.md) — adds seasonality.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Holt, C. C. (1957). Forecasting seasonals and trends by exponentially weighted moving averages. *ONR Research Memorandum*, 52.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Holt's linear trend method](https://otexts.com/fpp3/holt.html).
