---
tags: [note, hydraulics, water, technical-domain, technical-element-set]
decomposition: BEGIN
  ### What technical element type does this technical instance belong to?

  **The Hydraulic Technical Domain belongs to the `Technical Domain` technical element type — the aggregate of technical elements organised around one technical field, which here is the engineered control and use of water.**

  The field's operative model — its entities, structures, processes, states and constraints — is a separate `Technical Domain Reality Model`, not the domain itself.

  ```text
  Technical Domain
  └── Hydraulic Technical Domain (bounded field: water in an engineered system)
  ```

  It is a domain aggregate rather than a `Production Technical System` because it owns no single canal, plant or machine: the member sets own those, and what this scope adds is the family and its boundary. The `Technical Element Set` grouping below the root is admitted by the No-repetition exception, appears exactly once, and scopes the member sets that would otherwise hang untyped off the root.

  **What is in.** Open-channel and pressurised flow; hydraulic structures from intake to stilling basin; pumps, turbines, motors and cylinders; sediment transport and dredging; physical and numerical modelling; coastal and estuary hydraulics; groundwater hydraulics and dewatering.

  **What is out.** Hydrology and fluid mechanics as knowledge (epistemica); water treatment, wastewater and potable-water quality (environmental engineering); plumbing and building services; irrigation agronomy; hydropower economics and the electricity market, which are social and production.

  ### What is this technical instance?

  > A domain, not a single work: the open-channel set carries canals, rivers, culverts and spillways; the pressurised set carries pipes, networks and transients; the structures set holds dams, weirs, gates and intakes; the machinery set converts head and discharge into shaft work and back; the sediment set moves the bed; the modelling set connects all of them to a prototype; and the coastal and groundwater sets carry the boundaries where the domain meets the sea and the aquifer.

  **What the members share.** Every member is bounded by the same physical conditions: conservation of mass and energy, the free-surface or pressurised boundary, friction and local loss, the Froude and Reynolds regimes, and the structural load the water imposes. They differ in what they bound — a channel, a pipe, a gate, a runner, a bed, an aquifer — but they are one domain because no member can be designed without the others.

  **Lineage:** ancient canals and aqueducts → waterwheels and mine drainage → canal-era navigation and urban water supply → dam and hydropower engineering → the hydraulic laboratory and similarity laws → computational hydraulics → climate-adaptive and environmental-flow design.

  ### What is the recursive instance decomposition of this technical instance?

  > Boundary: one civil hydraulic domain, decomposed at middle depth — the root, its eight member sets, and the spine that states what the members share (evolution, purpose, reality model, requirements, standards, practices and lifecycle). No member is re-decomposed here: each has its own note or future note.
  >
  > Typing reads directly from the instance path. Every backticked type segment groups instances and terminates on none; every leaf resolves to a technical instance.
  >
  > Stopping rule: a row is terminal when it names a member set, an era, a purpose, a model, a requirement, a standard, a practice, or a lifecycle phase.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Technical Domain` → Hydraulic Technical Domain | The civil domain: open-channel and pressurised flow, structures, machinery, sediment, modelling, coastal and groundwater hydraulics. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` | Grouping: the eight member sets of the hydraulic domain. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Open-Channel Flow Set | Canals, rivers, culverts and spillways: free-surface flow, gradually and rapidly varied, with hydraulic jumps and control sections. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Pressurised Flow Set | Pipes, networks, penstocks and transients: closed-conduit flow, friction loss, surge and cavitation. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Hydraulic Structures Set | Dams, weirs, gates, intakes, spillways, stilling basins and flood defences: the works that store, release, divert and dissipate. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Hydraulic Machinery Set | Pumps, turbines, motors, cylinders and ram pumps: the machines that exchange energy with the flow. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Sediment Transport Set | Erosion, deposition, bed forms, dredging, reservoir siltation and the sediment balance of the system. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Hydraulic Modelling Set | Physical scale models, computational fluid dynamics, similarity laws, gauging and model calibration. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Coastal And Estuary Hydraulics Set | Tides, waves, salinity intrusion, outfalls, coastal defences and the sea boundary. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Element Set` → Groundwater Hydraulics Set | Wells, aquifers, seepage, dewatering and the porous-medium boundary. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` | Grouping: the technical evolution of the domain. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Ancient Waterworks Era | Canals, aqueducts, wells and drains built by craft rule before a theory of flow. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Waterwheel And Drainage Era | Waterwheels, pumps and mine drainage: the first industrial conversion of head into work. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Canal And Urban Water Era | Navigation canals, urban supply and sewerage: the network as the unit of design. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Dam And Hydropower Era | Large dams, spillways, penstocks and turbines: the high-head, high-power system. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Hydraulic Laboratory Era | Similarity laws, flumes and model basins: the prototype tested at scale. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Computational Era | Numerical solution of the shallow-water, pipe-network and Navier–Stokes equations. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Evolution` → Environmental And Climate Era | Environmental flows, sediment continuity, climate-adaptive operation and rehabilitation. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` | Grouping: the technical purpose of the domain. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Conveyance Purpose | Move water from where it is to where it is needed, at the required discharge and head. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Storage Purpose | Hold water in a reservoir, tank or aquifer for later release. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Control Purpose | Hold, release or divert water at a stated level and rate. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Energy Conversion Purpose | Convert head and discharge into shaft work, or shaft work into flow. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Drainage And Irrigation Purpose | Remove excess water or deliver water to the field. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Purpose` → Flood Protection Purpose | Keep the flood inside the channel, the defence or the detention volume. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` | Grouping: the models the domain works in. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` → Conservation Model | Continuity and energy: what enters, what leaves, what is stored and what is lost. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` → Free-Surface Flow Model | The shallow-water and Saint-Venant description: depth, slope, roughness and wave speed. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` → Pressurised Flow Model | The pipe-network description: head loss, demand, pump curve and surge. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` → Sediment Balance Model | The supply, transport and deposition of solids that set the bed and the reservoir life. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Domain Reality Model` → Similarity Model | Froude, Reynolds and Cauchy scaling: what a model can and cannot represent. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` | Grouping: the requirements that bound the domain. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` → Conveyance Capacity Requirement | The system must pass the design discharge without exceeding the permitted level or head loss. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` → Containment And Safety Requirement | The structure must hold the head, resist the load and fail safely. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` → Sediment Continuity Requirement | The system must not starve or choke the reaches and reservoirs it depends on. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` → Environmental Flow Requirement | The system must leave a stated flow regime for the river and its ecology. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Requirement` → Cavitation And Surge Requirement | The machine and the conduit must avoid damaging low-pressure and transient regimes. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Standard` | Grouping: the standards the domain is held to. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Standard` → Dam Safety Standard | The design, inspection and emergency rules that govern a dam. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Standard` → Flow Measurement Standard | The weir, flume and meter rules that make a discharge claim traceable. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Standard` → Machine Test Standard | The acceptance tests for pump and turbine performance. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Practice` | Grouping: the organized practices that operate the domain. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Practice` → Hydraulic Design Practice | Sizing, profiling and detailing the channel, pipe, structure or machine. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Practice` → Model Testing Practice | Building, scaling, running and interpreting the physical or numerical model. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Practice` → Operation And Maintenance Practice | Setting gates, operating pumps and turbines, clearing sediment and inspecting the works. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Lifecycle` | Grouping: the lifecycle of a hydraulic work. |
  | `Technical Domain` → Hydraulic Technical Domain → `Technical Lifecycle` → Project Lifecycle | Planning, design, construction, commissioning, operation, rehabilitation and decommissioning. |
END
---

# Hydraulic Technical Domain

> The **Hydraulic Technical Domain** is the civil technical field that stores, conveys, controls and converts water: open channels and pipes, hydraulic structures, pumps and turbines, sediment management, coastal and groundwater hydraulics, and the physical and numerical models through which the field is predicted. It is the technical field the discipline of [Hydraulics](/view.html?p=notes/miscellanea/discipline/engineering/hydraulics.md) makes measurable.

> It is not **hydrology**. Hydrology owns the water cycle, the rainfall–runoff relation and the statistical description of flows; this domain takes the flow as a boundary condition and asks what the engineered system does with it. It is not **water treatment** — that belongs to environmental engineering — and it is not **plumbing**, which belongs to building services. Worked per [Philosophia Artium Technicarum et Operis](/view.html?p=notes/philosophia-artium-technicarum-et-operis.md).

## Formulation

(TBD)

## See also

- [Hydraulics](/view.html?p=notes/miscellanea/discipline/engineering/hydraulics.md) — the discipline that measures and predicts the domain
- [Hydraulic Machine](/view.html?p=notes/technica/fisicatecnica/mechanical/hydraulic-machine.md) — the machine that exchanges energy with the flow
- [Turbine](/view.html?p=notes/technica/fisicatecnica/mechanical/turbine.md) — the energy-conversion machine
- [Logistics](/view.html?p=notes/technica/production/industry/logistic/logistics.md) — the conveyance reading of the same networks
- [Philosophia Artium Technicarum et Operis](https://raw.githubusercontent.com/csiglab/Naturgnosis/refs/heads/main/app/note/data/meta/philosophia-artium-technicarum-et-operis.md) — the schema this note follows

## References

- Chow, V. T. (1959). *Open-Channel Hydraulics*. McGraw-Hill.
- Henderson, F. M. (1966). *Open Channel Flow*. Macmillan.
- Streeter, V. L., & Wylie, E. B. (1979). *Fluid Mechanics* (7th ed.). McGraw-Hill.
- [Hydraulics — Wikipedia](https://en.wikipedia.org/wiki/Hydraulics)
- [Hydraulic engineering — Wikipedia](https://en.wikipedia.org/wiki/Hydraulic_engineering)
