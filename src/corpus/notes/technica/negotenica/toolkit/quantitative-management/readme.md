---
tags: [note, business, negotenica, quantitative-management]
---

# Quantitative Management

> What? The ethos of OR is rooted in the systematic application of **scientific methods** and **mathematical rigor** to optimize decision-making processes and improve efficiency in complex systems.

> Why?  The telos of OR is to **maximize utility**—whether in terms  of profit, efficiency, resource utilization, or other objectives—by  providing optimal or near-optimal solutions to real-world problems under  constraints.

> How? The techne of OR encompasses the algorithmic, computational, and analytical techniques—such as linear programming, stochastic modeling, simulation, and heuristic methods—used to formulate, solve, and implement solutions to decision-making problems.

> How to apply formal and analytics methods to business problems?

> How to create intelligence enterprises?

> **Note:** 'Firm Management' in English corresponds to the Spanish 'Gestión Empresarial', referring to the strategic and operational management of a business.

> **Operations Management** is a managerial discipline concerned with the **design, operation, and continuous improvement of systems that produce and deliver goods and services**. Its core objective is to **transform inputs into outputs efficiently, reliably, and at the required level of quality**, while aligning operational capabilities with organizational strategy.

QA:

- How “Quantitative Management” or “Computational Enterprise Operation” related to the  brother “Computational Science’ / “Numerical Computation”?
- How to model a firm?
    - How does the company makes money? (Business Model)
    - Which are the products? How to analyze a product? How much to spend in product innovation? How to innovate?
- How to model a market?
    - How to model the customers?
    - How to model the dynamics of customers preferences?
    - How to test new products?
- How to model the supply chains?
- How to model the environment?

## Problem Space

| **Problem Space** | **Problem** | **Description** |
| --- | --- | --- |
| **Customer Analytics** | Customer churn prediction | Predict likelihood of customers leaving, enabling targeted retention strategies. |
|  | Customer segmentation | Group customers based on behavior/demographics to tailor marketing and product offers. |
|  | Customer lifetime value (CLV) prediction | Estimate the total revenue a customer will generate over their relationship with the company. |
|  | Sentiment analysis of customer feedback | Analyze textual feedback to gauge customer satisfaction and areas for improvement. |
| **Customer Behavior** | Understanding purchasing patterns | Identify trends and cycles in customer buying to optimize inventory and promotions. |
|  | Predicting customer preferences | Forecast product or service preferences to customize recommendations and marketing. |
|  | Identifying customer journey touchpoints | Map key interaction points influencing customer decisions for improved experience design. |
|  | Analyzing customer loyalty and retention | Measure factors driving loyalty and develop strategies to increase repeat purchases. |
|  | Customer Preferences Modification | … |
| **Firm - Customer Interaction** | … | .. |
| **Product** | … | … |
| **Marketing** | Campaign effectiveness measurement | Quantify ROI and impact of marketing campaigns to optimize spend and strategy. |
|  | Marketing Attribution Modeling | Assign credit to marketing channels influencing conversions and sales. |
|  | Demand Forecasting | Predict future demand for products/services to improve planning and inventory management. |
|  | Customer acquisition cost (CAC) optimization | Minimize the cost of gaining new customers while maximizing value. |
| **Sales** | Sales forecasting | Predict future sales volumes to guide production, staffing, and financial planning. |
|  | Lead scoring | Rank sales leads by likelihood to convert, enabling focused efforts. |
|  | Sales pipeline analysis | Analyze stages and velocity of sales opportunities to improve conversion rates. |
|  | Identifying cross-selling/up-selling opportunities | Detect potential for additional sales within existing customer base. |
| **Operations Optimization** | Resource allocation | Efficiently assign resources (labor, equipment, capital) to maximize output and minimize costs. |
|  | Supply chain optimization | Streamline procurement, production, and distribution to reduce costs and improve service levels. |
|  | Production scheduling | Develop optimal production plans considering constraints and demand variability. |
|  | Facility location optimization | Determine best locations for facilities to minimize costs and maximize market coverage. |
| **Process Improvement** | Identifying bottlenecks in processes | Detect and eliminate points in workflows causing delays or inefficiencies. |
|  | Reducing operational costs | Analyze and cut unnecessary expenses while maintaining quality and service. |
|  | Improving process efficiency | Optimize workflows for faster throughput and better resource utilization. |
|  | Quality control and defect reduction | Monitor and improve product/service quality to reduce rework and returns. |
| **Financial** | Fraud detection | Identify suspicious transactions or patterns to prevent financial losses. |
|  | Risk assessment | Quantify financial and operational risks to inform decision-making. |
|  | Financial forecasting | Predict future revenues, expenses, and cash flows for planning and budgeting. |
|  | Budget allocation optimization | Distribute budget across departments/projects to maximize ROI and strategic alignment. |
|  | Revenue forecasting | Project future income streams to support strategic planning. |
|  | Cash flow prediction | Forecast timing and amount of cash inflows and outflows to ensure liquidity. |
|  | Stock price prediction | Model and forecast stock market prices for investment strategies. |
|  | Budget forecasting | Anticipate future financial resource needs to guide spending. |
|  | Financial statement analysis | Analyze financial statements to evaluate performance and financial health. |
|  | Profitability analysis | Identify drivers of profit and loss to enhance financial performance. |
|  | Financial dashboard creation | Build real-time visualization tools for monitoring key financial metrics. |
|  | Compliance and regulatory reporting | Ensure adherence to laws and regulations by accurate reporting and monitoring. |
| **HR** | Employee turnover prediction | Forecast likelihood of employee departures to improve retention strategies. |
|  | Talent acquisition optimization | Optimize hiring processes to attract and select the best candidates efficiently. |
|  | Employee performance analysis | Evaluate workforce productivity and identify areas for development. |
|  | Workforce planning | Forecast staffing needs aligned with business goals and market conditions. |
| **Recommendation** | Product recommendation | Suggest products to customers based on preferences and behavior to increase sales. |
|  | Product pricing optimization | Set prices to maximize revenue and market share considering competition and demand. |
|  | Product defect analysis | Detect and analyze defects to improve product quality and customer satisfaction. |
|  | Feature usage analysis | Track usage of product features to guide development and marketing efforts. |
| **Risk** | Credit risk assessment | Evaluate borrowers' likelihood of default to manage lending risks. |
|  | Market risk analysis | Analyze exposure to market fluctuations impacting investments. |
|  | Operational risk management | Identify and mitigate risks from internal processes and systems. |
|  | Compliance risk monitoring | Track risks related to regulatory non-compliance. |
| **Logistics (Distribution)** | Route optimization | Determine efficient delivery routes to reduce time and cost. |
|  | Inventory management | Balance inventory levels to meet demand without overstocking or stockouts. |
|  | Fleet management | Optimize vehicle usage, maintenance, and scheduling. |
|  | Warehouse management | Improve storage, retrieval, and handling processes. |
|  | Load Optimization | Optimize the arrangement and distribution of cargo or goods within a vehicle, container, or shipment to maximize space utilization, minimize transportation costs, and comply with safety and weight restrictions. This includes considering load balancing, stacking constraints, and delivery priorities. |
| **Queuing** | Service system design | Model customer/service interactions to minimize wait times and improve satisfaction. |
|  | Capacity planning | Ensure sufficient service capacity to handle demand variability. |
|  | Queue length and wait time analysis | Analyze system performance and identify improvements in flow. |
| **Production Planning** | Capacity planning | Determine production capacity to meet demand efficiently. |
|  | Material requirements planning (MRP) | Schedule raw material procurement aligned with production needs. |
|  | Demand-supply balancing | Align production output with demand forecasts to minimize waste. |
| **Scheduling** | Job-shop scheduling | Assign jobs to machines over time to minimize completion times or costs. |
|  | Workforce scheduling | Optimize employee shifts to meet demand and comply with regulations. |
|  | Maintenance scheduling | Plan maintenance activities to minimize downtime and cost. |
| **Resource Allocation** | Capital budgeting | Decide on investment projects to maximize returns within budget constraints. |
|  | Labor allocation | Distribute workforce optimally across projects or departments. |
|  | Equipment utilization | Maximize use of machinery and tools to increase productivity. |
| **Maintenance** | Predictive maintenance | Use data analytics to anticipate failures and schedule proactive repairs. |
|  | Preventive maintenance | Plan regular maintenance to reduce unexpected breakdowns. |
|  | Maintenance cost optimization | Balance maintenance spending against operational benefits. |
| **Location Layout** | Facility layout planning | Design physical arrangement of equipment and workspaces for optimal flow and safety. |
|  | Retail store layout | Optimize product placement to maximize sales and customer experience. |
|  | Warehouse layout | Organize storage for efficient picking and inventory control. |
| **Market Modelling** | … | … |
| **Root Cause Analysis** | … | … |

## Toolbox

| **Method** | **Description** | **Applications** |
| --- | --- | --- |
| **Linear Programming (LP)** | A mathematical method for determining the best outcome in a mathematical model with linear constraints. | Optimization problems, supply chain management, resource allocation. |
| **Integer Programming (IP)** | An extension of LP where decision variables are restricted to integer values. | Scheduling, network design, production planning. |
| **Nonlinear Programming (NLP)** | Optimizes nonlinear objective functions subject to nonlinear constraints. | Engineering design, resource allocation with nonlinear constraints. |
| **Dynamic Programming (DP)** | Solves problems by breaking them into smaller subproblems, solving each only once. | Shortest path, inventory management, sequential decision-making problems. |
| **Queueing Theory** | Mathematical study of waiting lines, analyzing their behavior and optimizing performance. | Call center management, telecommunications, healthcare systems. |
| **Simulation** | Imitates real-world processes to test scenarios and predict outcomes. | Risk analysis, financial modeling, inventory management. |
| **Stochastic Models** | Models that incorporate randomness and uncertainty. | Risk analysis, financial modeling, stochastic optimization. |
| **Network Optimization** | Optimizes flows and paths in networks. | Transportation problems, supply chain, maximum flow, shortest path problems. |
| **Game Theory** | Analyzes strategic interactions between decision-makers. | Economics, negotiation, competition analysis. |
| **Decision Analysis** | Provides frameworks for making decisions under uncertainty. | Business strategy, financial decision-making, project management. |
| **Goal Programming** | A method for solving problems with multiple, often conflicting, objectives. | Resource allocation, multi-objective optimization. |
| **Heuristic Methods** | Approximative methods for complex problems where exact methods are impractical. | Scheduling, design optimization, route planning. |
| **Inventory Theory** | Mathematical approach to manage stock levels and minimize costs. | Supply chain management, warehouse operations, inventory control. |
| **Multi-Criteria Decision Analysis (MCDA)** | Evaluates multiple conflicting criteria in decision-making. | Environmental policy analysis, project selection, healthcare decision-making. |
| **Branch and Bound** | Solves integer and combinatorial problems by systematically exploring decision tree branches. | Integer programming, combinatorial optimization, scheduling. |
| **Monte Carlo Simulation** | Uses random sampling to simulate complex systems and estimate solutions. | Risk analysis, financial modeling, optimization. |
| **Decision Tree Analysis** | A graphical representation of decision-making processes based on conditions. | Risk management, machine learning, business strategy. |
| **Data Envelopment Analysis (DEA)** | A non-parametric method to evaluate the efficiency of decision-making units. | Business performance analysis, public sector evaluation, healthcare efficiency. |
| **Constraint Programming (CP)** | Solves combinatorial problems by stating the problem as a set of constraints. | Scheduling, puzzle solving, resource allocation. |
| **Markov Decision Processes (MDP)** | Models decision-making situations with outcomes that are partly random and partly under control. | Reinforcement learning, robotics, stochastic optimization. |
| **Greedy Algorithms** | A heuristic method making decisions by selecting the best available option at each step. | Knapsack problem, scheduling, job sequencing. |
| **Simulated Annealing** | A probabilistic technique for approximating the global optimum, especially in large search spaces. | Optimization problems, traveling salesman problem, function optimization. |
| **Genetic Algorithms (GA)** | Mimics natural evolution to solve optimization problems. | Scheduling, design optimization, routing problems. |
| **Simplex Method** | An algorithm for solving LP problems by moving along the edges of the feasible region. | Linear optimization, transportation problems, assignment problems. |
| **Network Flow Algorithms** | Optimizes the flow of goods or information through a network. | Transportation problems, supply chain optimization, network design. |
| **Quality Control (QC)** |  |  |
| **Statistical Process Control (SPC)** |  |  |
| **Consumer Behavior Analysis** | Studies customer preferences, motivations, and buying patterns. | Market segmentation, product positioning, marketing strategy, demand forecasting. |
| **Market Basket Analysis** | Identifies relationships between products purchased together. | Cross-selling, promotions, recommendation systems, product bundling. |
| **Competitive Analysis** | Systematic evaluation of competitors’ strengths and weaknesses. | Market entry, strategic planning, product positioning, pricing strategy. |
| **Forecasting Models** | Predict future demand, sales, or trends using historical data. | Revenue planning, inventory management, budgeting, strategic decision-making. |

## Open Problems

| **Research Area** | **Description** |
| --- | --- |
| **Optimization Under Uncertainty** | Focuses on methods for optimizing systems where there is incomplete or uncertain information, considering factors like variability and unpredictable environments. |
| **Decision Theory** | Investigates decision-making processes under uncertainty, with a focus on how to make rational choices given incomplete data. |
| **Game Theory** | Studies strategic interactions where the outcome for each participant depends on the actions of others, often applied in economics, politics, and evolutionary biology. |
| **Logistics** | Optimizes the movement and storage of goods, including supply chain management, transportation, and distribution systems, especially under fluctuating demand. |
| **Scheduling** | Focuses on optimizing the allocation of resources over time, dealing with challenges such as limited resources, conflicting priorities, and uncertain durations. |
|  **Large-Scale Systems** | Deals with the computational complexity and scalability of OR techniques when applied to large, complex systems with millions of variables. |
| **Multi-Criteria Optimization** | Solves problems involving multiple conflicting objectives, requiring trade-offs between competing goals in real-world applications. |
| **Robust Optimization** | Develops techniques for making decisions that are less sensitive to variations in model assumptions and data inaccuracies. |
| **Stochastic Programming** | Focuses on optimization problems that involve random variables, aiming to find solutions that are good on average or under specific probabilistic scenarios. |

## Field(s)

> Which are the sub field that makes up the **management field**?

| **Name** | **Description** | **Specialization(s)** |
| --- | --- | --- |
| **Strategic Management** | Focuses on setting organizational goals, defining strategies, and allocating resources to achieve long-term objectives. | Corporate Strategy, Competitive Analysis, Growth Strategy, Strategic Planning, M&A Strategy |
| **Operations Management** | Concerned with designing, controlling, and improving production and service processes. | Supply Chain Management, Production Management, Quality Management, Process Optimization, Logistics |
| **Human Resource Management (HRM)** | Deals with recruitment, development, and retention of employees, as well as organizational culture. | Talent Management, Recruitment & Selection, Training & Development, Compensation & Benefits, Employee Relations |
| **Financial Management** | Planning, organizing, and controlling financial activities to maximize value. | Corporate Finance, Investment Management, Budgeting & Forecasting, Risk Management, Accounting Integration |
| **Marketing Management** | Planning and executing strategies to promote products/services and satisfy customer needs. | Brand Management, Digital Marketing, Market Research, Product Management, Sales Strategy |
| **Project Management** | Focuses on planning, executing, and closing projects within scope, time, and budget constraints. | Agile Management, Program Management, Risk Management, Project Scheduling, PMO (Project Management Office) |
| **Information & Technology Management** | Integrates IT resources and processes into organizational strategy and operations. | IT Governance, Data Management, Digital Transformation, Enterprise Systems, Cybersecurity Management |
| **Innovation & Entrepreneurship Management** | Focuses on creating, managing, and scaling new ventures and innovative initiatives. | New Product Development, Startup Management, Innovation Strategy, Venture Capital, R&D Management |
| **Supply Chain & Logistics Management** | Managing flow of goods, services, and information from suppliers to end customers. | Inventory Management, Procurement, Transportation, Warehousing, Demand Planning |
| **Risk & Compliance Management** | Identifying, analyzing, and mitigating risks while ensuring regulatory compliance. | Enterprise Risk Management, Compliance Strategy, Safety Management, Crisis Management |
| **Knowledge & Learning Management** | Facilitates organizational learning, knowledge sharing, and capability development. | Knowledge Management Systems, Organizational Learning, Training Strategy, Intellectual Capital Management |
| **Change & Transformation Management** | Focuses on guiding organizations through transitions to improve performance. | Organizational Change, Business Transformation, Cultural Change, Change Communication, Stakeholder Management |
| **Sustainability & Corporate Social Responsibility (CSR)** | Integrates environmental, social, and ethical considerations into management. | ESG Management, Sustainable Supply Chain, CSR Strategy, Impact Measurement |

## Conceptual Model

[Conceptual Model: Quantitative Management](/corpus/notes/technica/negotenica/toolkit/quantitative-management/conceptual-model-quantitative-management.csv)

## Sub-Notes

- [Demand Modelling](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/demand-modelling.md) — demand as a latent, censored stochastic process; model design, evaluation and tool space.
- [Scheduling](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/scheduling.md) — allocating and sequencing resources over time under constraints.
- [Survey](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/survey.md) — the questionnaire as a measurement instrument.
- [Root Cause Analysis](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/root-cause-analysis.md) — layered causal diagnosis of socio-technical systems.
- [Quality Control](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/quality-control.md) — quality frameworks, Six Sigma, SPC and the quality-management family.

## References

- https://en.wikipedia.org/wiki/Business_analytics
- https://www.kaggle.com/datasets/yasserh/customer-segmentation-dataset/data
- https://towardsdatascience.com/customer-segmentation-using-the-instacart-dataset-17e24be9c0fe
- [Operations Research](https://en.wikipedia.org/wiki/Operations_research)
- [Operational Research: methods and applications](https://inria.hal.science/hal-04399101/file/Operational%20Research%20%20methods%20and%20applications.pdf)
- https://en.wikipedia.org/wiki/Operations_research
- https://en.wikipedia.org/wiki/Management_science
- https://en.wikipedia.org/wiki/Industrial_engineering
- https://www.tandfonline.com/toc/tjor20/current
- https://www.coursera.org/specializations/business-analytics
- https://www.coursera.org/learn/operations-research-modeling
- https://www.coursera.org/learn/operations-research-algorithms
- https://www.coursera.org/learn/operations-research-theory
- https://fareye.com/resources/blogs/what-is-load-optimization
- https://ocw.mit.edu/courses/15-760a-operations-management-spring-2002/
- https://ocw.mit.edu/courses/15-760b-introduction-to-operations-management-spring-2004/
- https://gist.github.com/dbremont/fd5a44f3d064ad23ac8e3612f828e216
- https://ocw.mit.edu/courses/16-852j-integrating-the-lean-enterprise-fall-2005/
- https://ocw.mit.edu/courses/15-057-systems-optimization-spring-2003/
- https://ocw.mit.edu/courses/15-764-the-theory-of-operations-management-spring-2004/
- https://ocw.mit.edu/courses/15-220-global-strategy-and-organization-spring-2012/
- https://ocw.mit.edu/courses/15-963-advanced-strategy-spring-2008/
- https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/
- https://ocw.mit.edu/courses/15-761-introduction-to-operations-management-spring-2013/
- https://www.amazon.com/Jurans-Quality-Handbook-Joseph-Juran/dp/007034003X
- https://www.youtube.com/watch?v=koSUtDemjMo
- https://www.youtube.com/watch?v=kWqBXWDfr5M
- https://github.com/woerman/ResEcon703
- https://mark-ponder.com/tutorials/static-discrete-choice-models/random-coefficients-blp/
- https://matteocourthoud.github.io/course/empirical-io/
