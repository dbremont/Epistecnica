---
tags: [note, social, committee, legislature, sweden, riksdag, taxation, public-finance, history, political-economy]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **The Standing Committee of Ways and Means belongs to the `Public Organization` social element type (Collective / Organization branch), Kind of `Committee`** — a body of members drawn from the Riksdag, charged with preparing a defined slice of its business and reporting back to it.

  It is not a `Legislature` — the Riksdag itself is the assembly that decides; this body prepares and recommends. It is not a `Ministry` or an `Agency` — the tax administration belonged to the state's executive machinery, while this committee sat inside the representative assembly and answered only to the chambers. It is not an `Ad Hoc Committee` either: it was a permanent committee of the Riksdag, one of five in 1905 and one of seven in 1923, holding its jurisdiction across sessions while its members rotated.

  Readable secondarily as a **fiscal agency of the assembly** — the capacity in which the Riksdag formed its own estimate of what the country could bear, independent of the government's figures — and as the ancestor of the modern `Committee on Taxation`, which took its jurisdiction in 1970. Those readings are prose, not second roots.

  ### What is this social instance?

  > The committee's origin is older than its name and narrower than its later reach. Its roots lie in the **Age of Liberty**, when a special taxation deputation sat in which the four estates were represented and votes were cast estate by estate; through the eighteenth century, temporary committees were appointed for particular taxes, spirits among them. At the **Riksdag of 1800** a committee explicitly called *bevillningsutskott* was appointed for the first time. Under the **Riksdag Act of 1810** it took permanent shape with twelve members from each estate, elected from different parts of the realm — an arrangement that held until the reform of 1866, when the Riksdag of the Estates gave way to a bicameral parliament and the committee came to be elected by the two chambers.
  >
  > Its competence was statutory and unusually precise. Under § 40 of the Riksdag Act the committee was to prepare the matters referred to it concerning changes to the rules for imposing taxes, **calculate the revenues from the various taxes**, and, once the state's financial needs had been determined, propose how taxation should be **increased or reduced in order to balance the state finances**; it could also propose, in taxation matters, measures it considered equitable and beneficial. Its revenue calculations formed the basis of the **Committee of Supply's** budget report — the fiscal loop in which the spending side could not report without the revenue side's numbers. Since 1809 it had extensive powers of **initiative**, bounded to taxation.
  >
  > By 1905 it was one of the Riksdag's five permanent committees: under § 37 it had 20 members, half elected by each chamber from among its own members, with alternate members appointed; it chose its own **chairman and vice-chairman**, and a **secretary from among persons who were not members of the Riksdag**. Its work ran in two divisions — the first dealing primarily with **customs and postal matters**, the second with **legislation on spirits, other special taxes, and the general tax** — some matters being taken in plenary session. In 1923 it was one of seven permanent committees, still 20 members, the divisions now split as customs, postal taxes and stamp-duty legislation on one side and **direct taxation** on the other. By 1951 its remit had followed the growth of public finance: it cooperated with the committees handling the state budget and proposed how balance could be reached through taxation, and in a report toward the end of each parliamentary session it calculated the coming fiscal year's taxes — **income and property rates** among them — along with local taxes and the laws and regulations on alcoholic beverages.
  >
  > Lineage: the taxation deputation of the Age of Liberty → the first committee so named at the Riksdag of 1800 → the estate-based committee of the 1810 Act, twelve from each estate (1809–1866) → the bicameral committee of 20, half per chamber, with its two divisions (1866–1970) → repeated proposals to divide it between two permanent committees, each refused → abolition in **1970** and replacement by the **Committee on Taxation**.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one committee — its warrant, its membership, its divisions, its work, its report, its relations, and the two structures it took. The Riksdag, the Committee of Supply, and the Committee on Taxation are associated bodies, not parts.
  >
  > Stopping rule: a row is terminal when it names a power, a role, an organ, a work form, a product, or a structural form.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means | The Riksdag's permanent taxation committee, 1809–1970. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Warrant | The authority constituting the committee and bounding its competence. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Warrant `(→ Part)` Riksdag Act Of 1810 | The act under which the committee took permanent form, with twelve members from each estate elected from different parts of the realm. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Warrant `(→ Part)` Section 37 Composition Rule | The provision fixing 20 members, half elected by each chamber, with alternates appointed. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Warrant `(→ Part)` Section 40 Competence | The duty to prepare referred tax matters, calculate the revenue from each tax, and propose the increase or reduction that balances the state finances. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Warrant `(→ Part)` Right Of Initiative | The power, held since 1809 and confined to taxation, to propose measures the committee judged equitable and beneficial. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Membership | Who sat, and on what title. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Membership `(→ Part)` Estate Delegation | The twelve members from each of the four estates, 1809–1866. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Membership `(→ Part)` Chamber Delegation | The 20 members elected half by each chamber from 1866, and the alternate members appointed with them. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Membership `(→ Part)` Chairman And Vice-Chairman | The offices the committee elected from its own members. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Membership `(→ Part)` Secretary | The officer chosen from among persons who were not members of the Riksdag — the committee's continuity against the rotation of its members. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Division | The division of labour inside the committee. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Division `(→ Kind)` Customs And Postal Division | The first division: customs, postal matters, and — after 1923 — stamp-duty legislation. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Division `(→ Kind)` Spirits And General Tax Division | The second division: legislation on spirits, other special taxes, the general tax, and direct taxation. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Division `(→ Kind)` Plenary Sittings | The matters the committee took as a whole rather than in division. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` `Activity` | What the committee did. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` `Activity` `(→ Kind)` Tax Legislation Preparation | Preparing the referred matters on the imposition and adjustment of taxes. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` `Activity` `(→ Kind)` Revenue Calculation | Estimating what each tax would yield — the number on which the whole budget rested. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` `Activity` `(→ Kind)` Balance Proposal | Proposing the increase or reduction in taxation needed once the state's financial needs were fixed. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` `Activity` `(→ Kind)` Fiscal-Year Tax Setting | The end-of-session report fixing the coming year's taxes, income and property rates among them. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Product | What the committee issued. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Product `(→ Part)` Revenue Estimate | The calculated yield of each tax, delivered to the chamber and to the budget committee. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Product `(→ Part)` End-Of-Session Report | The report toward the close of the parliamentary session setting out the tax calculation for the coming fiscal year. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Relation | The bodies that gave the committee its force and its limits. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Relation `(→ Part)` Riksdag Chambers | The parent assembly, half of whose members elected the committee and to which it reported. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Relation `(→ Part)` Committee Of Supply | The budget committee whose report rested on the revenue calculations this committee produced. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Relation `(→ Part)` Committee On Taxation | The successor body that took the jurisdiction when the committee was abolished in 1970. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Composite Structure | The forms the committee took across its 161 years. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Composite Structure `(→ Kind)` Estate-Based Committee | The form of 1809–1866: four estates' delegations deliberating as one committee. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Composite Structure `(→ Kind)` Bicameral Committee | The form of 1866–1970: 20 members elected half by each chamber of the new parliament. |
  | Public Organization `(→ Kind)` Committee `(→ Instance)` Standing Committee Of Ways And Means `(→ Part)` Composite Structure `(→ Kind)` Unified Committee | The form defended against repeated proposals to divide the taxation domain between two permanent committees. |
END
---

# Standing Committee of Ways and Means

> The **Standing Committee of Ways and Means** (Swedish: *Bevillningsutskottet*, BevU) was the Swedish Riksdag's taxation committee from 1809 to 1970. Its business was the revenue side of the state: it prepared tax legislation, calculated what each tax would yield, and — once the state's needs had been fixed — proposed how taxation should be raised or lowered to meet them. Where a budget committee decides what the state will spend, a committee of ways and means decides what it will collect, and the second constrains the first.

## Formulation

(TBD)

## References

- [Committee of Ways and Means (Sweden) — Wikipedia](https://en.wikipedia.org/wiki/Committee_of_Ways_and_Means_(Sweden)) (the whole account: origins in the Age of Liberty, the 1810 Act, § 37 and § 40, the two divisions, the 1951 remit, abolition in 1970)
- [Committee](/view.html?p=notes/social/actor/committee.md) (the kind this instance realizes)
- [Legislature](/view.html?p=notes/social/actor/legislature.md) (the Riksdag as the parent assembly)
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md)
- [Sweden](/view.html?p=notes/social/collective/polity/instance/swe/sweden.md) (the polity whose finances the committee's calculations governed)
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)

Gullberg, I. E. (1977). *Svensk-engelsk fackordbok för näringsliv, förvaltning, undervisning och forskning* (2nd ed.). Norstedt, p. 90. (the English rendering *Standing Committee of Ways and Means*)

Apelqvist, O. E. (1905). Bevillningsutskottet. In B. Meijer (Ed.), *Nordisk familjebok* (New, revised, ill. ed., Vol. 3, pp. 195–196). Nordisk familjeboks förlag. <https://runeberg.org/nfbc/0120.html>

Söderberg, V. (Ed.). (1923). Bevillningsutskottet. In *Nordisk familjebok* (Vol. 3, p. 176). Nordisk familjeboks förlag. <https://runeberg.org/nfdc/0122.html>

Bergelin, S.-E. S. (Ed.). (1953). Bevillningsutskottet. In *Nordisk familjebok* (Vol. 4, p. 895). Förlagshuset Norden. <https://runeberg.org/nffb/0558.html>

Bergsten, N. (1906). *Bevillningsutskott vid frihetstidens riksdagar*. Uppsala.
