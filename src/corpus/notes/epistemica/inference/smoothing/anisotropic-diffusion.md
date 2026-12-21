---
tags: [note, smoothing, filter, pde]
order: 16
---

# Anisotropic Diffusion

> **Anisotropic diffusion** evolves a signal under a nonlinear diffusion equation whose conductance falls where the local gradient is large. Smoothing proceeds along homogeneous regions and is suppressed across edges.

The Perona–Malik form is

$$
\frac{\partial u}{\partial t}
= \nabla \cdot \bigl(g(\|\nabla u\|)\nabla u\bigr),
\qquad
g(s) = \exp\!\left(-\frac{s^2}{2\kappa^2}\right),
$$

iterated from the observations $u(\cdot,0)=x$ for a chosen time or number of steps.

## Parameters

- **Contrast scale $\kappa$** — gradients above this scale are treated as edges.
- **Step size / time** — how far diffusion runs.
- **Iterations** — explicit numerical time steps.

## Scope and limits

- **Preserves:** boundaries and coherent structures while smoothing within regions.
- **Distorts:** fine texture and low-contrast edges; can create staircase artefacts.
- **Limits:** nonlinear PDE with stability and parameter sensitivity; different conductance functions change edge behaviour.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Total-Variation Denoising](/view.html?p=notes/epistemica/inference/smoothing/total-variation-denoising.md) — a variational edge-preserving alternative.
- [Non-Local Means](/view.html?p=notes/epistemica/inference/smoothing/non-local-means.md) — patch-similarity smoothing.

## References

- Perona, P., & Malik, J. (1990). Scale-space and edge detection using anisotropic diffusion. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 12(7), 629–639.
- https://en.wikipedia.org/wiki/Anisotropic_diffusion
