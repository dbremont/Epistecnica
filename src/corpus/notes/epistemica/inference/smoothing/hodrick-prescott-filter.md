---
tags: [note, smoothing, estimation, time-series]
order: 27
---

# Hodrick–Prescott Filter

> The **Hodrick–Prescott (HP) filter** extracts a smooth trend from a time series by minimising squared deviations from the observations plus a penalty on the second differences of the trend. It is the second-difference Whittaker smoother.

For a series $y_t$ and trend $g_t$,

$$
\hat g = \arg\min_g \sum_t (y_t - g_t)^2 + \lambda \sum_t (g_{t+1} - 2g_t + g_{t-1})^2.
$$

The cyclical component is $y_t - \hat g_t$.

## Parameters

- **Penalty strength $\lambda$** — larger values give a smoother trend; common macro choices depend on observation frequency.
- **Sample endpoints** — the trend is least constrained at the ends.

## Scope and limits

- **Preserves:** smooth macroeconomic trend; simple linear-algebra implementation.
- **Distorts:** turning points and endpoints; can generate spurious cycles and is sensitive to data revisions.
- **Limits:** $\lambda$ is a modelling choice; the filter is two-sided and non-causal; endpoint bias is intrinsic.

## See also

- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — the family hub.
- [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) — the general difference-penalty formulation.
- [Economic Trend Filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) — HP alongside band-pass and decomposition filters.

## References

- Hodrick, R. J., & Prescott, E. C. (1997). Postwar U.S. business cycles: An empirical investigation. *Journal of Money, Credit and Banking*, 29(1), 1–16.
- Hamilton, J. D. (2018). Why you should never use the Hodrick–Prescott filter. *Review of Economics and Statistics*, 100(5), 831–843.
- https://en.wikipedia.org/wiki/Hodrick%E2%80%93Prescott_filter
