---
tags: [note, smoothing, estimation]
order: 20
---

# Whittaker Smoother

> The **Whittaker smoother** estimates a smooth sequence by penalising finite differences of the whole series. It is the penalized-smoother workhorse for trend extraction, missing values, and non-uniform spacing.

For a difference operator $D$ of order $d$ and penalty strength $\lambda$,

$$
\hat x = \arg\min_u \sum_i (u_i - x_i)^2 + \lambda \|D^d u\|^2
= (I + \lambda D^{\top}D)^{-1} x.
$$

The Hodrick–Prescott filter is the second-difference case.

## Parameters

- **Penalty order $d$** — first differences penalise slope variation; second differences penalise curvature; higher orders penalise higher derivatives.
- **Penalty strength $\lambda$** — larger values produce smoother sequences.
- **Missing values** — can be handled by weighting the fidelity term only where observations exist.

## Scope and limits

- **Preserves:** smooth global trends; handles irregular spacing and missing observations.
- **Distorts:** sharp turning points and discontinuities; endpoint observations are poorly determined.
- **Limits:** $\lambda$ and penalty order must be chosen; a global penalty can oversmooth local change.

## See also

- [Hodrick–Prescott Filter](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md) — the second-difference special case.
- [Cubic Smoothing Spline](/view.html?p=notes/epistemica/inference/smoothing/cubic-smoothing-spline.md) — the continuous variational counterpart.
- [P-Spline](/view.html?p=notes/epistemica/inference/smoothing/p-spline.md) — the penalized B-spline basis counterpart.
- [L1 Trend Filtering](/view.html?p=notes/epistemica/inference/smoothing/l1-trend-filtering.md) — the L1 slope-penalty alternative.

## References

- Whittaker, E. T. (1923). On a new method of graduation. *Proceedings of the Edinburgh Mathematical Society*, 41, 63–75.
- https://en.wikipedia.org/wiki/Whittaker%E2%80%93Henderson_method
