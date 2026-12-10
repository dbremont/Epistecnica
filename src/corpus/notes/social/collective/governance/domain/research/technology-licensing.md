---
tags: [note, social, governance, research, licensing, technology-transfer, intellectual-property]
qa:
 - Does a licensing agreement usually come with a broader technical-transfer agreement?
 - Is a licence a transfer of capability, or only of rights?
 - Why would incumbents license from a latecomer rather than design around it?
 - What does a defensive cross-licence buy when no cash changes hands?
 - When a licence is exclusive, what has the licensor sold — a technology, a market, or a promise not to compete?
 - Do patent pools lower transaction costs, or legalise a cartel?
 - Can a compulsory licence transfer technology, or only legalise production?
 - If the state controls the tools but not the patents, what does export control actually control?
---

# Technology Licensing

> **Technology licensing** is the grant, by contract, of the right to use a technical element — a patented invention, know-how, software, a design or a trademark — in defined fields and territories, for a consideration, without transferring ownership. It is the most common instrument of technology transfer and the one most easily mistaken for the transfer itself.

> The licence moves **rights**. Capability moves through know-how, documentation, training and people — which the licence may or may not include. The gap between the two is where most licensing policy fails.

## What a licence is, and is not

A patent claims a structure or a method. It does not disclose, and does not convey, the tacit knowledge that makes the structure manufacturable at yield. That is the first distinction:

- **The object of the licence is a legal right**, not a machine, a plant or a process. A licensee may hold a valid licence and still be unable to produce a working product.
- **The patent is a negative right** — the right to exclude others — so a licence is, in the first instance, a permission not to be sued. What the licensee does with the permission is a separate question.
- **The know-how is the durable advantage.** Licensors generally prefer to license the patent and withhold the process recipe, because the recipe is what cannot be reverse-engineered and what keeps the licensor ahead.

The **technology-transfer agreement** (TTA) is the instrument that closes the gap. It adds documentation, process specifications, training, engineers on site, acceptance tests, quality control and often equipment supply. A patent licence plus a TTA is the bundle that can move capability; a patent licence alone is a permission. The two are often signed together, which is why they are confused — and why "we have a licence" is not evidence that anything was transferred.

## Modalities

> The modality is the substance of the deal. Two licences over the same patent can be completely different instruments.

| Modality | What it grants | Typical use | Case |
|---|---|---|---|
| **Non-exclusive** | Right to use; the licensor keeps all other licensees | Diffusion, standards, software | ARM cores |
| **Exclusive** | Sole right in a field or territory; the licensor is excluded | Market entry, spin-off formation | University TTO to a spin-off |
| **Cross-licence** | Mutual rights, often with no cash | Freedom to operate, litigation settlement | YMTC–Samsung/SK hynix |
| **Patent pool** | Joint licensing of many owners' patents | Standards with many essential patents | DVD 3C/6C, MPEG-LA |
| **Field-of-use** | Rights limited to an application | Segmenting a technology across markets | Pharma, semiconductor process steps |
| **Territorial** | Rights limited to a country or region | Market segmentation, price discrimination | Classic territorial licences |
| **Know-how / trade-secret** | Access to confidential process knowledge | Process industries where patents disclose too much | Chemical and battery process licences |
| **Standards-essential (FRAND)** | Right to use a patented standard on fair, reasonable and non-discriminatory terms | Telecoms, Wi-Fi, video codecs | Qualcomm, MPEG-LA portfolios |
| **Compulsory** | Use authorised by the state without the holder's consent | Public health, antitrust, emergency | Natco/Bayer, 2012 |
| **Defensive** | A licence taken to avoid an injunction or a suit | Patent thickets and blocking portfolios | YMTC cross-licences, 2025–26 |
| **Grant-back** | Licensee's improvements assigned back to the licensor | Keeping the licensor ahead of the licensee | Long-term technology partnerships |

The choice of modality is a strategic decision, not a legal formality. An exclusive licence sells a market; a non-exclusive licence builds a standard; a cross-licence buys peace; a pool sells convenience and risks collusion.

## Cases

### 1. YMTC licenses XTacking to Samsung and SK hynix (2026)

> The case is the mirror image of the usual licensing story. Here the **latecomer is the licensor** and the incumbents are the licensees — and what they are buying is less the technology than the right not to be sued.

**The technology.** XTacking, first shown by Yangtze Memory Technologies (YMTC) in 2018 and in mass production since 2019, fabricates the 3D NAND memory array and the CMOS peripheral circuits on **separate wafers** and bonds them together. The split lets each part be made on a process suited to it and lets the periphery be placed where it does not compete with the array for area. XTacking 4.0 uses wafer-to-wafer (W2W) hybrid bonding; YMTC demonstrated roughly 294-layer NAND at FMS 2025.

**Why the incumbents need it.** Through the 300-layer class Samsung and SK hynix stacked cells **above** the periphery on a single wafer — Cell-on-Periphery (COP) at Samsung, Periphery Under Cell (PUC) at SK hynix. At 400 layers and beyond, the stress on the underlying circuitry becomes a yield problem, and the industry is moving to W2W hybrid bonding, which is exactly the architecture XTacking uses. Samsung's 10th-generation V10 BV (Bonding Vertical) is a 400-plus-layer part, unveiled at FMS 2026 with volume production slated from August 2026; SK hynix's 10th-generation 4D NAND is 375 layers.

**The deal.** On 25 November 2026 Nikkei Asia reported, citing three people briefed on the matter, that Samsung and SK hynix had obtained access to parts of XTacking through **patent cross-licensing**. Samsung had already reached a hybrid-bonding patent agreement with YMTC in **February 2025**. Samsung declined to discuss the cross-licence but said bonding "reduces structural limitations that may arise during stacking, enabling higher memory density"; SK hynix declined to comment; YMTC did not respond.

**The portfolio.** YMTC says it has filed more than **12,000 patent applications worldwide**, including more than **4,000 in the United States since 2018**. Its parent's filing on the Shanghai Stock Exchange records **6,088 registered patents as of 31 March 2026**, more than **2,000 of them covering XTacking**. An industry analysis cited by SR Times counted **119 hybrid-bonding patents published 2017–January 2024**, against 83 for Samsung and 11 for SK hynix as of 2023.

**The motive.** An industry executive quoted by Nikkei said XTacking is "not especially hard technically", and that the big makers signed "just to avoid any legal disputes". That is the whole argument of the deal in one sentence: the licence is **defensive**, not a capability purchase.

**The enforcement backdrop.** YMTC has been suing Micron since 2023 in the United States (Northern District of California, then the Eastern District of Texas in October 2025), in the Unified Patent Court in Düsseldorf, and in the High Court of England and Wales. On **18 September 2026** the Regional Court of Munich granted YMTC first-instance sales injunctions against Micron on two utility models (DE202020006166U1 and DE202021004551U1) covering staircase contacts and barrier layers in 3D NAND; Micron appealed and is pursuing invalidation before the German Patent and Trade Mark Office. The injunctions are the leverage that makes a cross-licence worth signing.

**The market.** YMTC held **14% of the NAND flash market in April–June 2026**, up from 11% a year earlier — a share held while the company is on the US Entity List and while its parent paused a ¥33 billion Shanghai listing in early November 2026.

**What is not known.** The scope of the patents covered, the financial terms, the products affected, the start dates — and the deals themselves are reported, not confirmed on the record by any of the three companies. The note should not be read as evidence that Samsung or SK hynix products contain YMTC technology.

**Reading.** No broader technical-transfer agreement has been reported. What the incumbents obtained is a **patent cross-licence** — freedom to operate, and protection against injunction — not YMTC's process recipe or yield know-how. The case is the clean illustration of the licence/capability distinction: the incumbents can already build the parts; what they lacked was the right to build them without a lawsuit.

### 2. ARM: licensing as the business model

ARM does not fabricate. It licenses processor cores and architectures to chip designers, who combine them with memory, peripherals and foundry processes, and it charges a licence fee plus a per-chip royalty. The model works because the licence is **non-exclusive and broadly scoped**: the value is in the ecosystem — EDA tools, foundry support, software — not in any single licensee. Field-of-use and tiered licensing segment the market (mobile, embedded, infrastructure), and the open RISC-V instruction set is the competitive response to the royalty. The lesson is that licensing can be a **business model**, not a fallback for firms that cannot manufacture.

### 3. China high-speed rail: in-licensing as a ladder

In 2004 the Chinese Ministry of Railways tendered for 200 km/h electric multiple units on terms that required foreign bidders to partner with a Chinese firm and transfer technology; Kawasaki, Siemens, Bombardier and Alstom licenced designs to CNR and CSR. The licensed trains entered service as the CRH series from 2007; the CRH380 generation followed in 2008–11, and the Fuxing CR400 in 2017. The licence was one instrument in a bundle — local partner, procurement, transfer requirement, absorption and a national test and engineering system — and the bundle, not the licence, is what built the capability. Read the case beside [Technology Transfer Requirement](/view.html?p=notes/social/collective/governance/domain/research/technology-transfer-requirement.md) and the [technology acquisition ladder](/view.html?p=notes/social/collective/governance/domain/research/technology-acquisition.md).

### 4. RCA and the DVD pools: the pool and its shadow

The RCA radio patent pool of the 1920s pooled the radio patents of several large firms and ended in antitrust action; the DVD era produced the 3C pool (Philips, Sony, Pioneer) and the 6C pool, and the MPEG-LA pools for video codecs. A pool solves a real transaction-cost problem — a manufacturer facing dozens of essential patents and dozens of licensors — by selling one licence to the whole set. It also creates the classic cartel risk: joint pricing, refusal to license, and the aggregation of market power. FRAND commitments are the compromise: the pool is allowed to exist if the terms are fair, reasonable and non-discriminatory.

### 5. Pharmaceuticals: the compulsory licence

TRIPS Article 31 allows a state to authorise use of a patented medicine without the holder's consent, subject to conditions; the 2001 Doha Declaration confirmed that public-health emergencies permit it. India's 2012 compulsory licence to Natco for Bayer's sorafenib was the landmark case, and the COVID-19 pandemic produced the TRIPS waiver debate. The compulsory licence **legalises production**; it does not transfer the know-how. That is why compulsory licensing is almost always accompanied by a demand for technology transfer — and why the two are different instruments.

## Conceptual analysis

**A licence is a bargain, and the royalty is often the least important term.** What a licensee buys is access, time, freedom to operate, a market segment or peace. The price may be a running royalty, a lump sum, rights in the other direction (cross-licence), improvements (grant-back), or nothing at all. A defensive cross-licence with no cash is still a licence, and its value is the litigation it prevents.

**The latecomer can become the licensor.** The catch-up literature — [Kim](/view.html?p=notes/social/collective/governance/domain/research/technology-acquisition.md), Lall, the East Asian cases — assumes the latecomer licenses *in*. YMTC shows the reverse: a decade-old firm licenses *out* to the two largest memory makers because it owns an architecture that becomes necessary at 400 layers. The direction of the flow is a measure of **IP capability**, not of manufacturing capability; YMTC still cannot buy the most advanced tools.

**The patent covers the structure; the yield lives in the process.** XTacking's patents protect the wafer-bonding architecture, the vertical interconnects and the staircase contacts. They do not protect the process window, the alignment tolerances, the defect control or the years of learning that make the bond reliable. That is why a cross-licence can be signed without a TTA and still leave the licensee dependent on its own process engineering.

**Atoms versus rights.** Export controls restrict goods, software and technical data. A patent is a territorial legal right, and a patent cross-licence is not a shipment. YMTC has been on the US Entity List since December 2022 and cannot buy advanced tools, yet its patents travel to Korea without a licence from any export-control authority. The control regime can starve a firm of equipment and still leave its IP in the global market — a gap that the 2026 deals made visible.

**Enforceability is jurisdiction-bound.** A licence is worth what an injunction is worth. YMTC's German utility-model wins in September 2026 are first-instance and appealable, and Micron's invalidity proceedings and US inter partes reviews are the counter-leverage. The cross-licence is a settlement of a multi-jurisdiction dispute as much as a technology transaction.

**Disclosed terms are the exception.** Most licences are confidential. What is observable is litigation behaviour, product timing and portfolio counts — not royalties. Any claim about the value of a licensing programme that is not based on a disclosed term is an inference.

## Implications

- **For YMTC.** The deals validate the portfolio and deter other suits; they bring no reported cash and no market access, since the Entity List still bars the company from US customers and advanced tools. They are also a signal to prospective investors while the parent's Shanghai listing is paused.
- **For Samsung and SK hynix.** The licences shorten the path to 400-plus-layer W2W bonding and reduce injunction risk, at the cost of depending on a Chinese firm's IP and of the political exposure that follows. They do not obtain YMTC's yield.
- **For the memory market.** Hybrid bonding is becoming the common architecture of the 400-layer generation, and the licensing traffic runs through a Chinese portfolio — a shift in where the bargaining chips sit, even if the manufacturing lead remains Korean.
- **For export-control policy.** The tools are controlled; the architectures are not. If the policy objective is to slow a competitor's capability, controlling equipment without addressing IP diffusion leaves an open channel — though closing it would mean bringing patent licensing into export control, with large costs for the licensing system.
- **For this corpus.** Licensing belongs with acquisition and transfer, not with commercialisation revenue. The instrument's effect depends on the bundle around it: a licence plus a TTA plus absorption can move capability; a licence alone moves rights and, at most, legal risk.

## See also

- [Licensing](/view.html?p=notes/social/collective/governance/domain/research/licensing.md) — the IP-business-model view of the same instrument
- [Licensed Production](/view.html?p=notes/social/collective/governance/domain/production/licensed-production.md) — the industrial form of the licence, and what it withholds
- [Technical Assistance Agreement](/view.html?p=notes/social/collective/governance/domain/research/technical-assistance-agreement.md) — the service layer that carries the know-how
- [F-104J Starfighter Licensed Production](/view.html?p=notes/social/collective/governance/writing/case/case-study-f-104j-licensed-production.md) — the worked case
- [Technology Acquisition](/view.html?p=notes/social/collective/governance/domain/research/technology-acquisition.md) — the capability ladder the licence enters at stage 3
- [Technology Transfer Requirement](/view.html?p=notes/social/collective/governance/domain/research/technology-transfer-requirement.md) — the condition that turns a licence into a transfer obligation
- [Technology Indigenization](/view.html?p=notes/social/collective/governance/domain/research/technology-indigenization.md) — what comes after the licence
- [IP Licensing Reform](/view.html?p=notes/social/collective/governance/domain/legal/ip-licensing-reform.md) — the compulsory and flexibility side
- [Technology Transfer Market](/view.html?p=notes/social/coordinator/market/instance/technology-transfer-market.md) — where licences are bought and sold
- [An Essay on the Patent System](/view.html?p=notes/social/collective/governance/writing/informe/an-essay-on-patent-system.md) — what a patent is and is not
- [Semiconductor Fabrication](/view.html?p=notes/technica/production/industry/electronics/semiconductor-fabrication.md) — the process the licence does not carry
- [Samsung Group](/view.html?p=notes/social/actor/private/firm/samsung-group.md) · [Micron Technology](/view.html?p=notes/social/actor/private/firm/micron-technology.md) — the firms in the YMTC case
- [Collective Action Atlas — instruments](/corpus/notes/social/representation/collective-action-instruments.html) · [Instrument shelf master](/view.html?p=notes/social/collective/governance/instrument.md)

## References

- Nikkei Asia. (2026, November 25). China's YMTC boosted by Samsung and SK Hynix adopting its memory technology. https://asia.nikkei.com/business/tech/semiconductors/china-s-ymtc-boosted-by-samsung-and-sk-hynix-adopting-its-memory-technology
- TrendForce. (2026, November 25). SK hynix reportedly joins Samsung in licensing YMTC's Xtacking technology as NAND race heats up. https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
- East Asia Brief. (2026, November 25). YMTC leverages 2,000 Xtacking patents across 3D NAND market.
- JUVE Patent. (2026, September 24). YMTC wins first round in Micron case over NAND technology.
- Yangtze Memory Technologies Co. v. Micron Technology, Inc., Civil Action No. 2:25-cv-01010-JRG (E.D. Tex., filed 6 October 2025) — complaint.
- Arora, A., Fosfuri, A., & Gambardella, A. (2001). *Markets for Technology: The Economics of Innovation and Corporate Strategy*. MIT Press.
- Teece, D. J. (1986). Profiting from technological innovation: Implications for integration, collaboration, licensing and public policy. *Research Policy*, 15(6), 285–305.
- Maskus, K. E. (2000). *Intellectual Property Rights in the Global Economy*. Institute for International Economics.
- Kim, L. (1997). *Imitation to Innovation: The Dynamics of Korea's Technological Learning*. Harvard Business School Press.
- Lall, S. (1992). Technological capabilities and industrialization. *World Development*, 20(2), 165–186.
- World Trade Organization. (2001). *Doha Declaration on the TRIPS Agreement and Public Health*.
- [The Art of Economic Statecraft](/view.html?p=notes/social/collective/governance/writing/informe/the-art-of-economic-statecraft.md) — the corpus reading on technology and state strategy.
