---
tags: [note, social, collective, people, community, yoruba, nigeria, benin, city-state, kingship, urban]
decomposition: BEGIN
  ### What is this social instance?

  > Yorubaland is a region of forest, derived savanna, and rolling hills, with dense walled towns at its centre. A town is made up of compounds, the *agbo ile*, each headed by a senior man and inhabited by a patrilineal lineage; compounds are grouped into quarters, and quarters make up the town. Farming is carried on outside the walls, while craft, trade, and administration concentrate in the town. Markets, many of them controlled by women, link town and countryside and carry long-distance trade.

  > The city-state is the political frame. An *oba*, a sacred king, rules with a council of chiefs; his person is surrounded by ritual prohibitions, and his palace is the ritual and administrative centre. Below him are titled chiefs, ward heads, and the heads of the major lineages. The Ogboni society, the *Oro* and *Egungun* masked associations, and the age grades cut across the lineage order, and the king rules through them as much as through a bureaucracy.

  > Religion is equally institutional. The *orisha* — Olorun, Eshu, Ogun, Shango, Obatala, Yemoja, Oshun, Orunmila, and many others — are the deities of a system served by priests and priestesses, festivals, and divination. Ifa divination, performed by *babalawo*, is a body of verses and a procedure for decision; it is one of the great intellectual achievements of the region and has travelled with the Atlantic diaspora.

  ### What type of social element does this instance belong to?

  **Yoruba People belongs to `Social Compound` as a `Collective`, and more specifically as a `Community`** — a plurality of agents connected through shared identity, mutual recognition, common life, place, practice, and a sense of belonging. Its layer is **Ontic** where towns, compounds, palaces, markets, and lineages exist extra-mentally, and **Synontic** where Yoruba identity and the sacredness of kingship exist through shared recognition. Its facet is **political and urban first**: kingship, city-state organisation, chieftaincy, and civic association are the dominant constitutive relations; kinship, market exchange, and religion are close behind.

  Readable secondarily as a **Cultural Collective** (where language, orisha religion, art, and shared origin narratives dominate), as a **Population** (where the demographic aggregate dominates), and, for each city-state, as a `Polity` or `Chiefdom`. Those readings are prose, not second trees; the tree below types the people once and carries the city-states inside it as parts of the people’s political organisation.

  The note does **not** type the Yoruba as a single `Polity`. There was no Yoruba king of all Yoruba, no common capital, and no unified administration. The Oyo empire at its height extracted tribute and imposed a hegemony over a wide area, but it was one city-state’s imperial project, not a Yoruba state. That distinction is the point of the note’s disambiguation.

  ### Is the type of this `social element instance` unambiguous?

  > No, and the ambiguity has three layers. First, **the name is a language and a cultural sphere**: “Yoruba” covers many city-states, dialects, and local identities, and the term itself was consolidated in the nineteenth century. Second, **the boundary is porous**: Yoruba-speaking communities in Benin, Togo, and the diaspora, and the internal distinction between Yoruba proper and groups such as the Okun and the Itsekiri, complicate any simple count. Third, **the unit is not a polity**: the city-state, not the people, is the political form.

  > The note resolves the ambiguity by qualification: it treats the Yoruba-speaking peoples of south-western Nigeria and eastern Benin as the community, names the city-states as polities within it, and avoids the assumption that a shared language implies a shared government. “Community” and “people” are the better type terms; “kingdom” belongs to the city-state reading.

  ### Which facet does this element belong to, if applicable?

  > **Political and urban first**: kingship, city walls, palaces, chieftaincy, and civic association. **Kinship second**: compounds, lineages, marriage, and descent. **Economic third**: markets, craft guilds, long-distance trade, and agriculture. **Religious fourth**: orisha cults, Ifa divination, festivals, and priesthood. The urban and the ritual are fused: the king is a sacred figure, and the town’s identity is carried by its deities and its origin narrative.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one people, decomposed at the depth of its population, language, territory, urban organisation, kinship, kingship, city-states, associations, markets, religion, law, and external relations. The tree is scoped to the Yoruba as a community and does not absorb the Edo, the Fon, or the Nigerian state.
  >
  > Stopping rule: a row is terminal when it names a constituent set, an institution, a practice, a relation, or a linked people.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Compound` | Root type: the generic bounded collective. |
  | `Social Compound` `(→ Instance)` Yoruba People | The Yoruba-speaking peoples of south-western Nigeria and eastern Benin: a community of city-states sharing language, origin narratives, and orisha religion. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Population | The people themselves and their demographic structure, including towns, rural hamlets, and the diaspora. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Population `(→ Part)` Compound | The *agbo ile*, the patrilineal residential compound headed by a senior man, the basic unit of town life. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Language | Yoruba, a tonal Volta–Niger language of the Niger–Congo family, with a rich oral literature and a standard written form. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Territory | Yorubaland in south-western Nigeria and eastern Benin, with its towns, farmlands, and trade routes. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Lineage Set | The patrilineal descent groups, the *idile*, that own compounds, titles, and ritual obligations. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Lineage Set `(→ Kind)` Royal Lineage | The descent group from which the king is drawn, holding a privileged relation to the town’s founding. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Lineage Set `(→ Kind)` Commoner Lineage | The descent groups that hold compound land, titles, and craft or ritual offices. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Kingship | The sacred office through which a town is constituted as a political and ritual community. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Kingship `(→ Part)` Oba | The king, a sacred figure whose person and palace concentrate the town’s authority and ritual well-being. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Kingship `(→ Part)` King’s Council | The titled chiefs who advise the king, hold offices, and share in the government of the town. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` City-State Set | The independent or semi-independent city-states, each with its own king, council, and territory. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` City-State Set `(→ Part)` Capital Town | The walled capital that gives the city-state its name and its ritual centre. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` City-State Set `(→ Part)` Subject Town and Village | The smaller settlements that owe allegiance, tribute, or military service to a capital. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Association Set | The voluntary and ascriptive associations that cut across lineage and quarter. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Association Set `(→ Kind)` Occupational Guild | The guilds of hunters, blacksmiths, weavers, carvers, and other crafts, with their own titles and rites. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Association Set `(→ Kind)` Religious Society | The Ogboni, Oro, Egungun, and Gelede associations, which combine ritual, policing, and civic functions. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Market System | The markets that link town and countryside and carry regional and long-distance trade. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Marriage and Household | The rules and transactions through which compounds reproduce and bind themselves to one another. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Marriage and Household `(→ Part)` Polygynous Compound Household | The household form in which a man may have several wives, each with her own room and economic activity. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Livelihood | The productive side of Yoruba life: farming, craft, trade, and wage labour. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Livelihood `(→ Part)` Farming | The cultivation of yams, cassava, maize, and other crops in the fields around the towns. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Livelihood `(→ Part)` Long-Distance Trade | The exchange of kola, cloth, salt, and other goods across the region and toward the coast. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Orisha Cult Set | The cults of the deities through which the world, the town, and the person are understood and addressed. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Orisha Cult Set `(→ Part)` Ifa Divination | The system of verses and divination through which decisions are taken and misfortune explained. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Orisha Cult Set `(→ Part)` Priesthood | The priests and priestesses who serve the deities and conduct their festivals. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Customary Justice | The process through which offences are heard and relations restored. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` Customary Justice `(→ Part)` King’s Court | The court of the king and his chiefs, where grave disputes and political offences are heard. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` External Relations | The relations through which Yoruba city-states are bound to neighbours, the Atlantic world, and the state. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` External Relations `(→ Part)` Neighbouring Peoples | Relations of trade, war, and diplomacy with the Edo, Fon, Nupe, and other neighbours. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` External Relations `(→ Part)` Atlantic Slave Trade and Diaspora | The forced migration that carried Yoruba religion and culture to the Americas and shaped local politics. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Part)` External Relations `(→ Part)` Colonial and Postcolonial State | The British administration, the colony and protectorate, and the Nigerian state. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Association)` `Social Relation` `(→ Kind)` Kinship | The patrilineal and affinal relations through which Yoruba compounds and lineages reproduce themselves. |
  | `Social Compound` `(→ Instance)` Yoruba People `(→ Association)` `Social Compound` `(→ Instance)` Society | The wider social order within which Yoruba city-states are embedded. |

  ### Which are the tags that can be used to enrich the nodes of the decomposition?

  > Tags qualify nodes; they never replace the underlying kind. `Yoruba-Speaking`, `Urban`, `City-State`, `Monarchical`, `Kinship-Based`, `Recognition-Based`, `Enduring`, and `Trade-Centred` apply to the people and its constitutive relations. `Agentic` applies at the level of the city-state, the town, the compound, and the guild, not to an all-Yoruba polity; the people as a whole is not a corporate decision-maker.

  ### What is a critical conceptual evaluation of this `social element instance`?

  > Evaluated with the concept-assessment criteria of [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md), covering its minimum set (identification, clarity, determinacy, consistency, representational adequacy, and purpose adequacy) plus the criteria where this concept scores notably high or low:

  | **Category** | **Criteria** | **Yoruba People** |
  | --- | --- | --- |
  | Conceptual Specification | **Conceptual Identification** | High for the Yoruba-speaking peoples of Nigeria and Benin; Low for the bare name, which also names a language and a cultural sphere |
  | Conceptual Specification | **Definitional Clarity** | Moderate (language, city-state, orisha religion, and origin narrative overlap; no single criterion is sufficient) |
  | Conceptual Specification | **Conceptual Determinacy** | Moderate (the boundary with the Edo, Fon, and Okun is porous; city-state membership is clearer than ethnic membership) |
  | Conceptual Specification | **Internal Consistency** | High (kingship, chieftaincy, lineages, guilds, and markets are compatible; the absence of a single Yoruba state is not a contradiction) |
  | Conceptual Specification | **Structural Coherence** | High (people, city-state, town, compound, and lineage are distinct levels) |
  | Representational Adequacy | **Extensional Fidelity** | Moderate–High (the major city-states are well documented; smaller towns and the diaspora are less evenly covered) |
  | Representational Adequacy | **Intensional Adequacy** | High (Yoruba language, sacred kingship, compound organisation, and orisha cults identify the intended people) |
  | Representational Adequacy | **Discriminative Power** | High against the Edo and Fon; Moderate against neighbouring Volta–Niger communities |
  | Representational Adequacy | **Granularity Adequacy** | High for urban and political anthropology; Moderate for a modern Nigerian ethnic category |
  | Conceptual Economy | **Ontological Parsimony** | Moderate (the concept carries city-states, kingship, and a pantheon; it is not a minimal collective) |
  | Conceptual Economy | **Conceptual Distinctiveness** | High (the Yoruba case is canonical for African urbanism and sacred kingship) |
  | Epistemic Performance | **Epistemic Leverage** | High (Bascom’s synthesis and the large literature on Yoruba towns, art, and religion) |
  | Epistemic Performance | **Inferential Productivity** | High (predicts the compound-town structure, the role of guilds and markets, and the limits of royal power) |
  | Integration and Generality | **Contextual Robustness** | Moderate (the concept survives colonialism and the Nigerian state, but the city-state order has been transformed) |
  | Integration and Generality | **Temporal Stability** | Moderate (the name and the orisha cults persist; the political order does not) |
  | Operational and Methodological Validity | **Operationalizability** | Moderate (towns, compounds, and titles are observable; ethnic membership is often self- or other-ascribed) |
  | Operational and Methodological Validity | **Measurement Validity** | Low–Moderate (population estimates vary widely; language speakers are not the same as ethnic members) |
  | Normative and Strategic Adequacy | **Purpose Adequacy** | High for ethnographic, comparative, and urban-history purposes; Low for precise demographic or policy targeting |
  | Normative and Strategic Adequacy | **Misuse Resistance** | Moderate (the “Yoruba” label can be treated as a timeless nation; the note’s city-state framing resists that) |

  > Verdict: the concept passes identification for the Yoruba-speaking peoples, structural coherence, distinctiveness, leverage, and inferential productivity. It is weaker in definitional clarity, boundary determinacy, demographic measurement, and temporal stability. The concept earns its place when qualified as a **community of city-states sharing language, sacred kingship, and orisha religion**, not as a single kingdom or a modern ethnic bloc. Its characteristic risk is to project the nineteenth-century category “Yoruba” back onto a field of towns that did not think of themselves as one people.
END
---

# Yoruba People

> The **Yoruba** are a Yoruba-speaking people of south-western Nigeria and eastern Benin, organised historically into **city-states** — Ile-Ife, Oyo, Ijebu, Egba, Ijesa, Ekiti, Ondo, Ketu, and others — each with a sacred king, a council of chiefs, lineage compounds, occupational associations, and markets. They are the classic case of **urban and monarchical organisation** in tropical Africa: dense towns, long-distance trade, and a kingship that is at once political, ritual, and judicial.

> This note treats the Yoruba as a **people and a community**, and keeps the **city-states** distinct from the people. “Yoruba” names a language and a cultural sphere, not a single kingdom; the city-states shared origin narratives, deities, and institutions but never a common government, and the Oyo empire was a hegemony over some of them rather than a Yoruba state. Population estimates vary widely and are not relied on here.

> The canonical synthesis is William Bascom’s *The Yoruba of Southwestern Nigeria* (1969), which presents kingship, kinship, religion, economy, and the city-state order in one frame. Bascom also produced the standard study of Ifa divination, and his account is read alongside the large later literature on Yoruba towns, art, and Atlantic diaspora religions.

## Formulation

(TBD)

## QA

### Were the Yoruba a kingdom?

> No. They were a family of city-states, each with its own king and council. Oyo built an empire and extracted tribute over a wide area, but it did not rule all Yoruba-speaking people, and its hegemony was contested. The people shared language, origin narratives, and deities, not a government.

### What was the role of the king?

> The *oba* was a sacred king: his person concentrated the ritual well-being of the town, and his palace was the centre of administration and ceremony. He ruled with a council of chiefs, and his power was checked by them, by the major lineages, and by the ritual associations. Kingship was thus both political and religious, and the two cannot be separated.

### How did the compound organise daily life?

> The *agbo ile* was a patrilineal residential compound headed by a senior man. It held land, titles, and ritual obligations, and its members farmed, traded, and married from it. Compounds were grouped into quarters, and quarters into the town; the whole urban order was built out of these descent-based residential units.

### What is Ifa?

> Ifa is a system of divination and a body of oral literature. A *babalawo* casts palm nuts or a divining chain to select one of 256 signs, each with its own verses, and the client’s problem is interpreted through those verses. It is used for personal decisions, political consultations, and the diagnosis of misfortune, and it has travelled with the Atlantic diaspora.

### What changed under colonial rule?

> The British incorporated Yorubaland into the colony and protectorate of Nigeria, subordinated the city-states to a colonial administration, and reshaped kingship through indirect rule. Missionary Christianity and Islam, cash cropping, and migration to Lagos and other cities transformed the society. The city-state order survives in titles, festivals, and local politics, but not as a system of independent polities.

## References

- Bascom, W. (1969). *The Yoruba of southwestern Nigeria*. Holt, Rinehart and Winston.
- Bascom, W. (1969). *Ifa divination: Communication between gods and men in West Africa*. Indiana University Press.
- Peel, J. D. Y. (2000). *Religious encounter and the making of the Yoruba*. Indiana University Press.
- Wikipedia, “Yoruba people,” https://en.wikipedia.org/wiki/Yoruba_people
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md)
- [Lele People](/view.html?p=notes/social/collective/people/lele-people.md) · [Kinship](/view.html?p=notes/social/relation/kinship.md) · [Collective](/view.html?p=notes/social/collective/readme.md) — the corpus neighbours.
