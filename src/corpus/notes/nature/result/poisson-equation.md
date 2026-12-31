---
tags: [note, nature, epistemica, construction]
qa:
 - Is the Poisson equation one law with six readings, or six laws sharing a notation? What is the criterion that decides?
 - The equation defines its field from its source. Does that make it a law of nature, or a definition that becomes a law only when the source is independently accessible?
 - Gravity and electrostatics differ in sign and constant, not in form. Which of the two is the equation "about"?
 - Does the equation transfer because the fields are alike, or because the form is empty enough to be refilled?
 - Screening adds a length scale to a scale-free equation. Is the screened equation a correction to this one, or a different model?
 - What does the boundary condition carry that the equation does not — and is the equation still the same element when the boundary data change?
decomposition: BEGIN
  ### What is this epistemic instance?

  **The Poisson equation**, in its general form

  \[
  \nabla^{2}u(\mathbf{x}) = f(\mathbf{x}),
  \qquad \mathbf{x}\in\Omega\subset\mathbb{R}^{n},
  \]

  with the field $u$ fixed on $\partial\Omega$ (Dirichlet), or its normal derivative fixed there (Neumann), and its two canonical physical readings

  \[
  \nabla^{2}\varphi = -\frac{\rho}{\varepsilon_{0}}
  \qquad\text{(electrostatics)},\qquad
  \nabla^{2}\Phi = 4\pi G\rho
  \qquad\text{(Newtonian gravity)}.
  \]

  What is **in**: the elliptic operator and its principal symbol; the field as unknown; the source density as inhomogeneity; the coupling constant, which is a convention as much as a constant; the boundary data that select one solution; the fundamental solution and the Green's function built from it; superposition, which follows from linearity; the uniqueness theory; and the screened extension that adds a length scale and turns the equation into the Debye–Hückel and Yukawa form.

  What is **out**: the phenomena the six readings describe — the electrostatic field, the gravitational field, the temperature distribution, the seepage, the twisted bar, the vorticity field — each of which is a segment of reality or a natural element typed elsewhere; the **Laplace equation** $\nabla^{2}u = 0$, which is the homogeneous case and a separate construction rather than a part of this one; the operators as mathematical objects; and the numerical solvers, which are techniques.

  ### What epistemic element type does this epistemic instance belong to?

  **`Epistemic Construction`**, kind **`Model`** — a construction enabling prediction or explanation of a segment. It is a *result*: a law of the field obtained from Gauss's law plus the definition of the potential, not an observation and not the theory that carries the constructs. It is **not** a `Theory`: the field and the potential are supplied by the theory that owns them (electrostatics, Newtonian gravitation), and the equation states only how the field is sourced. It is **not** a `Description`: it asserts the field at every point of a region, including where nothing has been measured.

  Its standing is `Validated` inside the static, linear, continuum regime — where the field is measured to obey it — and it is silent outside it: no retardation, no radiation, no nonlinear medium, no quantum source.

  ### Is the type of this `epistemic element instance` ambiguous?

  **Yes, in three ways, and the third is the reason this note exists.**

  First, the name covers the general form and its homogeneous twin. $\nabla^{2}u = f$ and $\nabla^{2}u = 0$ are different models: the first is sourced, the second is not, and the second's solution set is a harmonic-function theory rather than a Green's-function theory. The Laplace equation is cited, not merged.

  Second, the six readings are not variants of one physics. Electrostatic and gravitational potentials differ in the sign of the source term and in the constant; thermal conduction has a conductivity inside the divergence; Darcy's law has a permeability; the stream function is a mathematical device rather than a potential. The readings are *instances of one form*, and they are separate models because their sources, coefficients and boundary conditions are different.

  Third, and decisively: **the equation's content is a form, and the form does not say which field it is about.** That is not an ambiguity to be resolved but the equation's epistemic character, and it is why the note must be filed once, at the form, with the readings as its instances. Filing it inside electrostatics would make gravitation look like an analogy; filing it inside gravitation would make electrostatics look like one. Both are wrong: the same derivation produces both.

  The attribution needs the same care as Boltzmann's. **Poisson** (1813) wrote the equation for gravitational attraction; **Green** (1828) supplied the function that solves it; **Debye and Hückel** (1923) added screening for electrolytes, and **Yukawa** (1935) the same form for the nuclear potential. The note attributes the equation to Poisson and the readings to their fields.

  ### What is the recursive instance decomposition of this epistemic instance?

  > Boundary: one model, decomposed to the parts it is assembled from, the concepts it turns on, the segments it represents, the standards that license it, the checks that test it, the constraints that bound it and the notation it is written in — not to the six fields' own structure, which is typed where those segments live.
  >
  > Identity: every Instance Tree Path is a valid prefix of the tree, each non-root row extends an existing path by exactly one labelled link, grouping types are `` `code` ``, instances are Title Case, and no type terminates a branch.

  | Instance Tree Path | Description |
  | --- | --- |
  | `Epistemic Element` `(→ Kind)` `Epistemic Construction` `(→ Kind)` `Model` `(→ Instance)` Poisson Equation | The elliptic law: the Laplacian of a potential equals the density that sources it, up to a coupling constant. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` | Grouping: the constituent models the law is assembled from. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Laplacian Operator | $\nabla^{2} = \partial_{i}\partial_{i}$: the trace of the Hessian, positive-definite in its principal part. It is what makes the equation elliptic, and it is the same operator in every reading. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Source Density | $f$, or $\rho$: the inhomogeneity. In electrostatics it is charge density, in gravity mass density, in conduction the volumetric heating rate. It is the element that is re-bound when the equation changes field. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Potential Field | $u$: the unknown. A scalar in every reading except the vector case, and the reason the equation can be solved before the field has been measured anywhere. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Coupling Constant | $\varepsilon_{0}^{-1}$ or $4\pi G$: what converts a density into a potential. It is convention in the sense that the unit system moves it, and physics in the sense that its measured value fixes the strength of the field. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Boundary Data | The values of $u$ or $\partial_{n}u$ on $\partial\Omega$. Without them the solution set is a family, and no prediction follows — which is why the elliptic case is never stated without them. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Fundamental Solution | $G(\mathbf{x},\mathbf{y}) = -1/(4\pi\lvert\mathbf{x}-\mathbf{y}\rvert)$ in three dimensions: the field of a unit point source. Every solution is its integral against the source, by linearity. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Green's Function | The fundamental solution adjusted to the boundary: the response of the bounded region to a point source, and the object that turns the equation into an integral equation. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Superposition Integral | $u = \int G f$: the solution as a weighted sum over sources. It is a consequence of linearity, not an added principle. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Model` `(→ Instance)` Screened Extension | $\nabla^{2}u - \kappa^{2}u = f$: the equation with a mass term, whose Green's function decays as $e^{-\kappa r}/r$. The Debye–Hückel and Yukawa form, and the one place the form acquires a length scale. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Concept` | Grouping: the discriminators the law turns on. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Concept` `(→ Instance)` Ellipticity | No real characteristic surfaces: a change in the source is felt everywhere at once. It is the mathematical content of "static", and the reason boundary data determine the interior. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Concept` `(→ Instance)` Linearity | Superposition and uniqueness of the difference of two solutions. Linearity is what lets the six readings share one solution theory. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Concept` `(→ Instance)` Mean-Value Property | Harmonic functions equal their spherical averages; the sourced case deviates by the integral of the source. The property that makes the equation a statement about local balance rather than about propagation. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Part)` `Concept` `(→ Instance)` Debye Length | $\kappa^{-1}$: the distance over which a source is screened by the surrounding medium. The scale that separates the bare from the screened reading. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Represents)` `Segment of Reality` | Grouping: the readings, one per field, all of the same form. |
  | `Segment of Reality` `(→ Instance)` Electrostatic Field | $\nabla^{2}\varphi = -\rho/\varepsilon_{0}$: the potential of a static charge distribution, derived from Gauss's law and $\mathbf{E} = -\nabla\varphi$. |
  | `Segment of Reality` `(→ Instance)` Newtonian Gravitational Field | $\nabla^{2}\Phi = 4\pi G\rho$: the potential whose gradient is the gravitational acceleration. Poisson's own reading, and the one the equation was written for. |
  | `Segment of Reality` `(→ Instance)` Steady Thermal Field | $\nabla\cdot(k\nabla T) = -q$: the temperature of a conducting body with volumetric heating, in the steady state and with constant conductivity. |
  | `Segment of Reality` `(→ Instance)` Seepage Flow | $\nabla\cdot(K\nabla h) = 0$: the hydraulic head in a porous medium at steady state, with permeability $K$ inside the divergence. |
  | `Segment of Reality` `(→ Instance)` Torsion of a Bar | $\nabla^{2}\varphi = -2G\theta$: the Saint-Venant torsion function, whose derivatives give the shear stresses of a twisted prismatic bar. |
  | `Segment of Reality` `(→ Instance)` Two-Dimensional Vorticity Field | $\nabla^{2}\psi = -\omega$: the stream function of an incompressible planar flow, whose Laplacian is the vorticity. A mathematical reading rather than a physical potential. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Governed By)` `Epistemic Standard` | Grouping: the conditions the law must satisfy to be stated at all. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Governed By)` `Epistemic Standard` `(→ Instance)` Static Regime | Sources and fields do not vary in time, or vary slowly enough that retardation is negligible. Remove it and the equation becomes the wave equation. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Governed By)` `Epistemic Standard` `(→ Instance)` Linear Medium | The response is proportional to the source, and the operator does not depend on the field. Remove it and superposition, uniqueness and the Green's function all go. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Governed By)` `Epistemic Standard` `(→ Instance)` Continuum Source | The density is defined at every point, so a point charge is an idealisation and the field is singular where it sits. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Governed By)` `Epistemic Standard` `(→ Instance)` Fixed Source | The source is given rather than evolved: the equation determines the field, not the density. Self-gravity and space-charge regimes violate it and require the source to be solved for jointly. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Evaluated By)` `Validation` | Grouping: the checks that discharge doubt about the law. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Evaluated By)` `Validation` `(→ Instance)` Electrostatic Measurement | Potentials and fields measured against the values computed from a known charge distribution — the sharpest test, because the geometry and the source are both controlled. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Evaluated By)` `Validation` `(→ Instance)` Gravitational Lensing and Rotation Curves | The weak-field limit of general relativity reduces to this equation, and the mass inferred from lensing agrees with the mass inferred from dynamics. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Evaluated By)` `Validation` `(→ Instance)` Conduction Experiment | Steady temperature profiles in a body with known heating agree with the solution — the reading in which the source is a heat rate rather than a charge. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Evaluated By)` `Validation` `(→ Instance)` Numerical Convergence | Finite-element and finite-difference solutions converging under refinement, and agreeing with the analytic Green's function where one exists. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` | Grouping: the limits the law carries inside itself. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` `(→ Instance)` No Retardation | Change propagates instantly. The equation is the $c\to\infty$ limit of the field equations, and it cannot describe radiation. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` `(→ Instance)` Point-Source Singularity | The fundamental solution diverges at the source, so the field of a point charge is defined only distributionally and the self-energy is infinite. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` `(→ Instance)` Nonlinear-Medium Breakdown | Where the coefficient depends on the field — saturation, temperature-dependent conductivity, nonlinear dielectric — the equation becomes quasilinear and the Green's-function theory no longer applies. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` `(→ Instance)` Source-Coupling Breakdown | When the source depends on the field the equation produces — self-gravitating systems, space charge, Debye screening at finite density — the linear reading is only a first iterate. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Epistemic Constraint` `(→ Instance)` Boundary Dependence | The interior is determined by the boundary, so the same source with different boundary data gives different fields. Uniqueness is a property of the pair, not of the equation. |
  | `Model` `(→ Instance)` Poisson Equation `(→ Has)` `Representational System` `(→ Instance)` Elliptic Partial-Differential Notation | $\nabla^{2}u = f$: a second-order elliptic equation in divergence or non-divergence form, with the source on the right and the field on the left — the notation that makes the six readings look like one statement, because it is one. |

  ### What is a critical conceptual evaluation of this epistemic instance?

  The concept under evaluation is **the Poisson equation**, precised as *the elliptic law whose Laplacian is fixed by a source density, with boundary data attached*. Its verdicts: conceptually identified against the six fields that read it and against the Laplace equation it degenerates to, defined precisely enough that each reading can be computed from a Green's function, internally consistent — superposition, uniqueness and the mean-value property are consequences of ellipticity rather than added — determinate only once a reading, a coefficient and boundary data are bound, representationally adequate to exactly the degree that the reading is specified, and adequate for its purpose in each field while being, on its own, a form with no physics in it. The gap is deliberate: **the equation cannot tell you which field it is about, and that is the property that made it the most reused equation in physics.**

  | Criterion | Verdict | Diagnostic |
  | --- | --- | --- |
  | Conceptual Identification | Strong | Separated from the six fields (each a segment or a natural element typed there), from the Laplace equation (the homogeneous case), from the operators as mathematical objects, and from the solvers. The name's other carriers — the [Poisson distribution](/view.html?p=notes/epistemica/inference/distribution/poisson-distribution.md), the Poisson process, Poisson regression — are not variants of this. |
  | Definitional Clarity | Strong | The operator, the source, the coupling constant, the boundary data, the fundamental solution and the screened extension are all stated. What is left to convention — the sign, and whether the constant sits inside the source — is named as convention rather than absorbed. |
  | Conceptual Determinacy | Conditional | Bound to one reading with data, the equation determines a unique field. Unbound, it determines nothing, and the same string denotes six different models. The determinacy is inherited from the interpretation, not from the form. |
  | Internal Consistency | Strong | Linearity gives superposition; ellipticity gives the maximum principle and uniqueness; the Green's function is the inverse of the operator and the superposition integral is its statement. Nothing in the six readings contradicts another, because they share all of it. |
  | Representational Adequacy | High per reading, empty as a form | Electrostatic and gravitational fields are predicted to measurement accuracy; conduction and seepage are predicted from material coefficients. The notation represents the constraint and none of the physics, so it neither misrepresents a field nor represents one. |
  | Purpose Adequacy | Adequate in every static linear reading, inadequate wherever the source evolves | For "what field does this source produce", it is the right model and no alternative improves on it. For "how does the field change and how does it radiate", it is the wrong equation, and the wave equation is not a correction to it. |
END
---

# Poisson Equation

> The **Poisson equation** is the elliptic law of a potential generated by a source: the Laplacian of the field equals — up to a coupling constant and a sign — the density that produces it. Written once as $\nabla^{2}u = f$, it is read as the electrostatic potential of a charge distribution, the Newtonian gravitational potential of a mass distribution, the steady temperature of a conducting body with internal heating, the hydraulic head of a seepage flow, the torsion function of a twisted bar, and the stream function of a two-dimensional vortex field. Read per [Philosophia Artium Epistemicarum et Operis](/view.html?p=notes/philosophia-artium-epistemicarum-et-operis.md).

> It is the corpus's cleanest case of an equation that was never about one field. **Poisson wrote it for gravitation** (1813), electrostatics adopted it as its own, and the other four readings arrived later, each without changing a symbol. What changes between readings is the interpretation of $u$, of $f$, and of the constant that couples them — never the form.

## Formulation

(TBD)

## References

- [Philosophia Conceptuum et Operis](/view.html?p=notes/philosophia-conceptuum-et-operis.md) — the evaluation criteria applied above
- [Philosophia Artium Epistemicarum et Operis](/view.html?p=notes/philosophia-artium-epistemicarum-et-operis.md)
- [Philosophia Naturalis et Operis](/view.html?p=notes/philosophia-naturalis-et-operis.md)
- [Poisson's equation — Wikipedia](https://en.wikipedia.org/wiki/Poisson%27s_equation)
- Poisson, S. D. (1813). Remarques sur une équation qui se présente dans la théorie des attractions des sphéroïdes. *Bulletin de la Société Philomathique de Paris*, 3, 388–392. — the equation, written for gravitation
- Green, G. (1828). *An essay on the application of mathematical analysis to the theories of electricity and magnetism*. Nottingham. — the function that solves it on a bounded region
- Jackson, J. D. (1999). *Classical electrodynamics* (3rd ed.). Wiley. — the electrostatic reading and its boundary-value theory
- Binney, J., & Tremaine, S. (2008). *Galactic dynamics* (2nd ed.). Princeton University Press. — the gravitational reading, and the potential of a mass distribution
- Evans, L. C. (2010). *Partial differential equations* (2nd ed.). American Mathematical Society. — ellipticity, the fundamental solution, and the maximum principle
- Debye, P., & Hückel, E. (1923). Zur Theorie der Elektrolyte. I. *Physikalische Zeitschrift*, 24, 185–206. — screening, and the length scale the form acquires
- [Equation](/view.html?p=notes/nature/result/equation.md) — the shelf master: why one form serves six fields
- [Boltzmann Equation](/view.html?p=notes/nature/result/boltzmann-equation.md) — the counter-case, where the closure rather than the form carries the physics
