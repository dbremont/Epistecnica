---
tags: [note, epistemology, representation, modelling]
---

# Coarse-Graining

> **Coarse-graining** is a many-to-one reduction from a fine-grained description to a coarser one: distinctions inside a block are discarded, grouped, or replaced by a summary, while selected collective variables are kept. It is an epistemic operation on a representation, not a property of the target alone.

> **Related:** [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) · [Effective Theory](/view.html?p=notes/epistemica/meta/theory/effective-theory.md) · [Lumped Element Model](/view.html?p=notes/epistemica/meta/theory/lumped-element-model.md) · [Level of Organization](/view.html?p=notes/epistemica/meta/nature/level-of-organization.md)

## Definition

A fine-grained description distinguishes many states, events, agents or variables; a coarse-grained description treats classes of them as one state, block or macro-variable. The reduction is specified by three choices:

1. **The partition** — which fine states or events are treated as equivalent.
2. **The representative or statistic** — what each block is replaced by (a mean, sum, category, boundary, effective parameter, or nothing at all).
3. **The retained variables** — which coarse observables are supposed to carry the dynamics or the answer to the question.

Coarse-graining is not a synonym for every simplification. An **approximation** may keep the same variables and merely estimate them less exactly; **smoothing** is a particular local average over time or space; **aggregation** is a family of summaries over a collection. Coarse-graining names the common structure: a map that loses resolution while claiming that the retained description is adequate for a purpose.

## Formal core

Let $X$ be a fine state space and $\bar X$ a coarse state space. A coarse-graining map is a surjection, or at least a many-to-one map,

$$C : X \to \bar X .$$

Its **fibres** $C^{-1}(\bar x)$ are the blocks of fine states represented by the same coarse state. The partition $\mathcal{P} = \{C^{-1}(\bar x)\}$ encodes the distinctions that are kept; everything inside a fibre is invisible to the coarse description. A macro-variable is a statistic on the fibre — mean, variance, count, dominant type, interval — and different statistics define different coarse descriptions of the same partition.

When a fine dynamics $F : X \to X$ is present, the coarse description is **closed** or **lumpable** only when there is a coarse dynamics $\bar F : \bar X \to \bar X$ making the square commute:

$$C \circ F = \bar F \circ C .$$

Equivalently, all fine states in a fibre must lead to the same coarse successor for the coarse process to be Markovian. When this fails, the coarse variable forgets hidden state and the effective description acquires memory, noise or context dependence. **Effective theories**, **lumped-element models** and **renormalization-group flows** are disciplined ways of constructing such macro-descriptions and tracking their error or domain of validity.

Two consequences follow:

- **Non-invertibility.** A macrostate never identifies a unique microstate, and a macro-level regularity need not correspond to a uniform micro-level mechanism.
- **Question dependence.** There is no coarse-graining in general without a purpose: the partition must preserve what the question needs (a rate, a total, a response, a boundary) and may discard everything else.

## Modes of coarse-graining

| Mode | Fine description | Coarse description | Typical question |
| --- | --- | --- | --- |
| **Statistical aggregation** | Individual observations or users | Mean, variance, histogram, index over a population | What is the collective tendency? |
| **Population partitioning** | Individual actors with attributes | Segments or strata sharing a property | How do subgroups differ? |
| **Temporal coarse-graining** | Event times and short windows | Bins, periods, moving averages, cohorts by entry time | What changes over time or with age? |
| **Process / path coarse-graining** | Full sequence of actions | Funnel stages, milestones, absorbed outcomes | Where along the path do users leave? |
| **State lumping** | Many microstates or components | Effective variables or lumped elements | Which variables suffice to predict? |
| **Spatial / block coarse-graining** | Local degrees of freedom | Blocks, fields, effective couplings | How do collective patterns emerge across scales? |
| **Model-order reduction** | High-dimensional representation | Low-dimensional latent variables or modes | What structure dominates variation? |

The modes are not exclusive: a cohort analysis may aggregate events inside time windows, partition users by entry month, and re-aggregate each cohort; a funnel may partition paths by ordered stages and then average each stage's retention.

## Two maps: the whole and the parts

A global metric is a map of the whole universe: it applies a statistic to the entire event stream or population. A partitioned metric is a map of the parts: it first partitions the universe, computes a statistic in each part, and only then compares or combines the parts. The distinction is

$$\text{Universe} \to \text{Map}$$

versus

$$\text{Universe} \to \text{Parts} \to \text{Map}.$$

For a quantity $Y$ and a partition $G$, the law of total expectation says

$$\mathbb{E}[Y] = \sum_g P(g)\,\mathbb{E}[Y \mid G=g],$$

and the law of total variance splits variation into within-part and between-part components:

$$\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid G)] + \operatorname{Var}(\mathbb{E}[Y \mid G]).$$

The global map is therefore a **weighted average of the part-level maps**, with weights given by part composition. If the composition changes — for example, a low-converting group shrinks or a new cohort enters — the global average can move even when no part's behavior changes. A sign can even reverse across levels: a pattern in every subgroup can disappear or invert in the pooled population (**Simpson's paradox**), and a population-level association need not hold for individuals (**ecological fallacy**). Partitioning prevents the aggregate from silently replacing the parts, but it does not by itself guarantee a causal reading: the chosen partition must be relevant to the mechanism and stable enough to compare.

**Illustration — segments, cohorts and funnels.** In a user–system interaction field, the observed event stream is a superposition of user-generated streams. A **segment** partitions users by a relatively stable attribute or behavioral class; a **cohort** partitions them by a shared origin or entry time; a **funnel** partitions the ordered event sequence by required stages. They ask different questions — who differs, how groups age or respond to exposure, and where in the path conversion fails — and each is a coarse-graining of the same universe. Reporting only the headline average over all users hides the between-part differences that the three cuts expose. See [User-System Interaction Event Stream](/view.html?p=notes/miscellanea/user-system-interaction-event-stream.md) and the NN/g video *Segments, Cohorts, Funnels* in the references.

## Relation to approximation and smoothing

- **Approximation** concerns how closely a representation matches a target while retaining its variables or form; coarse-graining changes the description by identifying states or dropping distinctions. An effective theory is often both: a coarse description that is also an approximation within a domain.
- **Smoothing** is a local coarse-graining of an ordered signal (time, space, spectrum): a kernel or window averages nearby values to suppress short-scale variation. It is useful when the short scale is noise and harmful when it is signal — a sharp boundary, a brief spike, or a between-user contrast. A moving average over a heterogeneous population and a moving average over time both hide variation; the first is cross-sectional aggregation, the second is temporal filtering.
- **Composition** builds a whole from parts while retaining the parts' contributions; coarse-graining replaces a collection by a macro-description and may lose the ability to reconstruct the parts. Compositionality asks when the whole is determined by its parts; coarse-graining asks when the macro-description is sufficient for a question about the whole.

## References

- Wikipedia contributors. *Coarse-grained modeling*. Wikipedia. https://en.wikipedia.org/wiki/Coarse-grained_modeling
- Wikipedia contributors. *Renormalization group*. Wikipedia. https://en.wikipedia.org/wiki/Renormalization_group
- Wikipedia contributors. *Ecological fallacy*. Wikipedia. https://en.wikipedia.org/wiki/Ecological_fallacy
- Wikipedia contributors. *Simpson's paradox*. Wikipedia. https://en.wikipedia.org/wiki/Simpson%27s_paradox
- Krause, R. (2026, December 14). *Segments, Cohorts, and Funnels: Looking Beyond Averaged Metrics* [Video]. Nielsen Norman Group. https://www.youtube.com/watch?v=rC3EBUDp_Fo
- Nielsen Norman Group. *Segments, Cohorts, and Funnels: Looking Beyond Averaged Metrics*. https://www.nngroup.com/videos/segments-cohorts-and-funnels/
