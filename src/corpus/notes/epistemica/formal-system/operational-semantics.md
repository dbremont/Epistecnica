---
tags: [note, formal-system, semantic]
---

# Operational Semantics

> **Operational semantics** is a formal method for defining the behavior of programming languages by specifying how program statements or expressions **execute**, typically as a series of **transitions between abstract machine states** or as **rewriting rules** over syntax.

> Operational semantics describes the **execution process** of a program, rather than its final result (denotational) or logical properties (axiomatic).

> Operational semantics provides a **rule-based framework** to define the dynamic behavior of programs by describing how **syntactic constructs evolve** during execution. This is typically done through **inference rules** that define a **transition relation** on program configurations, capturing the effect of executing one step of a program.

> **Goal:** Generate a model that represents the execution of the program.

## 🧱 Key Components

1. **Configurations**: Abstract representations of the program’s current state (e.g., expression + environment, or full machine state).
2. **Transition relation**: A binary relation `→` (or similar) that specifies **how one configuration evolves into another**.
3. **Evaluation rules**: Rules defined over the syntax that tell you how to reduce or step through a program.

## Strategy

> …

### **Small-Step Semantics**

> Small-step semantics, also known as structural operational semantics, defines the meaning of a program by describing how each individual computation step transforms the program's state. It breaks down program execution into a sequence of small atomic steps, capturing the transition relation between program configurations. This approach is particularly useful for modeling concurrency, non-termination, and intermediate computation stages.
Each step represents a minimal computational action, enabling fine-grained reasoning about program behavior and control flow.

### **Big-Step Semantics**

> Big-step semantics, also called natural semantics or evaluation semantics, describes how a complete expression or statement evaluates to a final result in a single, possibly recursive, step. Instead of detailing every intermediate transition, it relates the initial program state directly to its final outcome, abstracting away the internal computation steps.
This strategy is well-suited for reasoning about total program execution and final results, but less precise for capturing intermediate or partial computations.

### **Reduction Semantics**

> Reduction semantics focuses on simplifying or rewriting expressions step-by-step according to specific reduction rules until a normal form (final value) is reached. It often uses notions from lambda calculus or term rewriting systems. This semantics emphasizes the syntactic transformation of expressions and is closely related to small-step semantics but with a focus on equational reasoning and substitution.
Reduction semantics provides a clean and formal foundation for functional languages and reasoning about program equivalence and normalization.

## When to Use Operational Semantics?

Operational semantics is most useful when you want to:

- **Precisely specify how programs execute step-by-step.**

    It provides a detailed, constructive description of program behavior by modeling the transitions between program states during execution.

- **Model and analyze language features with complex control flow or side effects.**

    Features like loops, exceptions, concurrency, or mutable state are naturally expressed using operational semantics.

- **Reason about intermediate program states and partial computations.**

    Small-step semantics, in particular, helps understand how programs evolve over time, which is important for debugging, optimization, or verifying properties like termination or progress.

- **Design interpreters and virtual machines.**

    Operational semantics closely reflects the behavior of interpreters and low-level execution models, making it a natural foundation for implementing languages.

- **Formally prove properties like type soundness or correctness of program transformations.**

    The stepwise nature allows inductive proofs based on the operational rules.

## Related

- [Semantics](semantics.md)
- [Term Rewriting System](term-rewriting-system.md)

## References

- https://en.wikipedia.org/wiki/Operational_semantics
