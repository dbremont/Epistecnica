---
tags: [note, nature, living-process, biophysis, phenomena]
---

# Signal Transduction

> Signal transduction involves the transmission of signals within and between cells. Biochemists study the molecules and pathways involved in signal transduction and their role in cellular processes and disease.
>

## Structure-Based Kinase–Substrate Prediction

> Protein kinases phosphorylate specific substrate residues to regulate their activity, localisation and interactions, but over 95% of known phosphorylation sites still lack a known upstream kinase. Position-specific scoring matrices (PSSMs) predict kinase specificity from short sequence motifs, treating motif positions independently and missing distal docking determinants and kinases without experimental profiling.

> **AlphaFold Kinome (AFK)** adapts AlphaFold 3 into a kinase–substrate interaction predictor. It keeps the AlphaFold 3 weights fixed, adds LoRA adapters to the trunk, includes the catalytic cofactors Mg²⁺ and ADP, and uses catalytic-motif-conditioned structural supervision and an ensemble of 16 prediction heads to return calibrated interaction probabilities rather than a final 3D complex structure. On held-out human sites it lowers the median rank of the known kinase from 33 for PSSMs to 12 (31 to 12 on the subset of kinases profiled by PSSMs) and outperforms sequence-based deep-learning models and unmodified AlphaFold 3 baselines. Its site-level expected-true-discoveries trust score (ETD@10) separates high-confidence from uncertain phosphosites and supports selective abstention.

> AFK transfers zero-shot to fission yeast, recovering 33 of 42 annotated within-pathway kinase–substrate links and identifying previously unannotated mitotic substrates that were validated in vivo. Proteome-wide predictions for serine/threonine kinases across human and five model organisms—548,045 phosphosites and more than 154 million pairwise predictions—are released in the AlphaFold Protein Structure Database. The work is a preprint and is limited to serine/threonine kinases; it predicts intrinsic biochemical compatibility, which is necessary but not sufficient for phosphorylation in vivo, and omits explicit non-catalytic regulatory subunits.

## References

- https://en.wikipedia.org/wiki/Signal_transduction
- Basu, S., Zielinski, M., Assael, Y., Curran, J., Mottram, A., Latysheva, N., Abramson, J., Taylor, C., Cowie, A., Žemgulytė, A., Willmore, L., Leung, N., Tsangalidou, Z., Nowozin, S., Jumper, J., Hassabis, D., Nurse, P., & Kohli, P. (2026). Structure-based prediction of kinase signalling across evolution. *bioRxiv*. https://doi.org/10.64898/2026.12.10.772706

## Provenance

- Notion export: `Modelo/Nature/Conceptual Model Natural System/Signal Transduction 9382fbf7f4a64008914b5537b7193770.md`
