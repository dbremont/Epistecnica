---
tags: [note, smoothing, state-estimation, kalman]
order: 20
---

# Extended Kalman Smoother

> The **extended Kalman smoother** applies the forward–backward smoothing recursion to a nonlinear state-space model by linearising the transition and observation functions around the current state estimate.

At each step the nonlinear functions $f$ and $h$ are replaced by first-order Taylor expansions:

$$
F_t \approx \left.\frac{\partial f}{\partial x}\right|_{\hat x_t},
\qquad
H_t \approx \left.\frac{\partial h}{\partial x}\right|_{\hat x_{t|t-1}},
$$

and the linear RTS recursion is run on the linearised model.

## Parameters

- **Nonlinear transition and observation functions** — and their Jacobians.
- **Noise covariances and initial prior** — as in the linear model.
- **Linearisation point** — the current filtered or predicted state.

## Scope and limits

- **Preserves:** the Gaussian state-estimation structure for moderately nonlinear dynamics; handles non-additive noise through the same linearisation.
- **Distorts:** strong nonlinearity, multimodal posteriors, and large uncertainty make the local linearisation inaccurate.
- **Limits:** requires differentiable models and Jacobians; can diverge when the linearisation point is poor.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Rauch–Tung–Striebel Smoother](/view.html?p=notes/epistemica/inference/smoothing/rauch-tung-striebel-smoother.md) — the linear-Gaussian base case.
- [Unscented Kalman Smoother](/view.html?p=notes/epistemica/inference/smoothing/unscented-kalman-smoother.md) — derivative-free sigma-point alternative.

## References

- Särkkä, S. (2013). *Bayesian Filtering and Smoothing*. Cambridge University Press.
- https://en.wikipedia.org/wiki/Extended_Kalman_filter
