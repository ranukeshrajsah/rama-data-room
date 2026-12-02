---
domain_id: AA-CM-071
title: N-Body Dynamics
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: celestial_mechanics_specialist
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/06_CELESTIAL_MECHANICS/n_body_dynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# N-Body Dynamics

## Abstract

N-body dynamics studies the gravitational evolution of systems of $N$ point
masses — from star clusters and galaxies to planetesimal disks and the Solar
System. Direct summation is $O(N^2)$ per step; tree codes, fast multipole
methods, and GPU acceleration extend reach to $N\sim10^9$. The subject
covers integrators (leapfrog, Hermite, symplectic, regularized few-body),
softening, energy conservation, relaxation and core collapse, and the
boundary between deterministic N-body dynamics and statistical treatments.

**Keywords:** N-body problem, direct summation, tree code, fast multipole
method, gravitational softening, regularization, star cluster dynamics,
integrator.

## 1. Definition and Scope

The motion of $N$ masses under mutual Newtonian gravity. Exact for point
masses in isolation; used for star clusters, galaxies, planetary systems,
cosmological structure formation (with expanding-background modifications),
and few-body scattering. Scope: numerical methods, statistical properties,
and the transition from deterministic to statistical description.

## 2. Historical Origins

Newton posed it; Lagrange reduced special cases. Holmberg (1941) built an
analog computer to integrate galactic models. von Hoerner (1960) proposed
the first tree-like scheme ideas; Aarseth developed NBODY direct codes
(1963–) and chain regularization; Barnes & Hut (1986) introduced the tree
code; Greengard & Rokhlin (1987) the fast multipole method (FMM). Modern:
NBODY6/7, GADGET, Arepo, REBOUND, PH4 (GPU).

## 3. Development of Understanding

- **Direct summation:** pairwise forces $O(N^2)$; feasible to
  $N\sim10^5$–$10^6$ with hardware acceleration.
- **Approximate methods:** tree code $O(N\log N)$, FMM $O(N)$, PM methods
  $O(N_g\log N_g)$ for mesh-based gravity (cosmology).
- **Integrator theory:** symplectic (time-reversible, bounded energy error)
  vs. high-order non-symplectic for accuracy over long times; mixed-variable
  symplectic (WHFast, MERCURY hybrid) for planetary systems with close
  encounters; KS regularization for binaries.
- **Statistical N-body:** two-body relaxation drives cluster evolution;
  Fokker–Planck and Monte Carlo models (see section 7).

## 4. Fundamental Physical Principles

Same as the three-body problem generalized: Newtonian pairwise gravity,
energy/momentum/angular-momentum conservation, no external forces (in the
inertial frame; tidal fields approximated via external potentials or
Jacobi coordinates in the restricted problem). Virial theorem relates
kinetic and potential energy for bound systems: $2\langle T\rangle =
-\langle U\rangle$.

## 5. Mathematical Foundations

### 5.1 Equations of motion

$$\ddot{\mathbf r}_i = G\sum_{j\neq i}m_j\frac{\mathbf r_j-\mathbf r_i}
{(|\mathbf r_j-\mathbf r_i|^2+\varepsilon^2)^{3/2}},$$

where $\varepsilon$ is the **softening length** [m]. Softening removes the
$1/r^2$ divergence, making close encounters finite; it modifies the force
law at $r\lesssim\varepsilon$ and is required in collisionless
simulations (galaxies, cosmology). For collisional systems (star clusters)
$\varepsilon\to0$ and binaries are resolved explicitly.

**Dimensional check:** $G m_j/r^2$ = (m³ s⁻² kg⁻¹)(kg)(m⁻²) = m s⁻². ✓

### 5.2 Complexity and algorithms

- Direct: $N(N-1)/2$ pair forces per step. Work per unit time ~ $N^2/h$.
- **Tree code (Barnes–Hut):** group distant particles into cells; a cell is
  treated as a single pseudo-particle if its angular size $s/d < \theta$
  (opening angle). Cost $O(N\log N)$ with typical $\theta=0.5$–$0.7$.
  Multipole acceptance criterion:
  $$\frac{s}{d} \le \theta \;\Rightarrow\; \text{approximate cell by monopole (or higher multipoles)}.$$
- **Fast multipole method (Greengard–Rokhlin):** translates multipole
  expansions between levels; $O(N)$ with controllable error; complex to
  implement for irregular distributions.
- **Particle–mesh (PM):** gravity on a grid via FFT; $O(N_g^3\log N_g)$
  per step; standard for cosmological volumes; misses small-scale
  clustering unless combined with tree/P³M.
- **GPU direct:** NVIDIA/cuFFT/FFTW-era codes (e.g., NBODY6++GPU, REBOUND
  WHFast, GADGET-4) achieve ~$10^7$–$10^8$ force evaluations/sec per GPU.

### 5.3 Time integration

Leapfrog (kick–drift–kick):
$$\mathbf v_{n+1/2}=\mathbf v_n+\tfrac{h}{2}\mathbf a_n,\quad
\mathbf x_{n+1}=\mathbf x_n+h\mathbf v_{n+1/2},\quad
\mathbf v_{n+1}=\mathbf v_{n+1/2}+\tfrac{h}{2}\mathbf a_{n+1}.$$
Symplectic: preserves phase-space volume; energy error bounded, no secular
drift. Fourth-order Hermite uses positions and velocities to predict
accelerations at endpoints, giving $O(h^5)$ local error — standard for
star clusters (NBODY6). Adaptive timesteps resolve close encounters
(block timesteps, individual timesteps). KS regularization (Kustaanheimo–
Stiefel) transforms the two-body problem to harmonic-oscillator form,
removing the $1/r$ singularity for tight binaries.

**Worked example — two-body leapfrog accuracy.** For a circular orbit of
period $P$ integrated with timestep $h=P/1000$, the leapfrog phase error
grows linearly but remains small over $\sim10^4$ orbits; energy error is
$O(h^2)$ bounded. For $h=P/100$, orbits precess measurably; hence planetary
codes use symplectic mixed-variable schemes (MERCURY, REBOUND IAS15
adaptive 15th-order) capable of $\sim10^8$-year Solar System integrations
with sub-meter accuracy requirements for long-term stability studies.

## 6. Physical Mechanisms

- **Two-body relaxation:** cumulative small-angle gravitational encounters
  randomize stellar velocities; relaxation time
  $$t_{rel} \approx \frac{0.1 N}{\ln N}\,t_{cross},\qquad
t_{cross}=R/\sigma_v$$
  (Spitzer 1958; see treatise 85 for galactic analogs). Drives core
  collapse, mass segregation, evaporation.
- **Mass segregation:** equipartition drives massive bodies to the center
  on $t_{rel}$ timescales.
- **Core collapse and gravothermal catastrophe:** negative heat capacity of
  self-gravitating systems → runaway central density until binary heating
  halts collapse (for clusters without IMBH).
- **Stellar collisions and tidal disruptions:** outcome of close encounters
  in dense cores.

## 7. Classification Systems

- **Integrators:** symplectic (leapfrog, Wisdom–Holman, mixed-variable),
  non-symplectic high-order (Runge–Kutta, IAS15), regularized (KS, chain).
- **Force algorithms:** direct, tree, FMM, PM, P³M, GPU.
- **Systems:** collisional (globular clusters, open clusters) vs.
  collisionless (galaxies, dark matter halos).

## 8. Observational Evidence

Star cluster density profiles (King models), mass functions, blue
stragglers (collisional products), core-collapsed clusters, and the
Solar System's long-term stability all constrain N-body models.
Evidence: MULTI-OBSERVATION SUPPORTED; simulations reproduce observed
structural parameters when tuned to realistic physics.

## 9. Instrumentation and Measurement

N-body is itself the computational instrument; observational inputs are
astrometry, radial velocities, photometry (cluster CMDs), and Gaia proper
motions. Output validated against analytic limits (virial theorem,
Lagrange points in restricted problem, Kepler orbits for $N=2$).

## 10. Theoretical Models

Direct N-body (gold standard for clusters); tree/FMM (galaxies);
Fokker–Planck and Monte Carlo (cluster evolution); N-body + hydrodynamics +
subgrid physics (cosmological galaxy formation, e.g., EAGLE, IllustrisTNG);
N-body + few-body regularization (cluster dynamics).

## 11. Important Discoveries

Spitzer & Hart (1971) first globular-cluster core-collapse simulations;
Aarseth's NBODY series; Makino's GRAPE special-purpose hardware (1990s)
then GPUs; Springel's GADGET series for cosmology; numerical discovery of
chaotic diffusion in planetary systems (Laskar 1989–94).

## 12. Major Scientific Contributors

von Hoerner, Aarseth, Spitzer, Heggie, Makino, Hut, Quinn, Barnes & Hut,
Greengard & Rokhlin, Springel, Laskar, Rein & Tamayo (REBOUND), Wang et al.
(PH4/GPU).

## 13. Important Objects and Systems

Globular clusters (47 Tuc, M15 — core-collapsed), open clusters, dwarf
galaxies, galaxy clusters, the Solar System (outer-planet N-body),
protoplanetary disks, cosmological volumes (Millennium, IllustrisTNG).

## 14. Representative Case Studies

1. **Core collapse of M15:** observed collapsed core matches N-body
   predictions for clusters undergoing gravothermal catastrophe with
   post-collapse binary heating.
2. **Solar System stability:** Laskar's long integrations show Mercury's
   orbit is chaotic with a Lyapunov time of ~5 Myr; probability of
   instability over the Sun's lifetime is a few percent (see treatise 84).
3. **Galaxy formation:** cosmological N-body + hydro reproduces the
   cosmic web, halo mass function (Press–Schechter extended by N-body
   statistics), and galaxy clustering.

## 15. Current Research

Exascale GPU N-body; collisional + stellar-evolution + hydrodynamics
"cluster codes" (NBODY6++GPU, CMC); cosmological simulations approaching
billions of particles with full baryonic physics; machine-learned
surrogates for N-body force evaluation; hybrid statistical–direct methods
for cluster dynamics.

## 16. Competing Theories

N-body with Newtonian gravity is the consensus model; alternatives
(modified gravity) are tested mainly at cosmological scales and generally
still require N-body or equivalent solvers to make predictions.

## 17. Uncertainties and Limitations

Collisional physics (stellar evolution, stellar winds, mass loss) is
highly uncertain and dominates modeling error in clusters; softening biases
close-encounter statistics; chaos limits deterministic predictability;
dynamical friction and tidal fields require external approximations.

## 18. Unsolved Problems

Formation of intermediate-mass black holes in clusters; origin of
multiple populations in globular clusters; detailed outcome statistics of
binary–binary and binary–single encounters with realistic stellar physics;
self-consistent modeling of planetesimal-to-planet growth.

## 19. Interdisciplinary Relationships

Statistical mechanics and kinetic theory (relaxation); plasma physics
(analogous collective dynamics); numerical analysis and high-performance
computing; stellar evolution and hydrodynamics for cluster modeling;
cosmology for large-scale structure.

## 20. Future Directions

Quantum/neuromorphic accelerators for N-body; differentiable N-body for
parameter inference; hybrid ML+physics codes; first-principles modeling of
star-cluster formation from molecular clouds.

## 21. Synthesis

N-body dynamics is where celestial mechanics becomes computational
astrophysics: from $N=3$ chaos to $N=10^{11}$ cosmology, the same pairwise
inverse-square law generates structure across all scales. Accuracy,
regularization, and the deterministic-to-statistical transition define its
methodology.

## A.1 Newtonian formulation

For $N$ point masses $m_i$ at positions $\mathbf r_i$ ($i=1\dots N$),
Newton's law gives

$$m_i\ddot{\mathbf r}_i = G\sum_{j\ne i}
\frac{m_i m_j\,(\mathbf r_j - \mathbf r_i)}{|\mathbf r_j-\mathbf r_i|^3},
\qquad \ddot{\mathbf r}_i = G\sum_{j\ne i}
m_j\frac{\mathbf r_j-\mathbf r_i}{r_{ij}^3}.$$

This is a system of $3N$ second-order ODEs = $6N$ first-order ODEs in
phase space $(\mathbf r_i,\mathbf v_i)$. Pairwise antisymmetry
($\mathbf F_{ij} = -\mathbf F_{ji}$) guarantees total momentum
conservation; energy

$$E = \frac12\sum_i m_i v_i^2 - G\sum_{i<j}\frac{m_i m_j}{r_{ij}}$$

and total angular momentum
$\mathbf L = \sum_i m_i\mathbf r_i\times\mathbf v_i$ are conserved.
These ten integrals (energy, 3 momentum, 3 angular momentum, 3 center-
of-mass) exist for *every* N-body system — but ten integrals are not
enough to solve the system in general.

## A.2 Two-body reduction inside N bodies

Whenever $N-1$ bodies are distant or light, a pair $(i,j)$ behaves as
an isolated two-body problem with reduced mass
$\mu_{ij}=m_im_j/(m_i+m_j)$ and relative coordinate
$\mathbf r_{ij}=\mathbf r_i-\mathbf r_j$ obeying
$\ddot{\mathbf r}_{ij} = -G(m_i+m_j)\mathbf r_{ij}/r_{ij}^3$. This is
the basis of **KS regularization** and of identifying binaries inside
clusters.

## A.3 Center of mass and Jacobi-like decompositions

Writing $\mathbf R = \sum m_i\mathbf r_i/M$ with $M=\sum m_i$, the COM
obeys $\ddot{\mathbf R}=0$. In a cluster, hierarchical decomposition —
a tight binary orbiting a distant third body — is the physical picture
behind both Kozai–Lidov evolution and the need for regularization when
$r_{ij}\to0$.

======================================================================
APPENDIX B — INTEGRATION METHODS IN PRACTICE
======================================================================

## B.1 Why symplectic integrators dominate

A general-purpose Runge–Kutta scheme has local error $O(\Delta t^{p+1})$
and global energy error that *grows linearly in time* (or worse) because
it does not respect phase-space volume. A **symplectic** (canonical)
integrator preserves the symplectic form $d\mathbf p\wedge d\mathbf q$
exactly, so energy errors remain bounded for exponentially long times
(KAM-type behavior). For orbital mechanics, where energy drift
$\Delta E/E$ over a simulation is the key quality metric, symplectic
methods are essentially mandatory.

## B.2 Kick–drift–kick (leapfrog / Verlet)

The simplest symplectic scheme for separable Hamiltonians
$H = T(p) + U(q)$:

$$\mathbf v(t+\tfrac{\Delta t}{2}) = \mathbf v(t)
+ \tfrac{\Delta t}{2}\mathbf a(\mathbf r(t)),$$
$$\mathbf r(t+\Delta t) = \mathbf r(t)
+ \Delta t\,\mathbf v(t+\tfrac{\Delta t}{2}),$$
$$\mathbf v(t+\Delta t) = \mathbf v(t+\tfrac{\Delta t}{2})
+ \tfrac{\Delta t}{2}\mathbf a(\mathbf r(t+\Delta t)).$$

Global error is $O(\Delta t^2)$ in positions; energy oscillates with
bounded amplitude $O(\Delta t^2)$ and no secular drift. For a cluster
with crossing time $t_{cross}=R/\sigma$ and $N$ bodies, stability
requires roughly $\Delta t \lesssim t_{cross}/30$–$/100$.

## B.3 Higher-order symplectic schemes

Yoshida's composition gives 4th-order (and higher) symplectic
integrators at the cost of more force evaluations per step; Wisdom–
Holman schemes (drift in Keplerian two-body motion, kick for mutual
perturbations) are the state of the art for nearly-Keplerian systems —
they take $\Delta t \sim P_{orb}/20$ rather than $t_{cross}/100$.

## B.4 Hermite schemes and block time steps

For collisional systems (star clusters), **4th-order Hermite**
integration uses positions, velocities, accelerations, and jerks
(da/dt) predicted via Taylor expansion; individual time steps let dense
core particles integrate faster than halo particles. NBODY6/7 use
block time steps with shared-force (Ahmad–Cohen) neighbor schemes:
particles compute forces from nearby neighbors every step and from
distant particles every $k$ steps — a hybrid direct-summation +
neighbor-list method.

## B.5 Regularization: handling close encounters

When $r_{ij}\to0$ the $1/r^3$ force diverges and fixed-step integrators
fail. **Kustaanheimo–Stiefel (KS) regularization** transforms the
Kepler problem via $r = u^2$ (in 4D spinor coordinates) so that
collision becomes a regular passage through the origin; combined with
chain regularization it handles multiple simultaneous binaries.
Algorithmic regularization (Mikkola–Aarseth) reformulates the
equations to make them time-reversible and regular without coordinate
singularities. These methods let cluster codes integrate through
core collapse and binary–binary scattering accurately.

======================================================================
APPENDIX C — STAR CLUSTER DYNAMICS
======================================================================

## C.1 Crossing time and relaxation time

Two timescales organize cluster evolution:

- **Crossing time** $t_{cross} = R/\sigma$ (or $ar r/\bar v$): the
  time for a typical star to cross the system once. For a globular
  cluster $R\sim10$ pc, $\sigma\sim10$ km/s → $t_{cross}\sim10^6$ yr.
- **Relaxation time** (two-body, order of magnitude)
  $t_{rel} \sim \frac{N}{8\ln N}\,t_{cross}$ (Spitzer's formula;
  variants differ by factors of a few). For $N=10^5$, $
  t_{rel}\sim10^5/(8\times11.5)\times10^6\approx10^9$ yr — much
  shorter than a Hubble time, so globular clusters *do* relax.

## C.2 Core collapse and gravothermal catastrophe

Negative heat capacity: a self-gravitating system's core, when it loses
energy to the halo, contracts and *heats up* — the opposite of normal
thermodynamics. This drives **core collapse**: the central density
rises as $\rho_c\propto(t_{cc}-t)^{-2/3}$ until stopped by binary
heating (energy released when hard binaries harden by ejecting
intruders). Core-collapse times are $t_{cc}\sim15$–$300\,t_{rel}$
depending on the initial concentration; many globular clusters show
post-core-collapse cusps or collapsed cores, and N-body simulations
reproduce the collapse–bounce cycle.

## C.3 Escalation: binaries dominate cluster evolution

In clusters, the most important objects are the **hard binaries**
(binding energy exceeding the mean kinetic energy per star). Each
binary–single or binary–binary encounter can eject a star at escape
velocity ($\sim$ few × $\sigma$), and three-body formation creates new
binaries at a rate proportional to $n^2$. The balance between binary
heating and relaxation drives cluster evolution — this is why
star-cluster simulations must resolve binaries (KS/chain
regularization) to get the right answer.

## C.4 Mass segregation and evaporation

Two-body relaxation drives energy equipartition: massive stars sink to
the core, light stars are heated and evaporate over the tidal radius.
For a globular cluster the half-mass relaxation time is
$t_{rh}\approx0.14\,N^{1/2}R_h^{3/2}/(G^{1/2}\bar m^{1/2}\ln\Lambda)$
(in cgs-ish practical form); clusters with $t_{rh}<t_{Hubble}$ are
mass-segregated and evaporate on a Hubble-time scale.

======================================================================
APPENDIX D — ALGORITHMS, CODES, AND PERFORMANCE
======================================================================

## D.1 Complexity and hardware scaling

Direct summation costs $N(N-1)/2$ force evaluations per step. On a
single modern CPU core at ~$10^8$–$10^9$ pair evaluations/s:

- $N=10^3$: trivial (milliseconds/step).
- $N=10^5$: ~$5\times10^9$ evals/step → seconds/step single-core;
  needs neighbor schemes or GPUs.
- $N=10^6$: ~$5\times10^{11}$ evals/step → minutes/step; requires
  tree/FMM or massive parallelism.
- $N=10^9$ (cosmological): only feasible with tree codes (GADGET,
  PKDGRAV), FMM, or particle-mesh methods — direct summation is
  $O(N^2)$ impossible.

GPU acceleration (NBODY6++GPU, REBOUND's WHFast+GPU, `nbody` libraries)
gives 10–100× over CPU for direct summation, making $N\sim10^5$–$10^6$
cluster simulations routine.

## D.2 Tree codes and the multipole expansion

For collisionless systems (galaxies, dark-matter halos), **Barnes–Hut
tree codes** group distant particles into cells and approximate their
gravity by a multipole expansion (monopole, quadrupole, ...). The
opening-angle criterion $s/d < \theta$ (cell size / distance) bounds
the error; with $\theta\sim0.5$–$0.7$ the cost drops from $O(N^2)$ to
$O(N\log N)$. Fast Multipole Methods (FMM) achieve $O(N)$ with
controlled accuracy. These methods assume a smooth potential — they
cannot resolve close encounters or binaries, which is why star-cluster
codes use direct summation + regularization instead.

## D.3 Worked performance estimate

A globular cluster $N=3\times10^5$, crossing time $t_{cross}=10^6$ yr,
relaxation $t_{rel}=10^9$ yr. To follow core collapse need ~10 $t_{rel}$
= $10^{10}$ yr. With $\Delta t = t_{cross}/50 = 2	imes10^4$ yr, need
$5\times10^5$ steps. At $N^2/2 = 4.5\times10^{10}$ pair evals/step on
a 100-CPU-core cluster at $10^{10}$ evals/s → ~4.5 s/step → ~$26$ days
single simulation. With Ahmad–Cohen neighbor lists reducing effective
$N$ per step by ~10×, or GPU at $10^{11}$ evals/s, this drops to
hours–days — explaining why state-of-the-art cluster simulations are
expensive but feasible.

## D.4 Validation and error control

A correct N-body code must conserve energy to ~$10^{-4}$–$10^{-6}$
relative over the run; momentum and angular momentum to machine
precision. Standard tests: (i) two-body orbit stays closed for many
periods; (ii) energy drift bounded for symplectic schemes; (iii)
comparison against known cluster evolution benchmarks; (iv) binary
hardening rate matches theoretical $\dot E\propto$ heating. Modern
codes publish convergence tests at multiple $\Delta t$ and $N$.

## D.5 Frontiers

- **GRAPE/GPU clusters**: dedicated hardware historically, now GPUs.
- **Hybrid tree+direct**: e.g., `NBODY6++` uses neighbor lists + GPU.
- **Relativistic N-body**: post-Newtonian terms for compact objects
  (binary pulsars, IMBH mergers) — see `relativistic_orbital_dynamics.md`.
- **Machine-learning surrogates**: emulators trained on N-body runs
  predict cluster evolution at $10^3$–$10^4$× speedup (emerging field,
  PRELIMINARY evidence status).

======================================================================
APPENDIX E — FEW-BODY DYNAMICS AND ENCOUNTERS
======================================================================

## E.1 Binary–single scattering: energy exchange

When a binary of binding energy $E_b$ interacts with a third star of
mass $m$, energy is redistributed stochastically. For a hard binary
($|E_b| > \tfrac12 m\sigma^2$), the encounter typically *hardens* the
binary: it ejects the intruder with velocity $\sim\sigma$ and tightens
by $\Delta a/a \sim -\Delta E_b/|E_b|$. The rate of energy injection
into the cluster is approximately

$$\dot E_{\rm inj} \approx \frac{G^2 m^3 n_b}{\sigma}\ln\Lambda,$$

where $n_b$ is the binary number density and $\ln\Lambda\sim10$ the
Coulomb logarithm. This is the cluster's "thermostat" balancing
core collapse.

## E.2 Binary–binary encounters: the chaotic regime

Binary–binary scattering is fully chaotic: outcome depends
sensitively on initial conditions (Lyapunov time ~ the dynamical
timescale). Outcomes include exchange (one binary survives), ionization
(both dissolve), or hierarchical triple formation. Statistical
properties are well-described by phase-space arguments (Heggie's law:
soft binaries tend to soften, hard binaries harden) — an exactly
solvable statistical-mechanics analog of the chaotic few-body problem.

## E.3 Worked example: a black-hole binary hardening

Consider a stellar-mass BH binary ($m_1=m_2=10\,M_\odot$) in a dense
cluster core ($\sigma=10$ km/s, $n=10^6$ stars/pc³). Binding energy
$E_b = Gm_1m_2/2a$. For $a=0.1$ AU, $E_b \approx 1.3\times10^{42}$ erg
— vastly exceeding $\tfrac12 m\sigma^2\sim10^{36}$ erg, so it is very
hard. Each strong encounter shrinks $a$ by $\sim$10%; the encounter
rate $\Gamma\sim n\sigma_{enc}v$ with
$\sigma_{enc}\sim\pi b_{max}^2\sim10^{-2}$ pc² gives
$\Gamma\sim10^{-8}$–$10^{-7}$/yr, so $a$ decays from 0.1 AU to the
GW-dominated regime in $\sim10^7$–$10^8$ yr — long enough that most
cluster BH binaries merge via 3-body recoil or GW inspiral within a
Hubble time. This is the standard channel for LIGO/Virgo BH mergers.

## E.4 Chaotic scattering and escape

In few-body scattering, the **chaotic scattering** regime (large
impact parameter, long-lived intermediate states) produces fractal
basins of attraction — small changes in initial conditions change the
outcome qualitatively. This is the same physics as the three-body
problem's non-integrability (see `three_body_problem.md` and
`dynamical_chaos.md`): Poincaré showed the problem is chaotic, and
N-body simulations are the only general tool.

## E.5 Tidal disruption and collision cross-sections

For extended bodies (stars, planets), close encounters can tidally
disrupt rather than scatter. The tidal radius
$r_t \approx R_*(M/m_*)^{1/3}$ (for a star of radius $R_*$ disrupted by
mass $M$) defines the critical pericenter; the cross-section scales as
$\sigma_{TD}\sim\pi r_t^2$ enhanced by gravitational focusing
$(1+(v_{esc}/v_\infty)^2)$. This matters for tidal-disruption-event
rates (see `tidal_forces_and_evolution.md`) and for planet–star
collisions in dense clusters.

======================================================================
APPENDIX F — PRACTICAL RECIPES AND PITFALLS
======================================================================

## F.1 Choosing an integrator

- **Collisionless galactic/dark-matter**: tree code or FMM, leapfrog or
  higher-order symplectic, $\Delta t\sim t_{dyn}/100$.
- **Planetary systems (few bodies, near-Keplerian)**: WHFast or
  mixed-variable symplectic, $\Delta t\sim P_{innermost}/20$–$/50$.
- **Star clusters (collisional, binaries)**: NBODY6/7 with KS/chain
  regularization, individual block time steps, 4th-order Hermite.
- **Few-body scattering**: high-precision integrator (IAS15, Bulirsch–
  Stoer) with regularization; resolve each encounter.
- **Cosmological volumes**: GADGET/AREPO with tree-PM gravity +
  hydrodynamics; force accuracy $\theta\sim0.5$–$0.7$.

## F.2 Common pitfalls

- **Softening**: adding $\epsilon$ to $1/r$ prevents close-encounter
  singularities but *artificially* suppresses two-body relaxation and
  binary formation — appropriate only for collisionless systems where
  close encounters should be smoothed anyway.
- **Time-step too large**: symplectic integrators stay stable but
  energy errors grow; Hermite schemes go unstable. Always run
  convergence tests at $\Delta t$ and $2\Delta t$.
- **Ignoring binaries**: in clusters, unresolved binaries cause
  systematic energy errors; use KS/chain regularization or
  algorithmic regularization.
- **Wrong units**: mixing $N$-body units with physical units causes
  silent factor-of-$G$ errors; always convert and verify virial
  theorem $2\langle T\rangle=-\langle U\rangle$.
- **Two-body relaxation in tree codes**: tree codes smooth forces on
  scales below the opening angle, suppressing relaxation; star-cluster
  problems need direct summation.

## F.3 Reproducibility checklist

1. State $N$, mass spectrum, initial conditions (Plummer, King,
   realistic IMF).
2. Specify integrator, order, $\Delta t$, softening $\epsilon$.
3. Report energy/momentum/angular-momentum conservation.
4. Validate against known solutions (two-body, virial equilibrium,
   relaxation-time scaling).
5. Archive code version, hardware, random seeds.

These practices are what make modern cluster simulations (e.g.,
MOCCA, CMC, NBODY6++ runs) reproducible and comparable.

======================================================================
APPENDIX G — WORKED EXAMPLES AND SCALING RELATIONS
======================================================================

## G.1 Virial equilibrium and the energy budget

For a self-gravitating system in equilibrium, the virial theorem
$2\langle T\rangle = -\langle U\rangle$ fixes the total energy
$E = T+U = -\langle T\rangle = \langle U\rangle/2 < 0$. For a Plummer
sphere of total mass $M$ and scale radius $a$:

$$\langle U\rangle = -\frac{3\pi}{32}\frac{GM^2}{a}, \qquad
\langle T\rangle = \frac{3\pi}{64}\frac{GM^2}{a}, \qquad
E = -\frac{3\pi}{64}\frac{GM^2}{a}.$$

Example: a globular cluster $M=2\times10^5\,M_\odot$, $a=3$ pc
($G M^2/a$ in convenient units: $GM^2/a \approx 6.67\times10^{-8}
\times(4\times10^{38})^2/9.26\times10^{18}\ \text{cgs} \approx
1.15\times10^{51}$ erg). Then $E \approx -0.147\times1.15\times10^{51}
\approx -1.7\times10^{50}$ erg — the energy that must be supplied or
removed to change the cluster's binding. Core collapse releases
potential energy; binary heating returns it as kinetic energy.

## G.2 Half-mass relaxation time — worked evaluation

Spitzer's formula in practical units:

$$t_{rh} \approx 0.138\,
\frac{N^{1/2}\,R_h^{3/2}}{G^{1/2}\bar m^{1/2}\ln\Lambda}\quad
\text{(cgs)}.$$

For $N=10^5$, $R_h=3$ pc, $ar m=0.5\,M_\odot$, $\ln\Lambda=10$:

- Numerator: $N^{1/2}=316$, $R_h^{3/2}=(9.26\times10^{18})^{3/2}
  =2.8\times10^{28}$ cm$^{3/2}$.
- Denominator: $G^{1/2}\bar m^{1/2}\ln\Lambda
  =(6.67\times10^{-8})^{1/2}(1\times10^{33})^{1/2}\times10
  =2.58\times10^{-4}\times3.16\times10^{16}\times10
  =8.2\times10^{13}$.
- $t_{rh}\approx0.138\times316\times2.8\times10^{28}/8.2\times10^{13}
  \approx1.5\times10^{17}$ s $\approx4.7$ Gyr.

This is comparable to a Hubble time — explaining why only the densest
globular clusters (smaller $R_h$, larger $N$) have fully relaxed and
collapsed today, while looser clusters are still evolving.

## G.3 Escaping stars and the tidal radius

A cluster loses stars over its tidal radius $r_t$ where the Galaxy's
tidal field balances self-gravity:

$$r_t \approx R_{GC}\Bigl(\frac{M_{cl}}{3M_{GC}}\Bigr)^{1/3}.$$

For a cluster $M_{cl}=2\times10^5\,M_\odot$ at Galactocentric distance
$R_{GC}=8$ kpc around $M_{GC}\sim10^{11}\,M_\odot$ interior mass:

$$r_t = 8\ \text{kpc}\times\Bigl(\frac{2\times10^5}
{3\times10^{11}}\Bigr)^{1/3} = 8\times(6.7\times10^{-7})^{1/3}
\approx 8\times0.0087 \approx 70\ \text{pc}.$$

Stars diffusing beyond $r_t$ escape on a relaxation timescale; the
cluster evaporates completely in $\sim100\,t_{rh}$ ($\sim10^{11}$ yr
for our example) — longer than a Hubble time, so globular clusters
survive but are gradually dissolving, consistent with the observed
mass function of Milky Way globulars.

## G.4 Scaling relations for direct summation

For a fixed timestep count $N_{step}$, direct-summation cost scales as
$C\propto N^2 N_{step}$. Since $N_{step}\propto t_{sim}/\Delta t$ and
$\Delta t\propto t_{cross}\propto R/\sigma$, for virialized systems
$\sigma\propto\sqrt{GM/R}$ so $t_{cross}\propto\sqrt{R^3/GM}$ —
denser, more massive clusters need *smaller* timesteps, compounding
the $N^2$ cost. This is why $N>10^6$ collisional simulations remain at
the frontier and motivate algorithmic regularization and hybrid
methods.

## G.5 Energy equipartition test

In a relaxed cluster, kinetic energy per star should be ~equal across
masses (equipartition): $\langle\tfrac12 m_i v_i^2\rangle \approx
\tfrac32 kT_{eff}$. Simulations show this holds approximately in the
halo but fails in the core where massive stars dominate and binaries
violate equipartition — a useful diagnostic that the code correctly
captures mass segregation.

======================================================================
APPENDIX H — RELAXATION, COLLISIONALITY, AND THE VALIDITY OF N-BODY
======================================================================

## H.1 When is a system collisional?

A system is collisional if two-body relaxation acts over the system's
lifetime: $t_{rel} < t_{Hubble}$. Star clusters ($t_{rel}\sim10^9$ yr)
are collisional; galaxies and dark-matter halos ($t_{rel}\gg t_{Hubble}$)
are collisionless. This distinction dictates the numerical method:
collisional systems need direct summation to resolve individual
encounters; collisionless systems need only the smooth potential and
can use tree/FMM methods.

## H.2 The Coulomb logarithm

The effective range of gravitational encounters is set by the ratio of
maximum to minimum impact parameter: $\ln\Lambda = \ln(b_{max}/b_{min})$.
For clusters $b_{max}\sim R$ and $b_{min}\sim$ the larger of the stellar
radius or the distance of closest approach in a 90° deflection,
$\ln\Lambda\sim10$–$15$ typically. For galaxies it can be larger;
using the wrong $\ln\Lambda$ changes $t_{rel}$ by tens of percent.

## H.3 Granularity and shot noise

An N-body simulation of a collisionless system approximates a smooth
density field with $N$ discrete particles; Poisson fluctuations in the
force produce artificial two-body relaxation on a timescale
$t_{rel}^{sim}\propto N/\ln N$ — the same formula as a real cluster.
Thus an $N$-body galaxy simulation is *itself* a collisional system
with relaxation time scaled by $N$: choosing $N\gtrsim10^5$–$10^6$
particles suppresses artificial relaxation below a Hubble time for
most galactic problems. This is the fundamental reason cosmological
simulations need hundreds of millions of particles.

## H.4 Post-Newtonian and relativistic extensions

For compact-object binaries (neutron stars, black holes), Newtonian
N-body is insufficient; post-Newtonian (PN) corrections through 2.5PN
order add periastron precession and gravitational-wave damping (see
`relativistic_orbital_dynamics.md` and `24_GRAVITATIONAL_WAVES/`).
In cluster simulations, PN terms are included only for compact
binaries; the rest of the cluster remains Newtonian — a hybrid
justified because GR corrections scale as $(v/c)^2\sim10^{-6}$ for
stellar velocities.

## H.5 Summary of validity domains

- Newtonian point-mass N-body: valid for $v\ll c$, separations
  $\gg$ Schwarzschild radii, non-relativistic encounters.
- Direct summation needed when $t_{rel}<t_{sim}$ or close encounters
  matter.
- Tree/FMM valid only for collisionless, smooth-potential problems.
- Regularization required for any system producing hard binaries or
  arbitrarily close approaches.
- Softening is a modeling choice that trades physical fidelity for
  stability — always document its value and test convergence.

## H.6 Scaling summary table

| Quantity | Scaling | Example |
|---|---|---|
| Force cost (direct) | $O(N^2)$ per step | $N=10^5$ → $5\times10^9$ evals |
| Relaxation time | $\propto N/\ln N\times t_{cross}$ | globular $\sim10^9$ yr |
| Core-collapse time | $\sim15$–$300\,t_{rel}$ | $\sim10^{10}$ yr |
| Evaporation time | $\sim100\,t_{rh}$ | $\sim10^{11}$ yr |
| Binary heating rate | $\propto n_b G^2m^3/\sigma$ | balances collapse |
| Artificial relaxation (sim) | $\propto N/\ln N$ | need $N\gtrsim10^5$ for galaxies |
| GPU speedup (direct) | $10$–$100\times$ CPU | enables $N\sim10^6$ clusters |
| Tree-code cost | $O(N\log N)$ | cosmological $N\sim10^9$ feasible |

## H.7 Open numerical challenges

- **Stochastic star formation and feedback** couple N-body gravity to
  gas physics, requiring hybrid N-body + hydrodynamics codes.
- **Live stellar evolution** changes masses during the simulation,
  coupling dynamics to stellar-physics prescriptions.
- **Machine-learning force surrogates** promise orders-of-magnitude
  speedups but remain PRELIMINARY; validation against direct summation
  is essential before trusting them for collisional dynamics.
- **Relativistic dynamics** for compact-object mergers requires
  PN or full-GR extensions; Newtonian N-body underestimates merger
  rates and misestimates recoil velocities. These challenges define
  the current research frontier in computational stellar dynamics.

## 22. Bibliography

**Books:** Aarseth, *Gravitational N-Body Simulations* (2003);
Binney & Tremaine, *Galactic Dynamics* (2nd ed., 2008); Hut et al.,
*The Art of Computational Science* (2009); Springer, *Cosmological
N-body Simulations* review chapters.

**Original papers:** Holmberg (1941) ApJ; Barnes & Hut (1986) Nature 324,
446; Greengard & Rokhlin (1987) J. Comput. Phys.; Springel et al.
(2001) MNRAS 328, 726; Wang et al. (2020) MNRAS 505, 505; Laskar (1989,
1990) Nature/A&A on Solar System chaos.

**Codes/software:** NBODY6/7, REBOUND (Rein & Liu 2012), GADGET-4
(Springel et al. 2021), PH4, Arepo.

## 23. Glossary

- **Direct summation:** computing all $N(N-1)/2$ pairwise forces.
- **Softening $\varepsilon$:** length scale replacing $r$ by
  $\sqrt{r^2+\varepsilon^2}$ to avoid singularities.
- **KS regularization:** coordinate/time transform removing two-body
  collision singularities.
- **Two-body relaxation:** cumulative effect of distant encounters
  randomizing orbits.
- **Symplectic integrator:** time-reversible scheme conserving phase-space
  volume; bounded energy error.
- **Chain regularization:** simultaneous KS treatment of multiple tight
  binaries in cluster cores.

## 24. Equation and Symbol Index

$\ddot{\mathbf r}_i$ above; $t_{rel}\approx0.1(N/\ln N)t_{cross}$;
$t_{cross}=R/\sigma$; opening-angle criterion $s/d\le\theta$; leapfrog
kick–drift–kick; virial theorem $2\langle T\rangle=-\langle U\rangle$.

## 25. Suggested Further Study

Aarseth (2003); Binney & Tremaine chs. 1–2, 7; Hut, Makino & McMillan
review (ARA&A 1995); numerical experimentation with REBOUND and NBODY6++.

======================================================================
APPENDIX A — THE N-BODY EQUATIONS IN DETAIL
======================================================================

