---
order: 18
tags: [note, smoothing, spline, estimation]
---

# P-Spline

> A **P-spline** (penalized spline) represents a smooth function in a B-spline basis and controls smoothness with a difference penalty on adjacent coefficients. It scales to large data sets because the penalty replaces knot selection.

## Definition

With B-spline basis $B_1,\dots,B_K$ and coefficients $\beta$, the estimate is

$$
\hat f(x) = \sum_{k=1}^K \hat\beta_k B_k(x),
\qquad
\hat\beta = \arg\min_{\beta}
\|y - B\beta\|^2 + \lambda \|D^d \beta\|^2,
$$

where $D^d$ is a finite-difference penalty of order $d$ on adjacent coefficients.

## Parameters

- **Basis size $K$** — usually generous; the penalty, not knot placement, controls smoothness.
- **Penalty order $d$** — often two (second differences).
- **Penalty strength $\lambda$** — sets the effective degrees of freedom.

## Scope and limits

- **Preserves:** flexible smooth fits that scale well; convenient for unevenly spaced data and interaction surfaces.
- **Distorts:** sharp discontinuities; the penalty smooths across jumps.
- **Limits:** basis range, penalty order and $\lambda$ must be chosen; extrapolation beyond the basis boundary is unreliable.

## See also

- [Cubic Smoothing Spline](/view.html?p=notes/epistemica/inference/smoothing/cubic-smoothing-spline.md) — the variational spline.
- [B-Spline Regression](/view.html?p=notes/epistemica/inference/smoothing/b-spline-regression.md) — the unpenalized basis fit.
- [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) — the difference penalty without a basis.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.

## References

- Eilers, P. H. C., & Marx, B. D. (1996). Flexible smoothing with B-splines and penalties. *Statistical Science*, 11(2), 89–121.
- Green, P. J., & Silverman, B. W. (1994). *Nonparametric Regression and Generalized Linear Models*. Chapman & Hall.
