---
tags: [note, finance, quantitative-finance, investment]
---

# Quantitative Finance

> A note on Quantitative Finance and Investment.

> There are many vague ideas in finance. Always ask how precise a claim is. What looks like mysticism often reflects incomplete reasoning—so keep asking *why*.

## Index

- [Financial Market](/view.html?p=notes/technica/finance/quantitative-finance/financial-market.md) — the market ontology: market space, investment mechanisms, actors, processes, cycles, phenomena and documented regularities.
- [Technique](/view.html?p=notes/technica/finance/quantitative-finance/technique/readme.md) — the technique space, the quantitative method families and the [Factor Model](/view.html?p=notes/technica/finance/quantitative-finance/technique/factor-model.md).
- [Computational Financial Agent (CFA)](/view.html?p=notes/technica/finance/quantitative-finance/computational-financial-agent.md) — the agent the model is built for.
- [Research](/view.html?p=notes/technica/finance/quantitative-finance/research.md) — the open questions and raw agenda.
- Conceptual model: [Price](/view.html?p=notes/technica/finance/quantitative-finance/price.md), [Stock Price](/view.html?p=notes/technica/finance/quantitative-finance/stock-price.md), [Bond Market](/view.html?p=notes/technica/finance/quantitative-finance/bond-market.md), [Stock Market](/view.html?p=notes/technica/finance/quantitative-finance/stock-market.md), [Bond](/view.html?p=notes/technica/production/industry/finance/asset/bond.md).
- [Fixed-Income Modelling](/view.html?p=notes/technica/finance/quantitative-finance/fixed-income-modelling.md) — the practice that prices, measures and stresses a debt position.

## Formulation

> What is the fundamental problem of Quantitative Finance? **The fundamental problem of Quantitative Finance is the *valuation and risk management of uncertain future cash flows in an arbitrage-free, stochastic, and incomplete market.***
>

> What is the fundamental problem of Investment? **The fundamental problem of Investment is the *optimal  allocation of scarce capital across a universe of risky assets over  time, with the goal of maximizing future utility, under uncertainty,  constraints, and competition from other agents.***
>

| Concept | Nature | Function / Role |
| --- | --- | --- |
| Financial Product | Packaged offering | Provides access to investment, risk, or savings in a ready-to-use form |
| Financial Instrument | Legal/contractual unit | Represents specific financial claims or obligations; building block of products |
| Financial Mechanism | Process/system | Enables functioning of products/instruments; guides allocation or risk transfer |

## Environment

> This is the unifying perspective for a Computational Financial Agent. It frames the entire endeavor as a **sequential decision-making problem under uncertainty, played against nature and other strategic agents.**
>

Elements:

- **The Agent (Our CFA):** A goal-directed, learning system. Its "brain" is the **Intelligence** and **Action Generation** layers.
- **The Market (The Environment):** A complex, adaptive, stochastic system that generates price and information streams.

## Problem Space Meta Structure

> We need a model of the world (**Financial Markets, …**) - and a toolbox to act on that model to aid financial decisions - with  an integrated feedback loop - under constraint a risk management model.
>

> The *meta-structure* frames the universal components across all quantitative finance problems:
>
1. **State Space:** Prices, cash flows, volatilities, liquidity, states of the world, financial market states, ….
2. **Uncertainty Structure**
    - Stochastic processes (GBM, jump processes, stochastic volatility).
    - Probability measures (real-world (P), risk-neutral (Q)).
3. **Objective Function**
    - Utility maximization
    - Risk minimization
    - Sharpe ratio
    - Tracking error
    - Hedging error
    - Pricing consistency
4. **Constraints:** Capital, leverage, risk limits, liquidity, regulations.
5. **Instruments & Actions**
    - Buy, sell, hedge, rebalance, borrow, lend.
    - Use of derivatives, structured products, funding decisions.
6. **Feedback Loop**
    - New information → update model → update positions → repeat.

## Finance Areas

| Area | Core object | Main question |
| --- | --- | --- |
| **Asset Pricing** | Securities | What determines equilibrium prices and expected returns? |
| **Valuation** | Firms/assets | What is this worth given future cash flows? |
| **Portfolio Theory** | Collections of assets | How should capital be allocated under risk? |
| **Corporate Finance** | Firms | How do firms make investment and financing decisions? |
| **Derivatives Pricing** | Contingent claims | How price contracts whose value depends on future states? |
| **Risk Management** | Uncertainty/exposure | How measure and control financial risk? |
| **Market Microstructure** | Trading process | How do orders, liquidity, and information create prices? |
| **General Equilibrium Finance** | Economy + markets | How are asset prices determined when all agents interact? |
| **Intertemporal Asset Pricing** | Dynamic economies | How do prices evolve through time under changing opportunities? |
| **Consumption-Based Asset Pricing** | Investor preferences | How does marginal utility determine asset prices? |
| **Information Economics** | Information asymmetry | How does private information affect markets and prices? |
| **Behavioral Finance** | Investor psychology | How do biases and limits to rationality affect prices? |
| **Financial Econometrics** | Financial data | How infer models and test theories from market data? |
| **Stochastic Processes in Finance** | Random evolution of prices | How mathematically model uncertainty over time? |
| **Mathematical Finance** | Probability + markets | What mathematical structures describe financial systems? |
| **Financial Networks** | Interconnected institutions | How does systemic risk emerge from connections? |
| **Banking Theory** | Financial intermediaries | Why do banks exist and how do they create credit? |
| **Monetary Finance** | Money and liquidity | How do money, interest rates, and central banks affect assets? |
| **Information-Based Asset Pricing** | Signals/news | How does information become incorporated into prices? |
| **Experimental Finance** | Human decision-making | How do real agents behave in financial environments? |
| **Computational Finance** | Algorithms/models | How simulate and solve complex financial systems? |

## QA

### What is the relation between Finance and Investment?

> Investments is a subdomain of Finance that deals with allocating capital into assets, instruments, or ventures with the objective of generating future returns, while Finance is a broader domain that deals with the creation, management, pricing, transfer, and governance of money, capital, and risk across an entire economic or organizational system.
>

### Why a Formal Financial Agent (and not a human) as the Core Agential Construct to Handle Financial Decision?

A **formal Financial Agent** is a *conceptual and/or computational architecture* designed to make financial decisions that are:

- **explicit** — all assumptions and rules are formally specified
- **measurable** — performance and errors can be quantified
- **auditable** — decisions can be traced and justified
- **systematic** — consistent across time and conditions
- **reproducible** — the same inputs yield the same actions
- **stress-testable** — behaviors can be evaluated under extreme scenarios
- **improvable** — models and policies can be upgraded using evidence
- **risk-disciplined** — constraints and limits are enforced mechanically

The primary role of humans should not be to act as financial agents themselves, but to **design, supervise, evaluate, and evolve** formal Financial Agents that *do* meet these requirements.

## References

- https://en.wikipedia.org/wiki/Financial_economics
- https://en.wikipedia.org/wiki/Mathematical_finance
- [Bibliography](/view.html?p=notes/technica/finance/quantitative-finance/readme.md#sec-bibliography) — the papers, books and journals.
