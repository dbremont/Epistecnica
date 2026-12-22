---
tags: [note, technica, finance, technique, visualization]
---

# Relative Rotation Graph

> A **Relative Rotation Graph (RRG)** plots each asset’s relative strength against a benchmark (RS-Ratio) against the momentum of that relative strength (RS-Momentum). Assets move through four quadrants as their relative performance improves or deteriorates, leaving a trail over time.

## Construction

For an asset series $P_t$ and benchmark series $B_t$:

1. Relative strength: $RS_t = P_t / B_t$.
2. RS-Ratio: a smoothed, normalised version of $RS_t$, centred at 100.
3. RS-Momentum: the rate of change of RS-Ratio, also normalised around 100.

The benchmark sits at the centre $(100, 100)$. Each asset is a point with a trail of recent positions.

## Quadrants

| Quadrant | RS-Ratio | RS-Momentum | Reading |
| --- | --- | --- | --- |
| Leading | above 100 | above 100 | Strong relative strength and still improving. |
| Weakening | above 100 | below 100 | Still strong, but relative momentum is fading. |
| Lagging | below 100 | below 100 | Weak relative strength and still deteriorating. |
| Improving | below 100 | above 100 | Still weak, but relative momentum is turning up. |

Clockwise rotation is the canonical reading: Leading → Weakening → Lagging → Improving → Leading.

## Scope and limits

- **Scope:** comparing several assets against a common benchmark and tracking relative rotation over time.
- **Limits:** sensitive to lookback window, smoothing, and normalisation; benchmark choice changes the picture; relative performance is not absolute return; quadrant transitions can whipsaw and are not a forecast.

## See also

- [Financial Data Visualization Catalog](/view.html?p=notes/technica/finance/visual-projection/readme.md) — the catalog master.
- [Financial Data Visualization Playground](/corpus/notes/epistemica/playground/financial-visualization-playground.html#rrg) — live RRG with editable data.
- [Technical Analysis](/view.html?p=notes/technica/finance/technique/technical-analysis.md) — chart reading as a technique.
- [Momentum Investing](/view.html?p=notes/technica/finance/technique/momentum-investing.md) — momentum and relative strength in investing.
- [Sector Rotation](/view.html?p=notes/technica/finance/technique/readme.md) — sector rotation in the technique catalogue.

## References

- RRG Research. *Relative Rotation Graphs*. https://www.rrgresearch.com/
- https://en.wikipedia.org/wiki/Relative_strength
