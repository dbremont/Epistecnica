---
order: 10
tags: [note, smoothing, kernel, estimation]
---

# LOESS / LOWESS

> **LOESS** (locally estimated scatterplot smoothing) fits a low-degree polynomial at each point with tricube weights over a nearest-neighbour span. **LOWESS** adds robustness iterations that down-weight outlying observations.

## Definition

At each query point, fit a weighted polynomial of degree one or two using weights that decay smoothly with distance inside a span of the nearest fraction $f$ of observations. LOWESS repeats the fit, weighting each observation by a function of its residual (bisquare weights) so outliers have little influence.

## Parameters

- **Span $f$** — fraction of observations in the local window; larger spans smooth more.
- **Degree** — usually 1 or 2; degree 2 reduces bias in curvature.
- **Robustness iterations** — LOWESS only; default about two passes are often enough.

## Scope and limits

- **Preserves:** flexible local trend; LOWESS resists outliers and heavy-tailed noise.
- **Distorts:** peaks and sharp features at large spans; may overshoot at data gaps.
- **Limits:** computationally heavier; span and degree are sensitive; no native uncertainty without extra approximation.

## See also

- [Local Polynomial Regression](/view.html?p=notes/epistemica/inference/smoothing/local-polynomial-regression.md) — the general local-polynomial family.
- [Moving Least Squares](/view.html?p=notes/epistemica/inference/smoothing/moving-least-squares.md) — the scattered-data formulation.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Cleveland, W. S. (1979). Robust locally weighted regression and smoothing scatterplots. *Journal of the American Statistical Association*, 74(368), 829–836.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Local_regression
