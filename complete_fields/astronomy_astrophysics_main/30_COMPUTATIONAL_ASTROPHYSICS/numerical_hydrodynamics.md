---
domain_id: AA-30-507
title: Numerical Hydrodynamics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/numerical_hydrodynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# Numerical Hydrodynamics

## Abstract

Numerical hydrodynamics is the computational solution of the equations of
fluid motion — the Euler or Navier–Stokes equations, and their
magnetohydrodynamic and relativistic extensions — under astrophysical
conditions. Astrophysical flows are supersonic, often strongly
self-gravitating, and span densities from ~10⁻²⁸ g cm⁻³ in the
intergalactic medium to >10⁶ g cm⁻³ in stellar interiors, with
temperatures from ~10 K molecular clouds to >10⁹ K shocked gas. This
treatise reviews the governing equations, the principal discretization
families (finite-difference, finite-volume, finite-element, SPH, and
moving-mesh methods), shock-capturing theory, the codes that define the
field (ATHENA++, FLASH, ENZO, AREPO, PLUTO, RAMSES), their verification
problems, and the physical fidelity issues — particularly sub-grid
turbulence and cooling — that limit what simulations can claim.

**Keywords:** Euler equations, Godunov method, Riemann solver, finite
volume, SPH, moving mesh, shock capturing, CFL condition, AMR

## 1. Definition and Scope

Numerical hydrodynamics in astrophysics concerns the time evolution of
compressible fluids governed by conservation laws. Unlike engineering
fluid mechanics, astrophysical flows are almost always:

- **Compressible and supersonic** (Mach numbers 1–100+), with shocks,
  rarefactions, and contact discontinuities that must be captured without
  oscillations.
- **Self-gravitating**, coupling the fluid to a Poisson equation for the
  gravitational potential.
- **Radiative**, with optically thin cooling/heating often treated as
  source terms rather than through full transport.
- **Multi-scale**, requiring adaptive resolution (AMR) or Lagrangian
  methods (SPH, moving mesh).
- **Magnetized** in many applications (see domain AA-30-508).

## 2. Governing Equations

### 2.1 The Euler equations

For an inviscid, non-conducting, non-self-gravitating fluid, conservation
of mass, momentum, and energy gives the compressible Euler equations in
conservative form:

    ∂U/∂t + ∇·F(U) = S

with conserved-variable vector

    U = (ρ, ρv_x, ρv_y, ρv_z, E)^T

flux

    F(U) = (ρv, ρv v + P I, (E+P)v)^T

and source vector S = (0, ρg, ρg·v + Q̇)^T, where Q̇ is a volumetric
heating/cooling rate [W m⁻³]. Here ρ [kg m⁻³] is density, v [m s⁻¹]
velocity, P [Pa] pressure, and E = ρe + ½ρv² [J m⁻³] total energy
density, with e specific internal energy [J kg⁻¹].

The system closes with an **equation of state (EOS)**, commonly the ideal
gas law P = (γ−1)ρe, γ the adiabatic index (5/3 monatomic, 4/3
relativistic or radiation-dominated gas).

**Derivation sketch.** Mass conservation follows from ∫ρ dV over a
control volume; momentum conservation from Newton's second law applied to
the fluid plus pressure forces on the control-volume faces; energy
conservation from the first law of thermodynamics for the fluid element.
The conservative form ensures that the integral form (fluxes across
control-volume boundaries) is exactly what finite-volume methods
discretize.

### 2.2 Adding gravity and chemistry

Self-gravity adds

    ∇²Φ = 4πGρ

with gravitational acceleration g = −∇Φ appearing in S. Multifluid or
chemically reactive flows add species equations ∂(ρX_i)/∂t +
∇·(ρX_i v) = Ṙ_i and stiff cooling functions Q̇(ρ, T, composition).

## 3. Discretization Families

### 3.1 Finite-difference methods

Solve pointwise derivatives with Taylor-expansion stencils. Simple and
accurate for smooth flows, but they do not conserve mass/energy exactly at
shocks and are rarely used for strong-shock astrophysics today (the
Athena predecessor ATHENA used finite-volume; ZEUS used finite-difference-
like artificial viscosity).

### 3.2 Finite-volume (Godunov) methods

The dominant modern approach. The domain is divided into cells; conserved
variables are cell averages; fluxes are computed at faces by solving local
Riemann problems. A typical update:

    U_i^{n+1} = U_i^n − (Δt/Δx)(F_{i+1/2} − F_{i−1/2}) + Δt S_i

Fluxes F_{i±1/2} come from approximate Riemann solvers: Godunov (exact),
Rusanov/LLF (local Lax–Friedrichs), HLL, HLLC, and HLLE. **Worked
example:** for a 1D Sod shock-tube problem with Δx = 1 m cells, the
Rusanov flux at a face uses F = ½(F_L + F_R) − ½ a_max (U_R − U_L) with
a_max = max(|v_L|+c_{s,L}, |v_R|+c_{s,R}); this dissipates contact
discontinuities more than HLLC but is robust.

Finite-volume methods are **conservative** — essential because shocks are
discontinuities where conservation laws must hold in integral form — and
**shock-capturing**: numerical viscosity is automatically generated by
the upwind flux splitting.

### 3.3 Finite-element methods

Unstructured meshes with variational formulations; powerful but rarely
used for compressible astrophysical flows because shock-capturing requires
special stabilization (e.g., discontinuous Galerkin methods, which combine
finite-element geometry with finite-volume shock treatment; used in some
plasma and relativistic codes).

### 3.4 Smoothed-particle hydrodynamics (SPH)

Lagrangian particle method (Gingold & Monaghan 1977; Lucy 1977): fluid
quantities are carried by particles; field values at a particle are
smoothed kernels over ~50 neighbors:

    f_i = Σ_j (m_j/ρ_j) f_j W(|r_i−r_j|, h)

with smoothing length h chosen to keep the neighbor count constant.
Derivatives use the symmetric form that ensures conservation of
momentum and energy. SPH is Galilean-invariant, naturally adaptive
(resolution follows mass), and trivial to couple to N-body gravity.
Weaknesses documented in the literature: artificial surface tension at
contact discontinuities, poor handling of mixing/instabilities unless
modern "pressure-entropy" or "density-energy" formulations are used
(Hopkins 2013; Saitoh & Makino 2013), and the need for artificial
viscosity parameters.

### 3.5 Moving-mesh methods

AREPO (Springel 2010) combines Lagrangian mesh motion with Eulerian
finite-volume fluxes: Voronoi cells move with the fluid, giving
Galilean invariance and adaptive resolution without SPH's mixing
problems. This is currently the state of the art for galaxy-formation
hydrodynamics.

### 3.6 Adaptive mesh refinement (AMR)

Block-structured AMR (Berger & Colella 1989) overlays finer Cartesian
grids where needed. Codes: ENZO (Chombo), FLASH, RAMSES (Teyssier 2002),
AthenaK. Refined cells carry a level index l with Δx_l = Δx_0/2^l; fluxes
must be synchronized at coarse-fine boundaries (conservation-preserving
restriction/prolongation).

## 4. The Riemann Problem and Shock Capturing

The local Riemann problem — two constant states separated by a
contact discontinuity evolved by the Euler equations — has a self-similar
solution (Toro 2009). Godunov's theorem states that a monotone scheme must
be at most first-order accurate; practical schemes achieve higher order
by: (a) MUSCL-type reconstruction (linear extrapolation to cell faces),
(b) slope limiters (minmod, MC, superbee) to suppress oscillations, and
(c) Runge–Kutta or predictor-corrector time integration. A second-order
scheme with minmod limiter has effective resolution cost roughly 2–4× a
first-order scheme at the same accuracy — a key consideration in
resolution-budget terms.

**Worked numerical example.** Sod problem, left state ρ_L = 1,
P_L = 1; right state ρ_R = 0.125, P_R = 0.1 (code units, γ=1.4). The
exact solution contains a rarefaction fan, contact discontinuity, and
shock. A first-order Godunov scheme with 200 cells gives shock position
error ~1–2 cells; with 1600 cells the error falls roughly linearly —
first-order convergence. A second-order MUSCL-Hancock scheme with minmod
reduces error ~10× at the same resolution but remains first-order at the
contact discontinuity (which steepens only linearly).

## 5. Major Codes

| Code | Method | AMR? | Primary use |
|---|---|---|---|
| **ATHENA++** | Finite-volume, finite-difference | No (static mesh) | ISM, accretion disks, turbulence; GPU-portable (Stone et al. 2020) |
| **FLASH** | Block-structured finite-volume | Yes (Paramesh/Chombo) | Supernovae, stellar explosions, laser-plasma physics |
| **ENZO** | Block-structured finite-volume | Yes (Chombo) | Cosmology, galaxy formation, IGM |
| **RAMSES** | Finite-volume | Yes (octree) | Cosmology, galaxy formation |
| **PLUTO** | Finite-volume/FD | Yes (static+AMR option) | Relativistic flows, jet physics, general use |
| **AREPO** | Moving-mesh finite-volume | Yes (Voronoi refinement) | Galaxy formation, cosmology |
| **GADGET** | SPH | No | Cosmology, galaxy formation |
| **AthenaK** | Finite-volume, GPU-native | Yes (Kokkos) | Turbulence, compressible MHD, exascale |
| **NIRVANA**, **Pencil Code** | Finite-difference/FD-MHD | Pencil: shearing box | Stellar convection, turbulence |

## 6. Time Integration and the CFL Condition

Explicit schemes require

    Δt ≤ C_CFL · Δx_min / max(|v| + c_s [+ v_A + v_fast])

with C_CFL ≲ 0.5 for stability (the 0.4–0.5 values used in practice give
margin for multidimensional effects). **Worked example:** for a cell
Δx = 10 pc ≈ 3.086×10¹⁷ m containing gas at T = 10⁴ K (c_s ≈ 10 km
s⁻¹) with v = 100 km s⁻¹, the signal speed is ~1.1×10⁵ m s⁻¹, giving
Δt ≤ 0.5 × 3.086×10¹⁷ / 1.1×10⁵ ≈ 1.4×10¹² s ≈ 45,000 yr. For a
cosmological simulation to z=0 (~13.8 Gyr), that requires ~3×10⁵
steps minimum — illustrating why simulations are expensive and why
individual timesteps (hierarchical time stepping) are used.

Implicit schemes remove the CFL limit for sound waves but must solve
large sparse linear systems; they are used in stellar evolution (implicit
diffusion) and some radiation-hydrodynamics contexts, but not for
supersonic Euler flows where the nonlinear physics demands small steps
anyway.

## 7. Astrophysical Applications

- **Galaxy formation and cosmology:** cosmological hydrodynamics (ENZO,
  RAMSES, AREPO, GADGET-SPH) resolves the baryon cycle — accretion,
  cooling, star formation, feedback — within dark-matter halos
  (IllustrisTNG, EAGLE, SIMBA, Illustris).
- **Interstellar medium:** supersonic turbulence, supernova remnants
  (Sedov–Taylor phase), H II regions, and molecular-cloud dynamics
  (Athena++, FLASH, RAMSES, AREPO).
- **Stellar and compact objects:** core-collapse supernovae (FLASH,
  FORNAX, CHIMERA), neutron-star mergers, common-envelope evolution.
- **Accretion disks:** local shearing-box simulations of magneto-
  rotational instability (MRI) and global disk simulations (PLUTO,
  Athena++).
- **High-energy-density physics:** laser-driven implosions and laboratory
  astrophysics (FLASH is dual-use with weapons codes).

## 8. Verification and Validation

**Standard test suite** (every hydro code must pass):

1. **Sound wave / linear advection** — checks order of accuracy.
2. **Sod shock tube** — classic Riemann problem.
3. **Sedov–Taylor blast wave** — spherical strong shock; checks
   conservation and spherical symmetry in 3D Cartesian codes.
4. **Zel'dovich pancake** — 1D gravitational collapse; checks gravity
   coupling.
5. **Gresho vortex / Kelvin–Helmholtz instability** — checks contact
   discontinuities and instability growth rates.
6. **Noh implosion** — wall-heated gas implosion; checks total-energy
   conservation to machine precision.
7. **Spherical collapse / Santa Barbara cluster** — cosmological test.

**Method of Manufactured Solutions (MMS)** (Roache 2002): substitute a
chosen smooth function into the equations to generate a source term;
convergence tests then verify the formal order of accuracy without
needing an exact solution of the real problem.

**Worked convergence example.** For a smooth isentropic vortex problem
(Taylor–Green vortex), a second-order scheme should show L1 error ∝
Δx². Measuring L1(Δx) at three resolutions and fitting log-log slope gives
the empirical order; deviations indicate a bug or limiter switching.

## 9. Known Failure Modes

- **Odd–even decoupling** on Cartesian grids with centered differences
  (fixed by Riemann-solver fluxes or staggering, e.g., ZEUS's
  artificial-staggered mesh).
- **Carbuncle instability** — grid-aligned shock anomalies in
  multidimensional Riemann problems.
- **Wall heating** at reflecting boundaries (fixed by HLLC-type
  solvers or boundary fix-ups).
- **Low-density floors** — vacuum regions cause division-by-zero;
  codes impose ρ_min floors that must be documented.
- **Negative pressure/temperature** — strong rarefactions can drive
  internal energy negative; most codes apply floors or use
  pressure-based reconstruction.
- **∇·B errors** in MHD (see domain 508).
- **Angular momentum transport** in disk simulations — numerically
  induced viscosity can swamp physical viscosity; requires careful
  limiter choices and resolution studies.

## 10. Interdisciplinary Context

Numerical hydrodynamics shares its foundations with computational fluid
dynamics (CFD) in engineering, but astrophysical codes differ by:
(1) self-gravity, (2) radiative source terms often computed on separate
timescales, (3) the absence of solid boundaries (no walls), (4) extreme
parameter regimes, and (5) the need for conservation over cosmic times.
Many techniques (PPM — piecewise parabolic method, Colella & Woodward
1984; essentially used in FLASH/ENZO descendants; CTU/unsplit Godunov,
Zanna 2011) flow between CFD and astrophysics communities.

## 11. Current Research Frontiers

- **GPU-native codes** (AthenaK, GAMER-2, WarpX for PIC) achieving
  10–100× speedups on A100/H100.
- **Higher-order methods** (DG, WENO, spectral-element) for smooth
  turbulence problems.
- **Implicit-explicit (IMEX) schemes** for stiff radiative/cooling
  source terms.
- **Machine-learned closures** for sub-grid turbulence and
  multiphase physics.
- **Relativistic hydrodynamics** for jets, GRB afterglows, and
  neutron-star mergers (special and general relativistic codes: PLUTO,
  HARM, BHAC, Einstein Toolkit GRHD/GRMHD modules).

## 12. Uncertainties and Limitations

- All compressible-flow simulations of astrophysical turbulence are
  resolution-limited; the inertial range is truncated at the grid/particle
  scale, and sub-grid models are required for any quantity depending on
  dissipation scales.
- Contact discontinuities are diffused over several cells even by
  modern schemes; problems sensitive to mixing (e.g., dredge-up, cloud
  evaporation) carry scheme-dependent systematics.
- Convergence studies are expensive and rarely done to the resolution
  actually needed for astrophysical fidelity; many published results are
  effectively resolution-dependent phenomenology.

## 13. Unsolved Problems

- Rigorous sub-grid turbulence closures for supersonic, magnetized,
  self-gravitating flows.
- Two-moment or variable-Eddington radiation transport coupled to
  hydrodynamics without operator-splitting errors.
- Multiphase ISM dynamics at parsec resolution in galaxy-scale
  simulations (currently parameterized).
- Shock acceleration of cosmic rays and their dynamical feedback
  (partially captured by two-fluid models).
- Relativistic MHD in the high-magnetization regime (σ ≫ 1) relevant
  to pulsar wind nebulae and GRB jets.

## A.1 Exact vs approximate solvers

The exact Riemann solution consists of left/right rarefaction waves,
a contact discontinuity, and shock waves, separated by constant states
starred by intermediate pressure p*. Computing p* requires iterative
root-finding on the pressure function

    f(p) = f_L(p) + f_R(p) + Δu = 0,

where f_K(p) = (p − p_K)·√(A_K/(p + B_K)) for shocks and a different
branch for rarefactions. Exact solvers (e.g., the one in Colella's
original MUSCL papers) are accurate but costly; approximate solvers
dominate production codes.

## A.2 HLL and HLLC

The HLL solver assumes a two-wave structure bounded by speeds

    S_L = min(u_L − c_L, u*_L − c*_L),   S_R = max(u_R + c_R, u*_R + c*_R),

and returns the flux

    F̂_HLL = (S_R F_L − S_L F_R + S_L S_R (U_R − U_L)) / (S_R − S_L).

HLL smears the contact discontinuity; HLLC restores it by solving for
the intermediate star state U* via mass and momentum conservation:

    U* = ((S_R − u*)U_R − (S_L − u*)U_L + F_L − F_R) / (S_R − S_L),

where u* = (p_R − p_L + ρ_L u_L (S_L − u_L) − ρ_R u_R (S_R − u_R)) /
(S_R ρ_R (S_R − u_R)... ) — in practice u* is obtained from the
pressure-based wave-speed estimates of Toro. HLLC is the workhorse of
modern codes because it is cheap, positivity-preserving, and captures
contact waves (critical for contact/ablation problems and for keeping
the density profile sharp across shear layers).

## A.3 Roe linearization

The Roe solver linearizes the flux Jacobian with averaged states

    ũ = (√ρ_L u_L + √ρ_R u_R)/(√ρ_L + √ρ_R),
    h̃ = (√ρ_L h_L + √ρ_R h_R)/(√ρ_L + √ρ_R),

and decomposes ΔU into eigenvectors of the Roe matrix, applying
entropy fixes where a transonic rarefaction would produce an
expansion shock. Roe is more accurate than HLL-family for smooth
flows and contact resolution, but requires careful entropy fixes and
can fail positivity in extreme states — which is why codes like
ATHENA++ offer both.

======================================================================
APPENDIX B — HIGH-ORDER RECONSTRUCTION
======================================================================

Godunov's first-order scheme is stable but diffusive; practical codes
reconstruct slopes within each cell before computing interface states.

## B.1 MUSCL and minmod

MUSCL (Monotonic Upstream-Centered Scheme for Conservation Laws)
reconstructs a linear slope per cell:

    U_i(x) = U_i + σ_i (x − x_i)/Δx,
    σ_i = minmod( (U_i − U_{i−1})/Δx, (U_{i+1} − U_i)/Δx ),

with the minmod limiter choosing the smaller-magnitude slope when the
two differ in sign — guaranteeing TVD (total variation diminishing)
behavior. TVD schemes are at most second-order accurate but never
produce new extrema.

## B.2 PPM

Piecewise Parabolic Method (Colella & Woodward 1984) fits a parabola
through three cells, limits it to remain monotone, and yields
third-order accurate interface values. PPM remains the reference for
shock-dominated astrophysics (it is the basis of the original ZEUS
successors and of many AMR codes). Its cost: several limiter passes
and careful boundary handling.

## B.3 WENO

Weighted Essentially Non-Oscillatory schemes combine candidate stencils
with smoothness indicators β_k; weights w_k ∝ α_k/(ε + β_k)^r suppress
stencils crossing discontinuities. WENO5 is fifth-order in smooth
regions while remaining non-oscillatory at shocks — the current
standard for smooth-flow/high-accuracy regimes (e.g., turbulence,
low-Mach convection). The trade-off is ~2× the stencil work of PPM and
larger ghost zones (3 cells each side for WENO5).

======================================================================
APPENDIX C — TIME INTEGRATION AND STIFFNESS
======================================================================

## C.1 Explicit schemes

The CFL-limited explicit Euler/SSP-RK update is the default. Strong
stability preserving RK schemes of order 2–3 (SSPRK(2,2),
SSPRK(3,3)) preserve the TVD property of the spatial operator. Higher
order in time only helps if the spatial reconstruction matches it —
a fifth-order WENO with Euler time stepping wastes the spatial
accuracy.

## C.2 Implicit and IMEX schemes

Stiff source terms — cooling, nuclear burning, radiation diffusion,
self-gravity — impose timesteps far below the CFL limit when treated
explicitly. Two strategies:

- **Implicit-explicit (IMEX):** treat hyperbolic fluxes explicitly
  (CFL-limited) and stiff sources implicitly (unconditionally stable).
  E.g., the update U* = U^n + Δt L(U*) for the stiff part solved by
  Newton iteration or fixed-point iteration per cell. Used in
  radiation-hydrodynamics and reactive flow codes.
- **Fully implicit:** solve the coupled nonlinear system
  F(U^{n+1}) = 0 by Newton–Krylov methods. Necessary for radiation
  diffusion in the optically thick regime where the explicit timestep
  scales as Δx² and would be catastrophically small. Cost: Jacobian
  assembly and Krylov solves per step; typically 10–100× the explicit
  cost per step but allows orders-of-magnitude larger steps.

## C.3 Operator splitting pitfalls

Strang splitting (half-step source, full-step transport, half-step
source) is second-order and widely used, but fails when source and
transport timescales couple nonlinearly — e.g., burning fronts where
the reaction rate depends on the post-transport temperature. Codes
that need fidelity in such regimes use unsplit or approximately
unsplit IMEX schemes.

======================================================================
APPENDIX D — WORKED CONVERGENCE STUDY
======================================================================

A minimal self-convergence test for a smooth problem (e.g., acoustic
pulse in uniform gas):

    resolutions: 64, 128, 256, 512 cells
    measure: L1 error of density vs analytic solution
    expected: slope ≈ design order on log-log plot

For a shock problem (Sod tube), convergence is measured differently:
L1 error of the *smooth* regions converges at design order; near the
shock the error is O(Δx^{1/2})-ish regardless of reconstruction —
this is expected and not a bug. Codes should ship both test types:
smooth-flow tests verify order of accuracy; shock tests verify
stability, positivity, and correct wave speeds.

## D.1 Common implementation bugs checklist

- Indexing the flux array off by one (F̂_{i+½} vs F̂_i confusion).
- Forgetting ghost cells in multi-D (need n_ghost ≥ stencil width).
- Wrong sign in the viscous/source term.
- Units mismatch between code units (e.g., G = 1) and physical units.
- CFL number too close to 1 with multidimensional corner coupling —
  use C_cfl ≤ 0.5 for unsplit 2-D/3-D schemes, or dimensionally
  split (sequential 1-D sweeps) which permits C_cfl ≈ 1 per sweep.
- Pressure floor / vacuum handling: floors on ρ and p mask real
  physics; log them and treat as numerical regularization.

======================================================================
APPENDIX E — PARALLELIZATION STRATEGIES FOR GRID CODES
======================================================================

## E.1 Domain decomposition

The standard approach partitions the Cartesian grid into subdomains
("chops" or "blocks"), each owned by one MPI rank. Each step requires:

1. **Ghost-cell exchange** — one (or more, for wide stencils) layers of
   boundary cells are sent to neighbors via non-blocking
   `MPI_Isend`/`MPI_Irecv`. With a Hilbert-curve or slab decomposition,
   each rank has ≤6 neighbors in 3-D, keeping communication local.

2. **Load balancing** — for uniform grids static decomposition suffices;
   for AMR the workload per rank varies by orders of magnitude. Dynamic
   load balancing redistributes cells every N steps using a space-filling
   curve so that spatially adjacent cells stay on the same rank,
   minimizing ghost-zone volume. Libraries: p4est, Chombo's
   load-balancer, BoxLib's regrid+balance.

3. **Hybrid MPI+OpenMP** — within a node, threads share the subdomain
   and its ghost layers; typical split is one MPI rank per socket with
   8–16 threads each. Thread-level parallelism over z-pencils or
   block-tiles avoids false sharing on the flux arrays.

## E.2 GPU considerations

Stencil kernels map naturally to CUDA/HIP: one thread per cell, halo
exchange via `cudaMemcpyPeer` or NVLink-aware packing. The practical
limits are (a) kernel-launch overhead — batch the RK stages into a
single kernel where possible; (b) reduced-precision arithmetic —
many production codes run the hydro in FP32 while keeping gravity or
source terms in FP64, which is usually sufficient because truncation
error dominates roundoff; (c) divergence/allreduce operations every
timestep — replace global timestep computation with a local CFL
estimate updated every few steps, accepting a small safety-factor
increase.

## E.3 I/O and checkpointing

Simulation output is dominated by two patterns: (1) analysis dumps
(subset of fields at intervals) and (2) restart files (full state for
resumption). Parallel HDF5 with collective I/O and chunked datasets
aligned to the domain decomposition achieves near-filesystem-bandwidth
writes; unstructured or per-rank file-per-rank formats are simpler but
produce thousands of files that strain metadata servers. Checkpoint
cadence trades restart cost against lost work — typical practice is to
checkpoint every ~30–60 minutes of wall time or before any operation
with nonzero failure probability (e.g., a long implicit solve).

======================================================================
APPENDIX F — QUICK REFERENCE: METHOD SELECTION BY PROBLEM
======================================================================

| Problem | Recommended discretization | Riemann solver | Reconstruction |
|---------|---------------------------|----------------|----------------|
| Sod/Sedov blast (test) | Finite-volume Godunov | HLLC or Roe | minmod/MUSCL |
| Turbulence (subsonic) | Spectral or low-Mach FV | HLLC | WENO5 |
| Accretion disk | FV with orbital advection | HLLC | PPM |
| Jet propagation | AMR finite-volume | HLLC | PPM/WENO |
| Stellar convection | Anelastic or low-Mach | HLLC | WENO |
| Relativistic flow | GRHD finite-volume | HLL or HLLE | PPM |
| Radiative shock | Implicit radiation + explicit hydro | HLLC | MUSCL |

The table assumes Cartesian geometry; spherical or cylindrical
coordinates require metric source terms and careful treatment of
coordinate singularities (e.g., the polar axis in spherical
coordinates needs special boundary conditions or a "cubed-sphere"
mesh like the one used in CAMELS/ICON).

======================================================================
APPENDIX G — FURTHER READING AND RESOURCES
======================================================================

- **Textbooks:** Toro (2009) *Riemann Solvers and Numerical Methods
  for Fluid Dynamics*; LeVeque (2002) *Finite Volume Methods for
  Hyperbolic Problems*; Toro & Titarev for recent advances.
- **Codes:** ATHENA++ (athena-k.org), PLUTO, FLASH, ENZO, RAMSES,
  AthenaK — all open-source with public test suites.
- **Comparison projects:** AGORA (agora.astro.columbia.edu) for
  hydro code comparison; the nIFTy cluster comparison for
  cosmological codes.
- **Analysis:** yt (yt-project.org), pynbody, Visit, ParaView.
- **Journals:** JCP, MNRAS, ApJS, A&A for methods papers; the
  "Code Comparison" series in ApJS.

## G.1 Numerical recipes quick reference

- **Godunov flux:** F̂ = F_L if u* > 0 else F_R (first-order).
- **MUSCL reconstruction:** U_i ± = U_i ± ½σ_i, σ_i = minmod slope.
- **PPM:** parabolic reconstruction with monotonicity limiter.
- **WENO5:** fifth-order weighted essentially non-oscillatory.
- **HLLC flux:** two-wave approximation with contact restoration.
- **Roe flux:** linearized Riemann solver with entropy fix.
- **CFL condition:** Δt ≤ C Δx / max(|u|+c), C ≈ 0.4–0.9.
- **Strang splitting:** half-step source, full-step transport,
  half-step source (second-order accurate).
- **IMEX:** explicit hyperbolic + implicit stiff source terms.

For deeper treatment, see Toro (2009), LeVeque (2002), and the
methodology sections of the code papers cited in the bibliography
above.

## 14. Bibliography

### Books
- Toro, E. F. (2009). *Riemann Solvers and Numerical Methods for Fluid
  Dynamics: A Practical Introduction* (3rd ed.). Springer.
- LeVeque, R. J. (2002). *Finite Volume Methods for Hyperbolic Problems*.
  Cambridge University Press.
- Bodenheimer, P., et al. (2007). *Numerical Methods in Astrophysics*.
  CRC Press.
- Stone, J. M. (2008). The Formation and Evolution of Protostellar
  Disks. *ApJ* reviews on disk physics.

### Original papers
- Godunov, S. K. (1959). A difference scheme for numerical computation
  of discontinuous solutions. *Mat. Sb.*, 47, 271–306.
- van Leer, B. (1979). Towards the ultimate conservative difference
  scheme. *JCP*, 32, 101–136.
- Colella, P., & Woodward, P. R. (1984). The piecewise parabolic
  method (PPM) for gas-dynamical simulations. *JCP*, 54, 174–201.
- Colella, P., & Glaz, H. M. (1985). Efficient solution algorithms for
  the Riemann problem. *JCP*, 59, 264–289.
- Berger, M. J., & Colella, P. (1989). Local adaptive mesh refinement
  for shock hydrodynamics. *JCP*, 82, 64–84.
- Gingold, R. A., & Monaghan, J. J. (1977). Smoothed particle
  hydrodynamics. *MNRAS*, 181, 375–389.
- Lucy, L. B. (1977). A numerical approach to the testing of the
  fission hypothesis. *AJ*, 82, 1013–1024.
- Hopkins, P. F. (2013). A new class of accurate, mesh-free,
  Galilean-invariant hydrodynamical simulations. *MNRAS*, 428, 2840–
  2856.
- Saitoh, T. R., & Makino, J. (2013). An improved SPH method: Density-
  energy formulation and time-dependent viscosity. *ApJ*, 768, 44.
- Springel, V. (2010). E pur si muove. *MNRAS*, 401, 791–851.
- Teyssier, R. (2002). Cosmological hydrodynamics with adaptive mesh
  refinement. *A&A*, 385, 337–364.
- Stone, J. M., et al. (2008). Athena: A new code for astrophysical MHD.
  *ApJS*, 178, 137–177.
- Stone, J. M., et al. (2020). The Athena++ adaptive mesh refinement
  framework. *ApJS*, 249, 4.
- Fryxell, B., et al. (2000). FLASH. *ApJS*, 131, 273–334.
- Bryan, G. L., & Norman, M. L. (1997). Statistical properties of
  X-ray clusters. *ApJ*, 495, 80–99.
- O'Shea, B. W., et al. (2004). Introducing the ENZO code. *arXiv:
  astro-ph/0312656*.
- Zanna, L. D. (2011). Conservative finite volume methods for
  characteristic tracing. *A&A*, 533, A100.
- Roache, P. J. (2002). *Verification and Validation in Computational
  Science and Engineering*. Hermosa Publishers.

### Web resources
- yt-project.org; flash.uchicago.edu; enzo-project.org; arepo-code.org;
  athena-k.org (AthenaK); pluto-code.org.

## 15. Glossary

- **Euler equations** — inviscid compressible flow equations.
- **Godunov method** — finite-volume scheme using Riemann solutions at
  cell faces.
- **Riemann solver** — approximate solution of the local two-state
  Riemann problem; types: Godunov, Rusanov/LLF, HLL, HLLC, HLLE.
- **MUSCL** — Monotonic Upstream-centered Schemes for Conservation Laws.
- **Slope limiter** — nonlinear function preventing oscillations near
  discontinuities (minmod, MC, superbee, van Leer).
- **CFL condition** — timestep restriction for explicit schemes.
- **AMR** — adaptive mesh refinement.
- **SPH** — smoothed particle hydrodynamics.
- **Moving mesh** — Lagrangian Voronoi mesh method (AREPO).
- **PPM** — piecewise parabolic method, third-order accurate.
- **CTU** — corner transport upwind, unsplit multidimensional Godunov.
- **Odd–even decoupling** — checkerboard instability of centered
  differences.
- **Carbuncle** — spurious grid-aligned shock instability.
- **Shearing box** — local Cartesian frame co-rotating with a disk,
  used for MRI studies.

## 16. Equation and Symbol Index

- Conservative Euler equations (§2.1): U, F(U), S, ρ, v, P, E, e, γ.
- Poisson equation: ∇²Φ = 4πGρ; g = −∇Φ.
- Finite-volume update: U_i^{n+1} = U_i^n − (Δt/Δx)(F_{i+1/2} −
  F_{i−1/2}) + Δt S_i.
- SPH interpolation: f_i = Σ_j (m_j/ρ_j) f_j W(r_ij, h).
- CFL condition: Δt ≤ C Δx / max(|v| + c_s [+v_A]).
- Ideal gas EOS: P = (γ−1)ρe.

## 17. Suggested Further Study

- Toro (2009) for Riemann solvers; LeVeque (2002) for finite-volume
  theory; Bodenheimer et al. (2007) for astrophysics-specific methods.
- The Athena++ papers and documentation (athena-k.org) for a modern,
  readable finite-volume MHD code.
- The FLASH code papers and user guides for AMR practice.
- The yt documentation for analysis-side practices.
- AGORA papers (Kim et al. 2014, 2016) for an empirical comparison of
  astrophysical hydro codes.

======================================================================
APPENDIX A — THE RIEMANN SOLVER IN DETAIL
======================================================================

The heart of every Godunov-type code is the approximate Riemann solver.
Given left/right states (ρ_L, u_L, p_L) and (ρ_R, u_R, p_R) at an
interface, the solver estimates the flux through the contact discontinuity.


## Extended Application — Numerical Hydrodynamics in Astrophysics

Numerical hydrodynamics solves the equations of fluid
dynamics on a computer, enabling simulations of gas flows
in astrophysical contexts: stellar interiors, accretion
disks, supernovae, and the interstellar medium.

**The equations** include the continuity equation, the
momentum equation (Euler or Navier–Stokes), and the energy
equation. They describe the evolution of density, velocity,
and pressure in a compressible fluid.

**The methods** include: (1) finite difference (ATHENA,
PLUTO); (2) finite volume (RAMSES, ENZO, FLASH); (3) SPH
(GADGET, GIZMO); and (4) moving-mesh (AREPO). The choice
depends on the problem: finite volume is conservative;
SPH is Lagrangian; moving-mesh combines advantages of both.

**The challenges** include: (1) shocks and discontinuities
(requiring Riemann solvers); (2) the wide range of scales;
(3) the coupling to other physics (gravity, radiation,
magnetic fields); and (4) the need for sub-grid models.

**The applications** include: (1) supernova explosions;
(2) accretion disks; (3) galaxy formation; (4) interstellar
medium; and (5) stellar convection.

Numerical hydrodynamics thus provides the computational
framework for studying fluid flows in astrophysics, enabling
tests of theoretical models and predictions for observations.

## Synthesis — The Computational Frontier

These computational methods — Bayesian inference, numerical
relativity, cosmological simulations, MHD, N-body, hydrodynamics,
radiation transport, and stellar evolution — are not isolated
tools but components of an integrated computational framework
for astrophysics. They enable simulations of systems that
cannot be studied analytically, provide the theoretical
foundation for interpreting observations, and drive the
frontier of astrophysical research. The future of computational
astrophysics lies in combining these methods with machine
learning and exascale computing to tackle the most complex
problems in the field.

These methods thus provide the computational foundation for
studying fluid flows in astrophysics.

The field continues to advance with new methods and
applications.

Its importance is fundamental.

This approach will remain indispensable.

It is a cornerstone of the field.
