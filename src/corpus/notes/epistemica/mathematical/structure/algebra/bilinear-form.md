---
tags: [note, mathematics, algebra]
---

# Bilinear Form

> A **bilinear form** on vector spaces $V$ and $W$ over a field $K$ is a mapping $B: V \times W \to K$ that is linear in each argument separately: $B(\alpha u + \beta v, w) = \alpha B(u, w) + \beta B(v, w)$ and $B(v, \alpha w + \beta z) = \alpha B(v, w) + \beta B(v, z)$.

## Formulation

> **What it is.** A two-argument scalar-valued map that is linear in each slot when the other is held fixed. Once bases are chosen, $B$ is represented by the matrix $M_{ij} = B(e_i, f_j)$, with $B(u, w) = x^\top M y$ for coordinate vectors $x, y$.
>
> **Type.** A `Concept`: a two-argument [multilinear map](/view.html?p=notes/epistemica/mathematical/structure/linear/multilinear-map.md) into the base field — a covariant tensor of order two.
>
> **Boundary.** Separate linearity in two arguments is the definition. Symmetry, antisymmetry and nondegeneracy are additional properties a bilinear form may or may not have.

## QA

### Does every bilinear form come from a matrix?

> Yes, once bases are fixed: the matrix entries $B(e_i, f_j)$ determine the form completely. Changing bases changes the matrix by a congruence transformation, so the matrix is a coordinate representation of the form rather than the form itself.

## References

- [Bilinear form — Wikipedia](https://en.wikipedia.org/wiki/Bilinear_form)
- [Multilinear Map](/view.html?p=notes/epistemica/mathematical/structure/linear/multilinear-map.md)
- [Tensor](/view.html?p=notes/epistemica/mathematical/tensor/tensor.md)
- [Vector Space](/view.html?p=notes/epistemica/mathematical/space/linear-space.md)
- [Mathematical Form](/glossarium/?t=mathematical-form)
