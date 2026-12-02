---
tags: [note, formal-system, category-theory]
---

# Category Theory

> …

> **Category theory** is usually the most versatile **meta-mathematical formalism** for abstractly representing processes, because it treats **processes as first-class citizens** (morphisms) and supports compositional reasoning.

## Category

> A category is a collection of objects (which may be sets or proper classes) together with a collection of morphisms (arrows) between these objects, equipped with an identity morphism for each object and a composition operation for morphisms, satisfying a set of axioms (associativity and identity).

> Note: Each object in the category can itself be a set or a class; it is not necessarily a “simple” element.

A **category** $\mathcal{C}$ consists of the following data:

1. A **class** of objects, denoted $\text{ob}(\mathcal{C})$
2. For each pair of objects $A, B \in \text{ob}(\mathcal{C})$, a **set** of morphisms (also called arrows) $\text{Hom}{\mathcal{C}}(A, B)$ *(or $\text{Mor}{\mathcal{C}}(A, B)$*), where each morphism $f \in \text{Hom}_{\mathcal{C}}(A, B)$ is written as $f: A \to B$
3. For each object $A \in \text{ob}(\mathcal{C})$, a **identity morphism** $\text{id}A \in \text{Hom}{\mathcal{C}}(A, A)$
4. For each triple of objects $A, B, C \in \text{ob}(\mathcal{C})$, a **composition function**:
$\circ: \text{Hom}{\mathcal{C}}(B, C) \times \text{Hom}{\mathcal{C}}(A, B) \to \text{Hom}_{\mathcal{C}}(A, C)$

These components must satisfy the following axioms:

- **Identity Axiom**: For any morphism $f: A \to B$, we have: $f \circ \text{id}_A = f \quad \text{and} \quad \text{id}_B \circ f = f$
- **Associativity Axiom**: For any morphisms $f: A \to B$, $g: B \to C$, and $h: C \to D$, we have: $h \circ (g \circ f) = (h \circ g) \circ f$

## Case

> …

## See also

- [Category](/view.html?p=notes/epistemica/mathematical/structure/category.md)

## References

- https://en.wikipedia.org/wiki/Category_theory
- https://arxiv.org/abs/1612.09375
- https://plato.stanford.edu/entries/category-theory/
- https://ocw.mit.edu/courses/18-s996-category-theory-for-scientists-spring-2013/
- https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019
