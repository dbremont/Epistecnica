---
tags: [note, smoothing, filter, optimization]
order: 18
---

# Total-Variation Denoising

> **Total-variation (TV) denoising** estimates a piecewise-constant signal by minimising fidelity to the observations plus the total variation of the estimate. It preserves sharp jumps at the cost of staircase artefacts on smooth slopes.

The one-dimensional ROF problem is

$$
\hat x = \arg\min_u
\frac{1}{2}\sum_i (u_i - x_i)^2
+ \lambda \sum_i |u_{i+1} - u_i|.
$$

## Parameters

- **Regularization strength $\lambda$** — larger values remove more variation and produce flatter segments.
- **Solver / iterations** — primal-dual, Chambolle projection, or another convex solver; iteration count affects convergence.

## Scope and limits

- **Preserves:** sharp edges and piecewise-constant regions; suppresses oscillatory noise.
- **Distorts:** smooth ramps become staircases; fine texture and low-amplitude variation are flattened.
- **Limits:** convex but non-smooth; parameter and solver choice matter; not a linear smoother.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [L1 Trend Filtering](/view.html?p=notes/epistemica/inference/smoothing/l1-trend-filtering.md) — the slope-penalized counterpart.
- [Anisotropic Diffusion](/view.html?p=notes/epistemica/inference/smoothing/anisotropic-diffusion.md) — the PDE-based edge-aware alternative.
- [Total Variation Norm](/view.html?p=notes/epistemica/mathematical/norm/norm.md) — the norm behind the penalty.

## References

- Rudin, L. I., Osher, S., & Fatemi, E. (1992). Nonlinear total variation based noise removal algorithms. *Physica D*, 60(1–4), 259–268.
- Chambolle, A. (2004). An algorithm for total variation minimization and applications. *Journal of Mathematical Imaging and Vision*, 20, 89–97.
- https://en.wikipedia.org/wiki/Total_variation_denoising
