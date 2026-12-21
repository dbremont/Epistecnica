---
tags: [note, smoothing, signal-processing]
order: 9
---

# Wavelet Denoising

> **Wavelet denoising** transforms a signal into wavelet coefficients, shrinks or thresholds the small coefficients attributed to noise, and reconstructs the signal — smoothing without assuming a fixed frequency band.

## Variants

| Method | Rule | Character |
| --- | --- | --- |
| Hard thresholding | Set coefficients with $|d| \le \lambda$ to zero | Sharp; can leave artefacts |
| Soft thresholding | Shrink all coefficients toward zero by $\lambda$ | Smoother reconstruction; bias on large coefficients |
| VisuShrink | Universal threshold $\lambda = \sigma\sqrt{2\log n}$ | Simple; may oversmooth |
| SureShrink | Threshold chosen by Stein's unbiased risk estimate | Adaptive to the signal |
| BayesShrink | Bayes-optimal threshold per sub-band | Adaptive level-wise thresholds |
| Translation-invariant denoising | Cycle-spinning over shifts, then average | Reduces shift-sensitivity artefacts |

## Scope and limits

- **Scope:** non-stationary signals with transients, peaks and multi-scale structure; image and signal denoising.
- **Choice of wavelet and level:** determines which scales are treated as noise; the decomposition level must be fixed beforehand.
- **Limits:** threshold selection is heuristic in practice, artefacts can appear near discontinuities, and results depend on wavelet regularity and boundary handling.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master.
- [Wavelet](/view.html?p=notes/epistemica/signal/wavelet.md) — the transform being thresholded.
- [Signal Processing](/view.html?p=notes/epistemica/signal/signal-processing.md) — the transform toolkit.
- [Filter](/view.html?p=notes/epistemica/inference/filter/filter.md) — the broader filter class, including wavelet filters.
- [Edge-Preserving Smoother](/view.html?p=notes/epistemica/inference/smoothing/edge-preserving-smoother.md) — nonlinear spatial smoothing.

## References

- Donoho, D. L., & Johnstone, I. M. (1994). Ideal spatial adaptation by wavelet shrinkage. *Biometrika*, 81(3), 425–455.
- https://en.wikipedia.org/wiki/Wavelet_denoising
