---
tags: [note, agro, agrotecnica, agriculture, crop-rotation]
qa:
 - Is crop rotation a technique in its own right, or a constraint on the crops the market wants?
 - Which rotation effect is strongest — the pest break, the nutrient contribution, or the soil-structure effect — and does the answer change with the system?
 - How long does a rotation have to be before it stops being a rotation and becomes a pasture phase?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Crop rotation belongs to `Technical Element (→ Kind) General Technique` — the level of technique that names a method without yet fixing the implements and the local schedule.**

  It is not an `Operative Technique` (that would be a specific rotation for a specific farm and year) and not a `Technical Practice` (the whole pattern of cultivation work). It is the general rule that the operative rotation instantiates.

  ### What is this technical instance?

  > A sequence — wheat, then a legume, then a root crop, then back to wheat; or maize, soybean, maize, wheat; or several years of pasture followed by several years of crop. The sequence may be fixed or flexible, short or long, and it may include a fallow or a cover crop. What makes it a rotation is the *order*, and the fact that the order is chosen rather than left to the market.

  ### What is the recursive instance decomposition of this technical instance?

  The technique decomposes into the principles that generate a sequence and the effects the sequence is chosen for:

  | Element | What it does |
  | --- | --- |
  | **Diversity** | More crop species in the sequence means more root exudates, residues and canopy architectures, and fewer host-specific pathogens |
  | **Family alternation** | Crops of the same family share pests and diseases; alternating families breaks the cycle |
  | **Legume insertion** | A legume fixes nitrogen and breaks cereal pathogen cycles; its value depends on the inoculant, the soil and the termination |
  | **Break crop** | A non-host crop that interrupts a pathogen or weed cycle, even without a direct nutrient contribution |
  | **Rooting depth** | Deep-rooted crops explore and dry different layers, and leave different channels |
  | **Residue and cover** | The residue the sequence leaves is the input to the next crop and to soil organic matter |
  | **Temporal scale** | The rotation length is a design variable: short rotations capture the main breaks, long ones add diversity at a cost in flexibility |

  The effects are the reason the sequence exists:

  - **Pests and diseases** — the host break is the strongest and best-documented effect; a susceptible crop planted after itself multiplies the inoculum.
  - **Weeds** — different sowing dates, canopies and herbicide options change the weed flora and interrupt its cycle.
  - **Nutrients** — legumes contribute nitrogen; deep-rooted crops recycle nutrients from below the cereal root zone; the sequence changes the balance of removal.
  - **Soil structure and organic matter** — root architecture and residue quantity determine aggregation and carbon inputs.
  - **Water** — the sequence changes the water balance, and a fallow or a cover crop is a deliberate decision about storing or spending it.
END
---

# Crop Rotation

> **Crop rotation** is the planned temporal sequence of crops on a field. It is a `General Technique` of the cultivated field: a rule for what follows what, applied over seasons, whose purpose is to interrupt the cycles that monoculture favours and to distribute the demands the crops make on the soil.

> The technique is old and the science is modern. The rule — do not grow the same crop in the same place year after year — is ancient practice; the explanation is the ecology of host-specific pathogens, the chemistry of nutrient depletion, and the physics of soil structure. This note keeps the two together, because the practice works even when the explanation is incomplete.

## Formulation

(TBD)

## Design

A rotation is designed against three constraints at once: the **biological** ones (the breaks the pests and weeds need), the **agronomic** ones (sowing and harvest windows, machinery, labour), and the **economic** ones (what the market will buy at a price that covers the cost). The three usually conflict: the crop that breaks the disease cycle best is often not the most profitable, and the most profitable sequence is often the one that builds the pathogen population fastest.

The practical rules are therefore compromises:

- **Never the same crop twice** where a host-specific pathogen is present, and never the same family in consecutive seasons where the pathogen has a wide host range.
- **Insert a legume** at the point in the sequence where its nitrogen is most valuable to the following crop.
- **Use a break crop** when the pathogen pressure is high enough that the yield loss of the susceptible crop exceeds the margin of the break crop.
- **Keep the rotation long enough** to cover the survival period of the target pathogen or weed seed bank, which is a biological parameter, not a preference.

## The Economics

Rotation is a technique with a cost, and the cost is the opportunity of the crop not grown. In a market that rewards a single commodity, the rotation is under constant pressure to shorten, and the shortening is usually invisible until the pathogen population or the weed spectrum has shifted. That is the treadmill in miniature: the practice that sustains the yield is the one the price signal does not pay for, and the cost appears later, as a yield decline attributed to something else.

The counterweight is the long-run yield and input saving: less pesticide, less fertiliser, more stable yields. Whether the counterweight wins depends on the rotation length, the crop prices and the discount rate the farmer applies to the future — which is why the technique is as much an economic decision as an agronomic one.

## References

- [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) — the shelf this technique belongs to.
- [Plant Health](/view.html?p=notes/technica/agrotecnica/plant-health-technical-set.md) — the protection apparatus the rotation serves.
- [Soil Health](/view.html?p=notes/technica/agrotecnica/soil-health.md) — the quality the rotation helps maintain.
- [Functional Vegetation](/view.html?p=notes/technica/agrotecnica/functional-vegetation.md) — the covers and service plants that extend the sequence.
- [Crop Productivity](/view.html?p=notes/technica/agrotecnica/crop-productivity.md) — the yield the sequence is judged on.
- [Agroecosystem](/view.html?p=notes/technica/agrotecnica/agroecosystem.md) — the field model the sequence is designed against.
