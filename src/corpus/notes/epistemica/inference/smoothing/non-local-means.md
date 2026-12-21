---
tags: [note, smoothing, filter, image-processing]
order: 15
---

# Non-Local Means

> **Non-local means** averages values whose surrounding patches look similar, whether or not they are close in space. It preserves repeating texture and structure by weighting on patch similarity rather than on distance alone.

For a patch $P_i$ around $i$ and a search window $S_i$,

$$
\hat x_i =
\frac{\sum_{j \in S_i}
  \exp\!\left(-\frac{\|P_i - P_j\|^2}{h^2}\right) x_j}
{\sum_{j \in S_i}
  \exp\!\left(-\frac{\|P_i - P_j\|^2}{h^2}\right)}.
$$

## Parameters

- **Patch size** — the local context compared between positions.
- **Search window** — how far to look for similar patches.
- **Filtering scale $h$** — tolerance for patch differences.

## Scope and limits

- **Preserves:** repeating texture, periodic structure, and coherent detail that local filters blur.
- **Distorts:** unique structure that has no similar patch elsewhere; can smooth across genuinely different regions if patches match accidentally.
- **Limits:** expensive relative to local filters; patch size, search window, and $h$ interact strongly.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Bilateral Filter](/view.html?p=notes/epistemica/inference/smoothing/bilateral-filter.md) — local similarity weighting without patches.
- [Anisotropic Diffusion](/view.html?p=notes/epistemica/inference/smoothing/anisotropic-diffusion.md) — a PDE-based edge-aware alternative.

## References

- Buades, A., Coll, B., & Morel, J.-M. (2005). A review of image denoising algorithms, with a new one. *Multiscale Modeling & Simulation*, 4(2), 490–530.
- https://en.wikipedia.org/wiki/Non-local_means
