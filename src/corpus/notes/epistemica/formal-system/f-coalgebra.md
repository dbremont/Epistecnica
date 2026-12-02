---
tags: [note, formal-system, category-theory]
---

# F-coalgebra

> An **F-coalgebra** is a mathematical structure used in category theory and functional programming, particularly in the study of recursive data types and coinductive types. It is defined in the context of a category **C** and an endofunctor **F : C → C**.

> In programming, an **F-coalgebra** can be thought of as a way to model potentially infinite data structures (e.g., streams, trees, or processes) by describing how to "unfold" or "deconstruct" them step by step.

> In summary, an **F-coalgebra** is a categorical object that generalizes the idea of unfolding or deconstructing data structures, and it is defined by a carrier object and a structure map.

Formally, an **F-coalgebra** consists of:

1. An object **A** in the category **C**.
2. A morphism (arrow) **α : A → F(A)** in **C**, called the **coalgebra structure**.

## References

- https://en.wikipedia.org/wiki/F-coalgebra
