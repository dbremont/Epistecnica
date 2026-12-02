---
tags: [note, formal-system, category-theory]
---

# Functor

> A **Functor** an be thought of as a type constructor paired with a function (or mapping):  $\langle \text{Type}, \text{Function} \rangle$, obeying the **Functor laws** (preservation of composition and preservation of identity). 🔧

> In **category theory**, a **Functor** is a **morphism between categories** that preserves the structure of the categories it connects. Specifically, a functor $F$ from a category $\mathcal{C}$ to a category $\mathcal{D}$, denoted $F: \mathcal{C}$ $\to$ $\mathcal{D}$, consists of two components:
- **Object Mapping**: A function that maps each object $X$ in $\mathcal{C}$ to an object $F(X)$ in $\mathcal{D}$.

    $F: \text{Ob}(\mathcal{C})$ $\to$ $\text{Ob}(\mathcal{D})$

- **Morphism Mapping**: A function that maps each morphism $f: X \to Y$ in $\mathcal{C}$ to a morphism $F(f): F(X) \to F(Y)$ in $\mathcal{D}$, such that the composition of morphisms is preserved.
    - **Preservation of Composition :** That is, for morphisms $f: X \to Y$ and $g: Y \to Z$ in $\mathcal{C}$, $F(g \circ f) = F(g) \circ F(f)$
    - **Preservation of Identity:** and for identity morphisms $\text{id}_X$, the functor must map them to identity morphisms: $F(\text{id}_X) = \text{id}_{F(X)}$

## Case Studies

> …

| **Programming Context** | **Functor** | **Description** |
| --- | --- | --- |
| **Haskell** | `Maybe`, Map | Represents an optional value that could be `Nothing` or `Just a`. Mapping applies a function to the value if it exists. |
| **Haskell** | `List`, Map | Represents a list of values, and mapping applies a function to each element of the list. |
| **JavaScript** | `Array`, Map | An array can be treated as a functor, where `map` applies a function to each element in the array. |
| **Scala** | `Option`, Map | Similar to `Maybe` in Haskell, `Option` is a container that either holds a value (`Some(a)`) or is empty (`None`), and `map` applies a function if a value exists. |
| **C#** | `Task`ContinueWith | Represents asynchronous computation. A `Task` can be mapped over to apply a function to its result once completed using methods like `ContinueWith`. |
| **React (JavaScript)** | `React.Component`, Map | React components can be considered functors, where `map` can be used to apply functions to their properties, like mapping over state or props in functional components. |

## References

- https://en.wikipedia.org/wiki/Functor
