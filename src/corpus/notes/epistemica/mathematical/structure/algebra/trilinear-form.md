---
tags: [note, mathematics, algebra]
---

# Trilinear Form

> A **trilinear form** on vector spaces $U$, $V$ and $W$ over a field $K$ is a mapping $T: U \times V \times W \to K$ that is linear in each of its three arguments separately.

## Formulation

> **What it is.** The three-argument case of a [multilinear form](/view.html?p=notes/epistemica/mathematical/structure/algebra/multilinear-form.md). In bases, $T(x, y, z) = \sum_{i,j,k} T_{ijk}\, x^i y^j z^k$, where the coefficients $T_{ijk}$ form a three-dimensional array.
>
> **Type.** A `Concept`: a covariant tensor of order three.
>
> **Boundary.** Trilinear means linear in each of the three slots separately. It need not be symmetric or alternating, and it is not an ordinary linear map from a single vector space: scaling all three arguments scales the value by $\lambda^3$.

## QA

### What is a familiar example of a trilinear form?

> The determinant on a three-dimensional vector space, $\det: V \times V \times V \to K$. It is linear in each vector argument and alternating — it vanishes when two arguments coincide — and a nonzero determinant of three vectors measures the oriented volume of the parallelepiped they span.

## References

- [Trilinear form — Wikipedia](https://en.wikipedia.org/wiki/Trilinear_form)
- [Multilinear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/multilinear-form.md)
- [Determinant](/view.html?p=notes/epistemica/mathematical/structure/linear/determinant.md)
- [Vector Space](/view.html?p=notes/epistemica/mathematical/space/linear-space.md)
- [Mathematical Form](/glossarium/?t=mathematical-form)
