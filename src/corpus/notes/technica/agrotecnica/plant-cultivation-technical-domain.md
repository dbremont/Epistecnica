---
tags: [note, plant, cultivation, agriculture, technique]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **The Plant Cultivation Technical Domain belongs to the `Technical Domain` technical element type, which is also the default root; the aggregate is the bounded technical field itself.**

  The field's operative model — its entities, structures, processes, states and constraints — is a separate `Technical Domain Reality Model`, not the domain itself.

  More specifically:

  ```text
  Technical Domain
  └── Plant Cultivation Technical Domain (bounded field: raise the plant, take the yield)
  ```

  A technical domain is the aggregate of its field: the elements below are aggregated by the field, not typed by it. The field's operative model is a separate `Technical Domain Reality Model`. The domain is coherent because its members belong to different technical element types — `Constitutive Technical Object` propagules and machines, `Technical Mechanism` nutrient and water regimes, `General Technique` propagation and cultivation methods, `Technical Parameter` soil and moisture quantities, `Technical Standard` certification rules, `Technical Feedback` scouting and yield readings — yet relate through one common technical field: the deliberate raising of a plant population for a useful product.

  The `Technical Element Set` grouping below the root is admitted by the No-repetition exception: it scopes the instance family of sub-domains that would otherwise hang untyped off the root's own segment. No other segment repeats the root type.

  Secondary readings, kept as prose rather than compromise typing: an orchard, a nursery, or a greenhouse read as a `Production Technical System`; a tractor or a sprayer reads as a `Production Technical Object`; the field itself — soil, climate, water availability, biotic pressure — reads as a `Technical Domain Reality Model`. Each of these takes its own root in its own decomposition; no row here carries two types.

  Cross-space boundaries: growers, cooperatives, seed merchants, and buyers are social elements and stay in `social`/`actor`; the plant as a living system — organs, tissues, physiology, growth — is natural and is decomposed under the naturalis grammar; agricultural science, the inquiry that warrants knowing the plant, is epistemic scaffolding and lives in [Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md).

  ### What is this technical instance?

  > The Plant Cultivation Technical Domain is a raise-and-take ensemble instance: growers, agronomists, nursery workers, and equipment operators working seed lots, rooting media, soil profiles, water regimes, protection practices, protected houses, harvesting equipment, trial plots, and certification bodies, so that a specified plant population is established, kept growing, and harvested as an admissible product, under genotype, climate, soil, water, labor, and regulatory constraints.

  Boundary: cultivation is the deliberate growing of plants for a useful product. It **excludes** post-harvest transformation into manufactured goods (the post-harvest Food Value Chain side), the sector-of-industries container that frames crop and animal production together (Agriculture Production), the inquiry into the plant ([Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md)), and the social organization of cultivation. Genetic engineering of crops is admitted only as an instrument the improvement sub-domain calls on; it is decomposed in its own right.

  Lineage: seed gathering and shifting cultivation → vegetative propagation and the walled garden → systematic selection and the four-field rotation → the greenhouse and the synthetic fertilizer → hybrid and later recombinant breeding → controlled-environment and precision cultivation, sensors, and site-specific management.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: this table gives a middle-depth decomposition of one cultivation ensemble — the root set, its nine sub-domains, and the worked constituents beneath each. No deployment exemplars are carried; a branch that needs a concrete instance takes one.
  >
  > Typing reads directly from the instance path: the sub-domains resolve to the enclosing `Technical Element Set` grouping, and everything below a sub-domain resolves to the nearest enclosing type segment. Expansion is licensed by `(root) := <<Technical Element>> -> ... -> Technical Element Set` — a set nests inside a composite at any depth. Every backticked type segment groups instances and terminates on none.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Domain` → Plant Cultivation Technical Domain | Raise-and-take ensemble: the objects, mechanisms, techniques, parameters, practices, and standards that establish a plant population, keep it growing, and take the yield. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` | Grouping: the nine constituent sub-domains of the root domain. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set | Establishment of the plant population, from propagule selection to field-ready seedling. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `Constitutive Technical Object` | Grouping: the propagules and media the sub-domain works on. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `Constitutive Technical Object` → Seed Lot | Batched seed with stated cultivar, germination, moisture, and treatment. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `Constitutive Technical Object` → Rooting Medium | Substrate formulated for rooting and for transfer to the field. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `General Technique` | Grouping: the propagation techniques applied to propagules. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `General Technique` → Cold Stratification | Moist-chill treatment breaking dormancy ahead of sowing. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `General Technique` → Grafting | Scion-on-rootstock union carrying a named cultivar onto a chosen root system. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Propagation And Nursery Set → `General Technique` → Hardening-Off | Staged exposure acclimatizing the young plant to field conditions before transplant. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set | Management of the rooting medium as a deliverable resource. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Constitutive Technical Object` | Grouping: the medium itself and the amendments built on it. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Constitutive Technical Object` → Soil Profile | Sampled horizon sequence whose texture, structure, and organic matter bound rooting. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Constitutive Technical Object` → Compost Heap | Managed organic amendment built from residues and manure. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Mechanism` | Grouping: the soil processes the fertility regime works through. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Mechanism` → Cation Exchange Retention | Exchange capacity holding nutrient cations against leaching. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Mechanism` → Organic Matter Mineralization | Release of plant-available nitrogen from soil organic matter. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Parameter` | Grouping: the soil quantities a fertility decision turns on. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Parameter` → Cation Exchange Capacity | Exchangeable store bounding how much nutrient a soil can hold. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Soil And Fertility Set → `Technical Parameter` → Soil pH | Acidity bounding nutrient availability and toxicity thresholds. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set | Application and removal of water over the growing season. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Production Technical Object` | Grouping: the assemblies that deliver and sense water. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Production Technical Object` → Drip Irrigation Assembly | Emitters and lines delivering water and solutes at the root zone. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Production Technical Object` → Soil Moisture Probe | Buried sensor registering the profile state a scheduling decision reads. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Production Technical Object` → Irrigation Canal | Open conduit carrying water by gravity from source to field, with its offtakes and gates. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `General Technique` | Grouping: the regimes deciding when and how much to apply. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `General Technique` → Drip Scheduling | Application keyed to measured depletion rather than to a fixed calendar. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `General Technique` → Deficit Irrigation | Deliberate withholding bounding vegetative growth and favouring fruit. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Technical Parameter` | Grouping: the water quantities the regime is stated in. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Technical Parameter` → Field Capacity | Retained water after gravitational drainage, bounding irrigation trigger. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Water And Irrigation Set → `Technical Parameter` → Crop Coefficient | Crop-specific demand ratio turning reference evapotranspiration into a water need. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Crop Protection Set | Sub-domain of cultivation, elaborated elsewhere: the diagnostic, surveillance, forecasting, control, propagation-material, quarantine, and standards ensembles are decomposed in [Plant Health Technical Set](/view.html?p=notes/technica/agrotecnica/plant-health-technical-set.md), which this note points to rather than repeats. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set | Raising the crop under a controlled shell rather than in open ground. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` | Grouping: the enclosed production units realizing controlled cultivation. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House | Glazed structure coupling crop, climate unit, and fertigation loop. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Constitutive Technical Object` | Grouping: the assemblies carrying the climate and the root zone. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Constitutive Technical Object` → Climate Unit | Heating, ventilation, shading, and lighting actuators bounding the internal state. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Constitutive Technical Object` → Substrate Channel | Inert root zone fed by the fertigation loop rather than by soil. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Technical Mechanism` | Grouping: the controlled processes running inside the house. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Technical Mechanism` → Fertigation Dosing | Metered injection of nutrient solution at a stated concentration and pH. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Protected Cultivation Set → `Production Technical System` → Greenhouse House → `Technical Mechanism` → Temperature And Humidity Control | Actuation holding the internal climate inside the crop's band. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set | Producing cultivars that answer a stated production constraint. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `General Technique` | Grouping: the breeding methods that generate and select cultivar candidates. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `General Technique` → Controlled Crossing | Hand emasculation and pollination producing a named hybrid family. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `General Technique` → Mass Selection | Harvesting seed from the best individuals of a standing population. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `General Technique` → Multi-Location Trial | The same candidate grown across sites and seasons to expose genotype-by-environment response. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Production Technical Object` | Grouping: the stocks the improvement regime works from. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Production Technical Object` → Trial Plot | Replicated plot carrying one candidate under a stated protocol. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Production Technical Object` → Seed Bank Entry | Accession retained, catalogued, and regenerated to keep the line alive. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Constitutive Technique` | Grouping: the transformation embodied in the laboratory as instrument. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Constitutive Technique` → T-DNA-Mediated Transformation | Engineered insertion of a chosen construct into the regenerable explant. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Technical Constraint` | Grouping: the bounds that decide whether selection transfers at all. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Technical Constraint` → Genotype-Environment Interaction | Ranking change across sites and seasons, bounding prediction from a trial. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Varietal Improvement Set → `Technical Constraint` → Regeneration Difficulty | Loss of totipotency in recalcitrant species, bounding engineered routes. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set | Taking the product off the plant and keeping it admissible to the buyer. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Act` | Grouping: the acts that detach the product from the plant. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Act` → Cut | Detaching a fruit, stem, or tuber at a stated maturity. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Act` → Lift | Extracting roots, tubers, or bulbs from the worked ground. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Constitutive Technical Object` | Grouping: the installations that receive and hold the harvest. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Constitutive Technical Object` → Curing Barn | Staged drying and curing before storage. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Constitutive Technical Object` → Cold Store | Chilled chamber holding respiration and condensation within limits. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Parameter` | Grouping: the quantities a harvest decision and a storage regime turn on. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Parameter` → Maturity Index | Physiological or calendar state at which the product is picked or cut. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Technical Parameter` → Moisture Content | Water fraction bounding storage life and drying load. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Constitutive Technique` | Grouping: the technique embodied in the storage installation. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Harvest And Post-Harvest Set → `Constitutive Technique` → Controlled-Atmosphere Storage | Composition of the headspace bounding ripening and water loss. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set | Performing the field work at the required width, timing, and spacing. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Production Technical Object` | Grouping: the machines the field work is carried out with. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Production Technical Object` → Tractor And Implement Set | Power unit with plough, harrow, planter, and trailer realizing the passes. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Production Technical Object` → Combine Harvester | Cutting, threshing, and separating the standing crop in one pass. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Production Technical Object` → Precision Field Kit | Guidance, section control, and variable-rate hardware acting per pass. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Mechanism` | Grouping: the practices that organize the passes. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Mechanism` → Crop Rotation | Sequence of families over seasons breaking pest and nutrient cycles. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Mechanism` → Controlled Traffic Farming | Fixed wheel lanes and passes preserving soil structure across seasons. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Feedback` | Grouping: the measurements the next season's plan reads. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Feedback` → Yield Map | Georeferenced harvest mass registered per pass. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Field Operations And Mechanization Set → `Technical Feedback` → Canopy Imagery Pass | Aerial or satellite reading of cover and vigour ([Remote Sensing](/view.html?p=notes/technica/electrotenica/remote-sensing.md)). |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set | The admissible rules a lot must satisfy to be traded, planted, or certified. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Standard` | Grouping: the normative specifications the crop and the practice must meet. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Standard` → Seed Certification Standard | Generation, isolation, and purity rules a seed lot is graded against. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Standard` → Organic Certification Standard | Prohibited-input and buffer rules defining organic status. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Standard` → Phytosanitary Rule | Plant-health conditions stated for the entry and movement of planting material. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Institution` | Grouping: the bodies that hold the rules in force. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Institution` → Certification Body | Body inspecting seed lots and fields and issuing the certificate. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Institution` → Extension Service | Public body publishing the local regime and the recommended practices. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Evaluation` | Grouping: the assessments that decide admissibility. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Evaluation` → Certification Audit | Field and store inspection against the stated standard. |
  | `Technical Domain` → Plant Cultivation Technical Domain → `Technical Element Set` → Cultivation Standards And Governance Set → `Technical Evaluation` → Residue Assay | Measurement of residues against the pre-harvest interval and the maximum residue limit. |
END
---

# Plant Cultivation Technical Domain

> The Plant Cultivation Technical Domain is the technical ensemble that raises plants on purpose — from propagule selection and nursery raising through soil, water and protection regimes to harvest, post-harvest handling, and the standards that make a cultivated lot admissible.

> It is the complement of an inquiry: plant science establishes what a plant is and how it responds, while cultivation intervenes in it — setting substrate, water, nutrient, and protection regimes, then taking the yield. The two notes are cross-linked at the boundary between a warrantable claim and an acted-upon regime.

> This note treats plant cultivation as a middle-depth ensemble — the root set, its nine sub-domains, and the objects, mechanisms, techniques, parameters, and standards those sub-domains work with — following the schema in [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md). Deeper expansion of any sub-domain is a separate decomposition per sub-domain.

## Formulation

(TBD)

## References

- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md) (decomposition schema; middle depth per the guideline depth rule; No-repetition and Composite Instance Naming rules; default-root rule for secondary readings)
- [Agricultural Science](/view.html?p=notes/miscellanea/discipline/engineering/agricultural-science.md) (counterpart note: the inquiry this ensemble acts on)
- Agriculture Production (the sector-of-industries container this set is a member of; note removed, sector view lives in the social and production spaces)
- Food Value Chain (what the harvest becomes after cultivation ends; note removed, post-harvest side)
- [Remote Sensing](/view.html?p=notes/technica/electrotenica/remote-sensing.md) (the canopy and stand readings the field set consumes)
- [Biotechnology](/view.html?p=notes/technica/biotecnica/biotechnology.md) (sibling domain ensemble: engineering living substrates)
- [Boote et al. (2013)](/view.html?p=documents/papers/boote-2013-putting-mechanisms-crop-production-models-plant-cell-environment.md) (the process crop model that integrates the management variables this set runs)
