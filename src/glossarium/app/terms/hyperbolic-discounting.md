---
aliases: [Hyperbolic discounting, Present bias, Quasi-hyperbolic discounting, Delay discounting]
---

# Hyperbolic Discounting

> **Hyperbolic discounting** is a model of intertemporal choice in which the discount factor falls more steeply over the near term than an exponential model predicts, so that a reward delayed by one day is discounted more than a reward delayed by one day at a later date. It produces present bias and time inconsistency.

## The shape

An exponential discounter applies `D(t) = exp(-r t)` or `1 / (1 + r)^t`; the rate is constant. A hyperbolic discounter applies a factor such as `D(t) = 1 / (1 + k t)`, or the quasi-hyperbolic form `(1, βδ, βδ², …)` with a present-day penalty `β < 1` and a long-run discount `δ`. The near-term drop is the present bias.

## Consequences

- **Time inconsistency** — a plan that is optimal today may be reversed tomorrow, because the relative weight of two future dates changes as the earlier one approaches.
- **Preference for immediate rewards** — the agent may choose a smaller-sooner reward over a larger-later one even when the larger reward has the higher long-run value.
- **Commitment devices** — the model explains demand for rules that restrict future choice, such as automatic savings or pre-commitment.

## What it is not

- It is not financial discounting: the financial rate is a market opportunity cost, not a psychological discount function.
- It is not the social discount rate: that is a normative welfare weight, usually exponential.
- It is not reinforcement discounting: the RL discount factor is a design parameter for a learning agent, not a model of human time preference, although the two share the same arithmetic.

## Related corpus notes

- [Behavioral](/view.html?p=notes/miscellanea/discipline/economy/behavioral.md)
- [Financial Discounting](/glossarium/?t=financial-discounting)
- [Social Discounting](/glossarium/?t=social-discounting)

## References

- Ainslie, G. (1975). Specious reward: A behavioral theory of impulsiveness and impulse control. *Psychological Bulletin, 82*(4), 463–496.
- Laibson, D. (1997). Golden eggs and hyperbolic discounting. *Quarterly Journal of Economics, 112*(2), 443–477.
- Frederick, S., Loewenstein, G., & O'Donoghue, T. (2002). Time discounting and time preference: A critical review. *Journal of Economic Literature, 40*(2), 351–401.
