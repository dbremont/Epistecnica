---
order: 9
tags: [note, smoothing, kernel, estimation]
---

# Local Polynomial Regression

> **Local polynomial regression** fits a weighted polynomial of degree $p$ to the observations around each query point and returns the fitted value there. Higher degrees preserve curvature and peaks better than a local constant or local line, at the cost of variance.

## Definition

At each query point $x$, solve

$$
\min_{\beta_0,\dots,\beta_p}
\sum_{i=1}^n K\!\left(\frac{x - x_i}{h}\right)
\left(y_i - \sum_{j=0}^{p}\beta_j (x_i - x)^j\right)^2,
$$

and take $\hat f(x) = \hat\beta_0$.

## Parameters

- **Degree $p$** — $p=0$ is [Nadaraya–Watson](/view.html?p=notes/epistemica/inference/smoothing/nadaraya-watson-smoother.md), $p=1$ is [local linear regression](/view.html?p=notes/epistemica/inference/smoothing/local-linear-regression.md); $p=2$ captures curvature, higher degrees are rarely needed.
- **Kernel $K$** and **bandwidth $h$** — standard kernel smoothing choices.

## Scope and limits

- **Preserves:** curvature and peak shape better than lower degrees; reduces boundary bias.
- **Distorts:** noise — variance grows with degree, especially at boundaries and in sparse regions.
- **Limits:** higher variance and cost; degree and bandwidth are sensitive choices; monotonicity is not guaranteed.

## See also

- [Local Linear Regression](/view.html?p=notes/epistemica/inference/smoothing/local-linear-regression.md) — the degree-one case.
- [LOESS / LOWESS](/view.html?p=notes/epistemica/inference/smoothing/loess-lowess.md) — a robust local-polynomial procedure built on tricube weights.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Fan, J., & Gijbels, I. (1996). *Local Polynomial Modelling and Its Applications*. Chapman & Hall.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Local_regression
