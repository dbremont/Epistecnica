---
tags: [note, epistemology, theory, regularity]
---

# Regularity

> A **regularity** is an **invariance across a class of cases**: something that stays the same — a value, a relation, a distribution, a response, a form — while other things vary.

> **Regularity is the organizing principle of epistemic practice.** Inquiry does not begin with theories, laws or causes; it begins by noticing that something holds beyond the single case. Detecting, describing, representing, validating, explaining and transporting regularities is what the sciences do.

> A **pattern** is the exploitable, representable form a regularity takes for a given framework: knowledge of some variables reduces uncertainty about others. See [Pattern](/view.html?p=notes/epistemica/meta/theory/pattern.md).

> **Randomness** is the absence of exploitable pattern relative to a framework — not the absence of every regularity. A fair coin is random and still has a stable distribution.

> This note names what scientists already do; it does not prescribe a reform. The practice is fine. The concept is what needs stating.

## Regularity

> A regularity is **relational and scoped**: it is not an entity in the world, but a stability that holds between cases, at a grain, under a range of conditions. To state one is always to answer three questions: *what is invariant, across which class of cases, and within which scope?*

> Three distinctions keep the concept clean.

| Distinction | What it separates | Why it matters |
| --- | --- | --- |
| **Ontic regularity vs epistemic claim** | The invariance that obtains, and the statement that asserts it | The world's regularity is not true or false; a description of it is. Regularity claims can fail; regularities do not. |
| **Regularity vs pattern** | The invariance itself, and its exploitable representation | A regularity can exist without anyone representing it. A pattern exists when a framework can use it to complete partial information. |
| **Regularity vs law** | A stability, and the modal or systematic status we assign to it | Every law expresses a regularity; not every regularity is a law. Some are accidental, some are phenomenological, some are local. |

> The third distinction is the one that trips inquiry. A regularity that survives every test we can mount is still, on a Humean reading, a summary of what happens — the necessity is ours, not the world's. The competing best-system reading says laws are the regularities that earn a place in the simplest, strongest systematization. The note need not settle that dispute. It only needs the weaker claim: **regularity is what makes a claim answerable beyond the observed case**, and that is prior to whatever metaphysics we attach to it.

> A regularity is always **local to a grain**. Price and volume are regular at the scale of markets and noisy at the scale of a single trade; temperature is regular over a volume and undefined over a molecule. The grain is part of the claim, not a detail of presentation.

## The Organizing Principle

> Read as practice, inquiry is a cycle over regularities. Each stage answers one question and leaves one artifact, and each has its own characteristic failure.

| Stage | Question | Artifact | Characteristic failure |
| --- | --- | --- | --- |
| **Detect** | Is there an invariance here at all? | A contrast, an anomaly, a repeated observation | Apophenia — seeing structure in noise |
| **Describe** | What varies, what stays fixed, at which grain? | An observation protocol and a dataset | Bad operationalization — measuring a proxy that does not carry the regularity |
| **Represent** | Which formalism captures it with the least commitment? | A pattern, model, law or diagram | Overfitting, or reifying the representation into an entity |
| **Validate** | Does it survive new cases, and would it break if false? | Evidence, error estimates, a scope claim | Confirmation bias, selective reporting, unfalsifiable framing |
| **Explain** | What substrate makes it hold? | A mechanism, a cause, a derivation | The just-so story — a mechanism invented to fit one dataset |
| **Transport** | Where else does it hold, and where does it break? | A portability claim, a boundary condition | Scope drift — extending a local regularity past its evidence |

> The order is not a pipeline. Validation can send inquiry back to description; explanation can reveal that two descriptions were one regularity at a coarser grain; transport can expose a boundary that forces a new detection. What stays constant is the object: every stage is about a regularity, its representation, its warrant or its reach.

> Two consequences follow, and both are routinely missed.

- **Phenomenology is knowledge.** A validated regularity is a result before its mechanism is known. The periodic table, the Hertzsprung–Russell diagram and the dose–response curve were knowledge before they were explained; demanding a mechanism first discards most of what inquiry produces.
- **Explanation is downstream.** To explain is to say why a regularity holds — to connect it to a substrate that makes it non-accidental. That is why [Explanation](/view.html?p=notes/epistemica/meta/theory/explanation.md) is unintelligible without regularity, and why an explanation that does not entail the regularity it explains is not one.

## Kinds of Regularity

> The kinds differ by **what is invariant**, not by which discipline studies them.

| Kind | What is invariant | Example | Formal trace |
| --- | --- | --- | --- |
| **Nomological / deterministic** | The state or value, case by case | Planetary motion, a chemical stoichiometry | $x_{t+1} = F(x_t)$ |
| **Statistical / probabilistic** | The distribution, frequency or conditional law | Coin flips, insurance losses, decay | $P(Y \mid X)$ stable across samples |
| **Structural / symmetry** | The form, under a transformation | Conservation laws, crystallographic groups | $T(x) \sim x$ |
| **Causal** | The response to an intervention | Dose–response, policy effects | $P(Y \mid do(X))$ |
| **Dynamical** | The trajectory, attractor or bifurcation structure | Limit cycles, chaotic attractors, relaxation | Phase portrait, Lyapunov spectrum |
| **Temporal / serial** | The dependence across time | Seasonality, autocorrelation, trends | $P(X_t \mid X_{t-1}, \dots)$ |
| **Hierarchical / emergent** | The macro-relation, despite micro variation | Temperature, market price, flocking | Macro-variable closure |
| **Compressional / algorithmic** | The description length relative to the data | A grammar, a short program, a repeating motif | $K(x) \ll \lvert x \rvert$ |

> The table is not a taxonomy of nature. It is a taxonomy of what a claim can hold fixed, and one phenomenon can carry several kinds at once — a pendulum is nomological, dynamical and (approximately) compressional. What matters is that the representational form is chosen to match the invariant, not the other way round.

## Validation

> To validate a regularity is to establish that it holds **beyond the cases that suggested it**, and that it could have failed. The second half is not optional: a claim that no possible observation could break is not an empirical regularity but a definition.

| Test | What it establishes | What it cannot establish |
| --- | --- | --- |
| **Out-of-sample prediction** | The regularity extends past the fitted cases | That it extends past the sampled population |
| **Replication** | The result is not an artifact of one protocol or one analyst | That the underlying mechanism is the same |
| **Intervention** | The relation is causal, not merely associative | That the intervention generalizes off the tested range |
| **Invariance under transformation** | The regularity is structural, not coordinate-bound | That no hidden variable breaks it |
| **Compression** | The description is shorter than the data it summarizes | That the compression is the true generating process |
| **Boundary search** | Where the regularity stops | That the boundary found is the only one |

> The strongest validation is convergence: a regularity that survives prediction, replication, intervention, invariance and compression under independent probes is the best warrant inquiry can produce, and it is still defeasible. The failure modes are catalogued separately below because they are failures of *warrant*, not of the regularity itself.

> One asymmetry is worth stating. **Detecting** a regularity is cheap and error-prone; **breaking** one is expensive and informative. A single robust violation does more epistemic work than a hundred confirmations, which is why the practice that survives is the one organized around falsification rather than around accumulation.

## Failure Modes

| Failure | Mechanism | Classic case |
| --- | --- | --- |
| **Apophenia** | Imposing a pattern on noise, then reading the imposition as discovery | Faces in clouds, numerology, pareidolia |
| **Selection / survivorship bias** | The sample is conditioned on the outcome, so the regularity is in the selection | Wald's returning aircraft; successful founders |
| **Overfitting** | The representation captures the sample, not the regularity | A polynomial through every point |
| **Under-determination** | The access cannot distinguish rival regularities | Equivalent observation models; see [Determination](/view.html?p=notes/epistemica/meta/theory/determination.md) |
| **Confounding** | A third variable produces the association | Ice-cream sales and drowning |
| **Reification** | A regularity is treated as an entity with causal powers | "The market wants…", "intelligence is…" |
| **Scope drift** | A local regularity is asserted globally | Laboratory effects extended to the field |
| **Regularity by construction** | The claim is true because of how the categories were defined | Tautological "laws" of well-designed indices |

> Most of these are failures of the **describe** and **validate** stages, not of detection. That is the practical moral: inquiry rarely fails because it found nothing; it fails because it kept something that did not survive the trip out of the sample.

## Relation to the Theory

- [Pattern](/view.html?p=notes/epistemica/meta/theory/pattern.md) — the representable, exploitable form of a regularity; the completion rule a framework can run.
- [Explanation](/view.html?p=notes/epistemica/meta/theory/explanation.md) — the account of *why* a regularity holds; unintelligible without the regularity it entails.
- [Determination](/view.html?p=notes/epistemica/meta/theory/determination.md) — how much of a phenomenon an access fixes; the under/over-determination failures are failures to establish a regularity at the right grain.
- [Identification](/view.html?p=notes/epistemica/meta/theory/identification.md) — the recovery of the map or its parameters from what it produces; a regularity claim is only as good as its identifiability.
- [The Problem of Induction](/view.html?p=notes/epistemica/meta/theory/the-problem-of-induction.md) — why a validated regularity never deductively guarantees the next case.
- [Science](/view.html?p=notes/epistemica/meta/theory/science.md) — the social and institutional system that organizes the detection and validation of regularities.

## QA

### Is every regularity a pattern?

> No. A regularity is an invariance; a pattern is that invariance made usable by a framework. A regularity can obtain without anyone representing it, and a representation can impose a pattern that no regularity supports. The two come apart in both directions, which is why detection and representation need separate validation.

### Can a regularity be false?

> Strictly, no — the invariance either obtains or it does not. What can be false is the **claim** that a regularity obtains, and the scope attached to it. Ordinary usage blurs this, and the blur is where reification enters: a failed claim is treated as a failed regularity, and a regularity is treated as a thing that can be right or wrong.

### What separates a law from a regularity?

> A law is a regularity with a modal or systematic status: it is taken to be necessary, or to belong to the best systematization of the world, or to be derivable from a deeper structure. The regularity is the observable core; the law is the interpretation we place on it. This is why the same regularity can be a law in one framework and a phenomenological summary in another.

### When is a regularity causal?

> When it is invariant under intervention, not merely under observation. A correlation that survives every passive test can still be a confound; a causal regularity is one that responds, in the predicted direction, when the system is manipulated. This is the [identification](/view.html?p=notes/epistemica/meta/theory/identification.md) side of the question, and it is why passive data alone rarely settles it.

### Does randomness mean the absence of regularity?

> No. Randomness is the absence of an *exploitable* pattern relative to a framework; a random process can have a perfectly stable distribution, a stationary law, or a predictable long-run frequency. The error is to treat "random" as "lawless" — the same error that treats "regular" as "deterministic".

### How do you validate a regularity you cannot intervene on?

> By convergence across independent probes: natural experiments, invariance under plausible transformations, transport to new populations, and out-of-sample prediction. None of them is an intervention, and together they are weaker. The honest report of a non-experimental regularity includes the fact that the causal reading is not established.

### Where does the organizing-principle claim stop?

> It is a claim about **empirical inquiry**, not about every epistemic practice. Mathematics proves, logic derives, history interprets, normative inquiry evaluates. Those practices use regularities and produce them, but they are not organized around detecting them in the same sense. The principle is broad; it is not universal.

## References

- Hume, D. (1748). *An Enquiry Concerning Human Understanding*. [https://www.gutenberg.org/ebooks/9662](https://www.gutenberg.org/ebooks/9662)
- Goodman, N. (1955). *Fact, Fiction, and Forecast*. Harvard University Press.
- Hempel, C. G. (1965). *Aspects of Scientific Explanation*. Free Press.
- Popper, K. (1959). *The Logic of Scientific Discovery*. Hutchinson.
- Lewis, D. (1994). "Humean Supervenience Debugged." *Mind*, 103(412), 473–490. [https://doi.org/10.1093/mind/103.412.473](https://doi.org/10.1093/mind/103.412.473)
- Dennett, D. C. (1991). "Real Patterns." *The Journal of Philosophy*, 88(1), 27–51. [https://doi.org/10.2307/2027085](https://doi.org/10.2307/2027085)
- Li, M., & Vitányi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications* (3rd ed.). Springer.
- Wigner, E. P. (1960). "The Unreasonable Effectiveness of Mathematics in the Natural Sciences." *Communications on Pure and Applied Mathematics*, 13(1), 1–14. [https://doi.org/10.1002/cpa.3160130102](https://doi.org/10.1002/cpa.3160130102)
- Stanford Encyclopedia of Philosophy. "Laws of Nature." [https://plato.stanford.edu/entries/laws-of-nature/](https://plato.stanford.edu/entries/laws-of-nature/)
- Stanford Encyclopedia of Philosophy. "Causation and Manipulability." [https://plato.stanford.edu/entries/causation-mani/](https://plato.stanford.edu/entries/causation-mani/)
- Stanford Encyclopedia of Philosophy. "The Problem of Induction." [https://plato.stanford.edu/entries/induction-problem/](https://plato.stanford.edu/entries/induction-problem/)
