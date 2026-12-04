---
tags: [note, business, negotenica, quantitative-management, diagnosis]
---

# Root Cause Analysis

> Root cause analysis is layered causal diagnosis of socio-technical systems: trace a symptom through technical, processual, organizational, strategic and cultural layers, then distribute responsibility along the causal chain. Part of [Quantitative Management](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/readme.md).

> Note: A **Meta Framework** of **Diagnosis (Layered Causal Diagnosis Theory (LCDT))**.

> ***Layered Model-Based Diagnosis*** is a systematic approach to identifying, analyzing, and resolving problems within complex systems by leveraging structured models that represent the system at multiple hierarchical or functional layers. Each layer encapsulates specific aspects—such as physical components, processes, organizational roles, or strategic decisions—allowing targeted diagnosis through the interaction and dependencies across these layers.

> Let’s say we are dealing with a **piece of reality—like a pipe**. What is the causal chain that led to the current state of that pipe? From cultural assumptions and design choices, to procurement, installation, and ongoing monitoring, a deep diagnostic analysis traces this entire causal chain in order to identify and distribute responsibility across the sequence of actions and decisions.

> **Note:** *This framework can be applied to many aspects of reality, but this note focuses on a specific subset: **socio-technical systems.***

## Formulation

> What is the core problem being solved by this framework?

| Component | Formalization |
| --- | --- |
| System $\mathcal{S}$ | Tuple of layered subsystems $(L_1, ..., L_n)$ |
| Layers $L_i$ | State machines or graphs over entities/processes |
| Interactions | Mappings $\Phi$ between layers |
| Symptom $\sigma$ | Observable event/state |
| Causal Graph $\mathcal{G}$ | DAG of events, actions, states |
| Diagnosis $\mathcal{D}_\sigma$ | Subgraph of causes for σ\sigma |
| Evaluation $\mathcal{J}$ | Scoring function over diagnoses |
| Constraints | Inter-layer validity, completeness, traceability |

### Goal

We aim to formalize a **Unified Theory of Diagnosis** for **socio-technical systems**, centered on the notion of **Layered Causal Diagnosis**. This involves developing:

- A precise **problem definition**
- A **system model**
- A formal definition of **causal chains across layers**
- Definitions of **diagnostic goals, observables, and constraints**
- A **query model** for diagnosis (what does it mean to "ask why"?)
- A notion of **diagnostic resolution and completeness**

### **Socio-technical System**

> A complex system consists of interdependent components, processes, and actors that interact dynamically across multiple levels—technical, organizational, social, and environmental. These systems exhibit emergent behaviors, nonlinearity, and delayed effects, making understanding and intervention nontrivial. Examples include infrastructure networks, manufacturing plants, ecosystems, and organizational structures.

> Many real-world systems are best understood as **socio-technical systems**—integrated networks of **technical infrastructure** and **human actors** (individuals, institutions, norms). These systems evolve through the interplay of physical mechanisms, organizational routines, cultural assumptions, and social dynamics.

### **Problem Domain**

We consider a system $\mathcal{S}$ which is **complex**, **multi-layered**, and **socio-technical** in nature. It includes:

- **Technical components** (hardware, software, infrastructure)
- **Processes** (standard operating procedures, workflows)
- **Organizations** (roles, responsibilities, policies)
- **Cultural-normative structures** (values, beliefs, incentives)

### **Observation**

Let there be a system event or state $E \in \mathcal{E}$, which is **undesirable**, **unexpected**, or **suboptimal** (e.g., water leak, system outage, safety violation). We observe a **symptom** $\sigma \in \Sigma \subseteq \mathcal{E}$.

Find the set of **causal factors** $C = \{c_1, c_2, \ldots, c_k\} \subseteq \mathcal{C}$, and their **relations** $R \subseteq \mathcal{C} \times \mathcal{C}$, such that:

- $\sigma$ is **explainable** as the effect of $C$
- $C$ is **minimal** under some cost or granularity measure
- $C$ spans multiple **layers** of the system
- $C$ is actionable or useful for **intervention, learning, or accountability**

### System Model

> We define the system $\mathcal{S}$ as a tuple of **layers**: $\mathcal{S} = \left( L_1, L_2, \ldots, L_n \right)$.

Each layer $L_i$ is a structured submodel with its own:

- **Entities** $\mathcal{E}_i$
- **State space** $\mathcal{X}_i$
- **Transition functions** $f_i : \mathcal{X}_i \times \mathcal{U}_i \rightarrow \mathcal{X}_i$
- **Constraints or rules** $\mathcal{R}_i$
- **Cross-Layer Mapping:**  Let $\Phi \subseteq \bigcup_{i \neq j} \mathcal{E}_i \times \mathcal{E}_j$ represent **inter-layer dependencies**. These mappings represent **interactions**, **influence**, or **constraints** between elements across layers.

Example layers:

| Layer $L_i$ | Description |
| --- | --- |
| $L_1$ | Technical (hardware, sensors, software modules) |
| $L_2$ | Processual (procedures, operations) |
| $L_3$ | Organizational (roles, policies, responsibilities) |
| $L_4$ | Strategic (investments, planning decisions) |
| $L_5$ | Cultural/Normative (beliefs, assumptions, norms) |

## Method

| **Method** | **Type** | **Description** | **Scope** | **Use Case** |
| --- | --- | --- | --- | --- |
| **5 Whys** | Qualitative, Iterative | Asks "Why?" repeatedly to trace symptoms to root cause. | Single cause focus | Lean, Manufacturing, Services |
| **Fishbone Diagram (Ishikawa)** | Qualitative, Visual | Categorizes potential causes under themes like Man, Machine, Method, Material. | Multi-cause brainstorming | TQM, Healthcare, Education |
| **Pareto Analysis** | Quantitative / Prioritization | Ranks causes based on frequency or impact (80/20 principle). | High-level overview | Quality improvement prioritization |
| **Fault Tree Analysis (FTA)** | Deductive, Logic-based | Models logical relationships between system failures and basic events. | Complex systems | Aerospace, Nuclear, Electronics |
| **Event Tree Analysis (ETA)** | Inductive, Probabilistic | Maps out sequences of events from an initiating failure. | Safety-critical systems | Chemical processing, power generation |
| **Failure Mode and Effects Analysis (FMEA)** | Systematic, Preventive | Identifies failure modes, their effects, and ranks risk via RPN. | Design and process level | Automotive, Pharma, Electronics |
| **Bowtie Analysis** | Visual, Hybrid (FTA+ETA) | Combines cause (left) and consequence (right) analysis around a central event. | Risk & safety events | Oil & gas, aviation, safety systems |
| **Cause Mapping** | Visual, Systems-based | Builds a map of all cause-effect relationships from a given incident. | Systemic incidents | Healthcare, logistics, service industries |
| **Hazard and Operability Study (HAZOP)** | Structured brainstorming | Systematically identifies deviations in chemical or mechanical processes. | Process safety systems | Chemical, pharmaceutical, engineering |
| **Kepner-Tregoe Analysis** | Analytical, Decision-Oriented | Structured problem analysis with situational appraisals. | Decision support | Business, Engineering, Project management |
| **TRIZ Root Contradiction** | Inventive logic-based | Analyzes design contradictions and resolves them using inventive principles. | Design failure and engineering innovation | Product design, failure prevention |
| **STAMP / CAST** (Leveson) | Systems-Theoretic, Control-based | Models systems as control structures, diagnosing failures via flawed control actions or feedback. | Socio-technical, safety-critical systems | Aviation, healthcare, software systems |
| **AcciMap** (Rasmussen) | Hierarchical, Systems-based | Maps causal contributors across levels (from technical to government policy). | Multi-level sociotechnical events | Industrial accidents, policy failures |
| **…** |  |  |  |  |

## Causal Chain Model

> Every outcome in a complex system can be traced back through a chain of actions, decisions, materials, constraints, and conditions.

> Effective diagnosis requires navigating this chain both **vertically** (across layers) and **horizontally** (within timelines or subsystems).

The **Causal Chain Model** maps this sequence across distinct layers:

- **Cultural/Normative** (assumptions, values)
- **Strategic** (policies, investments)
- **Organizational** (responsibilities, roles)
- **Processual** (workflows, procedures)
- **Technical** (components, sensors, materials)

### **Causality Semantics**

We assume:

- **Temporal precedence**: $v_i \rightarrow v_j \Rightarrow t(v_i) < t(v_j)$
- **Counterfactual reasoning** (optional): if $v_i$ were not to occur, $v_j$ would not occur (Pearl-style)
- **Probabilistic strength**: weights $w(e) \in [0, 1]$ can be assigned to edges

Optional formalisms:

- **Causal Bayesian networks** (for stochastic systems)
- **Structural Causal Models (SCMs)** if counterfactuals are important
- **Petri nets** for concurrent diagnostic flow

### Causal Chain Model

We define a **causal graph** $\mathcal{G} = (V, E)$, where:

- $V \subseteq \bigcup_i \mathcal{E}_i:$ the set of candidate causes (events, decisions, states, configurations)
- $E \subseteq V \times V$: the directed edges encoding "causes" relation

Each edge $(v_i \rightarrow v_j)$ denotes that $v_i$ is a **necessary or contributing cause** of $v_j$.

Let the **observed symptom** be $\sigma \in V$.

Then a **diagnosis** is a subgraph $\mathcal{D}_\sigma = (V_\sigma, E_\sigma) \subseteq \mathcal{G}$ such that:

- $\sigma \in V_\sigma$
- $V_\sigma$ includes root causes (with no incoming edges)
- $\mathcal{D}_\sigma$ is **causally sufficient**: all observed effects are explained by the included causal paths

## Challenges

> Why is a good root cause analysis hard?
- **Latent Causality**: Root causes are often distant in time or abstract (e.g., a cultural norm influencing procurement decisions years earlier).
- **Fragmented Knowledge**: Information is scattered across departments, tools, or expertise domains.
- **Blame Avoidance**: Organizational politics can obstruct honest attribution of responsibility.
- **Model Incompleteness**: Partial system models fail to account for interactions or feedback loops.
- **Symptom Fixation**: Tendency to solve what is visible without probing deeper layers.

## Principles

> How to think about root cause analysis method & frameworks?
- **Layered Thinking** – Recognize the existence of causal layers and their interdependence.
- **Systemic Perspective** – Treat problems as system behaviors, not isolated failures.
- **Traceability** – Ensure that each observed symptom can be connected to upstream causes.
- **Distributed Responsibility** – Assign accountability across the causal chain, not just at the failure point.
- **Feedback Integration** – Use diagnostic outcomes to redesign or adapt the system to prevent recurrence.
- Recursion: …

## Checklist

> How to do a root cause analysis?

✅ Identify the symptom clearly (observable effect)

✅ Locate it within the system (component, process, or event)

✅ Ask “why?” iteratively (5 Whys, Fault Tree, or other RCA tools)

✅ Trace causes across layers (technical → procedural → strategic)

✅ Consider both active errors and latent conditions

✅ Map decision points and responsibilities along the causal chain

✅ Validate findings with stakeholders across the system

✅ Propose interventions at appropriate layers (not just surface fixes)

✅ Document the diagnostic model for future learning

✅ Feed insights back into the system for redesign or training

## Application Domain

This diagnostic framework is applicable across a wide range of domains where complex, layered, and interdependent systems are present. While the core structure is general, this particular formulation emphasizes **socio-technical systems**—those in which human decisions, institutional arrangements, and technical infrastructures are tightly coupled.

Relevant application domains include:

- Infrastructure systems (e.g., water, energy, transportation)
- Manufacturing and industrial systems
- Healthcare delivery systems
- IT operations and cybersecurity
- Public administration and service delivery
- Education systems

In each domain, the framework can be used to diagnose failures, improve processes, allocate responsibility, and inform redesign by analyzing the full causal chain across technical and social layers.

## Case Studies

To demonstrate the practical use of the **Layered Socio-Technical Diagnosis** framework, the following case studies explore real-world systems where surface-level symptoms were traced back to deeper causes across multiple layers:

- **Leaking Water Pipe in Urban Infrastructure**

    A visible leak is diagnosed not only as a material failure, but also as a result of suboptimal procurement practices, lack of predictive maintenance, and misaligned accountability structures within the utility provider.

- **Medical Error in a Hospital Setting**

    A medication overdose is traced to interface design flaws in an electronic prescribing system, communication gaps between staff, and a lack of protocol enforcement—all embedded in a fragmented socio-technical structure.

- **Factory Machine Downtime**

    A machine failure initially appears to be a hardware defect but is revealed to stem from rushed installation, insufficient training, and poor integration between digital monitoring systems and human workflows.

- **Software Outage in Public Sector IT**

    An outage caused by a configuration error uncovers deeper issues in institutional knowledge management, turnover in technical teams, and brittle legacy systems.

These cases illustrate how effective diagnosis requires cross-layer visibility, stakeholder involvement, and an appreciation of both the technical and human dimensions of system behavior.

## References

- https://en.wikipedia.org/wiki/Root_cause_analysis
- https://www.youtube.com/watch?v=lpos787-y6U
- https://ocw.mit.edu/courses/16-863j-system-safety-spring-2016/
