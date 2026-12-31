---
tags: [note, production, biotechnology, synthetic-biology, technical-domain]
qa:
 - Is synthetic biology a technical domain in its own right, or the engineering wing of genetic engineering?
 - What does "design" mean when the substrate is a living cell that mutates, evolves and resists specification?
 - When does a standard part stop being a part and become a chassis, a circuit, or a cell?
 - Which containment is adequate for an organism whose genome was specified rather than evolved?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **The Synthetic Biology Technical Domain belongs to the `Technical Domain` technical element type — the aggregate of technical elements organised around one technical field, which here is the design and construction of biological systems to specification.**

  It is readable as a `Technical Element Set`: the domain contains standard parts, vectors, DNA synthesis services, chassis strains, circuits, genomes, cell-free systems, measurement instruments, software and governance, all grouped around one engineering capability.

  ```text
  Technical Domain
  └── Synthetic Biology Technical Domain (bounded field: specification → part → circuit → chassis → synthetic cell)
  ```

  It is a domain rather than a single practice because the members are not variations on one technique. DNA synthesis is a chemical and enzymatic service; circuit design is a modelling and characterisation practice; genome synthesis is a large-scale assembly and transplantation programme; the minimal cell is a whole-genome engineering target. The domain is the scope that says what they share and where each begins.

  ### What is this technical instance?

  > A field, not a kit: a design language and a set of construction routes by which a biological function is specified, built into DNA, placed in a cell or cell-free system, measured and revised. Its output is a biological system that behaves as specified — a circuit, a pathway, a chassis, a reduced genome, or a cell whose genome and container were designed.

  The shared commitment is **abstraction under biological constraints**. A part is not a passive component: it has context effects, burden, noise, mutation and evolution. The stack is therefore not the electronic stack. It is a stack with a biology-aware specification at each level:

  - **Part** — a promoter, ribosome-binding site, terminator, coding sequence, regulator or reporter with a characterised behaviour in a defined context.
  - **Device** — a part assembly that performs a simple function, such as a sensor, inverter, switch or output.
  - **Circuit** — a composition of devices with a designed response: toggle, oscillator, feedback loop, logic gate, pulse generator.
  - **Chassis** — the cell that hosts the circuit: a model organism, a genome-reduced strain, a cell-free extract, or a protocell.
  - **System** — the circuit plus chassis plus medium plus containment plus measurement, evaluated as a whole.

  The field also has a strong **infrastructure** layer: DNA synthesis and assembly, sequence libraries, cloning standards, automation, liquid handling, sequencing, fluorescence and mass-spectrometry readouts, and the software that stores designs and connects them to protocols.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one synthetic-biology domain, decomposed at middle depth — the root, its member sets, and the spine that states what the members share (evolution, purpose, reality model, requirements, standards and practices). The synthetic cell is a member set here and has its own note; its contents are not repeated here.
  >
  > Stopping rule: a row is terminal when it names a member set, an era, a purpose, a model, a requirement, a standard, a practice or a capability.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
  >
  > Verbs: a synthesis service *builds* DNA; a part *implements* a device function; a chassis *hosts* a circuit; an assay *measures* a system; a containment *bounds* a release.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Domain` → Synthetic Biology Technical Domain | The engineering field: specify, synthesise, assemble, host, measure and iterate biological systems. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` | Grouping: the member sets of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → DNA Design And Synthesis Set | Sequence design, codon optimisation, gene synthesis, error correction, assembly and libraries: turning a specification into DNA. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → Parts And Circuit Set | Characterised promoters, ribosome-binding sites, terminators, regulators, reporters, logic gates and circuits: the composable layer. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → Chassis And Genome Engineering Set | Model organisms, genome reduction, genome synthesis, recoding, orthogonal systems and continuous evolution: the host as a design object. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → Synthetic Cell And Protocell Set | Minimal cells, genome-reduced cells, protocells, cell-free artificial cells and semi-synthetic cells: the cell itself as the engineering target. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → Metrology And DBTL Set | Measurement, characterisation, sequencing, microscopy, automation and the design–build–test–learn loop. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Element Set` → Biosafety And Governance Set | Containment, auxotrophy, kill switches, screening, dual-use review, regulation and responsible innovation. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` | Grouping: the technical evolution of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Recombinant DNA Era | Restriction enzymes, ligases, plasmids and transformation make DNA a manipulable object. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Circuit Era | The toggle switch and repressilator (2000) show that a designed dynamical behaviour can be built from characterised regulators. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Genome Synthesis Era | Whole-genome synthesis and transplantation (2010) move the design object from a locus to a genome. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Minimal Genome Era | Genome reduction and design (2016) ask how few genes a viable cell needs. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Synthetic Eukaryote Era | The synthetic yeast genome (2017) carries the programme into a eukaryotic chassis. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Evolution` → Automation And Cell-Free Era | DBTL automation, machine learning, cell-free prototyping and bottom-up protocells compress the design cycle and widen the chassis space. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Purpose` | Grouping: the purposes of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Purpose` → Design-To-Specification Purpose | Make a biological system behave as specified rather than as evolved. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Purpose` → Predictability Purpose | Reduce context dependence, noise and burden so that a design can be reused. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Purpose` → Minimality Purpose | Reduce the genome and the system to what the function requires, for understanding and for containment. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` | Grouping: the operative models of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` → Central Dogma And Expression Model | DNA to RNA to protein, with transcription, translation, folding and degradation as the constraints on a design. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` → Growth And Burden Model | The cell's resources are finite; a circuit consumes them, slows growth and changes its own context. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` → Mutation And Evolution Model | A designed genome is still a replicating genome; mutation, selection and escape act on the design. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` → Containment Model | Physical, ecological, genetic and informational barriers that keep a synthetic system inside its intended boundary. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Domain Reality Model` → Measurement Model | What can be observed, at what resolution and with what noise; the design cycle is bounded by the assay. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` | Grouping: the requirements that bound the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` → Viability Requirement | The host must live, grow and divide under the intended conditions. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` → Genetic Stability Requirement | The designed sequence must persist without unacceptable mutation or rearrangement. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` → Orthogonality Requirement | The designed part or circuit must not cross-talk with the host in ways that break the specification. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` → Containment Requirement | The system must remain within its physical, ecological and genetic boundary. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Requirement` → Reproducibility Requirement | The same design and protocol must produce the same behaviour within a stated tolerance. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Standard` | Grouping: the standards and conventions of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Standard` → Synthetic Biology Open Language | SBOL: a machine-readable data model for parts, designs and their provenance. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Standard` → Registry And Part Convention | The characterised-part catalogue and the naming, measurement and composition conventions around it. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Standard` → Biosafety Containment Convention | The facility, organism and information-handling levels that bound work with engineered organisms. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` | Grouping: the practices of the domain. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` → Design-Build-Test-Learn Practice | The iterative cycle that turns a specification into a measured design and back into a revised specification. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` → DNA Assembly Practice | Gibson, Golden Gate, ligation and homologous recombination: the routes from oligonucleotides to a construct. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` → Genome Synthesis And Transplantation Practice | Building a genome in pieces and installing it in a recipient cell. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` → Cell-Free Prototyping Practice | Testing circuits and pathways in extracts before committing them to a living chassis. |
  | `Technical Domain` → Synthetic Biology Technical Domain → `Technical Practice` → Containment Practice | Auxotrophy, kill switches, physical containment and screening as an operating discipline. |
END
---

# Synthetic Biology Technical Domain

> The **Synthetic Biology Technical Domain** is the engineering field that treats biological systems as designable assemblies: DNA sequences are specified, synthesised and assembled; parts are characterised and composed into circuits; circuits are placed in chassis; genomes are reduced, recoded or synthesised; and the result is measured, modelled and iterated. Its defining move is the abstraction of biology into a stack that can be designed, built, tested and learned from.

> It is not simply *genetic engineering with a new name*. Genetic engineering starts from an existing organism and changes a locus; synthetic biology starts from a specification and asks which parts, chassis and genome are required to realise it. The field inherits molecular biology, but its centre of gravity is the design–build–test–learn cycle, the standard part, the synthesised genome and the minimal cell.

It is a `Technical Domain` — a bounded aggregate of technical elements organised around one technical field. The field's operative model — cells, genomes, circuits, growth, evolution and containment — is a separate `Technical Domain Reality Model`, not the domain itself. The synthetic cell itself is treated in [Synthetic Cell](/view.html?p=notes/technica/biotecnica/synthetic-biology/synthetic-cell.md); this note is the field that contains it, not the cell.

## Formulation

(TBD)

## The engineering stack, and where it breaks

The familiar picture is an abstraction hierarchy: DNA → part → device → circuit → chassis → system. The picture is useful because it tells a designer what to specify at each level. It breaks because biology does not respect the interfaces:

- **Context effects.** A promoter characterised in one plasmid behaves differently in another, and differently again in the genome.
- **Burden.** A circuit draws resources from the host, slows growth and changes the selection pressure on the design.
- **Noise.** Gene expression is stochastic; a circuit that works on average may fail in a single cell.
- **Evolution.** A designed sequence is under selection the moment it is alive; function can be lost or redirected.
- **Measurement.** The assay is part of the design. A circuit whose behaviour cannot be measured cannot be reliably engineered.

Synthetic biology's mature practices are responses to these breaks: insulation and insulators, characterised part libraries, burden-aware design, control theory, directed evolution, automation and measurement standards. The field's engineering ambition is real, but it is engineering *under biological resistance*, not engineering on a passive substrate.

## Top-down and bottom-up

The field has two directions of construction, and they meet at the synthetic cell.

- **Top-down.** Start from a living cell, reduce or rewrite its genome, and ask what is sufficient for viability. JCVI-syn1.0 (2010) installed a chemically synthesised *Mycoplasma mycoides* genome in a recipient cell; JCVI-syn3.0 (2016) reduced the genome to 473 genes; the synthetic yeast project (Sc2.0) rebuilt eukaryotic chromosomes.
- **Bottom-up.** Start from molecules and build a cell-like system: liposomes or coacervates containing a reaction mix, a membrane, a metabolism and an information molecule. The protocell is the target, and the question is which functions must be coupled for the system to be called a cell.
- **Semi-synthetic.** Start from a cell and add a designed genome segment, an expanded genetic code, an orthogonal replication system or a synthetic organelle. The host remains biological; the added layer is engineered.

The [Synthetic Cell](/view.html?p=notes/technica/biotecnica/synthetic-biology/synthetic-cell.md) note carries the distinctions, the examples and the open questions. The domain note only records that the synthetic cell is where the top-down and bottom-up programmes meet, and that "synthetic" does not by itself settle whether the result is alive, autonomous, evolvable or safe.

## What is in and what is out

**In:** DNA design and synthesis, standard parts and circuits, chassis and genome engineering, minimal and synthetic cells, cell-free systems, measurement and automation, containment and governance, and the applications that use these capabilities.

**Out:** the natural biology of the host (molecular biology, genetics, cell biology), the industrial scale-up of a particular product (bioprocess engineering), the clinical or agricultural application (medicine, plant breeding), and the economic and social organisation of the field. Those are neighbouring domains or readings, not members of this one.

## Relation

| **Concept** | **Relation** |
| --- | --- |
| [Biotechnology](/view.html?p=notes/technica/biotecnica/biotechnology.md) | The parent technical domain: engineering living substrates from construct to batch |
| [Biotechnica shelf](/view.html?p=notes/technica/biotecnica/readme.md) | The shelf this sub-domain belongs to |
| [Synthetic Cell](/view.html?p=notes/technica/biotecnica/synthetic-biology/synthetic-cell.md) | The cell as the engineering target: top-down, bottom-up and semi-synthetic |
| [Plant Genetic Engineering](/view.html?p=notes/technica/biotecnica/genetic/plant-genetic-engineering.md) | The plant route through the same genetic-engineering stack |
| [Polymerase Chain Reaction](/view.html?p=notes/technica/biotecnica/polymerase-chain-reaction.md) | The amplification technique the construction cycle depends on |
| [Genetic Material](/view.html?p=notes/nature/life/genome/genetic-material.md) | The natural substrate the field rewrites |

## References

- Endy, D. (2005). Foundations for engineering biology. *Nature*, 438(7067), 449–453. — the abstraction hierarchy and the case for standard parts
- Andrianantoandro, E., Basu, S., Karig, D. K., & Weiss, R. (2006). Synthetic biology: new engineering rules for an emerging discipline. *Molecular Systems Biology*, 2, 2006.0028. — the engineering framing
- Cameron, D. E., Bashor, C. J., & Collins, J. J. (2014). A brief history of synthetic biology. *Nature Reviews Microbiology*, 12(5), 381–390. — the field's lineage
- Khalil, A. S., & Collins, J. J. (2010). Synthetic biology: applications come of age. *Nature Reviews Genetics*, 11(5), 367–379. — the application space
- Gardner, T. S., Cantor, C. R., & Collins, J. J. (2000). Construction of a genetic toggle switch in *Escherichia coli*. *Nature*, 403, 339–342. — the toggle switch
- Elowitz, M. B., & Leibler, S. (2000). A synthetic oscillatory network of transcriptional regulators. *Nature*, 403, 335–338. — the repressilator
- Gibson, D. G. et al. (2010). Creation of a bacterial cell controlled by a chemically synthesized genome. *Science*, 329(5987), 52–56. — JCVI-syn1.0
- Hutchison, C. A. et al. (2016). Design and synthesis of a minimal bacterial genome. *Science*, 351(6280), aad6253. — JCVI-syn3.0
- Richardson, S. M. et al. (2017). Design of a synthetic yeast genome. *Science*, 355(6329), 1040–1044. — Sc2.0
- Schwille, P. (2011). Bottom-up synthetic biology: engineering in a tinkerer's world. *Science*, 333(6047), 1252–1254. — the bottom-up programme
- Caschera, F., & Noireaux, V. (2014). Integration of biological parts toward the synthesis of a minimal cell. *Current Opinion in Chemical Biology*, 22, 85–91. — cell-free and minimal-cell construction
- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md) — the schema and permitted link forms
