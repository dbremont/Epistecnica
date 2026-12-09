---
tags: [note, epistemology, theory, determination, generalization]
---

# Determination

> **Determination** names how much of reality an epistemic access selects, constrains and specifies in the representation built from it. The transformation is **Reality → Epistemic Access → Representation**, and the question is what the middle term fixes about the first in the third.

> The concept has two failures, and they are not opposites. **Under-determination**: the access does not provide enough information to determine the represented phenomenon. **Over-determination**: the representation specifies more than the access can legitimately establish. One is epistemic insufficiency, the other epistemic excess.

## The Transformation

| Stage | What it is | What it fixes |
| --- | --- | --- |
| **Reality** | The phenomenon as it is, independent of the description | Nothing — it is the constraint that every representation answers to |
| **Epistemic Access** | The interfaces, instruments, encodings and records through which reality is registered | Which observables exist, at which grain and with which error |
| **Representation** | The model, description or claim built from the access | What is asserted about the phenomenon, and what is left open |

> A determination is the relation between the second and the third: the access sets what *can* be fixed, and the representation decides what *is* fixed. The gap between them is where both failures live.

## Under-determination

> The access provides insufficient information to uniquely determine the represented phenomenon:

- Multiple possible states of reality remain compatible with the available observations.
- The representation leaves relevant properties unspecified.
- Different underlying realities produce equivalent observations.

> **Result: epistemic insufficiency.** The classical form is the **Duhem–Quine thesis**: a prediction is derived from a hypothesis *together with* auxiliary assumptions and initial conditions, so a failed prediction refutes the conjunction, not the hypothesis, and no hypothesis is ever tested in isolation. The strong form — Quine's holism — holds that any observation can be accommodated by an adjustment elsewhere in the web of belief, so rivals can never be excluded by evidence alone. The weak form is transient: more evidence, better instruments or a new experiment would decide.

> The structure is easiest to see as an observation model: a latent state generates an observable through a fixed map, and the state evolves.

| Element | Role | Where under-determination enters |
| --- | --- | --- |
| **Underlying element** (latent state) | What the model posits and does not show | Two different latent structures can produce the same observable |
| **Observable** | The recorded output | The observation is a **projection**: many preimages, not one |
| **Transition law** | State to next state | Two laws can agree on the observed trajectory and diverge off it, or under an intervention |

> The third row is the sharp one. Passive observation pins the dynamics only on the path that was seen; **interventions** break the symmetry by moving the system where the two transitions disagree.

## Over-determination

> The representation specifies more than the available access can legitimately establish:

- Assumptions are introduced beyond the available evidence.
- Distinctions are imposed that observation does not warrant.
- Several explanatory constraints redundantly determine the same result.

> **Result: epistemic excess, or unwarranted specificity.** The failure is not a lack of data but an excess of claim: the model is over-parameterised relative to the access, the classification draws boundaries the evidence does not draw, the explanation is post hoc. Over-determination is what makes a claim unfalsifiable — not because it is vague, but because it asserts more than any observation of the segment could refute or confirm.

> The two forms are often confused because both look like "the evidence is not enough". They are different failures: under-determination asks *what cannot be determined?*; over-determination asks *what is being asserted without sufficient grounds?*

## The Determination Problem

> **To what extent does an epistemic access mechanism constrain the possible representations of a given reality, and what is the relationship between the resulting determination and the actual properties of that reality?**

| Dimension | Under-determination | Over-determination |
| --- | --- | --- |
| **Information** | Insufficient | Excessive |
| **Specification** | Incomplete | Excessively constrained |
| **Possible representations** | Multiple remain viable | May exclude viable alternatives |
| **Epistemic problem** | What cannot be determined? | What is being asserted without sufficient grounds? |

> The problem opens three distinct questions:

1. **Determination.** What properties of reality can be established?
2. **Under-determination.** What properties remain unresolved?
3. **Over-determination.** What properties are specified beyond what the access warrants?

> One qualification matters: over-determination is not the mathematical opposite of under-determination. The precise distinction is between **insufficient determination** and **unwarranted determination** — a deficit of constraint against a constraint the evidence does not carry.

## Determination as Generalization

> A representation that determines the phenomenon is one that holds **beyond the observed cases**: determination is the capacity to fix the phenomenon for the instances the access did not see. Under- and over-determination then read as the two failures of generalization.

| Determination | Generalization | Machine-learning name | What happens |
| --- | --- | --- | --- |
| **Under-determination** | Under-generalisation | Under-fitting | The representation is too weak to fix the phenomenon; the structure that is there is missed |
| **Determination** | Generalisation | Generalisation | The representation fixes the phenomenon and not the sample |
| **Over-determination** | Over-generalisation | Over-fitting | The representation fixes the noise as if it were the phenomenon |

> The bias–variance decomposition is the formal version of the same trade-off: a representation too constrained cannot represent the structure, one too free represents the sample. The corpus's machine-learning documents are the worked cases — the generalisation accounts, the over-fitting remedies, and the failures of deep networks under transformations they never saw.

> The distinction has a methodological consequence. Under-determination is a fact about the access and is repaired by **more or better access** — an intervention, a new instrument, a wider domain. Over-determination is a fact about the representation and is repaired by **constraining the representation** — fewer parameters, a coarser grain, a stated scope — or by exposing it to cases it did not see.

## Consequences, and the Wrong Ones

> The epistemological consequence is the standing argument between **realism** and **instrumentalism**: if the evidence cannot choose, either the choice is made on non-evidential grounds (explanatory power, simplicity, fertility, coherence with the rest of knowledge) or the theory is treated as an instrument for prediction rather than a description of what exists. The corpus keeps the first reading and records the tie-breakers as **non-evidential**, because treating parsimony as if it were evidence is the standard error of the position.

> The second error is to confuse under-determination with **indifference**. The rivals are not equally good: they differ in what they predict off the observed path, and a well-designed intervention or a new domain of observation usually decides. Under-determination is a statement about the logical relation between evidence and theory, not a licence to treat all theories as equivalent.

## The Formal Cousin

> The corpus's [identifiability](/view.html?p=documents/papers/anstett-collin-2020-a-priori-identifiability.md) literature is the model-internal version of the same problem: within a stated model class, the parameters lying in a fibre produce identical outputs, so no data can separate them. Under-determination is the wider claim — that the *model class itself* is not selected by the data — and over-determination is the claim in the other direction, that the class carries structure the data never licensed. The formal case is the one that can be decided; the wider one is the one that cannot, and knowing which is which is most of the discipline.

## Documents

- [A priori identifiability (Anstett-Collin, Denis-Vidal & Millérioux, 2020)](/view.html?p=documents/papers/anstett-collin-2020-a-priori-identifiability.md) — the formal, model-internal case of under-determination.
- [Generalization, similarity, and Bayesian inference (Tenenbaum & Griffiths, 2001)](/view.html?p=documents/articles/tenenbaum-2001-generalization-similarity-bayesian-inference-beha.md) — determination read as generalization.
- [Dropout: A simple way to prevent neural networks from overfitting (Srivastava et al., 2014)](/view.html?p=documents/articles/srivastava-2014-dropout-simple-way-prevent-neural.md) — over-determination and its remedy.
- [A few useful things to know about machine learning (Domingos, 2012)](/view.html?p=documents/articles/domingos-2012-few-useful-things-know-about.md) — generalization, induction bias and over-fitting.
- [Why do deep convolutional networks generalize so poorly to small image transformations? (Azulay & Weiss, 2019)](/view.html?p=documents/articles/azulay-2019-aharon-yair-weiss-deep-convolutional.md) — under-generalisation in practice.
- [All life is problem solving (Popper, 1999)](/view.html?p=documents/books/popper-1999-all-life-problem-solving-routledge.md) — conjecture and refutation as the test of a determination.

## References

- [Underdetermination of Scientific Theory — Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/scientific-underdetermination/)
- [Identification](/view.html?p=notes/epistemica/meta/theory/identification.md) — system identification, where the formal question is posed
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — the model structure the question is about
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — how evidence is brought to bear, and its limits
- Duhem, P. (1906). *La théorie physique: son objet, sa structure*.
- Quine, W. V. O. (1951). Two dogmas of empiricism. *The Philosophical Review*, 60(1), 20–43.
