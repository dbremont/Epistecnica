---
tags: [note, social, actor, social-element, firm, finance, hedge-fund]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **A Hedge Fund belongs to the `Collective / Organization` social element type — the `Firm` economic subtype.** Its layer is **Ontic**: the fund exists extra-mentally as an organization or vehicle with a manager, staff, capital accounts, counterparties and legal agreements. It is also **Synontic** where its mandate, investor interests and regulatory status depend on shared recognition and contract.

  Its facet is **economic and financial**: the dominant mechanism is the pooling and allocation of capital under an investment mandate. It is not an `Institution` (the securities law, fund governance and fiduciary rules it acts within), not an `Activity` (the trading and portfolio management it performs), and not a `Market` (the markets in which it trades).

  Readable secondarily as a `Finance Actor` (a bounded collective allocating capital and settling claims) and as a `Firm` within the finance sector. Those are readings, not separate roots; the tree below types it once as the firm it is.

  ### What is this social instance?

  > A hedge fund fixes *who bears the investment mandate and how capital is pooled*: a general partner or manager, limited partners or qualified investors, a governing fund vehicle, an investment committee, financing counterparties and a defined fee-and-redemption arrangement. Its strategies range from discretionary global macro and event-driven trading to long/short equity and multistrategy allocation; leverage and concentration vary with the mandate and are constrained by financing terms and risk limits.

  It is distinct from a [Quantitative Fund](/view.html?p=notes/social/actor/quantitative-fund.md), whose allocation is generated systematically by models and data, and from a [Proprietary Trading Firm](/view.html?p=notes/social/actor/proprietary-trading-firm.md), which trades its own capital rather than managing pooled investor capital. Many real actors combine the forms: a multistrategy hedge fund may run quantitative books, and a proprietary trading firm may manage outside capital. The primary type names the dominant constitution for a given actor; overlapping readings are prose, not duplicate roots. A [Boutique Asset Manager](/view.html?p=notes/social/actor/boutique-asset-manager.md) is the adjacent asset-management archetype organized around narrow client mandates rather than a pooled fund.

  The corpus roster of hedge funds and investment firms sits in the [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) `Firm Space` table — for example BlueCrest, Bridgewater Pure Alpha II, Citadel, Millennium, Point72, Balyasny, ExodusPoint, Melqart, Brevan Howard, Caxton, Tudor and Horseman — rather than in this type note.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one generic Hedge Fund, decomposed at shallow depth — the fund, its decision and risk agencies, its core activity, pooled capital, investor tie and manager role.
  >
  > Stopping rule: a row is terminal when it names an agency, an activity, an asset, a tie, or a role.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Collective / Organization `(→ Part)` Hedge Fund | Privately organized pooled-capital actor managing qualified-investor capital under a flexible mandate. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` Agency `(→ Part)` Investment Committee | Structured capacity setting strategy, position limits and portfolio allocation. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` Agency `(→ Part)` Risk Committee | Structured capacity bounding leverage, concentration and liquidity exposure. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` `Activity` `(→ Part)` Portfolio Management | Coarse bundle researching, selecting, financing and monitoring positions. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` Price / Asset `(→ Part)` Committed Fund Capital | Pooled investor capital and borrowing capacity committed to the strategy. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` Social Relation / Network `(→ Part)` Limited Partner | Tie carrying capital and redemption rights from a qualified investor to the fund. |
  | Collective / Organization `(→ Part)` Hedge Fund `(→ Part)` Social Role `(→ Part)` Fund Manager | Role combining investment leadership with fiduciary responsibility to the fund. |
END
---

# Hedge Fund

> A **Hedge Fund** is a privately organized pooled-investment actor that manages capital for qualified investors under a flexible mandate — using leverage, derivatives, long/short positioning, global macro, event-driven or multistrategy approaches — rather than operating as a deposit-taking bank or a retail fund.

> Its boundary is the actor's pooled, privately placed capital and its discretionary or strategy-led investment mandate. The label does not name a legal form or a single strategy: a hedge fund is a firm or fund vehicle whose investors entrust capital to a manager authorized to trade across a wider opportunity set than a conventional long-only fund.

## Formulation

(TBD)

## Read it with

- [Firm](/view.html?p=notes/social/actor/firm.md) — the economic subtype of Organization this actor belongs to
- [Finance Actor](/view.html?p=notes/social/actor/finance.md) — the finance-functional actor family
- [Quantitative Fund](/view.html?p=notes/social/actor/quantitative-fund.md) — the systematic/model-driven adjacent type
- [Proprietary Trading Firm](/view.html?p=notes/social/actor/proprietary-trading-firm.md) — the own-capital trading adjacent type
- [Boutique Asset Manager](/view.html?p=notes/social/actor/boutique-asset-manager.md) — the narrow-mandate asset-management archetype
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) — the industry reading and the `Firm Space` roster

## References

- [Hedge fund — Wikipedia](https://en.wikipedia.org/wiki/Hedge_fund)
- [Fortune — Top hedge fund performers 2025](https://www.fortune.com/2026/01/02/top-hedge-fund-performers-2025-bridgewater-de-shaw-citadel-millennium/)
- [Hedgeweek — BlueCrest delivers outsized gains](https://hedgeweek.com/news/bluecrest-delivers-outsized-gains)
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Firm](/view.html?p=notes/social/actor/firm.md) (the economic subtype of Organization)
- [Finance Actor](/view.html?p=notes/social/actor/finance.md) (functional actor family)
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) (industry shelf)
