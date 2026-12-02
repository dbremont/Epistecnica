---
tags: [note, formal-system, logical-formalism]
---

# Classical Logic

> In this note, we will explore **Classical Logical Systems**—such as Zero-Order (Propositional) Logic, First-Order (Predicate) Logic, and Second-Order Logic—focusing on their representation power and inference mechanisms.

> Representation + Computation + Logical Systems.

## Meta

> Evaluation Framework.

### **✅** Evaluation

> What is my **epistemic assessment** of this topic? How well do I understand this subject?

| **Meta-Dimension** | **Note** |
| --- | --- |
| **Note Quality** | … |
| **Completeness** | … |
| **Coherence & Structure** | … |
| **Epistemic Self-Assessment** | … |
| **Should I Reorganize This -in My Content Forest?** |  |
| **What’s my study Strategy? Should I Change It?** |  |

### **🌌** Signature

> A comprehensive list of aspects to cover in order to understand a topic.

| Aspect | Description |
| --- | --- |
| **Nucleus (Deepest Essence) 🧬** | Classical Logic is the formal system that **describes possible states of the world through propositions and their truth relationships**, enabling rigorous reasoning and deduction. Its essence is **truth-preserving inference**. |
| **Evidentia (Evidence) 📊** | Verified through **formal proofs, truth tables, natural deduction, and model-theoretic analysis**. Its claims are mathematically and semantically demonstrable; correctness is validated by logical consistency. |
| **Telos (Intent) 🎯** | To **formalize reasoning**, clarify arguments, detect inconsistencies, and enable mechanizable deduction. It aims to provide a **framework for precise thought**, underpinning mathematics, computation, and rational inquiry. |
| **Gnosis (Understanding) 🧠** | Develop **mental models** of propositions, connectives, quantifiers, and inference rules. Understand how **complex statements decompose into simpler components**. Build hierarchical representations of logical systems (propositional → first-order → higher-order) and their operators. Prior knowledge: basic set theory, algebra of truth values, and functions. |
| **Epignosis (Application) 🛠️** | Applied in **mathematics, computer science, AI, formal verification, automated theorem proving, and argument analysis**. Mastery allows one to **formalize problems, derive proofs, verify software correctness, and reason rigorously**. |
| **Relatio (Connections) 🔗** | Connects to **mathematics, philosophy, linguistics, computer science, cognitive science, and AI**. Links to **algebra, set theory, type theory, modal logic, and probability theory**. Forms the foundation for **algorithmic reasoning**. |
| **Idoneitas (Suitability) 📐** | Highly suitable for **formal deduction, truth-preserving reasoning, and symbolic manipulation**. Metrics: **soundness, completeness, decidability (for propositional logic), and computational tractability**. |
| **Limites (Limits) ⛔** | Cannot capture **uncertainty, vagueness, or context-dependent meaning**. First-order logic cannot fully express **global properties** like finiteness or induction. Classical logic assumes **bivalence and law of excluded middle**—non-classical reasoning systems (e.g., intuitionistic, fuzzy, modal) are needed beyond its limits. |
| **Contextus (Context) 🌍** | Originated in **Ancient Greek philosophy (Aristotle’s syllogistics)**, formalized by **Frege and Russell** in the 19th–20th century. Central to **analytic philosophy and the foundations of mathematics**. Its historical significance includes the development of modern logic, set theory, and computer science. |
| **Dynamis (Evolution) 🌱** | Classical logic evolves into **modal, temporal, intuitionistic, and probabilistic logics**, as well as applications in **automated reasoning and formal methods**. Integration with **computational logic and AI** expands its scope. |
| **Critica (Critique) 🔍** | Criticized for **rigidity, inability to handle vagueness, uncertainty, or context-dependent truth**. Non-classical logics address these critiques. Philosophical debates exist over **bivalence, excluded middle, and relevance of classical inference in real-world reasoning**. |
| **Verbum Usus (Language Use) 🗣️** | In discourse, “logic” denotes **rigorous reasoning, formal argument structure, or the principles of valid inference**. Terms like “proposition,” “predicate,” and “truth value” have precise technical meanings. Usage varies by **mathematical, philosophical, and computational contexts**, reflecting evolving applications in science and AI. |

## Logical System

| System | Description | Representation | Inference | Limitations |
| --- | --- | --- | --- | --- |
| **Zero-Order (Propositional) Logic** | Logic of propositions; statements are either true or false. | Uses propositional variables (P, Q, R) and logical connectives (∧, ∨, ¬, →). | Truth tables, natural deduction, resolution. | Cannot express relationships between objects; no quantifiers. |
| **First-Order (Predicate) Logic** | Logic of objects and their properties; includes quantifiers. | Variables over objects, predicates, functions, quantifiers (∀, ∃). | Deduction rules, resolution, tableaux. | Cannot express certain global properties, e.g., finiteness or full induction. |
| **Second-Order Logic** | Extends FOL by allowing quantification over sets, relations, and functions. | Variables over objects **and** predicates/relations; quantifiers over predicates. | Similar to FOL but proof systems are incomplete; often use semantic reasoning. | Not complete; no sound and complete proof system; more computationally complex. |
| Frege–Russell Logic | Formal logical system developed by Frege and refined by Russell, including rigorous treatment of functions, quantifiers, and types. | Formal notation of predicates, functions, quantifiers, and (in Russell’s theory) type hierarchy. | predicates, functions, quantifiers, and (in Russell’s theory) type hierarchy.Natural deduction, axiomatic proofs; logical derivations based on formalized rules. | Russell’s type theory can be complex; higher-order reasoning may be needed; some paradoxes addressed only via type restrictions. |

## Representation

> See more in [Description](description.md).

> A **logical representation** is a formal description of conditions on possible states of the world. Logical statements describe these conditions so that they can be evaluated as true or false under specific interpretations (models).

| **Concept** | **Representation** | **Notation** | **Case Study** |
| --- | --- | --- | --- |
| Proposition | Captures a basic statement that can be true or false | `P`, `Q`, `R` | `P = "It is raining"` |
| Predicate | Captures a property of an object or a relation among objects | `P(x)`, `R(x,y)` | Representing family relationships: `Parent(John, Mary)` |
| Function | Captures a mapping from objects to objects | `f(x)`, `g(x,y)` | `FatherOf(Mary) = John` |
| Quantifier | Captures generality or existence over a domain | `∀x`, `∃x` | "All humans are mortal": `∀x Human(x) → Mortal(x)` |
| Constant | Captures fixed truth values or objects | `T`, `⊥`, specific object symbols like `a`, `b` | Used in tautologies: `P ∨ ¬P = T` |
| Logical Connective | Captures logical relationships between propositions | `¬`, `∧`, `∨`, `→`, `↔`, `⊕` | "If it rains, the ground gets wet": `Rain → WetGround` |
| Domain (Universe) | Captures the set of all objects over which variables range | `D`, `U` | In `∀x P(x)`, `x` ranges over all humans |
| Set | Captures collections of objects or properties | `{x | P(x)}`,` S` |
| Variable | Captures unspecified objects in the domain | `x`, `y`, `z` | `∀x Human(x) → Mortal(x)` |

## Operator

> In logic, an **operator** (or **logical connective**) is a symbol or function that **combines or modifies one or more logical statements (propositions) to produce a new statement**, whose truth value depends systematically on the truth values of its inputs. Operators are the building blocks for forming complex logical expressions from simpler ones.

| **Operator** | **Symbol** | **Name** | **Description** |
| --- | --- | --- | --- |
| **Negation** | ¬ | NOT | Inverts the truth value of a proposition. If `P` is true, then `¬P` is false. |
| **Conjunction** | ∧ | AND | True if both propositions `P` and `Q` are true, false otherwise. |
| **Disjunction** | ∨ | OR | True if at least one of the propositions `P` or `Q` is true. |
| **Implication** | → | IF...THEN (Implication) | True if `P` implies `Q`, false if `P` is true and `Q` is false. |
| **Biconditional** | ↔ | IF AND ONLY IF (Biconditional) | True if both `P` and `Q` have the same truth value, either both true or both false. |
| **Exclusive OR** (XOR) | ⊕ | Exclusive OR | True if either `P` or `Q` is true, but not both. |
| **True** | T | Truth Constant | Represents the logical value 'True'. |
| **False** | ⊥ (or F) | Falsehood Constant | Represents the logical value 'False'. |

### Conditionals (→)

> Aka. Implification

> Remember that in natural lenguage → usually means a causal relation about the antecedent and the consequent; and we only care about the case if the antecednet is true; what is the value of the consequent; but in the mathematical formalization of the informal used we need a complete (well defined) operators; that also take into account the case in which the antecednet is false.

> Let’s try to formalize the natural notion of every day use of implication:

> An **implication statement represents** a **connection(relation)** between two simpler statements, $s_1$and $s_2$, where if $s_1$ is true, $s_2$ must also be true for the implication to be true. If $s_1$ is true but $s_2$ is false, the implication is false.

> A challenge in **understanding the logical or mathematical model** of real-world implications is that, in reality, implications often involve a causal or structural connection between the **antecedent** and the **consequent**. However, in mathematics, **we abstract away this connection** and focus solely on the truth values of the parts to determine the value of the entire expression.

List of real-world equivalent phrasings for  `ϕ ⇒ ψ`:

1. **Implication:** `ϕ ⇒ ψ`
2. **Necessary** (a is **`necessary`**   for b)  Means if  - `b` is true then `a` is also true.
3. **Sufficient   (**a is **`sufficient`** for b**)**  Means if `a` is true then `b` is also true.  ****Being sufficient but not necessary? …? …?
4. **Sufficient and Necessary**: …
5. **If** (→) – A standard way to express an implication (e.g., "If A is true, then B is true").
6. **Only if** (→) – Specifies that one statement can only be true when another is true (e.g., "A is true only if B is true").
7. **If and only if** (↔) – Used to denote a biconditional statement, meaning both directions of implication hold (e.g., "A is true if and only if B is true").
8. **Whenever** (→) – Indicates that the occurrence of one statement implies the occurrence of another (e.g., "Whenever A happens, B happens").
9. **When:** …
10. **Only when**: …
11. **Provided that** (→) – Expresses a condition that implies another statement (e.g., "A is true provided that B is true").
12. **Given that** (→) – Indicates that one statement is true, implying another (e.g., "Given that A is true, B must be true").
13. **In case** (→) – Another form to express an implication (e.g., "In case A is true, B will be true").
14. **Assuming that** (→) – Establishes an implication with an assumption (e.g., "Assuming that A is true, B follows").
15. **Whenever and only when** (↔) – Another way to express a biconditional (e.g., "A happens whenever and only when B happens").

### Biconditional (↔)

> Aka.a Equivalence / Logical Equality.

> The **biconditional operator represents** a logical connection between two statements, where both must either be true or both false for the entire expression to be true.

> **Necessary condition**: A condition that must be true for another statement to be true. In other words, if the necessary condition is false, the main statement cannot be true. However, the necessary condition alone may not be enough to guarantee the truth of the main statement.

> **Sufficient condition**: A condition that, if true, guarantees the truth of another statement. However, the statement could still be true even if the sufficient condition is not met.

## Inference

> See more in [Logical Principle](logic.md).

> **Inference** is the process of deriving new statements from known statements using formal rules. It ensures that derived statements are logically consistent with initial assumptions.

> **Deduction:** Deriving conclusions that are necessarily true if premises are true.

> **Resolution:** Transforming statements into a standard form and combining them to derive contradictions or conclusions.

> **Tableaux:** Visual or tree-like method to systematically check satisfiability.

> **Semantic reasoning:** Evaluating statements with respect to their truth in all possible models.

| **Rule Name** | **Symbolic Form** | **Description** |
| --- | --- | --- |
| **Modus Ponens** | $P \rightarrow Q, P \vdash Q$ | If $P$ implies $Q$, and $P$ is true, then $Q$ must be true. |
| **Modus Tollens** | $P \rightarrow Q, \neg Q \vdash \neg P$ | If  $P$ implies $Q$, and  $Q$ is false, then $P$ must be false. |
| **Hypothetical Syllogism** | $P \rightarrow Q, Q \rightarrow R \vdash P \rightarrow R$ | If $P$ implies  $Q$ and $Q$ implies $R$, then  $P$ implies $R$. |
| **Disjunctive Syllogism** | $P \lor Q, \neg P \vdash Q$ | If $P$ or $Q$ is true, and $P$ is false, then $Q$ must be true. |
| **Addition** | $P \vdash P \lor Q$ | If  $P$ is true, then $P$ or $Q$ is true. |
| **Simplification** | $P \land Q \vdash P$ | If $P$ and $Q$ are true, then $P$ is true. |
| **Conjunction** | $P, Q \vdash P \land Q$ | If  $P$ is true and  $Q$ is true, then $P$ and $Q$ are true. |
| **Resolution** | $P \lor Q, \neg P \lor R \vdash Q \lor R$ | Combines two disjunctive statements to infer a new disjunctive statement. |
| **Double Negation** | $\neg \neg P \vdash P$ | If  $P$ is not false, then $P$ is true. |
| **Contradiction** | $P, \neg P \vdash Q$ | From a contradiction $P$ and $\neg P$, any statement  $Q$ follows. |
| **Biconditional Elimination** | $P \leftrightarrow Q \vdash (P \rightarrow Q) \land (Q \rightarrow P)$ | Breaks a biconditional into two implications. |
| **Biconditional Introduction** | $(P \rightarrow Q) \land (Q \rightarrow P) \vdash P \leftrightarrow Q$ | Combines two implications into a biconditional. |
| **Universal Instantiation** | $\forall x P(x) \vdash P(c)$ | If  $P$ is true for all $x$, then it is true for a specific $c$. |
| **Existential Generalization** | $P(c) \vdash \exists x P(x)$ | If $P$ is true for a specific $c$, then there exists some  $x$ for which $P$ is true. |
| **Universal Generalization** | $P(c) \vdash \forall x P(x)$ | If  $P$ is true for an arbitrary  $c$, then it is true for all  $x$. |
| **Existential Instantiation** | $\exists x P(x) \vdash P(c)$ | If there exists some $x$ for which  $P$ is true, then $P$ is true for a specific $c$. |
| **De Morgan's Laws** | $\neg (P \land Q) \vdash \neg P \lor \neg Q$ | The negation of  $P$ AND $Q$ is equivalent to $\neg P$ OR $\neg Q$. |
|  | $\neg (P \lor Q) \vdash \neg P \land \neg Q$ | The negation of  $P$ OR  $Q$ is equivalent to $\neg P$ AND  $\neg Q$. |

## ❓ QA

> …

## Related

- [Description](description.md)
- [Metalogic](metalogic.md)
- [Logic](logic.md)

## References

- https://en.wikipedia.org/wiki/Classical_logic
- https://archive.org/details/logic025180mbp/mode/2up
- https://plato.stanford.edu/entries/logic-propositional/
- https://plato.stanford.edu/entries/logic-classical/
- https://en.wikipedia.org/wiki/Combinatory_logic
- https://plato.stanford.edu/entries/logic-combinatory/
- https://arxiv.org/abs/2007.04252?utm_source=chatgpt.com
- https://en.wikipedia.org/wiki/Propositional_calculus
- https://philosophy.stackexchange.com/questions/24170/what-is-the-difference-between-implication-and-causality
- https://plato.stanford.edu/entries/logic-conditionals/
- https://plato.stanford.edu/entries/logical-consequence/
- Adams, Ernest. The logic of conditionals. Inquiry 8.1-4 (1965): 166-197.
- https://plato.stanford.edu/entries/necessary-sufficient/
- https://en.wikipedia.org/wiki/Rule_of_inference
- https://en.wikipedia.org/wiki/De_Morgan%27s_laws
- https://en.wikipedia.org/wiki/Second-order_logic
- https://plato.stanford.edu/entries/logic-higher-order/
