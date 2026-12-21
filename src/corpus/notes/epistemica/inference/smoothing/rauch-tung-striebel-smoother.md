---
tags: [note, smoothing, state-estimation, kalman]
order: 19
---

# Rauch–Tung–Striebel Smoother

> The **Rauch–Tung–Striebel (RTS) smoother** is the fixed-interval smoother for a linear-Gaussian state-space model. It runs the Kalman filter forward, then makes a backward pass that revises each past state estimate using all observations through the end of the window.

For a forward-filtered state mean $m_t$, covariance $P_t$, prediction $m_{t+1|t}$, $P_{t+1|t}$, and transition $F_t$, the backward recursion is

$$
G_t = P_t F_t^\top P_{t+1|t}^{-1},
\qquad
m_{t|T} = m_t + G_t (m_{t+1|T} - m_{t+1|t}),
$$

with the analogous covariance update.

## Parameters

- **State-space model** — transition, observation, process-noise, and measurement-noise matrices.
- **Initial state and covariance** — prior at the first time step.
- **Window length** — the full observation interval used by the backward pass.

## Scope and limits

- **Preserves:** the optimal (minimum mean-square-error) smoothed state under linear-Gaussian assumptions; gives uncertainty bands natively.
- **Distorts:** nothing by design, but misspecified models produce confidently wrong smoothed states.
- **Limits:** requires a full state-space model; linear-Gaussian assumptions; cost grows with state dimension and window length.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Kalman Filter](/view.html?p=notes/epistemica/inference/filter/kalman-filter.md) — the forward, causal filter.
- [State Estimation](/view.html?p=notes/epistemica/inference/state-estimation.md) — the broader filter and smoother catalog.
- [Extended Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/extended-kalman-smoother.md) — the nonlinear approximation.

## References

- Rauch, H. E., Tung, F., & Striebel, C. T. (1965). Maximum likelihood estimates of linear dynamic systems. *AIAA Journal*, 3(8), 1445–1450.
- Särkkä, S. (2013). *Bayesian Filtering and Smoothing*. Cambridge University Press.
- https://en.wikipedia.org/wiki/Kalman_filter
