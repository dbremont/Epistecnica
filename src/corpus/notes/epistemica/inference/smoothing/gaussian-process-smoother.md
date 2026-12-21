---
tags: [note, smoothing, state-estimation, gaussian-process]
order: 25
---

# Gaussian Process Smoother

> A **Gaussian process (GP) smoother** places a Gaussian prior over functions and returns the posterior mean (and covariance) given the observations. In spatial statistics the posterior mean is called **kriging**; in time-series state estimation it is the Gaussian-process regression smoother.

For inputs $X$ and observations $y$, with kernel $k$ and noise variance $\sigma^2$,

$$
\mu_* = K_{*X}(K_{XX}+\sigma^2 I)^{-1} y,
\qquad
\Sigma_* = K_{**} - K_{*X}(K_{XX}+\sigma^2 I)^{-1}K_{X*}.
$$

## Parameters

- **Kernel / covariance function** — smoothness and length-scale assumptions.
- **Length-scale and variance** — amplitude and range of the prior.
- **Observation-noise variance** — how much the data are trusted.
- **Mean function** — prior trend or baseline.

## Scope and limits

- **Preserves:** smooth interpolation with native uncertainty bands; handles irregular sampling naturally.
- **Distorts:** the posterior is only as good as the kernel and noise assumptions; length-scale mismatch oversmooths or overfits.
- **Limits:** cubic cost in observations for exact inference; kernel choice and hyperparameter estimation matter.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Gaussian Process](/view.html?p=notes/epistemica/inference/process/gaussian-process.md) — the process model.
- [Kernel Smoother](/view.html?p=notes/epistemica/inference/smoothing/kernel-smoother.md) — the local kernel-weighted alternative.

## References

- Rasmussen, C. E., & Williams, C. K. I. (2006). *Gaussian Processes for Machine Learning*. MIT Press.
- https://en.wikipedia.org/wiki/Kriging
