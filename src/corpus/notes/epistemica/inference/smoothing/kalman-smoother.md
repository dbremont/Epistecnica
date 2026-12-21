---
tags: [note, smoothing, state-estimation]
order: 7
---

# Kalman and Bayesian Smoother

> A **Bayesian smoother** estimates the state of a dynamic system using all observations in the window — both past and future — rather than only the observations available up to the current time. For a state-space model with latent state $x_t$ and observations $y_t$, filtering computes $p(x_t \mid y_{1:t})$, while smoothing computes $p(x_t \mid y_{1:T})$.

This is the family hub. The concrete smoothers live in their own notes:

| Concrete smoother | Model | Character |
| --- | --- | --- |
| [Rauch–Tung–Striebel Smoother](/view.html?p=notes/epistemica/inference/smoothing/rauch-tung-striebel-smoother.md) | Linear Gaussian | Forward filter then backward pass; optimal off-line state estimate |
| [Extended Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/extended-kalman-smoother.md) | Nonlinear | Linearisation of the smoothed state |
| [Unscented Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/unscented-kalman-smoother.md) | Nonlinear | Sigma-point approximation of the smoothed state |
| [Ensemble Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/ensemble-kalman-smoother.md) | High-dimensional nonlinear | Ensemble approximation of the smoothed state |
| [Particle Smoother](/view.html?p=notes/epistemica/inference/smoothing/particle-smoother.md) | Nonlinear non-Gaussian | Sequential Monte Carlo smoothing of the state distribution |
| [Hidden Markov Smoother](/view.html?p=notes/epistemica/inference/smoothing/hidden-markov-smoother.md) | Discrete latent states | Forward–backward algorithm for state probabilities |
| [Gaussian Process Smoother](/view.html?p=notes/epistemica/inference/smoothing/gaussian-process-smoother.md) | Gaussian prior over functions | Posterior mean and uncertainty bands; kriging |

## Filtering, smoothing and prediction

- **Filtering:** estimate the current state from observations up to now.
- **Smoothing:** revise the estimate of past states using later observations.
- **Prediction:** forecast a future state from observations up to now.

## Family scope and limits

- **Scope:** state-space models where the latent trajectory is the object of interest and observations arrive sequentially.
- **Shared limits:** the smoother is only as good as the model and noise assumptions; nonlinear and non-Gaussian methods trade exactness for approximation; smoothing is off-line and uses future observations.

## See also

- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the smoothing family master and family-level QA.
- [State Estimation](/view.html?p=notes/epistemica/inference/state-estimation.md) — the filter and smoother catalog.
- [Kalman Filter](/view.html?p=notes/epistemica/inference/filter/kalman-filter.md) and [Particle Filter](/view.html?p=notes/epistemica/inference/filter/particle-filter.md) — the filtering side.
- [Wiener Filter](/view.html?p=notes/epistemica/signal/wiener-filter.md) — the stationary linear minimum-mean-square-error counterpart.

## References

- Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering*, 82(1), 35–45.
- Rauch, H. E., Tung, F., & Striebel, C. T. (1965). Maximum likelihood estimates of linear dynamic systems. *AIAA Journal*, 3(8), 1445–1450.
- https://en.wikipedia.org/wiki/Kalman_filter
