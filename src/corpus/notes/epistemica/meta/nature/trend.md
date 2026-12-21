---
tags: [note, nature, ontology, phenomenon]
---

# Trend

> **Trend** is a directional regularity in the trajectory of a bearer or system: an asymmetry between earlier and later states that persists over an interval. It is a property of the dynamics — a `Phenomenon` predicated over a trajectory — not a thing that acts and not a quantity carried by a body.

> A trend is not the cause of the motion it describes, nor the measurement that detects it. The process generates the trajectory; the trend is the directional regularity read over it.

Related: [Dynamic](/view.html?p=notes/epistemica/meta/nature/dynamic.md), [Change](/view.html?p=notes/epistemica/meta/nature/change.md), [Property](/view.html?p=notes/epistemica/meta/nature/property.md), [Pattern](/view.html?p=notes/epistemica/meta/theory/pattern.md)

## Formulation

### What natural element type does this natural instance belong to?

> `Phenomenon` at meso level of organization (Dynamical), per the [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md). A phenomenon is a higher-order property predicated over a state-trajectory: a pattern or regularity over a sequence of states. Trend is that directional regularity.

> It is not a `Property` in the strict sense of a feature carried by a body — mass, charge, temperature — and not a `Process`, which is the causally connected sequence of events that generates the trajectory. Read as a property of the dynamics, trend is the process's directional attribute; the bearer is the trajectory, and the ontic type remains `Phenomenon`.

### What is this natural instance?

> A **trend** is a segment of a trajectory in which successive states are ordered preferentially along one aspect — rising, falling, or level — beyond what the residual fluctuation would explain, over a stated interval and scale. It includes:

- the bearer or process whose trajectory is read;
- the variable aspect along which direction is taken;
- the interval or horizon over which the direction holds;
- direction and rate;
- persistence or robustness under changes of window and scale;
- the residual fluctuations that do not count as trend.

> Excluded: the causes of the direction (decomposed under causality and mechanism), the act of estimating it (an epistemic construction — smoothing, filtering, trend tests), and the decision to act on it (technical or social). Those are secondary readings, not the phenomenon.

> The worked binding is a **river gauge's annual peak discharge over two decades**: the catchment's discharge dynamics generate the trajectory, the ordered annual peaks are its states, and the trend is the directional regularity — rising, falling, or flat — of that sequence, with its rate and persistence, while year-to-year fluctuations remain residual.

### Which limitation factors bound this description?

- **Scale** — trend is interval- and level-dependent; a trend at one window may be a cycle or fluctuation at another.
- **Partial Observability** — only sampled states are recorded; the trajectory is reconstructed from the record, not seen whole.
- **Uncertainty** — noise, sampling, and the definition of the variable bound what can be affirmed about direction and rate.
- **Non-Repeatability** — the trajectory happens once; a rerun is another instance, not the same trend.
- **Nonlinearity** — direction and rate may change along the trajectory; a trend is not required to be linear or monotone.

### What is the recursive instance decomposition of this natural instance?

> The root is the phenomenon; grouping types are `` `code` ``, instances are Title Case, every link names its relation, and each row carries its level.

| Instance Tree Path | Description |
| --- | --- |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend | The directional regularity predicated over the trajectory — in the worked binding, the rising or falling tendency of annual peak discharge. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Predication)` `Trajectory` | Grouping: the ordered state sequence the trend is predicated over. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Predication)` `Trajectory` `(→ Instance)` River Gauge Peak Discharge Trajectory | The ordered sequence of annual peak discharges over the observation window. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Predication)` `Trajectory` `(→ Instance)` River Gauge Peak Discharge Trajectory `(→ Part)` `State` | Grouping: the states constituting the sequence. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Predication)` `Trajectory` `(→ Instance)` River Gauge Peak Discharge Trajectory `(→ Part)` `State` `(→ Instance)` Annual Peak State | One year's peak discharge configuration — a single state in the sequence. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Attribute)` `Property` | Grouping: determinable features of the trend phenomenon itself. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Attribute)` `Property` `(→ Instance)` Direction | Whether the trajectory is preferentially rising, falling, or level along the chosen aspect. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Attribute)` `Property` `(→ Instance)` Rate | How much the aspect changes per unit of the interval — the slope or pace of the directional regularity. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Attribute)` `Property` `(→ Instance)` Persistence | Whether the direction survives windowing, scale change, and residual fluctuation. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Situation)` `Time` | Grouping: the temporal situation of the phenomenon. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Situation)` `Time` `(→ Instance)` Trend Horizon | The interval over which the directional regularity is asserted. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` | Grouping: description-bounding properties of the phenomenon. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` `(→ Instance)` Scale | The trend depends on the observation window and level of organization; another cut yields another phenomenon. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` `(→ Instance)` Partial Observability | Only sampled states are recorded; the trajectory is inferred from the record. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` `(→ Instance)` Uncertainty | Direction and rate carry estimation error; a trend below the noise floor is undecidable from the record. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` `(→ Instance)` Non-Repeatability | The historical trajectory occurs once; a rerun is a different instance. Meso. |
| `Ontic Element` `(→ Kind)` `Phenomenon` `(→ Instance)` Trend `(→ Bound)` `Limitation Factor` `(→ Instance)` Nonlinearity | Direction and rate may change along the trajectory; the trend need not be linear or monotone. Meso. |

> Secondary readings (kept as prose, never merged into the tree): readable as epistemic — detecting, estimating, and testing a trend through smoothing, filters, regression, or trend tests; readable as technique — trend extraction, detrending, and seasonal adjustment; readable as social — economic growth, business-cycle reading, and trend-following behaviour. The phenomenon is natural; the estimator and the instrument are epistemic and technical.

## QA

### Why is trend a Phenomenon and not a Property?

> Because it is not carried by a body as mass or charge is. It is a higher-order regularity predicated over a trajectory — the guide's definition of `Phenomenon`. Calling it a property of the dynamics is correct in ordinary language; in the ontic table the bearer is the trajectory and the type is `Phenomenon`.

### How does trend differ from a cycle and from noise?

> A cycle is a recurrence with a characteristic period or phase; a trend is a directional asymmetry over an interval. Noise is residual variation not explained by the directional regularity. The same trajectory can carry a trend, a cycle, and noise at once; they are separated by the scale and aspect of the reading, not by different substances.

### Where does trend estimation go?

> Estimating or testing a trend is an epistemic operation on observations, not the phenomenon itself. It is filed under inference and smoothing, and the technical routines under technique. The natural note states what a trend is; it does not own the estimator.

## References

- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the schema, permitted links, and limitation checklist this note follows.
- [Dynamic](/view.html?p=notes/epistemica/meta/nature/dynamic.md) — the system-side concept of continuous change.
- [Change](/view.html?p=notes/epistemica/meta/nature/change.md) — the event/process reading of state difference.
- [Property](/view.html?p=notes/epistemica/meta/nature/property.md) — why a trend is not a body-carried property.
- [Pattern](/view.html?p=notes/epistemica/meta/theory/pattern.md) — regularity and completion.
- [Time Series](/view.html?p=notes/nature/time-series.md) — the natural element a trend is predicated over.
- [Smoothness & Regularity](/view.html?p=notes/nature/smoothness-regularity.md) — the adjacent regularity phenomenon.
- [Smoothing](/view.html?p=notes/epistemica/inference/smoothing/readme.md) — the epistemic/technical reading of trend extraction.
- [Economic Trend Filter](/view.html?p=notes/epistemica/inference/smoothing/economic-trend-filter.md) — filters that isolate trend and cycle components.
