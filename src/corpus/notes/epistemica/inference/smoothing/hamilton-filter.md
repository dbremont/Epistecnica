---
order: 27
tags: [note, smoothing, time-series, filter]
---

# Hamilton Filter

> The **Hamilton filter** regresses a time series on its recent lags and a constant and takes the regression residual as the cyclical component. It avoids future-data leakage by construction and is a transparent alternative to two-sided trend filters.

## Definition

For a series $y_t$ and lag length $p+1$, estimate

$$
y_{t+4} = \beta_0 + \beta_1 y_t + \beta_2 y_{t-1} + \cdots + \beta_{p+1} y_{t-p} + v_{t+4},
$$

and define the cycle as $\hat v_{t+4} = y_{t+4} - \hat y_{t+4}$. The trend is the regression prediction; the residual is stationary by construction.

## Parameters

- **Lag length $p$** — typically four quarters or twelve months of lags; the lead of $h=4$ is typical for quarterly data.
- **Forecast horizon $h$** — the series is regressed on information available $h$ periods earlier.

## Scope and limits

- **Preserves:** no future-data leakage; simple ordinary-least-squares implementation; explicit trend and cycle.
- **Distorts:** the cycle is a regression residual, so it inherits lag and model choice; structural breaks in the regression coefficients distort it.
- **Limits:** sensitive to lag length and sample change; not a non-parametric trend estimate.

## See also

- [Hodrick–Prescott Filter](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md) — the two-sided penalized trend alternative.
- [Baxter–King Filter](/view.html?p=notes/epistemica/inference/smoothing/baxter-king-filter.md) — the band-pass alternative.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Hamilton, J. D. (2018). Why you should never use the Hodrick–Prescott filter. *Review of Economics and Statistics*, 100(5), 831–843.
