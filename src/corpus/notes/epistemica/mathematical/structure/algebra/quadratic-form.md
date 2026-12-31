---
tags: [note, mathematics, algebra]
---

# Quadratic Form

> A **quadratic form** on a vector space $V$ over a field $K$ is a homogeneous polynomial of degree two on the coordinates of a vector: in a basis, $q(x) = \sum_{i \le j} a_{ij} x_i x_j$.

## Formulation

> **What it is.** A scalar-valued homogeneous polynomial of degree two. Over a field of characteristic not two it can be written $q(x) = x^\top A x$ with $A$ symmetric, equivalently $q(v) = B(v, v)$ for a symmetric bilinear form $B$.
>
> **Type.** A `Concept`: a scalar-valued form of homogeneous degree two.
>
> **Boundary.** It is not a linear form: $q(\lambda v) = \lambda^2 q(v)$, not $\lambda q(v)$. The zero set $q(x) = 0$ is a quadric; the quadratic form is the polynomial, not its zero set. In characteristic two the polynomial definition is the primitive one, since polarization no longer recovers $q$ uniquely.

## QA

### Why does a quadratic form have an associated bilinear form?

> When $2$ is invertible, polarization gives $B(u, v) = \tfrac{1}{2}\bigl(q(u + v) - q(u) - q(v)\bigr)$. The result is symmetric and satisfies $q(v) = B(v, v)$, which is why quadratic forms and symmetric bilinear forms are often treated together.

## References

- [Quadratic form — Wikipedia](https://en.wikipedia.org/wiki/Quadratic_form)
- [Bilinear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/bilinear-form.md)
- [Clifford Algebra](/view.html?p=notes/epistemica/mathematical/structure/algebra/clifford-algebra.md)
- [Vector Space](/view.html?p=notes/epistemica/mathematical/space/linear-space.md)
- [Mathematical Form](/glossarium/?t=mathematical-form)
