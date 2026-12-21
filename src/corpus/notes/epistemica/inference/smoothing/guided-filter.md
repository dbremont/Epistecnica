---
tags: [note, smoothing, filter, image-processing]
order: 14
---

# Guided Filter

> The **guided filter** models the output as a local linear function of a guide signal or image: $\hat x_i = a_k x_i + b_k$ inside each local window $k$. The coefficients are chosen by least squares, so the filter is edge-aware and linear in the guide for fixed coefficients.

For a self-guided 1-D series, with window mean $\mu_k$, variance $\sigma_k^2$, and regularization $\varepsilon$,

$$
a_k = \frac{\sigma_k^2}{\sigma_k^2 + \varepsilon},
\qquad
b_k = (1-a_k)\mu_k,
$$

and the output is the window average of $a_k x_i + b_k$.

## Parameters

- **Window radius** — support of the local linear model.
- **Regularization $\varepsilon$** — how strongly the filter falls back to a local average; larger values smooth more.
- **Guide** — the series itself, or an external reference signal.

## Scope and limits

- **Preserves:** edges in the guide; computes in $O(n)$ with box filters.
- **Distorts:** structure not present in the guide; can create halos when the guide and target disagree.
- **Limits:** requires a suitable guide; regularization and window size control the edge threshold.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Bilateral Filter](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md) — the local weighted-average alternative.
- [Local Linear (LOESS-like)](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) — the non-edge-aware local-linear fit.

## References

- He, K., Sun, J., & Tang, X. (2013). Guided image filtering. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 35(6), 1397–1409.
- https://en.wikipedia.org/wiki/Guided_filter
