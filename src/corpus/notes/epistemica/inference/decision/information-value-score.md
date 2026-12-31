---
tags: [note, information, decision-making, evaluation, method]
decomposition: BEGIN
  ### What is this epistemic instance?

  > The **Information Value Score** is a **scoring instrument** for the appraisal of information artifacts. It takes an artifact, a reader, and a purpose, and returns a score in $[0, 100]$ together with the evidence that produced it.

  The instrument has three constituents:

  1. **The artifact appraised** — a bounded, published information object: a news item, a commentary, a report, a press release, a thread. An artifact is not a claim; it is a carrier of claims, frames, and provenance.
  2. **The evaluation dimensions** — the properties on which the judgment turns: who produced it, what supports it, how much it updates, whether it bears on a decision, whether it holds together, whether it is confirmed independently, whether it is current, whether it is framed to manipulate, and what it costs to consume.
  3. **The aggregation scheme** — the scale, weights, gate, and bands that turn dimension scores into a single score and a verdict.

  Formally, with dimension scores $s_i \in [0,5]$, weights $w_i$ summing to one, a credibility composite $\hat C \in [0,1]$, and a normalized consumption cost $\hat K \in [0,1]$:

  $$S = 100 \cdot \frac{\sum_i w_i s_i}{5}, \qquad \mathrm{IVS} = \frac{\min\left(S,\; 100\,\hat C\right)}{1 + \tfrac12 \hat K}.$$

  $S$ is the **promise** of the artifact; $\hat C$ is its **credibility ceiling**; the denominator is the **attention cost**. The score is never a property of the artifact alone — it is relative to a reader and a purpose, and two readers with different decisions may legitimately score the same item differently.

  ### What epistemic element type does this epistemic instance belong to?

  > The primary type is **`Epistemic Evaluation`** — a structured, criterion-based judgment of an epistemic artifact. The IVS *is* an evaluation of an artifact's value, carried out against declared criteria and standards.

  Two secondary readings are kept as prose, not as additional trees:

  - **`Epistemic Tool`** — the instrument is an implement that extends what a reader can judge at a glance.
  - **`Epistemic Method`** — the scoring procedure is a reproducible routine that a competent reader can be taught and can apply to new artifacts.

  The decomposition below reads the primary type, because the criteria, standards, constraints, validations, and errors are what an evaluation *has*.

  ### Is the type of this `epistemic element instance` ambiguous?

  No at the root: the IVS is an evaluation, and its neighbours are distinct:

  - **Shannon information** measures the quantity of uncertainty removed and is deliberately meaning-free; the IVS measures *value*, which is not a function of surprisal alone.
  - **Fisher information** measures how much a sample tells about a parameter; the IVS appraises a published artifact, not an experimental design.
  - **Expected value of sample information (EVSI)** is the decision-theoretic gold standard; the IVS is a practical proxy computed from observable artifact properties rather than a full posterior.
  - **Credibility ratings and fact-check scales** judge the truth or sourcing of specific claims; the IVS judges the *value of consuming the artifact*, which includes relevance, novelty, cost, and framing.
  - **Peer-review and journal scores** rate scientific contribution inside a venue; the IVS is reader- and decision-relative and works on news and commentary.

  The ambiguity that does bite is the **purpose**: the same artifact can be a 20 for a reader deciding nothing and a 78 for a reader deciding a purchase. The score is therefore only meaningful with a declared reader and purpose, and the note requires both.

  ### What is the recursive instance decomposition of this epistemic instance?

  > Boundary: this table decomposes one evaluation instance — the scoring of an information artifact — into the criteria it applies, the standards that turn a score into a verdict, the constraints on what it can establish, the checks that test the instrument, the errors it is prone to, and the representation of the score itself.
  >
  > Stopping rule: a row is terminal when it names a concrete criterion, standard, constraint, check, error, or representational constituent.
  >
  > Identity: Instance Tree Path holds instances only — never epistemic element types; every path in this table is unique.
  >
  > Typing: the decomposition is inquiry-relative; the root type is `Epistemic Evaluation`, and the score's representation is an `Epistemic Representation` carried inside it.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Epistemic Evaluation` → Information Value Evaluation | The scoring instrument: a criterion-based judgment of an information artifact's value to a declared reader and purpose. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` | Grouping: the dimensions the score turns on. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Source Credibility | The standing, incentives, and traceability of the source that produced the artifact. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Evidential Support | How tightly the claims are tied to verifiable evidence rather than assertion. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Information Content | How much the artifact updates a prior — novelty, surprise, and non-redundancy. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Decision Relevance | The artifact's bearing on a stated decision, belief, or action. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Argument Coherence | The internal logical integrity of the claims and the support offered for them. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Corroboration Independence | Whether independent sources confirm the claim, rather than re-reporting one origin. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Temporal Salience | Whether the artifact still bears on the present — its half-life relative to the purpose. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Framing Integrity | Freedom from manipulation, sensationalism, and selective emphasis. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Criterion` → Consumption Cost | The attention, time, and access the artifact demands of the reader. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Standard` | Grouping: the thresholds that turn a score into a verdict. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Standard` → Noise Threshold | The band at which the artifact does not repay the attention it costs. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Standard` → Signal Threshold | The band at which the artifact is worth a skim but not a commitment. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Standard` → Insight Threshold | The band at which the artifact is worth reading, noting, and citing. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Standard` → Decision-Grade Threshold | The band at which the artifact can ground an action, subject to verification. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Constraint` | Grouping: limits on what the score can establish. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Constraint` → Attention Budget | The reader's finite capacity to consume, which the score is meant to allocate. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Constraint` → Access Constraint | Paywalls, language, and secrecy bound the evidence available to the scorer. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Constraint` → Scoring Time | The minutes a fair score may take; beyond it the instrument defeats its purpose. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Validation` | Grouping: the checks that test the instrument. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Validation` → Criterion Validity Check | Do the dimensions measure value rather than adjacent constructs such as agreeableness or production polish? |
  | `Epistemic Evaluation` → Information Value Evaluation → `Validation` → Inter-Rater Reliability Check | Do independent scorers reach comparable scores on the same artifact? |
  | `Epistemic Evaluation` → Information Value Evaluation → `Validation` → Calibration Check | Do the bands predict what readers actually do with the artifact? |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Error` | Grouping: the recurrent ways the score fails. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Error` → False Precision | Treating a coarse judgment as an exact measurement. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Error` → Score Gaming | Optimizing artifacts for the rubric instead of for the reader. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Error` → Access Bias | Scoring only the sources the scorer can reach. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Error` → Novelty-Credibility Failure | Rewarding surprise while ignoring weak sourcing. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` | Grouping: how the score and its aggregation are written. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` | Grouping: the notation of the instrument. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` → Score Scale | The anchored 0–5 scale on which each dimension is scored. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` → `Constitutive Substrate` | Grouping: the structure that constitutes the score. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` → `Constitutive Substrate` → Weight Vector | The declared weights over the dimensions. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` → `Constitutive Substrate` → Credibility Ceiling | The gate that caps the score at the credibility composite. |
  | `Epistemic Evaluation` → Information Value Evaluation → `Epistemic Representation` → `Representational System` → `Constitutive Substrate` → Aggregation Rule | The arithmetic that combines the dimension scores into one number. |

  ### What is a critical conceptual evaluation of this `epistemic element instance`?

  > **Verdicts.** The IVS is conceptually identifiable and operationally usable, but it is a **composite indicator**, not a measurement of a natural quantity; its determinacy and its validity are *purpose-relative* and its misuse resistance is **moderate**. It should be read as an ordinal aid to attention allocation, never as a cardinal truth score.

  The concept being evaluated is *information value as scored for a reader and a purpose*, under the precising definition above. The criteria follow the [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | Strong | The IVS is distinguished from Shannon information, Fisher information, EVSI, fact-check scales, and peer-review scores. |
  | Definitional Clarity | Moderate | The dimensions are named and anchored, but "value" requires the declared reader and purpose to be well defined. |
  | Conceptual Determinacy | Moderate | Each 0–5 anchor gives a boundary rule, yet borderline artifacts still need scorer judgment. |
  | Internal Consistency | Strong | The gate and the additive score are compatible; the gate only caps, it never raises. |
  | Representational Adequacy | Moderate | A scalar compresses a multi-dimensional judgment; the score must travel with its dimension vector and rationale. |
  | Purpose Adequacy | Strong | The instrument is explicitly purpose-relative and cost-aware, which is the job it is built for. |
  | Operationalizability | Strong | Nine observable dimensions, a fixed scale, a formula, and a five-step procedure. |
  | Measurement Validity | Weak–Moderate | There is no natural unit of "value"; the score is a proxy whose weights are stipulated, not discovered. |
  | Reliability | Moderate | Anchors and composites help, but inter-rater agreement must be checked empirically. |
  | Misuse Resistance | Moderate | The score is easy to quote without its dimensions, its purpose, or its provenance; the note forbids that. |
END
---

# Information Value Score (IVS)

> The **Information Value Score** (IVS) is a criterion-based instrument for judging whether an information artifact — a news item, a commentary, a report, a press release — is worth a reader's attention and belief, and for expressing that judgment as a score.

> The score does not measure truth. It measures *expected value to a stated reader for a stated purpose*: a credibility-bounded, purpose-relative, cost-aware estimate of how much an artifact should move what the reader believes or does.

> "Value" here is the decision-theoretic sense, not the Shannon sense. Shannon information asks how much uncertainty an observation removes; the IVS asks whether the uncertainty it removes is worth the cost of removing it, and whether the source can be trusted to have removed the uncertainty it claims to.

## Formulation

(TBD)

## The Scoring Model

Each dimension is scored on an anchored 0–5 scale. The anchors are deliberately coarse: the instrument is for triage, and false precision is a listed failure mode.

| Dimension | 0 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- |
| **Source Credibility** | Anonymous, no traceable origin | Named source with a clear stake but no track record | Reputable outlet with corrections policy, named bylines | Primary institutional source, traceable, with a track record |
| **Evidential Support** | Pure assertion | One undocumented reference | Named documents, data, or experts quoted | Open data or documents the reader can check |
| **Information Content** | Restates what the reader already knows | Minor variation on known material | Genuinely new fact or angle for this reader | Updates the reader's model in a way that changes a belief |
| **Decision Relevance** | Bears on nothing the reader decides | Distant background | Bears on a live decision or belief | Directly changes the expected value of an action |
| **Argument Coherence** | Contradicts itself | Assertions without links | Clear premises and conclusion with gaps named | Premises support the conclusion; counter-arguments addressed |
| **Corroboration Independence** | Single unverifiable origin | Same origin re-reported | Two independent outlets | Independent primary confirmation |
| **Temporal Salience** | Superseded or obsolete | Background with long decay | Current within the purpose's horizon | Time-critical and live |
| **Framing Integrity** | Manipulative, sensational, selective | Loaded framing, omitted context | Mostly neutral with some slant | Neutral framing, context and uncertainty disclosed |
| **Consumption Cost** | Minutes, free, well structured | Moderate time or paywall | Long or partially gated | Hidden, expensive, or unstructured |

The **weights** are declared, not discovered. A defensible default for general news reading:

| Dimension | Weight |
| --- | ---: |
| Source Credibility | 0.18 |
| Evidential Support | 0.17 |
| Information Content | 0.10 |
| Decision Relevance | 0.18 |
| Argument Coherence | 0.09 |
| Corroboration Independence | 0.10 |
| Temporal Salience | 0.08 |
| Framing Integrity | 0.10 |

The **credibility composite** is the normalized mean of the three trust dimensions:

$$\hat C = \frac{\text{Credibility} + \text{Evidential Support} + \text{Corroboration Independence}}{15}.$$

### The two aggregations

**Gated (default).** The additive score is capped by the credibility composite, so relevance and novelty can never float an untrustworthy artifact:

$$\mathrm{IVS}_{\text{gated}} = \frac{\min\left(S,\; 100\,\hat C\right)}{1 + \tfrac12 \hat K}, \qquad \hat K = \frac{\text{Consumption Cost}}{5}.$$

**Multiplicative variant.** When the four core dimensions should all be necessary conditions, use the geometric mean:

$$\mathrm{IVS}_{\text{mult}} = \frac{100\,\left(\hat C \cdot \hat R \cdot \hat N \cdot \hat Q\right)^{1/4}}{1 + \tfrac12 \hat K},$$

where $\hat R$ is the normalized Decision Relevance, $\hat N$ the normalized Information Content, and $\hat Q$ the normalized mean of Argument Coherence and Framing Integrity.

Both return $[0,100]$. The gated form is preferred for triage because a single weak trust dimension caps the score without collapsing it to zero; the multiplicative form is preferred when the purpose demands that *every* core dimension clear a bar.

### Bands

| IVS | Band | Action |
| ---: | --- | --- |
| 0–24 | **Noise** | Do not consume; if it recurs, treat it as a signal about the feed. |
| 25–49 | **Signal** | Skim; extract the fact, not the frame; do not cite unverified. |
| 50–74 | **Insight** | Read, note, and cite with provenance. |
| 75–100 | **Decision-grade** | Act on it, subject to independent verification of the load-bearing claims. |

### Procedure

1. **Declare the reader and the purpose.** One sentence: "For a reader deciding X, is this artifact worth the attention?" Without it the score is undefined.
2. **Capture provenance.** Source, author, date, links, and whether the artifact is original or re-reported.
3. **Score the nine dimensions.** Use the anchors; when two anchors fit, take the lower and note why.
4. **Aggregate.** Compute $S$, $\hat C$, $\hat K$, then the gated score; compute the multiplicative variant as a cross-check.
5. **Record the verdict with its vector.** Keep the dimension scores and the rationale beside the number; a bare score is not a result.

## Worked Examples

### A news item

A wire-service report that a regulator has approved a new grid-battery standard, quoting the regulator's press release and confirmed by two independent outlets. The reader is deciding whether to delay a storage procurement.

| Dimension | Score |
| --- | ---: |
| Source Credibility | 4 |
| Evidential Support | 4 |
| Information Content | 2 |
| Decision Relevance | 5 |
| Argument Coherence | 4 |
| Corroboration Independence | 3 |
| Temporal Salience | 5 |
| Framing Integrity | 4 |
| Consumption Cost | 1 |

$S = 100 \times (0.18\cdot4 + 0.17\cdot4 + 0.10\cdot2 + 0.18\cdot5 + 0.09\cdot4 + 0.10\cdot3 + 0.08\cdot5 + 0.10\cdot4)/5 \approx 79.2$.

$\hat C = (4+4+3)/15 \approx 0.733$, so the ceiling is $73.3$. The gated score is $\min(79.2, 73.3)/(1+0.5\cdot0.2) \approx 66.6$ — **Insight**. The item is trustworthy and relevant but not novel; it is worth reading and citing, not worth treating as a surprise.

### A commentary

An op-ed arguing that a policy caused an outcome, citing one think tank, with no data, high novelty for the reader, and direct relevance to a live decision.

| Dimension | Score |
| --- | ---: |
| Source Credibility | 2 |
| Evidential Support | 1 |
| Information Content | 4 |
| Decision Relevance | 5 |
| Argument Coherence | 3 |
| Corroboration Independence | 1 |
| Temporal Salience | 4 |
| Framing Integrity | 2 |
| Consumption Cost | 2 |

$S \approx 54.4$; $\hat C = (2+1+1)/15 \approx 0.267$, so the ceiling is $26.7$. The gated score is $26.7/(1+0.5\cdot0.4) \approx 22.3$ — **Noise**. The additive score alone would have called it a signal; the gate correctly reports that a novel, relevant, weakly sourced argument is not information the reader can act on. Its proper use is as a *hypothesis to check*, not as evidence.

## Limits

- **The score is a proxy, not a measurement.** There is no natural unit of information value, and the weights are stipulated. Treat differences under roughly ten points as noise.
- **The gate is not a truth test.** A credible source can be wrong, and an incredible one can be right. The gate bounds *trust*, not *truth*.
- **Goodhart's law applies.** Once artifacts are scored, producers optimize for the rubric — more citations, more "balance", more novelty — without improving value. The score must be applied to artifacts, never fed back as a target to producers.
- **Access bias is structural.** Paywalled, non-English, and confidential material scores lower for reasons unrelated to its value; the constraint must be recorded with the score.
- **Novelty and credibility trade off.** The most novel claims are often the least corroborated. The gate exists to make that trade explicit rather than to hide it.
- **A bare score is a misuse.** The IVS is only valid together with its declared purpose, its dimension vector, and its provenance.

## References

- [Philosophia Artium Epistemicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-epistemicarum-et-operis.md)
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md)
- Blackwell, D. (1951). Comparison of experiments. In *Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability* (pp. 93–102). University of California Press.
- Coady, C. A. J. (1992). *Testimony: A philosophical study*. Clarendon Press.
- Dretske, F. I. (1981). *Knowledge and the flow of information*. MIT Press.
- Floridi, L. (2004). Outline of a theory of strongly semantic information. *Minds and Machines, 14*(2), 197–221.
- Goldman, A. I. (1999). *Knowledge in a social world*. Oxford University Press.
- Howard, R. A. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics, 2*(1), 22–26.
- Kahneman, D., & Tversky, A. (1974). Judgment under uncertainty: Heuristics and biases. *Science, 185*(4157), 1124–1131.
- Nardo, M., Saisana, M., Saltelli, A., Tarantola, S., Hoffman, A., & Giovannini, E. (2008). *Handbook on constructing composite indicators: Methodology and user guide*. OECD Publishing.
- Raiffa, H., & Schlaifer, R. (1961). *Applied statistical decision theory*. Harvard University Press.
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal, 27*(3), 379–423.
- Strathern, M. (1997). 'Improving ratings': Audit in the British University system. *European Review, 5*(3), 305–321.
- Wineburg, S., & McGrew, S. (2019). Lateral reading and the nature of expertise: Reading less and learning more when evaluating digital information. *Teachers College Record, 121*(11), 1–40.
