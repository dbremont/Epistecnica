---
tags: [note, technica, finance, quantitative-finance, observation, relational]
---

# Relational Observation

> **Relational observation** establishes a fact about a phenomenon from its relations with other observable phenomena rather than from a direct measurement of the phenomenon itself. What cannot be registered directly is read through what co-moves with it, bounds it, or is structurally connected to it: risk appetite through the VIX and credit spreads, liquidity through repo and cross-currency basis, stress through the correlation structure, private-asset value through comparables and marks.

> The general account of the technique is [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md). It is a technique of the [observation shelf](/view.html?p=notes/technica/finance/observation/readme.md), not a model of the relation. The relation it observes is a *reading*; the model that explains the relation belongs to [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md), the estimation to [Inference](/view.html?p=notes/epistemica/inference/inference.md), and the mechanism to the [causality scope](/view.html?p=notes/epistemica/causality/causality.md).

## What It Is

> A quantity that cannot be measured directly is replaced by a bundle of observables whose relation to it is known, argued, or assumed. The technique is the disciplined construction and use of that relation.

| | Direct observation | Relational observation |
| --- | --- | --- |
| **Object** | The phenomenon itself | The phenomenon's relations with other observables |
| **Instrument** | A sensor, a tape, a filing | A set of indicators and the relation among them |
| **Warrant** | The instrument registers the quantity | The indicators track the construct under stated conditions |
| **Typical failure** | Instrument error, resolution | Spurious relation, confounding, regime change |

> The chain is short and each link has to be argued: **construct** (what cannot be seen) → **indicator** (what can) → **relation** (why the indicator tracks the construct) → **inference** (what the reading licenses). A link that is assumed rather than argued is where the failure will be.

## Why Finance Needs It

> The quantities the field cares about most are the least directly measurable. None of the following has a tape of its own:

- **Risk appetite** — a disposition, not a price.
- **Liquidity** — a capacity to trade, observable only in spreads, depth and funding.
- **Stress** — a condition of the system, visible in correlations and spreads.
- **Expectations** — forward-looking beliefs, visible in prices and surveys.
- **Positioning** — who holds what, visible in filings, open interest and flows.
- **Private-asset value** — a mark, not a trade.
- **Counterparty exposure** — a network relation, visible in links and spreads.

## The Relation Families

| Construct | Read through | What the relation can miss |
| --- | --- | --- |
| **Risk appetite** | VIX, credit spreads, funding spreads, option skew | A volatility regime that moves the indicator without moving the disposition |
| **Liquidity** | Repo and GC spreads, cross-currency basis, central-bank balance sheet, dealer inventories | Liquidity that is ample in calm markets and gone in stress — the relation is regime-dependent |
| **Credit stress** | CDS and high-yield spreads, default rates, issuance | Spreads that widen on risk-free rates rather than on credit |
| **Expectations** | Forward rates, breakevens, P/E, analyst revisions, surveys | Expectations embedded in a price that also carries a risk premium |
| **Positioning** | Open interest, 13F filings, fund flows, order imbalance | Crowding that is invisible until it unwinds |
| **Private-asset value** | Comparables, appraisal marks, transaction prices | Stale marks that lag the market and smooth the reported volatility |
| **Counterparty exposure** | Network links, CDS, funding dependence | Exposures that exist off the observed network |
| **Macro regime** | Term spread, credit spread, growth and inflation nowcasts | A regime that changes before the indicator does |

## The Epistemic Ground

> The technique rests on two distinct grounds, and they are often conflated. **Relational grounding** investigates the structure of relations — what is connected to what, and how strongly. **Inferential grounding** uses an observable to reach an unobservable — the indicator measures a construct. A discipline can study relations without measuring anything indirectly, and can measure indirectly without studying the relation structure.

> The readings form a ladder, and each rung constrains but does not replace the one below:

| Operation | What it establishes |
| --- | --- |
| **Observation** | The two series co-move; the correlation is registered. |
| **Relational inference** | The phenomenon's behaviour is associated with the other series. |
| **Causal investigation** | A mechanism transmits the effect, and it survives intervention. |
| **Ontological interpretation** | An account of what the phenomenon is, within the system it belongs to. |

> The worked case: an asset appreciates when global liquidity expands. The co-movement is the observation; the association with monetary conditions is the relational inference; the transmission channel is the causal claim; the account of the asset as a financial asset within a monetary system is the ontological reading. They are different levels of knowledge, not interchangeable explanations.

> **The underdetermination.** Every relational reading is an inference from the observable to the unobservable, and it is underdetermined without assumptions. Different mechanisms can produce the same manifestations — observational equivalence — and different structures can fit the same relations; the general form of the problem is in [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md), and the correlational design that states what a relation alone can license is [Correlational Study](/view.html?p=notes/epistemica/causality/correlational-study.md).

## Doing It Well

> The technique is ordinary; doing it defensibly is not. Six steps, in order:

1. **Name the construct.** Say precisely what cannot be observed and what would count as a change in it.
2. **Choose indicators with a mechanism story.** A relation with no candidate channel is a coincidence waiting to be reported.
3. **Test the relation across regimes.** A relation that holds only in calm markets is a regime indicator, not a measure.
4. **Control for the common driver.** Two series that both respond to global liquidity are not evidence about each other.
5. **Record the chain.** Source, window, transform and vintage belong with the reading — the provenance rule of the [observation readme](/view.html?p=notes/technica/finance/observation/readme.md#sec-the-representation-is-the-model-s-premise).
6. **Re-validate.** Relations decay; an indicator that worked in one decade is a hypothesis about the next.

| Failure | What it looks like |
| --- | --- |
| **Spurious correlation** | A high R² between two series with no candidate mechanism, usually found by searching many pairs. |
| **Common driver** | Both series respond to the same third factor; the relation is real and uninformative. |
| **Non-stationarity and regime shift** | The relation holds in the sample and breaks at the boundary the sample did not include. |
| **Indicator drift** | The index is rebased, the methodology changes, the vendor redefines the series. |
| **Reflexivity and crowding** | The relation is traded until the trade itself changes the relation. |
| **Stale marks** | Appraisal values lag the market and understate the true dispersion. |
| **Selection and look-ahead** | The indicator is chosen after the outcome is known, or uses a vintage not available at the time. |

## Boundary

> **Measurement is not here.** A directly measurable quantity is observed with an instrument and its scales are the subject of [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md); relational observation is what remains when there is no such instrument.

> **The inference is not here.** Estimating the relation, testing it and forecasting with it belong to [Inference](/view.html?p=notes/epistemica/inference/inference.md); this note only establishes what is read.

> **The mechanism is not here.** A causal claim needs an intervention or an identification strategy, and that is the [causality scope](/view.html?p=notes/epistemica/causality/causality.md).

> **The phenomenon is not here.** What the market *is* — its space, actors, mechanisms and regularities — is read on the [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) shelf; this note is about how it is observed.

## References

- [Observation](/view.html?p=notes/technica/finance/observation/readme.md) — the shelf this technique belongs to, and the derived-measurement rule.
- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — the practice note and its observation/derived-measurement rule.
- [Measurement Theory](/view.html?p=notes/epistemica/observation/measurement-theory.md) — what makes an indicator a valid measurement of a construct.
- [Inference](/view.html?p=notes/epistemica/inference/inference.md) — the estimation the relation feeds.
- [Causality](/view.html?p=notes/epistemica/causality/causality.md) and [Correlational Study](/view.html?p=notes/epistemica/causality/correlational-study.md) — what a relation alone can and cannot license.
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — identifiability, observational equivalence and equifinality.
- [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) — the market as the phenomenon observed.
- Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.
- Pearl, J. (2009). *Causality: Models, reasoning, and inference* (2nd ed.). Cambridge University Press.
- Bhaskar, R. (1975). *A realist theory of science*. Leeds Books.
