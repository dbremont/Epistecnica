---
tags: [note, smoothing, filter, image-processing]
order: 13
---

# Bilateral Filter

> The **bilateral filter** is a local weighted average whose weights multiply a spatial kernel by a range kernel. Nearby values that are similar are averaged; nearby values across a large jump receive little weight, so edges are preserved.

For a window around $i$,

$$
\hat x_i =
\frac{\sum_j
  \exp\!\left(-\frac{(j-i)^2}{2\sigma_s^2}\right)
  \exp\!\left(-\frac{(x_j-x_i)^2}{2\sigma_r^2}\right) x_j}
{\sum_j
  \exp\!\left(-\frac{(j-i)^2}{2\sigma_s^2}\right)
  \exp\!\left(-\frac{(x_j-x_i)^2}{2\sigma_r^2}\right)}.
$$

## Parameters

- **Spatial scale $\sigma_s$** — how far the window reaches.
- **Range scale $\sigma_r$** — how different a value may be and still count as similar.

## Scope and limits

- **Preserves:** step edges and piecewise-smooth regions while reducing noise within them.
- **Distorts:** fine texture; can produce gradient reversal near strong edges.
- **Limits:** nonlinear and data-dependent; cost grows with window size; sensitive to both scales.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Guided Filter](/view.html?p=notes/epistemica/inference/smoothing/guided-filter.md) — a local-linear edge-aware alternative.
- [Median Filter](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md) — the order-statistic alternative.

## References

- Tomasi, C., & Manduchi, R. (1998). Bilateral filtering for gray and color images. *Proceedings of ICCV*, 839–846.
- Paris, S., Kornprobst, P., Tumblin, J., & Durand, F. (2009). Bilateral filtering: Theory and applications. *Foundations and Trends in Computer Graphics and Vision*, 4(1), 1–73.
- https://en.wikipedia.org/wiki/Bilateral_filter
