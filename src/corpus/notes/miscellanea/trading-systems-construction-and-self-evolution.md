---
tags: [note]
---

# Trading Systems Construction and Self-Evolution

> A Principles-Driven Engineering Programme

## QA 

### What should be the guiding idea behind our thinking about the stock market and other financial markets?

> ...

### Which are the set of concepts useful to carry out this program?

- Ontological: What exists in the domain?
- Structural: How are its elements organized?
- Dynamic: How does the domain change?
- Epistemic: How do we acquire and validate knowledge?
- Evaluative: How do we determine whether something is useful?
- Technical: How do we act upon the domain?
- Evolutionary: How do our knowledge and systems improve over time?

- Ontology
- Ontololy Evolution
- Actor Space
- Interaction
- Contigency, Variablity, Quinitic Contigency 

- Dynamic:
  - Which are the feedbacks loops?
  - Which are the models for demand?
  - 
- Facet Interface:
 - Which external factors influence market behavior?
 - Fiscal cycles (tax payments, government spending, tax deadlines, etc.).

- Level of Reality: Market Regime, etc.

- Regularity  
- Fundamental or Meta Regularity
- Epistemic:
  - Regularity Extraction
  - Regularity Validation
  - Regularity Monitoring
  - Regularity Strength (Uncertantiy Reduction)
  - Regularity Space: Explanation, etc.
  - Regularity Evaluation: Is this `Regularity` useful in trading? Can we make money? What is the explanation (mechanism behind) this regularity? 
  - How to conduct experiments?
  - Actor Model: Firm Model, etc.

- Technical Action:
  - Risk Management
  - Reflection
  - Evolution: Epistemic, Technical
  - Which are the metrics to be tracking? How to design a system to record `history` to guide reflection and evaluation?
  - Trading Action: Type, Evaluation, Etc.
  - 

- Benchmarks
  - How to study the performance of others actors?
  - ...

| Domain | Fundamental concepts | Central question |
|---|---|---|
| Ontology | Ontology, Ontology Evolution, Entity, Attribute, Relation, State | What exists? |
| Structure | Actor Space, Market Structure, Institutional Structure, Network | How is the domain organized? |
| Interaction | Interaction, Transaction, Exchange, Influence, Dependency | How do elements affect one another? |
| Dynamics | State Transition, Process, Feedback, Equilibrium, Disequilibrium, Cycles | How does the domain evolve? |
| Environment | External Factors, Constraints, Perturbations, Exogenous Variables | What influences the system from outside? |
| Regimes | Market Regime, State Space, Transition, Regime Change | Under what conditions does the system operate? |
| Epistemology | Observation, Measurement, Regularity Extraction, Explanation, Validation, Uncertainty | What can we know? |
| Evaluation | Utility, Predictive Power, Economic Value, Robustness, Generalization | Is our knowledge useful? |
| Decision | Objective, Preference, Decision Rule, Optimization, Allocation | What should we do? |
| Technical Action | Strategy, Execution, Risk Management, Control, Automation | How do we act? |
| Reflection | History, Performance Attribution, Diagnostics, Postmortem, Learning | What can we learn from our actions? |
| Evolution | Epistemic Evolution, Technical Evolution, Adaptation, Experimentation | How do we improve? |
| Governance | Constraints, Invariants, Permissions, Safety Conditions, Deployment Controls | What must never be violated? |
| Benchmarks | Reference Models, Baselines, Competitors, Performance Comparisons | How do we compare? |

### What is the organizing principle of action in a trading system?

- Trading Action 
- Trading Signal
- Justifiation  (Grounding)
- Trading Operation Itself: Risk Management, Positioning Sizing, How to operate with a level of uncertaintly?
-  (Which are the regularities of the technique itself?)  Operation in a Partially Observable, Stochastic, Quasi-Open Environment:  Which are the principle of action (given a level of grounding level) needed to over the long run  generate value? See Kelly Criterion, etc.


- Seems Justification (Grounding) is  a stochstic charactization, and potential future states; tarding is always about - given a structure of sothcasticity and its dynamics,  how does a oeprational practice allow us to make money in this alwasy moving watters.

### How do trading signals emerge? How can a market regularity be transformed into an actionable trading signal?

> ...

### How to Think About Uncertainty in Financial Markets? 

### How to Think About Causality in Financial Markets?

### How to evaluate or get market information? What firms reaports really means (accounting, revenew, etc)?

### What grounds the correctness of trading actions?

> Trading actions cannot be evaluated solely in terms of their own execution or outcomes. Where does their correctness originate? What is its locus within the anatomy and genesis of a trading action?

> **Note:** The correctness of a trading action cannot be established in terms of the action itself. It must be established in terms of the grounds that justify it (Generality). These grounds include the relevant generalizations, observed regularities, underlying mechanisms, and trading principles.

> In other words, we do not evaluate trading actions in isolation; we evaluate the mechanisms and structures that generate them. The central question is: **What generates this action, and what makes that generator valid?**

> **Note on the meaning of generator:** By *generator*, I mean the underlying decision-generating structure that connects market regularities and their explanatory mechanisms to a particular trading action. It accounts for why the action is warranted, why it is selected under the given conditions, and what expected value or outcome justifies selecting it.

### What is the anatomy of a Justification?

> Justification -> Action  
> ...

### How to build a history recording system?

- How to log the justification for a trading action? Let say that i want to take a position on ATN? How to log that?

### Should the performance of a trading agent be evaluated solely on the accuracy of its model in characterizing the contingent structure of market reality, or should its evaluation also account for the operational protocol through which that model is translated into trading actions?

## References

- Almgren, R., & Chriss, N. (2001). Optimal execution of portfolio transactions. *Journal of Risk*, 3(2), 5–39.
- Angelopoulos, A. N., & Bates, S. (2023). Conformal prediction: A gentle introduction. *Foundations and Trends in Machine Learning*, 16(4), 494–591.
- Arnott, R., Harvey, C. R., & Markowitz, H. (2019). A backtesting protocol in the era of machine learning. *Journal of Financial Data Science*, 1(1), 64–74.
- Avellaneda, M., & Stoikov, S. (2008). High-frequency trading in a limit order book. *Quantitative Finance*, 8(3), 217–224.
- Bailey, D. H., Borwein, J. M., López de Prado, M., & Zhu, Q. J. (2016). The probability of backtest overfitting. *Journal of Computational Finance*, 20(4), 39–69.
- Bailey, D. H., & López de Prado, M. (2014). The deflated Sharpe ratio: Correcting for selection bias, backtest overfitting, and non-normality. *Journal of Portfolio Management*, 40(5), 94–107.
- Cartea, Á., Jaimungal, S., & Penalva, J. (2015). *Algorithmic and high-frequency trading*. Cambridge University Press.
- Chan, E. P. (2013). *Algorithmic trading: Winning strategies and their rationale*. Wiley.
- Cheng, B. H. C., de Lemos, R., Giese, H., Inverardi, P., & Magee, J. (2009). Software engineering for self-adaptive systems: A research roadmap. In *Software engineering for self-adaptive systems* (LNCS 5525, pp. 1–26). Springer.
- Cont, R., Kukanov, A., & Stoikov, S. (2014). The price impact of order book events. *Journal of Financial Econometrics*, 12(1), 47–88.
- Dawid, A. P. (1984). Statistical theory: The prequential approach. *Journal of the Royal Statistical Society: Series A*, 147(2), 278–292.
- Gama, J., Žliobaitė, I., Bifet, A., Pechenizkiy, M., & Bouchachia, A. (2014). A survey on concept drift adaptation. *ACM Computing Surveys*, 46(4), 1–37.
- Grinold, R. C., & Kahn, R. N. (2000). *Active portfolio management* (2nd ed.). McGraw-Hill.
- Harvey, C. R., Liu, Y., & Zhu, H. (2016). …and the cross-section of expected returns. *Review of Financial Studies*, 29(1), 5–68.
- Kirilenko, A., Kyle, A. S., Samadi, M., & Tuzun, T. (2017). The flash crash: High-frequency trading in an electronic market. *Journal of Finance*, 72(3), 967–998.
- Leveson, N. G. (2011). *Engineering a safer world: Systems thinking applied to safety*. MIT Press.
- López de Prado, M. (2018). *Advances in financial machine learning*. Wiley.
- Nygard, M. T. (2018). *Release it! Design and deploy production-ready software* (2nd ed.). Pragmatic Bookshelf.
- Shalev-Shwartz, S. (2012). Online learning and online convex optimization. *Foundations and Trends in Machine Learning*, 4(2), 107–194.
- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.
- U.S. Securities and Exchange Commission. (2013). *In the matter of Knight Capital Americas LLC* (Order instituting administrative and cease-and-desist proceedings, Release No. 34-70694).
- Vovk, V., Gammerman, A., & Shafer, G. (2005). *Algorithmic learning in a random world*. Springer.
- [Trading](/view.html?p=notes/technica/finance/trading/readme.md) — the execution practice a trading system realizes: tasks, techniques, interfaces, controls and reviews.
- [Quantitative Trading (QT)](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the systematic, data-driven strategy workflow.
- [Technical Analysis (TA)](/view.html?p=notes/technica/finance/technique/technical-analysis.md) — the price-and-volume timing technique.
- [On the Rational Use of Technical Analysis](/view.html?p=notes/technica/finance/technique/an-essay-on-the-rational-use-of-technical-analysis.md) — the epistemic bounds of technical signals.
- [Quantitative Finance](/view.html?p=notes/technica/finance/modelling.md) — the modelling shelf the system's signal and pricing models draw on.
- [Phenomenology](/view.html?p=notes/technica/finance/phenomenology/readme.md) — the market as the phenomenon the system observes and acts on.
- [Risk](/view.html?p=notes/technica/finance/risk/readme.md) — the exposure and limits the system enforces.
- [Computational Financial Agent (CFA)](/view.html?p=notes/technica/finance/modelling/computational-financial-agent.md) — the computational-agent reading of a trading system.
- [Relational Observation](/view.html?p=notes/technica/finance/observation/relational-observation.md) — the market record the system reads and reconstructs.
- [Finance Technique](/view.html?p=notes/technica/finance/readme.md) — the parent finance shelf.
- [Meta Tecnica](/view.html?p=notes/technica/meta/tecnica.md) — the scope, vocabulary and account of technique in the technica corpus.
- [Technique](/view.html?p=notes/technica/meta/technique.md) — the concept of technique and the forms of technical change.
- [Technical Element](/view.html?p=notes/technica/meta/technical-element.md) — the element account the construction is decomposed against.
- [Technical Activity](/view.html?p=notes/technica/meta/technical-activity.md) — the situated bundle of technical acts.
- [Robustness](/view.html?p=notes/technica/computation/system/design/robustness.md) — designing a system to keep operating under perturbation.
- [Monitoring](/view.html?p=notes/technica/computation/system/evaluation/monitoring.md) — observing a running system's state and behaviour.
- [Quality Control](/view.html?p=notes/technica/computation/system/evaluation/quality-control.md) — the routine checks that hold output to standard.
- [Change Request](/view.html?p=notes/technica/general/change-request.md) — controlled, recorded modification of a system.
- [Cybernetics](/view.html?p=notes/technica/cybernetic/cybernetics.md) — the control-and-communication frame the self-evolving system sits in.
- [Control Theory](/view.html?p=notes/technica/cybernetic/control-theory.md) — feedback, stability and regulation.
- [Control System](/view.html?p=notes/technica/cybernetic/control-system.md) — the system that steers another through measurement and action.
- [Feedback Loop](/view.html?p=notes/technica/cybernetic/feedback-loop.md) — the loop through which outcomes adjust the next action.
- [Adaptative](/view.html?p=notes/technica/cybernetic/adaptative.md) — adaptation as a cybernetic property.
- [Reinforcement Learning (RL)](/view.html?p=notes/technica/cybernetic/reinforcement-learning-rl.md) — learning from interaction with an environment.
- [Adaptation](/view.html?p=notes/epistemica/meta/guidance/adaptation.md) — adaptation as ontic guidance.
- [Self-Organization](/view.html?p=notes/epistemica/meta/guidance/self-organization.md) — order arising without central command.
- [Complex Adaptative Systems (CAS)](/view.html?p=notes/epistemica/complexity/complex-adaptative-systems-cas.md) — systems whose parts adapt and co-evolve.
- [Evolutionary Computation](/view.html?p=notes/epistemica/optimization/evolutionary-computation.md) — variation and selection as an engineering search.
- [Evolutionary Explanation](/view.html?p=notes/epistemica/meta/theory/evolutionary-explanation.md) — what an evolutionary account claims.
- [Validation](/view.html?p=notes/epistemica/validation/validation.md) — the master note on what makes a model's claims warranted.
- [Calibration](/view.html?p=notes/epistemica/validation/calibration.md) — calibration as a distinct validation practice.
- [Probability Model Validation](/view.html?p=notes/epistemica/validation/probability-model-validation.md) — testing probabilistic claims.
- [Experimental Design](/view.html?p=notes/epistemica/observation/experimental-design.md) — allocating conditions before the test.
- [Observation & Data Representation](/view.html?p=notes/epistemica/observation/readme.md) — turning a world state into usable data.
- [Falsifiability](/view.html?p=notes/epistemica/meta/guidance/principle/falsifiability.md) — the principle that a claim must risk refutation.
- [Decision Making](/view.html?p=notes/epistemica/inference/decision/decision-making.md) — choosing among actions under uncertainty.
- [Risk](/view.html?p=notes/epistemica/inference/decision/risk.md) — the decision-theoretic reading of risk.
- [Price](/view.html?p=notes/technica/finance/phenomenology/price.md) — the observable the field is about: what a price is, value, dynamics, information content and measurement limits.
- [Stock Price](/view.html?p=notes/technica/finance/phenomenology/stock-price.md) — the equity case of the price observable.
- [Financial Market](/view.html?p=notes/technica/finance/phenomenology/financial-market.md) — the market ontology: market space, investment mechanisms, actors, processes and documented regularities.
- [Stock Market](/view.html?p=notes/technica/finance/phenomenology/stock-market.md) — the equity market instance: index, alpha generation, primitives and derived concepts.
- [Bond Market](/view.html?p=notes/technica/finance/phenomenology/bond-market.md) — the fixed-income market instance: its state, dynamics and phenomena.
- [Bitcoin Market](/view.html?p=notes/technica/finance/phenomenology/bitcoin-market.md) — the crypto market instance: ontic decomposition, organising phenomena and readings.
- [Observation](/view.html?p=notes/technica/finance/observation/readme.md) — what the field observes and how it is represented before any model.
- [Research](/view.html?p=notes/technica/finance/modelling/research.md) — the open questions and research agenda of quantitative finance, including trading-system design.
- [Factor Model](/view.html?p=notes/technica/finance/modelling/technique/factor-model.md) — factor-model families, evidence and failure modes.
- [Quantitative Finance Technique Catalogue](/view.html?p=notes/technica/finance/modelling/technique/readme.md) — the modelling shelf's technique catalogue.
- [Finance Technique Catalogue](/view.html?p=notes/technica/finance/technique/readme.md) — techniques shared across the finance activity shelves.
- [Momentum Investing](/view.html?p=notes/technica/finance/technique/momentum-investing.md) — buying recent winners and selling recent losers on the assumption of continuation.
- [Short](/view.html?p=notes/technica/finance/technique/short.md) — short selling as a technique for profiting from price declines.
- [Investment](/view.html?p=notes/technica/finance/investment/readme.md) — the allocation activity that decides what to hold and how to weight it.
- [Barbell Strategy](/view.html?p=notes/technica/finance/investment/barbell-strategy.md) — pairing a protected core with a capped-loss convex sleeve.
- [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) — the institutions, actors, markets and instruments of finance.
- [Finance — Tecnoscience](/view.html?p=notes/technica/production/industry/finance/finance-tecnoscience.md) — the technical-domain reading of the finance industry.
- [Share](/view.html?p=notes/technica/production/industry/finance/asset/share.md) — the equity instrument the stock market trades.
- [Financial Economics](/view.html?p=notes/miscellanea/discipline/economy/financial.md) — the discipline that studies asset pricing, market efficiency and financial risk.
- [Behavioral Economics](/view.html?p=notes/miscellanea/discipline/economy/behavioral.md) — the discipline reading psychological factors in economic decisions and markets.
- [Finance](/view.html?p=notes/social/dynamic/finance/readme.md) — the social reading of finance as a dynamic social process.
- [Market](/view.html?p=notes/social/coordinator/market/market.md) — the market as a social element and coordination mechanism.
- [Auction](/view.html?p=notes/social/coordinator/market/auction.md) — the market mechanism that matches bids and offers and forms price.
- [State Space](/view.html?p=notes/social/coordinator/market/state/state-space.md) — the state space in which market states and transitions are represented.
- [Stock Market (social instance)](/view.html?p=notes/social/coordinator/market/instance/finantial/stock-market.md) — the social-element instance reading of the stock market.
- [Financial Market (social instance)](/view.html?p=notes/social/coordinator/market/instance/finantial/financial-market.md) — the social-element instance reading of the financial market.
- [Commodity Trading System](/view.html?p=notes/social/coordinator/market/instance/commodity/commodity-trading-system.md) — the exchanges and venues through which commodities trade internationally.
- [Social Element](/view.html?p=notes/social/meta/social-element.md) — the root type the market instance falls under.
- [Social Ontology](/view.html?p=notes/social/meta/social-ontology.md) — the substantive ontology that fills the root type.
- [Regularity](/view.html?p=notes/epistemica/meta/theory/regularity.md) — the invariance across cases that every epistemic claim asserts or describes.
- [Explanation](/view.html?p=notes/epistemica/meta/theory/explanation.md) — connecting observable effects to an intelligible underlying structure.
- [Modelling](/view.html?p=notes/epistemica/meta/theory/modelling.md) — identifiability, observational equivalence and equifinality in models.
- [Causality](/view.html?p=notes/epistemica/causality/causality.md) — the scope of causal claims and evidence.
- [Statistical Hypothesis Testing](/view.html?p=notes/epistemica/validation/statistical-hypothesis-testing.md) — testing claims about a population against data.
- [Goodness-of-Fit](/view.html?p=notes/epistemica/validation/goodness-of-fit.md) — testing whether a model's distribution matches the observations.
- [Confidence Interval](/view.html?p=notes/epistemica/validation/confidence-interval.md) — the procedure-coverage reading of interval estimates.
- [P-Value](/view.html?p=notes/epistemica/validation/p-value.md) — the null-distribution reading of significance and its limits.
- [Time Series](/view.html?p=notes/epistemica/inference/practice/time-series.md) — the limits of time-series forecasting: non-stationarity, regime shifts and reflexivity.
- [State Estimation](/view.html?p=notes/epistemica/inference/state-estimation.md) — estimating the state of a system from partial observations.
- [Relational Observation](/view.html?p=notes/epistemica/observation/relational-observation.md) — establishing a fact from its relations with observable phenomena.
- [Experimental Method](/view.html?p=notes/epistemica/observation/experimental-method.md) — the routines by which a system is made to yield observations.
- [Antifragility](/view.html?p=notes/epistemica/meta/guidance/antifragility.md) — the property of gaining from volatility, stress and disorder.
- [Extreme Event](/view.html?p=notes/epistemica/complexity/extreme-event.md) — rare, high-impact occurrences that test a system's response capacity.
- [Emergence](/view.html?p=notes/epistemica/meta/nature/emergence.md) — order and properties arising from interacting parts.
- [Change](/view.html?p=notes/epistemica/meta/nature/change.md) — the natural-ontology reading of change and dynamics.
- [Self-Optimizing System](/view.html?p=notes/technica/computation/system/design/self-optimizing-system.md) — software that adapts and optimises itself from workload patterns.
- [Fault-Tolerant Design](/view.html?p=notes/technica/computation/system/design/fault-tolerant-design.md) — designing systems to keep operating under partial failure.
- [Low-Latency Software Design](/view.html?p=notes/technica/computation/system/programming/low-latency-software-design.md) — performance and latency idioms for execution-critical software.
- [Benchmarking](/view.html?p=notes/technica/computation/system/evaluation/benchmarking.md) — designing experiments and criteria to compare system performance.
- [Latency](/view.html?p=notes/technica/computation/system/evaluation/performace/latency.md) — measuring and evaluating the time a system takes to respond.
- [Viable System Model (VSM)](/view.html?p=notes/technica/cybernetic/viable-system-model-vsm.md) — the cybernetic model of an autonomous system that adapts and survives.
- [Markov Decision Processes (MDP)](/view.html?p=notes/technica/cybernetic/markov-decision-processes-mdp.md) — sequential decision-making under uncertainty.
- [Model Predictive Control (MPC)](/view.html?p=notes/technica/cybernetic/model-predictive-control-mpc.md) — planning and control by repeatedly solving a finite-horizon optimisation.
- [Reliability Engineering](/view.html?p=notes/miscellanea/discipline/engineering/reliability-engineering.md) — making failure a design variable across a system's life.
- [An Essay on Pattern, Prediction, Randomness and Explanation](/view.html?p=notes/miscellanea/an-essay-on-pattern-prediction-randomness-and-ex.md) — pattern, randomness and explanation in prediction.
- [Modeling the Effects of Skill and Luck on Outcomes](/view.html?p=notes/miscellanea/modeling-the-effects-of-skill-and-luck-on-outcomes.md) — separating skill from luck in performance outcomes.
- [A Guide to Times Series Regime Change](/view.html?p=notes/technica/autoregia/personal/a-guide-to-times-series-regime-change.md) — detecting and modelling regime change in time series.
- [A Guide to Wealth Preservation](/view.html?p=notes/technica/autoregia/personal/a-guide-to-wealth-preservation.md) — preserving capital under high variability and uncertainty.
- [User-System Interaction Event Stream](/view.html?p=notes/miscellanea/user-system-interaction-event-stream.md) — modelling user-system interactions as an observable event stream.
- [A Guide to Modelling Economic Reality](/view.html?p=notes/miscellanea/a-guide-to-modelling-economic-reality.md) — forecasting, causal effects and scenario analysis in economic models.
- [Quasi-Open Interaction Field](/view.html?p=notes/epistemica/meta/nature/quasi-open-interaction-field.md) — a segment of reality whose entities interact and can come and go.
- [Event Stream](/view.html?p=notes/epistemica/meta/nature/event-stream.md) — the abstract manifestation of a portion of reality as a stream of events.
- [Segment](/view.html?p=notes/epistemica/meta/nature/segment.md) — an epistemically constructed cut on the ontic substrate that fixes analytical scope and resolution.
- [Event](/view.html?p=notes/epistemica/meta/nature/event.md) — the realization of a possibility within a specific coordinate of time and space.
- [Interaction](/view.html?p=notes/epistemica/meta/nature/interaction.md) — relations and dynamic dependencies among entities.
- [Ontology](/view.html?p=notes/epistemica/meta/nature/ontology.md) — the categories, structures and principles of what exists.
- [System](/view.html?p=notes/epistemica/meta/nature/system.md) — a bounded set of interacting components used to represent a target of study.
- [State](/view.html?p=notes/epistemica/meta/theory/state.md) — a formalism representing a snapshot of a piece of reality.
- [Reality](/view.html?p=notes/epistemica/meta/nature/reality.md) — the ontic substrate that segments and models are cut from.
- [Dynamic](/view.html?p=notes/epistemica/meta/nature/dynamic.md) — the reading of change and evolving structure.
- [Non-linear System](/view.html?p=notes/epistemica/meta/nature/non-linear-system.md) — systems whose behaviour is not a linear combination of their parts.
- [Endogeneity](/view.html?p=notes/epistemica/meta/nature/endogeneity.md) — variables determined within the system rather than externally.
- [Bifurcation](/view.html?p=notes/epistemica/meta/nature/bifurcation.md) — a qualitative change in a system's regime as a parameter crosses a threshold.
- [Event-Based Representation](/view.html?p=notes/epistemica/representation/event.md) — recording state changes as tagged events and sequences of events.
- [Stochastic Process](/view.html?p=notes/epistemica/inference/process/stochastic-process.md) — a family of random variables indexed by time that models evolving uncertainty.
- [Hawkes Process](/view.html?p=notes/epistemica/inference/process/hawkes-process.md) — a self-exciting point process for event streams with feedback.
- [Marked Point Process](/view.html?p=notes/epistemica/inference/process/marked-point-process.md) — a point process whose events carry additional attributes.
- [Discrete-Event Simulation](/view.html?p=notes/epistemica/singular/discrete-event-simulation.md) — simulating a system as a sequence of discrete events in time.
- [User-System Interaction Log Stream](/view.html?p=notes/miscellanea/user-system-interaction-log-stream.md) — the logged interaction record as an event stream for system analysis.
- [Event-Driven Architecture](/view.html?p=notes/technica/computation/system/design/event-driven-architecture.md) — components communicating through asynchronous events.
- [Event Sourcing Pattern](/view.html?p=notes/technica/computation/system/programming/event-sourcing-pattern.md) — storing an object's state as a sequence of events.
- [Stream](/view.html?p=notes/technica/computation/representation/stream.md) — sequences of data elements made available over time.
- [Stream System](/view.html?p=notes/technica/computation/distributed-computing/stream-system.md) — the computational system that processes and joins continuous data streams.
