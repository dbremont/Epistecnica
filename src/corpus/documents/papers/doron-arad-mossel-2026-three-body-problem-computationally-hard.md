---
tags: [document, paper, computational-complexity, celestial-mechanics, physics, formal-verification]
---

# Doron-Arad, I., & Mossel, E. (2026). The Three-Body Problem is Computationally Hard. *arXiv:2612.22767*.

```bibtex
@misc{doronarad2026three,
  author = {Doron-Arad, Ilan and Mossel, Elchanan},
  title = {The Three-Body Problem is Computationally Hard},
  year = {2026},
  eprint = {2612.22767},
  archivePrefix = {arXiv},
  primaryClass = {cs.CC},
  doi = {10.48550/arXiv.2612.22767},
  url = {https://arxiv.org/abs/2612.22767}
}
```

## Notes

> The paper asks whether Newtonian three-body motion can be predicted efficiently. The two-body problem has an explicit solution through Kepler's laws, but adding a third body makes the dynamics non-integrable. Doron-Arad and Mossel prove that the general problem is PSPACE-hard, ruling out a polynomial-time approximation algorithm even for very coarse distance estimates under the standard assumption that P ≠ PSPACE.

- **Problem.** An instance consists of rational masses, initial positions and initial velocities for three bodies in the plane, together with a rational observation time $t^*$ and a promise that the trajectories remain collision-free on $[0,t^*]$. The task is to approximate the distance $\lVert x_1(t^*) - x_2(t^*)\rVert_2$ between two of the bodies at the target time.
- **Main result.** There is a constant $\delta > 0$ such that computing a $2^{|I|^\delta}$-approximation to that distance is PSPACE-hard. In particular, distinguishing a distance below $2^{-|I|^\delta}$ from one above $2^{|I|^\delta}$ is PSPACE-hard, so a polynomial-time algorithm would imply $P = NP = PSPACE$.
- **Scope of hardness.** The result holds for rational inputs, for planar collision-free trajectories, and even when the prediction time is fixed. It also holds for inputs encoded as $M 2^e$ or $M 10^e$, with all bits counted, and the authors give an average-case version with an efficiently sampleable distribution of hard instances.
- **Reduction.** Starting from TQBF, the proof encodes a quantified Boolean formula into a sequence of close encounters between two bodies orbiting a heavier third body. Their orbital periods are chosen with a rational ratio; an eclipse occurs when the two orbiting bodies line up as seen from the third. Near selected eclipses the mutual gravitational deflection of the two light bodies implements one logical step. An encounter grid selects the relevant eclipses, and an exponentially long sequence of encounters is encoded in initial conditions of polynomial bit length. A final shift makes the two bodies finish farther apart when the formula is true than when it is false.
- **AI use and verification.** The authors report that the main theorem was found through repeated interactions with OpenAI's GPT-6.2 Astra, that the theorem and proof were formalized and verified in Lean, and that the supplementary proofs were written with GPT-6.2 Astra and Claude Fable 5.2.
- **Limitations.** The proof uses small constant speeds and a fixed prediction time, but the ratio of the lightest to the heaviest mass grows with the input size. Whether the hardness persists with fixed constant masses, velocities and positions while only the observation time is input remains open. The result is a theoretical lower bound for Newtonian gravity, not an account of real celestial motion.

## References

- [arXiv abstract](https://arxiv.org/abs/2612.22767)
- [PDF](https://arxiv.org/pdf/2612.22767)
- [DOI: 10.48550/arXiv.2612.22767](https://doi.org/10.48550/arXiv.2612.22767)
- [Gravitational System](/view.html?p=notes/nature/gravitational-system.md) — the natural system whose three-body dynamics are at issue
- [Classical Mechanics](/view.html?p=notes/miscellanea/discipline/physical/classical-mechanics.md) — the physical discipline that owns the Newtonian formulation
- [Computational Complexity Theory](/view.html?p=notes/technica/computation/theory/computational-complexity-theory.md) — the complexity classes and reductions the result uses
- [P versus NP](/view.html?p=notes/technica/computation/theory/p-versus-np.md) — the collapse consequences of a polynomial-time algorithm
