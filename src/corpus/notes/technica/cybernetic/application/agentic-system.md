---
tags: [note]
---

# Agentic System

> I believe that synthesizing software systems and connecting them is significant and represents the future. So, I am creating this entry to be part of that vision.

> **Agentic System**: A computational framework composed of autonomous, goal-directed agents that perceive, reason, and act within an environment using adaptive decision-making and feedback mechanisms.

> **Software Synthesis**: The automated generation of executable software artifacts from high-level specifications using formal methods, program synthesis techniques, and constraint-solving algorithms.

## Types of Agent Platforms

> The term **AI agent platform** is not settled yet. The literature (2024–2026) uses it for several distinct kinds — or layers — of infrastructure that surround the model. They are not mutually exclusive: a product typically combines several of them.

| Platform kind | What it owns | Representative literature |
| --- | --- | --- |
| **Agent operating system / runtime kernel** | Agent scheduling, context, memory, tool management, storage, access control and SDK | AIOS — *LLM Agent Operating System* (Mei et al., 2025); *LLM as OS, Agents as Apps* (Ge et al., 2023) |
| **Agent harness / orchestration framework** | Tool mediation, context handling, delegation, safety controls and orchestration for single- and multi-agent applications | *Agent Harness Engineering: A Survey* (2026); *Architectural Design Decisions in AI Agent Harnesses* (2026); *Architectural Design, Not Only Model Intelligence, Governs Multi-Agent LLM Performance* (MAFBench, 2026); *MiniMax Code: Harness Engineering for Agent Efficiency* (2026) |
| **Agent-native cloud / serving infrastructure** | Serving agents as workloads: inference plus sandboxes, trajectory telemetry, elastic tool execution and systems-level trade-offs | *Rethinking AI Cloud Infrastructure for Agentic Serving Systems with the Aries Experimentation Framework* (2026) |
| **Agent infrastructure / network for the agentic web** | Discovery, identity, connectivity, protocols, per-agent services (database, storage, queue, secrets, MCP hub) and marketplaces | *Infrastructure for the Agentic Web: Gap Analysis and Architecture from the Agentverse Platform* (2026) |
| **Enterprise agent control / governance plane** | Agent inventory, identity, permissions, policy, certification, activity and risk state across authoring surfaces and runtimes | Microsoft Agent 365 architecture; Microsoft Entra Agent ID; Azure architecture and governance guidance |
| **Agent observability / evaluation / optimization platform** | Traces and spans, metrics, fault detection, root-cause analysis, evaluation, recommendations and continuous improvement | AgentOps (Dong et al., 2024; survey 2025); *Taming Uncertainty via Automation* (2025); AgentTelemetry (2026); AgentSight (2025) |
| **Agent security / containment / runtime enforcement** | Sandbox isolation, network and tool enforcement, secrets, and action control held outside the model's authority | *Beyond Guardrails* (2026); *Layered Attack Surface Model* (2026); Microsoft Execution Containers (MXC); Microsoft Agent Grid |
| **Managed authoring / hosting platform** | Build, evaluate, deploy and host agents: models, tools, connected agents and workflows | Microsoft Foundry Agent Service; Azure AI agent orchestration patterns |

## Harness Efficiency

> An agent harness is not a thin wrapper around the model: running the same M4 checkpoint across eight mainstream coding harnesses on 230 tasks shows that top-tier scores converge while per-task token cost varies nearly threefold (MiniMax Code et al., 2026).

> Whole-system efficiency is **accepted work per unit of scarce resource under a non-inferiority quality gate**, measured across three human-centred layers: **Token Efficiency** (eliminating quadratic context re-reading), **Attention Efficiency** (freeing developers from multi-window supervision via asymmetric model coordination), and **Leverage Efficiency** (packaging proven workflows into reusable skills, plugins, and Mini Apps). Engineered across all three, MiniMax Code matches Claude Code's frontier quality with 57% fewer tokens.

## The Full-Stack Agent Platform

> The Microsoft **AI Agent Platform** described at Ignite 2026 is not a separate platform kind: it is a full-stack enterprise platform that combines the layers above.

- **Execution and containment** — Microsoft Execution Containers (MXC) is a policy-driven containment layer whose policy stays outside the agent's control, mapping workload intent to platform sandboxes; Azure Container Instances supplies hardware-isolated micro-VM sandboxes.
- **Networking and tool access** — Agent Grid provides identity-based network isolation, micro-segmentation, MCP operation filtering, TLS inspection and context-aware enforcement outside the agent sandbox.
- **Identity and governance** — Microsoft Agent 365 is the control plane for agent inventory, permissions and risk state; Microsoft Entra Agent ID gives each agent a verifiable identity.
- **Data for agent workloads** — Azure HorizonDB and Fabric HorizonDB are serverless PostgreSQL for bursty, short-lived agent workloads, with automatic pause/resume, MCP server access and AI functions.
- **Observability and improvement** — Microsoft OpenTelemetry and Foundry traces feed evaluation pipelines, prompt and harness optimization.

> The taxonomy is still open. The platform kinds most clearly proposed as *future* infrastructure in research are the **agent OS / runtime kernel** (AIOS) and **agent-native serving and cloud infrastructure** (Aries); enterprise control planes, observability platforms and containment layers are already shipping product categories.

## Literature

- [AIOS: LLM Agent Operating System](https://arxiv.org/abs/2403.16971) — Mei et al. (2025), COLM 2025. Agent kernel and SDK architecture.
- [LLM as OS, Agents as Apps](https://arxiv.org/abs/2312.03815) — Ge et al. (2023). AIOS–agent ecosystem architecture.
- [Agent Harness Engineering: A Survey](https://picrew.github.io/LLM-Harness/main.pdf) — ETCLOVG seven-layer taxonomy: execution, tool interface, context, lifecycle/orchestration, observability, verification, governance.
- [MiniMax Code: Harness Engineering for Agent Efficiency](https://arxiv.org/abs/2612.13801) — MiniMax Code et al. (2026). Whole-system harness efficiency across token, attention, and leverage layers; same M4 checkpoint across eight coding harnesses on 230 tasks.
- [Architectural Design Decisions in AI Agent Harnesses](https://arxiv.org/html/2604.18071) — Hu (2026). Empirical study of 70 agent-system projects.
- [What Do We Architect When We Architect LLM Agent Systems?](https://dl.acm.org/doi/full/10.1145/3774748.3795870) — ICSE 2026. Control, knowledge, responsibility, constraint and evolution structures.
- [Architectural Design, Not Only Model Intelligence, Governs Multi-Agent LLM Performance](https://dl.acm.org/doi/10.1145/3856318) — PACMMOD 2026. Architectural taxonomy and MAFBench.
- [Rethinking AI Cloud Infrastructure for Agentic Serving Systems with the Aries Experimentation Framework](https://arxiv.org/html/2607.29069) — 2026. Agent serving, sandboxes, trajectory telemetry and agent-native serving systems.
- [Infrastructure for the Agentic Web: Gap Analysis and Architecture from the Agentverse Platform](https://arxiv.org/html/2606.20570) — 2026. Agent infrastructure layers and services.
- [Software Engineering for LLM-Based Agents: A Lifecycle-Oriented Survey](https://arxiv.org/html/2611.23260) — 2026. Lifecycle view of agent engineering and operations.
- [AgentOps: Enabling Observability of LLM Agents](https://arxiv.org/html/2411.05285) — Dong, Lu, & Zhu (2024). Agent observability taxonomy and artifact model.
- [Taming Uncertainty via Automation: Observing, Analyzing, and Optimizing Agentic AI Systems](https://arxiv.org/html/2507.11277v2) — Moshkovich & Zeltyn (2025). Six-stage AgentOps pipeline.
- [A Survey on AgentOps: Categorization, Challenges, and Future Directions](https://arxiv.org/abs/2508.02121) — 2025. Monitoring, anomaly detection, root-cause analysis and resolution.
- [AgentTelemetry: A Fault Detection Benchmark and Toolkit for LLM Agent Observability](https://dl.acm.org/doi/10.1145/3805760.3814931) — 2026. Agent-specific span taxonomy and fault-detection benchmark.
- [AgentSight: System-Level Observability for AI Agents Using eBPF](https://dl.acm.org/doi/10.1145/3766882.3767169) — 2025. Boundary tracing for agents.
- [Beyond Guardrails: Runtime Enforcement for Secure AI Agents](https://www.icck.org/article/abs/jrsc.2026.526903) — 2026. Review of action control, isolation and policy enforcement.
- [A Systematic Survey of Security Threats and Defenses in LLM-Based AI Agents: A Layered Attack Surface Framework](https://arxiv.org/html/2604.23338) — Chu (2026). Seven-layer agentic attack-surface model.
- [Toward Secure LLM Agents: Threat Surfaces, Attacks, Defenses, and Evaluation](https://arxiv.org/html/2606.10749) — 2026. Security around information flow, delegated authority and persistent state.
- [MXC architecture](https://learn.microsoft.com/en-us/windows/apps/develop/mxc/architecture) — Microsoft Execution Containers: host/runtime, SDK and policy contract, execution layer, containment backend.
- [Introducing Agent Grid](https://techcommunity.microsoft.com/blog/AzureNetworkingBlog/introducing-agent-grid/4573407) — network isolation, identity-based policy and MCP tool filtering.
- [Azure Infrastructure for Agentic AI](https://techcommunity.microsoft.com/blog/azurecompute/azure-infrastructure-for-agentic-ai/4574616) — ACI sandboxes, network controls, Entra Agent ID and persistent state.
- [HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498) — PostgreSQL for agent workloads on Azure and Fabric.
- [Microsoft Agent 365 SDK](https://learn.microsoft.com/en-us/microsoft-agent-365/developer) and [Build and govern AI agents across a multitenant organization](https://techcommunity.microsoft.com/blog/azurearchitectureblog/build-and-govern-ai-agents-across-a-multitenant-organization/4559921) — control plane, identity, runtime enforcement and operations.
- [AI Agent Orchestration Patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns) — Microsoft Azure Architecture Center guidance.

## References‣

- https://github.com/intelligencedev/manifold
- https://www.anthropic.com/research/building-effective-agents
- https://news.ycombinator.com/item?id=42611099
- https://github.com/browser-use/browser-use
- https://github.com/steel-dev/steel-browser
- https://www.youtube.com/watch?v=181Esb2Ba8w
- https://github.com/cline/cline
- https://github.com/phidatahq/phidata
- https://github.com/ScrapeGraphAI/Scrapegraph-ai
- https://github.com/bytedance/UI-TARS
- https://huggingface.co/bytedance-research/UI-TARS-72B-DPO
- https://github.com/bytedance/UI-TARS-desktop
- https://huyenchip.com/2025/01/07/agents.html
- https://huggingface.co/papers/2501.12326
- https://arxiv.org/abs/2404.07972
- https://www.taskade.com/blog/agentic-ai-systems/
- https://github.com/All-Hands-AI/OpenHands
- [ ]  https://jngiam.bearblog.dev/mcp-large-data/
- [**Language Modelling (LM)**](/view.html?p=notes/technica/cybernetic/domain/retrieval/lgm.md)
- https://claw-eval.github.io/
- Franklin, S., & Graesser, A. (1997). Is it an agent, or just a program? A taxonomy for autonomous agents. In J. P. Müller, M. J. Wooldridge, & N. R. Jennings (Eds.), *Intelligent agents III: Agent theories, architectures, and languages* (pp. 21–35). Springer. https://doi.org/10.1007/BFb0013570
- Plaat, A., van Duijn, M. J., van Stein, N., Preuss, M., van der Putten, P., & Batenburg, K. J. (2025). Agentic large language models: A survey. *Journal of Artificial Intelligence Research, 84*, Article 29. https://doi.org/10.1613/JAIR.1.18675
- Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2024). Cognitive architectures for language agents. *Transactions on Machine Learning Research*. [ML Anthology](https://mlanthology.org/tmlr/2024/sumers2024tmlr-cognitive/?utm_source=chatgpt.com)
- Suri, S. (2026). A science of LLM-agent ecosystems. *Proceedings of the Paris Institute for Advanced Study*. https://doi.org/10.5281/zenodo.22677517
- Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., Zhao, W. X., Wei, Z., & Wen, J. (2024). A survey on large language model based autonomous agents. *Frontiers of Computer Science, 18*(6), Article 186345. https://doi.org/10.1007/s11704-024-40231-1 [Springer Nature](https://link.springer.com/article/10.1007/s11704-024-40231-1?utm_source=chatgpt.com)
- Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. In *Proceedings of the International Conference on Learning Representations (ICLR)*. https://arxiv.org/abs/2210.03629 [ML Anthology](https://mlanthology.org/iclr/2023/yao2023iclr-react/?utm_source=chatgpt.com)
- Wooldridge, M., & Jennings, N. R. (1995). Intelligent agents: Theory and practice. *The Knowledge Engineering Review, 10*(2), 115–152. https://doi.org/10.1017/S0269888900008122

