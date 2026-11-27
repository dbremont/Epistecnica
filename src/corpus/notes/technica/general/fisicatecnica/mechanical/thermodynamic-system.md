---
tags: [note, production, thermodynamics, mechanical, energy]
qa:
 - A refrigerator and a heat pump are the same machine with different intentions. Does the intention belong in the type, or in the service the plant is asked to deliver?
 - The system boundary is drawn by the analyst, not by the metal. What does it mean that the efficiency of the machine changes when the boundary is redrawn around the furnace instead of around the turbine?
 - A heat engine cannot exceed the Carnot bound, but no real engine comes close. Is the bound a law about machines or a law about the idealisation the machine is measured against?
---

# Thermodynamic System

> A **thermodynamic system** is a machine read as an energy converter: a bounded arrangement of components and a working fluid through which heat crosses from a source at one temperature, work leaves or enters at the shaft, and heat is rejected to a sink at another temperature. Every heat engine, refrigerator and heat pump is an instance of the same schema — a hot side, a cold side, a fluid, and a shaft.

> The boundary is the design decision. What is put inside it (the fluid, the turbine, the boiler) and what is left outside (the furnace, the river, the room) decides which efficiency the machine can claim and which losses belong to whom. Thermodynamics supplies the accounting rule; the engineer supplies the boundary.

## Formulation

### What technical element type does this technical instance belong to?

**Thermodynamic System belongs to the `Machine` technical element type — a converter that acts on a fluid and delivers work or moves heat.**

It is not `Production Equipment`: equipment conveys, holds or positions material without transforming it, whereas this machine changes the thermodynamic state of its working fluid and delivers the change as shaft work or as a heat flow. It is not a `Constitutive Technical Object` in this reading — a condenser or a feed pump *is* one, and is decomposed below as a part of the machine.

Readable secondarily, kept as prose: as a `Constitutive Technical Object` when the machine sits inside a larger plant (the turbine of a combined cycle), and as an energy-good producer when the delivered output is the heat or the cold rather than the work — a district-heating heat pump or an industrial refrigerator is then producing the good it sells, and the machine reading is the internal one. The `Machine` root is the primary type; the other two are readings, not second roots.

### What is this technical instance?

> A steam power plant: boiler, turbine, condenser, feed pump, and a generator on the shaft. A car engine: cylinder, piston, connecting rod, crankshaft, and the same four events in a different order. A refrigerator: compressor, condenser, expansion valve, evaporator, and a cabinet. A jet engine: intake, compressor, combustor, turbine, nozzle. Four machines, one schema — a working fluid, a hot side, a cold side, and a shaft — and four different ways of paying for the shaft.

### What is the recursive instance decomposition of this technical instance?

> Boundary: one converter instance — its boundary and ports, the components inside the boundary, the machine kinds by the direction of energy flow, and the cycles they execute. The plant it serves and the fuel chain it draws on are decomposed in their own notes.
>
> Stopping rule: a row is terminal when it names a concrete component, port, machine kind or named cycle.
>
> Identity: every Instance Tree Path is unique and complete from the root; grouping segments are backticked type names, instances are plain Title Case.
>
> Verbs: the boiler *adds* heat at the high temperature; the turbine *extracts* work from the fluid; the condenser *rejects* heat at the low temperature; the pump *returns* the fluid to the boiler; the cycle *fixes* the order in which those four happen.

| Instance Tree Path | Description |
| --- | --- |
| `Machine` → Thermodynamic System | The converter taken as one instance: boundary, working fluid, hot and cold reservoirs, and the shaft through which work crosses. |
| `Machine` → Thermodynamic System → `Technical Interface` | Grouping: the ports where the system meets its surroundings. |
| `Machine` → Thermodynamic System → `Technical Interface` → System Boundary | The wall that separates inside from outside: adiabatic where no heat may cross, diathermal where it must. |
| `Machine` → Thermodynamic System → `Technical Interface` → Heat Exchanger | The surface through which heat enters from the source or leaves to the sink, at a stated temperature difference. |
| `Machine` → Thermodynamic System → `Technical Interface` → Shaft Coupling | The work port: the rotating shaft that carries the net work out of an engine or into a compressor. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` | Grouping: the components inside the boundary. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Working Fluid | Steam, combustion gas, air, water, ammonia or a refrigerant: the substance whose state changes carry the energy. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Boiler or Combustor | Where heat is added at the high temperature — by burning fuel, by a reactor, or by a hotter stream. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Turbine or Expander | Where the fluid expands and its enthalpy becomes shaft work. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Compressor or Pump | Where work is spent to raise the pressure of a gas or a liquid. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Condenser or Evaporator | Where heat is rejected to the sink or absorbed from the cold space, at the low temperature. |
| `Machine` → Thermodynamic System → `Constitutive Technical Object` → Expansion Valve | Where the pressure is dropped without extracting work: the irreversible step every vapour-compression machine carries. |
| `Machine` → Thermodynamic System → `Machine` | Grouping: the machine kinds, distinguished by the direction of the net energy flow. |
| `Machine` → Thermodynamic System → `Machine` → Heat Engine | Net work out: heat from the hot side, work at the shaft, the remainder rejected to the cold side. |
| `Machine` → Thermodynamic System → `Machine` → Refrigerator | Net work in: heat taken from the cold side and rejected to the hot side, so that the cold space stays cold. |
| `Machine` → Thermodynamic System → `Machine` → Heat Pump | Net work in, the same cycle as the refrigerator, read the other way: the heat delivered to the hot side is the product. |
| `Machine` → Thermodynamic System → `Machine` → Heat Engine → `Machine` → Steam Turbine Plant | The Rankine machine: boiler, turbine, condenser, feed pump; the utility-scale converter. |
| `Machine` → Thermodynamic System → `Machine` → Heat Engine → `Machine` → Reciprocating Steam Engine | The piston machine that made the first industrial revolution: same cycle, intermittent work. |
| `Machine` → Thermodynamic System → `Machine` → Heat Engine → `Machine` → Gas Turbine | The Brayton machine: compressor, combustor, turbine on one shaft; the aircraft and peaking-power converter. |
| `Machine` → Thermodynamic System → `Machine` → Heat Engine → `Machine` → Jet Engine | The gas turbine with the work spent on the nozzle instead of the shaft: thrust rather than torque. |
| `Machine` → Thermodynamic System → `Operative Technique` | Grouping: the cycle the machine executes — the order in which heat, work and rejection happen. |
| `Machine` → Thermodynamic System → `Operative Technique` → Carnot Cycle | The reversible sequence between two temperatures: the bound every real machine is measured against and none reaches. |
| `Machine` → Thermodynamic System → `Operative Technique` → Rankine Cycle | The steam cycle: two isobars, an expansion, a condensation, and the pump work that closes it. |
| `Machine` → Thermodynamic System → `Operative Technique` → Brayton Cycle | The gas cycle: compression, heat addition at pressure, expansion, rejection to atmosphere. |
| `Machine` → Thermodynamic System → `Operative Technique` → Otto Cycle | The spark-ignition cycle: constant-volume heat addition, the petrol engine's idealisation. |
| `Machine` → Thermodynamic System → `Operative Technique` → Diesel Cycle | The compression-ignition cycle: heat added at constant pressure, higher compression and higher efficiency. |
| `Machine` → Thermodynamic System → `Operative Technique` → Vapour-Compression Cycle | The refrigeration and heat-pump cycle: evaporator, compressor, condenser, expansion valve. |

The measured quantities — thermal efficiency, coefficient of performance, the Carnot bound they are compared to, the pinch point of the heat exchanger — are given in the component descriptions rather than carried as rows, because they are properties of a chosen boundary and not parts of the machine.

## The epistemic reading

> Thermodynamics is one inquiry carried at different scales, and the branches are divisions of its segment rather than separate disciplines. Each is a secondary reading of this note; each has its own literature.

- **Classical thermodynamics** works at the boundary: the four laws, the state variables, the potentials, and the cycle as an accounting identity. It is the reading this note is written in.
- **Chemical thermodynamics and physical chemistry** push the same accounting into reaction and phase equilibrium, where the potential that decides the direction is the chemical potential and the machine's question becomes which products a mixture will settle into.
- **Statistical mechanics** derives the laws from the microstate — the bridge from the machine to the molecules, and the note that explains why entropy is a count.
- **Non-equilibrium thermodynamics** treats the machine as a system held away from equilibrium: gradients drive fluxes, and entropy production is the rate at which the conversion is irreversible.
- **Quantum thermodynamics** takes the machine to the scale where the working medium is a few quantum states, and asks what work and heat mean when the reservoir is small.
- **Information-theoretic thermodynamics** identifies the entropy of the machine with the entropy of the description: Landauer's bound, Maxwell's demon, and the cost of erasing a bit.

## References

- [Heat Engine](/view.html?p=notes/technica/general/fisicatecnica/mechanical/heat-engine.md) — the engine reading of this system
- [Steam Engine](/view.html?p=notes/technica/general/fisicatecnica/mechanical/steam-engine.md) · [Turbine](/view.html?p=notes/technica/general/fisicatecnica/mechanical/turbine.md) · [Thermomechanical Jet Engine System](/view.html?p=notes/technica/general/fisicatecnica/mechanical/thermomechanical-jet-engine-system.md) — the machine instances
- [Statistical Mechanics](/view.html?p=notes/epistemica/singular/statistical-mechanics.md) — the microscopic derivation of the laws
- [Entropy](/view.html?p=notes/nature/property/entropy.md) — the state function that fixes the arrow
- [Shannon Entropy](/view.html?p=notes/epistemica/observational/information/shannon-entropy.md) · [Principle of Maximum Entropy](/view.html?p=notes/epistemica/observational/probability/principle-of-maximum-entropy.md) — the information-theoretic reading
- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) — the technica schema this note follows
- [Thermodynamic system](https://en.wikipedia.org/wiki/Thermodynamic_system) · [Heat engine](https://en.wikipedia.org/wiki/Heat_engine)
- Moran, M. J., & Shapiro, H. N. *Fundamentals of Engineering Thermodynamics*. Wiley.
- Callen, H. B. *Thermodynamics and an Introduction to Thermostatistics* (2nd ed.). Wiley.
