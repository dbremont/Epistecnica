---
tags: [note, probability, statistic]
---

# Rare Events Modelling


> **Statistical modeling of rare events** involves specialized techniques for handling infrequent occurrences or extreme observations.
> 

Here is a list of some statistical modeling tools commonly used for rare events modeling:

1. **Extreme Value Theory (EVT):** Specifically designed for modeling the tail distributions of extreme events, EVT provides methods for estimating extreme quantiles and understanding the behavior of rare events.
2. **Logistic Regression with Penalization (e.g., Lasso, Ridge):** Regularized logistic regression techniques, such as Lasso and Ridge regression, handle sparse data and prevent overfitting, making them suitable for modeling rare events.
3. **Zero-Inflated Models:** These models, such as Zero-Inflated Poisson (ZIP) or Zero-Inflated Negative Binomial (ZINB), are helpful when dealing with data where an event is rare or excessive zeros are present.
4. **Poisson Regression and Negative Binomial Regression:** Commonly used for count data, Poisson regression, and negative binomial regression models are applied when dealing with rare events, especially when the assumptions of the standard logistic regression may not hold.
5. **Rare Event Simulation:** Monte Carlo simulation techniques can be employed to simulate rare events and estimate their probabilities. This is particularly useful when analytical solutions are challenging or not feasible.
6. **Propensity Score Matching:** In observational studies with imbalanced data, propensity score matching helps control for confounding variables and can be helpful when modeling rare events.
7. **Ensemble Methods:** Techniques such as bagging and boosting, often implemented through algorithms like Random Forests or Gradient Boosting Machines, can enhance predictive performance for rare events by combining multiple models.
8. **Data Augmentation Techniques:** Methods like SMOTE (Synthetic Minority Over-sampling Technique) can be applied to balance datasets with imbalanced class distributions, which is common in rare event modeling.
9. **Time Series Analysis:** For modeling rare events over time, time series analysis methods such as autoregressive integrated moving average (ARIMA) or seasonal-trend decomposition using LOESS (STL) can be helpful.
10. **Bayesian Methods:** Bayesian approaches allow for the incorporation of prior knowledge and can be beneficial in situations with limited data on rare events. For a fixed number of observed events $m$, however, the effect of a fixed Bayesian prior does not vanish as $n$ grows (Taleb, 2026); prior choice remains a substantive assumption in the unobserved-event regime.

These tools can be applied individually or in combination, depending on the characteristics of the data and the specific goals of the rare events modeling task.

### Maximum Ignorance Probability

> When an event has never or rarely been observed and no background information constrains the process, the **Maximum Ignorance Probability** estimator maximizes the entropy of the binary partition of the sampling distribution defined by the observed count. For $m$ observed events in $n$ independent Bernoulli trials it requires no prior, is the smallest nondecreasing estimator that does not underestimate the true probability more than half the time, and has a Poisson limit (Taleb, 2026). See [Maximum Ignorance Probability](/view.html?p=notes/epistemica/inference/estimator/maximum-ignorance-probability.md).

## References

- Extreme Value Theory
    - [https://en.wikipedia.org/wiki/Extreme_value_theory](https://en.wikipedia.org/wiki/Extreme_value_theory)
    - [https://news.ycombinator.com/item?id=39089303](https://news.ycombinator.com/item?id=39089303)
- Taleb, N. N. (2026). Maximum ignorance probability and rare events. *arXiv*. https://arxiv.org/abs/2612.03869
