---
tags: [note, smoothing, filter, image-processing]
order: 11
---

# Median Filter

> The **median filter** replaces each value by the median of the values in a window around it. It is a nonlinear, edge-preserving smoother: isolated impulses are removed while steps between regions survive.

For a window $W_i$ of odd length $m$ centred at $i$, the output is

$$
\hat x_i = \operatorname{median}\{x_j : j \in W_i\}.
$$

## Parameters

- **Window length $m$** — odd; larger windows remove wider impulses but erase finer structure.
- **Boundary rule** — the window is truncated at the ends unless the series is padded.

## Scope and limits

- **Preserves:** step edges and piecewise-constant regions; robust to impulsive outliers.
- **Distorts:** fine detail and narrow peaks; output is drawn from observed values, so it is not a continuous estimate.
- **Limits:** nonlinear, so it has no linear frequency response; large windows produce staircase artefacts.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Weighted Median Filter](/view.html?p=notes/epistemica/inference/smoothing/weighted-median-filter.md) — distance- or similarity-weighted variant.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master.

## References

- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
- https://en.wikipedia.org/wiki/Median_filter
