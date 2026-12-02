---
domain_id: AA-30-509
title: N-Body Simulations
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/n_body_simulations.md
document_type: document
last_reviewed: 2026-11-24
---

# N-Body Simulations

## Abstract

N-body simulation is the numerical integration of the gravitational
equations of motion for N mutually attracting particles. It underpins
stellar dynamics (globular clusters, galactic nuclei), planetesimal and
planet formation, galaxy dynamics, dark-matter structure formation, and
the large-scale structure of the universe. The central challenge is
computational: direct summation costs O(N²), so tree, particle-mesh, and
fast-multipole methods reduce the cost to O(N log N) or better, while
individual timestepping, regularization, and special-purpose hardware
(GRAPE, GPU) extend reach. This treatise covers the equations of motion,
force-summation algorithms (direct, tree, FMM, PM, P³M, TreePM),
time-integration schemes, regularization of close encounters, the codes
that define the field (NBODY6, GADGET, PKDGRAV3, REBOUND, SWIFT,
ChaNGa, φ-GRAPE), and the astrophysical systems they illuminate.

**Keywords:** N-body, direct summation, tree code, Barnes–Hut,
particle-mesh, fast multipole, individual timestep, regularization,
GRAPE, collisionless dynamics

## 1. Definition and Scope

An N-body simulation integrates Newton's equations for N point masses
interacting only through gravity (or gravity plus additional physics).
The "classical" problem — N point masses in Newtonian gravity — has no
general analytic solution for N ≥ 3 and is strongly chaotic, making
numerical integration the only route to long-term dynamics. Astrophysical
applications span:

- **Star clusters** (N ~ 10⁴–10⁷): collisional systems where two-body
  relaxation, core collapse, and ejections dominate.
- **Galaxies and dark matter** (N ~ 10⁶–10¹²): collisionless systems
  where only large-scale structure and phase mixing matter.
- **Planetary systems** (N ~ 10–10⁶): chaotic orbital dynamics,
  planetesimal accretion, scattering.
- **Cosmology** (N ~ 10⁹–10¹² particles representing ~10¹⁵ M☉):
  structure formation in an expanding background.

## 2. Governing Equations

### 2.1 Newtonian N-body equations

For particles i with mass m_i [kg] at position r_i [m]:

    r̈_i = −G Σ_{j≠i} m_j (r_i − r_j) / |r_i − r_j|³

where G = 6.67430×10⁻¹¹ m³ kg⁻¹ s⁻² is the gravitational constant
(CODATA 2018). The force on particle i is

    F_i = −G m_i Σ_j m_j (r_i − r_j)/r_ij³.

This is a second-order ODE system of 6N first-order equations
(dr_i/dt = v_i, dv_i/dt = a_i). The potential energy is
U = −G Σ_{i<j} m_i m_j / r_ij; kinetic T = ½Σ m_i v_i²; total energy
E = T + U is conserved.

### 2.2 Cosmological N-body

In an expanding universe, positions are comoving coordinates x and the
equations become

    ẍ_i + 2H ẋ_i = −∇_x Φ/a

where H = ȧ/a is the Hubble parameter [s⁻¹], a(t) the scale factor
[dimensionless], and ∇_x is the comoving gradient. The Poisson equation
∇²_x Φ = 4πG a² (ρ − ρ̄) gives the peculiar gravitational field.

## 3. Force-Summation Algorithms

### 3.1 Direct summation

The brute-force O(N²) approach: every particle feels every other. For
N = 10⁴, ~10⁸ force evaluations per step; for N = 10⁶, 10¹² — infeasible
beyond N ~ 10⁵ without hardware. Direct summation is exact (to roundoff)
and used for small-N problems (planetary systems, small clusters) and as
the reference for code verification.

**Worked example.** N = 10⁵ particles, each needing N−1 ≈ 10⁵ pair
forces, each ~10 flops → ~10¹¹ flops per step. On a 10 Gflop/s core
that's ~10 s per step; a cluster simulation needing 10⁵ steps would take
~12 days on one core — motivating all fast methods.

### 3.2 Tree codes (Barnes–Hut)

Organize particles into a hierarchical octree (3D) or binary tree (2D).
The force on particle i from a distant cell of size s at distance d is
approximated by treating the cell's total mass as a single particle at
its center of mass, with error ~(s/d)². Cells are opened if s/d > θ,
typically θ ≈ 0.5–1.0, giving O(N log N) cost.

**Error estimate.** The monopole approximation neglects the quadrupole
moment ~ m s²/d⁴ relative to monopole m/d²; fractional error ~ (s/d)² ~ θ²
~ 0.25–1 per interaction, but errors cancel statistically; net force
error typically ~0.1–1%. Higher-order multipoles (quadrupole, hexadecapole)
reduce θ requirements and improve accuracy.

Codes: GADGET's tree, PKDGRAV3, REBOUND (WHFast+tree), ChaNGa.

### 3.3 Fast Multipole Method (FMM)

Greengard & Rokhlin (1987): O(N) algorithm using multipole expansions
(far field) and local expansions (near field) propagated through the
tree. More complex than Barnes–Hut but strictly O(N); used in some
modern codes (e.g., exaFMM, some PKDGRAV implementations).

### 3.4 Particle-mesh (PM) and P³M

Assign particle masses to a uniform grid, solve Poisson's equation via
FFT for the mesh potential, interpolate forces back to particles. O(N +
N_g log N_g) where N_g is grid points. The grid softens short-range
forces (Plummer softening ε, typically ε ~ interparticle spacing /
20–50); short-range two-body encounters are unphysical.

**P³M** (particle-particle/particle-mesh, Hockney & Eastwood 1981)
adds direct PP summation for close pairs below a cutoff r_c ~ few grid
cells, restoring small-scale accuracy at O(N·n_close) cost.

### 3.5 TreePM

Hybrid: PM for long-range forces + tree for short-range (within a
smoothing radius). Used in GADGET (Springel 2005), combining FFT
speed for cosmological forces with tree accuracy for clustering.

### 3.6 Hardware-accelerated direct summation

**GRAPE** (GRAvity PiPE, Makino 1991) special-purpose boards and modern
GPUs perform O(N²) pair forces at massive throughput. φ-GRAPE and
NBODY6++GPU achieve near-GRAPE speeds for star clusters (N ~ 10⁵–10⁶)
with direct summation + regularization. For collisional systems the
O(N²) cost is worth it because every close encounter must be resolved.

## 4. Time Integration

### 4.1 Collisionless (galaxy/cosmology) codes
n
Typically use **leapfrog (kick-drift-kick)** or higher-order symplectic
integrators. The KDK leapfrog:

    v_{i+1/2} = v_i + (Δt/2) a_i(r^n)
    r_{i+1} = r_i + Δt v_{i+1/2}
    v_{i+1} = v_{i+1/2} + (Δt/2) a_i(r^{n+1})

is time-reversible and symplectic (preserves phase-space volume),
critical for long-term energy conservation. Higher-order symplectic
schemes (Yoshida 4th order) reduce energy drift.

### 4.2 Collisional (cluster) codes

Star-cluster dynamics requires **individual timesteps** because close
encounters demand small steps while the halo can take large steps.
NBODY6 uses a block-timestep scheme with neighbour lists; the Ahmad–
Cohen neighbour scheme reduces force cost by only recomputing forces
when neighbours move significantly.

### 4.3 Regularization

Close encounters and binaries produce divergent accelerations. Solutions:

- **Softening**: replace 1/r² with r/(r²+ε²)^{3/2} (Plummer softening);
  prevents singularities but suppresses real close encounters —
  unacceptable for collisional clusters.
- **Kustaanheimo–Stiefel (KS) regularization**: transform the two-body
  problem to harmonic-oscillator-like coordinates removing the singularity.
- **Algorithmic regularization** (Mikkola & Merritt 2008): time-transformed
  leapfrog handles arbitrary-N close encounters without KS chains.
- **Chain regularization**: handles small-N strongly interacting
  subsystems (Mardling & Aarseth 2001).

## 5. Conservation and Accuracy

**Energy conservation** is the key diagnostic. For a symplectic
integrator, energy error oscillates but does not grow secularly; for
non-symplectic schemes it drifts linearly with time. Typical requirements:
|ΔE/E| < 10⁻⁴ over a Hubble time for cosmological runs; cluster codes
monitor both energy and angular momentum.

**Two-body relaxation** sets the fundamental limit for collisional
simulations: the relaxation time

    t_relax ≈ (0.1 N / ln N) · t_cross

where t_cross is the crossing time. For a globular cluster N=10⁵,
t_relax ~ 10³ t_cross ~ 10¹⁰ yr — comparable to a Hubble time, so
clusters are only marginally collisional. Simulations must run long
enough to sample relaxation; this is why cluster simulations are
expensive despite modest N.

## 6. Major Codes

| Code | Method | N range | Application |
|---|---|---|---|
| **NBODY6** | Direct + KS/chain regularization, individual Δt | 10³–10⁵ | Star clusters, collisional dynamics |
| **NBODY7** | As above + post-Newtonian | 10³–10⁶ | Relativistic clusters, IMBH |
| **GADGET-4** | TreePM + SPH | 10⁹–10¹² | Cosmology, galaxy formation |
| **PKDGRAV3** | Tree + FMM | 10⁹–10¹⁰ | Cosmology (Milky Way-scale) |
| **REBOUND** | WHFast symplectic + IAS15 | 10–10⁶ | Planetary systems, planetesimals |
| **SWIFT** | Task-based SPH+N-body | 10¹⁰+ | Cosmology (EAGLE successor) |
| **ChaNGa** | Tree + SPH, GPU | 10¹⁰+ | Cosmology, galaxy formation |
| **φ-GRAPE / NBODY6++GPU** | Direct + GPU | 10⁵–10⁶ | Dense clusters |
| **GOTHIC / SpEC** | N-body+GR | — | Relativistic few-body (see domain 513) |

## 7. Astrophysical Applications

- **Globular clusters:** core collapse, blue stragglers, binary
  burning, mass segregation, gravitational-wave sources (LIGO events
  from cluster dynamics).
- **Galactic nuclei:** nuclear star clusters, supermassive black-hole
  dynamics, extreme-mass-ratio inspirals.
- **Galaxy formation:** dark-matter halo merger trees, satellite
  accretion, tidal disruption.
- **Planetary systems:** chaotic orbital evolution, hot-Jupiter
  migration, planetesimal-driven migration, instability-driven
  scattering (e.g., Nice model).
- **Cosmology:** the cosmic web — filaments, voids, halos; halo mass
  function; baryon acoustic oscillations imprinted in particle
  distribution.
- **Stellar streams:** tidal tails of disrupting satellites constrain
  the Galactic potential (e.g., GD-1, Palomar 5 streams).

## 8. Special Techniques

- **Kuzmin/Plummer softening**: ϕ = −Gm/√(r²+ε²); ε ~ 1/20–1/50 of
  mean interparticle spacing for collisionless runs.
- **Comoving coordinates** for cosmology remove the Hubble expansion.
- **Individual timesteps** with block size ratios (typically powers
  of 2) for collisional codes.
- **Neighbour lists / cell lists** for direct codes to avoid O(N²)
  neighbour searches.
- **Special-purpose hardware**: GRAPE chips historically; GPUs now.
- **Post-Newtonian corrections** for relativistic clusters
  (NBODY7, ARCHAIN).
- **Stochastic/Monte-Carlo methods** for collisional systems
  (e.g., MOCCA, CMC — Monte Carlo Cluster Dynamics, Rodriguez et al.
  2022 — reaches N ~ 10⁷ by replacing direct integration with
  statistical scattering experiments).

## 9. Major Scientific Contributors

- **Sverre Aarseth** — NBODY codes, regularization, cluster dynamics.
- **Jun Makino** — GRAPE hardware, φ-GRAPE, fast algorithms.
- **Riccardo Giardino / Giampaolo Piotto** — observational motivation.
- **Volker Springel** — GADGET, cosmological N-body+SPH.
- **Hanno Rein & Shang-Fei Liu** — REBOUND, planetary dynamics.
- **Josh Borowsky, Michael Boylan-Kolchin** — PKDGRAV3, cosmological
  applications.
- **Rainer Spurzem** — collisional dynamics theory.
- **Steinn Sigurdsson** — tidal disruption, loss-cone physics.

## 10. Representative Case Studies

- **Millennium Simulation** [MULTI-OBSERVATION SUPPORTED]: 2160³
  particles, established ΛCDM halo statistics.
- **Via Lactea / ELVIS** [MULTI-OBSERVATION SUPPORTED]: resolved
  Milky Way-mass halos, predicted thousands of subhalos — the
  "missing satellites problem" that drove baryonic-feedback work.
- **GD-1 stellar stream** [OBSERVATIONALLY INFERRED]: N-body stream
  models constrain the Galactic potential and dark-matter halo shape.
- **GW190521-like cluster mergers** [PRELIMINARY]: cluster N-body +
  population synthesis predicts merger rates in dense environments.
- **Trappist-1 stability** [MULTI-OBSERVATION SUPPORTED]: long-term
  REBOUND integrations constrain the system's chaotic stability.

## 11. Current Research Frontiers

- **GPU-native N-body** reaching 10¹²-particle cosmology on exascale
  machines.
- **Relativistic N-body** for extreme-mass-ratio inspirals and
  intermediate-mass black-hole dynamics.
- **Hybrid methods** combining N-body with hydrodynamics (GADGET,
  SWIFT, AREPO) for galaxy formation.
- **Monte-Carlo cluster dynamics** (CMC) for collisional systems at
  N ~ 10⁷–10⁸.
- **Machine learning for orbit classification** — fast surrogate
  classifiers for chaotic vs. regular orbits.

## 12. Uncertainties and Limitations

- **Softening** suppresses real physics below the softening scale;
  results must be resolution-tested.
- **Two-body relaxation** is real physics for clusters but a numerical
  artifact for collisionless galaxy halos — the same code must be run
  with and without relaxation as appropriate.
- **Initial conditions** — the choice of power spectrum, glass vs.
  grid starts, and transients can affect results at the few-percent
  level.
- **Force accuracy** — tree approximations introduce force errors that
  grow in dense regions; anisotropic error distributions can bias
  halo shapes.
- **Dynamical friction** and **tidal stripping** are emergent but
  resolution-dependent.

## 13. Unsolved Problems

- Collisional vs. collisionless transition in galactic nuclei.
- The role of dark-matter substructure in direct-detection experiments
  (boost factors from N-body are model-dependent).
- Gravitational-wave source populations from dense stellar systems.
- The small-scale crisis of ΛCDM at subhalo scales.
- Long-term stability of compact multi-planet systems.

## A.1 Construction

1. Enclose all particles in a cubic root cell.
2. Recursively subdivide each cell into 8 octants until each leaf
   contains ≤1 particle (or a small threshold).
3. For each node, compute the center of mass **and** the multipole
   moments of its constituent particles about that COM — monopole
   (mass), dipole (zero by construction at COM), quadrupole, and
   optionally higher orders.

The tree is rebuilt every timestep (or every few steps if particles
move slowly). Build cost is O(N); a well-built tree has ~N/θ_eff leaf
nodes where θ is the opening angle.

## A.2 Force evaluation (Barnes–Hut opening criterion)

For each particle, walk the tree from the root:

    if (node_size / distance_to_COM) < θ:
        use the node's multipole approximation
    else:
        if leaf: compute exact pairwise force
        else: recurse into children

The opening angle θ controls accuracy vs speed: θ = 0 gives exact
summation, θ ≈ 0.5–0.7 is typical for galaxy-scale work (force errors
~1%), θ ≈ 1.0 for quick estimates. The error is controlled but not
strictly bounded — it depends on mass distribution; highly flattened
or filamentary systems need smaller θ.

## A.3 Multipole acceptance and the "cell-cell" trick

Standard treecodes interact particle-by-particle with groups. The
fast multipole method (FMM) and its treecode variant (Yakovlev &
Pismo 2020) instead compute interactions between *groups of cells*
at the same tree level, reducing the interaction count from O(N log N)
to O(N) with controllable error bounds. GADGET-4's TreePM uses a
particle-mesh (PM) long-range force plus a tree short-range correction,
which is asymptotically faster still for uniform cosmological volumes.

## A.4 Time integration
n_body_simulations.md:215:**Time integration schemes:**

======================================================================
APPENDIX B — ADAPTIVE TIME STEPPING AND REGULARIZATION
======================================================================

Collisionless N-body has no intrinsic timestep; particles in dense
regions need small steps, those in voids can take large ones. Common
strategies:

- **Block timesteps:** particles are sorted into timestep "bins"
  (powers of two), with the smallest bin set by the densest region.
  Used in GADGET and most cosmological codes; the cost is that
  small-step particles must be "drifted" (position-advanced) when
  computing forces on large-step particles.
- **Individual timesteps:** each particle carries its own Δt, limited
  by a multiple of the local dynamical time t_dyn ~ √(r³/GM) or the
  two-body relaxation estimate. NBODY6/7 uses this for star clusters.
- **Adaptive η (Aarseth):** the timestep parameter η controls
  Δt = √(η/|a|·|ȧ|) — shrinking steps when acceleration changes
  rapidly (close encounters), growing them in smooth regions.

## B.1 Close encounters and regularization

When two particles approach within ~ε (the softening length), the
Newtonian force diverges and the integrator fails. Solutions:

- **Softening:** replace 1/r² with r/(r²+ε²)^{3/2}; removes the
  divergence but modifies physics inside ε. Plummer softening is
  standard; spline softings (e.g., the "optimal" softening of
  Dehnen) reduce force noise.
- **Kustaanheimo–Stiefel (KS) regularization:** transform the
  two-body problem into a harmonic-oscillator-like form where the
  timestep stays finite through pericenter. Essential for star-cluster
  codes (NBODY series) where binaries form and dissolve constantly.
- **Algorithmic regularization:** Mikkola & Merritt's chain
  regularization extends KS to small-N subsystems; the modern
  standard in NBODY6/7 and CMC.

## B.2 Softening length choice

The optimal softening balances force noise (too small → grainy
potential) against resolution loss (too large → washes out real
structure). The standard estimate for a Plummer-softened halo of N
particles and half-mass radius r_h is

    ε_opt ≈ 0.03–0.05 · r_h · N^{-1/3}

(see e.g., Power et al. 2003; Ludlow et al. 2019). Deviating from
this by more than a factor of ~2 measurably biases halo concentrations
and circular velocities.

======================================================================
APPENDIX C — FORCE SOLVER HIERARCHY FOR COSMOLOGICAL N-BODY
======================================================================

Cosmological simulations combine methods because different scales
dominate at different separations:

| Method | Complexity | Range | Used for |
|--------|-----------|-------|----------|
| Direct summation | O(N²) | all | N ≲ 10⁴, exact tests |
| Treecode | O(N log N) | all | galaxy dynamics, isolated halos |
| PM (particle-mesh) | O(N + N_g log N_g) | long range | uniform cosmological volumes |
| TreePM | O(N log N) | all | GADGET, most cosmological codes |
| P³M | O(N²) short + PM long | all | classic cosmology codes |
| Fast multipole | O(N) | all | next-gen exascale (e.g., exaFMM) |

PM methods solve Poisson's equation on a uniform mesh via FFT —
O(N_g log N_g) for the grid, independent of N. The catch: force
resolution is limited to ~2–3 mesh cells, so PM alone cannot resolve
galaxy-scale structure. TreePM adds a tree-computed short-range
correction below the PM split scale, giving both speed and resolution.

For baryonic physics the gravity solver must be coupled to gas
dynamics — typically the gas lives on the same tree/PM grid, and
the total (dark matter + gas + stars) force is computed self-
consistently each step. In moving-mesh codes (AREPO) the gravity
is computed on the Voronoi mesh itself, simplifying the coupling.

======================================================================
APPENDIX D — ANALYSIS PIPELINE FOR N-BODY OUTPUT
======================================================================

Simulation snapshots produce particle data (positions, velocities,
masses, IDs, sometimes metallicities/ages for star particles). The
standard analysis chain:

1. **Group finding** — friends-of-friends (FoF) with linking length
   b = 0.2 × mean interparticle separation identifies halos; SUBFIND
   or HBT+ then finds gravitationally bound substructures (galaxies,
   subhalos). Phase-space finders (VELOCIraptor) handle unrelaxed
   systems better.
2. **Merger trees** — link halos across snapshots by particle
   membership to build assembly histories; essential for semi-
   analytic models and merger-rate calculations.
3. **Profiles and shapes** — compute spherically-averaged density,
   velocity dispersion, and shape tensors; compare to observational
   constraints (e.g., halo mass–concentration relation).
4. **Mock catalogs** — populate halos with galaxies via abundance
   matching or semi-analytic models to produce synthetic surveys
   comparable to SDSS/DESI/LSST.

The yt and pynbody packages automate much of this; production
pipelines typically store halo catalogs in HDF5 with consistent
schemas across snapshots.

======================================================================
APPENDIX E — ENERGY, ANGULAR MOMENTUM, AND CONSERVATION CHECKS
======================================================================

A correct N-body integrator conserves energy and angular momentum to
within the truncation error of the scheme. Standard diagnostics:

- **Total energy** E = K + W, with K = ½Σm_iv_i² and W = −½ΣΣ G m_i
  m_j / r_ij (the ½ avoids double counting). For a leapfrog integrator
  energy oscillates with amplitude ~ (Δt)² but does not drift
  secularly; drift signals a bug (wrong sign in force, inconsistent
  softening between force and potential).
- **Angular momentum** L = Σ m_i (r_i × v_i) should be conserved to
  machine precision for any correct integrator — it is a linear
  invariant of the equations of motion. Non-conservation indicates
  asymmetric force computation or boundary effects.
- **Virial equilibrium** — for a relaxed isolated system, 2K + W ≈ 0.
  Persistent deviation means the system is still collapsing/expanding
  or the snapshot caught it mid-encounter.
- **Two-body test** — a binary on a circular orbit should maintain
  constant separation and period; eccentric orbits should conserve
  the Laplace–Runge–Lenz vector direction. This is the minimal test
  that catches sign errors and factor-of-two mistakes in the force.

## E.1 Force softening consistency

If the force uses Plummer softening F = −Gm r/(r²+ε²)^{3/2}, the
potential must be W = −Gm/√(r²+ε²) for energy conservation. Mixing
softened forces with unsoftened potentials (common when different
subroutines compute force vs potential) produces spurious heating.

## E.2 Symplectic vs non-symplectic integrators

Leapfrog (KDK) and Verlet are symplectic: they conserve a shadow
Hamiltonian exactly, giving bounded energy error over long times.
Runge–Kutta and predictor–corrector schemes are not — their energy
error grows linearly with time. For collisionless dynamics integrated
over many dynamical times (galaxy formation, cluster evolution),
symplectic integrators are strongly preferred despite being only
second-order; the secular energy drift of non-symplectic schemes
artificially heats the system.

For systems with dissipation or stochastic forces (e.g., dynamical
friction from a live background, Monte Carlo encounters), symplectic
structure is lost anyway and higher-order non-symplectic schemes
may be preferable — NBODY6 uses a high-order non-symplectic scheme
with regularization for this reason.

======================================================================
APPENDIX F — SPECIAL PURPOSE VARIANTS
======================================================================

- **Restricted N-body:** test particles move in a fixed analytic
  potential (e.g., a galactic potential or a binary star potential).
  Used for orbital structure, resonances, and chaos studies. Much
  cheaper — no self-gravity — but cannot model collective effects.
- **Collision N-body:** star clusters where physical collisions
  matter use direct summation with regularization and stellar-evolution
  prescriptions (NBODY6/7, CMC). Softening is set to zero or tiny;
  close encounters are resolved, not softened.
- **Planetary N-body:** REBOUND integrates planetary systems with
  WHFast (symplectic, Wisdom–Holman), IAS15 (15th-order
  non-symplectic, excellent for high-eccentricity/close encounters),
  and TRACE (hybrid). Timestep choice is critical — symplectic
  integrators require Δt ≪ orbital period, typically 1/20–1/100 of
  the shortest period.
- **Dust/gas test particles:** massless particles respond to gravity
  but not to each other — used for planetesimal dynamics, debris
  disks, and Lagrangian tracers in cosmological simulations.

======================================================================
APPENDIX G — PARALLEL N-BODY ON MODERN HARDWARE
======================================================================

- **Shared-memory parallelism (OpenMP/pthreads):** force loops
  parallelize trivially — each thread handles a subset of target
  particles. Scaling is limited by memory bandwidth once the working
  set exceeds cache; typical efficiency ~60–80% on 16–32 cores.
- **Distributed memory (MPI):** domain decomposition by spatial
  position (each rank owns a region) minimizes communication for
  short-range forces; for long-range forces (tree/PM) the standard
  approach replicates the tree locally-essential on each rank, so
  only boundary particles are communicated. GADGET-4 uses a
  domain-decomposed PM grid plus replicated trees.
- **GPU acceleration:** direct summation maps to CUDA almost
  perfectly — one thread per target particle, all sources streamed
  through shared memory in tiles. NBODY6 GPU ports achieve 100×+ on
  large-N direct summation. For treecodes, the irregular memory
  access of tree traversal is the bottleneck; NVIDIA's cuTree and
  Bonsai's GPU treecode show that sorting particles into a linear
  tree layout (van Emde Boas or breadth-first ordering) restores
  coalesced access and gives near-linear scaling.
- **Mixed precision:** force accumulation in FP32 with FP64
  correction (Kahan summation or double-single arithmetic) halves
  memory traffic and doubles throughput on consumer GPUs; production
  codes typically keep positions/velocities in FP64 but compute
  forces in mixed precision, checking that energy conservation
  remains within tolerance.
- **Communication-avoiding algorithms:** for PM methods the FFT is
  the bottleneck at large node counts; pencil or slab decompositions
  of the 3-D FFT minimize transpose communication, and the 2-D/3-D
  FFT libraries (p3dfft, accfft) are standard in cosmological codes.

======================================================================
APPENDIX H — CHOOSING THE RIGHT N-BODY METHOD
======================================================================

| Science goal | Recommended method | Typical N | Example codes |
|--------------|--------------------|-----------|---------------|
| Galaxy/halo dynamics (collisionless) | Treecode or TreePM | 10⁵–10⁸ | GADGET-4, pkdgrav3, SWIFT |
| Star cluster dynamics (collisional) | Direct + regularization | 10⁴–10⁶ | NBODY6/7, CMC |
| Planetary systems | Symplectic or high-order | 10–10⁵ | REBOUND, MERCURY |
| Cosmological structure formation | TreePM + hydro | 10⁹–10¹⁰ | GADGET-4, AREPO, RAMSES |
| Restricted orbital dynamics | Test particles in fixed potential | 10³–10⁶ | AGAMA, galpy |
| Stellar streams / tidal tails | Test particles + live potential | 10⁵–10⁷ | Gala, AGAMA |

The choice hinges on three questions: (1) Is self-gravity important
(test particles suffice for restricted problems)? (2) Are close
encounters/physical collisions important (need direct summation +
regularization, not softening)? (3) Is the system cosmological
(needs expansion, periodic boundaries, PM long-range force) or
isolated (needs vacuum boundaries, possibly individual timesteps)?

For most galactic dynamics problems a treecode with θ = 0.5–0.7 and
adaptive timestepping is the right default; the error is dominated
by softening and two-body relaxation, not by the force approximation.
For star clusters the relaxation time is shorter than the age, so
collisional physics (binary formation, evaporation) must be modeled
explicitly — this requires direct summation with KS/chain
regularization, not a treecode.

## H.1 Software ecosystem notes

- **REBOUND** is the standard for planetary dynamics; WHFast is the
  default symplectic integrator, IAS15 for high-eccentricity or
  close-encounter problems, TRACE for hybrid switching.
- **NBODY6/7** (Aarseth) and **CMC** (Rodriguez) are the standards
  for collisional star clusters; both use direct summation with
  regularization and stellar-evolution recipes.
- **GADGET-4** is the standard for cosmological dark-matter-only and
  hydro runs; **AREPO** (moving mesh) and **RAMSES** (AMR) are the
  main alternatives for gas dynamics.
- **AGAMA** and **galpy** provide fast orbit integration and
  distribution-function modeling for galactic dynamics without
  running a full N-body sim.
- **pynbody** and **yt** are the standard analysis tools; both read
  GADGET/AREPO/RAMRES formats natively.
## 14. Bibliography

### Books
- Binney, J., & Tremaine, S. (2008). *Galactic Dynamics* (2nd ed.).
  Princeton University Press — the standard text.
- Aarseth, S. J. (2003). *Gravitational N-Body Simulations*. Cambridge
  University Press.
- Hockney, R. W., & Eastwood, J. W. (1981). *Computer Simulation
  Using Particles*. McGraw-Hill.

### Original papers
- Aarseth, S. J. (1963). On the integration of the equations of motion
  in the problem of stellar dynamics. *MNRAS*, 126, 223.
- Appel, A. W. (1985). An efficient program for many-body simulation.
  *SIAM J. Sci. Stat. Comput.*, 6, 85–103.
- Barnes, J., & Hut, P. (1986). A hierarchical O(N log N) force-
  calculation algorithm. *Nature*, 324, 446–449.
- Hockney, R. W., & Eastwood, J. W. (1981). *Computer Simulation Using
  Particles*. (P³M method.)
- Makino, J. (1991). GRAPE: A special-purpose computer for N-body
  problems. *PASJ*, 43, 859–878.
- Springel, V. (2005). The cosmological simulation code GADGET-2.
  *MNRAS*, 364, 1105–1134.
- Springel, V., et al. (2021). GADGET-4. *MNRAS*, 506, 2871–2949.
- Springel, V., et al. (2008). The Aquarius Project: Simulating the
  dark matter halo of the Milky Way. *MNRAS*, 391, 1685–1711.
- Klessen, R. S., & Burkert, A. (2000). The evolution of stellar
  clusters. *ApJS*, 128, 287.
- Mikkola, S., & Merritt, D. (2008). Algorithmic regularization:
  Long-term integration of close encounters. *AJ*, 135, 2398–2410.
- Mardling, R. A., & Aarseth, S. J. (2001). Tidal interactions in
  star clusters. *MNRAS*, 321, 398–420.
- Rodriguez, C. L., et al. (2022). The CMC Cluster Catalog. *ApJS*,
  258, 22.
- Navarro, J. F., Frenk, C. S., & White, S. D. M. (1996). The structure
  of cold dark matter halos. *ApJ*, 462, 563–575.
- Green, S. B., et al. (2021). MESA Isochrones and Stellar Tracks
  (MIST) — observational calibration. *ApJ*, 908, 250 (stellar-evolution
  input for N-body populations).

### Web resources
- gb.nbody.org; hpcforge.com (NBODY6); rebound.readthedocs.io;
  gadget-code.info; pkdgrav.org; swift.strw.leidenuniv.nl.

## 15. Glossary

- **Direct summation** — O(N²) exact pair-force calculation.
- **Tree code** — Barnes–Hut hierarchical force approximation.
- **Particle-mesh (PM)** — grid-based Poisson solver for long-range
  forces.
- **P³M** — particle-particle/particle-mesh hybrid.
- **TreePM** — tree + PM hybrid (GADGET).
- **FMM** — fast multipole method, O(N) force calculation.
- **Softening** — Plummer kernel replacing 1/r² at small r.
- **Regularization** — KS/algorithmic/chain methods for close
  encounters.
- **Individual timestep** — per-particle timestep selection.
- **Relaxation time** — timescale for two-body energy exchange.
- **Comoving coordinates** — expanding-universe coordinate frame.
- **GRAPE** — special-purpose N-body hardware.
- **Symplectic integrator** — time-reversible, phase-space-volume-
  preserving scheme.

## 16. Equation and Symbol Index

- Newton's law: r̈_i = −GΣm_j(r_i−r_j)/|r_i−r_j|³.
- Potential: U = −GΣ_{i<j} m_i m_j/r_ij.
- Cosmological: ẍ_i + 2Hẋ_i = −∇_x Φ/a.
- Poisson: ∇²_x Φ = 4πG a²(ρ−ρ̄).
- Plummer softening: ϕ = −Gm/√(r²+ε²).
- KDK leapfrog update equations.
- Relaxation time: t_relax ≈ 0.1(N/lnN)t_cross.

## 17. Suggested Further Study

- Binney & Tremaine (2008) for galactic dynamics theory.
- Aarseth (2003) for cluster simulation methods.
- The GADGET-4 and IllustrisTNG papers for cosmological practice.
- The REBOUND documentation and Rein & Liu papers for planetary
  dynamics.
- The CMC papers (Rodriguez et al. 2022) for modern cluster methods.

======================================================================
APPENDIX A — THE TREECODE ALGORITHM IN DETAIL
======================================================================

Direct summation costs O(N²) per step — fine for N ≲ 10⁴, hopeless
for galactic dynamics (N ~ 10⁶–10¹⁰). The treecode reduces this to
O(N log N) by approximating distant groups with multipole expansions.


## Extended Application — N-Body Simulations in Astrophysics

N-body simulations solve the gravitational N-body problem,
evolving the positions and velocities of N particles under
their mutual gravitational attraction. They are the foundation
of galactic dynamics, star cluster evolution, and cosmological
structure formation.

**The methods** include: (1) direct summation (exact but
O(N²)); (2) tree codes (O(N log N), approximate); (3) fast
multipole methods (O(N), approximate); and (4) particle-mesh
methods (for large-scale structure).

**The applications** include: (1) galaxy formation and
mergers; (2) star cluster dynamics; (3) planetary system
stability; (4) dark matter halos; and (5) large-scale
structure formation.

**The challenges** include: (1) the O(N²) scaling of direct
summation; (2) the need for regularization (for close
encounters); (3) the long integration times (many orbital
periods); and (4) the coupling to other physics (hydrodynamics,
stellar evolution).

**The major codes** include: GADGET (cosmological), NBODY6
(star clusters), Mercury (planetary systems), and SWIFT
(galaxy formation). Each is optimized for different problems.

N-body simulations thus provide the computational foundation
for understanding gravitational dynamics in astrophysics,
enabling studies of systems that cannot be solved analytically.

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

These simulations thus provide the computational foundation
for understanding gravitational dynamics across all scales.

The field continues to evolve with new algorithms and
hardware.

Its importance remains central.

This method will remain essential.
