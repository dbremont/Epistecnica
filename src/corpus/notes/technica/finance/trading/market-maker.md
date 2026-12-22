---
tags: [note, technica, finance, trading, market-microstructure]
---

# Market Maker

> A **market maker** is the participant that continuously quotes a bid and an ask for an instrument, stands ready to buy or sell on both sides, and earns the spread while managing the inventory and adverse selection its quotes attract.

A market maker supplies immediacy: whoever wants to trade now can trade against the posted quote instead of waiting for a counterparty. The role is the participant counterpart of the constitutive technique **market making** in the [Trading](/view.html?p=notes/technica/finance/trading/readme.md) practice.

## How the role works

- **Two-sided quotes** — the market maker posts a bid price and an ask price for a stated size. The ask exceeds the bid by the spread.
- **Spread capture** — if a buy order and a sell order arrive at the quotes in roughly equal volume, the market maker earns the spread on the round turn before costs.
- **Inventory management** — fills are rarely balanced. The market maker accumulates a position and must skew quotes, hedge, or unwind to keep inventory, capital use and risk inside limits.
- **Adverse selection** — resting quotes are filled first when the counterparty has better information or faster reaction. The market maker loses on informed flow and earns on uninformed flow; the spread is compensation for that expected loss.
- **Queue and latency** — in a limit order book, the market maker is one more liquidity provider competing on price and time priority. Electronic market making makes speed, order-book position and cancel/replace rates part of the edge.

## Forms

| Form | Setting | Character |
| --- | --- | --- |
| **Designated market maker** | Exchange, often specialist obligations | Contracted to quote continuous two-sided prices and maintain an orderly market in assigned securities |
| **Electronic / algorithmic market maker** | Equities, futures, options, FX, crypto | Automated quoting, inventory skewing and hedging at high speed; competes on latency and technology |
| **Dealer market maker** | OTC bonds, FX, commodities, derivatives | Quotes prices to clients and manages a principal position; revenue includes spread and client flow |
| **Crypto automated market maker (AMM)** | On-chain pools | Liquidity supplied to a deterministic pricing formula; the provider earns fees but bears impermanent loss |
| **Venue liquidity programme** | Exchange or broker-run scheme | Rebates, obligations and flow incentives that reward resting liquidity or penalise taking it |

## Boundaries

- **Market maker vs trader** — a trader decides a position and works an order; a market maker quotes both sides continuously and treats the spread and inventory as the business. Many desks do both, but the roles are distinct.
- **Market maker vs investor** — the investor holds a claim on future cash flows; the market maker holds an inventory for seconds to days and seeks to be flat.
- **Market maker vs exchange** — the venue supplies the rules, the matching engine and the data; the market maker is a participant that trades on it. An exchange can run a market-making service or a liquidity programme without being the market maker.
- **Market making vs manipulation** — genuine market making quotes both sides and manages risk; wash trading, spoofing and layering misuse orders to mislead rather than provide liquidity and are prohibited.

## Risks and failure modes

- **Inventory risk** — the market moves against an unbalanced book; the loss can exceed the spread earned.
- **Adverse selection** — informed or latency-advantaged counterparties pick off stale quotes.
- **Liquidity and funding risk** — margin calls, settlement obligations and stressed venues force the maker to reduce quoting precisely when liquidity is most needed.
- **Latency and technology risk** — a slow feed, runaway algorithm or misconfiguration can quote wrong prices across the book.
- **Regulatory and conduct risk** — market-making obligations, best-execution rules, market-abuse regimes and circuit-breaker design constrain how quotes may be placed and withdrawn.

## QA

### How does a market maker make money if the spread is small?

> By turning the spread over a large volume, keeping inventory close to flat, and losing less to informed flow than it earns from uninformed flow. The edge is not the quoted spread alone: it is the combination of spread, turnover, hedging cost and the maker's ability to avoid being picked off. Competition compresses the spread until the marginal maker earns only the compensation for the risk and service it provides.

### Why is market making risky?

> Because the market maker buys when others want to sell and sells when others want to buy, so its inventory is exactly the position the rest of the market wants to avoid. Spread income is steady and small; inventory losses are lumpy and can arrive in a stress event faster than quotes can be withdrawn.

## References

- [Trading](/view.html?p=notes/technica/finance/trading/readme.md) — the execution practice that carries market making as a constitutive technique.
- [Technique catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — the shared technique shelf.
- [Alpha Sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md) — liquidity provision as a source of return and its erosion.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — market making among the systematic strategy families.
- [Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md) — the phenomenon the quotes sit in.
- [Risk](/view.html?p=notes/technica/finance/risk/readme.md) — inventory, liquidity and market risks.
- [Trader Catalogue](/view.html?p=notes/technica/finance/trading/trader-catalogue.md) — market-making practitioners and their cautionary cases.
- Kyle, A. S. (1985). Continuous auctions and insider trading. *Econometrica*, 53(6), 1315–1335.
- Glosten, L. R., & Milgrom, P. R. (1985). Bid, ask and transaction prices in a specialist market with heterogeneously informed traders. *Journal of Financial Economics*, 14(1), 71–100.
- O'Hara, M. (1995). *Market Microstructure Theory*. Blackwell.
- https://en.wikipedia.org/wiki/Market_maker
