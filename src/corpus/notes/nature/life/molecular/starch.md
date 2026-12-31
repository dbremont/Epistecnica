---
tags: [note, nature, substance-matter, biology, chemistry, food, matter]
qa:
 - Is starch one substance or a mixture of two polymers?
 - Why does starch gel when heated in water, and why does the gel set when it cools?
 - What decides whether starch is digestible, resistant, or industrial feedstock?
 - How is starch distinguished from glycogen and cellulose when all three are glucose polymers?
 - Why does the same starch source give different paper, different custard and different biofuel?
decomposition: BEGIN
  ### What natural element type does this starch instance belong to?

  **Starch, read as a substance, belongs to `Ontic Element (→ Kind) Substance (→ Kind) Substance / Matter` — a stuff-kind individuated by composition and phase behaviour.**

  Readable secondarily as a **mixture**: it is a blend of two chemically distinct glucans whose ratio varies by botanical source. Readable again as a `Natural Object` when a single granule is the unit under study. Those readings are prose here, not second roots.

  ### What is this natural instance?

  > Both constituents are polymers of α-D-glucose, and they differ only in branching. **Amylose** is a long, essentially unbranched α-1,4 chain that coils into helices; it is the minor fraction in most starches, and contributes to gel strength. **Amylopectin** is far larger and branches every twenty to thirty residues through an α-1,6 bond, giving a dendrimer-like molecule; it is usually the larger fraction and governs the swelling and viscosity of a paste. The ratio of the two, and the length of amylopectin's outer chains, differ by source — which is why waxy maize, potato and wheat starch behave differently in the same recipe.
  >
  > In the plant the polymers are laid down as **semi-crystalline granules**: alternating crystalline and amorphous lamellae. That organisation, not the polymer alone, is what gives starch its characteristic behaviour in water. Heated past water's gelatinisation temperature the granules **swell irreversibly and lose their crystallinity** — the paste thickens as amylose leaches out and the swollen granules crowd one another. On cooling, the chains **retrograde**, partly re-crystallising; that is why a cooled custard sets and why stale bread firms.
  >
  > Starch is where the stereochemistry of one bond becomes a dietary fact. α-linkages are substrates for human amylases; the β-1,4 linkage of cellulose is not, which is why starch feeds us and cellulose does not. A fraction of starch survives digestion anyway — as **resistant starch**, either because the granule is intact and shielded, or because retrogradation has made the chains crystalline again — and reaches the colon as fermentable substrate.
  >
  > The historical thread is worth keeping: starch was one of the first natural polymers whose structure was settled. Meyer and Bernfeld separated amylose from amylopectin and showed by end-group determination that one was linear and the other branched — a result that only made sense once Staudinger's macromolecular picture was accepted. The starch granule was the test case on which polymer chemistry and the old colloid picture fought and the polymer chemistry won.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the substance — its constituent polymers, the granule organisation they form, the transitions that water and heat drive, and the properties those transitions produce. The plant that synthesises it, the enzymes that digest it and the food it becomes are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a polymer, a structural level, a transition, or a measurable property whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the glucose unit and the linkage are **micro**; the polymers and the granule are **meso**; a paste, a gel or a bread crumb is **macro**. Limitation checklist for the segment: **Many-Body coupling** (thousands of chains coupled through hydrogen bonds), **Scale**, **Non-Repeatability** (botanical source, growth conditions and processing history all enter), **Partial Observability** (branching inferred indirectly from enzymatic digestion and methylations).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch | Bound root instance: the glucose-polymer storage material of plants. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` | Grouping: the two polymers the substance is composed of. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylose | Essentially linear α-1,4 glucan, coiled into helices. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylopectin | Large α-1,4 glucan branched through α-1,6 bonds; governs pasting behaviour. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylopectin `(→ Part)` `Building Block` | Grouping: the compositional units of the polymer. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylopectin `(→ Part)` `Building Block` `(→ Instance)` Glucose Unit | The monomer shared by every starch polymer. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylopectin `(→ Part)` `Building Block` `(→ Instance)` α-1,4 Linkage | The bond that extends a chain — digestible, unlike cellulose's β-1,4. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Amylopectin `(→ Part)` `Building Block` `(→ Instance)` α-1,6 Branch Point | The bond that forks a chain and makes the molecule a dendrimer. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Starch Granule | The semi-crystalline organisation the polymers take in the plant. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Starch Granule `(→ Part)` `Building Block` | Grouping: the structural levels inside a granule. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Part)` `Natural Object` `(→ Instance)` Starch Granule `(→ Part)` `Building Block` `(→ Instance)` Crystalline Lamella | The ordered alternating bands that give granules their birefringence. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Component)` `Mechanism` | Grouping: the interactions that hold the granule. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Component)` `Mechanism` `(→ Instance)` Interchain Hydrogen Bonding | The coupling that makes the granule crystalline and the paste viscoelastic. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Occurrence)` `Natural Process` | Grouping: the transitions water and heat drive. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Occurrence)` `Natural Process` `(→ Instance)` Gelatinisation | Irreversible swelling and loss of crystallinity on heating with water. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Occurrence)` `Natural Process` `(→ Instance)` Retrogradation | Partial re-crystallisation on cooling — the setting of a gel and the staling of bread. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Occurrence)` `Natural Process` `(→ Instance)` Enzymatic Hydrolysis | Cleavage by amylases — the route to digestion and to sugar syrups. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Attribute)` `Property` | Grouping: measurable attributes. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Attribute)` `Property` `(→ Instance)` Amylose-to-Amylopectin Ratio | The single number that most predicts how a starch behaves. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Attribute)` `Property` `(→ Instance)` Gelatinisation Temperature | The temperature at which a given granule loses its order. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Attribute)` `Property` `(→ Instance)` Paste Viscosity | How thick a given starch becomes once cooked. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Starch `(→ Attribute)` `Property` `(→ Instance)` Digestibility | The share the gut can break down, versus the resistant remainder. |
END
---

# Starch

> **Starch** is the storage polysaccharide of plants: granules of glucose polymer laid down in the starchy endosperm of cereal grains and in tubers, and the main way a plant banks its photosynthetic energy. It is not one substance but a **mixture of two polymers** — the essentially linear **amylose** and the heavily branched **amylopectin** — packed together into semi-crystalline granules.

## Formulation

(TBD)

## References

- Staudinger, H. (1920). Über Polymerisation. *Berichte der Deutschen Chemischen Gesellschaft, 53*(6), 1073–1085. https://doi.org/10.1002/cber.19200530627
- Meyer, K. H., & Bernfeld, P. (1940). Recherches sur l'amidon V. L'amylopectine. *Helvetica Chimica Acta, 23*, 875–885.
- Meyer, K. H., Brentano, W., & Bernfeld, P. (1940). Recherches sur l'amidon II. Sur la nonhomogénéité de l'amidon. *Helvetica Chimica Acta, 23*, 845–853.
- Haworth, W. N. (1929). *The constitution of sugars*. E. Arnold.
- Djankpa, F. T., Wiafe, G. A., Boateng, B. N., Tsegah, K. M., Essien-Baidoo, S., Ulanja, M. B., Affram, K. O., Ussif, A. M., Agyeman, D. O., & Asante, G. (2021). Assessment of corn starch as substitute for agarose in DNA gel electrophoresis. *BMC Research Notes, 14*(1), 73. https://doi.org/10.1186/s13104-021-05483-1

## Related

- [Glucose](/view.html?p=notes/nature/life/molecular/glucose.md)
- [Carbohydrate](/view.html?p=notes/nature/life/molecular/carbohydrate.md)
- [Cellulose](/view.html?p=notes/nature/life/molecular/cellulose.md)
- [Gluten](/view.html?p=notes/nature/life/molecular/gluten.md)
- [Enzyme](/view.html?p=notes/nature/enzyme/enzyme.md)
