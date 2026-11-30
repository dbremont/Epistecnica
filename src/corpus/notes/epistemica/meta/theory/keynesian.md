---
tags: [note, epistemology, theory, economics]
qa:
  - Is IS–LM a summary of the General Theory, or a reconstruction that restores the equilibrium economics Keynes was writing against?
  - Does underemployment equilibrium depend on sticky money wages, or does the General Theory's argument survive fully flexible wages?
  - Is the multiplier a behavioural relation, a short-run accounting identity, or a policy rule of thumb?
  - What does "Keynesian" name today — the 1936 book, the neoclassical synthesis, or the new Keynesian research programme?
---

# Keynesian Theory

> **Keynesian theory** is the macroeconomics that makes aggregate demand, rather than supply-side adjustment, the determinant of output and employment in the short run, and that treats investment and the demand for money as decisions taken under uncertainty rather than as solutions to a known optimisation problem.

> The label covers three different things: Keynes's own argument in *The General Theory of Employment, Interest and Money* (1936), the **IS–LM** model that Hicks and Hansen built from it, and the modern Keynesian research programmes. This note keeps them apart — the formal model is a reconstruction, not the text.

## Effective demand

The classical position Keynes attacked is Say's law: supply creates its own demand, so a general glut is impossible and persistent unemployment must come from some friction. Keynes replaced the proposition with a theory of **effective demand**.

Firms decide employment $N$ before they know what they will sell. Keynes wrote an aggregate supply function $Z(N)$ — the proceeds that would make it worth employing $N$ — and an aggregate demand function $D(N)$ — the proceeds firms expect at that employment. Equilibrium occurs where the two meet:

$$
D(N^*) = Z(N^*)
$$

The value of demand at that point is the **effective demand**, and it determines employment. The labour market does not set $N$; it accommodates whatever $N^*$ the demand for output supports. If $D(N)$ is too low, the economy settles below full employment and stays there.

For a closed economy the demand side is the familiar accounting identity:

$$
Y = C + I + G
$$

What makes the identity a theory is the behaviour assigned to each term — consumption rising less than proportionally with income, investment driven by expected returns and the rate of interest, and government spending treated as a decision rather than as a residual.

## The General Theory's core

### Consumption and the multiplier

Consumption is a stable function of current disposable income:

$$
C = C_0 + c\,(Y - T), \qquad 0 < c < 1
$$

with $C_0$ autonomous consumption and $c$ the marginal propensity to consume. An autonomous increase in spending then raises income by more than the initial amount:

$$
k = \frac{1}{1 - c}, \qquad \Delta Y = k\,\Delta G
$$

Richard Kahn had formalised the multiplier in 1931; Keynes made it the link between an initial expenditure and total output. With a proportional income tax at rate $t$ the closed-economy multiplier becomes

$$
k = \frac{1}{1 - c(1 - t)}
$$

The derivation assumes spare capacity, fixed prices and a closed economy. Under full employment the extra demand raises prices rather than output, which is where the later **AD–AS** apparatus begins.

### Investment: the marginal efficiency of capital and animal spirits

Investment is the volatile term. Keynes defined the **marginal efficiency of capital** $\rho$ as the rate of discount that equates the present value of an asset's prospective yields $R_t$ to its supply price $P_s$:

$$
P_s = \sum_{t=1}^{n} \frac{R_t}{(1 + \rho)^t}
$$

Investment proceeds while $\rho > r$, the rate of interest. But the yields are expectations, not data, and Keynes insisted that the expectations are not a probability distribution over known outcomes. Decisions "can only be taken as the result of animal spirits — a spontaneous urge to action rather than inaction, and not as the outcome of a weighted average of quantitative benefits multiplied by quantitative probabilities." **Animal spirits** are the convention that keeps investment going when the calculation cannot.

This is the point at which the *Treatise on Probability* enters the economics: the future is not merely unknown but **uncertain** in a sense that no insurance market can cover.

### Liquidity preference

Keynes rejected the view that the interest rate is the price that equates saving and investment. The rate is instead the reward for **parting with liquidity** — the price of holding a bond rather than money. Money demand has three motives:

| Motive | Depends on | Meaning |
|---|---|---|
| **Transaction** | Income $Y$ | Money held to carry out planned purchases |
| **Precautionary** | Income $Y$ | Money held against unexpected payments |
| **Speculative** | Interest rate $r$ | Money held while waiting for the rate to move; the opportunity cost of holding bonds |

so that

$$
L(Y, r) = L_1(Y) + L_2(r), \qquad L_Y > 0,\; L_r < 0
$$

and the money market clears at $M/P = L(Y, r)$. Because the speculative demand falls as the rate rises, the interest rate becomes a monetary phenomenon rather than a real one, and monetary policy works through the terms on which liquidity is supplied.

### Underemployment equilibrium

The classical labour-market story has employment set where the real wage equals the marginal product of labour:

$$
\frac{W}{P} = MPN(L)
$$

Keynes's claim is that this condition can be satisfied at an employment level far below full employment, because the demand for output is insufficient to justify hiring more. The result is an **equilibrium with involuntary unemployment** — not a temporary disequilibrium that market forces will remove.

The mechanism is not simply sticky wages. Keynes argued in chapter 19 that flexible money wages need not restore employment: wage cuts reduce workers' incomes and demand, redistribute toward creditors, and can raise real debt burdens. The neoclassical synthesis later simplified the result into nominal rigidity, which is one reason the textbook Keynes and the book differ.

### The paradox of thrift

If households try to save more at every income, consumption falls, income falls, and the total saved may not rise at all. The paradox is the demand-side counterpart of the multiplier: in the aggregate, spending decisions are someone else's income, so a universal attempt to spend less can contract the economy rather than raise national saving.

## The formal model: IS–LM

John Hicks's "Mr. Keynes and the Classics" (1937) turned the *General Theory* into two equations, and Hansen's textbook made the diagram the standard language of post-war macroeconomics. It is the model most people mean by "Keynesian", and it is not Keynes's text.

**IS — goods-market equilibrium.** Output equals demand:

$$
Y = C_0 + c\,(Y - T) + I_0 - b\,r + G + NX
$$

which solves for the interest rate that clears the goods market at each $Y$; the curve slopes down because investment falls as $r$ rises.

**LM — money-market equilibrium.** Real money supply equals demand:

$$
\frac{M}{P} = L(Y, r) = kY - h\,r
$$

which slopes up because higher income raises transaction demand and therefore the rate that keeps money demand at the fixed supply.

Solving the pair gives the short-run equilibrium $(Y^*, r^*)$. The comparative statics reproduce the *General Theory*'s policy message: a rise in $G$ shifts IS right and raises $Y$ by the multiplier, while a rise in $M$ shifts LM right and lowers $r$.

**The liquidity trap.** If the speculative demand becomes perfectly elastic at a low rate — $h \to \infty$ in the linear form, $L_r \to -\infty$ in general — the LM curve is horizontal. Monetary expansion then cannot lower the rate further, and fiscal policy carries the whole burden. The condition is a limiting case, not a description of normal times, but it is the model's way of expressing Keynes's warning about monetary policy at the zero bound.

**Extensions.** The **AD–AS** framework adds a supply side and a price level; **Mundell–Fleming** opens the economy and adds the exchange rate; the **Phillips curve** adds inflation dynamics; **Calvo pricing** and the **new Keynesian Phillips curve** replace the fixed-price assumption with staggered adjustment. Each is a later construction on the IS–LM core.

## The Keynesian revolution

### The neoclassical synthesis

Samuelson's *Foundations* (1947) and the post-war textbooks combined IS–LM with Walrasian microeconomics: markets clear in the long run, but prices and wages are slow enough that demand management works in the short run. The Phillips curve (1958) appeared to give policy a stable trade-off between inflation and unemployment, and the synthesis became the common language of governments.

### Monetarism and the natural rate

Friedman's restatement of the quantity theory and his 1968 "The Role of Monetary Policy" attacked the trade-off: in the long run unemployment returns to its **natural rate**, and sustained demand expansion only produces inflation. The stagflation of the 1970s — rising prices with rising unemployment — was read as confirmation, and the fine-tuning version of Keynesianism lost its policy authority.

### New classical macroeconomics

Lucas's critique (1976) argued that the parameters of econometric policy models are not structural: agents change their behaviour when the policy rule changes. With rational expectations and market clearing, anticipated policy had no real effect in the models, and real business cycle theory pushed the argument further by making fluctuations supply-side.

### New Keynesian economics

From the 1980s, Mankiw, Romer, Akerlof, Yellen and others rebuilt Keynesian results on optimising foundations: monopolistic competition, menu costs, staggered contracts (Calvo 1983), efficiency wages and credit frictions. The result is the **new Keynesian** model — a dynamic stochastic general equilibrium system with sticky prices, a forward-looking IS curve and a new Keynesian Phillips curve — which became the mainstream central-bank framework before 2008 and returned to fiscal and liquidity questions after it.

### Post-Keynesian economics

Robinson, Davidson, Minsky and others kept what they take to be the real Keynes: **fundamental uncertainty** rather than risk, effective demand in the long run as well as the short, endogenous money created by bank lending, and an economy that may not tend to equilibrium at all. Minsky's financial-instability hypothesis extends the argument to the credit cycle. The school is heterodox, but its reading of the *General Theory* is a serious alternative to the synthesis, not a footnote to it.

**Kalecki** reached a theory of effective demand and the business cycle independently in the early 1930s, with a political economy of full employment that Keynes did not supply. The parallel is one of the strongest pieces of evidence that the demand principle was in the air rather than a single book's invention.

## Policy

- **Fiscal policy** is potent when there is slack: public spending and transfers raise effective demand by the multiplier, and automatic stabilisers do part of the work without a decision.
- **Monetary policy** works through liquidity preference and the rate, and reaches its limit at the liquidity trap or the zero bound.
- **Stabilisation** is the general prescription, but the 1970s showed that demand management without a supply-side and expectations analysis can produce inflation rather than employment.
- **The revival.** The 2008 crisis brought fiscal stimulus, quantitative easing and liquidity provision back to the centre, and the post-2010 austerity debate was fought largely over the size of the multiplier that the IS–LM core implies.

## Assessment

- **The demand principle survived; the model did not.** That output can be demand-determined in the short run is uncontested in policy. The specific apparatus — the consumption function, the mechanical marginal efficiency of capital, liquidity preference as a stable portfolio relation — was rebuilt or abandoned.
- **Uncertainty was the deeper contribution.** The *Treatise on Probability* and animal spirits describe a world where the future is not a known distribution. Modern finance and much of macroeconomics assume the opposite; the post-Keynesian critique is essentially the claim that they cannot.
- **IS–LM is a translation, not the text.** It made the book teachable and policy-relevant, and it made the rate of interest do work Keynes had assigned to expectations and liquidity. It is both indispensable and misleading.
- **The label is unstable.** "Keynesian" has meant the 1936 argument, the synthesis's demand management, the new Keynesian DSGE model, and the post-Keynesian alternative — programmes with different assumptions and different politics.
- **The policy record is double.** The post-war boom was built on demand management and full employment; the 1970s inflation discredited its fine-tuning reading; 2008 brought the fiscal and liquidity arguments back without settling how far the state can steer an open economy.

## See also

- [John Maynard Keynes](/view.html?p=notes/social/actor/private/persona/john-maynard-keynes-1st-baron-keynes.md) — the person and the political economy
- [The General Theory](/view.html?p=documents/books/keynes-1936-general-theory-employment-interest-money.md) — the source text in the corpus
- [A Treatise on Money](/view.html?p=documents/books/keynes-1930-treatise-money-macmillan.md) — the reconstruction that preceded it
- [Michał Kalecki](/view.html?p=notes/social/actor/private/persona/micha-kalecki.md) — the parallel discovery of effective demand
- [Great Depression](/view.html?p=notes/social/dynamic/crisis/great-depression.md) — the crisis the theory was written against
- [Macro Economic](/view.html?p=notes/miscellanea/discipline/economy/macroeconomia.md) — the discipline's shelf
- [Monetary System](/view.html?p=notes/social/coordinator/money/monetary-system.md) — money, liquidity and the interest rate
- [International Monetary System](/view.html?p=notes/social/coordinator/money/international.md) — the post-war order
- [Mr. Keynes and the Complexity](/view.html?p=documents/papers/biondo-2023-mr-keynes-complexity-general-theory.md) — the *General Theory* rebuilt as a sequential simulation

## References

- Keynes, J. M. (1936). *The General Theory of Employment, Interest and Money*. Macmillan. [Read in the corpus](/view.html?p=documents/books/keynes-1936-general-theory-employment-interest-money.md)
- Keynes, J. M. (1930). *A Treatise on Money* (2 vols.). Macmillan. [Read in the corpus](/view.html?p=documents/books/keynes-1930-treatise-money-macmillan.md)
- Hicks, J. R. (1937). Mr. Keynes and the "Classics": A suggested interpretation. *Econometrica, 5*(2), 147–159.
- Friedman, M. (1968). The role of monetary policy. *American Economic Review, 58*(1), 1–17.
- Patinkin, D. (1956). *Money, Interest, and Prices*. Row, Peterson.
- Phillips, A. W. (1958). The relation between unemployment and the rate of change of money wage rates in the United Kingdom, 1861–1957. *Economica, 25*(100), 283–299.
- Lucas, R. E. (1976). Econometric policy evaluation: A critique. *Carnegie-Rochester Conference Series on Public Policy, 1*, 19–46.
- Calvo, G. A. (1983). Staggered prices in a utility-maximizing framework. *Journal of Monetary Economics, 12*(3), 383–398.
- Kalecki, M. (1935). A macrodynamic theory of business cycles. *Econometrica, 3*(3), 327–344.
- Mankiw, N. G., & Romer, D. (Eds.). (1991). *New Keynesian Economics* (2 vols.). MIT Press.
- Woodford, M. (2003). *Interest and Prices: Foundations of a Theory of Monetary Policy*. Princeton University Press.
- Davidson, P. (1994). *Post Keynesian Macroeconomic Theory*. Edward Elgar.
- Minsky, H. P. (1986). *Stabilizing an Unstable Economy*. Yale University Press.
- Skidelsky, R. (1983–2000). *John Maynard Keynes* (3 vols.). Macmillan.
- Biondo, A. E. (2023; rev. 2026). *Mr. Keynes and the... Complexity! A suggested model for the General Theory* (arXiv:2303.00889). arXiv. [Read in the corpus](/view.html?p=documents/papers/biondo-2023-mr-keynes-complexity-general-theory.md)
