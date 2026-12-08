---
tags: [note, finance, quantitative-finance]
---

# CFA: Evolution

> 

You must detect **three types** of degradation:

1. **Performance degradation**
2. **Statistical/structural degradation**
3. **Market-regime incompatibility**

## Performance Degration

These are **direct signs** the agent is failing in practice.

| **Signal** | **Definition** | **How to Detect** |
| --- | --- | --- |
| **Return Drift** | Returns steadily trend downward. | 30-day, 60-day rolling return < threshold. |
| **Sharpe Collapse** | Risk-adjusted performance deteriorates. | Rolling Sharpe < historical median × 0.5. |
| **Drawdown Accelerates** | Drawdowns become deeper/faster than expected. | Drawdown > historical max DD × alarm factor. |
| **Expectancy Inversion** | Expected profit per trade turns negative. | Expectancy < 0 for N consecutive windows. |
| **Win Rate Regime Shift** | Win rate drops significantly vs. baseline. | Compare rolling win rate to historical mean. |
| **Profit Factor Drop** | PF falls below viability level. | PF < 1.1 (or strategy-specific). |

## Structural Degration

These show the **internal logic** of the strategy is becoming invalid.

| **Signal** | **Meaning** | **Detection Method** |
| --- | --- | --- |
| **Edge Decay** | The alpha pattern becomes weaker over time. | Regression of effect size vs. time → slope < 0. |
| **Distribution Drift** | Underlying return distribution changes. | KS test, Wasserstein distance between windows. |
| **Feature Drift** | Predictive features change relationships. | Monitor feature–target correlations. |
| **Parameter Sensitivity Increase** | Strategy becomes fragile. | Small parameter perturbations yield large MSE/PnL swings. |
| **Regime Mismatch** | Strategy assumptions stop holding (e.g., trending → choppy). | Regime classifier flags mismatch. |
| **Statistical Significance Loss** | Alpha becomes indistinguishable from noise. | p-value > threshold across rolling windows. |

## **Market-Regime Incompatibility Signals**

Market conditions shift and invalidate the investment pattern.

| **Signal** | **Definition** | **Detection Mechanism** |
| --- | --- | --- |
| **Volatility Regime Shift** | High → low vol or vice versa breaks the strategy. | VIX/MOVE regime classifier. |
| **Liquidity Dry-Up** | Strategy requires liquidity that is no longer present. | Slippage, bid/ask spread widening. |
| **Microstructure Change** | Tick-size, latency, or order-flow regime changes. | Market impact + latency mismatch. |
| **Macro Regime Change** | Inflation, rate cycles, geopolitical shifts. | Macro regime model (PCA, HMM). |
| **Crowding Effect** | Strategy becomes too popular. | Volume signature; correlation to factor crowding indices. |

## Real Time Criteria

| **Category** | **Metric** | **Definition** | **When to Use** | How good Is this Metric? |
| --- | --- | --- | --- | --- |
| **Real-Time Health Metrics** | Rolling Returns | Average returns over a rolling window | Daily/Intraday monitoring |  |
|  | Rolling Sharpe | Risk-adjusted performance over a rolling window | Daily/Intraday |  |
|  | Rolling Expectancy | Average expected PnL per trade | Daily/Intraday |  |
|  | Rolling Volatility | Realized volatility over rolling window | Daily/Intraday |  |
|  | Live Slippage | Difference between expected vs. executed price | Real-time |  |
|  | Market Impact | Effect of own trades on price | Real-time |  |
| **Statistical Validity Tests** | KS Test (Distribution Drift) | Detect changes in return distribution | Weekly / Monthly |  |
|  | Feature Drift (Population Stability Index) | Detect changes in predictive features | Weekly / Monthly |  |
|  | Edge Decay (Effect-Size Regression) | Alpha pattern weakening over time | Weekly / Monthly |  |
|  | Cross-Entropy Drift | ML-based predictive divergence | Weekly / Monthly |  |
| **Regime Compatibility Module** | Volatility Regime | Current vol regime vs. agent’s assumption | Continuous / Intraday |  |
|  | Liquidity Regime | Available liquidity vs. required by strategy | Continuous / Intraday |  |
|  | Trend/Chop Regime | Market trending vs. sideways | Continuous |  |
|  | Macro Regime | Macro conditions vs. strategy assumptions | Weekly/Monthly |  |
| **Agent-Level Invalidation Conditions** | Structural Breakdown | Distribution drift + feature drift + alpha decay | Weekly/Monthly |  |
|  | Performance Breakdown | Rolling metrics fall below viability | Daily/Intraday |  |
|  | Regime Mismatch | Market conditions outside pattern validity | Continuous |  |
|  | Risk Breakdown | Drawdowns abnormal vs. historical behavior | Daily |  |
| **Concrete Early-Warning Indicators (EWI)** | Hurst Exponent < 0.45 | Market trending → sideways/noise | Daily/Intraday |  |
|  | Spectral Entropy ↑ | Market becoming noise-dominated | Daily/Intraday |  |
|  | Factor Correlation Flip | Pattern logic no longer holds | Daily/Intraday |  |
|  | Spread / Slippage ↑ | Liquidity assumptions violated | Real-time |  |
|  | P&L Compression | Alpha decay despite signal constancy | Daily/Intraday |  |

## References

- ,,,
