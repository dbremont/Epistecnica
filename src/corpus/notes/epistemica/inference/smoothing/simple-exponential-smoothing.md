---
order: 13
tags: [note, smoothing, exponential, forecasting, time-series]
---

# Simple Exponential Smoothing

> **Simple exponential smoothing (SES)** estimates a local level by a recursive exponentially weighted average of the observations. It is the forecast-oriented counterpart of the exponential moving average and has no trend or seasonal component.

## Definition

$$
\hat y_{t+1 \mid t} = \ell_t = \alpha y_t + (1-\alpha)\ell_{t-1},
\qquad 0 \le \alpha \le 1,
$$

with forecast $\hat y_{t+h \mid t} = \ell_t$ for every horizon $h$.

## Parameters

- **Smoothing parameter $\alpha$** — larger values react faster to recent change and produce more variable forecasts.
- **Initial level $\ell_0$** — usually estimated by minimising the sum of squared one-step errors.

## Scope and limits

- **Preserves:** a stable online level estimate; simple and interpretable.
- **Distorts:** trends and seasonality are ignored and show up as persistent forecast error.
- **Limits:** no trend or seasonal component; forecasts are flat; uncertainty requires a state-space formulation.

## See also

- [Exponential Moving Average](/view.html?p=notes/epistemica/inference/smoothing/exponential-moving-average.md) — the filter formulation.
- [Holt Linear Trend](/view.html?p=notes/epistemica/inference/smoothing/holt-linear-trend.md) — adds a trend component.
- [Holt–Winters](/view.html?p=notes/epistemica/inference/smoothing/holt-winters.md) — adds seasonality.
- [ETS](/view.html?p=notes/epistemica/inference/forecast/exponential-smoothing-ets.md) — the state-space model family.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Simple exponential smoothing](https://otexts.com/fpp3/ses.html).
- Brown, R. G. (1959). *Statistical Forecasting for Inventory Control*. McGraw-Hill.
