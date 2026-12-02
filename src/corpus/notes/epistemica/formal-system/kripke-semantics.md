---
tags: [note, formal-system, semantic]
---

# Kripke Semantics

> Kripke semantics is a formalism used in modal logic to interpret the meaning of modal statements, which involve modalities such as necessity (□) and possibility (◇).

> The key idea behind Kripke semantics is the use of **possible worlds** and **accessibility relations** between these worlds to define the truth of modal propositions.

> **Possible worlds**: These represent different states or configurations of the world.

> **Accessibility relation**: This is a relation between worlds that determines which worlds are "accessible" from other worlds. It defines which possible worlds are "reachable" from a given world, capturing the notion of what is possible or necessary from the perspective of that world.

> **Truth assignment**: A function that assigns truth values (true or false) to atomic propositions in each possible world.

QA:

- How do we evaluate **logical propositions**? Logical Evaluation:  Proposition + World State → Truth Value.

### Example:

Let’s consider a simple Kripke model with two possible worlds: **W₁** and **W₂**, and a proposition **P** (say, "It is raining").

1. **Worlds**:
    - **W₁**: In this world, **P** (It is raining) is true.
    - **W₂**: In this world, **P** (It is raining) is false.
2. **Accessibility Relation**:
    - **W₁** can access **W₂**, but **W₂** cannot access **W₁**. This means that from world **W₁**, world **W₂** is reachable (accessible), but not the other way around.
3. **Truth Assignments**:
    - In world **W₁**, **P** is true.
    - In world **W₂**, **P** is false.

### Kripke Semantics Interpretation:

Now, let's consider a modal logic statement like:

### "□P" (It is necessarily true that it is raining)

- **□P** means that in all accessible worlds from a given world, **P** (It is raining) is true.
- From **W₁**: The accessibility relation tells us that **W₁** can access **W₂**. In **W₂**, **P** is false, so **□P** is **false** in **W₁**.
- From **W₂**: There are no worlds that **W₂** can access (in this case, we assume **W₂** does not have any accessible worlds). Thus, **□P** is **true** in **W₂** because there are no accessible worlds to falsify it.

### "◇P" (It is possibly true that it is raining)

- **◇P** means that there exists at least one accessible world where **P** is true.
- From **W₁**: The only accessible world is **W₂**, and in **W₂**, **P** is false, so **◇P** is **false** in **W₁**.
- From **W₂**: There are no accessible worlds from **W₂**, so **◇P** is **false** in **W₂** as well.

### More Complex Example:

Let’s consider a larger Kripke model with three worlds: **W₁**, **W₂**, and **W₃**.

1. **Worlds**:
    - **W₁**: **P** (It is raining) is true.
    - **W₂**: **P** is false.
    - **W₃**: **P** is true.
2. **Accessibility Relation**:
    - **W₁** can access **W₂** and **W₃**.
    - **W₂** can access **W₃**.
    - **W₃** can access **W₁** and **W₂**.
3. **Truth Assignments**:
    - **W₁**: **P** is true.
    - **W₂**: **P** is false.
    - **W₃**: **P** is true.

### Evaluating Modal Statements:

### "□P" (It is necessarily raining)

- From **W₁**: We check all accessible worlds. **W₁** can access **W₂** and **W₃**. In **W₂**, **P** is false, so **□P** is **false** in **W₁**.
- From **W₂**: The only world it can access is **W₃**, where **P** is true. Since all accessible worlds satisfy **P**, **□P** is **true** in **W₂**.
- From **W₃**: It can access both **W₁** and **W₂**. In **W₂**, **P** is false, so **□P** is **false** in **W₃**.

### "◇P" (It is possibly raining)

- From **W₁**: **W₁** can access both **W₂** and **W₃**. In **W₃**, **P** is true, so **◇P** is **true** in **W₁**.
- From **W₂**: **W₂** can access **W₃**, where **P** is true, so **◇P** is **true** in **W₂**.
- From **W₃**: **W₃** can access **W₁** and **W₂**, but in both, **P** is true or false, meaning **◇P** is **true** in **W₃** because it is possible in at least one accessible world.

## Related

- [Logic](logic.md)
- [Modal Logic](modal-logic.md)

## References

- https://en.wikipedia.org/wiki/Kripke_semantics
- https://www.youtube.com/watch?v=_5wAY-lOtcI&t=0s
