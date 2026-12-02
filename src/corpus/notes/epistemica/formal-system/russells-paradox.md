---
tags: [note, formal-system, set-theory]
---

# Russell's Paradox

> Russell's Paradox is a formulation of a set construction that leads to self-reference, violating the rules of set formation.

## Formulation

In naive set theory, consider the set of all sets that do not contain themselves: $R = { x \mid x \text{ is a set and } x \notin x }$.

The paradox arises when asking whether $R \in R$:

- If $R \in R$, then by definition it should **not contain itself**.
- If $R \notin R$, then by definition it **must contain itself**.

This creates a logical contradiction.

## Solution Space

| Name | Solution |
| --- | --- |
| **Axiomatic Set Theory (ZF/ZFC)** | Restrict set formation using axioms (e.g., only allow sets built from existing sets). This acts like a “terminal condition” in recursion to prevent self-referential sets. |
| **Type Theory / Hierarchies** | Introduce types or levels of sets, so a set cannot contain itself. This prevents circular definitions. |
| **Non-well-founded Set Theories** | Allow sets to contain themselves, but redefine membership and logic rules to avoid paradoxical contradictions. |

## Related

- [Set Theory](set-theory.md)

## References

- https://en.wikipedia.org/wiki/Russell%27s_paradox
