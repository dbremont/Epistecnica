---
tags: [note, optimization, pareto, multi-objective]
qa:
 - Is the frontier a property of the feasible set or of the objectives chosen to describe it?
 - When does a Pareto-efficient outcome still fail as a welfare judgement?
 - Can a weighted-sum scalarisation find the whole frontier, or only its convex parts?
 - What does choosing a point on the frontier add that Pareto dominance cannot?
---

# Pareto Frontier

> The **Pareto frontier** is the set of feasible outcomes that cannot be improved in one objective without worsening another. It is the geometric form of Pareto efficiency: the boundary of what is attainable once every option that is worse on every count has been removed. The frontier is a set, not a single optimum; selecting a point on it is a further decision that Pareto reasoning alone cannot make.

> The idea appears twice in the corpus, under two vocabularies. In welfare economics it is the **utility-possibility frontier** or the **contract curve**: the allocations from which no one can be made better off without making someone else worse off. In multi-objective optimisation it is the **Pareto front**: the non-dominated objective vectors produced by a search. The mathematics is the same; the interpretation of the axes is not.

## Formulation

Let `X` be the feasible set of decisions, and let

`f(x) = (f_1(x), ..., f_k(x))`

be the vector of `k` objectives, each to be maximised. For two feasible decisions `x` and `y`:

- `x` **Pareto dominates** `y` if `f_i(x) >= f_i(y)` for every `i`, and `f_j(x) > f_j(y)` for at least one `j`.
- `x` is **weakly Pareto better** than `y` if `f_i(x) > f_i(y)` for every `i`.
- The **Pareto set** is the set of feasible decisions that no other feasible decision dominates.
- The **Pareto frontier** is the image of the Pareto set under `f`: the non-dominated objective vectors.

The frontier is therefore a boundary in **objective space**; the Pareto set is the corresponding subset of **decision space**. A point on the frontier is efficient, but the frontier says nothing about which efficient point is better for a person, a group or a polity.

### A small example

Suppose a decision has two objectives, both maximised, and four feasible options:

| Option | Objective 1 | Objective 2 | Status |
| --- | ---: | ---: | --- |
| A | 3 | 3 | non-dominated |
| B | 4 | 2 | non-dominated |
| C | 2 | 4 | non-dominated |
| D | 1 | 1 | dominated by A, B and C |

The Pareto set is `{A, B, C}` and the frontier is the upper-right boundary through those three points. D is removed because A is at least as good on both objectives and better on both. The choice among A, B and C is not an efficiency question: it is a question about how much of objective 1 is worth trading for objective 2.

## The two readings

### Welfare economics: the utility-possibility frontier

In welfare economics the objectives are individual utilities, and the frontier is the **utility-possibility frontier**. The **contract curve** of an Edgeworth box is its allocation-space counterpart: the set of allocations where no trader can be made better off without making the other worse off.

The First Fundamental Theorem of Welfare Economics says that a competitive equilibrium is Pareto efficient under its assumptions — complete markets, no externalities, price-taking, symmetric information. The Second says that any Pareto-efficient allocation can be reached by competitive markets with a suitable lump-sum redistribution. Together they separate **efficiency** from **distribution**: the frontier describes the first, not the second.

That separation is the source of the standard objection. A point on the frontier can be extremely unequal; Pareto efficiency does not rank A, B and C in the example above. The **Kaldor–Hicks compensation test** tries to fill the gap by asking whether the gainers could compensate the losers and still be better off, but the compensation is hypothetical, and the test can rank the same change differently depending on the starting point. A social welfare function, a capability standard or a theory of justice is needed to choose a point on the frontier; Pareto reasoning alone cannot supply it.

### Multi-objective optimisation: the Pareto front

In optimisation the objectives are performance measures — cost and emissions, strength and weight, risk and return — and the frontier is the set of non-dominated solutions found by a search. The frontier is usually approximated, not enumerated: the feasible set is too large, the objectives are expensive to evaluate, or the problem is combinatorial.

The main instruments are:

- **Dominance and non-dominated sorting.** Rank a population by how many solutions dominate each member; the first front is the current approximation of the Pareto front.
- **Scalarisation.** Turn the vector into one objective, for example `max sum_i w_i f_i(x)` with weights `w_i >= 0`. A weighted sum finds only **supported** efficient points; it misses the non-convex parts of the frontier.
- **ε-constraint.** Optimise one objective while constraining the others to thresholds. It can reach non-convex parts that weighted sums miss.
- **Indicator-based search.** Use hypervolume, crowding distance or another diversity measure to prefer a spread of non-dominated points rather than a cluster.
- **Evolutionary algorithms.** Population-based search (NSGA-II, SPEA2, MOEA/D) maintains a set of trade-offs and improves it over generations.

The frontier is not the same as the algorithm's population. A population is a finite approximation; the true frontier may be continuous, disconnected or non-convex. "The algorithm found the Pareto front" is shorthand for "the returned set is non-dominated and reasonably spread"; it is not a proof of completeness.

## What the frontier does not decide

- **It does not choose.** Pareto dominance is a partial order. The frontier is exactly the set of outcomes the partial order cannot rank.
- **It is relative to the objectives and the feasible set.** Add an objective, remove a constraint or change the units, and the frontier moves. The frontier is not a property of the world independent of the description.
- **It is not a welfare function.** Efficiency is compatible with extreme inequality, and a Pareto improvement can leave the losers worse off if compensation is not paid.
- **It is not a decision under uncertainty.** With uncertain outcomes, dominance must be defined over distributions, states or robust criteria; a deterministic frontier can disappear.
- **It is not a proof of justice.** The frontier says what is not wasteful; it does not say what is fair.

The useful discipline is to ask three questions in order: **What are the objectives? What is feasible? Which non-dominated set results?** Only then can the normative question — which point, for whom — be asked without hiding it inside the word "optimal".

## Relation

| **Concept** | **Relation** |
| --- | --- |
| [Trade-Off](/view.html?p=notes/epistemica/optimization/trade-off.md) | The decision situation that produces a frontier: no option dominates on every metric |
| [Optimization](/view.html?p=notes/epistemica/optimization/optimization.md) | The parent field: find the best feasible solution under constraints |
| [Multi-Objective Evolutionary Algorithms](/view.html?p=notes/epistemica/optimization/multi-objective-evolutionary-algorithms-moea.md) | Population-based search that approximates the Pareto front |
| [Multiple-Criteria Decision-Making](/view.html?p=notes/epistemica/optimization/multiple-criteria-decision-making-mcdm.md) | The wider decision framework in which a point on the frontier is chosen |
| [Welfare Economics](/view.html?p=notes/miscellanea/discipline/economy/welfare.md) | The utility-possibility reading and the efficiency–equity distinction |
| [Market Failure](/view.html?p=notes/social/coordinator/market/market-failure.md) | Where the First Welfare Theorem's assumptions fail |
| [General Equilibrium Theory](/view.html?p=notes/epistemica/singular/general-equilibrium-theory.md) | The equilibrium theory behind the welfare theorems |
| [Pareto Efficiency](/corpus/notes/social/representation/economic-epistemic-element-set.html?idea=paretoeff) | The atlas entry for the property the frontier represents |

## References

- Pareto, V. (1906). *Manuale di economia politica*. — the original efficiency criterion and the optimality notion later named after him
- Edgeworth, F. Y. (1881). *Mathematical psychics*. — the contract curve and the box that carries his name
- Koopmans, T. C. (1951). Analysis of production as an efficient combination of activities. In T. C. Koopmans (Ed.), *Activity analysis of production and allocation*. Wiley. — the modern efficiency formulation
- Kuhn, H. W., & Tucker, A. W. (1951). Nonlinear programming. In *Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability*. University of California Press. — the conditions for constrained efficiency
- Deb, K. (2001). *Multi-objective optimization using evolutionary algorithms*. Wiley. — the standard reference for non-dominated sorting and MOEA design
- Miettinen, K. (1999). *Nonlinear multiobjective optimization*. Kluwer. — scalarisation, ε-constraint and the structure of the Pareto set
- Zitzler, E., & Thiele, L. (1999). Multiobjective evolutionary algorithms: A comparative case study and the strength Pareto approach. *IEEE Transactions on Evolutionary Computation*, 3(4), 257–271. — the strength Pareto approach and indicator-based comparison
- Das, I., & Dennis, J. E. (1997). A closer look at drawbacks of minimizing weighted sums of objectives for Pareto set generation in multicriteria optimization problems. *Structural Optimization*, 14(1), 63–69. — why weighted sums miss non-convex frontiers
- Mas-Colell, A., Whinston, M. D., & Green, J. R. (1995). *Microeconomic theory*. Oxford University Press. — the welfare theorems and the efficiency–equity separation
- Sen, A. (1970). *Collective choice and social welfare*. Holden-Day. — why Pareto efficiency is not a complete social judgement
- Kaldor, N. (1939). Welfare propositions of economics and interpersonal comparisons of utility. *Economic Journal*, 49(195), 549–552. — the compensation test
- Hicks, J. R. (1939). The foundations of welfare economics. *Economic Journal*, 49(196), 696–712. — the parallel statement of the compensation test
- [Pareto front](https://en.wikipedia.org/wiki/Pareto_front) — the multi-objective optimisation entry
