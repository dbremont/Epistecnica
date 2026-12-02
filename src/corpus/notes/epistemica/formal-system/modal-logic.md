---
tags: [note, formal-system, logical-formalism]
---

# Modal Logic

> **Modal Logic** is a formal system of logic that extends **classical propositional and predicate logic** by introducing **modal operators** that express **necessity** and **possibility** within a given logical framework. It provides a way to reason about **modes of truth**, such as statements that are **necessarily true** or **possibly true** across different **possible worlds**.

> **Modalities:** Concepts in modal logic such as **necessity** (□) and **possibility** (◇), used to express modal concepts like necessity, possibility, and belief.

> **Necessity:** A proposition is necessary if it is true in every possible world.

> **Possibility:** A proposition is possible if it is true in at least one possible world.

## Modal Logic Systems

> aka. Flavors.

> A **modal logic system** is a **formal logical framework** that extends classical logic by introducing special operators—typically **□ (necessity)** and **◇ (possibility)**—and defines **rules and axioms** that determine how those operators behave.

### Structure

> A **modal logic system** is a set of:

**Syntax**: A language built on classical logic plus modal operators like:

- $\Box \varphi$: “It is necessarily the case that $\varphi$”
- $\Diamond \varphi$: “It is possibly the case that $\varphi$”

**Axioms and Inference Rules**: A specific collection of **modal axioms** (e.g., $\Box p \rightarrow$p) and **rules of inference** (e.g., Modus Ponens, Necessitation) that define the logical system's properties.

**Semantics** (usually Kripke semantics): A model-theoretic interpretation based on:

- A set of **possible worlds**
- An **accessibility relation** between those worlds
- A **valuation** of propositions in each world

### List of Systems

| **System** | **Plain Description** | **Key Axiom(s)** |
| --- | --- | --- |
| **K** | Basic logic for talking about necessity and possibility, with no assumptions. | $\Box(p \rightarrow q) \rightarrow (\Box p \rightarrow \Box q)$ |
| **T** | If something is necessary, then it must also be true. | $\Box p \rightarrow p$ |
| **D** | If something must happen, then it must be at least possible. | $\Box p \rightarrow \Diamond p$ |
| **B** | If something is true, then it is necessarily possibly true. | $p \rightarrow \Box \Diamond p$ |
| **K4** | If something is necessary, it stays necessary in every further possible situation. | $p\Box p \rightarrow \Box \Box p$ |
| **K5** | If something is possible, it remains possible in all accessible worlds. | $\Diamond p \rightarrow \Box \Diamond p$ |
| **S4** | Necessity is stable: if it’s necessary, then it’s necessarily necessary. | T + K4 |
| **S5** | All situations are equally accessible: necessity and possibility are globally valid. | T + K5 |
| **S4.2** | If something might become necessary, then it’s necessarily possible. | $\Diamond \Box p \rightarrow \Box \Diamond p$ |
| **GL** | Models provability: if a proof implies something, then that something is provable. | $\Box(\Box p \rightarrow p) \rightarrow \Box p$ |

## Semantic Model

> In **modal logic**, **semantic models** provide the formal basis for evaluating the truth of modal formulas—those involving necessity ($\Box$) and possibility ($\Diamond$). The most widely used semantic framework is **Kripke semantics**, but others exist (algebraic, neighborhood, topological, etc.), especially for non-normal modal logics.

List:

- **Kripke Semantics (Possible Worlds Semantics)**: Worlds + accessibility
- **Neighborhood Semantics**:  Sets of acceptable propositions
- **Algebraic Semantics**:  Boolean algebra with modal operators
- **Topological Semantics**: Modal operators as interior/closure operators
- **Relational Semantics for Predicate Modal Logic**: Varying domains across worlds

## General Formulation

| **Symbol** | **Name** | Description |
| --- | --- | --- |
| $\Box \varphi$ | Necessarily $\varphi$ | φ is true in all possible worlds accessible from the current one. |
| $\Diamond \varphi$ | Possibly $\varphi$ | φ is true in at least one accessible possible world. |
| $R \subseteq W \times W$ | Accessibility relation | A relation describing which worlds are reachable from which (used in Kripke semantics). |
| $\mathcal{M} = \langle W, R, V \rangle$ | Kripke Model | A structure defining a modal logic world: set of worlds $W$, accessibility $R$, and valuation $V$. |
| $V(p) \subseteq W$ | Valuation function | Maps each atomic proposition $p$ to the set of worlds where it is true. |
| $\vDash \varphi$ | Satisfaction | Used to express that a formula $\varphi$ is true (valid) in a model or world. |
| □True / □⊤ | Necessary truth | A statement that is true in all possible worlds. |
| ◇False / ◇⊥ | Possible falsity | A statement that is false in at least one accessible world. |
| Contingent $\varphi$ | — | φ is true in some worlds and false in others—not necessary or impossible. |
| Valid formula | Modal theorem | A formula that is true in all worlds of all models (provable using modal axioms). |
| Satisfiable formula | — | A formula that is true in at least one world of at least one model (not necessarily valid). |

## Related

- [Kripke Semantics](kripke-semantics.md)
- [Semantics](semantics.md)

## References

- https://en.wikipedia.org/wiki/Modal_logic
- https://plato.stanford.edu/entries/logic-modal/
- https://en.wikipedia.org/wiki/Metaphysical_necessity
- https://plato.stanford.edu/entries/logic-modal-origins/
