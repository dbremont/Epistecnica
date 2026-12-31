---
tags: [note, plastics]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Plastics Production belongs to the `Production Technical System` technical element type — an organized set of objects realizing polymer-goods capability.**

  ### What is this technical instance?

  > Extruders, injection molders, and film lines converting resin into containers and films.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one plastics system, decomposed at shallow depth — root plus extruder, molder, and film constituents only.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Production Technical System` → Plastics Production | Resin-to-goods plastics system. |
  | `Production Technical System` → Plastics Production → `Production Technical Object` | Grouping: line objects of the system. |
  | `Production Technical System` → Plastics Production → `Production Technical Object` → Extruder | Continuous-forming object. |
  | `Production Technical System` → Plastics Production → `Production Technical Object` → Injection Molder | Discrete-part object. |
  | `Production Technical System` → Plastics Production → `Production Technical Object` → Film Line | Thin-gauge object. |
END
---

# Plastics Production

> **Plastics Production** covers thermoplastic and thermoset production for containers, films, and goods. Source: Produceologia `docs/Production/Industry/Plastic/README.md` (read-only import; the original is untouched).

## Formulation

(TBD)

## References

- Produceologia `docs/Production/Industry/Plastic/README.md`
- [Thermoplastic](/view.html?p=notes/technica/materiotecnia/thermoplastic.md) — the material class the extruders and moulders shape
- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md)
