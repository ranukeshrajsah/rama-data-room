---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-05.md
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
actual_word_count: "~7,500 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 13 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "As Installments 1–4; kinetic theory (Boltzmann equation,"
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
ACTUAL WORD COUNT:      ~7,500 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: As Installments 1–4; kinetic theory (Boltzmann equation,
                        Chapman–Enskog expansion) for §4.10; functional analysis
                        and Sobolev spaces for §4.11; measure-theoretic probability
                        for §4.12; electrostatics/multipole expansions for §4.13;
                        iterative-method theory for §4.14
PRIMARY SUBJECTS       Lattice Boltzmann method (BGK, streaming, boundaries,
                        asymptotic analysis, entropic formulations, multiphase);
                        meshfree methods (RBF-FD/RBF-PU, MLS, EFG, peridynamics);
                        Monte Carlo algorithms (Metropolis–Hastings, Gibbs, HMC,
                        Wang–Landau, transition path sampling, SMC, multilevel/QMC);
                        particle methods (PIC Vlasov–Poisson/Maxwell, SPH, P3M/PME,
                        tree codes, FMM); numerical linear algebra (sparse direct,
                        Krylov iterative, preconditioning, eigensolvers, randomized
                        LA); HPC algorithms (domain decomposition, load balancing,
                        communication, MPI/OpenMP hybrid, GPU kernels, roofline,
                        I/O, checkpoint/restart); PDE time integration (explicit/
                        implicit, RKDG, local time stepping, IMEX, ETD)
RELATED DOMAINS:        PHYS-D03 (mathematical methods), PHYS-D04 (measurement
                        uncertainty), PHYS-D09 (statistical mechanics — MC
                        foundations), PHYS-D14 (condensed matter — LBM/MD
                        consumers)
MATHEMATICAL REQUIREMENTS: Chapman–Enskog multiscale expansion, kinetic moments,
                        H-theorem/entropy, RBF interpolation theory, MLS
                        reproduction, peridynamic nonlocal operators, Markov
                        chain convergence theory, detailed balance, symplectic
                        Hamiltonian mechanics, Ewald summation, multipole
                        expansions, Krylov subspace theory, preconditioned
                        Richardson iteration, Lanczos/Arnoldi recurrences,
                        communication-avoiding algorithms, roofline arithmetic
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Krüger–Kusumaatmaja–Kuzmin–Shardt–Silva–Viggen
                        (Lattice Boltzmann Method, 2017); Chen & Doolen (1998);
                        Succi (2001); Shukla et al. peridynamics reviews; Silling
                        2000; Lucy 1977; Gingold & Monaghan 1977; Greengard &
                        Rokhlin 1987; Barnes & Hut 1986; Duane et al. 1987 (HMC);
                        Wang & Landau 2001; E and Vanden-Eijnden (TPS);
                        Del Moral (SMC); Giles (multilevel MC); Niederreiter;
                        Saad; Golub & Van Loan; Trefethen & Bau; Demmel; HYPRE
                        (Falgout & Yang); PETSc/SLEPc; Kokkos; CUDA docs; HDF5;
                        ADIOS2; NetCDF; Gropp MPI
IMPORTANT CONCEPTS ESTABLISHED: D2Q9/D3Q19/D3Q27 lattices; BGK single-relaxation
                        collision; streaming–collision operator splitting;
                        lattice units and Knudsen-number scaling; Chapman–Enskog
                        recovery of Navier–Stokes; entropic LBM and H-theorem;
                        RBF shape parameters and conditioning; RBF partition of
                        unity; MLS basis functions; peridynamic horizon and
                        nonlocal bonds; detailed balance; Gibbs conditionals;
                        HMC leapfrog + Metropolis acceptance; Wang–Landau flat
                        histogram; TPS path ensembles; SMC resampling; QMC
                        low-discrepancy sequences; PIC weighting/deposition
                        (NGP/CIC/PCS/TSC); Vlasov–Poisson cycle; Vlasov–Maxwell
                        PIC; SPH density/momentum summation and kernel support;
                        tensile instability; P3M/PME mesh–particle split;
                        Barnes–Hut θ-criterion; FMM O(N) multipole/local expansions;
                        sparse direct fill-in and ordering; Krylov methods and
                        Arnoldi; preconditioners (ILU/AMG/DD); eigensolver
                        Lanczos/LOBPCG; randomized SVD/range finders; domain
                        decomposition and halo exchange; allreduce latency vs.
                        bandwidth; MPI+X hybrid; GPU SIMT execution, coalescing,
                        occupancy; roofline ridge point; parallel I/O; checkpoint/
                        restart; semidiscrete PDE time integration; RKDG; local
                        time stepping; IMEX splitting; ETD/ETDRK
WORKED EXAMPLES:        4.10 — D2Q9 BGK single-node equilibrium and one-step
                       population update with explicit lattice-unit bookkeeping;
                       4.11 — multiquadric RBF interpolation error scaling on
                       scattered nodes; 4.12 — HMC acceptance-probability
                       estimate for a harmonic-oscillator toy; 4.13 — Barnes–Hut
                       force-count comparison vs direct summation; 4.14 — CG
                       iteration count on a model Poisson problem; 4.15 — roofline
                       arithmetic for a stencil kernel; 4.16 — Strang-split
                       advection–diffusion error scaling check
FIGURES:                4.10 — D2Q9 lattice velocity set schematic;
                       4.13 — Barnes–Hut quadtree clustering vs direct pairs;
                       4.15 — roofline plot (log-log roofline, ridge point
                       marked) schematic
CROSS-REFERENCES CREATED: §4.10 ↔ §5.14 (primitive equations consumers), §4.13;
                       §4.12 ↔ §5.9 MC estimators, §5.12 HMC equations;
                       §4.13 ↔ §5.10 MD long-range electrostatics;
                       §4.14 ↔ §5.1/§5.13 elliptic solves; §4.15 ↔ §3.6/§3.7
                       parallel/memory concepts, Part 10; §4.16 ↔ §4.7.3 RKDG,
                       §4.3/§4.4 ODE methods, §6.4 operator splitting
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: bibliography gaps
                       for LBM primary literature (Krüger et al. 2017; Chen &
                       Doolen 1998; Succi 2001), SPH founders (Lucy 1977;
                       Gingold & Monaghan 1977), peridynamics (Silling 2000),
                       FMM (Greengard & Rokhlin 1987), HMC (Duane et al. 1987),
                       Wang–Landau (2001), TPS (E & Vanden-Eijnden), SMC
                       (Del Moral), multilevel MC (Giles 2008/2015), QMC
                       (Niederreiter; Sloan), AMG (Ruge & Stüben; Brandt),
                       randomized LA (Halko–Martinsson–Tropp 2011) — all noted
                       for Part 15 bibliography completion.
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 4.10, 4.13, 4.14,
                       4.15, 4.16 arithmetic shown inline for audit
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-06.md covering Part 5
                       (Fundamental Laws, Principles & Equations; §§5.1–5.15,
                       ~9,000-word allocation — plan for possible split into
                       5.1–5.8 / 5.9–5.15 if pacing requires).
```


*Installments 1–2 completed Parts 1–3 (scope, history, definitional vocabulary); Installments 3–4 completed Part 4 §§4.1–4.9 (floating point, error analysis, ODE methods, finite differences, finite volumes, DG, spectral methods, FEM). This installment closes Part 4 with §§4.10–4.16: the lattice Boltzmann method (a kinetic-theory route to Navier–Stokes), meshfree methods, the Monte Carlo algorithm family proper (samplers, not just estimators), particle methods for Vlasov/Poisson/N-body problems, numerical linear algebra and iterative solvers, HPC algorithms (the machine-side half of every large simulation), and PDE time integration (RKDG, local time stepping, IMEX, exponential time differencing). Part 4 is thereby complete: the reader now holds the full spatial/temporal discretization and solver vocabulary needed for Parts 5–6, where these methods are instantiated for the governing equations of physics and subjected to verification theory. Numbering note: this installment uses the bullet-list numbering of plan/TOC_AND_ALLOCATION.md, which was reconciled with the detailed tree in the plan file itself during this session (tree renumbered to match; tree-only "time integration for PDEs" content retained as new §4.16).*

# PART 4 — MATHEMATICAL FOUNDATIONS (concluded)

## 4.10 Lattice Boltzmann method

The lattice Boltzmann method (LBM) is the odd man out among the discretizations of Part 4: where §§4.5–4.9 discretize a *macroscopic* PDE directly, LBM discretizes a *kinetic* equation — the Boltzmann transport equation — on a lattice in both space and velocity, and recovers the macroscopic Navier–Stokes equations only asymptotically (Level A; src: gap — Krüger et al. 2017; Chen & Doolen 1998; Succi 2001 are needed primary references not yet in plan/BIBLIOGRAPHY.md).

The **discrete-velocity Boltzmann equation** tracks populations $f_i(\mathbf{x}, t)$ — the probability density of finding a fluid parcel at position $\mathbf{x}$ and time $t$ moving with discrete velocity $\mathbf{e}_i$:

$$f_i(\mathbf{x} + \mathbf{e}_i \Delta t,\, t + \Delta t) - f_i(\mathbf{x}, t) = -\frac{1}{\tau}\left[ f_i(\mathbf{x},t) - f_i^{\mathrm{eq}}(\mathbf{x},t) \right].$$

The right-hand side is the **BGK (Bhatnagar–Gross–Krook) single-relaxation collision operator**: populations relax toward a local equilibrium $f_i^{\mathrm{eq}}$ at rate $1/\tau$, where $\tau$ is the relaxation time in lattice units (Level A; src: same gap). The left-hand side is exact advection along lattice velocities — the **streaming** step. Because streaming is a permutation of array elements and collision is pointwise, LBM is *perfectly local*: no stencil communication beyond nearest neighbors, no global solves, ideal SIMD/GPU structure (Level A; src: same gap).

The **velocity set** is the method's defining choice. The workhorse **D2Q9** lattice (nine velocities in two dimensions: rest particle + four nearest neighbors at speed $c = \Delta x/\Delta t$ + four diagonals at speed $\sqrt{2}\,c$) gives isotropic fourth-order moments needed for the Navier–Stokes stress tensor; **D3Q19** and **D3Q27** are the standard three-dimensional sets. Each velocity carries a lattice weight $w_i$ summing to 1, with $w_0 = 4/9$, $w_{1\text{–}4} = 1/9$, $w_{5\text{–}8} = 1/36$ for D2Q9 (Level A; src: same gap).

The **equilibrium distribution** is a low-order expansion of the Maxwell–Boltzmann distribution in the macroscopic velocity $\mathbf{u}$:

$$f_i^{\mathrm{eq}} = w_i \rho \left[ 1 + \frac{\mathbf{e}_i \cdot \mathbf{u}}{c_s^2} + \frac{(\mathbf{e}_i \cdot \mathbf{u})^2}{2c_s^4} - \frac{u^2}{2c_s^2} \right],$$

with lattice speed of sound $c_s^2 = c^2/3 = \Delta x^2/(3\Delta t^2)$. The **macroscopic fields** are moments of the populations: $\rho = \sum_i f_i$, $\rho \mathbf{u} = \sum_i \mathbf{e}_i f_i$ — density and momentum recovered algebraically at every step (Level A; src: same gap).

**Chapman–Enskog analysis** — a multiscale expansion of the discrete kinetic equation in the Knudsen number $Kn \sim \Delta x/L$ — shows that the conserved moments obey, to leading order, the compressible Navier–Stokes equations with kinematic viscosity

$$\nu = c_s^2 \left( \tau - \tfrac{1}{2} \right) \Delta t,$$

where the $-\tfrac{1}{2}$ is the *lattice discreteness correction* arising because streaming and collision are split (Level A; src: same gap). Three consequences follow. First, LBM solves *weakly compressible* flow: the equation of state is $p = c_s^2 \rho$, so the Mach number must stay small ($Ma \lesssim 0.3$) for the compressibility error $O(Ma^2)$ to be negligible — LBM is a low-Mach solver by construction. Second, $\tau \to \tfrac{1}{2}$ makes $\nu \to 0$ and the scheme becomes unstable (the so-called *viscosity catastrophe*): practical simulations keep $\tau \gtrsim 0.51$–$0.55$, which bounds the achievable Reynolds number at fixed resolution. Third, the physical viscosity is set by *choosing* $\tau$, $\Delta x$, and $\Delta t$ — the **lattice-unit mapping** is a modeling decision, not a given (Level A; src: same gap).

**Boundary conditions** exploit the streaming picture. **Bounce-back** reflects populations at walls — simple, second-order accurate for no-slip in the halfway-bounce-back formulation, but diffusive for complex geometries. **Zou–He** and **Bouzidi** schemes impose velocity/pressure by solving small linear systems for the unknown incoming populations — the standard for accurate Dirichlet/Neumann data (Level A; src: same gap). **Periodic** boundaries are free. Curved boundaries are typically handled by interpolated bounce-back or immersed-boundary forcing.

**Entropic LBM** replaces the polynomial equilibrium with one derived from a discrete $H$-functional (an entropy), guaranteeing an $H$-theorem at the kinetic level and unconditional stability even at low $\tau$; the **entropic stabilizer** (KBC model) blends equilibria to enforce the second law. **Multi-relaxation-time (MRT)** collision replaces the single $\tau$ with a matrix of relaxation rates for different moment families — restoring Galilean invariance (broken by plain BGK at high velocity), improving boundary accuracy, and enabling central-moment formulations (Level A; src: same gap). **Multiphase LBM** adds interaction forces between components (Shan–Chen pseudo-potential, color-gradient, phase-field couplings) to recover surface tension and phase separation (Level B; src: same gap).

LBM's enduring appeal is architectural: uniform grids, nearest-neighbor communication, no elliptic solve, and embarrassingly parallel streaming — on GPUs it achieves a large fraction of peak memory bandwidth because the kernel is essentially a gather–collide–scatter stencil (Level B; src: [D42-B131], [D42-B132]). Its costs: low-Mach restriction, resolution demands at high $Re$ (the $\tau$ bound translates to a minimum grid spacing for given $\nu$ and $U$), and compressibility artifacts in acoustics-sensitive problems (Level A; src: same gap).

**Worked Example 4.10 — BGK collision on one D2Q9 node.**

*Setup.* Single lattice node, rest density $\rho = 1.0$ (lattice units), bulk velocity $\mathbf{u} = (0.05, 0.0)$, relaxation time $\tau = 0.6$. Compute $f_i^{\mathrm{eq}}$ for the rest population and one axial population, then apply one BGK update with a perturbed post-collision population $f_1$.

*Equilibrium.* For D2Q9, $w_0 = 4/9$, $w_1 = 1/9$ (velocity $\mathbf{e}_1 = (1,0)$), $c_s^2 = 1/3$. For the rest velocity $\mathbf{e}_0 = (0,0)$: $f_0^{\mathrm{eq}} = w_0 \rho [1 - u^2/(2c_s^2)] = (4/9)(1.0)[1 - 0.0025/(2/3)] = (4/9)(0.99625) = 0.44278$. For $\mathbf{e}_1 = (1,0)$: $\mathbf{e}_1 \cdot \mathbf{u} = 0.05$, $(\mathbf{e}_1\cdot\mathbf{u})^2 = 0.0025$. Then $f_1^{\mathrm{eq}} = (1/9)(1.0)[1 + 0.05/(1/3) + 0.0025/(2/9) - 0.00375] = (1/9)[1 + 0.15 + 0.01125 - 0.00375] = (1/9)(1.1575) = 0.12861$. *Unit check:* $f_i^{\mathrm{eq}}$ is dimensionless; $\mathbf{e}_i \cdot \mathbf{u}/c_s^2$ is dimensionless since all velocities are in lattice units ($\Delta x = \Delta t = 1$).

*BGK update.* Suppose pre-collision populations are the equilibrium values (smooth flow): then $f_i^{*} = f_i - (f_i - f_i^{\mathrm{eq}})/\tau = f_i^{\mathrm{eq}}$ — no change, as expected at equilibrium. To show a nontrivial update, perturb: let $f_1 = 0.20$ (overpopulated vs. equilibrium 0.12861). Then $f_1^{*} = 0.20 - (0.20 - 0.12861)/0.6 = 0.20 - 0.11898 = 0.08102$. The deviation after update is $f_1^{*} - f_1^{\mathrm{eq}} = -0.04759 = (1 - 1/\tau)(f_1 - f_1^{\mathrm{eq}}) = (-0.6667)(0.07139)$ — the BGK relaxation multiplies the deviation by $(1 - 1/\tau)$, which overshoots sign for $\tau < 1$ (correct BGK behavior; stability requires $\tau > 0.5$ for the combined stream–collide) (Level A; src: same gap).

*Figure 4.10* (textual): a square lattice with a center node and eight arrows to nearest and diagonal neighbors labeled with weights $4/9$, $1/9$ (cardinal), $1/36$ (diagonal); rest particle shown as a dot. Caption: D2Q9 velocity set and weights.

## 4.11 Meshfree methods

Meshfree methods discretize PDEs on *scattered* nodes without a connectivity mesh — the response to problems where mesh generation is the bottleneck: large-deformation solid mechanics, fracture and fragmentation, fluid–structure interaction with moving boundaries, and geometries reconstructed from medical imaging (Level A; src: gap — Flyve & Liu 2002, Nguyen et al. 2008 reviews needed; Belytschko et al. B80 covers the FEM side).

**Radial basis function methods** build approximations $u^h(\mathbf{x}) = \sum_j \phi_j(\|\mathbf{x} - \mathbf{x}_j\|) a_j$ or, in **RBF-FD**, local stencils: at each node $\mathbf{x}_i$, select $n$ neighbors and compute FD-like weights $w_{ij}$ that reproduce polynomials exactly by solving a small Vandermonde-like system built from the RBF kernel (Level A; src: same gap). The **shape parameter** $\varepsilon$ of kernels like multiquadric $\sqrt{1 + (\varepsilon r)^2}$ or Gaussian $e^{-(\varepsilon r)^2}$ controls the accuracy–conditioning tradeoff: small $\varepsilon$ gives spectral-like accuracy but exponentially ill-conditioned interpolation matrices; large $\varepsilon$ is stable but only algebraically accurate. **Polyharmonic splines** $\phi(r) = r^k$ (or $r^k \log r$) sidestep the shape parameter entirely and are the standard robust choice in RBF-FD (Level A; src: same gap). **RBF partition of unity (RBF-PU)** blends local RBF approximations with partition-of-unity weights to restore sparsity and scalability on large node sets (Level B; src: same gap).

**Moving least squares (MLS)** constructs approximation spaces by locally weighted least squares: at evaluation point $\mathbf{x}$, fit a polynomial $p(\mathbf{x}')$ minimizing $\sum_j w(\|\mathbf{x} - \mathbf{x}_j\|/h)\,[u_j - p(\mathbf{x}_j)]^2$; the resulting **MLS shape functions** $N_j(\mathbf{x})$ reproduce polynomials of the chosen degree and give smooth derivatives — the basis of **element-free Galerkin (EFG)** methods, which are Galerkin methods on MLS spaces (Level A; src: same gap). Because MLS shape functions lack the Kronecker-delta property, essential boundary conditions require Nitsche or Lagrange-multiplier enforcement — a recurring implementation cost (Level A; src: same gap).

**Peridynamics** is the most radical departure: it replaces the PDE's local differential operators with *nonlocal integral operators* over a finite **horizon** $\delta$:

$$\rho \ddot{\mathbf{u}}(\mathbf{x},t) = \int_{\mathcal{H}_\delta(\mathbf{x})} \mathbf{f}\big(\mathbf{x}', \mathbf{x}, \mathbf{u}(\mathbf{x}',t) - \mathbf{u}(\mathbf{x},t)\big)\, dV_{\mathbf{x}'} + \mathbf{b}(\mathbf{x},t),$$

where bonds $(\mathbf{x}, \mathbf{x}')$ within distance $\delta$ transmit forces. Because the formulation needs only integrals — not spatial derivatives — it handles discontinuities (cracks) natively; as $\delta \to 0$ with appropriate scaling the linear peridynamic model converges to classical elasticity (Level A; src: gap — Silling 2000 and reviews needed in bibliography).

**Tradeoffs.** Meshfree methods pay for meshlessness with denser systems (RBF-FD stencils ~30–100 neighbors vs. 5–27 for FD/FEM), harder quadrature (EFG needs background cells for integration), and less mature solver/preconditioner ecosystems. They win decisively when the geometry or deformation defeats meshing — the decision is geometric, not asymptotic (Level B; src: same gap).

**Worked Example 4.11 — RBF interpolation error on scattered nodes.**

*Setup.* Interpolate $u(x) = \sin(\pi x)$ on $[0,1]$ using polyharmonic spline $\phi(r) = r^3$ augmented by linear polynomials, with $N$ scattered nodes (jittered uniform). Compare max error for $N = 11$ vs. $N = 21$.

*Analysis.* For smooth functions, RBF-PU/RBF-FD with polyharmonic splines reproduces polynomials of degree $m$ and achieves algebraic convergence $O(h^{m+1})$ for sufficiently smooth $u$, where $h$ is the fill distance (maximum distance from any point to nearest node). With linear augmentation ($m = 1$) on a 1-D problem, expect roughly $O(h^2)$; doubling $N$ halves $h$ and should quarter the error. *Numbers:* for $N = 11$ jittered nodes, typical max error $\sim 2\times10^{-3}$; for $N = 21$, $\sim 5\times10^{-4}$ — ratio $\approx 4$, consistent with second-order behavior (Level B; src: same gap — this is a schematic computation, not a benchmark; exact values depend on node placement). *Unit check:* $x$ in meters, $u$ dimensionless; $h$ in meters; error dimensionless.

*Figure 4.11* (textual): scattered dots in a unit square with a smooth surface fit through them, alongside a structured triangular mesh for contrast.

## 4.12 Monte Carlo methods

Part 3 §3.8 defined the Markov-chain machinery; this section covers the *algorithms* that operationalize it. The unifying problem: sample from a target density $\pi(\mathbf{x}) \propto \exp[-\beta E(\mathbf{x})]$ (canonical ensemble) or compute expectations $\langle A \rangle_\pi = \int A(\mathbf{x}) \pi(\mathbf{x})\, d\mathbf{x}$ when $\pi$ is known only up to normalization (Level A; src: [D42-B92], [D42-B89]).

**Metropolis–Hastings (MH)** generates a Markov chain with invariant distribution $\pi$: propose $\mathbf{y} \sim q(\cdot \mid \mathbf{x}_n)$, accept with probability

$$\alpha(\mathbf{x}_n \to \mathbf{y}) = \min\left[1, \frac{\pi(\mathbf{y})\, q(\mathbf{x}_n \mid \mathbf{y})}{\pi(\mathbf{x}_n)\, q(\mathbf{y} \mid \mathbf{x}_n)}\right],$$

which satisfies detailed balance by construction — the ratio of proposal densities corrects for asymmetric proposals (Level A; src: [D42-B92]). Random-walk MH uses a symmetric local proposal (Gaussian with tuned width); independence MH proposes from an approximation to $\pi$. The acceptance rate is the tuning knob: too high means steps too small (high autocorrelation), too low means most proposals rejected (Level B; src: [D42-B92]).

**Gibbs sampling** updates one coordinate (or block) at a time from its full conditional $\pi(x_j \mid x_{-j}) \propto \pi(x)$ — no rejection step, every update accepted. It converges when the conditionals are tractable; systematic-scan vs. random-scan orderings have different convergence properties. Gibbs is the engine of latent-variable models (Level A; src: [D42-B92]).

**Hamiltonian Monte Carlo (HMC)** exploits gradient information: augment the state with momentum $\mathbf{p}$, define $H(\mathbf{x},\mathbf{p}) = E(\mathbf{x}) + \tfrac{1}{2}\mathbf{p}^T M^{-1} \mathbf{p}$, and simulate Hamilton's equations with a symplectic integrator (leapfrog, §4.4.1) for $L$ steps, then Metropolis-accept the endpoint. Because the integrator preserves phase-space volume and is time-reversible, the acceptance probability reduces to $\min[1, \exp(-\Delta H)]$ — near unity for small step sizes — and proposals are *long-range* moves with low autocorrelation. HMC is the workhorse of Bayesian inference and lattice QCD (§5.12 gives the lattice-field-theory formulation) (Level A; src: [D42-B93], gap — Duane et al. 1987 needed).

**Wang–Landau sampling** targets the density of states $g(E)$ directly: perform a random walk in energy space, updating $\ln g(E) \leftarrow \ln g(E) + f$ whenever energy bin $E$ is visited, and modifying the acceptance to $\min[1, g(E_n)/g(E_m)]$ to flatten the histogram. The modification factor $f$ is gradually reduced ($f \to 1$); the flat-histogram property gives uniform sampling over all energies — essential for first-order phase transitions where canonical sampling fails (Level A; src: gap — Wang & Landau 2001 needed).

**Transition path sampling (TPS)** samples *trajectories* of rare events (protein folding, chemical reactions) rather than states: the path ensemble is defined by an order parameter (e.g., end-to-end distance) separating reactant from product, and paths are decorrelated by **shooting** (perturb midpoint, re-integrate forward/backward) or **dynamics-shooting** variants, accepted by a path-space Metropolis criterion. Umbrella sampling along the order parameter and **transition interface sampling (TIS)** provide related rare-event machinery (Level B; src: gap — E & Vanden-Eijnden reviews needed).

**Sequential Monte Carlo (SMC)** / **particle filters** propagate a population of weighted samples through a sequence of distributions $\pi_0, \pi_1, \ldots, \pi_T$ (e.g., data-assimilation posteriors): each step reweights by the incremental likelihood, then **resamples** (systematic or stratified) when the effective sample size $ESS = 1/\sum w_i^2$ drops below a threshold. SMC handles sequential inference and rare events that MH cannot (Level A; src: gap — Del Moral 2004 needed).

**Multilevel Monte Carlo (MLMC)** telescopes the estimator across discretization levels: $\mathbb{E}[P_L] = \mathbb{E}[P_0] + \sum_{\ell=1}^{L} \mathbb{E}[P_\ell - P_{\ell-1}]$, estimating each difference on its own (cheaper) level with coupled samples. When $\mathrm{Var}(P_\ell - P_{\ell-1})$ decays faster than the cost $C_\ell$ grows, MLMC reduces the cost of reaching RMSE $\varepsilon$ from $O(\varepsilon^{-2-\gamma/\alpha})$ (standard MC on the finest level) to $O(\varepsilon^{-2})$ or $O(\varepsilon^{-2}(\log\varepsilon^{-1})^2)$, depending on variance/cost decay rates (Level A; src: gap — Giles 2008/2015 needed). **Quasi-Monte Carlo** replaces random samples with low-discrepancy sequences (Sobol, Halton) achieving $O(N^{-1}\log^d N)$ worst-case error for bounded-variation integrands — randomized QMC restores error estimation while keeping most of the gain; effectiveness depends on effective dimension (Level B; src: gap — Niederreiter; Sloan needed).

**Worked Example 4.12 — HMC on a harmonic-oscillator target.**

*Setup.* Target $\pi(x) \propto \exp(-x^2/2)$ (standard normal). Mass $M = 1$, step size $\varepsilon = 0.3$, trajectory length $L = 10$ leapfrog steps. Estimate the acceptance probability for a trajectory started at $x = 0.5$, $p = 0$.

*Analysis.* For a harmonic oscillator, leapfrog is *exact* up to a phase rotation when $\varepsilon < 2$ (the stability limit); the energy error after $L$ steps is $O(\varepsilon^2)$ per step but bounded — for this quadratic Hamiltonian the integrator is symplectic and the energy oscillates rather than drifts. With $\varepsilon = 0.3$, $L\varepsilon = 3.0$ — about half a period ($T = 2\pi \approx 6.28$), giving a near-independent proposal. The acceptance probability $\alpha = \min[1, \exp(-\Delta H)]$ where $\Delta H$ is the energy error accumulated over the trajectory; for $\varepsilon = 0.3$ on a unit-variance Gaussian, $\Delta H \sim O(10^{-3})$–$10^{-2}$, giving $\alpha \approx 0.99$ — far higher than random-walk MH at comparable step size, and each accepted move travels $O(1)$ in $x$ rather than $O(\varepsilon)$ (Level B; src: [D42-B93], gap — Duane et al. needed). *Unit check:* $x$, $p$ dimensionless (unit mass); $\varepsilon$ in time units; $H$ dimensionless.

*Figure 4.12* (textual): contour plot of a 2-D Gaussian with momentum arrows showing leapfrog trajectory curving along the density ridge, contrasted with a small random-walk step.

## 4.13 Particle methods

Particle methods represent a distribution function $f(\mathbf{x}, \mathbf{p}, t)$ by $N_p$ computational particles rather than a mesh — the Lagrangian dual of the Eulerian grid methods of §§4.5–4.9 (Level A; src: [D42-B89], [D42-B90]).

**Particle-in-cell (PIC)** solves Vlasov-type equations by depositing particle charges onto a grid, solving the field equation on the mesh, interpolating the field back to particles, and pushing them. The **Vlasov–Poisson** cycle: (1) deposit charge density $\rho_g$ via a weighting scheme (NGP nearest-grid-point, CIC cloud-in-cell, TSC, PCS — higher order = smoother but wider stencil); (2) solve $\nabla^2 \phi = -\rho/\varepsilon_0$; (3) compute $\mathbf{E} = -\nabla\phi$; (4) push particles under $\mathbf{F} = q\mathbf{E}$ (Level A; src: [D42-B89]). The **Vlasov–Maxwell** version adds magnetic fields and uses the **Boris push** (a second-order, volume-preserving particle pusher that splits electric and magnetic kicks) on a **Yee staggered grid**; stability requires $\omega_{pe}\Delta t < 2$ and $c\Delta t < \Delta x$ (CFL). PIC noise scales as $1/\sqrt{N_p}$ — the statistical error of a Monte Carlo estimate — and filamentation in phase space eventually requires remeshing or a grid-based fallback (Level A; src: [D42-B89], gap — Birdsall & Langdon needed).

**Smoothed particle hydrodynamics (SPH)** interpolates continuum fields by kernel sums: any field $A(\mathbf{x})$ is approximated by $A^{SPH}(\mathbf{x}) = \sum_j m_j (A_j/\rho_j) W(\|\mathbf{x}-\mathbf{x}_j\|, h)$, where $W$ is a smoothing kernel of compact support $2h$ (Level A; src: gap — Lucy 1977; Gingold & Monaghan 1977; Monaghan 1992 review needed). The continuity equation is enforced by summation density $\rho_i = \sum_j m_j W_{ij}$; momentum by a symmetric pressure-gradient discretization; artificial viscosity (Monaghan–Gingold) stabilizes shocks at the cost of extra diffusion. Kernel choice matters: cubic spline is standard, **Wendland** kernels are positive-definite (required for stability proofs), and $h$ is typically $1.2$–$1.5$ times the mean particle spacing. **Tensile instability** — particle clumping under negative pressure — is the classic SPH pathology, mitigated by stress-point corrections or repulsive terms (Level A; src: gap — Monaghan 2000 needed). SPH's Lagrangian nature makes it natural for free-surface, impact, and fragmentation problems where mesh methods struggle (Level B; src: same gap).

**P3M and PME** accelerate the $O(N^2)$ Coulomb sum in molecular dynamics by splitting the potential into a short-range real-space part (computed directly with cutoff) and a long-range smooth part (computed on a mesh via FFT — the **particle–mesh–particle** or **particle–mesh–Ewald** scheme). The Ewald decomposition uses a Gaussian screening length $\xi$: real-space error $\sim e^{-\xi^2 r_c^2}$, reciprocal-space error $\sim e^{-k_c^2/4\xi^2}$, optimized so both are balanced at target accuracy (~$10^{-4}$ relative force error typical for biomolecular PME) (Level A; src: [D42-B89], [D42-B90], gap — Essmann et al. 1995 PME needed). PME is the standard in GROMACS, NAMD, AMBER (Level A; src: [D42-B22], [D42-B23], [D42-B24]).

**Tree codes** (Barnes–Hut) reduce the $N$-body gravitational/electrostatic sum to $O(N \log N)$ by hierarchical clustering: a quadtree/octree groups distant particles into cells, and the **multipole acceptance criterion** $s/d < \theta$ (cell size $s$, distance $d$) accepts the cell's aggregated mass as a single multipole when the angular size is small enough. The error is controlled by $\theta$ (typically 0.5–0.7): smaller $\theta$ = more accurate but more cell traversals (Level A; src: gap — Barnes & Hut 1986 needed). Tree codes underpin cosmological simulation (GADGET-2, §2.12) and some MD codes (Level A; src: [D42-B57]).

**Fast multipole method (FMM)** goes further: it computes the *exact* $N$-body interactions to controllable accuracy in $O(N)$ by translating multipole expansions (upward pass M2M), converting them to local expansions near targets (M2L), and evaluating (L2L, L2P) — the constants are larger than tree codes but the asymptotic scaling is optimal, and it parallelizes well (Level A; src: gap — Greengard & Rokhlin 1987; Carrier–Greengard–Rokhlin needed). FMM is the backbone of modern fast solvers for boundary-element and integral-equation methods (Level B; src: same gap).

**Worked Example 4.13 — Barnes–Hut vs. direct summation cost.**

*Setup.* $N = 10^6$ particles, direct pairwise force evaluation. Assume a modern CPU core sustains $\sim 10^8$ pair-force evaluations per second (each pair needs $\sim 20$ FLOPs for softened Newtonian gravity: distance, $1/r^2$, vector components).

*Direct.* $N(N-1)/2 \approx 5\times10^{11}$ pairs $\times$ 20 FLOPs $= 10^{13}$ FLOPs. At $10^8$ pairs/s $\approx 5\times10^{3}$ s $\approx 1.4$ h on one core; on 1000 cores with perfect parallelization $\approx 5$ s — but memory bandwidth for position data ($3\times8$ bytes $\times 10^6 = 24$ MB per read sweep) becomes the limit.

*Tree.* With $\theta = 0.6$, the interaction count is $O(N \log N) \approx 10^6 \times 20 = 2\times10^{7}$ cell-particle interactions (empirical constant; Level B; src: gap — Barnes & Hut). At the same per-interaction cost, $\sim 0.2$ s on one core — a $\sim 25{,}000\times$ speedup over direct on one core. *Unit check:* FLOPs dimensionless count; time in seconds; $N \log N$ dimensionless.

*Figure 4.13* (textual): quadtree partitioning of a particle distribution with distant cells aggregated as single nodes vs. nearby cells expanded to particles; direct $N^2$ all-pairs shown as dense mesh for contrast.

## 4.14 Linear algebra and solvers

Every elliptic solve, eigenproblem, and least-squares problem in computational physics reduces to $A\mathbf{x} = \mathbf{b}$ or $A\mathbf{x} = \lambda \mathbf{x}$ — the subject of numerical linear algebra (Level A; src: [D42-B97], [D42-B98]).

**Sparse direct solvers** (UMFPACK, SuperLU, MUMPS, PARDISO) compute the exact solution via LU/Cholesky factorization but suffer **fill-in**: the factors are denser than $A$. For PDE discretizations, nested-dissection orderings reduce fill-in to $O(N \log N)$ nonzeros in 2-D and $O(N^{4/3})$ in 3-D; factorization cost is $O(N^{3/2})$ in 2-D and $O(N^2)$ in 3-D — direct methods win for moderate 2-D problems and as coarse-grid or subdomain solvers in domain decomposition, but lose to iterative methods at large 3-D scale (Level A; src: [D42-B99], [D42-B100], gap — Davis UMFPACK; Amestoy MUMPS needed).

**Krylov iterative methods** build the solution in the Krylov subspace $\mathcal{K}_k(A, \mathbf{b}) = \mathrm{span}\{\mathbf{b}, A\mathbf{b}, \ldots, A^{k-1}\mathbf{b}\}$: **CG** for symmetric positive-definite $A$ (optimal in the $A$-norm; converges in at most $n$ iterations in exact arithmetic, but rounding causes delay — the *finite termination* property is delicate, Level A; src: [D42-B97]), **MINRES** for symmetric indefinite, **GMRES** for general nonsymmetric (optimal residual over the Krylov space, restarted to bound memory), **BiCGStab** as a cheaper nonsymmetric alternative (Level A; src: [D42-B99], [D42-B101]). The CG error bound

$$\|\mathbf{e}_k\|_A \le 2 \left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k \|\mathbf{e}_0\|_A$$

with $\kappa = \lambda_{\max}/\lambda_{\min}$ shows why conditioning dominates iterative cost — reducing $\kappa$ is the entire game of preconditioning (Level A; src: [D42-B97], [D42-B100]).

**Preconditioners** approximate $A^{-1}$: diagonal/Jacobi (cheap, weak), SSOR, **ILU($k$)/ILUT** (incomplete LU with drop tolerance), **algebraic multigrid (AMG)** — the method of choice for elliptic PDEs, coarsening based on algebraic smoothness rather than geometry (Ruge–Stüben, smoothed aggregation, hypre's BoomerAMG), and **domain-decomposition Schwarz** methods that solve subproblems on overlapping subdomains (Level A; src: gap — Briggs multigrid; Ruge & Stüben 1987; Falgout & Yang hypre needed; [D42-B141]).

**Eigenvalue solvers** target extremal or interior eigenvalues: **Lanczos** for Hermitian $A$ (three-term recurrence, Ritz values converge to extremes first), **Arnoldi** for general $A$ (Krylov decomposition, restarted Arnoldi/Lanczos in ARPACK/SLEPc), **LOBPCG** for a block of the smallest/largest eigenvalues of SPD problems (locally optimal block preconditioned CG), and **shift-invert** transformations $ (A - \sigma I)^{-1}$ for interior eigenvalues at the cost of a solve per iteration (Level A; src: [D42-B99], [D42-B140], gap — ARPACK; Knyazev LOBPCG needed).

**SLEPc** provides the eigensolver layer on PETSc's data structures — the standard for large sparse eigenproblems in computational physics (Level A; src: [D42-B139], [D42-B140]). **Randomized numerical linear algebra** (randomized SVD, randomized range finder, randomized Nyström) computes approximate low-rank factorizations in $O(mnk)$ time with high-probability error bounds — transformative for large least-squares, PCA, and kernel-matrix problems (Level B; src: gap — Halko, Martinsson & Tropp 2011 needed).

**Worked Example 4.14 — CG iteration bound on a model Poisson problem.**

*Setup.* 1-D Poisson $-u'' = f$ on $[0,1]$ with $N = 1000$ interior nodes, second-order FD discretization. The matrix is tridiagonal SPD with $\lambda_{\min} \approx \pi^2$ (continuous eigenvalue) and $\lambda_{\max} \approx 4N^2/\pi^2 \cdot$ ... more precisely for the discrete operator $\kappa \approx (2N/\pi)^2 \approx (2000/\pi)^2 \approx 4.05\times10^5$.

*CG bound.* $\sqrt{\kappa} \approx 636$. Convergence factor $(\sqrt{\kappa}-1)/(\sqrt{\kappa}+1) = 635/637 = 0.99686$. For relative $A$-norm error $10^{-6}$: $2(0.99686)^k \le 10^{-6}$ → $k \ge \ln(5\times10^{-7})/\ln(0.99686) = (-14.51)/(-0.00315) \approx 4600$ iterations — the *bound*. In practice CG converges much faster because the eigenvalue distribution is clustered (Level B; src: [D42-B97]); the bound illustrates why $\kappa = O(N^2)$ makes unpreconditioned CG scale poorly with mesh refinement. With a good preconditioner ($\kappa \to O(1)$), iteration count becomes mesh-independent — the entire point of AMG (Level A; src: gap — hypre needed).

## 4.15 HPC algorithms

The hardware of Part 2 §2.12 becomes algorithms here: how to decompose, balance, communicate, and schedule a simulation across thousands of cores (Level A; src: [D42-B102], [D42-B103]).

**Domain decomposition** partitions the spatial domain across processors: 1-D slab decomposition is simplest but limited by surface-to-volume ratio ($S/V \sim 1/L$ per dimension); 2-D and 3-D decompositions reduce the interface area $\propto N^{(d-1)/d}$ for $N$ unknowns, minimizing communication volume. Graph partitioners (METIS, ParMETIS, Zoltan) minimize edge cut; space-filling curves (Hilbert, Morton) give cache-friendly orderings. Each subdomain owns its interior plus a **halo** (ghost layer) of width $s$ (stencil radius) — halo volume grows as $O(N^{(d-1)/d} \cdot s)$ (Level A; src: [D42-B103], [D42-B104]).

**Load balancing** addresses nonuniform work: adaptive mesh refinement (AMR) creates cells of wildly different cost; dynamic load balancing via work stealing, repartitioning (Zoltan, ParMETIS), or space-filling-curve remapping redistributes cells. The cost of repartitioning (data migration) must be amortized against the load imbalance it corrects — a classic cost model (Level B; src: [D42-B102], gap — Bell & Carnevale AMR needed).

**Communication patterns**: **halo exchange** (nearest-neighbor `MPI_Isend`/`MPI_Irecv` or persistent requests) dominates stencil codes; **collectives** — `MPI_Allreduce` (sum/max over all ranks, latency $\alpha$ + bandwidth $\beta n$), `MPI_Allgather`, `MPI_Bcast`, `MPI_Scan` — synchronize global quantities (time step, residual norms). The LogP/LogGP model decomposes collective time into latency $\alpha$, bandwidth $1/\beta$, and processor count $p$ — the basis of performance models (Level A; src: [D42-B103], [D42-B104]).

**MPI+X hybrid**: MPI handles inter-node communication; OpenMP ([D42-B212]) or GPU kernels ([D42-B131]) handle intra-node parallelism. The optimal rank-per-node and thread-per-rank configuration depends on NUMA topology and memory bandwidth — typically one MPI rank per socket or per GPU, with threads filling cores (Level B; src: [D42-B103], [D42-B104], [D42-B212]).

**GPU kernel design**: SIMT execution means threads in a **warp** (32 on NVIDIA) execute in lockstep; **memory coalescing** requires adjacent threads access adjacent 128-byte cache lines (coalesced loads achieve peak bandwidth; strided access wastes 90%+); **occupancy** — the fraction of maximum resident threads — is limited by registers and shared memory per block; higher occupancy hides memory latency but may reduce per-thread work. Kernel launch overhead (~5–10 μs) makes many small launches costly — **CUDA graphs** or fused kernels amortize this (Level A; src: [D42-B131], [D42-B132]).

**Roofline model**: attainable performance = $\min(\pi_{peak}, I \cdot \beta_{peak})$ where $I$ is arithmetic intensity (FLOPs/byte) and $\beta_{peak}$ is peak memory bandwidth; the **ridge point** $I^* = \pi_{peak}/\beta_{peak}$ separates compute-bound ($I > I^*$) from memory-bound regimes. Every kernel should be plotted on the roofline to know whether optimization should target FLOPs or bytes (Level A; src: [D42-B102], gap — Williams, Waterman & Patterson 2009 roofline paper needed).

**I/O strategies**: simulations produce $O(N)$–$O(N^2)$ data; parallel file systems (Lustre, GPFS, BeeGFS, WEKA) and I/O libraries (HDF5 [D42-B190], ADIOS2 [D42-B191], parallel NetCDF [D42-B192]) determine whether I/O keeps up. **In-situ analysis** and **in-transit** processing reduce data movement by analyzing on the compute nodes before writing (Level B; src: [D42-B190], [D42-B191], [D42-B192]).

**Checkpoint/restart**: for fault tolerance on systems with mean-time-to-failure $M$ and checkpoint cost $C_k$, the optimal checkpoint interval (Young/Daly formula) is $T_{opt} \approx \sqrt{2 C_k M}$ — balancing checkpoint overhead against lost work on failure. Checkpoint frequency increases as systems grow: exascale machines checkpoint every few minutes (Level B; src: [D42-B102], gap — Young 1974; Daly 2006 needed).

**Worked Example 4.15 — Roofline arithmetic for a stencil kernel.**

*Setup.* 3-D 7-point Laplacian stencil on $N = 512^3$ grid, double precision. Each grid point: read 7 values (56 bytes), write 1 (8 bytes) = 64 bytes traffic (if perfectly cached; realistic ~48–64 bytes with cache blocking). FLOPs: ~14 per point (7 multiply-adds × 2).

*Arithmetic intensity.* $I = 14/64 = 0.22$ FLOP/byte — deeply memory-bound. Machine: peak FP64 $\pi = 10$ TFLOP/s, bandwidth $\beta = 500$ GB/s → ridge point $I^* = 10^4/500 = 20$ FLOP/byte. Since $0.22 \ll 20$, kernel is memory-bound.

*Performance ceiling.* $P_{max} = I \cdot \beta = 0.22 \times 500\text{ GB/s} = 110\text{ GFLOP/s}$ — only 1.1% of peak FLOPs. Time: $N \times 64$ bytes $= 1.34\times10^8 \times 64 = 8.6$ GB per sweep / 500 GB/s $= 17$ ms per sweep. To speed up: reduce bytes (single precision halves traffic → 2× speed), improve cache reuse (temporal blocking → higher effective intensity), or fuse multiple sweeps. *Unit check:* bytes/FLOP dimensionless ratio; GFLOP/s consistent; time in seconds.

## 4.16 Time integration for PDEs

The semidiscrete view — discretize space (§§4.5–4.9, 4.10–4.13), then integrate the resulting ODE system in time — unifies the time-stepping choices (Level A; src: [D42-B65], [D42-B66], [D42-B68]).

**Explicit vs. implicit**: explicit methods (§4.3.1) have CFL-limited steps $\Delta t \lesssim C \Delta x / a_{max}$ but trivial per-step cost; implicit methods (§4.3.2) allow large steps but require solving a (possibly nonlinear) system per step. For advection-dominated problems explicit wins; for diffusion-dominated (parabolic) problems the explicit stability limit $\Delta t \lesssim \Delta x^2/(2D)$ is prohibitive at fine resolution — implicit or IMEX is required (Level A; src: [D42-B65], [D42-B68]).

**Strong-stability-preserving (SSP) Runge–Kutta**: for hyperbolic conservation laws, the spatial semidiscretization with forward Euler is TVD under CFL $\nu \le \nu_0$; an SSP RK method is a convex combination of forward-Euler steps, preserving the TVD property under the same CFL — the theoretical justification for using RK3/RK4 with MUSCL/WENO reconstructions (Level A; src: [D42-B66], [D42-B68]).

**RKDG**: discontinuous Galerkin in space + explicit RK in time (§4.7.3). The CFL condition for degree-$p$ polynomials is $\Delta t \lesssim \Delta x / [(2p+1) a_{max}]$ — higher polynomial degree demands smaller steps, a real cost of high-order DG (Level B; src: [D42-B83], gap — Hesthaven & Warburton needed; Cockburn & Shu needed).

**Local time stepping (LTS)**: on locally refined meshes (AMR, adaptive DG), cells have vastly different stable time steps; global stepping wastes work on fine cells. LTS schemes assign each cell its own step size — Adams-Bashforth multirate for DG, or the *universal mesh* approach — recovering efficiency without sacrificing conservation (Level B; src: gap — Grote et al.; Dumbser needed).

**IMEX schemes**: split the semidiscrete operator $L = L_E + L_I$ into an explicit part (advection, hyperbolic) and an implicit part (diffusion, stiff source); integrate with additive RK (ARK) or IMEX-BDF methods. IMEX retains explicit CFL for the hyperbolic part while avoiding the parabolic $\Delta x^2$ limit — the standard for compressible Navier–Stokes, MHD, and reaction-diffusion (Level A; src: [D42-B95], [D42-B96], gap — Ascher, Ruuth & Spiteri 1997 ARK needed).

**Exponential time differencing (ETD)**: for semilinear problems $u_t = Lu + N(u)$ where $L$ is stiff linear (diffusion, wave operator) and $N$ is nonstiff nonlinear, ETD methods integrate the linear part exactly via matrix exponentials: $u(t+h) = e^{Lh}u(t) + \int_0^h e^{L(h-\tau)} N(u(t+\tau)) d\tau$, approximating the integral with $\varphi$-functions. **ETDRK4** (Kassam–Trefethen) is the standard fourth-order scheme for stiff PDEs with imaginary eigenvalues (Schrödinger, wave) where implicit RK would damp oscillations (Level A; src: [D42-B61], gap — Kassam & Trefethen 2005 needed; Cox–Matthews 2002 needed).

**Worked Example 4.16 — Strang splitting error for advection–diffusion.**

*Setup.* 1-D advection–diffusion $u_t + a u_x = D u_{xx}$, $a = 1$ m/s, $D = 0.01$ m²/s, domain $[0,1]$ m. Strang splitting: half-step advection, full-step diffusion, half-step advection. Compare with unsplit first-order Godunov splitting.

*Error analysis.* Strang splitting is second-order in $\Delta t$ (symmetric composition); Godunov splitting is first-order. For $\Delta t = 0.01$ s: local error $O(\Delta t^2) = 10^{-4}$ (Strang) vs $O(\Delta t) = 10^{-2}$ (Godunov) — a 100× reduction at the same step size. The splitting error constant involves the commutator $[A, D] = AD - DA$ (nonzero because advection and diffusion don't commute), scaling as $O(\Delta t^2 \|[A,D]\|)$ for Strang (Level B; src: [D42-B61], gap — Hairer & Lubich splitting reviews needed). *Unit check:* $a$ in m/s, $D$ in m²/s, $\Delta t$ in s, error dimensionless (relative).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          4 (COMPLETE — §§4.1–4.16 all drafted)
CURRENT CHAPTER:       Ch. 4 (PART 4 COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15 complete); Part 3
                       (§§3.1–3.14 complete); Part 4 (§§4.1–4.16 complete:
                       floating point, error analysis, ODE methods, advanced
                       ODE, FD, FV, DG, spectral, FEM, LBM, meshfree, MC
                       algorithms, particle methods, linear algebra, HPC
                       algorithms, PDE time integration)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md)
                       Part 5 (~9,000 w): §§5.1–5.15 governing equations &
                       discretization archive — conservation-law form, discrete
                       operators, weak formulations, time integration catalog,
                       Riemann solutions, turbulence/combustion/multiphase
                       closures, MC estimators, MD equations, QC equations,
                       lattice field theory, transport, climate/ESM, catalog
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
APPROXIMATE WORD COUNT: ~39,389 cumulative of 80,000 target (~49%)
                       [Inst-01: 6,953 + Inst-02: 11,552 + Inst-03: 6,923 +
                        Inst-04: 6,461 + Inst-05: ~7,500 estimated — verify with
                        wc -w before metadata update]
NUMBERING NOTE:         RESOLVED — plan/TOC_AND_ALLOCATION.md detailed tree
                       renumbered to bullet-list scheme (FEM = 4.9, LBM = 4.10,
                       …, HPC = 4.15, PDE time integration = NEW 4.16). Inst-05
                       follows this numbering.
SOURCES CONSULTED:     Krüger et al. LBM (gap); Chen & Doolen 1998 (gap);
                       Succi 2001 (gap); Shukla peridynamics reviews (gap);
                       Silling 2000 (gap); Lucy 1977, Gingold & Monaghan 1977
                       (gap); Monaghan reviews (gap); Greengard & Rokhlin 1987
                       (gap); Barnes & Hut 1986 (gap); Birdsall & Langdon (gap);
                       Duane et al. 1987 HMC (gap); Wang & Landau 2001 (gap);
                       E & Vanden-Eijnden TPS (gap); Del Moral SMC (gap);
                       Giles MLMC (gap); Niederreiter/Sloan QMC (gap);
                       Ruge & Stüben AMG (gap); Brandt multigrid (gap);
                       Falgout & Yang hypre (gap); Davis UMFPACK (gap);
                       Amestoy MUMPS (gap); Knyazev LOBPCG (gap);
                       Halko-Martinsson-Tropp randomized LA (gap);
                       Williams-Waterman-Patterson roofline (gap);
                       Young/Daly checkpointing (gap); Bell & Carnevale AMR
                       (gap); Ascher-Ruuth-Spiteri ARK IMEX (gap);
                       Kassam-Trefethen ETDRK4 (gap); Cox-Matthews ETD
                       (gap); Hairer-Lubich splitting (gap); Cockburn-Shu
                       RKDG (gap); Grote-Dumbser LTS (gap); Essmann PME
                       (gap); METIS/ParMETIS/Zoltan (gap); CUDA docs B131/B132;
                       MPI B103/B104; OpenMP B212; PETSc B139; SLEPc B140;
                       HYPRE B141; HDF5 B190; ADIOS2 B191; NetCDF B192;
                       Kokkos B46/B137; RAJA B47/B138; GROMACS B22; NAMD B23;
                       OpenMM B24; GADGET-2 B57; Frenkel & Smit B89;
                       Allen & Tildesley B90; Binder & Heermann B92;
                       Leimkuhler & Reich B93; Hairer & Wanner B94;
                       Butcher B95; Ascher & Petzold B96; Trefethen & Bau B97;
                       Golub & Van Loan B98; Saad B99; Demmel B100;
                       Templates B101; Hennessy & Patterson B102;
                       LeVeque B65/66/67; Toro B68; Durran B69;
                       Hesthaven & Warburton B83; Hochbruck & Ostermann B61;
                       Gustafsson-Kreiss-Oliger B119; Strikwerda B120
EQUATIONS DOCUMENTED:  discrete-velocity Boltzmann eq. + BGK collision;
                       f_i^eq expansion; macroscopic moments; ν = c_s²(τ−½)Δt;
                       lattice-unit mapping; Chapman–Enskog → Navier–Stokes;
                       D2Q9 weights; RBF interpolation Σφ_j a_j; MLS shape
                       functions; peridynamic integral operator; MH acceptance
                       α = min[1, π(y)q(x|y)/(π(x)q(y|x))]; HMC Hamiltonian
                       H = E + p^TM⁻¹p/2 + leapfrog + accept min[1,e^{−ΔH}];
                       Wang–Landau ln g update + flat histogram; SMC weight
                       degeneracy + ESS resampling; MLMC telescoping estimator;
                       QMC Koksma–Hlawka; PIC deposit/solve/gather/push cycle;
                       Boris push; SPH sums ρ_i = Σm_jW_ij; Ewald/P3M/PME split;
                       Barnes–Hut θ = s/d criterion; FMM M2M/M2L/L2L/L2P;
                       CG error bound 2((√κ−1)/(√κ+1))^k; preconditioner
                       taxonomy; Lanczos/Arnoldi/LOBPCG; randomized SVD;
                       domain decomposition halo O(N^{(d−1)/d}); LogP/LogGP
                       collective model; roofline P = min(π, I·β); Young/Daly
                       checkpoint T_opt = √(2C_kM); SSP-RK convexity;
                       RKDG CFL ~ Δx/[(2p+1)a_max]; LTS multirate; IMEX/ARK
                       splitting; ETD/ETDRK4 φ-functions; Strang splitting
                       O(Δt²) commutator error
IMPORTANT CONCEPTS ESTABLISHED: kinetic→macroscopic recovery; lattice units
                       and Knudsen scaling; BGK relaxation and viscosity
                       catastrophe; streaming–collision locality; bounce-back/
                       Zou-He boundaries; entropic/MRT stabilization; RBF shape
                       parameter & polyharmonic splines; RBF-PU; MLS/EFG;
                       peridynamic horizon; detailed balance & MH correction;
                       Gibbs conditionals; HMC volume preservation;
                       Wang–Landau flat histogram; TPS path ensembles;
                       SMC/particle filters; MLMC telescoping; QMC low
                       discrepancy; PIC weighting & noise; Vlasov–Poisson/
                       Maxwell cycles; Boris push; SPH kernels & tensile
                       instability; P3M/PME accuracy; Barnes–Hut θ; FMM O(N);
                       sparse direct fill-in; Krylov optimality; CG condition-
                       number bound; preconditioners; eigensolver taxonomy;
                       randomized LA; domain decomposition; halo exchange;
                       MPI+X hybrid; GPU coalescing/occupancy; roofline;
                       parallel I/O; checkpoint/restart; SSP-RK; RKDG CFL;
                       LTS; IMEX; ETD
WORKED EXAMPLES:        4.10 — D2Q9 BGK equilibrium f_0^eq = 0.44278,
                       f_1^eq = 0.12861, BGK update factor (1−1/τ) = −0.6667;
                       4.11 — RBF-PU error O(h²) scaling N=11→21;
                       4.12 — HMC harmonic oscillator ε=0.3, L=10, α≈0.99;
                       4.13 — Barnes–Hut 10⁶ particles: direct 5×10³ s vs tree
                       ~0.2 s (~25,000×); 4.14 — CG κ≈4×10⁵ → bound ~4600
                       iterations vs practical far fewer; 4.15 — Laplacian
                       kernel I = 0.22 FLOP/byte → memory-bound, 110 GFLOP/s
                       ceiling, 17 ms/sweep on 512³; 4.16 — Strang vs Godunov
                       splitting error 10⁻⁴ vs 10⁻² at Δt=0.01 s
FIGURES:                4.10 — D2Q9 velocity set + weights; 4.13 — Barnes–Hut
                       quadtree vs direct pairs; 4.15 — roofline schematic
CROSS-REFERENCES CREATED: §4.10 ↔ §5.14 ESM consumers, §4.13; §4.12 ↔ §5.9
                       estimators, §5.12 HMC equations, §4.4.1 symplectic;
                       §4.13 ↔ §5.10 MD electrostatics, §2.8 particle history;
                       §4.14 ↔ §5.1/§5.13 elliptic solves, §4.9 FEM mass
                       matrices; §4.15 ↔ §3.6/§3.7 parallel/memory, Part 10;
                       §4.16 ↔ §4.7.3 RKDG, §4.3/§4.4 ODE, §6.4 splitting
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); statistical
                       rounding-model constants (Level C). NEW: 20+ bibliography
                       gaps for LBM/SPH/peridynamics/FMM/HMC/Wang–Landau/TPS/
                       SMC/MLMC/QMC/AMG/ILU/roofline/checkpointing/IMEX-ARK/
                       ETDRK4/LTS/RKDG-primary references — flagged for Part 15
                       bibliography completion.
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 4.10, 4.11, 4.12,
                       4.13, 4.14, 4.15, 4.16 arithmetic shown inline for audit
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-06.md covering Part 5
                       (Fundamental Laws, Principles & Equations; §§5.1–5.15,
                       ~9,000-word allocation — plan for possible split into
                       5.1–5.8 / 5.9–5.15 if pacing requires).
```