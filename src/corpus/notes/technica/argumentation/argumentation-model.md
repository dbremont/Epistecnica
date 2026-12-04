---
tags: [note, technica, argumentation, model]
---

# Argumentation Model

> An **argumentation model** is a typed account of how arguments are built, how they relate to one another and how they are evaluated. The type of model fixes what counts as an argument and which inferences are licensed.

The technical fields distinguish three families:

1. **Deductive argumentation** — arguments are logical derivations, based on formal logic (classical, modal, intuitionistic).
2. **Defeasible argumentation** — uses non-monotonic logic; conclusions can be retracted in the light of new information. Common in AI, for example in legal reasoning and multi-agent systems.
3. **Dialectical/interactive argumentation** — modelled as a **dialogue game** between proponents and opponents, as in computational models of debate and negotiation.

## Deductive Argumentation

> Premises entail the conclusion: if the premises are true and the form is valid, the conclusion cannot be false.

The canonical form is a derivation in a formal system:

$∀x(P(x) → Q(x)), P(a) ⊢ Q(a)$

## Defeasible Argumentation

> Defeasible reasoning is non-monotonic: adding a premise can remove a conclusion that was previously drawn. The argument is not invalid; it is defeated.

Defeasance is the mechanism that distinguishes argumentation from proof. A conclusion holds as long as no stronger counter-argument defeats it, which is why the framework and the attack relation (see [Argumentation Framework](/view.html?p=notes/technica/argumentation/argumentation-framework.md)) are needed to say which arguments survive.

## Dialectical/Interactive Argumentation

> In the dialectical reading the argument is a move in an exchange: a proponent advances a claim, an opponent challenges it, and the outcome depends on the rules of the exchange.

This is the family the [Dialogue Game Model](/view.html?p=notes/technica/argumentation/dialogue-game-model.md) and the [Pragma-Dialectical Approach](/view.html?p=notes/technica/argumentation/pragma-dialectical-argumentation-theory.md) formalise.

## Related

- [Argumentation](/view.html?p=notes/technica/argumentation/readme.md) — the shelf master and the conceptual model.
- [Argumentation Framework](/view.html?p=notes/technica/argumentation/argumentation-framework.md) — the abstract framework the defeasible family is evaluated in.
- [The Toulmin Model of Argumentation](/view.html?p=notes/technica/argumentation/toulmin-model-of-argumentation.md) — the anatomy of a single argument.

## References

- Besnard, P., & Hunter, A. (2008). *Elements of Argumentation.* MIT Press.
- [Argumentation theory](https://en.wikipedia.org/wiki/Argumentation_theory)
