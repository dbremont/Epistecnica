---
order: 7
tags: [note, smoothing, kernel, estimation]
---

# Nadaraya–Watson Smoother

> The **Nadaraya–Watson smoother** estimates a smoothed value at each point as a kernel-weighted local average of nearby observations — a local constant fit with weights fixed by a kernel $K$ and a bandwidth $h$.

## Definition

$$
\hat f(x) = \sum_{i=1}^n w_i(x) y_i,
\qquad
w_i(x) = \frac{K\!\left(\frac{x - x_i}{h}\right)}{\sum_j K\!\left(\frac{x - x_j}{h}\right)}.
$$

The estimate is the local constant case of kernel smoothing: no slope is fitted within the window.

## Parameters

- **Kernel $K$** — any symmetric weighting function; the result is not very sensitive to its shape.
- **Bandwidth $h$** — the bias–variance trade-off; large $h$ oversmooths structure, small $h$ tracks noise.

## Scope and limits

- **Preserves:** non-parametric local level; linear in the data and simple to compute.
- **Distorts:** peaks and boundaries — the estimator is biased near boundaries and at extrema (it flattens peaks).
- **Limits:** O(n²) direct evaluation; no extrapolation beyond the data range; bandwidth selection is central.

## See also

- [Local Linear Regression](/view.html?p=notes/epistemica/inference/smoothing/local-linear-regression.md) — the bias-reducing local fit.
- [Kernel Method](/view.html?p=notes/epistemica/inference/computational/kernel-method.md) — kernels in estimation and learning.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Fan, J., & Gijbels, I. (1996). *Local Polynomial Modelling and Its Applications*. Chapman & Hall.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Kernel_smoother
