---
tags: [note, agro, agrotecnica, agriculture, pasture, livestock, grassland]
qa:
 - Is pasture a crop, a land use, or a production system — and does the answer change how it should be managed?
 - Which is the right measure of pasture performance: output per hectare, output per animal, or the persistence of the sward?
 - When does grazing become overgrazing — at a stocking rate, at a sward height, or at the point where the regrowth cannot recover?
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Pasture belongs to `Technical Element (→ Kind) Production Technical System` — an organized set of objects whose interaction realises a capability, here the production of grazed forage.**

  Read secondarily as a `Technical Element Set` (sward, soil, water, fence, animals), which is the same object described by its parts. The system reading is the root because the management problem is the interaction: a sward without grazing is a meadow, and a herd without a sward is a feedlot.

  ### What is this technical instance?

  > A sown ryegrass–white clover field in a temperate dairy region, rotationally grazed and cut for silage in spring; a native grass pasture in the cerrado, stocked at a rate the rainfall supports; a mountain sheepwalk; a wood pasture with scattered trees; a tropical *Brachiaria* pasture that carries cattle through the dry season. Each is land used for grazing, and each is a different technical system.

  The distinction that matters most is **sown versus native**. A sown pasture is a crop: species are chosen, the seedbed prepared, the soil limed and fertilised, and the sward renewed when it thins. A native pasture or rangeland is an ecosystem managed extensively, by stocking rate, fire and rest, with little or no sowing. The two sit on a continuum of intervention, and the management logic changes along it.

  ### What is the recursive instance decomposition of this technical instance?

  | Element | What it carries |
  | --- | --- |
  | **Sward** | The grass–legume–forb community: species, tiller density, leaf area, root reserves, persistence |
  | **Soil** | Structure, fertility, organic matter, water-holding capacity; the substrate the sward draws on |
  | **Grazing animal** | The defoliation regime: species, class, intake, selectivity, trampling |
  | **Water** | Drinking water and the moisture that drives regrowth |
  | **Infrastructure** | Fences, paddocks, lanes, shade, handling facilities |
  | **Management** | Stocking rate, rotation, rest periods, cutting, fertilisation, renewal |
  | **Environment** | Climate, slope, drainage, the surrounding landscape |

  The interactions are the system: the animal defoliates, the sward regrows from reserves, the soil supplies water and nutrients, and the manager decides how long the recovery lasts.
END
---

# Pasture

> **Pasture** is land used for grazing: an enclosed tract of managed grassland — mainly grasses, with legumes and other forbs — that is grazed by domesticated livestock through the growing season. In the narrow sense it is sown and tended; in the wider sense it includes rangeland and other unenclosed grazing land.

> It is filed in [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) as a `Production Technical System`, because a pasture is not just a field: it is the sward, the soil, the grazing animals, the fences and water, and the management that keeps the whole producing. The animals are husbandry; the sward is the crop; the system is the pasture.

## Formulation

(TBD)

## Management

The central variable is the **stocking rate** — animals per hectare — and it is the one that determines whether the system is sustainable. Too high, and the sward is grazed before it can replenish root reserves; too low, and the pasture matures, loses quality and is encroached by weeds or shrubs. The optimum is a range, not a point, and it moves with rainfall, soil and season.

The second variable is the **grazing method**:

- **Continuous grazing** — animals stay on the pasture; simple, and adequate at low stocking rates.
- **Rotational grazing** — paddocks are grazed and rested in sequence; the rest period lets the sward recover leaf area and root reserves, and the higher stocking density improves uniformity.
- **Strip or cell grazing** — a very short occupation and a long rest; higher labour and infrastructure, and a better control of the defoliation.
- **Cutting for hay or silage** — a conservation cut, which removes herbage but does not return nutrients; it is a different enterprise on the same land.

The third is **sward management**: the height at which the pasture is grazed (the residual), the timing of the rest, the renovation of a thinning sward, and the legume content, which fixes nitrogen and raises the feed quality.

## Productivity

Pasture output is measured in three different currencies, and they do not agree:

- **Dry matter per hectare** — the agronomic yield, the quantity of forage grown.
- **Liveweight gain or milk per hectare** — the animal output, which depends on the quality of the sward and the efficiency of conversion.
- **Output per animal** — the individual performance, which usually falls as stocking rate rises.

The classic trade-off is between the last two: increasing the stocking rate raises output per hectare up to a point, while lowering intake and performance per head. The economically optimal point is where the marginal hectare gain equals the marginal cost, which is a market question as much as an agronomic one.

## Degradation and the Environment

Overgrazing is not simply "too many animals": it is grazing that removes the sward faster than it can regrow, and it shows up first as a loss of palatable species, then as bare ground, then as erosion and compaction. The same process releases soil carbon and nutrients, and it is the mechanism behind much of the degradation attributed to livestock.

Well-managed pasture is the opposite case: a perennial cover that protects the soil, builds organic matter and supports biodiversity, and that can be a carbon sink rather than a source. The difference between the two outcomes is management, not the animal — which is why the pasture, and not the herd alone, is the technical system to judge.

## References

- Wikipedia. (2026). [Pasture](https://en.wikipedia.org/wiki/Pasture).
- Vallentine, J. F. (2001). *Grazing management* (2nd ed.). Academic Press.
- Hodgson, J. (1990). *Grazing management: Science into practice*. Longman.
- [Agrotecnica](/view.html?p=notes/technica/agrotecnica/agrotecnica.md) — the shelf this system belongs to.
- [Animal Husbandry](/view.html?p=notes/technica/agrotecnica/animal-husbandry-technical-set.md) — the herd the pasture feeds.
- [Cow Production](/view.html?p=notes/technica/production/industry/agrifood/animal/cow-production.md) — the animal production the pasture supports.
- [Soil Health](/view.html?p=notes/technica/agrotecnica/soil-health.md) — the quality grazing can build or destroy.
- [Crop Rotation](/view.html?p=notes/technica/agrotecnica/crop-rotation.md) — the ley phase in a rotation.
- [Agroecosystem](/view.html?p=notes/technica/agrotecnica/agroecosystem.md) — the field model the pasture is a state of.
