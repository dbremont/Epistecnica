---
tags: [note, epistemica, variability]
---

# Variability


> In this note we will introduce the technical-epistemic concept of variability in order to reason (formaly or semi-formaly) about possibility, consistency, and possible worlds.

> Note: Variability is introduced as a generalization that can accomodate aspects of probability; but ofcourse seems the requiremetns are weaker the conslusions are also weaker -which is the intenetd effect.

> Variability tells us about the disposition of a given piece of reality to have multiple possible future realizations.

## QA 

### Why introduced the concept of Variability? Why not only 'Probability'?

> Because 'Probability' needs a 'stable' structure of variability in order to be well defined - at some level. This is not always possible - one can used the term probility; and even the tools - but one is fooling itself - because verification is not well defined.

> For this reason - we introduced a generalization - for the case that the structure of variability cannot be known, etc.

### Which Concepts Are Used to Model Variability?

| Representation Family | Fundamental Question | Concept | Theory | Description | Treatment of Variability |
|---|---|---|---|---|---|
| Statistical | How much do values differ? | Variance | Statistical Theory | Measures dispersion around the mean. | Quantifies magnitude of variation. |
| Statistical | How much do values differ? | Standard Deviation | Statistical Theory | Measures typical dispersion around the mean. | Quantifies typical deviation. |
| Probabilistic | How are alternative values distributed? | Probability Distribution | Probability Theory | Describes possible values and their probabilities. | Assigns probabilities to alternative outcomes. |
| Probabilistic | What values can a variable take? | Random Variable | Probability Theory | Represents a variable with probabilistically determined values. | Formalizes uncertainty over possible values. |
| Probabilistic | How do states evolve probabilistically? | Stochastic Process | Stochastic Process Theory | Models random variables evolving over time. | Represents probabilistic evolution. |
| Probabilistic | How do states transition? | Markov Process | Markov Theory | Models transitions dependent on the current state. | Represents probabilistic state transitions. |
| Bayesian | How does knowledge change the assessment of possibilities? | Bayesian Uncertainty | Bayesian Statistics | Represents uncertainty through probability distributions updated with evidence. | Revises probability assignments as knowledge changes. |
| Uncertainty | What is unknown about a system? | Epistemic Uncertainty | Bayesian / Statistical Theory | Uncertainty arising from incomplete knowledge. | Represents knowledge-dependent uncertainty. |
| Uncertainty | What is inherently variable? | Aleatory Uncertainty | Probability Theory | Variability inherent in a stochastic process. | Represents intrinsic randomness. |
| Parameter | How uncertain are the model parameters? | Parameter Uncertainty | Statistical Inference | Represents uncertainty concerning parameter values. | Considers alternative parameter configurations. |
| Sensitivity | How do input variations affect outputs? | Sensitivity | Sensitivity Analysis | Examines output responses to changes in inputs. | Measures propagation of variability. |
| Fuzzy | How imprecise are the boundaries of a concept? | Fuzzy Sets | Fuzzy Set Theory | Represents degrees of membership. | Models gradual boundaries and imprecision. |
| Possibility | Which alternatives are possible? | Possibility Distribution | Possibility Theory | Represents the possibility of alternative values or states. | Describes possible alternatives without requiring probability assignments. |
| Interval | Within what bounds can a value exist? | Interval Uncertainty | Interval Mathematics | Represents quantities through lower and upper bounds. | Constrains variability to an interval. |
| Approximation | What can be distinguished or classified? | Rough Sets | Rough Set Theory | Uses lower and upper approximations to represent imprecise classifications. | Models indiscernibility and classification uncertainty. |
| Population | How do elements differ from one another? | Heterogeneity | Population Statistics | Describes differences among population elements. | Represents variation across elements. |
| Temporal | How do statistical properties change over time? | Nonstationarity | Time Series Analysis | Describes processes whose statistical properties change over time. | Represents changing statistical regularities. |
| Temporal | How much does a variable fluctuate? | Volatility | Financial Econometrics | Measures the magnitude of fluctuations over time. | Quantifies temporal variation. |
| Dynamical Systems | How can deterministic systems produce unpredictable behavior? | Chaos | Chaos Theory | Studies sensitive dependence on initial conditions. | Models complex and potentially unpredictable evolution. |
| Dynamical Systems | When does a system change its qualitative behavior? | Bifurcation | Bifurcation Theory | Studies qualitative changes as system parameters change. | Represents transitions between dynamical regimes. |
| Robustness | Do conclusions remain stable under variation? | Robustness | Robust Control / Robust Statistics | Examines stability under disturbances and uncertainty. | Evaluates tolerance to variations. |
| Ensemble | How do alternative models produce different results? | Ensemble Modeling | Ensemble Learning / Model Uncertainty | Uses multiple models or configurations to generate predictions. | Represents variability across models. |
| Scenario | What alternative future configurations could emerge? | Scenario Analysis | Scenario Planning | Examines alternative possible future configurations. | Represents variability through distinct scenarios. |
| Combinatorial | How many possible configurations exist? | Combinatorial Complexity | Combinatorics | Studies the number of possible combinations of variables and states. | Quantifies the expansion of the possibility space. |
| Modal | What is possible, necessary, or contingent? | Contingency | Modal Logic | Distinguishes necessary, possible, and contingent propositions. | Represents alternative possible outcomes. |
| Modal | Is an outcome uniquely determined? | Indeterminacy | Modal Logic / Philosophical Logic | Describes situations where multiple outcomes remain admissible. | Represents the absence of a uniquely determined outcome. |
| Possibility | What outcomes are possible? | Possibility | Possibility Theory | Represents the admissibility or possibility of alternative outcomes. | Identifies possible outcomes without requiring probability assignments. |
| Possibility | How possible is each alternative? | Possibility Distribution | Possibility Theory | Assigns possibility degrees to alternative values. | Ranks alternatives by degree of possibility. |
| Possibility | Which outcomes are necessarily excluded? | Necessity | Possibility Theory | Represents the degree to which an outcome is necessarily true. | Measures the strength of exclusion of alternatives. |
| Fuzzy Probability | How can probabilities be represented imprecisely? | Fuzzy Probability | Fuzzy Probability Theory | Represents probabilities through fuzzy numbers or fuzzy sets. | Allows probability assignments to have imprecise values. |
| Imprecise Probability | What if a unique probability distribution cannot be established? | Imprecise Probability | Imprecise Probability Theory | Represents uncertainty through sets of probability distributions. | Allows multiple plausible probability assignments. |
| Imprecise Probability | What are the bounds on the probability of an event? | Lower and Upper Probability | Imprecise Probability Theory | Represents probability through lower and upper bounds. | Constrains probability assignments to an interval. |
| Imprecise Probability | How can multiple probability assessments be represented? | Probability Interval | Interval Probability Theory | Represents an event's probability as an interval. | Allows a range of admissible probability values. |
| Imprecise Probability | How can probability distributions be partially specified? | Probability Box (P-box) | Probability Bounds Analysis | Represents a family of cumulative probability distributions through lower and upper bounds. | Captures uncertainty about the underlying distribution. |
| Imprecise Probability | How can beliefs be represented without a unique probability distribution? | Dempster-Shafer Belief Function | Evidence Theory | Assigns belief and plausibility measures to sets of possible outcomes. | Represents uncertainty over sets of alternatives. |
| Evidence Theory | How can independent or conflicting evidence be combined? | Evidence Mass Assignment | Dempster-Shafer Theory | Assigns evidential support to subsets of a possibility space. | Represents incomplete and potentially conflicting evidence. |
| Fuzzy | How can imprecise values be represented? | Fuzzy Number | Fuzzy Set Theory | Represents a numerical value through degrees of membership. | Models imprecise numerical values. |
| Fuzzy Probability | How can probability and imprecision coexist? | Fuzzy Random Variable | Fuzzy Probability Theory | Combines random variation with fuzzy-valued quantities. | Represents stochastic variability alongside imprecision. |
| Hybrid Uncertainty | How can randomness and imprecision be modeled simultaneously? | Fuzzy-Random Variable | Fuzzy Random Systems | Represents variables with both stochastic and fuzzy characteristics. | Combines probabilistic variation and fuzzy imprecision. |
| Hybrid Uncertainty | How can probabilistic and possibility representations coexist? | Probability-Possibility Transformation | Probability-Possibility Theory | Establishes relationships between probability and possibility distributions. | Represents the same uncertainty through complementary formalisms. |
| Modal | Which outcomes are possible, necessary, or contingent? | Possibility and Necessity | Modal Logic | Distinguishes possible and necessary propositions. | Represents alternative admissible states and necessary conditions. |
| Modal | Can multiple futures remain possible without probability assignments? | Indeterminacy | Modal Logic | Represents situations where outcomes are not uniquely determined. | Preserves multiple possible outcomes without ranking them probabilistically. |

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md)
- [Probability](/view.html?p=notes/miscellanea/discipline/mathematical/probability.md)
- [Possibility](/view.html?p=notes/epistemica/inference/probability/possibility.md)
- [Variance](/view.html?p=notes/epistemica/inference/variance.md)
- [Standard Deviation](/view.html?p=notes/epistemica/inference/standard-deviation.md)
- [Statistical Function](/view.html?p=notes/epistemica/inference/statistical-function.md)
- [Shannon Information Theory](/view.html?p=notes/epistemica/inference/information/shannon-information-theory.md)
