---
tags: [note, social, market, market-instance, technology-transfer, coordination]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Technology Transfer Market belongs to the `Market` social element type, at its instance level** — it is not a new type and it does not re-declare the schema. [Market](/view.html?p=notes/social/coordinator/market/market.md) owns the arena, the units, the coordinators and the segments; this note is one arena in which those parts are realized. Its layer is **Multi** (contracts, capital goods and the people who carry the capability on the ontic side; rights, recognition and price on the synontic side) and its facet is economic.

  Readable secondarily as a `Social Compound` (the market as the ensemble of licence relations, service contracts and investment ties that make it up); that reading is prose here, not a second tree.

  ### What is this social instance?

  > A technology transfer market is a market whose product is technology, and whose peculiarity is that the product is a right, a capability, or the access through which a capability is built — not an object that can be inspected before it is bought. The product fixes the identity; the channel — licence, service, capital good, investment — only locates it.

  ### How does the instance level decompose?

  > Boundary: one market-as-coordinator, decomposed at shallow depth — root plus the parties, the contract, the assets and the channels.
  >
  > Stopping rule: a row is terminal when it names a coordinator, a claim-object, a channel, or a rule.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | Market `(→ Part)` Technology Transfer Market | Recognition-constituted arena in which technology rights, capabilities and access change hands. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` `Interaction Unit` | Grouping: the sides of the exchange. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` `Interaction Unit` `(→ Kind)` Technology Holder | Seller: multinational firm, research institute, university, engineering company or inventor holding the technology. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` `Interaction Unit` `(→ Kind)` Technology Buyer | Firm, state agency, university or joint-venture partner acquiring it. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` `Interaction Unit` `(→ Kind)` Technology Intermediary | Broker, licensing agent, transfer office or development agency matching the two sides. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Synontic Element | Grouping: recognition-constituted coordinators. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Synontic Element `(→ Part)` Exchange Contract | Coordinator recognizing the agreed terms of the transfer. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Synontic Element `(→ Part)` Exchange Contract `(→ Kind)` Licence | Right granted over a patent, design, software or trademark, with field-of-use limits and royalties. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Price / Asset | Grouping: the traded claim-object and its scalars. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Price / Asset `(→ Part)` Know-how | Uncodified capability that travels only with the people who hold it, if it travels at all. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Price / Asset `(→ Part)` Royalty | Scalar paid as a negotiated share of the future the technology is expected to produce. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Market Segment | Grouping: channels through which the product moves. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Market Segment `(→ Kind)` Licensing Channel | Patents, designs, software rights and trademarks exchanged as rights. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Market Segment `(→ Kind)` Technical-Service Channel | Training, engineering support, process documentation and certification. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Market Segment `(→ Kind)` Capital-Goods Channel | Machines, instruments, components and turnkey plants carrying the technology. |
  | Market `(→ Part)` Technology Transfer Market `(→ Part)` Market Segment `(→ Kind)` Investment Channel | FDI, joint ventures and cross-licensing that bundle technology with capital, management and access. |
END
---

# Technology Transfer Market

> The **technology transfer market** is the arena in which technology changes hands: not one market, but a family of exchanges in licences, know-how, technical services, capital goods, foreign investment and joint ventures. What is traded is rarely a finished object; it is a right, a capability, or the access through which a capability can be built.

> The market is difficult because the thing sold is often unknown until it is used. A patent can be read, but the know-how that makes it work cannot be fully disclosed without losing its value. That information paradox, plus the tacit component and the buyer's absorptive capacity, is what makes technology transfer a market with intermediaries, contracts and failures rather than a price-taking exchange.

## Formulation

(TBD)

## What is traded

| Channel | What moves | Typical payment | Characteristic failure |
| --- | --- | --- | --- |
| **Licensing** | Patents, designs, software rights, trademarks | Lump sum, royalties, cross-licence | The licensee obtains the right but not the capability |
| **Know-how and technical services** | Training, engineering support, process documentation | Fees, service contracts, milestone payments | The knowledge stays with the seller's engineers |
| **Capital goods** | Machines, instruments, components, turnkey plants | Equipment price, maintenance contract | The equipment arrives without the process capability |
| **FDI and joint ventures** | Capital plus technology, management and access | Equity, dividends, transfer pricing | The local partner remains dependent on the foreign parent |
| **Cross-licensing** | Mutual access to patent portfolios | Royalty nets, field-of-use limits | Strategic withholding in the fields that matter |
| **Technology-embedded services** | Design, testing, certification, consulting | Contracts, subscriptions | The buyer purchases outputs without building the function |

## Participants and payments

The sellers are technology holders: multinational firms, research institutes, universities, engineering companies and individual inventors. The buyers are firms, state agencies, universities and joint-venture partners. Intermediaries — technology brokers, licensing agents, technology-transfer offices and development agencies — exist because the two sides rarely know how to find and evaluate each other.

Payment follows the same variety. A licence may be paid as a lump sum, a running royalty, a cross-licence, a technical fee, an equity stake, a joint-venture share, or a package in which the technology is bundled with capital, management and market access. The price is often not a price at all: it is a negotiated share of an uncertain future.

## Why it is not a frictionless market

- **The information paradox.** The buyer cannot value the technology without knowing it; the seller cannot disclose it without giving it away. Patents and contracts only partly solve the problem.
- **Measurement.** Technology payments are difficult to define and compare across firms and countries; transfer pricing, bundled services and intra-firm flows make the recorded price a poor guide to the underlying transaction.
- **Tacit knowledge.** The codified part travels; the competence to operate, maintain and adapt it often does not. Absorption is a condition of the exchange, not a consequence of it.
- **Appropriability and enforcement.** The seller must protect the technology after disclosure; the buyer must protect the value of the capability after the contract ends. Weak enforcement changes which technologies are offered at all.
- **Asymmetric capabilities.** A buyer with no absorptive capacity cannot use what it buys; a seller with no local presence cannot support what it sells. The market clears only where the complementary capabilities exist.

## Evidence

**Madeuf (1984)** is the reference for the definition and measurement problem: international technology transfers and international technology payments are not the same object, and the statistics depend on what is counted as a transfer.

**Link and Scott (2002)** examine observed licensing agreements and argue that licensing is a broader channel of technology flow than the patent-licence transaction alone; the agreement is a window into a wider relation.

**Dohse, Goel and Nelson (2019)** ask what induces firms to license foreign technologies, using international survey evidence. The answer is not a single price: firm capabilities, market access and the expected cost of absorption all matter.

**Rigo (2021)** connects the market to global value chains: in developing countries, technology transfer is increasingly embedded in the production relationships of the chain rather than in a standalone licence.

**Martínez-Zarzoso and Chelala (2021)** and **Jinji, Sawada, Zhang and Haruna (2024)** place the market inside trade agreements. Deep agreements change the conditions under which cross-border licensing happens; the gravity model shows that distance, institutions and agreement depth shape the flow.

**Goel and Nelson (2023)** ask whether Aid for Trade affects technology licensing in recipient countries, extending the market question to the aid-and-trade policy layer.

## See also

- [Market](/view.html?p=notes/social/coordinator/market/market.md) — the type this note instantiates
- [Market Instance](/view.html?p=notes/social/coordinator/market/instance/market-instance.md) — the instance catalogue
- [Technological Transfer](/view.html?p=notes/social/collective/governance/domain/research/technological-transfer.md)
- [Technology Acquisition](/view.html?p=notes/social/collective/governance/domain/research/technology-acquisition.md)
- [Absorptive Capacity](/view.html?p=notes/social/collective/governance/domain/production/absorptive-capacity.md)
- [Technical Element Acquisition](/glossarium/?t=technical-element-acquisition)
- [Technical Element Adoption](/glossarium/?t=technical-element-adoption)
- [Technical Element Assimilation](/glossarium/?t=technical-element-assimilation)
- [National Innovation System](/glossarium/?t=national-innovation-system)

## Further reading

- [Cooper (1994) — Technology and Innovation in the International Economy](/view.html?p=documents/books/cooper-1994-technology-innovation-international-economy.md)
- [Lall & Urata (2003) — Competitiveness, FDI and Technological Activity in East Asia](/view.html?p=documents/books/lall-urata-2003-competitiveness-fdi-technological-activity-east-asia.md)
- [The Limits of Nuclear Technology Transfer w/ Michael Seely](https://www.youtube.com/watch?v=8KimzaH8jtA) — Decouple Media; a hard case for the market’s limits.

## References

- Madeuf, B. (1984). International technology transfers and international technology payments: Definitions, measurement and firms' behaviour. *Research Policy*, 13(3), 125–140. https://doi.org/10.1016/0048-7333(84)90021-0
- Link, A. N., & Scott, J. T. (2002). Explaining observed licensing agreements: Toward a broader understanding of technology flows. *Economics of Innovation and New Technology*, 11(3), 211–231. https://doi.org/10.1080/10438590210905
- Dohse, D., Goel, R. K., & Nelson, M. A. (2019). What induces firms to license foreign technologies? International survey evidence. *Managerial and Decision Economics*, 40(7), 799–814. https://doi.org/10.1002/mde.3044
- Rigo, D. (2021). Global value chains and technology transfer: New evidence from developing countries. *Review of World Economics*, 157, 271–294. https://doi.org/10.1007/s10290-020-00398-8
- Martínez-Zarzoso, I., & Chelala, S. (2021). Trade agreements and international technology transfer. *Review of World Economics*, 157, 631–665. https://doi.org/10.1007/s10290-021-00420-7
- Jinji, N., Sawada, Y., Zhang, X., & Haruna, S. (2024). Gravity for cross-border licensing and the impact of deep trade agreements: Theory and evidence. *Canadian Journal of Economics*, 57(3), 836–869. https://doi.org/10.1111/caje.12731
- Goel, R. K., & Nelson, M. A. (2023). Do Aid for Trade flows affect technology licensing in recipient countries? *Journal of Risk and Financial Management*, 16(12), 513. https://doi.org/10.3390/jrfm16120513
