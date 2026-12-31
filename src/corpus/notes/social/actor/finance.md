---
tags: [note, social, actor, collective, social-element, finance-actor, finance]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Finance Actor belongs to the `Collective / Organization` social element type (Agents category)** — a compound Interaction Unit with identity, membership, and rules, carrying its own agencies, roles, and practices. It is the finance-functional subtype of Actor, on the same footing as the [Firm](/view.html?p=notes/social/actor/firm.md) (economic) and the [Research Actor](/view.html?p=notes/social/actor/research.md) (inquiry).

  Its layer is **Ontic** where the actor exists extra-mentally (a central bank, an exchange, a fund, with staff, premises, balance sheet, and address) and **Synontic** where it is constituted by recognition (a monetary authority's mandate, an exchange's listing rules, a currency's legal-tender status). Its facet is **economic-financial** — the dominant causal mechanism is the allocation of capital and the settlement of claims, prior to any political or ideational scoping.

  It is not an `Agency` (the capacity to form intentions and select action — what the actor acts *with*), not a `Social Role` (the expectation-tag it occupies), and not an `Institution` (the stabilized rules — clearing, listing, supervision — it acts *within*). It is distinct from a [Firm](/view.html?p=notes/social/actor/firm.md) (converting capability into exchangeable value rather than allocating capital), from the [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) generic (a finance actor may be public or private), and from the [Market](/view.html?p=notes/social/coordinator/market/market.md) it operates in.

  ### What is this social instance?

  > A finance actor fixes *who allocates capital and settles claims, and how*: the charter or licence, the governing board, the capital and balance sheet, the instruments it issues and holds, and the payment, clearing, and settlement arrangements it operates. Its boundary is deliberately loose: the same body may be publicly chartered (a central bank, a development bank) or privately held (an exchange, a fund).

  The generic finance actor types sit at the actor root — hedge funds, quantitative funds, proprietary trading firms, boutique asset managers, exchanges, funds and public authorities. Their concrete instances are filed by constitution: **private finance actors** under `private/finance/` (exchanges and private funds), **public finance actors** through the collective shelf at [`collective/actor/instance/finance/`](/view.html?p=notes/social/collective/governance/actor/readme.md) (with the old `public/` path as a source shell), and **mixed public-private finance actors** under [`mixed/`](/view.html?p=notes/social/actor/mixed/readme.md). This entry is the hub linking the types and the instance shelves.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one finance-actor family — its subtype classification and the concrete bodies already worked in this module. Subtype detail already worked in a linked entry is not duplicated here; the public/private directory split carries the instances.

  > Stopping rule: a row is terminal when it names a subtype, a concrete body, an agency, a role, a norm, an obligation, or a practice.

  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Finance Actor | Bounded collective allocating capital and settling claims. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Central Bank | Monetary authority issuing currency and steering monetary conditions. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Development Bank | Public or multilateral body financing development and structural investment. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` [Export Credit Agency](/view.html?p=notes/social/collective/governance/actor/type/export-credit-agency.md) | Body financing and insuring cross-border trade and investment; the export–import bank is its lending form. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Sovereign Wealth Fund | State-owned fund investing national reserves and resource revenue. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` State Holding and Investment Company | State-owned holding that manages public shareholdings and invests directly in strategic companies. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Pension Fund | Fund pooling and investing retirement contributions. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` [Hedge Fund](/view.html?p=notes/social/actor/hedge-fund.md) | Privately organized pooled-capital actor managing qualified-investor capital under a flexible mandate. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` [Quantitative Fund](/view.html?p=notes/social/actor/quantitative-fund.md) | Model-governed fund or firm allocating capital through systematic strategies. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` [Proprietary Trading Firm](/view.html?p=notes/social/actor/proprietary-trading-firm.md) | Own-capital trading firm earning from market making, arbitrage and proprietary trading. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` [Boutique Asset Manager](/view.html?p=notes/social/actor/boutique-asset-manager.md) | Small, closely held asset manager running narrow strategies for a focused client base. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Mortgage Agency | Body funding and guaranteeing housing finance. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` Exchange | Regulated venue listing, matching, and clearing securities and derivatives. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Kind)` International Financial Institution | Treaty-based body lending to and stabilizing member economies. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Part)` Agency | Grouping: structured capacities forming intention and selecting allocation. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Part)` Agency `(→ Part)` Governing Board | Structured capacity deciding policy, mandate, and capital allocation. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Part)` Agency `(→ Part)` Monetary Policy Committee | Structured capacity setting the policy rate and monetary stance. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Component)` Social Role | Grouping: expectation-tags occupants hold inside the actor. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Component)` Social Role `(→ Component)` Governor | Role owning the institution's mandate and policy direction. |
  | Collective / Organization `(→ Part)` Finance Actor `(→ Component)` Social Role `(→ Component)` Market Operator | Role running listing, matching, and settlement on an exchange. |
END
---

# Finance Actor

> A **Finance Actor** is a bounded collective that allocates capital and settles claims — the finance-functional subtype of [Actor](/view.html?p=notes/social/actor/private-actor.md): central banks and monetary authorities, development and export-import banks, sovereign and pension funds, mortgage agencies, stock and derivatives exchanges, and the international financial institutions. It is the actor counterpart of the exchange and market coordinators: the market clears, the finance actor carries and settles.

## Formulation

(TBD)

## References

- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Actor](/view.html?p=notes/social/actor/private-actor.md) (root hub: the actor typology this element belongs to)
- [Organization](/view.html?p=notes/social/actor/organization.md) (parent: the generic collective/organization type)
- [Firm](/view.html?p=notes/social/actor/firm.md) (sibling economic functional subtype)
- [Research Actor](/view.html?p=notes/social/actor/research.md) (sibling functional subtype, also a mixed public/private family)
- [Public Organization](/view.html?p=notes/social/collective/governance/actor/readme.md) (public authority subtype)
- [Market](/view.html?p=notes/social/coordinator/market/market.md) (arena finance actors operate in)
- [Money](/view.html?p=notes/social/coordinator/money.md) (settlement medium)
