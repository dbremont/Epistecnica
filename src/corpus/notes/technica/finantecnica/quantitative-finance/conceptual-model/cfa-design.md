---
tags: [note, finance, quantitative-finance]
---

# CFA: Design

> How to design, evaluate  and implement a CFA?
> 

## Index

#### Data & Infrastructure Layer

> 
- Data Engineering & Storage
- Feature/Label Store
- Data Quality & Integrity
- Backtesting/Simulation Engine

## Intelligence System (World Modeling)

- Signal Extraction
- Predictive Models
- Regime/State Detection
- Uncertainty Modeling
- Causal & Structural Models
- Market Microstructure Model

## Decision System

> Where to allocate capital?  How much? (position sizing) How long? (holding horizon) What are the constraints? Under what conditions? (entry/exit rules) How to coordinate actions?
> 

#### Tactical Decision Engine

- Trading Logic  (Decision Engine)
- Position Sizing
- Horizon Selection
- Constraints & Eligibility Filters

### Portfolio Management Layer

> 
- Portfolio Construction
- Cross-position Coordination
- Exposure & Factor Control
- Optimization & Rebalancing
- Leverage & Capital Allocation

### Risk Management Layer

> 
- Ex-ante Risk Models
- Ex-post Realized Metrics
- Stress Testing
- Limits & Controls
- Adaptive Risk Limits

## Execution Engine

> 
- Order Generation
- Smart Order Routing
- Venue Selection
- Transaction Cost Modeling
- Microstructure-aware Execution
- Execution Risk Monitoring

## Learning & Oversight System

#### Learning & Adaptation

> 
- Performance Attribution
- Diagnostics
- Drift & Regime Shift Detection
- Model Lifecycle & Retraining Policy

### Evaluation

- Robustness Testing
- Out-of-distribution Testing
- Backtest Integrity Tests
- Validation Against Baselines
- Overfitting & Randomness Tests

#### Monitoring & Operations

> How to monitor the **health of the system**? How to monitor the **system actions**?
> 
- Latency, data quality, system health
- PnL & exposure alerts
- Model degradation alerts

#### Governance & Compliance

> 
- Explainability & Auditability
- Access Control
- Versioning, approvals
- Kill-switch & oversight

## References

- https://en.wikipedia.org/wiki/Provenance
