---
tags: [note, nature, substance-matter, materials-science, biology, matter]
qa:
 - Is cellulose a material or a molecule?
 - Why is the most abundant organic substance on Earth indigestible to humans?
 - Does the strength of a cotton fibre lie in its chemistry or in its packing?
 - What determines whether cellulose dissolves?
 - How does one map the chemistry of cellulose into a material for paper, cotton or engineered fibrils?
decomposition: BEGIN
  ### What natural element type does this cellulose instance belong to?

  **Cellulose, read as a material, belongs to `Ontic Element (→ Kind) Substance (→ Kind) Substance / Matter` — a stuff-kind individuated by composition.** Readable again as a set of `Natural Object`s when the microfibril and the fibre are the units under study, since those are where the mechanical behaviour actually lives.

  Readable secondarily as a `Building Block` when a single glucose unit or a single chain is the unit under study. Those readings are prose here, not second roots.

  ### What is this natural instance?

  > The chain chemistry is simple and, at first sight, unpromising. Glucose units alternate in orientation along the chain, so every second residue is rotated by 180°; the chain is therefore straight, not coiled, and its hydroxyls project in a regular pattern on both faces. In the crystalline core water cannot penetrate and the chains are locked by a dense network of **interchain hydrogen bonds**. That is the whole of the mechanical story: cellulose is strong because its chains are straight, regular and mutually bonded, not because any single bond is remarkable.
  >
  > Against starch the difference is one bond. Starch joins its glucose α-1,4; cellulose joins it β-1,4. The α-linkage puts a bend at every unit and makes the chain coil into helices that pack loosely and are opened by water; the β-linkage leaves the chain straight and lets neighbouring chains register against one another. The consequence is that **human digestive enzymes cannot cleave β-1,4** — starch feeds us, cellulose passes through, and only the fermentative microbiota of the gut or of a rumen can take energy from it.
  >
  > The hierarchy matters more than any single level: a single chain is a molecule; chains bundle into **elementary fibrils**, fibrils into **microfibrils**, and these into the layered wall that makes wood and cotton what they are. Crystalline regions coexist with disordered regions, and the ratio of the two governs every practical property: the swellability of a paper pulp, the stiffness of a fibre, the accessibility of a surface to a chemical reagent, and the rate at which the material ages.
  >
  > Its historical importance is structural rather than merely material. Cellulose was the substance on which the case for macromolecules was won: Staudinger argued that the chains were covalently continuous and not aggregates of small units, and the viscosity and derivatisation behaviour of cellulose only made sense under that picture. Haworth's work settled the ring structure and the linkage, and the modern account of its crystal packing followed.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the substance and the material it forms — its monomer and linkage, the chain, the fibrillar hierarchy, the bonds that hold the hierarchy together, and the properties the hierarchy produces. The plant cell that synthesises it, the products made from it, and the organisms that digest it are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a unit, a bond, a structural level, a reaction class, or a measurable property whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the glucose unit and the glycosidic bond are **micro**; the chain and the microfibril are **meso**; a fibre, a paper sheet or a wood wall is **macro**. Limitation checklist for the segment: **Many-Body coupling** (properties emerge from packing, not from the unit), **Scale**, **Partial Observability** (chain length inferred from viscosity and from end-group assays), **Non-Repeatability** (biological source and processing history set the result).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose | Bound root instance: the β-1,4 glucan and the material it builds. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` | Grouping: the structural levels that constitute the material. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Cellulose Chain | An unbranched β-1,4 glucan with alternating residues. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Cellulose Chain `(→ Part)` `Building Block` | Grouping: the compositional units of the chain. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Cellulose Chain `(→ Part)` `Building Block` `(→ Instance)` Anhydroglucose Unit | The repeating glucose-derived unit; every second one rotated. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Cellulose Chain `(→ Part)` `Building Block` `(→ Instance)` β-1,4 Glycosidic Bond | The linkage that leaves the chain straight — and indigestible to humans. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Microfibril Set | Bundles of chains, ordered in crystalline regions and disordered elsewhere. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Microfibril Set `(→ Part)` `Building Block` | Grouping: the domains that make up a microfibril. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Microfibril Set `(→ Part)` `Building Block` `(→ Instance)` Crystalline Region | Ordered, water-excluding core that carries the stiffness. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Part)` `Natural Object` `(→ Instance)` Microfibril Set `(→ Part)` `Building Block` `(→ Instance)` Amorphous Region | Disordered chain segments that take up water and react first. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Component)` `Mechanism` | Grouping: the interactions that hold the hierarchy. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Component)` `Mechanism` `(→ Instance)` Interchain Hydrogen Bonding | The non-covalent coupling that makes a loose polymer into a stiff material. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Component)` `Mechanism` `(→ Instance)` Fibre Orientation | The alignment of microfibrils in the wall, which sets fibre stiffness and strength. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Occurrence)` `Natural Process` | Grouping: the transformations the material undergoes. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Occurrence)` `Natural Process` `(→ Instance)` Biosynthesis | Polymerisation at the membrane and deposition into the wall. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Occurrence)` `Natural Process` `(→ Instance)` Swelling and Dissolution | Water and solvents opening the disordered regions, the first step of every pulp process. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Occurrence)` `Natural Process` `(→ Instance)` Oxidative Ageing | Carbonyl and carboxyl groups introduced by light, heat and oxidants — the quiet way paper and cloth decay. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Occurrence)` `Natural Process` `(→ Instance)` Enzymatic Hydrolysis | Cleavage by cellulases, the route by which fungi and rumen microbes return it to glucose. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Attribute)` `Property` | Grouping: measurable attributes of the material. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Attribute)` `Property` `(→ Instance)` Crystallinity | The crystalline fraction of the microfibrils — the master variable for reactivity. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Attribute)` `Property` `(→ Instance)` Degree of Polymerisation | Chain length, set by source and by processing, and falling as the material ages. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Cellulose `(→ Attribute)` `Property` `(→ Instance)` Tensile Strength | The material property the whole hierarchy produces. |
END
---

# Cellulose

> **Cellulose** is the structural polysaccharide of the plant cell wall: unbranched chains of β-D-glucose joined 1→4, associated by hydrogen bonds into microfibrils and those into fibres. It is the most abundant organic substance in the biosphere, and the one whose properties most clearly depend on organisation rather than chemistry — the same β-1,4 chain is the cotton of a shirt, the fibre of a sheet of paper, the wall of a wood cell and the dietary fibre that passes through the gut undigested.

## Formulation

(TBD)

## References

- Haworth, W. N. (1929). *The constitution of sugars*. E. Arnold.
- Haworth, W. N. (1937). *The structure of carbohydrates and of vitamin C* [Nobel lecture, December 11, 1937]. Nobel Foundation.
- Staudinger, H. (1920). Über Polymerisation. *Berichte der Deutschen Chemischen Gesellschaft, 53*(6), 1073–1085. https://doi.org/10.1002/cber.19200530627
- Meyer, K. H., & Misch, L. (1937). Positions des atomes dans le nouveau modèle spatial de la cellulose. *Helvetica Chimica Acta, 20*, 232–244.
- Staudinger, H. (1932). *Die hochmolekularen organischen Verbindungen: Kautschuk und Cellulose*. Springer.
- Lewin, M. (1997). Oxidation and aging of cellulose. *Macromolecular Symposia, 118*(1), 715–724. https://doi.org/10.1002/masy.19971180192
- Saito, T., & Isogai, A. (2004). TEMPO-mediated oxidation of native cellulose: The effect of oxidation conditions on chemical and crystal structures of the water-insoluble fractions. *Biomacromolecules, 5*(5), 1983–1989. https://doi.org/10.1021/bm0497769

## Related

- [Glucose](/view.html?p=notes/nature/life/molecular/glucose.md)
- [Starch](/view.html?p=notes/nature/life/molecular/starch.md)
- [Carbohydrate](/view.html?p=notes/nature/life/molecular/carbohydrate.md)
- [Biopolymer](/view.html?p=notes/nature/life/molecular/biopolymer.md)
- [Organic Matter](/view.html?p=notes/nature/organic-matter.md)
