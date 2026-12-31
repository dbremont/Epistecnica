---
tags: [note, propulsion, aerospace, marine, technical-domain]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **The Propulsion Technical Domain belongs to the `Technical Domain` technical element type — the aggregate of technical elements organised around one technical field, which here is the conversion of stored energy into directed momentum or thrust.**

  The field's operative model — its entities, structures, processes, states and constraints — is a separate `Technical Domain Reality Model`, not the domain itself. The domain is the aggregate: its member sets are the propulsion technique families, and each concrete engine or propulsor is a `Production Technical System` inside its family.

  Readable secondarily as a `Technical Element Set` — the same members read as a coherent ensemble — and as a `Technical Practice` when the work of designing, testing and operating propulsion is what is meant. Neither reading is a second root here: the domain is the aggregate, and the systems and practices take their own notes.

  **What is in.** Chemical rocket propulsion (solid, liquid, hybrid), air-breathing propulsion (turbojet, turbofan, turboprop, ramjet, scramjet), electric propulsion (electrothermal, electrostatic, electromagnetic), nuclear propulsion (thermal and nuclear-electric), marine propulsors (propeller, waterjet, pod), and ground traction and launch techniques (wheels, tracks, electromagnetic launch). The shared constraints — specific impulse, thrust-to-weight, propellant handling, thermal management, emissions and noise — are in as bounds on all of them.

  **What is out.** Energy storage and supply (batteries, propellants as materials, reactor fuel) which belong to the energy and materials domains; the vehicle or structure the propulsor drives (airframe, hull, chassis), which belongs to its own system; the mission and the vehicle-level system, which belong to the application domain; and the firms and markets, which belong to the social and production spaces.

  ### What is this technical instance?

  > A field of technique: the propulsion families and the systems that realise them, from a solid rocket motor and a turbofan to an ion thruster and a marine propeller, together with the test stands, standards, propellant-handling rules and performance measures through which they are selected and qualified. The domain is what a propulsion engineer enters; a given engine is what that engineer builds.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one propulsion domain, decomposed at middle depth — the technique families as member sets, the systems that realise each family, the constraints that bound all of them, and the evolution of the field. Concrete engines are exemplars inside their family, not separate roots.
  >
  > Stopping rule: a row is terminal when it names a propulsion family, a named system class, a constraint, or an evolution stage.
  >
  > Identity: Instance Tree Path is the stable identifier of each row; every path is unique.
  >
  > Verbs: a family *aggregates* the systems; a system *realises* the family; the constraints *bound* the domain; the evolution *changes* it.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Domain` → Propulsion Technical Domain | The field that converts stored energy into directed momentum: families, systems, constraints and evolution. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` | Grouping: the technique families aggregated by the domain. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Chemical Rocket Propulsion Set | Solid, liquid and hybrid rockets: combustion of propellant in a chamber, expansion through a nozzle, and the impulse delivered to the vehicle. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Air-Breathing Propulsion Set | Turbojet, turbofan, turboprop, ramjet and scramjet: atmospheric oxygen burned with fuel, with the compressor, combustor and turbine (or the ram compression alone) producing the jet. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Electric Propulsion Set | Electrothermal, electrostatic (ion, Hall) and electromagnetic thrusters: electrical energy accelerates a propellant to high exhaust velocity at low thrust. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Nuclear Propulsion Set | Nuclear thermal and nuclear-electric propulsion: a reactor supplies heat or electricity to the propellant, trading high impulse for mass and shielding. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Marine Propulsor Set | Propeller, waterjet, pod and sail: the propulsor that converts shaft power or wind into thrust in water. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Ground Traction And Launch Set | Wheels, tracks, linear motors and electromagnetic launch: traction and acceleration along a surface or guideway. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Chemical Rocket Propulsion Set → `Production Technical System` | Grouping: the systems that realise chemical rocket propulsion. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Chemical Rocket Propulsion Set → `Production Technical System` → Solid Rocket Motor | Propellant and oxidiser cast as one grain; simple, storable, and throttle-limited. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Chemical Rocket Propulsion Set → `Production Technical System` → Liquid Rocket Engine | Separate propellant and oxidiser fed to a thrust chamber by pressure or turbopumps; throttleable and restartable. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Air-Breathing Propulsion Set → `Production Technical System` | Grouping: the systems that realise air-breathing propulsion. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Air-Breathing Propulsion Set → `Production Technical System` → Turbofan Engine | Fan, compressor, combustor and turbine with a bypass stream: the workhorse of civil aviation. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Air-Breathing Propulsion Set → `Production Technical System` → Ramjet | Compression by the vehicle's own speed; no rotating machinery, and no static thrust. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Electric Propulsion Set → `Production Technical System` | Grouping: the systems that realise electric propulsion. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Electric Propulsion Set → `Production Technical System` → Ion Thruster | Electrostatic acceleration of ions; high specific impulse, low thrust, long life. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Marine Propulsor Set → `Production Technical System` | Grouping: the systems that realise marine propulsion. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Element Set` → Marine Propulsor Set → `Production Technical System` → Marine Propeller | Rotating blades convert shaft power into thrust; the default marine propulsor. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` | Grouping: the bounds that apply across the families and decide selection. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` → Specific Impulse | Impulse delivered per unit of propellant consumed — the efficiency measure that separates chemical, electric and nuclear families. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` → Thrust-To-Weight Ratio | Thrust per unit of propulsion-system mass — the bound that decides whether a family can lift itself and a vehicle. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` → Propellant Handling | Storage, feed, toxicity, cryogenics and combustion stability — the ground-side condition on every propellant choice. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` → Thermal Limit | Chamber, nozzle, turbine and thruster-material temperature limits, and the cooling that answers them. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Constraint` → Emissions And Noise | Exhaust chemistry, particulates and acoustic signature — the environmental bound on air-breathing and rocket operation. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Evolution` | Grouping: how the field changed. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Evolution` → Chemical To Exotic | Gunpowder and steam → liquid rockets and jet engines → electric and nuclear propulsion → reusable launch and hybrid-electric architectures. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Evaluation` | Grouping: how a propulsion system is judged. |
  | `Technical Domain` → Propulsion Technical Domain → `Technical Evaluation` → Sea-Level Static Test | Firing a complete system on a test stand to measure thrust, specific impulse, stability and endurance before flight or installation. |
END
---

# Propulsion Technical Domain

> The **Propulsion Technical Domain** is the locus of technique that turns stored energy into directed momentum: the propulsors and power-conversion trains that produce thrust, torque or impulse, and the techniques, standards, constraints and institutions organised around them. It is the field a propulsion practice works in — rocket engines, air-breathing engines, electric thrusters, nuclear propulsion, marine propulsors and ground traction — not one of the systems inside it.

> Its boundary is the conversion, not the supply. Energy storage — propellant, batteries, reactor fuel — belongs to its own domains; the vehicle structure, the airframe or hull and the mission system belong to theirs. What is in is the propulsor and the train that converts the stored energy into useful momentum, together with the rules that bound it: specific impulse, thrust-to-weight, propellant handling, thermal limits, emissions and noise.

> It is not the **propulsion industry**. The firms, programmes and markets are social and production elements that own and operate the technical elements. It is also not **Aerospace** in general: aerospace is an application field that carries propulsion as one member beside airframes, avionics, structures and life support, while this domain cuts across aerospace, marine and ground applications. Worked per [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md).

## Formulation

(TBD)

## Domains That Carry Propulsion

> The same field is a member of several application domains, and it is not owned by any one of them.

| Application domain | How propulsion enters it | Example system |
| --- | --- | --- |
| Aerospace | One member of the airframe and spacecraft field, beside structures, avionics and life support | Turbofan, liquid rocket engine |
| Marine | One member of the vessel field, beside hull, structures and power generation | Propeller, waterjet |
| Ground transport | One member of the vehicle field, beside chassis, energy storage and control | Traction motor, linear launch |

## References

- [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md) — the schema, the type vocabulary, and the decomposition contract
- [Propulsion — Wikipedia](https://en.wikipedia.org/wiki/Propulsion)
- [Spacecraft propulsion — Wikipedia](https://en.wikipedia.org/wiki/Spacecraft_propulsion)
- [Jet engine — Wikipedia](https://en.wikipedia.org/wiki/Jet_engine)
- [Electric propulsion — Wikipedia](https://en.wikipedia.org/wiki/Electrically_powered_spacecraft_propulsion)
- [Marine propulsion — Wikipedia](https://en.wikipedia.org/wiki/Marine_propulsion)
- [Nuclear propulsion — Wikipedia](https://en.wikipedia.org/wiki/Nuclear_propulsion)
- Sutton, George P., and Oscar Biblarz. *Rocket Propulsion Elements*. Wiley.
- [Technica Atlas](/corpus/notes/technica/atlas.html) — the forest this decomposition feeds
