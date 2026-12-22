---
order: 25
tags: [note, smoothing, time-series, filter]
---

# Baxter–King Filter

> The **Baxter–King filter** extracts the business-cycle component of a time series with a symmetric finite moving-average approximation to an ideal band-pass filter. It isolates frequencies between a minimum and maximum period without future-data leakage beyond its fixed lead–lag span.

## Definition

For weights $w_k$ over lags $k = -K,\dots,K$,

$$
c_t = \sum_{k=-K}^{K} w_k\, y_{t-k},
$$

where the weights approximate the ideal band-pass transfer function on the chosen period band and satisfy the zero-sum constraints that remove trend components.

## Parameters

- **Minimum and maximum cycle periods** — define the pass band; the approximation feasibility constrains the maximum lead–lag length.
- **Truncation length $K$** — larger $K$ improves the approximation near the band edges.

## Scope and limits

- **Preserves:** business-cycle fluctuations in a stated frequency band; symmetric design removes phase shift.
- **Distorts:** endpoints and band edges — the approximation is finite, and observations at the ends are lost or truncated.
- **Limits:** fixed lead–lag span; sensitive to the chosen band; does not handle changing cycle lengths well.

## See also

- [Christiano–Fitzgerald Filter](/view.html?p=notes/epistemica/inference/smoothing/christiano-fitzgerald-filter.md) — the asymmetric endpoint-preserving variant.
- [Hamilton Filter](/view.html?p=notes/epistemica/inference/smoothing/hamilton-filter.md) — the regression-based alternative.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Baxter, M., & King, R. G. (1999). Measuring business cycles: Approximate band-pass filters for economic time series. *Review of Economics and Statistics*, 81(4), 575–593.
