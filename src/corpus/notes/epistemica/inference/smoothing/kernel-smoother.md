---
tags: [note, smoothing, estimation]
order: 4
---

# Kernel Smoother

> A **kernel smoother** estimates a smoothed value at each point as a weighted local average of nearby observations, with weights fixed by a kernel $K$ and a bandwidth $h$.

$$\hat f(x) = \sum_{i=1}^n w_i(x) y_i, \qquad w_i(x) = \frac{K\!\left(\frac{x - x_i}{h}\right)}{\sum_j K\!\left(\frac{x - x_j}{h}\right)}.$$

## Variants

| Variant | Local fit | Character |
| --- | --- | --- |
| Nadaraya–Watson | Local constant | Simplest kernel smoother; biased near boundaries and peaks |
| Local linear regression | Weighted linear fit at each point | Reduces boundary bias; still linear in the data |
| Local polynomial | Weighted polynomial fit | Preserves curvature and peaks better at higher degree |
| LOESS / LOWESS | Local polynomial with tricube weights and robustness iterations | Flexible trend smoother; LOWESS adds outlier down-weighting |
| k-nearest-neighbour | Equal weights on the $k$ closest points | Adapts the window to local density; discontinuous in $x$ |

## Scope and limits

- **Scope:** non-parametric trend and signal estimation; kernel density estimation is the analogous operation on a distribution rather than a conditional mean.
- **Bandwidth:** the bias–variance trade-off — large $h$ is smooth but oversmooths structure; small $h$ tracks noise.
- **Limits:** boundary bias (except local linear/polynomial), O(n²) cost for direct evaluation, and no extrapolation beyond the data range.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master.
- [Moving Average](/view.html?p=notes/epistemica/inference/smoothing/moving-average.md) — the equal-weight local-average case.
- [Savitzky–Golay](/view.html?p=notes/epistemica/inference/smoothing/savitzky-golay.md) — local polynomial smoothing on a uniform window.
- [Spline Smoother](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) — the global spline counterpart.
- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — the global roughness-penalty counterpart.
- [Kernel Method](/view.html?p=notes/epistemica/inference/computational/kernel-method.md) — kernels in estimation and learning.
- [Visualization](/view.html?p=notes/epistemica/inference/visualization.md) — kernel density estimation for distributions.

## References

- Fan, J., & Gijbels, I. (1996). *Local Polynomial Modelling and Its Applications*. Chapman & Hall.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Kernel_smoother
- https://en.wikipedia.org/wiki/Local_regression
