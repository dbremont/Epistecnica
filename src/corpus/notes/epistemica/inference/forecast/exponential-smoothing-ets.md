---
order: 1
tags: [note, forecast, time-series, forecasting]
---

# ETS (Error, Trend, Seasonal) State-Space Models

> **ETS** is the state-space framework for exponential smoothing: an observation equation with an error term and state equations for level, trend and seasonality. It turns exponential smoothing methods into likelihood-based models with prediction intervals.

## Definition

An ETS model is indexed by the error type (additive or multiplicative), the trend type (none, additive, additive damped, multiplicative, multiplicative damped) and the seasonal type (none, additive, multiplicative). For the state $x_t = (\ell_t, b_t, s_t, \dots)$,

$$
y_t = h(x_{t-1}) + k(x_{t-1})\,\varepsilon_t,
\qquad
x_t = f(x_{t-1}) + g(x_{t-1})\,\varepsilon_t,
$$

where $\varepsilon_t$ is the innovation and $h, f, g, k$ are determined by the model class. The point forecasts coincide with the corresponding exponential-smoothing recursion; the likelihood and predictive variance come from the state-space form.

## Parameters

- **Model class** — error, trend and seasonal components; model selection compares classes by information criterion.
- **Smoothing parameters** — level, trend, damping and seasonal weights, estimated by maximum likelihood.
- **Initial states** — initial level, trend and seasonal components.

## Scope and limits

- **Preserves:** a coherent probabilistic forecast with prediction intervals; likelihood-based parameter estimation and model selection.
- **Distorts:** flexible non-exponential dynamics; a misspecified trend or seasonal class produces biased forecasts.
- **Limits:** forecast model rather than only a smoother — it is distinct from the smoothing estimation family; multiplicative forms require positive data.

## See also

- [Simple Exponential Smoothing](/view.html?p=notes/epistemica/inference/smoothing/simple-exponential-smoothing.md), [Holt Linear Trend](/view.html?p=notes/epistemica/inference/smoothing/holt-linear-trend.md), [Damped Trend Smoothing](/view.html?p=notes/epistemica/inference/smoothing/damped-trend-smoothing.md), [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/holt-winters.md) — the point-forecast methods.
- [Forecast](/view.html?p=notes/epistemica/inference/forecast/forecast.md) — the forecast scope.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Hyndman, R. J., Koehler, A. B., Ord, J. K., & Snyder, R. D. (2008). *Forecasting with Exponential Smoothing: The State Space Approach*. Springer.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [ETS models](https://otexts.com/fpp3/ets.html).
- [Seasonal Exponential Smoothing (Holt-Winters) models](https://docs.aws.amazon.com/forecast/latest/dg/aws-forecast-recipe-ets.html).
