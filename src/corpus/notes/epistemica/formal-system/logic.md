---
tags: [note, formal-system, logic]
---

# Logic

> In this note, we explore one of the first great cognitive revolutions — Logic: the art of **describing reality and making valid inferences from those descriptions**. Over time, the method was formalized and became known as 'The Algebra of Reasoning. 😉”.

## Meta

> Evaluation Framework.

### **✅** Evaluation

> What is my **epistemic assessment** of this topic? How well do I understand this subject?

| **Meta-Dimension** | **Note** |
| --- | --- |
| **Note Quality** | ⭐⭐⭐: Moderately useful. Covers essential ideas but may lack depth, cohesion, or polish. |
| **Completeness** | Broad coverage, including classical, non-classical, computational, and applied logic. Missing worked examples, explicit metalogical properties (soundness, completeness, decidability), and more direct epistemic connections to reality.**Coherence & Structure** |
| **Coherence & Structure** | Well-structured with clear hierarchical organization and tables. Slight redundancy in sections on representation and inference could be streamlined. Meta-evaluation and QA sections are underutilized. |
| **Epistemic Self-Assessment** | High confidence in understanding classical and modern logic foundations, mental representation, and applications. Moderate confidence regarding deep metalogical and historical nuances; could benefit from examples and more precise historical labeling. |
| **Should I Reorganize This -in My Content Forest?** | … |
| **What’s my study Strategy? Should I Change It?** | … |

### **🌌** Signature

> A comprehensive list of aspects to cover in order to understand a topic.

| Aspect | Description |
| --- | --- |
| **Nucleus (Deepest Essence) 🧬** | Logic is the study of valid reasoning: the structure and rules that determine when conclusions follow from premises. At its core, it formalizes **the principles of truth-preserving inference**. |
| **Evidentia (Evidence) 📊** | Evidence comes from formal proofs, truth tables, derivations, and mathematical consistency. Logic is verified by **internal coherence** (proof correctness) rather than empirical measurement. Historically, its principles are supported by centuries of consistent application in mathematics, computer science, and philosophy. |
| **Telos (Intent) 🎯** | Logic aims to **clarify reasoning, avoid errors, and enable formal inference**. Tools it offers include symbolic languages, formal systems (propositional, predicate logic), and automated reasoning engines. Outcomes include valid proofs, algorithms, decision procedures, and structured thinking. |
| **Gnosis (Understanding) 🧠** | See here [**Gnosis (Understanding)** ](logic.md). |
| **Epignosis (Application) 🛠️** | Logic is applied in **mathematics, computer science (program verification, algorithms, AI), law, philosophy, and cognitive modeling**. Advanced skills include automated theorem proving, symbolic reasoning, and constructing formal ontologies. It solves problems like verifying program correctness, formalizing knowledge, and detecting reasoning errors. |
| **Relatio (Connections) 🔗** | Logic connects to **mathematics, linguistics, philosophy, cognitive science, computer science, and AI**. For example, type theory links logic and programming; modal logic links logic and epistemology. |
| **Idoneitas (Suitability) 📐** | Logic’s effectiveness is measured by its ability to **ensure valid inference** and **consistency within formal systems**. Metrics include proof completeness, decidability, and soundness of a system. |
| **Limites (Limits) ⛔** | **Classical logic** cannot handle uncertainty, vagueness, or paradoxes well. Gödel’s incompleteness theorems show that **no formal system can capture all truths**. Non-classical logics (fuzzy, modal, intuitionistic) expand but do not eliminate these limits. |
| **Contextus (Context) 🌍** | Logic has evolved from Aristotle’s syllogisms to Frege, Russell, and modern formal logic. Cultural and historical developments in mathematics, philosophy, and computation shaped its forms and methods. |
| **Dynamis (Evolution) 🌱** | Emerging trends include **computational logic, probabilistic and quantum logics, AI reasoning systems, and formal verification frameworks**. Logic evolves alongside technology and cognitive science. |
| **Critica (Critique) 🔍** | Criticisms include: • Over-formalization may detach from natural reasoning. • Classical logic cannot capture human reasoning under uncertainty. • Heavy dependence on symbolic manipulation can obscure intuitive understanding. Responses include non-classical logics, applied logic frameworks, and cognitive logic studies. |
| **Verbum Usus (Language Use) 🗣️** | The term “logic” in language ranges from formal contexts (“propositional logic”) to everyday usage (“That’s illogical”). Connotations vary by field: in philosophy, it’s rigorous reasoning; in casual discourse, it’s common sense. Shifts reflect the adoption of logic in computing, AI, and cognitive science. |

**Gnosis (Understanding)**

To mentally represent logic:

- Build hierarchical knowledge: propositional → predicate → modal → higher-order logic.
- Practice transforming natural language statements into formal expressions.
- Develop meta-awareness of assumptions, rules, and inference patterns.
- Connect procedural skills (proof techniques) with declarative knowledge (logical laws).
- Prerequisite structures: basic set theory, algebra, and critical thinking.

### 🧠 Mental Representation

> How should we think about Logic?

> Logic is a formal method for describing states of the world and reasoning about them using transformations defined by a particular logical system.

| Perspective | Description | Key Insight | Applications |
| --- | --- | --- | --- |
| **Essence: Structure of Valid Reasoning** | Logic captures patterns of thought that preserve truth. | Statements as objects; inference rules as truth-preserving transformations. | Ensures conclusions follow from premises; avoids fallacies. |
| **Tool: Transforming and Representing Knowledge** | Formalizes messy natural language into precise representations. | Translate propositions into symbolic form; use inference rules to manipulate them. | Problem-solving, proof construction, algorithm design. |
| **Process: Building Mental Representations** | Trains the mind to recognize assumptions and structure arguments. | Hierarchical knowledge: propositional → predicate → modal → higher-order; procedural fluency with rules. | Developing flexible, structured reasoning; meta-cognition. |
| **Lens: Understanding Reality and Complexity** | Provides a framework to model possibilities and dependencies. | Model counterfactuals, hypothetical situations, and structured reality. | Science, philosophy, law, and AI reasoning. |
| **Practice: From Abstract to Applied** | Applies logic to concrete problems and reasoning tasks. | Detect contradictions, formalize arguments, automate reasoning. | Everyday reasoning, computer science, formal verification, philosophical analysis. |

## Representation

> A **logical statement represents a condition on possible states of affairs (models)**, which can be computed as true or false under specific interpretations.

> A logical expression **represents a description (or account) of possible states of affairs**.  A statement is **true** if the world (or the model you are considering) *matches that description*.

> A **logical statement doesn’t directly represent “reality”** — it represents a **possible structure**. Whether that structure *matches reality* is a separate, often hard, empirical task.

> To explore more see [Description](description.md).

| **Tool** | **Purpose** | **Description** |
| --- | --- | --- |
| **Logical Statement** | Representation | Encodes a condition on possible states of affairs (models). |
| **Logical Expression** | Description | Represents a description or account of possible states; can be evaluated under an interpretation. |
| **Model** | Interpretation | A specific assignment of truth values to variables; a “possible state of affairs.” |
| **Truth Value** | Evaluation | Determines whether a statement is true under a given model. |
| **Logical Structure** | Abstract Form | Captures relationships and constraints between propositions, independent of reality. |
| **Interpretation** | Mapping | Assigns meaning to variables and predicates to evaluate truth in a model. |
| **Semantic Evaluation** | Validation | Checks whether the model satisfies the logical statement. |
| **Inference / Deduction** | Derivation | Produces new statements from given ones while preserving truth in all models. |
| **Representation vs Reality** | Conceptual Note | Logical statements describe possible structures; matching reality requires empirical verification. |

## Computation

> Patterns of reasoning that allow deriving new statements or conclusions from existing ones, essential for logical deduction.

| **Rule of Inference** | **Symbolic Form** |
| --- | --- |
| **Modus Ponens (MP)** | $p \rightarrow q, \ p \ \therefore q$  |
| **Modus Tollens (MT)** | $p \rightarrow q, \ \neg q \ \therefore \neg p$ |
| **Hypothetical Syllogism** | $p \rightarrow q, \ q \rightarrow r \ \therefore p \rightarrow r$ |
| **Disjunctive Syllogism** | $p \lor q, \ \neg p \ \therefore q$ |
| **Conjunction** | $p, \ q \ \therefore p \land q$ |
| **Simplification** | $p \land q \ \therefore p$ |
| **Addition** | $p \ \therefore p \lor q$ |
| **Constructive Dilemma** | $(p \rightarrow q) \land (r \rightarrow s), \ p \lor r \ \therefore q \lor s$ |
| **Destructive Dilemma** | $(p \rightarrow q) \land (r \rightarrow s), \ \neg q \lor \neg s \ \therefore \neg p \lor \neg r$ |
| **Biconditional Introduction** | $(p \rightarrow q) \land (q \rightarrow p) \ \therefore p \leftrightarrow q$ |
| **Biconditional Elimination** | $p \leftrightarrow q \ \therefore p \rightarrow q, \ q \rightarrow p$ |
| **Negation Introduction (Proof by Contradiction)** | $\neg p \rightarrow \bot \ \therefore p$ |
| **Negation Elimination** | $p \rightarrow \bot \ \therefore \neg p$ |
| **Double Negation Elimination** | $\neg(\neg p) \ \therefore p$ |
| **Existential Introduction** | $p(x) \ \therefore \exists x \ p(x)$ |
| **Universal Elimination** | $\forall x \ p(x) \ \therefore p(a)$ |
| **Existential Elimination** | $\exists x \ p(x), \ p(a) \ \therefore p(a)$ |
| **Universal Introduction** | $p(a) \ \therefore \forall x \ p(x)$ |

## Logical System

> A **logical system** is a formal framework consisting of a syntactic structure (a set of symbols and formation rules), a semantic interpretation (truth values and models), a proof system (axioms and inference rules for deriving theorems), and a calculus for manipulating logical expressions, all governed by metatheoretical properties like consistency, completeness, and decidability.

> A **logical system** is a formal framework consisting of a set of symbols, rules for constructing expressions, axioms, and inference rules used to derive conclusions from premises and model logical reasoning.

> A **proposition $P(x)$** is a **boolean function** that makes a **statement** about a set of objects, which can include one or no objects.

> **Logical Connectives (Operator)** Operators like “and” (∧), “or” (∨), “not” (¬), and “implies” (→) that combine and manipulate logical statements in formal languages.

> When a logical operator in a **`formal logic system`**  maps to a common logic?

| **Category** | **System** | **Description** | **Timeline** |
| --- | --- | --- | --- |
| **🌿 Ancient Logic** | **Term Logic (Propositional Logic)** | Aristotle’s syllogistic logic, foundational to later forms. | ~4th Century BCE |
| **🔍 Classical Logic** | **Frege–Russell Logic (Zero Order Logic) (Predicate Logic)** | Introduced formal logic and predicate calculus. | Late 19th – Early 20th Century |
|  | **First-Order Logic (FOL)** | Formalizes predicates and quantifiers. | Late 19th – Early 20th Century |
|  | **Second-Order Logic** | Extends FOL with quantification over predicates. | Early 20th Century |
| **🧠 Alternative Logical Systems** | **Intuitionistic Logic** | Rejects the law of excluded middle. | 1930s |
|  | **Modal Logic** | Introduces necessity (□) and possibility (◇). | 1930s – 1940s |
|  | **Many-Valued Logic** | Extends classical logic with more truth values. | 1920s – 1950s |
|  | **Temporal Logic** | Formalizes time-based reasoning. | 1950s – 1960s |
|  | **Paraconsistent Logic** | Allows contradictions without triviality. | 1960s – 1980s |
|  | **Fuzzy Logic** | Deals with degrees of truth. | 1965 – Present |
|  | **Substructural Logic** | Restricts structural rules (e.g., contraction, exchange). | 1960s – 1970s |
|  | **Deontic Logic** | Formalizes obligations, permissions, and prohibitions. | 1950s – 1960s |
|  | **Linear Logic** | Focuses on resource management and logical flow. | 1980s |
| **💻 Computational & Mathematical Logic** | **Lambda Calculus** | Formal system for computation and function definition. | 1930s |
|  | **Hoare Logic** | Verifies program correctness. | 1969 |
|  | **Set Theory** | Foundation of mathematics based on sets. | Late 19th Century |
|  | **Category Theory** | Abstraction of mathematical structures. | 1940s |
| **🎲 Probabilistic & Quantum Logics** | **Bayesian Logic** | Incorporates probabilities into logical reasoning. | 20th Century |
|  | **Quantum Logic** | Non-commutative logic for quantum mechanics. | 1930s |

## Logical Principle

> A **logical principle** is a **fundamental rule or law that governs valid reasoning and inference** in a logical system. It is more general than a single inference rule—it captures a **core property of truth, entailment, or logical consequence** that holds across all valid derivations.

| **Principle** | **Description** |
| --- | --- |
| **Law of Identity** | Every proposition is identical to itself. `P → P`. |
| **Law of Non-Contradiction** | No proposition can be both true and false at the same time. `¬(P ∧ ¬P)`. |
| **Law of Excluded Middle** | Every proposition is either true or false. `P ∨ ¬P`. |
| **Principle of Bivalence** | Every proposition has exactly one truth value: true or false. |
|  | If `P → Q` and `P` are true, then `Q` is true. |
|  | If `P → Q` is true and `¬Q` is true, then `¬P` is true. |
|  | If `P → Q` and `Q → R`, then `P → R`. |
|  | If `P ∨ Q` is true and `¬P` is true, then `Q` is true. |
|  | Negating a negation returns the original proposition. `¬(¬P) ↔ P`. |
|  | `P → Q` is logically equivalent to `¬Q → ¬P`. |
|  | From `P` and `Q`, infer `P ∧ Q`. |
| **Principle of Simplification** | From `P ∧ Q`, infer `P` (or `Q`). |
|  | `P ↔ Q` is true if `P → Q` and `Q → P`. |

## Structural Rule

> In formal logic, **structural rules** are rules that govern **how formulas can be manipulated in a proof**, **independent of their internal logical content**.

| **Rule** | **Description** |
| --- | --- |
| **Weakening** | You can add extra assumptions or conclusions: from `Γ ⊢ A`, infer `Γ, B ⊢ A`. Similarly on the right: from `Γ ⊢ A`, infer `Γ ⊢ A, B`. |
| **Contraction** | You can merge duplicate assumptions or conclusions: from `Γ, A, A ⊢ B`, infer `Γ, A ⊢ B`. Similarly on the right. |
| **Exchange / Permutation** | You can reorder assumptions or conclusions: `Γ, A, B ⊢ C` allows `Γ, B, A ⊢ C`. |
| **Associativity** | Grouping of assumptions does not matter: `(Γ, Δ), Σ ⊢ A` is equivalent to `Γ, (Δ, Σ) ⊢ A`. |
| **Cut** | You can introduce an intermediate formula as a lemma: from `Γ ⊢ A` and `Δ, A ⊢ B`, infer `Γ, Δ ⊢ B`. |
| **Identity / Reflexivity** | Any assumption entails itself: `A ⊢ A`. |
| **Exchange on Contexts** | In systems with structured contexts (like multisets or sequences), you can rearrange groups of assumptions while preserving meaning. |

## Technique

> **Anti-Unification:** The opposite of unification, it finds the most general common generalization between two expressions, capturing their shared structure while preserving differences.

> **Backward Chaining:** A reasoning method that starts with a goal or query and works backward through inference rules to determine if the goal can be satisfied.

> **Unification**: This is a fundamental process upon which many methods for automated deduction are based. Unification is about generalization taking two expressions and generating a third one representing the first two. This is pattern recognition. Ver https://www.cs.bu.edu/fac/snyder/publications/UnifChapter.pdf

## Fallacies

> Which are the systematic errors in logical thinking?

> See more in [Fallacy](fallacy.md).

## **Limits**

> **Logic is necessary but not sufficient** for understanding reality.

> **Its power comes from integration** with observation, mathematics, and experimentation.

Logic is a *tool* for structuring thought, not a complete epistemology. Its limitations include:

1. **Dependence on premises** (garbage in, garbage out).
2. **Discreteness** (reality is often continuous and noisy).
3. **Lack of empirical content** (logic alone cannot discover facts about the world).

However, logic is **indispensable** when combined with:

- **Empirical science** (logic + observation → hypothesis testing).
- **Probability theory** (extending logic to uncertainty).
- **Computational models** (simulating complex systems)

## ❓ QA

> …

## Related

- [Description](description.md)
- [Metalogic](metalogic.md)
- [Fallacy](fallacy.md)
- [Classical Logic](classical-logic.md)

## See also

- [Logic (discipline)](/view.html?p=notes/miscellanea/discipline/mathematical/logic.md)

## References

- https://www.filosofia.org/enc/ros/logos.htm
- https://en.wikipedia.org/wiki/Premise
- https://en.wikipedia.org/wiki/Set_theory
- https://en.wikipedia.org/wiki/Busy_beaver
- https://es.wikipedia.org/wiki/Pensamiento
- https://en.wikipedia.org/wiki/Rule_of_inference
- https://plato.stanford.edu/entries/reference/
- https://en.wikipedia.org/wiki/Mathematical_logic
- https://en.wikipedia.org/wiki/Computability_theory
- https://filosofia.org/enc/ros/pen.htm
- https://archive.org/details/BochenskiIMHistoriaDeLaLogicaFormal/mode/2up?view=theater
- [A Treatise on Logic: The Laws of Pure Thought](https://archive.org/details/bub_gb_3XwZmN_x9qcC/mode/2up)
