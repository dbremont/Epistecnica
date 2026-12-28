---
tags: [note, observation, catalog]
order: 0
---

# Observation & Data Representation

> **Observation & Data Representation** is the practice that turns a state of the world into data a model can use. It determines, in order: what to observe, what to collect, how to measure, how to transform, and how to represent.

> The shelf is the entry point to the material side of inquiry: the routines that make a system yield observations, the catalogue of the techniques and instruments that do it, the dated cases it has been done in, the sources the observations are drawn from, and the forms the observations are carried in. It is the counterpart of the [inference shelf](/view.html?p=notes/epistemica/inference/inference.md), which reasons from the data once it exists.

## The Practice

> The practice is the systematic determination of five things. The order matters: each determination is made on the output of the one before it, and a mistake made early cannot be repaired downstream.

| Question | Decides | Lives in |
| --- | --- | --- |
| **What to observe** | The variables, phenomena, events and quantities the inquiry attends to — and the ones it deliberately ignores. | [Experimental Design](/view.html?p=notes/epistemica/observation/experimental-design.md) for the allocation of conditions; [Measurement](/view.html?p=notes/epistemica/observation/measurement.md) for the variables and their scales; [Quantification](/view.html?p=notes/epistemica/quantification/quantification.md) for the quantitative class. |
| **What to collect** | The raw observations and the source data the inquiry stands on: recorded values, fields, traces, filings, patents. | [Sources](/view.html?p=notes/epistemica/observation/dataset/readme.md) and the [records](/corpus/notes/epistemica/observation/dataset/patent.md) under `dataset/`; the record types in the [Observation Domain Map](/corpus/notes/epistemica/observation/organon.html). |
| **How to measure** | The measurement procedure, its scale, its unit and its uncertainty — what the instrument does to the system and what the number means. | [Measurement](/view.html?p=notes/epistemica/observation/measurement.md), [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md), [System of Units](/view.html?p=notes/epistemica/observation/isu.md), [Measurement Units](/view.html?p=notes/nature/measurement-units.md), [Metrology](/view.html?p=notes/technica/general/metrology.md); the instruments and standards in the [Observation Domain Map](/corpus/notes/epistemica/observation/organon.html). |
| **How to transform** | The calculations, derivations and aggregations that turn observations into the quantity the model needs. | This note, below — and the canonical case is the log return. |
| **How to represent** | The form the data is carried in: table, time series, distribution, indicator, matrix, text. | This note, below — and the forms themselves in the [inference shelf](/view.html?p=notes/epistemica/inference/inference.md) and the [Signal](/view.html?p=notes/epistemica/signal/signal-processing.md) tools beside it. |

> The measurement apparatus these determinations rely on sits on this shelf — the scales, units and their system — with [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) as the formal warrant behind every scale it licenses and the [Quantification shelf](/explorer.html?dir=notes/epistemica/quantification) covering the classes of measurement.

> Two components organise the practice: **Observation Design** for the first three questions, **Data Representation** for the last two.

| Component | Scope |
| --- | --- |
| **Observation Design** | Selection and specification of what is observed and collected, and the measurement that fixes it. |
| **Data Representation** | Transformation and representation of observations into usable analytical forms. |

## Observation Design

> **Observation design** decides the object of the inquiry before any data exists: which variables are read, which population they are read from, which events are counted, which quantities are held fixed and which are allowed to vary. It is the side of the practice where a well-posed question is turned into a collectable one.

> The design of conditions belongs to [Experimental Design](/view.html?p=notes/epistemica/observation/experimental-design.md): which condition is applied to which unit, in what order, how many times. The routine that makes a condition hold once it has been placed belongs to the [Experimental Method](/view.html?p=notes/epistemica/observation/experimental-method.md) scope. What the design does *not* decide — and what this component holds — is the variable list, the scale, the unit, the sampling frame and the source.

> Collection is not selection. A source that is easy to collect from (the filing, the API, the notebook already on disk) is not thereby the source that answers the question; the shelf keeps the sources under `dataset/` precisely so that the choice is recorded and can be argued with.

## Data Representation

> **Data representation** turns what was registered into what the model consumes. It has two halves: the **transformation**, which computes a new quantity from the observations, and the **form**, which fixes how that quantity is carried. What a datum is, and what a dataset can distinguish for a question, is the subject of [Data](/view.html?p=notes/epistemica/observation/data.md).

> The transformations are ordinary and consequential: a difference (change over a period), a ratio (price to earnings, signal to noise), a deflation (nominal to real), a standardisation (a z-score, a min–max), an aggregation (a sum, a mean, an index), a re-expression (a logarithm). The forms are equally ordinary: a table, a time series, a distribution, an indicator, a matrix, a text corpus. The [inference shelf](/view.html?p=notes/epistemica/inference/inference.md) owns what is done with them — estimation, modelling, testing; smoothing the series into an estimate of the underlying signal is one of those estimation steps, in [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md). [Validation](/view.html?p=notes/epistemica/validation/validation.md) owns whether what is done holds. Representation owns the step before both: the choice that decides what any later inference is even able to say.

### Observation and Derived Measurement

> **An observation is what the instrument registers. Everything computed from observations is a derived measurement.**

> A price is an observation: the market registered it, the tape recorded it. A **log return** is not an observation. It is a derived measurement, computed from two prices as $\ln(P_t / P_{t-1})$, and it exists because the model needs a quantity with properties the prices do not have: additivity over time (the log return over a week is the sum of the daily log returns) and a scale that does not drift with the price level. The simple return is the same computation without the logarithm; the difference between a price series, a simple-return series and a log-return series is a difference in what the series is, not in how it is plotted.

> The distinction has consequences the representation has to carry:

- **Inherited and added error.** A derived measurement inherits every error of its sources and adds its own — a ratio of two noisy quantities is noisier than either, and an aggregate can hide the dispersion it was built to summarise.
- **Properties of the transformation, not of the world.** Stationarity, symmetry, the shape of the distribution, the meaning of a zero — all belong to the chain of operations, not to the phenomenon. A log return is undefined when a price is zero and undefined when it is negative; the phenomenon is neither.
- **Provenance is part of the datum.** A derived measurement without its chain — source, operation, parameters, window — is not reproducible, and a series that cannot be reproduced cannot be validated. The chain is short enough to record in a column name or a codebook, and it must be recorded there.
- **The choice is made for a purpose.** The transformation is selected because a model needs it: log returns for additivity and stationarity, deflation to compare across time, standardisation to compare across units. That purpose is a modelling purpose, which is why the transformation lives on this shelf and the model lives on the next one.

> The measurement-theoretic reading of the same boundary is in [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md); the ratio as a scale transformation is in [Ratio](/view.html?p=notes/epistemica/mathematical/number/ratio.md).

## Boundary

> **Inference.** This shelf produces and represents the data; the [inference shelf](/view.html?p=notes/epistemica/inference/inference.md) estimates, models and tests with it. A note that fits a model belongs there; a note that defines a variable, collects it, measures it, derives a quantity or fixes a form belongs here.

> **Quantification.** The scales, units, measurement theory and the system of units are owned by this shelf; the classes of measurement — categorization, ordering and quantification — belong to the [Quantification shelf](/explorer.html?dir=notes/epistemica/quantification), whose master is [quantification](/view.html?p=notes/epistemica/quantification/quantification.md).

> **Technica.** The same routine read as a way of producing an effect rather than of learning one is a technica **Technique**, not a second epistemica note. [Optogenetics](/view.html?p=notes/epistemica/observation/technique/optogenetics.md) is the clean case: a biotechnical technique there, an epistemic method here.

> **Social observation.** The [social observation shelf](/view.html?p=notes/social/observation/readme.md) uses the word for a different thing — the states and conditions a social system *is* at a moment. It is not this shelf.

## The Shelf

| Member | What it carries |
| --- | --- |
| `technique/` | The concrete techniques of the practice, one note per technique — [Optogenetics](/view.html?p=notes/epistemica/observation/technique/optogenetics.md) first. The method *families* they belong to are in the [Experimental Method](/view.html?p=notes/epistemica/observation/experimental-method.md) scope. |
| [Experimental Method](/view.html?p=notes/epistemica/observation/experimental-method.md) | The catalogue of routines by which a system is made to yield observations, filed by what the routine does to the system — perturbation, stimulation, ablation, recording, imaging, preparation. |
| [Experimental Design](/view.html?p=notes/epistemica/observation/experimental-design.md) | The allocation of conditions: which condition goes to which unit, in what order, how many times. |
| [Measurement](/view.html?p=notes/epistemica/observation/measurement.md) | The genus of assigning a value to an observable under a declared scale — categorization, ordering and quantification as its classes. |
| [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) | The representational account of measurement: empirical and numerical relational structures and the admissible transformations between them. |
| [Measurement System](/view.html?p=notes/epistemica/observation/system.md) | The constellation of units, standards and rules that makes a measurement reproducible, and the space of systems. |
| [International System of Units](/view.html?p=notes/epistemica/observation/isu.md) | SI: its base quantities, derived units, prefixes, the 2019 revision and what it does not cover. |
| [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md) | The technique that reads a construct with no instrument of its own through its relations with observable phenomena, the four grounds of scientific knowledge and the assumptions that make the reading valid. |
| [Indicator](/view.html?p=notes/epistemica/observation/indicator.md) | The representational scheme that binds an observable to a construct by a declared bridge claim — its validity scope, composite form, and misreadings. |
| [Index](/view.html?p=notes/epistemica/observation/index.md) | The constructed numerical representation of relative magnitude against a reference or through aggregation, and its distinction from measurement, metric, indicator and statistic. |
| [Observation Domain Map](/corpus/notes/epistemica/observation/organon.html) | The observation-technology catalogue — techniques, instruments, sensors, standards, records, theories, designs, activities and methods — with the store in `organon.json` behind it. |
| `experiment/` | The dated cases: the runs the routines recur across, from the double slit to the marshmallow test. |
| `dataset/` | The sources: the [dataset shelf](/view.html?p=notes/epistemica/observation/dataset/readme.md), [patent data](/view.html?p=notes/epistemica/observation/dataset/patent.md), [EDGAR database](/view.html?p=notes/epistemica/observation/dataset/edgar-database.md) and the [nomenclature](/view.html?p=notes/epistemica/observation/dataset/nomenclature.md) the records are filed under. |
| [Data](/view.html?p=notes/epistemica/observation/data.md) | What a datum is, what a dataset can distinguish, the three time horizons, and the competitive caveat. |
| [Data-Based Modeling (DBM)](/view.html?p=notes/epistemica/observation/data-based-modeling-dbm.md) | A stub: the modelling reading of data-driven practice, to be developed or moved to the inference shelf. |

## QA

### How can a scientific discipline establish knowledge about a phenomenon?

> How can a scientific discipline establish knowledge about a phenomenon? Must it investigate the phenomenon through its constitutive nature and intrinsic mechanisms, or can it also establish knowledge indirectly through its observable manifestations, statistical correlations, and structural relationships with other phenomena? What are the distinct epistemological grounds of these approaches, and how can they be systematically classified?

> Both routes are legitimate, and they are not alternatives at the same level: one answers *what the phenomenon is*, the other *how it is known*. A discipline's reach is set by what its instruments can register and what its designs can vary — which is why every indirect route is an inference from the observable to the unobservable, and is only as good as its assumptions.

**Scientific grounding** is the establishment of knowledge about a phenomenon through its constitution, its relations, the mechanisms that produce it, and its observable manifestations. Four grounds are distinguished; the first two differ in *what is investigated*, the last two in *how knowledge is obtained*.

| Ground | Object of investigation | Method | Warrant | What it cannot establish alone |
| --- | --- | --- | --- | --- |
| **Ontological grounding** | The constitutive nature: the entities, parts, properties and conditions that make the phenomenon what it is. | Ontological and mechanistic analysis; decomposition; first principles. | The phenomenon is specified by its constitution; its parts and conditions are identified. | Whether that constitution produces the observed behaviour. |
| **Relational grounding** | The phenomenon's structure of relationships with other phenomena. | Correlational and structural analysis; network analysis; structural equation modelling. | The relations are stable, and the embedding constrains the phenomenon. | Whether a relation is causal, and whether it is a feature of the world or of the sample. |
| **Causal grounding** | The mechanisms that produce the observed outcome. | Intervention, experiment, causal inference. | The effect survives intervention and the mechanism is named. | The full constitution of the phenomenon; a mechanism may have other realizations. |
| **Inferential grounding** | An unobservable property inferred through observable manifestations. | Indirect measurement; indicators; abductive inference. | The indicator tracks the construct under stated conditions. | Direct access; the inference is only as valid as the indicator's validity. |

**Relational is not inferential.** Relational grounding investigates *what* is related; inferential grounding describes *how* knowledge is obtained through something other than direct observation. A discipline can measure a construct through an indicator without studying its relations, and study relations without measuring anything indirectly.

**The traditions behind the grounds.** Structural realism (knowledge of the relational structure of reality even where the intrinsic nature of the entities is unknown), systems science (interaction, dependence and system behaviour), econometrics (statistical relations among variables), causal inference (effects rather than correlations), abductive inference (the most plausible explanation from the evidence), indirect measurement (a construct reached through observable indicators), phenomenological analysis (how a phenomenon manifests and is experienced).

**The levels of knowledge.** A worked case — an asset appreciates when global liquidity expands:

| Operation | What it establishes |
| --- | --- |
| **Observation** | The asset and liquidity co-move; the correlation is registered. |
| **Relational inference** | The asset's behaviour is associated with monetary conditions. |
| **Causal investigation** | Monetary expansion affects it through identifiable transmission channels. |
| **Ontological interpretation** | An account of the asset's nature as a financial asset within a monetary system. |

These are different levels of knowledge, not interchangeable explanations. The lower levels constrain the higher, and none substitutes for another: a correlation does not name a mechanism, and a mechanism does not by itself fix the constitution.

**The limit.** Every indirect ground is an inference from the observable to the unobservable, and it is underdetermined without assumptions: different mechanisms can produce the same manifestations — observational equivalence — and different structures can fit the same relations. The [modelling note](/view.html?p=notes/epistemica/meta/theory/modelling.md) states the identifiability problem in its general form; the [causality scope](/view.html?p=notes/epistemica/causality/causality.md) states the intervention that licenses the causal ground; [measurement theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) states what a valid indicator requires.

> The classification is a proposed organising taxonomy — the four grounds are useful distinctions, not an established universal classification of the sciences. Its value is that it separates *what is investigated* (constitution, relations, mechanisms) from *how knowledge is established* (direct access, indirect inference), a distinction the phrase "understanding a phenomenon" usually conflates.

> The technique these grounds name is the subject of [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md): the construct-indicator-relation chain, the procedure and the failure modes that keep a relational reading from being a coincidence.

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md) (schema owner)
- [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — the scales and the admissible transformations this practice relies on.
- [Inference](/view.html?p=notes/epistemica/inference/inference.md) — the shelf that models the represented data.
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — whether the represented data and the inference drawn from it hold.
- [Signal Processing](/view.html?p=notes/epistemica/signal/signal-processing.md) — the tools for the sampled signal the observations are carried as.
- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
- Cleveland, W. S. (1993). *Visualizing Data*. Hobart Press.
- Hand, D. J. (2008). *Statistics: A Very Short Introduction*. Oxford University Press.
- Bhaskar, R. (1975). *A Realist Theory of Science*. Leeds Books.
- Bunge, M. (1979). *Causality and Modern Science* (3rd ed.). Dover.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
