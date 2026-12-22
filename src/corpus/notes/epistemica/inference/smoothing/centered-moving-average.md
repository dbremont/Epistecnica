---
order: 2
tags: [note, smoothing, filter, time-series, statistics]
---

# Centered Moving Average

> A centered moving average averages a symmetric window of observations around each point. It removes phase lag at the cost of using future observations.

## Definition

For an odd window length $m$,

$$
\operatorname{CMA}_t = \frac{1}{m}\sum_{i=-(m-1)/2}^{(m-1)/2} x_{t+i}.
$$

An even window is usually handled by a $2\times m$ weighted average so that the estimate stays aligned with the observation index.

## Parameters

- **Window length $m$** — larger windows smooth more and blur genuine change.
- **Boundary rule** — roughly $(m-1)/2$ values are lost at each end unless the series is padded or reflected.

## Scope and limits

- **Preserves:** trend with no phase lag; useful for describing a series after the fact.
- **Distorts:** peaks and turning points; the symmetric window spans a change in level.
- **Limits:** non-causal — it cannot be used for real-time decisions; endpoint estimates are unreliable.

## See also

- [Simple Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — the causal trailing form.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
- Oppenheim, A. V., & Schafer, R. W. (2010). *Discrete-Time Signal Processing* (3rd ed.). Pearson.
