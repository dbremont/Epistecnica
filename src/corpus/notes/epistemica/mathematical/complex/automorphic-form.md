---
tags: [note, mathematics]
---

# Automorphic Form

> An **automorphic form** is a function on a group that is invariant, in a prescribed sense, under a discrete subgroup: $f(\gamma g) = f(g)$ up to a factor of automorphy, for every $\gamma \in \Gamma$. It generalises the periodic function — the periodic function on the line is the case where the group is $\mathbb{R}$ and the subgroup is $\mathbb{Z}$ — to a general topological group, and it is the object that unifies modular forms, Maass forms, Hilbert modular forms and the $L$-functions attached to them.

## The general shape

A classical modular form is a holomorphic function on the upper half-plane, invariant under a subgroup of $\mathrm{SL}_2(\mathbb{Z})$ up to the factor $(cz+d)^{-k}$. The automorphic reading replaces the half-plane by a symmetric space $G/K$ and the subgroup by a lattice $\Gamma \subset G$, so the form is a function on $\Gamma \backslash G/K$; the factor of automorphy becomes a character of $\Gamma$ or a finite-dimensional representation. The modern formulation is representation-theoretic: an **automorphic representation** of $G(\mathbb{A})$ occurs in the space of functions on $G(k)\backslash G(\mathbb{A})$, and the $L$-function is attached to the representation rather than to the form.

## Why it matters

| Role | Content |
| --- | --- |
| **Generalisation** | Modular forms are the $\mathrm{SL}_2(\mathbb{Z})$ case; the general theory covers number fields, higher-rank groups and non-holomorphic forms |
| **$L$-functions** | Automorphic representations carry $L$-functions with Euler products, analytic continuation and functional equations |
| **Langlands** | The conjectural correspondence between automorphic representations and Galois representations is stated in this language |
| **Applications** | Modularity of elliptic curves, the proof of Fermat's Last Theorem, and the analytic theory around the Riemann hypothesis |

The last row is why the object appears in current attempts on the Riemann hypothesis: the trace-formula strategy works with Hecke $L$-functions and the automorphic spectrum, while the alternative route through finite-field methods also ends in automorphic machinery.

## References

- [Automorphic form — Wikipedia](https://en.wikipedia.org/wiki/Automorphic_form)
- [Modular form — Wikipedia](https://en.wikipedia.org/wiki/Modular_form)
- [Langlands program — Wikipedia](https://en.wikipedia.org/wiki/Langlands_program)
- Baez, J. C. (2026, November 22). Masullo on the Riemann Hypothesis. *Azimuth*. [Post](/view.html?p=documents/articles/baez-2026-masullo-riemann-hypothesis.md)
- [Modular Form](/view.html?p=notes/epistemica/mathematical/complex/modular-form.md) — the classical case
- [Riemann Zeta Function](/view.html?p=notes/epistemica/mathematical/number/riemann-zeta-function.md) — the first $L$-function
