---
order: 17
tags: [note, smoothing, spline, estimation]
---

# Cubic Smoothing Spline

> The **cubic smoothing spline** is the minimiser of squared fidelity plus an integrated squared second-derivative penalty over all twice-differentiable functions. Among all such functions the minimiser is a natural cubic spline at the observations.

## Definition

$$
\hat f = \arg\min_{f} \sum_{i=1}^n \bigl(y_i - f(x_i)\bigr)^2
+ \lambda \int \bigl(f''(x)\bigr)^2\,dx.
$$

The solution is a natural cubic spline with knots at the observation points; $\lambda$ sets the effective smoothness, from interpolation ($\lambda \to 0$) to a straight line ($\lambda \to \infty$).

## Parameters

- **Smoothing parameter $\lambda$** — chosen by cross-validation, generalised cross-validation, or information criteria.
- **Knot placement** — at every unique observation for the variational solution.

## Scope and limits

- **Preserves:** a smooth global fit with a closed-form linear smoother representation.
- **Distorts:** sharp jumps and local features — the global penalty spreads distortion around discontinuities.
- **Limits:** requires all observations; endpoint behaviour and extrapolation are poor; cost grows with $n$.

## See also

- [P-Spline](/view.html?p=notes/epistemica/inference/smoothing/p-spline.md) — the finite-basis penalized spline.
- [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) — the discrete difference-penalty analogue.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Green, P. J., & Silverman, B. W. (1994). *Nonparametric Regression and Generalized Linear Models*. Chapman & Hall.
- Wahba, G. (1990). *Spline Models for Observational Data*. SIAM.
- https://en.wikipedia.org/wiki/Smoothing_spline
