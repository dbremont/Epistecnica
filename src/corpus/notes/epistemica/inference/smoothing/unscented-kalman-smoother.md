---
tags: [note, smoothing, state-estimation, kalman]
order: 21
---

# Unscented Kalman Smoother

> The **unscented Kalman smoother** propagates a small deterministic set of sigma points through the nonlinear model instead of linearising it with Jacobians. The forward unscented filter is followed by a backward smoothing pass over the sigma-point approximations.

The sigma points are chosen to match the mean and covariance of the current state; their transformed images give predicted mean and covariance, and the cross-covariance supplies the smoothing gain.

## Parameters

- **Sigma-point spread** — scaling parameters controlling the distance of the points from the mean.
- **Nonlinear transition and observation functions** — evaluated directly, no derivatives required.
- **Noise covariances and prior** — as in the state-space model.

## Scope and limits

- **Preserves:** Gaussian approximation for moderately nonlinear models without Jacobians; generally more accurate than the extended smoother at similar cost.
- **Distorts:** strongly nonlinear or multimodal posteriors are still forced into a Gaussian approximation.
- **Limits:** sigma-point scaling is delicate; negative weights can arise for some parameter choices; cost grows with state dimension.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Extended Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/extended-kalman-smoother.md) — the Jacobian-based alternative.
- [Ensemble Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/ensemble-kalman-smoother.md) — the Monte Carlo ensemble alternative.

## References

- Julier, S. J., & Uhlmann, J. K. (1997). A new extension of the Kalman filter to nonlinear systems. *Proceedings of AeroSense*, 182–193.
- Särkkä, S. (2013). *Bayesian Filtering and Smoothing*. Cambridge University Press.
- https://en.wikipedia.org/wiki/Kalman_filter
