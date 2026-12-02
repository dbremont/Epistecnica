---
tags: [note, formal-system, proof-theory]
---

# Proof

> A proof is a rigorous mathematical argument intended to establish the truth of a conclusion.

> Proof: Proof Problem * Technique * Proof Scheme → Proof.

> Proof Theory: Analysis of {Proof Problems × Techniques × Schemes × Proofs} → Meta-properties.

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

### **🌌** Signature

> A comprehensive list of aspects to cover in order to understand proof theory.

| Aspect | Description |
| --- | --- |
| **Nucleus (Deepest Essence) 🧬** | Proof theory is a major branch of mathematical logic that studies proofs as formal mathematical objects. At its core, it analyzes the structure, properties, and relationships of mathematical proofs, focusing on the syntactic aspects of logical systems. The deepest essence of proof theory is to understand the nature of mathematical reasoning itself, formalizing the process of deduction and establishing what can and cannot be proven within formal systems. |
| **Evidentia (Evidence) 📊** | Proof theory is supported by numerous formal systems and results: formal deductive systems (natural deduction, sequent calculus), Gentzen's work on cut elimination and consistency proofs, the Curry-Howard correspondence between proofs and programs, Gödel's incompleteness theorems, ordinal analysis, structural proof theory, and formal verification using proof assistants (Coq, Isabelle, Lean). These are verified through construction of formal proofs, meta-mathematical reasoning, and computer-assisted verification. |
| **Telos (Intent) 🎯** | Proof theory aims to formalize mathematical reasoning, understand proof structure and properties, establish consistency and other meta-theoretic properties of formal systems, develop methods for analyzing theory strength, provide foundations for mathematics and computer science, and create tools for automated theorem proving and verification. It offers tools including formal deductive systems, proof normalization techniques, ordinal analysis methods, and meta-theoretic results. |
| **Gnosis (Understanding) 🧠** | To develop a strong mental representation of proof theory: organize hierarchically (propositional logic → first-order logic → advanced systems); develop both declarative knowledge (definitions, theorems) and procedural knowledge (proof construction); identify unifying principles; reflect on relationships with other areas; and gain flexibility in translating between proof representations. Previous knowledge needed includes mathematical maturity, elementary set theory and logic, and familiarity with formal systems. |
| **Epignosis (Application) 🛠️** | Proof theory is applied in computer science (type theory, programming language semantics, verification), automated theorem proving, mathematics (foundations, consistency proofs), linguistics (categorial grammar, formal semantics), philosophy (formal philosophy), and AI (knowledge representation). Advanced skills include designing formal systems, implementing proof assistants, conducting ordinal analysis, and applying structural proof theory to computational problems. |
| **Relatio (Connections) 🔗** | Proof theory connects with model theory (semantic counterpart), computability theory (via Curry-Howard), set theory (foundations), category theory (categorical logic), type theory (propositions-as-types), computer science (programming languages, verification), philosophy of mathematics, and linguistics (formal semantics, syntax). |
| **Idoneitas (Suitability) 📐** | Proof theory achieves its purpose through providing rigorous foundations for mathematical reasoning, enabling formal verification of complex proofs, offering methods to compare formal system strength, and facilitating automated reasoning. Value metrics include consistency proofs established, practical proof assistants developed, foundational questions resolved, and applications in other fields. |
| **Limites (Limits) ⛔** | Limitations include Gödel's incompleteness theorems, focus on syntax over semantics, resistance of some mathematical areas to formalization, computational complexity of proof search, difficulty in formalizing certain reasoning forms (geometric intuition), and the gap between formal proofs and human mathematical practice. |
| **Contextus (Context) 🌍** | Proof theory emerged in the early 20th century from Hilbert's program to formalize mathematics, developed through work by Gentzen, Herbrand, Gödel, and others, responding to foundational crises in mathematics. It's part of the formalist tradition, connected to philosophical debates about mathematical truth, and shaped by interactions with computer science. |
| **Dynamis (Evolution) 🌱** | Proof theory is evolving through integration with homotopy type theory, development of more powerful proof assistants, applications to new areas, cross-pollination with category theory, exploration of non-classical logics, advances in automated theorem proving, and new approaches to mathematical foundations. |
| **Critica (Critique) 🔍** | Common criticisms include overemphasis on syntax, unintuitive length of formal proofs, limitations from Gödel's theorems, debates about philosophical implications, questions about practical utility, and tensions between foundational approaches. These have been addressed through more natural proof systems, integration of semantic insights, user-friendly proof assistants, and philosophical engagement. |
| **Verbum Usus (Language Use) 🗣️** | "Proof theory" is used in academic/technical contexts with semantic precision (referring to mathematical study of formal proofs), pragmatic patterns (often contrasted with model theory), varying technical detail, associations with formalism and rigor, and appearances in logic, mathematics, computer science, and philosophy literature. Its meaning has expanded from Hilbert's program to encompass broader formal systems and applications. |

### Terminology

- **Proof Problem** = the statement to be proved (e.g. theorem, sequent, judgment).
- **Technique** = method of construction (induction, cut-elimination, resolution, substitution, etc.).
- **Proof Scheme** = the structural framework or calculus used (natural deduction, Hilbert system, sequent calculus, etc.).
- **Proof** = the concrete derivation object.

## **Technique**

> A **proof technique** is a logical method used to demonstrate the truth or falsity of a mathematical statement by employing structured reasoning, assumptions, and established principles.

| **Technique** | **Description** | **Application** |
| --- | --- | --- |
| **Direct Proof** | Proves a statement by straightforwardly using definitions, axioms, and previously established results. | Proving general mathematical theorems (e.g., inequalities, properties of numbers). |
| **Proof by Contradiction** | Assumes the negation of the statement to be proved, and shows that this assumption leads to a contradiction. | Useful in proving statements like the irrationality of numbers (e.g., √2 is irrational). |
| **Proof by Contrapositive** | Instead of proving "if P, then Q", it proves the contrapositive: "if not Q, then not P." | Logical statements, especially implications. |
| **Proof by Induction** | Proves that a statement is true for all natural numbers by showing it's true for the base case (usually n = 1) and that if it holds for an arbitrary n, it holds for n+1. | Proving properties of sequences, summations, recursive algorithms. |
| **Proof by Exhaustion** | Proves a statement by checking all possible cases individually (also known as case analysis). | Small finite cases or where checking all possible scenarios is feasible. |
| **Proof by Construction** | Proves the existence of a mathematical object by explicitly constructing an example of the object. | Constructive existence proofs (e.g., finding a number with certain properties). |
| **Non-Constructive Proof** | Proves the existence of a mathematical object without explicitly constructing it, often using contradiction or logical reasoning. | Proving the existence of solutions without finding them explicitly. |
| **Proof by Counterexample** | Disproves a statement by providing an example where the statement is false. | Disproving universal claims like “All X have property Y.” |
| **Proof by Cases** | Divides a proof into separate cases, proves each case individually, and combines them for a complete proof. | Often used when different conditions yield different outcomes. |
| **Proof by Equivalence** | Shows that two statements are logically equivalent by proving each implies the other (if and only if). | Used in proving logical equivalence or properties in algebra. |
| **Proof by Absurdity (Reductio ad Absurdum)** | A stronger form of proof by contradiction, where you assume a false premise leads to an absurd or impossible conclusion. | Logical paradoxes or situations where absurd conclusions arise. |
| **Combinatorial Proof** | Involves counting the same quantity in two different ways to establish equality. | Combinatorics, probability, and number theory. |
| **Probabilistic Proof** | Uses probability to show that a certain mathematical object or property exists. | Used in probabilistic method in combinatorics or graph theory. |
| **Geometric Proof** | Uses diagrams, constructions, or geometric arguments to demonstrate the truth of a theorem. | Geometry, topology, and visual mathematics. |
| **Algorithmic Proof** | Provides a proof by describing an algorithm that solves the problem, proving that it works and terminates. | Computer science, optimization, and algorithm design. |

### **Proof by Induction**

> See more in [**Induction**](induction.md).

## Proof Scheme

Here’s a compact **quantifier-proof cheat sheet**—templates you can drop into real proofs.

### Universal statements — “for all”

> Form: **$∀x∈S, P(x)$.**

**Direct proof (standard):**

1. Let arbitrary $x\in S$ be given.
2. Show $P(x)$ holds by algebra/logic/definition chasing.
3. Since $x$ was arbitrary, $∀x∈S\,P(x)$.

**Contrapositive (when statement is $∀x: A(x)\Rightarrow B(x))$:**

1. Let arbitrary $x$ and **assume** $\neg B(x)$.
2. Deduce $\neg A(x)$.
3. Conclude $∀x: A(x)⇒B(x)$.

**By contradiction:**

1. Assume $\neg(∀x\in S\,P(x))$, i.e. $\exists x\in S: \neg P(x)$.
2. Derive a contradiction.
3. Conclude $∀x\in S\,P(x)$.

**Disproving a universal:**  Give **one counterexample** $x$ with $\neg P(x)$.

### Existential statements — “there exists”

> Form: **$∃x∈S, P(x)$.**

**Constructive existence (best):**

1. Propose a witness $x:=\text{…}$.
2. Verify $x∈S$ and $P(x)$.

**Non-constructive (allowed if logic permits):**

1. Show $\neg(\forall x\in S\,\neg P(x))$.
2. Conclude $\exists x\in S\,P(x)$ (e.g., by the Pigeonhole Principle).

**Disproving an existential:**

- Prove its negation: **$∀x∈S, ¬P(x)$.**

### Uniqueness — “there exists a unique”

> Form: **$∃! x∈S, P(x)$.**

**Two-step pattern:**

1. **Existence:** find $x_0$ with $P(x_0)$.
2. **Uniqueness:** assume $P(x)$ and $P(y)$; show $x=y$.

### “For all … there exists …”

> Form: **∀x∈S ∃y∈T : R(x,y).**

**Strategy:** start with an **arbitrary** $x$, then **define $y$ in terms of $x$**.

- Example: $\mathbb N\,∃m∈\mathbb N: m>n$.

    Take arbitrary $n$; choose $m=n+1$; verify $m>n$.

### “There exists … for all …”

> Form: **$∃y∈T ∀x∈S : R(x,y)$.**

**Strategy:** find a **single universal witness** $y_0$ that works for every $x$.

- Counterexample pattern (to show it’s false):

    Assume such $y_0$ exists; pick a **clever $x$** (often depending on $y_0$) to break $R(x,y_0)$.

- Example (false): $\exists M\in\mathbb N\,∀n\in\mathbb N: n\le M$.

### Implications + quantifiers

> Common shapes and go-to approaches:
- **$∀x[A(x)⇒B(x)]∀x [A(x)⇒B(x)]$**: arbitrary $x$, assume $A(x)$, prove $B(x)$.
- **$∃x[A(x)∧B(x)]∃x [A(x)∧B(x)]$**: give a witness $x$ and verify both.
- **$∀x∃y[R(x,y)]∀x∃y [R(x,y)]$**: arbitrary $x$, define $y=f(x)$.
- **$∃y∀x[R(x,y)]∃y∀x [R(x,y)]$**: propose one $y$ that works for all $x$ (harder).

### Negation rules (vital for contradiction and counterexamples)

- $¬(∀x P(x)) ⟺ ∃x ¬P(x)\neg(∀x\,P(x)) \iff ∃x\,\neg P(x)$.
- $¬(∃x P(x)) ⟺ ∀x ¬P(x)\neg(∃x\,P(x)) \iff ∀x\,\neg P(x)$.
- $¬(A⇒B) ⟺ A∧¬B\neg(A⇒B) \iff A∧\neg B$.
- $¬(∀x∃y R) ⟺ ∃x∀y ¬R\neg(∀x∃y\,R) \iff ∃x∀y\,\neg R$.
- $¬(∃y∀x R) ⟺ ∀y∃x ¬R\neg(∃y∀x\,R) \iff ∀y∃x\,\neg R$.

## ❓ QA

> …

## Related

- [Description](description.md)
- [Metalogic](metalogic.md)
- [Induction](induction.md)

## References

- [Proof writing](https://artofproblemsolving.com/wiki/index.php/Proof_writing)
- https://en.wikipedia.org/wiki/Proof_theory
- [A Primer on Mathematical Proof](https://dept.math.lsa.umich.edu/~jchw/PrimerOnProof.pdf)
- https://en.wikipedia.org/wiki/Zero-knowledge_proof
- Quisquater, Jean-Jacques, et al. "How to explain zero-knowledge protocols to your children." Conference on the Theory and Application of Cryptology. New York, NY: Springer New York, 1989.
- https://en.wikipedia.org/wiki/Mathematical_proof
- https://en.wikipedia.org/wiki/List_of_mathematical_proofs
