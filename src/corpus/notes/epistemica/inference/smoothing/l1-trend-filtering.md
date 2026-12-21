---
tags: [note, smoothing, estimation, optimization]
order: 28
---

# L1 Trend Filtering

> **L1 trend filtering** estimates a piecewise-linear trend by penalising the total variation of the slope. It is the L1 analogue of the Whittaker smoother: sharp turning points are preserved while the trend remains piecewise linear.

For a series $y_t$ and trend $x_t$,

$$
\hat x = \arg\min_x \frac{1}{2}\sum_t (y_t - x_t)^2
+ \lambda \sum_t |x_{t+1} - 2x_t + x_{t-1}|.
$$

## Parameters

- **Regularization strength $\lambda$** — larger values produce fewer slope changes and flatter segments.
- **Difference order** — first-order penalty yields piecewise-constant estimates; second-order yields piecewise-linear trends.

## Scope and limits

- **Preserves:** sharp turning points and piecewise-linear structure; useful for trend with abrupt changes.
- **Distorts:** smooth curvature becomes linear segments; strong penalties flatten genuine variation.
- **Limits:** convex but non-smooth optimization; solver and $\lambda$ choice matter; output is piecewise linear rather than smooth.

## See also

- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — the family hub.
- [Whittaker Smoother](/view.html?p=notes/epistemica/inference/smoothing/whittaker-smoother.md) — the L2 difference-penalty counterpart.
- [Total-Variation Denoising](/view.html?p=notes/epistemica/inference/smoothing/total-variation-denoising.md) — the first-order L1 penalty on the signal itself.

## References

- Kim, S.-J., Koh, K., & Boyd, S. (2009). l1 trend filtering. *SIAM Review*, 51(2), 339–360.
- https://en.wikipedia.org/wiki/L1_trend_filtering
