---
tags: [note, social, polity, region, flanders, belgium]
qa:
 - Can a region be a polity without being a nation?
 - What does merging the Region and the Community into one parliament actually buy?
 - Why did Flanders industrialise later than Wallonia and then overtake it?
 - Is the Antwerp chemical cluster an asset or a stranded asset?
 - Does a region with tax autonomy but no macroeconomic policy have real economic agency?
 - What holds the Flemish coalition together when the parties disagree on confederalism?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Flanders belongs to the `Polity` social element type — `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` — and within it to the `Federated Unit` sub-kind: a constituent polity of a federation holding constitutionally guaranteed authority over its own territory.** Its layer is **Ontic** where it exists extra-mentally (territory administered, institutions ruling) and **Synontic** where it exists through shared recognition (a Flemish community that recognises itself as one, and that does not exactly coincide with the territory).

  It is not a `State`: Flanders claims no sovereignty and no monopoly of supreme authority — that remains with the Belgian federal state, however contested the boundary. It is not a `Nation`: the Flemish nation extends to Brussels, where the Flemish Community exercises competences but the Flemish Region does not, so nation and region are deliberately non-coextensive. And it is not a `Government`: the Flemish Government is the incumbent administration, while Flanders the polity persists across coalitions.

  Readable secondarily as an `Interaction Unit` — a bounded entity that negotiates with the federal state and the other regions — and as an `Institution`, where the merged Community–Region arrangement just is its stabilised governing rules. Those are prose readings, not second trees.

  ### What is this social instance?

  > Flanders fixes *who rules whom, where, over what*: a **territory** (the five provinces of Antwerp, East Flanders, West Flanders, Flemish Brabant and Limburg), a **political community** (the Dutch-speaking population, plus the Flemish institutions in Brussels), a **governing apparatus** (parliament, government, administration), and a **bundle of competences** transferred by six successive state reforms between 1970 and 2014.
  >
  > The merger is the thing to understand first, because everything else follows from it. Belgium created two kinds of sub-state entity in 1980: **Regions**, which own territory-bound matters (economy, employment, infrastructure, environment, spatial planning), and **Communities**, which own person-bound matters (language, culture, education, welfare). Wallonia and the French Community kept them separate; Flanders merged its Region and its Community into one parliament and one government at once. The result is a polity that can run an industrial policy and a school system from the same cabinet — a coherence no other Belgian entity has.
  >
  > The asymmetry between nation and territory is the second thing. Brussels is the capital of Flanders and the seat of its parliament and government, but Brussels is a separate region; the Flemish Community operates there, the Flemish Region does not. This is not an administrative detail — it is the constitutional expression of the unresolved question of what Flanders is a polity *of*.

  ### What is the recursive instance decomposition of this social instance?

  > Boundary: the polity as an institutional body — its territory, community, governing organs, administration and constitutional relations. The economic sectors it governs, the firms in them and the research institutions it funds are associated, not parts.
  >
  > Stopping rule: a row is terminal when it names a governing organ, a constitutional relation or a competence whose own decomposition lives elsewhere.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique. Level of organization: **macro** throughout — a federated unit of a state is a macro-scale polity. Limitation checklist for the segment: **Scale** (the same institution is macro for the region and meso for the federation), **Partial Observability** (competence boundaries are settled in constitutional text and in practice that diverges from it), **Non-Repeatability** (each state reform is a unique political settlement), **Uncertainty** (the direction of further devolution is contested by the governing parties themselves).

  | Instance Tree Path | Description |
  | --- | --- |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders | Bound root instance: the northern Belgian region, governed from Brussels, exercising merged regional and community competences. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Territory | The 13,522 km² of the Flemish Region, organised into five provinces and 300 municipalities. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Political Community | The Dutch-speaking community the polity governs — larger than the territory, since it includes the Flemish institutions in Brussels. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Flemish Parliament | The 124-member legislature, 118 elected in Flanders and 6 in Brussels; directly elected since 1995. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Flemish Parliament `(→ Component)` Community Commission | The component through which the parliament acts on community competences for Brussels. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Flemish Government | The executive: a Minister-President and up to ten ministers, drawn from and accountable to the parliament. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Part)` Flemish Administration | The departments and agencies that execute policy — EWI, VLAIO, PMV, FIT, VITO and the rest. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Component)` Regional Competences | The territory-bound bundle: economy, employment, infrastructure, environment, spatial planning, housing, energy, agriculture. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Component)` Community Competences | The person-bound bundle: education, culture, language, welfare, health and family policy. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Association)` Belgian Federal State | The federation of which it is a unit; holds sovereignty, currency, foreign policy, social security and the constitutional power to devolve more. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Association)` Walloon Region and Brussels-Capital Region | The sibling units; partners through the inter-regional and inter-ministerial bodies, competitors for investment and for federal transfers. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Has) Intention` Coalition Agreement | The five-year governing programme negotiated by the parties that form the government — the polity's operative intention. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Has) Action Organization` Merged Region–Community Structure | The single-parliament, single-government arrangement adopted in 1980, which no other Belgian entity has. |
  | `Social Compound` `(→ Part)` `Collective` `(→ Kind)` `Political Collective` `(→ Kind)` `Polity` `(→ Kind)` `Federated Unit` `(→ Instance)` Flanders `(→ Has) Action Instrument` Fiscal and Funding Instruments | The Flemish tax base and the federal transfers that finance it — autonomy over spending, limited autonomy over revenue. |
END
---

# Flanders

> **Flanders** (*Vlaams Gewest*) is the northern region of Belgium: about 6.7 million people across 13,522 km², roughly 58% of the country's population and about 60% of its GDP. It is a federated unit of the Belgian federal state, and its institutional peculiarity is that its **Region and its Community were merged** — a single Flemish Parliament and a single Flemish Government exercise both the territorial competences of a region and the cultural and educational competences of a community.

> A region is not a country, and a profile of one cannot be a shortened country profile: Flanders has no currency, no army, no macroeconomic policy and no independent representation abroad, but it does hold most of what determines productivity — education, research, infrastructure, spatial planning, environment and employment policy.

## Formulation

(TBD)

## Meta

| Field | Description |
| --- | --- |
| **Entity** | Flanders (Vlaams Gewest / Vlaamse Gemeenschap) |
| **Status** | Federated unit of the Kingdom of Belgium |
| **Capital** | Brussels (seat of parliament and government; not part of the Flemish Region) |
| **Population** | ≈6.7 million (2023) |
| **Area** | 13,522 km² |
| **Provinces** | Antwerp, East Flanders, West Flanders, Flemish Brabant, Limburg |
| **Languages** | Dutch (official); French facilities in a ring of municipalities; Brussels is bilingual |
| **Currency** | Euro (via the Belgian federal state and the Eurosystem) |
| **Competence base** | Six state reforms, 1970–2014 |
| **Profile status** | In progress |

## Economic History

| Period | Production Space | Technical Mastery | Technical Dynamics | Economic Idea Space |
| --- | --- | --- | --- | --- |
| Pre-1800 | Medieval cloth towns (Bruges, Ghent, Ypres); rural linen spinning and weaving | Guild handicraft; watermills; shipbuilding | Urban guild regulation; Hanseatic and Iberian trade circuits | Mercantilism; urban privileges; the cloth staple |
| 1799–1860 | Ghent cotton mills — the first mechanised textile industry on the continent | Mechanised spinning and weaving imported from Britain; steam engines | Technology smuggling (Lieven Bauwens, 1799); machine building in Ghent | Continental industrialism; liberal free trade |
| 1860–1914 | Mature textiles, Antwerp as a transit port, agriculture still dominant in the countryside | Skilled textile operatives; port and railway engineering | Flanders poor relative to Wallonia; labour migrates south to the coal and steel belt | Catholic social thought; the early Flemish Movement |
| 1914–1945 | War destruction (Ypres, the Westhoek); port recovery; first petrochemical plants at Antwerp | Chemical engineering; electrical engineering | Language laws open Dutch-language education; Ghent University becomes Dutch in 1930 | Flemish nationalism; corporatist economic ideas |
| 1945–1973 | Port–industrial complex; foreign assembly plants; textiles modernised | Mass-production engineering; process chemicals; automotive assembly | 1959 expansion law attracts foreign capital; Ford Genk (1964), Volvo Ghent (1965) | Keynesian growth; regional development policy |
| 1973–1990 | Textile and shipyard contraction; services expand; logistics emerges | Automation; containerisation; ICT adoption | Deindustrialisation of the old sectors; Antwerp grows as a chemical and logistics hub | Neoliberal turn; the first state reforms |
| 1990–2008 | Chemicals, pharmaceuticals, logistics, ICT; knowledge-intensive services | Semiconductor R&D (imec); biotechnology; process integration | Federalisation gives the region its own instruments; PMV and FIT founded | Innovation systems; cluster policy; Lisbon Agenda |
| 2008–2019 | Post-crisis consolidation; automotive restructuring; digital services | Industry 4.0; mechatronics; cleantech | Ford Genk closes (2014); Flanders Make founded; circular-economy programmes | Smart specialisation; circular economy; "Vlaanderen Radicaal Digitaal" |
| 2019–2025 | Pharma scale-up (vaccine production), semiconductors, energy transition | High-tech manufacturing; bioprocessing; hydrogen | COVID-19 vaccine production at Puurs; nitrogen permit crisis constrains farming; energy-price shock | Green Deal alignment; strategic autonomy; defence of the chemical cluster |

## Actor Space

> The actor space of a region is not the same as that of a state: it contains a legislature that legislates on a defined list of matters, an administration that has no macroeconomic instruments, firms that are mostly private and mostly foreign-owned, and research institutions that are formally independent but funded by the region.

### Institutional Space

| Institution | Description | Established | Defunct | Leader (2025) | Parent |
| --- | --- | --- | --- | --- | --- |
| Flemish Parliament | 124-member legislature; directly elected since 1995 | 1980 (as Flemish Council); direct elections 1995 | — | Speaker | Flemish polity |
| Flemish Government | Minister-President plus up to ten ministers | 1981 (as Flemish Executive) | — | Minister-President (from 2024) | Flemish polity |
| Departement Economie, Wetenschap en Innovatie (EWI) | Department setting economic, science and innovation policy | — | — | Secretary-General | Flemish Government |
| VLAIO | Agency for Innovation and Entrepreneurship; merged IWT and the Enterprise Agency | 2015 | — | Administrator-General | EWI |
| PMV | Flemish investment company: venture capital, growth finance, guarantees | 1994 | — | CEO | Flemish Government |
| FIT | Flanders Investment & Trade: export promotion and inward investment | 2005 | — | CEO | Flemish Government |
| VITO | Institute for technological research in cleantech, energy and materials | 1991 | — | CEO | Flemish Government |
| SERV | Social-economic council of employers and unions, advising the government | 1985 | — | Chair | Flemish Government |
| Statistiek Vlaanderen | Regional statistical office | — | — | — | Flemish Government |
| VDAB | Public employment service | 1989 | — | Administrator-General | Flemish Government |

### R&D Space

| Actor | Description | Established | Parent Organization | Flag |
| --- | --- | --- | --- | --- |
| KU Leuven | Largest Flemish university; nanotech, biotechnology, AI, materials | 1425 | Flemish Community | Oldest and highest-ranked |
| Ghent University (UGent) | Engineering, bioscience, agriculture, veterinary medicine | 1817 | Flemish Community | Dutch-language since 1930 |
| University of Antwerp (UAntwerpen) | Social sciences, biomedical, chemistry | 2003 (merger) | Flemish Community | Built on UFSIA, RUCA and UIA |
| Hasselt University (UHasselt) | Materials, ICT, biomedical, environmental sciences | 1971 | Flemish Community | Regional anchor in Limburg |
| **[imec](/view.html?p=notes/social/collective/governance/actor/instance/research/bel/imec.md)** | Nanoelectronics and chip scaling; the region's flagship research institute | 1984 | Flemish Government + universities | World-leading in semiconductor process research |
| VIB | Life-sciences research institute: cancer, neuroscience, plant systems | 1995 | Flemish Government | Strategic Research Centre |
| VITO | Cleantech, energy, materials and environmental technology | 1991 | Flemish Government | Strategic Research Centre |
| Flanders Make | Manufacturing research: mechatronics, robotics, Industry 4.0 | 2014 | Flemish Government | Strategic Research Centre |
| FWO | Research funding agency for university research | — | Flemish Community | Peer-reviewed project funding |
| Vlerick Business School | Management education and research | 1953 | Association with KU Leuven and UGent | Business-facing |

### Firm Space

> Headquarters in Flanders unless marked otherwise. Firms headquartered in Brussels (Solvay, Umicore, UCB, Etex) are excluded: they are Belgian firms with Flemish plants, not Flemish firms, and blurring that would make the profile wrong about its own object.

| Firm | Sector | Description | Established | Note |
| --- | --- | --- | --- | --- |
| AB InBev | Brewing | World's largest brewer; Den Hoorn brewery, Leuven | 1366 (brewery); 2008 (group) | Global headquarters in Leuven |
| Bekaert | Advanced materials | Steel wire and cord, coating technologies | 1880 (Kortrijk) | Family firm turned multinational |
| Agfa-Gevaert | Imaging and materials | Medical imaging, printing, membranes | 1867 / 1964 | Mortsel |
| Barco | Electronics | Display and projection systems for cinema, control rooms, healthcare | 1934 (Kortrijk) | |
| Melexis | Semiconductors | Automotive sensor ICs and microsystems | 1988 (Tessenderlo) | Grown out of a spin-off |
| Janssen Pharmaceutica | Pharmaceuticals | Vaccines, oncology, infectious disease; J&J subsidiary | 1953 (Beerse) | Anchor of the Flemish pharma cluster |
| Materialise | Digital manufacturing | 3D printing software and medical implants | 1990 (Leuven) | |
| Colruyt | Retail | Discount supermarkets, food wholesale | 1928 (Halle) | |
| KBC | Banking | Bank and insurer, Benelux and Central Europe | 1998 (merger) | |
| Proximus | Telecommunications | Incumbent telecom operator | 1994 (as Belgacom) | |
| Telenet | Telecommunications | Cable operator | 1996 (Mechelen) | |
| Volvo Car Gent | Automotive | Passenger car assembly; electrified models | 1965 | The last vehicle plant in Flanders after Ford Genk closed |
| Deceuninck | Building products | PVC window and door systems | 1937 | |
| Ontex | Consumer goods | Personal hygiene products | 1979 (Aalst) | |
| Larian Studios | Games | Role-playing games | 1996 (Ghent) | |
| argenx | Biotechnology | Antibody therapeutics | 2008 (Ghent) | |

### Evolution

| Period | Characterization |
| --- | --- |
| Pre-1800 | Guild-regulated urban craft in Bruges and Ghent; rural linen as the dominant export industry |
| 1799–1860 | Ghent becomes the "Manchester of the continent"; mechanised cotton, machine building, a nascent industrial bourgeoisie |
| 1860–1914 | Textiles mature and Antwerp grows as a transit port; the Flemish countryside stays poor and agricultural; labour emigrates to Wallonia |
| 1914–1945 | War destroys the Westhoek; the port and its industry recover; Dutchification of education creates a Flemish technical elite |
| 1945–1973 | Expansion law attracts foreign plants; port–industrial complex at Antwerp; the welfare gap with Wallonia closes |
| 1973–1990 | Textiles and shipbuilding contract; services and logistics expand; Flanders overtakes Wallonia in income per head |
| 1990–2008 | Federalisation supplies regional instruments; PMV, FIT and imec-era research policy; chemicals and pharma consolidate |
| 2008–2019 | Crisis and restructuring; Ford Genk closes in 2014; the region pivots to Industry 4.0 and circular economy |
| 2019–2025 | Vaccine manufacturing scales up; semiconductor and hydrogen strategies; the nitrogen crisis divides the governing coalition from farming |

## Production Space

> Flanders has a small, open, service-heavy economy with an unusually large chemical and pharmaceutical base for its size. Its productive structure is concentrated in a port complex, a pharma cluster, a machinery and mechatronics base, and a logistics and digital services sector — plus a declining textile industry that still matters regionally in the Kortrijk area.

### Industry Structure

| Industry | Sector | Product | Value Addition |
| --- | --- | --- | --- |
| Petrochemicals and plastics | Chemicals | Base chemicals, polymers, specialties (Antwerp cluster) | High — integrated feedstock chains and cracker economics |
| Pharmaceuticals and biotechnology | Life sciences | Vaccines, biologics, small molecules, contract manufacturing | Very high — R&D intensity and export value per tonne |
| Automotive assembly | Manufacturing | Passenger cars, increasingly electrified (Volvo Ghent) | Medium — assembly-weighted, exposed to model allocation |
| Machinery and mechatronics | Equipment | Textile machinery, handling systems, precision components | High — engineering content and after-sales service |
| Food and beverages | Processing | Beer, chocolate, processed food, frozen vegetables | High — brand value and export orientation |
| Logistics and ports | Transport | Container, bulk and chemical throughput (Antwerp-Bruges) | Medium — coordination and value-added logistics |
| ICT and digital | Services | Semiconductors, software, 3D printing, gaming | High and rising |
| Textiles | Manufacturing | Technical textiles, carpets, niche apparel | Low and shrinking since the 1970s |
| Diamonds | Trade | Rough and polished diamonds (Antwerp) | High per unit value, structurally declining |
| Energy | Utilities | Offshore wind, gas-fired generation, hydrogen import plans | Medium — capital-intensive, policy-driven |

### Evolution

| Period | Characterization |
| --- | --- |
| Pre-1800 | Linen and cloth for export; agriculture dominant; Antwerp a transit port under successive foreign rulers |
| 1799–1860 | Cotton textiles mechanise in Ghent; Belgium is the first continental country to industrialise, but the industry concentrates in Wallonia |
| 1860–1914 | Textiles peak; Antwerp's port grows; Flanders remains the poorer half of the country |
| 1914–1945 | War damage and interwar stagnation; the first petrochemical installations appear at Antwerp |
| 1945–1973 | Port–industrial complex built around oil refining and chemicals; foreign-owned assembly plants spread across the region |
| 1973–1990 | Textile, shipyard and coal employment collapses; logistics, services and chemicals absorb the workforce |
| 1990–2008 | Pharma, semiconductors and logistics become the growth sectors; Antwerp consolidates as Europe's second port |
| 2008–2019 | Manufacturing employment falls further; value shifts to services, R&D and high-tech niches |
| 2019–2025 | Pharma and semiconductors carry exports; energy-intensive chemicals face carbon costs; hydrogen and battery value chains are targeted |

## Human Training System

> Education is a **Community** competence, which in Flanders means the same parliament that sets industrial policy also runs the schools. That is the practical dividend of the 1980 merger: a region that can align curricula, apprenticeships and research funding with its own economic strategy.

| Year | Area | Institution | Description |
| --- | --- | --- | --- |
| 1817 | Higher education | Ghent University | Founded as a state university; Dutch-language from 1930 |
| 1930 | Language | Ghent University | Dutchification — the symbolic foundation of a Flemish educated class |
| 1960s–70s | Higher education | Regional university centres | Antwerp, Hasselt and Leuven expand; access widens beyond the elite |
| 1989 | Governance | Flemish Community | Education transferred to the Community in the third state reform |
| 1991 | Research | FWO and IWT | Funding split into fundamental (FWO) and applied (IWT) channels |
| 2003 | Higher education | University of Antwerp | Merger of three Antwerp institutions into one university |
| 2013 | Higher education | Associations | University colleges integrated into universities through associations |
| 2012– | STEM | STEM action plan | Policy push to raise graduates in science, technology, engineering and mathematics |
| 2015 | Innovation | VLAIO | Single agency for innovation and enterprise support |
| 2019– | Vocational | Dual learning | Apprenticeship reform combining school and workplace training |
| 2019– | Employment | VDAB | Regional employment service retrained for digital and technical shortages |

## Industrial Policy History

| Period | Key Policies and Developments |
| --- | --- |
| 1959 | **Expansion law** — tax and capital incentives for foreign investment; the instrument that industrialised Flanders after the war |
| 1966 | Regional expansion legislation; industrial estates and port infrastructure built out |
| 1970s | Sectoral rescue of textiles and shipbuilding; first regional development companies (GOMs) |
| 1980–1988 | Second and third state reforms; the region gains economy, employment and, from 1989, education |
| 1994 | **PMV** founded — the region's investment arm, replacing the GOM structure |
| 1995–2005 | Cluster policy; strategic research centres funded (imec, VIB, VITO); FIT created in 2005 |
| 2006–2014 | Lisbon-era innovation policy; IWT project funding; Flanders Make created in 2014 as the manufacturing research centre |
| 2015 | **VLAIO** created by merging IWT and the Enterprise Agency — one door for firms |
| 2016 | **Visie 2050** — long-run strategy: circular economy, digitalisation, lifelong learning |
| 2020 | **Vlaamse Veerkracht** recovery plan after COVID-19 — investment in care, digitalisation and the energy transition |
| 2021–2025 | Hydrogen strategy, battery value chain, semiconductor support; **nitrogen decree** and permit crisis set farming against industry and nature |
| 2024 | New coalition agreement shifts emphasis toward competitiveness, nuclear energy and fiscal discipline |

## QA

- Can a region be a polity without being a nation?
- What does merging the Region and the Community into one parliament actually buy?
- Why did Flanders industrialise later than Wallonia and then overtake it?
- Is the Antwerp chemical cluster an asset or a stranded asset under carbon pricing?
- Does a region with tax autonomy but no macroeconomic policy have real economic agency?
- What holds the Flemish coalition together when its parties disagree on confederalism?

## References

- [Flanders](https://en.wikipedia.org/wiki/Flanders)
- [Flemish Region](https://en.wikipedia.org/wiki/Flemish_Region)
- [Flemish Parliament](https://en.wikipedia.org/wiki/Flemish_Parliament)
- [Flemish Government](https://en.wikipedia.org/wiki/Flemish_Government)
- [State reform of Belgium](https://en.wikipedia.org/wiki/State_reform_of_Belgium)
- [Port of Antwerp-Bruges](https://en.wikipedia.org/wiki/Port_of_Antwerp-Bruges)
- [Imec](https://en.wikipedia.org/wiki/Imec)
- [Economy of Belgium](https://en.wikipedia.org/wiki/Economy_of_Belgium)
- [Flemish Government](https://www.vlaanderen.be/)
- [VLAIO](https://www.vlaio.be/)
- [PMV](https://www.pmv.eu/)
- [Flanders Investment & Trade](https://www.flandersinvestmentandtrade.com/)
- [imec](https://www.imec-int.com/)
- [VIB](https://www.vib.be/)
- [VITO](https://vito.be/)
- [Flanders Make](https://www.flandersmake.be/)
- [FWO](https://www.fwo.be/)
- [Statistiek Vlaanderen](https://www.statistiekvlaanderen.be/)
- [National Bank of Belgium](https://www.nbb.be/)
- [Eurostat](https://ec.europa.eu/eurostat)
- [Polity](/view.html?p=notes/social/collective/polity/polity.md)
- [Belgium](/view.html?p=notes/social/collective/polity/instance/bel/belgium.md)
- [A Template to Profile a Country](/view.html?p=notes/social/collective/governance/writing/informe/a-guide-to-profile-a-country.md)
- [Technology](/view.html?p=notes/technica/meta/tecnica.md)
