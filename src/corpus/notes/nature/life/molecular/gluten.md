---
tags: [note, nature, substance-matter, biology, biochemistry, food, matter]
qa:
 - Is gluten a protein, or a mixture of proteins?
 - Why does wheat dough hold gas when rye, rice or maize dough does not?
 - Which fraction gives gluten its elasticity and which gives its extensibility?
 - Why is gluten harmless to most people and pathogenic to some?
 - What determines whether a cereal contains gluten?
decomposition: BEGIN
  ### What natural element type does this gluten instance belong to?

  **Gluten, read as a substance, belongs to `Ontic Element (→ Kind) Substance (→ Kind) Substance / Matter` — a stuff-kind individuated by composition.**

  Readable secondarily as a `Natural System`: the network is not a single molecule but an entangled and disulfide-bonded assembly of many proteins, with a recognizable internal structure and emergent mechanical behaviour. Readable again as a **mixture**: the substance is a blend of two functional protein families rather than one chemical species. Those readings are prose here, not second roots.

  ### What is this natural instance?

  > Gluten is not one protein. The proteins it comprises are the cereal **storage proteins** deposited in the starchy endosperm during grain development; they survive milling and, once flour meets water, they are brought together into one continuous network. Cereal chemistry sorts them by solubility into the **Osborne fractions** — albumins, globulins, gliadins and glutenins — and gluten is built from the last two.
  >
  > The two fractions do different work. **Gliadins** are monomeric, hydrated they have little elasticity and are poorly cohesive: they lower the viscosity of the network and let it extend. **Glutenins** are polymeric, linked by intermolecular disulfide bonds and, in wheat, in a wide range of molecular weights; they are cohesive and elastic and are what makes dough strong. The **high-molecular-weight subunits of glutenin** are the elastic backbone of the network, and their amount and type are the strongest single determinants of breadmaking quality. The glutamine-rich repetitive sequences at the centre of those subunits form long arrays of interchain hydrogen bonds, which is one proposed route by which the network stores elastic energy.
  >
  > Gluten exists across the **Triticeae** — wheat, barley and rye — but wheat is the only cereal whose gluten gives dough of baking quality. The composition of the network, not just the presence of storage proteins, is what carries the property.
  >
  > Two uses of the name are distinct and should not be conflated. **Gluten as substrate** — the washed-out network just described — is what cereal chemistry measures. **Gluten as dietary exposure** — the storage-protein fraction of wheat, barley and rye that a person ingests — is what clinical medicine means, and it is the exposure behind gluten-related disorders. The gluten-related disorders are a clinical family, defined by consensus, not a single disease: coeliac disease is an immune-mediated enteropathy in genetically predisposed individuals, and non-coeliac gluten sensitivity is a distinct presentation in people without coeliac disease or wheat allergy. "Gluten intolerance" is a discouraged term; "gluten-related disorders" is the umbrella.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the hydrated protein network as a material — its constituent proteins, the bonds and entanglements that hold it, the mechanical properties those produce, and the processing steps that build it from flour. The wheat grain that synthesizes the storage proteins, the dough as a whole, and the baker's ovens are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a protein family, a bond class, a measurable property, or a processing step whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the constituent proteins are **micro**; the network and its mechanical properties are **meso**; loaf-level baking performance is **macro**. Limitation checklist for the segment: **Many-Body coupling** (a network of thousands of chains), **Scale**, **Partial Observability** (single-molecule behaviour inferred from bulk rheology), **Non-Repeatability** (vintage, weather and cultivar enter every batch).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten | Bound root instance: the viscoelastic protein network of cereal flour hydrated with water. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` | Grouping: the protein families whose entanglement constitutes the network. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Gliadin Set | Monomeric prolamins; they carry viscosity and extensibility. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set | Polymeric glutelins; they carry cohesion and elasticity. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set `(→ Part)` `Building Block` | Grouping: compositional units of the polymer. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set `(→ Part)` `Building Block` `(→ Instance)` High-Molecular-Weight Subunit Set | The elastic backbone of the network; their amount and type govern dough strength. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set `(→ Part)` `Building Block` `(→ Instance)` Low-Molecular-Weight Subunit Set | Smaller subunits that build the aggregates linked to dough strength. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set `(→ Part)` `Building Block` `(→ Instance)` High-Molecular-Weight Subunit Set `(→ Has)` `Substance / Matter` | Grouping: the stuff a subunit is made of. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Part)` `Natural Object` `(→ Instance)` Glutenin Set `(→ Part)` `Building Block` `(→ Instance)` High-Molecular-Weight Subunit Set `(→ Has)` `Substance / Matter` `(→ Instance)` Glutamine-Rich Repetitive Domain | Central sequence whose interchain hydrogen bonds are one proposed source of gluten elasticity. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Component)` `Mechanism` | Grouping: the interactions that hold the network together. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Component)` `Mechanism` `(→ Instance)` Interchain Disulfide Bonding | Covalent links within and between glutenin chains; the network's permanent connectivity. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Component)` `Mechanism` `(→ Instance)` Chain Entanglement | Physical interpenetration of the polymer chains, generation-dependent and reversible. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Component)` `Mechanism` `(→ Instance)` Hydrogen Bonding | Non-covalent association along the repetitive domains and the gliadin backbone. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Attribute)` `Property` | Grouping: measurable attributes of the network. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Attribute)` `Property` `(→ Instance)` Elasticity | The elastic modulus by which the network stores deformation energy. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Attribute)` `Property` `(→ Instance)` Extensibility | How far the network stretches before it ruptures. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Attribute)` `Property` `(→ Instance)` Strain Hardening | The rise in resistance to extension as the network deforms — the property that stabilises gas cells. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Occurrence)` `Natural Process` | Grouping: the transformations that build and set the network. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Occurrence)` `Natural Process` `(→ Instance)` Hydration and Network Formation | Dough mixing brings the flour proteins together into one continuous matrix. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Occurrence)` `Natural Process` `(→ Instance)` Heat-Induced Aggregation | Baking oxidises sulfhydryls and drives sulfhydryl–disulfide interchange, setting the network. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Gluten `(→ Occurrence)` `Natural Process` `(→ Instance)` Proteolytic Trimming | Digestion releases peptide fragments — the form in which the immune system meets gluten. |
END
---

# Gluten

> A **gluten** is the viscoelastic protein network that remains when the starch and soluble matter of a cereal flour are washed away with water — in wheat some 75% protein on a dry weight basis, the rest starch and lipids. It is the network that lets wheat dough hold gas, and therefore the substance behind leavened bread.

## Formulation

(TBD)

## References

- Beccari, J. B. (1745). *De frumento*. *De Bononiensi Scientiarum et Artium Instituto atque Academia Commentarii*, 2(1), 122–127.
- Beccari, J. B. (1728). Original investigations on the isolation of gluten from wheat. [Unverified]
- Ritthausen, H. (1866). Ueber das Gliadin, ein neues Proteïn aus dem Weizen. [Unverified]
- Osborne, T. B. (1909). *The vegetable proteins*. Longmans, Green.
- Shewry, P. R., Halford, N. G., Belton, P. S., & Tatham, A. S. (2002). The structure and properties of gluten: An elastic protein from wheat grain. *Philosophical Transactions of the Royal Society B: Biological Sciences, 357*(1418), 133–142. https://doi.org/10.1098/rstb.2001.1024
- Wieser, H., Koehler, P., & Scherf, K. A. (2023). Chemistry of wheat gluten proteins: Qualitative composition. *Cereal Chemistry, 100*(1), 23–35. https://doi.org/10.1002/cche.10572
- Ludvigsson, J. F., Leffler, D. A., Bai, J. C., Biagi, F., Fasano, A., Green, P. H. R., Hadjivassiliou, M., Kaukinen, K., Kelly, C. P., Leonard, J. N., Lundin, K. E. A., Murray, J. A., Sanders, D. S., Walker, M. M., Zingone, F., & Ciacci, C. (2013). The Oslo definitions for coeliac disease and related terms. *Gut, 62*(1), 43–52. https://doi.org/10.1136/gutjnl-2011-301346
- Lebwohl, B., Ludvigsson, J. F., & Green, P. H. R. (2015). Celiac disease and non-celiac gluten sensitivity. *BMJ, 351*, h4347. https://doi.org/10.1136/bmj.h4347

## Related

- [Protein](/view.html?p=notes/nature/life/molecular/protein.md)
- [Enzyme](/view.html?p=notes/nature/enzyme/enzyme.md)
- [Biomolecule](/view.html?p=notes/nature/matter/biomolecule.md)
