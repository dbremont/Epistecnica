---
tags: [note, estimator, probability]
decomposition: BEGIN
  ### What is this epistemic instance?

  > **Maximum Ignorance Probability** is the estimation rule for a rare event when an observed count $m$ of occurrences in $n$ independent Bernoulli trials is the only relevant evidence and no background information constrains the underlying process. It forms the binary partition of the sampling distribution induced by the observed count and selects the distribution over that partition that maximizes entropy.

  > The estimator is prior-free and targets events whose observed frequency is zero or very small. Taleb proves that it is the smallest nondecreasing estimator whose probability of underestimating the true probability is at most one half, derives its Poisson limit, and shows that a fixed Bayesian prior retains a non-vanishing effect as $n$ grows when $m$ is fixed. The paper connects the estimator to Hughes's Bayesian readings and to the practical estimation of rare events under informational opacity, including the general problem of induction and the Black Swan problem.

  ### What epistemic element type does this epistemic instance belong to?

  > Primary type: `Epistemic Method` — the **Maximum Ignorance Probability Estimator**, a procedure that maps an observed count in Bernoulli trials to a probability estimate. It is readable as an `Epistemic Construction` when attention falls on the probability value it yields, and as an `Epistemic Evaluation` when attention falls on the non-underestimation guarantee that selects it.

  > `Epistemic Method` is primary because the note is about the rule that constructs the estimate, not about a probability model of the event itself.

  ### Is the type of this `epistemic element instance` ambiguous?

  > Yes: the name can refer to the estimation rule, the probability estimate it produces, or the binary entropy-maximization criterion that defines it. It also sits between a statistical estimator and an epistemic response to unobserved events under inductive opacity.

  > The ambiguity is resolved by declaring `Epistemic Method` primary. The sub-methods that compose the rule (observed-count partitioning, entropy maximization, non-underestimation selection, and the Poisson limit) are typed as parts of the method; the resulting estimate and the guarantee are left as readable aspects rather than conflated with the method itself.

  ### What is the recursive instance decomposition of this epistemic instance?

  > Maximum Ignorance Probability decomposes into the sub-methods that construct the estimator and its asymptotic form. The decomposition is scoped to the estimator's rule; the paper's Bayesian interpretation and induction discussion are treated as evaluation and context rather than as separate method parts.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability | The prior-free estimator of a rare-event probability from an observed count in independent Bernoulli trials. |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability (→ Part) `Epistemic Method` | Grouping: sub-methods that constitute the estimator. |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability (→ Part) `Epistemic Method` (→ Instance) Observed-Count Binary Partitioning | Partitions the sampling distribution into the binary classes defined by the observed count. |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability (→ Part) `Epistemic Method` (→ Instance) Binary Entropy Maximization | Selects the distribution over the binary partition that maximizes entropy, imposing no prior constraint on the underlying process. |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability (→ Part) `Epistemic Method` (→ Instance) Non-Underestimation Selection | Selects the smallest nondecreasing estimator that does not underestimate the true probability more than half the time. |
  | `Epistemic Element` (→ Kind) `Epistemic Method` (→ Instance) Maximum Ignorance Probability (→ Part) `Epistemic Method` (→ Instance) Poisson-Limit Approximation | Gives the asymptotic form of the estimator for rare events under the Poisson limit. |

  ### What is a critical conceptual evaluation of this `epistemic element instance`?

  > **Verdicts.** Maximum Ignorance Probability is clearly identified as a prior-free rare-event estimator and distinguished from ordinary frequency estimation and Bayesian priors: conceptual identification passes. Its definition is precise once the Bernoulli-trial setup and binary partition are stated, though ordinary usage of "probability of a rare event" is broader: definitional clarity passes with a scope caveat. Its determinacy is partial because the guarantee is tied to the independent Bernoulli setup and the entropy criterion rather than to arbitrary dependent processes. It is internally consistent, representationally adequate for unobserved-event probability under informational opacity, and purpose-adequate for that setting; its adequacy drops outside that setting.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | **Conceptual Identification** | Pass | The estimator is identified by its observed-count binary partition, prior-free entropy maximization, and non-underestimation guarantee. |
  | **Definitional Clarity** | Pass | The Bernoulli-trial setup, observed count, binary partition, and selection rule are stated explicitly; "rare event" is clarified through the observed-count condition. |
  | **Conceptual Determinacy** | Partial | The guarantee and entropy criterion are precise within independent Bernoulli trials, but the estimator does not automatically cover dependent, non-stationary, or covariate-conditioned processes. |
  | **Internal Consistency** | Pass | The entropy-maximization construction and the non-underestimation property are compatible; the fixed-Bayesian-prior critique does not contradict the prior-free definition. |
  | **Representational Adequacy** | Pass | Represents the probability of an event that has never or rarely been observed without requiring background information, and yields a tractable Poisson-limit form. |
  | **Purpose Adequacy** | Pass with scope limit | Well suited to rare-event inference under informational opacity and the induction/Black Swan problem; not a general replacement for frequency estimation or for process models with structural information. |
END
---

# Maximum Ignorance Probability

> **Maximum Ignorance Probability** is an estimator for the probability of an event that has never, or very rarely, been observed, obtained by maximizing the entropy of the binary partition of the sampling distribution defined by the observed count (Taleb, 2026).

> For $m$ realizations in $n$ independent Bernoulli trials, the estimator requires no prior information. It is the smallest nondecreasing estimator that does not underestimate the true probability more than $\frac{1}{2}$ of the time, has a Poisson limit, and shows that the effect of a fixed Bayesian prior does not vanish as $n$ increases for fixed $m$.

## Formulation

(TBD)

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md)
- [Rare Events Modelling](/view.html?p=notes/epistemica/inference/practice/rare-events-modelling.md)
- [Laplace's Rule of Succession](/view.html?p=notes/epistemica/inference/probability/laplaces-rule-of-succession.md)
- [Principle of Maximum Entropy](/view.html?p=notes/epistemica/inference/probability/principle-of-maximum-entropy.md)
- [The Problem of Induction](/view.html?p=notes/epistemica/meta/theory/the-problem-of-induction.md)
- Taleb, N. N. (2026). Maximum ignorance probability and rare events. *arXiv*. https://arxiv.org/abs/2612.03869
