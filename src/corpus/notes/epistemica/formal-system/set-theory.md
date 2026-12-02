---
tags: [note, formal-system, set-theory]
---

# Set Theory

> Set theory is a highly abstract and foundational framework in mathematics. Through its fundamental object — the set — it provides a basis for defining all other mathematical objects and the relationships between them.

## Set

> **Set** — In mathematics, a **set** is a well-defined **collection** of **distinct objects**, considered as a single entity. The objects in a set are called **elements** or **members**, and a set is usually denoted by listing its elements within curly braces, e.g., $A = \{1, 2, 3\}$.

> Note:  This concept - is very foundational - and basic - so it’s impossible to definite not in terms of a sort of intuition - so keep in mind - collection.

## Theory Space

> What is the set of set theories?

> What is `a set thoery`? Why is called a theory and not a framework?

> They represent distinct approaches to formalizing the concept of sets and avoiding paradoxes.

> Note: A Better name is Probably a Set System.

| **Set Theory** | **Description** | **Note(s)** | **Uses** |
| --- | --- | --- | --- |
| **Naive Set Theory** | Treats sets as arbitrary collections defined by any property. | Allows unrestricted comprehension, leading to **Russell's Paradox**. | Early foundations; intuitive reasoning about sets. |
| **Zermelo-Fraenkel Set Theory (ZF)** | Axiomatized theory restricting set formation with separation and foundation. | No **Axiom of Choice**. | Standard foundation for modern mathematics. |
| **Zermelo-Fraenkel Set Theory with Choice (ZFC)** | ZF plus the **Axiom of Choice**, enabling many classic results. | Most widely adopted foundational system. | General mathematics, algebra, analysis, topology. |
| **Von Neumann–Bernays–Gödel Set Theory (NBG)** | Extends ZF by distinguishing **sets** from **proper classes**. | Conservative extension of ZF; finitely axiomatizable. | Formalization of large collections (e.g., the class of all ordinals). |
| **Kelley–Morse Set Theory (KM)** | Stronger class theory with powerful comprehension schemes. | Stronger than NBG; can quantify over classes. | Advanced logic, large cardinal research. |
| **Constructive Set Theory (CZF)** | Intuitionistic variant of ZF emphasizing constructibility. | Avoids classical non-constructive principles. | Constructive mathematics, type theory foundations. |
| **New Foundations (NF)** | Russell’s type theory–inspired system allowing broad comprehension under stratification. | Avoids paradoxes via **stratified formulas**; controversial consistency status. | Alternative foundational investigations. |
| **Tarski–Grothendieck Set Theory** | ZF-like theory enriched with a strong axiom of universes. | Basis of the Mizar system; resembles Grothendieck universes. | Category theory, algebraic geometry, formal proof systems. |
| **Ackermann Set Theory** | Combines sets and proper classes with flexible rules. | Extends ZF-like reasoning while avoiding paradoxes. | Logic foundations, alternative frameworks. |
| **Cumulative Hierarchy (V)** | View of sets built in stages (V_\alpha) indexed by ordinals. | Core conceptual model behind ZF/ZFC. | Model theory, set-theoretic ontology. |
| **Alternative Set Theory (AST)** | A reworking of set-theoretic notions, often rejecting classical axioms. | Developed by Vopěnka; different universe structure. | Logic research, alternative foundations. |
| **Intuitionistic Set Theory** | Set theories interpreted over **intuitionistic logic**. | Rejects law of excluded middle; multiple variants exist. | Philosophy of mathematics, constructive reasoning. |
| **Fuzzy Set Theory** | Allows graded membership values in ([0,1]). | Suitable when boundaries are vague. | AI, control theory, decision systems. |
| **Rough Set Theory** | Represents sets using **lower** and **upper** approximations under indiscernibility. | Handles incomplete or imprecise data. | Data mining, ML, knowledge discovery. |
| **Crisp Set Theory** | Classical sets with binary membership. | Basis of classical mathematics. | Universal mathematical use. |

## Axiom Space

> Which are the axioms used to build set theories?

> Set theory or framework building blocks.

> What is the deep  consequences - power of the axiom of choice?

| **Axiom Name** | **System** | **Statement** | **Purpose** |
| --- | --- | --- | --- |
| **Axiom of Extensionality** | ZF, ZFC, Naive | Two sets are equal if they have the same elements. | Defines set equality. |
| **Axiom of Pairing** | ZF, ZFC | For any sets $a, b$, there exists a set $\{a, b\}$. | Constructs pairs of sets. |
| **Axiom of Union** | ZF, ZFC | For any set  $A$, there exists a set $\bigcup A$ containing all elements of elements of $A$. | Builds unions of sets. |
| **Axiom of Power Set** | ZF, ZFC | For any set $A$, there exists a power set $\mathcal{P}(A)$. | Constructs the set of all subsets of   $A$. |
| **Axiom of Infinity** | ZF, ZFC | There exists an infinite set (e.g., the set of natural numbers). | Ensures the existence of infinite sets. |
| **Axiom of Regularity (Foundation)** | ZF, ZFC | Every non-empty set  $A$ contains an element disjoint from  $A$. | Prevents circular set membership (e.g., $A \in A$). |
| **Axiom Schema of Replacement** | ZF, ZFC | If a function  $F$ is definable, the image of any set under $F$ exists. | Allows constructing sets by "replacing" elements via functions. |
| **Axiom Schema of Separation** | ZF, ZFC | For any set  $A$ and property $P$, $\{x \in A \mid P(x)\}$ exists. | Constructs subsets without unrestricted comprehension (avoids paradoxes). |
| **Axiom of Choice (AC)** | ZFC | For any collection of non-empty sets, there is a function that selects one element from each set. | Enables non-constructive proofs. Controversial but widely used. |
| **Axiom of Empty Set** | ZF, ZFC | There exists a set with no elements. | Provides a foundational empty set. |
| **Unrestricted Comprehension (Naive)** | Naive | For any property  $P$, $\{x \mid P(x)\}$ is a set. | Historical but leads to paradoxes. |

## Paradox

> Which are common paradoxes that emerge in **set theories**?

| **Paradox Name** | **Description** | **Resolution or Implications** |
| --- | --- | --- |
| **Russell's Paradox** | Arises from considering the set of all sets that do not contain themselves. Leads to contradiction: Does it contain itself? | Resolved by distinguishing between sets and proper classes (Zermelo–Fraenkel set theory with the Axiom of Separation). |
| **Cantor's Paradox** | States that the set of all sets must have a larger cardinality than any of its subsets, leading to contradictions. | Resolved by rejecting the idea of a "set of all sets"; treated as a proper class. |
| **Burali-Forti Paradox** | Concerns the "set of all ordinal numbers," which leads to the paradoxical conclusion that it must be both an ordinal and larger than itself. | Resolved by treating the class of all ordinals as a proper class, not a set. |
| **Cardinal Paradox** | Similar to Cantor's Paradox, but focuses on the cardinalities of sets and whether the "set of all cardinalities" is a valid set. | Same resolution as Cantor's Paradox: the "set of all cardinalities" is a proper class. |
| **Richard's Paradox** | A semantic paradox that involves definable real numbers and leads to contradictions when considering their enumeration. | Highlights the limits of definability; not strictly set-theoretic, but often related to formal language systems. |
| **Banach-Tarski Paradox** | States that a sphere can be decomposed into a finite number of non-overlapping pieces, reassembled into two spheres identical to the original. | Based on the Axiom of Choice, illustrating the counterintuitive consequences of infinite sets. |
| **Berry Paradox** | Concerns the smallest number that cannot be defined in fewer than 50 words, leading to self-referential contradiction. | Highlights issues with self-reference and definability rather than directly with sets. |
| **Skolem's Paradox** | Involves the Löwenheim-Skolem theorem, which states that countable models of set theory exist even for theories asserting uncountable sets. | Not a true paradox, but illustrates subtleties about the interpretation of "countable" and "uncountable" in formal systems. |
| **Zeno's Paradoxes** | Philosophical paradoxes about infinite sequences and limits, often discussed in the context of set theory and real numbers. | Resolved by modern calculus and formal understanding of limits; foundational to analysis rather than pure set theory. |
| **Grelling–Nelson Paradox** | Concerns self-referential adjectives like "heterological" (does not describe itself), leading to contradictions. | A semantic paradox illustrating self-reference issues, often related to logic and language, not exclusively set theory. |

## Related

- [Zermelo-Fraenkel Set Theory (ZF)](zermelo-fraenkel-set-theory-zf.md)
- [Russell's Paradox](russells-paradox.md)

## See also

- [ZFC](/view.html?p=notes/epistemica/meta/theory/foundation/zfc.md)

## References

- https://plato.stanford.edu/entries/set-theory/
- https://en.wikipedia.org/wiki/Axiom_schema_of_specification
