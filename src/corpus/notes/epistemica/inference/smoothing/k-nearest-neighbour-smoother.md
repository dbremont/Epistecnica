---
order: 11
tags: [note, smoothing, kernel, estimation]
---

# k-Nearest-Neighbour Smoother

> The **k-nearest-neighbour smoother** replaces each query value with the average of the $k$ nearest observations. The window adapts to local data density instead of a fixed bandwidth.

## Definition

Let $N_k(x)$ be the indices of the $k$ observations closest to $x$. Then

$$
\hat f(x) = \frac{1}{k}\sum_{i \in N_k(x)} y_i.
$$

## Parameters

- **Neighbour count $k$** — controls the smoothing scale; larger $k$ smooths more.
- **Distance metric** — Euclidean on the input index or covariate; ties need a tie-breaking rule.

## Scope and limits

- **Preserves:** adaptation to sparse and dense regions of the input space.
- **Distorts:** peaks and edges; the estimate is discontinuous in $x$ and can show jumps as membership changes.
- **Limits:** poor tail behaviour where neighbours are far apart; sensitive to $k$; no smoothness guarantee.

## See also

- [Nadaraya–Watson Smoother](/view.html?p=notes/epistemica/inference/smoothing/nadaraya-watson-smoother.md) — the fixed-bandwidth kernel alternative.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing catalog.
- [Kernel Method](/view.html?p=notes/epistemica/inference/computational/kernel-method.md) — kernels and neighbourhood methods in estimation.

## References

- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm
