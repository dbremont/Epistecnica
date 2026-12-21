---
tags: [note, smoothing, estimation]
order: 6
---

# Penalized Smoother

> **Penalized smoothers** estimate a smooth sequence or function by minimising fidelity to the observations plus a penalty on roughness — differences, slopes, or coefficient size. The penalty, rather than a spline basis, is the primary definition.

This is the family hub. The concrete penalized smoothers live in their own notes:

| Concrete smoother | Penalty | Character |
| --- | --- | --- |
| [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) | Difference penalty on the whole series | Handles missing values and non-uniform spacing; used for trend extraction |
| [Hodrick–Prescott Filter](/view.html?p=notes/epistemica/inference/smoothing/hodrick-prescott-filter.md) | Second-difference penalty on a time series | Standard macroeconomic trend filter; endpoint bias |
| [L1 Trend Filtering](/view.html?p=notes/epistemica/inference/smoothing/l1-trend-filtering.md) | Total-variation penalty on slopes | Piecewise-linear trend; preserves sharp turning points |
| [Ridge / Tikhonov Regularization](/view.html?p=notes/epistemica/inference/smoothing/ridge-tikhonov-regularization.md) | Shrinkage or derivative penalty in a regression | Linear smoother with a closed-form solution; shrinks genuine signal |

> The cubic smoothing spline and P-spline are penalized splines; they are filed under [Spline Smoother](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md).

## Family scope and limits

- **Scope:** global trend extraction, non-parametric regression, and smoothing with an explicit penalty strength.
- **Shared limits:** sensitive to the penalty and tuning parameter; endpoint observations are poorly determined; strong penalties oversmooth genuine change; ridge/Tikhonov shrinks signal as well as noise.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master and family-level QA.
- [Spline Smoother](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) — cubic smoothing spline, B-spline regression and P-spline.
- [Economic Trend Filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) — HP, band-pass and other trend filters.
- [Kernel Smoother](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) — the local non-parametric alternative.
- [Coarse-Graining](/view.html?p=notes/epistemica/meta/theory/coarse-graining.md) — smoothing as a resolution-losing map.

## References

- Whittaker, E. T. (1923). On a new method of graduation. *Proceedings of the Edinburgh Mathematical Society*, 41, 63–75.
- Kim, S.-J., Koh, K., & Boyd, S. (2009). l1 trend filtering. *SIAM Review*, 51(2), 339–360.
- Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. *Technometrics*, 12(1), 55–67.
