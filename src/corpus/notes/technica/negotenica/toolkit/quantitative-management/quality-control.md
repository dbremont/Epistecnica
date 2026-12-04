---
tags: [note, business, negotenica, quantitative-management, quality]
---

# Quality Control

> **Quality control** is the practice of measuring the conformity of a product or process to a specification, detecting deviations, and acting on them. It is one part of quality management: control assumes a standard, a measurement and a corrective response.

> **Quality management** is the wider practice: it designs the standard, organizes the process, controls the variation, and improves the system. The frameworks below are the family this note collects.

## Formulation

> **What is quality?** Quality is the degree to which an offering or process satisfies stated and implied requirements. It is not a single property: it is a relation between a specification, a measurement and a use.

> **What is the difference between quality control and quality assurance?** Control detects and corrects nonconformity in the output; assurance designs the process so that nonconformity is less likely to occur. Control is inspection and feedback; assurance is design and prevention.

> **What is the object of control?** The process and its output. A control system observes a process variable, compares it with an expected value or specification, and triggers a response when the deviation exceeds a limit.

## Frameworks

| Framework | Origin | Core components | Purpose | Typical use |
| --- | --- | --- | --- | --- |
| **ISO 9001: Quality Management Systems** | International standard (ISO) | Process-based approach, customer focus, continuous improvement, documentation | Establish and maintain a standardized QMS | Manufacturing, services, healthcare |
| **Six Sigma** | Industrial (Motorola, GE) | DMAIC, statistical tools, team roles | Reduce defects and process variation | Automotive, electronics, finance |
| **Total Quality Management (TQM)** | Management philosophy | Organization-wide commitment, continuous improvement, customer focus | Embed quality into all aspects of the organization | Education, manufacturing, service industries |
| **Lean Manufacturing** | Toyota Production System | Value-stream mapping, Kaizen, waste elimination, standard work | Improve efficiency while maintaining quality | Manufacturing, logistics, operations |
| **Statistical Process Control (SPC)** | Engineering and statistics | Control charts, process capability, trend analysis | Monitor process stability and variability | Mass production, pharmaceuticals, semiconductors |
| **Baldrige Excellence Framework** | U.S. National Institute of Standards and Technology | Leadership, strategy, customers, measurement, workforce, operations, results | Performance excellence and holistic quality management | Public sector, education, private firms |
| **ISO/IEC 17025** | Testing and calibration laboratories | Technical competence, calibration traceability, measurement uncertainty | Ensure valid laboratory and calibration results | Testing labs, scientific labs |
| **APQP (Advanced Product Quality Planning)** | Automotive industry | Planning, product design, process design, validation, feedback loops | Ensure product quality from concept to production | Automotive, aerospace |
| **PPAP (Production Part Approval Process)** | Automotive industry | Design records, control plans, capability studies, sample parts | Standardize supplier-component approval | Automotive OEMs and Tier 1 suppliers |
| **FMEA (Failure Mode and Effects Analysis)** | Engineering and safety | Risk analysis, detection and severity scoring, prevention planning | Identify and mitigate potential failure modes | Manufacturing, design, aerospace |
| **Kaizen** | Japanese management | Continuous small improvements, team-based problem solving | Incremental and ongoing process improvement | Factory floors, office processes |
| **5S** | Workplace organization | Sort, set in order, shine, standardize, sustain | Improve workplace efficiency and cleanliness | Factories, maintenance, labs |
| **HACCP** | Food safety | Critical control points, hazard identification, monitoring | Ensure safety and quality in food production | Food manufacturing, food service, pharma |
| **cGMP** | Regulated industries | Procedures, documentation, audits, traceability, validation | Ensure consistent production quality and compliance | Pharma, cosmetics, biotech |
| **QbD (Quality by Design)** | Pharmaceutical development | Design space, critical quality attributes, control strategy | Build quality into product and process design | Pharma R&D, biologics, manufacturing |

## Six Sigma

> **Six Sigma (6σ)** is a data-driven methodology and quality-management framework aimed at reducing variability, minimizing defects, and improving process performance. It focuses on achieving near-perfect outcomes by limiting the probability of defects in any process.

### Statistical formulation

- Six Sigma expresses process capability in terms of **standard deviations (σ)** from the process mean.
- A process operating at Six Sigma quality produces no more than **3.4 defects per million opportunities (DPMO)**.
- Mathematically: $\text{Process Capability (Cpk)} \approx 2$ for ±6σ from the mean.
- If $\mu$ is the process mean, $\sigma$ the standard deviation, and LSL/USL the lower and upper specification limits, then:

$$C_{pk} = \min \left( \frac{\text{USL} - \mu}{3\sigma}, \frac{\mu - \text{LSL}}{3\sigma} \right)$$

- Six Sigma corresponds to ±6σ between the process mean and the nearest specification limit, allowing for a **1.5σ shift** in the mean over time.

### Key principles

- Focus on **customer requirements** (Voice of the Customer, VOC).
- **Quantitative measurement** of process performance.
- Emphasis on **reducing variation** and defects.
- **Structured problem-solving** methodology.
- Strong reliance on **statistical tools** for decision-making.

### Operational formulation

Six Sigma uses two main frameworks:

1. **DMAIC** — for improving existing processes:
   - **D**efine the problem and customer requirements.
   - **M**easure current performance.
   - **A**nalyze root causes of defects.
   - **I**mprove the process.
   - **C**ontrol to sustain improvements.
2. **DMADV (or DFSS)** — for designing new processes or products:
   - **D**efine goals.
   - **M**easure critical components.
   - **A**nalyze options.
   - **D**esign the process.
   - **V**erify performance.

## Statistical Process Control (SPC)

> **SPC** applies a **statistical observer** to a dynamic system, where deviations from the model trigger a **diagnostic and corrective subsystem**.

> **Statistical Process Control (SPC)** operates by comparing **observed data** — collected through system instrumentation — with a **predefined model** of **expected system behavior**. **Deviations** from this model are identified and reported, enabling downstream corrective mechanisms.

> **Statistical Process Control (SPC):** System Model × Observations → Inferences.

### Formulation

Statistical Process Control can be formally represented as:

$$\delta(t) = y(t) - \hat{y}(t)$$

Where:

- $y(t)$: observed output of the system at time $t$ (from instrumentation).
- $\hat{y}(t)$: expected output from the system model at time $t$.
- $\delta(t)$: deviation signal used to assess whether the system is "in control."

If:

$$|\delta(t)| > L$$

where $L$ is a statistically defined **control limit** (e.g., $3\sigma$), then:

- An **out-of-control** condition is flagged.
- A report is generated.
- Optionally, a downstream **corrective mechanism** $C(\delta(t))$ is triggered to restore process stability.

## The Quality-Management Family

| Family | Description |
| --- | --- |
| **Total Quality Management (TQM)** | A comprehensive management approach focusing on continuous improvement and customer satisfaction. |
| **Total Quality Control (TQC)** | The organization-wide control of quality across functions, from design to after-sales. |
| **Lean Six Sigma (L6σ)** | Combines Lean manufacturing principles with Six Sigma to improve process efficiency and quality. |
| **Lean Manufacturing** | Eliminates waste while maintaining quality; the value stream is the unit of analysis. |
| **Kaizen** | Continuous small improvements involving the people who do the work. |

## Related

- [Quantitative Management](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/readme.md) — the parent shelf.
- [Root Cause Analysis](/view.html?p=notes/technica/negotenica/toolkit/quantitative-management/root-cause-analysis.md) — the diagnostic practice that follows an out-of-control signal.
- [Operation](/view.html?p=notes/technica/negotenica/toolkit/operation/readme.md) — the process context quality control operates in.

## References

- [Quality control](https://en.wikipedia.org/wiki/Quality_control)
- [Statistical process control](https://en.wikipedia.org/wiki/Statistical_process_control)
- [Six Sigma](https://en.wikipedia.org/wiki/Six_Sigma)
- [Total quality management](https://en.wikipedia.org/wiki/Total_quality_management)
- [Audit](https://en.wikipedia.org/wiki/Audit)
- [Information technology audit](https://en.wikipedia.org/wiki/Information_technology_audit)
