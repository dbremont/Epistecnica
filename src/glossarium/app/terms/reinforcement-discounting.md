---
aliases: [Reinforcement discounting, Reward discounting, RL discounting]
---

# Reinforcement Discounting

> **Reinforcement discounting** is the weighting of future reward in reinforcement learning by a discount factor γ, so that a reward received `k` steps later contributes `γ^k` times its nominal value. It is a design parameter of the learning agent, not a psychological theory of time preference.

## Role

The discounted return is:

```text
G_t = R_(t+1) + γ R_(t+2) + γ² R_(t+3) + …
```

The factor `γ` in `[0, 1)` trades off immediate and future reward. A `γ` near 1 gives a long horizon; a `γ` near 0 makes the agent myopic. The discount also bounds the return and stabilizes the value estimates.

## What it is not

- It is not hyperbolic discounting: the RL factor is usually exponential and constant, and it is chosen by the designer.
- It is not financial discounting: no market rate, no cash flows, no present value.
- It is not social discounting: no welfare judgment.

## Related corpus notes

- [Reinforcement Learning](/view.html?p=notes/technica/cybernetic/reinforcement-learning-rl.md)
- [Policy Gradient Method](/view.html?p=notes/technica/cybernetic/policy-gradient-method.md)
- [Financial Discounting](/glossarium/?t=financial-discounting)

## References

- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.
- Bellman, R. (1957). *Dynamic programming*. Princeton University Press.
