---
tags: [note, social, unfinished]
qa:
- How to compare property models?
- How to characterize a property regime?
- Can property exist outside of social recognition?
- What are the different models or theories of property?
- How does property emerge in non-human species, if at all?
- What is the ontological nature of the concept of property?
- How does property differ from possession, control, or access?
- What fundamental problems does the concept of property aim to solve?
- What are the biological, cognitive, and psychological foundations of property?
- What are the main theories of property (e.g. natural rights, social contract, labor-based, utilitarian, legal-institutional)?
- Role (Essence)
- Technique Reification
- How is asset tokenization used in practice? Does it function as a mechanism for circumventing existing legal and regulatory frameworks by introducing a new form of asset representation, ownership, or investment? What are its legal and economic implications?
decomposition: BEGIN
  ### What is this social instance?

  > A property right fixes *who stands in what relation to which object, and against whom*: the standing that makes an object someone's rather than anyone's, and the answer to what its holder may do, what others may not, and who may change the arrangement. It is the relation, not the thing and not the person — one field can carry ownership, a lease, an easement and a mortgage at once, held by four different parties, and the field itself carries none of them.

  > The concept was made by Roman law's separation of *dominium* from mere *possessio*, and has been remade twice since. Hohfeld's analysis (1913, 1917) dissolved "property" into jural relations — claim and duty, privilege and no-right, power and liability, immunity and disability — so that what had been read as a relation between a person and a thing became a set of relations among persons about a thing. Honoré's incidents (1961) gave ownership an internal structure: to possess, to use, to manage, to take the income, to take the capital, to be secure, to transmit, to hold without term, to prevent harm, to be liable to execution, and to hold a residuary title. Berle and Means (1932) then split the bundle along the seam every shareholder now lives in — ownership from control.

  > Two consequences follow, and both are already in the decomposition below. First, "property right" names a bundle *and* any of its members: a tenant holds a property right without owning, so a question about property stays under-specified until the incident is named. Second, the object has drifted off the land — the intangible and the virtual object now carry the same incidents — which is why the tokenization material in the references is a property question and not a technical one.

  ### What social element type does this social instance belong to?

  **A property right belongs to `Social Relation`** — `Social Element (→ Kind)` `Ontic (→ Kind)` `Social Relation` — the recognized standing of a holder over an object, held against the parties on whom the correlative duty falls. It is a property neither of the holder nor of the thing: the same person, holding the same object, has a different property right under a different regime, and the object is unchanged by the transfer.

  Read as **Ontic** where it is enforced: a claim that courts, police and neighbours actually honour. Read as **Synontic** where its content exists through recognition alone: which incidents the bundle contains, who may hold it and what may be owned are settled by a rule-complex, not found in the thing. The two are the same relation seen from its effective and its constituted side, and the note's question whether property can exist outside social recognition is the question of what remains when the second is withdrawn.

  It is **not a kind of object** — the object is what the relation ranges over, documented at [Asset](/view.html?p=notes/social/synontic/asset.md), which is why a thing can be an asset under one property right and not under another. It is **not its genus**: [Rights](/view.html?p=notes/social/normative/right.md) is the recognized claim with its duty-bearer, and property is the species whose duty-bearers are unspecified and whose object is held rather than owed. It is **not possession** — factual control, which the law may protect without a right and which a thief has — nor **ownership**, which is the fullest bundle one title among several can carry.

  ### Which facet does this element belong to, if applicable?

  > Legal first: the rule that allocates and enforces the incidents is the dominant causal mechanism — who may exclude, use and dispose, and who bears the correlative duty. Economic where provisioning, investment and exchange explain what the allocation is *for*; political where the regime itself is legislated, expropriated or redistributed; normative where the justification of the bundle is at issue. See [Facet](/view.html?p=notes/social/meta/facet.md).

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: property right as the relation itself — the incidents it bundles, the party in whom they sit, the parties they bind, the object they range over, the form they take in law, and the regime that fixes who may hold which bundle.
  >
  > Stopping rule: a row is terminal when it names an incident, a holder kind, a duty-bearer kind, an object kind, a title, a regime or an attribute.
  >
  > Identity: paths begin at `Social Element`, one labelled link per row, type segments backticked, instances Title Case.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right | The recognized standing of a holder over an object against the duty-bearers. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Incident | An incident is one of the several relations the bundle is composed of; a property right is not one relation but a set, and which members it contains is the whole of the disagreement between regimes. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Incident `(→ Kind)` Claim Right | The claim that others not interfere — the incident that makes the relation property rather than mere use. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Incident `(→ Kind)` Liberty | The holder's privilege to use, consume, alter, exclude or leave idle, with no duty to use it well. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Incident `(→ Kind)` Power | The capacity to alter the relation itself: sell, lease, mortgage, bequeath, abandon, or grant another a right within it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Incident `(→ Kind)` Immunity | Protection against divestment without the holder's own act — expropriation and taxation work only by a further rule, never by the incidents the bundle already contains. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Holder | The party in whom the incidents sit; the same bundle held by a different kind of party is a different property regime. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Holder `(→ Kind)` Individual Holder | A natural person, holding alone. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Holder `(→ Kind)` Collective Holder | Several parties holding together — joint tenancy, co-ownership, shareholder equity, cooperative membership — with the incidents divided by agreement or by rule. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Holder `(→ Kind)` Public Holder | The state, an agency or a state-owned enterprise, holding in a public capacity rather than as a legal person among others. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Holder `(→ Kind)` Common Holder | A bounded community of users holding jointly under its own rules of access and withdrawal, distinct from both private and public holding. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Duty-Bearer | The party on whom the correlative duty falls; whether it is everyone or someone in particular is what separates property from contract. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Duty-Bearer `(→ Kind)` Unspecified Duty-Bearer | Everyone else: the *in rem* exclusion that makes property a claim against the world, and the reason the relation survives changes in who the neighbours are. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Has)` Duty-Bearer `(→ Kind)` Specified Duty-Bearer | A particular party bound by the relation — tenant, licensee, borrower, covenantor — the *in personam* side every lease and mortgage adds to the *in rem* core. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Association)` Object | What the relation ranges over. Associated, never part: the object is not a constituent of the right, and the right survives the object's replacement. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Association)` Object `(→ Kind)` Material Object | Land, buildings, machines, vehicles, inventory, livestock — the paradigm case, and the one every theory of property was written against. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Association)` Object `(→ Kind)` Intangible Object | Patent, copyright, trademark, trade secret, design: an object whose boundaries are drawn by the rule that creates it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Association)` Object `(→ Kind)` Financial Claim | Share, bond, deposit, derivative: an object that is itself a relation of indebtedness, held as property by being a claim on someone. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Association)` Object `(→ Kind)` Virtual Object | Token, account entry, licence key, in-world asset: an object that exists only as an entry in a system, where the property right and the access rule cannot be separated. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title | The form the bundle takes in law; titles differ in which incidents they carry, not in what they are rights over. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Ownership | The fullest bundle the regime allows one holder: claim, liberty, power and immunity together, subject only to the rules that constitute them. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Possession | Factual control recognized as a title — the root of prescriptive and adverse acquisition, and the state of the holder who has no right but is protected anyway. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Usufruct | Use and enjoyment of another's object, including its fruits, without the power to dispose of it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Leasehold | Time-bounded use on terms, held of another's larger bundle. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Servitude | A partial right over another's object that persists with the object rather than the holder — way, water, light, support. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Title `(→ Kind)` Security Interest | A power of disposition held conditionally, as security for a debt: mortgage, charge, pledge, lien. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime | The rule-complex that fixes which party may hold which incidents over which objects, and how they transfer. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime `(→ Kind)` Private Property | Incidents concentrated in private holders with free transfer, the state guaranteeing the relation rather than holding it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime `(→ Kind)` Public Property | Incidents held by the state or its agencies, with access and disposal fixed by public law rather than by the holder's will. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime `(→ Kind)` Cooperative Property | Incidents held by members as a body, with control democratic and surplus allocated by participation rather than by contributed capital. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime `(→ Kind)` Common Property | Incidents held by a bounded community under rules of access, use and exclusion it makes for itself — not open access, which is the absence of a property relation rather than a form of it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Kind)` Regime `(→ Kind)` Mixed Property | Incidents split across holders of different kinds — public ownership with private concession, state equity beside private equity, municipal land under a long lease. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Attribute)` `Social Property` | A characteristic attributed to the relation itself — how exclusive, transferable, divisible and durable it is — as distinct from the incidents that compose it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Attribute)` `Social Property` `(→ Instance)` Exclusivity | How far the holder can keep others out, and at what cost to them: absolute against the world at one end, shared access at the other. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Attribute)` `Social Property` `(→ Instance)` Transferability | Whether and how the incidents can move to another holder — sale, gift, inheritance, or inalienable title held for as long as the holder lives. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Attribute)` `Social Property` `(→ Instance)` Divisibility | How finely the bundle can be split across holders: the reason a single object can carry ownership, lease, mortgage and servitude at once. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Relation` `(→ Instance)` Property Right `(→ Attribute)` `Social Property` `(→ Instance)` Duration | Whether the relation runs indefinitely or for a term — and, for terms, what happens to the incidents at the end. |

  ### What is a critical conceptual evaluation of this social element instance?

  > Evaluated with the concept-assessment criteria of [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md), covering its minimum set (identification, clarity, determinacy, consistency, representational and purpose adequacy) plus the criteria where this concept scores notably high or low:

  > **Verdict:** the concept is ontologically sound once typed as a `Social Relation` and structurally coherent — incidents, holder, duty-bearer, object, title and regime are separable dimensions and the decomposition keeps them apart. It is conceptually over-extended: one word names the whole bundle (ownership) and any single incident (a lease, an easement), so identification and determinacy stay moderate until the incident is named, and the boundary with contract, possession and access is drawn by argument rather than carried by the term. The category is old, portable and productive — Roman law to tokenised assets — and its weaknesses are boundary weaknesses, not failures at the core.

  | **Category** | **Criteria** | **Property Right** |
  | --- | --- | --- |
  | Conceptual Specification | **Conceptual Identification** | Moderate (one term covers the whole bundle and each of its incidents; identification requires naming which incident is meant) |
  | Conceptual Specification | **Definitional Clarity** | Moderate–High (holder, duty-bearer, object and incident stated explicitly here; ordinary usage leaves them implicit) |
  | Conceptual Specification | **Conceptual Determinacy** | Moderate (intangible and virtual objects, and the property/contract boundary, leave borderline cases open) |
  | Conceptual Specification | **Definitional Completeness** | Moderate (which incidents count is fixed by the regime, not by the definition) |
  | Conceptual Specification | **Internal Consistency** | High (the incident decomposition is mutually compatible; no member of the bundle contradicts another) |
  | Conceptual Specification | **Structural Coherence** | High (incidents, holder, duty-bearer, object, title and regime are distinct dimensions, kept apart in the decomposition) |
  | Conceptual Specification | **Conceptual Tractability** | High (decomposes to terminal leaves and is usable without further stipulation) |
  | Representational Adequacy | **Extensional Fidelity** | Moderate (common property and open access leak into one another; effective control is often property in fact without title) |
  | Representational Adequacy | **Intensional Adequacy** | High (the incidents capture exclusion, use, disposition and security — what the concept is for) |
  | Representational Adequacy | **Ontological Adequacy** | High as a `Social Relation` (the ordinary "property is an object" reading mischaracterises a relation as a thing, and is the failure this typing repairs) |
  | Representational Adequacy | **Discriminative Power** | Moderate–High (separates property from possession, licence and contract sharply in law, weakly in speech) |
  | Representational Adequacy | **Granularity Adequacy** | High (the bundle splits to whatever depth a question needs) |
  | Conceptual Economy | **Ontological Parsimony** | Moderate (overlaps ownership, title, right and asset; each does work the others do not, but the overlap invites double counting) |
  | Conceptual Economy | **Conceptual Distinctiveness** | High against contract and possession; Moderate against ownership, which is a title within the relation rather than another concept) |
  | Conceptual Economy | **Redundancy Control** | Moderate ("property" and "ownership" duplicate in ordinary use; the corpus keeps both, ownership as a title and property as the relation) |
  | Conceptual Economy | **Boundary Differentiation** | Moderate (separable from possession and access by explicit criteria; separable from contract only by the duty-bearer test) |
  | Epistemic Performance | **Epistemic Leverage** | High (carries exclusion, investment, titling, inequality and regime comparison) |
  | Epistemic Performance | **Inferential Productivity** | High (predicts who bears the cost of exclusion, who can pledge, what can be sold) |
  | Epistemic Performance | **Explanatory Power** | High (explains investment, the tragedy-of-the-commons misdiagnosis, and dead capital held without title) |
  | Integration and Generality | **Contextual Robustness** | High (travels across civil and common law, and across regimes that disagree about its content) |
  | Integration and Generality | **Temporal Stability** | Moderate–High (the concept persists from Roman law to tokens; the incidents it bundles do not) |
  | Integration and Generality | **Combinatorial Fluidity** | High (couples with contract, status, sovereignty, capital and the technical object) |
  | Operational and Methodological Validity | **Operationalizability** | High (registries, cadastre, title deeds, share ledgers) |
  | Operational and Methodological Validity | **Measurement Validity** | Moderate (formal title is measurable, effective control is not, and the two are routinely conflated) |
  | Normative and Strategic Adequacy | **Purpose Adequacy** | High (adequate for regime comparison and allocation questions; weak if asked to settle which regime is just) |
  | Normative and Strategic Adequacy | **Performative Effects** | Notable (titling creates the holder it records, and the register changes what it measures) |
  | Normative and Strategic Adequacy | **Misuse Resistance** | Low–Moderate (the word absorbs any claim — "intellectual property", "my property" for access — which is how the boundary erodes) |

  ### Which are the related concepts?

  | Concept | Description | Relation to Property Rights |
  |---|---|---|
  | Property | Social institution governing relationships between subjects and assets. | Social foundation within which property rights are constituted. |
  | Ownership | Recognized position of holding an asset as one's own. | Principal bundle of property rights associated with an asset. |
  | Possession | Actual physical or effective control over an asset. | May constitute a right or exist independently of ownership. |
  | Tenure | Conditions under which a subject holds, occupies, or uses an asset. | Defines the terms and duration of certain property entitlements. |
  | Title | Formal instrument or recognized basis evidencing ownership or another legal interest. | Evidence of a legally recognized property position. |
  | Entitlement | Recognized claim or authorization to obtain or exercise something. | Fundamental normative component of property rights. |
  | Claim | Right to require another party to perform or refrain from an action. | One of the fundamental legal relations constituting property rights. |
  | Liberty (Privilege) | Freedom to perform an action without a duty to refrain from it. | Defines permissible uses and activities concerning an asset. |
  | Legal Power | Capacity to alter legal relationships through an authorized action. | Enables transfer, assignment, leasing, or modification of property rights. |
  | Immunity | Protection against another party's authority to alter one's legal position. | Protects property entitlements against unauthorized interference. |
  | Use Rights | Entitlement to utilize an asset for particular purposes. | Specifies permissible uses of an asset. |
  | Usufruct | Right to use and enjoy another person's property and derive its benefits, subject to applicable limitations. | Separates use and enjoyment from ownership. |
  | Exclusion Rights | Authority to prevent others from accessing or using an asset. | Establishes boundaries around property entitlements. |
  | Transferability | Capacity to transfer ownership or particular property rights. | Determines whether and how rights can be alienated or assigned. |
  | Alienability | Legal capacity to dispose of or transfer an asset or an interest in it. | Defines the extent to which property rights can be transferred. |
  | Encumbrance | Legal burden or restriction attached to an asset. | Limits or qualifies the exercise of property rights. |
  | Easement | Legally recognized right to use another person's property for a specific purpose. | Establishes a limited property right over another party's asset. |
  | Security Interest | Legal interest in an asset securing the performance of an obligation. | Grants a creditor specific rights over an asset, commonly in the event of default. |
  | Liability | Exposure to legal consequences arising from an action or obligation. | Defines responsibilities and potential liabilities associated with property rights. |
  | Inheritance | Legal transmission of property or property interests upon death. | Establishes succession and continuity of property rights. |
  | Property-Rights Regime | Institutional arrangement governing the definition, allocation, recognition, and enforcement of property rights. | Systemic structure within which property rights operate. |
  | Property Law | Body of legal rules governing ownership, possession, transfer, and other interests in property. | Formal legal domain that defines and regulates property rights. |
  | Registration | Formal recording of ownership or other legally recognized interests in an authoritative registry. | Provides public recognition, evidence, and sometimes constitutive legal effect. |
  | Enforcement | Institutional mechanisms for protecting and giving effect to legally recognized rights. | Ensures the practical realization and protection of property rights. |
END
---

# Property Right

> In this note we will explore the idea of property rights.

Asset (Subject):

- Ownership: What is the legal relationship?
- Title: On what legal basis is ownership attributed?
- Titularidad: Who holds that legal position?
- Right of ownership: What is the legally protected entitlement?

## Formulation

(TBD)

## What is the essence of property rights?

> What makes a property right a property right, independently of its particular legal implementation?

> **Property Right** = An institutionally recognized normative relation between a **subject** and an asset, establishing particular entitlements, powers, and obligations concerning that asset.

> Note: This provides a deconstruction of property rights and, consequently, of the institution of property itself.

| Aspect | Description |
|---|---|
| Subject | The person, organization, collective, or institution holding the right. |
| Object | The asset or resource over which the right is constituted. |
| Entitlement | The normative authorization or claim associated with the asset. |
| Authority | The recognized capacity to exercise control over the asset or determine its disposition. |
| Scope | The extent and boundaries of the entitlement. |
| Exclusivity | The extent to which the holder can exclude other subjects from exercising particular entitlements. |
| Duration | The temporal validity of the entitlement. |
| Transferability | Whether the entitlement can be transferred, assigned, or alienated. |
| Obligations | Duties and restrictions associated with the entitlement. |
| Recognition | The social, institutional, or legal recognition establishing the entitlement. |
| Protection | The normative guarantees against unauthorized interference. |
| Representation | The means through which the property right is identified, evidenced, recorded, communicated, and made ascertainable to relevant subjects and institutions. | 

## What is the essence of an asset?

> What makes something an asset, independently of its particular legal ownership, economic use, or institutional recognition?

> **Asset** = An identifiable entity, resource, or object possessing actual or potential utility, capacity, or value that can be appropriated, controlled, utilized, or otherwise made the subject of an economic, social, or institutional relationship.

| Category | Aspect | Description |
|---|---|---|
| **Identity & Constitution** | Identity | The identifiable entity constituting the asset. |
| Identity & Constitution | Nature | The fundamental character or ontological kind of the asset (tangible, intangible, financial, natural, informational, etc.). |
| Identity & Constitution | Substrate | The underlying material, immaterial, or abstract basis of the asset's existence. |
| Identity & Constitution | Composition | The constituent elements, components, or sub-assets that make up the asset. |
| Identity & Constitution | Structure | The organization and arrangement of the asset's constituent elements and their relationships. |
| Identity & Constitution | Boundaries | The limits distinguishing the asset from its surrounding environment or other entities. |
| **Characterization & Specification** | Attributes | The intrinsic or assigned characteristics that distinguish or describe the asset. |
| Characterization & Specification | Granularity | The level of detail at which an asset can be differentiated, specified, identified, and represented. |
| Characterization & Specification | Configuration | The particular arrangement or state of the asset's constituent elements at a given point in time. |
| Characterization & Specification | Quantity | The measurable amount, number, volume, or extent of the asset. |
| Characterization & Specification | Quality | The degree to which the asset possesses particular characteristics or satisfies specified standards. |
| Characterization & Specification | Condition | The asset's current physical, functional, or operational state. |
| **Capacity & Utility** | Capacity | The actual or potential capabilities, functions, or productive possibilities associated with the asset. |
| Capacity & Utility | Utility | The potential to satisfy needs, perform functions, or contribute to particular activities. |
| Capacity & Utility | Value | The economic, social, strategic, or institutional significance attributed to the asset. |
| Capacity & Utility | Scarcity | The degree of availability relative to potential demand or competing uses. |
| Capacity & Utility | Complementarity | The extent to which the asset's utility or value depends on its combination with other assets. |
| Capacity & Utility | Substitutability | The extent to which other assets can perform equivalent or comparable functions. |
| **Physical & Operational Properties** | Location | The spatial, geographical, or logical position of the asset. |
| Physical & Operational Properties | Accessibility | The possibility and conditions under which subjects can access or interact with the asset. |
| Physical & Operational Properties | Mobility | The possibility of relocating or transferring the asset across spatial or institutional contexts. |
| Physical & Operational Properties | Exclusivity | The extent to which access to or utilization of the asset can be restricted to particular subjects. |
| Physical & Operational Properties | Interoperability | The capacity to interact, integrate, or operate with other assets, systems, or resources. |
| **Transformational Properties** | Divisibility | Whether the asset can be divided into distinct parts or units without necessarily losing its relevant properties. |
| Transformational Properties | Transformability | The possibility of modifying, processing, combining, or converting the asset into another form. |
| Transformational Properties | Convertibility | The possibility of converting the asset into another asset, form, or resource. |
| Transformational Properties | Reproducibility | The possibility of reproducing or replicating the asset. |
| Transformational Properties | Mutability | The extent to which the asset's characteristics, configuration, or state can change over time. |
| **Temporal Properties** | Durability | The temporal persistence of the asset and its relevant characteristics. |
| Temporal Properties | Degradability | The susceptibility of the asset to deterioration, depletion, obsolescence, or loss of relevant properties. |
| Temporal Properties | Lifecycle | The temporal sequence of the asset's creation, acquisition, existence, utilization, transformation, and eventual disposal or termination. |
| **Relational Properties** | Dependencies | The extent to which the asset's existence, functionality, utility, or value depends on other entities, resources, or systems. |
| Relational Properties | Connectivity | The relationships and connections the asset maintains with other assets, entities, or systems. |
| Relational Properties | Compatibility | The degree to which the asset can coexist or function alongside other assets, systems, or configurations. |
| **Epistemic & Representational Properties** | Identifiability | The possibility of distinguishing and identifying the asset as a particular entity. |
| Epistemic & Representational Properties | Representation | The means through which the asset is identified, described, measured, documented, classified, and distinguished from other entities. |
| Epistemic & Representational Properties | Measurability | The possibility of quantifying or assessing the asset's characteristics through defined measurement procedures. |
| Epistemic & Representational Properties | Verifiability | The possibility of establishing the accuracy, authenticity, or existence of the asset through observation, evidence, or verification procedures. |
| Epistemic & Representational Properties | Traceability | The possibility of establishing and reconstructing the asset's origin, history, transformations, and relevant changes over time. |

## What is the operationalization of property rights?

> How are property rights instantiated, organized, represented, and implemented in actual economic and institutional arrangements?

> The operational and creative (contingent) manifestations of property rights arise fundamentally from the different ways in which the notions of **Subject** and **Asset** are instantiated and **related**.

More precisely, the variability of property-right arrangements derives from the possible configurations of:
1. Subject: Who holds, exercises, shares, or is subject to property rights.
2. Asset: What constitutes the object of property rights.
3. Subject–Asset Relationship: How subjects relate to assets through ownership, possession, control, use, appropriation, and other entitlements.
4. Rights Configuration: How the different entitlements, powers, claims, and obligations are distributed among subjects.

| Dimension | Description | Value Set (If Applicable) |
|---|---|---|
| Property-Right Instantiation | The concrete constitution of a property-right arrangement over an asset. | Formal; Informal; Customary; Statutory |
| Legal Form | The legal category through which the property right is constituted. | Individual Ownership; Joint Ownership; Tenancy in Common; Joint Tenancy; Trust; Condominium; Corporate Ownership; Other |
| Ownership Form | The institutional nature of the ownership holder. | Private; State; Public; Collective; Communal; Cooperative; Mixed |
| Organizational Form | The organizational entity or arrangement through which ownership is held or exercised. | Individual; Partnership; Corporation; Cooperative; Trust; Foundation; Public Enterprise; Government Entity; Unincorporated Association |
| Ownership Structure | The distribution of ownership interests among subjects. | Sole Ownership; Joint Ownership; Fractional Ownership; Undivided Ownership; Distributed Shareholding; Cross-Ownership |
| Control Structure | The allocation of decision-making authority over the asset. | Direct Control; Shared Control; Centralized Control; Delegated Control; Collective Control; Fiduciary Control |
| Rights Allocation | The distribution of specific property rights among different subjects. | Unified Rights; Divided Rights; Shared Rights; Layered Rights; Split Ownership; Fragmented Rights |
| Legal Instrument | The legal instrument establishing, transferring, documenting, or evidencing property rights. | Deed; Contract; Statute; Certificate; Title; Registry Entry; Court Judgment; Trust Instrument |
| Institutional Arrangement | The institutional configuration responsible for recognizing, administering, and protecting property rights. | State-Based; Customary; Community-Based; Contractual; Hybrid |
| Enforcement Mechanism | The mechanisms through which property rights are protected and enforced. | Judicial; Administrative; Arbitration; Mediation; Customary; Self-Enforcement |
| Transfer Mechanism | The procedures through which ownership or individual property rights are transferred or reassigned. | Sale; Gift; Inheritance; Assignment; Exchange; Merger; Privatization; Expropriation |
| Practical Form | The concrete economic and organizational manifestation of the property-right arrangement. | Individual Asset Ownership; Family-Owned Enterprise; Shareholder-Owned Corporation; State-Owned Enterprise; Worker Cooperative; Community-Owned Enterprise; Joint Venture |

## What are the instantiations of Property and the Rights Associated with It?

| Category | Asset → Subject Relation Form | Description | Property-Right Structure | Tag(s) |
|---|---|---|---|---|
| Ownership | Full Ownership (*Plena Propiedad*) | Comprehensive ownership of an asset by a subject. | Title, possession, use, enjoyment, management, exclusion, income, transfer and disposal. | `ownership`, `full-title`, `complete-rights` |
| Ownership | Individual Ownership | Ownership attributed to one natural person. | Individual title, possession, use, control, exclusion and disposal. | `ownership`, `individual`, `private` |
| Ownership | Corporate Ownership | Ownership attributed to an independent legal entity. | Corporate title, organizational control, asset segregation and shareholder interests. | `ownership`, `corporate`, `legal-person` |
| Ownership | State Ownership | Property legally vested in the state. | State title, governmental control, administration, exploitation and disposal. | `ownership`, `state`, `public` |
| Ownership | Public Ownership | Property attributed to public-law entities for public purposes. | Public title, administrative control, public-use obligations and alienation restrictions. | `ownership`, `public-law`, `public-purpose` |
| Ownership | Municipal / Subnational Ownership | Property vested in territorial governmental entities. | Subnational title, territorial jurisdiction and decentralized administration. | `ownership`, `municipal`, `subnational` |
| Ownership | Collective Ownership | Property attributed to a legally or socially constituted collective. | Collective title, shared possession, use, management, exclusion and benefit allocation. | `ownership`, `collective`, `communal` |
| Ownership | Cooperative Ownership | Property held by a cooperative organization for its members. | Cooperative title, member governance, collective economic participation and surplus allocation. | `ownership`, `cooperative`, `member-governed` |
| Ownership | Community Ownership | Property attributed to a defined local community. | Community title or recognized claims, membership-based entitlements and collective governance. | `ownership`, `community`, `communal` |
| Ownership | Religious / Ecclesiastical Ownership | Property attributed to a religious institution. | Institutional title, religious governance and purpose-specific restrictions. | `ownership`, `religious`, `institutional` |
| Ownership | Joint Ownership | Ownership attributed simultaneously to multiple subjects. | Shared title, ownership interests and allocation of rights and obligations. | `ownership`, `joint`, `multiple-holders` |
| Ownership | Undivided Co-Ownership (*Communio*) | Multiple subjects hold fractional interests in an undivided asset. | Undivided shares, shared rights and potentially independent transfer of interests. | `ownership`, `co-ownership`, `undivided` |
| Ownership | Joint Tenancy | Common-law concurrent ownership with traditional survivorship rights. | Joint title, survivorship and restrictions on unilateral disposition. | `ownership`, `common-law`, `survivorship` |
| Ownership | Tenancy in Common | Common-law co-ownership in which each holder possesses a distinct fractional interest. | Undivided fractional interests, independent succession and generally transferable shares. | `ownership`, `common-law`, `fractional` |
| Ownership | Divided Ownership | Ownership separated into legally distinct portions or interests. | Separately attributable ownership interests and differentiated rights. | `ownership`, `divided`, `fractional` |
| Ownership | Bare Ownership (*Nuda Propiedad*) | Ownership without the current usufruct or enjoyment rights, which belong to another subject. | Residual title, restricted current enjoyment and reversion of full enjoyment upon termination of usufruct. | `ownership`, `bare-title`, `split-ownership` |
| Ownership | Beneficial Ownership | Economic or beneficial entitlement to property whose legal title may be held by another subject. | Beneficial enjoyment, income entitlement and equitable interests. | `ownership`, `beneficial`, `equitable` |
| Ownership | Life Estate | Property interest lasting for the lifetime of a designated person. | Lifetime possession and enjoyment; subsequent interest held by a remainderman or reversion holder. | `ownership`, `life-interest`, `temporal` |
| Ownership | Future Interest (*Remainder / Reversion*) | Presently constituted interest that becomes possessory upon termination of a preceding estate. | Deferred possession, future ownership or enjoyment entitlement. | `ownership`, `future-interest`, `conditional` |
| Ownership | Condominium / Horizontal Property | Individual ownership of units combined with shared ownership of common areas. | Exclusive unit title, fractional common interests and shared governance. | `ownership`, `condominium`, `mixed` |
| Ownership | Family Patrimony | Property institutionally designated to protect a family or household. | Restricted alienation, family-use rights and special succession protections. | `ownership`, `family`, `protected-property` |
| Possession | Direct Possession | Effective physical or material control of an asset by a subject. | Physical custody, effective control and possessory protection where recognized. | `possession`, `direct`, `physical-control` |
| Possession | Indirect Possession | Possession exercised through another subject who directly holds the asset. | Indirect control, possessory claims and underlying legal or contractual relationship. | `possession`, `indirect`, `mediated` |
| Possession | Adverse Possession | Possession exercised in a manner that may eventually support acquisition of ownership under statutory conditions. | Factual possession, qualifying duration and potential acquisition of title. | `possession`, `adverse`, `acquisitive-prescription` |
| Possession | Custodial Possession | Physical custody of an asset without independent ownership or possessory entitlement. | Custody, safekeeping and restricted physical control. | `possession`, `custody`, `delegated` |
| Use & Enjoyment | Usufruct (*Usufructo*) | Right to use and enjoy an asset belonging to another subject while preserving its substance. | Use, enjoyment, collection of fruits and income; ownership remains with the bare owner. | `usufruct`, `use`, `enjoyment`, `split-ownership` |
| Use & Enjoyment | Right of Use (*Usus*) | Right to use another person's property within specified limits. | Restricted use and potentially limited exploitation rights. | `use`, `personal-right`, `limited` |
| Use & Enjoyment | Right of Habitation (*Habitatio*) | Right to occupy and reside in another person's property. | Residential occupation and restricted transferability. | `use`, `habitation`, `residential` |
| Use & Enjoyment | Leasehold (*Arrendamiento / Tenancy*) | Right to possess and use an asset under a lease agreement. | Temporary possession, use, enjoyment and contractual obligations. | `lease`, `possession`, `temporary` |
| Use & Enjoyment | Tenancy for Life | Right to occupy or use property during a designated person's lifetime. | Lifetime possession or enjoyment, terminating upon the specified event. | `tenancy`, `life-interest`, `temporal` |
| Use & Enjoyment | Emphyteusis (*Enfiteusis*) | Long-term or perpetual right to exploit land belonging to another, subject to obligations. | Extensive use and exploitation rights, periodic payments and residual ownership retained by another subject. | `usufruct`, `land-tenure`, `long-term` |
| Use & Enjoyment | Right of Superficies (*Derecho de Superficie*) | Right to construct, own or maintain buildings on land belonging to another. | Separate ownership or exploitation of improvements and underlying land ownership. | `real-right`, `superficies`, `split-ownership` |
| Use & Enjoyment | Easement / Servitude (*Servidumbre*) | Limited right to use another person's property for a specified purpose. | Restricted use rights and corresponding limitations on the servient property's owner. | `easement`, `servitude`, `real-right` |
| Use & Enjoyment | Right of Way | Right to pass through another person's land. | Passage, access and corresponding restrictions on the servient property. | `access`, `easement`, `right-of-way` |
| Use & Enjoyment | Profit à Prendre | Right to enter another person's land and extract natural resources or products. | Resource withdrawal and exploitation rights. | `extraction`, `profit-a-prendre`, `limited-right` |
| Use & Enjoyment | Right of Access | Entitlement to enter or access a specified asset or territory. | Access and entry without necessarily conferring possession or ownership. | `access`, `entry`, `limited-right` |
| Use & Enjoyment | Right of Extraction | Entitlement to extract specified natural resources from an asset. | Withdrawal, exploitation and resource-specific entitlements. | `extraction`, `natural-resources`, `exploitation` |
| Use & Enjoyment | Right of Roaming | Right to access and traverse designated lands for recreational or traditional purposes. | Limited access and passage without general possession or ownership. | `access`, `customary`, `recreational` |
| Use & Enjoyment | Gleaning Rights | Entitlement to collect residual agricultural products after harvesting. | Limited collection and withdrawal rights. | `customary`, `agricultural`, `withdrawal` |
| Use & Enjoyment | Pasturage | Right to graze animals on land belonging to another owner or held collectively. | Grazing access, seasonal use and limitations on exclusion. | `pasturage`, `common-right`, `agricultural` |
| Use & Enjoyment | Right of Common | Traditional entitlement to exercise specified uses over another person's land. | Pasture, gathering, extraction, fishing or other recognized common-use rights. | `common-law`, `customary`, `common-right` |
| Use & Enjoyment | Commonage | Customary or legally recognized shared use of land. | Collective access, grazing, gathering and other specified uses. | `commonage`, `customary`, `collective-use` |
| Security | Mortgage (*Hipoteca*) | Non-possessory security interest over an asset securing an obligation. | Creditor security, priority and potential foreclosure rights. | `security-interest`, `mortgage`, `creditor` |
| Security | Pledge (*Prenda*) | Security interest over movable property or eligible rights. | Secured creditor claim, priority and enforcement rights. | `security-interest`, `pledge`, `movable-assets` |
| Security | Antichresis (*Anticresis*) | Arrangement granting a creditor possession of an immovable asset and entitlement to its fruits toward debt repayment. | Possession, collection of fruits and application of income to debt. | `security-interest`, `antichresis`, `usufruct-like` |
| Security | Lien | Legal claim or security interest over an asset arising from a debt or obligation. | Retention, priority or enforcement rights. | `security-interest`, `lien`, `creditor` |
| Security | Floating Charge | Security interest over a changing pool of business assets. | Security over circulating assets, potentially crystallizing upon specified events. | `security-interest`, `floating-charge`, `corporate` |
| Security | Retention of Title (*Reserva de Dominio*) | Seller retains title until the buyer fulfills specified payment obligations. | Retained title, buyer possession and conditional acquisition rights. | `security-interest`, `retention-of-title`, `conditional` |
| Security | Statutory Lien | Security or preferential claim arising directly from legislation. | Legally established priority or enforcement rights. | `security-interest`, `statutory`, `priority` |
| Security | Right of Retention | Right to retain an asset until an associated obligation is fulfilled. | Possessory retention and conditional release. | `security-interest`, `retention`, `possessory` |
| Transfer & Acquisition | Sale / Purchase | Transfer of ownership from seller to buyer. | Transfer of title and associated rights in exchange for consideration. | `transfer`, `sale`, `acquisition` |
| Transfer & Acquisition | Donation (*Donación*) | Gratuitous transfer of ownership or another property interest. | Voluntary transfer without equivalent consideration. | `transfer`, `gift`, `gratuitous` |
| Transfer & Acquisition | Inheritance (*Herencia*) | Transmission of property rights upon death. | Succession to ownership, interests and inheritable obligations. | `succession`, `inheritance`, `mortis-causa` |
| Transfer & Acquisition | Bequest / Legacy (*Legado*) | Testamentary allocation of a specific asset or interest. | Beneficiary entitlement to a designated asset or property interest. | `succession`, `testamentary`, `legacy` |
| Transfer & Acquisition | Right of First Refusal (*Tanteo*) | Preferential right to acquire an asset when its owner proposes to sell it. | Priority acquisition right triggered by a proposed transaction. | `acquisition`, `pre-emption`, `contractual-or-statutory` |
| Transfer & Acquisition | Right of Redemption (*Retracto*) | Right to substitute oneself for an existing purchaser under specified conditions. | Conditional acquisition or substitution right. | `acquisition`, `redemption`, `substitution` |
| Transfer & Acquisition | Option to Purchase | Contractual right to acquire an asset within a defined period. | Unilateral acquisition option and corresponding obligation on the grantor. | `acquisition`, `option`, `contractual` |
| Transfer & Acquisition | Pre-emption Right | Priority right to purchase an asset before or when it is offered to other parties. | Preferential acquisition entitlement. | `acquisition`, `pre-emption`, `priority` |
| Transfer & Acquisition | Exchange / Barter (*Permuta*) | Transfer of property in exchange for another asset. | Reciprocal transfer of ownership interests. | `transfer`, `exchange`, `barter` |
| Transfer & Acquisition | Abandonment | Relinquishment of ownership or possession under applicable legal requirements. | Termination or relinquishment of ownership; subsequent treatment governed by law. | `termination`, `abandonment`, `relinquishment` |
| Fiduciary & Purpose-Bound | Trust | Property held by trustees for beneficiaries or designated purposes. | Legal title, fiduciary control, beneficial interests and purpose-bound obligations. | `fiduciary`, `trust`, `beneficial-interest` |
| Fiduciary & Purpose-Bound | Charitable Trust | Trust dedicated to charitable or public-benefit purposes. | Trustee title and administration; restricted-purpose allocation. | `fiduciary`, `charitable`, `purpose-bound` |
| Fiduciary & Purpose-Bound | Investment Trust | Trust arrangement holding investment assets for beneficiaries or investors. | Fiduciary administration, beneficial interests and income allocation. | `fiduciary`, `investment`, `beneficial-interest` |
| Fiduciary & Purpose-Bound | Waqf | Property dedicated under Islamic law to religious, charitable, family or other recognized purposes. | Dedicated corpus, restricted alienation, fiduciary administration and beneficiary entitlements. | `islamic-law`, `endowment`, `purpose-bound` |
| Fiduciary & Purpose-Bound | Fiduciary Administration | Property administered by a subject under legally established duties for another subject. | Delegated management, fiduciary obligations and beneficiary interests. | `fiduciary`, `delegated-management`, `administration` |
| Fiduciary & Purpose-Bound | Nominee Ownership | Legal title registered in one subject's name while another holds the underlying beneficial interest. | Formal title separated from beneficial entitlement. | `nominee`, `legal-title`, `beneficial-interest` |
| Fiduciary & Purpose-Bound | Escrow | Asset or funds held by an independent party pending satisfaction of specified conditions. | Conditional custody, restricted disposition and contingent release. | `escrow`, `custody`, `conditional` |
| Collective & Customary | Customary Tenure | Property relationships established through customary norms and practices. | Customary possession, use, inheritance, allocation, management and exclusion. | `customary`, `tenure`, `social-institution` |
| Collective & Customary | Indigenous Territorial Ownership | Collective territorial rights attributed to indigenous peoples and communities. | Ancestral territorial claims, collective possession, resource management and cultural rights. | `indigenous`, `territorial`, `collective` |
| Collective & Customary | Clan / Lineage Property | Property attributed to a kinship group or lineage across generations. | Ancestral claims, collective or household rights, customary succession and allocation. | `kinship`, `lineage`, `customary` |
| Collective & Customary | Tribal Property | Property institutionally associated with a recognized tribal community. | Collective territorial interests, customary governance and membership-based access. | `tribal`, `collective`, `customary` |
| Collective & Customary | Pastoral Commons | Shared grazing territories and resources governed by pastoral communities. | Seasonal access, grazing and withdrawal rights, mobility and collective regulation. | `commons`, `pastoral`, `customary` |
| Collective & Customary | Agricultural Commons | Agricultural resources, land or facilities jointly governed by a community. | Shared cultivation, irrigation, harvesting, allocation and maintenance rights. | `commons`, `agricultural`, `collective` |
| Collective & Customary | Irrigation / Water-User Rights | Rights to access, distribute and utilize water under collective or individual arrangements. | Water access, withdrawal quotas, allocation authority and maintenance obligations. | `water-rights`, `commons`, `resource-governance` |
| Collective & Customary | Village / Communal Land | Land attributed to a village or local community. | Community title or customary claims, household allocation and shared resource rights. | `communal`, `village`, `land-tenure` |
| Collective & Customary | Family / Household Property | Property attributed to a household or family unit. | Household possession, family-use rights, collective or differentiated ownership and inheritance. | `family`, `household`, `collective` |
| Collective & Customary | Marital Community Property | Property acquired during marriage and attributed to the marital community under the applicable matrimonial regime. | Shared marital ownership, administration and rules governing disposal and dissolution. | `marital`, `community-property`, `family` |
| Collective & Customary | Dowry Property | Property transferred in connection with marriage under particular social and legal traditions. | Rights of the recipient, spouse or family depending on the governing tradition. | `marital`, `dowry`, `customary` |
| Collective & Customary | Matrilineal Property | Property transmitted through maternal descent. | Lineage-based succession, maternal descent and differentiated inheritance rights. | `kinship`, `matrilineal`, `succession` |
| Collective & Customary | Patrilineal Property | Property transmitted through paternal descent. | Paternal-line succession, lineage claims and household allocation. | `kinship`, `patrilineal`, `succession` |
| Collective & Customary | Communal Forest Rights | Community rights to access, manage, conserve and benefit from forest resources. | Access, withdrawal, management, exclusion and benefit-sharing rights. | `commons`, `forest`, `resource-governance` |
| Collective & Customary | Traditional Fishing Rights | Rights allocated to communities or groups to access and exploit fishing grounds. | Territorial access, fishing and withdrawal rights, customary allocation and resource management. | `commons`, `fishing`, `customary` |
| Collective & Customary | Right of Gathering | Customary or legally recognized entitlement to collect specified natural products. | Limited extraction of fruits, firewood, medicinal plants and other resources. | `customary`, `gathering`, `withdrawal` |
| Islamic Legal Relations | Milk al-Raqabah | Ownership of the underlying asset or its substance under Islamic jurisprudence. | Ownership of the corpus (*al-'ayn*) and associated ownership powers. | `islamic-law`, `ownership`, `corpus` |
| Islamic Legal Relations | Milk al-Manfa'ah | Ownership or entitlement to the benefits and usufruct of an asset. | Rights to use, enjoy and derive benefits independently of corpus ownership. | `islamic-law`, `usufruct`, `benefit` |
| Islamic Legal Relations | Milk al-Intifa' | Entitlement to personal use or benefit from an asset. | Restricted personal-use rights without necessarily conferring transferability. | `islamic-law`, `use`, `personal-right` |
| Islamic Legal Relations | Hiba | Gratuitous transfer of property under Islamic law. | Donor-to-donee transfer of ownership, subject to applicable rules. | `islamic-law`, `gift`, `transfer` |
| Islamic Legal Relations | Ariya | Gratuitous lending of an asset for use. | Temporary use rights; ownership retained by the lender. | `islamic-law`, `gratuitous-use`, `loan` |
| Islamic Legal Relations | Ijarah | Lease or hire arrangement transferring usufruct or use for consideration. | Temporary usufruct, rental entitlement and retained underlying ownership. | `islamic-law`, `lease`, `usufruct` |
| Islamic Legal Relations | Rahn | Pledge or security arrangement under Islamic law. | Asset-based security for an obligation and creditor's secured interest. | `islamic-law`, `security-interest`, `pledge` |
| Islamic Legal Relations | Musharakah | Partnership involving shared capital or assets. | Shared ownership or economic participation; profit and loss allocation. | `islamic-law`, `partnership`, `shared-capital` |
| Islamic Legal Relations | Mudarabah | Partnership in which one party provides capital and another provides entrepreneurial management. | Separation of capital provision and management; contractual profit-sharing and loss allocation. | `islamic-law`, `partnership`, `capital-management` |
| Intellectual & Intangible | Copyright Ownership | Ownership of legally protected rights over an original creative work. | Reproduction, distribution, communication, adaptation and moral rights where recognized. | `intellectual-property`, `copyright`, `intangible` |
| Intellectual & Intangible | Patent Ownership | Exclusive rights over a patented invention. | Rights to prevent unauthorized production, use, sale or exploitation. | `intellectual-property`, `patent`, `exclusive-right` |
| Intellectual & Intangible | Trademark Ownership | Rights over a legally protected distinctive sign. | Commercial identification, exclusive use and enforcement rights. | `intellectual-property`, `trademark`, `exclusive-right` |
| Intellectual & Intangible | Industrial Design Rights | Rights over the protected appearance or ornamental features of a product. | Exclusive rights to prevent unauthorized commercial exploitation. | `intellectual-property`, `industrial-design`, `exclusive-right` |
| Intellectual & Intangible | Trade Secret Rights | Legal protection of commercially valuable confidential information. | Control over disclosure and use; protection against misappropriation. | `intellectual-property`, `trade-secret`, `confidential` |
| Intellectual & Intangible | Database Rights | Rights over databases arising from copyright, sui generis protection or contract. | Extraction, reutilization, reproduction and access-control rights. | `intellectual-property`, `database`, `data` |
| Intellectual & Intangible | Domain Name Rights | Contractual and administrative entitlement to use a registered internet domain. | Registration-based control, renewal, transfer and dispute-resolution rights. | `digital`, `domain-name`, `contractual` |
| Intellectual & Intangible | Software Licensing | Rights granted to use, modify, distribute or access software. | Contractual permissions and restrictions; underlying copyright generally retained by the rights holder. | `digital`, `software`, `license` |
| Intellectual & Intangible | Data Access Rights | Legally or contractually constituted rights to access and utilize data. | Access, processing, portability and permitted-use entitlements. | `data`, `access`, `intangible` |
| Intellectual & Intangible | Digital Asset Custody | Custody and control of digitally represented assets on behalf of another subject. | Custodial control, beneficial entitlement and access and transfer authority. | `digital`, `custody`, `asset-control` |
| Intellectual & Intangible | Tokenized Asset Interests | Digitally represented interests associated with an underlying asset or contractual entitlement. | Rights determined by underlying legal arrangements; token control does not automatically confer ownership of the underlying asset. | `digital`, `tokenization`, `represented-interest` |
| Intellectual & Intangible | Carbon / Environmental Credits | Rights or contractual entitlements associated with certified emissions reductions, removals or environmental attributes. | Issuance, holding, transfer, retirement and claims under regulatory or contractual systems. | `environmental`, `credit`, `intangible` |
| Natural Resource Rights | Mineral / Extraction Concession | Rights granted by public authority to explore or exploit specified natural resources. | Conditional exploration and exploitation rights, regulatory obligations and resource-specific entitlements. | `natural-resources`, `concession`, `extraction` |



## How an Asset (Object) can be Represented?

> **What is an asset representation?*  **Asset Representation** = A formal or informal construct through which an asset, or selected aspects of its existence, characteristics, properties, relationships, or associated rights, are identified, described, encoded, documented, or communicated for particular purposes.

> **What is the role of  asset representation?** Asset representation provides the means through which an asset is made identifiable, describable, measurable, interpretable, verifiable, and actionable within particular informational, technical, economic, legal, and institutional contexts.

| Category | Representation Form | Description | Usage |
|---|---|---|---|
| **Descriptive** | Narrative Representation | Representation through textual descriptions of the asset, its characteristics, nature, and relevant properties. | Documentation, identification, cataloging, and communication. |
| Descriptive | Categorical Representation | Representation through classification into predefined categories, classes, types, or taxonomies. | Classification, inventory organization, statistical analysis, and asset management. |
| Descriptive | Attribute-Based Representation | Representation through a structured collection of attributes and their associated values. | Asset characterization, specification, comparison, and information systems. |
| **Visual** | Photographic Representation | Representation through photographs or captured images of the asset. | Identification, inspection, evidence, and documentation. |
| Visual | Illustrative Representation | Representation through drawings, illustrations, diagrams, or visual abstractions. | Communication, explanation, technical documentation, and conceptualization. |
| Visual | Geometric Representation | Representation through geometric primitives, dimensions, shapes, and spatial configurations. | Engineering, architectural design, CAD, and dimensional analysis. |
| Visual | Three-Dimensional Representation | Representation through three-dimensional models capturing the asset's geometry and spatial characteristics. | 3D modeling, CAD, BIM, simulation, and digital twins. |
| **Spatial** | Geographical Representation | Representation of an asset through its geographical location and spatial coordinates. | Geographic information systems, cadastral mapping, and land administration. |
| Spatial | Cartographic Representation | Representation through maps and spatially organized visual information. | Territorial planning, navigation, land management, and spatial analysis. |
| **Structural** | Component-Based Representation | Representation through the constituent components, parts, and elements of an asset. | Engineering, decomposition, maintenance, and inventory management. |
| Structural | Hierarchical Representation | Representation through organizational levels, nested components, and parent-child relationships. | Asset hierarchies, infrastructure management, and complex asset administration. |
| Structural | Network Representation | Representation through nodes, connections, dependencies, and relationships with other entities. | Infrastructure analysis, network management, and dependency analysis. |
| **Functional** | Functional Representation | Representation through the functions, capabilities, and purposes associated with the asset. | Functional analysis, engineering, utilization planning, and capability assessment. |
| Functional | Behavioral Representation | Representation through the asset's behavior, operations, and responses under specified conditions. | Simulation, testing, engineering, and operational analysis. |
| **Quantitative** | Metric Representation | Representation through measurable quantities, dimensions, and physical characteristics. | Measurement, specification, inventory, and operational control. |
| Quantitative | Mathematical Representation | Representation through mathematical variables, equations, functions, and formal structures. | Mathematical modeling, optimization, simulation, and quantitative analysis. |
| Quantitative | Statistical Representation | Representation through statistical measures, distributions, and probabilistic characteristics. | Risk analysis, valuation, forecasting, and analytical comparison. |
| **Financial** | Monetary Representation | Representation through monetary values, prices, costs, and financial amounts. | Accounting, financial reporting, valuation, and asset management. |
| Financial | Valuation Representation | Representation through an estimated or assessed economic value based on specified valuation methodologies. | Investment analysis, financial reporting, transactions, and collateral assessment. |
| Financial | Accounting Representation | Representation through accounting records, classifications, balances, and financial statements. | Financial accounting, auditing, reporting, and balance-sheet management. |
| Financial | Securities Representation | Representation of financial interests or claims through financial instruments such as shares, bonds, and other securities. | Capital formation, investment, ownership interests, and financial markets. |
| **Legal** | Legal Representation | Representation of an asset as an object recognized and characterized within a legal system. | Establishing legal identity, status, classification, and eligibility for legal transactions. |
| Legal | Property-Right Representation | Representation of the rights, entitlements, powers, and obligations constituted over an asset. | Ownership, usufruct, possession, security interests, and other property relations. |
| Legal | Title Representation | Representation of a legally recognized title or entitlement through an appropriate legal instrument or record. | Establishing and evidencing legal title. |
| Legal | Registry Representation | Institutional recording of an asset and its associated legal rights in an authoritative registry. | Registration, publicity, verification, and legal traceability. |
| Legal | Contractual Representation | Representation of an asset and associated rights and obligations through contractual instruments. | Defining contractual claims, entitlements, restrictions, and transfer arrangements. |
| **Documentary** | Documentary Representation | Representation through documents, certificates, records, and other evidentiary artifacts. | Documentation, verification, provenance, auditing, and institutional administration. |
| Documentary | Evidentiary Representation | Representation through evidence establishing the existence, characteristics, condition, or history of an asset. | Due diligence, inspections, legal proceedings, and verification. |
| Documentary | Provenance Representation | Representation of an asset's origin, ownership history, custody, and relevant transformations. | Authenticity verification, historical reconstruction, compliance, and traceability. |
| **Digital** | Digital Representation | Representation through digitally encoded information, records, and machine-readable data structures. | Digital asset management, information systems, automation, and data exchange. |
| Digital | Database Representation | Representation through structured records, fields, attributes, identifiers, and relationships in a database. | Asset registries, enterprise systems, inventory management, and information integration. |
| Digital | Metadata Representation | Representation through descriptive and structural metadata associated with an asset. | Discovery, classification, interoperability, cataloging, and digital preservation. |
| Digital | Cryptographic Representation | Representation through cryptographic identifiers, hashes, signatures, and other cryptographic constructs. | Authentication, integrity verification, identity validation, and secure referencing. |
| Digital | Tokenized Representation | Digital representation of an asset, property right, ownership interest, or contractual entitlement through the issuance and management of digital tokens. | Digital asset issuance, fractionalization, ownership-interest representation, transfer, settlement, and rights administration. |
| Digital | Digital Twin Representation | Digital model corresponding to a physical or operational asset, potentially incorporating synchronized data about its state and behavior. | Monitoring, simulation, predictive maintenance, and lifecycle management. |
| **Symbolic** | Identifier-Based Representation | Representation through unique identifiers, reference numbers, codes, or serial numbers. | Identification, referencing, inventory tracking, and system integration. |
| Symbolic | Symbolic Representation | Representation through conventional signs, symbols, marks, or notations associated with the asset. | Identification, communication, classification, and standardized referencing. |
| **Temporal** | Historical Representation | Representation of an asset's historical existence, states, changes, and transformations. | Historical analysis, provenance, lifecycle reconstruction, and auditing. |
| Temporal | Lifecycle Representation | Representation of the stages and transitions throughout an asset's lifecycle. | Acquisition, utilization, maintenance, renewal, and disposal management. |
| Temporal | State-Based Representation | Representation of the asset's condition or configuration at a particular point in time. | Monitoring, inspection, maintenance, and change management. |
| **Relational** | Ownership Mapping | Representation of the relationships between assets and their respective owners or rights-holders. | Ownership analysis, corporate structures, beneficial ownership, and property administration. |
| Relational | Dependency Representation | Representation of the dependencies between an asset and other assets, systems, or resources. | Risk assessment, infrastructure management, and operational continuity. |
| Relational | Association Representation | Representation of the associations between an asset and related entities, activities, transactions, or events. | Asset tracking, relationship analysis, and contextual documentation. |

## QA

### What are the different legal forms of firms and their associated property-right structures?

> Legal Organizational Form: Corporation, partnership, LLC, cooperative, statutory corporation, etc.
> Ownership Structure: Private individual, family, institutional, collective, cooperative, public, mixed, etc.
> Property-Right Configuration: Asset ownership, control rights, residual income rights, liability, transferability and residual control.

| Legal Tradition | Legal Form | Description | Property-Right Structure |
|---|---|---|---|
| Individual / Civil Law | Sole Proprietorship | Business owned and operated by one individual without a separate legal personality. | Individual ownership; direct control; individual appropriation of profits; unlimited personal liability. |
| Individual / Civil Law | Empresa Unipersonal | Individually owned enterprise, generally without a separate legal personality. | Individual ownership and residual claims; typically unlimited personal liability. |
| Civil Law | Empresa Individual de Responsabilidad Limitada (E.I.R.L.) | Separate legal entity established by one individual, with liability limited to contributed capital. | Single-owner equity; separate enterprise patrimony; limited liability. |
| Common Law | General Partnership (GP) | Business jointly owned and operated by two or more partners. | Joint ownership; shared management and residual claims; generally unlimited partner liability. |
| Common Law | Limited Partnership (LP) | Partnership comprising general partners and limited partners. | General partners hold management authority and unlimited liability; limited partners hold investment claims with limited liability. |
| Common Law | Limited Liability Partnership (LLP) | Partnership structure providing liability protection to partners, subject to jurisdiction-specific rules. | Partner ownership and participation rights; shared or delegated management; limited liability protection. |
| Civil Law | Sociedad Colectiva | Partnership in which two or more partners jointly conduct business. | Joint ownership; shared management; generally unlimited and joint liability. |
| Civil Law | Sociedad en Comandita | Partnership comprising general partners (socios comanditados) and limited partners (socios comanditarios). | General partners exercise management and bear unlimited liability; limited partners contribute capital and have limited liability. |
| Civil Law | Sociedad Civil | Organization formed by individuals pooling resources or efforts toward a common economic or other purpose. | Contractual ownership and participation rights; property and residual claims determined by the agreement and applicable law. |
| Civil Law | Sociedad de Responsabilidad Limitada (S.R.L.) / Sociedad Limitada (S.L.) | Limited-liability company whose capital is divided into social participations rather than freely transferable shares. | Ownership through equity participations; limited liability; governance rights generally proportional to ownership, subject to statutory and contractual provisions. |
| Civil Law | Sociedad Anónima (S.A.) | Corporation whose capital is divided into shares held by shareholders. | Shareholder equity ownership; transferable shares; limited liability; corporate governance separated from ownership. |
| Civil Law / Hybrid | Sociedad por Acciones Simplificada (S.A.S.) | Simplified corporate form allowing flexible incorporation and governance. | Share-based ownership; limited liability; flexible allocation of governance and shareholder rights. |
| Common Law | Corporation (Corp.) | Separate legal entity with perpetual succession and the capacity to issue shares. | Shareholder equity; separate corporate asset ownership; limited liability; residual claims through shares. |
| Common Law | C Corporation | Corporation taxed separately from its shareholders under the US tax system. | Shareholder ownership; corporate legal personality; limited liability; separate corporate taxation. |
| Common Law | S Corporation | US corporation electing a specific pass-through tax treatment, subject to eligibility restrictions. | Shareholder ownership; limited liability; pass-through taxation; restrictions on shareholders and share classes. |
| Common Law | Limited Liability Company (LLC) | Flexible legal entity combining limited liability with flexible management and taxation arrangements. | Membership interests; limited liability; flexible allocation of management, economic and distribution rights. |
| Cooperative Tradition | Cooperative (Co-op) | Enterprise jointly owned and democratically controlled by its members. | Member ownership; democratic control; typically one-member-one-vote; surplus distribution based on participation or patronage. |
| Civil Law / Cooperative | Sociedad Cooperativa | Legally constituted cooperative enterprise governed by cooperative principles. | Collective member ownership; democratic governance; member participation and surplus allocation according to cooperative rules. |
| Common Law / Nonprofit | Nonprofit Corporation | Legal entity established for charitable, educational, social or other non-distribution purposes. | No conventional residual equity ownership; assets dedicated to organizational purposes; surplus reinvestment; restrictions on private distributions. |
| Public Law | Public Enterprise / State-Owned Enterprise (SOE) | Enterprise owned or controlled by the state and engaged in economic activities. | Public ownership; state-appointed governance; residual claims held by the public authority; varying degrees of operational autonomy. |
| Public Law | Public Corporation / Statutory Corporation | Entity created by legislation with a distinct legal personality and specific public mandate. | Public or statutory ownership; rights and control established by legislation; potentially restricted transferability of assets. |
| Informal / Unincorporated | Informal Business | Economic enterprise operating without full formal registration or incorporation. | Actual ownership and control determined by individuals or groups; often weakly formalized property claims and contractual protections. |
| Contractual / Common Law | [Joint Venture (JV)](/view.html?p=notes/technica/negotenica/joint-business-venture.md) | Business arrangement through which two or more parties undertake an economic activity jointly. | Shared equity or contractual participation; jointly allocated control, risks, returns and residual claims. |

### What is the relationship between property and property rights?

- **Property — Social / Institutional Layer:** The socially constituted relationship between subjects and assets, encompassing possession, appropriation, control, use, and ownership.
- **Property Rights — Legal / Normative Layer:** The formally recognized specification of entitlements, powers, claims, obligations, and restrictions governing relationships between subjects and assets.
- **Property-Rights Regime — Institutional Layer:** The system through which property rights are established, allocated, recognized, protected, transferred, and enforced.

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md)
- [Rights](/view.html?p=notes/social/normative/right.md) — the genus this concept specializes
- [Asset](/ view.html?p=notes/social/synontic/asset.md) — the object the relation ranges over
- [Ownership](https://en.wikipedia.org/wiki/Ownership)
- [Locke, J. (1690). *Two treatises of government*. Awnsham Churchill.](/view.html?p=documents/books/locke-1690-two-treatises-government-churchill.md) — the labour justification, stated as a right that precedes government
- [Blackstone, W. (1766). *Commentaries on the laws of England* (Book II). Clarendon Press.](/view.html?p=documents/books/blackstone-1766-commentaries-laws-england-book-ii.md) — sole and despotic dominion: the absolute statement of the reading this note rejects
- [Proudhon, P.-J. (1840). *Qu'est-ce que la propriété ?* Brocard.](/view.html?p=documents/books/proudhon-1840-quest-ce-que-la-propriete-brocard.md) — property as theft, and the critique the concept has never escaped
- [Maine, H. S. (1861). *Ancient law*. John Murray.](/view.html?p=documents/books/maine-1861-ancient-law-murray.md) — from status to contract, and collective holding to individual title
- [Hohfeld, W. N. (1913). Some fundamental legal conceptions as applied in judicial reasoning. *Yale Law Journal*, 23(1), 16–59.](/view.html?p=documents/articles/hohfeld-1913-some-fundamental-legal-conceptions-yale.md) — property dissolved into jural relations: right, duty, privilege, no-right
- [Hohfeld, W. N. (1917). Fundamental legal conceptions as applied in judicial reasoning. *Yale Law Journal*, 26(8), 710–770.](/view.html?p=documents/articles/hohfeld-1917-fundamental-legal-conceptions-yale.md) — power and liability, immunity and disability: what a holder may change
- [Commons, J. R. (1924). *Legal foundations of capitalism*. Macmillan.](/view.html?p=documents/books/commons-1924-legal-foundations-capitalism-macmillan.md) — the transaction as the unit, and property as a going concern
- [Berle, A. A., & Means, G. C. (1932). *The modern corporation and private property*. Macmillan.](/view.html?p=documents/books/berle-means-1932-modern-corporation-private-property-macmillan.md) — ownership separated from control
- [Honoré, A. M. (1961). Ownership. In A. G. Guest (Ed.), *Oxford essays in jurisprudence* (pp. 107–147). Oxford University Press.](/view.html?p=documents/books/honore-1961-ownership-oxford.md) — the eleven incidents of ownership
- [Nicholas, B. (1962). *An introduction to Roman law*. Clarendon Press.](/view.html?p=documents/books/nicholas-1962-introduction-roman-law-oxford.md) — *dominium*, *possessio*, usufruct and servitude, the vocabulary of the title branch
- [Demsetz, H. (1967). Toward a theory of property rights. *American Economic Review*, 57(2), 347–359.](/view.html?p=documents/articles/demsetz-1967-toward-theory-property-rights-american-economic-review.md) — why a regime forms: the internalisation of an externality
- [Merryman, J. H. (1969). *The civil law tradition*. Stanford University Press.](/view.html?p=documents/books/merryman-1969-civil-law-tradition-stanford.md) — unified ownership in the civil law against the bundle of estates in the common law
- [Alchian, A. A., & Demsetz, H. (1973). The property right paradigm. *Journal of Economic History*, 33(1), 16–27.](/view.html?p=documents/articles/alchian-demsetz-1973-property-right-paradigm-journal-economic-history.md) — property as the allocation of decision rights
- [Watson, A. (1981). *The making of the civil law*. Harvard University Press.](/view.html?p=documents/books/watson-1981-making-civil-law-harvard.md) — the concept travels by legal transplant, not by social necessity
- [Radin, M. J. (1982). Property and personhood. *Stanford Law Review*, 34(5), 957–1015.](/view.html?p=documents/articles/radin-1982-property-personhood-stanford-law-review.md) — personal property against fungible property: the holder's relation changes the right
- [Berman, H. J. (1983). *Law and revolution*. Harvard University Press.](/view.html?p=documents/books/berman-1983-law-revolution-harvard.md) — the Western legal tradition in which the categories were formed
- [Ostrom, E. (1990). *Governing the commons*. Cambridge University Press.](/view.html?p=documents/books/ostrom-1990-governing-commons-cambridge.md) — common property as a regime, and open access as the absence of one
- [Rose, C. M. (1994). *Property and persuasion*. Westview Press.](/view.html?p=documents/books/rose-1994-property-persuasion-westview.md) — ownership established by a claim that persuades
- [Penner, J. E. (1997). *The idea of property in law*. Oxford University Press.](/view.html?p=documents/books/penner-1997-idea-property-law-oxford.md) — the bundle's best critique: property as a right to exclude
- [de Soto, H. (2000). *The mystery of capital*. Basic Books.](/view.html?p=documents/books/desoto-2000-mystery-capital-basic.md) — dead capital, and titling as the creation of a holder
- [Property](https://en.wikipedia.org/wiki/Property)
- [Zaibatsu](https://en.wikipedia.org/wiki/Zaibatsu)
- Keiretsu
- Chaebol
- [Business Conglomerate](https://en.wikipedia.org/wiki/Conglomerate_(company))
- https://www.bbva.ch/en/blog/innovacion/blockchain/hacia-un-mundo-tokenizado-en-2030-el-10-del-pib-mundial-se-movera-en-tokenes.html
- https://www.mckinsey.com/featured-insights/mckinsey-explainers/what-is-tokenization
- Zanatta, Rafael A. F., Imunidade, Desestabilização e Propriedade: O Sistema De Direitos em Roberto Mangabeira Unger (Immunity, Destablization and Property: the System of Rights in Roberto Mangabeira Unger) (October 31, 2015). Available at SSRN: https://ssrn.com/abstract=2684463 or http://dx.doi.org/10.2139/ssrn.2684463.
