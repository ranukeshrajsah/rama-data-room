---
id: sc-003
title: "Computational Fluid Dynamics"
domain: "Scientific Computing"
subdomain: "Fluid Dynamics"
abstract: "Computational fluid dynamics: the Navier-Stokes equations, discretization methods (FVM, FDM), turbulence modeling, mesh generation, and the simulation of fluid flow in engineering and scientific applications."
keywords: ["CFD", "Navier-Stokes", "fluid dynamics", "turbulence", "finite volume", "mesh generation", "OpenFOAM", "ANSYS Fluent"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Ferziger & Peric, 'Computational Methods for Fluid Dynamics' (2002)."
  - "OpenFOAM documentation."
  - "ANSYS Fluent theory guide."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-004", "sc-008", "sc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/03_cfd.md
document_type: document
last_reviewed: 2026-11-25
---

# Computational Fluid Dynamics

## 1. Governing Equations

CFD solves the Navier-Stokes equations for fluid flow:

### 1.1 Continuity Equation

```
∂ρ/∂t + ∇·(ρu) = 0
```

Conservation of mass.

### 1.2 Momentum Equations

```
∂(ρu)/∂t + ∇·(ρuu) = -∇p + ∇·τ + ρg
```

Conservation of momentum. τ is viscous stress tensor.

### 1.3 Energy Equation

```
∂(ρE)/∂t + ∇·(ρuE) = -∇·q + ∇·(u·τ) + S
```

Conservation of energy.

### 1.4 Constitutive Relations

- **Newtonian fluid**: τ = μ(∇u + ∇uᵀ) - (2/3)μ(∇·u)I.
- **Ideal gas**: p = ρRT.

## 2. Discretization Methods

### 2.1 Finite Volume Method (FVM)

Most common for CFD:

- **Control volumes**: Divide domain into cells.
- **Conservation form**: Integrate equations over control volumes.
- **Fluxes**: Compute fluxes at cell faces.

### 2.2 Finite Difference Method (FDM)

Approximate derivatives by differences on structured grids.

### 2.3 Finite Element Method (FEM)

Variational formulation with piecewise polynomial basis.

### 2.4 Spectral Methods

Global basis functions for high accuracy on simple geometries.

## 3. Turbulence Modeling

### 3.1 Direct Numerical Simulation (DNS)

Resolve all scales of turbulence. Computationally prohibitive for high Reynolds numbers.

### 3.2 Large Eddy Simulation (LES)

Resolve large scales, model small scales:

- **Subgrid-scale models**: Smagorinsky, dynamic models.
- **Wall modeling**: Wall-adapted LES.

### 3.3 Reynolds-Averaged Navier-Stokes (RANS)

Average equations, model all turbulence:

- **k-ε model**: Two-equation model.
- **k-ω model**: Two-equation model.
- **Spalart-Allmaras**: One-equation model.
- **Reynolds stress models**: Solve Reynolds stress transport.

## 4. Mesh Generation

### 4.1 Structured Meshes

- **Cartesian**: Simple, orthogonal.
- **Curvilinear**: Fitted to geometry.
- **O-grid, C-grid**: For airfoils, cylinders.

### 4.2 Unstructured Meshes

- **Tetrahedral**: 3D, flexible.
- **Prismatic**: Boundary layer.
- **Polyhedral**: Reduced cell count.

### 4.3 Mesh Quality

- **Aspect ratio**: Cell shape.
- **Skewness**: Cell distortion.
- **Orthogonality**: Face normal alignment.
- **Resolution**: Sufficient to capture features.

## 5. Solution Algorithms

### 5.1 Pressure-Velocity Coupling

- **SIMPLE**: Semi-implicit method for pressure-linked equations.
- **PISO**: Pressure-implicit with splitting of operators.
- **PIMPLE**: Combination of PISO and SIMPLE.
- **SIMPLEC**: Consistent variant.

### 5.2 Time Integration

- **Steady-state**: Iterate to convergence.
- **Transient**: Time-accurate integration.

## 6. Boundary Conditions

- **No-slip wall**: u = 0 at wall.
- **Inlet**: Prescribed velocity/pressure.
- **Outlet**: Prescribed pressure or extrapolation.
- **Symmetry**: Zero normal gradient.
- **Periodic**: Repeat boundary conditions.

## 7. Software

- **OpenFOAM**: Open-source, finite volume.
- **ANSYS Fluent**: Commercial, finite volume.
- **COMSOL**: Finite element.
- **STAR-CCM+**: Commercial, finite volume.
- **SU2**: Open-source, adjoint-based optimization.

## 8. Applications

- **Aerospace**: Airfoil design, engine simulation.
- **Automotive**: Aerodynamics, engine cooling.
- **Energy**: Turbine design, combustion.
- **Environmental**: Dispersion, pollution.
- **Biomedical**: Blood flow, drug delivery.

## 9. Challenges

- **Turbulence**: Modeling remains challenging.
- **Mesh generation**: Complex geometries require effort.
- **High Reynolds numbers**: Require fine meshes.
- **Multiphase flow**: Complex physics.
- **Validation**: Requires experimental data.

## 10. Summary

CFD solves the Navier-Stokes equations for fluid flow using discretization methods, turbulence models, and mesh generation. FVM is dominant for industrial applications, with turbulence models ranging from RANS to LES. Mesh quality and pressure-velocity coupling are critical for accuracy. Software like OpenFOAM and ANSYS Fluent enable CFD simulations for aerospace, automotive, energy, and biomedical applications. Challenges include turbulence modeling, mesh generation, and validation.

## 11. From Physics to Equations: Deriving the Governing System

### 11.1 Conservation laws

The Navier-Stokes equations are not postulated; they are the continuum limit of conservation laws applied to a fluid parcel. Consider a fixed control volume V with boundary S:

- **Mass**: the rate of change of mass inside V equals net mass flux through S. Since mass cannot be created, ∂ρ/∂t + ∇·(ρ**u**) = 0.
- **Momentum**: the rate of change of momentum equals sum of forces: pressure forces (−∇p per unit volume), viscous forces (∇·**τ**), and body forces (ρ**g**, electromagnetic, etc.).
- **Energy**: total energy E = internal + kinetic changes due to work done by pressure, viscous dissipation, heat conduction (−∇·**q**), and external sources.

The stress tensor for a Newtonian fluid is **τ** = μ(∇**u** + ∇**u**ᵀ) − (2/3)μ(∇·**u**)I: it is linear in the strain rate, symmetric, and vanishes for rigid-body motion. This constitutive assumption is what makes the equations closed — five equations (continuity + three momentum + energy) for five unknowns (ρ, u, v, w, p, plus temperature or internal energy).

### 11.2 Nondimensionalization and the Reynolds number

Scale lengths by L, velocities by U, time by L/U, pressure by ρU². The momentum equation becomes

```
∂u*/∂t* + (u*·∇*)u* = −∇*p* + (1/Re)∇*²u*
```

with a single dimensionless group:

```
Re = ρUL/μ = UL/ν
```

The Reynolds number measures the ratio of inertial to viscous forces. Re << 1 gives Stokes flow (creeping, time-reversible, no turbulence — microfluidics, aerosol dynamics); Re ~ 10³–10⁵ gives laminar boundary layers; Re > ~10⁵ typically triggers transition to turbulence in external flows. A second group, the Mach number Ma = U/a (a = speed of sound), determines compressibility effects: Ma < 0.3 is conventionally "incompressible" since density variations are O(Ma²).

The practical consequence: two geometrically similar flows at the same Re (and Ma, Pr, etc.) have identical dimensionless solutions — the basis of wind-tunnel testing and scale modeling.

## 12. Finite Volume Discretization: A Worked Derivation

### 12.1 Integral form

FVM starts from the integral conservation law. For a control volume CV with face S:

```
d/dt ∫_CV ρφ dV + ∮_S ρφ (u·n) dS = ∮_S Γ∇φ·n dS + ∫_CV S_φ dV
```

Discretize each term: approximate the volume integral by the cell value times volume, the convective flux by a face value times face area times velocity, the diffusive flux by a gradient times face area. The result for cell P with neighbor E:

```
(ρφ)_P^{n+1} V_P / Δt + Σ_faces F_face = Σ_faces D_face
```

### 12.2 Convective flux discretization

The face value φ_face must be interpolated from neighboring cell centers. Choices:

- **Central differencing**: φ_face = (φ_P + φ_E)/2 — second-order accurate but unconditionally unstable for advection-dominated flows (produces oscillations).
- **First-order upwind**: φ_face = φ_P if flow goes P→E — stable but diffusive, adding numerical viscosity O(Δx).
- **Higher-order upwind (QUICK, linear-upwind)**: blend upwind and central using deferred correction — second-order accurate while retaining stability.

In practice, most production codes use **linear-upwind or MUSCL-type schemes with flux limiters** (van Leer, Superbee) to capture shocks and sharp gradients without oscillation.

### 12.3 The pressure-velocity coupling problem

In incompressible flow, pressure appears only as a gradient and has no evolution equation of its own — it is determined implicitly by the continuity constraint. Discretely, if velocities are computed from momentum and then corrected to satisfy continuity, pressure acts as the Lagrange multiplier enforcing ∇·u = 0. SIMPLE-type algorithms exploit this:

1. Solve momentum equations with pressure from previous iteration → provisional u*.
2. Solve a pressure-correction equation derived by substituting velocity corrections into the continuity equation.
3. Correct pressure and velocities; iterate.

The pressure equation is a Poisson-like equation — explaining why pressure solvers dominate CFD runtime and why multigrid preconditioning is ubiquitous in pressure-velocity coupling.

## 13. Turbulence Modeling in Depth

### 13.1 The closure problem

Reynolds averaging decomposes each variable into mean and fluctuation: u = ū + u′. Averaging the Navier-Stokes equations produces equations for ū containing the unknown Reynolds stress tensor **R** = −ρ⟨u′u′⟩. The system is unclosed: six independent components of **R** require modeling. This is the fundamental obstacle in practical CFD.

### 13.2 RANS models

**Eddy-viscosity models** assume **R** = 2μ_t⟨∇ū⟩ − (2/3)ρkI, reducing the problem to computing a scalar turbulent viscosity μ_t. The k-ε model transports turbulent kinetic energy k and dissipation rate ε:

```
μ_t = C_μ ρ k²/ε
```

k-ε works well for free shear flows but fails near walls (ε → finite while k → 0 requires damping functions). The k-ω model (Wilcox) uses specific dissipation ω = ε/(β*k) and behaves better in adverse pressure gradients and near-wall regions; Menter's SST k-ω blends k-ω near walls with k-ε in the free stream and is the most widely used RANS model in industry.

**Reynolds Stress Models (RSM)** solve transport equations for each component of **R**, capturing anisotropy and streamline curvature effects that eddy-viscosity models miss — at roughly double the cost and greater numerical stiffness.

**Limitations**: all RANS models are calibrated on a relatively small set of canonical flows (flat-plate boundary layers, jets, mixing layers). They perform poorly for strong separation, swirl, buoyancy-dominated flows, and shock-boundary-layer interaction — precisely the regimes where CFD is most needed.

### 13.3 LES and hybrid approaches

LES resolves eddies larger than the filter width Δ and models only subgrid scales, which are more universal and less flow-dependent. Near walls, however, LES requires near-DNS resolution (y⁺ ~ 1), making wall-resolved LES expensive; **wall-modeled LES (WMLES)** instead uses RANS in the inner layer and LES outside. **Detached Eddy Simulation (DES)** and its successors (DDES, IDDES) blend RANS near walls with LES in separated regions — offering LES-quality resolution of large-scale separation at RANS-like cost, at the price of a gray zone where neither model is strictly valid.

## 14. Boundary Conditions and Domain Setup

Boundary conditions in CFD are subtle because they interact with the numerics:

- **No-slip wall**: u = 0 relative to the wall. The first cell center sits at distance y⁺ = y·u_τ/ν from the wall; y⁺ < 1 resolves the viscous sublayer (low-Re), 1 < y⁺ < 30 uses wall functions that analytically bridge to the log layer.
- **Inlet**: typically specified velocity profile plus turbulence quantities (k, ε or intensity + length scale). Poor inlet specification corrupts the entire downstream solution — a common source of "the simulation looks wrong" complaints.
- **Outlet**: pressure specified, velocity extrapolated. Zero-gradient velocity can reflect waves back upstream in compressible/transient flows; non-reflecting boundary conditions (characteristic-based) mitigate this.
- **Far-field**: freestream with characteristic boundary conditions for compressible external aerodynamics.
- **Symmetry/periodic**: reduce domain size; periodic requires the domain to contain an integer number of wavelengths of any imposed disturbance.

**Domain size matters**: boundaries artificially reflect or absorb disturbances; a domain too small contaminates the region of interest. Rule of thumb: extend boundaries several characteristic lengths beyond the region of interest.

## 15. Mesh Generation and Quality

### 15.1 Boundary layer meshing

Boundary layers carry steep gradients; resolving them requires cells with aspect ratios of 1000:1 or more, clustered geometrically from the wall (growth ratio ~1.1–1.2). The first cell height must satisfy the target y⁺: for y⁺ ≈ 1 with u_τ estimated from correlations, Δy₁ ≈ 5ν/u_τ — often microns for high-Re flows. Insufficient boundary-layer resolution is the single most common cause of inaccurate skin friction and separation prediction.

### 15.2 Mesh types

- **Structured** (hexahedral): best accuracy per cell, ideal for simple geometries and boundary layers; multiblock structures handle complex shapes.
- **Unstructured tetrahedral**: maximum geometric flexibility; needs more cells for equivalent accuracy and suffers at high aspect ratios.
- **Prismatic layers + tetrahedral core**: hybrid standard — prisms resolve boundary layers, tets fill the volume.
- **Polyhedral**: fewer cells than tets for the same geometry (agglomerated), lower memory and faster convergence per cell.
- **Cartesian with cut cells / immersed boundaries**: avoid body-fitted meshing entirely; automatic mesh generation at the cost of staircase flux errors near boundaries.

### 15.3 Mesh quality metrics

Non-orthogonality (angle between cell-center line and face normal) degrades diffusion discretization; skewness distorts convective fluxes; aspect ratio extreme values cause solver stiffness. Most solvers warn when metrics exceed thresholds; quality meshing is as much art as algorithm.

## 16. Verification Example: The Lid-Driven Cavity

The canonical CFD validation case: a square cavity with the top wall moving at unit velocity, all other walls stationary, Re = UL/ν. At Re = 1000 the flow is steady and laminar; at Re = 10,000 it becomes unsteady with periodic vortex shedding. Published benchmark data (Ghia et al., 1982, for Re up to 10,000) provide velocity profiles along the cavity centerlines. A correct code reproduces these profiles to within discretization error; deviations indicate bugs in discretization, boundary conditions, or pressure-velocity coupling. This benchmark is so standard that every major CFD code is tested against it before release.

## 17. Compressible Flow and Shock Capturing

When Ma exceeds ~0.3, density variations matter and the full compressible equations apply. The Euler equations (inviscid compressible) are a hyperbolic conservation-law system; adding viscosity gives the compressible Navier–Stokes equations. Two features distinguish compressible CFD:

**Shocks and discontinuities.** Inviscid compressible flow admits discontinuous solutions — shocks across which mass, momentum, and energy fluxes are conserved but entropy increases. Finite-volume schemes handle this naturally through the integral formulation, but naive central schemes produce oscillations (Gibbs-like overshoots) near shocks. **Shock-capturing schemes** add controlled numerical dissipation via flux limiters (TVD schemes) or approximate Riemann solvers (Roe, HLLC) that solve a local Riemann problem at each face. The trade-off is numerical diffusion vs. oscillation: limiters such as van Albada or MC provide second-order accuracy in smooth regions while clamping extrema near discontinuities.

**Acoustic waves and stiffness.** Compressible flow supports acoustic waves traveling at the speed of sound, imposing a much stricter CFL condition: Δt ≤ Δx/(|u| + a). For low-Mach compressible flow this makes explicit time stepping inefficient — the acoustic CFL is far tighter than the advective one. Solutions include **preconditioning** the system to filter acoustic modes, **dual-time-stepping** with local time stepping for steady problems, and pressure-based segregated solvers that remain efficient at low Mach numbers.

**Real-gas and combustion extensions.** High-temperature flows dissociate and ionize, requiring thermodynamic property models beyond the ideal-gas law; turbulent combustion adds species transport and chemical source terms whose stiffness demands implicit treatment of chemistry.

## 19. Exercises

1. Nondimensionalize the incompressible Navier-Stokes equations and identify the dimensionless groups that appear.
2. Derive the pressure-correction equation used in SIMPLE by combining the momentum equation with the continuity constraint.
3. For a boundary layer on a flat plate, estimate the first-cell height needed for y⁺ ≈ 1 at Re_x = 10⁶ with U = 30 m/s in air.
4. Explain why central differencing is unstable for pure advection but stable for diffusion, using a von Neumann-style argument.
5. Compare RANS k-ω SST and LES for flow over a wing at high angle of attack: which is more trustworthy for maximum lift prediction and why?

## 20. Further Reading

- Ferziger & Peric, *Computational Methods for Fluid Dynamics* (3rd ed., 2002) — the standard graduate text.
- Versteeg & Malalasekera, *An Introduction to Computational Fluid Dynamics* (2nd ed., 2007) — accessible introduction.
- Wilcox, *Turbulence Modeling for CFD* (3rd ed., 2006) — definitive RANS reference.
- Moin & Mahesh, "Direct Numerical Simulation: A Tool in Turbulence Research," *Annual Review of Fluid Mechanics* (1998).
- OpenFOAM User Guide and source documentation for a concrete finite-volume implementation.

## 21. Glossary of CFD Terms

- **Reynolds number (Re)**: Dimensionless ratio of inertial to viscous forces, Re = ρUL/μ; controls the laminar–turbulent transition and the structure of the flow.
- **Mach number (Ma)**: Ratio of flow speed to local speed of sound; Ma < 0.3 justifies incompressible treatment.
- **Boundary layer**: The thin region near a wall where velocity transitions from zero (no-slip) to freestream; carries most of the skin-friction drag.
- **y⁺**: Dimensionless wall distance y⁺ = y·u_τ/ν, where u_τ = √(τ_w/ρ) is the friction velocity; determines whether the near-wall region is resolved or modeled.
- **Control volume**: The finite region over which conservation laws are integrated in FVM; each mesh cell is a control volume.
- **RANS**: Reynolds-Averaged Navier–Stokes; equations for the mean flow with all turbulent scales modeled.
- **LES**: Large Eddy Simulation; resolves turbulent eddies above a filter width and models only subgrid scales.
- **DNS**: Direct Numerical Simulation; resolves all turbulent scales without modeling — the gold standard, feasible only at modest Re.
- **Pressure-velocity coupling**: The algorithmic treatment of the fact that pressure is determined implicitly by the incompressibility constraint rather than by an evolution equation.
- **PISO/SIMPLE/PIMPLE**: Pressure-iteration algorithms (Pressure-Implicit with Splitting of Operators, Semi-Implicit Method for Pressure-Linked Equations, merged PISO+SIMPLE) for segregated solution of the coupled system.
- **Courant number (CFL)**: Dimensionless time-step restriction Δt·|u|/Δx ≤ C for explicit advection schemes; exceeding it causes instability.
- **Flux limiter**: A nonlinear function that blends high- and low-order flux interpolations to capture discontinuities without spurious oscillations.
- **Subgrid-scale model**: The closure model for unresolved turbulent motions in LES, e.g., the Smagorinsky eddy-viscosity model.
- **Detached Eddy Simulation (DES)**: A hybrid RANS–LES approach that switches to LES in separated regions while retaining RANS near attached walls.
- **Skin friction coefficient**: Dimensionless wall shear stress C_f = τ_w/(½ρU²); a key validation metric sensitive to near-wall resolution.
- **Turbulent kinetic energy (k)**: Half the trace of the Reynolds stress tensor, k = ½⟨u′ᵢu′ᵢ⟩; the primary transported variable in two-equation RANS models.
- **Dissipation rate (ε)**: The rate at which turbulent kinetic energy cascades to viscous scales; the second transported variable in the k-ε model.
- **Specific dissipation (ω)**: ε/(β*k), used in k-ω models; has better near-wall behavior than ε.
- **Grid convergence index (GCI)**: A quantitative estimate of discretization error from solutions on three systematically refined meshes, based on Richardson extrapolation.
- **Verification and validation (V&V)**: Verification checks the code solves the equations correctly; validation checks the equations represent the physical reality being modeled.
- **Polyhedral mesh**: A mesh whose cells have arbitrary numbers of faces, typically formed by agglomerating tetrahedral cells; reduces cell count and memory versus pure tetrahedral meshes.
- **Reynolds-averaged stress**: The correlation ⟨u′ᵢu′ⱼ⟩ of velocity fluctuations, representing the effect of unresolved turbulence on the mean flow; the quantity all RANS models seek to approximate.
- **Shock-capturing scheme**: A discretization designed to represent discontinuities without spurious oscillations, typically via nonlinear flux limiters or approximate Riemann solvers.
