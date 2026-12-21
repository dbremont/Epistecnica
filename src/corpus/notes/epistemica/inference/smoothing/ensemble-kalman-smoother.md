---
tags: [note, smoothing, state-estimation, kalman]
order: 22
---

# Ensemble Kalman Smoother

> The **ensemble Kalman smoother** approximates the Bayesian smoothing distribution with a Monte Carlo ensemble of model states. Forecast and analysis steps update the ensemble by Kalman-style covariances estimated from the ensemble itself; a backward pass over the stored ensembles produces the smoothed trajectory.

## Parameters

- **Ensemble size** — number of state realisations; larger ensembles reduce sampling error.
- **Forward model and observation operator** — possibly nonlinear and high-dimensional.
- **Inflation / localisation** — controls ensemble collapse and spurious long-range correlations.
- **Smoothing lag or window** — how much of the stored history is revised.

## Scope and limits

- **Preserves:** high-dimensional nonlinear state estimation without tangent-linear models; uncertainty bands from the ensemble spread.
- **Distorts:** finite ensembles introduce sampling error; small ensembles collapse or develop spurious correlations.
- **Limits:** computationally expensive; needs inflation/localisation; smoothing over long windows requires storing ensembles or a fixed-lag approximation.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Unscented Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/unscented-kalman-smoother.md) — the sigma-point alternative.
- [Particle Smoother](/view.html?p=notes/epistemica/inference/smoothing/particle-smoother.md) — the sequential Monte Carlo alternative.

## References

- Evensen, G., & van Leeuwen, P. J. (2000). An ensemble Kalman smoother for nonlinear dynamics. *Monthly Weather Review*, 128(6), 1852–1867.
- Evensen, G. (2003). The ensemble Kalman filter: Theoretical formulation and practical implementation. *Ocean Dynamics*, 53, 343–367.
- https://en.wikipedia.org/wiki/Ensemble_Kalman_filter
