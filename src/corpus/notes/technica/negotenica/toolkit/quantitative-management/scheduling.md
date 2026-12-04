---
tags: [note, business, negotenica, quantitative-management, scheduling]
---

# Scheduling

> A scheduling problem allocates limited resources over time to a set of tasks, subject to constraints, optimizing one or more performance criteria. Part of [Quantitative Management](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/readme.md).

> A **scheduling problem** concerns the **allocation** and sequencing of limited **resources** over **time** in order to **execute a set of tasks** while optimizing one or more performance criteria under a set of constraints.

## Formulation

> What characterize a Scheduling Problem? Which are the aspects of real life scheduling problems?

> A **scheduling problem** concerns the allocation of limited resources over time to a set of tasks, subject to constraints, with the objective of optimizing one or more performance criteria. Formally, it lies at the intersection of **time management**, **resource allocation**, and **constraint satisfaction** under uncertainty.

### Structure

| Component | Description |
| --- | --- |
| (Jobs) Task Definition | Atomic or composite units of work, often with processing times, deadlines, and priorities. |
| Resource Types | Scarce entities (machines, workers, rooms, tools, bandwidth) required to perform tasks. |
| Time Representation | Discrete or continuous time; includes start times, end times, time windows, and horizons. |
| **Assignment Rules** | Mapping of tasks to resources and time slots. |
| **Precedence Relations** | Ordering constraints between tasks (e.g., task B cannot start before task A finishes). |
| **Capacity Constraints** | Limits on how many tasks a resource can process simultaneously. |
| … (**Other Conditions**) | … |

### Aspects

> Which are the key aspects of Real Life Scheduling Problems?

| **Category** | **Aspect** | **Description** |
| --- | --- | --- |
| **Uncertainty & Variability** | Stochastic Task Durations | Actual processing times deviate from estimates due to operational variability. |
| **Uncertainty & Variability** | Cancellations and No-Shows | Planned tasks may be withdrawn or fail to materialize. |
| **Uncertainty & Variability** | Resource Availability Fluctuations | Machines, staff, or facilities may become unavailable unexpectedly. |
| **Dynamic Environment** | Dynamic Task Arrivals | Tasks enter the system over time rather than being known upfront. |
| **Dynamic Environment** | Rolling-Horizon Planning | Schedules are periodically revised as new information becomes available. |
| **Dynamic Environment** | Frequent Rescheduling | Continuous adjustments are required to maintain feasibility and performance. |
| **Over-Constrained Systems** | Capacity Shortages | Demand often exceeds available resources. |
| **Over-Constrained Systems** | Constraint Conflicts | Not all constraints and objectives can be satisfied simultaneously. |
| **Over-Constrained Systems** | Priority and Relaxation Mechanisms | Use of prioritization, penalties, or constraint softening to maintain feasibility. |
| **Multi-Objective Trade-Offs** | Efficiency vs. Robustness | Highly efficient schedules may be fragile under disruptions. |
| **Multi-Objective Trade-Offs** | Utilization vs. Flexibility | Maximizing utilization reduces slack needed to absorb shocks. |
| **Multi-Objective Trade-Offs** | Cost vs. Service Quality | Lower costs may reduce responsiveness or customer satisfaction. |
| **Human & Organizational Factors** | Skill Heterogeneity | Workers differ in capabilities, certifications, and productivity. |
| **Human & Organizational Factors** | Labor and Institutional Rules | Legal, contractual, and organizational constraints shape feasible schedules. |
| **Human & Organizational Factors** | Behavioral Responses | Human adaptation to schedules (fatigue, gaming, informal practices). |
| **Robustness & Stability** | Schedule Stability | Preference for minimizing unnecessary changes to communicated plans. |
| **Robustness & Stability** | Disruption Tolerance | Ability to absorb delays or failures without full reoptimization. |
| **Robustness & Stability** | Buffering and Slack | Intentional insertion of idle time to handle uncertainty. |
| **Computational Limits** | Problem Complexity | Many real scheduling problems are NP-hard and scale poorly. |
| **Computational Limits** | Approximate Solution Methods | Reliance on heuristics, metaheuristics, and hybrid approaches. |
| **Computational Limits** | Solution Time Constraints | Need for fast responses over provably optimal solutions. |
| **Implementation Constraints** | Executability | Practical ability to carry out the schedule in the field. |
| **Implementation Constraints** | Explainability | Transparency and interpretability for operators and stakeholders. |
| **Implementation Constraints** | System and Data Limitations | Constraints imposed by IT systems, data quality, and integration. |

## Terminology

| Term | Role |
| --- | --- |
| **Scheduling Problem** | The real-world decision situation |
| **Scheduling Model** | Formal abstraction of the problem |
| **Scheduling Algorithm** | Procedure to solve the model |
| **Scheduler** | System that applies algorithms |
| **Schedule** | Output (assignment over time) |

## Taxonomy

> **Real-world scheduling problems** are extremely difficult. They are high-dimensional, dynamic, and constraint-dense, involving phenomena such as cancellations, rescheduling, time-block overfilling, resource unavailability, and demand volatility.

> As a result, most formal scheduling models operate in highly **abstract settings**, intentionally simplifying reality in order to make analysis, optimization, and solution methods tractable.

| **Category** | **Problem Type** | **Description** |
| --- | --- | --- |
| Machine Environment | Single-Machine Scheduling | All jobs are processed on a single resource. |
|  | Parallel-Machine Scheduling | Jobs can be processed on multiple identical or heterogeneous machines. |
|  | Flow Shop Scheduling | All jobs follow the same machine order. |
|  | Job Shop Scheduling | Jobs have different processing routes across machines. |
|  | Open Shop Scheduling | Job operations can be processed in any order. |
| Constraints | Preemptive Scheduling | Jobs may be interrupted and resumed later. |
|  | Non-Preemptive Scheduling | Jobs must complete once started. |
| Objective Function | Makespan Minimization | Minimize the completion time of the last job. |
|  | Tardiness / Lateness Minimization | Minimize delays relative to due dates. |
|  | Multi-Objective Scheduling | Optimize multiple conflicting objectives simultaneously. |
| Uncertainty | Deterministic Scheduling | All parameters are known in advance. |
|  | Stochastic Scheduling | Processing times or arrivals are uncertain. |
| Time Structure | Static Scheduling | All jobs are known beforehand. |
|  | Dynamic / Online Scheduling | Jobs arrive over time and decisions are made in real time. |

## Technique

> Which are the methods used to attack Scheduling Problems?

| **Technique Type** | **Technique** | **Description** |
| --- | --- | --- |
| Exact Methods | Integer Linear Programming (ILP) | Formulates scheduling as an optimization problem with exact solutions. |
|  | Branch and Bound | Systematically explores solution space while pruning suboptimal branches. |
| Heuristics | Dispatching Rules | Simple priority rules (e.g., FIFO, SPT, EDD). |
|  | List Scheduling | Assigns tasks based on ordered priority lists. |
| Metaheuristics | Genetic Algorithms | Evolutionary search over schedules. |
|  | Simulated Annealing | Probabilistic search avoiding local optima. |
|  | Tabu Search | Memory-based exploration of solution neighborhoods. |
| Constraint-Based | Constraint Programming | Models scheduling via logical and temporal constraints. |
| Decomposition | Lagrangian Relaxation | Decomposes large problems into simpler subproblems. |
| Approximation | Polynomial-Time Approximation | Provides bounded-quality solutions for NP-hard problems. |
| Learning-Based | Reinforcement Learning | Learns scheduling policies from interaction with the system. |

## **Production Technical Object (Capital Good)**

> Which tools (software, frameworks, and systems) are used to solve scheduling problems?

| **Type** | **Tool(s)** | **Description** |
| --- | --- | --- |
| Scheduling Platform | **Calendly** | Appointment scheduling system focused on availability matching, time blocking, and conflict avoidance in service contexts. |
| Operations Research Solver | **IBM ILOG CPLEX** | Commercial optimization solver for integer, linear, and constraint-based scheduling models. |
| Operations Research Solver | **Gurobi Optimizer** | High-performance mathematical programming solver widely used for large-scale scheduling and resource allocation. |
| Constraint Programming | **Google OR-Tools** | Open-source toolkit supporting constraint programming, MIP, and vehicle/scheduling problems. |
| Manufacturing Execution | **Siemens Opcenter APS** | Advanced Planning and Scheduling (APS) system for industrial production environments. |
| Manufacturing Execution | **SAP PP/DS** | Production Planning and Detailed Scheduling module integrated with SAP ERP. |
| Workforce Scheduling | **UKG Pro Workforce Management** | Enterprise system for labor scheduling, compliance, and time management. |
| Project Scheduling | **Microsoft Project** | Task sequencing, dependency management, and resource allocation for projects. |
| Project Scheduling | **Primavera P6** | Enterprise-grade project and portfolio scheduling, especially in construction and engineering. |
| Cloud Scheduling API | **Cronofy** | Scheduling API enabling calendar synchronization and availability orchestration. |
| Simulation-Based Scheduling | **AnyLogic** | Discrete-event and agent-based simulation used to test and optimize schedules under uncertainty. |
| Open-Source Framework | **OptaPlanner** | Java-based constraint solver for planning and scheduling problems. |
| Real-Time Dispatch Systems | **ServiceNow FSM** | Dynamic task assignment and rescheduling for field service operations. |

## Related Problem(s)

| **Problem** | **Description** | **Relation to Scheduling** |
| --- | --- | --- |
| **Planning** | Long- to medium-term determination of what tasks or jobs should be executed, in what quantities, and within which time horizons. | Scheduling assumes planning outputs as given; planning determines *what* is to be scheduled, scheduling determines *when and how*. |
| **Resource Allocation** | Assignment of limited resources (machines, labor, capital) to competing activities without explicit temporal sequencing. | Scheduling is a time-indexed, ordered specialization of resource allocation. |
| **Timetabling** | Assignment of events to discrete time slots subject to hard constraints (e.g., exams, classes). | A constrained subclass of scheduling with rigid time grids and strong feasibility focus. |
| **Sequencing** | Determination of the order of tasks on a resource, often ignoring exact start times. | Sequencing is a core subproblem within scheduling, especially in machine environments. |
| **Dispatching** | Real-time decision of which job to process next from a queue. | An online, myopic form of scheduling focused on immediate execution rather than global optimization. |
| **Load Balancing** | Distribution of workload across parallel resources to avoid bottlenecks or overload. | Addresses resource utilization aspects of scheduling, often without detailed temporal constraints. |
| **Routing** | Determination of paths or routes for jobs, vehicles, or tasks through a network. | In job shops and logistics, routing and scheduling are tightly coupled decision layers. |
| **Assignment Problem** | One-to-one matching between tasks and resources minimizing cost or maximizing utility. | Scheduling generalizes assignment by adding time, order, and temporal constraints. |
| **Capacity Planning** | Determination of required resource capacities to meet expected demand. | Precedes scheduling; infeasible schedules often indicate capacity planning errors. |
| **Workforce Planning** | Strategic determination of workforce size, skills, and shifts. | Scheduling operates within the workforce structure defined by planning. |
| **Project Management** | Coordination of interdependent tasks with milestones and deadlines. | Project scheduling (CPM, PERT) is a specialized scheduling domain with precedence constraints. |
| **Queueing Theory** | Stochastic analysis of waiting lines and service systems. | Provides performance bounds and insights but does not construct explicit schedules. |
| **Control / Real-Time Control** | Continuous or discrete adjustment of system behavior based on feedback. | Dynamic scheduling may embed control logic for rescheduling and disturbance handling. |
| **Optimization under Uncertainty** | Decision-making when parameters are stochastic or partially observed. | Stochastic and robust scheduling are special cases within this broader class. |
| **Simulation** | Forward execution of system behavior to evaluate policies or designs. | Used to evaluate schedules and scheduling policies rather than to compute optimal ones directly. |

## Evaluation Criteria

> How Scheduling solution proposal are evaluated?

> Scheduling solutions are evaluated by assessing how effectively a proposed schedule satisfies objectives, respects constraints, and performs under real-world operating conditions. Evaluation typically combines **quantitative performance metrics**, **feasibility checks**, and **robustness assessments**, rather than relying on a single optimality measure.

| **Criteria** | **Description** |
| --- | --- |
| **Feasibility** | Degree to which the schedule satisfies all hard constraints (resource capacities, precedence relations, legal or contractual rules). |
| **Optimality / Objective Value** | Performance relative to defined objective functions (e.g., makespan, total cost, tardiness, utilization). |
| **Constraint Violation Cost** | Magnitude and severity of soft constraint violations, often expressed via penalty functions. |
| **Resource Utilization** | Efficiency with which resources are employed over time, including idle time and load balancing. |
| **Service Level** | Ability to meet deadlines, delivery promises, or customer time windows. |
| **Robustness** | Stability of the schedule under uncertainty (e.g., delays, cancellations, variability in processing times). |
| **Flexibility** | Capacity to accommodate changes such as new tasks, rescheduling, or priority shifts with minimal disruption. |
| **Resilience / Recoverability** | Speed and effectiveness with which the schedule can be repaired after disruptions. |
| **Scalability** | Performance and solution quality as problem size or complexity increases. |
| **Computational Efficiency** | Time, memory, and computational resources required to generate or update the schedule. |
| **Explainability** | Clarity and interpretability of the scheduling logic for human operators and stakeholders. |
| **Implementability** | Practical feasibility of executing the schedule given organizational, behavioral, and technical constraints. |
| **Stability** | Degree to which successive scheduling runs avoid unnecessary changes to already-communicated plans. |
| **Economic Impact** | Net financial outcome, including revenue, cost savings, penalties avoided, and opportunity costs. |
| **Fairness / Equity** | Balanced allocation of workload, waiting time, or service quality across tasks, customers, or workers. |

## QA

### Is the term Scheduling Model useful?

> Yes. A scheduling model makes the constraints, objectives and trade-offs explicit; it is useful when the schedule is too complex to hold in the head, when the cost of a bad schedule is high, or when the schedule must be explained and revised. It is not useful when the problem is small, stable and governed by simple rules.

## References

- https://en.wikipedia.org/wiki/Scheduling_(production_processes)
- https://github.com/calcom/cal.com
- https://www.elevationcapital.com/perspectives/insights/calendly-product-led-growth
