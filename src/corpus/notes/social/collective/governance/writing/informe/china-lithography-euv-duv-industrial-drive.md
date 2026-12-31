---
tags: [note, social, governance, china, lithography, semiconductor, industrial-policy, report]
qa:
  - What is the difference between DUV and EUV lithography, and why does EUV require a different industrial system?
  - What does the capillary Z-pinch EUV source paper prove, and what does it not prove?
  - Which Chinese firms, institutes, programs and financiers make up the lithography drive?
  - How should we read the 2025–2026 claims about Chinese EUV prototypes and domestic immersion DUV tools?
---

# China's Lithography Drive: DUV, EUV and the Industrial System of Patterning

> China's lithography drive is usually told as a race to catch ASML. That framing captures the commercial stakes but misses the object of the effort. A leading-edge lithography capability is not a single machine or a single breakthrough: it is an industrial system joining exposure sources, ultra-precision optics, masks, photoresists, tracks, stages, vacuum and thermal control, metrology, process recipes, spare parts and field service. China is pursuing that system at several levels at once — mature DUV production, immersion DUV qualification, EUV source and optics research, and a reported state-backed EUV prototype effort — and at each level the evidence has a different weight.

> This report maps the drive with the [Lithography Technology Set](/view.html?p=notes/technica/electrotenica/lithography-technology-set.md) as its technical frame. It covers the research programs, papers, researchers, firms, institutes, financing and milestones, and it separates what is publicly confirmed from what is claimed by companies or reported through unnamed sources. The paper supplied with the report — Zhao, Xu, Zhang and Wang's 2009 capillary Z-pinch discharge-produced plasma EUV source study — is treated as one research lineage inside that larger record, not as proof of a commercial EUV capability.

## The technology being driven

> The [Lithography Technology Set](/view.html?p=notes/technica/electrotenica/lithography-technology-set.md) is the right unit of analysis because lithography is a set of cooperating elements, not one technique. A scanner is only the most visible object in a chain that begins with a light source and ends with a qualified process window. DUV and EUV use the same broad patterning logic — illuminate a mask, project its image into resist, develop, measure and transfer the pattern — but they change almost every physical component of that logic.

| Regime | Exposure wavelength | Light source and optics | Mask and process | Where it sits in the drive |
| --- | --- | --- | --- | --- |
| **i-line** | 365 nm | Mercury lamp; refractive projection optics | Transmissive mask; conventional resist | Mature nodes; SMEE markets i-line scanners for 280 nm and above |
| **KrF** | 248 nm | Excimer laser; refractive optics | Transmissive mask; chemically amplified resist | Mature and mid-range nodes; SMEE markets KrF for 110 nm and above |
| **ArF dry** | 193 nm | ArF excimer laser; refractive optics in air | Transmissive mask; OPC and phase-shift techniques | China's established front-end tool class: SMEE's 90 nm-class dry ArF scanner |
| **ArF immersion** | 193 nm | ArF laser; projection optics with a water gap raising effective numerical aperture | Transmissive mask; immersion resist and topcoat; multi-patterning for finer pitches | The contested step: 28 nm-class tool testing and reported low-volume production, not yet a verified commercial fleet |
| **EUV** | 13.5 nm | Laser-produced plasma or discharge-produced plasma source; reflective Mo/Si multilayer optics in vacuum | Reflective mask; EUV resist; mask 3D effects, stochastics and contamination control | Laboratory source and optics results; reported prototype; no confirmed high-volume manufacturing scanner |

> DUV is not the past in this story. Most of the world's chips — and nearly all of China's current production — are made with DUV, and China's most advanced domestic logic production relies on DUV multi-patterning. The DUV drive matters because it is the existing industrial base on which any EUV effort must stand: resist, masks, metrology, stages, light sources and process control are shared capabilities. EUV adds a different source physics, reflective optics, vacuum and contamination regime, and a much harder power, stability and yield problem.

## The capability ladder

> A lithography claim means little unless it is placed on a rung of the capability ladder. The same word — "EUV," "28 nm," "immersion" — can describe a lab demonstration, a component delivery, a tool in test, or a fleet running production. The ladder below is the report's main diagnostic device.

| Rung | Question it answers | What China has publicly shown | What remains contested or absent |
| --- | --- | --- | --- |
| **Source and physics demonstration** | Can the required wavelength be generated in a laboratory? | Capillary Z-pinch DPP and laser-driven plasma EUV experiments; 13.5 nm emission; conversion-efficiency and metrology results | Stable, debris-controlled, long-lifetime source at production power and repetition rate |
| **Unit process and optics** | Can a component meet the optical or process specification? | 90 nm-class ArF projection objective and illumination; EUV two-mirror objective with wavefront error below 0.75 nm RMS and a 32 nm lab exposure; dual wafer stage; ArF source work | High-NA EUV optics, collector lifetime, mask and resist ecosystem, production metrology at leading-edge nodes |
| **Tool integration** | Can the components be assembled into a working scanner? | SMEE dry DUV scanners in commercial use; reported immersion DUV tool and reported EUV prototype | Public, independently verified performance; throughput, overlay, uptime and serviceability |
| **Production qualification** | Can a fab run the tool in a qualified process? | 90 nm-class tools in domestic lines; immersion DUV reported in validation at Chinese fabs | Sustained yield, defectivity and uptime in a commercial fab; EUV qualification not demonstrated |
| **High-volume manufacturing** | Can the tool sustain leading-edge output at competitive cost? | DUV multi-patterning for advanced logic and memory; no domestic EUV HVM | A domestic EUV scanner fleet; a competitive domestic immersion DUV fleet |

> The ladder is not a claim that China is only at the bottom. It is a way to stop a prototype from being read as a product. A lab exposure at 32 nm is a real optical achievement; it does not establish a 32 nm manufacturing node. A working EUV light source that has not exposed a wafer is a source milestone; it is not a scanner. A statement that a scanner "supports 28 nm" is a process claim that still needs throughput, overlay and yield data.

## Research programs

> The lithography drive sits inside a wider Chinese semiconductor policy that combines national science and technology programs, five-year plans, state investment funds and local-government platforms. The most lithography-specific instrument is the 02 Special Project; the other programs supply the surrounding semiconductor ecosystem, capital and local execution capacity.

| Program or instrument | Period | Organisers | Scope and lithography relevance | Evidence and status |
| --- | --- | --- | --- | --- |
| **National Science and Technology Major Project on Very Large Scale Integrated Circuit Manufacturing Equipment and Complete Processes** — the **02 Special Project** | Launched 2008; continued through the 13th Five-Year Plan | Ministry of Science and Technology, NDRC and MOF; jointly implemented by Beijing and Shanghai | IC equipment, process, materials and packaging. EUV lithography was placed under "32–22 nm equipment technology forward-looking research." Funded the EUV optics project led by CIOMP, the 90 nm exposure-optics work, dual wafer stages, immersion system, ArF sources and related component projects | Official MOST and CAS accounts; the 2017 EUV project acceptance and 2018 90 nm acceptance are documented |
| **National Key R&D Programs and Five-Year Plans** | 13th and 14th Five-Year Plans; rolling | State Council, MOST and sector ministries | Broad semiconductor self-sufficiency, advanced manufacturing, materials, metrology and equipment; lithography is one priority among many rather than a single line item | Policy documents and plan summaries; program-level lithography budgets are not public |
| **Local state semiconductor and equipment programs** | 2014 onward, intensifying 2020–2026 | Shanghai, Shenzhen, Beijing and other municipal governments; local SASACs and state investment vehicles | Land, capital, first customers, state-owned company formation and supply-chain clustering for SMEE, SiCarrier, Aishengna, Guowang Optics, KeYiHongYuan and others | Company filings, local-government releases and reporting; not a single publication or unified disclosure |
| **Reported state-backed EUV effort** | Reported as active by 2025; prototype reported completed in early 2025 | Central government coordination; reported Huawei involvement; Shenzhen and Shanghai laboratories; universities and institutes | Reported effort to build a domestic EUV lithography system, with a target of working chips by 2028 and sources suggesting 2030 is more likely | Reuters investigation based on unnamed sources; not confirmed by a public program document or company disclosure |
| **National Integrated Circuit Industry Investment Fund (Big Fund)** | Phase I 2014; Phase II 2019; Phase III 2024 | State-owned capital, policy banks, state enterprises and local state capital | Broad semiconductor equity investment, including fab, equipment and materials companies; not a lithography-only fund, but a major capital source for the ecosystem | Fund phases and capital sizes are documented; lithography-specific allocation is not public |

> The 02 Special Project is best read as a **portfolio of component projects** rather than a single moonshot. It funded the optical objective at CIOMP, the illumination system at SIOM, vacuum and stage work at CAS IOE, the dual wafer stage at Tsinghua and its industrial vehicle Huazhuo Jingke, the immersion liquid system at Zhejiang University and Qier, the ArF light source at the Institute of Optics and Electronics and its vehicle KeYiHongYuan, and a forward-looking EUV project that involved CIOMP, CAS IOE, SIOM, IMECAS, Beijing Institute of Technology, Harbin Institute of Technology and Huazhong University of Science and Technology. The industrial vehicles matter: the program did not only publish papers; it created or funded companies to carry components toward delivery.

> The 2017 MOST press conference gives the scale: more than 200 enterprises and institutions and over 20,000 researchers participated across the 02 Special Project; 55, 40 and 28 nm process generations were developed and put into production; 22 and 14 nm pilot work advanced; and more than 30 high-end equipment types and hundreds of material products were reported. Those figures cover the whole IC manufacturing program, not lithography alone. The program's own lithography record is narrower: a 90 nm dry ArF tool chain, component deliveries, and a laboratory EUV optics demonstration.

## Paper lineages and research results

> Research on Chinese lithography is dispersed across optics, plasma physics, precision mechanics, chemistry and process engineering. The paper supplied with this report belongs to one lineage — discharge-produced plasma EUV sources at Harbin Institute of Technology. The other major lineages are EUV projection optics at CIOMP, laser-produced plasma and metrology sources at SIOM, and the DUV component chain built around the 02 Special Project.

### The supplied capillary Z-pinch paper

> The supplied paper is **Yongpeng Zhao, Qiang Xu, Xingqiang Zhang and Qi Wang, "Capillary Z-pinch discharge produced plasma EUV source,"** presented at the Photonics and Optoelectronics Meetings (POEM) 2008 and published in *Proceedings of SPIE* 7276 as paper 72761J on 18 February 2009 (DOI 10.1117/12.823433). Its abstract describes EUV radiation as the leading candidate for next-generation lithography at the 32 nm node and below, and presents a laboratory EUV source based on a capillary Z-pinch discharge-produced plasma.

> The paper's significance is precise. It is an early Chinese university contribution to **source physics** for EUV lithography. A capillary Z-pinch discharge drives a xenon plasma in a narrow capillary; the plasma emits in the EUV band. The paper describes the lab source and its electrical and plasma arrangement. It does not report a commercial scanner, a high-volume source, a collector lifetime, a resist process or a chip. It is a research step in the discharge-produced plasma lineage associated with Zhao Yongpeng's group at Harbin Institute of Technology's National Key Laboratory of Tunable Laser Technology. Later HIT work on capillary discharge EUV and soft X-ray lasers continued this line, and the same group appears in recent reporting on a discharge-plasma EUV source path.

> The source lineage matters because EUV light can be produced by more than one physical route. ASML's production tools use laser-produced plasma (LPP), where a high-power CO₂ laser hits tin droplets. Discharge-produced plasma (DPP) and laser-assisted discharge plasma (LDP) use electrical discharge, sometimes triggered by a laser, to heat the fuel. The discharge route has been researched in China, Japan, the Netherlands and elsewhere for decades. Its appeal is the possibility of a simpler, more compact or lower-cost source; its difficulty is power, repetition rate, debris, electrode erosion and stable tin delivery. The 2009 paper is evidence that the route was being studied in China; it is not evidence that the route solved the production-source problem.

### Representative research lineages

| Lineage | Representative work or result | Institution and people | What it shows | Maturity |
| --- | --- | --- | --- | --- |
| **Capillary discharge and DPP EUV source** | "Capillary Z-pinch discharge produced plasma EUV source," Proc. SPIE 7276 (2009); later capillary-discharge Xe plasma and EUV laser work | Harbin Institute of Technology, National Key Laboratory of Tunable Laser Technology; Zhao Yongpeng, Qiang Xu and collaborators | Laboratory EUV generation and plasma-source physics; a long-running university source research line | Lab and component research; not a production scanner source |
| **EUV projection optics and exposure** | 2002 first domestic EUV lithography principle apparatus; 2017 acceptance of the 02 Special Project "EUV lithography key technology research"; two-mirror objective with wavefront error below 0.75 nm RMS; 32 nm linewidth photoresist exposure | CIOMP (lead), CAS IOE, SIOM, IMECAS, Beijing Institute of Technology, Harbin Institute of Technology, Huazhong University of Science and Technology; project led by Jin Chunshui | A full laboratory exposure apparatus and optics platform, not merely a single mirror or simulation | Lab and pilot demonstration; not a production scanner |
| **Laser-produced plasma EUV sources and metrology** | Solid-state laser-driven tin plasma for EUV lithography; 3.42% conversion efficiency at 13.5 nm in 2% bandwidth and 2π; 52.5% conversion efficiency for a broadband EUV metrology source | Shanghai Institute of Optics and Fine Mechanics / Shanghai University / Beihang University; Lin Nan and collaborators | A distinct source path using solid-state lasers rather than CO₂ drive lasers; strong metrology-source results | Research and prototype; power and lifetime still short of production needs |
| **DUV exposure optics and subsystems** | 90 nm-class ArF projection objective and illumination; 110 nm KrF objective; dual wafer stage; immersion liquid system; ArF excimer laser sources | CIOMP and Guoke Precision / Guowang Optics; SIOM; Tsinghua and Huazhuo Jingke; Zhejiang University and Qier; CAS Institute of Optics and Electronics and KeYiHongYuan | The component and subsystem base for domestic DUV tools | Component delivery and tool support; immersion DUV remains in validation |
| **DUV multi-patterning and metal integration** | Huawei's 2022 patent for metal integration at sub-21 nm pitch using DUV; SMIC's DUV-based advanced-node production | Huawei, SMIC and the domestic process ecosystem | A process-engineering route to extend DUV where EUV is unavailable | Industrial process workaround; does not remove the EUV limitations at leading-edge nodes |
| **Alternative and non-IC lithography** | 2018 acceptance of a super-resolution lithography tool with 22 nm single-exposure resolution at 365 nm | CAS Institute of Optics and Electronics | A different physical route to fine patterns for metamaterials and optical devices | Not an integrated-circuit lithography tool; not a substitute for DUV or EUV |

> Two negatives are as important as the positive results. First, no peer-reviewed paper or official acceptance document establishes a complete Chinese EUV scanner in high-volume manufacturing. Second, the public record does not give the reliability, source lifetime, collector lifetime, mask defectivity, throughput and yield data that a fab qualification would require. The 2017 CIOMP result is a genuine milestone in **laboratory optics and exposure**, but it should not be equated with an EUV product.

## Key researchers and program leaders

> Chinese lithography is a collective, state-organised effort; individual names are less stable and less complete than in a university literature. The people below are those whom official reports, papers or credible reporting identify with a specific lithography line. The list is a map of visible leadership, not a ranking of contribution.

| Person | Main affiliation | Role or line | Evidence |
| --- | --- | --- | --- |
| **Zhao Yongpeng** | Harbin Institute of Technology, National Key Laboratory of Tunable Laser Technology | Capillary discharge and DPP EUV source research; long-running EUV source project leader | Co-author of the supplied 2009 paper; HIT papers on capillary discharge; recent reporting names him as lead of a discharge-plasma source team |
| **Qiang Xu** | Harbin Institute of Technology | Co-author on the supplied capillary Z-pinch paper; later Xe plasma EUV source research | Author of the 2009 paper and HIT EUV source papers; his 2014 HIT dissertation is on Z-pinch Xe plasma pumped by capillary discharge |
| **Jin Chunshui** | CIOMP, State Key Laboratory of Applied Optics | Leader of the 02 Special Project EUV lithography key technology project; EUV optics | Named in CIOMP's 2017 acceptance report; official project account |
| **Ye Tianchun** | CAS Institute of Microelectronics | Technical chief of the 02 Special Project; program-level leadership across IC equipment, process and materials | MOST press conference and CIOMP acceptance report |
| **Lin Nan** | Shanghai Institute of Optics and Fine Mechanics; Beihang University | EUV light source and metrology source research using solid-state laser-driven tin plasma; formerly at ASML | SCMP profile and SIOM/UCAS research profile; 2025 papers and patents |
| **Su Yongxin** | CIOMP / Changchun Guoke Precision | Technical lead for the 02 Special Project exposure optics; projection objective development | CIOMP and University recruitment profiles; 2020 lecture announcement |

> Other important contributors are institutional rather than individually visible: the CIOMP optics team, the SIOM illumination group, the CAS IOE vacuum and stage group, the Tsinghua precision-motion group, and the engineering teams inside SMEE, Guowang Optics and the component companies. The report does not assign individual credit where only a collective project record exists.

## Firms and industrial actors

> The firm map is the clearest expression of the public–quasi-public model described in [Chinese Public–Quasi-Public Firms](/view.html?p=notes/social/collective/governance/writing/informe/chinese-public-quasi-public-firms-ownership-governance-operational-model-space.md). Most of the core lithography actors are state-owned or state-backed companies, often with multiple local state shareholders; Huawei and some component firms are private or hybrid; SMIC and other fabs are the customers whose process lines test and qualify the tools.

| Firm or actor | Role in the chain | Ownership or backing | Current status | Main constraint |
| --- | --- | --- | --- | --- |
| **Shanghai Micro Electronics Equipment (SMEE)** | Scanner integration; front-end DUV and packaging lithography | State-controlled; Shanghai Electric Holding and Shanghai state vehicles; Zhangjiang Haocheng and Everbright are disclosed minority investors | 90 nm-class dry ArF scanners in production; KrF and i-line products marketed in 2026; 28 nm-class immersion SSA800 reported still under test; restructuring split some businesses | Immersion performance and production qualification; component supply; public claims are not independently verified |
| **Shanghai Aishengna Electronic Technology Group** | Reported domestic immersion DUV production | State-owned; Shanghai Electric Holding and a Shanghai International Trust subsidiary; RMB 7 bn registered capital at incorporation in August 2023 | Reuters (July 2026) reported low-volume production of immersion DUV tools, with about five units in 2026 and a target of about 20 in 2027; no public website or detailed disclosure | Very new company; imported parts; validation at fabs; far from ASML performance |
| **Shanghai Yuliangsheng Technology** | Immersion DUV lithography R&D; SSA800-related team | 50/50 joint venture of SiCarrier and Chuangkewei (Shanghai state-backed), founded 2022 | Reported to have tested a DUV prototype; teams and technology moved into Aishengna; on the US Entity List since December 2024 | Export controls; small team; integration into Aishengna |
| **SiCarrier (Shenzhen SiCarrier Technologies)** | Semiconductor equipment platform; lithography exposure through Yuliangsheng; broad etch, deposition, metrology and other tools | Wholly owned by Shenzhen Major Industry Investment Group, a Shenzhen SASAC vehicle; founded 2021; close Huawei links reported | Displayed 31 tools across several equipment categories in 2025; lithography assets are held through Yuliangsheng, not the parent's main fundraise; on the US Entity List since December 2024 | Not a lithography-only firm; most products not yet production-proven; funding and customer confidence |
| **AMIES Technology** | Advanced-packaging lithography and 3D-interconnect equipment; SMEE spin-off | SMEE spin-off; took full ownership of Shanghai Weiyao Industrial in January 2026 | Packaging lithography products; possible independent listing reported; not a front-end EUV or immersion player | Niche market; separated from SMEE's front-end work |
| **Huawei** | Demand anchor and coordinator in the reported EUV effort; chip design; equipment supply-chain links | Private employee-owned company; US Entity List since May 2019 | Reported to be involved in every step of the reported EUV effort, from design and equipment to integration; Huawei denies any affiliation with SiCarrier; holds DUV metal-integration patents | Export controls; no confirmed own scanner; coordinating role is reported rather than publicly documented |
| **SMIC, Hua Hong, CXMT** | Foundries and memory makers; customers and validation partners | Listed or state-linked semiconductor manufacturers | SMIC uses DUV multi-patterning for advanced logic; Hua Hong and CXMT are major memory and specialty fabs; first reported Aishengna tools were due for line validation at SMIC, Hua Hong and CXMT | Need reliable, high-throughput tools; cannot wait for unproven domestic scanners |
| **Guowang Optics / Changchun Guoke Precision** | Projection objectives and exposure optics for DUV and EUV research | State-backed; Beijing E-Town and CIOMP/SIOM intellectual-property lineage; Guowang founded June 2018 with RMB 3 bn registered capital | 90 nm-class ArF objective and illumination delivered; 110 nm KrF objective; 28 nm immersion exposure optics reported in development | High-NA and EUV optics remain research-stage; limited public performance data |
| **Beijing KeYiHongYuan Opto-Electronics** | ArF and KrF excimer laser sources for DUV scanners | CAS Institute of Microelectronics, Beijing E-Town, Huawei Hubble and other shareholders | 193 nm ArF and 248 nm KrF light sources; 6 kHz, 60 W ArF source work; supplier to SMEE's 28 nm program | Higher-power, higher-repetition sources; reliability and service |
| **Huazhuo Jingke** | Dual wafer stage; precision motion | Tsinghua University spin-off and listed company | Dual-stage systems for dry and immersion scanners; delivered to SMEE | Immersion-stage performance and scale-up |
| **Qier Electromechanical (Zhejiang University team)** | Immersion liquid system and ultra-clean flow control | Zhejiang University team and investors | Immersion system for 28 nm-class DUV; ranked among a small global group of suppliers | Integration with scanner and long-term reliability |
| **Langdao Silex** | EUV light-source startup | Private startup; investors not fully public | Unveiled an EUV source prototype in October 2026, claiming more than 15 W with a 1 kW drive laser, over 100 hours of operation and about 90% domestic components; commercialization claimed in three to five years | Source only; no full scanner; claims not independently verified |

> The firm map shows a division of labour rather than a single national champion. SMEE integrates; Aishengna and Yuliangsheng carry the contested immersion DUV work; SiCarrier supplies a broader equipment base and holds the lithography line through Yuliangsheng; Guowang/Guoke, KeYiHongYuan, Huazhuo Jingke and Qier supply critical subsystems; Huawei provides demand, process know-how and reported coordination. The separation into multiple legal entities is partly a portfolio strategy, partly a response to export controls, and partly a way to protect different assets from a single point of sanction or failure.

## Institutes and the research consortium

| Institute | Main locus | Contribution to the lithography drive | Evidence |
| --- | --- | --- | --- |
| **Changchun Institute of Optics, Fine Mechanics and Physics (CIOMP), CAS** | Changchun | EUV optics; 2002 first domestic EUV principle apparatus; led the 02 Special Project EUV key technology project; 90 nm ArF exposure optics; projection objective and multilayer work | CIOMP reports; 2017 acceptance; Guoke/Guowang lineage |
| **Shanghai Institute of Optics and Fine Mechanics (SIOM), CAS** | Shanghai | Illumination optics; EUV source and spectral purity; solid-state laser-driven tin plasma; metrology source; Lin Nan's group | SIOM papers; 02 Special Project participation; 2025 source results |
| **Institute of Optics and Electronics (IOE), CAS** | Chengdu | EUV exposure apparatus mechanical and vacuum systems; wafer stage, vibration isolation, loading and focus/leveling; 31 patents reported | IOE 2017 acceptance report; 2018 super-resolution tool |
| **Institute of Microelectronics, CAS (IMECAS)** | Beijing | 02 Special Project technical leadership; 22 nm pilot process; EUV project participation | MOST press conference; 2014 22 nm project acceptance |
| **Harbin Institute of Technology (HIT)** | Harbin | Capillary discharge and DPP EUV source; EUV source project participation; National Key Laboratory of Tunable Laser Technology | Supplied 2009 paper; HIT EUV papers; 02 Special Project participant |
| **Tsinghua University** | Beijing | Dual wafer stage and precision motion; 02 Special Project acceptance; Huazhuo Jingke spin-off | 2019 dual-stage prototype acceptance; company records |
| **Zhejiang University** | Hangzhou | Immersion liquid system and ultra-clean flow control; Qier Electromechanical | 02 Special Project component work; company and industry reports |
| **Beijing Institute of Technology, Huazhong University of Science and Technology, National University of Defense Technology** | Beijing, Wuhan, Changsha | Project participants in EUV optics, illumination, precision optics and engineering | CIOMP 2017 project participant list; 02 Special Project accounts |
| **Shanghai University** | Shanghai | Lin Nan's academic base and EUV source/metrology research | Research profiles and papers |

> The consortium structure is a legacy of the 02 Special Project: a lead institute, multiple component institutes and universities, and industrial vehicles created to commercialise the results. It gives the effort deep component coverage but also creates coordination costs: a scanner requires hundreds of suppliers and a single qualification chain, while the Chinese system is organised around many separately funded projects and state-owned entities.

## Finance and public capital

> Chinese lithography finance is not a single budget. It combines central science and technology programs, the Big Fund and other state investment funds, local state capital, state-owned bank credit, listed equity and company-level financing. The disclosures are uneven, and registered capital is not the same as invested capital. The table records what is public and flags what is a report or a claim.

| Instrument or financing event | Date | Amount or terms | Recipient or purpose | Caveat |
| --- | --- | --- | --- | --- |
| **Big Fund Phase I** | 2014 | RMB 138.7 bn | Semiconductor equity investment across design, fab, equipment and materials | Not lithography-specific |
| **Big Fund Phase II** | 2019 | RMB 204 bn | Semiconductor supply chain, including equipment and materials | Not lithography-specific |
| **Big Fund Phase III** | 2024 | RMB 344 bn (about USD 47.5 bn) | Semiconductor equipment, materials, memory and foundry | Not lithography-specific; allocation not published |
| **02 Special Project** | 2008 onward | Central funding not fully disclosed; one 2017 report put phase-one exposure-optics investment at nearly RMB 600 m and Guoke's equipment investment at about RMB 200 m rising to RMB 500 m | IC equipment, process, materials and lithography component projects | Program total and project-level budgets are not consistently public |
| **SMEE early investment** | 2015–2016 | 2015 appraisal of SMEE equity at RMB 829 m; Zhangjiang Haocheng invested RMB 223.45 m for 10.779%; China Everbright took 11.98% | SMEE equity financing | Historic valuations and stakes; not current |
| **SMEE restructuring and IPO withdrawal** | 2017–2026 | IPO preparation began in 2017, withdrawn in October 2024; January 2026 transfer of Shanghai Weiyao to AMIES for RMB 228.5 m | Split of packaging and front-end businesses; EUV research retained | Reported restructuring; future listing or asset allocation not confirmed |
| **Aishengna** | Founded August 2023 | RMB 7 bn registered capital | Domestic immersion DUV production | Registered capital, not audited paid-in investment; shareholders are Shanghai Electric Holding and a Shanghai International Trust subsidiary |
| **SiCarrier** | 2021 onward; fundraising reported 2025 | May 2025 report: seeking about USD 2.8 bn at an RMB 80 bn valuation for a unit excluding lithography assets; September 2025 report: RMB 65 bn pre-money valuation for the main company | Semiconductor equipment and lithography exposure through Yuliangsheng | Reported valuations and targets; not confirmed by company disclosure |
| **Yuliangsheng** | Founded 2022 | 50/50 joint venture of SiCarrier and Chuangkewei (Shanghai) | Immersion DUV development | No public financial statements |
| **Langdao Silex** | Reported 2026 | Not publicly disclosed | EUV light-source startup | Private; performance and financing claims not independently verified |

> Three financial features stand out. First, the **Big Fund is large but not a lithography fund**: it capitalises the semiconductor ecosystem, and lithography benefits indirectly through equipment and materials investments rather than a ring-fenced EUV budget. Second, **local state capital is decisive at the company level**: Shanghai Electric, Shanghai International Trust, Zhangjiang, Shenzhen's state investment group and Beijing E-Town are the visible shareholders behind the main firms. Third, **the state is both investor and customer**: fabs such as SMIC, Hua Hong and CXMT are the validation sites, and state procurement or state-backed demand can sustain a tool through its early, unreliable years.

## Milestones

> The milestone table records the events that move the capability ladder. It distinguishes official acceptance or company delivery from reported prototypes and company claims.

| Date | Milestone | Actor or place | Why it matters | Status |
| --- | --- | --- | --- | --- |
| 2002 | SMEE founded in Shanghai; CIOMP builds China's first EUV lithography principle apparatus | SMEE; CIOMP | Industrial scanner integrator and a first EUV optics demonstration begin the modern lines | Official/company history |
| 2008 | 02 Special Project launched; EUV listed under forward-looking 32–22 nm equipment research | MOST, NDRC, MOF; Beijing and Shanghai | The central program that organises the component and university consortium | Official |
| 2014 | Big Fund Phase I launched; Changchun Guoke Precision founded | State capital; CIOMP team | Equity funding and an industrial vehicle for projection optics | Official/company |
| 2016 | First NA 0.75 ArF projection objective delivered; SMEE reports first front-end scanning lithography tool delivery | Guoke/CIOMP; SMEE | DUV optics and tool integration reach delivery milestones | Company and project reports |
| 2017 | 02 Special Project EUV key technology project accepted; two-mirror objective below 0.75 nm RMS; 32 nm photoresist exposure; 90 nm ArF exposure optics accepted | CIOMP and consortium; Guoke | A laboratory EUV exposure capability and a DUV optics chain | Official acceptance reports |
| 2018 | 90 nm lithography project passes formal acceptance; Guowang Optics founded; super-resolution 22 nm tool accepted at CAS IOE | SMEE; Beijing E-Town/CIOMP; CAS IOE | DUV product line matures; high-end optics industrial vehicle formed; alternative lithography demonstrated | Official/company |
| 2019 | Dual wafer stage prototype accepted; Big Fund Phase II | Tsinghua/Huazhuo; state fund | Precision stage capability and continued capital | Official acceptance; fund announcement |
| 2022 | Yuliangsheng founded; SMEE ships first 2.5D/3D advanced-packaging lithography tool | SiCarrier/Shanghai state; SMEE | Immersion DUV venture and packaging niche | Company records |
| 2023 | Aishengna incorporated with RMB 7 bn registered capital; SMEE's 28 nm claim is retracted | Shanghai state; SMEE | The reported immersion DUV production vehicle appears; public claims remain contested | Corporate records; media reporting |
| 2024 | Big Fund Phase III; SMEE withdraws IPO; SiCarrier and Yuliangsheng added to US Entity List | State fund; SMEE; US Commerce | Capital continues while export controls tighten | Official/company reports |
| 2025 | Reuters reports an EUV prototype completed in early 2025; Lin Nan team reports solid-state laser-driven tin plasma results; SiCarrier shows 31 tools | Reported EUV effort; SIOM/Beihang; SiCarrier | A reported system-level prototype and visible source/equipment progress | Reported; lab results; company claims |
| 2026 | Reuters reports Aishengna low-volume immersion DUV production; SMEE shows KrF/i-line platforms; Langdao Silex unveils an EUV source prototype | Aishengna; SMEE; Langdao Silex | Domestic DUV production claims and new EUV source entrants | Reported and company claims; not independently verified |

> The milestones do not form a smooth line. There are long gaps between laboratory acceptance and production qualification, and the public record is punctuated by retracted claims, restructuring and export-control shocks. The 2017 EUV optics acceptance and the 2026 immersion DUV reporting are separated by nine years and belong to different parts of the ladder.

## Reading the claims

> The 2025–2026 record is full of claims that are technically meaningful but easy to misread. The table separates what a claim shows from what it does not.

| Claim | What it may genuinely show | What it does not show |
| --- | --- | --- |
| "China has an EUV prototype" | A system-level integration experiment that can generate EUV light and perhaps exercise parts of a scanner | A working exposure tool, a qualified resist process, a yielding chip, or high-volume manufacturing |
| "A domestic immersion DUV tool is in production" | First units assembled and moving into line validation; a supply chain forming | A mature fleet with ASML-class throughput, overlay, uptime and service; independent performance verification |
| "A 28 nm lithography tool" | A tool designed for 28 nm-class process conditions or multi-patterning | A demonstrated 28 nm product yield; single-exposure resolution at 28 nm is not the same as a qualified 28 nm process |
| "Conversion efficiency of 3.42%" | A laboratory source result competitive with other research sources | A production source: power at the intermediate focus, collector lifetime, debris mitigation and dose stability are separate problems |
| "EUV source with 90% domestic components" | A supply-chain localization claim for a source prototype | A complete scanner, or domestic capability in optics, masks, resist and metrology |
| "China can make advanced chips without EUV" | DUV multi-patterning and process innovations can extend existing tools | That DUV removes the cost, yield and complexity limits of leading-edge nodes |

> The most useful questions to ask of any claim are: What was measured? On how many wafers? At what throughput? With what overlay and defect density? Was the tool in a production fab or a research line? Who verified it? The Chinese drive should be judged by those answers, not by the label on the tool.

## Political economy

> The lithography drive is a clear case of the Chinese public–quasi-public firm model explored in [Chinese Public–Quasi-Public Firms](/view.html?p=notes/social/collective/governance/writing/informe/chinese-public-quasi-public-firms-ownership-governance-operational-model-space.md). The central state sets the strategic priority, the 02 Special Project organises the research consortium, the Big Fund and state banks supply capital, local governments create and capitalise companies, state-owned research institutes transfer people and intellectual property, and private or hybrid champions such as Huawei and SMIC provide demand, process knowledge and integration pressure.

> This is not a simple command economy. It is a **distributed mobilisation**: multiple ministries, provinces, cities, funds, SOEs, universities and private firms work on overlapping parts of the same chain. The model can move capital and people quickly into a bottleneck, as the 02 Special Project and the post-2019 export-control response show. It also produces duplication, coordination costs and weak public accountability: several entities may pursue the same subsystem, company claims are hard to verify, and the distinction between a research result, a product and a qualified production tool can blur in public communication.

> Export controls are the external pressure that makes the system legible. US restrictions on advanced EUV and immersion DUV tools, and the Entity List designations of SiCarrier and Yuliangsheng, cut off access to the leading-edge equipment and to some components and services. The Chinese response has been to build parallel capabilities at every rung of the ladder, while also using DUV multi-patterning and advanced packaging to extract more performance from the tools it can obtain. The result is not autarky: critical parts, materials, instruments and know-how remain internationally entangled. It is a contested, partial and expensive attempt to move the frontier inward.

## QA

### What is the difference between DUV and EUV lithography, and why does EUV require a different industrial system?

**A.** DUV lithography uses deep-ultraviolet light — 248 nm from a KrF excimer laser or 193 nm from an ArF laser, with i-line at 365 nm for less demanding layers. It uses transmissive masks and refractive projection optics, and it works in air or, for immersion, through a water gap. EUV uses 13.5 nm radiation, generated by a laser-produced or discharge-produced plasma. At that wavelength almost all materials absorb strongly, so the optics must be reflective Mo/Si multilayer mirrors and the whole optical path must be in vacuum. The mask is reflective, the source must be clean and stable at high power, and contamination, mask 3D effects, stochastics and thermal load become central. EUV therefore requires not just a new light source but a new optics, mask, resist, metrology, vacuum and service ecosystem.

### What does the capillary Z-pinch EUV source paper prove, and what does it not prove?

**A.** It proves that a Chinese university group at Harbin Institute of Technology was working on a capillary Z-pinch discharge-produced plasma source for EUV lithography and had built and studied a laboratory source aimed at the 32 nm node and below. It places HIT in the international DPP source research lineage. It does not prove a commercial source, a scanner, a high-volume manufacturing capability, or a solution to the source-lifetime, debris, power and stability problems. It is one research result in a long chain.

### Which Chinese firms, institutes, programs and financiers make up the lithography drive?

**A.** The main firms are SMEE (scanner integration and dry DUV), Aishengna and Yuliangsheng (reported immersion DUV work), SiCarrier (broad equipment, with lithography through Yuliangsheng), AMIES (packaging lithography), Huawei (demand and reported coordination), and subsystem suppliers such as Guowang/Guoke, KeYiHongYuan, Huazhuo Jingke and Qier. The main institutes are CIOMP, SIOM, CAS IOE, IMECAS, HIT, Tsinghua, Zhejiang University and other consortium members. The central program is the 02 Special Project; the Big Fund and local state capital provide finance. The 2025–2026 EUV effort is reported rather than officially documented.

### How should we read the 2025–2026 claims about Chinese EUV prototypes and domestic immersion DUV tools?

**A.** Treat them as capability signals at the tool-integration or validation rung, not as proof of high-volume manufacturing. The EUV prototype report says the machine can generate EUV light but has not produced a working chip; that is a meaningful system experiment but far from a production scanner. The immersion DUV reports say first units are being built and validated, with very low volumes and imported parts; that is a supply-chain and integration step, not a mature commercial fleet. Look for independent measurements of throughput, overlay, defectivity, uptime and yield, and for evidence that a commercial fab has qualified the tool.

### Why are there so many separate firms — SMEE, SiCarrier, Aishengna, Yuliangsheng and AMIES?

**A.** Partly because the Chinese system organises lithography as a portfolio of state-backed projects and local platforms, and partly because export controls and capital markets encourage separate legal entities. SMEE is the historic integrator; AMIES is its packaging-lithography spin-off; Yuliangsheng is a SiCarrier–Shanghai joint venture for immersion DUV; Aishengna is a newer Shanghai state-owned production vehicle that absorbed teams from Yuliangsheng and SMEE; SiCarrier is a Shenzhen equipment platform. The boundaries are not stable, and restructuring is common. The number of entities does not imply that each is a full-stack scanner maker; most are component, subsystem or stage-specific vehicles.

### What counts as a real EUV breakthrough?

**A.** A complete production-grade EUV scanner with a stable source at the required power and repetition rate, long collector and source lifetime, low defectivity, qualified reflective mask and resist, high overlay and throughput, and acceptable uptime in a commercial fab. A single lab exposure, a source prototype or a conversion-efficiency result is a step toward that, not the breakthrough itself. The relevant evidence is production data, not a press release.

### Is the 02 Special Project the same thing as China's EUV program?

**A.** No. The 02 Special Project is a broad IC manufacturing equipment, process and materials program launched in 2008; EUV was one forward-looking component within it. It included DUV tools, optics, stages, sources, materials, metrology and packaging. The reported EUV effort that became visible in 2025 is a later, more focused and more secretive effort involving Huawei, former ASML engineers, laboratories and institutes. The two overlap in people and capabilities but are not the same program.

### How should the report be used?

**A.** As a map of the industrial system and a guide to the evidence. It distinguishes confirmed milestones, peer-reviewed research, company claims and unnamed-source reporting. It is not an investment analysis, a technical design document or a definitive account of classified programs. The capability ladder and the claim table are the tools to carry into new developments.

## Limits and evidence

> Chinese lithography is unusually hard to document. Key programs are partly classified or disclosed only through project-acceptance announcements; company performance data are sparse; and much of the 2025–2026 record comes from unnamed sources or company claims. The supplied ResearchGate PDF was not retrievable by automated fetch, so the paper is cited through its SPIE record and DOI while the ResearchGate URL is retained in the references. Financial figures mix registered capital, project budgets, valuation reports and actual investment, and they are not interchangeable. Ownership and corporate structures change quickly; the firm table records the position around late 2026 and should be checked against current filings before use.

> This report covers the main lines but not every laboratory, supplier or startup. It focuses on central and local state actors, the 02 Special Project, the university and institute lineages, the visible company map, and the DUV/EUV capability question. A complete account would need a dedicated supplier census, patent analysis, fab qualification data and interviews with engineers and program managers.

## References

- [China's Lithography Technology Set](/view.html?p=notes/technica/electrotenica/lithography-technology-set.md)
- [Photolithography](/view.html?p=notes/technica/electrotenica/photolithography.md)
- [Electrotenica](/view.html?p=notes/technica/electrotenica/readme.md)
- [Semiconductor Fabrication](/view.html?p=notes/technica/production/industry/electronics/semiconductor-fabrication.md)
- [Semiconductor Technology](/view.html?p=notes/technica/production/industry/electronics/semiconductor-technology.md)
- [Semiconductor Industry](/view.html?p=notes/technica/production/industry/electronics/semiconductor/readme.md)
- [Chinese Public–Quasi-Public Firms](/view.html?p=notes/social/collective/governance/writing/informe/chinese-public-quasi-public-firms-ownership-governance-operational-model-space.md)
- [Government Guidance Fund](/view.html?p=notes/social/collective/governance/actor/instance/finance/government-guidance-fund.md)
- [China Financing Policy](/view.html?p=notes/social/collective/governance/writing/case/china-financing-policy.md)
- [China Innovation Policy](/view.html?p=notes/social/collective/governance/writing/case/china-innovation-policy.md)
- [China Five-Year Plan](/view.html?p=notes/social/collective/governance/writing/case/china-five-year-plan.md)
- [State-Owned Enterprise Reform Program](/view.html?p=notes/social/collective/governance/domain/production/state-owned-enterprise-reform-program.md)
- [History of the Chinese Techno-Productivity Policy Toolbox](/view.html?p=notes/social/collective/governance/writing/informe/history-of-the-chinese-economic-policy-toolbox.md)
- [China](/view.html?p=notes/social/collective/polity/instance/chn/prc/china.md)
- [Firm](/view.html?p=notes/social/actor/firm.md)
- [Huawei Investment Holding](/view.html?p=notes/social/actor/private/firm/huawei-investment-holding-co-ltd.md)
- [SMIC — Semiconductor Manufacturing International Corporation](/view.html?p=notes/social/actor/private/firm/smic-semiconductor-manufacturing-international-corporation.md)
- Zhao, Y., Xu, Q., Zhang, X., & Wang, Q. (2009). Capillary Z-pinch discharge produced plasma EUV source. *Proceedings of SPIE* 7276, 72761J. https://doi.org/10.1117/12.823433
- [ResearchGate copy of the supplied paper](https://www.researchgate.net/profile/Qiang-Xu-10/publication/253167166_Capillary_Z-pinch_discharge_produced_plasma_EUV_source/links/54201c0e0cf2218008d43d93/Capillary-Z-pinch-discharge-produced-plasma-EUV-source.pdf)
- [SPIE record for the capillary Z-pinch paper](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/7276/1/Capillary-Z-pinch-discharge-produced-plasma-EUV-source/10.1117/12.823433.full)
- [CIOMP: EUV lithography key technology research project passes acceptance](http://www.ciomp.ac.cn/xwdt/yw/201707/t20170704_4822124.html)
- [CIOMP / China Science Daily: EUV lithography key technology acceptance](https://www.ciomp.ac.cn/mtcg/201707/t20170710_7929604.html)
- [CAS Institute of Optics and Electronics: EUV lithography mechanical and vacuum system acceptance](http://www.ioe.cas.cn/xwdt/ttxw/201707/t20170728_4837621.html)
- [MOST: press conference on the National Science and Technology Major Project for IC manufacturing equipment and complete processes](https://www.most.gov.cn/xwzx/twzb/fbh17052301)
- [MOST: achievements of the IC major project, 14 nm progress](https://www.most.gov.cn/ztzl/qgkjcxdhzkyzn/hcx/hcx_fbh03/201705/t20170526_133137.html)
- [MOST: 02 Special Project overview](https://www.most.gov.cn/ztzl/zdzx/zxjs/200901/t20090113_2119.html)
- [CAS Institute of Microelectronics: 22 nm pilot process project passes acceptance](http://www.ime.cas.cn/kygz/kydt/201412/t20141218_4278590.html)
- [Instrument.com: progress of domestic lithography and key components](https://www.instrument.com.cn/news/20201030/563495.shtml)
- [Reuters: China starts production of home-grown immersion DUV chipmaking tools](https://www.reuters.com/world/china/china-starts-production-home-grown-immersion-duv-chipmaking-tools-source-2026-07-28)
- [Reuters: How China built its 'Manhattan Project' to rival the West in AI chips](https://www.reuters.com/world/china/how-china-built-its-manhattan-project-rival-west-ai-chips-2025-12-17)
- [Reuters: SiCarrier seeks $2.8 billion in funds](https://www.reuters.com/world/china/sicarrier-huawei-partner-chips-seeks-28-billion-funds-sources-say-2025-05-13)
- [Reuters: Chinese chipmaking equipment manufacturers filling the void left by US export restrictions](https://www.reuters.com/world/china/chinese-chipmaking-equipment-manufacturers-filling-void-left-by-us-export-2023-03-06)
- [Reuters: How China's chip equipment manufacturing sector stacks up](https://www.reuters.com/world/china/how-chinas-chip-equipment-manufacturing-sector-stacks-up-2025-05-13)
- [SCMP: Former ASML head scientist Lin Nan drives China's latest EUV breakthrough](https://www.scmp.com/news/china/science/article/3308204/former-asml-head-scientist-lin-nan-drives-chinas-latest-euv-breakthrough)
- [SCMP: China's top lithography bet shifts gears as SMEE sells a subsidiary](https://www.scmp.com/tech/big-tech/article/3339071/chinas-top-lithography-bet-shifts-gears-smee-sells-subsidiary-strategic-pivot)
- [SCMP: Start-up unveils prototype 'heart' of EUV lithography](https://www.scmp.com/tech/big-tech/article/3370966/start-unveils-prototype-heart-euv-lithography-amid-china-chipmaking-push)
- [TrendForce: Decoding China's lithography push — from SiCarrier to alternative EUV paths](https://www.trendforce.com/news/2025/11/10/news-decoding-chinas-lithography-push-to-challenge-asml-from-sicarrier-to-alternative-euv-paths)
- [TrendForce: China's SMEE showcases lithography systems with 90%+ localized parts](https://www.trendforce.com/news/2026/11/09/news-chinas-smee-showcases-lithography-systems-with-90-localized-parts-claims-10m-wafers-processed)
- [Tom's Hardware: Chinese chipmaking tool roadmaps examined](https://www.tomshardware.com/tech-industry/semiconductors/chinese-chipmaking-tool-roadmap-examined)
- [Tom's Hardware: Huawei patent suggests a path to 1.4 nm-class interconnects without EUV](https://www.tomshardware.com/tech-industry/semiconductors/huaweis-patent-suggests-a-sanctions-swerving-path-to-1-4nm-class-chip-interconnects-without-euv)
- [Korea Herald: China talks up EUV progress, but gap with ASML remains wide](https://www.koreaherald.com/article/10910205)
- [Asia Times: Made-in-China EUV machine targets AI chip output by 2028](https://asiatimes.com/2025/12/made-in-china-euv-machine-targets-ai-chip-output-by-2028)
- [Asia Times: China's DUV lithography still lags ASML by four generations](https://asiatimes.com/2026/07/chinas-duv-lithography-still-lags-asml-by-four-generations)
- [SMEE official product page — SSX600 series](https://smee.com.cn/eis.pub?method=indexinfo&onclicknodeno=1_4_1_1&service=homepageService)
- [Changchun Guoke Precision — company and product lineage](https://aimap.space/en/company/guoke-precision)
- [UCAS research profile — Lin Nan](https://people.ucas.ac.cn/~nlin)
- [Beihang University — Lin Nan](https://ic.buaa.edu.cn/info/1145/5009.htm)
- [Researching: spectral purity systems for LPP EUV lithography sources — review](https://www.researching.cn/articles/OJbf04f2525c29c449)
- [Researching: optical measurement and detection of tin droplets for EUV lithography light sources](https://www.researching.cn/ArticlePdf/m00002/2025/62/13/1300006.pdf)
- [Researching: capillary discharge 46.9 nm EUV laser applications](https://www.researching.cn/articles/OJ346d96f0022c2bb8)
- [ScienceDirect: research status of discharge-produced plasma EUV light sources](https://www.sciencedirect.com/science/article/pii/S3117571626000245)
- [SPIE: Development of capillary z-pinch discharge EUV light source](https://ui.adsabs.harvard.edu/abs/2003SPIE.5063..278W/abstract)
- [Journal of Applied Physics / IOP: Dependence of EUV emission on xenon flow rate from a Z-pinch discharge plasma](https://iopscience.iop.org/article/10.1143/JJAP.47.4878)
- [Springer: Effect of He/Ne/Ar on EUV emission and Xe plasma pumped by capillary discharge](https://link.springer.com/article/10.1140/epjd/e2013-30500-5)
- [Springer: Effect of current on multiple pinches of Xe plasma in capillary discharge](http://link.springer.com/content/pdf/10.1140/epjd/e2013-40395-7)
- [ResearchGate: Yongpeng Zhao profile](https://www.researchgate.net/profile/Yongpeng-Zhao-3)
- [Harbin Institute of Technology: capillary discharge EUV laser light-field manipulation and applications](https://scholar.hit.edu.cn/en/publications/light-field-manipulation-and-applications-of-capillary-discharge-)
- [Beijing E-Town: KeYiHongYuan and the 02 Special Project ArF light source](https://kfqgw.beijing.gov.cn/cxyzkfq/shggxxq/tzcj/202103/t20210326_2329878.html)
- [Beijing Guowang Optics corporate profile](https://127756.beijing.12580.tv/)
- [Nankai University recruitment page: Beijing Guowang Optics](https://career.nankai.edu.cn/company/index/sxid/149/id/16678.html)
- [ResearchGate: Aishengna and Yuliangsheng — China's answer to ASML explained](https://aistockwire.com/blog/who-is-building-chinas-asml-aishengna-yuliangsheng-duv-december-2026)
- [AI Wiki: SMEE](https://aiwiki.ai/wiki/smee)
- [AI Wiki: SiCarrier](https://aiwiki.ai/wiki/sicarrier)
- [Onebase: SMEE company and financing profile](https://onebase.whitefordresearch.com/company/semibase/shanghai-micro-electronics-equipment-group)
- [Daily Economic News: Zhangjiang Hi-Tech holds 10.779% of SMEE](https://www.nbd.com.cn/articles/2025-05-23/3885606.html)
- [Everbright: investment in SMEE](https://www.everbright.com/cn/node/5895)
- [Asianometry: China’s “New” EUV Light Source](https://www.youtube.com/watch?v=rIR3wfZ-EV0&t=147s)
