---
tags: [note, social, social-element, relation, debt, finance]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Debt belongs to the `Social State` social element type** — a condition of a social element at a given time, here the condition of a two-party relation in which a claim is outstanding.

  It is a state rather than the relation itself: the creditor–debtor tie persists after the balance is discharged, and the same tie can pass through credit, default, restructuring and settlement without becoming a different relation. It is ontic — the obligation exists whether or not it is written down — and it is synontic in its force, because a claim nobody recognizes is not yet a debt but a demand.

  Readable secondarily as a `Social Relation` (the asymmetric tie the state sits on), as a `Social Property` (debt as an attribute of the debtor: "the household is indebted"), and as a `Social Compound` (the whole arrangement of claim, instrument, schedule and enforcement). Those readings are prose and branches here, not separate roots; the state reading is the one that carries "restore or not".

  ### What is this social instance?

  > Debt fixes *what is still owed and to whom*, and *whether the owing has been ended*. Its three constitutive marks are a claim, a direction (one side owes, the other is owed) and a status (settled or not) — the direction is what makes the state asymmetric, and the status is what makes it dynamic.

  > The concept covers an enormous range from one end to the other: a favour that ought to be returned, a promise of honor, a tax obligation, a mortgage, a sovereign bond. What all of them share is the same shape — a balance between two parties that is expected to be restored, and that may instead be carried, renegotiated or abandoned.

  > Debt is not credit. Credit is the capacity to be trusted with a balance — the standing that makes the delay acceptable; debt is the balance itself once the delay has begun. Nor is it an obligation in general: an obligation is the binding, debt is the measurable difference the binding produces.

  ### Is the type of this `social element instance` ambiguous?

  Yes, at three levels, and the note elects one root and records the others.

  - **As a relation** — the creditor–debtor tie is a `Social Relation`: structured, asymmetric, sustained by recognition and norms. Electing it would type the tie and leave the balance — the thing that gets restored — without a home.
  - **As a property** — debt is said of the debtor ("indebted"), which reads as a `Social Property`. That reading is real but derivative: the property is predicated on the state, not the other way round.
  - **As a compound** — an arrangement of claim, instrument, schedule and enforcement reads as a `Social Compound`. That is the institutional reading, and it is decomposed below as a branch (financial mechanics and institutions), not as a co-root.

  The guide's default for a genuinely multi-typed instance is multi-root decomposition. Here the readings are aspects of one state — the tie it sits on, the party it is predicated of, the arrangement that carries it — so the root elected is `Social State`, and the others are branches.

  ### Which facet does this element belong to, if applicable?

  The economic facet — the [Economic Facet](/view.html?p=notes/social/meta/facet/economic.md) — for the financial reading; the relational facet for the sociological one. The note sits at the seam: it is filed on the relation shelf because the balance is a state of a two-party tie before it is an entry in a ledger.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one generic Debt, decomposed from its parties and balance through its restoration process, its financial mechanics and its institutional carriers. Exemplar balances (a named mortgage, a named sovereign issue) stay out; the named financial instances are the four generic debtor classes.
  >
  > Stopping rule: a row is terminal when it names a party, a property of the balance, a kind, an instrument, a restoration act, a failure mode or an institution.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique and preserves the complete path from the root.
  >
  > Links: every link names its relationship type — `Kind` down the type chain, `Instance` onto instances, `Part` for the parties, `Has` for the properties, process and mechanics the state carries, `Association` for the tie and the institutions that sustain it.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt | The unsettled balance between two parties: a claim one holds on the other, with a status of restoration. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Part)` `Interaction Unit` `(→ Instance)` Creditor | The party to whom the balance is owed — the one whose claim the state records. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Part)` `Interaction Unit` `(→ Instance)` Debtor | The party who owes — the one on whom the claim is a hold. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Association)` `Social Relation` `(→ Instance)` Creditor–Debtor Relation | The tie the balance sits on: a two-party relation made asymmetric by the claim. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Outstanding Balance | The magnitude still owed at a given time; the number the state is about. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Direction of Owing | Which side owes which; the state is a difference, not a symmetry. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Due Date | The time by which restoration is expected, and after which the delay turns into default risk. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status | Grouping: whether, and how, the balance has been settled. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status `(→ Kind)` Restored | Discharged in full: the relation returns to balance and the debt disappears. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status `(→ Kind)` Outstanding | Still owed, whether within its due date or beyond it. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status `(→ Kind)` Renegotiated | The balance rewritten on new terms: a later maturity, a lower interest, a reduced principal. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status `(→ Kind)` Written Off | The creditor accepts the loss in its accounts; the balance leaves the books, not necessarily the relation. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Restoration Status `(→ Kind)` Repudiated | The debtor denies the obligation itself — the state contested rather than settled. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Moral Debt | An obligation carried without an instrument: gratitude, honor, the debt of a favour. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Reciprocal Obligation | The obligation of the gift, which must be returned to keep the relation in balance. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Financial Debt | The balance carried by an instrument, denominated in money and priced in time. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Gift Character | The founding form (Mauss): every gift obliges a return, and the delay of the return is the first debt. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Recognition | The obligation is operative only while both sides recognize it; an unrecognized claim is not yet a debt. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Power Asymmetry | The claim is a hold on the debtor’s future: the creditor acquires a right over the debtor’s time and conduct. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Discipline | The schedule of payments that governs the debtor’s present conduct (Lazzarato). |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Honor and Credit | Credit from credere, to believe: the standing that lets a balance be carried without an instrument, and the reputation that lets it be financed with one. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Principal | The amount originally owed, before the price of time. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Interest | The price of the delay: what the debtor pays for the time the balance stays unrestored. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Collateral | The asset pledged against restoration; the creditor’s claim on a second object if the first fails. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Maturity | The term at which the whole balance falls due; the outer limit of the delay. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Compound` `(→ Instance)` Debt Instrument | The vehicle that carries a financial balance and makes it transferable. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Compound` `(→ Instance)` Debt Instrument `(→ Kind)` Loan | A bilateral instrument: one creditor, one debtor, a schedule. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Compound` `(→ Instance)` Debt Instrument `(→ Kind)` Bond | A transferable instrument: the claim is split into tradable units and can change hands. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Compound` `(→ Instance)` Debt Instrument `(→ Kind)` Credit Line | A standing capacity to draw: the balance exists as a permission before it exists as a claim. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Compound` `(→ Instance)` Debt Instrument `(→ Kind)` Trade Credit | The supplier’s deferral of payment: the balance arises inside production rather than in a bank. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Public Debt | The sovereign’s balance: the state as debtor, the market or the public as creditor. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Household Debt | The balance carried by the household: mortgage, consumer credit, student loan. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Corporate Debt | The firm’s balance: bonds and bank credit financing production. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Kind)` Financial-Sector Debt | The balance among financial institutions: funding, repurchase agreements, interbank claims. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration | The process by which the balance is ended or continued; the spine of the note. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Repayment | Restore in full: principal plus interest, on schedule. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Refinancing | Restore by rolling: the balance is paid with a new one, and the delay is extended. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Restructuring | Restore on new terms: maturity extended, interest reduced, principal cut. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Forgiveness | Cancel the claim: the creditor renounces restoration. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Write-off | Accounting cancellation: the creditor books the loss and stops pursuing the claim. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Process` `(→ Instance)` Debt Restoration `(→ Part)` Default | Fail to restore: the schedule breaks and the claim becomes enforceable. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Debt Overhang | A balance large enough to suppress new investment: the debtor’s future is already pledged. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Debt Deflation | Falling prices raise the real weight of a nominal balance, so repayment feeds the fall (Fisher). |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Has)` `Social Property` `(→ Instance)` Insolvency | The condition in which the balance exceeds the debtor’s capacity to restore it. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Association)` `Social Compound` `(→ Instance)` Contract | The legal form that makes the claim enforceable and its terms explicit. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Association)` `Social Compound` `(→ Instance)` Credit System | The arrangement of banks, markets and ratings that creates, prices and transfers balances. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Association)` `Social Compound` `(→ Instance)` Bankruptcy Law | The procedure that decides how an unrestorable balance is distributed and ended. |
  | `Social Element` `(→ Kind)` `Social State` `(→ Instance)` Debt `(→ Association)` `Social Compound` `(→ Instance)` Debt Relief | The institutional form of forgiveness: jubilee, debt-relief initiatives, restructuring frameworks. |

  ### Which are the tags (adjectives) that can be used to enrich the nodes of the decomposition?

  | Tag | Meaning |
  | --- | --- |
  | Secured | A specific asset stands behind the claim. |
  | Unsecured | The claim rests on the debtor's general standing. |
  | Senior | First in line at restoration. |
  | Subordinated | Paid only after senior claims. |
  | Performing | Being restored on schedule. |
  | Non-performing | Restoration has stopped; the claim is in default. |
  | Odious | A claim contracted against the interest of the party that owes it. |
  | Restructured | Restored on rewritten terms. |
  | Sovereign | Owed by a state. |
  | Household | Owed by a household. |

  ### What is a critical conceptual evaluation of this `social element instance`?

  > **Concept under evaluation:** *Debt*, under the precising definition declared above — a state of imbalance between two parties, carrying a claim, a direction and a restoration status.

  > **Verdict.** The concept is well identified once the state reading is fixed, and it is currently used as four things at once — balance, tie, predicate and arrangement. The note's cut makes the term checkable: the balance is what can be measured and restored; the tie, the predicate and the arrangement are its conditions and carriers.

  > **Verdict.** The definition is strong at the sociological end and strong at the financial end, but the middle — the passage from moral to financial obligation — is the weakest part. "Restoration" is exact for a loan and metaphorical for a favour; the note keeps the metaphor deliberately, because the whole claim is that the financial form inherits it.

  > **Verdict.** The concept is purpose-adequate for reading debt as a social relation and for organizing its financial forms, and deliberately silent about the ethics of the creditor's claim. Whether a debt *ought* to be restored is a normative question the concept does not answer, and the note marks that silence rather than filling it.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | Strong | The state reading is distinguished from the relation, the property and the compound readings, and each is placed as a branch or a prose reading. |
  | Definitional Clarity | Strong | Claim, direction and restoration status are stated as constitutive; "credit" and "obligation" are explicitly excluded. |
  | Conceptual Determinacy | Moderate | Most cases resolve once the balance and its status are fixed, but borderline cases (a favour, a tax liability, an equity stake) remain ambiguous at the moral edge of the concept. |
  | Definitional Completeness | Moderate | Membership and the constitutive marks are stated; the boundary with "obligation" and "credit" is drawn, but the boundary with "gift" is left to the sociological reading. |
  | Internal Consistency | Strong | One shape — a balance that is restored or not — holds the sociological and the financial readings together. |
  | Structural Coherence | Strong | Parties, tie, balance, kinds, readings, mechanics, instances, restoration, failure and institutions are separated without conflation. |
  | Extensional Fidelity | Moderate | Moral debt, household debt, corporate debt and public debt fall inside cleanly; informal obligation and equity financing leak, and the note names the leakage. |
  | Intensional Adequacy | Strong | The claim, its direction and its restoration status are the properties that make the concept do its work. |
  | Ontological Adequacy | Strong | The state is ontic and its force is synontic; the note does not reduce the obligation to a ledger entry. |
  | Discriminative Power | Strong | Separates debt from credit, from obligation, from the gift and from the instrument that carries it. |
  | Boundary Differentiation | Moderate | Clear against credit and obligation; blurred against the gift (which the note treats as the ancestor rather than the same element) and against tax (a claim that is not a balance between two parties). |
  | Operationalizability | Strong | A balance, a direction and a status are all determinable per case; restoration is observable in repayment, restructuring, write-off or default. |
  | Purpose Adequacy | Split | Adequate as a conceptual instrument for reading debt socially and for organizing its financial forms; inadequate as a normative account of whether a given debt should be restored. |
END
---

# Debt

> **Debt** is a state of imbalance between two parties: one holds a claim on the other, and the relation stays unsettled until the claim is discharged — by repayment, by renegotiation, by forgiveness, or not at all. It is not a thing but a *standing difference*, and every institution of debt is a way of keeping that difference visible, enforceable and endable.

> The sociological reading comes first because it is the older one: the gift that obliges a return, the honor that stands behind a promise, the power a claim gives one party over another's future. Money and interest do not create that structure; they formalize it, price it and make it transferable — which is why financial debt can be read as social debt with an instrument attached.

## Formulation

(TBD)

## From the Gift to the Bond

> The sociological account runs from the gift outward. Mauss showed that the gift is never free: it obliges a return, and the interval between the giving and the returning is the first debt. What the interval creates is not an object but a *relation held open* — the giver has a claim on the receiver's future conduct, and the receiver carries the obligation to close it. Honor is the currency in which that claim is denominated; recognition is what keeps it real; and power is what the claim confers when the return is delayed.

> Financial debt keeps the shape and changes the medium. The claim becomes a sum, the interval acquires a price, the obligation becomes enforceable, and the balance becomes transferable — the creditor can hand the claim to someone else without asking the debtor. Interest is the price of the interval; collateral is a second object standing behind the claim; maturity is the outer limit of the delay; and the instrument is the vehicle that carries all of it.

> What does *not* change is the spine. Every financial institution of debt is still an answer to the same question the gift posed: will the balance be restored, by whom, on what terms, and what happens if it is not? Bankruptcy law is the modern answer to the last part — it is the procedure by which an unrestorable balance is distributed and ended rather than left to run forever.

## Restoration or Not

> **Restored** — repayment in full, on schedule: the relation returns to balance and the debt disappears while the tie remains.
>
> **Renegotiated** — the balance is rewritten: a later maturity, a lower interest, a reduced principal. The debt survives in a new form, which is how most large balances actually end.
>
> **Forgiven** — the creditor renounces the claim. This is the oldest institutional act in the family (jubilee, debt relief) and the one that most clearly shows debt as a social relation rather than a number.
>
> **Written off** — the creditor accepts the loss in its accounts while the claim may still be pursued; the balance leaves the books, not necessarily the relation.
>
> **Not restored** — default, insolvency, debt overhang, debt deflation. Here the state persists, and the persistence is itself the phenomenon: the debtor's future stays pledged, new investment is suppressed, and the balance grows in real terms when prices fall.

## QA

### Is debt the same as a promise?

> No. A promise binds the will; a debt fixes a difference. Every debt contains a promise, but the promise becomes a debt only when it leaves a measurable balance between two parties — which is why a broken promise without a balance is a breach of honor, and a balance without a promise is a seizure.

### Where does "social debt" end and "financial debt" begin?

> At the instrument. When the claim is denominated in money, priced in time and carried by a transferable vehicle, the balance is financial. Below that line the obligation is carried by recognition and honor; above it, by contract and enforcement. The line is institutional, not natural: the same obligation can cross it — a favor becomes a loan when the parties write a number down.

### Can a debt exist without a creditor who remembers it?

> Only as a claim in principle. The state requires recognition by both sides to be operative; a claim nobody holds is a fact about the past, not a live debt. This is why forgiveness is not the destruction of a thing but the release of a relation.

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) — the social guide this note's shell and table grammar follow
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) — the evaluation criteria applied above
- Mauss, M. (1925). *Essai sur le don: Forme et raison de l'échange dans les sociétés archaïques*. L'Année Sociologique.
- Nietzsche, F. (1887). *Zur Genealogie der Moral* — the *Schuld* that names guilt and debt at once.
- Simmel, G. (1907). *Philosophie des Geldes*.
- Polanyi, K. (1944). *The Great Transformation*.
- Graeber, D. (2011). *Debt: The First 5,000 Years*. Melville House. — [David Graeber](/view.html?p=notes/social/actor/private/persona/david-graeber.md); [Wikipedia](https://en.wikipedia.org/wiki/David_Graeber); [Anarchist Library](https://theanarchistlibrary.org/category/author/david-graeber).
- Bourdieu, P. (1986). The forms of capital. In J. G. Richardson (Ed.), *Handbook of Theory and Research for the Sociology of Education* (pp. 241–258). Greenwood.
- Lazzarato, M. (2012). *The Making of the Indebted Man*. Semiotext(e).
- Ingham, G. (2004). *The Nature of Money*. Polity.
- Fisher, I. (1933). The debt-deflation theory of great depressions. *Econometrica*, 1(4), 337–357.
- Reinhart, C. M., & Rogoff, K. S. (2009). *This Time Is Different: Eight Centuries of Financial Folly*. Princeton University Press.
- Mian, A., & Sufi, A. (2014). *House of Debt*. University of Chicago Press.
- Appadurai, A. (2016). *Banking on Words: The Failure of Language in the Age of Derivative Finance*. University of Chicago Press.
- European Commission, IMF, OECD, UN, & World Bank. (2009). *System of National Accounts 2008* — the definition of debt liabilities used in the public-debt reading.
- [Social Relation](/view.html?p=notes/social/relation/social-relation.md) — the tie the balance sits on
- [Solidarity](/view.html?p=notes/social/relation/solidarity.md) — the reciprocal bond without a balance
- [Trust](/view.html?p=notes/social/synontic/trust.md) — the standing that makes credit possible
- [Public Debt](/view.html?p=notes/social/collective/governance/domain/finance/debt.md) — the sovereign instance
- [Credit and Guarantee](/view.html?p=notes/social/collective/governance/domain/finance/credit-and-guarantee.md) — the instruments that carry financial balances
- [Loan](/view.html?p=notes/technica/production/industry/finance/asset/loan.md) — the bilateral financial instrument
- [Credit](/view.html?p=notes/technica/production/industry/finance/consumer/credit.md) — the consumer-side instrument
