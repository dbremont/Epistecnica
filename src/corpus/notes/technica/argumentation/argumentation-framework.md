---
tags: [note, technica, argumentation, model]
---

# Argumentation Framework

> An **argumentation framework** is a class of models in which arguments and their conflicts are represented abstractly, and the acceptable arguments are derived from the conflict relation. The canonical instance is Dung's abstract framework.

In formal argumentation theory an argumentation system is represented as a tuple:

$AF = \langle A, R \rangle$

Where:

- $A$ is a finite set of **abstract arguments**.
- $R \subseteq A \times A$ is the **attack relation**: $R(a, b)$ means that argument $a$ attacks argument $b$.

## Properties and Structures

> Argumentation involves various **semantic interpretations** of which arguments can be **accepted**, based on their attack and defence relations.

| Notion | Definition |
| --- | --- |
| **Conflict-free set** | No argument in the set attacks another argument in the set. |
| **Admissible set** | Conflict-free and able to defend each of its elements against its attackers. |
| **Preferred semantics** | The maximal admissible sets. |
| **Stable semantics** | Conflict-free sets that attack every argument outside the set. |
| **Complete semantics** | Admissible sets that contain every argument they defend. |

The framework separates the *structure* of the conflict (the graph) from the *semantics* that selects the accepted sets, which is what lets one abstract graph carry several argumentation semantics.

## Related

- [Argumentation Model](/view.html?p=notes/technica/argumentation/argumentation-model.md) — the deductive, defeasible and dialectical families the framework serves.
- [The Dialogue Game Model](/view.html?p=notes/technica/argumentation/dialogue-game-model.md) — the procedural counterpart: how the attack relation is played out.
- [Argumentation](/view.html?p=notes/technica/argumentation/readme.md) — the shelf master and the conceptual model.

## References

- Dung, P. M. (1995). On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games. *Artificial Intelligence, 77*(2), 321–357.
- [Argumentation framework](https://en.wikipedia.org/wiki/Argumentation_framework)
- Besnard, P., & Hunter, A. (2008). *Elements of Argumentation.* MIT Press.
