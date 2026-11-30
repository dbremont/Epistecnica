---
tags: [note, social, governance, domain, production, cluster, collaboration, innovation, china, ai]
qa:
 - Is industry collaboration a property of a cluster, or just a bilateral deal between two firms that happens to sit inside one?
 - DeepSeek and Huawei each supply what the other lacks. At what point does complementarity become co-dependence?
 - The collaboration runs through a software stack — CANN, TileLang, vLLM-Ascend — rather than a geographic district. Is that still a cluster, or a different object?
---

# Industry Collaboration

> **Industry collaboration** is the cooperative work through which firms and institutions in a cluster combine capabilities that no single participant holds: joint R&D, co-design, supplier development, shared facilities, standards, workforce development, and the production relationships that turn a design into a product.

> It is not a cartel, a merger, or a one-off purchase. The test is whether the collaboration leaves each participant with a capability it did not have before, and whether the relationship can be repeated when the next generation arrives. A cluster can contain many firms and still have no collaboration; a collaboration can be real and still fail to become a cluster capability.

## What collaboration is not

| Form | What moves | What it is not |
| --- | --- | --- |
| **Purchase** | A product or a service | No capability is transferred beyond use |
| **Licensing** | A right to manufacture | The licensee may still lack design and process capability |
| **Merger / acquisition** | Ownership and control | The participants stop being separate |
| **Cartel** | Market conduct | Coordination against customers, not capability-building |
| **Consortium** | A bounded project | May end when the project ends |
| **Industry collaboration** | Capabilities, data, people and standards across the production cycle | Requires a relationship that survives the first product |

## Why clusters make it easier

- **Shared inputs and infrastructure.** Firms can use the same suppliers, laboratories, test facilities, logistics and, increasingly, compute.
- **Knowledge spillovers.** Engineers move, suppliers learn across customers, and process knowledge circulates faster than it can be written down.
- **Co-specialisation.** Each firm can go deeper in one part of the stack because another firm covers the rest.
- **Demand articulation.** A demanding lead user — a state buyer, a platform owner, a frontier lab — tells suppliers what the next problem is before the market does.
- **Risk sharing.** The cost of a new generation is too large for one firm, and the failure is too large for one firm to absorb alone.
- **Standards and interfaces.** Collaboration is how a cluster settles on the interfaces that let independent firms work together.

> Proximity helps, but it is not the only form of closeness. A cluster can also be a **stack**: a group of firms that share a production system, a developer community and an interface standard even when their offices are in different cities. The DeepSeek–Huawei case is a stack cluster as much as an industrial district.

## The mechanisms

| Mechanism | What it does | Typical evidence |
| --- | --- | --- |
| **Joint R&D** | Shares the cost and the uncertainty of the next generation | Co-authored papers, joint laboratories, shared roadmaps |
| **Co-design** | Changes the product and the platform together | Model kernels written for a specific chip; chip features shaped by a model |
| **Licensing** | Moves manufacturing rights | Royalties, technical assistance, localisation schedules |
| **Supplier development** | Raises the capability of the firms below | Secondments, audits, joint problem-solving, qualification |
| **Shared infrastructure** | Lowers the fixed cost of entry | Test beds, pilot lines, supernodes, cloud services |
| **Standards and interfaces** | Lets independent firms compose | Consortia, open-source projects, de facto APIs |
| **Talent mobility** | Carries tacit knowledge | Hiring, exchanges, joint training |
| **Consortia** | Coordinates a pre-competitive problem | Pre-competitive research projects, industry associations |

## Case: DeepSeek and Huawei

> The collaboration is a response to a constraint. US export controls limited access to Nvidia's most advanced accelerators, while China's AI labs needed frontier-scale compute. Huawei had the domestic hardware and software stack; DeepSeek had the models and the kernel engineering. Each supplied what the other lacked.

### The complementarity

| Huawei supplies | DeepSeek supplies |
| --- | --- |
| Ascend NPUs and the CloudMatrix supernode | Frontier models and model architectures |
| CANN, the Ascend software stack | Kernel engineering and inference optimisation |
| MindSpore and the Ascend developer tooling | Workloads that prove what the hardware can do |
| Huawei Cloud and production serving | A demanding lead user for the stack |
| Supernode-scale infrastructure | Open-source releases that pull in developers |

SemiAnalysis puts the trade plainly: Huawei has no frontier lab to prove its chips can train or infer a leading model, and DeepSeek cannot buy the compute it needs. The collaboration is not a merger; it is a division of labour around a shared stack.

### The R&D cycle

The collaboration is technically specific. DeepSeek's kernel work and Huawei's Ascend/CANN team co-evolve:

- DeepSeek released **V3.2-Exp** in September 2025 with day-one optimisations for Ascend and CANN, and the vLLM-Ascend and SGLang communities added support quickly.
- The work runs through **TileLang**, a kernel-authoring language that lets the same model artifact target Nvidia and Ascend with different backends.
- The influence runs both ways. DeepSeek's **FlashMLA** KV-cache layout originally stored quantised values and scaling factors in separate regions; on Ascend that required separate transfers. The revised layout places them together, reducing memory-transfer requests. The chip's memory behaviour changed the model's data layout.
- In 2026 DeepSeek open-sourced Ascend support for TileLang, DeepGEMM, DeepEP, TileKernels, FlashMLA and DeepSelect. The release is a collaboration artifact: the model lab is publishing the infrastructure that makes its models run on the partner's hardware.

### The production cycle

Production is where the collaboration is tested. In February 2025 Huawei Cloud and SiliconFlow launched DeepSeek R1/V3 inference on Huawei's Ascend Cloud service, marketed as production-grade and comparable to high-end GPU deployments. The serving stack is not a demo:

- **CloudMatrix384** is a 48-server supernode with 384 Ascend 910C chips connected by a high-bandwidth unified bus.
- **xDeepServe**, Huawei Cloud's production serving system, disaggregates prefill and decode and separates MoE from attention. It reports about **2,400 tokens per second per Ascend 910C chip** at roughly 50 ms time-per-output-token in a peak decoding configuration.
- The production workload targets a time-to-first-token under two seconds and a time-per-output-token around 35 ms for long-context reasoning.

That is the difference between a laboratory port and a cluster capability: the model runs at scale, under a service-level agreement, on the domestic stack.

### The improvement cycle

The improvement loop is the collaboration's real product:

1. DeepSeek releases a model; Huawei and the Ascend community provide early support.
2. Huawei gives DeepSeek early access to hardware and CANN releases; DeepSeek gives Huawei early model weights so the stack can be tuned before launch.
3. The tuning changes both sides: kernels and memory layouts in the model, scheduling and compiler behaviour in CANN.
4. The improved stack is published — open-source kernels, CANN releases, vLLM-Ascend and SGLang updates — and the next model starts from a higher floor.

By 2026 the loop had produced **V4**, adapted for Ascend 950, with Huawei saying part of V4-Flash's training used Ascend chips, and a joint supernode solution based on 128 Ascend 950 chips. The collaboration had moved from inference on the previous generation to training on the current one.

### The cluster dimension

The case is not only two firms. It depends on a wider cluster:

- **Hardware alternatives** — Cambricon and Hygon added their own backends to the inference frameworks.
- **Serving platforms** — SiliconFlow packaged the models for cloud customers.
- **Developer communities** — vLLM-Ascend and SGLang turned the port into reusable infrastructure.
- **State policy and export controls** — the constraint that made domestic substitution urgent, and the demand-pull that paid for it.
- **Talent and suppliers** — the engineers and component firms that make a domestic stack possible.

The cluster is a **stack cluster**: model lab, chip designer, cloud provider, inference platform and open-source community, bound by shared interfaces rather than by a single industrial park.

## What the case shows

- **Collaboration is co-specialisation, not procurement.** Huawei is not simply selling chips to DeepSeek; DeepSeek is changing how the chips are programmed, and the chips are changing how the model stores its data.
- **The unit of collaboration is the stack, not the artifact.** The relevant object is the model-plus-compiler-plus-runtime-plus-cloud configuration, not the model or the chip alone.
- **The improvement cycle is the product.** The durable asset is the loop that produces the next version, not any single release.
- **Complementarity can become co-dependence.** A model lab dependent on one domestic hardware partner, and a hardware partner dependent on one frontier lab, is a strong collaboration and a fragile cluster.
- **A forcing constraint can build a cluster.** Export controls did not create the capability, but they changed the demand and the time horizon. The risk is that the cluster optimises for substitution rather than for the next frontier.

## Limits and risks

- **CANN's maturity.** Developers have reported usability and stability problems; the stack is improving, but it is not yet a frictionless alternative to CUDA.
- **The performance gap.** Ascend can serve frontier models, but the gap to Nvidia's best accelerators is real and moves with each generation.
- **Single-vendor dependence.** DeepSeek's Ascend work is a bet on Huawei; Huawei's frontier-model credibility is a bet on DeepSeek.
- **Open-source sustainability.** The kernels are open, but the roadmap is not; the community depends on the two principals.
- **The cluster is not a district.** The case stretches the concept: shared interfaces and a shared compute substrate can bind firms that are not geographically close.

## See also

- [Cluster](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster.md) — the cluster concept and its synergies
- [Cluster Instruments](/view.html?p=notes/social/collective/governance/domain/production/cluster-instruments.md) — the policy instruments that support cluster collaboration
- [Development Consortium](/view.html?p=notes/social/collective/governance/domain/research/development-consortium.md) — the organizational form for pooled development
- [Technology Licensing](/view.html?p=notes/social/collective/governance/domain/research/technology-licensing.md) — the rights-based form of firm-to-firm cooperation
- [Technological Transfer](/view.html?p=notes/social/collective/governance/domain/research/technological-transfer.md) — the broader transfer relation
- [Cluster Bootstrapping](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster-bootstrapping.md) — the entry-and-upgrading frame
- [China](/view.html?p=notes/social/collective/polity/instance/chn/prc/china.md) — the polity and industrial system behind the case

## References

- Reuters. (2026, September 30). DeepSeek partners with Huawei to develop chip programming tools, reducing reliance on Nvidia. https://www.reuters.com/world/asia-pacific/deepseek-partners-with-huawei-develop-chip-programming-tools-reducing-reliance-2026-09-30/
- Reuters. (2026, April 24). DeepSeek-V4, the Chinese AI model adapted for Huawei chips. https://www.reuters.com/world/china/deepseek-v4-chinese-ai-model-adapted-huawei-chips-2026-04-24/
- Shan, B., & Patel, D. (2026, October 21). The Huawei–DeepSeek symbiosis. *SemiAnalysis*. https://newsletter.semianalysis.com/p/huawei-deepseek
- xDeepServe Team, Huawei Cloud. (2025). *Huawei Cloud model-as-a-service on the CloudMatrix384 SuperPod*. arXiv:2508.02520. https://arxiv.org/html/2508.02520
- Huawei Cloud. (2025, February 12). DeepSeek V3/R1 full edition launches on Huawei Cloud. https://developer.huawei.com/consumer/cn/blog/topic/03174829126757084
- Tom's Hardware. (2025, September 30). DeepSeek's new AI model debuts with support for China-native chips and CANN. https://www.tomshardware.com/tech-industry/deepseek-new-model-supports-huawei-cann
- ChinaTalk. (2025, May 5). Can Huawei take on Nvidia's CUDA? https://www.chinatalk.media/p/can-huawei-compete-with-cuda
