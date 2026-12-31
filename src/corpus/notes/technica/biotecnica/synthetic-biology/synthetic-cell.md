---
tags: [note, production, biotechnology, synthetic-biology, synthetic-cell, technical-element-set]
qa:
 - Is a synthetic cell alive, or only viable? Which functions must be present before the word "cell" is deserved?
 - Is a genome-reduced cell the same kind of object as a liposome-based protocell, or only the same aspiration?
 - What has to be true for a synthetic cell to evolve — and what containment follows if it can?
 - How much of a minimal genome is understood, and how much is a list of genes whose deletion happened to be tolerated?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **The Synthetic Cell belongs to the `Technical Element Set` technical element type — a coherent engineered system assembled from a genome, a container, a reaction mixture, a control layer and a measurement interface.**

  ```text
  Technical Element Set
  └── Synthetic Cell (engineered cell-like system: genome + container + metabolism + control)
  ```

  It is not a `Technical Domain`: the domain is [Synthetic Biology](/view.html?p=notes/technica/biotecnica/synthetic-biology/synthetic-biology.md), and the cell is one of its targets. It is readable as a `Constitutive Technical Object` when the cell is a part of a tissue, consortium or production system; that reading is secondary and is not promoted to a second root.

  ### What is this technical instance?

  > A cell-like system in which the information, the container and the reaction are brought together by design. The top-down route starts with a living cell and removes or rewrites its genome; the bottom-up route starts with molecules and builds a compartment that can transcribe, translate, metabolise and, in the strongest cases, grow and divide; the semi-synthetic route keeps the host and adds an engineered genome segment, genetic code or organelle.

  | **Route** | **Starting point** | **What is designed** | **Examples** |
  | --- | --- | --- | --- |
  | **Top-down** | A living cell | Genome content, sequence or regulation | JCVI-syn1.0 (2010), JCVI-syn3.0 (2016), Sc2.0 synthetic yeast (2017) |
  | **Bottom-up** | Molecules and extracts | Container, reaction mix, information and coupling | Liposome protocells, coacervate compartments, encapsulated TX–TL systems |
  | **Semi-synthetic** | A living host | An added genome segment, expanded code or orthogonal system | Genomically recoded organisms, orthogonal replication, synthetic organelles |

  The three routes are not stages of one pipeline. They answer different questions. Top-down asks what a living cell can do without; bottom-up asks what a cell needs to be assembled; semi-synthetic asks how much foreign machinery a living host can carry without losing its own organisation.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one engineered cell-like system, decomposed into its material parts, its design sets, its evolutionary routes, the requirements that decide viability and safety, the hazards that follow from replication, and the assays that decide whether the claim holds. The synthetic-biology domain is the parent; its member sets are not repeated.
  >
  > Stopping rule: a row is terminal when it names a concrete part, a design set, an era, a requirement, a hazard or an assay.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
  >
  > Verbs: a genome *encodes*; a container *bounds*; a reaction mix *transcribes and translates*; a circuit *regulates*; an assay *measures*; a containment *confines*.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Element Set` → Synthetic Cell | An engineered cell-like system: information, container, reaction, control and measurement brought together by design. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` | Grouping: the material parts of the cell. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Genome | The information molecule: natural, reduced, recoded or synthesised. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Synthetic Genome | A genome assembled from designed sequence and installed in a recipient cell. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Chassis Cell | The living host that supplies the cytoplasmic machinery and the growth programme. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Membrane Container | The lipid, polymer or coacervate boundary that separates the reaction from the medium. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Cytoplasmic Reaction Mix | The transcription, translation, metabolism and energy-supply components inside the container. |
  | `Technical Element Set` → Synthetic Cell → `Constitutive Technical Object` → Genetic Circuit | The regulatory DNA that gives the cell a sensor, switch, oscillator or feedback loop. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` | Grouping: the design sets that constitute the cell. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` → Minimal Gene Set | The genes retained as sufficient for viability under the defined medium and conditions. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` → Genetic Circuit Set | The designed regulatory devices layered on the genome or the extract. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` → Growth Medium Set | The nutrients, salts, energy source and precursors that make the system viable. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` → Containment Set | Auxotrophy, kill switches, physical barriers and information controls that bound the system. |
  | `Technical Element Set` → Synthetic Cell → `Technical Element Set` → Characterization Set | Growth, microscopy, sequencing, fluorescence and biochemical assays that decide what the cell is. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` | Grouping: the routes by which synthetic cells have been made. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` → Synthetic Genome Era | A chemically synthesised bacterial genome transplanted into a recipient cell (JCVI-syn1.0, 2010). |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` → Minimal Genome Era | Genome reduction and design to a minimal gene set (JCVI-syn3.0, 2016). |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` → Synthetic Eukaryote Era | A synthetic yeast genome built chromosome by chromosome (Sc2.0, 2017). |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` → Protocell Era | Liposome and coacervate systems that couple a container, a reaction and an information molecule without a living host. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evolution` → Cell-Free Synthetic Cell Era | Encapsulated TX–TL systems that mimic cell functions and are used to prototype circuits and metabolism. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` | Grouping: the requirements that decide whether the system is a cell. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` → Viability Requirement | The system must maintain itself, grow and, in the stronger claim, divide. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` → Genetic Stability Requirement | The designed information must persist through replication without unacceptable loss or rearrangement. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` → Metabolic Sufficiency Requirement | The reaction mix must supply energy, precursors and the chemistry the genome describes. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` → Containment Requirement | The system must remain inside its physical, ecological and genetic boundary. |
  | `Technical Element Set` → Synthetic Cell → `Technical Requirement` → Measurability Requirement | Growth, gene expression, morphology and failure must be observable enough to support the claim. |
  | `Technical Element Set` → Synthetic Cell → `Technical Hazard` | Grouping: the hazards that follow from making a cell-like system. |
  | `Technical Element Set` → Synthetic Cell → `Technical Hazard` → Containment Breach | Escape of a replicating system from its physical or genetic barrier. |
  | `Technical Element Set` → Synthetic Cell → `Technical Hazard` → Unexpected Fitness | A designed system that survives or outcompetes beyond the conditions it was designed for. |
  | `Technical Element Set` → Synthetic Cell → `Technical Hazard` → Dual-Use Sequence | Sequence or function that can be redirected to harmful use. |
  | `Technical Element Set` → Synthetic Cell → `Technical Hazard` → Measurement Artifact | A readout that mistakes a dead or contaminated system for a living one. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evaluation` | Grouping: the assays that decide the claim. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evaluation` → Growth And Division Assay | Optical density, colony formation, timelapse microscopy and viable counts. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evaluation` → Genome Sequencing Assay | Whole-genome sequencing to confirm the designed sequence and detect rearrangement. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evaluation` → Expression And Metabolism Assay | Fluorescence, mass spectrometry and biochemical assays for the designed function. |
  | `Technical Element Set` → Synthetic Cell → `Technical Evaluation` → Containment Assay | Escape, auxotrophy, kill-switch and environmental-survival tests. |
END
---

# Synthetic Cell

> A **synthetic cell** is a cell-like system whose genome, container, metabolism or control has been designed rather than inherited whole. The term covers three different objects: a living cell whose genome has been reduced or synthesised (top-down), a membrane-bound reaction system built from molecules (bottom-up), and a cell that carries an engineered layer inside an otherwise biological host (semi-synthetic). The shared ambition is to make the cell a specification, not only a discovery.

> The boundaries are not settled by the word. A minimal cell is not necessarily a synthetic cell; a protocell is not necessarily alive; a genome-reduced bacterium is still a bacterium. The note records the distinctions instead of collapsing them.

It is a `Technical Element Set` — the cell as an engineered assembly of genome, container, reaction mix, control and measurement — readable as a `Constitutive Technical Object` when it is used as a component of a larger system. The primary type is the set; the "object" reading is kept as prose so that the cell is not typed twice.

## Formulation

(TBD)

## Three routes, one word

### Top-down: the genome as a design object

JCVI-syn1.0 (2010) assembled a *Mycoplasma mycoides* genome from chemically synthesised pieces and transplanted it into a recipient cell; the resulting cell was controlled by the synthetic genome. JCVI-syn3.0 (2016) reduced the genome to 473 genes, a minimal set for growth in rich medium, while leaving a substantial fraction of genes with no known function. The synthetic yeast project (Sc2.0, 2017) moved the same ambition into a eukaryote, rebuilding chromosomes with design features such as loxP sites and removable regions.

The top-down route produces a living cell, but not a cell understood from first principles. A minimal genome is an empirical set: genes are removed until viability fails, and the remaining list includes genes whose role is unknown. The result is a platform for asking what each gene does, not a proof that the list is sufficient in every environment.

### Bottom-up: the cell as an assembled system

The bottom-up route builds a cell-like system from a container and a reaction. A liposome or coacervate encloses a transcription–translation mix, a template, energy and precursors; the system can express a protein, sense a signal or, in the strongest cases, grow and divide. The programme has produced synthetic cells that synthesize proteins, replicate DNA and communicate, but the coupling of metabolism, information and division remains the hard problem.

The cell-free route is the bridge. An extract can be encapsulated, its gene circuits tested and its metabolism modelled without the complication of a living host. It is not yet a cell, but it is where the bottom-up design rules are tested.

### Semi-synthetic: the host with an engineered layer

Semi-synthetic cells keep a living host and add a designed layer: a genomically recoded organism with an expanded genetic code, an orthogonal replication system, a synthetic organelle or a circuit that does not cross-talk with the host. The route is the most immediately useful for production; it is also the route that stretches the word "synthetic" furthest, because most of the cell remains evolved rather than designed.

## What is not settled

- **Alive vs viable.** A system that maintains itself and grows is not necessarily able to divide, evolve or persist. The word "cell" carries functions that the minimal systems do not all have.
- **Minimal vs understood.** A reduced genome is a list of genes that survived deletion, not a complete explanation of the cell. Unknown genes remain, and the minimal set depends on the medium.
- **Autonomy.** A protocell that depends on a supplied extract is not autonomous in the way a bacterium is. Autonomy is a threshold, not a binary property.
- **Evolution and containment.** A replicating system can mutate and escape its design; the containment question arrives with replication, not after it.
- **Ethics and governance.** The creation of a cell-like system raises questions about biosafety, biosecurity, ownership and the meaning of life that the technical note cannot settle. The governance set in the parent domain is where those questions are handled.

## Relation

| **Concept** | **Relation** |
| --- | --- |
| [Synthetic Biology](/view.html?p=notes/technica/biotecnica/synthetic-biology/synthetic-biology.md) | The domain that contains the synthetic cell as one of its targets |
| [Biotechnology](/view.html?p=notes/technica/biotecnica/biotechnology.md) | The parent engineering field: living substrates from construct to batch |
| [Biotechnica shelf](/view.html?p=notes/technica/biotecnica/readme.md) | The shelf this note belongs to |
| [Genetic Material](/view.html?p=notes/nature/life/genome/genetic-material.md) | The natural information molecule the synthetic genome imitates |
| [Cell](/view.html?p=notes/nature/life/cell/cell.md) | The natural cell the synthetic cell is measured against |
| [Polymerase Chain Reaction](/view.html?p=notes/technica/biotecnica/polymerase-chain-reaction.md) | The amplification step in constructing and checking a synthetic genome |

## References

- Gibson, D. G. et al. (2010). Creation of a bacterial cell controlled by a chemically synthesized genome. *Science*, 329(5987), 52–56. — JCVI-syn1.0
- Hutchison, C. A. et al. (2016). Design and synthesis of a minimal bacterial genome. *Science*, 351(6280), aad6253. — JCVI-syn3.0
- Richardson, S. M. et al. (2017). Design of a synthetic yeast genome. *Science*, 355(6329), 1040–1044. — Sc2.0
- Schwille, P. (2011). Bottom-up synthetic biology: engineering in a tinkerer's world. *Science*, 333(6047), 1252–1254. — the bottom-up programme
- Caschera, F., & Noireaux, V. (2014). Integration of biological parts toward the synthesis of a minimal cell. *Current Opinion in Chemical Biology*, 22, 85–91. — cell-free construction
- Göpfrich, K., Platzman, I., & Spatz, J. P. (2018). Mastering complexity: towards bottom-up construction of multifunctional eukaryotic synthetic cells. *Trends in Biotechnology*, 36(9), 938–951. — bottom-up synthetic cells
- Adamala, K. P., Martin-Alarcon, D. A., Guthrie-Honea, K. R., & Boyden, E. S. (2017). Engineering genetic circuit interactions within and between synthetic minimal cells. *Nature Chemistry*, 9, 431–439. — communication between synthetic cells
- van Nies, P. et al. (2018). Self-replication of DNA by its encoded proteins in liposome-based synthetic cells. *Nature Communications*, 9, 1583. — replication in a protocell
- Xu, C., Hu, S., & Chen, X. (2016). Artificial cells: from basic science to applications. *Materials Today*, 19(9), 516–532. — the artificial-cell review
- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md) — the schema and permitted link forms
