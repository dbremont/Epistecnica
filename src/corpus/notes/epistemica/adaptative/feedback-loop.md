---
tags: [note, feedback, cybernetics, control]
---

# Feedback Loop

> A **feedback loop** is the structure in which a system's output is measured and used to modify its input. The signal is [*feedback*](/view.html?p=notes/social/dynamic/phenomena/feedback.md); the loop is the circuit that carries it. Once the circuit exists, the system stops being a chain of causes and becomes a dynamic object: it can correct, amplify, oscillate or run away, and its behaviour depends as much on the loop's gain and delay as on the parts inside it.

> Basic structure:  Xₜ → Actionₜ → Outputₜ → Feedbackₜ → Update(Xₜ) → Xₜ₊₁.

## The minimal loop

| Element | Function | Failure without it |
| --- | --- | --- |
| **Sensor** | Measures the output | The loop is open: the controller acts blind |
| **Comparator** | Compares the measurement with the reference | No error signal, only a measurement |
| **Controller** | Decides the correction from the error | The signal exists but nothing acts on it |
| **Actuator** | Applies the correction to the plant | The decision has no effect |
| **Plant** | The system being controlled | — |
| **Feedback path** | Carries the measurement back to the comparator | The circuit is not closed |

The loop is closed at the **measurement**, not at the action. A system that acts on a schedule is open-loop, however sophisticated the schedule.

## Two signs

**Negative feedback** corrects: the output moves away from the reference, and the loop pushes it back. A thermostat, a governor, a central bank reacting to inflation, a firm cutting price when demand falls. It is the mechanism of stability.

**Positive feedback** reinforces: the output moves, and the loop pushes it further. Network effects, bank runs, arms races, compound interest, panic. It is the mechanism of amplification — and the same structure that produces growth can produce collapse.

The sign is a property of the loop, not of the outcome: a positive feedback loop can be benign (learning, adoption) or catastrophic (a run), and a negative loop can be stabilising or deadening (a system that corrects every deviation and therefore never changes).

## Gain, delay, stability

Two properties determine what the loop does:

- **Gain** — how strongly the correction responds to the error. Too low and the system drifts; too high and it overshoots.
- **Delay** — how long the measurement takes to arrive and the correction to act. Delay is what turns a well-tuned corrector into an oscillator: the loop keeps correcting a state that has already moved.

A loop with high gain and long delay oscillates; a loop with delay and a threshold can flip between states; a loop with a slow sensor can be stable in the model and unstable in the world. Most failures of "adaptive" policy are failures of delay and gain, not of intention.

## The loop in a mechanism

An incentive system is a feedback loop: the principal measures an action, pays on the measurement, the agent adjusts behaviour, and the new behaviour changes the measurement. The loop is the mechanism, and its failure modes are the familiar ones:

- The agent optimises the **measure**, so the measure becomes the target ([distortion](/corpus/notes/social/representation/collective-action-antipatterns.html#pathology/distortion), [metric fixation](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/metric-fixation)).
- The measurement arrives **late**, so the payment rewards the behaviour that was useful when the loop was designed.
- The **gain** is set by politics rather than by the response it needs, so the correction overshoots or under-corrects.
- The loop is **open** where it matters most: the outcome is not measured, only the output.

That is why [mechanism design](/view.html?p=notes/epistemica/mechanism/mechanism.md) is a theory of loops, and why [incentive structures](/view.html?p=notes/epistemica/mechanism/incentive-structure.md) are read as circuits rather than as lists.

## Three modelling idioms

- **Control theory** — the loop as a transfer function; gain, phase, stability. See [Control System](/view.html?p=notes/epistemica/adaptative/control-system.md) and [Servomechanism](/view.html?p=notes/epistemica/adaptative/servomechanism.md).
- **System dynamics** — the loop as stocks and flows with delays; the idiom for policy resistance and overshoot.
- **Agent-based modelling** — the loop as agents responding to local signals; the idiom for heterogeneity and emergence.

The catalogue of signals — natural and economic — lives in [Feedback](/view.html?p=notes/social/dynamic/phenomena/feedback.md). This note is the structure it runs through.

## Read it with

- [Feedback](/view.html?p=notes/social/dynamic/phenomena/feedback.md) — the catalogue of signals in natural and economic systems.
- [Mechanism Design](/view.html?p=notes/epistemica/mechanism/mechanism.md) — the theory of loops with strategic agents.
- [Incentive](/view.html?p=notes/epistemica/mechanism/incentive.md) — the action → feedback pair.
- [Incentive Structure](/view.html?p=notes/epistemica/mechanism/incentive-structure.md) — the arrangement the loop runs through.
- [Control System](/view.html?p=notes/epistemica/adaptative/control-system.md) · [Servomechanism](/view.html?p=notes/epistemica/adaptative/servomechanism.md) — the engineering form of the loop.
- [Cybernetics](/view.html?p=notes/epistemica/adaptative/cybernetics.md) — the general theory of control and communication.
- [Atlas of Collective Action Pathology and Antipattern](/corpus/notes/social/representation/collective-action-antipatterns.html) — what happens when the loop is gamed.

## References

- Wiener, N. (1948). *Cybernetics: Or Control and Communication in the Animal and the Machine*. MIT Press.
- Ashby, W. R. (1956). *An Introduction to Cybernetics*. Chapman & Hall.
- Åström, K. J., & Murray, R. M. (2008). *Feedback Systems: An Introduction for Scientists and Engineers*. Princeton University Press.
- Sterman, J. D. (2000). *Business Dynamics: Systems Thinking and Modeling for a Complex World*. Irwin/McGraw-Hill.
- Goodhart, C. (1975). *Problems of Monetary Management: The U.K. Experience*. Reserve Bank of Australia.
- Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90.
