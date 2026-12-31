---
tags: [note, social, good, social-element, product, economic]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Product belongs to the `Product` social element type** — the exchangeable outcome of `Economic Activity` offered into a `Market`; a good or a service. Its layer is **Multi**: it holds an Ontic side (the physical good, its materiality and lifecycle stage) and a Synontic side (the recognized offer: price, contract, brand) at once. Its facet is economic. It is filed at `social/good/` — its own family home — and not under `coordinator/`: the product is the outcome of work and the substrate coordination acts upon, never the coordination itself.

  Readable secondarily through its Synontic offer reading (product-as-`Price / Asset`: the priced, contracted, claimable offer) and through its Noetic ranks (`Product Type`, `Product Family`, `Product Category`, `Product Class`, `Product Taxonomy`) per the multi-root forest rule; those readings are prose here, not separate trees. A product is **not** a coordinator — prices, money, and contracts coordinate; the product is what is coordinated.

  ### What is this social instance?

  > A product fixes *what is exchanged*: the portfolio position, the deliverable offer, and the terms under which it changes hands. The Catalog distinguishes the generic product from concrete goods (Lemon, Cheese, Wine, …), each with its own production base and market.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one generic Product, decomposed at shallow depth — root plus the exemplar goods family only.
  >
  > Stopping rule: a row is terminal when it names the product or one exemplar good.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Price / Asset `(→ Part)` Product | Priced, contracted outcome of production offered into a market. |
  | Price / Asset `(→ Part)` Product `(→ Part)` Price / Asset | Grouping: exemplar goods realizing the product family. |
  | Price / Asset `(→ Part)` Product `(→ Part)` Price / Asset `(→ Part)` Lemon | Citrus fruit good traded fresh and processed. |
  | Price / Asset `(→ Part)` Product `(→ Part)` Price / Asset `(→ Part)` Cheese | Dairy good traded fresh and aged. |
  | Price / Asset `(→ Part)` Product `(→ Part)` Price / Asset `(→ Part)` Wine | Fermented beverage good traded bottled and bulk. |
END
---

# Product

> A **Product** is the exchangeable outcome of production offered into a market: a good or service carrying value from a firm's portfolio to a buyer. Source: Produceologia `docs/Catalog/Product.md` and `docs/Catalog/Good/` (read-only import; the originals are untouched).

## Formulation

(TBD)

## How to Classify Products: Towards a Product Taxonomy

- **Technical Goods:** Goods whose existence depends on the application and embodiment of techniques. They are not found in nature in their produced form; rather, they are created through purposeful technical intervention. Examples: machinery, automobiles, electronic devices, and synthetic materials.

- **Non-Necessarily Technical Goods:** Goods that can be obtained directly from nature without requiring substantial technical transformation of the underlying resource. Their production can nevertheless be improved through the application of techniques, increasing yields, quality, or productivity. Examples: agricultural products, timber, and naturally occurring minerals.

- **Quasi-Technical Goods:** Goods whose underlying forms or biological counterparts exist in nature but whose production or properties can be substantially transformed through technical intervention. Examples: genetically modified organisms (GMOs), selectively bred crops, and engineered biological materials.

- **Short-Cycle Technical Goods**: Technical goods characterized by relatively short technological development and replacement cycles. Their technical specifications, components, designs, and production processes undergo frequent modification, improvement, or obsolescence. Examples: consumer electronics, smartphones, semiconductors, and certain software-intensive devices.

- **Long-Cycle Technical Goods**: Technical goods characterized by relatively long technological development and replacement cycles. Their underlying technical architectures, engineering principles, and production systems tend to remain relevant over extended periods, even as incremental improvements occur. Examples: aircraft, industrial machinery, power-generation equipment, ships, and large infrastructure systems.

## References

- Produceologia `docs/Catalog/Product.md` and `docs/Catalog/Good/Agriculture/`
- Produceologia `docs/Firm/Toolkit/Product/` (MVP, lifecycle, strategy)
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md)
- [Economic Activity](/view.html?p=notes/social/dynamic/economic-activity.md)
- [Market](/view.html?p=notes/social/coordinator/market/market.md)
- [Harmonized System — World Customs Organization](https://www.wcoomd.org/en/topics/nomenclature/overview.aspx)
