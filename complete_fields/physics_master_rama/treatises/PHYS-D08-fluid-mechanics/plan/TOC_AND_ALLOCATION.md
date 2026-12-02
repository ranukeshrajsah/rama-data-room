---
title: "PHYS-D08 FLUID MECHANICS & HYDRODYNAMICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24"
---
# PHYS-D08 FLUID MECHANICS & HYDRODYNAMICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D08-Inst-01.md | Front matter, metadata, Part 1 (Introduction/Scope/Definition), Part 2 Part A (ancient→Bernoulli) | 1, 2a | ~8,000 |
| 02 | PHYS-D08-Inst-02.md | Part 2 Part B (Euler→Prandtl), Part 2 Part C (Reynolds→modern CFD era); Part 3 Part A concepts | 2b–2c, 3a | ~8,500 |
| 03 | PHYS-D08-Inst-03.md | Part 3 Part B (vorticity, boundary layer, compressible, stability, turbulence concepts); Part 4 Part A | 3b, 4a | ~8,500 |
| 04 | PHYS-D08-Inst-04.md | Part 4 Part B (PDEs, tensor calculus, complex analysis, asymptotics); Part 5 Part A | 4b, 5a | ~8,500 |
| 05 | PHYS-D08-Inst-05.md | Part 5 Part B (Euler/NS/compressible/relativistic equations); Part 6 frameworks | 5b, 6 | ~8,000 |
| 06 | PHYS-D08-Inst-06.md | Part 7 Part A (phenomena: kinematics through exact solutions) | 7a | ~9,000 |
| 07 | PHYS-D08-Inst-07.md | Part 7 Part B (potential flow, vorticity, boundary layers, stability, turbulence phenomena) | 7b | ~9,000 |
| 08 | PHYS-D08-Inst-08.md | Part 7 Part C (compressible flow, GFD, interfacial, relativistic/plasma phenomena); Part 8 experiments | 7c, 8 | ~9,000 |
| 09 | PHYS-D08-Inst-09.md | Parts 9–15 (applications, advanced topics, comparative, open problems, reference archive, synthesis, bibliography) | 9–15 | ~8,000 |

## Chapter architecture (15-part template instantiated)

### PART 1 — INTRODUCTION, SCOPE & DEFINITION (~4,500 w)

- 1.1 Formal definition; etymology (hydro- "water" + dynamis "power"; fluid mechanics covers liquids and gases)
- 1.2 Objects of investigation: continuous media, velocity/pressure/temperature fields, interfaces, vortices, shocks
- 1.3 Central questions: what determines the motion field? when is a flow laminar vs turbulent? what forces act on immersed bodies?
- 1.4 Continuum hypothesis and its limits (Knudsen number, rarefied gas, granularity)
- 1.5 Boundaries: vs D09 elasticity/solids, D10 acoustics, D36 plasma, D37 geophysics applications, D49/D50 chaos & turbulence depth, D42 CFD methods
- 1.6 Subdiscipline map; why fluid mechanics is the paradigmatic field theory
- 1.7 Contemporary relevance: aeronautics, weather, energy, biomedicine, astrophysics
- 1.8 How to read this treatise: dependency chain on D01/D03/D04/D06

### PART 2 — COMPLETE HISTORICAL DEVELOPMENT (~7,000 w)

- 2.1 Antiquity: Archimedes on floating bodies; Hero's aeolipile; absence of dynamics
- 2.2 Renaissance measurement: Torricelli 1643 (barometer, efflux), Pascal 1647–52 (pressure, hydraulics), Galileo's vacua
- 2.3 Daniel Bernoulli: *Hydrodynamica* 1738; kinetic theory; pressure–velocity relation
- 2.4 Euler: continuum mechanics 1734–58; Euler equations; velocity potential; d'Alembert's paradox 1752
- 2.5 18th-century rational mechanics: Clairaut rotating figures, Lagrange analytical fluid dynamics, Laplace tides
- 2.6 Viscosity enters: Navier 1822, Cauchy stress, Poisson 1829, Saint-Venant 1843, Green 1838 → Navier–Stokes
- 2.7 George Stokes: 1845 dynamical theory of incompressible viscous fluids; Stokes drag; Stokes paradox
- 2.8 Vortex mechanics: Helmholtz 1858 vortex theorems; Kelvin 1869 circulation theorem, vortex atoms hypothesis
- 2.9 Stability science: Rayleigh 1878–80 criteria; Taylor 1915–23 stability theory, Taylor–Couette
- 2.10 Reynolds 1883: transition to turbulence; the dimensionless number and its meaning
- 2.11 Prandtl 1904: boundary-layer theory — the paradigm break that founded modern aerodynamics; 1921/1925 turbulence work; von Kármán vortex street 1911
- 2.12 20th-century turbulence theory: Taylor 1931/1938/1941 diffusion; Kolmogorov 1941 K41; Onsager 1949 conjecture (proved 2019)
- 2.13 Compressible flow era: de Laval nozzle, Prandtl–Meyer, shock theory (Rankine 1870, Hugoniot 1887–89, Rayleigh line)
- 2.14 Geophysical fluid dynamics: Rossby, Charney, Eady; shallow-water theory
- 2.15 Relativistic & plasma extensions: Taub 1948, Landau–Lifshitz MHD, modern GRMHD
- 2.16 CFD era: Chorin projection 1968, vortex methods, LES (Smagorinsky 1963), DNS benchmarks, 2019 Onsager proof
- 2.17 Historical controversies and priority disputes (Navier–Stokes attribution, d'Alembert paradox interpretation, boundary-layer priority)

### PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY (~8,500 w)

- 3.1 Continuum hypothesis; fluid particle vs fluid parcel; continuum limit and Knudsen number
- 3.2 Kinematics: Eulerian vs Lagrangian descriptions; velocity field **u**(x,t); streamlines, pathlines, streaklines; material derivative
- 3.3 Deformation: rate-of-strain tensor, vorticity tensor, spin tensor; dilatation; shear vs rotation
- 3.4 Pressure: scalar field, isotropic stress; hydrostatic pressure p(z) = p₀ − ρgz
- 3.5 Density & compressibility: incompressible vs compressible; bulk modulus; Mach number regimes
- 3.6 Temperature and thermodynamic state; internal energy, enthalpy; equations of state
- 3.7 Viscosity: dynamic μ, kinematic ν; Newtonian vs non-Newtonian fluids; shear stress τ = μ du/dy
- 3.8 Surface tension σ; contact angle θ; capillary length; Weber vs Bond numbers
- 3.9 Vorticity **ω** = ∇×**u**; circulation Γ; vortex tubes/filaments; Biot–Savart law
- 3.10 Potential flow concepts: velocity potential φ, stream function ψ, complex potential w(z)
- 3.11 Boundary-layer quantities: δ, δ*, θ, displacement thickness; skin friction coefficient
- 3.12 Dimensionless numbers: Re, M, Fr, Eu, We, St, Pr, Gr, Ra, Sc — definitions, physical meaning, typical ranges
- 3.13 Laminar vs turbulent flow; Reynolds decomposition u = Ū + u′; mean vs fluctuating quantities
- 3.14 Boundary conditions: no-slip, no-penetration, kinematic vs dynamic free-surface conditions
- 3.15 Terminology distinctions table (pressure vs stress, viscosity types, laminar vs turbulent, pathline vs streamline, etc.)
- 3.16 Common misconceptions catalog (Bernoulli-equals-lift, Bernoulli needs no viscosity, turbulence = chaos, etc.)

### PART 4 — MATHEMATICAL FOUNDATIONS (~9,500 w)

- 4.1 Vector calculus in fluids: grad/div/curl, material derivative identities, Reynolds transport theorem
- 4.2 Integral conservation laws: control-volume analysis; fluxes through surfaces; Reynolds transport theorem derivation
- 4.3 Cauchy's stress principle; traction vector t = σ·n; stress tensor transformation
- 4.4 Tensor calculus: rate-of-strain, vorticity tensor, isotropic/anisotropic stress; objective rates preview
- 4.5 The Euler equations: derivation from momentum conservation; Bernoulli equation derivation; Crocco form
- 4.6 Navier–Stokes equations: Newtonian constitutive law; incompressible vs compressible forms; energy equation
- 4.7 Vorticity equation: derivation; Helmholtz theorems; Biot–Savart law; vortex stretching term ω·∇u
- 4.8 Potential flow: Laplace equation for φ and ψ; Cauchy–Riemann equations; conformal mapping; complex potential; Joukowski transformation
- 4.9 Exact solutions: Couette flow, Poiseuille flow, stagnation flow, Rankine vortex, solid-body rotation, free-surface waves (Airy/Stokes)
- 4.10 Linear stability theory: normal-mode ansatz, Orr–Sommerfeld equation, Rayleigh equation; dispersion relations
- 4.11 Turbulence statistics: Reynolds decomposition, correlations, energy spectrum E(k), structure functions
- 4.12 Compressible flow math: isentropic relations, area–Mach relation, Rankine–Hugoniot conditions, characteristic analysis
- 4.13 PDE classification: elliptic/hyperbolic/parabolic in fluid contexts; well-posedness; boundary-layer asymptotics (matched asymptotics intro)
- 4.14 Fourier methods in fluids: Fourier transforms of fields, spectral methods, Fourier series for periodic flows
- 4.15 Dimensional analysis: Buckingham π applied to fluids; Reynolds-number scaling; similitude
- 4.16 Numerical methods preview: finite difference/volume/element; projection methods; LES/DNS (detail → D42)

### PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (~9,000 w)

- 5.1 Continuity equation: ∂ρ/∂t + ∇·(ρu) = 0; integral form; incompressible limit
- 5.2 Momentum equation: Cauchy form ρ(∂u/∂t + u·∇u) = ∇·σ + ρg; Navier–Stokes form
- 5.3 Energy equation: total/internal/mechanical forms; enthalpy flux; viscous dissipation Φ
- 5.4 Euler equations: inviscid limit; Bernoulli equation (steady, unsteady, compressible forms); Crocco's theorem
- 5.5 Navier–Stokes equations: incompressible form ∇·u = 0 + ρ(∂u/∂t + u·∇u) = −∇p + μ∇²u + ρg; compressible form
- 5.6 Vorticity equation: ∂ω/∂t + u·∇ω = ω·∇u + ν∇²ω; Helmholtz–Kelvin theorems
- 5.7 Circulation theorem; Kelvin's circulation theorem; Stokes' theorem link to vorticity flux
- 5.8 Boundary conditions: no-slip, no-penetration, stress-free, kinematic/dynamic free surface, contact-line conditions
- 5.9 Constitutive relations: Newtonian viscosity, Fourier heat conduction, Fickian diffusion; non-Newtonian preview
- 5.10 Compressible-flow equations: ideal gas p = ρRT; speed of sound a² = (∂p/∂ρ)_s; isentropic flow; Rankine–Hugoniot jump conditions
- 5.11 Relativistic hydrodynamics equations: T^{μν} conservation; ideal-gas EOS; Taub adiabat (preview)
- 5.12 Interfacial equations: Young–Laplace Δp = σ(1/R₁ + 1/R₂); capillary wave dispersion
- 5.13 Geophysical fluid equations: shallow-water equations; quasi-geostrophic potential vorticity (introductory)
- 5.14 Equation catalog table: every equation with symbols, units, assumptions, validity domain, limiting cases

### PART 6 — THEORETICAL FRAMEWORKS & MODELS (~7,000 w)

- 6.1 Continuum mechanics framework (Eulerian field theory)
- 6.2 Potential-flow theory (inviscid, irrotational, incompressible)
- 6.3 Viscous-flow theory (Navier–Stokes as exact continuum model)
- 6.4 Boundary-layer theory (matched asymptotics)
- 6.5 Linear stability theory (normal modes, energy methods)
- 6.6 Turbulence theory hierarchy: Reynolds-averaged (RANS), large-eddy simulation (LES), direct numerical simulation (DNS)
- 6.7 Vortex methods and Lagrangian coherent structures
- 6.8 Compressible-flow theory: isentropic, inviscid, weakly/strongly nonlinear regimes
- 6.9 Geophysical fluid dynamics frameworks: shallow-water, quasi-geostrophic, primitive equations
- 6.10 Relativistic hydrodynamics framework: conservation laws in curved spacetime
- 6.11 Interfacial/surface-tension frameworks: capillary hydrodynamics, lubrication theory
- 6.12 Multiphase flow frameworks: mixture theory, homogeneous equilibrium, drift-flux (introductory)
- 6.13 Model hierarchy: continuum → boundary-layer → turbulence → kinetic theory limit
- 6.14 Comparison of frameworks: when each is valid; nesting and asymptotic matching

### PART 7 — PHYSICAL PHENOMENA & MECHANISMS (~9,000 w)

- 7.1 Kinematic phenomena: streamlines vs pathlines; stagnation points; recirculation zones
- 7.2 Hydrostatics: pressure variation, manometry, buoyancy, Archimedes principle, metacentric stability
- 7.3 Exact solutions: Couette, Poiseuille, stagnation, solid-body rotation, Rankine vortex
- 7.4 Bernoulli phenomena: Venturi effect, Pitot tube, efflux, cavitation inception
- 7.5 Drag and lift: skin friction vs pressure drag; d'Alembert paradox; Kutta–Joukowski lift; circulation
- 7.6 Vortex phenomena: vortex shedding, vortex street, tip vortices, starting vortex, leapfrogging
- 7.7 Boundary layers: laminar BL growth, displacement thickness, momentum thickness, separation, turbulent BL
- 7.8 Transition to turbulence: Tollmien–Schlichting waves, bypass transition, intermittency
- 7.9 Turbulence phenomenology: energy cascade, Kolmogorov scales, intermittency, coherent structures
- 7.10 Hydrodynamic stability: Rayleigh–Taylor, Rayleigh–Benard convection, Kelvin–Helmholtz instability
- 7.11 Compressible phenomena: shock waves, expansion fans, choking, isentropic nozzle flow, Prandtl–Meyer
- 7.12 Geophysical phenomena: geostrophic balance, Rossby waves, Ekman layers, upwelling, tides (introductory)
- 7.13 Interfacial phenomena: capillary waves, meniscus rise, contact-line motion, Marangoni convection
- 7.14 Cavitation: inception, bubble dynamics, damage; boiling/condensation preview
- 7.15 Biophysical flows preview: blood flow, airway flow, microfluidics (detail → D38)
- 7.16 Relativistic hydrodynamic phenomena preview: relativistic shocks, blast waves (detail → D34)
- 7.17 Plasma-fluid phenomena preview: MHD waves, magnetic field advection (detail → D36)

### PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT (~4,500 w)

- 8.1 Historical experiments: Torricelli barometer, Pascal pressure, Bernoulli efflux, Couette apparatus, Reynolds dye visualization
- 8.2 Pressure measurement: manometers, pressure transducers, Pitot-static tubes, pressure-sensitive paint
- 8.3 Velocity measurement: hot-wire/hot-film anemometry, LDV, PIV, particle tracking velocimetry
- 8.4 Flow visualization: dye injection, smoke-wire, schlieren/shadowgraph, interferometry, oil-film interferometry
- 8.5 Boundary-layer and transition measurement: Preston tubes, hot-film, skin-friction balances
- 8.6 Modern facilities: wind tunnels, water tunnels, shock tubes, rotating-cylinder apparatus, microgravity facilities
- 8.7 Measurement uncertainty and calibration in fluid experiments (cross-ref D04/D41)
- 8.8 Benchmark experiments and validation data (ERCOFTAC, QNET, DNS databases)

### PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS (~4,000 w)

- 9.1 Aerodynamics: airfoils, wings, drag reduction, high-lift devices, rotorcraft
- 9.2 Hydraulics: pipes, pumps, turbines, open-channel flow, dams, spillways
- 9.3 Marine hydrodynamics: ship resistance, propellers, hull design, cavitation erosion
- 9.4 Energy systems: combustion chambers, turbomachinery, wind turbines, hydroelectric, nuclear coolant flow
- 9.5 Environmental and geophysical applications: river flow, sediment transport, storm surge, ocean currents (detail → D37)
- 9.6 Biomedical flows: blood flow, respiratory flow, dialysis, drug delivery (detail → D38)
- 9.7 Microfluidics and lab-on-chip: capillary-driven flow, droplet microfluidics, electrokinetics
- 9.8 Meteorology and climatology foundations: atmospheric boundary layer, convection parameterization
- 9.9 Astrophysical fluid flows: stellar winds, accretion disks, jets, supernova remnants (detail → D31–D35)
- 9.10 Sports and biomechanics fluids: swimming, cycling, ball flight (cross-ref D38)

### PART 10 — ADVANCED & SPECIALIZED TOPICS (~4,500 w)

- 10.1 Non-Newtonian fluids: shear-thinning, shear-thickening, viscoelasticity, Bingham plastics
- 10.2 Multiphase flows: gas–liquid, liquid–liquid, particle-laden, slurry flows
- 10.3 Compressible-flow advanced topics: transonic flow, hypersonic real-gas effects, shock–boundary-layer interaction
- 10.4 Turbulence advanced topics: intermittency, coherent structures, Lagrangian turbulence, turbulent combustion intro
- 10.5 Vortex dynamics advanced: vortex reconnection, thin vortex filaments, spiral vortices
- 10.6 Flow control: active control, plasma actuators, riblets, compliant surfaces
- 10.7 Aeroacoustics preview: Lighthill's analogy, jet noise (detail → D10)
- 10.8 Magnetohydrodynamics preview: ideal MHD equations, Alfvén waves, dynamo action (detail → D36)
- 10.9 Relativistic hydrodynamics advanced: shock tubes, blast waves, GRMHD intro (detail → D34)
- 10.10 Interfacial advanced: thin films, lubrication theory, Marangoni instabilities, wetting dynamics
- 10.11 Quantum fluids preview: superfluid hydrodynamics, quantum turbulence (detail → D29)
- 10.12 Stochastic and data-driven turbulence modeling: PDF methods, machine-learned closures preview

### PART 11 — COMPARATIVE ANALYSIS & SCIENTIFIC RELATIONSHIPS (~2,000 w)

- 11.1 Fluid mechanics vs continuum mechanics (D09): shared stress/strain formalism; fluid-specific closure
- 11.2 Fluid mechanics vs acoustics (D10): sound as compressible limit; wave vs flow regimes
- 11.3 Fluid mechanics vs thermodynamics (D06) and statistical mechanics (D07): continuum vs kinetic derivation of transport coefficients
- 11.4 Fluid mechanics vs classical mechanics (D01): continuum limit, Lagrangian/Eulerian duality
- 11.5 Fluid mechanics vs geophysics (D37): governing equations here; applications there
- 11.6 Fluid mechanics vs plasma physics (D36): MHD as conducting-fluid extension
- 11.7 Fluid mechanics vs relativity (D16/D17): Newtonian vs relativistic hydrodynamics
- 11.8 Fluid mechanics vs computational physics (D42): governing equations vs numerical methods
- 11.9 Fluid mechanics vs nonlinear dynamics/chaos (D49/D50): turbulence as high-dimensional chaos; pattern formation
- 11.10 Mathematical analogies and their limits: potential flow ↔ electrostatics; shallow-water ↔ 2D Euler; acoustic analogy limits

### PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS (~2,000 w)

- 12.1 Turbulence closure problem: why no closed-form Reynolds-averaged solution exists
- 12.2 Existence and smoothness of Navier–Stokes solutions (Millennium Prize problem)
- 12.3 Transition to turbulence: bypass vs modal mechanisms; prediction methods
- 12.4 Intermittency and anomalous scaling in turbulence
- 12.5 Wall-bounded turbulence: near-wall dynamics, drag reduction limits
- 12.6 Multiphase and reacting flows: closure for polydisperse systems
- 12.7 Microfluidic and rarefied-flow regimes: breakdown of continuum assumptions
- 12.8 Relativistic and quantum hydrodynamics frontiers
- 12.9 Data-driven and ML-based turbulence modeling: validation and interpretability
- 12.10 Geophysical fluid dynamics: parameterization of unresolved scales; predictability limits

### PART 13 — REFERENCE & TECHNICAL ARCHIVE (~1,500 w)

- 13.1 Glossary (~250 terms: all defined concepts)
- 13.2 Equation index (numbered catalog of all governing equations)
- 13.3 Symbol index (all notation used)
- 13.4 Physical constants used (ρ_water, ν_air, σ_water, etc. with CODATA sources)
- 13.5 SI unit tables and conversions for fluid quantities
- 13.6 Dimensionless-number reference table (definition, formula, physical meaning, typical values)
- 13.7 Historical timeline of fluid mechanics (300 BCE → 2026)
- 13.8 Key scientists table
- 13.9 Experimental facility and database reference list
- 13.10 Recommended textbooks (annotated)

### PART 14 — CRITICAL SCIENTIFIC SYNTHESIS (~1,000 w)

- 14.1 Intellectual achievements of fluid mechanics
- 14.2 Most powerful explanatory principles (conservation laws, dimensional analysis, asymptotic theory)
- 14.3 Strongest experimentally verified results
- 14.4 Conceptual and mathematical limitations
- 14.5 Relationship to unresolved questions
- 14.6 Future directions of the field

### PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE (~1,000 w)

- 15.1 Primary sources (Bernoulli 1738 through Kolmogorov 1941, Onsager 1949, modern proofs)
- 15.2 Authoritative textbooks (annotated by level)
- 15.3 Review articles and monographs
- 15.4 Historical and biographical sources
- 15.5 Experimental data sources and databases
- 15.6 Citation conventions and traceability notes

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 4,500 |
| 2 | 7,000 |
| 3 | 8,500 |
| 4 | 9,500 |
| 5 | 9,000 |
| 6 | 7,000 |
| 7 | 9,000 |
| 8 | 4,500 |
| 9 | 4,000 |
| 10 | 4,500 |
| 11 | 2,000 |
| 12 | 2,000 |
| 13 | 1,500 |
| 14 | 1,000 |
| 15 | 1,000 |
| **Total** | **75,000** |

## Hierarchical topic tree (3+ levels; leaf topics ≈ 300)

```
DOMAIN PHYS-D08 — FLUID MECHANICS & HYDRODYNAMICS
│
├── PART 1 — INTRODUCTION, SCOPE & DEFINITION
│   ├── 1.1 Discipline identity
│   │   ├── definition of fluid mechanics
│   │   ├── scope: liquids, gases, plasmas-as-fluids, superfluids preview
│   │   └── distinction from solid mechanics and acoustics
│   ├── 1.2 Central questions
│   │   ├── determination of velocity field
│   │   ├── forces on immersed bodies
│   │   └── laminar vs turbulent regimes
│   ├── 1.3 Continuum hypothesis
│   │   ├── fluid particle concept
│   │   ├── Knudsen-number limit
│   │   └── breakdown in rarefied flows
│   ├── 1.4 Boundaries with other domains
│   │   ├── D09 elasticity and solid continua
│   │   ├── D10 acoustics and wave mechanics
│   │   ├── D36 plasma physics
│   │   ├── D37 geophysics applications
│   │   ├── D49/D50 chaos and turbulence depth
│   │   └── D42 CFD numerical methods
│   ├── 1.5 Subdiscipline map
│   │   ├── hydrodynamics proper
│   │   ├── gas dynamics
│   │   ├── geophysical fluid dynamics
│   │   ├── biofluid mechanics
│   │   └── turbulence theory
│   └── 1.6 Contemporary relevance
│       ├── aeronautics and aerospace
│       ├── weather and climate
│       ├── energy systems
│       └── biomedical engineering
│
├── PART 2 — HISTORICAL DEVELOPMENT
│   ├── 2.1 Antiquity and early observations
│   │   ├── Archimedes buoyancy (~250 BCE)
│   │   ├── Hero's aeolipile
│   │   └── absence of dynamical theory
│   ├── 2.2 Renaissance measurement
│   │   ├── Torricelli barometer 1643
│   │   ├── Torricelli efflux law
│   │   ├── Pascal pressure experiments 1647–52
│   │   └── Galileo vacua and falling bodies
│   ├── 2.3 Daniel Bernoulli and Hydrodynamica 1738
│   │   ├── pressure–velocity relation
│   │   ├── kinetic theory of gases
│   │   └── efflux and Venturi measurements
│   ├── 2.4 Euler and the continuum formulation
│   │   ├── Euler equations 1755/1757
│   │   ├── velocity potential
│   │   ├── d'Alembert paradox 1752
│   │   └── Euler's work on rotating fluids
│   ├── 2.5 18th-century rational mechanics
│   │   ├── Clairaut rotating figures 1743
│   │   ├── Lagrange analytical fluid dynamics
│   │   ├── Laplace tides
│   │   └── d'Alembert principle linkages
│   ├── 2.6 Viscosity enters the theory
│   │   ├── Navier 1822
│   │   ├── Cauchy stress 1827
│   │   ├── Poisson 1829
│   │   ├── Saint-Venant 1843
│   │   └── Green 1838
│   ├── 2.7 Stokes and the modern Navier–Stokes
│   │   ├── Stokes 1845 dynamical theory
│   │   ├── Stokes drag
│   │   └── Stokes paradox
│   ├── 2.8 Vortex mechanics
│   │   ├── Helmholtz 1858 vortex theorems
│   │   ├── Kelvin 1869 circulation theorem
│   │   ├── vortex atom hypothesis
│   │   └── Kelvin–Helmholtz instability seeds
│   ├── 2.9 Stability science
│   │   ├── Rayleigh 1878–80 criteria
│   │   ├── Taylor 1915–23 stability theory
│   │   └── Taylor–Couette flow
│   ├── 2.10 Reynolds and the transition to turbulence
│   │   ├── Reynolds 1883 dye experiments
│   │   ├── Reynolds number
│   │   └── Reynolds stress decomposition
│   ├── 2.11 Prandtl and boundary-layer theory
│   │   ├── Prandtl 1904 boundary layer
│   │   ├── Prandtl 1921/1925 turbulence work
│   │   ├── von Kármán vortex street 1911
│   │   └── modern aerodynamics foundations
│   ├── 2.12 20th-century turbulence theory
│   │   ├── Taylor 1931/1938 turbulent diffusion
│   │   ├── Kolmogorov 1941 K41 theory
│   │   └── Onsager 1949 conjecture → 2019 proof
│   ├── 2.13 Compressible flow era
│   │   ├── de Laval nozzle
│   │   ├── Prandtl–Meyer expansion
│   │   ├── Rankine 1870 shock conditions
│   │   └── Hugoniot 1887–89, Rayleigh line
│   ├── 2.14 Geophysical fluid dynamics
│   │   ├── Rossby number and beta-plane
│   │   ├── Charney quasi-geostrophic theory
│   │   └── Eady model
│   ├── 2.15 Relativistic and plasma extensions
│   │   ├── Taub 1948 relativistic hydrodynamics
│   │   ├── Landau–Lifshitz MHD
│   │   └── modern GRMHD
│   ├── 2.16 CFD era
│   │   ├── Chorin projection method 1968
│   │   ├── vortex methods and LES (Smagorinsky 1963)
│   │   ├── DNS benchmarks
│   │   └── Onsager conjecture proof 2019
│   └── 2.17 Historical controversies
│       ├── Navier–Stokes attribution
│       ├── d'Alembert paradox interpretation
│       └── boundary-layer priority debates
│
├── PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY
│   ├── 3.1 Continuum and fluid-particle concepts
│   ├── 3.2 Kinematics
│   │   ├── Eulerian description
│   │   ├── Lagrangian description
│   │   ├── material derivative
│   │   ├── streamlines, pathlines, streaklines
│   │   └── stagnation points and separatrices
│   ├── 3.3 Deformation and rotation
│   │   ├── rate-of-strain tensor
│   │   ├── vorticity tensor
│   │   ├── spin tensor
│   │   └── dilatation
│   ├── 3.4 Pressure and stress
│   │   ├── pressure as scalar field
│   │   ├── isotropic stress
│   │   └── hydrostatic pressure distribution
│   ├── 3.5 Density and compressibility
│   │   ├── incompressible vs compressible
│   │   ├── bulk modulus
│   │   └── Mach-number regimes
│   ├── 3.6 Thermodynamic state
│   │   ├── internal energy and enthalpy
│   │   └── equations of state
│   ├── 3.7 Viscosity
│   │   ├── dynamic vs kinematic viscosity
│   │   ├── Newtonian fluids
│   │   └── non-Newtonian fluids preview
│   ├── 3.8 Surface tension and wettability
│   │   ├── surface tension σ
│   │   ├── contact angle
│   │   └── capillary length
│   ├── 3.9 Vorticity and circulation
│   │   ├── vorticity definition
│   │   ├── circulation
│   │   ├── vortex tubes and filaments
│   │   └── Biot–Savart law
│   ├── 3.10 Potential-flow concepts
│   │   ├── velocity potential φ
│   │   ├── stream function ψ
│   │   └── complex potential w(z)
│   ├── 3.11 Boundary-layer quantities
│   │   ├── boundary-layer thickness δ
│   │   ├── displacement thickness δ*
│   │   └── momentum thickness θ
│   ├── 3.12 Dimensionless numbers
│   │   ├── Reynolds number
│   │   ├── Mach number
│   │   ├── Froude number
│   │   ├── Weber number
│   │   ├── Strouhal number
│   │   ├── Prandtl number
│   │   ├── Grashof and Rayleigh numbers
│   │   └── Schmidt number
│   ├── 3.13 Laminar vs turbulent flow
│   │   ├── Reynolds decomposition
│   │   ├── mean and fluctuating quantities
│   │   └── Reynolds stress
│   ├── 3.14 Boundary conditions
│   │   ├── no-slip condition
│   │   ├── no-penetration condition
│   │   ├── stress-free condition
│   │   └── free-surface conditions
│   ├── 3.15 Terminology distinctions
│   │   ├── pressure vs stress
│   │   ├── dynamic vs kinematic viscosity
│   │   ├── laminar vs turbulent
│   │   ├── pathline vs streamline
│   │   └── Eulerian vs Lagrangian
│   └── 3.16 Common misconceptions catalog
│       ├── Bernoulli-equals-lift myth
│       ├── Bernoulli requires no viscosity myth
│       ├── turbulence equals chaos oversimplification
│       └── continuum hypothesis universality myth
│
├── PART 4 — MATHEMATICAL FOUNDATIONS
│   ├── 4.1 Vector calculus for fluids
│   │   ├── gradient, divergence, curl
│   │   ├── material-derivative identities
│   │   └── Reynolds transport theorem
│   ├── 4.2 Integral conservation laws
│   │   ├── control-volume analysis
│   │   ├── fluxes through surfaces
│   │   └── Reynolds transport theorem derivation
│   ├── 4.3 Cauchy's stress principle
│   │   ├── traction vector
│   │   ├── stress tensor transformation
│   │   └── symmetry of stress tensor
│   ├── 4.4 Tensor calculus
│   │   ├── rate-of-strain tensor
│   │   ├── vorticity tensor
│   │   └── objective rates preview
│   ├── 4.5 Euler equations
│   │   ├── derivation from momentum conservation
│   │   ├── Bernoulli equation derivation
│   │   └── Crocco form
│   ├── 4.6 Navier–Stokes equations
│   │   ├── Newtonian constitutive law
│   │   ├── incompressible form
│   │   └── compressible form
│   ├── 4.7 Vorticity equation
│   │   ├── derivation
│   │   ├── Helmholtz theorems
│   │   ├── Biot–Savart law
│   │   └── vortex stretching term
│   ├── 4.8 Potential flow mathematics
│   │   ├── Laplace equation
│   │   ├── Cauchy–Riemann equations
│   │   ├── conformal mapping
│   │   └── Joukowski transformation
│   ├── 4.9 Exact solutions
│   │   ├── Couette flow
│   │   ├── Poiseuille flow
│   │   ├── stagnation flow
│   │   ├── Rankine vortex
│   │   └── solid-body rotation
│   ├── 4.10 Linear stability theory
│   │   ├── normal-mode ansatz
│   │   ├── Orr–Sommerfeld equation
│   │   └── Rayleigh equation
│   ├── 4.11 Turbulence statistics
│   │   ├── Reynolds decomposition
│   │   ├── two-point correlations
│   │   ├── energy spectrum E(k)
│   │   └── structure functions
│   ├── 4.12 Compressible flow mathematics
│   │   ├── isentropic relations
│   │   ├── area–Mach relation
│   │   ├── Rankine–Hugoniot conditions
│   │   └── characteristic analysis
│   ├── 4.13 PDE classification
│   │   ├── elliptic, hyperbolic, parabolic
│   │   ├── well-posedness
│   │   └── boundary-layer asymptotics
│   ├── 4.14 Fourier methods
│   │   ├── Fourier transforms of fields
│   │   ├── spectral methods
│   │   └── Fourier series for periodic flows
│   ├── 4.15 Dimensional analysis
│   │   ├── Buckingham π theorem
│   │   ├── Reynolds-number scaling
│   │   └── similitude
│   └── 4.16 Numerical methods preview
│       ├── finite difference method
│       ├── finite volume method
│       ├── finite element method
│       ├── projection methods
│       └── LES and DNS overview
│
├── PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS
│   ├── 5.1 Continuity equation
│   │   ├── differential form
│   │   ├── integral form
│   │   └── incompressible limit
│   ├── 5.2 Momentum equation
│   │   ├── Cauchy form
│   │   ├── Navier–Stokes form
│   │   └── body-force terms
│   ├── 5.3 Energy equation
│   │   ├── total energy form
│   │   ├── internal energy form
│   │   ├── mechanical energy form
│   │   └── viscous dissipation
│   ├── 5.4 Euler equations
│   │   ├── inviscid limit
│   │   ├── Bernoulli equation (steady)
│   │   ├── Bernoulli equation (unsteady)
│   │   ├── Bernoulli equation (compressible)
│   │   └── Crocco's theorem
│   ├── 5.5 Navier–Stokes equations
│   │   ├── incompressible form
│   │   ├── compressible form
│   │   └── boundary conditions
│   ├── 5.6 Vorticity equation
│   │   ├── derivation
│   │   ├── Helmholtz–Kelvin theorems
│   │   └── viscous diffusion term
│   ├── 5.7 Circulation theorem
│   │   ├── Kelvin's circulation theorem
│   │   ├── Stokes' theorem link
│   │   └── vortex stretching interpretation
│   ├── 5.8 Constitutive relations
│   │   ├── Newtonian viscosity
│   │   ├── Fourier heat conduction
│   │   ├── Fickian diffusion
│   │   └── non-Newtonian preview
│   ├── 5.9 Compressible-flow equations
│   │   ├── ideal gas law
│   │   ├── speed of sound
│   │   ├── isentropic flow
│   │   └── Rankine–Hugoniot conditions
│   ├── 5.10 Relativistic hydrodynamics equations
│   │   ├── stress–energy tensor conservation
│   │   ├── ideal-gas equation of state
│   │   └── Taub adiabat
│   ├── 5.11 Interfacial equations
│   │   ├── Young–Laplace equation
│   │   └── capillary wave dispersion
│   ├── 5.12 Geophysical fluid equations
│   │   ├── shallow-water equations
│   │   └── quasi-geostrophic potential vorticity
│   └── 5.13 Equation catalog table
│       ├── every equation with symbols
│       ├── SI units
│       ├── assumptions
│       ├── validity domain
│       └── limiting cases
│
├── PART 6 — THEORETICAL FRAMEWORKS & MODELS
│   ├── 6.1 Continuum mechanics framework
│   ├── 6.2 Potential-flow theory
│   ├── 6.3 Viscous-flow theory
│   ├── 6.4 Boundary-layer theory
│   ├── 6.5 Linear stability theory
│   ├── 6.6 Turbulence theory hierarchy
│   │   ├── Reynolds-averaged Navier–Stokes (RANS)
│   │   ├── large-eddy simulation (LES)
│   │   └── direct numerical simulation (DNS)
│   ├── 6.7 Vortex methods and Lagrangian coherent structures
│   ├── 6.8 Compressible-flow theory
│   ├── 6.9 Geophysical fluid dynamics frameworks
│   │   ├── shallow-water equations
│   │   ├── quasi-geostrophic theory
│   │   └── primitive equations
│   ├── 6.10 Relativistic hydrodynamics framework
│   ├── 6.11 Interfacial and capillary hydrodynamics
│   ├── 6.12 Multiphase flow frameworks
│   ├── 6.13 Model hierarchy
│   └── 6.14 Framework comparison
│       ├── nesting and asymptotic matching
│   └── 6.15 When each framework fails
│
├── PART 7 — PHYSICAL PHENOMENA & MECHANISMS
│   ├── 7.1 Kinematic phenomena
│   │   ├── streamline topology
│   │   ├── stagnation points
│   │   └── recirculation zones
│   ├── 7.2 Hydrostatics
│   │   ├── pressure variation with depth
│   │   ├── manometry
│   │   ├── buoyancy and Archimedes principle
│   │   └── metacentric stability
│   ├── 7.3 Exact solutions
│   │   ├── Couette flow
│   │   ├── Poiseuille flow
│   │   ├── stagnation flow
│   │   ├── Rankine vortex
│   │   └── free-surface waves
│   ├── 7.4 Bernoulli phenomena
│   │   ├── Venturi effect
│   │   ├── Pitot tube
│   │   ├── efflux
│   │   └── cavitation inception
│   ├── 7.5 Drag and lift
│   │   ├── skin friction vs pressure drag
│   │   ├── d'Alembert paradox
│   │   ├── Kutta–Joukowski lift
│   │   └── circulation around airfoils
│   ├── 7.6 Vortex phenomena
│   │   ├── vortex shedding
│   │   ├── vortex street
│   │   ├── tip vortices
│   │   ├── starting vortex
│   │   └── vortex leapfrogging
│   ├── 7.7 Boundary layers
│   │   ├── laminar boundary-layer growth
│   │   ├── displacement thickness
│   │   ├── momentum thickness
│   │   ├── separation
│   │   └── turbulent boundary layers
│   ├── 7.8 Transition to turbulence
│   │   ├── Tollmien–Schlichting waves
│   │   ├── bypass transition
│   │   └── intermittency
│   ├── 7.9 Turbulence phenomenology
│   │   ├── energy cascade
│   │   ├── Kolmogorov scales
│   │   ├── intermittency
│   │   └── coherent structures
│   ├── 7.10 Hydrodynamic stability
│   │   ├── Rayleigh–Taylor instability
│   │   ├── Rayleigh–Benard convection
│   │   └── Kelvin–Helmholtz instability
│   ├── 7.11 Compressible phenomena
│   │   ├── shock waves
│   │   ├── expansion fans
│   │   ├── choking
│   │   ├── isentropic nozzle flow
│   │   └── Prandtl–Meyer expansion
│   ├── 7.12 Geophysical phenomena
│   │   ├── geostrophic balance
│   │   ├── Rossby waves
│   │   ├── Ekman layers
│   │   ├── upwelling
│   │   └── tides
│   ├── 7.13 Interfacial phenomena
│   │   ├── capillary waves
│   │   ├── meniscus rise
│   │   ├── contact-line motion
│   │   └── Marangoni convection
│   ├── 7.14 Cavitation and phase change
│   │   ├── cavitation inception
│   │   ├── bubble dynamics
│   │   └── boiling and condensation preview
│   ├── 7.15 Biophysical flows preview
│   │   ├── blood flow
│   │   ├── airway flow
│   │   └── microfluidics
│   ├── 7.16 Relativistic hydrodynamic phenomena preview
│   │   ├── relativistic shocks
│   │   └── blast waves
│   ├── 7.17 Plasma-fluid phenomena preview
│   │   ├── MHD waves
│   │   └── magnetic field advection
│
├── PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT
│   ├── 8.1 Historical experiments
│   │   ├── Torricelli barometer
│   │   ├── Pascal pressure experiments
│   │   ├── Bernoulli efflux
│   │   ├── Couette apparatus
│   │   └── Reynolds dye visualization
│   ├── 8.2 Pressure measurement
│   │   ├── manometers
│   │   ├── pressure transducers
│   │   ├── Pitot-static tubes
│   │   └── pressure-sensitive paint
│   ├── 8.3 Velocity measurement
│   │   ├── hot-wire and hot-film anemometry
│   │   ├── laser Doppler velocimetry
│   │   ├── particle image velocimetry
│   │   └── particle tracking velocimetry
│   ├── 8.4 Flow visualization
│   │   ├── dye injection
│   │   ├── smoke-wire
│   │   ├── schlieren and shadowgraph
│   │   ├── interferometry
│   │   └── oil-film interferometry
│   ├── 8.5 Boundary-layer and transition measurement
│   │   ├── Preston tubes
│   │   ├── hot-film sensors
│   │   └── skin-friction balances
│   ├── 8.6 Modern facilities
│   │   ├── wind tunnels
│   │   ├── water tunnels
│   │   ├── shock tubes
│   │   ├── rotating-cylinder apparatus
│   │   └── microgravity facilities
│   ├── 8.7 Measurement uncertainty
│   ├── 8.8 Benchmark experiments and validation data
│
├── PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS
│   ├── 9.1 Aerodynamics
│   │   ├── airfoils and wings
│   │   ├── drag reduction
│   │   ├── high-lift devices
│   │   └── rotorcraft
│   ├── 9.2 Hydraulics
│   │   ├── pipes and pumps
│   │   ├── turbines
│   │   ├── open-channel flow
│   │   ├── dams and spillways
│   ├── 9.3 Marine hydrodynamics
│   │   ├── ship resistance
│   │   ├── propellers
│   │   ├── hull design
│   │   └── cavitation erosion
│   ├── 9.4 Energy systems
│   │   ├── combustion chambers
│   │   ├── turbomachinery
│   │   ├── wind turbines
│   │   ├── hydroelectric power
│   │   └── nuclear coolant flow
│   ├── 9.5 Environmental and geophysical applications
│   │   ├── river flow
│   │   ├── sediment transport
│   │   ├── storm surge
│   │   └── ocean currents
│   ├── 9.6 Biomedical flows
│   │   ├── blood flow
│   │   ├── respiratory flow
│   │   ├── dialysis
│   │   └── drug delivery
│   ├── 9.7 Microfluidics and lab-on-chip
│   │   ├── capillary-driven flow
│   │   ├── droplet microfluidics
│   │   └── electrokinetics
│   ├── 9.8 Meteorology and climatology foundations
│   │   ├── atmospheric boundary layer
│   │   └── convection parameterization
│   ├── 9.9 Astrophysical fluid flows
│   │   ├── stellar winds
│   │   ├── accretion disks
│   │   ├── jets
│   │   └── supernova remnants
│   └── 9.10 Sports and biomechanics fluids
│       ├── swimming
│   │   ├── cycling
│   │   └── ball flight
│
├── PART 10 — ADVANCED & SPECIALIZED TOPICS
│   ├── 10.1 Non-Newtonian fluids
│   │   ├── shear-thinning fluids
│   │   ├── shear-thickening fluids
│   │   ├── viscoelastic fluids
│   │   └── Bingham plastics
│   ├── 10.2 Multiphase flows
│   │   ├── gas–liquid flows
│   │   ├── liquid–liquid flows
│   │   ├── particle-laden flows
│   │   └── slurry flows
│   ├── 10.3 Compressible-flow advanced topics
│   │   ├── transonic flow
│   │   ├── hypersonic real-gas effects
│   │   └── shock–boundary-layer interaction
│   ├── 10.4 Turbulence advanced topics
│   │   ├── intermittency
│   │   ├── coherent structures
│   │   ├── Lagrangian turbulence
│   │   └── turbulent combustion intro
│   ├── 10.5 Vortex dynamics advanced
│   │   ├── vortex reconnection
│   │   ├── thin vortex filaments
│   │   └── spiral vortices
│   ├── 10.6 Flow control
│   │   ├── active control
│   │   ├── plasma actuators
│   │   ├── riblets
│   │   └── compliant surfaces
│   ├── 10.7 Aeroacoustics preview
│   │   ├── Lighthill's analogy
│   │   └── jet noise
│   ├── 10.8 Magnetohydrodynamics preview
│   │   ├── ideal MHD equations
│   │   ├── Alfvén waves
│   │   └── dynamo action
│   ├── 10.9 Relativistic hydrodynamics advanced
│   │   ├── shock tubes
│   │   ├── blast waves
│   │   └── GRMHD intro
│   ├── 10.10 Interfacial advanced topics
│   │   ├── thin films
│   │   ├── lubrication theory
│   │   ├── Marangoni instabilities
│   │   └── wetting dynamics
│   ├── 10.11 Quantum fluids preview
│   │   ├── superfluid hydrodynamics
│   │   └── quantum turbulence
│   └── 10.12 Stochastic and data-driven turbulence modeling
│       ├── PDF methods
│       └── machine-learned closures
│
├── PART 11 — COMPARATIVE ANALYSIS & SCIENTIFIC RELATIONSHIPS
│   ├── 11.1 vs D09 Continuum Mechanics
│   ├── 11.2 vs D10 Acoustics
│   ├── 11.3 vs D06 Thermodynamics and D07 Statistical Mechanics
│   ├── 11.4 vs D01 Classical Mechanics
│   ├── 11.5 vs D37 Geophysics
│   ├── 11.6 vs D36 Plasma Physics
│   ├── 11.7 vs D16/D17 Relativity
│   ├── 11.8 vs D42 Computational Physics
│   ├── 11.9 vs D49/D50 Nonlinear Dynamics and Complex Systems
│   └── 11.10 Mathematical analogies and their limits
│
├── PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS
│   ├── 12.1 Turbulence closure problem
│   ├── 12.2 Navier–Stokes existence and smoothness
│   ├── 12.3 Transition to turbulence prediction
│   ├── 12.4 Intermittency and anomalous scaling
│   ├── 12.5 Wall-bounded turbulence and drag reduction
│   ├── 12.6 Multiphase and reacting flow closures
│   ├── 12.7 Microfluidic and rarefied-flow regimes
│   ├── 12.8 Relativistic and quantum hydrodynamics frontiers
│   ├── 12.9 Data-driven turbulence modeling
│   └── 12.10 Geophysical parameterization and predictability
│
├── PART 13 — REFERENCE & TECHNICAL ARCHIVE
│   ├── 13.1 Glossary (~250 terms)
│   ├── 13.2 Equation index
│   ├── 13.3 Symbol index
│   ├── 13.4 Physical constants used
│   ├── 13.5 SI units and conversions
│   ├── 13.6 Dimensionless-number reference table
│   ├── 13.7 Historical timeline
│   ├── 13.8 Key scientists table
│   ├── 13.9 Experimental facilities and databases
│   └── 13.10 Recommended textbooks
│
├── PART 14 — CRITICAL SCIENTIFIC SYNTHESIS
│   ├── 14.1 Intellectual achievements
│   ├── 14.2 Most powerful explanatory principles
│   ├── 14.3 Strongest experimentally verified results
│   ├── 14.4 Conceptual and mathematical limitations
│   ├── 14.5 Relationship to unresolved questions
│   └── 14.6 Future directions
│
└── PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE
    ├── 15.1 Primary sources
    ├── 15.2 Authoritative textbooks
    ├── 15.3 Review articles and monographs
    ├── 15.4 Historical and biographical sources
    ├── 15.5 Experimental data sources
    └── 15.6 Citation conventions
```

## ACTUAL MAPPING NOTE (added 2026-11-24, post-Inst-09)

No section drift: installments landed exactly on the planned part boundaries —
Inst-01→Parts 1+2a, Inst-02→2b–2c+3a, Inst-03→3b+4a, Inst-04→4b+5a,
Inst-05→5b+6, Inst-06→7a, Inst-07→7b, Inst-08→7c+8, Inst-09→Parts 9–15
(§§9.1–15.6 all covered). Word counts by true `wc -w`: cumulative 73,685
across 9 installments vs 75,000 target. Inst-09 measured 12,722 words —
above its ~8,000 estimate because Part 13's reference tables (glossary,
equation/symbol indices, constants, SI conversions, dimensionless-number
table, timeline, scientists table) carry heavy token density; earlier
installments ran under their estimates, so the cumulative total remains
within ~1.8% of target. Section-level subsection coverage matches the
hierarchical tree; §13.x archive items were delivered as condensed
reference tables rather than full prose expansions, consistent with the
installment's ~1,500-word Part-13 allocation being exceeded by table
content — flag for audit if subsection-level prose depth is required.
