---
tags: [note, nature, substance-matter, biology, chemistry, alkaloid, pharmacology]
qa:
 - Is scopolamine a medicine, a poison or a weapon — and does the answer depend on the dose or on the intention?
 - Why does the same molecule calm a seasick passenger and erase a victim's memory?
 - The plant makes hyoscyamine and then epoxidises it. What does the extra oxygen buy?
 - How much of the "devil's breath" story is pharmacology and how much is folklore?
decomposition: BEGIN
  ### What natural element type does this scopolamine instance belong to?

  **Scopolamine, read as a substance, belongs to `Ontic Element (→ Kind) Substance (→ Kind) Substance / Matter` — a stuff-kind individuated by composition.**

  Readable secondarily as a `Building Block`: at the level of the tropane alkaloid class it is the epoxidised member that the plant derives from hyoscyamine, and the scaffold from which the semisynthetic anticholinergics descend. Readable again as an `Entity` when one molecule is counted — a ligand at a receptor, a molecule in a patch. Those readings are prose here, not second roots.

  ### What is this natural instance?

  > The molecule is **tropine esterified with tropic acid**, with an oxygen bridge across carbons 6 and 7 of the tropane ring. That epoxide is the whole structural difference from atropine/hyoscyamine, and it is enough to change the pharmacology: scopolamine crosses into the central nervous system more readily and produces sedation and amnesia at doses where atropine mostly produces peripheral dryness and tachycardia.

  > In pure form it is a viscous, colourless to pale-yellow liquid or a white crystalline solid as the salt, with a bitter taste, a pKa near 7.6 at the tertiary amine, and enough lipophilicity at physiological pH to pass the blood–brain barrier. It is optically active: the natural enantiomer is (−)-scopolamine, and the synthetic racemate is a different, less potent substance.

  > **Where it comes from.** The tropane skeleton is built from **ornithine** through putrescine to tropinone and tropine; the tropic acid moiety comes from **phenylalanine** through phenylpyruvate. The two are esterified to **hyoscyamine**, and a dioxygenase — hyoscyamine 6β-hydroxylase — hydroxylates and then epoxidises the ring to give scopolamine. The plant therefore makes the less CNS-active alkaloid first and the more CNS-active one second, and stores both in the same tissues.

  > **What it does.** It is a competitive **antagonist at all five muscarinic acetylcholine receptor subtypes**, with little selectivity between them. In the periphery that produces the familiar anticholinergic set: dry mouth, mydriasis and cycloplegia, tachycardia, reduced secretions, urinary retention and constipation. In the brain it produces sedation, suppression of nausea and vomiting through the vestibular and area-postrema pathways, and — the effect that defines its reputation — a profound **anterograde amnesia**, so that events during the drug's action are not laid down as memory.

  > **The therapeutic uses follow the receptor, not the plant.** Transdermal scopolamine, delivering about a milligram over three days behind the ear, is a standard prophylaxis for motion sickness and a postoperative antiemetic; the same drug is used to dry secretions in palliative care, and occasionally for mydriasis. Its central penetration is the reason it is preferred over atropine for nausea, and the reason its adverse effects are central as well as peripheral.

  > **Overdose and the crime narrative.** At high dose the anticholinergic toxidrome appears — delirium, agitation, hallucinations, hyperthermia, mydriasis, tachycardia, urinary retention — and the antidote is **physostigmine**, a reversible cholinesterase inhibitor that crosses the blood–brain barrier. The crime association is real but narrower than the folklore: scopolamine can produce compliance and amnesia, and it has been used in robberies and assaults, principally in Colombia, where the story is known as *burundanga*; the tales of a blow to the face or a handshake that empties a victim's will are not pharmacology, and the drug's own emetic and sedative effects limit how reliably it can be administered without the victim noticing before the amnesia takes hold.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the molecule — the tropane ring, its ester and its epoxide, the stereocentres that fix its identity, the pathways that build it, the receptors it blocks, and the measurable properties by which it is identified. The plants that make it, the patients who take it and the receptors it occupies are related elements, not parts.
  >
  > Stopping rule: a row is terminal when it names a structural feature, a pathway, a receptor-mediated process, or a measurable attribute whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: the molecule is **micro**; the plant, the receptor population and the therapeutic or toxic dose are **meso**. Limitation checklist for the segment: **Complexity** (five receptor subtypes, one stereocentre and two protonation states), **Nonlinearity** (peripheral effects and central effects appear at different doses), **Uncertainty** (the reported crime doses and the lethal threshold are poorly evidenced), **Partial Observability** (central receptor occupancy is inferred from behaviour and binding data, never seen).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine | Bound root instance: the tropane alkaloid C₁₇H₂₁NO₄. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` | Grouping: the structural features that constitute the molecule. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Tropane Ring | The bicyclic tropine skeleton carrying the ester and the tertiary amine. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Tropic Acid Moiety | The phenyl-substituted acid esterified onto the tropine, shared with atropine and hyoscyamine. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Epoxide Bridge | The oxygen across carbons 6 and 7 — the single feature that distinguishes scopolamine from hyoscyamine and raises its central penetration. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Tertiary Amine | The tropane nitrogen: protonated at physiological pH, and the site whose charge governs distribution. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Ester Linkage | The ester bond that the body and the plant can hydrolyse; its cleavage ends the molecule's activity. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Part)` `Natural Object` `(→ Instance)` Chiral Centres | The three stereocentres that fix (−)-scopolamine apart from its mirror image and its epimers. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` | Grouping: the transformations that build and dismantle it. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` `(→ Instance)` Tropane Biosynthesis | Ornithine to putrescine to tropinone to tropine — the skeleton the plant builds in its roots. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` `(→ Instance)` Tropic Acid Biosynthesis | Phenylalanine to phenylpyruvate to tropic acid — the aromatic half of the ester. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` `(→ Instance)` Hyoscyamine 6β-Hydroxylase | The dioxygenase that hydroxylates and epoxidises hyoscyamine into scopolamine — the step that creates the drug's central character. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` `(→ Instance)` Muscarinic Antagonism | Competitive blockade of M1–M5 receptors, the single mechanism behind every therapeutic and toxic effect. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Component)` `Mechanism` `(→ Instance)` Hepatic Ester Hydrolysis | CYP3A4-mediated metabolism and ester cleavage, setting the duration of action. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Occurrence)` `Natural Process` | Grouping: the processes the molecule enters. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Occurrence)` `Natural Process` `(→ Instance)` Antiherbivore Defence | The plant's use: a neurotoxin that makes the leaf unpalatable to insects and grazers. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Occurrence)` `Natural Process` `(→ Instance)` Vestibular Suppression | Blockade of the muscarinic link in the vestibular and area-postrema pathways — the antiemetic effect. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Occurrence)` `Natural Process` `(→ Instance)` Anterograde Amnesia | Failure to lay down new memory during the drug's action — the effect that defines its reputation. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Occurrence)` `Natural Process` `(→ Instance)` Anticholinergic Toxidrome | The high-dose syndrome — delirium, hyperthermia, tachycardia, retention — reversed by physostigmine. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` | Grouping: measurable attributes. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Molecular Formula | C₁₇H₂₁NO₄, molar mass 303.35 g·mol⁻¹ — the identity card of the substance. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Basicity | pKa ≈ 7.6 at the tropane nitrogen, so the molecule is partly protonated at blood pH. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Lipophilicity | The epoxide and the uncharged fraction raise brain penetration above atropine's — the reason for its central effects. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Receptor Affinity | Sub-nanomolar to nanomolar affinity at muscarinic subtypes, without meaningful selectivity between them. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Half-Life and Duration | Plasma half-life of several hours; the transdermal system delivers for about seventy-two. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Therapeutic Dose | About a milligram transdermally over three days; the peripheral effects appear well below the central ones. |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Scopolamine `(→ Attribute)` `Property` `(→ Instance)` Toxicity | A narrow margin between therapeutic and deliriant dose, with a lethal threshold that is quoted more confidently than it is evidenced. |
END
---

# Scopolamine

> **Scopolamine** — **hyoscine** — is the tropane alkaloid C₁₇H₂₁NO₄: a tropine ring carrying a tropic-acid ester and an epoxide bridge, and the least selective of the classical muscarinic antagonists. It is the alkaloid of *Scopolia*, *Datura*, *Hyoscyamus* and *Brugmansia*, the active principle of the transdermal motion-sickness patch, and the drug whose ability to produce sedation and dense anterograde amnesia has made it a byword for drug-facilitated crime.

## Formulation

(TBD)

## Sources and Pharmacology

| Plant | Alkaloid content | Note |
| --- | --- | --- |
| ***Scopolia carniolica*** | Hyoscyamine and scopolamine in root and leaf | The plant that gave the molecule its name; the classic European source. |
| ***Datura stramonium*** | Scopolamine and hyoscyamine in seed and leaf | The jimsonweed of anticholinergic poisonings and deliberate intoxication. |
| ***Hyoscyamus niger*** | Hyoscyamine dominant, scopolamine present | Henbane; the classical European poison and medicine. |
| ***Brugmansia*** species | Scopolamine dominant in some species | The South American tree datura associated with *burundanga* reports. |
| ***Duboisia*** species | Scopolamine-rich | The commercial leaf source for pharmaceutical extraction. |

| Property | Value | Consequence |
| --- | --- | --- |
| **Receptor** | Muscarinic M1–M5, competitive antagonist | Every effect, therapeutic and toxic, follows from this one action. |
| **Onset** | Minutes to hours depending on route | Transdermal is slow; the oral and parenteral routes are fast. |
| **Metabolism** | Hepatic, CYP3A4 and ester hydrolysis | Duration is dose- and route-dependent. |
| **Excretion** | Renal | Detectable in urine for the window that matters in forensic work. |
| **Antidote** | Physostigmine | Reverses central and peripheral anticholinergic effects. |

## Therapeutic and Toxic Uses

| Use | Route | Why scopolamine |
| --- | --- | --- |
| **Motion sickness** | Transdermal patch | Central vestibular suppression over days without frequent dosing. |
| **Postoperative nausea and vomiting** | Transdermal or parenteral | Central antiemetic action at a dose that leaves the patient sedated but awake. |
| **Secretions in palliative care** | Parenteral | Dries airway secretions where drowning in them is the distress. |
| **Mydriasis and cycloplegia** | Topical | Anticholinergic action on the iris and ciliary body; atropine and tropicamide are more common. |
| **Overdose** | — | Delirium, hyperthermia, tachycardia, retention; physostigmine and supportive care. |
| **Drug-facilitated crime** | — | Sedation and anterograde amnesia, exploited in robbery and assault; the folklore exceeds the pharmacology. |

## What is a critical conceptual evaluation of this natural element instance?

The concept under evaluation is **Scopolamine**, defined above as *the tropane alkaloid C₁₇H₂₁NO₄, a non-selective muscarinic antagonist with central sedative and amnestic action*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

**Verdicts.** Conceptual Identification — **pass**: the molecule is separated from atropine and hyoscyamine (the epoxide is the difference), from the plants that make it, and from the formulations that deliver it. Definitional Clarity — **pass**: formula, receptor action and the epoxide are operational, and the note states the dose dependence of the central effects. Conceptual Determinacy — **pass with qualification**: the boundary between medicine, poison and weapon is a matter of dose and intention, not of the molecule, so the note names the three readings rather than choosing one. Internal Consistency — **pass**: structure, biosynthesis, mechanism, occurrence and attributes are distinct branches. Representational Adequacy — **qualified**: complete for the molecule and its pharmacology; the plants, the clinical trials and the crime reports are links. Purpose Adequacy — **pass**: every leaf serves identification, therapeutic use or toxicity management.

| Criterion | Verdict | Diagnostic |
| --- | --- | --- |
| Conceptual Identification | pass | Distinguished from hyoscyamine/atropine by the epoxide, and from its plant sources and formulations. |
| Definitional Clarity | pass | Formula, receptor action, epoxide and dose dependence are stated operationally. |
| Conceptual Determinacy | pass (qualified) | Medicine, poison and weapon are dose-and-intention readings of one molecule; stated, not hidden. |
| Internal Consistency | pass | Structure, biosynthesis, mechanism, occurrence and attributes are separate branches. |
| Representational Adequacy | qualified | Complete for molecule and pharmacology; plants, trials and crime reports are links. |
| Purpose Adequacy | pass | Every leaf serves identification, therapy or toxicity management. |

## References

- [Escopolamina](https://es.wikipedia.org/wiki/Escopolamina)
- [Scopolamine](https://en.wikipedia.org/wiki/Scopolamine)
- [Hyoscine](https://en.wikipedia.org/wiki/Hyoscine_butylbromide) — the quaternary derivative, which does not cross into the brain
- [Atropine](https://en.wikipedia.org/wiki/Atropine) · [Hyoscyamine](https://en.wikipedia.org/wiki/Hyoscyamine) — the unepoxidised relatives
- [Muscarinic antagonist](https://en.wikipedia.org/wiki/Muscarinic_antagonist)
- [Physostigmine](https://en.wikipedia.org/wiki/Physostigmine) — the antidote
- [Alkaloids](/view.html?p=notes/nature/alkaloids.md) — the class this molecule belongs to
- [Nicotine](/view.html?p=notes/nature/life/molecular/nicotine.md) — the sibling note on the other great plant alkaloid
- [Datura stramonium](https://en.wikipedia.org/wiki/Datura_stramonium) · [Hyoscyamus niger](https://en.wikipedia.org/wiki/Hyoscyamus_niger)
- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md) — the tabular and recursive views, the level gate and the Limitation checklist
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the schema and the table contract
