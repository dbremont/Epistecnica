---
tags: [note, finance, quantitative-finance, technique]
---

# Factor Model

> A factor model explains the cross-section of asset returns through a small set of common factors. The note records the model families, the evidence for them, and the recurring ways they fail.

A factor is a common source of return: a characteristic, a macro variable, or a statistical component that explains why a group of assets moves together. A factor model decomposes returns into factor exposures and idiosyncratic residuals.

## Model Families

| Factor Model | Return Model / Portfolio Construction | Annual Return | S&P 500 Approx. Return | Alpha (Excess Return) |
| --- | --- | --- | --- | --- |
| CAPM (Market Model) | $R = R_f + \beta(R_m - R_f)$ | ~10.0% | ~10.0% | 0.0% |
| Fama-French 3 Factor | Market + Size + Value | ~11.0% | ~10.0% | +1.0% |
| Fama-French 5 Factor | Market + Size + Value + Profitability + Investment | ~11.5% | ~10.0% | +1.5% |
| Carhart 4 Factor | FF3 + Momentum | ~12.0% | ~10.0% | +2.0% |
| Quality Factor Model | High ROE + High margins + Low leverage | ~11.5% | ~10.0% | +1.5% |
| Value Factor Model | Low P/E + Low P/B + High FCF yield | ~11.0% | ~10.0% | +1.0% |
| Momentum Factor Model | Past 12-month winners | ~12.5% | ~10.0% | +2.5% |
| Low Volatility Factor Model | Lowest beta/volatility stocks | ~11.0% | ~10.0% | +1.0% |
| Multi-Factor Model | Value + Quality + Momentum + Low Risk | ~12.0% | ~10.0% | +2.0% |

## Evidence

| Period / Event | Factor Model | Expected Behavior | What Happened | Result |
| --- | --- | --- | --- | --- |
| 1998–2000 Dot-com bubble | Value (HML) | Cheap stocks outperform expensive stocks | Investors preferred internet/growth companies regardless of valuation | Value had one of its worst historical periods |
| 2010–2021 Growth dominance | Value + Quality | Cheap profitable companies should outperform | Low interest rates increased value of future growth cash flows | Growth stocks dominated |
| 2020 COVID crash | Low volatility | Stable companies should fall less | Market panic affected almost everything | Many low-volatility strategies underperformed temporarily |
| 2020–2021 Momentum crash | Momentum | Winners continue winning | Extreme reversal: previous winners collapsed | Momentum portfolios suffered large losses |
| 2008 Financial Crisis | Many factors | Diversification should reduce risk | Systemic financial shock hit many assets together | Factor correlations increased |
| 2022 Inflation shock | Growth/value models | Historical relationships persist | Interest rates rose rapidly | Long-duration growth stocks crashed |
| 2023–2024 AI rally | Value / traditional factors | Fundamentals dominate | Investors paid extreme premiums for AI expectations | Expensive technology stocks outperformed |

## Factor Model Failures

> Factor failures are not random. They cluster in macro regimes, in crowded valuations, in factor momentum and reversal, and in volatility and liquidity shocks. The patterns are easier to describe than to time.

### 1. Macro-Regime Patterns

Each factor tends to struggle in specific economic environments. The relationships are intuitive and fairly consistent:

| Factor | Typically struggles when… | Recent example |
| --- | --- | --- |
| **Value** | Long periods of falling interest rates, low inflation, and slow GDP growth. Growth stocks get bid up on distant cash flows. | 2017–2020: lowest rates in history, value massively underperformed. |
| **Momentum** | Sharp market regime shifts—especially rapid reversals from a bear market low or a sector rotation. Momentum gets whipsawed. | March–April 2020: value stocks suddenly ripped higher, momentum crashed. |
| **Low Volatility** | Strong, broad-based bull markets driven by speculative risk appetite (often after recessions). Low‑vol stocks get left behind. | 2020–2021: “meme stock” mania, low‑vol underperformed. |
| **Quality** | When highly profitable companies become very expensive and mean‑revert, or when low‑quality junk rallies hardest (early cycle). | 2009: lowest-quality stocks roared back from the financial crisis. |

**Pattern:** Factor failures are often clustered in specific macro backdrops. A value crash rarely happens in a high‑inflation, rising‑rate world; momentum rarely crashes outside of sharp turning points.

---

### 2. Factor Crowding and Valuation Extremes

Every factor can become a victim of its own success. As a factor becomes popular (e.g., through ETFs, quant funds), its valuations get stretched, and forward returns decline. This shows up as:

- **Spread extremes**: The valuation gap between the cheapest and most expensive stocks widens far beyond historical norms (Value). Momentum stocks’ price trends become parabolic. Low‑vol stocks trade at P/E premiums.
- **Flows and fund concentration**: Academic research shows that when a factor becomes heavily owned by active managers, its subsequent returns are significantly lower (crowding effect).
- **Reversal after extreme drawdowns/run‑ups**: A factor that has suffered a 10‑year drought (like Value in 2020) often delivers strong recovery, while one with a decade of outperformance (Growth) often cools off.

**Pattern:** Long periods of poor performance often follow periods of extreme popularity and stretched valuations. The *duration* of the failure is correlated with how extreme the starting point was.

---

### 3. Factor Momentum and Factor Reversal

Factors themselves exhibit momentum over intermediate horizons (6–12 months) and reversal over long horizons (3–5 years). That means:

- **Factor momentum**: A factor that has worked well recently tends to keep working for a while, and a failing factor tends to keep failing. This makes drawdowns persistent.
- **Factor reversal**: Over multi‑year periods, extreme factor returns tend to mean‑revert. This creates the classic “value investor capitulation” moment just before a rebound.

Many quant funds actually use **factor momentum** as a signal to tilt their portfolios, but this is a different layer on top of a stock‑selection model and comes with its own whipsaw risks.

---

### 4. Volatility-Regime Patterns

Factor failures often coincide with volatility spikes. For example:

- Momentum and Low Vol both tend to suffer when the VIX jumps suddenly, because correlations go to 1 and the market moves violently against previous trends.
- Quality and Value sometimes hold up better during such spikes (depending on the nature of the shock), but not always.

The “Quant Quake” of August 2007 and the March 2020 crash are textbook cases: multi‑factor portfolios got hit hard as leverage was unwound and correlations surged. This is a pattern: factor failures cluster around **liquidity crises**.

---

### 5. Can These Patterns Avoid Failures?

This is the million‑dollar question. The patterns are real but *ex‑ante* timing is extremely difficult for a few reasons:

- **Small sample size**: There have been only a few true regime shifts (2000, 2008, 2020, 2022). Fitting a timing model to a handful of events is a recipe for overfitting.
- **Fuzzy boundaries**: You can see that “value struggles when rates fall,” but rates can fall for a decade, and you’d have been out of value the whole time—missed the eventual snapback. The pattern is directionally correct, but not precise enough to trade on.
- **Lags and false signals**: Factor valuations can stay extreme for years before mean‑reverting. Crowding can unwind slowly, then violently. A timing signal that gets you out too early (or too late) often does more harm than good.

Most successful practitioners therefore **accept factor failures as a cost of doing business** and rely on:

- **Factor diversification**: Combining uncorrelated factors ensures you’re rarely losing on all fronts at once.
- **Equal‑weight/symmetric rebalancing**: Automatically buys factors when they are down, which embeds a mild implicit timing benefit without explicit forecasting.
- **Discipline**: Knowing these patterns exist helps you stay invested during drawdowns, because you understand *why* your portfolio is underperforming and that it’s historically normal.

---

### Bottom Line

Factor failures are not random; they follow regimes of macro, valuation and volatility. But those patterns are far easier to describe in hindsight than to forecast in real time. A multi-factor model protects by spreading bets across factors that tend to fail at different times; a factor-timing overlay is possible but often introduces more problems than it solves.

## References

- [Technique](/view.html?p=notes/technica/finance/quantitative-finance/technique/readme.md)
- [Quantitative Finance](/view.html?p=notes/technica/finance/quantitative-finance/quantitative-finance.md)
- [Bibliography](/view.html?p=notes/technica/finance/quantitative-finance/readme.md#sec-bibliography)
- [Fama–French factor models](https://www.sciencedirect.com/science/article/pii/0304405X93900235)
