---
tags: [note, formal-system, logic, computation]
order: 0
---

# Formal System

> **Topics:** Formal Systems (Symbolic Systems) ,  Logic and Foundations of  Mathematics, Computation.

> Logic is a **formalization of reasoning** (declaration calculus at the most fundamental level).

> Logic is a tool for representing statements, arguments and propositions ; and computing on them for the **inference of valid conclusions**.

> Logic thelos in computing valid conclusions from  a set premises.

> Logic:  is the study of logical frameworks.

> Logical Framework: `Set of Premises → Conclusion`.

> Dal lat. logĭca, dal gr. logikḗ (tékhnē) ‘(l'arte) della logica’, der. dell'agg. logikós ‘logico’. Science of Exact **Reasoning**.

> ¿What reliable **methods** do we have  for  inference and it’s evaluation Proposititons → Conclusions? That’s the job of a logicism.

> A "**logical representation**" refers to a conceptual or abstract depiction of information or entities, emphasizing the relationships, structures, and rules that govern them without necessarily reflecting a direct physical or concrete manifestation.

> Extensionality: …

> Intensionality: …

> Logical representation of reality involves **breaking down** the **components of reality** into **structured and formalized elements** that can be manipulated and reasoned about logically.

> **Logical Systems** are structured frameworks for formal reasoning that use symbols and rules to represent and manipulate propositions, relations, and inferences to derive conclusions and solve problems.

> Formal Language: …

> Formal System:  Formal Language + Deduction Model (Semantics Models).

> Well-define formula: …

> Automata Theory:  Automata theory deals with the definitions and properties of **mathematical models of computations**.

> Complexity Theory:  How **hard is a problem**? What makes a **problem hard**? Note hard means computational resource intensive.

> Computational Theory:  Is This Problem Solvable?

> **Structural rules** are **general inference rules** that apply to **all types of premises**, regardless of their specific logical content. They govern the **structure** of proofs rather than the manipulation of specific logical connectives. This is what distinguishes them from **logical rules**, which define how particular logical operators (e.g., ∧, ∨, →, ¬) behave.

> In formal proof systems like **sequent calculus** or **natural deduction**, structural rules ensure flexibility in reasoning by allowing operations like **reordering (exchange)**, **duplication (contraction)**, and **discarding (weakening)** of assumptions.

> Computation (Process) /  Non Computational (Deductive / Inductive) Methods.

QA:

- …

## Index

### Foundations

- [Set Theory](set-theory.md) — Set Theory
- [Zermelo-Fraenkel Set Theory (ZF)](zermelo-fraenkel-set-theory-zf.md)
- [Russell's Paradox](russells-paradox.md) — Set Theory
- [Axiom](axiom.md)
- [Model Theory](model-theory.md)
- [Type Theory](type-theory.md) — Type Theory
- [Category Theory](category-theory.md) — Category Theory
- [Functor](functor.md) — Category Theory
- [Topoi](topoi.md) — Category Theory
- [Catamorphism](catamorphism.md) — Category Theory
- [F-coalgebra](f-coalgebra.md) — Category Theory
- [Coinduction](coinduction.md) — Category Theory
- [Herbrandization](herbrandization.md)
- [Gödel's Incompleteness Theorems](godels-incompleteness-theorems.md)

### Logic

- [Logic](logic.md) — Logic
- [Classical Logic](classical-logic.md) — Logical Formalism
- [Modal Logic](modal-logic.md) — Logical Formalism
- [Substructural Logic](substructural-logic.md) — Logical Formalism
- [Metalogic](metalogic.md) — Logic
- [Description](description.md) — Logic
- [Fallacy](fallacy.md) — Logic
- [Proof](proof.md) — Proof Theory
- [Induction](induction.md) — Proof Theory
- [Kripke Semantics](kripke-semantics.md) — Semantic
- [Possible World](possible-world.md) — Semantic

### Computation

- [Computation](computation.md) — Computation
- [Turing Machine](turing-machine.md) — Computation
- [Hypercomputation](hypercomputation.md) — Computation
- [SKI Combinator](ski-combinator.md) — Computation
- [Term Rewriting System](term-rewriting-system.md) — Computation
- [(Church–Turing Thesis) Computationalism](church-turing-thesis-computationalism.md) — Computation
- [Event Structure](event-structure.md)

### Language and Semantics

- [Formal Language](formal-language.md) — Formal Language
- [Backus-Naur Form (BNF)](backus-naur-form-bnf.md) — Formal Language
- [Semantics](semantics.md) — Semantic
- [Operational Semantics](operational-semantics.md) — Semantic
- [Denotational Semantics](denotational-semantics.md) — Semantic
- [Floyd–Hoare Logic](floyd-hoare-logic.md) — Semantic

### Other

- [Topic](topic.md) — Notion placeholder

## **Formal System**

> A **formal system** is a structured framework consisting of a finite set of symbols, formation rules, and inference rules used to generate and manipulate well-defined statements within a logical or mathematical domain.

> **Objects:** Entities in the domain being represented, including physical objects, abstract concepts, or individuals of interest.

> **Properties:** Characteristics or attributes associated with objects, which can be binary, quantitative, or qualitative.

> **States:** Conditions or configurations of the world at a particular moment, encompassing properties, relationships, and events.

> What is the relationship between **Properties and  States?**

> **Events:** Actions, occurrences, or changes in the state of the world, often involving objects, properties, and relations.

> **Predicates:** Logical expressions describing properties or relations, used to make statements about objects and their attributes or interactions.

> **Variables:** Symbols representing unknown or generic entities within logical expressions, allowing for generality in representations.

> **Quantifiers:** Expressions like “for all” (∀) and “there exists” (∃) that indicate the scope of variables in logical formulas, specifying universal or existential statements.

> **Functions:** Mappings of objects to other objects, modeling processes or computations that transform input values into new values.

> **Constraints:** Conditions or restrictions on possible states or relationships, narrowing down interpretations and ensuring consistency.

> A **relation is a set** of ordered pairs, typically defined on two sets, where each pair consists of an element from the first set and an element from the second set, indicating a specific relationship between these elements.

Formal Systems:

- Set Based Definitions (Turing  Machines,  Hilbert Spaces, …)
- Process-Based (Category Theory, Lambda Calculus, Categorical Quantum Mechanics)
- …

| **Building Block** | **Description** |
| --- | --- |
| **Alphabet (Symbols)** | A finite set of symbols (letters, numbers, operators) used to construct expressions. |
| **Syntax (Formation Rules)** | Rules that determine how symbols can be combined to form valid expressions (well-formed formulas). |
| **Axioms** | A set of statements assumed to be true within the system without needing proof. |
| **Inference Rules** | Rules that allow the derivation of new statements from existing ones (e.g., modus ponens). |
| **Theorems** | Statements that can be derived from the axioms using the inference rules. |
| **Proofs** | A sequence of logical steps showing how a theorem is derived from axioms using inference rules. |
| **Semantics (Interpretation)** | Assigns meaning to the symbols and expressions within the system (optional for some formal systems). |
| **Consistency** | A system is consistent if it does not derive both a statement and its negation. |
| **Completeness** | A system is complete if every true statement within the system can be derived as a theorem. |
| **Decidability** | A system is decidable if there exists an algorithm to determine whether any given statement is a theorem. |

## Logical System

> …

## Axiomatic System

> **Axiom:** Fundamental statements or assumptions that establish the foundational principles of a logical system, used as the basis for deriving conclusions.

## Computational Formal System

> Mapping formal system (mathematics) into a computational framework.

> What hinders the adoption of computational languages even for formulating AI algorithms (papers are using math instead of pytorch) may be the absence of a general and abstract language that maps the library of common mathematical primitives onto proven implementation constraints.

> I am sad that Stephen Wolfram did not have the ambition to develop a serious replacement for mathematics, and instead gave us the world's most fancyful and restrictively copyrighted version of Lisp. - Joshua Bach

> Imagine the elegance of a universal mathematical language that has different drivers for different substrates, and that can interface seamlessly across human minds and computers. It includes representations of geometry that can be interpreted by our visual and auditory system.

## Meta Modelling Frameworks

> Also known as: Metalogic, …
> Formal tools for representing logic and mathematics.
> The foundations of logic (metamodels) are essential for studying logical systems.

| **Field** | **Description** |
| --- | --- |
| **Combinatory Logic** | A variable-free system that constructs complex expressions using combinators, eliminating the need for variables in mathematical logic. |
| **Lambda Calculus** | A formal system for expressing computation through function abstraction and application, forming the basis of functional programming. |
| **Type Theory** | Classifies expressions into types to avoid paradoxes and inconsistencies, serving as a foundation for programming languages and formal verification. |
| **Proof Theory** | Studies mathematical proofs by formalizing logical consequence and analyzing proof structures. |
| **Model Theory** | Examines the relationship between formal languages and their interpretations (models), determining how structures satisfy logical axioms. |
| **Category Theory** | Describes mathematical structures and their relationships through categories, functors, and transformations, unifying mathematical concepts. |
| **Sequent Calculus** | A logic system emphasizing proof structure and statement validity, extensively used in proof theory. |
| **Automata Theory** | Analyzes abstract machines and their computational capabilities, forming a foundation for theoretical computer science. |
| **Formal Language Theory** | Studies the syntax and grammar of formal languages, providing tools for structuring computation and formal systems. |
| **Set Theory** | Investigates sets—collections of objects—and serves as a foundation for most of mathematics. |
| **Topoi Theory** | A categorical generalization of set theory, providing a unifying framework for logic, geometry, and mathematical structures. |
| **Higher-Order Logic** | Extends first-order logic by allowing functions and predicates to take other functions and predicates as arguments. |
| **Universal Algebra** | Studies algebraic structures such as Boolean algebras and lattices, which are fundamental in logic and computation. |
| **Linguistic Semantics** | Explores how natural language maps to formal logic, focusing on the translation of linguistic expressions into logical representations. |
| **Algebraic Logic** | Investigates logical systems using algebraic methods, emphasizing operations and equations. |
| **Categorical Logic** | Applies category theory to logic, offering a structural metamodel for logical systems. |
| **Coalgebraic Logic** | Models the behavior and dynamics of logical systems using dual concepts of algebra and coalgebra, especially in computer science. |
| Theoretical Conmputation |  |

## Abstract Algebraic Logic

> Boolean algebra is an **algebraic structure** that belongs to the broader category of **distributive lattices** with complements, and it plays a central role in logic, set theory, and computer science.

| **Logic System** | **Algebraic Structure** | **Key Operators** | **Description** |
| --- | --- | --- | --- |
| **Boolean Logic** | Boolean Algebra | AND (∧), OR (∨), NOT (¬) | Represents classical propositional logic, dealing with true/false values. |
| **Heyting Logic** | Heyting Algebra | AND (∧), OR (∨), NOT (¬), Implication (→) | Used in intuitionistic logic, where the law of excluded middle does not hold. |
| **Modal Logic** | Modal Algebra (e.g., Kripke Frames) | Necessity (□), Possibility (◇) | Extends classical logic with operators for necessity and possibility. |
| **Fuzzy Logic** | MV-Algebra (Multi-Valued Algebra) | AND, OR, NOT, Implication, Degree of truth | Generalizes Boolean logic, allowing for degrees of truth between 0 and 1. |
| **Lukasiewicz Logic** | MV-Algebra | AND, OR, NOT, Implication, Truth values in [0,1] | A form of many-valued logic based on continuous truth values. |
| **Relevance Logic** | De Morgan Algebra | AND (∧), OR (∨), NOT (¬), Implication (→) | A system where implications are only valid when the premise is relevant to the conclusion. |
| **Quantum Logic** | Orthomodular Lattices | AND (∧), OR (∨), NOT (¬), Quantum conjunction | Describes the logical structure of quantum mechanics, where classical logic fails. |
| **Linear Logic** | C*-Algebra | Tensor (⊗), Plus (⊕), Negation (¬), Exponentials (!, ?) | A substructural logic focusing on resource sensitivity. |
| **Paraconsistent Logic** | Paraconsistent Algebra | AND, OR, NOT, Contradiction | Handles contradictory statements without trivializing the system. |
| **Lattice Logic** | Lattice (Join and Meet) | Meet (∧), Join (∨) | A more general structure used to represent partial orderings and logic. |
| **Algebraic Set Theory** | Heyting and Boolean Algebra | AND, OR, NOT, Implication (→), Sets, Membership | Combines algebra with set theory, using logical operations to study sets. |
| **T-norm Based Logic** | T-Norm Algebra | AND, OR, NOT, T-norms (triangular norms) | Extends fuzzy logic using t-norms for generalized conjunction. |

## Limits  of Formal Systems

> **Formal Analysis** is the rigorous, mathematical  examination of systems (e.g., programs, protocols, or mathematical  structures) using formal methods—logic, automata theory, and proof  systems—to derive precise, verifiable conclusions about their behavior,  correctness (safety/liveness properties), or computational complexity,  typically via techniques such as model checking, theorem proving, or  abstract interpretation, all grounded in a well-defined semantics and  syntax to ensure unambiguous interpretation and algorithmic  verifiability.

> Limits of Formal Systems in Formalizing Systems.

> Limits of Mathematics: …

> Limits of Classical Computation: …

- **Alternative Logics**: Paraconsistent, fuzzy, and substructural logics address classical limitations but introduce new trade-offs.
- **Interdisciplinary Limits**: Cognitive science and physics (e.g., quantum gravity) may reveal further constraints.
- **Emergent Systems**: Complex systems (e.g., neural networks) challenge traditional formal analysis.

| **Category** | **Specific Limit** | **Formal Result/Principle** | **Implications** | **Related Concepts** |
| --- | --- | --- | --- | --- |
| **Provability** | Incompleteness | Gödel's First Incompleteness Theorem | Any sufficiently powerful system contains true but unprovable statements. | Peano Arithmetic, ZFC |
|  | Unprovability of Consistency | Gödel's Second Incompleteness Theorem | A system cannot prove its own consistency. | Consistency proofs |
| **Computability** | Algorithmic Unsolvability | Halting Problem (Turing) | No general algorithm can decide if arbitrary programs halt. | Rice's Theorem |
|  | Undecidability of First-Order Logic | Church-Turing Thesis | Validity in first-order logic is undecidable. | Entscheidungsproblem |
| **Complexity** | Intractability | P ≠ NP Conjecture | Efficient solutions may not exist for NP problems. | NP-completeness |
|  | Exponential Time Hierarchies | Time Hierarchy Theorem | Problems outside P require infeasible resources for large inputs. | EXPTIME, PSPACE |
| **Expressiveness** | Trade-offs in Logical Systems | Lindström's Theorems | No logic is both compact and complete beyond first-order. | Second-order logic |
|  | Inability to Define Finiteness | Compactness Theorem | First-order logic cannot axiomatically enforce finite models. | Löwenheim-Skolem Theorem |
| **Self-Reference** | Undefinability of Truth | Tarski's Undefinability Theorem | Truth in a system cannot be defined within that system. | Semantic paradoxes |
|  | Limitations of Self-Verification | Löb's Theorem | A system can only prove certain self-referential truths conditionally. | Provability logic |
| **Philosophical** | Non-Formalizable Reasoning | Wittgenstein's Private Language Argument | Informal human reasoning may resist complete formalization. | Ordinary language philosophy |
|  | Constructivist Challenges | Intuitionism (Brouwer) | Rejects excluded middle for infinite domains; truth requires proof. | Constructive mathematics |
| **Physical** | Thermodynamic Limits | Landauer's Principle | Information processing has minimal energy costs. | Reversible computing |
|  | Quantum Limits | Bekenstein Bound | Finite information density in physical space. | Holographic principle |
| **Model-Theoretic** | Non-Standard Models | Skolem's Paradox | Countable models of set theory satisfy uncountable axioms. | Multiverse of sets |
|  | Independence Results | Cohen's Forcing | Some statements (e.g., CH) are independent of ZFC. | Axiom of Choice |
| **Practical** | Scalability Issues | State Explosion Problem | Model checking fails for large systems due to exponential growth. | Formal verification |
|  | Human Understanding | Cognitive Limits | Human comprehension of complex proofs is inherently limited. | Automated theorem proving |

| **Problem** | **Description** | **Example** |
| --- | --- | --- |
| **Paradoxes** | Logical reasoning can lead to contradictions or counterintuitive results. | The **Liar Paradox** ("This sentence is false") and **Russell’s Paradox** in set theory. |
| **Incomplete Representation of Reality** | Logic often fails to capture the complexity or ambiguity of real-world situations. | Classical logic struggles with vagueness, ambiguity, or uncertainty in natural language. |
| **The Problem of Meaning** | Logic focuses on the syntactic manipulation of symbols but neglects the meaning of those symbols. | Gödel's **Incompleteness Theorem** highlights the gap between syntactic consistency and semantic truth. |
| **The Problem of Infinity** | Concepts involving infinity can lead to paradoxes or challenges in understanding. | **Cantor’s Paradox** in set theory and contradictions about the size of different infinities. |
| **The Problem of Self-Reference** | Self-referential statements can create logical impasses or contradictions. | **The Liar Paradox** and Gödel's **self-referential formulas** in incompleteness theory. |
| **Non-Classical Logics** | Classical logic does not always align with more complex real-world reasoning, leading to alternative logics. | **Modal logic** and **Intuitionistic logic**, which reject the Law of Excluded Middle. |
| **Vagueness** | Classical logic assumes precise true/false values, but many terms in natural language are vague. | The term "tall" has no clear-cut boundary, which is problematic for classical logic’s true/false dichotomy. |
| **Inference Problems** | Some logical inferences can lead to conclusions that feel counterintuitive or invalid. | **Affirming the consequent** and other reasoning fallacies that produce invalid conclusions. |
| **Inductive Inference** | Inductive reasoning cannot guarantee conclusions, leading to **inductive skepticism**. | The **Problem of Induction**: Observing the sun rise every day does not guarantee it will rise tomorrow. |
| **Formalism and Interpretation** | Formal systems often lack a connection to the real world, making interpretation difficult. | A formal logical proof may be valid but have no practical or empirical meaning. |
| **Logical Pluralism** | There is no single "correct" logical system; different systems are suited for different contexts. | **Classical logic**, **Intuitionistic logic**, and **Fuzzy logic** are all applicable in different scenarios. |
| **Decidability** | Some logical systems are undecidable, meaning there is no algorithm to determine the truth of all propositions. | Gödel’s **Incompleteness Theorems** show that true statements in complex systems cannot be proven. |

## Conceptual Model: Foundation

- [Conceptual Model: Formal System](/corpus/notes/epistemica/formal-system/formal-system.csv)
- [Formal System Relations](/corpus/notes/epistemica/formal-system/formal-system-relations.csv)

## References

- Hacking, Ian. "What is logic?." *The journal of philosophy* 76.6 (1979): 285-319.
- [Logic](https://en.wikipedia.org/wiki/Logic)
- [Logical reasoning](https://en.wikipedia.org/wiki/Logical_reasoning)
- [Mathematical logic](https://en.wikipedia.org/wiki/Mathematical_logic)
- [Inductive Reasoning](https://en.wikipedia.org/wiki/Inductive_reasoning)
- [The Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/)
- [Markov Logic: A Unifying Framework for Statistical Relational Learning](https://homes.cs.washington.edu/~pedrod/papers/isrl.pdf)
- [Markov Logic: An Interface Layer for Artificial Intelligence](https://www.semanticscholar.org/paper/Markov-Logic%3A-An-Interface-Layer-for-Artificial-Domingos-Lowd/08afa5a5787b92913e80a00727ce7890b47111cc)
- [The Meaning of If](https://www.amazon.com/Meaning-If-Justin-Khoo/dp/0190096705)
- [Logical Fallacies](https://www.logicalfallacies.org/)
- Johan van Benthem. A Brief History of Natural Logic.
- Reiter, Raymond. “A logic for default reasoning.” Artificial intelligence 13.1-2 (1980): 81-132.
- Posterior Analytics [https://en.wikipedia.org/wiki/Posterior_Analytics](https://en.wikipedia.org/wiki/Posterior_Analytics)
- [Aristotle on Scientific Explanation: introduction to his Posterior Analytics](https://www.youtube.com/watch?v=h6mrM3KgJXc)
- [Positive and normative statements](https://en.wikipedia.org/wiki/Positive_and_normative_statements)
- [Is–ought problem](https://en.wikipedia.org/wiki/Is%E2%80%93ought_problem)
- https://en.wikipedia.org/wiki/Formal_system
- https://en.wikipedia.org/wiki/Gödel's_incompleteness_theorems
- [Relation (mathematics)](https://en.wikipedia.org/wiki/Relation_(mathematics))
- https://en.wikipedia.org/wiki/Non-classical_logic
- https://www.rep.routledge.com/articles/thematic/formal-languages-and-systems/v-1
- https://cs.stackexchange.com/questions/42443/relationship-between-formal-system-and-formal-languages
- https://en.wikipedia.org/wiki/Formal_language
- [Formal Languages](https://en.wikipedia.org/wiki/Formal_language)
- https://en.wikipedia.org/wiki/Recursively_enumerable_language
- https://en.wikipedia.org/wiki/List_of_logicians
- https://www.wolframscience.com/nks/notes-11-3--history-of-universality/
- https://writings.stephenwolfram.com/2020/12/combinators-and-the-story-of-computation/
- https://writings.stephenwolfram.com/2010/11/100-years-since-principia-mathematica/
- https://writings.stephenwolfram.com/2021/03/after-100-years-can-we-finally-crack-posts-problem-of-tag-a-story-of-computational-irreducibility-and-more/
- https://en.wikipedia.org/wiki/Theory_of_computation
- https://en.wikipedia.org/wiki/Model_of_computation
- https://en.wikipedia.org/wiki/Turing_completeness
- https://en.wikipedia.org/wiki/Automata_theory
- https://en.wikipedia.org/wiki/Automaton
- https://en.wikipedia.org/wiki/Unconventional_computing
- https://en.wikipedia.org/wiki/Primitive_recursive_function
- https://en.wikipedia.org/wiki/Circuit_(computer_science)
- https://www.youtube.com/watch?v=H16sZn4Wtg8
- What Computers Cannot Do: The Consequences of Turing-Completeness ([yzena.com](http://yzena.com/))
[https://news.ycombinator.com/item?id=39827102](https://news.ycombinator.com/item?id=39827102)
- https://en.wikipedia.org/wiki/Computability_theory
- https://plato.stanford.edu/entries/computation-physicalsystems/
- [Equation](https://en.wikipedia.org/wiki/Equation)
- What is an equation?
[https://ieeexplore.ieee.org/document/6481007https://sci-hub.se/10.1109/SYNASC.2012.79](https://ieeexplore.ieee.org/document/6481007https://sci-hub.se/10.1109/SYNASC.2012.79)
- [Governing equation](https://www.wikiwand.com/en/Governing_equation)
- https://en.wikipedia.org/wiki/Structural_rule
- https://en.wikipedia.org/wiki/Substructural_logic
- https://plato.stanford.edu/entries/logic-substructural/
- [An Introduction to Substructural Logics](https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=0a38394e92c21607555d2385932dd46fe7267a5d)
- https://en.wikipedia.org/wiki/Monotonicity_of_entailment
- https://en.wikipedia.org/wiki/Axiomatic_system
- https://en.wikipedia.org/wiki/Axiom
- https://en.wikipedia.org/wiki/Abstract_algebraic_logic
- https://en.wikipedia.org/wiki/Algebraic_logic
