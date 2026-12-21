---
tags: [note, smoothing, estimation, regularization]
order: 29
---

# Ridge / Tikhonov Regularization

> **Ridge (Tikhonov) regularization** adds a quadratic penalty on coefficient size or derivatives to a least-squares problem. As a smoother it is a linear estimator with a closed-form solution that shrinks variation toward a prior or baseline.

For a design matrix $X$, response $y$, and penalty matrix $\Gamma$,

$$
\hat \beta = \arg\min_\beta \|y - X\beta\|^2 + \lambda \|\Gamma \beta\|^2
= (X^\top X + \lambda \Gamma^\top \Gamma)^{-1} X^\top y.
$$

## Parameters

- **Penalty strength $\lambda$** — larger values shrink coefficients more strongly.
- **Penalty matrix $\Gamma$** — identity for ridge; a derivative operator for smoothness-penalized Tikhonov regularization.
- **Basis / design matrix** — what the coefficients multiply.

## Scope and limits

- **Preserves:** stable closed-form linear smoothing; can encode smoothness through a derivative penalty.
- **Distorts:** shrinks genuine signal along with noise; biased by construction.
- **Limits:** $\lambda$ must be chosen; the penalty matrix defines what “roughness” means; not edge-preserving.

## See also

- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — the family hub.
- [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) — a difference-penalty linear smoother.
- [Regularization](/view.html?p=notes/epistemica/inference/regularization.md) — the broader estimation context.

## References

- Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. *Technometrics*, 12(1), 55–67.
- https://en.wikipedia.org/wiki/Ridge_regression
- https://en.wikipedia.org/wiki/Tikhonov_regularization
