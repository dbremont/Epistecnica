---
order: 15
tags: [note, smoothing, exponential, forecasting, time-series]
---

# Damped Trend Smoothing

> **Damped trend smoothing** is Holt's linear trend with a damping parameter that shrinks the trend over the forecast horizon, so long-run forecasts level off instead of extrapolating a straight line indefinitely.

## Definition

$$
\ell_t = \alpha y_t + (1-\alpha)(\ell_{t-1} + \phi\, b_{t-1}),
$$
$$
b_t = \beta^*(\ell_t - \ell_{t-1}) + (1-\beta^*)\phi\, b_{t-1},
$$

with forecast

$$
\hat y_{t+h \mid t} = \ell_t + \left(\phi + \phi^2 + \cdots + \phi^h\right) b_t.
$$

## Parameters

- **Damping parameter $\phi \in (0,1)$** — $\phi = 1$ recovers [Holt linear trend](/view.html?p=notes/epistemica/inference/smoothing/holt-linear-trend.md); smaller values damp faster.
- **Level and trend smoothing $\alpha, \beta^*$** — as in Holt's method.

## Scope and limits

- **Preserves:** a local trend that fades toward a constant long-run level; empirically more stable than undamped extrapolation.
- **Distorts:** sustained future growth when $\phi < 1$; the damping is a modelling assumption, not an estimated trend ceiling.
- **Limits:** $\phi$ must be estimated; still no seasonal component.

## See also

- [Holt Linear Trend](/view.html?p=notes/epistemica/inference/smoothing/holt-linear-trend.md) — the undamped case.
- [Simple Exponential Smoothing](/view.html?p=notes/epistemica/inference/smoothing/simple-exponential-smoothing.md) — the level-only case.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Gardner, E. S., & McKenzie, E. (1985). Forecasting trends in time series. *Management Science*, 31(10), 1237–1246.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Damped trend methods](https://otexts.com/fpp3/holt.html).
