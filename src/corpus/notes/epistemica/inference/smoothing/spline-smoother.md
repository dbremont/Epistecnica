---
tags: [note, smoothing, estimation]
order: 5
---

# Spline Smoother

> **Spline smoothers** represent the smoothed function as a piecewise polynomial — a spline — with smoothness enforced by the basis, knot placement, and, optionally, a roughness penalty on the coefficients.

> The cubic smoothing spline is the variational case: among all functions with square-integrable second derivative, the minimiser of fidelity plus a second-derivative penalty is a natural cubic spline. Spline-basis methods make the same trade-off in a finite basis.

## Variants

| Method | Basis / penalty | Character |
| --- | --- | --- |
| Cubic smoothing spline | Natural cubic spline minimising $\sum_i (y_i - f(x_i))^2 + \lambda \int (f''(x))^2 dx$ | Smooth global fit; $\lambda$ sets the effective smoothness |
| B-spline regression | Least-squares fit on a B-spline basis | Compact smooth representation; knot placement matters |
| P-spline | B-spline basis with a difference penalty on coefficients | Scalable penalized spline; the penalty controls effective degrees of freedom |

## Scope and limits

- **Scope:** global non-parametric regression and smooth trend representation with an explicit smoothness control.
- **Choice of $\lambda$ and knots:** cross-validation, generalised cross-validation, information criteria, or a fixed basis size; P-splines trade basis size against penalty.
- **Limits:** sensitive to the penalty and tuning parameter; smoothing splines are global, so a sharp jump can distort the fit around it; splines extrapolate poorly beyond the sampled range.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master.
- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — Whittaker, HP, L1 trend filtering and ridge/Tikhonov; the smoothing spline is the spline special case of a penalized problem.
- [Kernel Smoother](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) — the local non-parametric alternative.
- [Economic Trend Filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) — HP, band-pass and other trend filters.
- [Coarse-Graining](/view.html?p=notes/epistemica/meta/theory/coarse-graining.md) — smoothing as a resolution-losing map.
- [Multivariate Adaptive Regression Splines (MARS)](/view.html?p=notes/epistemica/inference/computational/multivariate-adaptive-regression-splines-mars.md) — adaptive spline basis selection.

## References

- Green, P. J., & Silverman, B. W. (1994). *Nonparametric Regression and Generalized Linear Models*. Chapman & Hall.
- Eilers, P. H. C., & Marx, B. D. (1996). Flexible smoothing with B-splines and penalties. *Statistical Science*, 11(2), 89–121.
- https://en.wikipedia.org/wiki/Smoothing_spline
