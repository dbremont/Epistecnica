---
tags: [note, formal-system]
---

# Event Structure

> In computer science, an **event structure** is a formal model used to represent **how events are related**, especially in **concurrent, distributed, or non-deterministic systems**. It helps reason about **causality**, **conflict**, and **concurrency** among computational events.

## 🔧 What is an Event Structure?

At its core, an **event structure** is a **mathematical abstraction** used to model:

| Concept | Description |
| --- | --- |
| **Events** | Atomic actions, occurrences, or transitions in a system. |
| **Causality** (`≤`) | A partial order: if event A must happen before event B, then A ≤ B. |
| **Conflict** (`#`) | A binary relation: events that **cannot occur together** (mutually exclusive paths). |
| **Concurrency** | Events that are **not causally related and not in conflict** — they can happen independently or simultaneously. |

### 🧮 Formal Definition (Prime Event Structure)

A **Prime Event Structure** is defined as a triple: $(E, \leq, \#)$

Where:

- $E$ is a set of **events**,
- $\leq$ is a **partial order** representing **causality or dependency**,
- $\# \subseteq E \times E$ is an **irreflexive, symmetric conflict relation**.

### 🧠 Why Use Event Structures?

They help with:

- Modeling **non-deterministic systems** (e.g., processes that branch or race),
- Analyzing **concurrent systems** (e.g., parallel programs, distributed protocols),
- Understanding **causal dependencies and choices** (e.g., workflows, reactive systems),
- Providing semantics for **process calculi** (like CCS, CSP, π-calculus).

### 🧱 Variants and Extensions

| Model | Key Feature |
| --- | --- |
| **General Event Structures** | Add more expressive constraints and history-dependence |
| **Bundle Event Structures** | Allow sets of enabling events (causal alternatives) |
| **Dynamic Event Structures** | Allow the structure to change over time (e.g., mobile systems) |
| **Labelled Event Structures** | Add action labels or conditions to events |

### 🧩 Related Concepts

- **Petri Nets**: Another model for causality and concurrency; event structures can be derived from unfolding Petri nets.
- **Happened-Before Relation**: In distributed systems, Lamport’s "happened-before" is a form of causal ordering.
- **Trace Theory**: Focuses on sequences and sets of concurrent events (Mazurkiewicz traces).

## 🧭 Summary

| Term | Description |
| --- | --- |
| **Event Structure** | Formal model for reasoning about causality, conflict, and concurrency between events |
| **Uses** | Concurrency theory, distributed systems, process semantics |
| **Core relations** | Causality (≤), Conflict (#), Concurrency |

## References

- https://en.wikipedia.org/wiki/Event_structure
