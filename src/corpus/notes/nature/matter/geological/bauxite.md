---
tags: [note, nature, substance-matter, geoscience, matter, geological-material]
qa:
 - Is bauxite a rock, a mineral or a grade — and what happens to the category when the available alumina falls below the cut-off?
 - The name comes from a French village, not from a mineral. Does the rock have a natural kind at all?
 - Laterite and bauxite are the same weathering process at different intensities. Where is the boundary, and who draws it?
decomposition: BEGIN
  ### What natural element type does this bauxite instance belong to?

  **Bauxite belongs to `Ontic Element (→ Kind) Substance` — a material body individuated by its composition, and specifically a rock: an aggregate of aluminium hydroxide minerals with iron oxide and clay gangue.**

  The boundary against `Mineral` is the first one. Gibbsite is the mineral; bauxite is the rock that carries it. No single lattice defines bauxite, and the same name covers rocks whose dominant hydroxide differs — gibbsitic in the tropics, boehmitic in the Mediterranean and the Caribbean, diasporic in China and Greece. The boundary against `Ore` is the second: bauxite ore is bauxite read under a cut-off, classified by available alumina, reactive silica and the cost of refining. The rock is the root here; the economic reading belongs to [Ore](/view.html?p=notes/nature/matter/geological/ore.md).

  Readable secondarily as a `Substance / Matter` at the province scale — a bauxitic weathering blanket as one stuff-kind. Not a second root.

  The choice matters because bauxite is a rock name that has become an industrial specification. What the geologist describes as a lateritic weathering profile, the refiner describes by two numbers, and the two descriptions are of the same body.

  ### What is this natural instance?

  > A red, pink, grey or white earthy rock, pisolitic or oolitic in texture, soft to hard depending on the hydroxide: gibbsite (Al(OH)₃) in tropical deposits, boehmite (γ-AlO(OH)) in European and Caribbean ones, diaspore (α-AlO(OH)) in Chinese and Greek ones. Iron oxides give the colour and the iron content; kaolinite and quartz are the main diluents; anatase, rutile and zircon are the trace heavies.
  >
  > Its decisive properties are not the total aluminium but the **available alumina** — the fraction the Bayer digest can dissolve — and the **reactive silica**, which dissolves too and consumes caustic soda in an unrecoverable side reaction. A rock with high alumina and high reactive silica can be less valuable than a leaner, cleaner one.

  ### What is the recursive instance decomposition of this bauxite instance?

  > Boundary: the bauxite body as host material plus the mineral assemblage it carries, with available alumina, reactive silica and texture as its decisive attributes. The mine, the refinery and the smelter are associated systems, not parts of the instance.
  >
  > Stopping rule: a row is terminal when it names a constituent mineral group, a deposit class, a measured attribute or a named economic condition whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the hydroxide crystallite and its degree of order are **micro**; the bauxite horizon and its pisolitic texture are **meso**; the lateritic weathering province is **macro**. Limitation checklist for the segment: **Uncertainty** (grade and reactive silica vary laterally and are estimated from sparse drilling), **Partial Observability** (the profile is known only where it is exposed or drilled), **Non-Repeatability** (a weathering profile forms once and is mined once), **Scale** (grade is defined over a volume whose size changes the number), **Measurement Disturbance** (sampling and beneficiation select the material they measure).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite | Bound root instance: the aluminium-rich residual rock. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Aluminium Hydroxide Mineral Set | Grouping: the minerals that carry the aluminium. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Aluminium Hydroxide Mineral Set `(→ Instance)` Gibbsite | Al(OH)₃: the trihydrate of tropical deposits, the easiest to digest. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Aluminium Hydroxide Mineral Set `(→ Instance)` Boehmite | γ-AlO(OH): the monohydrate of Mediterranean and Caribbean deposits. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Aluminium Hydroxide Mineral Set `(→ Instance)` Diaspore | α-AlO(OH): the monohydrate of Chinese and Greek deposits, the hardest to digest. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Iron Oxide Set | Grouping: the iron minerals that colour the rock and report to the red mud. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Iron Oxide Set `(→ Instance)` Hematite | Fe₂O₃, the red pigment of the rock and the main iron carrier. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Iron Oxide Set `(→ Instance)` Goethite | FeO(OH), the hydrated iron oxide of the wetter profiles. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Gangue Mineral Set | Grouping: the non-aluminium minerals the process must tolerate or discard. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Gangue Mineral Set `(→ Instance)` Kaolinite | Clay that carries the reactive silica which consumes caustic in the digest. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Gangue Mineral Set `(→ Instance)` Quartz | Free silica, abrasive and reactive in the same digest. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Part)` Gangue Mineral Set `(→ Instance)` Titanium Minerals | Anatase, rutile and zircon, in trace amounts that affect the mud and the product. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Attribute)` Available Alumina | The fraction of the aluminium the Bayer digest can dissolve — the number that makes the rock ore. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Attribute)` Reactive Silica | The silica that dissolves with the alumina and consumes caustic soda irrecoverably. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Attribute)` Texture | Pisolitic, oolitic, nodular or earthy — the record of how the profile formed and a control on crushing. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Attribute)` Colour and Iron Content | Red, pink, grey or white, following the iron oxide content and the drainage history. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Kind)` Deposit Class | Grouping: the geological process that concentrated the aluminium. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Kind)` Deposit Class `(→ Instance)` Lateritic Bauxite | Intense tropical weathering leaches silica and alkalis and leaves the aluminium hydroxides behind. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Kind)` Deposit Class `(→ Instance)` Karst Bauxite | Residual clay on limestone, enriched and hardened in the karst depressions of the Mediterranean. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Kind)` Deposit Class `(→ Instance)` Sedimentary Bauxite | Detrital or chemically precipitated bauxite reworked into a sedimentary bed. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Bauxite `(→ Bound)` Economic and Regulatory Condition | The alumina price, the caustic and energy cost, the reactive-silica penalty and the residue rules that fix what counts as ore. |
END
---

# Bauxite

> **Bauxite** is a residual sedimentary rock unusually rich in hydrated aluminium oxides — gibbsite, boehmite and diaspore — with iron oxides, kaolinite, quartz and titanium minerals as its usual companions. It is the world's principal source of aluminium: the rock is digested in caustic soda to make alumina, and the alumina is reduced to metal.

> Named after Les Baux-de-Provence, where Berthier described it in 1821, bauxite is not a mineral but a rock name — and a commercial one. A laterite becomes bauxite when its aluminium concentration and its extractability make it worth mining, which is a statement about the rock, the process and the market at once.

## Formulation

(TBD)

## Composition and Grade

| Component | Typical range | Consequence |
| --- | --- | --- |
| **Available alumina** | 30–60 % | The recoverable Al₂O₃; the primary price driver. |
| **Total Al₂O₃** | 40–60 % | Includes alumina locked in clay, which the digest does not recover. |
| **Reactive silica** | 1–10 % | Consumes caustic in the digest; the penalty that can make a rich rock uneconomic. |
| **Fe₂O₃** | 2–30 % | Colours the rock and reports to the red mud. |
| **TiO₂** | 1–5 % | Affects mud settling and can be recovered as a by-product. |
| **Moisture** | 5–30 % | Transported at a discount; drying is an energy cost. |

> The grade is not the total aluminium. A rock is bought on *available alumina* and penalised on *reactive silica*, and the two are measured by a caustic digest, not by a chemical analysis of the whole rock. That is why a lean gibbsitic bauxite can outrank a rich diasporic one.

## Genesis

| Path | Mechanism | Where it is seen |
| --- | --- | --- |
| **Lateritic weathering** | High rainfall and temperature leach silica and alkalis, concentrating iron and aluminium oxides in the profile | Guinea, Brazil, Australia, Indonesia, India |
| **Karst residual** | Limestone dissolves, its insoluble residue accumulates and hardens in the depressions | France, Greece, Hungary, Jamaica |
| **Sedimentary reworking** | A pre-existing bauxite is eroded, transported and redeposited | Some European and Asian deposits |
| **Hydrothermal alteration** | Aluminous rocks altered by hot fluids, locally producing boehmite or diaspore | Minor deposits associated with igneous activity |

> The first two are the same process on different substrates: weathering removes what is soluble and leaves what is not. Bauxite is what remains when the parent rock contains enough aluminium and the climate is wet enough for long enough; laterite is the same process at lower intensity, and the boundary between the two is drawn by grade, not by a change in mechanism.

## Uses

| Use | What the rock becomes | Constraint |
| --- | --- | --- |
| **Aluminium metal** | Alumina by the Bayer process, then aluminium by Hall–Héroult | Available alumina and reactive silica set the refinery economics |
| **Refractories** | Calcined and fused alumina, brown fused alumina | Iron and titania lower the refractory grade |
| **Abrasives** | Calcined bauxite, corundum and emery | Hardness and purity |
| **Proppants** | Sintered bauxite beads for hydraulic fracturing | Roundness, strength and density |
| **Cement and slag** | Aluminous cement and synthetic slag | Iron and silica tolerated |
| **Chemicals** | Aluminium sulfate, polyaluminium chloride, zeolites | Purity and iron content |

> Aluminium production dominates every other use, and it dominates the rock's economics: the Bayer process is designed around the bauxite it receives, so a refinery is tied to a residue chemistry as much as to a mine.

## Residue

> The Bayer process dissolves the alumina and leaves everything else as **red mud** — iron oxides, silica, titania, caustic and trace metals, at roughly one to two tonnes per tonne of alumina. It is alkaline, fine and voluminous, and its storage is the environmental constraint the industry is judged by. Bauxite's natural composition is therefore not only an input specification; it is a waste specification, fixed before the rock is mined.

## What is a critical conceptual evaluation of this natural element instance?

The concept under evaluation is **Bauxite**, defined above as *the residual rock rich in hydrated aluminium oxides, with available alumina and reactive silica as its decisive attributes*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

**Verdicts.** Conceptual Identification — **pass**: the rock is separated from the minerals that dominate it (gibbsite, boehmite, diaspore), from laterite (the same process at lower intensity) and from the ore and alumina it becomes. Definitional Clarity — **pass**: the definition names the mineral assemblage, the gangue and the two measured attributes that decide use. Conceptual Determinacy — **pass with qualification**: the bauxite/laterite and bauxite/ore boundaries are drawn by grade and by process economics, not by a natural discontinuity; the note states the convention instead of treating the number as given. Internal Consistency — **pass**: minerals, gangue, attributes, deposit classes and the bound are distinct branches; no row mixes the rock with the mine or the refinery. Representational Adequacy — **qualified**: complete for the rock and its specification; the mine, the refinery and the residue management are linked, not grown. Purpose Adequacy — **pass**: shaped for resource description and refinery feed selection — every leaf is a constituent, a measured property or a deposit class.

| Criterion | Verdict | Diagnostic |
| --- | --- | --- |
| Conceptual Identification | pass | Distinguished from its hydroxide minerals, from laterite and from the ore and alumina it becomes. |
| Definitional Clarity | pass | Mineral assemblage, gangue, available alumina and reactive silica are stated and measurable. |
| Conceptual Determinacy | pass (qualified) | The laterite and ore boundaries are grade-and-process conventions; stated as conventions. |
| Internal Consistency | pass | Minerals, gangue, attributes, deposit classes and the economic-regulatory bound are separate branches. |
| Representational Adequacy | qualified | Complete for the rock and its specification; mine, refinery and residue are links. |
| Purpose Adequacy | pass | Every leaf serves resource description, grade specification or refinery feed selection. |

## References

- [Bauxite](https://en.wikipedia.org/wiki/Bauxite)
- [Laterite](https://en.wikipedia.org/wiki/Laterite)
- [Gibbsite](https://en.wikipedia.org/wiki/Gibbsite) · [Boehmite](https://en.wikipedia.org/wiki/Boehmite) · [Diaspore](https://en.wikipedia.org/wiki/Diaspore)
- [Bayer process](https://en.wikipedia.org/wiki/Bayer_process)
- [Red mud](https://en.wikipedia.org/wiki/Red_mud)
- [Ore](/view.html?p=notes/nature/matter/geological/ore.md) — the economic reading of the same body
- [Aluminium Oxide](/view.html?p=notes/nature/matter/aluminium-oxide.md) — the product the rock is refined into
- [Hall–Héroult Process](/view.html?p=notes/technica/production/industry/metal/hall-heroult-process.md) — the electrolysis that turns the alumina into metal
- [Rock](/view.html?p=notes/nature/matter/geological/rock.md) · [Mineral](/view.html?p=notes/nature/matter/geological/mineral.md) · Sedimentary Cover
- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md) — the tabular and recursive views, the level gate and the Limitation checklist
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the schema and the table contract
