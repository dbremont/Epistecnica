---
tags: [note, inference, probability]
decomposition: BEGIN
  ### What is this epistemic instance?

  > **Prediction-Powered Inference** is the organized collection of methods, standards, and constructions for estimating a population quantity when a small labeled sample $D_L$ and a larger set of machine-learning predictions on unlabeled data are available. The framework covers means, quantiles, and linear and logistic regression coefficients, and it applies to arbitrary predictors rather than to a particular model class.

  > The method uses the labeled sample to estimate prediction error and to correct the prediction-based estimate. The resulting confidence interval has the stated coverage under the framework's sampling assumptions, while its width shrinks as the predictions become more accurate; calibration of the predictor is not required for validity. The original paper demonstrates the framework on datasets from proteomics, astronomy, genomics, remote sensing, census analysis, and ecology.

  > In its simplest form, the target is a population mean, quantile, or regression coefficient; the observed experimental labels supply the ground truth, while the machine-learning system supplies cheap predictions for many more units. PPI separates the *bias-correction* step, which belongs to the labeled sample, from the *variance* contributed by the prediction-assisted estimator, which determines interval width.

  ### What epistemic element type does this epistemic instance belong to?

  > Primary type: `Epistemic Framework` — the **Prediction-Powered Inference Framework**, a lens and family of elements read together as one approach to valid inference with algorithmic predictions. It is readable as an `Epistemic Practice` when attention falls on the workflow that combines labeled and unlabeled data, as an `Epistemic Method` when attention falls on the prediction-powered estimator, and as an `Epistemic Construction` when attention falls on the confidence interval it produces.

  > `Epistemic Framework` is primary because PPI names a family of estimators and guarantees rather than one algorithm: the framework carries a bias-correction method, an interval construction, a coverage standard, and an evaluation procedure.

  ### Is the type of this `epistemic element instance` ambiguous?

  > Yes: the name denotes the framework, a particular prediction-powered estimator, and the confidence interval it outputs. The framework is also both a method for point estimation and a procedure for coverage-guaranteed interval reporting.

  > The ambiguity is resolved by declaring `Epistemic Framework` primary and typing the branches separately: the estimator and interval construction as `Epistemic Method`, the interval as `Epistemic Construction`, the coverage requirement as `Epistemic Standard`, and the coverage check as `Epistemic Evaluation`. Treating PPI as only a method or only an interval would hide the framework's separation between bias correction and interval validity.

  ### What is the recursive instance decomposition of this epistemic instance?

  > PPI is decomposed as an epistemic framework because its constituents belong to different epistemic roles: methods that construct the estimate and interval, a construction that is reported, a standard that fixes coverage, and an evaluation that checks it.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference | The framework for valid statistical inference with a small labeled sample and machine-learning predictions on a larger unlabeled sample. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Method` | Grouping: the estimation and interval-building methods the framework carries. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Method` (→ Part) `Epistemic Method` | Grouping: steps of the prediction-powered procedure. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Method` (→ Part) `Epistemic Method` (→ Instance) Labeled-Sample Bias Correction | Estimates the prediction bias on the labeled sample and corrects the prediction-based estimate toward the population quantity. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Method` (→ Part) `Epistemic Method` (→ Instance) Prediction-Powered Interval Construction | Combines the corrected estimator with labeled-sample uncertainty to produce a confidence interval for the target quantity. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Method` (→ Instance) Prediction-Powered Estimation | Produces point estimates for population means, quantiles, and linear or logistic regression coefficients. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Construction` | Grouping: the inferential constructs the framework produces. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Construction` (→ Instance) Prediction-Powered Confidence Interval | A confidence interval whose validity does not depend on assumptions about the machine-learning predictor; better predictions narrow it. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Standard` | Grouping: the standards the intervals answer to. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Standard` (→ Instance) Coverage Validity Standard | The procedure must attain the stated coverage for the target population quantity. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Evaluation` | Grouping: the checks that establish whether the framework works as claimed. |
  | `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Framework` (→ Instance) Prediction-Powered Inference (→ Member) `Epistemic Evaluation` (→ Instance) Empirical Coverage Validation | Checks that repeated applications cover the true population quantity at the nominal confidence level. |

  ### What is a critical conceptual evaluation of this `epistemic element instance`?

  > **Verdicts.** PPI is clearly identified as a framework for valid inference with algorithmic predictions, and its definitions are precise, so conceptual identification and definitional clarity pass. Its determinacy is carried by the declared sampling assumptions and target estimand; the predictions themselves need no model assumptions, so determinacy passes in scope. Bias correction, interval construction, coverage standard, and validation are internally consistent. Its representational adequacy covers means, quantiles, and linear and logistic regression coefficients with arbitrary predictors, and its purpose adequacy for data-efficient inference is high.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | **Conceptual Identification** | Pass | The instance is the PPI framework, distinguished from ordinary prediction, calibration, and model-based inference; the labeled-sample bias correction and the prediction-assisted interval are named. |
  | **Definitional Clarity** | Pass | The framework states its inputs, target quantities, validity guarantee, and width dependence on prediction accuracy without requiring assumptions about the predictor. |
  | **Conceptual Determinacy** | Pass | The target estimand and the labeled/unlabeled sampling split are explicit; the framework does not claim validity for arbitrary data-collection mechanisms outside its sampling assumptions. |
  | **Internal Consistency** | Pass | Bias correction and interval construction are distinct, compatible steps; validity does not depend on calibration or on the predictor being correct. |
  | **Representational Adequacy** | Pass | Covers means, quantiles, and linear and logistic regression coefficients, with applications across experimental and observational data domains. |
  | **Purpose Adequacy** | Pass | Makes a small labeled sample more informative by using cheap predictions without turning the predictor into a black-box assumption. |
END
---

# Prediction-Powered Inference

> **Prediction-Powered Inference (PPI)** is a framework for performing valid statistical inference when a small labeled or experimental dataset is supplemented by predictions from a machine-learning system on a larger unlabeled dataset (Angelopoulos et al., 2023).

> The labeled sample quantifies the bias of the machine-learning predictions, and the corrected prediction-powered estimator yields provably valid confidence intervals for population quantities without making assumptions about the machine-learning algorithm. More accurate predictions produce smaller confidence intervals.

## Formulation

(TBD)

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md)
- [Confidence Interval](/view.html?p=notes/epistemica/validation/confidence-interval.md)
- [Calibration](/view.html?p=notes/epistemica/validation/calibration.md)
- [Conformal Prediction (Inference)](/view.html?p=notes/epistemica/inference/conformal-prediction-inference.md)
- [Inference](/view.html?p=notes/epistemica/inference/inference.md)
- Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). Prediction-powered inference. *arXiv*. https://arxiv.org/abs/2301.09633
