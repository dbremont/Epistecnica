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

- Gauss, C. F. (1801). *Disquisitiones arithmeticae*. Fleischer. — binary quadratic forms, reduction, and the origin of the arithmetic theory
- Sylvester, J. J. (1852). A demonstration of the theorem that every homogeneous quadratic polynomial is reducible by real orthogonal substitutions to the form of a sum of positive and negative squares. *Philosophical Magazine*, Series 4, 4(23), 138–142. — Sylvester's law of inertia and the signature
- Witt, E. (1937). Theorie der quadratischen Formen in beliebigen Körpern. *Journal für die reine und angewandte Mathematik*, 176, 31–44. — diagonalisation, Witt cancellation and the Witt ring over arbitrary fields
- Arf, C. (1941). Untersuchungen über quadratische Formen in Körpern der Charakteristik 2, I. *Journal für die reine und angewandte Mathematik*, 183, 148–167. — characteristic two, where polarization no longer recovers $q$: the Arf invariant
- Pfister, A. (1966). Quadratische Formen in beliebigen Körpern. *Inventiones Mathematicae*, 1, 116–132. — multiplicative (Pfister) forms and the structure of the Witt ring
- Serre, J.-P. (1973). *A course in arithmetic*. Springer. — quadratic forms over $\mathbb{Q}$ and $\mathbb{Q}_p$, Hasse–Minkowski
- Milnor, J., & Husemoller, D. (1973). *Symmetric bilinear forms*. Springer. — the Witt group, local-global principles and the topological signature
- Cassels, J. W. S. (1978). *Rational quadratic forms*. Academic Press. — the arithmetic theory over local fields, Hasse–Minkowski, Siegel's theorem
- Scharlau, W. (1985). *Quadratic and Hermitian forms*. Springer. — the systematic algebraic account
- Knus, M.-A. (1991). *Quadratic and Hermitian forms over rings*. Springer. — forms over rings, Clifford algebras and Azumaya algebras
- Kitaoka, Y. (1993). *Arithmetic of quadratic forms*. Cambridge University Press. — integral forms, theta series and modular forms
- Pfister, A. (1995). *Quadratic forms with applications to algebraic geometry and topology*. Cambridge University Press. — the applications to geometry and topology
- Conway, J. H., & Sloane, N. J. A. (1999). *Sphere packings, lattices and groups* (3rd ed.). Springer. — integral quadratic forms, lattices and even unimodular forms
- Lam, T. Y. (2005). *Introduction to quadratic forms over fields*. American Mathematical Society. — the standard modern graduate account: Witt ring, Pfister forms, formally real fields, u-invariant
- Elman, R., Karpenko, N., & Merkurjev, A. (2008). *The algebraic and geometric theory of quadratic forms*. American Mathematical Society. — the algebraic-geometry reading: quadrics, Chow motives, the Milnor conjecture
- [Quadratic form — Wikipedia](https://en.wikipedia.org/wiki/Quadratic_form)
- [Quadratic form — Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Quadratic_form)
- [Quadratic form — nLab](https://ncatlab.org/nlab/show/quadratic+form)
- [Horn, R. A., & Johnson, C. R. (2012). Matrix Analysis. Cambridge University Press.](/view.html?p=documents/books/horn-2012-matrix-analysis-cambridge-university-press.md) — congruence, inertia, the matrix side
- [Horn, R. A., & Johnson, C. R. (1994). Topics in Matrix Analysis. Cambridge University Press.](/view.html?p=documents/books/horn-1994-topics-matrix-analysis-cambridge-university.md)
- [Lang, S. (2012). Algebra. Springer.](/view.html?p=documents/books/lang-2012-algebra-springer-science-business-media.md) — quadratic forms in the algebra course
- [Jacobson, N. (1950). Lectures in Abstract Algebra.](/view.html?p=documents/books/jacobson-1950-lectures-abstract-algebra.md)
- [Kurosh, A. G. (1963). Lectures on General Algebra.](/view.html?p=documents/books/kurosh-1963-lectures-general-algebra.md)
- [Gelfand, I. M. (1961). Lectures on Linear Algebra.](/view.html?p=documents/books/gelfand-1961-lectures-linear-algebra-interscience.md)
- [Proskuryakov, I. V. (1978). Problems in Linear Algebra.](/view.html?p=documents/books/proskuryakov-1978-problems-linear-algebra-mir.md) — the problem book's quadratic-forms chapter
- [Hogben, L. (2006). Handbook of Linear Algebra.](/view.html?p=documents/books/hogben-2006-handbook-linear-algebra-crc-press.md)
- [Bernstein, D. S. (2009). Matrix Mathematics.](/view.html?p=documents/books/bernstein-2009-matrix-mathematics-theory-facts.md)
- [Polynomial](/view.html?p=notes/epistemica/mathematical/cossical/polynomial.md) · [Polynomial Ring](/view.html?p=notes/epistemica/mathematical/structure/algebra/polynomial-ring.md) · [Homogeneous Function](/view.html?p=notes/epistemica/mathematical/mapping/homogeneous-function.md) · [Classical Algebra](/view.html?p=notes/epistemica/mathematical/cossical/classical-algebra.md)
- [Bilinear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/bilinear-form.md) · [Multilinear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/multilinear-form.md) · [Trilinear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/trilinear-form.md) · [Linear Form](/view.html?p=notes/epistemica/mathematical/structure/algebra/linear-form.md)
- [Tensor](/view.html?p=notes/epistemica/mathematical/tensor/tensor.md) · [Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/matrix.md) · [Symmetric Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/symmetric-matrix.md) · [Positive-Definite Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/positive-definite-matrix.md) · [Hermitian Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/hermitian-matrix.md) · [Gram Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/gram-matrix.md) · [Hessian Matrix](/view.html?p=notes/epistemica/mathematical/structure/linear/hessian-matrix.md)
- [Vector Space](/view.html?p=notes/epistemica/mathematical/space/linear-space.md) · [Inner Product Space](/view.html?p=notes/epistemica/mathematical/space/inner-product-space.md) · [Inner Product](/view.html?p=notes/epistemica/mathematical/structure/linear/inner-product.md) · [Minkowski Space](/view.html?p=notes/epistemica/mathematical/space/minkowski-space.md)
- [Linear Algebra](/view.html?p=notes/epistemica/mathematical/structure/linear/linear-algebra.md) · [Spectral Theorem](/view.html?p=notes/epistemica/mathematical/structure/linear/spectral-theorem.md) · [Diagonalization](/view.html?p=notes/epistemica/mathematical/method/proof/diagonalization.md) · [Orthonormalizing](/view.html?p=notes/epistemica/mathematical/method/ortho-normalizing.md)
- [Clifford Algebra](/view.html?p=notes/epistemica/mathematical/structure/algebra/clifford-algebra.md) · [Orthogonal Group](/view.html?p=notes/epistemica/mathematical/structure/algebra/orthogonal-group.md) · [Symmetry Group](/view.html?p=notes/epistemica/mathematical/structure/algebra/symmetry-group.md) · [Spinor](/view.html?p=notes/epistemica/mathematical/structure/algebra/spinor.md)
- [Geometric Shape](/view.html?p=notes/epistemica/mathematical/geometry/geometric-shape.md) · [Projective Geometry](/view.html?p=notes/epistemica/mathematical/geometry/projective-geometry.md) · [Algebraic Geometry](/view.html?p=notes/epistemica/mathematical/geometry/framework/algebraic-geometry.md) · [Zero Set](/view.html?p=notes/epistemica/mathematical/mapping/zero-set.md)
- [P-adic Number](/view.html?p=notes/epistemica/mathematical/number/p-adic-number.md) · [Diophantine Equation](/view.html?p=notes/epistemica/mathematical/equation/diophantine-equation.md) · [Quaternion](/view.html?p=notes/epistemica/mathematical/complex/quaternion.md) · [Complex Numbers](/view.html?p=notes/epistemica/mathematical/complex/complex-numbers-c.md)
- [Variational Method](/view.html?p=notes/epistemica/mathematical/method/reduction/variational-method.md) · [Convexity](/view.html?p=notes/epistemica/mathematical/geometry/convexity.md) · [Mathematical Form](/glossarium/?t=mathematical-form)
