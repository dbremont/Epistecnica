---
tags: [note, nature, natural-system, biology, building-block, chemistry]
qa:
 - Are carbohydrates defined by composition or by structure?
 - Why is the same formula C₆H₁₂O₆ both glucose and fructose?
 - What turns a sugar into a polymer, and a polymer into a material?
 - Where does the line between carbohydrate and glycoconjugate fall?
 - How does one tell an aldose from a ketose from an old sample?
decomposition: BEGIN
  ### What natural element type does this carbohydrate instance belong to?

  **The carbohydrate class, read as a natural system, belongs to `Ontic Element (→ Kind) Substantive (→ Kind) Natural System` — a bounded family of sugars and their derivatives held together by a shared constitutional motif.**

  Readable secondarily as a `Substance / Matter` when a single member — glucose, starch, cellulose — is the instance under study, which is how the individual notes are typed. Readable as a group of `Building Block`s when the class is considered from the side of the polymers it supplies. Those readings are prose here, not second roots.

  ### What is this natural instance?

  > The defining chemistry is the **carbonyl with hydroxyls beside it**. In an aldose the carbonyl is at the chain end; in a ketose it is one carbon in. Everything else in carbohydrate chemistry follows from what that combination can do: the molecule can close into a ring, the ring can re-open, the ring can react through the carbon the closure created, and two rings can condense to lose water and make a polymer.
  >
  > The ring is where the class divides. A five- or six-membered cyclic hemiacetal forms spontaneously in solution, and the carbon that carries the new hydroxyl — the anomeric carbon — gives every sugar two forms, α and β, which interconvert through the open chain. The anomeric centre is therefore the hinge of the whole family: it decides which polymer forms (**α-1,4** to starch and glycogen, **β-1,4** to cellulose), and it is what distinguishes a reducing sugar from a glycoside.
  >
  > Carbohydrates are organised by size in a way that mirrors their function. **Monosaccharides** are single rings — glucose, fructose, ribose — and they are fuel, signalling molecules and the units of everything larger. **Oligosaccharides** are short chains, and as glycans on proteins and lipids they are recognition marks rather than energy. **Polysaccharides** are long chains — storage in starch and glycogen, structure in cellulose and chitin — and in them the properties that matter belong to packing and to branching rather than to the single unit.
  >
  > Two boundary questions are worth stating because they are usually left implicit. First, "carbohydrate" as a *compositional* label (hydrate of carbon) is wrong often enough to be useless — deoxy sugars and amino sugars are carbohydrates by constitution and not by formula, while some non-carbohydrates share the formula. Structure, not formula, decides. Second, when a sugar is attached to something else — to a protein as a glycoprotein, to a lipid, to a nucleic acid — the carbohydrate is a **component** of a larger element rather than the element itself, and the note on that element owns it.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the class and its members — the constitutional motif, the way size grades it, the ring–chain closure that gives every member its anomeric forms, and the reactions those forms licence. The polymers it supplies, the enzymes that cleave it and the glycoconjugates it decorates are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a sugar class, a linkage, an anomeric form or a reaction whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the single sugar is **micro**; polysaccharides and glycoconjugates are **meso**; carbohydrate-dependent material properties are **macro**. Limitation checklist for the segment: **Scale**, **Partial Observability** (anomeric composition inferred from optical rotation and from enzymes), **Non-Repeatability** (biological samples do not reproduce exactly).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family | Bound root instance: the sugars and their derivatives, held together by one constitutional motif. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` | Grouping: the members, graded by size. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Monosaccharide Set | Single sugar rings: glucose, fructose, ribose and their isomers. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Oligosaccharide Set | Short chains, often the recognition marks of glycoproteins and glycolipids. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Polysaccharide Set | Long chains: the storage and structural glucans and their relatives. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Monosaccharide Set `(→ Part)` `Building Block` | Grouping: the structural features of a single sugar. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Monosaccharide Set `(→ Part)` `Building Block` `(→ Instance)` Carbonyl Centre | The aldehyde or ketone that makes a molecule a carbohydrate at all. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Monosaccharide Set `(→ Part)` `Building Block` `(→ Instance)` Hydroxyl Array | The stereocentres whose arrangement defines which sugar a molecule is. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Part)` `Natural Object` `(→ Instance)` Monosaccharide Set `(→ Part)` `Building Block` `(→ Instance)` Anomeric Carbon | The ring-closure carbon whose α or β orientation propagates into every polymer. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Component)` `Mechanism` | Grouping: the reactions that connect and transform the members. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Component)` `Mechanism` `(→ Instance)` Ring–Chain Mutarotation | The spontaneous opening and closing that equilibrates anomeric forms. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Component)` `Mechanism` `(→ Instance)` Glycosidic Condensation | Loss of water between sugars, the route from monomer to polymer. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Occurrence)` `Natural Process` | Grouping: the transformations the class undergoes. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Occurrence)` `Natural Process` `(→ Instance)` Photosynthetic Fixation | Carbon fixed into three-carbon units and assembled into sugars. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Occurrence)` `Natural Process` `(→ Instance)` Glycosylation | Attachment of sugars to proteins and lipids, making glycoconjugates. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Attribute)` `Property` | Grouping: measurable attributes. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Attribute)` `Property` `(→ Instance)` Anomeric Composition | The α/β balance a sample settles into — what optical rotation measures. |
  | `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Instance)` Carbohydrate Family `(→ Attribute)` `Property` `(→ Instance)` Chain Branching | The structural feature that separates the storage glucans from the structural one. |
END
---

# Carbohydrate

> **Carbohydrates** are the sugars and the polymers built from them: molecules that are, at the level of formula, hydrates of carbon — (CH₂O)ₙ — and at the level of structure, polyhydroxy aldehydes and ketones together with everything derived from them by oxidation, reduction and condensation. The name is a chemical accident; the class is defined by the carbonyl-plus-hydroxyl skeleton, and by the ring that skeleton closes into.

## Formulation

(TBD)

## References

- Fischer, E. (1890). Synthesen in der Zuckergruppe. *Berichte der Deutschen Chemischen Gesellschaft, 23*(2), 2114–2141.
- Haworth, W. N. (1929). *The constitution of sugars*. E. Arnold.
- Haworth, W. N. (1937). *The structure of carbohydrates and of vitamin C* [Nobel lecture, December 11, 1937]. Nobel Foundation.
- Staudinger, H. (1920). Über Polymerisation. *Berichte der Deutschen Chemischen Gesellschaft, 53*(6), 1073–1085. https://doi.org/10.1002/cber.19200530627
- Horton, D. (2013). Carbohydrate nomenclature. In G. C. K. Roberts (Ed.), *Encyclopedia of biophysics* (pp. 232–236). Springer. https://doi.org/10.1007/978-3-642-16712-6_67
- Hopkins, F. G. (1912). Feeding experiments illustrating the importance of accessory factors in normal dietaries. *The Journal of Physiology, 44*(5–6), 425–460. https://doi.org/10.1113/jphysiol.1912.sp001524

## Related

- [Glucose](/view.html?p=notes/nature/life/molecular/glucose.md)
- [Starch](/view.html?p=notes/nature/life/molecular/starch.md)
- [Cellulose](/view.html?p=notes/nature/life/molecular/cellulose.md)
- [Biomolecule](/view.html?p=notes/nature/matter/biomolecule.md)
- [Biopolymer](/view.html?p=notes/nature/life/molecular/biopolymer.md)
