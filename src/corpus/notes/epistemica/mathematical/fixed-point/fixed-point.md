---
tags: [note, mathematics, fixed-point, mapping, dynamics]
order: 0
---

# Fixed Point

> A **fixed point** is an element $x^*$ of a set $X$ that a specified transformation $F:X\to X$ leaves unchanged: $F(x^*)=x^*$. It is an invariance condition, not merely a numerical technique: the transformation may be a function, operator, correspondence or group action, and the fixed-point set is $\{x\in X : F(x)=x\}$.

## Formulation

> **What it is.** A state that is mapped to itself by a specified transformation. For a function $f:S\to S$, a fixed point is a value $x^*\in S$ with $f(x^*)=x^*$ — a 1-cycle of the iteration $x_{n+1}=f(x_n)$. For a flow or dynamical system, a fixed point is a state left stationary by the evolution rule. For a correspondence, the condition becomes a self-consistent membership, $x^*\in F(x^*)$.

> **Type.** A `Concept` — a property of a point relative to a transformation, not a thing on its own. It is an invariance condition and therefore belongs to the same family as [Invariant](../invariant.md), identity and symmetry.

> **Boundary.** A fixed point is not the same as a **stationary point**. A stationary point concerns a vanishing derivative or vector field, $f'(x)=0$; a fixed point concerns invariance under a specified mapping, $F(x)=x$. The two coincide in some formulations — for instance, an autonomous ODE $\dot{x}=F(x)$ has equilibria where $F(x^*)=0$, and its flow map then fixes $x^*$ — but the definitions answer different questions. A fixed point is also distinct from the iterative procedure used to approximate it and from the theorem that guarantees one exists.

| Concept | Question it answers | Example | Boundary |
| --- | --- | --- | --- |
| **Fixed point** | Which $x$ is unchanged by $F$? | $f(x)=x^2$ on $\mathbb{R}$ has fixed points $0$ and $1$ | A property of a point relative to a specified map |
| **Fixed-point iteration** | Does $x_{n+1}=F(x_n)$ converge to a fixed point? | Picard iteration, $x_{n+1}=F(x_n)$ | An algorithm; it may fail to converge even when a fixed point exists |
| **Fixed-point theorem** | Under what conditions does a fixed point exist? | Banach, Brouwer, Kakutani, Lefschetz, Knaster–Tarski | An existence or uniqueness result; existence does not imply an efficient constructive method |

- **Fixed-point equation.** Rearranging an equation $G(x)=0$ as $x-G(x)=x$ turns it into a fixed-point problem for $F(x)=x-G(x)$. This shows why fixed-point language is pervasive; it does not make every reformulation numerically equivalent or contractive.
- **Dynamical reading.** For a discrete map, fixed points are period-1 orbits; a periodic orbit of period $p>1$ is a fixed point of the $p$-fold iterate, not of the original map. For a continuous flow, a fixed point of the time-$t$ flow is an equilibrium or a point on a periodic orbit depending on the flow-map formulation. See [Dynamical System](../change/dynamical-system.md).

## Fixed points across mathematics

| Setting | Fixed-point condition | Typical examples |
| --- | --- | --- |
| **Functions and mappings** | $f(x^*)=x^*$ for $f:S\to S$ | On $\mathbb{R}$, $f(x)=x^2$ has fixed points $0,1$; $f(x)=x+1$ has none; a rotation about $c$ fixes only $c$ |
| **Dynamical systems** | $\dot{x}=F(x)$ has equilibrium $F(x^*)=0$; a map has $T(x^*)=x^*$ | Stable, unstable and saddle equilibria; fixed points of a Poincaré return map correspond to periodic orbits |
| **Topology and analysis** | Continuous maps on compact convex sets, contractions on complete metric spaces | [Brouwer Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/brouwer-fixed-point-theorem.md), [Banach Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/banach-fixed-point-theorem.md), [Contraction Mapping](../method/reduction/contraction-mapping.md) |
| **Order and domain theory** | Monotone maps on complete lattices or dcpos; least and greatest fixed points | Knaster–Tarski theorem; recursive definitions and programming-language semantics |
| **Algebra and group actions** | Elements fixed by an automorphism or group action; fixed fields and fixed-point subgroups | Galois theory, group actions, fixed-point subrings |
| **Logic and computation** | A term $x$ satisfying $x=f(x)$ or a recursive equation | Fixed-point combinators in the lambda calculus, fixed-point logics, dataflow analysis, abstract interpretation |
| **Economics and game theory** | Self-consistency of strategies, prices, expectations or allocations | Nash equilibrium as a fixed point of the best-response correspondence; market equilibrium; see [Fixed-Point Methods](fixed-point-methods.md) |

## Key results

- **Banach contraction principle.** A contraction on a complete metric space has a unique fixed point, and iteration from any starting point converges to it with a known geometric error bound. It supplies both existence and a constructive algorithm. See [Banach Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/banach-fixed-point-theorem.md) and [Contraction Mapping](../method/reduction/contraction-mapping.md).
- **Brouwer and Kakutani.** Every continuous self-map of a compact convex subset of a finite-dimensional Euclidean space has a fixed point; Kakutani extends the result to certain set-valued correspondences. These are existence theorems and do not by themselves provide a practical algorithm. See [Brouwer Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/brouwer-fixed-point-theorem.md).
- **Lefschetz and Nielsen theory.** Count or classify fixed points using topological invariants such as homology and traces.
- **Knaster–Tarski.** A monotone map on a complete lattice has a least fixed point and a greatest fixed point; iteration from the bottom or top reaches them under the appropriate continuity assumptions.
- **Stability is additional structure.** Once a fixed point is placed in a dynamical system, it may be attracting, repelling, neutral or a saddle. Stability is a property of the dynamics around the point, not part of the definition of fixed point; see [Stability Theory](../change/stability-theory.md).

## QA

### What is the relation between a fixed point, an equilibrium and stability?

> They answer different questions and should not be treated as synonyms.

| Concept | What it asserts | What is required |
| --- | --- | --- |
| **Fixed point** | A state $x^*$ is unchanged by a specified transformation $F$: $F(x^*) = x^*$. | A specified map, operator, correspondence or group action. |
| **Equilibrium** | The relationships defining a system — balance equations, best-response conditions, market-clearing conditions, or equations of motion — are mutually satisfied at a state. | A system and its defining relations. |
| **Stability** | After a disturbance, the system returns to, remains near, or moves away from a state. | A state, a notion of perturbation and a dynamical or update rule. |

> An equilibrium can often be *represented* as a fixed point once an evolution map or best-response correspondence is specified — for example, a Nash equilibrium is a fixed point of the best-response correspondence, and a market equilibrium can be written as a fixed point of an adjustment map. But the fixed-point equation is a mathematical representation of the equilibrium condition, not the same claim as the equilibrium itself.

> Stability is a further question about behavior around that state. A fixed point or equilibrium may be stable, unstable or a saddle; stability is not part of the definition of either. Likewise, a stationary point $f'(x)=0$ is not automatically a fixed point of a dynamical update, and a fixed point need not be an equilibrium of a physical system unless the system's dynamics are supplied.

## Related

- [Fixed-Point Methods](fixed-point-methods.md) — computation, equilibrium finding, optimization contrasted with fixed-point finding, and finance applications
- [Banach Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/banach-fixed-point-theorem.md) · [Brouwer Fixed-Point Theorem](/view.html?p=notes/epistemica/meta/construction/mathematical/brouwer-fixed-point-theorem.md)
- [Contraction Mapping](../method/reduction/contraction-mapping.md) · [Complete Space](../space/complete-space.md) · [Invariant](../invariant.md) · [Identity](../identity.md)
- [Dynamical System](../change/dynamical-system.md) · [Stability Theory](../change/stability-theory.md) · [Attractor](../change/attractor.md) · [Bifurcation Theory](../change/bifurcation-theory.md)
- [Derivative Operator](../change/derivative-operator.md) · [Stationary Phase](../method/approximation/stationary-phase.md) — related but not synonymous notions involving vanishing derivatives or stationary behaviour
- [Optimization](/view.html?p=notes/epistemica/optimization/optimization.md) · [Game Theory](/view.html?p=notes/epistemica/singular/game.md) · [General Equilibrium Theory](/view.html?p=notes/epistemica/singular/general-equilibrium-theory.md)

## References

- https://en.wikipedia.org/wiki/Fixed_point_(mathematics)
- https://en.wikipedia.org/wiki/Fixed-point_iteration
- https://en.wikipedia.org/wiki/Fixed-point_theorems
- https://en.wikipedia.org/wiki/Stationary_point
- Banach, S. (1922). Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales. *Fundamenta Mathematicae*, 3, 133–181.
- Brouwer, L. E. J. (1911). Über Abbildung von Mannigfaltigkeiten. *Mathematische Annalen*, 71, 97–115.
- Kakutani, S. (1941). A generalization of Brouwer's fixed point theorem. *Duke Mathematical Journal*, 8(3), 457–459.
- Tarski, A. (1955). A lattice-theoretical fixpoint theorem and its applications. *Pacific Journal of Mathematics*, 5(2), 285–309.
