---
tags: [note, social, property, social-element, institution, ownership]
qa:
- Is property one institution or a family of them that share a name?
- What does a property regime do that a single property right cannot?
- Can property exist without a register?
- Is the corporation a form of property or a holder of it?
decomposition: BEGIN
  ### What is this social instance?

  > Property is the arrangement that turns a thing into a holding. It answers four questions at once: who may use the object and on what terms, who may exclude others from it, who may transfer it and to whom, and who bears the consequences when it is destroyed or taken. A society has property when those answers are settled in advance and can be relied on by people who are not the holder.

  > Its history is a sequence of rearrangements rather than the career of a single institution. Roman *dominium* separated ownership from possession and gave both legal form; feudal tenure dissolved ownership into a ladder of obligations; the modern codes concentrated it again into a single absolute right; the corporation separated the shareholder's claim from the manager's control; and the register — land cadastre, share ledger, digital token — moved the institution's centre of gravity from the thing to the record of it, until the record itself began to execute the transfer. That last step is the one that needs care: a title instrument that runs its own rules is still an instrument, and what it holds is still determined by a regime that no ledger contains.

  > Canonical instances: freehold title to land; shareholder equity in a company; cooperative membership in an enterprise; customary tenure in a commons; state ownership of a public utility; and the register entry that stands in for the object when the object cannot be handed over.

  ### What social element type does this instance belong to?

  **Property belongs to `Social Compound`** — `Social Element (→ Kind)` `Ontic` `(→ Kind)` `Social Compound` — a compound constituted by several social elements and their organised relations: the property rights themselves, the regime that fixes who may hold them, the titles that record them, and the apparatus that enforces and recognises them.

  It is **not a relation**: the relation is one of its components, documented at [Property Rights](/view.html?p=notes/social/normative/property-right.md). It is **not an attribute**: the attribute sense of the word is documented on the `Social Property` shelf. And it is **not an object**: the object is what the institution ranges over, documented at [Asset](/view.html?p=notes/social/synontic/asset.md).

  Read as **Ontic** where it exists in courts, registers, fences and police; as **Synontic** where it exists in the mutual recognition that makes a title mean something. A register that nobody honours records nothing.

  > The title system has now acquired a digital instrument, and the object domain a virtual member: an entry that is both the record of the holding and — where the platform enforces it — the only place the holding exists. The relation note decomposes that case at [Property Rights](/view.html?p=notes/social/normative/property-right.md) (its virtual object and tokenized representation); what the works cited below argue is the limited point that the token lowers the cost of reading a holding and does not by itself create the regime that makes the reading binding.

  ### Which facet does this element belong to, if applicable?

  > Legal first: the institution is constituted by the rules that allocate, record and enforce holdings. Economic where it organises investment, credit and exchange; political where regimes are legislated, redistributed or expropriated; normative where its justification is contested. See [Facet](/view.html?p=notes/social/meta/facet.md).

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: property as the institution of holding — the rights it is composed of, the regimes it takes, the titles that record it, the apparatus that enforces it, the objects it ranges over, and the attributes that decide how firmly it holds.
  >
  > Stopping rule: a row is terminal when it names a component kind, a regime, a title instrument, an enforcement organ, an object kind, an historical form or an attribute.
  >
  > Identity: paths begin at `Social Element`, one labelled link per row, type segments backticked, instances Title Case.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property | The institution under which objects are held. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Relation` | The rights the institution is composed of; the relation itself is decomposed at [Property Right](/view.html?p=notes/social/normative/property-right.md). |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Relation` `(→ Kind)` Property Right | One holding relation: the incidents, holder, duty-bearers and object that make an object someone's. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` | The regime: the rule-complex that fixes who may hold which rights over which objects. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` `(→ Kind)` Private Property | Holdings concentrated in private holders with free transfer, the state guaranteeing the arrangement rather than holding in it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` `(→ Kind)` Public Property | Holdings vested in the state or its agencies, with access and disposal fixed by public law. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` `(→ Kind)` Cooperative Property | Holdings vested in a membership body with democratic control and surplus allocated by participation. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` `(→ Kind)` Common Property | Holdings vested in a bounded community under rules of access it makes and enforces for itself. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` `Social Compound` `(→ Kind)` Mixed Property | Holdings split across holders of different kinds — public ownership with private concession, state equity beside private equity. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` Title System | The instruments that record who holds what: deed, cadastre, share ledger, register, certificate. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` Title System `(→ Kind)` Land Register | The record of holdings in land, and the institution that makes a boundary something the law can act on. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` Title System `(→ Kind)` Share Ledger | The record of corporate equity: ownership held as an entry rather than as an object. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` Title System `(→ Kind)` Digital Register | A record that is not merely evidence of the holding but the only place it exists: a ledger entry, a token, an account position, enforced inside the system that keeps it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Component)` Enforcement Apparatus | The organs that make a holding effective: court, police, bailiff, sanction. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Has)` Recognition | The mutual acknowledgement that makes a title mean something; without it the register records and nothing follows. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Association)` `Object` | What the institution ranges over: material, intangible, financial and virtual objects, associated rather than owned by the institution itself. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Kind)` Historical Form | The institution as it has been organised in different orders, each form fixing a different division of the incidents. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Kind)` Historical Form `(→ Kind)` Feudal Tenure | Holding as a ladder of obligations: no absolute owner, a series of parties each owing service for what they hold. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Kind)` Historical Form `(→ Kind)` Absolute Ownership | Holding concentrated in a single holder, the form the modern codes generalised from Roman *dominium*. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Kind)` Historical Form `(→ Kind)` Corporate Shareholding | Holding dissolved into transferable claims on an enterprise directed by others: ownership without control. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Kind)` Historical Form `(→ Kind)` Customary Tenure | Holding by a community under rules it maintains itself, recognised by the state only when the state chooses to record it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Attribute)` `Social Property` | A characteristic attributed to the holding itself — whether it can move, survive the holder, resist the state, and be known — as distinct from the rights that compose it. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Attribute)` `Social Property` `(→ Instance)` Alienability | Whether the holding can move to another party, and by which acts: sale, gift, inheritance, or not at all. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Attribute)` `Social Property` `(→ Instance)` Heritability | Whether the holding survives the holder and passes to successors, and on what terms. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Attribute)` `Social Property` `(→ Instance)` Security | How far the holding is protected against the state and against other private parties, and by what remedy. |
  | `Social Element` `(→ Kind)` `Ontic` `(→ Kind)` `Social Compound` `(→ Instance)` Property `(→ Attribute)` `Social Property` `(→ Instance)` Publicity | Whether the holding is recorded and knowable to third parties, and what follows for those who act without knowing. |

  ### What is a critical conceptual evaluation of this social element instance?

  > Evaluated with the concept-assessment criteria of [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md), at its minimum set:

  > **Verdict:** the institution is well identified and structurally coherent — rights, regimes, titles and enforcement are separable components and the decomposition keeps them apart — but the concept is under-determined at its boundaries, where it meets contract, regulation and mere control. Its comparative and historical reach is high; its precision as a single term is low, which is why the decomposition names a regime and a title before it says "property".

  | **Category** | **Criteria** | **Property** |
  | --- | --- | --- |
  | Conceptual Specification | **Conceptual Identification** | Moderate–High (distinguished from the attribute sense, from the relation and from the object; confused in ordinary use with ownership as a title) |
  | Conceptual Specification | **Definitional Clarity** | High (the institution is stated by what it settles — use, exclusion, transfer, liability) |
  | Conceptual Specification | **Conceptual Determinacy** | Moderate (the boundary with contract and regulation is drawn by argument, and customary tenure stretches it) |
  | Conceptual Specification | **Internal Consistency** | High (regimes, titles and enforcement presuppose one another rather than contradicting) |
  | Representational Adequacy | **Representational Adequacy** | High (fits private, public, cooperative, common and mixed forms under one description) |
  | Normative and Strategic Adequacy | **Purpose Adequacy** | High (adequate for comparing regimes and for allocation questions; not adequate as a term of art without naming the regime and the title) |
END
---

# Property

> **Property** is the institution under which things are held: the arrangement of rights, titles and recognised claims through which an object becomes someone's rather than no one's, and through which it can be used, transferred, pledged, inherited and defended. It is what makes ownership a standing rather than a fact of control.

> The word carries two senses that must be kept apart. This note documents **property as ownership** — the institution that holds objects. The attribute sense, a characteristic predicated of a bearer, belongs to the `Social Property` shelf at [Property](/view.html?p=notes/social/property/property.md) and is a different concept that shares the name.

## Formulation

(TBD)

## Why property is not ownership of a thing

> The institution is a compound of relations among persons, and the object enters only as what those relations are about. That is why a register can stand in for the object when the object cannot be handed over, and why two regimes can hold the same field under arrangements that share nothing but the word.

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md)
- [Property Rights](/view.html?p=notes/social/normative/property-right.md) — the relation this institution is composed of
- [Asset](/view.html?p=notes/social/synontic/asset.md) — the object the institution ranges over
- [Property](/view.html?p=notes/social/property/property.md) — the attribute sense, a different concept sharing the name
- [Locke, J. (1690). *Two treatises of government*. Awnsham Churchill.](/view.html?p=documents/books/locke-1690-two-treatises-government-churchill.md) — property grounded in labour, before government
- [Blackstone, W. (1766). *Commentaries on the laws of England* (Book II). Clarendon Press.](/view.html?p=documents/books/blackstone-1766-commentaries-laws-england-book-ii.md) — sole and despotic dominion, and the estates that qualify it
- [Proudhon, P.-J. (1840). *Qu'est-ce que la propriété ?* Brocard.](/view.html?p=documents/books/proudhon-1840-quest-ce-que-la-propriete-brocard.md) — property as theft: the institution's strongest indictment
- [Maine, H. S. (1861). *Ancient law*. John Murray.](/view.html?p=documents/books/maine-1861-ancient-law-murray.md) — collective holding to individual title, status to contract
- [Honoré, A. M. (1961). Ownership. In A. G. Guest (Ed.), *Oxford essays in jurisprudence* (pp. 107–147). Oxford University Press.](/view.html?p=documents/books/honore-1961-ownership-oxford.md) — the incidents a holding is composed of
- [Nicholas, B. (1962). *An introduction to Roman law*. Clarendon Press.](/view.html?p=documents/books/nicholas-1962-introduction-roman-law-oxford.md) — *dominium* and tenure, the institution's legal ancestry
- [Demsetz, H. (1967). Toward a theory of property rights. *American Economic Review*, 57(2), 347–359.](/view.html?p=documents/articles/demsetz-1967-toward-theory-property-rights-american-economic-review.md) — why a regime forms and changes
- [Merryman, J. H. (1969). *The civil law tradition*. Stanford University Press.](/view.html?p=documents/books/merryman-1969-civil-law-tradition-stanford.md) — absolute ownership in the civil law against the common law of estates
- [Ostrom, E. (1990). *Governing the commons*. Cambridge University Press.](/view.html?p=documents/books/ostrom-1990-governing-commons-cambridge.md) — common property as an institution, open access as its absence
- [Rose, C. M. (1994). *Property and persuasion*. Westview Press.](/view.html?p=documents/books/rose-1994-property-persuasion-westview.md) — a holding holds only if it persuades
- [Penner, J. E. (1997). *The idea of property in law*. Oxford University Press.](/view.html?p=documents/books/penner-1997-idea-property-law-oxford.md) — the institution as exclusion, against the bundle
- [Lessig, L. (1999). *Code and other laws of cyberspace*. Basic Books.](/view.html?p=documents/books/lessig-1999-code-other-laws-cyberspace-basic-books.md) — the architecture that enforces a digital holding
- [de Soto, H. (2000). *The mystery of capital*. Basic Books.](/view.html?p=documents/books/desoto-2000-mystery-capital-basic.md) — the register as what turns a holding into capital
- [Merrill, T. W., & Smith, H. E. (2000). Optimal standardization in the law of property: The numerus clausus principle. *Yale Law Journal*, 110(1), 1–70.](/view.html?p=documents/articles/merrill-smith-2000-optimal-standardization-law-property-numerus-clausus.md) — why the vocabulary of titles is a closed list, and what that costs a bespoke claim
- [Hansmann, H., & Kraakman, R. (2002). Property, contract, and verification: The numerus clausus problem and the divisibility of rights. *Journal of Legal Studies*, 31(S2), S373–S403.](/view.html?p=documents/articles/hansmann-kraakman-2002-property-contract-verification-numerus-clausus.md) — the verification cost that divisibility and tokenization both answer
- [Fairfield, J. (2005). Virtual property. *Boston University Law Review*, 85(4), 1047–1102.](/view.html?p=documents/articles/fairfield-2005-virtual-property-boston-university-law-review.md) — holdings that exist only as entries, and the operator who can rewrite them
- [Nakamoto, S. (2008). Bitcoin: A peer-to-peer electronic cash system.](/view.html?p=documents/papers/nakamoto-2008-bitcoin-peer-peer-electronic-cash-system.md) — the ledger as title record, unforgeable and unresolved
- [Buterin, V. (2014). Ethereum white paper: A next-generation smart contract and decentralized application platform.](/view.html?p=documents/papers/buterin-2014-ethereum-white-paper-next-generation-smart-contracts.md) — the incidents carried inside the instrument
- [Antonopoulos, A. M. (2014). *Mastering Bitcoin*. O'Reilly Media.](/view.html?p=documents/books/antonopoulos-2014-mastering-bitcoin-unlocking-digital-cryptocurr.md) — how the keys and the chain actually constitute the holding
- [BBVA Switzerland. (n.d.). Towards a tokenized world? By 2030, 10% of global GDP will be in tokens.](/view.html?p=documents/articles/bbva-switzerland-tokenized-world-global-gdp-tokens.md) — the tokenization thesis at its strongest, and what it leaves out
