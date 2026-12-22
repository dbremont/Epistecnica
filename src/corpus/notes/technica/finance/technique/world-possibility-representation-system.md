---
tags: [note, technica, finance, technique, representation]
---

# World Possibility Representation System (WPRS)

> The **World Possibility Representation System (WPRS)** is a representational instrument that maps a current regime or **World Configuration** to the set of possible successor configurations, together with the transitions, mechanisms, conditions, evidence, assumptions and unknowns that connect them.

> Worlds are not predictions; they are instruments for asking. WPRS does not claim to know the probability of the future. It enumerates the possible worlds that the present could unfold into, tags each with what is known and what is unknown, orders them by materialisation possibility, and accumulates evaluation as the world writes itself into existence.

## Formulation

### What problem does the representation solve?

> A market participant needs to act under a future that is not known and for which no reliable probability law may exist. Point forecasts collapse the future into one path; probability distributions require a model of the data-generating process and its variance structure. WPRS answers a weaker and more operational question: **given the current configuration, which next worlds are possible, by which mechanisms could they be reached, and what evidence would tell us that one of them is materialising?**

> The output is not a prediction but a structured field for reasoning and decision: a map of possibilities that constrains action to the space of viable, survivable and defensible worlds rather than claiming to identify the winning one.

### What is a World Possibility Representation System?

> WPRS is a directed graph of **World Configurations** connected by **Transitions**. Each configuration is a relatively coherent, quasi-stable locus of interacting dynamics — its entities, properties, relationships, incentives, generative mechanisms and relevant conditions. Each transition is a constrained move from one configuration to another, explained by mechanisms, conditions, triggers and feasibility rather than by a single headline cause.

> The graph is usually a tree from the current configuration, but it may be a converging directed graph: distinct paths can reach the same successor configuration. A **Trajectory** is a path through the graph — a possible development of the world. Each world, transition and trajectory carries **evidence**, **assumptions**, **open unknowns**, **viability conditions**, **evaluation** and **provenance**.

### What does WPRS represent — and what does it refuse to claim?

> It represents the **contingency structure** of the social facet of reality, and of financial markets in particular: which configurations are possible next, through which mechanisms, under which conditions, with which evidence and with which viability constraints. It is the representational foundation for contingency navigation and decision-operational protocols.

> It refuses three claims. It does not claim that the listed worlds are exhaustive. It does not claim that the possibility degrees are additive probabilities. It does not claim that a world will materialise because it is listed; a listed world is a hypothesis with a mechanism, not a forecast.

### What makes a possibility field well formed?

- **Configuration identity** — each configuration is distinguishable from its neighbours and carries its scope, grain and time of assessment.
- **Transition grounding** — every edge names a mechanism, enabling condition, trigger and constraint; an unexplained edge is a narrative guess.
- **Viability discipline** — configurations are filtered by what must hold for them to emerge, persist or remain viable.
- **Evidence and uncertainty** — supporting and refuting evidence, assumptions and known unknowns are attached to the configuration or transition they constrain.
- **Provision for revision** — the field is dated and versioned; new evidence updates possibility degrees without silently deleting the history.
- **Limits declared** — the representation states its horizon, completeness limits and model risk.

## Model

### Configurations, transitions and trajectories

A WPRS field is a labelled directed graph

$$
\mathcal F = (W, T, A),
$$

where $W$ is a set of World Configurations, $T \subseteq W \times W$ is a set of directed Transitions, and $A$ is the annotation set attached to nodes, edges and paths. The current regime $w_0 \in W$ is the root configuration. Successor worlds $w_1, w_2, \dots$ are children reachable from $w_0$ by admissible transitions; a trajectory is a path $\tau = (w_0, w_1, \dots, w_n)$.

A configuration is not a single variable snapshot. It is a structured state of affairs: entities and actors present, their attributes, the relations and incentive structure among them, the dynamics and feedback loops in force, the mechanisms generating change, and the conditions that keep the configuration viable.

### The component vocabulary

| Component | Meaning |
| --- | --- |
| **World Configuration** | A possible state of affairs: entities, properties, relationships, dynamics, incentives, mechanisms and relevant conditions at a scope and grain. |
| **Transition** | A constrained move from one configuration to another; carries mechanism, enabling conditions, trigger, constraints, feasibility and pressure. |
| **Generative Mechanism** | The process that produces, sustains or blocks a transition — demand pressure, dealer liquidity, a learning curve, a policy rule. |
| **Condition** | An enabling or constraining circumstance attached to a transition, with observed activity, trend and strength. |
| **Viability Condition** | What must hold for a configuration to emerge, persist or remain viable; a filter, not a forecast. |
| **Agent** | A participant with a role, incentives and reach over specific configurations. |
| **Action** | An intervention by an agent that can influence a configuration or its successor transitions. |
| **Event** | A dated occurrence that changes a configuration or activates an existing pressure. |
| **Trajectory** | An ordered path of configurations and transitions, with its assumptions, confidence band and open unknowns. |
| **Observation** | Information obtained about an actual configuration or an event occurring in the world. |
| **Evidence** | Observations, signals and information that support or weaken the hypothesis that a configuration, transition or trajectory is materialising. |
| **Feedback** | Information about consequences that can alter later actions or shift a configuration. |
| **Evaluation** | A qualitative or formal assessment of a configuration, transition or trajectory against a stated criterion and method. |
| **Trend** | A directional pattern in the evolution of a phenomenon or system over time. |
| **Transition Pressure** | Accumulated influence toward a transition; a threshold-crossing signal for review, not a prediction. |

### Evidence, assumptions and unknowns

Every node and edge carries an annotation record with:

- **evidence** — supporting, refuting or neutral observations, with source and date;
- **assumptions** — what the configuration or transition takes for granted;
- **known unknowns** — declared open questions that could change its status;
- **unknown unknowns** — a standing acknowledgement that the field is incomplete;
- **evaluation** — a criterion, method and judgment of viability or utility;
- **provenance** — who or what generated it, the rule or analyst, and the field version.

The record makes the field auditable: a possibility is not a bare assertion but a claim with grounds, a scope and a revision condition.

### Possibility degree as a fuzzy measure

Each possible next world carries a **Possibility Degree** $\Pi(w) \in [0,1]$. Possibility is maxitive rather than additive:

$$
\Pi(\varnothing)=0,
\qquad
\Pi(W)=1,
\qquad
\Pi(A \cup B)=\max\bigl(\Pi(A),\Pi(B)\bigr).
$$

The dual **necessity** is $N(A) = 1 - \Pi(\neg A)$. A possibility degree records how strongly the evidence and constraints permit a world; it does not require the degrees of mutually exclusive worlds to sum to one. The **Possibility Degree Distribution** is the vector of degrees over the successor set, ordered by materialisation possibility.

Because the degree is revisable, the distribution is stored with a timestamp, rule base version, input observations and evidence provenance. Every change is appended to a possibility ledger, so the evolution of the field can be replayed and compared across time.

### Deriving the possibility degree

The degree is computed from a rule base over the current configuration, not from a fitted probability model. A rule has the form

$$
\text{IF } A_1 \text{ AND } A_2 \text{ AND } \dots \text{ THEN } w,
\qquad
\mu_R = \min_i \mu_{A_i} \cdot \gamma_R,
$$

or an equivalent $\max$/product aggregation, where $\mu_{A_i} \in [0,1]$ is the membership of the observed condition in the rule antecedent, $\gamma_R \in [0,1]$ is the rule weight and $w$ is the consequent world or transition.

Example: $[\text{SMA}_{200} > \text{SMA}_{60}] \Rightarrow X$ contributes to the possibility of configuration $X$ with strength measured by the membership of the trend condition and the rule's weight.

The derivation procedure is:

1. **Define the condition vocabulary** — market regime, trend, breadth, liquidity, volatility, flow, positioning, policy, fundamentals, and other state variables, each with an explicit membership function and data source.
2. **Define the rule base** — conditions and combinations mapped to candidate successor configurations or transitions; each rule carries a weight and provenance.
3. **Evaluate antecedents** — compute $\mu_{A_i}$ for the current configuration.
4. **Fire and aggregate rules** — aggregate firing strengths per consequent world by max, sum or a declared fuzzy operator; record which rules fired.
5. **Modulate by viability and evidence** — apply viability constraints, mechanism feasibility, evidence support and contradiction penalties; an inadmissible world is filtered, not merely down-weighted.
6. **Normalise and calibrate** — bound the result to $[0,1]$ and calibrate against declared reference cases, sensitivity tests and explicit analyst review.
7. **Store the distribution** — write the degree vector, fired rules, inputs, evidence and timestamp to the ledger.

The membership functions and rule weights are modelling choices; the note does not hide them inside an opaque score. They must be declared, versioned and tested for sensitivity.

### The possibility ledger

A degree that changes without a record is an opinion without history. The ledger stores each revision event:

- **date and field version**;
- **previous and new possibility distribution**;
- **new observations or evidence** that triggered the change;
- **rules fired or changed**;
- **external events** — regime transition, threshold crossing, policy change;
- **author or procedure** that produced the revision.

The ledger is append-only. A world is not deleted when its possibility falls; it is marked dormant or ruled out with the reason and the date. This preserves the history needed to evaluate the representation itself: whether high-possibility worlds materialised, whether low-possibility worlds were missed, and which rules systematically misled.

## Next Possible World Set Generation

### From the current configuration to successor configurations

Generation starts at the current configuration $w_0$. The question is not "what will happen?" but "what configurations could plausibly follow, and through what transitions?" The output is a set of successor worlds $S(w_0) = \{w : (w_0, w) \in T\}$, each with its transition record and annotations.

### Generating transitions from mechanisms, conditions and events

A candidate transition is generated when an active mechanism, an enabling condition, a dated event or an agent action opens a path from $w_0$ to a different configuration. Generation asks:

- Which pressures are accumulating in $w_0$?
- Which mechanisms could convert that pressure into a state change?
- Which conditions enable, block or delay the transition?
- Which agents can act, and through which actions?
- Which events would activate or interrupt the path?
- What viability conditions must hold for the successor to persist?

A transition without a named mechanism and at least one observable condition is not admitted to the field.

### Viability filtering and pruning

The raw successor set is filtered by what must hold for a configuration to exist. Inadmissible configurations — those violating feasibility, capital, physical, legal or structural constraints — are excluded or marked blocked with the violated condition. Pruning is a judgment, so the prune reason is kept. The field also sets a horizon, a relevance threshold, a maximum branching factor and a stopping rule to prevent combinatorial explosion.

### Tagging generated worlds for judgment

Every generated world receives tags that make it usable for an informed decision:

- **source configuration and transition path**;
- **generative mechanism and trigger**;
- **applicable evidence** — support, refute, neutral, with source and date;
- **assumptions and known unknowns**;
- **viability conditions and current status**;
- **transition pressure and trend**;
- **possibility degree and its rule provenance**;
- **materialisation triggers** — the observable signals that would show the world is emerging;
- **evaluation** against the objective and the action it would license.

### Ordering worlds by materialisation possibility

The successor worlds are ordered by their possibility degree and annotated by the evidence and viability that support the order. The order is a ranking for attention and action, not a probability ranking. A world with a high degree is one the field says deserves monitoring and preparation; a world with a low degree is not impossible — it is less supported by the current rule base and evidence. The ordering must expose its reasons: which rules fired, which evidence is missing and what would change the rank.

### Revision as the world unfolds

When a new observation arrives, the current configuration is re-assessed, the affected rules re-fire and the successor set is regenerated or re-scored. A materialised world becomes the new current configuration, closing the loop. A world that loses support remains in the ledger as ruled out or dormant. The field is never silently overwritten; it accumulates a history of possibilities and their fates.

## Alternative Representation Methods

| Method | Transition semantics | Treatment of uncertainty | What it assumes | Fit with WPRS |
| --- | --- | --- | --- | --- |
| **Kripke possible-world semantics** | Accessibility relation between worlds; modal truth | Possibility/necessity, no degrees | A world set and accessibility structure | Supplies the formal backbone; WPRS adds evidence, degrees and annotation |
| **Modal and dynamic logic** | Formulas evaluated across possible states; actions as transitions | Modal operators, not measured | Logical semantics and action vocabulary | Formal language for rules over configurations |
| **Markov chains / Markov-switching models** | Stochastic state transitions with transition matrix | Probability distribution over next state | Markov property, stationary or parametric transition law | Stronger assumption; use when a transition law is credible |
| **Bayesian networks / dynamic Bayesian networks** | Conditional probability tables over variables and time slices | Posterior probability | DAG structure and conditional independences | Requires a probability model; WPRS avoids it when the law is unknown |
| **Scenario trees / strategic foresight** | Qualitative branching futures | Narrative plausibility, often ordinal | Scenario construction and expert judgment | Close in spirit but usually less formal and not evidence-ledgered |
| **Event structures / Petri nets / process calculi** | Causal enabling, concurrency and interference of events | Qualitative, no numeric degree | Explicit event and concurrency model | Useful for mechanism and transition structure; no built-in materialisation ordering |
| **State-space and system-dynamics models** | Differential or difference equations over state variables | Parametric or simulation-based | A model of the system equations | Good for mechanism simulation; WPRS treats configurations more broadly |
| **Fuzzy cognitive maps** | Signed weighted causal links between concepts | Fuzzy degrees | Concept map and weights | Related fuzzy semantics; WPRS adds worlds, transitions and the ledger |
| **Possibility theory** | Maxitive measure over alternatives | Possibility/necessity, non-additive | A possibility distribution | The measure WPRS adopts for its degrees |

## Use in Finance

In finance, the current configuration is a **market regime**: the prevailing configuration of trend, liquidity, volatility, positioning, policy and market structure, read through the [Market Regime](/view.html?p=notes/technica/finance/phenomenology/market-regime.md) notes and the [Observation](/view.html?p=notes/technica/finance/observation/readme.md) shelf. A successor configuration might be a continuation of the regime, a liquidity withdrawal, a forced-flow cascade, a policy-driven repricing, a volatility contraction or a structural break — each with its mechanism, conditions, evidence and materialisation triggers.

The [World Possibility instrument](http://localhost:8081/ate/tool/market-research/systems/world-possibility/index.html?case=compute) is an embodiment of the representation: it maps configurations and transitions, exposes the evidence ledger, trajectories, assumptions, unknowns and revision triggers, and lets the user generate and inspect next possible worlds rather than consume a single forecast. Its synthetic cases exercise future computing hardware, an index-inclusion demand problem and a demand-and-supply liquidity problem; the same field structure is intended to accept real evidence as the world unfolds.

The representation serves the [Trading](/view.html?p=notes/technica/finance/trading/readme.md) practice by constraining actions to the worlds that remain viable and by making the grounds of a decision inspectable. It does not replace [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md), [Alpha Sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md) or risk limits; it supplies the contingency map that those techniques and controls act within.

## QA

### Why fuzzy possibility rather than probability?

> Probability requires more knowledge than a market participant usually has. A probability model needs a specified probability law — a variance structure, a distribution family, a transition mechanism, or a stationarity/ergodicity assumption — and it needs enough regularity for the law to be estimated or justified. In markets, the underlying mechanism may not be stochastic at all, may change with the regime, and may be reflexive: participants act on the representations they hold, which alters the process being represented.

> WPRS takes the weaker proposition. We do not know the probability law; we may not even believe a stochastic mechanism exists. So instead of assigning additive probabilities, it enumerates possible worlds, represents their transition structure, assigns a **fuzzy possibility degree** from declared rules and evidence, and accumulates evaluation as the world unfolds. Possibility is maxitive rather than additive; it says how strongly a world is permitted by the current evidence and constraints, not how often it would occur in repeated trials.

> The method is therefore speculative and reactive rather than predictive. It is more formal than gut feeling because the rules, memberships, evidence and revisions are explicit and auditable; it carries no certainty because the field is incomplete and the future may take a path no rule anticipated. Its practical value is to scope action — to keep decisions inside a space of increasingly viable, survivable and defensible worlds — rather than to claim knowledge of the winning path. If a credible probabilistic model does exist, it can refine or replace the degree for that region; WPRS remains the weaker, assumption-light layer when it does not.

### What exactly is a configuration, and how is its granularity fixed?

> A configuration is a scope- and grain-specific representation of a state of affairs: its entities, properties, relations, incentives, dynamics and mechanisms. The grain is a modelling choice fixed by the question and the decision horizon. Too coarse and distinct worlds collapse; too fine and the field explodes into variations. The note requires the grain to be declared and keeps the configuration's scope with its provenance.

### How is the current configuration identified, and what happens when it is misidentified?

> It is identified by mapping observations and regime indicators onto the configuration vocabulary, with the evidence and uncertainty stated. Misidentification is expected and is handled by revision: a later observation can show that another configuration was actual, in which case the field is corrected, the previous distribution is kept in the ledger and the error becomes a diagnostic of the condition vocabulary or rule base.

### When is a change a new configuration rather than variation within the same one?

> A new configuration is warranted when the change alters the relevant mechanism, viability conditions or successor structure — not merely when a variable moves within its range. Variation stays inside the same configuration and updates its evidence or pressure readings. The threshold is part of the declared grain; ambiguous cases can be represented as an intermediate configuration or marked uncertain rather than forced into a binary classification.

### How do you generate successors without combinatorial explosion, and what is the stopping rule?

> Generation is bounded by horizon, branching factor, relevance threshold, viability and a budget of enumeration. The field stops when further transitions are not admissible, below the relevance threshold, beyond the decision horizon, or repetitive refinements of an already represented configuration. The stopping rule is recorded so the completeness limit is explicit rather than hidden.

### What distinguishes a generative mechanism from a correlation in a transition?

> A mechanism names a process through which the transition is produced — a forced flow, a change in inventory, a policy rule, a learning curve. A correlation is an association between variables with no proposed process. Only mechanism-grounded transitions enter the field as primary paths; correlational patterns may appear as evidence or as candidate rules, clearly labelled.

### How are viability conditions derived and tested?

> They come from constraints the configuration must satisfy: physical, economic, legal, capital, liquidity, institutional or logical. Derived ex ante from the domain and the transition mechanism, they are tested by checking whether the configuration can persist under them and by observing whether materialised worlds violate them. A violated viability condition blocks the configuration or marks it as unstable and revises its possibility degree.

### Why maxitive possibility rather than additive probability — and what is lost and gained?

> Maxitivity records the strongest confirming path or evidence and does not assume independent exclusive alternatives; it matches the human and operational question "how possible is this world given the rules?" better than a normalised mass that forces trade-offs between every pair of worlds. What is lost is additivity, countable expectation and exact calibration against frequency. What is gained is the ability to keep several mutually exclusive worlds strongly possible without inventing a probability split, and to attach qualitative evidence and rules directly.

### How do membership functions and rule weights avoid collapsing back into subjective gut feeling?

> They are explicit, versioned, sourced and sensitivity-tested. Each membership function names its observable and mapping; each rule states its antecedent, consequent, weight and rationale; the resulting distribution shows which rules fired. Subjectivity is not eliminated, but it is made inspectable and revisable, and the ledger allows later evaluation of whether a rule contributed useful or misleading possibilities.

### What does a Possibility Degree Distribution mean when degrees do not sum to one?

> It is an ordered field of possibility strengths, not a mass function. The degrees are meaningful in relation to the rule base, the thresholds and each other; two worlds can both be strongly possible, and a set of worlds can be possible without additive weights that sum to one. Comparisons should use the declared scale and its sensitivities, not treat the numbers as frequencies.

### Is possibility theory the right formalism compared with belief/plausibility or interval rankings?

> Possibility theory is the natural fit when the primitive is "what is not excluded and how strongly" and no prior over alternatives is justified. Belief/plausibility (Dempster–Shafer) adds a richer evidence-combination calculus and can represent ignorance more finely; interval and ordinal rankings are weaker when only order matters. WPRS can be embedded in a richer calculus, but the minimal fuzzy-possibility reading keeps the assumptions light and the ledger transparent.

### How is evidence attached to a world without reintroducing probabilities?

> Evidence is attached as structured qualitative records — supporting, refuting or neutral observations with source, date and scope. It modulates rule firing and possibility degree through declared operators and can also block or promote viability; it is not silently turned into a likelihood. The exact effect of an evidence item is recorded so the same evidence can be reviewed or reweighted later.

### How is the degree revised when evidence arrives, and how do you avoid stale worlds?

> Each revision re-evaluates the affected rules and evidence, recomputes the distribution and appends a ledger entry with the trigger. Stale worlds are not silently deleted: their status is changed to dormant, ruled out or contradicted with the reason and date, and their prior degrees remain in history. A periodic review re-checks dormant worlds against new evidence.

### Can a world be falsified once it materialises, and how is the judgment scored?

> Yes. Each world carries materialisation triggers — observable conditions that should appear if it is materialising. When the world unfolds, those triggers are checked, the actual configuration is compared with the predicted configuration, and the outcome is entered in the feedback record. Scoring can track whether high-possibility worlds materialised, whether low-possibility worlds were missed, and which mechanisms or rules were wrong — without converting the field into a probability model.

### How does "materialisation possibility" become an observable trigger rather than hindsight?

> Before the fact, the field names the indicators that would change status — a threshold, a spread, a flow, a price condition, an event — and attaches them to the configuration or transition. After the fact, evaluation compares observed triggers with those declarations. If the conditions were not observable in advance, the world's possibility was not operational and the gap is recorded as a representation failure.

### How does reflexivity — agents acting on WPRS — change the field?

> If participants read the same possibility map and act on it, their actions can make high-possibility worlds more likely (self-fulfilling) or cause crowding that defeats them (self-defeating). WPRS must therefore track its own circulation as evidence and treat the field as part of the social reality it represents, not as an external observation of a fixed mechanism.

### What are the failure modes?

> Over-generated worlds that dilute attention; a stale current configuration; rule bases and memberships that encode narrative bias; evidence records that are uncritical or unverified; a possibility degree that is overconfident because no sensitivity was run; unknown unknowns excluded from the field; and the use of a possibility map as if it were a probability forecast. The field's checks — viability, provenance, ledger, review triggers — exist to expose these failures.

### How does WPRS compare with probability when a probabilistic model is actually available?

> When a defensible probability model exists, it is stronger: it supports expectations, risk measures and additive aggregation. WPRS is not a substitute for it but a weaker layer for regions where the law is unknown, the regime may change, or the available knowledge does not justify a probability distribution. The two can coexist: possibilities scope the worlds, probabilities weight the subset that the model can defend, and the ledger records which assumption each layer rests on.

### What does "basis for representing social reality" mean, and what are the limits of that claim?

> It means WPRS supplies a general vocabulary for the contingency structure of any social segment — configurations, transitions, mechanisms, agents, actions, evidence, feedback — with financial markets as one instance. The limits are real: social reality is open, reflexive and value-laden, the representation is always partial, and the choice of configurations, rules and evidence is a perspective. The claim is to a shared, inspectable representational framework, not to a total or neutral description of society.

### What is synthetic versus real in the current instrument, and how would real evidence enter?

> The current [World Possibility instrument](http://localhost:8081/ate/tool/market-research/systems/world-possibility/index.html?case=compute) is a deterministic synthetic dataset for exercising the field, evidence ledger and views. Real evidence would enter through the same annotation schema: dated observations from the observation shelf, verified sources, declared assumptions and revision triggers. The worker boundary is shaped so a future chunked or IndexedDB adapter can serve larger real fields without changing the views.

### How does the system constrain action without claiming certainty?

> It constrains action by narrowing the action set to moves that remain admissible across the viable worlds, by exposing the triggers that would change the assessment, and by forcing the decision-maker to name the worlds, evidence and assumptions behind the action. It does not promise that the action succeeds; it makes the bounds of the bet explicit and keeps the field responsive to what actually unfolds.

## References

- [Possible World](/view.html?p=notes/epistemica/formal-system/possible-world.md) — the possible-worlds semantics behind configurations and accessibility.
- [Possibility](/view.html?p=notes/epistemica/inference/probability/possibility.md) — the modal concept and possibility measure.
- [Contingency](/view.html?p=notes/epistemica/meta/theory/contingency.md) — the philosophical category of what could have been otherwise.
- [Market Regime](/view.html?p=notes/technica/finance/phenomenology/market-regime.md) — the market configuration read in finance.
- [Observation](/view.html?p=notes/technica/finance/observation/readme.md) — the evidence layer feeding the field.
- [Trading](/view.html?p=notes/technica/finance/trading/readme.md) — the practice the field constrains.
- [Quantitative Trading](/view.html?p=notes/technica/finance/technique/quantitative-trading.md) — the systematic strategy workflow.
- [Alpha Sources](/view.html?p=notes/technica/finance/technique/alpha-sources.md) — where edge is claimed to originate.
- [Trading Systems Construction and Self-Evolution](/view.html?p=notes/miscellanea/trading-systems-construction-and-self-evolution.md) — the programme where WPRS is formulated as the representation of the social facet.
- [World Possibility instrument](http://localhost:8081/ate/tool/market-research/systems/world-possibility/index.html?case=compute) — an implementation of the representation.
- Dubois, D., & Prade, H. (1988). *Possibility Theory: An Approach to Computerized Processing of Uncertainty*. Plenum Press.
- Zadeh, L. A. (1978). Fuzzy sets as a basis for a theory of possibility. *Fuzzy Sets and Systems*, 1(1), 3–28.
- Kripke, S. A. (1963). Semantical considerations on modal logic. *Acta Philosophica Fennica*, 16, 83–94.
