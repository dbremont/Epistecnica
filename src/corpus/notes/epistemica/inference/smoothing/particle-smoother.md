---
tags: [note, smoothing, state-estimation, monte-carlo]
order: 23
---

# Particle Smoother

> A **particle smoother** approximates the posterior distribution of the state trajectory with a weighted set of Monte Carlo samples. It is the sequential Monte Carlo counterpart of the Kalman smoother and handles nonlinear, non-Gaussian state-space models.

Forward filtering propagates particles through the transition and reweights them by the observation likelihood; smoothing then reweights or traces the particle genealogy backward using the stored trajectory weights.

## Parameters

- **Number of particles** — controls Monte Carlo error.
- **Proposal distribution** — how new particles are proposed; the bootstrap proposal uses the transition directly.
- **Resampling scheme and smoothing pass** — forward–backward, two-filter, or genealogy-tracing.

## Scope and limits

- **Preserves:** multimodal and non-Gaussian posteriors; arbitrary nonlinear dynamics and observation models.
- **Distorts:** finite particle sets suffer degeneracy and path degeneracy, especially over long smoothing windows.
- **Limits:** computational cost grows with particles and window; smoothing quality depends strongly on the smoothing algorithm and resampling design.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Particle Filter](/view.html?p=notes/epistemica/inference/filter/particle-filter.md) — the forward filtering side.
- [Ensemble Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/ensemble-kalman-smoother.md) — the ensemble alternative.

## References

- Doucet, A., Godsill, S., & Andrieu, C. (2000). On sequential Monte Carlo sampling methods for Bayesian filtering. *Statistics and Computing*, 10, 197–208.
- https://en.wikipedia.org/wiki/Particle_filter
