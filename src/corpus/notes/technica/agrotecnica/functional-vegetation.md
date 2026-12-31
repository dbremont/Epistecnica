---
tags: [note, agro, agrotecnica, agriculture, service-crops, cover-crops]
qa:
 - Is "service crop" a kind of plant, a role a plant plays, or a way of managing a plant?
 - If a farmer grows a cover crop for fodder, is it still a service crop — and who decides?
 - Which service is actually delivered, and to whom, when the field-scale and landscape-scale effects point in different directions?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Functional vegetation belongs to `Technical Element (→ Kind) Technical Element Set` — a coherent ensemble of plants, selected and arranged to perform a set of functions inside the cropping system.**

  It is not a single technique: the set is composed of species, and the techniques are the establishment, the termination and the integration with the rotation. The distinction matters because the *functions* are properties of the set in place, not of the seed.

  ### What is this technical instance?

  > A cereal field undersown with a clover living mulch; a maize field followed by a radish catch crop that captures the residual nitrogen; a vineyard with a resident cover between the rows; a stream bank planted with a grass buffer; a field margin sown with insectary flowers; an orchard with shade trees. In each case the vegetation is there for a function — nitrogen capture, erosion control, pest regulation, pollination, microclimate — and the management is organised around that function.

  ### What is the recursive instance decomposition of this technical instance?

  The set decomposes by the function it is selected for, and by the place in the system where it operates:

  | Function | Plants used | Where it operates |
  | --- | --- | --- |
  | **Erosion control** | grasses, cereals, deep-rooted covers | soil surface, field margin, stream bank |
  | **Nutrient capture and cycling** | catch crops (radish, rye, vetch), deep-rooted species | root zone below the cash crop |
  | **Nitrogen fixation** | legumes (clover, vetch, lupin, lablab) | root zone, in symbiosis with rhizobia |
  | **Weed suppression** | fast-establishing covers, living mulches, smother crops | canopy and soil surface |
  | **Pest and disease regulation** | trap crops, insectary plants, non-host breaks | field and margin |
  | **Pollination** | flower strips, hedgerow species | field margin and landscape |
  | **Microclimate and shelter** | hedgerows, shade trees, windbreaks | field boundary and canopy |
  | **Soil structure and organic matter** | deep-rooted and high-residue species | root zone and surface residue |

  The same plant can serve several functions, and the mix is usually chosen for a bundle rather than one. That is also the source of the design trade-off: a cover that establishes fast enough to suppress weeds may compete too hard with the cash crop, and a legume that fixes nitrogen may be the same species that hosts the pathogen the rotation was meant to break.
END
---

# Functional Vegetation

> **Functional vegetation** is vegetation introduced or managed for what it does rather than for what it yields: cover crops, catch crops, green manures, living mulches, hedgerows, riparian buffers, shade trees, trap crops and insectary plants. The harvest, when there is one, is a by-product; the product is the function.

> The term is a working category, not a settled one. The recent literature calls the same plants **service crops** or **service plants**, and the definitions disagree about whether the defining property is the function performed, the plant's biology, or the farmer's intention (Kilwinger et al., 2025). That disagreement is the most interesting thing about the concept, and this note keeps it visible.

## Formulation

(TBD)

## Definitions

The literature's two terms are not synonyms, and the difference is instructive.

- A **service crop** is a crop grown in the rotation for the service it provides — usually a cover or catch crop, established between cash crops.
- A **service plant** is broader: any plant, including non-crop vegetation such as hedgerow or buffer species, managed for a service.

Kilwinger et al. (2025) show that the definitions in use mix three criteria: the **function** (what the plant does), the **taxonomy** (what the plant is), and the **farmer's intent** (why it was planted). Each criterion gives a different extension of the concept, and the practical consequence is that a plant can be a service crop under one definition and a cash crop under another in the same field. The paper's case study in Mali makes the tension concrete: when extension promoted service crops for their economic value — fodder, sale — farmers adopted them, but the promotion had drifted from the function-based definition, and insisting on the strict definition would have made the concept useless to the people it was meant to serve.

The useful resolution is the one this note adopts: treat functional vegetation as a **role**, not a kind. A plant is functional vegetation when it is managed for a function; the same species can be a cash crop when the harvest is the point. The role is real, the boundary is a management decision, and the definition should be judged by whether it helps the decision.

## Design

Designing a functional-vegetation set is a four-part decision:

1. **Function** — which service is actually needed here, and which is being assumed? Erosion, nitrogen, weeds, pests and pollination are different problems with different plants.
2. **Establishment** — sowing date, seed rate, method (undersowing, broadcast, drill), and the competition with the cash crop in the first weeks.
3. **Termination** — when and how the cover is killed: winter kill, mowing, rolling, grazing or herbicide. The timing determines the residue, the nitrogen release and the seed set.
4. **Integration** — where the set sits in the [rotation](/view.html?p=notes/technica/agrotecnica/crop-rotation.md), and what the next crop needs from it.

The scale problem runs through all four. A cover crop that captures nitrogen at the field scale can still leak it at the watershed scale if the field is drained; a flower strip that supports pollinators on the farm may not support them if the surrounding landscape has no nesting habitat. The function is only delivered if the boundary of the design matches the boundary of the process.

## References

- Kilwinger, F., Macalou, M., Sidibé, M., Sidibé, A., & van Paassen, A. (2025). Service crops and plants: Clarifying definitions and bridging the gap between research and practice. *Outlook on Agriculture, 54*(4), 432–443. https://doi.org/10.1177/00307270251388112
- Schipanski, M. E., et al. (2014). A framework for evaluating ecosystem services provided by cover crops in agroecosystems. *Agricultural Systems, 125*, 12–22.
- Blanco-Canqui, H., et al. (2015). Cover crops and ecosystem services: Insights from studies in temperate soils. *Agronomy Journal, 107*(6), 2449–2474.
- [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) — the shelf this set belongs to.
- [Crop Rotation](/view.html?p=notes/technica/agrotecnica/crop-rotation.md) — the sequence the set extends.
- [Soil Health](/view.html?p=notes/technica/agrotecnica/soil-health.md) — the quality covers help maintain.
- [Plant Health](/view.html?p=notes/technica/agrotecnica/plant-health-technical-set.md) — the protection apparatus.
- [Agroecosystem](/view.html?p=notes/technica/agrotecnica/agroecosystem.md) — the field model the set is designed in.
