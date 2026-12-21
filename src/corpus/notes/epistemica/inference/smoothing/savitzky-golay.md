---
tags: [note, smoothing, filter, technique]
order: 2
---

# Savitzky–Golay (S–G) Filter

> A local polynomial smoother: each point is replaced by the value at the centre of a low-degree polynomial fitted by least squares to a window around it.

It is a smoothing technique in the [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) family, and a filter in the [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) catalog: unlike a moving average, the local polynomial fit preserves peak heights and widths better while still attenuating short-scale noise.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the estimator family.
- [Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — the simpler local-average smoother.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader class of selective transformation operators.
- [Signal Processing](/view.html?p=notes/epistemica/signal/signal-processing.md) — the signal-processing context of the filter.

## References

- https://en.wikipedia.org/wiki/Savitzky%E2%80%93Golay_filter
