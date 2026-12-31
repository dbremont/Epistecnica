---
tags: [note, nature, process, geoscience, weathering, geological-process]
qa:
 - Weathering and erosion are usually taught as a pair. If the cut is transport, what exactly is left in place when a rock weathers — and does the distinction survive at the scale of a landscape?
 - If weathering is just rock moving toward equilibrium with surface conditions, why does it not run to completion? What stops it — the thermodynamics, the kinetics, or the removal of the products?
 - Is biological weathering a third mode, or the same two chemistries with a living catalyst?
decomposition: BEGIN
  ### What natural element type does this natural instance belong to?

  **Weathering belongs to `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` — a causally connected sequence of events that transforms a material body over time.**

  Read secondarily as the manifestation of a substance — the `Substance` `(→ Kind)` `Natural Process` reading used in [Natural Abiogenic](/view.html?p=notes/nature/earth-material.md) — because the process is always the process *of* a particular rock, mineral or soil. The process reading is the root here; the substance reading stays a secondary link, not a second root.

  The choice matters. If weathering is typed as a property of a material, the note becomes a chapter of rock description; if it is typed as a process, the note can carry its own modes, rates, products and bounds, and the material side stays where it belongs, in the rock, mineral and soil notes.

  ### What is this natural instance?

  > A granite outcrop in a cold climate, fractured along joints and prised apart by ice; a limestone pavement in a wet one, dissolved along its bedding planes; a basalt flow in the tropics, hydrolysed to clay and iron oxide; a sandstone façade in a city, salt-crusted and spalling — these are the same process under different agents, substrates and climates.

  Weathering is driven by the departure of the material from equilibrium with surface conditions. Most rock forms at elevated temperature and pressure; at the surface it meets water, oxygen, carbon dioxide and a much lower temperature, and its minerals are no longer stable. The process is the slow set of reactions and mechanical failures by which the body moves toward — but rarely reaches — a new equilibrium. Leaching removes the solutes before equilibrium can be attained, which is why weathering is a direction rather than a destination.

  Its products are a broken mantle (regolith, saprolite), secondary minerals (clays, iron and aluminium oxides), dissolved load (bicarbonate, silica, cations) and, once organic matter mixes with the residue, soil. Its boundary excludes erosion and deposition, diagenesis and metamorphism, and the technical decay of stone in buildings, which is the same chemistry read under a different grammar.

  ### What is the recursive instance decomposition of this natural instance?

  > Boundary: the process itself, its three modes and their mechanisms, the substrate it acts on, the environments in which it runs, the trajectory it produces, the phenomena predicated over that trajectory, and the bounds that limit it. The products — regolith, soil, karst — are decomposed in their own notes and appear here only as the process's outcomes.
  >
  > Stopping rule: a row is terminal when it names a mechanism, an environment, a measured attribute or a bound whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique and every prefix is a valid path. Levels are marked per instance row: **micro** at the grain and pore scale, **meso** at the outcrop and profile scale, **macro** at the landscape and global scale. Limitation checklist for the segment: **Scale** (grain to landscape), **Partial Observability** (the profile is known where it is exposed), **Non-Repeatability** (one exhumation and weathering history), **Uncertainty** (field rates vary by orders of magnitude), **Many-Body coupling** (mineral, fluid, gas and biota act together), **Nonlinearity** (thresholds at frost, salt and failure), **Measurement Disturbance** (sampling and dating consume the material).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering | Bound root: the in-situ breakdown of rock, mineral and soil by water, air, temperature, salt and organisms. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode | Grouping: the modes distinguished by the agent of breakdown. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering | Meso — disintegration without chemical change: the body is broken into smaller pieces but its minerals are unchanged. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering | Meso — the primary minerals react with water, oxygen and carbon dioxide and are replaced by secondary minerals, solutes and residues. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering | Meso — organisms break the body mechanically and change it chemically, through roots, burrowing and the acids they exude or generate. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism | Grouping: the physical mechanisms that crack, wedge or fatigue the body. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Frost Wedging | Micro–meso — water freezing in a saturated, tortuous crack expands by about 9.2% and prises the walls apart; effective only where the rock is nearly saturated and the crack is tight. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Ice Segregation | Micro–meso — supercooled water migrates to ice lenses growing in the rock; the dominant frost mechanism, most effective around −4 to −15 °C, and able to exert pressures well above frost wedging. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Thermal Fatigue | Micro–meso — repeated heating and cooling cycles weaken the rock without a single catastrophic crack; the common case, and the reason the process is not only a desert phenomenon. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Thermal Shock | Micro — a temperature change steep enough to crack the rock immediately; uncommon in nature but real at fire fronts and in some volcanic and desert settings. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Pressure-Release Exfoliation | Meso–macro — exhumed rock expands as the overburden is removed; sheets parallel to the surface detach, producing sheeting joints and exfoliation domes. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Mechanical Weathering `(→ Kind)` Mechanical Mechanism `(→ Instance)` Salt Crystallization | Micro–meso — saline water seeps into pores and cracks, evaporates, and the growing salt crystals exert pressure; the mechanism behind tafoni and much coastal and arid decay. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism | Grouping: the reactions that change the mineral assemblage. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Dissolution | Micro — a mineral dissolves completely into the solution with no new solid left behind; halite and gypsum go readily, quartz slowly, and carbonate dissolution runs the karst system. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Hydrolysis | Micro — only part of the mineral enters solution and the rest becomes a new solid, typically a clay; the main route from feldspar and ferromagnesian minerals to clay minerals. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Carbonation | Micro — dissolved carbon dioxide supplies carbonic acid, which attacks silicates and dissolves carbonates; the reaction that couples weathering to the carbon cycle. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Oxidation | Micro — ferrous iron and sulphides are oxidised; iron oxides and hydroxides stain the rock red-brown, and pyrite oxidation generates acid drainage. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Hydration | Micro — water molecules are taken into the mineral structure without significant dissolution; anhydrite becomes gypsum and iron oxides become hydroxides, with a volume change that stresses the body. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Chemical Weathering `(→ Kind)` Chemical Mechanism `(→ Instance)` Acid Attack | Micro — organic and inorganic acids other than carbonic supply protons that accelerate hydrolysis; the mechanism by which roots, microbes and pollution do their chemical work. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering `(→ Kind)` Biological Mechanism | Grouping: the living processes that break and alter the body. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering `(→ Kind)` Biological Mechanism `(→ Instance)` Root Wedging | Meso — roots enter joints and expand as they grow, prising the rock apart while opening paths for water and acid. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering `(→ Kind)` Biological Mechanism `(→ Instance)` Organic-Acid Exudation | Micro — lichens, roots and microbes release organic acids that dissolve mineral grains and chelate metals. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering `(→ Kind)` Biological Mechanism `(→ Instance)` Microbial Catalysis | Micro — bacteria and fungi accelerate redox and hydrolysis reactions, and root respiration raises soil CO₂, which feeds carbonation. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Kind)` Weathering Mode `(→ Instance)` Biological Weathering `(→ Kind)` Biological Mechanism `(→ Instance)` Bioturbation | Meso — burrowing animals and root turnover mix the weathered mantle, exposing fresh surfaces and deepening the weathered zone. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Substrate)` `Substrate` | Grouping: the material body the process acts on. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Substrate)` `Substrate` `(→ Instance)` Weathered Bedrock | Meso — the rock body in place, from a fresh joint face to a saprolitic residue. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Substrate)` `Substrate` `(→ Instance)` Weathered Soil Body | Meso — the soil horizon and its mineral fraction, still subject to breakdown and leaching. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Situation)` `Environment` | Grouping: the settings in which the process runs. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Situation)` `Environment` `(→ Instance)` Vadose Zone | Meso — the unsaturated zone above the water table, where air and percolating water meet the rock. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Situation)` `Environment` `(→ Instance)` Phreatic Zone | Meso — the saturated zone, where weathering is slower and dominated by hydrolysis and dissolution. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Situation)` `Environment` `(→ Instance)` Coastal Spray Zone | Meso — the salt-charged margin where crystallization and wetting–drying cycles dominate. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Generation)` `Trajectory` `(→ Instance)` Weathering Profile | Meso–macro — the vertical sequence from fresh rock through saprolite to soil, the process's accumulated record. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Generation)` `Trajectory` `(→ Instance)` Weathering Profile `(→ Attribute)` `Property` `(→ Instance)` Weathering Grade | Meso — the degree of alteration at a point in the profile, from fresh to residual. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Generation)` `Trajectory` `(→ Instance)` Weathering Profile `(→ Attribute)` `Property` `(→ Instance)` Saprolite Thickness | Meso — the depth of the altered mantle, a function of rate and removal. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Generation)` `Trajectory` `(→ Instance)` Weathering Profile `(→ Attribute)` `Property` `(→ Instance)` Clay Fraction | Meso — the secondary clay produced by hydrolysis, the measure of chemical advance. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Predication)` `Phenomenon` `(→ Instance)` Karst Regime | Macro — the dissolution pattern predicated over a carbonate landscape: pavements, sinkholes, caves and their drainage. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Bound)` `Constraint` `(→ Instance)` Solubility Limit | Micro — the thermodynamic bound on how much of a mineral a given water can take into solution. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Bound)` `Constraint` `(→ Instance)` Frost-Action Temperature Window | Micro — the temperature band in which ice segregation operates; outside it, frost weathering stops even where water is present. |
  | `Ontic Element` `(→ Kind)` `Process` `(→ Kind)` `Natural Process` `(→ Instance)` Weathering `(→ Bound)` `Constraint` `(→ Instance)` Kinetic Limit | Micro — the reaction-rate bound set by surface area, mineral structure and the supply of fresh water. |

  Secondary readings (kept as prose, never merged into the tree): readable as technique — quarrying, stone conservation, acid-drainage remediation and soil amendment are technical practices, decomposed under the technicarum grammar; readable as social — the heritage and construction decisions that act on weathered stone are social; readable as epistemic — the rate laws, durability indices and weathering grades are models and standards, decomposed under the epistemicarum grammar.
END
---

# Weathering

> **Weathering** is the breakdown of rock, mineral and soil *in place* — by water, atmospheric gases, temperature change, salt and living organisms — without the material being transported. It is the process that turns fresh rock into regolith, releases the solutes that rivers carry to the sea, and manufactures the parent material of soil.

> Its boundary is transport. The moment a fragment is picked up and carried — by water, ice, wind, waves or gravity — the segment has changed and the process is erosion. Weathering is what happens before that, on the material that stays where it is.

## Formulation

(TBD)

## The Three Modes

**Mechanical weathering** breaks the body without changing its minerals. The mechanisms are all ways of concentrating stress: water freezing in a saturated crack (frost wedging), water migrating to growing ice lenses (ice segregation), repeated thermal cycling (thermal fatigue), a single steep temperature change (thermal shock), the expansion of exhumed rock as overburden is removed (pressure-release exfoliation), salt crystals growing in pores (salt crystallization), and roots prising joints apart. The pressures are not small: the theoretical expansion pressure of freezing water exceeds 200 MPa, a realistic upper bound is about 14 MPa, and granite's tensile strength is around 4 MPa. The reason frost weathering is not universal is that the pressures are only realised in tight, saturated cracks, and a straight open fracture simply lets the ice expand out.

**Chemical weathering** changes the mineral assemblage. Most rock-forming minerals are stable at the temperature and pressure at which they formed and unstable at the surface, so the reactions run in the direction of the minerals that are stable there: clays, iron and aluminium oxides, and dissolved ions. The reactions are dissolution (the mineral goes entirely into solution), hydrolysis (part goes into solution and the rest becomes a new solid), carbonation (carbonic acid supplies the protons), oxidation (ferrous iron and sulphides lose electrons), hydration (water enters the structure), and acid attack by organic and pollutant acids. The classic sequence is Bowen's: the minerals that crystallise first at high temperature — olivine, pyroxene, calcic plagioclase — weather first, and quartz, the last to crystallise, is the most resistant.

The reactions are worth writing out because they are the mechanism:

```
SiO2 + 2 H2O → H4SiO4                       (quartz dissolution)
CO2 + H2O → H2CO3                            (carbonic acid)
H2CO3 + CaCO3 → Ca(HCO3)2                    (carbonate dissolution)
Mg2SiO4 + 4 H2O ⇌ 2 Mg(OH)2 + H4SiO4         (forsterite hydrolysis)
2 KAlSi3O8 + 2 H2CO3 + 9 H2O ⇌
  Al2Si2O5(OH)4 + 4 H4SiO4 + 2 K+ + 2 HCO3−  (orthoclase to kaolinite)
```

**Biological weathering** is not a separate chemistry. Organisms do mechanically what ice and salt do, and chemically what water and acid do: roots wedge, lichens pry grains loose, microbes catalyse redox reactions, and root respiration raises soil CO₂, which shifts the carbonate equilibrium toward dissolution. Its distinctive contribution is the *rate*: a living surface is a continuously renewed source of acid and a continuously renewed supply of fresh mineral surface.

## Rate and Regime

Weathering is a kinetic process, not an equilibrium one. Its rate depends on the surface area exposed, the reactivity of the mineral, the supply of water and the temperature, and it is limited by whichever of these is scarcest. Two regimes follow.

In a **weathering-limited** regime, the rate is set by the reaction itself: fresh rock is exposed faster than it can alter, as on a rapidly eroding slope or a young volcanic surface. In a **transport-limited** regime, the rate is set by how fast the products are removed: the weathered mantle thickens until it shields the fresh rock, and further weathering is slowed by the distance the water must travel through the residue. Most landscapes sit somewhere between the two, and the position moves with climate and uplift.

The gap between laboratory and field rates is the discipline's standing problem. Minerals dissolved in a beaker react orders of magnitude faster than the same minerals in a weathering profile, because the field mineral is coated, the water is already close to saturation, and the accessible surface is far smaller than the measured one. The reconciliation — that field rates decline as the reaction approaches saturation and as the reactive surface is consumed — is the reason a weathering rate is always a statement about a particular place, depth and time.

## The Long Carbon Cycle

Silicate weathering is the planet's long-term thermostat. Carbonic acid attacks silicate minerals, the cations and bicarbonate go to the sea, and carbonate precipitates there, removing CO₂ from the atmosphere–ocean system. The reaction runs faster at higher temperature and higher rainfall, so a warmer planet weathers faster, draws CO₂ down, and cools — a negative feedback with a timescale of hundreds of thousands of years (Walker et al., 1981; Berner, 2003).

Carbonate weathering is the reversible case: dissolving limestone consumes CO₂, but precipitating the carbonate in the ocean returns it. The distinction matters because only the silicate branch is a net sink over geological time, and it is the branch that sets the floor on how fast the planet can remove a CO₂ excess. The same chemistry is why soil and groundwater are alkaline where silicate weathering dominates, and why acid rain — pH 4.5 or lower, against a natural rainwater pH of about 5.6 — accelerates the attack on both stone and soil.

## Profiles and Products

The accumulated record of weathering is a profile: fresh rock at the base, saprolite above it, the soil horizons at the top. The profile's thickness and mineralogy record the balance of weathering and removal, and its clay fraction records how far hydrolysis has gone.

Two extremes are worth naming. In the humid tropics, intense leaching removes silica and alkalis and concentrates iron and aluminium oxides: the lateritic profile, the same process that makes [bauxite](/view.html?p=notes/nature/matter/geological/bauxite.md) where the parent rock carries enough aluminium. In carbonate terrains, dissolution dominates and produces the karst regime — pavements, sinkholes, caves and a drainage network that runs underground. Between them sit the ordinary profiles that produce [soil](/view.html?p=notes/nature/matter/geological/soil.md) and the regolith that covers most of the land surface.

## The Built Environment

The same process attacks stone in buildings, and there it is read as a technical and social problem rather than a geological one. Salt crystallization is the main agent of decay in porous masonry: salts from the ground, the sea or the stone itself migrate to the evaporation front and crystallise, and the resulting pressure flakes and powders the surface. Acid rain accelerates carbonate dissolution; freeze–thaw cycling does in a wall what it does in an outcrop. Conservation is the applied reading — consolidants, shelters, drainage and salt extraction — and it is decomposed as a technical practice, not as part of this natural segment.

## References

- [How to decompose any natural instance?](/view.html?p=notes/philosophia-naturalis-et-operis.md) — the naturalis schema, the link grammar and the limitation checklist.
- Wikipedia. (2026). [Weathering](https://en.wikipedia.org/wiki/Weathering). — the mechanism inventory and the pressure, expansion and temperature figures used above.
- Bland, W., & Rolls, D. (1998). *Weathering: An introduction to the scientific principles*. Arnold.
- Berner, R. A. (2003). The long-term carbon cycle, fossil fuels and atmospheric composition. *Nature, 426*, 323–326.
- Walker, J. C. G., Hays, P. B., & Kasting, J. F. (1981). A negative feedback mechanism for the long-term stabilization of Earth's surface temperature. *Journal of Geophysical Research, 86*(C10), 9776–9782.
- White, A. F., & Brantley, S. L. (2003). The effect of time on the weathering of silicate minerals: Why do weathering rates differ in the laboratory and field? *Chemical Geology, 202*, 479–506.
- Pope, G. A., Meierding, T. C., & Paradise, T. R. (2002). Geomorphology's role in the study of weathering of cultural stone. *Geomorphology, 47*, 211–225.
