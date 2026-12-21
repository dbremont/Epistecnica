---
tags: [note, smoothing, image-processing]
order: 8
---

# Edge-Preserving Smoother

> **Edge-preserving smoothers** are the family of nonlinear smoothers that reduce noise while retaining sharp transitions, ruling out the blurring that linear low-pass smoothers impose on edges and peaks.

This is the family hub. The concrete methods live in their own notes:

| Concrete smoother | Principle | Preserves |
| --- | --- | --- |
| [Median Filter](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md) | Replace each value by the median of its window | Steps and impulsive-noise robust regions |
| [Weighted Median Filter](/view.html?p=notes/epistemica/inference/smoothing/weighted-median-filter.md) | Median weighted by distance or similarity | Edges with controllable local influence |
| [Bilateral Filter](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md) | Spatial Gaussian × range Gaussian | Edges while averaging similar nearby values |
| [Guided Filter](/view.html?p=notes/epistemica/inference/smoothing/guided-filter.md) | Local linear model from a guide | Edges; efficient edge-aware filtering |
| [Non-Local Means](/view.html?p=notes/epistemica/inference/smoothing/non-local-means.md) | Patch-similarity weighted average | Texture and repeating structure |
| [Anisotropic Diffusion](/view.html?p=notes/epistemica/inference/smoothing/anisotropic-diffusion.md) | Edge-aware PDE diffusion | Boundaries and coherent structures |
| [Morphological Smoothing](/view.html?p=notes/epistemica/inference/smoothing/morphological-smoothing.md) | Opening / closing with structuring elements | Regions of a given scale while removing small features |
| [Total-Variation Denoising](/view.html?p=notes/epistemica/inference/smoothing/total-variation-denoising.md) | Penalise total variation plus data fidelity | Piecewise-constant regions and sharp edges |

## Family scope and limits

- **Scope:** imaging, spatial data, and any signal with genuine discontinuities that must not be blurred.
- **Shared limits:** nonlinear methods can produce staircase artefacts, alter texture, and lack the closed-form bias analysis of linear smoothers; parameter choice (window, range scale, iteration count) matters strongly.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master and family-level QA.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.
- [Spline Smoother](/view.html?p=notes/epistemica/inference/smoothing/spline-smoother.md) — the global smooth alternative.
- [Penalized Smoother](/view.html?p=notes/epistemica/inference/smoothing/penalized-smoother.md) — the roughness-penalty family.

## References

- Perona, P., & Malik, J. (1990). Scale-space and edge detection using anisotropic diffusion. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 12(7), 629–639.
- Tomasi, C., & Manduchi, R. (1998). Bilateral filtering for gray and color images. *Proceedings of ICCV*, 839–846.
- Rudin, L. I., Osher, S., & Fatemi, E. (1992). Nonlinear total variation based noise removal algorithms. *Physica D*, 60(1–4), 259–268.
