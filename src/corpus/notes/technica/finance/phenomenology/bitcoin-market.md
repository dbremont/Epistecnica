---
tags: [note, finance, quantitative-finance, market, bitcoin, ontic]
---

# Bitcoin Market

> The **Bitcoin market** is the 24/7, venue-fragmented market in which bitcoin — a bearer asset with no issuer and no cash flows — is priced, traded, levered and settled. It has no single exchange, no consolidated tape and no closing auction; its settlement layer is a public ledger, and its supply schedule is fixed by protocol rather than by a central bank.

> Read ontically, it is a **complex system**: a substrate (the ledger, the network, the energy and the machines), a set of agents, a matching mechanism, an event stream, and the processes that generate price, liquidity and settlement. The institutions around it — exchanges, custodians, regulators — are synontic elements and are named here, not grown: their decomposition belongs to the social grammar.

> This note gives the market's ontic decomposition, then reads the seven phenomena that organise it — price formation, liquidity, structure, flows, leverage, expectations, external dependencies — and the four readings a finance note owes: observation, modelling, relational observation and philosophy.

## Ontic Decomposition

> Boundary: this table decomposes one segment — the bitcoin market as ontic reality — into its substrate, parts, agents, mechanisms, event streams, processes, states, trajectories, phenomena, properties, constraints, environment, space and time. The exchanges, custodians and regulators are named as the synontic frame; they are not grown here, and neither is the monetary theory of bitcoin.
>
> Stopping rule: a row is terminal when it names a material particular, a mechanism, an event stream, a process, a state, a trajectory, a phenomenon, a property, a constraint or an agent — or when the available evidence does not justify further decomposition.
>
> Levels: every instance carries its level of organization — **micro** (an event, a machine, an agent), **meso** (a venue, a process, a state), **macro** (the market as a system, the price phenomenon).
>
> Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
>
> Limitations the segment exhibits: Complexity, Nonlinearity, Uncertainty, Chaos, Emergence, Scale, Partial Observability, Non-Repeatability, Measurement Disturbance, Many-Body coupling.

| Instance Tree Path | Description |
| --- | --- |
| `Ontic Element` | Reality parsed as ontic elements; the root of the decomposition. |
| `Ontic Element` `(→ Kind)` `Substantive` | The market is a bounded, persistent existent. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` | The market as a bounded set of interacting components with relations, inputs, outputs and feedback. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` | The market's collective behaviour resists component-level reduction. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market | The 24/7 market in a bearer asset with no cash flows and a protocol-fixed supply. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` | The material particulars the system runs on. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Instance)` Exchange Server Fleet | The matching engines, data centres and network links of the venues. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Instance)` Mining Fleet | The ASIC machines that produce blocks and issue new supply. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Instance)` Bitcoin Node Network | The nodes that validate, relay and store the ledger. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Part)` `Building Block` | Compositional units of the market's material parts. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Part)` `Building Block` `(→ Has)` `Substance / Matter` | The stuff the blocks are made of: silicon, copper, optical fibre and electrical energy. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Part)` `Building Block` `(→ Has)` `Substance / Matter` `(→ Instance)` Silicon | The semiconductor the machines are built on. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Part)` `Building Block` `(→ Has)` `Substance / Matter` `(→ Instance)` Electrical Energy | The power the mining fleet and the servers consume. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Natural Object` `(→ Part)` `Building Block` `(→ Has)` `Substance / Matter` `(→ Instance)` Optical Fibre | The links that carry orders and data between venues. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Substrate` | The bearer on which the market's record and its operation depend. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Substrate` `(→ Instance)` Blockchain Ledger | The append-only, publicly replicated record of ownership and transfers. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Substrate` `(→ Instance)` Energy Grid | The electrical supply the mining fleet consumes. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Component)` `Mechanism` | The structures that generate or regulate the market's processes. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Component)` `Mechanism` `(→ Instance)` Order Matching Mechanism | The venue rule that pairs orders and allocates fills. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Component)` `Mechanism` `(→ Instance)` Consensus Mechanism | Proof of work: the rule that orders blocks and issues supply. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Component)` `Mechanism` `(→ Instance)` Funding Mechanism | The perpetual-swap payment that ties the derivative price to the spot. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Component)` `Mechanism` `(→ Instance)` Liquidation Mechanism | The margin rule that closes positions when collateral is exhausted. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` | The processes that occur in the market. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process | The process through which quotes and trades produce the next price. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Order Matching Process | The continuous double auction each venue runs. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Block Production Process | The mining competition that extends the ledger. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Settlement Process | The confirmation and transfer of ownership on the ledger. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Liquidation Process | The forced unwinding of levered positions as collateral falls. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Arbitrage Process | The cross-venue trade that transfers price differences into flows. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `Event` | Grouping: the discrete changes price formation produces. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `Event` `(→ Instance)` Trade Print | A completed trade at a venue: price, size, side and time. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `Event` `(→ Instance)` Quote Update | A change in the best bid or ask at a venue. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `State` | Grouping: the states the process passes through. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `State` `(→ Instance)` Market Price | The consolidated price at a moment: index, last trade or mid. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Generation)` `State` `(→ Instance)` Order Book State | The quantities resting at each price level on each side. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Predication)` `Phenomenon` | Grouping: the patterns predicated over the price trajectory. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Predication)` `Phenomenon` `(→ Instance)` Volatility Clustering | Large moves follow large moves; the variance is serially dependent. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Predication)` `Phenomenon` `(→ Instance)` Fat Tails | The return distribution has more extreme values than a normal law allows. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Occurrence)` `Process` `(→ Instance)` Price Formation Process `(→ Predication)` `Phenomenon` `(→ Instance)` Reflexive Trend | Persistent moves that feed on the positioning they attract. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` | The market as a stream of recorded events. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` Exchange Tape | The per-venue stream of trades and quotes. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` Exchange Tape `(→ Part)` `Event` | The events populating the tape. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` Exchange Tape `(→ Part)` `Event` `(→ Instance)` Tape Trade Event | A trade as recorded on the venue's tape. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` Exchange Tape `(→ Part)` `Event` `(→ Instance)` Tape Quote Event | A best-bid or best-ask change on the tape. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` Exchange Tape `(→ Part)` `Event` `(→ Instance)` Tape Halt Event | A trading halt or auction transition on the venue. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Event Stream` `(→ Instance)` On-Chain Event Stream | Transfers, block rewards and fees recorded on the ledger. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Mixture Event Stream` | The observed aggregate stream, arising from several generating processes. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Mixture Event Stream` `(→ Instance)` Consolidated Market Tape | The union of venue streams, mixed with informed and noise flow. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Mixture Event Stream` `(→ Part)` `Event Stream` | The component streams of the mixture. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Mixture Event Stream` `(→ Part)` `Event Stream` `(→ Instance)` Informed Flow Stream | The trades of participants who act on information. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Mixture Event Stream` `(→ Part)` `Event Stream` `(→ Instance)` Noise Flow Stream | The trades of participants who trade for liquidity or sentiment. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` | The entities that act in the market. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Instance)` Miner | Produces blocks and sells the issuance to fund operations. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Instance)` Market Maker | Quotes both sides and carries inventory. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Instance)` Holder | Holds the asset across the horizon the thesis allows. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Instance)` Levered Trader | Acts on margin and is exposed to the liquidation mechanism. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Has)` `Intention` | The commitments agents hold through their action. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Has)` `Intention` `(→ Instance)` Profit Intention | Capture a return from the price path. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Has)` `Intention` `(→ Instance)` Accumulation Intention | Acquire and hold the asset as a monetary position. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Agent` `(→ Has)` `Intention` `(→ Instance)` Hedging Intention | Offset an exposure rather than take a directional one. (micro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` | The features the market instantiates. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` `(→ Instance)` Depth | The quantity available at and near the best prices. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` `(→ Instance)` Realized Volatility | The dispersion of returns over a stated window. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` `(→ Kind)` `Interaction-Derived Quantity` | Quantities defined over the joint state of two or more variables. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` `(→ Kind)` `Interaction-Derived Quantity` `(→ Instance)` Funding Rate | The leverage price: the payment perps pay to stay anchored to spot. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Property` `(→ Kind)` `Interaction-Derived Quantity` `(→ Instance)` Open Interest | The outstanding derivative exposure. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Constraint` | The bounds the market's operation answers to. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Constraint` `(→ Kind)` `Natural Constraint` | Bounds imposed by material and by protocol. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Constraint` `(→ Kind)` `Natural Constraint` `(→ Instance)` Block Space Limit | The block size and weight cap that bounds transaction throughput. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Constraint` `(→ Kind)` `Natural Constraint` `(→ Instance)` Energy Constraint | The power and cooling the mining fleet can secure. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Environment` | The external conditions that affect the market without being part of it. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Environment` `(→ Instance)` Monetary Environment | Policy rates, real yields and global liquidity. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Environment` `(→ Instance)` Risk-Asset Environment | Equity, credit and volatility conditions that set the beta. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Time` | The temporal framework the market runs on. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Time` `(→ Instance)` Block Time | The expected ten-minute interval between blocks. (meso) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Time` `(→ Instance)` Continuous Session | The 24/7 calendar with no close and no auction. (macro) |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Space` | The positional framework the market occupies. |
| `Ontic Element` `(→ Kind)` `Substantive` `(→ Kind)` `Natural System` `(→ Kind)` `Complex System` `(→ Instance)` Bitcoin Market `(→ Part)` `Space` `(→ Instance)` Venue Jurisdiction | The legal and physical location of each venue and its servers. (macro) |

## QA

### Is the Bitcoin Market an autonomous financial system, or a subsystem of the broader global financial system?

> Is the Bitcoin Market an autonomous financial system, or is it a subsystem of the broader global financial system whose dynamics are substantially determined by external monetary and financial conditions?

> The two readings answer different questions, and the market is both — at different layers.

| Layer | Reading | What settles it |
| --- | --- | --- |
| **Constitution** | **Autonomous.** Issuance, settlement finality and the rule set are internal to the protocol: no issuer, no central bank, no settlement counterparty, a fixed supply schedule. | The consensus rules and the ledger. |
| **Operation** | **Dependent.** Fiat rails, banking, stablecoins, custodians, venues and the regulatory perimeter are external; the market cannot clear fiat without the banking system. | The cash leg and the access layer. |
| **Dynamics** | **Subsystem.** Since 2020 the price is substantially co-determined by global liquidity, real rates, the dollar and risk-asset beta; the correlation is empirical, not constitutive. | The measured relation to the monetary environment. |

> **Verdict.** It is an **autonomous settlement and issuance system** and a **subsystem as a priced market**. The distinction is a matter of layers, not of either/or, and the balance is regime-dependent: deeper institutional ownership raises the beta to the external environment, while a monetary regime that treats it as a reserve asset would lower it.

### Epistemic Decomposition

> The ontic decomposition says what the market **is**; this one says how it is **reached**. It follows the epistemic grammar's decomposition of a practice and is weighted toward `Epistemic Access`, because this market's access regime is the unusual part: there is no consolidated tape and no closing record, but there is a public ledger.
>
> Boundary: the segment is the Bitcoin market and the practice is the inquiry that establishes knowledge of it. The market's ontic constitution is not grown here (see the section above), and the institutional frame — venues, custodians, regulators — is named as the access interface, not decomposed.
>
> Stopping rule: a row is terminal when it names an interface, an encoding, a record, an observable, an agent, a lens or an evaluation. No branch is grown into the technica or naturalis grammars.
>
> Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

| Instance Tree Path | Description |
| --- | --- |
| `Epistemic Element` | The root: inquiry parsed as epistemic elements. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` | Grouping: the coherent ensemble of elements that carry the inquiry. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` | Grouping: the practice the ensemble is organized as. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry | The organized inquiry that establishes knowledge of the Bitcoin market: its observers, its data, its lenses and its checks. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Addresses) `Segment of Reality` | Grouping: the cut the inquiry works on. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Addresses) `Segment of Reality` (→ Instance) Bitcoin Market | The segment itself: the 24/7, venue-fragmented market settled on a public ledger. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` | Grouping: the features of the segment the inquiry can register. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Price | The traded price at a venue, and the index price built from a basket of venues. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Volume | The quantity traded in a period, by venue and by instrument. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Spread and Depth | The quoted bid–ask difference and the quantity resting at and near the best prices. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Funding Rate | The periodic payment that ties the perpetual swap to spot. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Open Interest | The outstanding derivative exposure. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) On-Chain Transfer | The movement of the asset on the ledger, with its inputs, outputs and fees. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Exchange Reserve | The balance held at a venue, as reported by the venue or inferred from addresses. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) Block Production | The issuance and the fee market the miners produce. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Observable` (→ Instance) ETF Flow | The creations and redemptions of the regulated funds, and the holdings they report. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` | Grouping: the access regime through which the market is registered — assembled from venues, plus the one public record. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` | Grouping: the boundary mechanisms coupling the market to registration. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Exchange Trade Feed | The venue's own trade stream; there is no consolidated tape, so the set of venues is the observation. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Exchange Depth Feed | The venue's order-by-order book, its depth and its cancellations. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Ledger Node Interface | The node RPC and the block explorer: the consolidated, public record of transfers and issuance. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Mempool Interface | The pending transactions: the flow that has not yet been confirmed. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Derivatives Venue Interface | The perp and futures venues: funding, open interest, basis and the liquidation record. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) ETF Issuer Reporting | The daily creation and redemption record and the holdings the fund discloses. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Stablecoin Issuance Interface | The issuance and redemption of the dollar tokens that fund the market. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Index Provider Interface | The reference rate and index construction used for settlement. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Interface` (→ Instance) Social and News Interface | The narrative and sentiment claims about the market, which register interpretation rather than the market. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` | Grouping: the formats in which the registered observations are carried. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Trade Record | Price, size, side, venue and time of one execution. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Quote Record | The best bid and ask with size, as of a time and a venue. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Block Record | Height, timestamp, reward, fees and the transactions the block confirms. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Transaction Record | The UTXO inputs and outputs, their values and their addresses. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Funding Record | The funding rate and the interval it was paid over. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Open-Interest Record | The outstanding contracts at a venue, at a time. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) ETF Flow Record | The net creation or redemption of a fund on a day. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Encoding` (→ Instance) Address-Cluster Record | The heuristic grouping of addresses into a holder or an entity. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` | Grouping: the registered representations the inquiry keeps. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Tape Archive | The stored per-venue trade and quote history. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Ledger Archive | The full chain and the block explorer's index. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Funding and Open-Interest History | The derivative state over time, by venue. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) ETF Flow History | The fund flows over time. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Stablecoin Supply Series | The outstanding dollar-token supply over time. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Tape Archive (→ Represents) `Observable` | Grouping: the observable the tape stands for. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Tape Archive (→ Represents) `Observable` (→ Instance) Price | The tape represents the traded price; the index and the return are derived from it. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Ledger Archive (→ Represents) `Observable` | Grouping: the observable the ledger stands for. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Access` (→ Has) `Observation Record` (→ Instance) Ledger Archive (→ Represents) `Observable` (→ Instance) On-Chain Transfer | The ledger represents the transfer and the ownership it settles. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Representation` | Grouping: the notations the inquiry reads and writes. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Representation` (→ Has) `Representational System` | Grouping: the sign systems the inquiry works in. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Representation` (→ Has) `Representational System` (→ Instance) Return Series | Returns as the notation of price change, scale-free across venues and instruments. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Representation` (→ Has) `Representational System` (→ Instance) Funding Series | The funding rate as the notation of the leverage price. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Representation` (→ Has) `Representational System` (→ Instance) On-Chain Metric Set | Cost-basis and flow metrics — realised cap, MVRV, dormancy — as notations of the holder base. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Framework` | Grouping: the lens systems the inquiry reasons with. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Framework` (→ Instance) Monetary Lens | Read the market as money: issuance, demand and the debasement thesis. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Framework` (→ Instance) On-Chain Lens | Read the market through the ledger: holders, flows and settlement. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Framework` (→ Instance) Microstructure Lens | Read the market through the book, the venues and the derivatives. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` | Grouping: the agents and roles that carry the inquiry. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` | Grouping: the entities that inquire. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` (→ Instance) Trader | Reads the book and the flows to act on a price. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` (→ Instance) Miner | Reads the fee market and the ledger to decide where to point the machines. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` (→ Instance) On-Chain Analyst | Reads the ledger and the address clusters to infer holders and flows. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` (→ Instance) Stablecoin Issuer | Reads the dollar demand through the issuance it controls. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Agency` (→ Has) `Epistemic Agent` (→ Instance) Regulator | Reads the market through the disclosures and the surveillance record. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Evaluation` | Grouping: how the inquiry judges its claims. |
| `Epistemic Element` (→ Kind) `Epistemic Element Set` (→ Kind) `Epistemic Practice` (→ Instance) Bitcoin Market Inquiry (→ Has) `Epistemic Evaluation` (→ Instance) Market-Claim Evaluation | Tests the claim against the out-of-sample record on data the inquiry did not see. |

> The complete access map — every element of the five levels, the nine interfaces that produce them, and the constructions with their veracity — is the [Bitcoin Market Epistemic Atlas](/corpus/notes/technica/finance/phenomenology/bitcoin-market-epistemic-atlas.html).

> The access branch is the load-bearing one, and it is the opposite of the stock market's. There, a regulated consolidated tape exists and the inquiry chooses among feeds; here, the tape must be *assembled* from the venues, so the venue set is itself an epistemic choice and a study that does not state it is not reproducible. The ledger supplies the one consolidated, public record — but it registers transfers, not exchange balances, so the two access layers register two different observables of the same ownership. Index providers, ETF issuers and stablecoin issuers each add a record the tape cannot produce, and each brings its own convention into the observable.

## Price Formation

> Bitcoin has no cash flows, so its price cannot be a discount of anything. It is a **coordination on expectations**, formed in a continuous double auction on each venue and tied across venues only as well as the fiat and stablecoin rails allow.

- **The auction.** Each exchange runs its own book with price–time priority; the last trade is the price, and the mid is a derived quantity. There is no consolidated tape and no closing auction, so "the" price is an index built by a vendor from a basket of venues.
- **The arbitrage.** Cross-venue differences persist exactly where the cash leg is slow or constrained: the Korea premium under capital controls, the stablecoin premium when dollar rails are expensive, the weekend gap between CME futures and offshore spot. Arbitrage is the mechanism that makes the venue prices one market — and its friction is what keeps them several.
- **The flow.** With no fundamental anchor, the marginal buyer sets the price: ETF creations, treasury-company purchases, miner selling, and liquidation-driven flow. The order flow *is* the information.
- **The reference.** Futures and options settle against index prices; the index construction is therefore part of price formation, not a neutral observation of it.

## Market Liquidity

> Liquidity is the capacity to execute without substantial price impact, and in bitcoin it is **venue-local, time-dependent and deceptive**.

- **Depth versus volume.** Headline volume counts wash and incentive-driven trading; depth at the best prices is the quantity that can actually be executed, and it is thin relative to the reported turnover.
- **Fragmentation.** Liquidity is split across dozens of venues with different fee schedules and order types; a market order routes into whichever book the broker or the smart router chooses.
- **Time.** The 24/7 calendar has no close, but it has a rhythm: Asian, European and American hours carry different depth, and weekends are thinner.
- **The mirage.** In stress, market makers widen and withdraw together, so the liquidity that was visible disappears exactly when it is needed; the liquidation engine then consumes what remains, which is why cascades are fast and deep.
- **The cost.** Spread, impact and timing risk are the three components; the trade-off between them is the execution problem, not a property of the asset.

## Market Structure

> The market is a **fragmented set of venues and intermediaries with no single clearer for spot**.

- **Venues.** Centralised exchanges — offshore and regulated — dominate spot; OTC desks serve size; CME lists the regulated futures; Deribit dominates options. Each venue is its own book, its own fee schedule and its own rulebook.
- **The on-chain/off-chain split.** An exchange balance is a claim on the exchange, not a UTXO; self-custody is settlement on the ledger. The market therefore has two settlement layers with different counterparty risk, and the exchange's internal ledger is where most trading actually settles.
- **Intermediaries.** Brokers, prime brokers, custodians and payment processors sit between the trader and the venue; stablecoin issuers sit between the market and the dollar.
- **The supply side.** Miners are structural sellers of new issuance; the halving schedule cuts that flow on a fixed calendar.
- **The perimeter.** Regulation is jurisdictional and uneven, so the market is partly offshore by construction and the regulated segment (ETFs, futures, custodians) is a subset with different plumbing.

## Capital Flows

> The market moves on flows, and the flows have different clocks and different constraints.

- **Retail.** Direct exchange deposits, app flows and P2P; sensitive to sentiment and to local currency conditions.
- **Institutional.** Spot ETFs (from 2024) create and redeem in kind, so authorised participants arbitrage the fund against spot; futures basis trades; corporate treasury purchases; venture and private rounds on a slower clock.
- **Stablecoins.** Issuance is a funding channel: new stablecoin supply is dollar liquidity entering the crypto system, and redemptions withdraw it.
- **Cross-border.** Where capital controls bind, bitcoin trades at a premium and becomes a store-of-value and remittance channel; the flow is driven by the local monetary condition, not by the global price.
- **Exchange netflows and miner flows.** Deposits to exchanges are the visible precursor of selling; miner outflows track operating costs.

## Leverage and Derivatives

> Leverage is where the market's reflexivity is manufactured, and the perpetual swap is its main instrument.

- **Perpetuals.** No expiry, so the contract is anchored to spot by the **funding rate**: longs pay shorts when the perp trades above spot, and the payment is the price of leverage. Funding, open interest and the basis are the three observables of the leverage state.
- **Futures.** CME futures carry a calendar basis; the basis trade is the institutional expression of the same carry.
- **Options.** Deribit's book sets implied volatility and skew, and the dealers' hedging flows feed back into spot.
- **Margin and liquidation.** Positions are closed when collateral is exhausted; the liquidation engine sells into the book, which pushes the price further, which liquidates more positions. The cascade is a positive-feedback process, not an exogenous shock.
- **The worked cases.** May 2021, the LUNA/3AC unwinding of 2022 and the FTX collapse are the same mechanism at different scales: leverage built in the calm, a price move, forced selling, and a liquidity hole.

## Market Expectations

> Valuation is narrative because there is no cash flow to discount: expectations are the only fundamental, and they are reflexive.

- **The narratives.** Digital gold, the debasement hedge, the halving cycle, the adoption curve, the payments network. Each is a thesis about future demand, and each is testable only through the flows it produces.
- **The cycle models.** Stock-to-flow and the halving narratives are the best-known; their failure after 2021 is the clearest evidence that a scarcity model is not a price model.
- **The on-chain metrics.** Realised cap, MVRV and dormancy read the holder base's cost basis; they are relational observations of positioning, not intrinsic values.
- **The sentiment observables.** Funding, skew, the fear-and-greed index and search interest measure the disposition, not the price.
- **The reflexivity.** A rise in price validates the narrative, which attracts flow, which raises the price; the loop runs in both directions, which is why the asset's drawdowns are as violent as its rallies.

## External Dependencies

> The market's dynamics are substantially co-determined by conditions it does not control — the empirical core of the QA above.

- **Monetary policy and real rates.** The discount rate for a zero-cash-flow asset is the opportunity cost of holding it; real yields and policy expectations move it.
- **Global liquidity.** Broad money, central-bank balance sheets and cross-border dollar funding set the risk appetite the market draws on.
- **The dollar.** A stronger dollar tightens global conditions and typically coincides with weaker bitcoin prices.
- **Equity and credit markets.** Since 2020 bitcoin has traded with a positive beta to the Nasdaq and to risk assets, and with a negative relation to credit spreads in stress.
- **Energy.** Mining economics tie the supply side to power prices, and jurisdiction-level energy policy to the cost of production.
- **The regime.** The relations are not stable: the 2020 break raised the equity correlation, and a shift toward institutional ownership changes the beta again.

## Observation

> What is observed is the tape and the ledger — and the ledger is a surface no other financial market has.

- **The tape.** Per-venue trades and quotes, with timestamps and venue identity; there is no consolidated record, so the observation must state its venue set and its index construction.
- **The ledger.** Every transfer, block reward and fee is public: the holder base, the flow and the settlement are observable in a way that equity ownership is not.
- **The derivatives.** Funding, open interest, basis, implied volatility and the liquidation record.
- **The flows.** ETF creations and redemptions, exchange netflows, stablecoin supply, miner outflows.
- **What is derived.** The index price, returns, realised volatility and the on-chain metrics are derived measurements: they inherit the venue and ledger conventions and add their own, and the chain must be recorded — the rule stated in [Observation in finance](/view.html?p=notes/technica/finance/observation/readme.md).

## Modelling

> Models of the market are phenomenological fits, not valuations: with no cash flows there is nothing to discount, so the model describes the price process rather than deriving it.

- **The process.** Fat tails, volatility clustering, jumps and regime switching; the empirical record is the stylised-facts literature, not the Gaussian random walk.
- **The derivatives.** Perpetual pricing through funding and basis; option pricing on the implied surface; liquidation cascades as a jump process with feedback.
- **The on-chain models.** Cost-basis and flow models are relational observations with a mechanism story, and they fail when the holder base changes.
- **The limit.** Many models fit the same price path — observational equivalence — and the identification problem is stated in [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md); a model that fits the path is not thereby the mechanism that produced it.
- **What is not here.** The valuation of a business, the discounting of cash flows and the risk-premium models belong to the asset-pricing shelves; bitcoin has none of those inputs.

## Relational Observation

> Most of what the market "is" is read through relations, and the reading has to be defended as such.

- **The relation set.** Global liquidity, real rates, the dollar, the Nasdaq, gold, credit spreads, stablecoin supply, funding. Each is a candidate indicator of a construct — risk appetite, liquidity, monetary debasement — that has no direct instrument.
- **The levels.** The co-movement is the observation; the association with monetary conditions is the relational inference; the transmission channel is the causal claim; the monetary-asset account is the ontological reading.
- **The caveats.** A common driver (global liquidity) can produce the whole correlation set; the relation is non-stationary (the 2020 regime break); the indicator drifts (index methodology, stablecoin composition); and the relation is reflexive (crowded positioning changes it).
- **The method.** Name the construct, choose indicators with a mechanism story, test across regimes, control for the common driver, record the chain, re-validate — the procedure stated in [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md) and applied in [Relational Observation in finance](/view.html?p=notes/technica/finance/observation/relational-observation.md).

## Philosophy

> The market forces the ontological question: what kind of thing is a bearer asset with no issuer, no cash flow and a public ledger?

- **The ontology of the asset.** It is not a claim on a cash flow (equity), not a promise to pay (credit), and not a commodity with industrial demand: it is a **bearer token on a public ledger**, whose value rests on the expectation that others will accept it. The monetary readings — commodity money, fiat without a state, a coordination device — are rival ontologies, and the market prices the disagreement.
- **The social ontology.** The ledger is a social fact sustained by consensus and by the participants' recognition; the protocol is a rule set, and the market is the collective practice that treats the token as valuable. That is why the synontic layer (institutions, norms, regulation) is load-bearing even though it is not part of the ontic tree.
- **The epistemology.** Price is the only direct observable, and every claim about "intrinsic value" is a relational or narrative inference. The epistemology is therefore the relational one: knowledge through manifestations and relations, under non-stationarity and reflexivity.
- **The normative question.** The market raises the question of monetary sovereignty and of who may exit a currency; the answer is political, and the market is one of its instruments.
- **The limit of the description.** The ontic tree says what the market is made of, not what it is worth; the two questions must not be conflated, and this note keeps them apart.

## References

> The literature the note parses the market with: price formation, liquidity, structure, flows, leverage, expectations, scarcity and anchoring, dependencies.

- Alexander, C., Choi, J., Park, H., & Sohn, S. (2020). BitMEX bitcoin derivatives: Price discovery, informational efficiency, and hedging effectiveness. *Journal of Futures Markets*, *40*(1), 23–43.
- Barbon, A., & Ranaldo, A. (2023). *On the quality of cryptocurrency markets: Centralized versus decentralized exchanges* [Working paper]. SSRN.
- Biais, B., Bisière, C., Bouvard, M., Casamatta, C., & Menkveld, A. J. (2023). Equilibrium bitcoin pricing. *Journal of Finance*, *78*(2), 967–1014.
- Bianchi, D., Babiak, M., & Dickerson, A. (2022). Trading volume and liquidity provision in cryptocurrency markets. *Journal of Banking & Finance*, *142*, Article 106547.
- Bolt, W., & van Oordt, M. R. C. (2020). On the value of virtual currencies. *Journal of Money, Credit and Banking*, *52*(4), 835–862.
- Brauneis, A., Mestel, R., Riordan, R., & Theissen, E. (2021). How to measure the liquidity of cryptocurrency markets? *Journal of Banking & Finance*, *124*, Article 106041.
- Ciaian, P., Rajcaniova, M., & Kancs, d'A. (2016). The economics of BitCoin price formation. *Applied Economics*, *48*(19), 1799–1815.
- Cong, L. W., Li, X., Tang, K., & Yang, Y. (2023). Crypto wash trading. *Management Science*, *69*(11), 6427–6454.
- Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. *Quantitative Finance*, *1*(2), 223–236.
- Corbet, S., Lucey, B., Urquhart, A., & Yarovaya, L. (2019). Cryptocurrencies as a financial asset: A systematic analysis. *International Review of Financial Analysis*, *62*, 182–199.
- Daian, P., Goldfeder, S., Kell, T., Li, Y., Zhao, X., Bentov, I., Breidenbach, L., & Juels, A. (2020). Flash Boys 2.0: Frontrunning in decentralized exchanges, miner extractable value, and consensus instability. In *2020 IEEE Symposium on Security and Privacy (SP)* (pp. 910–927). IEEE.
- Detzel, A., Liu, H., Orden, B. R., Zhou, G., & Zhu, Y. (2021). Learning and predictability via technical analysis: Evidence from bitcoin and stocks with hard-to-value fundamentals. *Financial Management*, *50*(1), 107–137.
- Easley, D., O'Hara, M., & Basu, S. (2019). From mining to markets: The evolution of bitcoin transaction fees. *Journal of Financial Economics*, *134*(1), 91–109.
- Foley, S., Karlsen, J. R., & Putniņš, T. J. (2019). Sex, drugs, and bitcoin: How much illegal activity is financed through cryptocurrencies? *Review of Financial Studies*, *32*(5), 1798–1853.
- Griffin, J. M., & Shams, A. (2020). Is bitcoin really untethered? *Journal of Finance*, *75*(4), 1913–1964.
- Grobys, K., & Sapkota, N. (2019). Cryptocurrencies and momentum. *Economics Letters*, *180*, 6–10.
- Huberman, G., Leshno, J. D., & Moallemi, C. (2021). Monopoly without a monopolist: An economic analysis of the bitcoin payment system. *Review of Economic Studies*, *88*(6), 3011–3040.
- Kristoufek, L. (2015). What are the main drivers of the Bitcoin price? Evidence from wavelet coherence analysis. *PLoS ONE*, *10*(4), e0123923.
- Liu, Y., & Tsyvinski, A. (2021). Risks and returns of cryptocurrency. *Review of Financial Studies*, *34*(6), 2689–2727.
- Liu, Y., Tsyvinski, A., & Wu, X. (2022). Common risk factors in cryptocurrency. *Journal of Finance*, *77*(2), 1133–1177.
- Makarov, I., & Schoar, A. (2020). Trading and arbitrage in cryptocurrency markets. *Journal of Financial Economics*, *135*(2), 293–319.
- Makarov, I., & Schoar, A. (2021). *Blockchain analysis of the Bitcoin market* (NBER Working Paper No. 29396). National Bureau of Economic Research.
- Pagnotta, E. S. (2022). Decentralizing money: Bitcoin prices and blockchain security. *Review of Financial Studies*, *35*(2), 866–907.
- Schilling, L., & Uhlig, H. (2019). Some simple bitcoin economics. *Journal of Monetary Economics*, *106*, 16–26.
- Sockin, M., & Xiong, W. (2023). A model of cryptocurrencies. *Management Science*. Advance online publication.
- Urquhart, A. (2016). The inefficiency of Bitcoin. *Economics Letters*, *148*, 80–82.

### Corpus

- [Bitcoin Market Epistemic Atlas](/corpus/notes/technica/finance/phenomenology/bitcoin-market-epistemic-atlas.html) — the complete map: five levels, nine access interfaces, and the constructions with their veracity.
- [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) — the shelf of market phenomena this note belongs to.
- [Financial Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md) — the market ontology and the documented regularities.
- [Observation](/view.html?p=notes/technica/finance/observation/readme.md) — what is recorded and how it is represented.
- [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md) — the general technique for reading a construct through its relations.
- [Relational Observation in finance](/view.html?p=notes/technica/finance/observation/relational-observation.md) — the finance application.
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — identifiability, observational equivalence and equifinality.
- [Philosophia Naturalis et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-naturalis-et-operis.md) — the ontic grammar this decomposition follows.
- [Bitcoin — Wikipedia](https://en.wikipedia.org/wiki/Bitcoin).
