---
tags: [note, smoothing, state-estimation, hidden-markov]
order: 24
---

# Hidden Markov Smoother

> The **hidden Markov smoother** computes the posterior distribution over a discrete latent state at each time given the entire observation sequence. It is the forward–backward algorithm: the forward pass gives filtered state probabilities and the backward pass incorporates future observations.

With transition matrix $A$, emission likelihoods $b_t(k)=p(y_t\mid x_t=k)$, forward messages $\alpha_t$, and backward messages $\beta_t$,

$$
\gamma_t(k) \propto \alpha_t(k)\beta_t(k),
\qquad
\xi_t(i,j) \propto \alpha_t(i) A_{ij} b_{t+1}(j)\beta_{t+1}(j).
$$

## Parameters

- **Transition matrix** — probabilities of moving between discrete states.
- **Emission model** — observation likelihood for each state.
- **Initial distribution** — prior over the first state.

## Scope and limits

- **Preserves:** exact posterior state probabilities for discrete Markov latent states; gives pairwise state marginals for learning.
- **Distorts:** the first-order Markov and emission assumptions; continuous or long-memory state dynamics are only approximated.
- **Limits:** state count and observation model must be specified; forward–backward scales with states squared per step.

## See also

- [Kalman and Bayesian Smoother](/view.html?p=notes/epistemica/inference/smoothing/kalman-smoother.md) — the family hub.
- [Hidden Markov Model](/view.html?p=notes/epistemica/inference/computational/hmm-hidden-markov-model.md) — the model family.
- [Particle Smoother](/view.html?p=notes/epistemica/inference/smoothing/particle-smoother.md) — the continuous-state Monte Carlo alternative.

## References

- Rabiner, L. R. (1989). A tutorial on hidden Markov models and selected applications in speech recognition. *Proceedings of the IEEE*, 77(2), 257–286.
- https://en.wikipedia.org/wiki/Forward%E2%80%93backward_algorithm
