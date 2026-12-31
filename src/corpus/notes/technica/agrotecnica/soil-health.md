---
tags: [note, agro, agrotecnica, agriculture, soil, soil-health]
qa:
 - Is soil health a property of the soil, a quality of the soil for a stated use, or a metaphor that hides a value judgement?
 - Which indicators actually predict function, and which are only easy to measure?
 - Can soil health be improved without adding organic matter, and can it be maintained without removing land from production?
 - If crop rotation builds soil health, how should pasture be read — a system with almost no rotation by definition that nonetheless maintains soil?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Soil health belongs to `Technical Element (→ Kind) Technical Quality` — the degree to which desirable technical properties are possessed under relevant conditions.**

  It is not a `Technical Property` in the narrow sense: a property is something the soil has (clay content, pH), while a quality is a judgement about how well the soil performs against a purpose. The distinction matters because every indicator of soil health is a property, and the step from the indicators to the judgement is where the concept earns or loses its keep.

  ### What is this technical instance?

  > A soil that holds structure when it rains, takes water in rather than shedding it, cycles nutrients without leaking them, supports a diverse microbial community, and yields a crop without degrading under the next season — that soil is healthy in the agronomic sense. A compacted, crusted, acidified soil with a thin biological community and a low organic-matter reserve is not, even if its chemical analysis shows adequate nutrients.

  The concept is deliberately integrative. It says that the physical, chemical and biological condition of the soil cannot be managed separately: compaction reduces root exploration, which reduces nutrient uptake, which shows up as a chemical deficiency; loss of organic matter reduces aggregate stability, which increases erosion, which removes the nutrient-rich topsoil. Each indicator is a window on the same system.

  ### What is the recursive instance decomposition of this technical instance?

  The quality is assessed through three indicator families, and managed through the practices that move them:

  | Family | What it measures | Indicators |
  | --- | --- | --- |
  | **Physical** | The architecture of the soil | aggregate stability, bulk density, compaction, infiltration, water-holding capacity, crusting |
  | **Chemical** | The supply and retention of nutrients | pH, organic carbon, cation-exchange capacity, available P and K, salinity, aluminium saturation |
  | **Biological** | The living component | microbial biomass and respiration, earthworm counts, mycorrhizal colonisation, enzyme activity, organic-matter fractions |
  | **Management** | The practices that move the indicators | organic amendments, cover crops, reduced tillage, rotation, liming, nutrient balance, drainage |

  The indicators are not independent, and a minimum dataset has to be chosen for the purpose: a laboratory fertility test, a farmer's field assessment, and a monitoring programme for a watershed each need a different set. The [soil-analysis manual](/view.html?p=documents/books/oliveira-1979-manual-metodos-analise-solo.md) fixes the chemical conventions; the physical and biological indicators are far less standardised, which is one reason the concept is contested.
END
---

# Soil Health

> **Soil health** is the capacity of a soil to function — to sustain plant and animal productivity, maintain or improve water and air quality, and support the biological activity that keeps the system working. It is a quality of the soil *for a stated use*, not an intrinsic property: the same soil can be healthy for a pasture and poor for a root crop.

> The note is filed in [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) because it is a technical quality the grower manages, not a natural kind. The soil itself is [Soil](/view.html?p=notes/nature/matter/geological/soil.md); the process that makes it is [Weathering](/view.html?p=notes/nature/matter/geological/weathering.md); the laboratory methods that measure it are the [Oliveira manual](/view.html?p=documents/books/oliveira-1979-manual-metodos-analise-solo.md).

## Formulation

(TBD)

## Assessment

A soil-health assessment answers three questions in order: **what is the reference state** (the soil under native vegetation, or a well-managed comparable field), **which indicators deviate from it**, and **which deviation explains the observed function**. The reference is the hard part: a weathered tropical soil and a young temperate soil have different healthy states, and a single threshold applied to both is a category error.

Field tests — slake and dispersion tests, infiltration rings, penetrometers, spade diagnosis — are cheap and immediate; laboratory tests are precise and slow. The practical programmes combine them, and the honest ones report the indicators separately rather than collapsing them into a single score.

## Management

The practices that move soil health are the ones that add organic matter and reduce disturbance:

- **Organic amendments** — manure, compost, crop residues — feed the biological community and build aggregate stability; see [Organomineral Fertilization](/view.html?p=notes/technica/agrotecnica/organomineral-fertilization.md) for the combined organic-mineral input.
- **Cover crops and living mulch** — keep the soil covered between cash crops, capture residual nutrients and add root-derived carbon; see [Functional Vegetation](/view.html?p=notes/technica/agrotecnica/functional-vegetation.md).
- **Reduced or no tillage** — preserves structure and fungal networks, at the cost of more reliance on herbicides or mechanical weed control.
- **Rotation** — breaks pest and disease cycles and diversifies the residue and root inputs; see [Crop Rotation](/view.html?p=notes/technica/agrotecnica/crop-rotation.md).
- **Liming and nutrient balance** — corrects acidity and prevents the depletion that shows up first as a fertility problem.
- **Drainage and traffic management** — prevents the compaction that undoes the rest.

## The Critique

"Soil health" is a metaphor, and metaphors carry values. A soil is not ill or well in itself; it is more or less suitable for a purpose, and the purpose is chosen by the person doing the judging. The concept is useful because it forces the physical, chemical and biological dimensions into one frame, and dangerous when it becomes a single number that hides which function is being optimised and for whom. The defensible use is the one this note adopts: name the purpose, name the reference, report the indicators, and treat the score as a summary rather than a measurement.

## References

- [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) — the shelf this quality belongs to.
- [Soil](/view.html?p=notes/nature/matter/geological/soil.md) — the natural body being assessed.
- [Weathering](/view.html?p=notes/nature/matter/geological/weathering.md) — the process that produces the parent material.
- [Oliveira, L. B. de (Ed.). (1979). Manual de Métodos de Análise de Solo](/view.html?p=documents/books/oliveira-1979-manual-metodos-analise-solo.md) — the laboratory conventions.
- [Crop Productivity](/view.html?p=notes/technica/agrotecnica/crop-productivity.md) — the yield the quality is supposed to sustain.
- [Agroecosystem](/view.html?p=notes/technica/agrotecnica/agroecosystem.md) — the field model the quality is a state of.
- [Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md) — the discipline that warrants the indicators.
