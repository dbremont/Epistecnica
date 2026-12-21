---
tags: [note, smoothing, filter, image-processing]
order: 12
---

# Weighted Median Filter

> The **weighted median filter** replaces each value by the weighted median of its window, with weights set by distance, similarity, or a guide. It keeps the robustness of the median while controlling which neighbours influence the result.

For non-negative weights $w_j$ over a window around $i$, the weighted median is the value $\hat x_i$ at which the cumulative weight reaches half the total:

$$
\sum_{j:\,x_j < \hat x_i} w_j \le \frac{1}{2}\sum_j w_j,
\qquad
\sum_{j:\,x_j \le \hat x_i} w_j \ge \frac{1}{2}\sum_j w_j.
$$

## Parameters

- **Window length** — support of the local estimate.
- **Weight rule** — spatial taper, value similarity, or guide-driven weights.
- **Tie rule** — average or choose one of the two central values when the cumulative weight lands exactly at half.

## Scope and limits

- **Preserves:** edges and impulses, with less detail loss than an unweighted median when weights favour similar values.
- **Distorts:** structure that the weight rule treats as noise; the result is still piecewise-constant in value.
- **Limits:** nonlinear; weight design and window size interact; no closed-form linear smoother interpretation.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Median Filter](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md) — the equal-weight case.
- [Bilateral Filter](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md) — similarity-weighted local average.

## References

- https://en.wikipedia.org/wiki/Weighted_median
- https://en.wikipedia.org/wiki/Median_filter
