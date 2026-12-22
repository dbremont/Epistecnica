---
tags: [note, technica, finance, technique, catalog, alpha, strategy]
---

# Alpha Sources

> **Alpha** is the excess return of a strategy or portfolio beyond what its benchmark and established risk-factor exposures explain. It is not the same as a positive return: outperforming a rising market by being long beta is not alpha, and a strategy that outruns a benchmark while loading on value, momentum, size or volatility is earning factor premia unless the residual survives the controls.

> This catalogue separates two questions that are often conflated. **Where does the edge originate?** — the economic, informational, behavioural or structural reason the strategy should keep earning a return. **How is it harvested?** — the strategy family and instruments that implement the claimed edge. A strategy is a hypothesis about an alpha source until out-of-sample testing, costs, capacity and factor controls say otherwise.

## What alpha is not

| Naive claim | Why it is not alpha |
| --- | --- |
| Positive return in a bull market | Beta and market appreciation explain it; compare with the benchmark and factor model |
| Beating the S&P 500 with a growth tilt | The growth or momentum factor exposure may explain the spread |
| Backtest outperformance | In-sample fit, survivorship, look-ahead bias and data mining can manufacture it |
| Gross spread capture | Transaction costs, market impact and adverse selection consume part or all of it |
| A higher Sharpe ratio | The ratio can hide tail risk, leverage and negative skew |

## Origins of alpha

These are hypotheses about why an edge exists. They overlap: liquidity provision is also structural and risk-bearing, and a strategy may draw on several at once. The table names the mechanism, an example, and what tends to erode the edge.

| Alpha source | Mechanism | Example | Why it can persist / what erodes it |
| --- | --- | --- | --- |
| **Information advantage** | Knowing or obtaining information earlier or better | Supply-chain intelligence, channel checks, local presence | Diffusion of information; insider-trading rules limit use |
| **Analytical advantage** | Processing public information better | Cross-market lead-lag models, forensic accounting, revised expectations | Models get copied; data regimes change |
| **Data / technology advantage** | Proprietary datasets, compute and machine-learning infrastructure | Alternative data, satellite imagery, on-chain data | Data becomes commoditised; vendors broaden access |
| **Behavioural advantage** | Exploiting systematic biases | Momentum, overreaction, attention-driven demand | Crowding, limits to arbitrage, investor learning |
| **Structural / institutional advantage** | Exploiting rules, mandates and market mechanics | Index inclusion, ETF arbitrage, forced selling | Rule changes, capacity limits, competition |
| **Risk-bearing advantage** | Accepting risks others avoid or cannot hold | Volatility risk premium, credit spread, illiquidity premia | Crashes, capital constraints, rising correlation in stress |
| **Liquidity-provision advantage** | Earning compensation for providing immediacy | Market making, internalised order flow | Adverse selection, latency competition, inventory risk |
| **Time-horizon / patience advantage** | Holding longer than constrained investors can | Long-horizon value, private capital, contrarian crisis buying | Career risk, redemptions, opportunity cost |
| **Operational / execution advantage** | Lower cost, faster or better execution | Implementation shortfall, smart routing, efficient rebalancing | Technology diffusion; cost savings is not alpha without a signal |
| **Financing / scale advantage** | Cheaper capital, leverage or a large balance sheet | Prime brokerage, cheap funding, scale in research and data | Regulation, funding shocks, leverage risk |
| **Access / network advantage** | Proprietary deal flow or relationships | Private equity, venture, syndicate access, prime brokerage | Hard to scale; relationships may not persist |
| **Incentive / constraint advantage** | Exploiting others' mandates, benchmarks or agency constraints | Window dressing, benchmark hugging, forced index flows | Regulation, disclosure, crowded constraints |
| **Regulatory / tax / legal advantage** | Differences in jurisdictions, tax treatment or rules | Tax-loss harvesting, jurisdiction arbitrage, regulatory gaps | Rule changes, political and reputational risk, legal risk |
| **Organisational / talent advantage** | Better governance, incentives and information sharing | Multi-strategy partnership, aligned teams, retention | Key-person risk, incentive decay, bureaucracy |
| **Packaging / structuring advantage** | Creating products or exposures others cannot access easily | ETF creation, bespoke indices, structured notes | Imitation, fee compression, complexity risk |
| **Optionality / survival advantage** | Staying solvent and liquid in stress | Tail-hedged books, dry powder, crisis funds | Carrying cost of hedges, long dry spells |
| **Verification / forensic advantage** | Detecting misstatements, fraud or hidden risk earlier | Forensic short selling, accounting forensics, credit work | Legal risk, data access, short squeezes |
| **Negotiation / private-market advantage** | Shaping terms directly rather than trading at market | Private credit, buyouts, activist campaigns | Illiquidity, governance, valuation opacity |

## Strategy families

The seven families below mirror the research map of return sources; additional families follow in the next table.

### 1. Relative performance and capital allocation

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Cross-ETF Momentum | Allocate to ETFs with stronger relative performance | Persistence of relative returns |
| Sector Rotation | Move capital between economic sectors | Changing sector leadership |
| Industry Rotation | Rotate between industries within sectors | Industry-specific momentum |
| Cross-Asset Momentum | Compare equities, bonds, commodities and currencies | Persistent asset-class trends |
| Relative Strength Breakout | Identify assets breaking away from their peers | Emergence of new leadership |
| Dispersion Trading | Exploit differences in individual asset performance | Cross-sectional return dispersion |

### 2. Statistical and mathematical regularities

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Mean Reversion | Identify deviations from historical relationships | Reversion toward a statistical equilibrium |
| Pairs Trading | Trade relative deviations between related securities | Temporary relative mispricing |
| Cointegration Trading | Identify securities with stable long-term relationships | Deviations from cointegrating relationships |
| Volatility Clustering | Exploit persistence in volatility | Conditional volatility dynamics |
| Autocorrelation Trading | Identify temporal dependencies in returns | Return persistence or reversal |
| Statistical Arbitrage | Exploit systematic cross-sectional or temporal relationships | Recurrent statistical mispricing |
| Regime Detection | Identify transitions between market regimes | Adaptation to changing conditions |

### 3. Information-driven alpha

Instead of studying only prices, study the underlying economic system.

| Strategy | Information exploited | Potential mechanism |
| --- | --- | --- |
| Earnings Revision Momentum | Changes in earnings expectations | Gradual incorporation of new information |
| News-Based Trading | Financial and corporate news | Information diffusion |
| Supply Chain Analysis | Suppliers, customers and production dependencies | Transmission of economic developments |
| Industry Demand Analysis | Demand indicators and production statistics | Anticipation of earnings changes |
| Corporate Investment Tracking | Capital expenditure and investment announcements | Anticipation of future productive capacity |
| Technological Development Tracking | Technology adoption and commercialisation | Identification of emerging industry leaders |
| Regulatory Event Analysis | Regulatory decisions and policy changes | Revaluation of affected companies |
| Commodity Input Analysis | Raw-material prices and availability | Anticipation of margin changes |

**Illustration — semiconductor equipment orders.** Suppose equipment manufacturers announce large order increases. The research chain asks: which semiconductor manufacturers are expanding capacity; which equipment suppliers benefit; which materials suppliers are exposed; which companies have enough production capacity; and which ETFs hold the most exposed companies? The approach is fundamentally different from extrapolating historical price movements.

### 4. Market microstructure and capital flows

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Order Flow Imbalance | Compare buying and selling pressure | Short-term price pressure |
| Volume-Price Analysis | Examine volume relative to price movements | Accumulation and distribution patterns |
| Liquidity Analysis | Identify changes in market liquidity | Liquidity provision and demand imbalances |
| Institutional Flow Tracking | Investigate institutional positioning and transactions | Identification of large capital movements |
| ETF Flow Analysis | Track creations, redemptions and capital flows | Changes in investment demand |
| Market Impact Analysis | Measure price responses to large transactions | Temporary price dislocations |
| Short Interest Analysis | Track changes in short positioning | Crowding and potential short squeezes |

> **Measurement caution.** ETF trading volume, ETF creations/redemptions and flows into the underlying securities are different measurements. They should not be treated interchangeably.

### 5. Fundamental and valuation-based alpha

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Value Investing | Identify securities trading below estimated fundamental value | Valuation convergence |
| Quality Investing | Identify companies with strong operational and financial characteristics | Persistent profitability |
| Earnings Yield | Compare earnings generation with market valuation | Relative valuation |
| Cash Flow Analysis | Evaluate free cash flow relative to enterprise value | Fundamental mispricing |
| Profitability Momentum | Identify improving operational performance | Gradual fundamental revaluation |
| Balance Sheet Analysis | Identify financially resilient companies | Mispricing of financial risk |
| Capital Allocation Analysis | Evaluate management's investment decisions | Differences in capital productivity |

### 6. Volatility and derivatives strategies

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Volatility Risk Premium | Exploit differences between implied and realised volatility | Compensation for bearing volatility risk |
| Volatility Momentum | Identify persistent changes in volatility | Volatility dynamics |
| Implied Volatility Skew | Analyse differences in implied volatility across strikes | Asymmetric option demand |
| Term Structure Analysis | Analyse volatility across expiration dates | Changes in volatility expectations |
| Gamma Scalping | Dynamically hedge options exposure | Realised price movement relative to option pricing |
| Dispersion Trading | Trade differences between index and constituent volatility | Correlation and volatility pricing |

> These strategies can involve substantial complexity and losses, particularly when selling options.

### 7. Alternative and unconventional approaches

| Strategy | Core idea | Potential source of alpha |
| --- | --- | --- |
| Cross-Market Lead-Lag | Identify delayed responses between related markets | Information transmission |
| Geographic Market Transmission | Study how developments propagate between national markets | Asynchronous information incorporation |
| Economic Network Analysis | Model relationships between companies and industries | Propagation of economic shocks |
| Narrative Momentum | Track changes in market attention and dominant narratives | Delayed repricing |
| Attention-Based Trading | Measure changes in investor attention | Attention-driven demand |
| Crowding Analysis | Identify excessively concentrated positioning | Crowded-trade unwinding |
| Calendar Effects | Investigate recurring temporal return patterns | Seasonal regularities |
| Event-Driven Trading | Study price behaviour around corporate events | Event-related repricing |

### 8. Additional strategy families

| Family | Strategies and examples | Potential source of alpha | Main risk |
| --- | --- | --- | --- |
| **Carry and roll yield** | FX carry, bond curve carry and roll-down, commodity roll yield, dividend and crypto funding/basis | Risk-bearing, structural and financing premia | Crash risk and sudden risk-off unwinds |
| **Trend following / managed futures** | Systematic cross-asset trend, moving-average and breakout systems, volatility-scaled CTA programmes | Behavioural and risk-bearing persistence of trends | Whipsaw, crowded reversal, long flat periods |
| **Macro and regime allocation** | Global macro, risk parity, volatility targeting, dynamic asset allocation | Analytical and structural advantages across regimes | Macro forecast error, regime breaks |
| **Liquidity provision and market making** | Two-sided quoting, internalised flow, inventory management | Liquidity-provision and structural advantage | Adverse selection, inventory and latency risk |
| **Private markets and illiquidity premium** | Private equity, venture capital, private credit, real assets | Access, negotiation, time-horizon and illiquidity premia | Illiquidity, valuation opacity, governance |
| **Activism and governance** | Shareholder engagement, board changes, operational turnarounds, control transactions | Information, access and analytical advantage | Deal failure, governance and reputational risk |
| **Convexity and tail-risk strategies** | Tail hedging, long volatility, crisis optionality | Optionality and survival advantage | Carrying cost and long dry spells |
| **Forensic shorts and credit special situations** | Fraud detection, accounting deterioration, distressed debt, capital-structure arbitrage | Verification and analytical advantage | Legal risk, short squeezes, deal break |
| **Alternative risk premia and factor timing** | Systematic long-short value, momentum, carry and quality across asset classes; factor timing | Risk-bearing and behavioural premia | Crowding, data mining, factor de-rating |
| **Structuring and product alpha** | ETF creation/redemption, bespoke indices, structured notes | Packaging, regulatory and structural advantage | Imitation, fee compression, complexity |
| **Network and supply-chain intelligence** | Supplier/customer graphs, logistics, regional production data | Information and analytical advantage | Data quality, propagation delays |
| **Attention, narrative and flow** | Retail attention, social-media narrative, fund-flow and crowding signals | Behavioural and structural advantage | Manipulation, noise, crowding |
| **Crypto-native sources** | On-chain data, funding-rate and basis carry, MEV, protocol market structure | Data, structural and liquidity-provision advantage | Protocol risk, hacks, regulation, liquidity gaps |

## Mapping strategies to alpha sources

| Strategy family | Primary alpha sources | What must be tested |
| --- | --- | --- |
| Relative performance and allocation | Behavioural, analytical | Factor exposure, look-ahead in sector and ETF classification |
| Statistical and mathematical regularities | Analytical, structural | Data mining, non-stationarity, transaction costs |
| Information-driven | Information, analytical, data | Information timing, publication lag, alternative-data look-ahead |
| Microstructure and flows | Structural, liquidity-provision, information | Measurement definitions, adverse selection, capacity |
| Fundamental and valuation | Analytical, information, time-horizon | Accounting quality, value-trap risk, factor controls |
| Volatility and derivatives | Risk-bearing, structural | Skew and jump risk, margin, path dependence |
| Alternative and unconventional | Behavioural, structural, data | Overfitting, weak mechanisms, crowded exotic data |
| Carry | Risk-bearing, structural, financing | Crash risk, funding shocks, uncovered interest parity |
| Trend following | Behavioural, risk-bearing | Whipsaw, regime dependence, costs |
| Market making | Liquidity-provision, structural | Adverse selection, inventory, latency |
| Private markets | Access, negotiation, time-horizon | Illiquidity, valuation smoothing, governance |
| Activism and governance | Information, access, analytical | Deal failure, holding-period dilution |
| Forensic and special situations | Verification, analytical | Legal risk, timing, short-squeeze risk |
| Structuring | Packaging, regulatory | Imitation, complexity, hidden leverage |
| Crypto-native | Data, structural, liquidity | Protocol risk, hacks, regulatory change |

## Research priorities

If constructing a systematic alpha-research programme, these ten areas are a plausible starting set.

| Priority | Research area | Main research question |
| ---: | --- | --- |
| 1 | Cross-ETF Relative Strength | Which ETFs will outperform their peers? |
| 2 | Sector/Industry Rotation | Where is capital moving across economic activities? |
| 3 | Cross-Market Lead-Lag | Which markets anticipate movements in other markets? |
| 4 | Earnings Revision Momentum | Do changes in expectations precede price appreciation? |
| 5 | Supply Chain Intelligence | Can industrial relationships anticipate company performance? |
| 6 | Market Regime Detection | Can changing market conditions identify when strategies work? |
| 7 | Volatility Dynamics | Can volatility regularities improve entry, exit and allocation? |
| 8 | Institutional Flow Analysis | Can capital movements reveal emerging demand? |
| 9 | Statistical Arbitrage | Can recurring relative-price deviations be exploited? |
| 10 | News-Based Information Extraction | Can information be processed before it is fully incorporated into prices? |

## Combining information domains

A multi-domain system evaluates an asset on several independent analytical dimensions:

$$
S_i(t) = f\left(M_i, F_i, I_i, V_i, C_i\right),
$$

where $M$ is momentum, $F$ fundamentals, $I$ information and news, $V$ volatility characteristics, and $C$ cross-asset and cross-ETF relationships. The objective is to estimate the relative attractiveness of each candidate and rank the allocation.

| Analytical dimension | QQQ | SOXX | XLF |
| --- | ---: | ---: | ---: |
| Momentum | Strong | Strong | Weak |
| Earnings expectations | Strong | Strong | Moderate |
| Industry demand | Moderate | Strong | Moderate |
| Volatility conditions | Moderate | Weak | Strong |
| Relative strength | Moderate | Strong | Weak |

> Illustrative assessments, not current market measurements.

**Critical requirement.** Test whether each information dimension contributes incremental predictive value beyond the others. Otherwise the system may be measuring the same underlying phenomenon five different ways. The strongest research question at the intersection of these areas is: *Can the migration of capital between industries be anticipated by combining information about the evolution of underlying economic activities with observed financial-market regularities?*

## Evidence discipline

Any claimed alpha must survive:

- **Out-of-sample testing** — the strategy must work on data its design did not see.
- **Realistic transaction costs** — commissions, spreads, slippage and market impact.
- **Benchmark and factor adjustments** — alpha is the residual after beta, value, size, momentum, quality, volatility and other controls.
- **Capacity and crowding** — the edge must survive at the intended size; crowded trades unwind violently.
- **Alpha decay monitoring** — track whether the effect is weakening, and retire it when it dies.
- **Mechanism and prior specification** — a plausible economic reason and a strategy specified before the search reduce false discoveries.

## QA

### What makes a return alpha rather than beta?

> Alpha is the part of a return not explained by the benchmark and the strategy's exposures to established risk factors. A long portfolio beating the S&P 500 in a strong bull market is mostly beta plus style tilts; a market-neutral book earning a spread after costs is closer to alpha, though it still has to clear residual factor and crowding exposures. The correct test is a risk-adjusted, out-of-sample, net-of-cost comparison against an appropriate model and benchmark.

### Where can alpha originate?

> In an information, analytical, data, behavioural, structural, risk-bearing, liquidity-provision, time-horizon, operational, financing, access, incentive, regulatory, organisational, packaging, optionality, verification or negotiation advantage. These origins overlap and are hypotheses about why the edge should persist. A strategy is only evidence for a source if the claimed mechanism survives the usual controls and survives the attempts of others to compete it away.

### Why can combining information dimensions fail to add value?

> Because the dimensions may be collinear — momentum, relative strength and sector rotation can all measure the same underlying trend, and alternative-data "information" can simply proxy for price momentum. Adding a dimension helps only if it carries incremental predictive content after conditioning on the existing ones, and if the incremental signal survives out-of-sample testing and costs. The right test is not whether each dimension correlates with future returns, but whether it improves the combined forecast.

## Related

- [Technique catalogue](readme.md) — the shared finance technique shelf and its strategy-families map
- [Quantitative Trading](quantitative-trading.md) — the systematic research and execution workflow
- [Momentum Investing](momentum-investing.md) · [CAN SLIM](can-slim.md) · [Technical Analysis](technical-analysis.md)
- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) — the model that separates alpha from factor exposures
- [Market Regularity](/view.html?p=notes/technica/finance/phenomenology/market-regularity.md) — the recurring empirical patterns strategies harvest
- [Finance Research](/view.html?p=notes/technica/finance/modelling/research.md) — the research notes on signals, mechanisms and the alpha lifecycle
- [ETF](/view.html?p=notes/technica/production/industry/finance/asset/etf.md) · [Securities](/view.html?p=notes/technica/production/industry/finance/asset/security.md)

## References

- [Alpha (finance) — Wikipedia](https://en.wikipedia.org/wiki/Alpha_(finance))
- [Beta (finance) — Wikipedia](https://en.wikipedia.org/wiki/Beta_(finance))
- [Efficient-market hypothesis — Wikipedia](https://en.wikipedia.org/wiki/Efficient-market_hypothesis)
- [Factor investing — Wikipedia](https://en.wikipedia.org/wiki/Factor_investing)
- [Statistical arbitrage — Wikipedia](https://en.wikipedia.org/wiki/Statistical_arbitrage)
- [Momentum (finance) — Wikipedia](https://en.wikipedia.org/wiki/Momentum_(finance))
- [Carry (investment) — Wikipedia](https://en.wikipedia.org/wiki/Carry_(investment))
- [Volatility risk premium — Wikipedia](https://en.wikipedia.org/wiki/Volatility_risk_premium)
