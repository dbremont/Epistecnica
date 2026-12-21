---
order: 1
tags: [note, filter, smoothing, time-series, statistics]
---

# Moving Average

> A moving average replaces each value of a series with an average of a local window of values, trading temporal resolution for reduced variance. It is a linear smoother, a low-pass filter, and a descriptive summary — not, by itself, a model of the process that generated the series.

## Definition

Given a series $x_t$ and a window of length $m$, the **trailing simple moving average** is

$$
\operatorname{SMA}_t = \frac{1}{m}\sum_{i=0}^{m-1} x_{t-i}.
$$

The window slides forward one observation at a time, so every output is a local average of the most recent $m$ observations. A **centered** version uses observations on both sides of $t$:

$$
\operatorname{SMA}_t = \frac{1}{m}\sum_{i=-(m-1)/2}^{(m-1)/2} x_{t+i}
\qquad (m \text{ odd}).
$$

The centered form is useful for describing a series after the fact; the trailing form is the causal version available in real time.

## Variants

| Variant | Formula / weights | Character |
| --- | --- | --- |
| Simple moving average (SMA) | Equal weights $1/m$ on the last $m$ observations | Transparent, easy to compute, fixed window |
| Centered moving average | Equal weights symmetrically around $t$ | No phase lag, but uses future observations |
| Cumulative moving average (CMA) | Average of all observations up to $t$ | Smooth but increasingly insensitive to recent change |
| Weighted moving average (WMA) | Weights $w_i$ with $\sum_i w_i = 1$ | Lets recent observations count more |
| Exponential moving average (EMA) | $\operatorname{EMA}_t = \alpha x_t + (1-\alpha)\operatorname{EMA}_{t-1}$ | Recursive, infinite geometric memory, suited to streaming data |

For the EMA, $0 < \alpha \le 1$ is the smoothing factor; a common convention is $\alpha = 2/(m+1)$, which gives an effective window close to $m$. The EMA can be written as an infinite weighted sum with geometrically decaying weights, so older observations never disappear completely.

## Filter reading

The simple moving average is a **linear time-invariant filter**: it convolves the input with a boxcar kernel,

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

so it passes low frequencies and attenuates high frequencies, with zeros at $\omega = 2\pi k/m$. It is therefore a **low-pass filter**, but not an ideal one: the sidelobes let some higher-frequency variation through, and the window length fixes the trade-off between smoothing and resolution.

Three consequences follow:

- **Lag.** A trailing moving average has a group delay of about $(m-1)/2$ samples. A centered average has no phase lag when $m$ is odd, but it is non-causal.
- **Variance reduction.** For independent noise with variance $\sigma^2$, the output variance is $\sigma^2/m$. Adjacent outputs are correlated, so the effective number of independent observations is smaller than the raw count.
- **Endpoint effects.** A trailing average loses its first $m-1$ values; a centered average loses roughly $(m-1)/2$ values at each end. Padding, truncation, or reflection at the boundaries changes the estimate near the edges.

## Window choice and limits

The window length is the central modelling choice. A short window preserves turning points but leaves noise; a long window suppresses noise but blurs real change and increases lag. A window matched to a seasonal period can cancel that seasonality rather than reveal it, and a single fixed window is a poor description of a series whose dynamics change over time.

| Limit | Consequence |
| --- | --- |
| Arbitrary window | No universally optimal $m$; the result depends on the chosen scale |
| Lag | Trailing averages lag the underlying signal |
| Endpoint loss | The estimate is least reliable at the start and end of the record |
| Seasonality | A window aligned with the seasonal period can remove the seasonal signal |
| Non-stationarity | A fixed window cannot follow a changing trend or variance |
| Information loss | Smoothing removes variation, including possibly meaningful variation |
| Not a model | A moving average describes a series; it does not explain its dynamics |
| Non-causal centering | Centered averages cannot be used for real-time decisions |

A moving average cannot create information that was not observed. It redistributes the information in the series — suppressing some variation while preserving local level — and that redistribution is useful only relative to a task.

## Moving average filter versus moving-average model

The **moving average filter** is the smoothing operation described above. The **moving-average model**, usually written MA($q$), is a stochastic process for a series:

$$
x_t = \mu + \varepsilon_t + \theta_1\varepsilon_{t-1} + \cdots + \theta_q\varepsilon_{t-q},
$$

where $\varepsilon_t$ is white noise. The MA($q$) model describes dependence on past innovations; it is not a smoothing window, and fitting one is not the same as applying a moving average. The similar name is a recurring source of confusion.

## Uses

- Exploratory smoothing and trend estimation in time-series analysis
- Noise reduction in signal processing and sensor data
- Demand, sales, and inventory smoothing in operations
- Online smoothing with the EMA when data arrive as a stream
- Technical analysis, where short and long moving averages are compared
- Descriptive summaries of noisy measurements before modelling

## Related notes

- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the general account of selective transformation operators
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the broader smoothing family
- [Savitzky–Golay](/view.html?p=notes/epistemica/inference/smoothing/savitzky-golay.md) — local polynomial smoothing that preserves peak shape
- [Exponential Smoothing (ETS)](/view.html?p=notes/epistemica/inference/smoothing/exponential-smoothing-ets.md) — the recursive forecast model built from exponentially weighted components
- [Time Series](/view.html?p=notes/epistemica/inference/practice/time-series.md) — the object being smoothed
- [Forecast](/view.html?p=notes/epistemica/inference/forecast/forecast.md) — prediction as a distinct practice
- [Kalman Filter](/view.html?p=notes/epistemica/inference/filter/kalman-filter.md) and [Particle Filter](/view.html?p=notes/epistemica/inference/filter/particle-filter.md) — model-based state estimators
- [Autoregressive–Moving-Average Model](/view.html?p=notes/epistemica/inference/computational/autoregressivemoving-average-model.md) — the ARMA model, including its MA component
- [Stochastic Process](/view.html?p=notes/epistemica/inference/process/stochastic-process.md) — the MA($q$) process among other dependence structures

## References

- [Moving average](https://en.wikipedia.org/wiki/Moving_average). Wikipedia.
- [Moving-average model](https://en.wikipedia.org/wiki/Moving-average_model). Wikipedia.
- Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. [Moving averages](https://otexts.com/fpp3/moving-averages.html).
- Oppenheim, A. V., & Schafer, R. W. (2010). *Discrete-Time Signal Processing* (3rd ed.). Pearson.
