---
tags: [note, technica, finance, firm, trading, technical-practice]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Trading belongs to the `Technical Practice` technical element type — a repeatable, organized pattern of technical work integrating activities, techniques, principles, standards, and tools.**

  ```text
  Technical Element
  └── Technical Practice
      └── Trading
  ```

  It is a practice because it is the standing organization of the work — the tasks, the technique chains, the interfaces, the standards and the agents — not one of its runs: a trading session is the situated bundle of acts, and this note is the practice those sessions carry out. It is not a `General Technique`: an execution algorithm is a technique inside it, and the practice is what selects, sequences and controls the algorithms. It is not a `Technical Task`: placing an order is one task of the practice, not the practice.

  Boundaries: **investment** decides the position and the horizon; trading executes and exits it. **Market making** is a *constitutive technique* of this practice when a desk runs it and a service of the venue when an exchange hires it; the practice is the same, the commercial form differs. **Modelling** prices the asset; trading acts on the price. **Risk** measures and transfers exposure; trading controls its own exposure inside limits the risk shelf sets. **Market microstructure** is the structure the practice works in — it is read on the [phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) shelf, not here.

  Verbs: a FIX session, an OMS or an execution algorithm *implements* the order interface and the technique it carries; a fill *realizes* the execution; the practice *produces* the order flow, the positions and the execution record.

  ### Is the type of this `technical element instance` ambiguous?

  Yes, in a bounded way. The root reading is `Technical Practice`. The same object is `readable as` a **`Technical Activity`** when the unit is one session — the doings performed together in a day, toward a joint result; as a **`Technical Element Set`** when the unit is the desk's toolkit — OMS, EMS, algorithms, market data, risk engine — which is an ensemble, not a practice; and as a **`Technical Domain`** when the unit is the field of trading as a body of knowledge and technique. These are readings of the same word at different grains, not rival definitions of the practice.

  It is not ambiguous with **investment**: the two share instruments and venues, and the distinction is the horizon and the object of the thesis. It is not ambiguous with **market making** either, which is a technique the practice can carry rather than a second practice.

  ### What is this technical instance?

  > A decided position, a venue, an instrument, a quantity and a price limit. The practice takes the decision as given and answers the operational question: how to turn it into fills, at what speed, at what cost, with what risk exposure in between, and how to know afterwards whether it was done well.

  > Its segment is the market's executable reality: the order book, the venues, the participants on the other side, the session calendar and the settlement cycle. Its inputs are the position decision, the market data and the capital; its outputs are the fills, the position, the execution record and the transaction-cost report; its warrant is that the realized cost and risk match what the practice promised and the standards require.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: this table decomposes one practice instance — trading as organized technical work — into its purposes, problems, the market model it works in, constraints, resources, requirements, standards, principles, frameworks, strategies, the task chain and its techniques and acts, the interfaces through which intent is encoded, the agents and institutions that carry it, its evaluations and feedback, hazards, risks, failures, mechanisms, capabilities, dependencies, trade-offs, evolution and lifecycle. The order book and the price process are modelled here only as far as the practice acts on them; the market as a phenomenon belongs to [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md).
  >
  > Stopping rule: a row is terminal when it names a concrete task, technique, act, interface, agent, institution, standard, evaluation, record, risk, failure or stage of the lifecycle. No branch is grown into the social, epistemic or naturalis grammars.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path in this table is unique.
  >
  > Verbs: an OMS, an EMS or a FIX session *implements* the interface it carries; a fill *realizes* the execution; the practice *produces* the order flow and the execution record.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Practice` → Trading | The technical practice that turns a position decision into orders, fills, positions and settled trades at an acceptable cost. |
  | `Technical Practice` → Trading → `Technical Purpose` | Grouping: the purposes the practice is constituted to serve. |
  | `Technical Practice` → Trading → `Technical Purpose` → Execute a Position | Turn a decided position into fills at a cost and a speed the decision can tolerate. |
  | `Technical Practice` → Trading → `Technical Purpose` → Capture Short-Horizon Movement | Realize a return from a price move whose expected life is shorter than the investment horizon. |
  | `Technical Practice` → Trading → `Technical Purpose` → Provide Liquidity | Quote both sides of the book and earn the spread while managing the inventory the quotes accumulate. |
  | `Technical Practice` → Trading → `Technical Purpose` → Transfer Risk | Move an exposure to another party at a price, by closing, hedging or unwinding it. |
  | `Technical Practice` → Trading → `Technical Purpose` → Discover Price | Contribute quotes and trades from which the venue derives a price. |
  | `Technical Practice` → Trading → `Technical Problem` | Grouping: the discrepancies between the current state and the desired state that call for the practice. |
  | `Technical Practice` → Trading → `Technical Problem` → Execution Shortfall Problem | The realized price differs from the decision price, and the difference is not attributable to the market's move alone. |
  | `Technical Practice` → Trading → `Technical Problem` → Adverse Selection Problem | The order fills precisely when the other side knows more, so the average fill is worse than the quoted price. |
  | `Technical Practice` → Trading → `Technical Problem` → Liquidity Shortage Problem | The desired size cannot be traded at or near the quoted price within the decision's horizon. |
  | `Technical Practice` → Trading → `Technical Problem` → Market Impact Problem | The order's own presence moves the price against it. |
  | `Technical Practice` → Trading → `Technical Problem` → Timing Problem | The entry or exit is placed at the wrong moment within the horizon the thesis allows. |
  | `Technical Practice` → Trading → `Technical Problem` → Information Asymmetry Problem | The counterparty's information set is not observable, so the trade's quality is known only ex post. |
  | `Technical Practice` → Trading → `Technical Problem` → Operational Failure Problem | A system, a connection or a human cancels, duplicates or misroutes an order. |
  | `Technical Practice` → Trading → `Technical Problem` → Compliance Problem | The execution must satisfy market-abuse, best-execution and access rules that constrain how it may be done. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` | Grouping: the operative model of the market the practice acts on. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model | The bounded operative model of the venue space: instruments, participants, sessions, rules and the price process. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` | Grouping: the variables the practice reads and reacts to. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Price | The last traded price and the quoted prices on each side. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Spread | The difference between the best bid and the best ask. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Depth | The quantity available at and near the best prices. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Volatility | The dispersion of returns over the relevant horizon. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Volume | The quantity traded per period, and its distribution across venues and time. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Market Model → `Technical Parameter` → Latency | The time between an event, its observation and the possible reaction. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Order Book Model | Levels, quantities, queue position and priority rules on each side of the book. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Participant Model | The counterparties as informed, uninformed, liquidity-providing or latency-sensitive. |
  | `Technical Practice` → Trading → `Technical Domain Reality Model` → Trading Session Model | Continuous auction, call auction, opening and closing auctions, pre- and post-market sessions. |
  | `Technical Practice` → Trading → `Technical Constraint` | Grouping: the bounds on what the practice may do. |
  | `Technical Practice` → Trading → `Technical Constraint` → Liquidity Constraint | The size that can be traded is bounded by the depth available at an acceptable cost. |
  | `Technical Practice` → Trading → `Technical Constraint` → Latency Constraint | The reaction time available is bounded by the data and connectivity path. |
  | `Technical Practice` → Trading → `Technical Constraint` → Position Limit Constraint | The exposure a desk may hold is bounded by mandate and risk appetite. |
  | `Technical Practice` → Trading → `Technical Constraint` → Capital and Margin Constraint | The capital and collateral available bound the size and the leverage. |
  | `Technical Practice` → Trading → `Technical Constraint` → Market Access Constraint | Membership, sponsorship and exchange permissions bound which venues and order types are reachable. |
  | `Technical Practice` → Trading → `Technical Constraint` → Operating Hours Constraint | The session calendar and the venue's hours bound when the practice may act. |
  | `Technical Practice` → Trading → `Technical Constraint` → Regulatory Constraint | Market-abuse, best-execution, reporting and access rules bound how the execution may be done. |
  | `Technical Practice` → Trading → `Technical Resource` | Grouping: the inputs the practice consumes. |
  | `Technical Practice` → Trading → `Technical Resource` → Capital | The money the position consumes and the loss it can absorb. |
  | `Technical Practice` → Trading → `Technical Resource` → Market Data Feed | The quotes, trades, reference data and news the practice reads. |
  | `Technical Practice` → Trading → `Technical Resource` → Venue Connectivity | The order-entry and market-data sessions to the venues and brokers. |
  | `Technical Practice` → Trading → `Technical Resource` → Execution Algorithms | The algorithmic techniques available to the desk. |
  | `Technical Practice` → Trading → `Technical Resource` → Risk Engine | The pre- and intra-trade checks that enforce the limits. |
  | `Technical Practice` → Trading → `Technical Requirement` | Grouping: the formalized states the execution must satisfy. |
  | `Technical Practice` → Trading → `Technical Requirement` → Best Execution Requirement | The order must be executed on the terms most favourable to the client under the circumstances. |
  | `Technical Practice` → Trading → `Technical Requirement` → Pre-Trade Risk Check Requirement | Every order must pass the limit and exposure checks before it reaches a venue. |
  | `Technical Practice` → Trading → `Technical Requirement` → Audit Trail Requirement | Every order, amendment and cancellation must be attributable and reconstructable. |
  | `Technical Practice` → Trading → `Technical Requirement` → Settlement Requirement | The resulting trade must settle within the cycle the market prescribes. |
  | `Technical Practice` → Trading → `Technical Standard` | Grouping: the normative specifications governing the practice. |
  | `Technical Practice` → Trading → `Technical Standard` → Reg NMS | The U.S. equity market-structure rules on order protection and access. |
  | `Technical Practice` → Trading → `Technical Standard` → MiFID II and MiFIR | The E.U. rules on best execution, transparency and transaction reporting. |
  | `Technical Practice` → Trading → `Technical Standard` → FIX Protocol | The messaging standard for orders, executions and market data. |
  | `Technical Practice` → Trading → `Technical Standard` → Exchange Rulebook | The venue's own rules on order types, priority, halts and conduct. |
  | `Technical Practice` → Trading → `Technical Standard` → Market Abuse Regime | The prohibitions on insider dealing and manipulation that bound the strategy. |
  | `Technical Practice` → Trading → `Technical Principle` | Grouping: the general rules governing construction and operation. |
  | `Technical Practice` → Trading → `Technical Principle` → Price–Time Priority Principle | At a price level, the earliest order is served first; priority is the queue's ordering rule. |
  | `Technical Practice` → Trading → `Technical Principle` → No-Arbitrage Principle | Two identical cash-flow claims cannot trade at different prices without a corrective trade. |
  | `Technical Practice` → Trading → `Technical Principle` → Adverse Selection Principle | A resting quote is filled preferentially by the counterparties with the better information. |
  | `Technical Practice` → Trading → `Technical Principle` → Best Execution Principle | The execution is judged by the terms obtained, not by the intent. |
  | `Technical Practice` → Trading → `Technical Principle` → Impact–Participation Principle | Faster execution buys timing certainty at the price of impact; slower execution trades impact for timing risk. |
  | `Technical Practice` → Trading → `Technical Framework` | Grouping: the overarching logics that structure the work. |
  | `Technical Practice` → Trading → `Technical Framework` → Market Microstructure Framework | Reads the venue through the order book, the queue and the participants' information. |
  | `Technical Practice` → Trading → `Technical Framework` → Execution Framework | Chooses and schedules the technique from the order's urgency, size and the book's state. |
  | `Technical Practice` → Trading → `Technical Framework` → Risk-Limit Framework | Bounds the practice through limits, checks and kill switches. |
  | `Technical Practice` → Trading → `Technical Framework` → Signal-to-Execution Framework | Turns a signal into a position through sizing, execution and post-trade review. |
  | `Technical Practice` → Trading → `Technical Strategy` | Grouping: the context-sensitive regimes for planning and sequencing the work. |
  | `Technical Practice` → Trading → `Technical Strategy` → Liquidity Provision Strategy | Quote both sides continuously and manage the inventory the fills create. |
  | `Technical Practice` → Trading → `Technical Strategy` → Liquidity Taking Strategy | Cross the spread to obtain certain execution, accepting the cost. |
  | `Technical Practice` → Trading → `Technical Strategy` → Momentum Strategy | Follow the direction of a recent move on the expectation that it continues. |
  | `Technical Practice` → Trading → `Technical Strategy` → Mean-Reversion Strategy | Fade an extension on the expectation that the price returns to its reference. |
  | `Technical Practice` → Trading → `Technical Strategy` → Arbitrage Strategy | Trade the price difference between equivalent claims or venues. |
  | `Technical Practice` → Trading → `Technical Strategy` → Event-Driven Strategy | Position around a scheduled or announced event whose information is not yet in the price. |
  | `Technical Practice` → Trading → `Technical Strategy` → Execution Scheduling Strategy | Front-load, back-load or pace the order against volume, impact and timing risk. |
  | `Technical Practice` → Trading → `Technical Task` | Grouping: the discrete units of planned work the practice assigns to agents. |
  | `Technical Practice` → Trading → `Technical Task` → Decide the Position | Fix the direction, the thesis and the horizon the execution must serve. |
  | `Technical Practice` → Trading → `Technical Task` → Size the Position | Translate the thesis and the risk budget into a quantity. |
  | `Technical Practice` → Trading → `Technical Task` → Place the Order | Choose the order type, the price limit, the quantity and the time-in-force. |
  | `Technical Practice` → Trading → `Technical Task` → Route the Order | Select the venue, the broker and the path the order takes. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order | Work the order into the book at the chosen pace. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` | Grouping: the generalized methods the execution task applies. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm | A generalized method that slices, paces and places the order against a benchmark. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` | Grouping: the situated applications of the execution algorithm. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → VWAP Execution | Pace the order in proportion to the expected volume curve of the session. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → TWAP Execution | Spread the order evenly over the chosen time window. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → POV Execution | Maintain a fixed participation rate against the observed volume. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → Implementation Shortfall Execution | Trade off impact against timing risk against the decision price. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → `Technical Act` | Grouping: the primitive acts each operative technique performs. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → `Technical Act` → Send Order | Submit a new order to a venue. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → `Technical Act` → Amend Order | Change the price or quantity of a resting order. |
  | `Technical Practice` → Trading → `Technical Task` → Execute the Order → `General Technique` → Execution Algorithm → `Operative Technique` → `Technical Act` → Cancel Order | Withdraw a resting order from the book. |
  | `Technical Practice` → Trading → `Technical Task` → Control the Position | Hold the position inside its limits and stop it when the thesis or the risk budget fails. |
  | `Technical Practice` → Trading → `Technical Task` → Settle the Trade | Carry the fill through clearing and settlement to the position and the cash. |
  | `Technical Practice` → Trading → `Technical Task` → Review the Execution | Measure the execution against its benchmark and attribute the difference. |
  | `Technical Practice` → Trading → `Constitutive Technique` | Grouping: the techniques embodied in the practice's organization. |
  | `Technical Practice` → Trading → `Constitutive Technique` → Market Making | Quote both sides and manage the inventory and adverse selection the quotes attract. |
  | `Technical Practice` → Trading → `Constitutive Technique` → Smart Order Routing | Split and route a child order across venues by price, liquidity and fee. |
  | `Technical Practice` → Trading → `Constitutive Technique` → Pre-Trade Risk Check | Reject or resize an order against limits before it leaves the desk. |
  | `Technical Practice` → Trading → `Constitutive Technique` → Position Reconciliation | Compare the desk's positions with the broker's and the clearer's records. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` | Grouping: the boundaries through which intent is encoded and acted on. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` → Order Entry Interface | The FIX or venue-specific boundary through which an order is submitted. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` → Market Data Interface | The boundary through which quotes, trades and reference data arrive. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` → Order Management System | The system of record for orders, executions and positions. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` → Execution Management System | The desk's interface for working, monitoring and analysing orders. |
  | `Technical Practice` → Trading → `Technical Interface & Actuation` → Trading Terminal | The operator's surface for prices, orders and alerts. |
  | `Technical Practice` → Trading → `Technical Agent` | Grouping: the entities that execute the practice. |
  | `Technical Practice` → Trading → `Technical Agent` → Trader | Owns the position, the thesis and the execution decision. |
  | `Technical Practice` → Trading → `Technical Agent` → Market Maker | Owns the quotes and the inventory of the liquidity-provision book. |
  | `Technical Practice` → Trading → `Technical Agent` → Execution Trader | Works the institutional order against the benchmark the client set. |
  | `Technical Practice` → Trading → `Technical Agent` → Quantitative Trader | Designs, validates and runs the systematic signals and execution rules. |
  | `Technical Practice` → Trading → `Technical Agent` → Trading Algorithm | Executes the slices, quotes and cancellations the strategy specifies. |
  | `Technical Practice` → Trading → `Technical Institution` | Grouping: the durable social structures that organize the practice. |
  | `Technical Practice` → Trading → `Technical Institution` → Exchange | Operates the venue, its rulebook, its matching engine and its market data. |
  | `Technical Practice` → Trading → `Technical Institution` → Broker-Dealer | Provides access, financing, clearing and execution services. |
  | `Technical Practice` → Trading → `Technical Institution` → Central Counterparty | Novates and clears the trades the practice produces. |
  | `Technical Practice` → Trading → `Technical Institution` → Market Regulator | Sets and enforces the conduct, access and reporting standards. |
  | `Technical Practice` → Trading → `Technical Evaluation` | Grouping: the systematic determinations of execution quality. |
  | `Technical Practice` → Trading → `Technical Evaluation` → Transaction Cost Analysis | Decomposes the realized cost against the decision price and the benchmark. |
  | `Technical Practice` → Trading → `Technical Evaluation` → Execution Quality Review | Compares venues, brokers and algorithms on the executions they produced. |
  | `Technical Practice` → Trading → `Technical Evaluation` → Best Execution Review | Tests the execution against the regulatory and client standard. |
  | `Technical Practice` → Trading → `Technical Evaluation` → `Verification` | Grouping: conformance checks on the order and the record. |
  | `Technical Practice` → Trading → `Technical Evaluation` → `Verification` → Order Conformance Check | Confirms the order matched its instruction and the venue's rules. |
  | `Technical Practice` → Trading → `Technical Evaluation` → `Validation` | Grouping: tests of whether the practice did what it was for. |
  | `Technical Practice` → Trading → `Technical Evaluation` → `Validation` → Strategy Out-of-Sample Test | Tests the strategy on data its design did not see. |
  | `Technical Practice` → Trading → `Technical Feedback` | Grouping: the information the practice uses to adjust. |
  | `Technical Practice` → Trading → `Technical Feedback` → Fill Report | The executions, their prices, sizes and timestamps. |
  | `Technical Practice` → Trading → `Technical Feedback` → Slippage | The difference between the intended and the realized price. |
  | `Technical Practice` → Trading → `Technical Feedback` → Rejection | The venue's refusal of an order, with its reason. |
  | `Technical Practice` → Trading → `Technical Feedback` → Profit and Loss | The realized and unrealized result of the positions. |
  | `Technical Practice` → Trading → `Technical Feedback` → Latency Measurement | The observed delay between event, signal and action. |
  | `Technical Practice` → Trading → `Technical Mechanism` | Grouping: the arrangements through which the practice's effects are produced. |
  | `Technical Practice` → Trading → `Technical Mechanism` → Order Matching | The venue's rule for pairing buys and sells and allocating fills. |
  | `Technical Practice` → Trading → `Technical Mechanism` → Price Formation | The process by which quotes and trades produce the next price. |
  | `Technical Practice` → Trading → `Technical Mechanism` → Queue Priority | The ordering of resting orders at a price level. |
  | `Technical Practice` → Trading → `Technical Capability` | Grouping: the value-producing possibilities the practice enables. |
  | `Technical Practice` → Trading → `Technical Capability` → Execution Capability | The ability to convert a decision into fills at a planned cost. |
  | `Technical Practice` → Trading → `Technical Capability` → Liquidity Provision Capability | The ability to make a two-sided market and carry its inventory. |
  | `Technical Practice` → Trading → `Technical Capability` → Price Discovery Capability | The ability to reveal a price through quotes and trades. |
  | `Technical Practice` → Trading → `Technical Dependency` | Grouping: what the practice requires to operate. |
  | `Technical Practice` → Trading → `Technical Dependency` → Market Data Dependency | The practice cannot act without the venue's data feed. |
  | `Technical Practice` → Trading → `Technical Dependency` → Clearing Dependency | The practice cannot complete without the clearing and settlement chain. |
  | `Technical Practice` → Trading → `Technical Dependency` → Venue Connectivity Dependency | The practice cannot reach the book without membership or sponsored access. |
  | `Technical Practice` → Trading → `Technical Trade-off` | Grouping: the relations in which one objective constrains another. |
  | `Technical Practice` → Trading → `Technical Trade-off` → Speed versus Cost | Faster execution reduces timing risk and raises impact and spread cost. |
  | `Technical Practice` → Trading → `Technical Trade-off` → Impact versus Timing Risk | Slower execution lowers impact and raises the chance the price moves away. |
  | `Technical Practice` → Trading → `Technical Trade-off` → Spread versus Adverse Selection | A wider quote earns more per fill and is selected against less often. |
  | `Technical Practice` → Trading → `Technical Hazard` | Grouping: the conditions capable of producing a harmful outcome. |
  | `Technical Practice` → Trading → `Technical Hazard` → Fat-Finger Error | A mistyped size or price that reaches the venue. |
  | `Technical Practice` → Trading → `Technical Hazard` → Venue Outage | The exchange or the connection becomes unavailable. |
  | `Technical Practice` → Trading → `Technical Hazard` → Market Disruption | A sudden liquidity withdrawal or a price gap that invalidates the execution plan. |
  | `Technical Practice` → Trading → `Technical Risk` | Grouping: the possibility and consequence of an undesirable outcome. |
  | `Technical Practice` → Trading → `Technical Risk` → Market Risk | The position loses value as the price moves. |
  | `Technical Practice` → Trading → `Technical Risk` → Execution Risk | The order is not filled, or is filled at a materially worse price. |
  | `Technical Practice` → Trading → `Technical Risk` → Counterparty Risk | The broker or clearer fails before the trade is settled. |
  | `Technical Practice` → Trading → `Technical Risk` → Operational Risk | A system, process or human failure disrupts the practice. |
  | `Technical Practice` → Trading → `Technical Risk` → Model Risk | The signal or the execution model is wrong about the market. |
  | `Technical Practice` → Trading → `Technical Failure` | Grouping: the states in which the practice does not perform its function. |
  | `Technical Practice` → Trading → `Technical Failure` → Order Rejection | The venue refuses the order and the execution does not start. |
  | `Technical Practice` → Trading → `Technical Failure` → Partial Fill | The order is only partly executed within its horizon. |
  | `Technical Practice` → Trading → `Technical Failure` → Failed Settlement | The trade is not delivered or paid on the settlement date. |
  | `Technical Practice` → Trading → `Technical Failure` → Uncontrolled Loss | The position exceeds its risk budget before the practice reacts. |
  | `Technical Practice` → Trading → `Technical Evolution` | Grouping: the historical change in the practice. |
  | `Technical Practice` → Trading → `Technical Evolution` → Open Outcry to Electronic | The floor and the hand signal give way to the matching engine and the screen. |
  | `Technical Practice` → Trading → `Technical Evolution` → Decimalisation | Tick sizes move from fractions to decimals, compressing the spread and changing queue dynamics. |
  | `Technical Practice` → Trading → `Technical Evolution` → Algorithmic Execution | Execution shifts from the broker's judgment to the algorithm and the benchmark. |
  | `Technical Practice` → Trading → `Technical Evolution` → High-Frequency Trading Era | Latency becomes the binding constraint and the market maker becomes a machine. |
  | `Technical Practice` → Trading → `Technical Lifecycle` | Grouping: the temporal trajectory of the practice's objects. |
  | `Technical Practice` → Trading → `Technical Lifecycle` → Order Lifecycle | Created, validated, routed, resting, partially filled, filled or cancelled, then booked. |
  | `Technical Practice` → Trading → `Technical Lifecycle` → Position Lifecycle | Opened, adjusted, hedged, reduced, closed, then settled and reconciled. |

  ### What is a critical conceptual evaluation of this `technical element instance`?

  > Evaluated against [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md). The concept under evaluation is **trading** as a technical practice — the operative definition "the practice that turns a position decision into orders, fills and exits at an acceptable cost", not the everyday sense of "buying and selling".

  **Verdicts.** Trading is a **sound and useful practice concept** with a **sharp operative core and a porous boundary**. It is strong on identification (it is not investment, not modelling, not a technique), on definitional clarity, on internal consistency and on purpose adequacy. It is **weak on determinacy at one edge**: trading and investment differ by horizon and thesis, both continuous, so the classification of a given activity can be argued; and it is **moderate on representational adequacy** because the market-making case is simultaneously a constitutive technique of this practice and a service of the venue, which the practice concept must keep distinct. The concept earns its place: without it, execution would be absorbed into investment (which decides, not executes) or into modelling (which prices, not acts), and the operative questions — cost, impact, timing, control — would have no home.

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | **Conceptual Identification** | Strong | Distinguished explicitly from investment (decides the position), modelling (prices it), risk (measures the exposure) and market microstructure (the structure acted on). |
  | **Definitional Clarity** | Strong | The operative definition names the input (a position decision), the output (fills, exits, settled trades) and the criterion (an acceptable cost); the terms are ordinary and used consistently. |
  | **Conceptual Determinacy** | Weak–Moderate | The boundary against investment is a horizon and a thesis, both continuous; no rule decides a borderline case, and the same desk can do both. The boundary against market making is form-dependent (technique versus service). |
  | **Internal Consistency** | Strong | The tasks, techniques and interfaces in the table all instantiate the stated definition; nothing in the decomposition requires a second root. |
  | **Representational Adequacy** | Moderate | Captures the execution chain, the control and the settlement; under-represents the market-making desk, whose inventory and quoting logic sit awkwardly inside a concept defined by executing a decision. |
  | **Purpose Adequacy** | Strong | For the shelf's purpose — separating execution from allocation and from modelling — the cut is the right one, and it makes the cost, impact and control questions answerable. |
  | **Discriminative Power** | Moderate–Strong | Separates execution traders, market makers, quantitative traders and algorithms; does not separate scalping from day trading, which are horizons, not kinds. |
  | **Boundary Differentiation** | Moderate | The neighbouring concepts are named and the criteria stated, but the investment/trading line remains a judgment at the margin. |
  | **Ontological Parsimony** | Strong | One practice, its techniques and its controls; the market itself is not duplicated here but referred to the phenomenology shelf. |
  | **Operationalizability** | Strong | The practice is measurable through execution cost, slippage, fill rate and adherence to limits. |
END
---

# Trading

> **Trading** is the execution technique of [Finance Technique](/view.html?p=notes/technica/finance/readme.md): it turns a position decision into orders, fills and exits. It is distinct from [Investment](/view.html?p=notes/technica/finance/investment/readme.md), which decides what to hold, and from [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md), which models the price.

> Trading vs Investment: trading exploits short-term price volatility through technical catalysts — liquidity, momentum, order flow — while investing hinges on long-term intrinsic value via fundamental drivers: cash flows, competitive advantages, discount rates. The difference is not the instrument but the horizon and the thesis: the same share can be traded and invested in, and the two practices then disagree about what the price is for.

> Trading arbitrages mispricings in market microstructure — bid–ask spreads, gamma squeezes, order-flow imbalance — whereas investing exploits mispricings in business valuation: DCF gaps, margin expansion. The trader's counterpart is the venue and the other participant; the investor's counterpart is the firm and the market's aggregate expectation.

## Formulation

(TBD)

## Roles

> The roles the practice is carried out through. The typology is finer than the `Technical Agent` rows above — it cuts by horizon, strategy, institutional seat and market — and is kept here as the participant vocabulary.

| Category | Role | Description | Time Horizon |
| --- | --- | --- | --- |
| **By Style and Horizon** | High-Frequency Trader | Uses algorithms for ultra-fast trades. | Milliseconds – seconds |
| | Scalper | Takes small profits from very short-term trades. | Seconds – minutes |
| | Day Trader | Opens and closes positions within the same day. | Minutes – hours |
| | Swing Trader | Holds positions for days to weeks, on short-term trends. | Days – weeks |
| | Position Trader | Long-term trades on fundamentals and macro trends. | Weeks – years |
| **By Strategy** | Arbitrage Trader | Exploits price discrepancies: statistical, spatial, merger. | Varies |
| | [Market Maker](/view.html?p=notes/technica/finance/trading/market-maker.md) | Provides liquidity by quoting bid and ask. | Seconds – hours |
| | Algorithmic Trader | Uses automated systems: VWAP, TWAP, execution algos. | Milliseconds – days |
| | Quantitative Trader | Uses mathematical models: statistical arbitrage, machine learning. | Days – months |
| | News or Event Trader | Trades on economic data, earnings or geopolitical events. | Minutes – days |
| | Technical Trader | Relies on charts, patterns and indicators. | Hours – weeks |
| | Fundamental Trader | Bases trades on statements, valuations and macro trends. | Weeks – years |
| **By Institutional Role** | Proprietary Trader | Trades the firm's capital, not client funds. | Varies |
| | Hedge Fund Trader | Manages long-short and global-macro portfolios. | Days – years |
| | Asset Management Trader | Executes for mutual and pension funds. | Days – weeks |
| | Sell-Side Trader | Executes client orders at banks and brokers. | Minutes – days |
| | Buy-Side Trader | Manages investments for institutions. | Days – years |
| | Risk Arbitrage Trader | Specialises in mergers, acquisitions and distressed assets. | Weeks – months |
| **By Market Focus** | Equity Trader | Trades stocks. | Varies |
| | FX Trader | Trades currencies. | Varies |
| | Fixed Income Trader | Trades bonds and interest-rate products. | Varies |
| | Commodity Trader | Trades oil, gold and agricultural products. | Varies |
| | Crypto Trader | Trades bitcoin and other tokens. | Varies |
| | Derivatives Trader | Trades options, futures and swaps. | Varies |
| **By Regulatory Role** | Compliance Trader | Ensures adherence to trading regulations. | Not applicable |
| | Execution-Only Trader | No discretion; follows client or firm orders. | Not applicable |

## Techniques

- [Technical Analysis](/view.html?p=notes/technica/finance/technique/technical-analysis.md) — the price-and-volume timing technique.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the systematic, data-driven strategy workflow.
- [Momentum Investing](/view.html?p=notes/technica/finance/technique/momentum-investing.md) — the trend-following signal shared with investment.
- [Short Selling](/view.html?p=notes/technica/finance/technique/short.md) — profiting from a decline, shared with investment.
- [Market Maker](/view.html?p=notes/technica/finance/trading/market-maker.md) — the liquidity-provision role and its inventory, adverse-selection and latency trade-offs.
- [World Possibility Representation System](/view.html?p=notes/technica/finance/technique/world-possibility-representation-system.md) — the current regime and its possible next worlds, with evidence and fuzzy possibility degree.
- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) — the factor reading of returns.
- [Technique catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — the techniques shared across the activity shelves.
- [Trader Catalogue](trader-catalogue.md) — the practitioners to study, their claimed edges, lessons and failure cases.

## References

- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) — the technical-element schema this note follows.
- [Philosophia Conceptuum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-conceptuum-et-operis.md) — the evaluation criteria used above.
- [Finance Technique](/view.html?p=notes/technica/finance/readme.md) — the shelf this execution practice belongs to.
- [Technique](/view.html?p=notes/technica/finance/technique/readme.md) — the shared technique catalogue.
- [Observation](/view.html?p=notes/technica/finance/observation/readme.md) — the record and the representations the practice reads.
- [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) — the market as the phenomenon the practice acts on.
- [Derivative](/view.html?p=notes/technica/finance/derivative/readme.md) — the contracts traded.
- [Investment](/view.html?p=notes/technica/finance/investment/readme.md) — the holding decision the trader executes.
- [Risk](/view.html?p=notes/technica/finance/risk/readme.md) — the exposure the practice keeps inside limits.
- [Trader–Investor Behavioral Pathology Catalog](/view.html?p=notes/technica/finance/trader-investor-behavioral-pathology.md) — the recurring judgment and conduct failures the trader is exposed to.
- [Trader](https://es.wikipedia.org/wiki/Trading)
