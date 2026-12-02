---
tags: [note, formal-system, computation]
---

# Turing Machine

> Formalizes the notion of **effective computability** and serves as the theoretical foundation for modern computers and complexity theory.

**Properties**:

- **Computational Universality**: Can simulate any algorithm (Church-Turing Thesis).
- **Decidability**: A language $L$ is **decidable** iff a TM halts on all inputs $w$ (accepting iff $w \in L$).
- **Complexity Classes**: Basis for defining $\text{P}$, $\text{NP}$, etc., via time/space constraints.

## Formulation

A **Turing Machine (TM)** is a fundamental abstract computational model defined as a 7-tuple $M = (Q, \Gamma, \Sigma, \delta, q_0, q_{\text{accept}}, q_{\text{reject}})$, where:

- $Q$ is a finite set of **states**,
- $\Gamma$ is a finite **tape alphabet** (including a *blank symbol*  $b \in \Gamma$,
- $\Sigma \subseteq \Gamma \setminus \{b\}$ is the **input alphabet**,
- $\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$ is the **transition function**,
- $q_0 \in Q$ is the **initial state**,
- $q_{\text{accept}} \in Q$ is the **accepting state**,
- $q_{\text{reject}} \in Q$is the **rejecting state** $q_{\text{accept}} \neq q_{\text{reject}}$.

## **Operational Semantics**

1. The TM operates on an infinite **tape** partitioned into cells, each holding one symbol from $\Gamma$.
2. A **head** reads/writes symbols and moves left $L$ or right $R$ according to $\delta$.
3. Computation begins in $q_0$ with the input  $w \in \Sigma^*$ written left-justified on the tape (all other cells blank).
4. At each step, if the machine is in state $q$ and reads symbol $a$, it applies  $\delta(q, a) = (q', a', D)$, where:
    - $q'$ is the new state,
    - $a'$ overwrites $a$,
    - $D \in \{L, R\}$ dictates head movement.
5. The machine **halts** if it enters $q_{\text{accept}}$ (accepting $w$) or $q_{\text{reject}}$ (rejecting $w$; otherwise, it loops indefinitely.

## **Variants**

- **Non-deterministic TM**: $\delta$ maps to *sets* of possible transitions (equivalent in power to deterministic TMs).
- **Multi-tape TM**: Multiple tapes (speedup but not computational power).
- **Universal TM**: Simulates other TMs given their descriptions (foundation for programmable computers).

## See also

- [Turing Machine (technical note)](/view.html?p=notes/technica/computation/theory/turing-machine.md)

## References

- https://en.wikipedia.org/wiki/Turing_machine
- https://plato.stanford.edu/entries/turing-machine/
