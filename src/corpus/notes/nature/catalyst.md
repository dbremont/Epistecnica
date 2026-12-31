---
tags: [note, nature, substance-matter, chemistry, catalyst]
decomposition: BEGIN
  ### What natural element type does this natural instance belong to?

  **A catalyst, read as a natural instance, belongs to `Ontic Element (→ Kind) Substance (→ Kind) Substance / Matter` — a material bearer defined by the role it plays in a reaction, not by its composition.**

  Every catalyst is a material particular: a metal surface, an oxide particle, an acid molecule, a coordination complex, a folded protein, a semiconductor. What makes it a catalyst is not what it is made of but what it does: it provides a lower-energy path, is regenerated, and leaves the equilibrium unchanged. The class is therefore functional rather than compositional; the same substance can be a catalyst in one reaction and a reactant or an inert material in another.

  Readable secondarily as a `Natural Object` when one catalyst body — a pellet, a particle, an electrode, a single molecule — is counted, and as a `Mechanism` when the catalytic means is considered. Those readings stay prose here, not second roots.

  It is **not** a `Process`: catalysis is the process the substance runs, and a catalyst can sit unchanged between turnovers. It is **not** a `Property`: activity and selectivity are properties of the catalyst. It is **not** an `Agent`: the catalyst has no intention; it participates in the reaction.

  ### What is this natural instance?

  > The IUPAC definition is kinetic: a catalyst increases the rate of a reaction without modifying the overall standard Gibbs energy change; the process is catalysis, and the catalyst is both a reactant and a product of the reaction. The last clause is the precise one: the catalyst participates in the mechanism and is regenerated, so it appears on both sides of the summed equation and its net consumption over a turnover is zero.
  >
  > The definition is not compositional. A catalyst can be a transition metal, a metal oxide, a zeolite, an acid, a coordination complex, an enzyme, a ribozyme, a semiconductor or a surface defect. What the examples share is a **catalytic site** — a local arrangement that binds the reactants, stabilises the transition state and releases the products — and a **turnover**, the cycle that returns the site to its initial state.
  >
  > Two boundaries are easy to miss. A catalyst does not change the equilibrium position or the equilibrium constant; it accelerates the forward and reverse reactions toward the same equilibrium. And a catalyst is not necessarily permanent: it can be poisoned, fouled, sintered or leached, so “not consumed” is an idealisation over one turnover, not a guarantee over the catalyst's life. IUPAC also notes that when an added substance is actually consumed, it is properly an **activator**, not a catalyst.
  >
  > Examples: the promoted iron catalyst of the Haber–Bosch process; the platinum–palladium–rhodium washcoat of a catalytic converter; zeolites in fluid catalytic cracking; Wilkinson's rhodium complex for homogeneous hydrogenation; catalase and the other enzymes; titanium dioxide under ultraviolet light; platinum at the cathode of a hydrogen fuel cell.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: one catalyst — its material body, the catalytic site and its optional support, promoters and cocatalysts, the mechanism the site provides, the turnover and deactivation processes it runs, the properties that follow, and the environment in which it operates. The reactants, products, reactor and process design are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a structural feature, a catalytic mechanism, a process step, a property, or a constraint whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the active site, the elementary step and the turnover are **micro**; the catalyst body, the support and the measured activity are **meso**; the reactor and the process are **macro**. Limitation checklist for the segment: **Many-Body coupling** (the site is embedded in a surface, a ligand shell or a solvent), **Partial Observability** (active sites and transition states are inferred; operando probes perturb them), **Non-Repeatability** (single turnovers are stochastic and deactivation is history-dependent), **Scale**, **Measurement Disturbance**.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst | Bound root instance: a substance that accelerates a reaction and is regenerated over a turnover. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Part)` `Natural Object` | Grouping: the material constituents of the catalyst. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Part)` `Natural Object` `(→ Instance)` Catalytic Body | The particle, pellet, membrane, electrode or molecular framework that presents the active interface. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Part)` `Natural Object` `(→ Instance)` Catalytic Site | The local arrangement — metal atoms, acid–base sites, defects, ligands — where the reaction is accelerated. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Part)` `Natural Object` `(→ Instance)` Support or Carrier | The high-surface-area material that disperses and stabilises the active phase; absent for unsupported and homogeneous catalysts. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Part)` `Natural Object` `(→ Instance)` Promoter or Cocatalyst | A second substance that improves the catalyst: a promoter modifies it without running the main cycle, a cocatalyst participates in the cycle. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Component)` `Mechanism` | Grouping: the catalytic means the site provides. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Component)` `Mechanism` `(→ Instance)` Alternative Reaction Pathway | The lower-energy route the catalyst opens; the origin of the rate acceleration. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Component)` `Mechanism` `(→ Instance)` Transition-State Stabilization | Binding the activated complex more strongly than the ground state, which lowers the barrier. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Component)` `Mechanism` `(→ Instance)` Adsorption and Activation | Binding reactants and weakening the bonds that must break, the characteristic first step of heterogeneous and enzymatic catalysis. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Occurrence)` `Natural Process` | Grouping: the processes the catalyst runs or undergoes. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Occurrence)` `Natural Process` `(→ Instance)` Catalysis | The acceleration of the reaction by the catalyst — the [catalysis](/view.html?p=notes/nature/catalysis.md) process. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Occurrence)` `Natural Process` `(→ Instance)` Catalytic Turnover | One cycle of reactant binding, chemical conversion, product release and site regeneration. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Occurrence)` `Natural Process` `(→ Instance)` Deactivation | Loss of activity by poisoning, fouling, sintering, leaching or phase change. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Attribute)` `Property` | Grouping: the properties that characterise the catalyst. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Attribute)` `Property` `(→ Instance)` Activity | The rate per site or per mass under specified conditions. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Attribute)` `Property` `(→ Instance)` Selectivity | The preference for a desired product among the possible products. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Attribute)` `Property` `(→ Instance)` Stability | Resistance to deactivation over the catalyst's life. Meso. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Attribute)` `Property` `(→ Instance)` Turnover Frequency and Turnover Number | TOF is turnovers per site per time; TON is the total turnovers before deactivation. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Situation)` `Environment` | Grouping: the conditions the catalyst works in. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Situation)` `Environment` `(→ Instance)` Reaction Medium | Gas, liquid, supercritical fluid, aqueous solution, electrolyte or membrane. Macro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Bound)` `Constraint` | Grouping: what a catalyst cannot do. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Bound)` `Constraint` `(→ Instance)` Thermodynamic Equilibrium | The catalyst cannot change the equilibrium constant or the overall Gibbs energy change. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Bound)` `Constraint` `(→ Instance)` Catalyst Conservation | The catalyst must be regenerated for the cycle to count as catalysis; net consumption makes it an activator. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Bound)` `Constraint` `(→ Instance)` Activation Barrier | The reaction must still clear a barrier; the catalyst lowers it, it does not remove it. Micro. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Catalyst `(→ Bound)` `Constraint` `(→ Instance)` Deactivation Limit | Activity decays by poisoning, fouling, sintering or leaching; the operating window is bounded by that decay. Meso. |
END
---

# Catalyst

> A **catalyst** is a substance that increases the rate of a reaction by opening an alternative pathway of lower activation energy, and is regenerated at the end of each turnover. It changes the rate, not the equilibrium: the overall standard Gibbs energy change of the reaction is unchanged. The process is **catalysis**; the substance that runs it is the catalyst.

## Formulation

(TBD)

## Types

| Type | Phase relation | Example | What distinguishes it |
| --- | --- | --- | --- |
| **Homogeneous** | Catalyst and reactants in one phase | Acid-catalysed esterification; Wilkinson's rhodium complex | Molecular site; easy to study; separation is the hard part |
| **Heterogeneous** | Catalyst in a separate phase, usually a solid | Fe/K₂O/Al₂O₃ in ammonia synthesis; Pt/Pd/Rh in a catalytic converter; zeolites in cracking | Surface site; easy to separate; heat and mass transport limit the rate |
| **Biological** | Enzyme or ribozyme in an aqueous cell | Catalase; amylase; ribozymes | Specific, regulated, and active at ambient temperature and pressure |
| **Electrocatalytic** | Electrode surface driven by an applied potential | Pt for oxygen reduction; NiFe layered hydroxide for oxygen evolution | Electron transfer; the overpotential is the price of the rate |
| **Photocatalytic** | Semiconductor excited by light | TiO₂ for pollutant oxidation; photoelectrodes | Electron–hole pairs; the band gap sets the usable spectrum |
| **Phase-transfer** | Catalyst transports an ion between phases | Quaternary ammonium salts in biphasic synthesis | Solubility bridge rather than a reaction site |

> **Autocatalysis** and **intramolecular catalysis** are kinetic cases, not separate material types: in the first a product catalyses its own formation; in the second a group on the reactant catalyses the reaction. Both fall under the IUPAC definition of catalysis, not under a new kind of catalyst.

## Catalyst, catalysis, mechanism

| Term | What it names | Relation to the catalyst |
| --- | --- | --- |
| **Catalyst** | The substance that accelerates the reaction and is regenerated | The bearer of the role |
| **Catalysis** | The process of acceleration | What the catalyst does |
| **Catalytic mechanism** | The sequence of elementary steps and the means by which the barrier is lowered | How the catalyst does it |
| **Support** | The material that disperses and stabilises the active phase | Not the catalyst itself |
| **Promoter** | A substance that improves the catalyst without running the main cycle | A modifier |
| **Cocatalyst** | A second catalyst that participates in the cycle | A partner |
| **Inhibitor or poison** | A substance that reduces or destroys activity | The opposite of a promoter |
| **Reactant** | A species consumed in the reaction | Not regenerated; the catalyst is |

## References

- IUPAC. *Compendium of Chemical Terminology* (the “Gold Book”), 2nd ed. (1997), entries “catalyst” (C00876) and “catalysis” (C00877). [C00876](https://goldbook.iupac.org/terms/view/C00876) · [C00877](https://goldbook.iupac.org/terms/view/C00877).
- Atkins, P., & de Paula, J. *Physical Chemistry*. 10th ed. Oxford University Press, 2014.
- Chorkendorff, I., & Niemantsverdriet, J. W. *Concepts of Modern Catalysis and Kinetics*. Wiley-VCH, 2003.
- Boudart, M., & Djéga-Mariadassou, G. *Kinetics of Heterogeneous Catalytic Reactions*. Princeton University Press, 1984.
- Hagen, J. *Industrial Catalysis: A Practical Approach*. 3rd ed. Wiley-VCH, 2015.
- [Catalysis](/view.html?p=notes/nature/catalysis.md) — the process.
- [Reaction](/view.html?p=notes/nature/reaction.md) — the transformation the catalyst accelerates.
- [Chemical Synthesis](/view.html?p=notes/nature/chemical-synthesis.md) — the practice.
- [Catalytic Reforming](/view.html?p=notes/nature/catalytic-reforming.md) — an industrial catalytic process.
- [Enzyme](/view.html?p=notes/nature/enzyme/enzyme.md) — the biological catalyst.
- [Transformation of Matter](/view.html?p=notes/nature/matter/change.md) — the activation barrier the catalyst lowers.
- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md)
