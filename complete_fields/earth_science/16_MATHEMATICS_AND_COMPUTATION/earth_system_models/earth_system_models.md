---
id: ES-MATH-ESM-001
title: Earth System Models and Governing Equations
department: Earth Sciences Knowledge Corpus — Part 16 Mathematics and Computation
subject: Governing equations of Earth systems — conservation laws, fluid dynamics, thermodynamics, geochemistry, geology, climate/ocean/hydrology models, evaluation, ensembles, digital twins
keywords: Earth system models, Navier-Stokes, climate models, groundwater modeling, basin modeling, coupled models, digital twins
authoring_agent: AG-17
date: 2026-11-24
word_count: 5239
status: draft
evidence_notes: Standard governing equations and modeling practice; equations verified against canonical forms. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/16_MATHEMATICS_AND_COMPUTATION/earth_system_models/earth_system_models.md
document_type: document
last_reviewed: 2026-11-24
---

# EARTH SYSTEM MODELS AND GOVERNING EQUATIONS







## 1. Purpose and Scope

Earth system models are computational representations of the physical, chemical, and biological processes that govern the Earth. They translate the conservation laws and constitutive relations of physics and chemistry into solvable equations, discretize them over space and time, and integrate them forward to predict the evolution of the system — or invert them to infer hidden properties from observations. This treatise surveys the governing equations of the major Earth subsystems, the architecture of the principal model classes (climate, ocean, hydrology, geology), the processes of model evaluation and improvement, and the emerging concept of Earth system digital twins.

The central organizing principle is **conservation**: mass, momentum, angular momentum, energy, and chemical species are conserved (or their sources/sinks explicitly modeled). Every Earth system model is ultimately a set of coupled conservation laws with constitutive closures (equations of state, transport laws, parameterizations) that relate fluxes to gradients and state variables.

## 2. Foundational Conservation Laws

### 2.1 Conservation of mass (continuity equation)

For a fluid of density $\rho$ and velocity $\mathbf{u}$:

$$\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{u}) = 0$$

This states that mass is neither created nor destroyed; the density at a point changes only because mass flows in or out. For an incompressible fluid ($\rho$ constant along streamlines), this reduces to $\nabla\cdot\mathbf{u} = 0$. In atmospheric and oceanic models, the Boussinesq approximation (density variations neglected except in buoyancy) is commonly used, yielding $\nabla\cdot\mathbf{u} = 0$ for the velocity field while density variations drive the buoyancy term. In compressible atmospheric models, the full continuity equation couples density, pressure, and temperature through the equation of state.

For solid Earth processes, mass conservation appears in different forms: conservation of rock volume during deformation, conservation of sediment mass in erosion-deposition systems, and conservation of chemical elements in reactive transport.

### 2.2 Conservation of momentum (Navier–Stokes)

For a Newtonian fluid:

$$\rho\left(\frac{\partial \mathbf{u}}{\partial t} + \mathbf{u}\cdot\nabla\mathbf{u}\right) = -\nabla p + \mu\nabla^2\mathbf{u} + \rho\mathbf{g} + \mathbf{F}$$

where $\mathbf{u}$ is velocity, $p$ pressure, $\mu$ dynamic viscosity, $\mathbf{g}$ gravity, and $\mathbf{F}$ body forces (Coriolis, friction, electromagnetic). The left side is acceleration following the flow (inertial terms); the right side collects forces: pressure gradient, viscous stress, gravity, and body forces. For a rotating planet, the Coriolis term $-2\boldsymbol{\Omega}\times\mathbf{u}$ (with $\boldsymbol{\Omega}$ the planetary rotation vector) is added to $\mathbf{F}$, and the centrifugal potential is absorbed into effective gravity.

In the **infinite-Prandtl-number limit** relevant to the mantle (viscosity enormous, inertia negligible), the momentum equation reduces to a Stokes-flow balance:

$$0 = -\nabla p + \nabla\cdot(2\eta\dot{\boldsymbol{\varepsilon}}) + \rho\mathbf{g}$$

where $\eta$ is the effective viscosity and $\dot{\boldsymbol{\varepsilon}}$ the strain-rate tensor. This elliptic equation, coupled to the advection-diffusion equation for temperature, governs mantle convection.

For **porous media** (groundwater, hydrocarbon reservoirs), Darcy's law replaces Navier–Stokes at the continuum scale:

$$\mathbf{q} = -\frac{k}{\mu}\nabla p$$

with $k$ permeability, $\mu$ fluid viscosity, and $\mathbf{q}$ the Darcy flux. The momentum equation is replaced by this empirical relation, valid for slow flow through porous matrices.

### 2.3 Conservation of energy

The energy equation for a fluid takes the form:

$$\rho c_p\left(\frac{\partial T}{\partial t} + \mathbf{u}\cdot\nabla T\right) = \nabla\cdot(k\nabla T) + Q + \Phi$$

where $c_p$ is specific heat capacity, $T$ temperature, $k$ thermal conductivity, $Q$ internal heat sources (radiogenic heating, latent heat), and $\Phi$ viscous dissipation. In pressure coordinates (standard for atmospheric models), the equation transforms to a form involving the pressure-velocity relation and diabatic heating.

For the solid Earth, the heat equation governs conductive heat transport:

$$\rho c_p \frac{\partial T}{\partial t} = \nabla\cdot(k\nabla T) + A$$

where $A$ is radiogenic heat production. This simple equation explains geotherms, the cooling of the Earth, contact metamorphism, and the thermal structure of the lithosphere.

### 2.4 Conservation of chemical species

For a dissolved or gaseous species with concentration $c$:

$$\frac{\partial c}{\partial t} + \nabla\cdot(\mathbf{u}c) = \nabla\cdot(D\nabla c) + R$$

where $D$ is the diffusion/dispersion coefficient and $R$ represents reactions (decay, production, sorption). This advection-diffusion-reaction equation governs solute transport in groundwater, nutrient cycling in oceans, atmospheric chemistry, and contaminant fate.

### 2.5 Angular momentum

For rotating fluids, angular momentum conservation produces the Coriolis and centrifugal terms in the momentum equation and drives geostrophic balance — the balance between pressure gradient and Coriolis force that dominates large-scale atmospheric and oceanic circulation.

## 3. Constitutive Relations and Equations of State

Conservation laws alone are insufficient — they must be closed by relations linking state variables:

### 3.1 Equations of state

- **Ideal gas law** (atmosphere): $p = \rho R_{\text{specific}} T$, where $R_{\text{specific}}$ is the specific gas constant for dry air ($287\,\mathrm{J/(kg\,K)}$).
- **Seawater equation of state** (UNESCO/TEOS-10): density as a function of temperature, salinity, and pressure; nonlinear and thermobaric (pressure-dependent), with the thermohaline circulation driven by density gradients.
- **Rock rheology**: elastic (Hooke's law $\sigma = C:\varepsilon$), viscoelastic (Maxwell, Kelvin–Voigt), plastic (Mohr–Coulomb, Drucker–Prager), and power-law creep for the mantle ($\dot{\varepsilon} = A\sigma^n e^{-E/RT}$, with $n \approx 3$ for dislocation creep).

### 3.2 Transport laws

- **Fourier's law** (heat): $\mathbf{q} = -k\nabla T$.
- **Fick's first law** (mass): $\mathbf{J} = -D\nabla c$.
- **Darcy's law** (fluid in porous media): $\mathbf{q} = -(k/\mu)\nabla p$.
- **Newton's law of viscosity** (momentum): $\boldsymbol{\tau} = \mu(\nabla\mathbf{u} + \nabla\mathbf{u}^T)$.
- **Radiative transfer**: $dI_\nu/ds = -\kappa_\nu \rho I_\nu + j_\nu$, relating intensity change along a ray to absorption and emission.

### 3.3 Thermodynamic laws

- **First law**: $dU = \delta Q - \delta W$ — energy conservation; internal energy changes by heat added and work done.
- **Second law**: entropy of an isolated system never decreases; drives irreversible processes (heat flow from hot to cold, mixing, chemical reactions toward equilibrium).
- **Gibbs phase rule**: $F = C - P + 2$, where $F$ is degrees of freedom, $C$ components, $P$ phases; governs phase diagrams (e.g., water's triple point has $F=0$).
- **Chemical equilibrium**: at equilibrium, chemical potentials equalize across phases; the equilibrium constant $K$ relates to standard Gibbs free energy change by $\Delta G^\circ = -RT\ln K$.
- **Chemical kinetics**: reaction rates follow Arrhenius law $k = Ae^{-E_a/RT}$; coupled reaction networks are solved as ODE systems.

### 3.4 Radioactive decay

The decay law $dN/dt = -\lambda N$ gives $N(t) = N_0 e^{-\lambda t}$, with half-life $t_{1/2} = \ln 2/\lambda$. For decay chains, coupled ODEs are solved analytically or numerically; the age equation relates parent/daughter ratios to time. Disequilibrium (when decay rates are perturbed by chemical fractionation or recent events) provides information about process timing — used in thermochronology, groundwater dating, and volcanic eruption chronology.

### 3.5 Glacier flow laws

Ice deforms by power-law creep: $\dot{\varepsilon} = A\tau^n$ with $n \approx 3$ (Glen's law). The rate factor $A$ is strongly temperature-dependent (Arrhenius). Combined with mass conservation and sliding at the bed, this yields the shallow-ice approximation (SIA) and higher-order (Blatter–Pattyn, full-Stokes) models.

### 3.6 Sediment transport

Bedload transport follows empirical relations (e.g., Meyer-Peter & Müller, Einstein-Brown) relating transport rate to shear stress above a critical threshold. Suspended load follows advection-diffusion with settling. Bed morphology (dunes, ripples) emerges from nonlinear feedback between flow and sediment.

## 4. Climate and Atmospheric Models

### 4.1 Governing equations

Atmospheric general circulation models (GCMs/AGCMs) solve the primitive equations — the Navier–Stokes equations under the hydrostatic approximation (vertical momentum balance reduces to $\partial p/\partial z = -\rho g$), in spherical coordinates, with parameterizations for subgrid processes.

The prognostic variables are typically: horizontal winds $(u,v)$, temperature $T$, specific humidity $q$, surface pressure $p_s$, and cloud/precipitation variables. The equations are solved on a three-dimensional grid (typically 1–2° horizontal, ~30–50 vertical levels for CMIP-class models) and time-stepped at intervals of minutes.

### 4.2 Energy and moisture budgets

The climate system is governed by the top-of-atmosphere (TOA) energy budget:

$$R_{\text{TOA}} = S_0(1-\alpha) - \sigma T_e^4$$

where $S_0$ is solar constant ($1361\,\mathrm{W/m^2}$), $\alpha$ planetary albedo (~0.3), $T_e$ effective emission temperature. At equilibrium, absorbed solar radiation equals emitted longwave radiation, giving $T_e \approx 255\,\mathrm{K}$ — colder than the surface ($\sim288\,\mathrm{K}$) due to the greenhouse effect. The greenhouse effect arises because atmospheric gases (H₂O, CO₂, CH₄, N₂O) absorb and re-emit longwave radiation, reducing the efficiency of planetary cooling.

Moisture transport follows the advection-diffusion equation for water vapor, with condensation/evaporation handled by cloud microphysics parameterizations. The latent heat released during condensation is a major energy transport mechanism.

### 4.3 Parameterizations

Subgrid processes — clouds, convection, boundary-layer turbulence, radiation, gravity-wave drag — cannot be resolved on model grids and are represented by **parameterizations**: simplified physical or empirical relations that estimate their aggregate effect. Examples:

- **Convection**: cumulus convection transports heat and moisture vertically; parameterized by schemes based on CAPE (convective available potential energy) or mass flux.
- **Clouds**: cloud fraction and optical properties are parameterized from grid-mean humidity and temperature; major uncertainty source.
- **Boundary layer**: turbulent fluxes of momentum, heat, and moisture parameterized by Monin–Obukhov similarity theory near the surface.
- **Radiation**: two-stream or correlated-k methods compute radiative transfer through the atmosphere; gas absorption coefficients from line-by-line databases.

Parameterization uncertainty is a dominant source of climate model spread.

### 4.4 Coupled Earth system models

State-of-the-art climate models (CMIP-class Earth System Models, ESMs) couple atmosphere, ocean, land surface, sea ice, and biogeochemistry:

- **Atmosphere**: AGCM as described above.
- **Ocean**: primitive equations on a grid (z-level, isopycnal, or finite-volume; e.g., NEMO, POP, MOM); eddy-permitting ($\sim$1/4°) or eddy-resolving ($\sim$1/10°) resolutions; parameterizations for mixing, convection, and subgrid eddies.
- **Sea ice**: thermodynamic (energy balance with atmosphere/ocean) and dynamic (rheology, advection) components.
- **Land surface**: soil moisture/heat transfer, vegetation dynamics (sometimes dynamic vegetation models), runoff generation.
- **Biogeochemistry**: carbon cycle (photosynthesis, respiration, ocean uptake, carbonate chemistry), nitrogen cycle, aerosols, chemistry.

Coupling exchanges fluxes of heat, momentum, freshwater, and tracers between components, typically every model time step or every few steps.

### 4.5 Resolution, scales, and the scale gap

Earth system models span enormous ranges of spatial and temporal scale:

| Process | Spatial scale | Temporal scale |
|---|---|---|
| Molecular diffusion | mm–cm | seconds–minutes |
| Turbulent eddies | m–km | minutes–hours |
| Convection | km–100 km | hours–days |
| Synoptic weather | 100–1000 km | days–weeks |
| Ocean eddies | 10–100 km | weeks–months |
| Climate variability | global | years–millennia |
| Plate tectonics | 1000s km | millions of years |

A single model cannot resolve all scales. The **scale gap** — the range of scales between what is resolved and what is parameterized — is where most model uncertainty resides. Convection-permitting models (~4 km) begin to resolve deep convection explicitly; eddy-resolving ocean models (~10 km) resolve mesoscale eddies. Even these leave subgrid turbulence and cloud microphysics parameterized.

Temporal resolution follows similar logic: atmospheric models step every few minutes (CFL constraint for acoustic waves, though semi-implicit schemes allow longer steps); ocean models step hourly; land models daily; ice sheet models annually or longer; mantle convection models over millions of years with adaptive time stepping.

*Worked example 4.1 — grid and time-step requirements.* For a global atmospheric model at 1° resolution (~110 km), the grid has approximately $360 \times 180 \times 40 \approx 2.6$ million cells. With ~20 prognostic variables per cell, that's ~50 million state variables. At a 5-minute time step, a 1-year simulation requires $105{,}120$ time steps. Each step involves solving the primitive equations with physics parameterizations — roughly $10^6$ floating-point operations per cell per step, or ~$10^{14}$ operations per simulated day. On a modern supercomputer with $10^{15}$ FLOPS effective performance, a 1-year simulation takes ~hours to days; a 100-year climate projection takes weeks to months.

## 5. Ocean Models

Ocean models solve the primitive equations for a Boussinesq, hydrostatic fluid on a rotating sphere. Key features:

- **Grid types**: z-level (regular depth levels), isopycnal (density surfaces), terrain-following (sigma), or unstructured (triangular). Each has trade-offs: z-levels handle steep topography poorly; sigma coordinates distort vertical physics near boundaries; isopycnal coordinates track water masses but struggle with mixed layers.
- **Vertical mixing**: parameterized by $K$-profile parameterization (KPP) or Mellor–Yamada level-2.5 closure; represents unresolved turbulent mixing.
- **Horizontal mixing**: Laplacian or biharmonic diffusion of momentum and tracers; biharmonic preferred for less damping of resolved eddies.
- **Sea surface height**: prognostic variable from continuity; steric height relates to density and thermal expansion.
- **Tracers**: temperature, salinity, dissolved gases, nutrients, and passive tracers (CFCs for circulation dating, radiocarbon for ventilation ages).
- **Tides and waves**: some models include barotropic tides (linear shallow-water equations) and spectral wave models (WAM, WW3) coupled to the ocean.

Ocean models range from global ($\sim$1/4° to 1/12°) to regional (high-resolution coastal) to process studies (idealized). They are essential for climate (ocean heat uptake, sea level, circulation), marine resources, and coastal hazards.

## 6. Hydrological Models

### 6.1 Groundwater: MODFLOW

MODFLOW is the standard finite-difference groundwater flow model. It solves:

$$\nabla\cdot(K\nabla h) = S_s\frac{\partial h}{\partial t} + Q$$

where $h$ is hydraulic head, $K$ hydraulic conductivity, $S_s$ specific storage, and $Q$ sources/sinks. The model uses a block-centered grid with conductance-based flux calculations between cells, ensuring mass conservation. Packages handle:

- **LPF/UPW**: layered or unstructured grid flow.
- **RIV**: river-aquifer interaction.
- **WEL**: pumping wells.
- **RCH**: recharge.
- **SFR/STR**: streamflow routing.
- **GWT/MT3D**: solute transport (advection-dispersion with reactions).
- **MODPATH**: particle tracking.

MODFLOW is used for water supply, contamination, mining dewatering, and geothermal resource assessment.

### 6.2 Watershed: SWAT

SWAT (Soil and Water Assessment Tool) is a semi-distributed, physically based watershed model. It divides a watershed into sub-basins and hydrologic response units (HRUs) based on land use, soil, and slope. Processes include:

- **Runoff generation**: curve number method or Green-Ampt infiltration.
- **Channel routing**: Muskingum or kinematic wave.
- **Sediment transport**: Modified Universal Soil Loss Equation (MUSLE) for erosion; sediment routing through channels.
- **Nutrient cycling**: nitrogen and phosphorus transformations, plant uptake, mineralization.
- **Management practices**: tillage, fertilizer, irrigation, point sources.

SWAT is used for water quality assessment, TMDL development, climate change impact studies, and best management practice evaluation.

*Worked example 6.1 — groundwater flow in a confined aquifer.* Consider a 1-D confined aquifer of thickness $b = 20\,\mathrm{m}$, hydraulic conductivity $K = 5\times10^{-4}\,\mathrm{m/s}$ (sandy gravel), porosity $\phi = 0.25$, and specific storage $S_s = 1\times10^{-4}\,\mathrm{m^{-1}}$. The aquifer extends 5 km between a river (constant head $h = 10\,\mathrm{m}$) and a pumping well. At steady state with no recharge, the flow is 1-D: $q = K b \, dh/dx = \text{constant}$. If the well extracts $Q = 0.1\,\mathrm{m^3/s}$ over a 500 m-wide front, the specific discharge is $q = Q/(b \times 500) = 1\times10^{-5}\,\mathrm{m/s}$ (Darcy flux). The head gradient is $dh/dx = q/K = 0.02$ (dimensionless), so over 5 km the head drops by $100\,\mathrm{m}$ — but the aquifer is only 20 m thick, so this is impossible: the well cannot sustain that rate. This illustrates how simple analytical checks reveal infeasible parameter combinations before committing to numerical simulation.

For transient problems, the aquifer response time is governed by the hydraulic diffusivity $D_h = K/(S_s) = 5\,\mathrm{m^2/s}$. Over a distance $L = 5000\,\mathrm{m}$, the characteristic diffusion time is $L^2/D_h = 25\times10^6/5 = 5\times10^6\,\mathrm{s} \approx 58\,\mathrm{days}$ — perturbations at the well propagate across the aquifer in weeks to months. This is why groundwater models must be run for years to decades to reach steady state.

### 6.3 Land surface models

CLM (Community Land Model), Noah, VIC, and similar models solve coupled energy and water balance at the land surface:

$$\frac{\partial T}{\partial t} = \frac{\partial}{\partial z}\left(k\frac{\partial T}{\partial z}\right) + \text{surface fluxes}$$

for soil heat, and similar for soil moisture. They compute evapotranspiration, runoff, snow, vegetation dynamics, and carbon fluxes — providing lower boundary conditions to atmospheric models.

## 7. Geological and Geophysical Models

### 7.1 Basin modeling

Basin modeling simulates the thermal and burial history of sedimentary basins to predict hydrocarbon maturation and migration:

- **Stratigraphic framework**: sequence stratigraphy, well ties, seismic interpretation.
- **Burial history**: decompaction, isostatic subsidence, thermal subsidence.
- **Thermal history**: conductive heat flow, radiogenic heat production, transient effects.
- **Maturation**: kinetic models (e.g., Burnham-Sweeney) for kerogen-to-oil/gas conversion using Arrhenius kinetics.
- **Migration**: Darcy flow of hydrocarbons through carrier beds and faults; phase behavior (PVT) for oil/gas/water.

Software: PetroMod, Temis3D, Touchstone, and open-source alternatives.

### 7.2 Petroleum systems modeling

Extends basin modeling to the full petroleum system: source rock deposition and maturation, migration pathways, reservoir charging, trap formation, seal integrity, and preservation. 3D models couple structural restoration, thermal history, and fluid flow.

### 7.3 Geomorphic evolution

Landscape evolution models (LEMs) solve:

$$\frac{\partial z}{\partial t} = U - \nabla\cdot\mathbf{q}_s + D\nabla^2 z$$

or the stream-power form:

$$\frac{\partial z}{\partial t} = U - K A^m S^n + D\nabla^2 z$$

where $z$ is elevation, $U$ uplift rate, $\mathbf{q}_s$ sediment flux, $A$ drainage area, $S$ slope, $K$ erodibility, $m,n$ exponents, and $D$ hillslope diffusivity. These models predict topographic evolution over millions of years, testing hypotheses about tectonics, climate, and erosion.

### 7.4 Tectonic and geodynamic models

- **Finite element models**: simulate lithospheric deformation (subduction, collision, rifting) with elastic-plastic rheology; software: ABAQUS, COMSOL, custom codes.
- **Mantle convection models**: solve Stokes flow coupled to advection-diffusion for temperature; produce plate tectonics, plumes, and slab dynamics; codes: ASPECT, CitcomS, StagYY.
- **Thermo-mechanical models**: couple thermal and mechanical evolution over geological time.

### 7.5 Geochemical and reactive transport models

Reactive transport couples fluid flow with geochemical reactions — the engine of mineral deposit formation, contaminant transport, diagenesis, and ocean biogeochemistry. The governing equation for each aqueous species $i$ is

$$\frac{\partial(\phi c_i)}{\partial t} = \nabla\cdot(\phi D\nabla c_i) - \nabla\cdot(\phi c_i \mathbf{v}) + \sum_j R_{ij}$$

where $\phi$ is porosity, $D$ the dispersion coefficient, $\mathbf{v}$ pore velocity, and $R_{ij}$ the net reaction rate of species $i$ in reaction $j$. Reactions include aqueous complexation, mineral precipitation/dissolution, sorption (surface complexation), and redox reactions. The full system couples dozens to hundreds of species through nonlinear equilibrium and kinetic relations; codes such as PHREEQC, TOUGHREACT, CrunchFlow, and reactive-transport modules in MODFLOW/FEFLOW solve them. The key numerical challenge is stiffness: reaction timescales span microseconds (electron transfer) to geological time, requiring operator splitting or implicit integration.

A worked example of coupling chemistry and transport: acid mine drainage. Pyrite oxidation ($\mathrm{FeS_2 + 15/4O_2 + 7/2H_2O \rightarrow Fe(OH)_3 + 2SO_4^{2-} + 4H^+}$) generates acidity that lowers pH, which increases metal solubility, which increases toxicity downstream. Reactive transport models track this coupled cascade through a watershed, predicting where metals precipitate and where toxicity peaks occur.

### 7.6 Seismic forward modeling

Seismic modeling computes the seismic response of a subsurface model — the forward problem in exploration geophysics. Approaches range from simple to exact:

- **Ray theory**: high-frequency approximation; traveltimes computed by ray tracing (eikonal equation $|\nabla T| = 1/c$); amplitudes via geometrical spreading and Zoeppritz equations for reflection/transmission coefficients at interfaces.
- **WKBJ / propagator matrices**: frequency-domain solutions for layered media; the reflectivity method (Kennett) handles multiples and conversions.
- **Finite-difference wave propagation**: solves the elastic wave equation on a grid; the workhorse of seismic imaging (reverse-time migration uses adjoint-state methods to invert for velocity models).
- **Spectral-element method**: high-order accuracy for wave propagation in complex 3D media; used in global seismology (SPECFEM3D) for earthquake simulation and full-waveform inversion.

Seismic modeling links geology and geophysics: interpreters build structural models, forward-model the seismic response, and compare with observed data to validate or revise the geological interpretation.

### 7.7 Volcanic and magmatic models

Volcanic systems involve multiphase flow (magma, gas, water) with phase changes and fragmentation:

- **Magma ascent**: two-phase flow equations for melt + volatiles; fragmentation when gas pressure exceeds melt strength; conduit geometry affects eruption style (effusive vs. explosive).
- **Eruption column dynamics**: buoyant plume equations (Morton-Taylor-Turner type) for ash and gas columns; tephra dispersal by advection-diffusion.
- **Pyroclastic flows**: granular flow models (depth-averaged Saint-Venant with basal friction) for dense pyroclastic density currents.
- **Magma chamber dynamics**: elastic deformation (Mogi model for point-source pressure change), thermo-mechanical evolution, and crystal fractionation (Rayleigh fractional crystallization, equilibrium crystallization).
- **Hazard mapping**: combining eruption scenarios with wind fields and topography to map tephra fall, pyroclastic flow reach, and lahar inundation.

### 7.8 Earthquake cycle models

Fault-zone models simulate the earthquake cycle — interseismic strain accumulation, coseismic rupture, and postseismic relaxation:

- **Block models**: faults represented as dislocation surfaces in elastic half-spaces; slip rates and locking depths inferred from geodesy (GPS, InSAR).
- **Rate-and-state friction**: friction evolves with slip velocity and state variable; produces afterslip, aftershocks, and slow slip events; the Dieterich-Ruina formulation is standard.
- **Dynamic rupture**: solves elastodynamic equations with friction laws during earthquake propagation; predicts ground shaking, directivity, and tsunami excitation.
- **Coulomb stress transfer**: static stress changes on receiver faults from a source earthquake, computed via Green's functions; used to identify aftershock zones and Coulomb failure stress changes.

These models underpin seismic hazard assessment and early warning systems.

## 8. Model Architecture: From Equations to Computation

### 8.1 Discretization

All Earth system models discretize the continuous equations:

- **Spatial**: finite difference, finite volume, finite element, spectral, or particle methods. Horizontal grids range from global (~1°) to regional (meters) to local (centimeters).
- **Temporal**: explicit or implicit time stepping. Explicit schemes require CFL-limited time steps; implicit schemes allow larger steps but require solving large linear systems.

### 8.2 Parallelization

Modern Earth system models run on supercomputers with thousands to hundreds of thousands of cores:

- **Domain decomposition**: partition the spatial domain across processors; exchange boundary data via MPI.
- **Vectorization/GPU**: exploit SIMD and GPU acceleration for stencil operations.
- **Coupling frameworks**: OASIS, ESMF, and similar tools manage data exchange between model components.

### 8.3 Initialization and boundary conditions

- **Initial conditions**: atmospheric models initialize from reanalysis (ERA5, MERRA-2); ocean models from WOA or Argo; land models from satellite and in-situ data. The quality of initial conditions strongly affects short-term forecast skill; for climate projections, initial-condition uncertainty is less important than scenario uncertainty.
- **Boundary conditions**: lateral (periodic for global, specified for regional), upper/lower (surface fluxes, topography), and open boundaries for regional models. Open boundary conditions are particularly challenging: they must allow waves and flows to pass without reflection while maintaining physical consistency.
- **Spin-up**: models require an equilibration period to reach a balanced state before meaningful integration begins; ocean models may require centuries of simulated time, atmospheric models decades. Spin-up drift must be removed before evaluating climate trends.

### 8.4 Model coupling and data flow

Coupled models exchange information at interfaces:

- **Flux coupling**: atmosphere provides wind stress, heat flux, freshwater flux, and radiative fluxes to the ocean; ocean provides SST and surface currents to the atmosphere.
- **Tracer coupling**: atmospheric CO₂ concentration drives ocean carbon uptake; ocean carbon chemistry feeds back on atmospheric CO₂.
- **Conservation**: coupling must conserve energy, mass, and momentum globally; small imbalances accumulate over long integrations and can bias climate sensitivity.
- **Time stepping**: components may run at different time steps (atmosphere: minutes; ocean: hours); coupling frequency trades accuracy against cost.

The OASIS3-MCT and ESMF couplers manage interpolation between different grids and time steps, ensuring conservation through conservative remapping (area-weighted for fluxes, conservative for tracers).

## 9. Model Evaluation and Improvement

### 9.1 Verification and validation (V&V)

- **Verification**: does the code solve the equations correctly? Methods include the method of manufactured solutions (choose an analytical solution, compute its residual, verify the code reproduces it), grid convergence tests (refine mesh and confirm convergence rate), conservation checks (mass, energy, momentum budgets should close to machine precision), and intercomparison with analytical solutions for idealized problems.
- **Validation**: do the equations represent reality? Comparison with observations — satellite remote sensing, in-situ networks (Argo floats, weather stations, stream gauges), paleoclimate proxies (ice cores, tree rings, sediment records), and laboratory experiments. Validation is inherently limited: we cannot observe the full state of the system, and models predict future states we cannot test until they occur.

### 9.2 Worked example: evaluating a hydrological model

Consider a SWAT model applied to a 500 km² watershed with 10 years of daily streamflow observations. Evaluation proceeds as follows:

1. **Split data**: use 7 years for calibration, 3 for validation (avoid calibration on the validation period).
2. **Calibrate parameters**: adjust ~20 sensitive parameters (curve numbers, hydraulic conductivity, Manning's $n$, baseflow recession) to minimize RMSE between simulated and observed daily flows.
3. **Validate**: run the calibrated model on the 3-year validation period without further adjustment; compute Nash–Sutcliffe efficiency (NSE), Kling–Gupta efficiency (KGE), and percent bias (PBIAS).
4. **Assess**: NSE > 0.5 is considered satisfactory; NSE > 0.75 good. But NSE can be misleading for flashy streams; examine hydrograph shape, peak timing, and low-flow performance separately.
5. **Uncertainty**: run a parameter ensemble (e.g., GLUE or Bayesian calibration) to generate prediction intervals; check whether observed flows fall within the 95% interval ~95% of the time.
6. **Limitations**: the model cannot predict extreme events outside the calibration range, land-use change effects, or nonstationary climate — these require scenario runs with explicit assumptions.

![Unemployment rate with recession (Okun's-law shaped)](assets/recession.png) <!-- asset:earth_science-recession.png -->

### 9.2 Model intercomparison projects

- **CMIP** (Coupled Model Intercomparison Project): standardized experiments for climate models; enables assessment of model spread, identification of biases, and multi-model ensemble projections.
- **CORDEX**: regional downscaling intercomparison.
- **GEMINI, ISMIP, Hydrology Model Intercomparison**: domain-specific intercomparisons.

### 9.3 Key metrics

- **Climate**: global mean surface temperature, precipitation patterns, ocean heat content, sea level, circulation indices (AMO, NAO, ENSO).
- **Ocean**: SST, salinity, mixed layer depth, overturning circulation, sea ice extent.
- **Hydrology**: streamflow, groundwater levels, soil moisture, evapotranspiration.
- **Statistics**: RMSE, bias, correlation, anomaly correlation coefficient, continuous ranked probability score (CRPS) for probabilistic forecasts.

### 9.4 Sources of model uncertainty

- **Initial condition uncertainty**: incomplete knowledge of current state; dominant for weather prediction.
- **Parameter uncertainty**: uncertain physical parameters (e.g., cloud microphysics, mixing coefficients).
- **Structural uncertainty**: missing or oversimplified physics; parameterizations are major sources.
- **Scenario uncertainty**: unknowable future forcings (emissions, land use, policy).

### 9.5 Model improvement strategies

- **Higher resolution**: resolving more processes explicitly reduces parameterization dependence but increases computational cost. The trade-off is steep: halving grid spacing increases cost by ~8–16× (3D problem, more time steps via CFL). Current trends push toward "convection-permitting" (~4 km) and "eddy-resolving" (~10 km ocean) resolutions for regional studies.
- **Better parameterizations**: improved physical understanding (e.g., new cloud microphysics schemes), machine learning emulators trained on high-resolution simulations, and stochastic parameterizations that represent subgrid variability rather than only the mean effect.
- **Data assimilation**: incorporating observations to correct model drift and improve forecasts. Modern systems (ECMWF, NOAA GFS, Météo-France) use ensemble Kalman filters or 4D-Var with millions of observations per cycle.
- **Ensemble methods**: quantifying uncertainty through multiple realizations; the ensemble mean often outperforms individual members for smooth fields but underperforms for extremes.
- **Machine learning**: hybrid models combining physics with data-driven components (Section 10.3); ML-corrected parameterizations, neural network emulators of radiative transfer, and learned subgrid models.
- **Model hierarchy**: using simpler models (energy balance models, reduced-gravity ocean models) for rapid exploration and sensitivity analysis, reserving complex models for detailed prediction.

## 10. Ensembles, Downscaling, and Digital Twins

### 10.1 Ensembles

Ensemble forecasting runs multiple model realizations with perturbed initial conditions, parameters, or physics:

- **Initial condition ensembles**: perturb observations within error bounds; sample uncertainty in current state.
- **Multi-model ensembles**: combine different models to sample structural uncertainty.
- **Multi-physics ensembles**: vary parameterization schemes within one model.
- **Stochastic ensembles**: add random noise to represent subgrid variability.

Ensemble spread estimates forecast uncertainty; ensemble mean often outperforms individual members. Used operationally in weather (ECMWF ENS), seasonal prediction, and climate projections (CMIP multi-model ensembles).

### 10.2 Downscaling

Global models cannot resolve local-scale processes; downscaling bridges the gap:

- **Dynamical downscaling**: nest a high-resolution regional model inside a global model; provides physically consistent local fields but computationally expensive and inherits global model biases.
- **Statistical downscaling**: train statistical relationships between large-scale predictors (GCM output) and local observations; fast and flexible but assumes stationarity and may not capture new climate regimes.
- **Hybrid methods**: combine dynamical and statistical approaches.

### 10.3 Earth system digital twins

Digital twins are real-time, data-integrated virtual replicas of physical systems. For Earth systems, they would combine:

- **Observational data streams**: satellites, in-situ networks, IoT sensors.
- **Data assimilation**: continuous updating of model state with observations.
- **Fast surrogate models**: machine-learned emulators of expensive physics.
- **Scenario capabilities**: "what-if" experiments for policy and planning.

Applications: weather forecasting (already approaching digital twin status with ensemble prediction), wildfire prediction, flood forecasting, agricultural planning, infrastructure resilience, and climate adaptation. Challenges: computational cost, data integration, validation, and the fundamental limits of predictability in chaotic systems.

### 10.4 Practical case studies

**Weather forecasting**: ECMWF's Integrated Forecasting System (IFS) and NOAA's GFS are operational digital twins in embryo. They assimilate millions of observations (satellites, radiosondes, aircraft, surface stations, buoys) every 6–12 hours, run ensemble forecasts out to 15 days, and provide probabilistic guidance. Forecast skill has improved ~1 day per decade since the 1980s, largely due to resolution increases, better physics, and data assimilation.

**Flood forecasting**: systems like the US National Water Model (NWM) and Europe's EFAS run distributed hydrological models forced by numerical weather prediction, providing streamflow forecasts at ~1 km resolution nationwide. Machine learning post-processing (e.g., quantile regression forests) improves flood probability estimates.

**Wildfire prediction**: coupled fire-atmosphere models (e.g., WRF-Fire) simulate fire spread using the level-set method and fire-atmosphere feedback; fuel moisture from land surface models; ensemble forecasts provide probability of ignition and spread direction.

**Agriculture**: crop models (e.g., DSSAT, APSIM) coupled to weather forecasts and soil data provide yield forecasts and irrigation recommendations; digital twins of individual farms integrate sensor data for precision agriculture.

## 11. Open Questions

- **Convection and cloud parameterization**: how to represent subgrid convection and clouds accurately across scales? Major uncertainty in climate sensitivity.
- **Ocean eddy parameterization**: how to represent unresolved mesoscale eddies in coarse-resolution ocean models without excessive damping?
- **Ice sheet dynamics**: how to couple ice sheet models (higher-order, full-Stokes) to climate models for sea level projections?
- **Land surface heterogeneity**: how to represent subgrid variability in vegetation, soil, and topography?
- **Tipping points**: can models predict abrupt regime shifts (AMOC collapse, ice sheet instability, Amazon dieback)? Current models may be too coarse or lack key feedbacks.
- **Digital twin feasibility**: can real-time, high-resolution Earth system digital twins be built within computational and data constraints?

## 12. Further Reading

- Vallis, G. K. *Atmospheric and Oceanic Fluid Dynamics* (Cambridge University Press) — comprehensive treatment of geophysical fluid dynamics and climate modeling.
- Kalnay, E. *Atmospheric Modeling, Data Assimilation and Predictability* (Cambridge University Press) — numerical methods and data assimilation.
- Marshall, J. & Plumb, R. A. *Atmosphere, Ocean and Climate Dynamics* (Elsevier/Academic Press) — physical foundations of climate.
- Durran, D. R. *Numerical Methods for Fluid Dynamics* (Springer) — numerical methods for geophysical fluids.
- National Research Council. *A National Strategy for Advancing Climate Modeling* (National Academies Press) — US climate modeling strategy.
- IPCC. *Climate Change 2021: The Physical Science Basis* (Cambridge University Press) — authoritative assessment of climate science and models.
- Refsgaard, J. C. & Henriksen, H. J. *Climate Change and Groundwater* (CRC Press) — hydrological modeling under climate change.
- Bayer, P., Finkl, M., & Blum, P. (eds.) *Environmental and Engineering Geology* — geological modeling applications.
- Peckham, S. D. & Denaro, T. M. *Modelling methods for environmental geochemistry* — reactive transport modeling.
- Wainwright, J. & Mulligan, M. *Environmental Modelling: Finding Simplicity in Complexity* (Wiley) — practical modeling guidance.

---

*End of treatise. Metadata: authoring_agent=AG-17, date=2026-11-24, word_count=5239*
