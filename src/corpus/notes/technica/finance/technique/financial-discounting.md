---
tags: [note, technica, finance, firm, investment, discounting, technical-technique, technique]
qa:
 - Why is the discount rate not a property of the cash flow?
 - When is discounting a risky cash flow at the risk-free rate a category error?
 - Why can two projects with equal NPV have different IRRs?
 - Is a lower discount rate always the conservative choice?
 - When does a single flat rate hide the term structure that should price the cash flows?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Financial discounting belongs to the `General Technique` technical element type — a generalized method for performing a class of technical operations.**

  ```text
  Technical Element
  └── Technical Practice
      └── Technical Task
          └── General Technique
              └── Financial Discounting
  ```

  It is general because the same operation — discount a cash flow at a rate consistent with its timing and risk — is applied across valuation practices: project appraisal, security analysis, capital budgeting, lease accounting and liability measurement. It is not a `Constitutive Technique` of a single technical element, and it is not a `Technical Principle`: a principle states a rule the cash flows must satisfy; this is the procedure that applies the rule.

  Boundaries: **compounding** is the inverse operation; **NPV**, **IRR** and **discounted payback** are decision rules built on the result; **depreciation** and **amortization** allocate cost over time and do not discount cash flows. The social, behavioural, argumentative, reinforcement and commercial senses are different operations that share the word; see [Discounting](/glossarium/?t=discounting).

  ### Is the type of this `technical element instance` ambiguous?

  Yes, in a bounded way. The root reading is `General Technique`, but the same operation is also readable as a `Constitutive Technique` when it is embodied in a particular valuation model — a DCF spreadsheet, a bond-pricing engine, a capital-budgeting policy — and as a `Technical Element Set` when it is treated as the family of discrete, continuous, risk-adjusted, certainty-equivalent and curve-based variants. The note takes the general-technique root and records the other readings as branches; it does not split the note into three roots because the operation is the same. It is not ambiguous with compounding, NPV, IRR or the sibling senses of “discounting”.

  ### What is this technical instance?

  > A project with an initial outlay and a stream of future cash flows; a bond with coupons and principal; a lease with contractual payments; a pension liability; a firm's free cash flow. What unifies them is the operation: take each future amount, multiply it by the factor that converts it to today's currency at the chosen rate and timing, and add the results. The technique returns a present value, an NPV, an IRR or a price, depending on the question asked.

  The instance is the operation, not the asset. The project, bond, lease or firm is decomposed by its own note; this note decomposes the technique that values it. The distinction matters because the same asset can be valued with different discounting conventions, and the convention is part of the technique.

  #### The operation

  For a single cash flow `CF_t` at time `t`, with a per-period rate `r`:

  ```text
  PV   = CF_t / (1 + r)^t
  DF_t = 1 / (1 + r)^t
  ```

  The **discount factor** `DF_t` is the present value of one unit of currency at `t`. It is not a probability; it is the market or opportunity-cost price of time, and of risk when the rate is risk-adjusted. See [Discount Factor](/view.html?p=notes/technica/finance/technique/discount-factor.md).

  For a stream:

  ```text
  PV  = Σ CF_t / (1 + r)^t
  NPV = -C_0 + Σ CF_t / (1 + r)^t
  0   = -C_0 + Σ CF_t / (1 + IRR)^t
  ```

  `IRR` is the rate that solves the last equation; it is a derived rate, not the discount rate. Continuous discounting replaces the factor with `exp(-r t)`. Money-market bank discounting uses `P = F (1 - d n / 360)`, with `d` the bank discount yield, `n` the days to maturity and `F` the face value.

  #### The discount rate

  The discount rate is the opportunity cost of capital: the return available on an alternative investment of equivalent risk, currency and maturity. It is not a universal constant, and it is not a property of the cash flow alone. The same cash-flow stream has a different present value under a different rate, and the rate is the part of the operation that carries the economic judgment. See [Discount Rate](/view.html?p=notes/technica/finance/technique/discount-rate.md).

  Three consistencies govern it:

  - **Nominal or real** — nominal cash flows with a nominal rate; real cash flows with a real rate. The Fisher relation is `(1 + i) = (1 + r)(1 + π)`.
  - **Risk** — expected risky cash flows at a risk-adjusted rate, or certainty-equivalent cash flows at the risk-free rate. The two routes should give the same answer only if the risk adjustment is done consistently.
  - **Term** — use the spot rate for each cash flow's maturity; a single flat rate is an assumption, not a measurement.

  The firm's weighted average cost of capital is a starting point for a project of average risk; a project with different risk needs a project-specific rate. The social discount rate is a different object — a normative weighting of future welfare, not a market opportunity cost; see [Social Discounting](/glossarium/?t=social-discounting).

  #### Conventions

  | Convention | Factor | Where it is used |
  | --- | --- | --- |
  | End-of-period | `1 / (1 + r)^t` | Corporate finance, DCF |
  | Beginning-of-period | `1 / (1 + r)^(t - 1)` | Leases, annuities due |
  | Mid-year | `1 / (1 + r)^(t - 0.5)` | Project finance, infrastructure |
  | Continuous | `exp(-r t)` | Derivatives, continuous-time models |
  | Spot curve | `1 / (1 + z_t)^t` | Fixed income |
  | Bank discount | `P = F (1 - d n / 360)` | Money-market bills |

  Money-market **bank discount yield** divides the discount by face value; it understates the true return. The investment yield divides by price. Convert before comparing.

  #### What it does not do

  - It does not remove risk; it prices it only when the rate carries the risk.
  - It does not adjust for inflation by itself; the cash flows and the rate must be on the same basis.
  - It does not forecast; it evaluates a set of cash-flow assumptions.
  - It is not depreciation or amortization; those allocate cost over time.
  - It is not a moral judgment about the future; that is the social-discounting sense.
  - A lower discount rate is not automatically conservative; it raises every present value and can make a marginal project pass.

  #### Common errors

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

  #### Related senses

  The word “discounting” names six operations. This note is the financial one; the others are boundaries:

  - `<Financial>` — this note.
  - `<Social>` — weighting future social welfare; see [Social Discounting](/glossarium/?t=social-discounting).
  - `<Hyperbolic>` — present bias and time inconsistency; see [Hyperbolic Discounting](/glossarium/?t=hyperbolic-discounting).
  - `<Argumentative>` — reducing the weight of a premise; see [Argumentative Discounting](/glossarium/?t=argumentative-discounting).
  - `<Reinforcement>` — the RL discount factor; see [Reinforcement Discounting](/glossarium/?t=reinforcement-discounting).
  - `<Commercial>` — price reduction; see [Commercial Discounting](/glossarium/?t=commercial-discounting).

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one general technique, decomposed to its principles, tasks, methods, parameters, interfaces, constraints, problems, evaluations, practices, variants and historical stages. It does not decompose a particular asset, project, bond or firm; those are decomposed by their own notes. The social, behavioural, argumentative, reinforcement and commercial senses are boundaries, not branches.
  >
  > Stopping rule: a row is terminal when it names a concrete task, method, parameter, convention, error class, check, practice, variant or historical stage.
  >
  > Identity: paths begin at `General Technique`; grouping types are `` `code` ``, instances Title Case; every path is unique and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `General Technique` → Financial Discounting | The general technique that converts future cash flows to present value at a chosen rate, consistently with their timing, risk and currency. |
  | `General Technique` → Financial Discounting → `Technical Principle` | Grouping: the principles the technique obeys. |
  | `General Technique` → Financial Discounting → `Technical Principle` → Time Value of Money | A unit of currency now is equivalent to a larger unit later; the exchange rate is the discount rate. |
  | `General Technique` → Financial Discounting → `Technical Principle` → Cash-Flow Equivalence | Two cash-flow streams with the same present value are equivalent at the chosen rate. |
  | `General Technique` → Financial Discounting → `Technical Principle` → Rate-Cash-Flow Consistency | The discount rate must match the cash flow's currency, inflation basis, risk and timing. |
  | `General Technique` → Financial Discounting → `Technical Principle` → Market Price of Time | In a market, the discount factor is the price of a unit of future currency; absent arbitrage it is positive and consistent across maturities. |
  | `General Technique` → Financial Discounting → `Technical Task` | Grouping: the tasks the technique runs. |
  | `General Technique` → Financial Discounting → `Technical Task` → Identify the Cash Flow Schedule | Fix the amounts, dates, currency and contingencies of the cash flows. |
  | `General Technique` → Financial Discounting → `Technical Task` → Choose the Discount Rate | Select the opportunity cost of capital or required return consistent with the cash flow's risk and maturity. |
  | `General Technique` → Financial Discounting → `Technical Task` → Build the Discount Factors | Convert the rate and timing into a factor for each cash flow. |
  | `General Technique` → Financial Discounting → `Technical Task` → Apply the Discount Factors | Multiply each cash flow by its factor and sum the present values. |
  | `General Technique` → Financial Discounting → `Technical Task` → Interpret the Result | Compare the present value with the cost, price or decision threshold. |
  | `General Technique` → Financial Discounting → `Technical Task` → Check Consistency | Verify the nominal or real basis, risk matching, timing and term structure. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` | Grouping: the generalized methods that implement the operation. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Compounding Inverse | Recover present value from a future value by dividing by the compounding factor. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Discounted Cash Flow | Sum the discounted cash flows of an asset, project or liability. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Continuous Discounting | Use the exponential factor for continuous compounding or continuous-time models. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Spot-Rate Discounting | Discount each cash flow at the spot rate for its maturity rather than a single flat rate. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Annuity and Perpetuity Discounting | Use closed forms for level or growing streams; the growing perpetuity requires the rate to exceed the growth rate. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Mid-Year Discounting | Discount cash flows assumed to arrive mid-period. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Certainty-Equivalent Discounting | Discount certainty-equivalent cash flows at the risk-free rate. |
  | `General Technique` → Financial Discounting → `Technical Task` → `General Technique` → Risk-Adjusted Discounting | Discount expected cash flows at a rate that carries their risk. |
  | `General Technique` → Financial Discounting → `Technical Parameter` | Grouping: the quantities that fix the operation. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Discount Rate | The required return or opportunity cost per period. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Discount Factor | The multiplier applied to a cash flow at a given time. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Compounding Period | The period over which the rate is quoted and compounded. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Valuation Date | The date to which all cash flows are discounted. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Day-Count Convention | The convention that converts dates into year fractions. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Cash Flow Amount and Timing | The amount and date of each cash flow. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Growth Rate | The growth rate of a perpetuity or growing annuity. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Inflation Rate | The expected inflation that separates nominal and real rates. |
  | `General Technique` → Financial Discounting → `Technical Parameter` → Risk Premium | The compensation for the cash flow's risk. |
  | `General Technique` → Financial Discounting → `Technical Interface` | Grouping: the boundaries and inputs the technique requires. |
  | `General Technique` → Financial Discounting → `Technical Interface` → Cash Flow Schedule | The input table of amounts and dates. |
  | `General Technique` → Financial Discounting → `Technical Interface` → Yield Curve or Spot Curve | The term structure of rates used for multi-period cash flows. |
  | `General Technique` → Financial Discounting → `Technical Interface` → Rate Convention | Nominal, effective, continuous or periodic. |
  | `General Technique` → Financial Discounting → `Technical Interface` → Currency and Inflation Basis | The unit and price basis in which the cash flows and rate are expressed. |
  | `General Technique` → Financial Discounting → `Technical Interface` → Payment Timing Convention | End-of-period, beginning-of-period or mid-period. |
  | `General Technique` → Financial Discounting → `Technical Constraint` | Grouping: the conditions the technique must satisfy. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → Nominal-Real Consistency | Nominal cash flows with a nominal rate; real cash flows with a real rate. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → Risk-Rate Consistency | Risky expected cash flows at a risk-adjusted rate, or certainty-equivalent cash flows at the risk-free rate. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → Term-Structure Consistency | Use the rate for each cash flow's maturity; a flat rate is an assumption. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → Positive Discount Factor | A positive rate implies a factor between zero and one for positive time. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → Solvency of a Growing Perpetuity | The discount rate must exceed the growth rate; otherwise the sum diverges. |
  | `General Technique` → Financial Discounting → `Technical Constraint` → No Double Counting of Risk | Do not adjust both the cash flows and the rate for the same risk. |
  | `General Technique` → Financial Discounting → `Technical Problem` | Grouping: the errors and failure modes the technique detects or invites. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Mismatched Nominal and Real Bases | Discounting nominal cash flows at a real rate, or the reverse. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Risk-Free Rate on Risky Cash Flows | Ignoring the risk premium the cash flow requires. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Flat Rate for All Maturities | Hiding the term structure behind a single rate. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Wrong Valuation Date or Timing | Discounting to the wrong date or using the wrong payment convention. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Double-Counted Risk | Adjusting both the cash flows and the rate for the same risk. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Multiple IRRs | A cash-flow stream with more than one sign change can have more than one internal rate of return. |
  | `General Technique` → Financial Discounting → `Technical Problem` → IRR Scale and Timing Failure | Ranking mutually exclusive projects by IRR without regard to scale or timing. |
  | `General Technique` → Financial Discounting → `Technical Problem` → Discount Rate Confused with Growth Rate | Treating the rate and the growth rate as interchangeable, or allowing the rate to fall below growth in a perpetuity. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` | Grouping: the determinations about the result. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Verification` | Grouping: conformance checks. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Verification` → Recompute the Discount Factors | Check the factors against the rate, timing and convention. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Verification` → Reconcile the Cash Flow Schedule | Check that every input cash flow is included once and dated correctly. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Verification` → Check the Rate Convention | Check nominal or real, effective or periodic, and currency consistency. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Verification` → Check the NPV and IRR Arithmetic | Recompute the sums and the root; check the sign and scale. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Validation` | Grouping: adequacy checks. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Validation` → Compare with Market Price or Independent Valuation | Check the result against an external benchmark. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Validation` → Test Sensitivity to the Discount Rate | Re-run the valuation across a plausible rate range. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Validation` → Back-Test the Decision Outcome | Compare the decision with the realized outcome, where available. |
  | `General Technique` → Financial Discounting → `Technical Evaluation` → `Validation` → Reconcile with Realized Cash Flows | Compare projected and actual cash flows to locate valuation error. |
  | `General Technique` → Financial Discounting → `Technical Practice` | Grouping: the practices that embody the technique. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Investment Valuation | DCF valuation of firms, projects and assets. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Fixed-Income Modelling | Pricing bonds and other debt instruments at a yield or curve. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Capital Budgeting | NPV, IRR and discounted payback for project selection. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Project Finance | Discounting cash-flow waterfalls and debt service. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Lease and Pension Valuation | Discounting contractual liabilities. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Cost-Benefit Analysis | Discounting public projects; the social discount rate is a boundary sense. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Capital Budgeting → NPV Rule | Accept a project when the present value of inflows exceeds the outlay. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Capital Budgeting → IRR Rule | Accept a project when the internal rate of return exceeds the required return, subject to scale and timing checks. |
  | `General Technique` → Financial Discounting → `Technical Practice` → Capital Budgeting → Discounted Payback Rule | Compare the time to recover the outlay on a present-value basis. |
  | `General Technique` → Financial Discounting → `Technical Element Set` | Grouping: the family of financial discounting variants. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set | The family of financial discounting methods. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Discrete Discounting | End-of-period or beginning-of-period factors at a quoted periodic rate. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Continuous Discounting Variant | Exponential factors at a force of interest. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Risk-Adjusted Discounting Variant | Expected cash flows at a risk-adjusted rate. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Certainty-Equivalent Discounting Variant | Certainty-equivalent cash flows at the risk-free rate. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Spot-Curve Discounting | Factors read from a term structure. |
  | `General Technique` → Financial Discounting → `Technical Element Set` → Discounting Variant Set → Flat-Rate Discounting | One rate for all maturities, as a simplifying assumption. |
  | `General Technique` → Financial Discounting → `Technical Evolution` | Grouping: the historical trajectory. |
  | `General Technique` → Financial Discounting → `Technical Evolution` → Simple Present Value | The inverse of compound interest. |
  | `General Technique` → Financial Discounting → `Technical Evolution` → Discounted Cash Flow Valuation | The extension to multi-period asset and project cash flows. |
  | `General Technique` → Financial Discounting → `Technical Evolution` → NPV and IRR | The decision-rule formalization. |
  | `General Technique` → Financial Discounting → `Technical Evolution` → Continuous and Stochastic Discounting | The extension to continuous time and uncertainty. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  The concept under evaluation is **Financial Discounting**, defined above as *the general technique that converts a future cash flow into its present value at a chosen rate, consistently with the cash flow's timing, risk and currency*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

  **Verdicts.** Conceptual Identification — **pass**: distinguished from compounding (the inverse operation), from NPV and IRR (decision rules built on the result), from depreciation and amortization (accounting allocations), and from the social, behavioural, argumentative, reinforcement and commercial senses. Definitional Clarity — **pass**: the operation, discount factor, rate and timing conventions are stated operationally, and the decision rules are separated from the conversion. Conceptual Determinacy — **qualified**: the conversion is exact once the rate and cash-flow basis are fixed, but the technique does not determine its own rate; the rate is an input that carries a judgment the technique cannot make. Internal Consistency — **pass**: the present-value, NPV and IRR formulas use the same factors, and the constraints require the rate and cash-flow bases to match. Representational Adequacy — **qualified**: complete for deterministic cash flows at a known rate; uncertainty enters only through a risk-adjusted rate or certainty equivalents, and real options and stochastic discounting are separate readings. Purpose Adequacy — **pass**: the technique exists to convert future cash flows to present value and to support valuation and decision rules; every leaf serves that conversion.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | pass | Separated from compounding, from NPV and IRR, from depreciation and from the sibling senses of “discounting”. |
  | Definitional Clarity | pass | Operation, factor, rate and timing conventions are stated operationally; the decision rules are marked as derived. |
  | Conceptual Determinacy | qualified | The conversion is exact for fixed inputs, but the discount rate is not determined by the technique; the rate is an economic judgment. |
  | Internal Consistency | pass | Present value, NPV and IRR share one factor; the constraints enforce nominal-real, risk and term consistency. |
  | Representational Adequacy | qualified | Complete for deterministic cash flows at a known rate; uncertainty needs a risk-adjusted rate or certainty equivalents, and real options are outside the root. |
  | Purpose Adequacy | pass | Every leaf serves the conversion from future cash flows to present value or a decision rule built on it. |
END
---

# Financial Discounting

> **Financial discounting** is the general technique that converts a future cash flow into its present value at a chosen rate — the inverse of compounding. It is one operation with three inputs: a cash-flow schedule, a discount rate and a timing convention. Everything difficult about it lies in choosing the rate and keeping it consistent with the cash flows.

## Formulation

(TBD)

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) (schema owner)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) (evaluation criteria)
- [Technique catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — the shared technique shelf this note belongs to
- [Dollar-Cost Averaging](/view.html?p=notes/technica/finance/investment/dollar-cost-averaging.md) — a sibling investment technique
- [Discount Rate](/view.html?p=notes/technica/finance/technique/discount-rate.md) — the parameter the technique uses
- [Discount Factor](/view.html?p=notes/technica/finance/technique/discount-factor.md) — the multiplier the technique applies
- [Fixed-Income Modelling](/view.html?p=notes/technica/finance/modelling/fixed-income-modelling.md) — discounting at a yield or curve
- [Money-Market Instrument](/view.html?p=notes/technica/production/industry/finance/asset/money-market-instrument.md) — the bank-discount convention
- [Investment](/view.html?p=notes/social/dynamic/finance/investment.md) — the economic reading of investment
- [Firm Finance](/view.html?p=notes/technica/finance/corporate/readme.md) — the finance shelf
- Brealey, R. A., Myers, S. C., & Allen, F. (2020). *Principles of corporate finance* (13th ed.). McGraw-Hill.
- Damodaran, A. (2012). *Investment valuation* (3rd ed.). Wiley.
- Fisher, I. (1930). *The theory of interest*. Macmillan.
- Fabozzi, F. J. (2018). *Bond markets, analysis, and strategies* (10th ed.). Pearson.
- [Technica Atlas](/corpus/notes/technica/atlas.html) — the forest this decomposition feeds
