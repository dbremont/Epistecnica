---
tags: [note, mathematics, discrete, graph]
---

# De Bruijn Graph

> An **n-dimensional de Bruijn graph** of m symbols is the directed graph whose vertices are all length-n sequences over the alphabet, with an arc from a sequence to every sequence obtained by shifting it one place to the left and appending one symbol. It is the graph of the overlaps between sequences: the shared n − 1 symbols decide which sequences are adjacent.

> Two readings of the same object matter here. The **complete** graph contains every possible n-mer, so it is a fixed combinatorial object — Eulerian, Hamiltonian, and the model of a shift map. The **observed** graph used in genome assembly contains only the k-mers present in a read set, so it is a subgraph, and the problem becomes recovering a path through what was sampled rather than a cycle through everything.

## Definition

Let $S$ be an alphabet of $m$ symbols. The vertex set is

$$ V = S^n = \{(s_1, \dots, s_n) : s_i \in S\}, $$

with $|V| = m^n$. The arc set is

$$ E = \{((t_1, \dots, t_n), (t_2, \dots, t_n, s_j)) : t_i \in S,\ 1 \le i \le n,\ 1 \le j \le m\}, $$

so a vertex $(t_1,\dots,t_n)$ has an arc to $(t_2,\dots,t_n,s_j)$ for every $s_j \in S$: the arc is the overlap of the first vertex's suffix with the second vertex's prefix.

For the binary alphabet and $n = 3$ the vertices are $000, 001, 010, 011, 100, 101, 110, 111$, and each has two out-arcs — $000 \to 000$ and $000 \to 001$; $001 \to 010$ and $001 \to 011$ — for $8 \times 2 = 16$ arcs.

## Properties

- **Regularity.** Every vertex has exactly $m$ incoming and $m$ outgoing arcs, so the graph is $m$-in, $m$-out regular and has $m^{n+1}$ arcs.
- **The $n = 1$ case.** If $n = 1$ the shift condition holds vacuously for every pair, so the graph is the complete directed graph on $m$ vertices with $m^2$ arcs.
- **Line digraph.** The $n$-dimensional graph is the line digraph of the $(n-1)$-dimensional graph over the same alphabet: each vertex of dimension $n$ is an arc of dimension $n-1$, and each arc of dimension $n$ is a two-arc path of dimension $n-1$.
- **Eulerian and Hamiltonian.** Every de Bruijn graph is both Eulerian and Hamiltonian; the Euler cycles and the Hamiltonian cycles are equivalent under the line-digraph construction, and both are **de Bruijn sequences**.
- **Embedding.** The binary graphs have queue number 2 and book thickness at most 5.

## De Bruijn sequences

A **de Bruijn sequence** $B(m, n)$ is a cyclic sequence over an alphabet of $m$ symbols in which every length-$n$ string occurs exactly once as a contiguous substring. Its length is $m^n$, and it is exactly an Euler cycle of the de Bruijn graph: traversing each arc once reads every $n$-mer once.

For the binary alphabet, $B(2, 3)$ is `00010111` read cyclically: the windows $000, 001, 010, 101, 011, 111, 110, 100$ are the eight 3-mers, each exactly once. The number of distinct binary de Bruijn sequences is

$$ 2^{2^{n-1}-n} $$

for $n \ge 1$ — the count of Euler cycles modulo the choice of starting point.

Construction follows from the property: walk the graph, and when a vertex still has unused out-arcs take one, removing it from the graph. The **prefer-one** rule (take the arc labelled 1 when it is available, otherwise 0) produces a sequence without backtracking; the result is the Euler cycle, and the sequence is the arc labels along it.

## The k-mer graph

Genome assemblers use a variant: the vertices are the **(k − 1)-mers** and each arc is a **k-mer**, so a path spells a sequence and consecutive k-mers overlap by k − 1 symbols. The graph is built from the reads, not from the full alphabet space: it is the de Bruijn subgraph of the k-mers actually observed.

- **Compaction.** A path through vertices of in- and out-degree 1 can be compressed into a **unitig**; the compacted graph is what assemblers store.
- **Eulerian path.** If every k-mer of the target were observed once, the genome would be an Eulerian path through the graph (Pevzner, Tang & Waterman, 2001). Coverage, errors and repeats break that ideal: a repeat produces a branch, a sequencing error a short dead-end tip, and low coverage a gap.
- **Why it is hard.** The assembly is an Eulerian-path problem on a graph that is only partially observed and contains false arcs; resolving repeats requires read pairs, coverage or a reference — not more graph theory.
- **Variants.** Coloured de Bruijn graphs attach a colour (sample, condition) to each k-mer, so several datasets share one graph (Iqbal et al., 2012); the representation problem itself is studied separately (Chikhi et al., 2014).

## Dynamical systems

The graph is a model of the **Bernoulli map** $x \mapsto mx \bmod 1$. Writing $x \in [0,1)$ in base $m$, the first $n$ digits name a vertex, and one application of the map shifts the digits left and appends a new one — exactly the arc rule. Trajectories of the map correspond to walks in the graph, and the walks are the trajectories of a one-sided subshift of finite type. The binary graphs, drawn with their arcs, resemble the Lorenz attractor; the resemblance is the shadow of that shift structure rather than a coincidence of drawing.

## Uses

- **Interconnection networks.** Some grid-network topologies are de Bruijn graphs; the $m$-in/$m$-out regularity and the logarithmic diameter are what make them attractive for routing.
- **Distributed hash tables.** The Koorde protocol routes over a de Bruijn graph, using the shift structure to move one digit at a time.
- **Genome assembly.** The k-mer graph above is the standard short-read assembler data structure; see [Genomic](/view.html?p=notes/technica/computation/algorithm/genomic.md) and [DNA Sequencing](/view.html?p=notes/nature/life/genome/dna-sequencing.md).
- **Time-series encoding.** Discrete subsequences (n-grams) of a series are mapped to vertices, so a walk encodes the temporal pattern; the multivariate extension encodes patterns across several variables jointly (Cakiroglu et al., 2024, 2025).

## Related

- [Graph](/view.html?p=notes/epistemica/mathematical/discrete/graph.md) — the general object.
- De Bruijn sequence — the Euler/Hamiltonian cycle of the graph.
- Line graph — the construction that links the dimensions.
- Hamming graph, Kautz graph, de Bruijn torus — the neighbouring graph families.
- [Representation: Sequence](/view.html?p=notes/technica/computation/representation/representation-problem-sequence-data.md) — the data-representation reading.
- [Genome](/view.html?p=notes/nature/life/genome/genome.md) — what the assembler reconstructs.

## QA

- Is the de Bruijn graph one object or two — the complete shift graph and the observed k-mer subgraph? The same definition covers both, but only the subgraph is sampled, and the sampling is what makes assembly a problem.
- Why does the Eulerian formulation replace the older overlap-layout-consensus one? Because the k-mers are the edges, every read is a path, and the genome is a path through the same graph — the problem becomes traversal rather than a layout of pairwise overlaps.
- What is lost when the graph is compacted into unitigs? The k-mer-level resolution that distinguishes repeat copies; compaction keeps the sequence and discards where the ambiguity was.

## References

- [De Bruijn graph](https://en.wikipedia.org/wiki/De_Bruijn_graph) — the article this note is based on.
- de Bruijn, N. G. (1946). A combinatorial problem. *Indagationes Mathematicae*, 49, 758–764.
- Good, I. J. (1946). Normal recurring decimals. *Journal of the London Mathematical Society*, 21(3), 167–169.
- Flye Sainte-Marie, C. (1894). Question 48. *L'Intermédiaire des Mathématiciens*, 1, 107–110.
- Pevzner, P. A., Tang, H., & Waterman, M. S. (2001). An Eulerian path approach to DNA fragment assembly. *PNAS*, 98(17), 9748–9753.
- Zerbino, D. R., & Birney, E. (2008). Velvet: algorithms for de novo short read assembly using de Bruijn graphs. *Genome Research*, 18(5), 821–829.
- Iqbal, Z., Caccamo, M., Turner, I., Flicek, P., & McVean, G. (2012). De novo assembly and genotyping of variants using colored de Bruijn graphs. *Nature Genetics*, 44(2), 226–232.
- Chikhi, R., Limasset, A., Jackman, S., Simpson, J., & Medvedev, P. (2014). On the representation of de Bruijn graphs. *Journal of Computational Biology*, 22(5), 336–352.
- Heath, L. S., & Rosenberg, A. L. (1992). Laying out graphs using queues. *SIAM Journal on Computing*, 21(5), 927–958.
- Obrenić, B. (1993). Embedding de Bruijn and shuffle-exchange graphs in five pages. *SIAM Journal on Discrete Mathematics*, 6(4), 642–654.
- Cakiroglu, M. O., Kurban, H., Buxton, E. K., & Dalkilic, M. (2024). A novel discrete time series representation with de Bruijn graphs for enhanced forecasting using TimesNet. *DSAA 2024*, 1–3.
