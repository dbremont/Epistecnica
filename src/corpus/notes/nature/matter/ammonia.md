---
tags: [note, nature, substance-matter, chemistry, matter]
qa:
 - Is ammonia a natural substance or an industrial product?
 - How much of the nitrogen in a human body passed through a Haber–Bosch reactor?
 - Can ammonia replace fossil fuel as a hydrogen carrier without recreating the same carbon problem?
 - Why is the same molecule a fertiliser, a refrigerant, a shipping fuel and a weapon precursor?
 - What would happen to world food supply if ammonia synthesis stopped tomorrow?
decomposition: BEGIN
  ### What natural element type does this ammonia instance belong to?

  **Ammonia belongs to `Ontic Element (→ Kind) Substance` — specifically to the `Compound` kind: a substance of fixed elemental ratio, N:H = 1:3, whose identity is that ratio and the bonding that realises it.** It is not a `Molecule` category in the guide's sense — the molecule is the unit ammonia is made of; the substance is what those units constitute in bulk, with the phases, solubility and reactivity that follow.

  Readable secondarily as `readable as technique` — the industrial ammonia stream is an artefact, produced at specified pressure, temperature and purity, and its decomposition differs from the natural substance's. That reading is prose here and is not a second root; the tree keeps the natural substance and marks the technical rows as associated.

  The choice matters because ammonia is a stock example of a substance that is simultaneously natural and manufactured. It is not an `Element` (two elements compose it), not an `Ion` (the ammonium ion is a different species, and a row below), and not a `Mixture` (the ratio is fixed). Typing it as a compound keeps the note from having to choose between the two readings it actually needs.

  ### What is this natural instance?

  > Three properties do most of the explanatory work, and none of them is obvious from the formula.
  >
  > **It is a base, and a weak one.** The lone pair on nitrogen accepts a proton readily, making ammonia the conjugate base of ammonium (pKa of NH₄⁺ ≈ 9.25). In water that equilibrium sets the pH of every ammonia solution, and in soil it decides how much nitrogen volatilises as gas and how much stays bound to clay.
  >
  > **It hydrogen-bonds, which is why it is easy to store and hard to handle.** Liquid ammonia boils at −33 °C at atmospheric pressure, so it liquefies under about 10 bar at room temperature — a pressure cheap enough to reach that it became the standard refrigerant before fluorocarbons, and a hazard large enough that its toxicity, not its flammability, governs its handling.
  >
  > **It is a dense hydrogen carrier.** One litre of liquid ammonia holds more hydrogen than one litre of liquid hydrogen, and it contains no carbon. That single fact is why it now appears in shipping-fuel and hydrogen-import strategies: it can be burned or cracked, and it moves in a tanker fleet that already exists. It also explains the catch — burning it can produce nitrogen oxides, so the benefit depends on the engine and the catalyst, not on the formula.

  ### What is the recursive instance decomposition of this ammonia instance?

  > Boundary: the substance — its atomic constitution, the properties that follow from its structure, the routes that produce it, the species it forms in solution, and the uses that consume it. The firms that make it, the plants that run the Haber–Bosch loop and the agricultural systems that spread it are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a measurable property, a production route, a chemical species or a use whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the molecule and its geometry are **micro**; an industrial ammonia stream and its specification are **meso**; the global nitrogen cycle it feeds is **macro**. Limitation checklist for the segment: **Scale** (the same substance is a molecule and a planetary flux), **Partial Observability** (atmospheric ammonia sits at parts per billion and is measured by inference), **Uncertainty** (emission inventories for agricultural ammonia are modelled, not counted), **Many-Body coupling** (hydrogen bonding governs the liquid and solution behaviour that the single molecule does not show).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia | Bound root instance: the compound NH₃ as a bulk substance, natural and industrial at once. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Part)` Nitrogen Atom | The single nitrogen atom at the apex of the molecule. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Part)` Hydrogen Atom Set | The three hydrogen atoms forming the base of the pyramid. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Attribute)` Molecular Geometry | Trigonal pyramidal, with an H–N–H angle of about 106.7° — the lone pair compresses it below the tetrahedral angle. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Attribute)` Dipole Moment | A permanent dipole of about 1.47 D, which sets its solvent behaviour and its microwave spectrum. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Attribute)` Basicity | The lone pair accepts a proton: the conjugate acid is ammonium, with pKa ≈ 9.25. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Attribute)` Phase Behaviour | Gas at ambient conditions, liquid under roughly 10 bar or below −33 °C, and soluble in water to about 30% by mass. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Attribute)` Toxicity | Corrosive and acutely toxic above a few hundred parts per million; the handling hazard that governs its industrial use. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Production Route | Grouping: how the substance comes into existence. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Production Route `(→ Instance)` Biological Nitrogen Fixation | Reduction of atmospheric nitrogen to ammonia by nitrogenase in bacteria and archaea, symbiotic or free-living. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Production Route `(→ Instance)` Haber–Bosch Synthesis | Catalytic combination of nitrogen and hydrogen at high pressure and temperature over an iron catalyst — the route that supplies most of the world's ammonia. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Production Route `(→ Instance)` Electrochemical Synthesis | Reduction of nitrogen or nitrate at an electrode, proposed as a lower-temperature alternative to Haber–Bosch. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Production Route `(→ Instance)` Combustion By-product | Ammonia formed incidentally in engines, biomass burning and lightning; the atmospheric source that is neither biological nor industrial. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Chemical Species in Solution | Grouping: what ammonia becomes once dissolved. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Chemical Species in Solution `(→ Instance)` Ammonium Ion | The protonated species NH₄⁺, which is what ammonia becomes in acid and what plants and microbes actually take up. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Chemical Species in Solution `(→ Instance)` Aqueous Ammonia Solution | The equilibrium mixture of dissolved NH₃ and NH₄⁺ whose composition depends on pH and temperature. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use | Grouping: what the industrial stream is consumed for. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use `(→ Instance)` Fertiliser | Nitric acid, ammonium nitrate, urea and ammonium phosphates — the destination of most of the world's ammonia. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use `(→ Instance)` Chemical Feedstock | Nitric acid, caprolactam, acrylonitrile, amines and explosives precursors. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use `(→ Instance)` Refrigerant | The working fluid of industrial refrigeration, practical because of its large latent heat and cheap pressure of liquefaction. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use `(→ Instance)` Marine Fuel | A candidate zero-carbon bunker fuel whose emissions depend on how completely it burns. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Kind)` Industrial Use `(→ Instance)` Hydrogen Carrier | A carbon-free way to move hydrogen in existing tankers, releasing it again by cracking. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Association)` Nitrogen Cycle | The biogeochemical cycle ammonia is the pivot of, connecting fixation, nitrification, denitrification and the atmosphere. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Association)` Ammonium Nitrate | The fertiliser and explosive that ammonia becomes on contact with nitric acid — the association that makes the safety question inseparable from the food question. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Instance)` Ammonia `(→ Bound)` Synthesis Footprint | The energy and carbon cost of producing the ammonia, which fixes what the substance is as an industrial product. |
END
---

# Ammonia

> **Ammonia** (NH₃) is the simplest nitrogen hydride: one nitrogen atom bonded to three hydrogen atoms in a trigonal pyramidal arrangement. It is a colourless, pungent gas at ambient conditions, liquefies under modest pressure, dissolves in water in very high proportion, and is the base whose conjugate acid is the ammonium ion (NH₄⁺).

> Ammonia is the hinge between the nitrogen cycle and the world food system. Organisms fix atmospheric nitrogen into it; industry synthesises it from the same air at enormous scale; and roughly half of the nitrogen atoms in the average human body have passed through an industrial ammonia reactor.

## Formulation

(TBD)

## What makes ammonia the hinge of the nitrogen cycle?

> Atmospheric nitrogen is triple-bonded and inert; almost nothing can break it. Nitrogenase can, at ambient temperature, and so can the Haber–Bosch loop, at several hundred degrees and a few hundred bar. Everything else in the nitrogen cycle works with the ammonia those two produce: nitrifying bacteria oxidise it to nitrate, denitrifiers reduce nitrate back to nitrogen gas, and plants and microbes absorb it as ammonium.
>
> Humans broke the bottleneck in the 1910s. Haber demonstrated catalytic ammonia synthesis at laboratory scale in 1909; BASF built the first industrial plant at Oppau in 1913, with Carl Bosch solving the metallurgy needed to contain the pressure. The consequence is the one number worth stating plainly: roughly half of the nitrogen in the human body today is synthetic, derived from ammonia made from air rather than fixed by organisms. That is what a fertiliser industry means — not an input to agriculture, but a second nitrogen cycle layered on the first.

## What is the synthesis, and why is it still hard to replace?

| Stage | What happens | Constraint |
| --- | --- | --- |
| Feedstock | Natural gas (or coal, or electrolytic hydrogen) supplies hydrogen | Steam methane reforming is the dominant cost and the dominant emissions source |
| Gas purification | Air separation supplies nitrogen; sulfur compounds are removed | Catalyst poisons must be removed to parts per billion |
| Compression | Syngas is raised to 150–300 bar | Compressor energy is a large share of the plant load |
| Conversion | N₂ + 3H₂ ⇌ 2NH₃ over an iron catalyst at 400–500 °C | The reaction is equilibrium-limited, so conversion per pass is modest and the loop has to recycle |
| Recovery | Ammonia is condensed out and the residual gas recycled | Refrigeration load, and the need to purge inert gases |

> The loop is a century old and still the benchmark. Its weakness is not the chemistry of the catalyst but the origin of its hydrogen: nearly all of it comes from fossil methane, which is why "green ammonia" is really a statement about where the hydrogen came from, not about the ammonia.

## References

- [Ammonia](https://en.wikipedia.org/wiki/Ammonia)
- [Haber process](https://en.wikipedia.org/wiki/Haber_process)
- [Nitrogen cycle](https://en.wikipedia.org/wiki/Nitrogen_cycle)
- [Ammonium](https://en.wikipedia.org/wiki/Ammonium)
- [Nitrogen fixation](https://en.wikipedia.org/wiki/Nitrogen_fixation)
- [Ammonium nitrate](https://en.wikipedia.org/wiki/Ammonium_nitrate)
- [IEA — Ammonia Technology Roadmap](https://www.iea.org/reports/ammonia-technology-roadmap)
- [Chemical Compound](/view.html?p=notes/nature/matter/compound.md)
- [Matter](/view.html?p=notes/nature/matter/matter.md)
- [Nitrogen](/view.html?p=notes/nature/matter/chemical/nitrogen.md)
- [Hydrogen](/view.html?p=notes/nature/matter/chemical/hydrogen.md)
- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md) (Tabular and Recursive views, Limitation checklist, level gate)
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) (schema and table contract)
