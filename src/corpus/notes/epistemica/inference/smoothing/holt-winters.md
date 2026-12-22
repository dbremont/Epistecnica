---
order: 16
tags: [note, smoothing, exponential, forecasting, time-series]
---

# Holt–Winters

> **Holt–Winters** (exponential smoothing with seasonality) adds seasonal components to level and trend, updating all three recursively. It tracks series that carry both a trend and a repeating seasonal pattern.

## Definition

For an additive seasonal component with period $m$:

$$
\ell_t = \alpha (y_t - s_{t-m}) + (1-\alpha)(\ell_{t-1} + b_{t-1}),
$$
$$
b_t = \beta^*(\ell_t - \ell_{t-1}) + (1-\beta^*)b_{t-1},
$$
$$
s_t = \gamma (y_t - \ell_{t-1} - b_{t-1}) + (1-\gamma)s_{t-m},
$$

with forecast $\hat y_{t+h \mid t} = \ell_t + h\,b_t + s_{t+h-m}$. A multiplicative form replaces the seasonal adjustment with a ratio.

## Parameters

- **Smoothing parameters $\alpha, \beta^*, \gamma$** — level, trend and seasonal updates.
- **Period $m$** — length of the seasonal cycle.
- **Seasonal form** — additive or multiplicative, chosen to match the data.

## Scope and limits

- **Preserves:** level, trend and repeating seasonality; forecasts stay interpretable as components.
- **Distorts:** changing seasonality (the seasonal shape is fixed by history); trend extrapolation overshoots at turns.
- **Limits:** needs at least two full seasonal cycles; parameter estimation and seasonality form are modelling choices.

## See also

- [Holt Linear Trend](/view.html?p=notes/epistemica/inference/smoothing/holt-linear-trend.md) — the non-seasonal trend method.
- [STL Decomposition](/view.html?p=notes/epistemica/inference/smoothing/stl-decomposition.md) — a flexible non-parametric seasonal decomposition.
- [ETS](/view.html?p=notes/epistemica/inference/forecast/exponential-smoothing-ets.md) — the state-space model family.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. *Management Science*, 6(3), 324–342.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Holt-Winters' methods](https://otexts.com/fpp3/holt-winters.html).
