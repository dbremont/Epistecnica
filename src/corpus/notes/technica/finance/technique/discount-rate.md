---
tags: [note, technica, finance, firm, investment, discounting, technical-parameter, technique]
qa:
 - Why is the discount rate not a property of the cash flow?
 - When is the weighted average cost of capital the wrong rate for a project?
 - How does a nominal rate differ from a real rate?
 - Why does a single flat rate hide the term structure?
 - When is a lower discount rate not the conservative choice?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Discount rate belongs to the `Technical Parameter` technical element type — a variable whose value characterizes or controls a technical object or process.**

  ```text
  Technical Element
  └── Technical Parameter
      └── Discount Rate
  ```

  It is a parameter, not a `General Technique`: discounting is the procedure, and the rate is one of its inputs. It is not a `Technical Principle`: a principle states a rule, while the rate is a quantity chosen for a valuation. It becomes a `Constitutive Technique` only through the model that uses it — a DCF, a bond pricer, a regulatory cost-of-capital determination — and even there it is the parameter, not the model.

  Boundaries: **discount factor** is the derived multiplier; **growth rate** is a different parameter; **IRR** is a rate solved from the cash flows, not chosen; **coupon rate** is a contractual payment rate, not a discount rate; **yield** is a market rate that can serve as a discount rate but is not synonymous with it; **social discount rate** is a normative welfare parameter, not a market opportunity cost. See [Financial Discounting](/view.html?p=notes/technica/finance/technique/financial-discounting.md) for the operation these parameters feed.

  ### Is the type of this `technical element instance` ambiguous?

  No at the root: the discount rate is a `Technical Parameter`. The ambiguity is in the readings, not the type. A particular rate can be read as a member of a `Technical Element Set` — the family of risk-free, WACC, CAPM, build-up, spot, forward, real and nominal rates — and a valuation model's use of the rate can be read as a `Constitutive Technique` of that model. The note keeps the parameter root and records the rate families as a set branch; it does not treat the model or the family as a rival root.

  ### What is this technical instance?

  > A WACC, a project-specific required return, a risk-free rate plus a spread, a spot rate for a maturity, a real rate. What unifies them is the role: each is the exchange rate between a unit of currency now and a unit of currency at the cash flow's date, adjusted for the risk and price basis of that cash flow.

  The rate is not observed in the cash flow. It is estimated from a market, a model or a policy, and the same cash-flow stream has a different present value under each estimate. That is why the rate is the part of discounting that carries the economic argument.

  #### What the rate is

  The discount rate is the return an investor could earn on an alternative investment of equivalent risk, currency and maturity. It is the **opportunity cost of capital**: the return forgone by committing funds to this cash flow instead of the next best use. In a market, it is also the price of time and risk — the rate at which future currency is exchanged for present currency.

  Three dimensions fix it:

  - **Risk** — a riskier cash flow needs a higher expected return, not because risk is desirable but because the investor must be compensated for bearing it.
  - **Time** — a cash flow further in the future is exposed to more uncertainty and more opportunity cost, so the rate is usually quoted per period and applied to the date.
  - **Price basis** — nominal cash flows need a nominal rate; real cash flows need a real rate. The Fisher relation is `(1 + i) = (1 + r)(1 + π)`.

  The rate is not a forecast of the cash flow's return. It is the hurdle the cash flow must clear for the valuation to justify the investment.

  A lower rate is not the conservative choice. It raises the present value of every future cash flow, so it can make a marginal project pass and a risky project look safer than it is. Conservatism in a valuation comes from the cash-flow assumptions and the risk adjustment, not from lowering the rate.

  #### How the rate is built

  A rate is assembled from components, and the components must match the cash flow:

  - **Risk-free base** — the government curve for the currency and maturity, or the closest available proxy.
  - **Risk premium** — the compensation for the cash flow's risk, estimated from a factor model, a build-up, a comparable-company analysis or a market spread.
  - **Price basis** — the nominal or real convention, and the currency.
  - **Tax** — the after-tax cost of debt where the valuation is on an after-tax basis.

  The weighted average cost of capital combines the after-tax cost of debt and the cost of equity at target weights. It is the right rate for a firm or a project of average risk; it is the wrong rate for a project whose risk differs from the firm's.

  #### Rate families

  | Family | Construction | Use |
  | --- | --- | --- |
  | Risk-free rate | Government curve for the currency and maturity | Discount certainty-equivalent cash flows; base for a build-up |
  | CAPM required return | Risk-free rate plus beta times the market risk premium | Equity cash flows |
  | WACC | Weighted average of after-tax cost of debt and cost of equity | Firm or average-risk project |
  | Build-up rate | Risk-free rate plus equity, size, industry or country premia | Private or unlisted cash flows |
  | Spot rate | Market rate for a single maturity | Each cash flow at its own date |
  | Forward rate | Rate between two future dates implied by spot rates | Rollover or forward-starting cash flows |
  | Real rate | Nominal rate deflated by expected inflation | Real cash flows |
  | Hurdle rate | Management's minimum required return | Capital allocation, subject to risk consistency |

  #### What it is not

  - It is not the cash flow's growth rate. Growth affects the cash flows; the discount rate converts them.
  - It is not the IRR. The IRR is the rate that sets NPV to zero; the discount rate is the rate the investor requires.
  - It is not the coupon rate. A coupon is a contractual payment; the discount rate is the valuation's opportunity cost.
  - It is not the yield on a bond unless the bond's cash flows and the valuation are being priced at that yield.
  - It is not the discount factor. The factor is the rate applied to a date; the rate is the input.
  - It is not the social discount rate. The social rate weights welfare; the market rate prices capital.

  #### Common errors

  | Error | Why it is wrong | Fix |
  | --- | --- | --- |
  | WACC applied to every project | It prices the firm's average risk, not the project's risk | Use a project-specific rate |
  | Nominal cash flows at a real rate | The units do not match | Match nominal with nominal, real with real |
  | Risk-free rate on risky cash flows | The rate has no risk premium | Use a risk-adjusted rate or certainty equivalents |
  | One flat rate for all maturities | It hides the term structure | Use spot rates per maturity |
  | IRR used as the discount rate | IRR is solved from the cash flows; the rate is chosen | Keep the two distinct |
  | Coupon rate used as the discount rate | A coupon is a payment, not the opportunity cost | Use the market yield or required return |
  | Rate below growth in a perpetuity | The present value diverges | Require the rate to exceed growth |
  | Ignoring taxes in the cost of debt | The after-tax cost is lower than the coupon | Use the after-tax rate on an after-tax basis |
  | A market rate used silently for a social project | The market rate prices capital, not welfare | State the social-rate choice and its norm |

  #### Related parameters

  - [Discount Factor](/view.html?p=notes/technica/finance/technique/discount-factor.md) — the factor the rate produces for a date.
  - [Inflation](/view.html?p=notes/social/coordinator/price/phenomena/inflation.md) — the price-basis change that separates nominal and real rates.
  - **Growth Rate** — the rate at which cash flows grow, not the rate at which they are discounted.
  - **Risk Premium** — the component of the rate that compensates for risk.
  - **IRR** — the rate solved from the cash flows, not the chosen discount rate.
  - **Social Discount Rate** — the normative boundary sense; see [Social Discounting](/glossarium/?t=social-discounting).

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one technical parameter, decomposed to its principles, estimation tasks, components, interfaces, constraints, errors, evaluations, practices and rate families. It does not decompose a particular firm, project or bond; those are decomposed by their own notes.
  >
  > Stopping rule: a row is terminal when it names a component rate, a task, a constraint, an error class, a check, a practice or a rate family.
  >
  > Identity: paths begin at `Technical Parameter`; grouping types are `` `code` ``, instances Title Case; every path is unique and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Parameter` → Discount Rate | The per-period opportunity cost or required return used to convert future cash flows to present value. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` | Grouping: the principles the parameter obeys. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` → Time Value of Money | A unit of currency now is equivalent to a larger unit later; the exchange rate is the discount rate. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` → Opportunity Cost of Capital | The rate is the return available on the next best investment of equivalent risk. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` → Risk-Return Tradeoff | A riskier cash flow requires a higher expected return. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` → Term Structure of Interest Rates | Rates differ by maturity; the rate for a cash flow should match its date. |
  | `Technical Parameter` → Discount Rate → `Technical Principle` → Fisher Relation | The nominal rate combines the real rate and expected inflation. |
  | `Technical Parameter` → Discount Rate → `Technical Task` | Grouping: the tasks used to choose the rate. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Identify the Cash Flow's Risk | Classify the cash flow by the risk it carries. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Identify the Cash Flow's Currency and Price Basis | Fix the currency and the nominal or real basis. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Identify the Cash Flow's Maturity | Match the rate to the cash flow's date. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Select the Rate Family | Choose a risk-free, CAPM, WACC, build-up, spot or forward construction. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Estimate the Components | Estimate the risk-free base, premium, inflation and tax components. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Convert to the Valuation Basis | Convert nominal or real, currency and tax conventions. |
  | `Technical Parameter` → Discount Rate → `Technical Task` → Check the Rate Against the Cash Flow | Verify risk, term, currency and price-basis consistency. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` | Grouping: the components and related parameters. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Risk-Free Rate | The base return on a default-free asset for the currency and maturity. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Risk Premium | The compensation for the cash flow's risk. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Inflation Rate | The expected change in the price level. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Real Rate | The rate net of expected inflation. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Nominal Rate | The rate including expected inflation. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Tax Rate | The tax rate applied to the relevant cash-flow or financing basis. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Growth Rate | The growth rate of the cash flows, not the rate that discounts them. |
  | `Technical Parameter` → Discount Rate → `Technical Parameter` → Discount Factor | The multiplier the rate produces for a date. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` | Grouping: the data and boundaries the rate requires. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` → Yield Curve | The term structure of market rates. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` → Market Data | Comparable returns, spreads, betas and risk premia. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` → Project Risk Profile | The risk classification of the cash flow. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` → Currency | The currency in which the cash flow and rate are expressed. |
  | `Technical Parameter` → Discount Rate → `Technical Interface` → Tax Regime | The tax rules that determine the after-tax basis. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` | Grouping: the conditions the rate must satisfy. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → Risk-Rate Consistency | The rate must carry the risk of the cash flow it discounts. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → Nominal-Real Consistency | Nominal cash flows with a nominal rate; real cash flows with a real rate. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → Term Consistency | The rate must match the cash flow's maturity. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → Currency Consistency | The rate and the cash flows must be in the same currency. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → No Double Counting of Risk | Do not adjust both the cash flows and the rate for the same risk. |
  | `Technical Parameter` → Discount Rate → `Technical Constraint` → Rate Exceeds Growth in a Perpetuity | The present value of a growing perpetuity diverges when the rate is at or below growth. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` | Grouping: the errors the parameter invites. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → WACC Applied to Every Project | The firm's average risk is not the project's risk. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Nominal Cash Flows at a Real Rate | The units do not match. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Risk-Free Rate on Risky Cash Flows | The rate omits the risk premium. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Flat Rate for All Maturities | The term structure is hidden. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → IRR Used as the Discount Rate | A solved rate is confused with a chosen rate. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Coupon Rate Used as the Discount Rate | A payment rate is confused with an opportunity cost. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Rate Below Growth in a Perpetuity | The valuation diverges. |
  | `Technical Parameter` → Discount Rate → `Technical Problem` → Ignoring Taxes in the Cost of Debt | The after-tax cost is understated. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` | Grouping: the determinations about the rate. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Verification` | Grouping: conformance checks. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Verification` → Check the Rate's Basis | Check nominal or real, currency and tax conventions. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Verification` → Check the Rate's Term | Check that the rate matches each cash flow's maturity. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Verification` → Check the Rate's Currency | Check that the rate and cash flows share a currency. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Verification` → Check the Rate's Risk | Check that the risk premium matches the cash flow. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Validation` | Grouping: adequacy checks. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Validation` → Compare with Market or Independent Estimate | Compare the rate with a market yield, a peer estimate or a regulatory determination. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Validation` → Test Sensitivity to the Rate | Re-run the valuation across a plausible rate range. |
  | `Technical Parameter` → Discount Rate → `Technical Evaluation` → `Validation` → Back-Test the Decision | Compare the decision with the realized outcome. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` | Grouping: the practices that use the parameter. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Investment Valuation | DCF valuation of firms, projects and assets. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Capital Budgeting | Project selection under NPV, IRR and discounted payback. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Fixed-Income Modelling | Bond and curve pricing at a yield or spot rate. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Project Finance | Discounting cash-flow waterfalls and debt service. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Regulatory Cost of Capital | Setting allowed returns for regulated utilities. |
  | `Technical Parameter` → Discount Rate → `Technical Practice` → Cost-Benefit Analysis | Public-project appraisal; the social discount rate is a boundary. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` | Grouping: the family of discount-rate constructions. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set | The family of discount-rate constructions. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Risk-Free Rate Variant | A default-free rate for a currency and maturity. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → WACC Variant | A weighted average of after-tax debt and equity costs. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → CAPM Required Return | Risk-free rate plus beta times the market risk premium. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Build-Up Rate | Risk-free rate plus equity, size, industry or country premia. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Spot Rate | A market rate for a single maturity. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Forward Rate | A rate between two future dates implied by spot rates. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Real Rate Variant | A rate net of expected inflation. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Nominal Rate Variant | A rate including expected inflation. |
  | `Technical Parameter` → Discount Rate → `Technical Element Set` → Rate Family Set → Hurdle Rate | A management-set minimum required return. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  The concept under evaluation is **Discount Rate**, defined above as *the per-period opportunity cost or required return used to convert future cash flows to present value*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

  **Verdicts.** Conceptual Identification — **pass**: distinguished from the cash flow, the growth rate, the IRR, the coupon rate, the discount factor and the social discount rate. Definitional Clarity — **pass**: the rate is defined by its role as an opportunity cost, and its components and conventions are stated. Conceptual Determinacy — **qualified**: the parameter is determinate in role but not in value; the technique cannot choose the rate, and the note does not pretend it can. Internal Consistency — **pass**: the components, the Fisher relation and the constraints agree. Representational Adequacy — **qualified**: complete for market opportunity-cost rates; the social and behavioural readings are boundaries rather than variants. Purpose Adequacy — **pass**: every leaf serves the selection, checking or use of the rate.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | pass | Separated from cash flow, growth rate, IRR, coupon rate, discount factor and social rate. |
  | Definitional Clarity | pass | Defined as an opportunity cost with named components, conventions and constraints. |
  | Conceptual Determinacy | qualified | The role is determinate; the value is an estimate, not a derivation from the cash flow. |
  | Internal Consistency | pass | Components, Fisher relation and constraints agree; no component double-counts risk. |
  | Representational Adequacy | qualified | Complete for market rates; social and behavioural rates are boundaries, not members. |
  | Purpose Adequacy | pass | Every leaf supports estimating, checking or applying the rate. |
END
---

# Discount Rate

> **Discount rate** is the per-period return used to convert a future cash flow to present value — the opportunity cost of capital for that cash flow. It is a parameter of the discounting technique, not a property of the cash flow, and its selection carries the economic judgment the arithmetic cannot supply.

## Formulation

(TBD)

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) (schema owner)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) (evaluation criteria)
- [Financial Discounting](/view.html?p=notes/technica/finance/technique/financial-discounting.md) — the operation the rate feeds
- [Discount Factor](/view.html?p=notes/technica/finance/technique/discount-factor.md) — the multiplier the rate produces
- [Technique catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — the shared technique shelf this parameter belongs to
- [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md) — the wider finance reading
- [Fixed-Income Modelling](/view.html?p=notes/technica/finance/modelling/fixed-income-modelling.md) — spot, forward and yield-curve rates
- Brealey, R. A., Myers, S. C., & Allen, F. (2020). *Principles of corporate finance* (13th ed.). McGraw-Hill.
- Damodaran, A. (2012). *Investment valuation* (3rd ed.). Wiley.
- Fisher, I. (1930). *The theory of interest*. Macmillan.
- [Technica Atlas](/corpus/notes/technica/atlas.html) — the forest this decomposition feeds
