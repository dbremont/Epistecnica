---
tags: [note, formal-system, semantic]
---

# Semantics

> A **semantic model** of a **programming language (PL)** is a formal framework or **mathematical representation** that defines the **meaning and behavior** of programs written in that language.

## Term Linguistic

### What is the meaning of the term “semantics”?

### What are the concrete conceptualizations of the term “semantics”?

| Conceptualization | Author | Description |
| --- | --- | --- |
| **Sense–Reference Semantics (Two-level meaning theory)** | Gottlob Frege | Distinguishes between *Sinn* (sense: mode of presentation) and *Bedeutung* (reference: object denoted). Semantics is the mapping from linguistic expressions to **reference** mediated by sense. This introduces intensional structure: meaning is not reducible to denotation alone. |
| **Truth-Conditional Semantics** | Alfred Tarski (foundational), later developed by Davidson | Meaning of a sentence is its truth conditions—i.e., the conditions under which it would be true in a model of the world. Semantics becomes a formal mapping from language to truth values via model theory. |
| **Model-Theoretic Semantics** | Tarski (foundation), Montague-style formalization | Semantics is defined via interpretation functions from syntactic expressions to elements in a mathematical model (sets, relations, functions). Natural language is treated as formally interpretable like logic. |
| **Compositional Semantics (Principle of Compositionality)** | Frege (origin), formalized in Montague grammar | Meaning of a complex expression is a function of the meanings of its parts and their syntactic combination rules. This is a structural constraint on any semantic system. |
| **Formal Semantics of Natural Language (Montague Semantics)** | Richard Montague | Treats natural language as a typed formal system. Uses lambda calculus and intensional logic to assign precise meanings to linguistic expressions. Bridges syntax, semantics, and logic. |
| **Use-Theoretic Semantics (Meaning as Use)** | Ludwig Wittgenstein | Meaning is not an abstract mapping but arises from rule-governed social use within “language games.” Semantics is grounded in pragmatic activity rather than model-theoretic reference. |
| **Intensional / Possible Worlds Semantics** | Developed in modern logic (Carnap → Kripke tradition) | Meaning is a function from possible worlds to extensions. Captures modality (necessity, possibility), belief, and counterfactuals by evaluating truth across alternative worlds. |
| **Verificationist Semantics** | Logical positivist tradition (e.g., Carnap) | Meaning of a statement is its method of verification. A sentence is meaningful only if its truth conditions are empirically testable or analytically derivable. |
| **Structuralist Semantics (Relational meaning in a system of signs)** | Ferdinand de Saussure | Meaning is defined relationally within a system of differences between signs (signifier/signified). Semantics is internal to the linguistic system rather than reference to external reality. |
| **Truth-Value Assignment Semantics (Semantic valuation function)** | Formal logic tradition (Tarski lineage) | Semantics is defined as a valuation function assigning truth values to formulas relative to an interpretation and variable assignment. Focus is on formal correctness rather than cognitive meaning. |
| **Cognitive / Conceptual Semantics** | Modern cognitive linguistics (e.g., Lakoff, Langacker—post-Fregean tradition) | Meaning is grounded in mental representations, embodied cognition, and conceptual structures rather than abstract truth conditions. Semantics is tied to human conceptualization mechanisms. |

## Formal System Semantics Tool Set

> Note: This is a very specific used of the term semantics - different from the used in linguistics of Human Languages.

> We can call this **formal semantics**, or **interpretation**, referring to the process by which complex expressions are systematically evaluated or reduced to well-defined values (such as truth values, objects, or structured denotations) within a formal system.

| **Formal Semantic Framework** | **Description** |
| --- | --- |
| **Operational Semantics** | Describes how the program executes step-by-step. |
| **Denotational Semantics** | Represents the meaning of a program using mathematical functions or objects. |
| **Axiomatic Semantics** | Defines the behavior of programs through a set of logical axioms and inference rules. |
| **Translation Semantics** | Deals with translating high-level programming languages into lower-level languages or machine code. |
| **Declarative Semantics** | Emphasizes what a program should accomplish rather than how it should be executed. |
| **Static Semantics** | It focuses on the properties of programs that can be determined at compile-time without executing the program. |
| **Dynamic Semantics** | Describes how a program behaves at runtime. |
| **Temporal Semantics** | Deals with the timing and sequencing of program actions. |
| **Concurrency Semantics** | Defines how concurrent programs interact and synchronize. |
| **Model Checking Semantics** | Focuses on formal methods for verifying the correctness of concurrent and distributed systems. |
| **Action Semantics** | Describes the behavior of programs using actions and transitions. |
| **Hoare Logic** | A formal system for reasoning about the correctness of programs. |
| **Kripke Semantics** | Used in modal logic to represent the possible worlds in which statements are true or false. |
| **Type Systems** | Define the set of data types and operations available in a language. |
| **Lambda Calculus** | A mathematical formalism for representing and manipulating functions. |
| **Process Calculi** | Formal models for concurrent and distributed systems. |
| **Category Theory** | An abstract algebraic framework for studying mathematical structures. |

## Logical Interpretation

> This is a broader concept that includes **evaluating** propositions but also encompasses understanding or assigning meaning to logical formulas in a specific context or model.

> **Logical interpretation** involves defining how a **proposition** should be understood within a particular **model** or **structure**. It involves interpreting the symbols, variables, and relations used in logical expressions in terms of the world state or system.

> Note: Logical Evaluation and Interpretation are very related terms;  but there are technicalities between them.

## **Logical Evaluation**

> This refers to the process of determining the truth value (true or false) of a **proposition** (or logical statement) given a specific **world state** or **model**.

> In **modal logic** or **possible worlds semantics**, the evaluation process assesses whether a proposition is true or false in a particular possible world or state.

> **Logical evaluation** answers questions like "Is the proposition true in this specific world?"

## QA

## Related

- [Operational Semantics](operational-semantics.md)
- [Denotational Semantics](denotational-semantics.md)

## References

- [Reichenbach’s (1947) Theory of Tense](http://www.glottopedia.org/index.php/Reichenbach%27s_(1947)_theory_of_tense)
- https://en.wikipedia.org/wiki/Semantics
