---
order: 19
tags: [note, smoothing, spline, estimation]
---

# B-Spline Regression

> **B-spline regression** fits a least-squares spline in a finite B-spline basis. The coefficients give a compact smooth representation; knot placement determines the model's flexibility.

## Definition

For a B-spline basis $B_1,\dots,B_K$ of degree $p$ with knots $t_1 \le \dots \le t_{K+p+1}$,

$$
\hat\beta = \arg\min_{\beta} \sum_{i=1}^n \left(y_i - \sum_{k=1}^K \beta_k B_k(x_i)\right)^2,
\qquad
\hat f(x) = \sum_{k=1}^K \hat\beta_k B_k(x).
$$

## Parameters

- **Degree $p$** — polynomial degree within each span; cubic is common.
- **Knot placement and count** — uniform, quantile-based or fixed; more knots means more flexibility and variance.

## Scope and limits

- **Preserves:** a compact smooth representation; local support of B-spline basis functions.
- **Distorts:** features smaller than the knot spacing; oscillation in sparse regions.
- **Limits:** knot placement matters and is a discrete model choice; unpenalized fits can overfit; extrapolation is poor.

## See also

- [P-Spline](/view.html?p=notes/epistemica/inference/smoothing/p-spline.md) — adds a difference penalty to control smoothness.
- [Cubic Smoothing Spline](/view.html?p=notes/epistemica/inference/smoothing/cubic-smoothing-spline.md) — the penalized spline with knots at the data.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- de Boor, C. (2001). *A Practical Guide to Splines* (rev. ed.). Springer.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Smoothing_spline
