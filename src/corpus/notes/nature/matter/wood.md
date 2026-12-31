---
tags: [note, nature, matter, wood, substance, material]
qa:
 - Wood is a tissue before it is a material: it was living xylem, and its properties are the residue of that function. Is the object of the note the stuff in the plank or the tissue in the tree — and does the answer change the type?
 - The same species varies more between two trees than two grades of steel vary between mills. At what point does "wood" stop naming a substance and start naming a class of substances individuated by a test?
 - Drying is only partly reversible: the sorption curve has a hysteresis loop. Is that irreversibility a property of the substance, or a record of the path it took?
decomposition: BEGIN
  ### What natural element type does this natural instance belong to?

  `Substance / Matter` at meso level of organization — the guide's stuff-kind *individuated by composition and structure*, specialized from `Substance`. Composition supplies the cellulose–hemicellulose–lignin wall; structure supplies the cellular architecture that turns a weak matrix into a stiff, light, directional solid.

  The boundaries are load-bearing. It is **not a `Natural Object`**: a log is a body, and the tree it came from is an organism, but wood is the stuff those bodies are made of, and the note decomposes the stuff. It is **not a `Biomolecule`**: cellulose is one, and the cell wall is built from it, but wood is the composite and its identity survives a change of species, density or moisture. It is **not a `Property`**: density, stiffness and shrinkage are attributes wood carries; they are recorded below as attributes. And it is **not timber**: the sawn, graded, dried board is a good, the social reading of the same material — [Wood as a good](/view.html?p=notes/technica/production/industry/forest/good/wood.md) carries that side.

  One false friend must be excluded at the door: the plural **"woods"** names a forest, an ecosystem, not a substance.

  ### What is this natural instance?

  > A spruce plank on a drying rack, an oak beam in a barn, a balsa block in a model shop, an ebony fingerboard. The same substance, four densities, four behaviours — and the differences are all in the wall and the cells, not in the chemistry.

  By dry mass, wood is roughly **two-fifths cellulose**, **a fifth to a third hemicellulose**, **a fifth to a third lignin**, and **a few per cent extractives**. The cellulose microfibrils are the reinforcement; the lignin is the stiffening, hydrophobic matrix; the hemicellulose couples the two and holds the water. The proportion decides the behaviour: more lignin and extractives make a darker, harder, more decay-resistant wood; more cellulose makes a stronger fibre.

  The structure is hierarchical. At the cell scale, **softwoods** are built almost entirely of **tracheids** — long, hollow, tapering cells that conduct water and carry load — while **hardwoods** divide the labour between **vessels** for conduction and **fibres** for strength. Both carry **rays** radially. At the wall scale, every cell is a layered composite: a middle lamella gluing neighbours, a thin primary wall, and three secondary layers of which **S2** is thickest and decides the stiffness, because its microfibrils are wound at a shallow angle to the cell axis — the **microfibril angle** is the single most important structural variable in the material. At the ring scale, **earlywood** is wide-walled and light, **latewood** is thick-walled and dense, and the contrast is what makes the grain visible.

  Two further distinctions are anatomical rather than chemical. **Sapwood** is the living, conducting outer ring; **heartwood** is the inner, no-longer-conducting wood in which extractives have been deposited — darker, less permeable, usually more durable. And **reaction wood** — compression wood in softwoods, tension wood in hardwoods — is the tree's correction of its own lean, with a different microfibril angle and a different shrinkage, which is why it warps a board.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the substance, decomposed to its botanical kinds, its structural parts, the properties that individuate it, the states it passes through, where it is held, what bears it, and the bounds on its behaviour — not the tree as an organism (its own notes carry that), and not sawing, drying or pulping, which are techniques.
  >
  > Identity: every Instance Tree Path is the full path from `Ontic Element`, each non-root row is a prefix path of the tree, every link is labelled (`(→ Kind)`, `(→ Part)`, `(→ Attribute)`, …), type segments are backticked, instances are Title Case, every leaf resolves to a natural instance, and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Substance` `(→ Kind)` `Substance / Matter` `(→ Instance)` Wood | Meso. Secondary xylem as a stuff-kind: a cellular solid of cellulose microfibrils in a hemicellulose–lignin matrix, hygroscopic and orthotropic. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Kind)` Softwood | Meso. The wood of conifers: tracheids carry water and load at once, there are no vessels, and many genera carry resin ducts — simpler and more uniform than hardwood. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Kind)` Hardwood | Meso. The wood of broad-leaved trees: vessels conduct, fibres strengthen and parenchyma stores, a division of labour that lets density and behaviour vary far more than in softwood. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` | Grouping: the structural units the material is built from. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Cell Wall | Micro. Middle lamella, primary wall and the S1–S3 secondary layers — a fibre composite at the nanometre scale. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` S2 Layer | Micro. The thickest secondary layer, microfibrils wound at a shallow angle to the axis: the layer that sets stiffness and longitudinal shrinkage. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Bordered Pit | Micro. The valve between adjacent tracheids: permeable when open, sealed when the pit membrane aspirates, which is why green wood dries so unevenly. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Tracheid | Micro. The long, hollow, tapering softwood cell that conducts and bears at once. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Vessel | Micro. The wide hardwood conduit, formed from stacked cells with the end walls dissolved away. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Fibre | Micro. The thick-walled hardwood cell specialized for strength rather than conduction. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Ray | Micro. Radially oriented parenchyma that stores and transports across the grain — the plane of weakness in every board. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Growth Ring | Meso. One season's increment of xylem, visible as the earlywood–latewood contrast. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Growth Ring `(→ Kind)` Earlywood | Meso. Wide-lumened, thin-walled wood laid down early in the season: light, weak, conductive. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Growth Ring `(→ Kind)` Latewood | Meso. Narrow-lumened, thick-walled wood of the season's end: dense, strong and darker. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Sapwood | Meso. The outer, living, conducting wood: wetter, more permeable, less durable. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Heartwood | Meso. The inner wood after conduction stops, with extractives deposited in the cell walls: darker, less permeable, usually more durable. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Part)` `Building Block` `(→ Kind)` Reaction Wood | Meso. The tree's correction of its own lean — compression wood in softwoods, tension wood in hardwoods — with a different microfibril angle and shrinkage. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` | Grouping: what the substance is individuated by. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Density | Meso. Oven-dry mass per green or dry volume, roughly 100–1,200 kg/m³ across species; the single best predictor of strength. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Orthotropy | Meso. Three mutually perpendicular axes — longitudinal, radial, tangential — with different stiffness in each; the reason a board is not an isotropic solid. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Hygroscopicity | Micro. Water is adsorbed into the cell wall, not merely held in the lumen, so the wall swells as humidity rises. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Fibre Saturation Point | Meso. The moisture content — about 25–35% — at which the wall is saturated and the lumen still holds free water; above it, water changes mass but not dimension. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Shrinkage Anisotropy | Meso. Roughly 0.1–0.3% longitudinal, 3–5% radial, 6–10% tangential: the ratio that cups a board and opens a check. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Stiffness | Meso. About 10–20 GPa along the grain against about 0.5–1.5 GPa across it — a ratio of an order of magnitude, set by the microfibril angle. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Permeability | Micro. The rate at which fluid moves through the pit system; the property that decides whether a species can be impregnated or must be dried slowly. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `Property` `(→ Kind)` Microfibril Angle | Micro. The winding angle of the cellulose in S2 — the structural variable that trades stiffness against extensibility, and the one that separates normal from reaction wood. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `State` | Grouping: the configurations the material passes through with water. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `State` `(→ Instance)` Green Wood | Meso. Freshly felled, above the fibre saturation point: saturated walls, free water in the lumens, at its largest dimensions. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `State` `(→ Instance)` Air-Dry Wood | Meso. Equilibrated with the surrounding air, typically 12–18% moisture content in a temperate interior. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Attribute)` `State` `(→ Instance)` Kiln-Dry Wood | Meso. Dried under a controlled schedule to a target moisture content; the state in which most structural timber is sold. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Situation)` `Environment` | Grouping: where the material is held and used. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Situation)` `Environment` `(→ Instance)` Stem Xylem | Meso. The living position: water under tension, load carried, the tissue performing its botanical function. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Situation)` `Environment` `(→ Instance)` In-Service Environment | Meso. The built position: interior, exterior above ground, ground contact or submerged — four hazards, four service lives. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Substrate)` `Constitutive Substrate` | Grouping: the bearer the substance depends on. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Substrate)` `Constitutive Substrate` `(→ Instance)` Vascular Cambium | Micro. The meristem that lays down xylem on its inner face; without it there is no wood, and its seasonal rhythm is why the material is ringed. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` | Grouping: the bounds on its behaviour and its persistence. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` `(→ Instance)` Moisture Movement | Meso. Below the fibre saturation point the material moves with the air; restrained, the movement becomes stress, and the stress becomes a check or a split. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` `(→ Instance)` Biological Decay | Meso. Fungi digest the wall, insects hollow it; durability is a race between the species' extractives and the local moisture. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` `(→ Instance)` Combustion | Meso. Cellulose and lignin are fuel: ignition, charring and flame spread set the fire performance of every timber building. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` `(→ Instance)` Load Duration | Meso. Wood creeps: a load held for years deflects more than the same load held for minutes, which is why design values are duration-dependent. |
  | `Substance / Matter` `(→ Instance)` Wood `(→ Bound)` `Natural Constraint` `(→ Instance)` Growth Limit | Macro. The stem's size and age bound the piece: diameter limits the log, and the pith limits the clear timber. |

  **Levels.** Micro for the cell wall, the microfibril and the pit; meso for the ring, the board, the species' property set and the states of drying; macro for the stem and the growth limit that bounds the piece.

  **Limitation checklist** — **Complexity** (a hierarchical composite whose properties emerge from four scales at once); **Scale** (a wall layer, a ring and a stem obey the same chemistry at different extents); **Partial Observability** (the moisture gradient inside a drying board is not visible from its surface); **Non-Repeatability** (no two trees — and no two boards cut from one tree — carry the same property set); **Irreversibility** (the sorption curve has a hysteresis loop, so the moisture a board holds depends on the path it took to get there).

  **Secondary readings** (kept as prose, never merged into the tree): readable as **technique** — sawing, drying, preservation, modification, pulping; readable as **production** — the [timber trade](/view.html?p=notes/technica/production/industry/forest/good/wood.md) and the forest sector; readable as **social** — forest tenure, certification and the politics of the stump; readable as **epistemic** — grading and species identification as measurement constructions laid over a variable material, which is the object of [wood science](/view.html?p=notes/miscellanea/discipline/engineering/wood-science.md).
END
---

# Wood

> **Wood** is the secondary xylem of a woody plant: a cellular solid whose walls are built of cellulose microfibrils embedded in a hemicellulose–lignin matrix, laid down in annual increments, and oriented along the stem to carry water and load at once. It is the plant's plumbing and its skeleton in the same tissue.

> Three properties make it a distinct stuff-kind rather than a generic solid. It is **hygroscopic** — water enters the cell wall itself, not only the pores, so the material changes dimension as the air changes. It is **anisotropic** — stiffness, strength and shrinkage differ along three mutually perpendicular axes, because the cells are long and the microfibrils are wound. And it is **biological** — it was a living tissue, so it has a species, a growth history and a set of organisms that will eat it.

## Formulation

(TBD)

## References

- [Wood](https://en.wikipedia.org/wiki/Wood) — composition, anatomy and properties.
- Sandberg, D., & Niemz, P. (2025). From forestry schools to wood physics as a scientific discipline: a review of historical milestones and future directions of wood science. *Holzforschung*, 79(11), 582–602. [doi:10.1515/hf-2025-0033](https://doi.org/10.1515/hf-2025-0033)
- [Wood Handbook: Wood as an Engineering Material](https://research.fs.usda.gov/fpl/wood-handbook) (FPL-GTR-282). USDA Forest Products Laboratory. — the standard property tables and the moisture–property relations.
- Dinwoodie, J. M. (2000). *Timber: Its Nature and Behaviour* (2nd ed.). E & FN Spon.
- Rowell, R. M. (ed.). (2012). *Handbook of Wood Chemistry and Wood Composites* (2nd ed.). CRC Press.
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the guide this decomposition follows.
