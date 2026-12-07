---
aliases: [Financial discounting, Discounting (finance), DCF discounting, Time-value discounting]
---

# Financial Discounting

> **Financial discounting** is the operation that converts a future cash flow into its present value at a chosen rate — the inverse of compounding. It is the arithmetic behind present value, net present value, internal rate of return, discounted cash flow valuation and bond pricing.

> The operation is one line; the rate is the problem. A discount factor is only as sound as the rate it uses and the cash-flow basis it is applied to.

## Definition

For a cash flow `CF_t` arriving `t` periods from the valuation date, with a per-period discount rate `r`:

```text
PV   = CF_t / (1 + r)^t
DF_t = 1 / (1 + r)^t
```

The **discount factor** `DF_t` is the present value of one unit of currency at `t`. It is not a probability; it is the market or opportunity-cost price of time, and of risk when the rate is risk-adjusted.

For a stream:

```text
PV = Σ CF_t / (1 + r)^t
```

**Net present value** subtracts the initial outlay:

```text
NPV = -C_0 + Σ CF_t / (1 + r)^t
```

The **internal rate of return** is the rate that sets NPV to zero:

```text
0 = -C_0 + Σ CF_t / (1 + IRR)^t
```

IRR is a derived rate, not the discount rate. The discount rate is chosen; the IRR is solved for.

Continuous discounting uses `PV = CF_t · exp(-r t)`. Money-market bank discounting uses `P = F (1 - d n / 360)`, where `d` is the bank discount yield, `n` the days to maturity and `F` the face value.

## The rate

The discount rate is the opportunity cost of capital: the return available on an alternative investment of equivalent risk, currency and maturity. It is not a universal constant, and it is not a property of the cash flow alone.

- **Nominal vs real** — nominal cash flows with a nominal rate; real cash flows with a real rate. The Fisher relation is `(1 + i) = (1 + r)(1 + π)`.
- **Risk** — expected risky cash flows at a risk-adjusted rate, or certainty-equivalent cash flows at the risk-free rate. Do not mix the two routes.
- **Term structure** — use the spot rate for each cash flow's maturity; a single flat rate is an assumption.
- **Practice** — the firm's weighted average cost of capital is a starting point, but a project with different risk needs a project-specific rate.

The social discount rate is a different object: a normative weighting of future welfare, not a market opportunity cost. See [Social Discounting](/glossarium/?t=social-discounting).

## Conventions

| Convention | Factor | Where it is used |
| --- | --- | --- |
| End-of-period | `1 / (1 + r)^t` | Corporate finance, DCF |
| Beginning-of-period | `1 / (1 + r)^(t - 1)` | Leases, annuities due |
| Mid-year | `1 / (1 + r)^(t - 0.5)` | Project finance, infrastructure |
| Continuous | `exp(-r t)` | Derivatives, continuous-time models |
| Spot curve | `1 / (1 + z_t)^t` | Fixed income |
| Bank discount | `P = F (1 - d n / 360)` | Money-market bills |

Money-market **bank discount yield** divides the discount by face value; it understates the true return. The investment yield divides by price. Convert before comparing.

## What it does not do

- It does not remove risk; it prices it only when the rate carries the risk.
- It does not adjust for inflation by itself; the cash flows and the rate must be on the same basis.
- It does not forecast; it evaluates a set of cash-flow assumptions.
- It is not depreciation or amortization; those allocate cost over time.
- It is not a moral judgment about the future; that is the social-discounting sense.

## Common errors

| Error | Why it is wrong | Fix |
| --- | --- | --- |
| Nominal cash flows at a real rate | The units do not match | Match nominal with nominal, real with real |
| Risk-free rate on risky cash flows | The rate ignores the cash flow's risk | Use a risk-adjusted rate or certainty-equivalent cash flows |
| One flat rate for all maturities | It hides the term structure | Use spot rates per maturity |
| Accounting profit instead of cash flow | Profit includes accruals and non-cash items | Discount free cash flow |
| IRR ranking of mutually exclusive projects | IRR ignores scale and timing | Use NPV or incremental IRR |
| Discount rate confused with growth rate | They are different quantities | In a growing perpetuity, the rate must exceed growth |
| Double-counted risk | Both the cash flows and the rate carry the same risk | Choose one route |
| Wrong valuation date or day-count | The factor is applied to the wrong time | Fix the date and convention |
| Bank discount rate treated as return | It divides the discount by face value | Convert to an investment yield |

## Related senses

- `<Financial>` — this term.
- `<Social>` — intergenerational welfare; see [Social Discounting](/glossarium/?t=social-discounting).
- `<Hyperbolic>` — present bias and time inconsistency; see [Hyperbolic Discounting](/glossarium/?t=hyperbolic-discounting).
- `<Argumentative>` — reducing the weight of a premise; see [Argumentative Discounting](/glossarium/?t=argumentative-discounting).
- `<Reinforcement>` — the RL discount factor; see [Reinforcement Discounting](/glossarium/?t=reinforcement-discounting).
- `<Commercial>` — price reduction; see [Commercial Discounting](/glossarium/?t=commercial-discounting).

The full technical treatment is the corpus note [Financial Discounting](/view.html?p=notes/technica/negotenica/toolkit/investment/financial-discounting.md).

## References

- Brealey, R. A., Myers, S. C., & Allen, F. (2020). *Principles of corporate finance* (13th ed.). McGraw-Hill.
- Damodaran, A. (2012). *Investment valuation* (3rd ed.). Wiley.
- Fisher, I. (1930). *The theory of interest*. Macmillan.
- Fabozzi, F. J. (2018). *Bond markets, analysis, and strategies* (10th ed.). Pearson.
- [Investment toolkit](/view.html?p=notes/technica/negotenica/toolkit/investment/readme.md)
- [Fixed-Income Modelling](/view.html?p=notes/technica/production/industry/finance/fixed-income-modelling.md)
- [Money-Market Instrument](/view.html?p=notes/technica/production/industry/finance/asset/money-market-instrument.md)
