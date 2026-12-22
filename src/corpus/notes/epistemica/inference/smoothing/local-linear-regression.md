---
order: 8
tags: [note, smoothing, kernel, estimation]
---

# Local Linear Regression

> **Local linear regression** fits a weighted straight line to the observations around each query point and returns its value at that point. It is a kernel smoother that reduces boundary bias while remaining linear in the data.

## Definition

At each query point $x$, solve

$$
\min_{\alpha,\beta} \sum_{i=1}^n K\!\left(\frac{x - x_i}{h}\right)\bigl(y_i - \alpha - \beta(x_i - x)\bigr)^2,
$$

and take $\hat f(x) = \hat\alpha$. The local slope $\hat\beta$ also gives an estimate of the derivative.

## Parameters

- **Kernel $K$** — symmetric weighting function.
- **Bandwidth $h$** — controls the bias–variance trade-off.

## Scope and limits

- **Preserves:** local level and slope; removes the first-order boundary bias of the [Nadaraya–Watson smoother](/view.html?p=notes/epistemica/inference/smoothing/nadaraya-watson-smoother.md).
- **Distorts:** curvature — a straight line underfits peaks and bends.
- **Limits:** efficient design matrices are needed to avoid O(n²) cost; bandwidth selection is central.

## See also

- [Local Polynomial Regression](/view.html?p=notes/epistemica/inference/smoothing/local-polynomial-regression.md) — the higher-degree extension.
- [Nadaraya–Watson Smoother](/view.html?p=notes/epistemica/inference/smoothing/nadaraya-watson-smoother.md) — the local constant case.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Fan, J., & Gijbels, I. (1996). *Local Polynomial Modelling and Its Applications*. Chapman & Hall.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Local_regression
