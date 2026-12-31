---
tags: [note, social, governance, representation, electoral-system, institution]
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Electoral System belongs to the `Institution` social element type** — a stabilized configuration of roles and rules hosted by a polity. Its layer is **Synontic**: the rules exist through legal recognition and are applied by officials, even though every vote and every seat is an ontic event.

  Readable secondarily as a **`Rule` regime** (the Action Guidance branch of the social grammar) — an electoral system is a set of codified constraints composing a regime that binds candidates, parties and electors — and as an `Activity` — the election itself, the situated doing the rules govern. Those are prose readings, not second roots.

  It is **not the electoral commission** (an `Organization` that administers the rules), **not the franchise** (a `Right` that determines who may vote), and **not the party system** (an outcome the rules influence but do not constitute). It is also not the [Representation System](/view.html?p=notes/social/collective/governance/representation/system/system.md) as a whole: the electoral system translates votes into seats, while the representation system also fixes the constituency, the selection authority, the mandate and the accountability chain.

  ### What is this social instance?

  > An electoral system fixes *how preference becomes a seat*. It answers six questions: how many seats a district chooses (district magnitude), where the district boundaries fall (apportionment and boundary rules), what the ballot allows the voter to say (categorical, ordinal or list), which formula converts votes into allocations (plurality, majority, proportional, mixed), what entry threshold applies, and at which tier the seats are finally assigned.

  > The design space is large because the questions are separable: one can hold single-member districts and change the ballot, or hold a proportional formula and change the district magnitude, and each change produces a different accountability structure.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: one electoral system, decomposed at the depth of its rule components — the districts, the ballot, the formula, the threshold, the tier, the franchise and the calendar — with the families named as kinds.
  >
  > Stopping rule: a row is terminal when it names a component, a kind of component, or a rule element.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Institution` `(→ Part)` Electoral System | The rule set translating votes into seats. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure | Grouping: the units in which votes are cast and seats allocated. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure `(→ Kind)` Single-Member District | One seat per district; the constituency is a person-sized territory. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure `(→ Kind)` Multi-Member District | Several seats per district; magnitude is the master variable for proportionality. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure `(→ Component)` District Magnitude | The number of seats a district elects. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure `(→ Component)` Apportionment Rule | How seats are distributed across districts — population, registered voters, fixed quotas. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` District Structure `(→ Component)` Boundary Rule | Who draws the district lines, and on what criteria. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Ballot | Grouping: what the voter is allowed to express. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Ballot `(→ Kind)` Categorical Ballot | One mark for one candidate or party; no ranking. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Ballot `(→ Kind)` Ordinal Ballot | A ranking of candidates; the basis of alternative vote and STV. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Ballot `(→ Kind)` List Ballot | A vote for a party list, with or without preference for candidates on it. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Ballot `(→ Component)` List Openness | Whether the voter can reorder the list (open), cannot (closed), or can strike names (free). |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula | Grouping: the rule that turns counts into allocations. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Kind)` Plurality Formula | The largest share wins, whether or not it is a majority. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Kind)` Majority Formula | A majority is required; a runoff or an alternative-vote transfer supplies it. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Kind)` Proportional Formula | Seats are allocated in proportion to support, by quota or by divisor. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Kind)` Mixed Formula | Constituency seats plus list seats, compensatory or parallel. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Component)` Quota Rule | The votes-per-seat quota (Hare, Droop) and the treatment of remainders. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Formula `(→ Component)` Divisor Rule | The sequence of divisors (D'Hondt, Sainte-Laguë) that allocates seats by highest average. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Threshold | The minimum support required for a party to enter the allocation. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Aggregation Tier | Grouping: the level at which the final allocation is made. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Aggregation Tier `(→ Kind)` Compensatory Tier | List seats correct the proportionality lost in the districts (MMP). |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Aggregation Tier `(→ Kind)` Parallel Tier | District and list seats are allocated separately, without correction (MMM). |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Suffrage Rule | Who is entitled to vote, and whether voting is compulsory. |
  | `Institution` `(→ Part)` Electoral System `(→ Part)` Electoral Calendar | Fixed terms, dissolutions, and the timing of the vote. |
END
---

# Electoral System

> An **electoral system** is the rule set that converts votes into seats: how many representatives a district chooses, how the ballot lets a voter express a preference, which formula turns counts into allocations, what threshold a party must clear, and at which tier the seats are finally assigned. It is the mechanical half of representation — the part that can be written down, counted and audited — and it is what the [Representation System](/view.html?p=notes/social/collective/governance/representation/system/system.md) leaves to one side when it fixes the constituency, the mandate and the accountability chain.

> The rules are not neutral: the same votes produce different parliaments under different formulas, and the choice of formula shapes the number of parties, the kind of campaign a candidate runs, and whether a government is formed by coalition or by a single winner. This note treats the systems as a design space with trade-offs, not as a ranking.

## Formulation

(TBD)

## The six decisions

| Decision | What it fixes | Typical options |
| --- | --- | --- |
| **District magnitude** | How many seats a district elects — the strongest single predictor of proportionality | 1 (SMD), 3–5 (small), 6–20 (regional), national pool |
| **Boundaries and apportionment** | Which voters are grouped, and how many seats each unit gets | Population, registered voters, fixed territorial quotas; independent commission or legislature |
| **Ballot** | What the voter can express | One mark; a ranking; a party list; open or closed list |
| **Formula** | How votes become seats | Plurality, majority, largest remainder, highest average, STV, mixed |
| **Threshold** | The price of entry | None; 3–5% national; a district quota; an electoral threshold plus a seat trigger |
| **Tier** | Where the final allocation happens | Single tier; district plus national compensation; parallel tiers |

## Families

| Family | Formula | Typical magnitude | Examples | Characteristic trade-off |
| --- | --- | --- | --- | --- |
| **First-past-the-post** | Plurality in single-member districts | 1 | UK, US House, Canada, India | Constituency accountability at the price of large disproportionality and wasted votes |
| **Block vote** | Plurality with several seats per district, each voter casting as many votes as seats | 2–6 | Singapore's group constituencies; historical colonial assemblies | Strong party sweep; minority representation can vanish |
| **Two-round majority** | Majority in the first round, runoff between the leaders | 1 | France (presidential and legislative), Brazil | A clear winner at the price of a second election and deal-making between rounds |
| **Alternative vote / instant runoff** | Ordinal ballot, eliminate the last and transfer | 1 | Australia (House), Ireland's presidential election | Majority without a second trip to the polls; transfer patterns are opaque |
| **Closed-list PR** | Quota or divisor over party lists | 5–150 | Spain, Israel, South Africa | Highly proportional, but the personal vote disappears and party leaders control placement |
| **Open-list PR** | Preference votes reorder the list | 5–150 | Netherlands, Finland, Brazil, Sweden | Voter choice over candidates; internal party competition can fragment campaigns |
| **STV** | Quota (Droop) with surplus transfers across a ranked ballot | 3–5 | Ireland (Dáil), Malta, Australia (Senate) | Candidate-centred PR; complex counts and large ballot papers |
| **MMP (compensatory mixed)** | District seats plus list seats that correct the result | 1 plus list | Germany, New Zealand (since 1996), Scotland, Wales | Proportional outcome with a local member; two votes and possible overhang or decoy lists |
| **Parallel mixed (MMM)** | District and list seats allocated independently | 1 plus list | Japan (since 1994), Russia, Mexico | Simplicity and local members, but the list tier does not correct the districts |
| **SNTV** | Plurality in multi-member districts, one vote per voter | 3–5 | Japan (1947–1993), Taiwan, Korea historically | Factional competition inside parties; wasted votes and unstable factions |
| **Indirect / collegiate** | An intermediate body selects the office-holder | n/a | US Electoral College; indirect senates | Territorial or federal weighting at the price of delegation distance |

## The mechanics

**Quotas and remainders.** A proportional formula begins by computing a votes-per-seat quota. The Hare quota is $Q = V/S$; the Droop quota is $Q = \lfloor V/(S+1) \rfloor + 1$. Seats go to parties that reach the quota, and the remaining seats are distributed by largest remainder (the Hamilton method) or by a second count.

**Divisors.** Divisor methods skip the quota and award each seat, one at a time, to the party with the highest average. D'Hondt divides by 1, 2, 3, … and systematically favours larger parties; Sainte-Laguë divides by 1, 3, 5, … and is markedly more proportional; the modified Sainte-Laguë (first divisor 1.4) is used to deter very small parties. The choice between them is a choice about how much the system rewards size.

**Thresholds and wasted votes.** A legal threshold excludes parties below it; a natural threshold emerges from district magnitude. Every excluded vote and every vote for a losing candidate in a single-member district is a wasted vote, and the size of the wasted pool is one measure of how much representation is being traded away for other goods.

**Apportionment and boundaries.** Seats must be assigned to districts, and districts must be drawn. Population, registered voters or turnout may be the basis, and each choice advantages a different kind of area — the young, the mobile, the urban or the rural. Boundary drawing is the point where the system is most exposed to manipulation: malapportionment (unequal district sizes) and gerrymandering (boundaries drawn for partisan effect) are the two classic failures, and independent commissions are the standard remedy.

**Ballot structure and the personal vote.** Whether a voter can choose a candidate or only a party determines whether the representative's incentive is to serve the constituency or the party leadership. Carey and Shugart rank formulas by how strongly they reward a personal vote; the ranking runs from closed lists at one end to STV and open lists at the other.

## What the rules do

- **Duverger's law.** Plurality in single-member districts tends to produce two parties. The mechanism is usually split into a *mechanical* effect — the formula under-rewards third parties in seats — and a *psychological* effect — voters abandon hopeless candidates and elites refrain from entering. The law holds better at the district level than nationally: India and Canada return many parties under FPTP because their support is regionally concentrated.
- **District magnitude is the master variable.** For proportional systems, the number of seats per district predicts proportionality better than the formula itself (Taagepera & Shugart). Small districts behave almost like single-member ones; large districts approach pure proportionality.
- **Proportionality and the party count.** PR raises the effective number of parties (Laakso–Taagepera: $N = 1/\sum_i p_i^2$) and lowers disproportionality (Gallagher index: $G = \sqrt{\tfrac{1}{2}\sum_i (v_i - s_i)^2}$). The causal direction is contested: the rules shape the party system, and the party system also shapes the rules.
- **Government formation.** PR multiplies coalition possibilities and can lengthen formation; plurality tends to single-party government. Neither is a guarantee, and the "stability" argument for plurality depends on how stable the alternatives actually are.
- **Constituency service.** Single-member districts reward casework and local presence; closed lists reward party loyalty. The personal-vote literature makes this the central design trade-off, not an incidental one.
- **Turnout and inclusion.** Compulsory voting, weekend voting, district size and the perceived competitiveness of the race all move turnout; party-list quotas and reserved seats are the standard instruments for women's and minority representation, and their effect depends on placement rules.
- **Contamination.** In mixed systems the two tiers interact: the existence of a proportional tier can loosen coordination in the district tier, and the district tier can pull the list tier toward local notables. The tiers are not independent experiments.

## Trade-offs

| Trade-off | One side | The other |
| --- | --- | --- |
| **Proportionality vs. accountability** | Seats match votes; minorities are represented | A named member answers to a named constituency |
| **Party cohesion vs. the personal vote** | Programmatic government and disciplined parties | Candidates with their own local base |
| **Simplicity vs. expressiveness** | A single mark, an easy count, a clear result | Ranked or preferential ballots that carry more information |
| **Stability vs. representativeness** | Single-party government, clear responsibility | Coalition government, broader consent |
| **Local vs. national aggregation** | Territorial representation and local interests | Nationwide proportionality and national parties |

## Failure modes

- **Malapportionment** — districts of very unequal population, which silently weights some votes more than others.
- **Gerrymandering** — boundaries drawn to pack or crack a partisan or communal group.
- **Threshold exclusion** — a party with real support left outside the chamber, and its voters with no representation.
- **Wasted votes** — safe seats and excluded lists that make participation feel pointless.
- **Ballot and count failures** — confusing ballot design, opaque transfer rules, and recounts without audit trails.
- **Formal competition without contestation** — elections held under rules that make the incumbent's defeat practically impossible; the system exists, the choice does not.

## QA

### Does PR cause more parties, or do more parties cause PR?

> Both, with a lag. Duverger's law describes a tendency, not an iron law, and the historical record shows party systems adopting rules that suit their existing shape as well as rules reshaping party systems. The safer claim is that PR **permits** a larger party system and plurality **compresses** it.

### Is first-past-the-post the cause of two-partyism?

> At the district level it rewards the largest party and punishes dispersed third support, which is the mechanical effect. Nationally the result depends on how support is distributed: regionally concentrated third parties survive under FPTP because they win seats somewhere. The law is about incentives, not arithmetic alone.

### Is "more proportional" the same as "more democratic"?

> No. Proportionality measures the fit between votes and seats; democracy also depends on accountability, turnover, the quality of the choice, and whether the election is free. A perfectly proportional chamber chosen from a closed list with no competition is not more democratic than a disproportional one with real contestation.

### Where does sortition fit?

> Sortition selects representatives without an electoral system: there are no districts, formulas or thresholds, only a sampling rule. It belongs to the [Representation System](/view.html?p=notes/social/collective/governance/representation/system/system.md) design space as an alternative selection mechanism, not as a variant of the electoral system.

## See also

- [Representation](/view.html?p=notes/social/relation/representation.md) — the concept the system mechanises.
- [Representation System](/view.html?p=notes/social/collective/governance/representation/system/system.md) — the design space this note is a component of.
- [Representation shelf](/view.html?p=notes/social/collective/governance/representation/readme.md) — elections, constituencies, representation systems.
- [Representative](/view.html?p=notes/social/collective/governance/actor/representative.md) — the figure the rules select.
- [Legislature](/view.html?p=notes/social/actor/legislature.md) — the institution the seats compose.
- [Political Party](/view.html?p=notes/social/actor/political-party.md) — the organization the formula rewards or punishes.
- [Polity](/view.html?p=notes/social/collective/polity/polity.md) — the collective the system represents.
- [Government](/view.html?p=notes/social/collective/governance/actor/type/government.md) — what the allocation produces.
- [Rule](/view.html?p=notes/social/dynamic/action/guidance/rule.md) — the guidance type an electoral system is a regime of.
- [City-Based Representation](/view.html?p=notes/social/collective/governance/representation/system/city-based-representation.md) — an indirect design that replaces the electoral system with municipal selection.
- [Direct-Democratic Variants](/view.html?p=notes/social/collective/governance/system/municipal/direct-democratic.md) — the referendum and assembly alternatives to election.
- Polities used as examples: [UK](/view.html?p=notes/social/collective/polity/instance/gbr/uk.md) · [United States](/view.html?p=notes/social/collective/polity/instance/usa/united-states-of-america-usa.md) · [Germany](/view.html?p=notes/social/collective/polity/instance/deu/germany.md) · [Netherlands](/view.html?p=notes/social/collective/polity/instance/nld/netherlands.md) · [Israel](/view.html?p=notes/social/collective/polity/instance/isr/israel.md) · [India](/view.html?p=notes/social/collective/polity/instance/ind/india.md) · [Japan](/view.html?p=notes/social/collective/polity/instance/jpn/japan.md) · [New Zealand](/view.html?p=notes/social/collective/polity/instance/nzl/new-zealand.md) · [France](/view.html?p=notes/social/collective/polity/instance/fra/france.md)

## References

- Duverger, Maurice (1954). *Political Parties: Their Organization and Activity in the Modern State*. New York: Wiley.
- Riker, William H. (1982). "The Two-Party System and Duverger's Law: An Essay on the Discipline of Political Science". *American Political Science Review* 76 (4): 753–766.
- Taagepera, Rein & Shugart, Matthew S. (1989). *Seats and Votes: The Effects and Determinants of Electoral Systems*. New Haven: Yale University Press.
- Taagepera, Rein (2007). *Predicting Party Sizes: The Logic of Simple Electoral Systems*. Oxford University Press.
- Lijphart, Arend (1994). *Electoral Systems and Party Systems: A Study of Twenty-Seven Democracies, 1945–1990*. Oxford University Press.
- Lijphart, Arend (1999). *Patterns of Democracy*. New Haven: Yale University Press.
- Cox, Gary W. (1997). *Making Votes Count: Strategic Coordination in the World's Electoral Systems*. Cambridge University Press.
- Shugart, Matthew S. & Carey, John M. (1992). *Presidents and Assemblies: Constitutional Design and Electoral Dynamics*. Cambridge University Press.
- Carey, John M. & Shugart, Matthew S. (1995). "Incentives to Cultivate a Personal Vote: A Rank Ordering of Electoral Formulas". *Electoral Studies* 14 (4): 417–439.
- Laakso, Markku & Taagepera, Rein (1979). "Effective Number of Parties: A Measure with Application to West Europe". *Comparative Political Studies* 12 (1): 3–27.
- Gallagher, Michael (1991). "Proportionality, Disproportionality and Electoral Systems". *Electoral Studies* 10 (1): 33–51.
- Sartori, Giovanni (1994). *Comparative Constitutional Engineering: An Inquiry into Structures, Incentives and Outcomes*. New York University Press.
- Farrell, David M. (2011). *Electoral Systems: A Comparative Introduction* (2nd ed.). Basingstoke: Palgrave Macmillan.
- Norris, Pippa (2014). *Why Electoral Integrity Matters*. Cambridge University Press.
- [Reynolds, Andrew, Reilly, Ben & Ellis, Andrew (2008). *Electoral System Design: The New International IDEA Handbook*](https://www.idea.int/publications/catalogue/electoral-system-design-new-international-idea-handbook). Stockholm: International IDEA.
- [Electoral system — Wikipedia](https://en.wikipedia.org/wiki/Electoral_system) · [Comparison of electoral systems — Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_electoral_systems)
- [Philosophia Socialium et Operis](/view.html?p=notes/philosophia-socialium-et-operis.md) — the schema this note follows
- [Representation System](/view.html?p=notes/social/collective/governance/representation/system/system.md) · [Representation](/view.html?p=notes/social/relation/representation.md) — the corpus neighbours
