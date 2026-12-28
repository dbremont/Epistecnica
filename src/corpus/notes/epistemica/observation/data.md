---
tags: [note, observation, data]
---

# Data

> **Data** is a given — *datum* — that narrows a range of possibilities. A price, a filing, a trace or a count becomes data in this sense only when it rules something out: before it, several states were possible; after it, fewer are.

> An observation is what the instrument registers, and a derived measurement is what is computed from observations. Data is either of those taken as a given for inquiry. The difference is not in the storage format but in the use: a record that excludes no alternative relative to the question may be stored, but it does not yet inform.

> Data enables uncertainty reduction by establishing relationships between observations and the past, present, or future states of ontic elements involved in the continuous unfolding of reality.

> How this data co-rrelates (relates) with the future; past or present? How to 'extract' this relations?

> Note: Representation it itself a consequence of uncertanity reduction.

> So ask yourself; which knid of data do i need to say something about this aspects of the future?

## Datum

> A datum reduces uncertainty because it separates possibilities. The reduction need not be a probability: it can remove a state from consideration, order the remaining states, or change their relative likelihood. What counts as data is therefore relative to a space of alternatives and to a question. The same record can be informative for one question and silent for another.

> The alternatives can concern the **present** — what is happening; the **past** — what happened; or the **future** — what is likely to happen. The horizons are not separate kinds of data. They are three directions in which a given can constrain what remains open.

## Data Primacy

> **Data primacy** is the discipline of starting from what the data can distinguish rather than from the conclusion one hopes to reach. It runs in two directions. Given a candidate thread of dynamics — momentum, mean reversion, a cycle, a regime change — ask what data would be needed to make it discernible. Given a dataset, ask what is the most that can be extracted from it: which questions it can answer, which it cannot, and at what fidelity and precision.

> The two directions are one test. A question that outruns the distinctions the data records cannot be answered by the data; it can only be answered by assumptions added to it. A model may infer an unrecorded state, but only under assumptions that identify it, and those assumptions must be declared. This is the sense in which data is primary: not that the data interprets itself, but that no interpretation can recover a distinction the data never carried. The [modelling note](/view.html?p=notes/epistemica/meta/theory/modelling.md) states the identifiability limit in its general form.

> Much of applied quantitative work is the search for data that raises the fidelity and precision of an answer to a question already posed. That is a consequence of data primacy, not its definition. The principle is general: it governs any inquiry that claims to learn from records, whether the records are prices, experiments, filings or archives.

## The Yield of a Dataset

> The **semantic yield** of a dataset for a question is the set of distinctions it can support about that question. It is not a single number, and it is not the size of the dataset. It is bounded by what was recorded, at what resolution, under which definitions and over which period. More data of the same kind can improve precision; it does not necessarily add a new distinction. A different kind of record can add one.

> Fidelity and precision are different improvements. Fidelity is whether the record tracks the construct the question is about; precision is how finely and reliably it resolves it. The [measurement note](/view.html?p=notes/epistemica/observation/measurement.md) and [measurement theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) own the scale and the bridge from observable to construct; [validation](/view.html?p=notes/epistemica/validation/validation.md) owns whether a reading holds. Data primacy asks what the dataset can support before either is claimed.

> This changes how a negative result is stated. One cannot say *mean reversion cannot be predicted* from the fact that one dataset did not establish it. The defensible claim is relative: **mean reversion is not reliably inferable from this dataset, for this horizon, under these assumptions.** A longer history, volume and order-book data, positioning, fundamentals or a regime indicator may change what can be inferred. The limit belongs to the data and the question, not to the phenomenon in the abstract.

> Derived measurements inherit the limits of their sources and add their own. A return, a volatility, an index or a ratio is computed from observations by a recorded chain of operations; the chain is part of the datum because without it the quantity cannot be reproduced or validated. The [derived-measurement rule](/view.html?p=notes/epistemica/observation/readme.md#sec-observation-and-derived-measurement) carries that requirement.

## Past, Present, Future

| Horizon | Question | What a datum can reduce |
| --- | --- | --- |
| **Past** | What happened? | Which path was taken, which event occurred, what was recorded at the time. |
| **Present** | What is happening? | Which state or condition now holds, as far as the record reaches. |
| **Future** | What is likely to happen? | Which outcomes remain possible and how their likelihood is constrained by what is known. |

> **Price data alone** makes the three directions concrete. A price series records transactions: present and past price levels, the path taken, realised volatility, drawdowns and the distribution of past returns. It can reduce uncertainty about the price process itself. It does not, by itself, say why prices moved, who traded, what positions are held, what the order book contains, or what the fundamentals are — those require other records. For the future, price data alone can support claims about the conditional distribution of price changes only where a regularity is stable enough to survive out of sample. It may be consistent with mean reversion, trend, regime shifts or several mechanisms at once, so it cannot by itself reliably identify which one is at work. That is a limit of this dataset, not a proof that no such dynamic exists or that a richer dataset could not reveal it.

## The Competitive Caveat

> Data has an epistemic yield and a strategic value, and the two are not the same. In a competitive setting the value of a dataset is relative: if the same records are available to everyone and the inference is widely acted on, the informational advantage is competed away. The datum remains true and informative, but its **edge** disappears. The question *what can this data tell me?* is therefore distinct from *what does this data tell me that others do not already know or have not priced?*

> This is a property of the setting in which the data is used, not of the datum itself. It explains why the search for better datasets is central to [quantitative trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) and to the catalogue of [alpha sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md), but it does not make data primacy a finance-specific doctrine. A public dataset can have high epistemic yield and no edge; a proprietary one can be valuable precisely because others cannot make the same distinctions. Competition changes the strategic value of data; it does not change what the data can support.

## Boundary

> Data primacy belongs to the observation shelf. It asks what a dataset can distinguish; estimation, modelling and testing over those distinctions belong to the [inference shelf](/view.html?p=notes/epistemica/inference/inference.md), and whether a claim holds belongs to [validation](/view.html?p=notes/epistemica/validation/validation.md).

> It is not data worship. Data is collected under a design, measured on a scale and carried with provenance; records are selected and transformed, not found raw. The [observation practice](/view.html?p=notes/epistemica/observation/readme.md) owns those steps, and the [dataset shelf](/view.html?p=notes/epistemica/observation/dataset/readme.md) owns the sources. Data primacy adds one insistence: begin from what the data can distinguish, state the claims that distinction supports, and name the assumptions that carry any claim beyond it.

## References

- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the practice and the derived-measurement rule.
- [Dataset — Sources & Records](/view.html?p=notes/epistemica/observation/dataset/readme.md) — the sources and the record types data is drawn from.
- [Measurement](/view.html?p=notes/epistemica/observation/measurement.md) and [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — scales and what a value licenses.
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — identifiability and observational equivalence.
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — whether a reading holds.
- [Data](/view.html?p=notes/epistemica/inference/data.md) — the inference-shelf entry.
- [Exploratory Data Analysis](/view.html?p=notes/epistemica/inference/exploratory-data-analysis-eda.md) — inspecting a dataset's structure before modelling.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) and [Alpha Sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md) — the competitive setting of data-driven markets.
- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md) (schema owner)
- Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
