---
tags: [note, mathematics, algebra]
---

# Multilinear Form

> A **multilinear form** on vector spaces $V_1, \dots, V_k$ over a field $K$ is a mapping $F: V_1 \times \cdots \times V_k \to K$ that is linear in each argument separately when the other arguments are held fixed.

## Formulation

> **What it is.** A scalar-valued [multilinear map](/view.html?p=notes/epistemica/mathematical/structure/linear/multilinear-map.md). In bases, its coefficients $F_{i_1 \dots i_k} = F(e_{i_1}, \dots, e_{i_k})$ form an order-$k$ array, and $F(x_1, \dots, x_k) = \sum F_{i_1 \dots i_k} x_1^{i_1} \cdots x_k^{i_k}$.
>
> **Type.** A `Concept`: a covariant tensor of order $k$; in finite dimensions the space of such forms is the dual of $V_1 \otimes \cdots \otimes V_k$.
>
> **Boundary.** Multilinearity means linearity in each argument separately, not a single linear map on the Cartesian product: scaling all arguments together scales the value by $\lambda^k$. Symmetry and alternation are extra conditions.

## QA

### What is the difference between a multilinear form and a tensor?

> A multilinear form is a multilinear map whose codomain is the base field, hence a purely covariant tensor. The word *tensor* also covers multilinear maps with arbitrary codomain and mixed covariant and contravariant slots.

## References

- [Multilinear form — Wikipedia](https://en.wikipedia.org/wiki/Multilinear_form)
- [Multilinear Map](/view.html?p=notes/epistemica/mathematical/structure/linear/multilinear-map.md)
- [Tensor](/view.html?p=notes/epistemica/mathematical/tensor/tensor.md)
- [Vector Space](/view.html?p=notes/epistemica/mathematical/space/linear-space.md)
- [Mathematical Form](/glossarium/?t=mathematical-form)
