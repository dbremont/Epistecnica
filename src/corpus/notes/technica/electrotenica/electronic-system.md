---
tags: [note, technica, electrotenica]
---

# Electronic System

> An **electronic system** is a combination of interconnected electronic components and circuits that process, transmit or control electrical signals to perform a specific function.

> An **electrical system** is a network of interconnected electrical components — power sources, conductors and loads — designed to generate, distribute and utilise electrical energy.

## Technical Readings

The export frames the system under four readings, which this shelf keeps together:

| Reading | Where it leads |
| --- | --- |
| **Product space** | [Goods](/view.html?p=notes/social/good/good.md) — the realised objects the system enables. |
| **Technique space** | [Electrotenica](/view.html?p=notes/technica/electrotenica/readme.md) — the design, fabrication and test techniques. |
| **Technical object** | [Technical Element](/view.html?p=notes/technica/meta/technical-element.md) — the element account of the object. |
| **Representation and specification hierarchy** | The design workflow and abstraction tables below. |

## Electronic Circuit Design Workflow

> Does Verilog directly map to physical hardware? Not automatically. Verilog is **not a physical specification**, but a *logical/structural specification* of the circuit.

The mapping to actual hardware requires **synthesis tools**:

1. **Synthesis** — converts RTL Verilog into a **netlist** of gates that can be physically realised. Tools: Synopsys Design Compiler, Xilinx Vivado, Intel Quartus.
2. **Place & Route** — maps the netlist to physical locations on an FPGA or ASIC.
3. **Timing/Physical Verification** — ensures the physical layout meets clock, power and signal-integrity constraints.

So Verilog **describes logic**, but does not guarantee a one-to-one physical mapping without synthesis and place-and-route.

### Representation and Specification Hierarchy

| **Level** | **Description** | **Representation(s)** | **Notes** |
| --- | --- | --- | --- |
| **Specification & Requirements** | Define what the system must do and under what constraints | Functional requirements, use cases, system requirements documents | Focus on *what*, not *how*; includes performance, environmental and interface requirements |
| **System-Level Design** | Allocate functions to subsystems and define interactions | Block diagrams, system architecture diagrams, interface definitions, behavioural models | High-level partitioning; establishes logical relationships between modules |
| **Circuit Design & Schematic Capture** | Design detailed circuits implementing each subsystem | Schematics, RTL/HDL (Verilog/VHDL), component datasheets | Specifies actual electronic components and their interconnections; HDL describes logic but needs synthesis to map to hardware |
| **Simulation & Verification** | Validate functional and timing correctness of designs | Logic simulation, timing simulation, HDL testbenches, behavioural models | Ensures the design behaves correctly before committing to physical layout; includes corner-case and stress testing |
| **PCB / IC Layout Design** | Convert schematics or netlists to physical geometry | PCB CAD files, IC layout files, placement/routing diagrams | Physical representation of the circuit; must consider signal integrity, thermal and manufacturability constraints |
| **Physical Verification** | Confirm the layout meets electrical, timing and manufacturing constraints | DRC/LVS reports, timing analysis, signal-integrity reports | Design Rule Check (DRC), Layout vs Schematic (LVS) and timing verification ensure manufacturability and functional correctness |
| **Prototyping & Testing** | Build and evaluate an initial physical instance of the system | Assembled PCB, FPGA prototype, test benches, measurement reports | Validates real-world performance; iterates to correct errors uncovered in physical testing |
| **Fabrication & Manufacturing** | Mass-produce the system | Gerber files, Bill of Materials (BOM), manufacturing process documentation | Full-scale production; includes soldering, packaging and assembly |
| **Post-Manufacturing Validation** | Ensure final products meet specifications | Functional test reports, environmental stress test results, QA reports | Confirms that manufactured units perform correctly under operational conditions |

## Design Abstractions

> The design is carried at several abstraction levels, from the system behaviour down to the physical layout of transistors on silicon.

| **Abstraction Level** | **Description** | **Examples** | **Tools Used** |
| --- | --- | --- | --- |
| **System Level** | Models the system behaviour without specifying hardware implementation details | UML diagrams, algorithmic models, SystemC, MATLAB/Simulink | MATLAB, Simulink, SystemC, LabVIEW |
| **Behavioural Level** | Describes the functionality of a circuit using algorithms and data flow without defining the structure | High-Level Synthesis (HLS), Algorithmic State Machines (ASM), Transaction-Level Modeling (TLM) | C/C++, SystemC, Verilog behavioural code, VHDL |
| **Register-Transfer Level (RTL)** | Specifies the circuit in terms of registers, logic operations and data flow between them | Verilog, VHDL, FSMs | Vivado, Quartus Prime, Verilator, ModelSim, QuestaSim |
| **Gate Level** | Describes the circuit in terms of logic gates and their connections | Boolean expressions, logic gate diagrams, netlists | Design Compiler, Genus, Synopsys IC Compiler |
| **Transistor Level** | Represents circuits as networks of transistors (CMOS, FinFET) | CMOS inverter, NAND/NOR gates, SPICE models | Cadence Virtuoso, HSPICE, LTspice |
| **Physical Layout Level** | Defines the physical placement of transistors and interconnections on silicon | GDSII, standard cells, layout design | Cadence Innovus, Synopsys IC Compiler, Magic VLSI |

Transistor-level circuit simulation is carried by SPICE — the *Simulation Program with Integrated Circuit Emphasis*.

## Conceptual Model

> The [conceptual model](/corpus/notes/technica/electrotenica/conceptual-model-electromagnetic-system.csv) indexes the components, circuits, tools and sensing techniques of the shelf.

## Related

- [Electrotenica](/view.html?p=notes/technica/electrotenica/readme.md) — the shelf master and the component set.
- [Electronic Circuit](/view.html?p=notes/technica/electrotenica/circuit/electronic-circuit.md) — the circuit as the operative unit.
- [Electronic Design Automation](/view.html?p=notes/technica/electrotenica/design/electronic-design-automation.md) — the tools the workflow runs on.
- [Electronics Technology](/view.html?p=notes/technica/general/electronics.md) — the technology account of the same domain.

## References

- [Electronic system](https://en.wikipedia.org/wiki/Electronic_system)
- [Electronic circuit design](https://en.wikipedia.org/wiki/Electronic_circuit_design)
- [Electronic design automation](https://en.wikipedia.org/wiki/Electronic_design_automation)
- [SPICE](https://en.wikipedia.org/wiki/SPICE)
