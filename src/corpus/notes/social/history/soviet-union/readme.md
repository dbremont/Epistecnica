---
tags: [note, social]
qa:
 - Is the Soviet economy best described as a plan, a hierarchy, a shortage economy, or a set of informal practices that made the plan operable?
 - If the soft budget constraint is the defining rule, was the system's failure one of incentives or of information?
 - The second economy grew as the first under-delivered. At what point does an informal complement become the real economy?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **The Soviet economic system belongs to the `Institution` social element type — a stabilized configuration of roles, rules and procedures.**

  Its layer is **Ontic** as well as Synontic: the ministries, enterprises and plans existed extra-mentally, while the rules that made them authoritative existed through recognition. Its facet is normative-economic: the dominant mechanism is the administrative allocation of resources under a plan, legitimated by party rule and state ownership.

  It is **not** the state, though the party-state is its owner; it is **not** a firm, though it contains firms; and it is **not** a market with administered prices, because the prices did not clear and were not meant to. The nearest comparative object is the capitalist system as Kornai frames it — the two are configurations, compared as wholes.

  ### What is this social instance?

  > Gosplan's balances, the ministry's annual targets, the director's bonus, the *tolkach*'s supply run, the collective farm's private plot, the second economy's repair work, and the five-year plan announced before it was written. The system is the set of rules that made those roles fit together.

  The core rule was **allocation in physical terms**. Output was planned in units — tonnes, pairs, square metres — and success was measured against the target. Money existed, but it was passive: the enterprise's budget was soft, credit was automatic, and prices were set administratively for accounting rather than for clearing. The result was a system that could mobilise resources toward a priority and could not easily judge whether the resources were being used well.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: the system as a configuration of roles and rules — the planning hierarchy, the enterprise, the incentive structure, the informal complement, and the growth regime it produced. The party and the state as political bodies belong to the polity notes; the branches of industry belong to their own notes.
  >
  > Stopping rule: a row is terminal when it names a role, a rule, a procedure, or a named outcome.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Institution` → Soviet Economic System | The command economy as a configuration of ownership, coordination and incentives. |
  | `Institution` → Soviet Economic System → `Role` | Grouping: the positions the system defines. |
  | `Institution` → Soviet Economic System → `Role` → Planner | Gosplan and the ministries: the bodies that set targets and allocate inputs. |
  | `Institution` → Soviet Economic System → `Role` → Enterprise Director | The manager who receives the target and bears the bonus — the agent of the agency problem. |
  | `Institution` → Soviet Economic System → `Role` → Tolkach | The supply expediter who obtains inputs through informal channels. |
  | `Institution` → Soviet Economic System → `Role` → Party Official | The political authority that supervises, disciplines and arbitrates between ministries. |
  | `Institution` → Soviet Economic System → `Rule` | Grouping: the rules that bind the roles. |
  | `Institution` → Soviet Economic System → `Rule` → State Ownership | The means of production belong to the state; there is no independent capital market. |
  | `Institution` → Soviet Economic System → `Rule` → Physical Targeting | Output is planned and evaluated in physical units rather than profitability. |
  | `Institution` → Soviet Economic System → `Rule` → Soft Budget Constraint | Losses are absorbed by the state; survival does not depend on revenue. |
  | `Institution` → Soviet Economic System → `Rule` → Administered Prices | Prices are set for accounting and control, not to clear markets. |
  | `Institution` → Soviet Economic System → `Procedure` | Grouping: the recurring operations of the system. |
  | `Institution` → Soviet Economic System → `Procedure` → Five-Year Planning | The plan cycle: targets, revisions, and the annual plan that replaced the long one. |
  | `Institution` → Soviet Economic System → `Procedure` → Ratchet | The target is raised after a good year, so the enterprise conceals capacity. |
  | `Institution` → Soviet Economic System → `Procedure` → Material Balancing | Inputs are balanced against outputs in physical terms, with shortage as the residual. |
  | `Institution` → Soviet Economic System → `Procedure` → Second Economy | Private-gain production and exchange, illegal in some substantial respect, that complements the plan. |
  | `Institution` → Soviet Economic System → `Outcome` | Grouping: the regularities the system produced. |
  | `Institution` → Soviet Economic System → `Outcome` → Chronic Shortage | Persistent excess demand at administered prices, absorbed by queuing and hoarding. |
  | `Institution` → Soviet Economic System → `Outcome` → Extensive Growth | Growth from mobilising capital and labour, not from productivity. |
  | `Institution` → Soviet Economic System → `Outcome` → Innovation Failure | Invention without diffusion: the prototype-to-production gap. |
  | `Institution` → Soviet Economic System → `Outcome` → Postwar Slowdown | The productivity decline once the extensive margins were exhausted. |
END
---

# Soviet Union

> The Union of Soviet Socialist Republics (1922–1991) as an object of study: a party-state, a command economy, and a society organised around both. The section is a reading programme rather than a narrative — it collects the questions the corpus asks of the case and the works that answer them, and it keeps the economic system in one place instead of scattering it across the history notes.

> The economic configuration is set out in [The Economic System](#the-economic-system) below; [COMECON](/view.html?p=notes/social/history/soviet-union/comecon-council-for-mutual-economic-assistance.md) for its international extension, and [Gulag](/view.html?p=notes/social/history/soviet-union/gulag.md) for the coercive institution the mobilisation relied on.

How Should I Approach the study of the Soviet Union?

- Treating the Soviet Union as a rigid “system” is of limited analytical value. A more productive approach is to see it as a dynamic social reality: a network of actors and institutions embedded in an evolving environment, producing patterns over time, but never fully reducible to a static diagram.
- Which entities?
- Which are the sphere of interest? Which are the systems of interest?
- Which data?
- How to model the political sphere?
- How to model the economic sphere? How to  model the soviet firm? Which was the economic structure of the union? How R&D Works in the Soviet Union? How basic research works? How many research institutes were there?
- How to model the human educational formation mechanisms? Was there any technical formation?
- How model the Society?
- How to model the Government? How to environment? How to model the party? How to model the beurocracy?

## The Economic System

> The **Soviet economic system** was the command economy of the USSR: state ownership of the means of production, allocation by administrative plan rather than by market prices, and a hierarchy that ran from the party and the Council of Ministers through Gosplan and the industrial ministries to the enterprise. It was not a single rule but a configuration — ownership, coordination, incentives and information bound together — and its characteristic outcomes (rapid extensive growth, chronic shortage, weak innovation) follow from the configuration rather than from the competence of individual planners.

> The corpus reads it through four literatures that describe the same object at different depths: the **descriptive** anatomy of the planning machine ([Nove](/view.html?p=documents/books/nove-1977-soviet-economic-system-allen-unwin.md)), the **behavioural** account of the firm ([Berliner](/view.html?p=documents/books/berliner-1957-factory-manager-ussr-harvard.md)), the **theoretical** account of shortage ([Kornai](/view.html?p=documents/books/kornai-1980-economics-shortage-north-holland.md)), and the **quantitative** record of growth and productivity ([Harrison](/view.html?p=documents/papers/harrison-1998-trends-soviet-labour-productivity.md), [Kukić](/view.html?p=documents/papers/kukic-2024-technical-change-postwar-slowdown-soviet-growth.md)).

## Formulation

(TBD)

## The planning hierarchy

Gosplan (the State Planning Committee, founded 1921) built the national plan; the industrial ministries broke it into branch targets; the enterprises received the targets and the input allocations. The plan was supposed to be a consistent set of material balances — so much steel into so many machines into so much output — and in practice it was a negotiated document, revised as it was implemented. Zaleski's reconstruction of the Stalin-period plans shows how often the targets moved and how the reported success was measured against the revised figures.

The hierarchy had a single information channel and a single evaluation criterion. That made it strong at mobilisation — a priority could be pushed through the whole apparatus — and weak at local knowledge, because the enterprise knew more about its capacity than the ministry could. The system's answer was not to price the information but to demand it, audit it, and punish its concealment, which is the setting of the agency problem.

## The firm

Berliner's interviews give the behavioural content. The director's bonus depended on the target, so the director's rational strategy was to negotiate a low target, hoard inputs against uncertain delivery, protect the current product from disruptive innovation, and report the plan as met. The *tolkach* existed because the allocation system could not guarantee delivery, and the informal network existed because the formal one could not be relied on. These are not deviations from the system; they are what the system's incentives select for.

## Shortage

Kornai's contribution is to make shortage systemic rather than accidental. With a soft budget constraint, the enterprise does not face the financial consequence of demanding more than it needs; it therefore demands more, hoards, and invests, and the excess demand becomes chronic. Shortage is the equilibrium of a system in which the budget does not bind. The macro model in *Growth, Shortage and Efficiency* shows the same logic at the level of the whole economy: investment hunger, a permanent investment boom, and growth that is extensive because it is input-driven.

## The agency problem

Harrison's principal–agent reading formalises what Berliner documented. The planner needs the enterprise's private information about cost and capacity; the enterprise benefits from misreporting it; and the administered price system cannot reveal the information because prices are not set by exchange. The system's instruments — campaigns, purges, incentive schemes, reorganisations — address the symptom rather than the structure. Harrison's historical point is that the problem was present from the first five-year plans, not introduced by later reform.

## The second economy

Grossman's definition gives the informal complement its name: private-gain production and exchange, knowingly illegal in some substantial respect or both. The second economy is not a residue; it is what makes the first operable — the repair that the plan did not schedule, the produce from the private plot, the favour that moves a consignment. Kim and Shida's estimates show that its size varied across the republics and over time, and that it absorbed a larger share of the shortfall where the plan delivered less. Grossman's later argument, that the second economy's growth corroded the first, is the link between the economic account and the political one.

## Growth, slowdown, and technical change

The growth record has a shape. The early decades grew fast by moving labour out of agriculture, building capital stock, and recovering from war; Harrison's productivity series shows the transition, and Kukić's long-run decomposition places it in a century-long trajectory. Once the extensive margins were exhausted — labour fully employed, capital deepening yielding diminishing returns — growth had to come from technical change, and that is precisely where the system was weakest.

The weakness was not invention. Harrison's study of jet propulsion shows a quasi-market in which design bureaus competed for patronage and produced genuine inventions; the failure was at the diffusion end — the prototype that could not be manufactured, the innovation that could not be adopted without disrupting the target. Krugman's model gives the trade-theoretic form of the same asymmetry: an economy that adopts an existing technology but does not generate the next one loses the high-wage activities to the imitators, however good its current stock.

## The reform dilemma

Kornai's synthesis (*The Socialist System*) explains why reform within the system was so hard. The elements were an affinity: party rule needed state ownership, state ownership produced the soft budget, the soft budget produced shortage, and shortage justified central coordination. A reform that removed one element — say, giving enterprises profit incentives — without removing the others produced neither plan nor market. The Kosygin reforms of 1965 are the canonical attempt, and their limits are the canonical demonstration.

This is the analytical frame the corpus uses for the Soviet case, and it is why the section's reading list is weighted toward institutional economics rather than narrative history: the question is not what happened but which configuration produced it.

## Works

**Institutional anatomy**
- [Nove, A. (1977). *The Soviet economic system*](/view.html?p=documents/books/nove-1977-soviet-economic-system-allen-unwin.md)
- [Zaleski, E. (1980). *Stalinist planning for economic growth, 1933–1952*](/view.html?p=documents/books/zaleski-1980-stalinist-planning-economic-growth-unc.md)
- [Bergson, A. (1964). *The economics of Soviet planning*](/view.html?p=documents/books/bergson-1964-economics-soviet-planning-yale.md)
- [Zickel, R. E. (Ed.). (1991). *Soviet Union: A country study*](/view.html?p=documents/books/zickel-1991-soviet-union-country-study-library-congress.md)

**The firm and the agency problem**
- [Berliner, J. S. (1957). *Factory and manager in the USSR*](/view.html?p=documents/books/berliner-1957-factory-manager-ussr-harvard.md)
- [Harrison, M. (1998). Prices, planners, and producers](/view.html?p=documents/papers/harrison-1998-prices-planners-producers-agency-problem.md)

**Shortage and the system**
- [Kornai, J. (1980). *Economics of shortage*](/view.html?p=documents/books/kornai-1980-economics-shortage-north-holland.md)
- [Kornai, J. (1982). *Growth, shortage and efficiency*](/view.html?p=documents/books/kornai-1982-growth-shortage-efficiency-california.md)
- [Kornai, J. (1992). *The socialist system*](/view.html?p=documents/books/kornai-1992-socialist-system-princeton.md)

**The second economy**
- [Grossman, G. (1977). The second economy of the USSR](/view.html?p=documents/articles/grossman-1977-second-economy-ussr.md)
- [Kim, B.-Y., & Shida, Y. (2017). Shortages and the informal economy in the Soviet republics](/view.html?p=documents/papers/kim-shida-2017-shortages-informal-economy-soviet-republics.md)

**Growth, productivity and technical change**
- [Harrison, M. (1998). Trends in Soviet labour productivity, 1928–85](/view.html?p=documents/papers/harrison-1998-trends-soviet-labour-productivity.md)
- [Kukić, L. (2024). Technical change and the postwar slowdown](/view.html?p=documents/papers/kukic-2024-technical-change-postwar-slowdown-soviet-growth.md)
- [Harrison, M. (2005). A Soviet quasi-market for inventions](/view.html?p=documents/papers/harrison-2005-soviet-quasi-market-inventions-jet-propulsion.md)
- [Krugman, P. (1979). A model of innovation, technology transfer](/view.html?p=documents/papers/krugman-1979-model-innovation-technology-transfer.md)

**Science and technology**
- [Berry, M. J. (1988). *Science and technology in the USSR*](/view.html?p=documents/books/science-technology-ussr-1988-longman.md)

**Related**
- [Risk](/view.html?p=notes/epistemica/inference/decision/risk.md) — the soft budget constraint as an institutional transfer of risk
- [Country Risk](/view.html?p=notes/social/observation/state/country-risk.md) — the sovereign reading of the system's external face
- [COMECON](/view.html?p=notes/social/history/soviet-union/comecon-council-for-mutual-economic-assistance.md) — the system's international extension
- [Gulag](/view.html?p=notes/social/history/soviet-union/gulag.md) — the coercive institution the economy's labour mobilisation relied on

## References

- https://en.wikipedia.org/wiki/Evsei_Liberman
- https://en.wikipedia.org/wiki/Alexei_Kosygin
- https://en.wikipedia.org/wiki/Gosplan
- https://en.wikipedia.org/wiki/OKB
- https://irp.fas.org/world/russia/fbis/DesignBureaus.html
- https://archive.org/details/economichistoryo00nove/mode/2up
- http://digamo.free.fr/stalpoleco.pdf
- https://warwick.ac.uk/fac/soc/economics/staff/mharrison/archive/noticeboard/bergson/markevich-gregory.pdf
- https://en.wikipedia.org/wiki/Moshe_Lewin
- Eichengreen, B. (1993). *A payments mechanism for the former Soviet Union: Is the EPU a relevant precedent?* CEPR Discussion Paper 824. https://cepr.org/publications/dp824
- Keynes, J. M. (1943). *Proposals for an international clearing union* (Cmd. 6437). British Treasury.
