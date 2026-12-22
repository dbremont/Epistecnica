---
order: 26
tags: [note, smoothing, time-series, filter]
---

# Christiano–Fitzgerald Filter

> The **Christiano–Fitzgerald filter** is an asymmetric finite-length approximation to an ideal band-pass filter that uses future observations to retain more endpoint values than symmetric band-pass filters.

## Definition

The filtered value is

$$
c_t = \sum_{k=-T}^{T} w_k^{(t)}\, y_{t-k},
$$

where the weights approximate the ideal band-pass filter on the chosen frequency band and may vary with $t$ so that the approximation stays close to the ideal filter near the sample endpoints.

## Parameters

- **Pass band** — minimum and maximum cycle periods.
- **Lead–lag truncation $T$** — set to the largest feasible value for the chosen band; asymmetric weights use future data.

## Scope and limits

- **Preserves:** business-cycle component with smaller endpoint bias than symmetric approximations.
- **Distorts:** it is non-causal because it uses future observations; approximation error remains at the endpoints.
- **Limits:** range of feasible truncation shrink for wide bands; results are sensitive to the chosen frequency band.

## See also

- [Baxter–King Filter](/view.html?p=notes/epistemica/inference/smoothing/baxter-king-filter.md) — the symmetric approximation.
- [Hamilton Filter](/view.html?p=notes/epistemica/inference/smoothing/hamilton-filter.md) — the causal regression alternative.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Christiano, L. J., & Fitzgerald, T. J. (2003). The band pass filter. *International Economic Review*, 44(2), 435–465.
