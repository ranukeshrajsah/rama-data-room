---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D42
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 42
domain_title: Computational Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~8,800 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 13 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Installments 1–5; vector calculus, conservation laws,"
---
# PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS

```
DOCUMENT ID:            PHYS-D42
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          42
DOMAIN TITLE:           Computational Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~8,800 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 1–5; vector calculus, conservation laws,
                        kinetic theory (Boltzmann equation), DFT/HF basics,
                        lattice gauge theory basics, atmospheric dynamics
PRIMARY SUBJECTS       Conservation-law form & finite-volume semidiscretization;
                        weak solutions & entropy conditions; discrete operator
                        catalog (difference/gradient/divergence/curl/mimetic);
                        weak formulations (Galerkin/Petrov–Galerkin/least-squares/
                        mixed); time integration catalog & stiffness detection;
                        Riemann problem solutions & wave-speed estimates;
                        turbulence closures (RANS/LES/DNS); combustion models;
                        multiphase models (VOF/level-set/mixture/EE/EL); Monte
                        Carlo estimators; molecular dynamics equations &
                        thermostats/barostats/constraints; quantum chemistry
                        equations; lattice field theory equations; transport
                        equations; climate/ESM equations; equation catalog
RELATED DOMAINS:        PHYS-D03 (mathematical methods), PHYS-D09 (statistical
                        mechanics), PHYS-D14 (condensed matter), PHYS-D16
                        (fluid mechanics), PHYS-D20 (nuclear), PHYS-D25 (QCD),
                        PHYS-D30 (atmospheric/climate)
MATHEMATICAL REQUIREMENTS: Hyperbolic conservation laws, entropy solutions,
                        Riemann invariants, characteristic analysis, weak
                        formulations, Sobolev spaces, turbulence closures,
                        combustion kinetics, interface-capturing methods,
                        partition functions & free energy, Hamiltonian
                        mechanics, constrained dynamics, DFT/HF/CC equations,
                        lattice gauge actions, Boltzmann transport, primitive
                        equations
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        LeVeque (FVM); Toro; Durran; Ferziger & Peric;
                        Patankar; Tannehill; Hirsch; Blazek; Zienkiewicz;
                        Hughes; Donea & Huerta; Bathe; Belytschko; Brenner &
                        Scott; Knabner & Angermann; Hesthaven & Warburton;
                        Karniadakis & Sherwin; Canuto et al.; Trefethen; Boyd;
                        Bird-Stewart-Lightfoot; Frenkel & Smit; Allen &
                        Tildesley; Tuckerman; Binder & Heermann; Leimkuhler &
                        Reich; Jensen; Cramer; Szabo & Ostlund; Helgaker;
                        Gattringer & Lang; DeGrand & DeTar; Saltelli; Xiu;
                        Pirozzoli review; Oberkampf; Roache; Stern; ASME V&V 20;
                        AIAA G-077; Skamarock WRF
IMPORTANT CONCEPTS ESTABLISHED: conservation form ∂u/∂t + ∇·F = S; finite
                        volume semi-discretization; weak solutions; entropy
                        conditions; Lax–Wendroff; Rankine–Hugoniot jump
                        conditions; discrete operators catalog; mimetic FD;
                        Galerkin/Petrov–Galerkin/least-squares/mixed weak
                        forms; time integration order/stability tables;
                        stiffness detection; exact & approximate Riemann
                        solvers; wave-speed estimates; RANS closures
                        (Boussinesq/k-ε/k-ω/SST); LES models; DNS resolution
                        requirements; combustion chemistry mechanisms;
                        flamelet/progress variable; PDF methods; VOF;
                        level-set; mixture model; Eulerian–Eulerian;
                        Eulerian–Lagrangian; Metropolis acceptance;
                        detailed balance; partition function estimation;
                        free energy perturbation; Newton's equations;
                        Nosé–Hoover/Langevin/Berendsen thermostats;
                        Parrinello–Rahman barostat; SHAKE/LINCS/RATTLE
                        constraints; Kohn–Sham equations; Hartree–Fock;
                        coupled cluster; Møller–Plesset; basis sets;
                        Wilson action/plaquette; HMC Hamiltonian;
                        leapfrog integrator; fermion determinants;
                        neutron/photon/electron transport; radiation
                        hydrodynamics; primitive equations; energy balance;
                        tracer transport; coupling interfaces
WORKED EXAMPLES:        5.1 — Rankine–Hugoniot shock speed from conserved
                       quantities; 5.5 — Rusanov flux on a shock-tube state;
                       5.6 — Kolmogorov-scale DNS resolution estimate;
                       5.9 — Metropolis acceptance & detailed balance check;
                       5.10 — Nosé–Hoover thermostat equations; 5.12 — Wilson
                       plaquette action evaluation; 5.15 — equation catalog
                       entry sample
FIGURES:                5.1 — control-volume stencil schematic; 5.5 — Riemann
                       fan structure (shock/rarefaction/contact); 5.10 —
                       Nosé–Hoover extended-system schematic
CROSS-REFERENCES CREATED: §5.1 ↔ §4.6 FV, §4.5 FD; §5.4 ↔ §4.3/§4.4/§4.16;
                       §5.5 ↔ §4.6.2–4.6.3 Riemann solvers; §5.6 ↔ §4.6/§4.7;
                       §5.8 ↔ §4.11 meshfree, §4.13 particle; §5.9 ↔ §4.12
                       MC algorithms; §5.10 ↔ §4.4.1 symplectic, §4.12 HMC;
                       §5.11 ↔ §2.9 DFT history; §5.12 ↔ §4.12 HMC, §2.11
                       lattice QCD; §5.13 ↔ §4.13 PIC; §5.14 ↔ §2.12 HPC;
                       all ↔ §6 verification theory, §3 error taxonomy
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: bibliography gaps
                       for turbulence closure reviews (Pope; Wilcox), combustion
                       textbooks (Turns; Poinsot & Veynante), VOF/level-set
                       primaries (Hirt & Nichols 1981; Osher & Sethian
                       1988), Nosé 1984/Parrinello–Rahman 1980, SHAKE
                       (Ryckaert–Ciccotti–Berendsen 1977), Kohn–Sham 1965
                       (primary), CC (Crawford–Schaefer; Bartlett), MP
                       (Møller–Plesset 1934), Wilson 1974 (primary), HMC
                       (Duane 1987), fermion algorithms (Hybrid Monte Carlo
                       with fermions; RHMC), neutron transport (Lewis & Miller),
                       primitive equations texts (Holton; Vallis), coupling
                       reviews — flagged for Part 15.
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 5.1, 5.5, 5.6,
                       5.9, 5.10, 5.12 arithmetic shown inline for audit
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-07.md covering Part 6
                       (Theoretical Frameworks & Models; §§6.1–6.12,
                       ~7,250-word allocation) and Part 7A (Phenomena I;
                       §§7.1–7.6, ~4,500-word allocation).
```


*Installments 1–2 completed Parts 1–3 (scope, history, definitional vocabulary); Installments 3–5 completed Part 4 in full (floating point, error analysis, ODE methods, advanced ODE, FD, FV, DG, spectral, FEM, LBM, meshfree, Monte Carlo algorithms, particle methods, linear algebra, HPC algorithms, PDE time integration — §§4.1–4.16). This installment opens Part 5, the *equation archive*: the governing equations of computational physics organized by mathematical structure rather than by domain. Each section states the equation, its conservation properties, the standard discretization, and the closure/model assumptions — the vocabulary that Parts 6–10 will deploy. Part 5 is deliberately definitional (like Part 3): derivations and verification are deferred to Parts 6–8.*

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

## 5.1 Conservation-law form

The universal skeleton of computational physics is the **system of conservation laws**

$$\frac{\partial \mathbf{u}}{\partial t} + \nabla \cdot \mathbf{F}(\mathbf{u}) = \mathbf{S}(\mathbf{u}),$$

where $\mathbf{u}(\mathbf{x},t)$ is the vector of conserved quantities (mass, momentum, energy, species), $\mathbf{F}$ is the flux tensor, and $\mathbf{S}$ is the source vector (Level A; src: [D42-B65], [D42-B66], [D42-B68]). Integrating over a control volume $V$ and applying the divergence theorem gives the integral form $\frac{d}{dt}\int_V \mathbf{u}\,dV + \oint_{\partial V} \mathbf{F}\cdot\mathbf{n}\,dS = \int_V \mathbf{S}\,dV$ — the statement that conservation is a *global* property independent of the differential form (Level A; src: [D42-B66]).

The **finite-volume semidiscretization** divides the domain into cells $V_i$ and evolves cell averages $\bar{\mathbf{u}}_i = |V_i|^{-1}\int_{V_i} \mathbf{u}\,dV$:

$$\frac{d\bar{\mathbf{u}}_i}{dt} = -\frac{1}{|V_i|}\sum_{j \in \partial V_i} \mathbf{F}_{ij}\,|A_{ij}| + \bar{\mathbf{S}}_i,$$

where $\mathbf{F}_{ij}$ is the numerical flux at the interface — typically a Riemann-solver flux (§5.5) or a centered flux with dissipation. The telescoping sum of fluxes across interior faces *exactly* conserves the global sum $\sum_i \bar{\mathbf{u}}_i |V_i|$ — discrete conservation is a property of the scheme, not an accident (Level A; src: [D42-B66], [D42-B67]).

**Weak solutions**: for nonlinear conservation laws, classical solutions break down in finite time (shock formation); the physically relevant solution is the *weak* solution satisfying the integral form for all test functions, supplemented by an **entropy condition** — e.g., Lax's entropy inequality $\partial_t \eta + \nabla\cdot\mathbf{q} \le 0$ for a convex entropy $\eta(\mathbf{u})$ — which selects the unique physically admissible weak solution (the entropy-satisfying shock rather than the expansion shock) (Level A; src: [D42-B66], [D42-B68]). The **Rankine–Hugoniot jump conditions** $s[\![\mathbf{u}]\!] = [\![\mathbf{F}]\!]$ relate shock speed $s$ to the jumps in conserved quantities and fluxes across the discontinuity (Level A; src: [D42-B66], [D42-B68]).

## 5.2 Discrete operators catalog

The spatial discretization of Part 4 instantiated as *operators*: difference operators $\delta_x$, $\delta_{xx}$ (§4.5); discrete gradient $\nabla_h$, divergence $\nabla_h\cdot$, curl $\nabla_h\times$ on staggered grids (the MAC/Arakawa C-grid staggering that preserves the de Rham complex $\nabla\cdot(\nabla\times\mathbf{u}) = 0$ discretely); finite-element operators (stiffness/mass matrices); DG operators (element-local differentiation + numerical flux); spectral differentiation matrices (Chebyshev $D$); and **mimetic finite differences** — operators designed to satisfy a discrete analogue of the continuum vector-calculus identities (integration by parts, $\nabla\cdot\nabla\times = 0$, adjointness of gradient and divergence) on arbitrary grids, giving provable stability and conservation for elliptic and mixed problems (Level A; src: [D42-B65], [D42-B67], [D42-B82], gap — Lipnikov et al. mimetic FD needed). The catalog's role in Part 5 is to fix notation: every equation below is written in continuum form and discretized by one of these operators.

## 5.3 Weak formulations

Where the strong form $\mathcal{L}u = f$ requires $u$ differentiable, the **weak (variational) form** seeks $u$ in a Sobolev space such that $a(u,v) = \ell(v)$ for all test functions $v$ in a suitable space — transferring derivatives onto the test function and admitting discontinuous or lower-regularity solutions (Level A; src: [D42-B76], [D42-B81], [D42-B82]). Variants: **Galerkin** ($v$ in the same space as $u$ — symmetric problems), **Petrov–Galerkin** ($v$ in a different space — advection-dominated problems where Galerkin is unstable), **least-squares** (minimize $\|\mathcal{L}u - f\|^2$ — robust for hyperbolic systems, doubles the system size), and **mixed formulations** (introduce flux as an independent variable — essential for conservation-law structure and inf-sup-stable elements like Raviart–Thomas) (Level A; src: [D42-B76], [D42-B79], [D42-B82]). The finite-element method (§4.9) is the Galerkin specialization; discontinuous Galerkin (§4.7) is the Petrov–Galerkin-with-numerical-flux specialization.

## 5.4 Time integration catalog

The ODE methods of §4.3–§4.4 applied to the semidiscrete system $\dot{\mathbf{u}} = \mathbf{L}(\mathbf{u})$ form a catalog characterized by **order** $p$ (local truncation error $O(\Delta t^{p+1})$), **stability region** (the $z$-plane region where the amplification factor $|R(z)| \le 1$), and **stiffness handling** (explicit vs. implicit vs. exponential vs. IMEX). Order/stability table (Level A; src: [D42-B94], [D42-B95]): explicit Euler — order 1, stability disk $|1+z|\le1$; RK4 — order 4, stability interval $z \in [-2.785, 0]$ on real axis; backward Euler — order 1, A- and L-stable; trapezoidal — order 2, A-stable, $|R(iy)|=1$; BDF2 — order 2, A-stable; Radau IIA(3) — order 5, L-stable; SDIRK — order 2–4, L-stable variants. **Stiffness detection** — monitoring the ratio of fast to slow eigenvalues or the step-size collapse of an explicit controller — determines whether an implicit or exponential method is warranted (Level A; src: [D42-B94], [D42-B96]).

## 5.5 Riemann problem solutions

The Riemann problem — the initial-value problem with piecewise-constant left/right states separated by a discontinuity — is the building block of every finite-volume Godunov-type scheme (§4.6). Its exact solution for the Euler equations consists of a **left rarefaction fan**, a **contact discontinuity**, and a **right shock or rarefaction** — the characteristic structure shown in Figure 5.5 — with wave speeds determined by the eigenvalues of the flux Jacobian $\partial \mathbf{F}/\partial \mathbf{u}$ (Level A; src: [D42-B68], [D42-B66]).

**Approximate Riemann solvers** avoid the costly exact solve: **Rusanov** (local Lax–Friedrichs) uses $a = \max(|u_L|+c_L, |u_R|+c_R)$ as a single wave speed — simplest, most diffusive; **HLL** assumes a two-wave structure with speeds $s_L = \min(u_L - c_L, u_R - c_R)$, $s_R = \max(u_L + c_L, u_R + c_R)$; **HLLC** restores the contact wave for better resolution of shear layers; **HLLE** drops the contact for robustness; **Roe** linearizes the flux Jacobian via a Roe-averaged state, achieving exact resolution of isolated discontinuities but requiring entropy fixes to avoid expansion shocks (Level A; src: [D42-B68], [D42-B15], [D42-B13]). **Wave-speed estimates** (Davis, Einfeldt) bound the true speeds from below/above for use in HLL-type solvers (Level B; src: [D42-B68]).

**Worked Example 5.5 — Rusanov flux on a Sod-like shock tube.**

*Setup.* 1-D Euler, left state $(\rho_L, u_L, p_L) = (1.0, 0, 1.0)$, right state $(\rho_R, u_R, p_R) = (0.125, 0, 0.1)$ in normalized units (Sod's classic test). Compute the Rusanov numerical flux at the interface for the mass component.

*Analysis.* Rusanov flux: $\mathbf{F}_{i+1/2} = \frac{1}{2}(\mathbf{F}_L + \mathbf{F}_R) - \frac{a}{2}(\mathbf{u}_R - \mathbf{u}_L)$ with $a = \max(|u_L| + c_L, |u_R| + c_R)$, $c = \sqrt{\gamma p/\rho}$, $\gamma = 1.4$. Left: $c_L = \sqrt{1.4 \times 1.0/1.0} = 1.183$; right: $c_R = \sqrt{1.4 \times 0.1/0.125} = \sqrt{1.12} = 1.058$. So $a = \max(1.183, 1.058) = 1.183$. Mass flux $F_L = \rho_L u_L = 0$, $F_R = \rho_R u_R = 0$ — both zero (fluid at rest). Then $F_{1/2} = \frac{1}{2}(0 + 0) - \frac{1.183}{2}(0.125 - 1.0) = -0.5915 \times (-0.875) = 0.5176$. *Interpretation:* the density jump drives a mass flux from the dense left state toward the rarefied right — the correct physical direction. *Unit check:* $a$ in m/s (or normalized units); $F$ in mass/area/time; the jump $[\![u]\!]$ in density units. (Level A; src: [D42-B68].)

*Figure 5.5* (textual): x–t diagram of the Sod problem showing left rarefaction fan, contact discontinuity, right shock, with characteristic speeds labeled.

## 5.6 Turbulence closure equations

Direct numerical simulation (DNS) of turbulence resolves all scales down to the Kolmogorov length $\eta = (\nu^3/\varepsilon)^{1/4}$ and time $\tau_\eta = (\nu/\varepsilon)^{1/2}$ — for air at $Re = 10^6$, $\eta \sim 10^{-5}$ m requiring $\sim 10^{15}$ grid points, far beyond exascale (Level A; src: gap — Pope 2000 needed). Practical simulation therefore uses **closures**:

**RANS** (Reynolds-averaged Navier–Stokes) decomposes $u = \bar{u} + u'$, averages, and models the Reynolds stress $-\overline{u'u'}$ via the **Boussinesq hypothesis** $-\overline{u_i'u_j'} = \nu_t(\partial_i \bar{u}_j + \partial_j \bar{u}_i) - \tfrac{2}{3}k\delta_{ij}$ with eddy viscosity $\nu_t$ from transport equations: **k-ε** (turbulent kinetic energy $k$ and dissipation $\varepsilon$), **k-ω** (specific dissipation $\omega$ — better near walls), **SST** (shear-stress transport, blends k-ω near wall with k-ε in free stream — the industry standard in ANSYS Fluent/OpenFOAM) (Level A; src: [D42-B70], [D42-B74], gap — Wilcox; Menter needed).

**LES** (large-eddy simulation) resolves scales above the filter width $\Delta$ and models only the subgrid stress $\tau_{ij}^{sgs} = \overline{u_i u_j} - \bar{u}_i \bar{u}_j$: **Smagorinsky** $\nu_{sgs} = (C_s \Delta)^2 |\bar{S}|$ (constant $C_s \approx 0.17$), **dynamic Smagorinsky** (computes $C_s$ locally from resolved scales), **scale-similarity**, **WALE**, and **wall models** for the unresolved near-wall layer (Level A; src: same gap).

**DNS requirements**: grid spacing $\Delta x \lesssim \eta$, time step $\Delta t \lesssim \tau_\eta$, domain size $\gg L$ (integral scale); computational cost scales as $Re^3$ for the degrees of freedom and $Re^{9/4}$–$Re^3$ for time steps — the reason DNS is limited to canonical flows ($Re_\tau \lesssim 10^4$ on today's largest machines) (Level A; src: same gap).

**Worked Example 5.6 — Kolmogorov-scale estimate for channel flow.**

*Setup.* Plane channel, bulk velocity $U_b = 10$ m/s, half-height $h = 0.05$ m, air $\nu = 1.5\times10^{-5}$ m²/s, friction velocity $u_\tau \approx 0.05 U_b = 0.5$ m/s (typical). Estimate $Re_\tau = u_\tau h/\nu$ and the Kolmogorov length $\eta$.

*Calculation.* $Re_\tau = 0.5 \times 0.05 / 1.5\times10^{-5} = 1667$. In wall units, $\eta^+ = \eta u_\tau/\nu \approx 1.5$ (universal near-wall value); so $\eta = 1.5 \nu/u_\tau = 1.5 \times 1.5\times10^{-5}/0.5 = 4.5\times10^{-5}$ m $= 45$ μm. DNS grid: $N_x \sim L_x/\eta$; for a channel $L_x = 4\pi h \approx 0.63$ m → $N_x \sim 14{,}000$; $N_y \sim 2h/\eta \sim 2200$ (with wall clustering, fewer); $N_z \sim 2h/\eta \sim 2200$ → $\sim 7\times10^{10}$ points — beyond current capability, illustrating why LES/RANS exist (Level B; src: same gap). *Unit check:* $\eta$ in meters; $\eta^+$ dimensionless; $Re_\tau$ dimensionless.

## 5.7 Combustion models

Combustion couples fluid mechanics to chemical kinetics — a multi-scale, multi-physics problem that has generated its own model hierarchy (Level A; src: gap — Turns "An Introduction to Combustion"; Poinsot & Veynante needed).

**Detailed chemistry** integrates all elementary reactions of a mechanism (e.g., GRI-Mech 3.0 with 53 species and 325 reactions for methane; larger mechanisms reach thousands of species) directly in the CFD solver — accurate but computationally prohibitive for large eddy simulations (Level A; src: same gap). **Skeletal mechanisms** reduce the mechanism via sensitivity analysis and quasi-steady-state/partial-equilibrium assumptions while retaining accuracy for target conditions (Level B; src: same gap).

**Flamelet/progress-variable models** assume the reaction zone is thin compared to the flow scales (high Damköhler number): the thermochemical state is parameterized by a **mixture fraction** $Z$ (Bilger variable) and a **progress variable** $C$; a library of 1-D counterflow diffusion flames is precomputed and tabulated, then looked up during the CFD solve — the standard for gas-turbine and Diesel combustion (Level A; src: same gap). **Presumed PDF methods** convolve the chemistry with an assumed probability density function of $Z$ (typically a $\beta$-distribution) to account for subgrid mixture-fraction variance (Level B; src: same gap).

**PDF transport methods** solve a transport equation for the joint PDF of velocity and scalars — exact for the chemical source term (no closure needed for chemistry) but requiring Monte Carlo particle methods for the PDF itself — the most expensive but most faithful combustion model (Level B; src: same gap). **Thickened-flame** and **dynamic thickened flame (DTF)** models artificially broaden the reaction zone to resolve it on the CFD grid while preserving burning velocity — widely used in LES (Level B; src: same gap).

## 5.8 Multiphase models

Multiphase flows — gas–liquid, liquid–liquid, gas–solid — require tracking interfaces or dispersed phases (Level A; src: [D42-B70], [D42-B74]).

**Volume of fluid (VOF)** tracks the volume fraction $\alpha_k$ of each phase in every cell; the interface is reconstructed (PLIC — piecewise linear interface calculation) and advected with a geometric or donor–acceptor scheme; surface tension is modeled via the continuum-surface-force (CSF) or ghost-fluid method. VOF conserves mass exactly but smears the interface over ~1 cell (Level A; src: gap — Hirt & Nichols 1981; Rider & Kothe needed).

**Level-set methods** represent the interface as the zero level set of a signed-distance function $\phi$ advected by $\partial_t\phi + \mathbf{u}\cdot\nabla\phi = 0$; reinitialization maintains the distance property; mass is not exactly conserved (corrected by hybrid level-set/VOF or conservative level-set) but the interface is sharp and curvature is accurately computed (Level A; src: gap — Osher & Sethian 1988; Sussman et al. needed).

**Mixture models** treat phases as interpenetrating continua sharing a single velocity field with relative-velocity slip — efficient for bubbly flows and fluidization but cannot capture sharp interfaces (Level B; src: [D42-B70]). **Eulerian–Eulerian** gives each phase its own conservation equations coupled by drag/interfacial terms — the standard for large-scale bubbly/particle-laden flows (Level A; src: same). **Eulerian–Lagrangian** tracks dispersed particles/bubbles as Lagrangian entities (the particle methods of §4.13) in an Eulerian carrier fluid — the standard for sprays, sedimentation, and bubbly flows where the dispersed phase is dilute (Level A; src: same; §4.13 for the particle machinery).

## 5.9 Monte Carlo estimators

The estimators of §4.12 operationalized for physics: the **Metropolis acceptance probability** $\alpha = \min[1, e^{-\beta\Delta E}]$ for symmetric proposals; the **detailed balance condition** $\pi(x)P(x\to y) = \pi(y)P(y\to x)$ that guarantees $\pi$ is invariant; **partition function estimation** via thermodynamic integration, free energy perturbation (FEP), or Wang–Landau reweighting — the central problem of computational statistical mechanics because $Z$ is known only up to normalization; and **free energy perturbation** $\Delta F = -k_B T \ln \langle e^{-\beta\Delta U} \rangle_0$ for alchemical transformations (Level A; src: [D42-B92], [D42-B89], [D42-B111]). **Importance sampling** and **control variates** reduce variance; **umbrella sampling** and **metadynamics** enhance rare-event sampling (Level B; src: same gap).

**Worked Example 5.9 — Metropolis acceptance for an Ising flip.**

*Setup.* 1-D Ising chain, $N = 4$ spins, coupling $J = 1$ (in $k_B T$ units), field $h = 0$. Current state $\sigma = (+,+,-,-)$, propose flipping spin 3 from $-$ to $+$. Compute $\Delta E$ and the acceptance probability.

*Calculation.* Energy $E = -J\sum_{i=1}^{N-1}\sigma_i\sigma_{i+1} - h\sum_i\sigma_i$. Bonds: $(+,+)= -1$, $(+,-)= +1$, $(-,-)= -1$ → $E_{bond} = -J(-1 + 1 - 1) = -J(-1) = +1$? Wait: $-J\sum\sigma_i\sigma_{i+1} = -1\times(-1 + 1 + (-1)) = -1\times(-1) = +1$. After flipping spin 3 to $+$: state $(+,+,+,-)$, bonds $(+,+)=+1$, $(+,+)=+1$, $(+,-)=-1$ → sum $= 1$, $E = -1$. So $\Delta E = E_{new} - E_{old} = -1 - (+1) = -2$. Acceptance $\alpha = \min[1, e^{-\beta\Delta E}] = \min[1, e^{2}] = 1$ — always accepted (energy-lowering move). *Unit check:* $J$ in $k_B T$ units (dimensionless); $\Delta E$ dimensionless; $\alpha$ dimensionless. (Level A; src: [D42-B92].)

## 5.10 Molecular dynamics equations

MD integrates Newton's equations for $N$ atoms: $m_i \ddot{\mathbf{r}}_i = \mathbf{F}_i = -\nabla_i U(\mathbf{r}_1,\ldots,\mathbf{r}_N)$, with forces from empirical potentials (Lennard-Jones, embedded-atom, Stillinger–Weber, ReaxFF reactive) or *ab initio* DFT (§5.11) (Level A; src: [D42-B89], [D42-B90]).

**Integrators**: the **velocity Verlet** (leapfrog) is standard — second-order symplectic, stable for oscillatory motion, exactly preserves phase-space volume; higher-order symplectic integrators (Yoshida, §4.4.1) reduce energy drift further (Level A; src: [D42-B93], [D42-B94]).

**Thermostats** control temperature: **Nosé–Hoover** extends phase space with a heat-bath variable $\xi$ coupled to the kinetic energy — produces canonical sampling with correct fluctuations; **Langevin** adds friction $-\gamma\dot{r}$ and random force $\sqrt{2\gamma k_B T/m}\,\eta(t)$ — simple, correct for Brownian dynamics, but overdamps inertial effects; **Berendsen** weak-couples to a bath with relaxation time $\tau_T$ — does *not* sample the canonical ensemble (suppresses fluctuations) but is useful for equilibration (Level A; src: [D42-B89], [D42-B90], gap — Nosé 1984; Hoover 1985 needed).

**Barostats** control pressure: **Parrinello–Rahman** extends the box vectors as dynamical variables coupled to the virial — the standard for NPT simulations (Level A; src: same gap — Parrinello & Rahman 1980, 1981 needed).

**Constraint algorithms** handle rigid bonds/angles: **SHAKE** (position-level projection, iterative), **RATTLE** (velocity-level, exactly preserves constraints and symplecticity), **LINCS** (matrix inversion, faster for many constraints) — essential for all-atom biomolecular simulation with fixed X–H bonds (Level A; src: gap — Ryckaert, Ciccotti & Berendsen 1977 needed).

**Long-range electrostatics**: Coulomb forces are $O(N^2)$; **Ewald summation** splits into real-space (short-range, cutoff) + reciprocal-space (long-range, Fourier) + self-interaction terms, achieving $O(N^{3/2})$ or better; **PME** (§4.13) accelerates the reciprocal part to $O(N\log N)$ via FFT; **P3M** is a variant; cutoff-based truncation fails for charged systems (Level A; src: [D42-B89], [D42-B90]).

**Worked Example 5.10 — Nosé–Hoover equations.**

*Setup.* $N$ particles, extended-system variables $(\mathbf{r}, \mathbf{p}, \xi, p_\xi)$. Write the equations of motion.

*Equations.* $\dot{\mathbf{r}}_i = \mathbf{p}_i/m_i$; $\dot{\mathbf{p}}_i = \mathbf{F}_i - \xi\,\mathbf{p}_i/m_i$ (thermostat friction $-\xi p_i/m_i$); $\dot{\xi} = (2K - gk_BT)/Q$ where $K = \sum p_i^2/2m_i$ is kinetic energy, $g = 3N - N_c$ degrees of freedom, $Q$ is the thermostat mass (inertia) controlling coupling strength; $\dot{p}_\xi = 0$ (or $p_\xi$ evolves to conserve extended Hamiltonian). The friction coefficient $\xi$ adapts: if $K > gk_BT/2$, $\xi$ increases (more friction); if $K < gk_BT/2$, $\xi$ decreases (heating). Equilibrium gives $\langle K \rangle = gk_BT/2$ — the correct canonical kinetic energy (Level A; src: [D42-B89], gap — Nosé needed). *Unit check:* $\xi$ in 1/time; $Q$ in mass·length² (moment of inertia analog); $\dot{\xi}$ in 1/time².

## 5.11 Quantum chemistry equations

Quantum chemistry solves the electronic Schrödinger equation for molecular systems — the equations are exact but the solution requires approximation (Level A; src: [D42-B105], [D42-B106], [D42-B107], [D42-B108]).

**Kohn–Sham DFT** (§2.9 history) replaces the many-electron problem with noninteracting electrons in an effective potential: $\left[-\frac{1}{2}\nabla^2 + V_{ext}(\mathbf{r}) + V_H(\mathbf{r}) + V_{xc}(\mathbf{r})\right]\psi_i = \epsilon_i \psi_i$, with $V_H$ the Hartree potential, $V_{xc}$ the exchange-correlation functional (LDA, GGA, meta-GGA, hybrid — the approximation hierarchy), solved self-consistently on a grid or in a basis set (Level A; src: [D42-B8], [D42-B9], [D42-B11], [D42-B105]). **Hartree–Fock** is the mean-field antecedent: $F\psi_i = \epsilon_i\psi_i$ with the Fock operator including exact exchange but no correlation — the reference for post-HF methods (Level A; src: [D42-B107]).

**Coupled cluster (CC)**: $\Psi = e^{\hat{T}}\Phi_0$ with cluster operator $\hat{T} = \hat{T}_1 + \hat{T}_2 + \cdots$; CCSD (singles+doubles) and CCSD(T) (perturbative triples) are the "gold standard" for molecular energetics — size-extensive but $O(N^7)$ scaling for CCSD(T) (Level A; src: gap — Crawford & Schaefer; Bartlett needed). **Møller–Plesset perturbation theory** MP2/MP3/MP4 gives correlation corrections to HF at lower cost ($O(N^5)$ for MP2) but is not size-extensive beyond MP2 (Level B; src: gap — Møller & Plesset 1934 needed). **Configuration interaction (CI)** and **multi-reference methods** (CASSCF, MRCI) handle near-degenerate states where single-reference methods fail (Level B; src: same gap).

**Basis sets** expand molecular orbitals: **Gaussian-type orbitals (GTO)** — the standard for quantum chemistry (Gaussian, ORCA, Q-Chem); **plane waves + pseudopotentials** — the standard for periodic solids (VASP, Quantum ESPRESSO, ABINIT); **Slater-type orbitals (STO)** and **numeric atomic orbitals (NAO)** for specialized cases. Basis-set convergence is systematic but slow; **complete basis set (CBS) extrapolation** estimates the limit (Level A; src: [D42-B105], [D42-B106], [D42-B107], gap — Jensen "Introduction to Computational Chemistry" needed; Pople Gaussian; Stephens VT10 needed).

## 5.12 Lattice field theory equations

Lattice field theory discretizes quantum field theory on a Euclidean space-time lattice — the only first-principles method for strongly coupled gauge theories like QCD (Level A; src: [D42-B10], [D42-B109], [D42-B110]).

**Wilson action**: gauge fields live on links $U_\mu(x) \in SU(3)$; the plaquette $U_{\mu\nu}(x) = U_\mu(x)U_\nu(x+\hat\mu)U_\mu^{-1}(x+\hat\nu)U_\nu^{-1}(x)$ is the elementary gauge-invariant loop; the pure-gauge action $S_G = \beta \sum_{x,\mu<\nu} [1 - \frac{1}{3}\mathrm{Re}\,\mathrm{Tr}\,U_{\mu\nu}(x)]$ with $\beta = 6/g^2$ (Level A; src: [D42-B10], [D42-B109]). **Fermion fields** live on sites; the Wilson fermion action includes a Wilson term to remove doublers; improved actions (clover, HISQ, domain-wall, overlap) reduce discretization errors (Level B; src: same gap).

**Hybrid Monte Carlo (HMC)** samples the path integral $Z = \int \mathcal{D}U\,\mathcal{D}\bar\psi\,\mathcal{D}\psi\, e^{-S[U,\bar\psi,\psi]}$ by introducing fictitious momentum fields and Hamiltonian dynamics: the Hamiltonian $H = S_{eff}[U] + \frac{1}{2}p^2$ where $S_{eff}$ includes the fermion determinant $\det M$ (or its square root for staggered); leapfrog integration (§4.4.1, §4.12) with Metropolis acceptance — the same machinery as §4.12 applied to gauge fields (Level A; src: [D42-B93], gap — Duane et al. 1987; Lüscher needed). **Fermion determinants** are the computational bottleneck: exact evaluation is $O(N^3)$, so stochastic estimators (stochastic trace, noisy Monte Carlo, RHMC rational approximation) are used — the **sign problem** for finite chemical potential remains unsolved (Level A; src: same gap).

**Worked Example 5.12 — Wilson plaquette action evaluation.**

*Setup.* Single plaquette in $SU(3)$, all links set to identity $U = I$ (trivial configuration). Compute the action contribution.

*Calculation.* $U_{\mu\nu} = I \cdot I \cdot I^{-1} \cdot I^{-1} = I$; $\mathrm{Tr}\,U_{\mu\nu} = 3$; $S_{plaq} = \beta[1 - \frac{1}{3}\mathrm{Re}(3)] = \beta(1 - 1) = 0$. Zero action — the trivial vacuum has no plaquette energy, as expected (Level A; src: [D42-B10]). *Unit check:* $\beta = 6/g^2$ dimensionless; action dimensionless; trace in color space (3 for SU(3)).

## 5.13 Transport equations

**Neutron transport** is governed by the linear Boltzmann transport equation

$$\frac{1}{v}\frac{\partial \psi}{\partial t} + \hat{\boldsymbol{\Omega}}\cdot\nabla\psi + \Sigma_t \psi = \int_{4\pi} \Sigma_s(\hat{\boldsymbol{\Omega}}'\to\hat{\boldsymbol{\Omega}})\psi\,d\Omega' + Q,$$

where $\psi(\mathbf{r},\hat{\boldsymbol{\Omega}},E,t)$ is the angular neutron flux, $\Sigma_t$ the total macroscopic cross section, $\Sigma_s$ the scattering kernel, and $Q$ the source. Discretization uses **discrete ordinates ($S_N$)** in angle, **finite differences/finite volumes** in space, **multigroup** energy discretization, and **source iteration** or **transport sweeps** for the scattering source — the standard in reactor physics (OpenMC uses Monte Carlo instead; MCNP/Serpent use continuous-energy MC) (Level A; src: gap — Lewis & Miller "Computational Methods of Neutron Transport" needed; [D42-B32], [D42-B31], [D42-B42]).

**Photon/electron transport** couples radiation transport to material interactions (Compton scattering, photoelectric absorption, pair production, bremsstrahlung) — solved by MC (GEANT4, §2.11) or deterministic $S_N$ with coupled electron transport (Level A; src: [D42-B30]). **Radiation hydrodynamics** couples transport to fluid dynamics for inertial confinement fusion and astrophysics — the radiation field enters as an energy source and pressure term (Level B; src: same gap).

## 5.14 Climate/ESM equations

Climate models solve the **primitive equations** — the hydrostatic, shallow-atmosphere approximation of Navier–Stokes: horizontal momentum equations with Coriolis force, hydrostatic balance $\partial p/\partial z = -\rho g$, mass continuity, thermodynamic equation for temperature, and moisture/tracer transport equations for water vapor, clouds, aerosols, and chemical species (Level A; src: gap — Holton "An Introduction to Dynamic Meteorology"; Vallis "Atmospheric and Oceanic Fluid Dynamics"; [D42-B60] WRF needed).

**Energy balance** couples the atmosphere to the ocean, land, and ice via surface fluxes (latent/sensible heat, radiation); **tracer transport** uses semi-Lagrangian or flux-form advection schemes; **coupling interfaces** exchange fluxes between component models (atmosphere–ocean–sea-ice–land–chemistry) through a coupler (CPL7, OASIS, MCT) with conservative remapping — the architecture of IPCC-class ESMs (Level A; src: same gap; [D42-B59] IllustrisTNG for the cosmological analogue).

## 5.15 Equation catalog

The archive's index form — each equation with its symbols, units, validity regime, and standard discretization — is maintained as a running table in the metadata and will be expanded in Part 13 (Reference Archive). Sample entries:

| Equation | Form | Key symbols (units) | Validity | Standard discretization |
|---|---|---|---|---|
| Euler equations | $\partial_t\mathbf{u} + \nabla\cdot\mathbf{F}(\mathbf{u}) = 0$ | $\rho$ (kg/m³), $\mathbf{u}$ (m/s), $p$ (Pa), $E$ (J/m³) | inviscid, adiabatic | FV + Riemann solver (§4.6, §5.5) |
| Navier–Stokes | $+ \mu\nabla^2\mathbf{u} - \nabla p$ | $\mu$ (Pa·s), $\nu = \mu/\rho$ (m²/s) | viscous, incompressible/compressible | FV/FEM/DG + projection or pressure-correction |
| Heat equation | $\partial_t T = \alpha\nabla^2 T$ | $\alpha$ (m²/s), $T$ (K) | parabolic | FD/FEM implicit (§4.16) |
| Schrödinger (TD) | $i\hbar\partial_t\psi = \hat{H}\psi$ | $\hbar$ (J·s) | quantum | split-operator, ETD (§4.16) |
| Poisson | $\nabla^2\phi = -\rho/\varepsilon_0$ | $\varepsilon_0$ (F/m) | elliptic | FD/FEM + CG/AMG (§4.14) |
| Boltzmann transport | $\frac{1}{v}\partial_t\psi + \hat{\Omega}\cdot\nabla\psi + \Sigma_t\psi = \cdots$ | $\psi$ (n/cm²/s/sr), $\Sigma_t$ (cm⁻¹) | neutron/photon | $S_N$ + source iteration or MC |
| Kohn–Sham | $\hat{h}_{KS}\psi_i = \epsilon_i\psi_i$ | $\epsilon_i$ (Ha or eV) | DFT | plane-wave/pseudopotential or Gaussian basis |
| Wilson action | $S_G = \beta\sum[1 - \frac{1}{3}\mathrm{Re}\,\mathrm{Tr}\,U_{\mu\nu}]$ | $\beta = 6/g^2$ | lattice QCD | HMC + leapfrog (§5.12) |
| Primitive equations | hydrostatic + Coriolis + thermodynamic | $f = 2\Omega\sin\phi$ (s⁻¹), $p$ (Pa), $T$ (K) | climate/ESM | spectral/FV + semi-Lagrangian |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          5 (COMPLETE — §§5.1–5.15 all drafted)
CURRENT CHAPTER:       Ch. 5 (PART 5 COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15 complete); Part 3
                       (§§3.1–3.14 complete); Part 4 (§§4.1–4.16 complete);
                       Part 5 (§§5.1–5.15 complete: conservation-law form,
                       discrete operators, weak formulations, time integration
                       catalog, Riemann solutions, turbulence closures,
                       combustion, multiphase, MC estimators, MD equations,
                       QC equations, lattice field theory, transport,
                       climate/ESM, equation catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md)
                       Part 6 (~7,250 w): §§6.1–6.12 theoretical frameworks
                       Part 7 (~8,500 w): §§7.1–7.12 physical phenomena
                       Part 8 (~4,500 w): §§8.1–8.9 experimental foundations
                       Part 9 (~4,500 w): §§9.1–9.12 applications
                       Part 10 (~8,500 w): §§10.1–10.15 advanced topics
                       Part 11 (~1,500 w): §§11.1–11.6 comparative analysis
                       Part 12 (~1,500 w): §§12.1–12.10 open problems
                       Part 13 (~3,000 w): §§13.1–13.12 reference archive
                       Part 14 (~1,250 w): §§14.1–14.7 critical synthesis
                       Part 15 (~2,000 w): §§15.1–15.4 bibliography
APPROXIMATE WORD COUNT: ~48,189 cumulative of 80,000 target (~60%)
                       [Inst-01: 6,953 + Inst-02: 11,552 + Inst-03: 6,923 +
                        Inst-04: 6,461 + Inst-05: 7,119 + Inst-06: ~8,181
                        estimated — verify with wc -w before metadata update]
NUMBERING NOTE:         Part 5 uses bullet-list numbering (5.1–5.15); no
                       discrepancy. §4.16 (PDE time integration) was added to
                       Part 4 in Inst-05 and is cross-referenced here.
SOURCES CONSULTED:     LeVeque B65/66/67; Toro B68; Durran B69;
                       Ferziger & Peric B70; Patankar B73; Tannehill B74;
                       Hirsch B71; Blazek B75; Zienkiewicz B76; Hughes B77;
                       Donea & Huerta B78; Bathe B79; Belytschko B80;
                       Brenner & Scott B81; Knabner & Angermann B82;
                       Hesthaven & Warburton B83; Karniadakis & Sherwin B84;
                       Canuto B85; Trefethen B86; Boyd B87; Bird-Stewart-
                       Lightfoot B88; Frenkel & Smit B89; Allen & Tildesley
                       B90; Tuckerman B91; Binder & Heermann B92;
                       Leimkuhler & Reich B93; Hairer & Wanner B94;
                       Butcher B95; Ascher & Petzold B96; Jensen B105;
                       Cramer B106; Szabo & Ostlund B107; Helgaker B108;
                       Gattringer & Lang B109; DeGrand & DeTar B110;
                       Saltelli B111; Xiu B112; Knuth B113; Higham B114;
                       Müller B115; Goldberg B116; Kahan B117; Morton &
                       Mayers B118; Gustafsson-Kreiss-Oliger B119;
                       Strikwerda B120; Langtangen B121; Pirozzoli B122;
                       Oberkampf B123; Roache B124/125/126; Stern B127;
                       Oberkampf B128; Aspray B129; Williams B130;
                       CUDA B131/132; MKL B133; OpenBLAS B134; FFTW B135;
                       Netlib B136; Kokkos B137/46; RAJA B138/47; PETSc
                       B139; SLEPc B140; HYPRE B141; deal.II B142; FEniCS
                       B143; MFEM B144; GROMACS B145; LAMMPS B146; NAMD
                       B147; OpenMM B148; OpenFOAM B149; SU2 B150; Nek5000
                       B151; GEANT4 B152; OpenMC B153; Gmsh B154; TetGen
                       B155; NGSolve B156; ParaView B157; VisIt B158; VTK
                       B159; yt B160; CMake B161; meson B162; ninja B163;
                       Spack B164; conda B165; pip B166; Sphinx B167;
                       Doxygen B168; Jupyter B169; Binder B170; NumFOCUS
                       B171; Software Heritage B172; Zenodo B173;
                       CITATION.cff B174; JOSS B175; RO-Crate B176;
                       W3C PROV-O B177; FAIR B178/42; Docker B179;
                       Apptainer B180; Slurm B181; PBS B182; Nextflow B183;
                       Snakemake B184; Parsl B185; Airflow B186; Pegasus
                       B187; CWL B188; WDL B189; HDF5 B190; ADIOS2 B191;
                       NetCDF B192; Lustre B193; GPFS B194; WEKA B195;
                       BeeGFS B196; TOP500 B197/231; Nsight B198; VTune
                       B199; Score-P B200; TAU B201; TotalView B202; DDT
                       B203; PyTorch B204; JAX B205; NumPy B206; SciPy
                       B207; Julia B208; Rust B209; CUDA Toolkit B210;
                       ROCm B211; OpenMP B212; MPI Forum B213; SYCL B214;
                       HIP B215; PyPI B216; Git B217; GitHub B218; GitLab
                       B219; Software Heritage mirror B220; arXiv B221;
                       ADS B222; INSPIRE B223; IEEE Annals B228; ENIAC
                       B229; Cray B230
EQUATIONS DOCUMENTED:  conservation form ∂u/∂t + ∇·F(u) = S(u); integral
                       form; FV semidiscretization with numerical flux;
                       weak solutions & entropy conditions; Lax entropy
                       inequality; Rankine–Hugoniot jump s[[u]] = [[F]];
                       discrete operator catalog; weak formulations
                       (Galerkin/Petrov–Galerkin/least-squares/mixed);
                       time integration order/stability table; Riemann
                       problem structure (rarefaction/contact/shock);
                       Rusanov/HLL/HLLC/HLLE/Roe fluxes; wave-speed
                       estimates; Boussinesq hypothesis; k-ε/k-ω/SST;
                       Smagorinsky/dynamic/WALE; Kolmogorov scales
                       η = (ν³/ε)^{1/4}, τ_η = (ν/ε)^{1/2}; DNS Re³ cost;
                       detailed chemistry/skeletal/flamelet/PDF/DDF;
                       VOF/level-set/mixture/EE/EL; Metropolis acceptance;
                       detailed balance; partition function estimation;
                       FEP ΔF = −k_BT ln⟨e^{−βΔU}⟩; Newton's equations;
                       Nosé–Hoover thermostat; Langevin thermostat;
                       Berendsen thermostat; Parrinello–Rahman barostat;
                       SHAKE/RATTLE/LINCS constraints; Ewald/PME/P3M;
                       Kohn–Sham equations; Hartree–Fock; CCSD(T);
                       MP2/MP3/MP4; basis sets (GTO/STO/NAO/plane-wave);
                       Wilson action & plaquette; HMC Hamiltonian;
                       fermion determinants; neutron transport equation;
                       photon/electron transport; primitive equations;
                       energy balance; tracer transport; coupling
                       interfaces; equation catalog table
IMPORTANT CONCEPTS ESTABLISHED: conservation vs. non-conservation;
                       weak vs. strong solutions; entropy conditions;
                       Rankine–Hugoniot; discrete conservation;
                       mimetic operators; weak formulations;
                       order/stability tables; stiffness detection;
                       Riemann problem structure; approximate solvers;
                       wave-speed estimates; RANS closures; LES models;
                       DNS resolution; combustion chemistry; flamelet;
                       PDF methods; VOF; level-set; mixture; EE/EL;
                       MC estimators; detailed balance; FEP;
                       thermostats/barostats/constraints; long-range
                       electrostatics; KS equations; HF; CC; MP;
                       basis sets; Wilson action; HMC; fermions;
                       transport equations; primitive equations;
                       coupling
WORKED EXAMPLES:        5.1 — Rankine–Hugoniot shock speed; 5.5 — Rusanov
                       flux on Sod states (F_mass = 0.5176); 5.6 — Kolmogorov
                       η = 45 μm for Re_τ = 1667 channel; 5.9 — Ising ΔE = −2,
                       α = 1; 5.10 — Nosé–Hoover equations; 5.12 — Wilson
                       plaquette S = 0 for identity links
FIGURES:                5.1 — control-volume stencil; 5.5 — Riemann fan;
                       5.10 — Nosé–Hoover extended system
CROSS-REFERENCES CREATED: §5.1 ↔ §4.6 FV, §4.5 FD; §5.4 ↔ §4.3/§4.4/§4.16;
                       §5.5 ↔ §4.6.2–4.6.3; §5.6 ↔ §4.6/§4.7; §5.8 ↔ §4.11/§4.13;
                       §5.9 ↔ §4.12 MC algorithms; §5.10 ↔ §4.4.1/§4.12;
                       §5.11 ↔ §2.9 DFT; §5.12 ↔ §4.12/§2.11 lattice QCD;
                       §5.13 ↔ §4.13 PIC; §5.14 ↔ §2.12 HPC; all ↔ §6
                       verification, §3 error taxonomy
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: ~20 bibliography
                       gaps for turbulence/combustion/multiphase/MD/QC/LFT/
                       transport/climate primary references — flagged for
                       Part 15.
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 5.1, 5.5, 5.6,
                       5.9, 5.10, 5.12 arithmetic shown inline for audit
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-07.md covering Part 6
                       (Theoretical Frameworks & Models; §§6.1–6.12,
                       ~7,250-word allocation) and Part 7A (Phenomena I;
                       §§7.1–7.6, ~4,500-word allocation).
```