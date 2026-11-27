---
tags: [note, social, market, market-instance]
qa:
 - Is "the stock market" one instance or a family of exchanges? The shelf files both a Stock Market and a Stock Market System, and the answer decides whether an instance is a product relation or a venue.
 - Two exchanges trading the same product — one market with two venues, or two markets? The product fixes the market here, but clearing, regulation and arbitrage keep the venues apart.
---

# Market Instance

> **Market Instance** is one concrete market: a particular arena in which a particular product changes hands under a particular set of participants, rules and price mechanism. [Market](/view.html?p=notes/social/coordinator/market/market.md) owns the type and [Market System](/view.html?p=notes/social/coordinator/market/market-system.md) owns the coordination system; this note is the catalogue of the instances the corpus actually describes.

## Formulation

### What social element type does this social instance belong to?

**Market Instance belongs to the `Market` social element type, at its instance level** — it is not a new type and it does not re-declare the schema. `Market` owns the arena, the units, the coordinators and the segments; an instance is one arena in which those parts are realized. Its layer is **Multi** (venues, goods and ledgers on the ontic side; prices, contracts and recognition on the synontic side) and its facet is economic, exactly as the type note has it.

The four levels are kept apart:

| Level | Note | Question |
| --- | --- | --- |
| Type | [Market](/view.html?p=notes/social/coordinator/market/market.md) | What is a market? |
| Instance | this note | Which market? |
| System | [Market System](/view.html?p=notes/social/coordinator/market/market-system.md) | How do markets coordinate together? |
| State | [State Space](/view.html?p=notes/social/coordinator/market/state/state-space.md) | In what state is a market? |

### What is this social instance?

> A market instance is identified by five things: the **product** that changes hands, the **arena** in which it is offered and demanded, the **participants** admitted, the **rules** that bind them, and the **price mechanism** that clears the exchange. Change the product and it is another market; change the venue and it may still be the same market.

The product fixes the identity; the venue only locates it. The wheat market is one market whether it clears in Chicago, Rouen or on a screen; the Chicago Board of Trade is a venue where several markets clear. Scope — national, city, segment — is a choice of the observer, not a property of the market, which is why the same note can speak of "the housing market" and of "the Madrid housing market" without contradiction.

### How does the instance level decompose?

By **product family**, the way the shelf files it. The root holds the forms and the cross-family markets; each subfolder holds one family.

| Instance | Product traded | Filed under |
| --- | --- | --- |
| [Auction](/view.html?p=notes/social/coordinator/market/auction.md) | any good or contract, allocated by competitive bidding (a mechanism, not a product) | `market/` |
| [Technology Transfer Market](/view.html?p=notes/social/coordinator/market/technology-transfer-market.md) | technology licences, know-how, technical services, capital goods, investment and joint ventures | `market/` |
| [Stock Market](/view.html?p=notes/social/coordinator/market/stock-market.md) | equity securities: issuance and exchange | `market/` |
| [Commodity Trading System](/view.html?p=notes/social/coordinator/market/instance/commodity/commodity-trading-system.md) | commodities — energy, metals, agricultural — on exchanges | `market/instance/commodity/` |
| [Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md) | financial assets and claims | `market/instance/finantial/` |
| [Consumer Credit Market](/view.html?p=notes/social/coordinator/market/instance/finantial/consumer.md) | consumer loans and revolving credit | `market/instance/finantial/` |
| [International Financial Market](/view.html?p=notes/social/coordinator/market/instance/finantial/international.md) | cross-border borrowing, lending and currency mismatch | `market/instance/finantial/` |
| [Money Market](/view.html?p=notes/social/coordinator/market/instance/finantial/money-market.md) | short-term liquidity instruments | `market/instance/finantial/` |
| [Stock Market System](/view.html?p=notes/social/coordinator/market/instance/finantial/stock.md) | equities, read as a family of exchanges | `market/instance/finantial/` |
| [Forex](/view.html?p=notes/social/coordinator/market/instance/forex/forex.md) | currencies | `market/instance/forex/` |
| [Housing Market](/view.html?p=notes/social/coordinator/market/instance/housing/housing.md) | housing | `market/instance/housing/` |
| [Labor Market](/view.html?p=notes/social/coordinator/market/instance/labor/labor-market.md) | labor | `market/instance/labor/` |
| [Prediction Market](/view.html?p=notes/social/coordinator/market/instance/prediction/prediction-market.md) | event-contingent contracts | `market/instance/prediction/` |
| [Land Market](/view.html?p=notes/social/coordinator/market/instance/property/land.md) | land | `market/instance/property/` |
| [Real Estate Market](/view.html?p=notes/social/coordinator/market/instance/property/real-state-market.md) | real property — land and the buildings on it | `market/instance/property/` |

## Forms and mechanisms

Three of the instances are not a product market in the ordinary sense, and the note keeps them as instances anyway:

- **Auction** — the instance is a *price-discovery mechanism*: the product varies (art, spectrum, debt, fish), and what identifies the market is the rule — English, Dutch, sealed-bid, second-price.
- **Prediction market** — the product is a claim contingent on a future event; the instance is the platform plus the event class it prices.
- **Technology transfer market** — not one product but a bundle of exchanges (licence, know-how, service, capital good, investment, joint venture), so the instance is a family of dealings rather than a single clearing price.

## Filed here but not instances

| Note | What it is | Why it is not a market instance |
| --- | --- | --- |
| [Financial Sector](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-sector.md) | the organized provision of money, credit, risk transfer and settlement — banks, markets, insurers, infrastructures | a sector: it contains markets, it is not one |
| [State Space](/view.html?p=notes/social/coordinator/market/state/state-space.md) | equilibrium, excess supply, excess demand, price rigidity, dynamic disequilibrium | a state of a market, not a market |

[Market](/view.html?p=notes/social/coordinator/market/market.md) and [Market System](/view.html?p=notes/social/coordinator/market/market-system.md) are the type and the system, and are not catalogued here for the same reason.

## Gaps

The corpus describes the markets above and leaves the rest for later. The missing instances, by family:

- **Fixed income and derivatives** — bond market, repo, swaps, futures and options (partly inside Financial Market, not yet their own notes).
- **Insurance** — life, property, health; a market and a sector at once.
- **Energy and utilities** — electricity, gas, water; network markets with regulated access.
- **Environmental markets** — carbon permits, water rights, biodiversity offsets.
- **Public assets** — spectrum auctions, spectrum secondary markets, public procurement.
- **Services** — health, education, transport, tourism.
- **Cultural and attention markets** — art, music, sports, advertising, media.
- **Platform and matching markets** — two-sided platforms, ride-hailing, matching markets for schools, organs and residency.
- **Second-hand and wholesale** — flea, vintage, wholesale, farmers' markets.

Two shelf issues are recorded rather than fixed here: the equity market is filed twice ([Stock Market](/view.html?p=notes/social/coordinator/market/stock-market.md) at the root, [Stock Market System](/view.html?p=notes/social/coordinator/market/instance/finantial/stock.md) in `finantial/`), a consolidation candidate; and the two H1 typos in `international.md` ("Internatioal") and `real-state-market.md` ("Real State") belong to those notes.

## References

- [Market](/view.html?p=notes/social/coordinator/market/market.md) · [Market System](/view.html?p=notes/social/coordinator/market/market-system.md) · [Price](/view.html?p=notes/social/coordinator/price/price.md) · [Money](/view.html?p=notes/social/coordinator/money.md) · [Capital](/view.html?p=notes/social/coordinator/capital.md) — the coordinator shelf.
- [Product](/view.html?p=notes/social/good/product.md) — what a market coordinates.
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) — the social element guide.
