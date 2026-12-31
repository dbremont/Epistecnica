---
tags: [note, technica, finance, firm, investment, discounting, technical-parameter, technique]
qa:
 - Why is the discount factor not a probability?
 - Why does a discount factor fall as time increases?
 - When is a factor built from a flat rate wrong?
 - Why is the sum of discount factors an annuity factor?
 - How does a continuous discount factor differ from a discrete one?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Discount factor belongs to the `Technical Parameter` technical element type — a variable whose value characterizes or controls a technical object or process.**

  ```text
  Technical Element
  └── Technical Parameter
      └── Discount Factor
  ```

  It is a parameter, not a `General Technique`: discounting is the procedure, and the factor is the multiplier the procedure applies. It is not a `Technical Principle`: a principle states a rule, while the factor is a quantity computed from the rate and the date. It is derived from two inputs — the discount rate and the time to payment — and it is not itself a rate.

  Boundaries: **discount rate** is the input; **growth factor** is the inverse multiplier that carries value forward; **annuity factor** is the sum of discount factors over a stream; **probability** is a measure of likelihood, not a price of time; **spot rate** and **forward rate** are rates, not factors, although they imply factors. See [Financial Discounting](/view.html?p=notes/technica/finance/technique/financial-discounting.md) for the operation and [Discount Rate](/view.html?p=notes/technica/finance/technique/discount-rate.md) for the input.

  ### Is the type of this `technical element instance` ambiguous?

  No at the root: the discount factor is a `Technical Parameter`, derived from the rate and the date. It can be read as a member of a `Technical Element Set` — the family of end-of-period, beginning-of-period, mid-year, continuous, spot and forward factors — and as a component of a model that uses it, but those are branches, not rival roots. The concept is not ambiguous with the rate, the cash flow or a probability.

  ### What is this technical instance?

  > A factor of 0.909 at one year for a 10% rate; a factor of 0.683 at four years; a continuous factor of `exp(-0.05 × 3)`; a spot factor read from a government curve for a payment in seven years. What unifies them is the role: each is the present value of one unit of currency at a future date, under a stated rate and convention.

  The factor is the unit price of future currency. Once the factor for each date is known, every cash flow at that date is priced by multiplication. The whole present-value formula is therefore a schedule of factors matched to a schedule of cash flows.

  #### Definition and properties

  For a cash flow `CF_t` at time `t`, with a per-period rate `r`:

  ```text
  DF_t = 1 / (1 + r)^t
  PV   = CF_t × DF_t
  ```

  For a stream:

  ```text
  PV = Σ CF_t × DF_t
  ```

  The factor has four properties:

  - **Unit at the valuation date** — `DF_0 = 1`.
  - **Positive** — for a positive rate and positive time, the factor lies between zero and one.
  - **Decreasing in time** — for a positive rate, a later unit of currency is worth less today.
  - **Multiplicative across periods** — with a flat rate, `DF_(t+s) = DF_t × DF_s`.

  The last property is why a discount factor can be read as a price ratio between two dates. It is also why a curve of factors, not a single number, is the general object: a term structure gives a different factor for each date.

  The sum of the factors over a level stream is the **annuity factor**: `AF_n = Σ DF_t`. It is the factor applied to a level cash flow, not a separate discounting operation.

  #### Conventions

  | Convention | Factor | Where it is used |
  | --- | --- | --- |
  | End-of-period | `1 / (1 + r)^t` | Corporate finance, DCF |
  | Beginning-of-period | `1 / (1 + r)^(t - 1)` | Leases, annuities due |
  | Mid-year | `1 / (1 + r)^(t - 0.5)` | Project finance, infrastructure |
  | Continuous | `exp(-r t)` | Derivatives, continuous-time models |
  | Spot curve | `1 / (1 + z_t)^t` | Fixed income |
  | Forward | `DF_t / DF_s` for a period from `s` to `t` | Forward-starting cash flows |

  The convention is part of the factor. A factor computed on the wrong day count or the wrong payment date is not a rounding error; it is a different price.

  #### What it is not

  - It is not a probability. A factor of 0.8 at five years does not mean an 80% chance of payment.
  - It is not a rate. The rate is the input; the factor is the multiplier.
  - It is not a cash flow or a price. It is the unit present value used to price a cash flow.
  - It is not a growth factor. The growth factor carries value forward; the discount factor brings it back.
  - It is not an annuity factor. The annuity factor is the sum of the discount factors over the stream.
  - It is not a bank discount factor. The bank convention uses a different denominator and must be converted before comparison.

  #### Common errors

  | Error | Why it is wrong | Fix |
  | --- | --- | --- |
  | Wrong valuation date | The factor is applied to the wrong interval | Discount to the stated valuation date |
  | Wrong day count | The time exponent is wrong | Use the contract's day-count convention |
  | Flat rate for all maturities | One factor cannot represent a term structure | Use a factor per date from the curve |
  | Nominal-real mismatch | The factor and cash flow are on different price bases | Match nominal with nominal, real with real |
  | Factor treated as probability | A price ratio is not a likelihood | Keep the two objects distinct |
  | Bank discount factor used as an investment factor | The denominator is face value, not price | Convert to an investment yield or factor |
  | Factor applied to the wrong cash flow | The date or amount is mismatched | Match each factor to its cash flow date |
  | Summing factors as if they were rates | Factors are multipliers, not rates | Sum factors only to build an annuity factor |

  #### Related parameters

  - [Discount Rate](/view.html?p=notes/technica/finance/technique/discount-rate.md) — the input rate.
  - **Time to Payment** — the exponent that converts the rate into a factor.
  - **Compounding Period** — the period over which the rate is quoted.
  - **Day-Count Convention** — the rule that turns dates into year fractions.
  - **Annuity Factor** — the sum of the discount factors over a stream.
  - **Growth Factor** — the inverse multiplier that carries value forward.
  - **Spot and Forward Rates** — the market rates that imply a discount function.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one technical parameter, decomposed to its principles, computation tasks, inputs, interfaces, constraints, errors, evaluations, practices, variants and historical stages. It does not decompose a particular bond, lease or project; those are decomposed by their own notes.
  >
  > Stopping rule: a row is terminal when it names an input, a task, a constraint, an error class, a check, a practice, a variant or a historical stage.
  >
  > Identity: paths begin at `Technical Parameter`; grouping types are `` `code` ``, instances Title Case; every path is unique and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Parameter` → Discount Factor | The multiplier that converts a unit of future currency to present value at a chosen rate and timing convention. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` | Grouping: the principles the factor obeys. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` → Time Value of Money | A unit of currency now is equivalent to a larger unit later; the factor is the exchange rate. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` → Unit Present Value | The factor is the present value of one unit of currency at a future date. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` → Multiplicativity | With a flat rate, factors for successive periods multiply. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` → Monotonicity | For a positive rate, the factor falls as the payment date moves later. |
  | `Technical Parameter` → Discount Factor → `Technical Principle` → No-Arbitrage Consistency | Factors across dates must be consistent with the market's prices. |
  | `Technical Parameter` → Discount Factor → `Technical Task` | Grouping: the tasks used to compute and apply the factor. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Fix the Valuation Date | State the date to which all cash flows are discounted. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Fix the Payment Date | State the date of each cash flow. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Choose the Rate | Select the rate for the cash flow's risk, currency and maturity. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Choose the Timing Convention | Choose end-of-period, beginning-of-period, mid-year or continuous. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Compute the Factor | Apply the rate and time to the chosen formula. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Apply the Factor to the Cash Flow | Multiply each cash flow by its factor. |
  | `Technical Parameter` → Discount Factor → `Technical Task` → Check the Factor | Verify the date, rate, convention and arithmetic. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` | Grouping: the inputs and derived parameters. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Discount Rate | The rate used to construct the factor. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Time to Payment | The interval from the valuation date to the payment date. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Compounding Period | The period over which the rate is quoted. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Day-Count Convention | The rule that converts dates into year fractions. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Spot Rate | The market rate for a single maturity. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Forward Rate | The rate between two future dates implied by spot rates. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Annuity Factor | The sum of discount factors over a stream. |
  | `Technical Parameter` → Discount Factor → `Technical Parameter` → Growth Factor | The inverse multiplier that carries value forward. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` | Grouping: the data and conventions the factor requires. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` → Rate Convention | Nominal, effective, continuous or periodic. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` → Day-Count Basis | The contract's rule for counting days. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` → Valuation Date | The date to which value is discounted. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` → Payment Date | The date on which the cash flow is paid. |
  | `Technical Parameter` → Discount Factor → `Technical Interface` → Yield Curve | The term structure from which factors are read. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` | Grouping: the conditions the factor must satisfy. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Factor at Zero Equals One | A cash flow at the valuation date has a factor of one. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Positive Factor | A positive rate and time give a positive factor. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Monotonicity in Time | For a positive rate, later cash flows have smaller factors. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Multiplicativity Across Periods | A flat rate makes factors for successive periods multiply. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Term Consistency | The factor's maturity must match the cash flow's date. |
  | `Technical Parameter` → Discount Factor → `Technical Constraint` → Nominal-Real Consistency | The factor and the cash flow must share a price basis. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` | Grouping: the errors the parameter invites. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Wrong Valuation Date | The factor is applied to the wrong interval. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Wrong Day Count | The time exponent does not match the contract. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Flat Rate for All Maturities | One factor cannot represent a term structure. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Nominal-Real Mismatch | The factor and cash flow are on different price bases. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Factor Treated as Probability | A price ratio is mistaken for a likelihood. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Bank Discount Factor Used as Investment Factor | The denominator is face value, not price. |
  | `Technical Parameter` → Discount Factor → `Technical Problem` → Factor Applied to the Wrong Cash Flow | The date or amount is mismatched. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` | Grouping: the determinations about the factor. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Verification` | Grouping: conformance checks. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Verification` → Recompute the Factor | Recompute the factor from the rate, date and convention. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Verification` → Check the Day Count | Check the day-count basis and the year fraction. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Verification` → Check the Convention | Check end-of-period, beginning-of-period, mid-year or continuous. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Verification` → Check Monotonicity and Multiplicativity | Check the factor's shape against its rate and dates. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Validation` | Grouping: adequacy checks. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Validation` → Compare with the Market Discount Function | Check the factor against market prices for the same dates. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Validation` → Reprice a Bond or Swap | Rebuild a traded price from the factors and compare. |
  | `Technical Parameter` → Discount Factor → `Technical Evaluation` → `Validation` → Test Sensitivity to the Rate | Recompute the factor across a plausible rate range. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` | Grouping: the practices that use the factor. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` → Fixed-Income Modelling | Pricing bonds and swaps from a curve of factors. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` → Discounted Cash Flow Valuation | Valuing firms, projects and assets. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` → Lease Accounting | Discounting contractual lease payments. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` → Pension Valuation | Discounting pension liabilities. |
  | `Technical Parameter` → Discount Factor → `Technical Practice` → Project Finance | Discounting cash-flow waterfalls and debt service. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` | Grouping: the family of discount factors. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family | The family of discount factors. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → End-of-Period Factor | A factor applied at the end of each period. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → Beginning-of-Period Factor | A factor applied at the beginning of each period. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → Mid-Year Factor | A factor applied at the middle of the period. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → Continuous Factor | An exponential factor for continuous compounding. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → Spot Discount Factor | A factor read from a spot curve for one maturity. |
  | `Technical Parameter` → Discount Factor → `Technical Element Set` → Discount Factor Family → Forward Discount Factor | A factor implied between two future dates. |
  | `Technical Parameter` → Discount Factor → `Technical Evolution` | Grouping: the historical trajectory. |
  | `Technical Parameter` → Discount Factor → `Technical Evolution` → Present-Value Tables | Printed factor tables for standard rates and maturities. |
  | `Technical Parameter` → Discount Factor → `Technical Evolution` → Closed-Form Factors | Formula-based factors computed from the rate and time. |
  | `Technical Parameter` → Discount Factor → `Technical Evolution` → Curve-Based Discount Functions | Factors read from a term structure. |
  | `Technical Parameter` → Discount Factor → `Technical Evolution` → Stochastic Discount Factors | Factors that price uncertain payoffs across states. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  The concept under evaluation is **Discount Factor**, defined above as *the multiplier that converts a unit of future currency to present value at a chosen rate and timing convention*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

  **Verdicts.** Conceptual Identification — **pass**: distinguished from the rate, the cash flow, the probability, the growth factor, the annuity factor and the bank discount factor. Definitional Clarity — **pass**: the factor is defined by a formula and by the conventions that fix its exponent. Conceptual Determinacy — **pass**: given the rate, date and convention, the factor is exact; the ambiguity lives in the inputs, not in the concept. Internal Consistency — **pass**: the properties, the formulas and the constraints agree. Representational Adequacy — **qualified**: complete for deterministic factors; the stochastic discount factor is a separate reading, not a variant of the root. Purpose Adequacy — **pass**: every leaf serves the computation, application or checking of the factor.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | pass | Separated from rate, cash flow, probability, growth factor, annuity factor and bank discount factor. |
  | Definitional Clarity | pass | Formula and timing conventions are explicit; the exponent is part of the definition. |
  | Conceptual Determinacy | pass | Exact once rate, date and convention are fixed; input ambiguity is not conceptual ambiguity. |
  | Internal Consistency | pass | Unit-at-zero, positivity, monotonicity and multiplicativity agree with the formulas and constraints. |
  | Representational Adequacy | qualified | Complete for deterministic factors; stochastic discount factors are a separate reading. |
  | Purpose Adequacy | pass | Every leaf supports computing, applying or checking the factor. |
END
---

# Discount Factor

> **Discount factor** is the multiplier that converts a unit of currency at a future date into its present value at a chosen rate and timing convention. It is the derived parameter of discounting: the rate and the date determine the factor, and the factor prices every cash flow at that date.

## Formulation

(TBD)

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) (schema owner)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) (evaluation criteria)
- [Financial Discounting](/view.html?p=notes/technica/finance/technique/financial-discounting.md) — the operation the factor serves
- [Discount Rate](/view.html?p=notes/technica/finance/technique/discount-rate.md) — the rate that produces the factor
- [Technique catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — the shared technique shelf this parameter belongs to
- [Fixed-Income Modelling](/view.html?p=notes/technica/finance/modelling/fixed-income-modelling.md) — curve-based factors
- [Money-Market Instrument](/view.html?p=notes/technica/production/industry/finance/asset/money-market-instrument.md) — the bank-discount convention
- Brealey, R. A., Myers, S. C., & Allen, F. (2020). *Principles of corporate finance* (13th ed.). McGraw-Hill.
- Fabozzi, F. J. (2018). *Bond markets, analysis, and strategies* (10th ed.). Pearson.
- [Technica Atlas](/corpus/notes/technica/atlas.html) — the forest this decomposition feeds
