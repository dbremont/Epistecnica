---
tags: [note, social, guidance, social-element, strategy, normative, missions, public-action]
qa:
 - A mission crosses ministries by design. When it misses, which ministry is accountable — and if the answer is "none", is the mission guidance or just a label on a budget?
 - The framework assumes a state able to set a target, coordinate delivery and evaluate. What happens when the guidance is adopted by a state that must build that capacity at the same time?
 - Missions are supposed to be time-bound. A target for 2033 funded to 2026 binds whom?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Mission-oriented policy is an instance of the `Strategy` social element type (Action category, `Action Guidance` branch, Normative layer)** — a named selection of ends and means over a horizon, warranted by a political authority, that subsequent plans, policies, programmes and projects inherit.

  It is an **instance**, not a type: the type note is [Strategy](/view.html?p=notes/social/dynamic/action/guidance/strategy.md), which fixes what a strategy is and how it decomposes. This note records one strategy family, its design rules and its failure modes, and locates the cases.

  ### What is this guidance?

  > A government adopts a handful of missions, assigns each a target and a deadline, and requires the ministries, agencies, banks and institutes below it to organise their instruments around them. The guidance fixes *direction*; the instruments it governs are credit, procurement, grants, regulation and standards.

  ### What it is not

  - **Not a doctrine.** A doctrine states how the world works; mission-oriented policy states what the state will pursue. It borrows the innovation-systems argument but does not rest on it.
  - **Not an instrument.** It selects no credit line, no procurement rule, no tax; it is the frame those instruments are chosen within.
  - **Not a school of thought.** It does not compete with developmentalism or neoliberalism on the explanation of growth; it competes with them on the organisation of public action.

  ### How it decomposes

  > Boundary: one strategy family — the design conditions it imposes, the failure modes it risks, and the instruments and levels it governs.
  >
  > Stopping rule: a row is terminal when it names a condition, a failure mode, an instrument class or a level of action.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Action Guidance` `(→ Kind)` `Strategy` `(→ Instance)` Mission-Oriented Policy | The selection of a few ambitious ends over a horizon, binding the instruments beneath them. |
  | `Strategy` `(→ Part)` `Component` `(→ Kind)` Direction | The state sets the direction of innovation rather than only its volume. |
  | `Strategy` `(→ Part)` `Component` `(→ Kind)` Mission Set | A small number of cross-sectoral missions with a deadline and a measurable target. |
  | `Strategy` `(→ Part)` `Component` `(→ Kind)` Delivery Architecture | The ministries, agencies, banks and institutes whose instruments are bound to the missions. |
  | `Strategy` `(→ Part)` `Component` `(→ Kind)` Evaluation | The review that decides whether a mission was met, missed or abandoned. |
  | `Strategy` `(→ Has)` `Failure Mode` `(→ Kind)` Mission as Label | A mission attached to an existing budget without changing what is funded. |
  | `Strategy` `(→ Has)` `Failure Mode` `(→ Kind)` Diffuse Accountability | A mission crossing many ministries with no single owner and no sanction. |
  | `Strategy` `(→ Has)` `Failure Mode` `(→ Kind)` Capacity Assumption | The guidance presumes a state able to set, coordinate and evaluate. |
  | `Strategy` `(→ Has)` `Failure Mode` `(→ Kind)` Measurement Drift | The target is restated or partially claimed when the deadline approaches. |
END
---

# Mission-Oriented Policy

> **Mission-oriented policy** is action guidance: a normative selection of a small number of ambitious, time-bound ends — decarbonisation, health, mobility, digitalisation — that binds the plans, programmes, projects and instruments beneath it to a shared direction. Its canonical statement is Mazzucato's *The Entrepreneurial State* (2013) and *Mission Economy* (2021); its institutional form is the European Union's five Horizon Europe missions.

> It is **guidance, not a theory of the world**: it does not claim that missions work, it directs public action to work through them. That is why it sits in the guidance branch beside [Strategy](/view.html?p=notes/social/dynamic/action/guidance/strategy.md) and [Policy](/view.html?p=notes/social/dynamic/action/guidance/policy.md), and not among the schools of economic thought.

## Formulation

(TBD)

## The design rules

- **Direction, not just rate.** The guidance is justified when it changes *what* is funded, not only how much.
- **Cross-sectoral by design.** A mission must require coordination no single ministry could produce; otherwise it is a sectoral policy with a new name.
- **Time-bound and ambitious.** A mission has a deadline and a measurable target, so that failure is visible.
- **Market-shaping, not only market-fixing.** The state invests at the uncertain stage and shapes the market that follows.

## The failure modes

- **Mission as label** — the target is announced and the money is relabelled.
- **Diffuse accountability** — the mission has many owners, which is the same as none.
- **Capacity assumption** — the guidance is adopted by a state that cannot yet coordinate, measure or evaluate.
- **Measurement drift** — the target is quietly restated, or partially met and declared a success.

## Where it has been used

- **The European Union** — five Horizon Europe missions (cancer, climate adaptation, oceans, smart cities, soil), each with a board, a budget and a review.
- **Nova Indústria Brasil** — six missions adopted by the CNDI in 2024, with a 2033 target and a 2026 budget. The [case study](/view.html?p=notes/social/collective/governance/writing/case/case-study-nova-industria-brasil.md) reads it as the worked test: the missions cross the state and the financing is real, but the delivery architecture and the accountability are not specified — the case's own criticism is that the architecture should be institutional, with missions inside it as programme devices.

## See also

- [Strategy](/view.html?p=notes/social/dynamic/action/guidance/strategy.md) — the type this note instantiates
- [Policy](/view.html?p=notes/social/dynamic/action/guidance/policy.md) · [Doctrine](/view.html?p=notes/social/dynamic/action/guidance/doctrine.md) · [Framework](/view.html?p=notes/social/dynamic/action/guidance/framework.md) — the neighbouring guidance kinds
- [Nova Indústria Brasil](/view.html?p=notes/social/collective/governance/writing/case/case-study-nova-industria-brasil.md) — the Brazilian case
- [A Defense of Industrial Policy](/view.html?p=notes/social/collective/governance/writing/informe/a-defense-of-industrial-policy.md) — the argument the guidance assumes
- [An Essay on Designing Industrial Policy Projects](/view.html?p=notes/social/collective/governance/writing/informe/an-essay-on-designing-industrial-policy-projects.md) — the design rule missions often skip

## References

- Mazzucato, M. (2013). *The Entrepreneurial State*. Anthem Press.
- Mazzucato, M. (2021). *Mission Economy: A Moonshot Guide to Changing Capitalism*. Allen Lane.
- European Commission (2021). *EU Missions in Horizon Europe*.
- *Plano de Ação para a Neoindustrialização 2024–2026*. MDIC/CNDI, 2024.
