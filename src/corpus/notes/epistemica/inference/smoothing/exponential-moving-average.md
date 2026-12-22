---
order: 5
tags: [note, smoothing, filter, time-series, statistics]
---

# Exponential Moving Average

> An exponential moving average (EMA) is a recursive average with geometrically decaying weights, suited to streaming data and online smoothing.

## Definition

$$
\operatorname{EMA}_t = \alpha x_t + (1 - \alpha)\operatorname{EMA}_{t-1},
\qquad 0 < \alpha \le 1.
$$

Equivalently,

$$
\operatorname{EMA}_t = \alpha \sum_{k=0}^{\infty} (1-\alpha)^k x_{t-k},
$$

so older observations never disappear completely. A common convention is $\alpha = 2/(m+1)$, which gives an effective window close to $m$.

## Parameters

- **Smoothing factor $\alpha$** — larger values track recent change and lag less but smooth less; smaller values smooth more with more lag.
- **Initial value** — the recursion needs a seed, usually the first observation or a short warm-up mean.

## Scope and limits

- **Preserves:** a smooth causal level; constant memory and time per observation.
- **Distorts:** peaks and sharp turns; the geometric tail imposes a fixed lag–smoothing trade-off.
- **Limits:** single-parameter control; non-uniform spacing is not handled natively.

## See also

- [Simple Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — finite equal-weight window.
- [Simple Exponential Smoothing](/view.html?p=notes/epistemica/inference/smoothing/simple-exponential-smoothing.md) — the forecasting form of the same level recursion.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
- Oppenheim, A. V., & Schafer, R. W. (2010). *Discrete-Time Signal Processing* (3rd ed.). Pearson.
