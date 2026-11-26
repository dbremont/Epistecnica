---
tags: [course, computation, systems, decision-making, reinforcement-learning]
---

# 2.997 Decision Making in Large Scale Systems

> This course is an introduction to the theory and application of large-scale dynamic programming. Topics include Markov decision processes, dynamic programming algorithms, simulation-based algorithms, theory and algorithms for value function approximation, and policy search methods. The course examines games and applications in areas such as dynamic resource allocation, finance and queueing networks.

## Course Info

| | |
|---|---|
| **Instructor** | Prof. Daniela Pucci De Farias |
| **Department** | Mechanical Engineering |
| **Term** | Spring 2004 |
| **Level** | Graduate |
| **Topics** | Systems engineering · Optimization · Algorithms · Game theory |
| **Resources** | Syllabus · Calendar · Readings · Lecture notes · Assignments · Projects |
| **Source** | [MIT OpenCourseWare](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/) |

## Course Map

> Twenty-four lectures in four blocks: exact dynamic programming, simulation-based learning, value function approximation, and policy search. The applications run from queueing networks to call admission control and autonomous helicopter flight.

| Lecture | Topic | Block |
|---|---|---|
| 1 | Markov decision processes; finite-horizon backward induction; discounted cost and Bellman's equation | Exact DP |
| 2 | Value iteration; existence and uniqueness; Gauss–Seidel iteration | Exact DP |
| 3 | Optimal policies from the cost-to-go; policy iteration; asynchronous policy iteration | Exact DP |
| 4 | Average-cost problems; relation to discounted cost; Blackwell optimality | Exact DP |
| 5 | Average-cost problems: computational methods | Exact DP |
| 6 | Value iteration for multiclass queueing networks; simulation-based methods; real-time value iteration | Simulation and learning |
| 7 | Q-learning; stochastic approximations | Simulation and learning |
| 8 | Stochastic approximations: Lyapunov analysis, the ODE method, convergence of Q-learning | Simulation and learning |
| 9 | Exploration versus exploitation; the complexity of reinforcement learning | Simulation and learning |
| 10 | Value function approximation: the curse of dimensionality and approximation architectures | Approximation |
| 11 | Model selection and complexity | Approximation |
| 12 | Value function approximation algorithms: performance bounds | Approximation |
| 13 | Temporal-difference learning with value function approximation | Approximation |
| 14 | Temporal-difference learning (cont.) | Approximation |
| 15 | Temporal-difference learning (cont.); optimal stopping and general control | Approximation |
| 16 | Approximate linear programming | Approximation |
| 17 | Approximate linear programming (cont.) | Approximation |
| 18 | Efficient solutions: constraint sampling | Approximation |
| 19 | Efficient solutions: factored MDPs | Approximation |
| 20 | Policy search methods | Policy search |
| 21 | Policy search methods (cont.) | Policy search |
| 22 | Policy search for POMDPs; call admission control; actor–critic methods | Policy search |
| 23 | Guest lecture (Prof. Nick Roy): approximate POMDP compression | Policy search |
| 24 | PEGASUS policy search; application to helicopter control | Policy search |

> Five problem sets and a project run across the term. The OCW lecture notes carry the full derivations; the readings map each lecture to a chapter or paper.

## Readings

- Bertsekas, D. P. (2007). *Dynamic Programming and Optimal Control* (2 vols.). Athena Scientific. ISBN 9781886529083.
- Bertsekas, D. P., & Tsitsiklis, J. N. (1996). *Neuro-Dynamic Programming*. Athena Scientific. ISBN 9781886529106.
- Hastie, T., Tibshirani, R., & Friedman, J. (2003). *The Elements of Statistical Learning*. Springer. ISBN 9780387952840.

> The OCW readings page adds the per-lecture papers: Chen & Meyn on queueing networks, Kearns & Singh on exploration, de Farias & Van Roy on approximate linear programming and TD fixed points, Guestrin et al. on factored MDPs, Baxter & Bartlett on policy gradients, and Ng & Jordan on PEGASUS.

## Why It Matters Here

- **The algorithmic side of the delegation loop.** [The Cybernetic World](/view.html?p=notes/social/cybernetic/readme.md) frames control as a loop that is set, measured, acted on and answered for; this course is how a large loop is actually solved — value iteration, policy iteration, approximation and policy search.
- **The cybernetic unit.** [Cybernetic Interaction Unit](/view.html?p=notes/social/actor/cybernetic-interaction-unit.md) is the actor reading; the MDP is its decision kernel.
- **Systems and viability.** [Control System](/view.html?p=notes/epistemica/adaptative/control-system.md) and the [Viable System Model](/view.html?p=notes/epistemica/adaptative/viable-system-model-vsm.md) supply the cybernetic vocabulary; this course supplies the computational methods for systems too large to solve exactly.
- **Reinforcement learning in the corpus.** The stochastic-approximation, TD and policy-search blocks are the theoretical base for the corpus's reinforcement-learning and adaptive-systems notes.

## References

- [MIT OpenCourseWare — 2.997 Decision Making in Large Scale Systems, Spring 2004](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/)
- [Syllabus](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/syllabus/) · [Calendar](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/calendar/)
- [Readings](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/readings/) · [Lecture notes](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/lecture-notes/)
- [Assignments](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/assignments/) · [Projects](https://ocw.mit.edu/courses/2-997-decision-making-in-large-scale-systems-spring-2004/pages/projects/)
