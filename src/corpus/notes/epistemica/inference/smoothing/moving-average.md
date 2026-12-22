---
order: 1
tags: [note, smoothing, filter, time-series, statistics]
---

# Simple Moving Average

> A simple moving average (SMA) replaces each value of a series with the equal-weight average of a local window of values, trading temporal resolution for reduced variance. It is a linear smoother and a low-pass filter whose window length fixes the smoothing scale.

## Definition

Given a series $x_t$ and a window of length $m$, the **trailing simple moving average** is

$$
\operatorname{SMA}_t = \frac{1}{m}\sum_{i=0}^{m-1} x_{t-i}.
$$

The window slides forward one observation at a time, so every output is a local average of the most recent $m$ observations. The symmetric two-sided form is the [centered moving average](/view.html?p=notes/epistemica/inference/smoothing/centered-moving-average.md).

## Parameters

- **Window length $m$** — the central smoothing choice; a short window preserves turning points but leaves noise, a long window suppresses noise but blurs real change.
- **Trailing vs centered** — the trailing form is causal and lags by about $(m-1)/2$ samples; the centered form has no phase lag but is non-causal.

## Filter reading

The simple moving average is a **linear time-invariant filter** that convolves the input with a boxcar kernel,

$$
h_i = \begin{cases}
1/m, & i = 0,\dots,m-1,\\
0, & \text{otherwise}.
\end{cases}
$$

Its frequency response is a discrete sinc,

$$
H(\omega) = \frac{1}{m}\frac{\sin(m\omega/2)}{\sin(\omega/2)}\,e^{-j\omega(m-1)/2},
$$

so it passes low frequencies and attenuates high frequencies, with zeros at $\omega = 2\pi k/m$.

## Scope and limits

- **Preserves:** local level; reduces independent noise variance to $\sigma^2/m$.
- **Distorts:** peaks and turning points; a window aligned with a seasonal period can cancel the seasonality rather than reveal it.
- **Limits:** lag, endpoint loss, arbitrary window choice, and no adaptivity to a changing trend or variance.

## See also

- [Centered Moving Average](/view.html?p=notes/epistemica/inference/smoothing/centered-moving-average.md) — the symmetric, non-causal variant.
- [Cumulative Moving Average](/view.html?p=notes/epistemica/inference/smoothing/cumulative-moving-average.md) — the infinite-history limit.
- [Weighted Moving Average](/view.html?p=notes/epistemica/inference/smoothing/weighted-moving-average.md) — unequal window weights.
- [Exponential Moving Average](/view.html?p=notes/epistemica/inference/smoothing/exponential-moving-average.md) — recursive geometric weights.
- [Savitzky–Golay](/view.html?p=notes/epistemica/inference/smoothing/savitzky-golay.md) — local polynomial smoothing that preserves peak shape.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the general account of selective transformation operators.

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
- Oppenheim, A. V., & Schafer, R. W. (2010). *Discrete-Time Signal Processing* (3rd ed.). Pearson.
