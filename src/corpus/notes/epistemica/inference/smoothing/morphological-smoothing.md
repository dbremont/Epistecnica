---
tags: [note, smoothing, filter, morphology]
order: 17
---

# Morphological Smoothing

> **Morphological smoothing** applies opening and closing with a structuring element. In one dimension, opening removes narrow peaks and closing fills narrow troughs; alternating them removes structures below the scale of the element while leaving larger regions intact.

For a structuring element $B$, the opening is $(x \ominus B) \oplus B$ (erosion then dilation) and the closing is $(x \oplus B) \ominus B$ (dilation then erosion).

## Parameters

- **Structuring element $B$** — its width and shape set the scale of removed features.
- **Operation** — open, close, or a sequence (open–close / close–open).

## Scope and limits

- **Preserves:** large regions and step-like boundaries; suppresses small peaks or troughs.
- **Distorts:** features comparable to the structuring element; shape-dependent removal can erase genuine small structure.
- **Limits:** not a local average; order of operations matters; for images the structuring element shape becomes a strong design choice.

## See also

- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — the family hub.
- [Median Filter](/view.html?p=notes/epistemica/inference/smoothing/median-filter.md) — a rank-based smoother at a similar scale.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter catalog.

## References

- Soille, P. (2003). *Morphological Image Analysis: Principles and Applications* (2nd ed.). Springer.
- https://en.wikipedia.org/wiki/Mathematical_morphology
