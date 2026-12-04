---
tags: [note, technica, communication, feedback]
---

# Feedback Life Cycle Models

> A **feedback loop** is the structure that lets an organization notice the difference between what it intended and what happened, and act on it. The loop is only as good as its sensor, its latency and the authority of whoever closes it.

## The Loop

| Stage | Function | Failure mode |
| --- | --- | --- |
| **Signal** | The event or result that carries information about the outcome. | The event is not instrumented, so nothing is observed. |
| **Observation** | Someone or something detects and records the signal. | The signal is seen but not recorded, and is lost. |
| **Interpretation** | The signal is compared against the expectation. | The comparison is made against a stale or wrong baseline. |
| **Response** | A correction, escalation or decision is chosen. | Nobody owns the response, or the wrong level responds. |
| **Adjustment** | The system changes, and the next cycle observes the effect. | The change is made but its effect is never checked. |

## Models

| Model | Cycle | Use |
| --- | --- | --- |
| **PDCA** (Shewhart, Deming) | Plan → Do → Check → Act | Continuous improvement of a repeatable process. |
| **OODA** (Boyd) | Observe → Orient → Decide → Act | Fast, adversarial cycles where orientation matters more than the decision. |
| **Single- and double-loop learning** (Argyris & Schön) | Detect error → correct action (single) or correct the governing assumptions (double) | Distinguishing a fix from a change of policy. |
| **After-action review** | What was expected? What happened? Why the difference? What changes? | Learning after a project, incident or exercise. |
| **Escalation ladder** | Detect → notify → assign → escalate → resolve | Making sure a stuck loop reaches the level with authority. |

## Measuring the Loop

> A loop that is too slow, too noisy or too weak does not correct anything. These are the properties to inspect.

| Property | Question |
| --- | --- |
| **Latency** | How long between the event and the response? |
| **Frequency** | How often does the loop run — per event, per day, per quarter? |
| **Gain** | Does a small deviation produce a proportionate correction, or an overreaction? |
| **Noise** | How much of the signal is real, and how much is measurement error? |
| **Closure** | Is the adjustment actually verified in the next cycle? |
| **Ownership** | Who is accountable for closing the loop? |

## Related

- [Communication](/view.html?p=notes/technica/communication/readme.md) — the shelf master and the scope questions.
- [Communication Models](/view.html?p=notes/technica/communication/communication-models.md) — the channel the signal travels on.
- [Documentation Models](/view.html?p=notes/technica/communication/documentation-models.md) — where the observation and the decision are recorded.
- [Feedback Loop](/view.html?p=notes/technica/cybernetic/feedback-loop.md) — the technical circuit reading: sensor, comparator, controller, actuator, plant.
- [Feedback](/view.html?p=notes/social/dynamic/phenomena/feedback.md) — the signal in natural and economic systems.

## References

- Deming, W. E. (1986). *Out of the Crisis.* MIT Press.
- Argyris, C., & Schön, D. A. (1978). *Organizational Learning: A Theory of Action Perspective.* Addison-Wesley.
- [PDCA](https://en.wikipedia.org/wiki/PDCA)
- [OODA loop](https://en.wikipedia.org/wiki/OODA_loop)
- [Double-loop learning](https://en.wikipedia.org/wiki/Double-loop_learning)
