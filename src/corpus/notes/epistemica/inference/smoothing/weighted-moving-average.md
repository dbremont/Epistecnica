---
order: 4
tags: [note, smoothing, filter, time-series, statistics]
---

# Weighted Moving Average

> A weighted moving average replaces each value with a weighted average of a window of observations, letting recent or central values count more.

## Definition

For non-negative weights $w_i$ with $\sum_i w_i = 1$,

$$
\operatorname{WMA}_t = \sum_{i=0}^{m-1} w_i\, x_{t-i}.
$$

A common choice is a linear decay $w_i = (m - i)/\sum_{j=0}^{m-1}(m-j)$, which gives more weight to the newest observations while staying linear in the data.

## Parameters

- **Weights $w_i$** — the shape of the window; a symmetric bell-shaped weighting removes phase lag at the cost of using future values.
- **Window length $m$** — fixes the memory and the smoothing scale.

## Scope and limits

- **Preserves:** a controlled local weighting of observations; linear and easy to compute.
- **Distorts:** any trend or peak whose scale is comparable to the window.
- **Limits:** weights are arbitrary and must be justified; a trailing weighted window still lags; symmetric weights are non-causal.

## See also

- [Simple Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — the equal-weight special case.
- [Exponential Moving Average](/view.html?p=notes/epistemica/inference/smoothing/exponential-moving-average.md) — infinite geometric weights.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
- Oppenheim, A. V., & Schafer, R. W. (2010). *Discrete-Time Signal Processing* (3rd ed.). Pearson.
