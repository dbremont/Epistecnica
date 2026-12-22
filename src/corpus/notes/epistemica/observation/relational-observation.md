---
tags: [note, observation, relational]
---

# Relational Observation

> **Relational observation** establishes a fact about a phenomenon from its relations with other observable phenomena rather than from a direct measurement of the phenomenon itself. Where an instrument cannot register a construct, the construct is read through what co-varies with it, bounds it, or is structurally connected to it.

> It is a technique of the observation practice, not a theory of the relation: the relation is the *reading*, the model that explains it and the inference that estimates it belong to the [inference shelf](/view.html?p=notes/epistemica/inference/inference.md), and the mechanism to the [causality scope](/view.html?p=notes/epistemica/causality/causality.md). Its finance application is [Relational Observation in finance](/view.html?p=notes/technica/finance/observation/relational-observation.md).

## The Technique

> A construct that cannot be measured directly is replaced by a set of observables whose relation to it is argued. The technique is the disciplined construction and use of that relation.

| | Direct observation | Relational observation |
| --- | --- | --- |
| **Object** | The phenomenon itself | The phenomenon's relations with other observables |
| **Instrument** | A sensor, an instrument, a record | A set of indicators and the relation among them |
| **Warrant** | The instrument registers the quantity | The indicators track the construct under stated conditions |
| **Typical failure** | Instrument error, resolution | Spurious relation, confounding, regime change |

> The chain has four links, and each must be argued: **construct** (what cannot be seen) → **indicator** (what can) → **relation** (why the indicator tracks the construct) → **inference** (what the reading licenses). A link assumed rather than argued is where the failure will appear. The indicator link itself — the scheme binding observable to construct, with its bridge claim and validity scope — is the subject of [Indicator](/view.html?p=notes/epistemica/observation/indicator.md).

## The Four Grounds

> Relational observation sits among four ways a discipline can establish knowledge of a phenomenon. The first two differ in *what is investigated*; the last two in *how knowledge is obtained*.

| Ground | Object of investigation | Method | Warrant | What it cannot establish alone |
| --- | --- | --- | --- | --- |
| **Ontological grounding** | The constitutive nature: the entities, parts, properties and conditions that make the phenomenon what it is. | Ontological and mechanistic analysis; decomposition; first principles. | The phenomenon is specified by its constitution; its parts and conditions are identified. | Whether that constitution produces the observed behaviour. |
| **Relational grounding** | The phenomenon's structure of relationships with other phenomena. | Correlational and structural analysis; network analysis; structural equation modelling. | The relations are stable, and the embedding constrains the phenomenon. | Whether a relation is causal, and whether it is a feature of the world or of the sample. |
| **Causal grounding** | The mechanisms that produce the observed outcome. | Intervention, experiment, causal inference. | The effect survives intervention and the mechanism is named. | The full constitution of the phenomenon; a mechanism may have other realizations. |
| **Inferential grounding** | An unobservable property inferred through observable manifestations. | Indirect measurement; indicators; abductive inference. | The indicator tracks the construct under stated conditions. | Direct access; the inference is only as valid as the indicator's validity. |

> **Relational is not inferential.** Relational grounding investigates *what* is related; inferential grounding describes *how* knowledge is obtained through something other than direct observation. A discipline can measure a construct through an indicator without studying its relations, and study relations without measuring anything indirectly.

## The Traditions

| Tradition | What it investigates |
| --- | --- |
| **Structural realism** | Reality through its underlying relational structure, even where the intrinsic nature of the entities is not known. |
| **Systems science** | Phenomena through interaction, dependence and system behaviour. |
| **Econometrics** | Relations among variables through statistical models. |
| **Causal inference** | Causal relations rather than mere correlations. |
| **Abductive inference** | The most plausible explanation from the observed evidence. |
| **Indirect measurement** | An inaccessible construct measured through observable indicators. |
| **Phenomenological analysis** | How a phenomenon manifests and is experienced. |

## The Levels of Knowledge

> A reading passes through levels, and each constrains but does not replace the one below:

| Level | What it establishes |
| --- | --- |
| **Observation** | Two series co-move; the correlation is registered. |
| **Relational inference** | The phenomenon's behaviour is associated with the other series. |
| **Causal investigation** | A mechanism transmits the effect, and it survives intervention. |
| **Ontological interpretation** | An account of what the phenomenon is, within the system it belongs to. |

> These are different levels of knowledge, not interchangeable explanations: a correlation does not name a mechanism, and a mechanism does not by itself fix the constitution.

## The Limit

> Every relational reading is an inference from the observable to the unobservable, and it is underdetermined without assumptions. Different mechanisms can produce the same manifestations — observational equivalence — and different structures can fit the same relations. The general form is in [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md); the design that states what a correlation alone can license is [Correlational Study](/view.html?p=notes/epistemica/causality/correlational-study.md); what makes an indicator a valid measurement is [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md).

## Doing It Well

1. **Name the construct.** Say precisely what cannot be observed and what would count as a change in it.
2. **Choose indicators with a mechanism story.** A relation with no candidate channel is a coincidence waiting to be reported.
3. **Test the relation across regimes.** A relation that holds only in one regime is a regime indicator, not a measure.
4. **Control for the common driver.** Two series that respond to the same third factor are not evidence about each other.
5. **Record the chain.** Source, window, transform and vintage belong with the reading, as the [derived-measurement rule](/view.html?p=notes/epistemica/observation/readme.md#sec-observation-and-derived-measurement) requires.
6. **Re-validate.** Relations decay; an indicator that worked in one period is a hypothesis about the next.

| Failure | What it looks like |
| --- | --- |
| **Spurious correlation** | A high fit between two series with no candidate mechanism, usually found by searching many pairs. |
| **Common driver** | Both series respond to the same third factor; the relation is real and uninformative. |
| **Non-stationarity and regime shift** | The relation holds in the sample and breaks at the boundary the sample did not include. |
| **Indicator drift** | The index is rebased, the methodology changes, the series is redefined. |
| **Reflexivity and crowding** | The relation is acted on until the action changes the relation. |
| **Stale or revised records** | The indicator lags or is restated, and the reading is made on the wrong vintage. |
| **Selection and look-ahead** | The indicator is chosen after the outcome is known, or uses a vintage not available at the time. |

## Read In

- [Relational Observation in finance](/view.html?p=notes/technica/finance/observation/relational-observation.md) — risk appetite, liquidity, stress and expectations read through spreads, prices and flows.
- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the practice this technique belongs to.
- [Inference](/view.html?p=notes/epistemica/inference/inference.md) — the estimation the reading feeds.
- [Causality](/view.html?p=notes/epistemica/causality/causality.md) — the intervention that upgrades a relation into a mechanism.
- [State Estimation](/view.html?p=notes/epistemica/inference/state-estimation.md) — the same problem in filtering: an unobserved state inferred from noisy observations.

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md) (schema owner)
- [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — scales, admissible transformations and what a valid indicator requires.
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — identifiability, observational equivalence and equifinality.
- [Correlational Study](/view.html?p=notes/epistemica/causality/correlational-study.md) — the design that states what a correlation alone licenses.
- Bhaskar, R. (1975). *A Realist Theory of Science*. Leeds Books.
- Bunge, M. (1979). *Causality and Modern Science* (3rd ed.). Dover.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly Harmless Econometrics: An Empiricist's Companion*. Princeton University Press.
