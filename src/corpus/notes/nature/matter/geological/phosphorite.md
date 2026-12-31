---
tags: [note, nature, substance-matter, geoscience, matter, geological-material]
qa:
 - Is phosphorite a rock or a grade — and what happens to the category when the P₂O₅ falls below the cut-off?
 - The name is chemical, the body is sedimentary. Which of the two individuates the instance?
 - Cadmium and uranium sit in the apatite lattice. Are they impurities of the rock or constituents of it?
decomposition: BEGIN
  ### What natural element type does this phosphorite instance belong to?

  **Phosphorite belongs to `Ontic Element (→ Kind) Substance` — a material body individuated by its composition, and specifically a rock: an aggregate of apatite and gangue, not a single lattice.**

  The boundary that matters is the one against `Mineral`. Apatite is the mineral; phosphorite is the rock that carries it, and its grade is a property of the aggregate — the same apatite at 8 % or 32 % P₂O₅ is the same mineral in a different rock. The boundary against `Ore` is the other side: phosphate rock is phosphorite read under a cut-off, classified by what can be recovered at a price. The rock is the root here; the economic reading belongs to the [Ore](/view.html?p=notes/nature/matter/geological/ore.md) note, which owns grade, recovery and cut-off.

  Readable secondarily as a `Substance / Matter` at the province scale — the phosphogenic province as one stuff-kind. That reading is not a second root.

  The choice is not cosmetic. A mineral is individuated by its lattice; a rock by its genesis and its aggregate composition. Phosphorite is named chemically because one mineral dominates it, but it is individuated sedimentologically — by the upwelling, the replacement and the reworking that concentrated the phosphate.

  ### What is this natural instance?

  > A bed, nodule or concretion of carbonate-fluorapatite (francolite) with carbonate, silica and clay: P₂O₅ from a few percent to more than 35 %, fluorine in the lattice, and cadmium, uranium and thorium carried as trace substitutes for calcium. Its textures record how it formed — peloids and coated grains in a high-energy shelf, laminated cryptalgal crusts, nodules and hardgrounds, or the massive replacement of a limestone. Its deposits are the world's phosphate provinces: the Moroccan and Western Saharan basins, Florida and North Carolina, Yunnan and Guizhou, the Kola Peninsula, Senegal and Togo, Jordan and Syria.
  >
  > The decisive property is not grade but *reactivity* — how readily the apatite dissolves in acid — because that is what decides whether the rock can be processed into phosphoric acid economically. The second decisive property is contamination: cadmium above the regulatory limit makes a high-grade rock unusable in fertilizer regardless of its P₂O₅.

  ### What is the recursive instance decomposition of this phosphorite instance?

  > Boundary: the phosphorite body as host sediment plus the mineral assemblage it carries, with grade, texture, contamination and reactivity as its decisive attributes. The mine, the beneficiation plant and the fertilizer market are associated systems, not parts of the instance — though grade and contamination are defined against them.
  >
  > Stopping rule: a row is terminal when it names a constituent mineral group, a deposit class, a measured attribute or a named economic condition whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the apatite crystallite and its carbonate substitution are **micro**; the phosphate bed and its texture are **meso**; the phosphogenic province is **macro**. Limitation checklist for the segment: **Uncertainty** (grade and contamination are estimated from sparse assays), **Partial Observability** (the bed is known only where it has been drilled or exposed), **Non-Repeatability** (a deposit forms once and is mined once), **Scale** (grade is defined over a volume whose size changes the number), **Measurement Disturbance** (sampling and beneficiation select the material they measure).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite | Bound root instance: the sedimentary body composed largely of calcium phosphate. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Apatite Mineral Set | Grouping: the phosphate minerals that carry the instance. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Apatite Mineral Set `(→ Instance)` Carbonate-Fluorapatite | Francolite: the dominant mineral, with carbonate substituting for phosphate in the lattice. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Apatite Mineral Set `(→ Instance)` Fluorapatite | The fluorine end-member, more ordered and less reactive than francolite. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Gangue Mineral Set | Grouping: the non-phosphate minerals the process must separate and discard. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Gangue Mineral Set `(→ Instance)` Calcite and Dolomite | Carbonate gangue, the main consumer of acid in the wet process. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Gangue Mineral Set `(→ Instance)` Chert and Quartz | Silica gangue, abrasive in milling and troublesome in the acid circuit. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Gangue Mineral Set `(→ Instance)` Clay Minerals | Fine aluminosilicates that raise the slime load and the reagent demand. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Part)` Gangue Mineral Set `(→ Instance)` Organic Matter | Bituminous and sapropelic residue from the upwelling that fed the deposit. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Attribute)` P₂O₅ Grade | The phosphate content of the rock, the first number in its specification. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Attribute)` Texture and Bedding | Peloidal, nodular, concretionary, laminated or massive — the record of how the phosphate was deposited. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Attribute)` Cadmium Content | The trace metal that decides whether a fertilizer use is lawful, independent of grade. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Attribute)` Uranium and Thorium Content | Natural radioactivity carried in the apatite lattice, a processing and regulatory constraint. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Attribute)` Reactivity | How readily the apatite dissolves in acid — the property that makes a rock a usable phosphate source. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Kind)` Deposit Class | Grouping: the geological process that concentrated the phosphate. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Kind)` Deposit Class `(→ Instance)` Marine Upwelling Phosphorite | Phosphate precipitated from cold, nutrient-rich water where upwelling drives biological productivity, then reworked on the shelf. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Kind)` Deposit Class `(→ Instance)` Guano-Derived Phosphorite | Leached guano reprecipitated as calcium phosphate on carbonate islands and karst. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Kind)` Deposit Class `(→ Instance)` Carbonatite-Associated Phosphorite | Apatite concentrated in and around alkaline igneous complexes, then weathered. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Kind)` Deposit Class `(→ Instance)` Residual-Weathered Phosphorite | Weathering removes carbonate and leaves the phosphate enriched at the surface. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Phosphorite `(→ Bound)` Economic and Regulatory Condition | The fertilizer market, the acid process and the cadmium limit that fix what counts as usable phosphate rock. |
END
---

# Phosphorite

> **Phosphorite** — **phosphate rock** in its economic reading — is a sedimentary body composed largely of calcium phosphate minerals, carbonate-fluorapatite above all, with calcite, chert, clay and organic matter as gangue. It is the natural reservoir from which industrial phosphorus is taken: the rock is ground, digested with acid and rebuilt into phosphoric acid and fertilizer.

> An instance read per [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md).

## Formulation

(TBD)

## Composition and Grade

| Component | Typical range | Consequence |
| --- | --- | --- |
| **P₂O₅** | 5–35 % (run-of-mine 15–30 %) | The grade that fixes the price and the process flow. |
| **CaO** | 30–50 % | The cation of the apatite and of the carbonate gangue. |
| **F** | 2–4 % | Lattice fluorine; released as fluoride in acid digestion and recovered as a by-product. |
| **CO₂** | 1–6 % | Carbonate substitution in francolite and free carbonate gangue; raises acid consumption. |
| **SiO₂** | 2–20 % | Chert and quartz; abrasive and acid-insoluble. |
| **Cd** | < 1 to > 100 mg/kg | The regulatory gate for fertilizer use; varies by province and by mineralogy. |
| **U, Th** | tens to hundreds of mg/kg | Natural radioactivity; a constraint on processing and on by-product use. |

> Grade is a property of the aggregate and it is not stable in the ground: weathering enriches the surface, beneficiation raises the mill feed, and blending at the port changes the number again. A stated grade is a statement about a sample, a location and a process.

## Genesis

| Path | Mechanism | Where it is seen |
| --- | --- | --- |
| **Marine upwelling** | Cold nutrient-rich water fuels high productivity; phosphate is released from organic matter and precipitates as apatite in the sediment | The Moroccan and Western Saharan basins, Florida, Yunnan |
| **Carbonate replacement** | Phosphate-bearing pore water replaces limestone and dolomite, preserving the bedding | Shelf carbonates throughout the phosphogenic provinces |
| **Guano derivation** | Bird and bat guano leaches and reprecipitates calcium phosphate on karst and islands | Pacific islands, Caribbean, Peru |
| **Igneous association** | Apatite concentrates in carbonatite and alkaline complexes | Kola Peninsula, Brazil, South Africa |
| **Residual weathering** | Carbonate is removed and phosphate enriched in the weathering profile | Residual caps over carbonate phosphorite |

> The first two are the same event seen at two moments: upwelling supplies the phosphorus, and the sediment it lands in becomes the host that replacement converts to rock. That is why the largest deposits are sedimentary, marine and stratigraphically thin — a bed a few metres thick over hundreds of kilometres.

## Uses

| Use | What the rock becomes | Constraint |
| --- | --- | --- |
| **Fertilizer** | Phosphoric acid by the wet process, then ammonium phosphate and superphosphate | Cadmium limit; carbonate and silica consume acid |
| **Phosphoric acid** | Digested with sulfuric acid (wet) or reduced in an electric furnace (thermal) | Gypsum by-product and fluoride recovery |
| **Animal feed phosphate** | Purified calcium phosphate — DCP, MCP | Heavy-metal and fluoride limits tighter than fertilizer |
| **Industrial phosphates** | Detergents, food additives, flame retardants, lithium iron phosphate | Purity and food-grade certification |
| **Elemental phosphorus** | Electric-furnace reduction, then conversion to phosphoric acid and organophosphorus chemistry | Energy-intensive; increasingly displaced by the wet process |

## Contaminants and Regulation

> Phosphorite carries its impurities in the apatite lattice, not beside it: cadmium substitutes for calcium, uranium and thorium follow the same site, and fluorine is a constituent of the mineral. Beneficiation removes gangue but not the lattice substitutes, which is why a clean, high-grade rock can still be unusable.

> Regulation therefore acts on the contaminant, not on the grade. Cadmium limits for phosphate fertilizers differ by jurisdiction and are tightening; natural radioactivity is regulated at the processing site and in the gypsum and phosphogypsum by-products; fluoride is recovered or scrubbed. The rock's natural composition is the constraint, and the fertilizer industry's process choices are largely responses to it.

## What is a critical conceptual evaluation of this natural element instance?

The concept under evaluation is **Phosphorite**, defined above as *a sedimentary body composed largely of calcium phosphate minerals, with its grade, texture, contamination and reactivity*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

**Verdicts.** Conceptual Identification — **pass**: the rock is separated from the mineral that dominates it (apatite), from the ore reading of the same body (phosphate rock), and from the fertilizer and acid it becomes. Definitional Clarity — **pass**: the definition names the composition, the gangue and the four attributes that decide use, all measurable. Conceptual Determinacy — **pass with qualification**: the boundary between phosphorite and phosphate-bearing limestone is drawn by P₂O₅ content, which is a convention rather than a natural discontinuity; the note states the convention rather than treating the number as given. Internal Consistency — **pass**: minerals, gangue, attributes, deposit classes and the bound are distinct branches, and no row mixes the rock with the mine or the market. Representational Adequacy — **qualified**: complete for the rock and its decisive properties; the mining, beneficiation and fertilizer systems are linked, not grown. Purpose Adequacy — **pass**: shaped for resource description and process selection — every leaf is a constituent, a measured property or a deposit class.

| Criterion | Verdict | Diagnostic |
| --- | --- | --- |
| Conceptual Identification | pass | Distinguished from apatite (the mineral), phosphate rock (the ore reading) and the fertilizer it becomes. |
| Definitional Clarity | pass | Composition, gangue and the four use-deciding attributes are stated and measurable. |
| Conceptual Determinacy | pass (qualified) | The phosphorite/phosphatic-limestone boundary is a P₂O₅ convention; stated as a convention, not as a natural cut. |
| Internal Consistency | pass | Minerals, gangue, attributes, deposit classes and the economic-regulatory bound are separate branches. |
| Representational Adequacy | qualified | Complete for the rock; mining, beneficiation and fertilizer are links. |
| Purpose Adequacy | pass | Every leaf serves resource description, grade specification or process selection. |

## References

- [Phosphorite](https://en.wikipedia.org/wiki/Phosphorite)
- [Phosphate rock](https://en.wikipedia.org/wiki/Phosphate_rock)
- [Apatite](https://en.wikipedia.org/wiki/Apatite)
- [Phosphorite deposits](https://en.wikipedia.org/wiki/Phosphorite#Deposits)
- [Phosphoric acid](https://en.wikipedia.org/wiki/Phosphoric_acid)
- [Ore](/view.html?p=notes/nature/matter/geological/ore.md) — the economic reading of the same body, with grade, recovery and cut-off
- [Rock](/view.html?p=notes/nature/matter/geological/rock.md) · [Mineral](/view.html?p=notes/nature/matter/geological/mineral.md) · Sedimentary Cover
- [Fertilizer Industry](/view.html?p=notes/technica/production/industry/chemical/fertilizer.md) — the production system that consumes phosphate rock
- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md) — the tabular and recursive views, the level gate and the Limitation checklist
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the schema and the table contract
