---
tags: [note, nature, property, ontology, unfinished]
decomposition: BEGIN
  ### What natural element type does this natural instance belong to?

  `Property` (Ontic; Qualitative), per the Tabular view — read as *parsed reality*, never as inquiry. It is one of the qualitative kinds of `Ontic Element`, alongside `Aspect` (a dimension under which an element is considered) and `State` (the configuration an element is in at a moment). A property is carried: it appears in a tree as the child of `<<Ontic Element>> (→ Attribute) Property`, and its bearer is the note that carries it.

  Two specializations matter here. `Property (→ Kind) Interaction-Derived Quantity` covers quantities defined only over two or more elements or variables — momentum, force, energy — and `Property (→ Kind) Adaptation` covers the heritable fit of a lineage. It is **not** a `Constraint` (a bound imposed on behaviour) and **not** an `Aspect` (a way of considering an element, not a feature it has).

  ### What is this natural instance?

  > The features a body carries, taken at the level at which they are quantified: resistance to a change of motion, inertia's measure, the capacity to do work, the push a field exerts. The family's question is **what makes a property the same property across bearers** — whether a quantity is defined by the bearer alone (an intrinsic property) or only by a joint state of several elements (an interaction-derived quantity) — and where the line between a property and a constraint falls when the property is read as a law.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the property family only, one level per type, each leaf naming the note that decomposes it further. Types introduced by specialization carry the links licensed on `Property`; no branch is closed here.
  >
  > Identity: instance tree paths begin at `Ontic Element` and step down through one labelled link per row. Grouping types are `` `code` ``, instances are Title Case, and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Property` | A determinable feature instantiated by an element or state, intrinsically or relationally. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property | Grouping: a property a body carries by itself, quantified without reference to any other element. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property `(→ Instance)` Inertia | The resistance a body offers to a change of its state of motion. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property `(→ Instance)` Mass | The measure of a body's inertia, and the source of the gravitational field it carries. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property `(→ Instance)` Electric Charge | The quantity a body carries that couples it to the electromagnetic field. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property `(→ Instance)` Spin | The intrinsic angular momentum a particle carries, with no classical rotation behind it. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Intrinsic Property `(→ Instance)` Temperature | The statistical measure of the motion a body's constituents carry. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity | Grouping: a quantity defined only over two or more elements or variables — a joint state, not a bearer's own feature. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Weight | The gravitational force a field exerts on a mass — defined only where field and bearer are both given. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Force | The influence one body or field exerts on another's state of motion. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Momentum | Mass in motion, quantified relative to a frame; conserved in the absence of external force. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Angular Momentum | The rotational analogue of momentum, defined over a body's configuration and its motion. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Energy | The bookkeeping quantity a system carries, conserved across its transformations. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Work | The energy transferred when a force acts through a displacement. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Power | The rate at which work is done or energy is transferred. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Acceleration | The rate of change of velocity, defined only relative to a frame. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Pressure | The force a medium exerts per unit area — a property of a continuum, not of its molecules. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Volume | The extent a body occupies, read at the resolution the description is written at. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Heat | The energy transferred between bodies by virtue of their temperature difference. |
  | `Ontic Element` `(→ Kind)` `Property` `(→ Kind)` Interaction-Derived Quantity `(→ Instance)` Entropy | The state function counting the configurations a system's macrostate admits. |
END
---

# Property

> A **property** is a determinable feature instantiated by an element or state, intrinsically or relationally — the mass a body carries, the charge a particle holds, the temperature a volume is at. It is not the element that bears it and not the state the element is in: it is what the element can be said to *have*.

This note is the directory index of the property family under `nature/property/`: the notes whose instance is a *feature carried by a physical element* rather than the element itself. The shelf holds the canonical quantities of the corpus, filed by the cut below — the ones a body carries by itself, and the ones defined only over a joint state of several elements or variables. Membership is a filing decision, not a claim that a quantity is simple: each member keeps its own decomposition, and the ones the corpus has not formulated yet stay stubs.

## Formulation

(TBD)

## Taxonomy of properties

The table states the family split, the criterion each type is individuated by, and the members the shelf files under it.

| Property Type | Criterion | Members |
| --- | --- | --- |
| Intrinsic property | Quantified over the bearer alone; no second element enters the definition | [Inertia](/view.html?p=notes/nature/property/inertia.md), [Mass](/view.html?p=notes/nature/property/mass.md), [Electric Charge](/view.html?p=notes/nature/property/electric-charge.md), [Spin](/view.html?p=notes/nature/property/spin.md), [Temperature](/view.html?p=notes/nature/property/temperature.md) |
| Interaction-derived quantity | Quantified only over a joint state of two or more elements or variables | [Weight](/view.html?p=notes/nature/property/weight.md), [Force](/view.html?p=notes/nature/property/force.md), [Momentum](/view.html?p=notes/nature/property/momentum.md), [Angular Momentum](/view.html?p=notes/nature/property/angular-momentum.md), [Energy](/view.html?p=notes/nature/property/energy.md), [Work](/view.html?p=notes/nature/property/work.md), [Power](/view.html?p=notes/nature/property/power.md), [Acceleration](/view.html?p=notes/nature/property/acceleration.md), [Pressure](/view.html?p=notes/nature/property/pressure.md), [Volume](/view.html?p=notes/nature/property/volume.md), [Heat](/view.html?p=notes/nature/property/heat.md), [Entropy](/view.html?p=notes/nature/property/entropy.md) |
| Adaptation | Heritable fit between a lineage and its environment | [Adaptation](/view.html?p=notes/nature/adaptation.md) — living, not physical |

**Limitation checklist.** The family exhibits *Scale* (a quantity is intrinsic or interaction-derived only at a resolution — pressure is a property of a continuum, not of its molecules) and *Measurement Disturbance* (every quantity here is read by acting on the bearer: inertia by accelerating it, charge by moving it, temperature by contact).

## QA

### Why does the shelf split into intrinsic and interaction-derived kinds?

> Because the cut is the one the guide draws between a `Property` and an `Interaction-Derived Quantity`. Inertia is carried by a single body and quantified without reference to anything else; momentum is mass × velocity, force is a relation between bodies, energy is a bookkeeping over a system — each is a joint-state quantifier, so each is filed under the interaction-derived kind rather than among the features a body carries alone. The split is not a rank: both kinds are `Property`, and the interaction-derived ones are the ones whose definition names a second element.

### Is the law of inertia a property?

> No, and the word hides two elements. *Inertia* as resistance is a `Property` instantiated by a body. The **law** of inertia — a body persists in its state of motion unless acted upon — is a bound imposed by physical law, i.e. `Constraint (→ Kind) Natural Constraint`, and reading it as a property of individual bodies is a category slip. A note that wants the principle must say so and change its root type.

### Is heat a property or a transfer?

> Open question, and the shelf's weakest filing. Heat is admitted here because the corpus types it as a quantity, but classical thermodynamics separates the *transfer* (heat, a process quantity) from the *state* a body is in (its internal energy) — and a quantity that names a crossing between two bodies is not obviously a feature either one carries. If the note is reformulated as a transfer, it leaves the property family for the interaction or process scope and internal energy takes its place among the members. Until then it stays filed under the interaction-derived kind, where at least the joint-state requirement is honest.

## References

- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md)
- [Inertia](/view.html?p=notes/nature/property/inertia.md) — the shelf's first member
- [Physical Object](/view.html?p=notes/nature/body/physical-object.md) — the bearer family a property is an attribute of
- [Particle](/view.html?p=notes/nature/body/particle.md) — the bearer that carries inertia at the micro level
- [Mass](/view.html?p=notes/nature/property/mass.md) — the quantity that measures inertia
- [Moment of Inertia Tensor](/view.html?p=notes/epistemica/mathematical/tensor/moment-of-inertia-tensor.md) — the rotational analogue, a mathematical object rather than a second natural element
- [Matter](/view.html?p=notes/nature/matter/matter.md) — the stuff-kind side of the same instantiation
