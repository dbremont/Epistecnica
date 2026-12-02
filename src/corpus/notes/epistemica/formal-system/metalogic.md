---
tags: [note, formal-system, logic]
---

# Metalogic

> **Metalogic** is the study of **properties of formal logical systems themselves**, rather than the propositions those systems describe. It examines **consistency, completeness, soundness, decidability, and provability** of logical systems. Essentially, metalogic is “logic about logic.”

## Formulation

$\text{Metalogic} : L \times P \rightarrow V$:

- $L$ = a formal logical system (syntax + semantics + inference rules)
- $P$ = a property of a logical system (soundness, completeness, consistency, decidability, etc.)
- $V$ = verification or proof of that property

## Logical System

| Aspect | **Description** |
| --- | --- |
| **Syntax** | The set of symbols, formulas, and rules for constructing well-formed expressions in the system. |
| **Domain** | The kinds of entities the system can reason about (e.g., propositions, objects, relations, sets). |
| **Semantic** | The interpretation of formulas that assigns meaning or truth values, typically via models or valuations. |
| **Operators** | Logical connectives and quantifiers used to build statements, such as `¬, ∧, ∨, →, ↔, ∀, ∃`. |
| **Key Properties** | Formal characteristics of the system, such as soundness, completeness, consistency, and decidability. |
| **Structural Rules** | Rules that govern how assumptions can be manipulated in derivations (e.g., weakening, contraction, exchange). |
| **Inference Rules** | Rules that define valid logical derivations, such as modus ponens, modus tollens, and hypothetical syllogism. |

## Property

> Which properties do we verify about Logical Systems?

| **Property** | **Description** |
| --- | --- |
| **Soundness** | All derivable statements are semantically true in every model of the system |
| **Completeness** | All semantically true statements are derivable in the system |
| **Consistency** | No statement can be both derived and refuted |
| **Decidability** | There exists a procedure to determine whether any statement is derivable |
| **Independence of Axioms** | No axiom can be derived from the others |
| **Categoricity** | All models of a theory are isomorphic (up to structure) |
| **Expressive Power** | The range of statements the system can represent |
| **Compactness** | If every finite subset of a set of formulas is satisfiable, the whole set is satisfiable |

## Technique

> How do we prove the properties of logical systems?

| **Technique** | **Description** | **Case Study** |
| --- | --- | --- |
| **Semantic Proof** | Show that derivation rules preserve truth in all models | Soundness of propositional logic via truth tables |
| **Proof-Theoretic / Model-Theoretic Construction** | Construct derivations or models to show all semantically true statements are derivable | Henkin construction for completeness of FOL |
| **Meta-Theoretic Argument** | Use reasoning about the system itself to show no contradiction is derivable | Consistency proof of a Hilbert-style axiom system |
| **Algorithmic Procedure / Reduction** | Construct a decision procedure or reduce problem to a known decidable one | Decidability of propositional logic via truth tables; semi-decidability of FOL via enumeration |
| **Model Construction / Counter-Model** | Build a model showing that removing an axiom invalidates some derivations | Independence of Peano axioms |
| **Model-Theoretic Argument** | Show all models satisfy a certain property or are isomorphic | Categoricity of second-order Peano arithmetic |
| **Comparative Translation** | Compare expressive power by translating formulas between systems | Showing that FOL can express relations that propositional logic cannot |
| **Finite / Ultraproduct Techniques** | Use model-theoretic constructions to prove compactness or related properties | Compactness theorem in FOL using ultraproducts |

## Result

> List of famous results in metalogic.

| **Result** | **Description** | **Logician** | **Year** |
| --- | --- | --- | --- |
| **Completeness Theorem** | All semantically true statements in first-order logic are derivable | Kurt Gödel | 1930 |
| **Soundness Theorem** | All derivable statements are semantically true | Kurt Gödel | 1930 |
| **Incompleteness Theorems** | Any sufficiently expressive formal system cannot be both complete and consistent; some true statements are unprovable | Kurt Gödel | 1931 |
| **Compactness Theorem** | If every finite subset of a set of FOL formulas is satisfiable, then the whole set is satisfiable | Kurt Gödel / Malcev / Henkin | 1930s–1940s |
| **Löwenheim–Skolem Theorem** | If a countable first-order theory has a model, it has a countable model | Leopold Löwenheim / Thoralf Skolem | 1915 / 1920 |
| **Decidability of Propositional Logic** | There exists an algorithm to determine if a propositional formula is a tautology | Emil Post / Church / Turing | 1920s–1930s |
| **Undecidability of FOL** | There is no algorithm that decides all first-order statements | Alonzo Church / Alan Turing | 1936–1937 |
| **Consistency Proofs** | Demonstrations that certain systems (like arithmetic) do not derive contradictions | David Hilbert / Gerhard Gentzen | 1930s–1940s |
| **Gödel Numbering / Arithmetization of Syntax** | Encoding statements, proofs, and formulas as numbers to reason about them formally | Kurt Gödel | 1931 |
| **Completeness of Propositional Logic** | Every tautology is derivable in propositional calculus | Emil Post / Hilbert | 1920s–1930s |

## Related

- [Proof](proof.md)
- [Classical Logic](classical-logic.md)
- [Logic](logic.md)

## References

- https://en.wikipedia.org/wiki/Metalogic
- https://philosophy.stackexchange.com/questions/93548/logic-vs-metalogic
- https://en.wikipedia.org/wiki/Effective_method
- [https://logicafhuc.wordpress.com/wp-content/uploads/2015/08/geoffrey-hunter-metalc3b3gica-copia-1.pdf](https://logicafhuc.wordpress.com/wp-content/uploads/2015/08/geoffrey-hunter-metalc3b3gica-copia-1.pdf)
