---
order: 3
tags: [note, smoothing, filter, time-series, statistics]
---

# Cumulative Moving Average

> A cumulative moving average averages all observations up to time $t$. It gives a stable long-run level but becomes progressively less sensitive to recent change.

## Definition

$$
\operatorname{CMA}_t = \frac{1}{t}\sum_{i=1}^{t} x_i
= \operatorname{CMA}_{t-1} + \frac{x_t - \operatorname{CMA}_{t-1}}{t}.
$$

The recursive form updates the running mean in constant time per observation.

## Parameters

- **No window parameter** — the effective window grows with $t$; the adaptation rate decays as $1/t$.

## Scope and limits

- **Preserves:** a stable long-run level; streaming updates in constant time and memory.
- **Distorts:** recent level shifts, turning points, and non-stationary trends are absorbed slowly.
- **Limits:** increasingly insensitive to new observations; not a local smoother once the series is long.

## See also

- [Simple Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — the fixed-window alternative.
- [Exponential Moving Average](/view.html?p=notes/epistemica/inference/smoothing/exponential-moving-average.md) — the geometric-memory alternative with a tunable forgetting rate.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
