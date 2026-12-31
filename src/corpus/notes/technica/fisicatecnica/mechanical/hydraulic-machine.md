---
tags: [note, hydraulics, machine, mechanical, energy, water]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **Hydraulic Machine belongs to the `Machine` technical element type — a converter that acts on a fluid and delivers work, or receives work to move the fluid.**

  It is not `Production Equipment`: equipment conveys, holds or positions material without transforming its energy state. It is not a `Constitutive Technical Object` in this reading — an impeller or a casing *is* one, and is decomposed below as a part of the machine. Readable secondarily as an energy-good producer: a hydroelectric turbine produces electricity, and a pump in a water-supply plant produces the service of delivered head.

  ### What is this technical instance?

  > A centrifugal pump on a water-supply main; a Francis turbine in a hydropower station; a Pelton wheel on a high-head mountain scheme; a piston pump in a hydraulic press; a hydraulic cylinder on an excavator; a ram pump with no motor at all. Different families, one schema: an inlet, an outlet, a moving element, a shaft or rod, and a pressure–flow relation that fixes what the machine will do.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one machine instance — its ports, its energy-exchange parts, its machine families, and the parameters, requirements, standards and practices that bound it. The plant, the reservoir and the pipe network it serves are decomposed in their own notes.
  >
  > Stopping rule: a row is terminal when it names a concrete component, machine family, parameter, requirement, standard or practice.
  >
  > Identity: every Instance Tree Path is unique and complete from the root; grouping segments are backticked type names, instances are plain Title Case.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Machine` → Hydraulic Machine | The machine taken as one instance: an inlet, an outlet, an energy-exchange element and a shaft or actuator through which work crosses. |
  | `Machine` → Hydraulic Machine → `Technical Interface` | Grouping: the ports where the machine meets the system. |
  | `Machine` → Hydraulic Machine → `Technical Interface` → Inlet | The suction or high-pressure port where the liquid enters the machine. |
  | `Machine` → Hydraulic Machine → `Technical Interface` → Outlet | The discharge or low-pressure port where the liquid leaves. |
  | `Machine` → Hydraulic Machine → `Technical Interface` → Shaft Coupling | The work port for a rotating machine: the shaft that carries torque in or out. |
  | `Machine` → Hydraulic Machine → `Technical Interface` → Rod And Port | The work port for a linear actuator: the rod that carries force and the ports that carry pressure. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` | Grouping: the parts inside the machine. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Casing | The pressure boundary that contains the flow and shapes its path. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Impeller Or Runner | The rotating element that exchanges energy with the liquid — blades, buckets or vanes on a hub. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Guide Vanes | The stationary vanes that turn the flow and set its angle into the runner. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Shaft | The rotating member that carries the torque between the impeller and the coupling. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Bearings | The supports that carry radial and axial load while the shaft turns. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Seals | The elements that keep the liquid inside the casing and the lubricant inside the bearing. |
  | `Machine` → Hydraulic Machine → `Constitutive Technical Object` → Control Valve | The element that sets flow, pressure or direction in a hydraulic circuit. |
  | `Machine` → Hydraulic Machine → `Machine` | Grouping: the machine families by the direction of energy flow. |
  | `Machine` → Hydraulic Machine → `Machine` → Pump | Adds hydraulic energy: shaft work in, head and discharge out. |
  | `Machine` → Hydraulic Machine → `Machine` → Turbine | Extracts hydraulic energy: head and discharge in, shaft work out. |
  | `Machine` → Hydraulic Machine → `Machine` → Hydraulic Motor | Extracts hydraulic energy as continuous rotary work at a controlled speed and torque. |
  | `Machine` → Hydraulic Machine → `Machine` → Hydraulic Cylinder | Converts pressure and flow into linear force and stroke. |
  | `Machine` → Hydraulic Machine → `Machine` → Ram Pump | Uses the water hammer of a falling flow to lift a fraction of it to a higher head, with no external power. |
  | `Machine` → Hydraulic Machine → `Machine` → Pump → `Machine` → Rotodynamic Pump | A rotating impeller adds energy continuously: centrifugal, mixed-flow or axial. |
  | `Machine` → Hydraulic Machine → `Machine` → Pump → `Machine` → Positive-Displacement Pump | A trapped volume is displaced: piston, plunger, gear, vane or screw. |
  | `Machine` → Hydraulic Machine → `Machine` → Turbine → `Machine` → Pelton Turbine | A high-head impulse machine: jets strike buckets on a runner in air. |
  | `Machine` → Hydraulic Machine → `Machine` → Turbine → `Machine` → Francis Turbine | A medium-head reaction machine: water fills the runner and leaves at a lower pressure. |
  | `Machine` → Hydraulic Machine → `Machine` → Turbine → `Machine` → Kaplan Turbine | A low-head, high-flow propeller machine with adjustable blades. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` | Grouping: the quantities that describe the machine. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → Head | The energy per unit weight the machine adds or removes. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → Discharge | The volume flow the machine passes at a stated head and speed. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → Efficiency | The ratio of hydraulic power to shaft power, or the reverse, at the operating point. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → Specific Speed | The dimensionless shape parameter that fixes which family suits a head–flow duty. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → NPSH | Net positive suction head: the margin above the vapour pressure before cavitation. |
  | `Machine` → Hydraulic Machine → `Technical Parameter` → Affinity Laws | The scaling of head, discharge and power with speed and impeller diameter. |
  | `Machine` → Hydraulic Machine → `Technical Requirement` | Grouping: the requirements that bound the machine. |
  | `Machine` → Hydraulic Machine → `Technical Requirement` → Cavitation Avoidance | The local pressure must stay above the vapour pressure across the operating range. |
  | `Machine` → Hydraulic Machine → `Technical Requirement` → Pressure Rating | The casing, seals and ports must hold the rated pressure with a stated margin. |
  | `Machine` → Hydraulic Machine → `Technical Requirement` → Efficiency At Duty | The machine must meet the specified efficiency at the design point, not only at its best point. |
  | `Machine` → Hydraulic Machine → `Technical Requirement` → Runaway And Transient Resistance | The machine must survive loss of load, surge and the resulting overspeed. |
  | `Machine` → Hydraulic Machine → `Technical Standard` | Grouping: the standards the machine is tested against. |
  | `Machine` → Hydraulic Machine → `Technical Standard` → Pump Performance Test Standard | ISO 9906: the acceptance rules for rotodynamic pump performance. |
  | `Machine` → Hydraulic Machine → `Technical Standard` → Turbine Acceptance Standard | IEC 60193: the model and prototype acceptance rules for hydraulic turbines. |
  | `Machine` → Hydraulic Machine → `Technical Practice` | Grouping: the organized practices that operate the machine. |
  | `Machine` → Hydraulic Machine → `Technical Practice` → Performance Test | Measuring head, discharge, power and efficiency across the operating range. |
  | `Machine` → Hydraulic Machine → `Technical Practice` → Condition Monitoring | Vibration, temperature, pressure and efficiency tracking to detect wear and cavitation. |
  | `Machine` → Hydraulic Machine → `Technical Practice` → Overhaul And Alignment | Dismantling, inspecting, re-aligning and re-commissioning the rotating train. |

  The governing relation — the Euler turbomachinery equation, the energy transfer from the blade to the fluid — is stated in the component descriptions rather than carried as a row, because it is a principle of the machine, not a part of it.
END
---

# Hydraulic Machine

> A **hydraulic machine** is a machine that transfers energy between a liquid and a mechanical shaft or actuator. A **pump** adds hydraulic energy to the liquid; a **turbine** or **hydraulic motor** extracts it; a **cylinder** converts pressure into linear force. The working fluid is the energy carrier, and the machine's design problem is the shape that makes the exchange efficient across the operating range.

> It is not a **hydraulic structure**: a dam, gate or spillway bounds or controls the flow, but it does not exchange shaft work with it. It is not a **pipe**: the pipe conveys, the machine converts. The machine is the element that turns head and discharge into power, or power into head and discharge — the point where the hydraulic domain meets the rotating or actuating machine.

## Formulation

(TBD)

## See also

- [Hydraulic Technical Domain](/view.html?p=notes/technica/general/hydraulic-technical-domain.md) — the domain whose `Hydraulic Machinery Set` this note belongs to
- [Hydraulics](/view.html?p=notes/miscellanea/discipline/engineering/hydraulics.md) — the discipline that predicts the machine's behaviour
- [Turbine](/view.html?p=notes/technica/fisicatecnica/mechanical/turbine.md) — the turbine reading of the same machine family
- [Thermodynamic System](/view.html?p=notes/technica/fisicatecnica/mechanical/thermodynamic-system.md) — the machine schema this note follows
- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) — the schema this note follows

## References

- [Hydraulic machinery — Wikipedia](https://en.wikipedia.org/wiki/Hydraulic_machinery)
- [Pump — Wikipedia](https://en.wikipedia.org/wiki/Pump) · [Water turbine — Wikipedia](https://en.wikipedia.org/wiki/Water_turbine)
- Fox, R. W., & McDonald, A. T. (1998). *Introduction to Fluid Mechanics* (5th ed.). Wiley.
- White, F. M. (2016). *Fluid Mechanics* (8th ed.). McGraw-Hill.
- International Organization for Standardization. (2018). *ISO 9906: Rotodynamic pumps — Hydraulic performance acceptance tests*.
- International Electrotechnical Commission. (1999). *IEC 60193: Hydraulic turbines, storage pumps and pump-turbines — Model acceptance tests*.
