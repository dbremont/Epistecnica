---
tags: [note, agro, agrotecnica, agriculture, fertilizer, organomineral, biochar, soil-amendment]
qa:
 - Is organomineral fertilization a product category, a practice, or a nutrient-management strategy?
 - Does the organic fraction improve nutrient-use efficiency, or mainly add soil carbon?
 - When is a combined product better than separate mineral fertilizer and organic amendment?
 - How should biochar quality be specified so the product is not just a variable waste stream?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Organomineral fertilization belongs to the `Technical Practice` technical element type — a repeatable, organized pattern of technical work that prepares, formulates and applies a combined organic-mineral nutrient source.**

  It is a practice and not a single object: the organic matrix, the mineral blend, the granulation step and the field application are different operations held together by one purpose. The product itself is readable as a `Production Technical Object`, and the whole ensemble — product, application regime, standards and evaluation — as a `Technical Element Set`. Those are secondary readings, stated here as prose rather than as additional roots.

  The boundary against neighbouring practices matters. **Mineral fertilization** supplies nutrients without an organic matrix. **Organic amendment** supplies organic matter without a declared mineral nutrient analysis. **Biofertilisation** supplies living micro-organisms that fix, solubilise or mobilise nutrients. Organomineral fertilization is the co-formulation: a product with both an organic-carbon fraction and a mineral nutrient analysis, applied as one input.

  ### What is this technical instance?

  > The practice begins with an organic matrix — biochar from pyrolysis, mature compost, manure, digestate or a stabilised crop residue — and a mineral nutrient phase — urea, ammonium phosphates, potassium salts, limestone or dolomite for calcium and magnesium, and trace-element salts or chelates. The two are blended, granulated or coated into a product with a declared nutrient grade and a declared organic-carbon content, then applied at a rate and time that matches the crop, the soil and the nutrient budget.

  > Its agronomic logic is complementary rather than additive. The mineral fraction gives the crop nutrients in the season of application; the organic fraction adds cation-exchange capacity, aggregate stability, water-holding capacity and a microbial habitat, and it can slow the release of nutrients by holding them in the matrix. The organic fraction also represents a carbon input, which is why biochar-based products carry a carbon-removal claim alongside the fertilizer claim.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one practice, decomposed at shallow depth — the operations that turn organic and mineral inputs into an applied product. The product specification and the crop response are separate elements.
  >
  > Stopping rule: a row is terminal when it names a concrete operation or a named input.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
  >
  > Verbs: the organic matrix *conditions*; the mineral phase *supplies*; the granulation line *forms*; the applicator *places*.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Practice` → Organomineral Fertilization | The practice of delivering organic matter and mineral nutrients together in one formulated product. |
  | `Technical Practice` → Organomineral Fertilization → `Operative Technique` | Grouping: the operations of the practice. |
  | `Technical Practice` → Organomineral Fertilization → `Operative Technique` → Organic-Matrix Preparation | Selection, composting, pyrolysis, drying and screening of the organic input into a stable, uncontaminated matrix. |
  | `Technical Practice` → Organomineral Fertilization → `Operative Technique` → Mineral Nutrient Blending | Matching the mineral phase to the target N-P-K grade and to the nutrients already carried by the organic matrix. |
  | `Technical Practice` → Organomineral Fertilization → `Operative Technique` → Granulation and Coating | Forming a uniform granule or coating the organic matrix so the two fractions do not segregate in storage or handling. |
  | `Technical Practice` → Organomineral Fertilization → `Operative Technique` → Field Application | Placing the product at the rate, depth and time the crop and soil require. |
END
---

# Organomineral Fertilization

> **Organomineral fertilization** is the practice of delivering organic matter and mineral nutrients together in one formulated product. The organic fraction — biochar, compost, manure, digestate or another stabilised residue — supplies carbon and soil-conditioning effects; the mineral fraction supplies readily available nitrogen, phosphorus, potassium and the secondary and micronutrients the crop needs.

> The Portuguese term is *organominerais*, usually short for *fertilizantes organominerais*. The category is defined by the combination, not by biochar alone: biochar is one important organic matrix, but compost- and manure-based products belong to the same practice. The point of the combination is to make one application do two jobs that are usually done separately.

## Formulation

(TBD)

## Composition

> An organomineral product has two active fractions and a small set of forming and conditioning agents. The fractions are not interchangeable: the organic matrix carries carbon and structure, the mineral phase carries concentration and immediate availability.

| Fraction | Typical materials | What it contributes |
| --- | --- | --- |
| **Organic matrix** | Biochar, compost, manure, digestate, stabilised crop residues, humic substances | Carbon, cation-exchange capacity, porosity, aggregate stability, water retention, microbial habitat |
| **Mineral phase** | Urea, ammonium phosphates, potassium chloride or sulphate, limestone, dolomite, trace-element salts and chelates | Readily available N, P, K, Ca, Mg, S and micronutrients |
| **Binder or coating** | Lignosulfonate, starch, clay, wax, polymer coatings | Granule strength, dust control, separation of the fractions, controlled release |
| **Conditioning agents** | pH buffers, wetting agents, anti-caking agents | Handling, storage and application behaviour |

> The product is specified by two promises, not one: a **nutrient grade** (N-P-K and any secondary or micronutrient declaration) and an **organic-carbon or organic-matter content**. A product that declares only the grade is a mineral fertilizer with an organic filler; a product that declares only organic matter is an amendment. The organomineral claim depends on both being declared and both being agronomically meaningful.

## The Product Class

> *Organominerais* is a family, not a single recipe. The common thread is a declared organic-carbon fraction combined with a declared mineral nutrient analysis; the proportions, the organic source and the physical form vary widely.

| Product | Organic fraction | Mineral fraction | Living organisms | Primary promise |
| --- | --- | --- | --- | --- |
| **Mineral fertilizer** | None or a minor filler | Yes | No | A nutrient analysis |
| **Organic fertilizer** | Yes | Low or incidental | Sometimes | Organic matter plus nutrients |
| **Organomineral fertilizer** | Yes, declared | Yes, declared | Usually no | Combined nutrient supply and soil conditioning |
| **Biofertiliser** | A carrier may be present | Usually no | Yes | Biological nutrient supply |
| **Soil amendment** | Yes or mineral | No nutrient grade | No | Soil condition, not a nutrient promise |

> The Brazilian and European regulatory definitions do not use identical thresholds, and the category is often defined by a minimum organic-carbon content plus a nutrient declaration. That variation is a labelling problem, not a different practice: the technical content is the co-formulation of an organic matrix with mineral nutrients.

> Biochar-based products are the clearest case of the class, but they are not the whole class. Compost-based and manure-based organomineral fertilizers use the same logic with a more labile organic matrix; the choice changes the release pattern, the carbon stability and the contaminant risk.

## Why Combine Them

> The combination is justified when the two fractions do different work in the same application.

- **Immediate plus slow supply** — the mineral fraction feeds the crop now; the organic matrix holds water and nutrients and releases them over a longer period.
- **Cation-exchange capacity** — the organic fraction adds negative charge sites that retain calcium, magnesium, potassium and ammonium against leaching.
- **Structure and water** — organic matter binds mineral particles into aggregates, improving infiltration, aeration and water-holding capacity.
- **Microbial habitat** — porous organic matrices, especially biochar, provide surfaces and refuges for soil micro-organisms.
- **Waste valorisation** — agricultural, municipal and forestry residues become a formulated input instead of a disposal problem.
- **Carbon** — stable organic carbon, particularly high-temperature biochar, can be retained in soil for long periods; this is the basis of the carbon-removal claim.

> The evidence is conditional. Biochar benefits are largest in degraded, acidic or coarse-textured tropical soils and much less consistent in fertile temperate soils. Compost and manure bring labile carbon and nutrients but also variability, salinity and contaminant risk. A combined product is not automatically better than separate applications; it is better when the co-formulation solves a handling, segregation or release problem that separate applications do not.

## Production and Application

> The production route is a sequence of preparation, formulation and finishing steps.

| Step | What happens | What can go wrong |
| --- | --- | --- |
| **Organic-matrix preparation** | Composting, pyrolysis, drying, grinding and screening; contaminant testing | Immature compost, high salinity, heavy metals, pathogens, inconsistent carbon quality |
| **Mineral blending** | The mineral phase is calculated against the organic matrix's nutrient content and the target grade | Over- or under-supply of N, P or K; nutrient imbalance; segregation of fine and coarse particles |
| **Granulation or coating** | Drum, disc, extrusion or fluid-bed granulation; binder or coating applied | Weak granules, dust, caking, coating that delays release too far or not enough |
| **Drying and cooling** | Moisture reduced to a stable handling range | Over-drying, re-wetting, microbial contamination after drying |
| **Field application** | Broadcast, banded or incorporated at a rate based on the nutrient budget and the organic-carbon load | Excessive biochar or manure rates, poor placement, application at the wrong growth stage |

> Application is a nutrient-budget decision, not a product-slogan decision. The rate has to satisfy the crop's nutrient demand without overloading the soil with salt, contaminants or unstable carbon. The organic fraction is not a substitute for a soil test, and the mineral fraction is not a substitute for organic matter.

## Limits

> The category has real trade-offs, and the honest note states them.

- **Lower nutrient density** — an organomineral product carries fewer nutrients per tonne than a concentrated mineral fertilizer, so transport and handling cost per nutrient are higher.
- **Feedstock variability** — the organic matrix changes with source, season and process; the same grade can behave differently in the field.
- **Contaminants** — heavy metals, pathogens, plastics and persistent organic pollutants can enter through the organic fraction; testing and source control are part of the practice.
- **Nitrogen immobilisation** — a high C:N organic matrix can tie up nitrogen temporarily; the mineral blend has to compensate or the matrix has to be matured first.
- **Salinity and pH** — manure, digestate and some biochars can raise salinity or pH; the product has to be matched to the soil.
- **Biochar quality** — feedstock and pyrolysis temperature determine porosity, surface chemistry, alkalinity and carbon stability; "biochar" is not a specification.
- **Regulatory and certification limits** — organic-certification rules, contaminant thresholds and carbon-removal accounting differ by jurisdiction and are still evolving.

## What is a critical conceptual evaluation of this technical element instance?

The concept under evaluation is **Organomineral Fertilization**, defined above as *the practice of delivering organic matter and mineral nutrients together in one formulated product*. The evaluation applies the criteria of [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md).

**Verdicts.** Conceptual Identification — **pass**: the practice is distinguished from mineral fertilization, organic amendment, biofertilisation and mere co-application. Definitional Clarity — **pass**: the organic matrix, the mineral phase and the co-formulation are stated operationally. Conceptual Determinacy — **pass with qualification**: the boundary is a composition continuum, and the regulatory thresholds vary; the note admits the family rather than pretending to a universal cut-off. Internal Consistency — **pass**: practice, product and input are separated. Representational Adequacy — **qualified**: complete for the practice and the product class, but the agronomic response is site-specific and is linked rather than fully represented. Purpose Adequacy — **pass**: shaped for a grower or adviser deciding whether the combined input earns its place.

| Criterion | Verdict | Diagnostic |
| --- | --- | --- |
| Conceptual Identification | pass | Distinguished from mineral fertilization, organic amendment, biofertilisation and separate co-application. |
| Definitional Clarity | pass | Organic matrix, mineral phase and co-formulation are operationally defined. |
| Conceptual Determinacy | pass (qualified) | The boundary is a composition continuum; regulatory thresholds vary and are stated as such. |
| Internal Consistency | pass | Practice, product and input are separate branches; no definition depends on a second one. |
| Representational Adequacy | qualified | Covers the practice and product class; crop response is site-specific and linked, not modelled. |
| Purpose Adequacy | pass | Oriented to the decision to use, specify and apply the combined input. |

## References

- [Biochar](https://en.wikipedia.org/wiki/Biochar)
- [ITAGRA.CT](/view.html?p=notes/social/actor/private/research/esp/itagra-ct.md) — the Palencia technology centre whose GO BIOCHAR4SOIL project is a current biochar field-validation case
- [Fertilizer](https://en.wikipedia.org/wiki/Fertilizer) · [Compost](https://en.wikipedia.org/wiki/Compost) · [Soil organic matter](https://en.wikipedia.org/wiki/Soil_organic_matter)
- [Organic and mineral fertilizers](https://www.fertilizer.org/about-fertilizers/organic-and-mineral-fertilizers/) — the industry definition of the organo-mineral category
- [Fertilizer Industry](/view.html?p=notes/technica/production/industry/chemical/fertilizer.md) — the production system that supplies the mineral phase
- [Soil](/view.html?p=notes/nature/matter/geological/soil.md) — the natural body the practice acts on
- [Soil Health](/view.html?p=notes/technica/agrotecnica/soil-health.md) — the quality the organic fraction is meant to improve
- [Biofertiliser](/view.html?p=notes/technica/production/industry/chemical/biofertiliser.md) — the living-microbe alternative, distinct from the organomineral product
- [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) — the domain entry note
- [Crop Productivity](/view.html?p=notes/technica/agrotecnica/crop-productivity.md) — the yield the practice is meant to raise
- [Plant Cultivation Technical Domain](/view.html?p=notes/technica/agrotecnica/plant-cultivation-technical-domain.md) — the nutrient regime the product feeds
- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md) — the schema and the permitted link forms
- [Technica Atlas](/corpus/notes/technica/atlas.html) — the forest this decomposition feeds
