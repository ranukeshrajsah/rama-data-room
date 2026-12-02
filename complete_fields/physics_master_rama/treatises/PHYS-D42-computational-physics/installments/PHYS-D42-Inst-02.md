---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-02.md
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
actual_word_count: "11,552 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 of 12 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "As Installment 1; for Part 3, working familiarity with"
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
ACTUAL WORD COUNT:      11,552 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 12 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: As Installment 1; for Part 3, working familiarity with
                        the equations named in Part 1 §1.2
PRIMARY SUBJECTS:       Computational physics history 1950–2026; fundamental concepts
                        and terminology (discretization, error, stability, conservation,
                        parallelism, Monte Carlo, uncertainty, V&V, software, ML, misconceptions)
RELATED DOMAINS:        All domains (D42 is the methodological spine)
MATHEMATICAL REQUIREMENTS: Elementary algebra for definitions; order-of-accuracy and
                        scaling formulas used at statement level
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Fermi–Pasta–Ulam LA-1940 (1955); Lorenz 1963; Hohenberg–Kohn 1964;
                        Kohn–Sham 1965; Wilson 1974; Car–Parrinello 1985; Alder–Wainwright 1957/1959;
                        Rahman 1964; TOP500 lists 1993–2024
SECONDARY SOURCES:      Aspray; Williams; Ceruzzi; Dongarra/Strohmaier/Meuer; TOP500 historical lists;
                        IEEE 754-2019; ASME V&V 20-2009; Wilkinson et al. FAIR 2016
KNOWN LIMITATIONS:      Parts 4–15 incomplete; Part 3 is definitional and deliberately
                        concise — derivations deferred to Parts 4–6
NEXT INSTALLMENT:       PHYS-D42-Inst-03.md (Part 4 §4.1 floating-point arithmetic and
                        §4.2 error analysis)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.5–2.15 (complete), Part 3 §§3.1–3.14 (complete) · **Evidence classification:** epistemic levels A–E; bibliography keys [D42-Bnn] per plan/BIBLIOGRAPHY.md.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*Installment 1 covered §§2.1–2.4. This installment completes Part 2, spanning 1950–2026: the Los Alamos computing culture, the discovery of chaos, the finite-element and particle-method eras, density functional theory and quantum chemistry, lattice field theory, the HPC hardware era, scientific software infrastructure, the AI/ML era, and the discipline's priority disputes.*


![PHYS-D42 Computational Physics: Richardson convergence — trapezoid error vs h](assets/plots/convergence.png) <!-- asset:PHYS-D42-convergence.png -->
## 2.5 Los Alamos computing culture: machines designed around physics

### 2.5.1 MANIAC and the institutionalization of scientific computing

The **MANIAC** — *Mathematical Analyzer, Numerical Integrator, and Computer* — was completed at Los Alamos Scientific Laboratory in 1952, built under **Nicholas Metropolis** with consulting input from **J. Presper Eckert and John Mauchly** of the Moore School (Level B; src: [D42-B226], [D42-B227], [D42-B230]). It was one of the first stored-program machines devoted to scientific computation rather than defense logistics: thousands of vacuum tubes, mercury delay-line memory, and a programming staff drawn from the laboratory's physicists (Level B — precise component counts vary by source; verify at Part 13 archive stage).

MANIAC's significance is institutional, not just technical. Los Alamos did not merely *use* computers; its physicists designed computing around the shape of physics problems — classified weapons calculations, Monte Carlo transport, and eventually the nonlinear lattice problem of §2.5.3. This produced a durable pattern this treatise calls **domain co-design**: the algorithm, the machine architecture, and the physicist's question are developed together, not sequentially. Every modern flagship code — LAMMPS, GROMACS, OpenFOAM, VASP — descends from this Los Alamos culture of physicist-programmers owning their tools end to end (Level B).

### 2.5.2 Metropolis's group and the expansion of Monte Carlo

Between 1953 and the late 1950s, Metropolis's circle at Los Alamos — including **Arianna Rosenbluth and Marshall Rosenbluth**, **Edward Teller**, and later **Michael Creutz** — generalized the 1953 Ising result into a general-purpose physics instrument. Applications expanded to the equation of state of hard-sphere fluids, self-avoiding polymer-chain statistics (the Rosenbluths' 1955 chain-growth algorithm for sampling self-avoiding walks — an early importance-sampling construction), and radiation-transport problems (Level B; src: [D42-B01], [D42-B02], [D42-B92]). Creutz's 1980 work applying Monte Carlo methods to lattice gauge theories (§2.11) is a direct descendant of this group.

Two cultural traits emerged here that distinguish scientific Monte Carlo from generic random sampling: (i) results are reported with *statistical* error bars derived from the sample variance, and (ii) the random number generator and seed are part of the scientific record — reproducibility practices that predated the term "reproducibility" in software science by thirty years (Level B).

### 2.5.3 The Fermi–Pasta–Ulam paradox (1955)

In 1955, **Enrico Fermi, John Pasta, and Stanislaw Ulam**, with essential coding by **Mary Tsingou** (often rendered "FPUT" in later literature), published **"Studies of Nonlinear Problems"**, Los Alamos report LA-1940 (Level A; src: [D42-B06]). They posed a deceptively simple question: take a one-dimensional chain of $N \approx 32$–$64$ masses coupled by *weakly nonlinear* springs (a quadratic and a quartic anharmonic term added to the linear Hooke's-law force) and deposit all the energy in the lowest-frequency normal mode. Linear theory and the equipartition expectation of statistical mechanics say the energy should spread among all modes and the system should "thermalize." MANIAC said otherwise: after an initial transient, the energy sloshed back into the original mode — **recurrence**, not thermalization (Level A for the report's existence and core finding; the precise recurrence time is parameter-dependent and quoted variously — flag Level C).

The FPU "paradox" is historically double-edged. It was *not* initially understood as a discovery about chaos: Fermi and collaborators interpreted the recurrence as evidence of some hidden near-integrability, and the connection to solitons (Zabusky and Kruskal's 1965 numerical experiments showing KdV solitons emerging from FPU-like lattices) and to modern nonlinear dynamics came decades later. But it established three enduring facts for computational physics: (i) a *numerical experiment* — a simulation run on a machine — can falsify a reasonable physical expectation; (ii) nonlinearity can defeat equipartition in ways continuum intuition misses; and (iii) the simulation must be trusted enough to *surprise* — which is only possible because the code's error was understood (Level B). The FPU problem is this treatise's archetype of the numerical-experiment methodology developed formally in Part 8.

## 2.6 Lorenz 1963 and the emergence of numerical chaos

### 2.6.1 Deterministic nonperiodic flow

**Edward Lorenz**, a meteorologist at MIT, published **"Deterministic Nonperiodic Flow"**, *Journal of the Atmospheric Sciences* 20 (1963), 130–141 (Level A; src: [D42-B07]). Lorenz had truncated the Navier–Stokes equations for Rayleigh–Bénard convection to three coupled ODEs and integrated them on a Royal McBee LGP-30 desktop computer — itself a revealing detail: the first great discovery of numerical chaos was made on a *minicomputer* with roughly 6,000 words of memory, not a supercomputer. The three-variable system with parameters $\sigma = 10$, $\rho = 28$, $\beta = 8/3$ produced a bounded, aperiodic trajectory on a strange attractor; perturbing the initial condition in the sixth decimal place produced a completely different trajectory after a finite time (Level A for the paper; the famous "butterfly effect" phrase dates to Lorenz's 1972 talk and paper asking whether a butterfly's wing-flap in Brazil could set off a tornado in Texas — Level B).

The physics lesson is exacting: chaos is a property of the *deterministic equations*, not of rounding error — yet finite precision determines the *predictability horizon*. With the largest Lyapunov exponent of the Lorenz system measured at $\lambda_1 \approx 0.906$ (time units)$^{-1}$, an initial uncertainty $\delta_0$ grows as $\delta(t) \sim \delta_0 e^{\lambda_1 t}$ until it saturates at the attractor's size; the horizon over which prediction is possible is $t \sim \lambda_1^{-1}\ln(L/\delta_0)$ where $L$ is the attractor scale (Level B; this estimate is developed quantitatively in §3.13 and Worked Example 3.1's context). Numerics did not *cause* the chaos; it revealed that deterministic systems can be fundamentally unpredictable beyond a horizon set by their own sensitivity — a fact with direct consequences for weather prediction, molecular dynamics, and every long-time simulation in this corpus.

### 2.6.2 Early numerical chaos studies

Lorenz did not work alone; he stood atop a numerical-dynamics tradition that runs through Poincaré's homoclinic tangles (1890s) and Birkhoff's qualitative theory. The 1960s–70s produced the modern vocabulary: Smale's horseshoe map (1961), Hénon's quadratic map (1969) and its strange attractor, Ruelle and Takens's "strange attractors" paper (1971), May's logistic-map studies (1976), Yorke and Li's theorem that "period three implies chaos" (1975), and Feigenbaum's 1978 discovery of the universality constant $\delta \approx 4.669$ governing the period-doubling cascade — a number later found in fluid experiments, electronic circuits, and cardiac tissue, one of the first quantitative predictions *born in computation* and verified in the laboratory (Level A for the publication facts; Level B for the experimental confirmations). The direction of discovery — computer first, laboratory second — was a genuine inversion of the traditional scientific method and a harbinger of the simulation-as-experiment paradigm (Level B).

### 2.6.3 Shadowing and finite-precision chaos

Two numerical subtlety results from this era deserve precise statement because they recur in Part 7. **Shadowing:** a pseudo-orbit — a numerical trajectory of the *discretized* system — may not correspond to any true orbit of the exact system, but under hyperbolicity conditions every pseudo-orbit is shadowed by a true orbit for long times; rigorous shadowing lemmas (Bowen; Pilyugin and Turaev in the 1990s) underwrite the claim that chaos computed in finite precision is chaos of *some* true initial condition, even if not the one specified (Level B). **Spurious chaos:** conversely, a *stable* continuous system can appear chaotic in a bad discretization, or vice versa — the numerical artifacts are distinguishable in principle by convergence studies (Part 6 §6.6) and by comparing integrators. The D42/D49 boundary drawn in Part 1 §1.4 governs: the *theory* of chaos belongs to D49; the *diagnosis of numerical chaos* — shadowing, Lyapunov estimation, finite-precision artifacts — is owned here.

## 2.7 The finite element era (1960s)

### 2.7.1 Clough 1960 and the direct stiffness method

While Courant had planted the variational seed in 1943 (§2.4.3), the finite element method became a practical engineering instrument in 1960. **Raymond Clough**, at Boeing Scientific Research Laboratories, published **"The Finite Element Method in Plane Stress Analysis"** (2nd Asilomar Conference on Electronic Computation, 1960) — the paper that named the method and assembled the complete recipe: piecewise polynomial interpolation on a mesh, a weak (integral) statement of equilibrium, and systematic assembly into a global stiffness matrix $\mathbf{K}\mathbf{u} = \mathbf{f}$ (Level A; src: [D42-B76], [D42-B77]).

### 2.7.2 Turner/Clough/Martin/Topp and industrial adoption

In the same year, **M. J. Turner, R. W. Clough, H. C. Martin, and L. J. Topp** published **"Stiffness and Deflection Analysis of Complex Structures"**, *Journal of the Aeronautical Sciences* 23 (1960), 805–823 — the Boeing implementation that solved real aircraft structures and is widely regarded as the founding industrial FEM paper (Level A; src: [D42-B130]). The Boeing work mattered because it demonstrated *scale*: structures with hundreds of elements, solved on machines of the era, validated against test. Parallel NASA-funded work produced **NASTRAN** (developed 1965–1969 at NASA Langley/MSC by MacNeal, Melosh, and Schmit), which industrialized the method further and remains spiritually ancestral to today's commercial FE codes (Level B).

### 2.7.3 The Zienkiewicz school

**Olgierd Zienkiewicz** and colleagues at the University of Swansea turned FEM from a structural tool into a general-purpose continuum method. The 1967 monograph *The Finite Element Method in Structural and Continuum Mechanics* (Zienkiewicz and Cheung) generalized the formulation to continua, plasticity, and dynamics; subsequent decades saw the method conquer heat transfer, fluid flow (via the Petrov–Galerkin and streamline-upwind variants), electromagnetics, and coupled multiphysics (Level A; src: [D42-B76]). The modern FEM ecosystem — commercial codes (Abaqus, ANSYS, Nastran) and open frameworks (deal.II, FEniCS, MFEM, §2.13) — descends from this school (Level B).

### 2.7.4 Isogeometric analysis (2005)

The most recent conceptual chapter of the FEM story is **isogeometric analysis** (IGA), introduced by **Thomas J. R. Hughes, J. Austin Cottrell, and Yuri Bazilevs** in "Isogeometric Analysis: CAD, Finite Elements, NURBS, Exact Geometry and Mesh Refinement," *Computer Methods in Applied Mechanics and Engineering* 194 (2005), 4135–4195. IGA uses the *same* NURBS spline basis for both the CAD description of a geometry and its finite-element approximation, eliminating the traditional CAD-to-mesh translation gap — a concrete instance of the representational error that discretization introduces, attacked at the geometry level rather than the analysis level (Level A; src: [D42-B77] discusses the lineage). IGA's adoption has been steady but partial — a reminder that a method's mathematical elegance does not guarantee industrial displacement (Level B).

## 2.8 Particle methods: PIC, SPH, and molecular dynamics

### 2.8.1 Particle-in-cell (PIC)

The **particle-in-cell** method — representing a plasma or fluid as discrete computational particles whose fields are deposited onto a grid, advanced, and interpolated back — emerged from plasma physics at Berkeley and Los Alamos in the late 1950s–1960s. **O. Buneman**'s early plasma simulations (Berkeley, late 1950s) and the systematic PIC formulations of **C. K. Birdsall and A. B. Langdon**, including work with **Toshi Marubash** at General Atomics in the mid-1960s, established the grid-particle hybrid architecture still used in production codes such as VPIC and OSIRIS (Level B; src: [D42-B90]). PIC's virtues — geometric flexibility, natural handling of collisionless kinetics — are bought with statistical noise (grid deposition introduces shot noise) and the need for enormous particle counts, a tension treated in Part 7 §7.9.

### 2.8.2 Smoothed particle hydrodynamics (SPH)

**SPH** — a fully meshfree Lagrangian method in which the fluid is represented by particles carrying mass, and continuum fields are reconstructed by kernel-weighted interpolation — was published twice in 1977: **R. A. Lucy**, "A numerical approach to the testing of the fission hypothesis," *Astronomical Journal* 82, 1013–1024 (applied to stellar collisions/fission hypothesis testing), and **J. J. Gingold and R. A. Monaghan**, "Smoothed particle hydrodynamics: theory and application to non-spherical stars," *Monthly Notices of the Royal Astronomical Society* 181, 375–389 (Level A for both publications). The near-simultaneous independent invention is one of the cleanest cases in this treatise of convergent method design — both papers arrive at kernel-smoothed particle interpolation from different astrophysical problems — and is revisited as a priority question in §2.15. SPH became the standard for astrophysical hydrodynamics (galaxy formation, star formation) and has since spread to free-surface flows, solid mechanics, and fluid–structure interaction (Level B).

### 2.8.3 Molecular dynamics

**Molecular dynamics** — direct numerical integration of Newton's equations for systems of atoms or molecules — has two independent founding strands. **Alder and Wainwright** simulated hard-sphere fluids at Lawrence Livermore, demonstrating the fluid–solid phase transition of hard spheres (1957, *J. Chem. Phys.* 27, 1208) and systematizing the method in "Studies in Molecular Dynamics. I. General Method" (1959, *J. Chem. Phys.* 31, 459) (Level A; src: [D42-B03], [D42-B04]). **A. Rahman's** 1964 simulation of liquid argon with a realistic Lennard-Jones potential ("Correlations in the Motion of Atoms in Liquid Argon," *Phys. Rev.* 136, A405) demonstrated that MD could compute *dynamical* properties — velocity autocorrelation functions, diffusion coefficients — inaccessible to the static Monte Carlo methods of the same era (Level A; src: [D42-B05]). **Loup Verlet**'s 1967 paper systematized the time-integration scheme — the velocity-Verlet/leapfrog integrator still standard — and cemented MD as a general statistical-mechanical instrument (Level A). MD's rapid growth awaited cheap enough hardware: the method is O(N²) in naive force evaluation (later tamed by tree codes and particle-mesh methods, §2.8.4), so its golden era waited for vector and parallel supercomputers (Level B).

### 2.8.4 Tree codes and the fast multipole method

The $O(N^2)$ bottleneck of particle methods drove two algorithmic revolutions in the 1980s. **The tree code** of **Josh Barnes and Piet Hut** ("A hierarchical O(N log N) force-calculation algorithm," *Nature* 324, 446, 1986) organizes particles in an octree and approximates distant clusters by multipole expansions, reducing gravitational N-body cost to $O(N\log N)$ — the algorithm behind essentially all modern galaxy-formation codes (Level A; src: [D42-B57] lineage). **The fast multipole method** of **Leslie Greengard and Vladimir Rokhlin** ("A fast algorithm for particle simulations," *J. Comput. Phys.* 73, 325, 1987; formalized 1988 in *SIAM J. Statist. Comput.* 9, 325) reduces the same problem to $O(N)$ by translating multipole expansions between tree levels — a fundamentally deeper compression of the same physics, and a landmark in the mathematics of approximation (Level A; src: [D42-B64]-adjacent literature). Together, tree codes and FMM illustrate this treatise's central theme: *algorithmic* improvements (changing the mathematics of the approximation) can outweigh *hardware* improvements by orders of magnitude — a point formalized by the roofline and complexity analysis of Part 4 §4.15.

## 2.9 The density functional theory era (1964–present)

### 2.9.1 Hohenberg–Kohn 1964 and Kohn–Sham 1965

**Density functional theory** rests on two papers: **P. Hohenberg and W. Kohn**, "Inhomogeneous Electron Gas," *Phys. Rev.* 136 (1964), B864–B871, which proved that the ground-state energy of an interacting electron system is a unique functional of the electron density $n(\mathbf{r})$ alone; and **W. Kohn and L. J. Sham**, "Self-Consistent Equations Including Exchange and Correlation Effects," *Phys. Rev.* 140 (1965), A1133–A1138, which replaced the intractable many-body problem with a tractable set of single-particle equations in an effective potential (Level A; src: [D42-B08], [D42-B09]). The Kohn–Sham construction — noninteracting orbitals in a self-consistent potential — made DFT *computable*; it has since become the workhorse of condensed-matter, materials, and chemistry simulation, and its Nobel Prize (1998, Kohn) is among the most consequential recognitions of computational physics as a discipline (Level A).

### 2.9.2 The plane-wave pseudopotential era

DFT became practical for real materials through the plane-wave/pseudopotential formulation. The **norm-conserving pseudopotential** formalism of **D. R. Hamann, M. Schluter, and C. K. Chiang** (*Phys. Rev. Lett.* 43, 1494, 1979) and the **ultrasoft pseudopotential** of **David Vanderbilt** (*Phys. Rev. B* 41, 7892, 1990) reduced the plane-wave basis needed by eliminating core electrons — cutting the computational cost of a calculation by orders of magnitude and enabling the codes that dominate today: CASTEP, VASP (Kresse and Furthmüller, *Phys. Rev. B* 54, 11169, 1996), and the open-source Quantum ESPRESSO (Level A for the methodological papers; Level B for code lineages). Plane-wave DFT's systematic improvability — increase the cutoff, converge the basis — is a model of controlled approximation (Part 6 §6.4).

### 2.9.3 Car–Parrinello 1985: ab initio molecular dynamics

**Car and Parrinello** ("Unified Approach for Molecular Dynamics and Density-Functional Theory," *Phys. Rev. Lett.* 55, 1985, 2471–2474; src: [D42-B11]) fused DFT with MD: ionic positions are propagated as classical coordinates coupled to the instantaneous quantum-mechanical ground state, eliminating empirical force fields for *ab initio* dynamics. The method's canonical early demonstrations — structural phase transitions in silicon, the microscopic structure of liquid water — established AIMD as a standard tool for materials under extreme conditions (Level A). The Car–Parrinello equations of motion introduced their own numerical problems (fictitious electron mass, energy drift) that required their own verification discipline — an early instance of "the method creates new error modes" (Level B; developed in Part 7 §7.6).

## 2.10 Quantum chemistry codes

### 2.10.1 Gaussian and Pople's systematic program

**John Pople**'s **Gaussian** program — first released as GAUSSIAN 70 and commercialized from 1982 — made quantum chemistry accessible by systematizing *basis sets* (contracted Gaussian functions approximating atomic orbitals, from STO-3G through correlation-consistent cc-pVXZ sets) and standardizing a growing menu of post-Hartree–Fock methods (Møller–Plesset perturbation theory, configuration interaction, coupled cluster) (Level A; src: [D42-B105], [D42-B107]). Pople's insistence on systematic, improvable approximations — a basis you can enlarge, a level of correlation you can raise — established the modern QC paradigm of *convergence toward the exact answer* (Level B). Pople's Nobel Prize (1998, shared with Kohn) acknowledged both strands.

### 2.10.2 The modern code ecosystem

The field today splits into open and commercial ecosystems with overlapping method coverage: **Psi4** (open-source, Python-driven), **Q-Chem**, **ORCA** (Neese's code, strong in multireference and spectroscopy methods), and **NWChem** (EMSL, massively parallel design) (Level B; src: [D42-B105]–[D42-B108]). The methodological content — Hartree–Fock, Møller–Plesset, coupled-cluster CCSD(T), the "gold standard" of single-reference QC, density fitting, and the exponential wall of full configuration interaction — is covered at method level in Part 5 §5.12 and Part 10; what matters historically is that QC codes pioneered *electronic-structure* software engineering: basis-set libraries, integral engines, and parallel eigensolvers that later generalized to DFT and beyond (Level B).

### 2.10.3 MCTDH and wavepacket dynamics

For problems where a single electronic-structure picture fails — photochemical reactions, proton transfer — **multiconfiguration time-dependent Hartree** (MCTDH), developed by **Hans-Dieter Meyer, Uwe Manthe, and Lorenz Cederbaum** through the 1990s–2000s, propagates the full molecular wavepacket on a time-dependent basis of single-particle functions (Level B; src: [D42-B105]). MCTDH and related wavepacket codes (e.g., Quantics) represent the historical thread of *time-dependent* quantum chemistry — solving the time-dependent Schrödinger equation directly rather than extracting spectra from stationary states — and exemplify D42's role: the physics (Born–Oppenheimer breakdown, conical intersections) belongs to D38/D39; the propagation algorithms, basis compression, and parallelization are D42's subject.

### 2.10.4 Specialized codes (FERMI and peers)

A long tail of specialized codes fills niches too narrow for general packages: **FERMI**, a specialized quantum-chemistry/physics code named in this treatise's plan (exact scope and lineage to be verified at Part 13 archive stage — Level D pending primary documentation), alongside domain tools such as the TURBOMOLE suite, Molcas/OpenMolcas for multireference chemistry, and GAMESS-US for broadly parallel general QC (Level B). The historical point stands: QC software has repeatedly demonstrated that *method breadth* (many levels of theory in one code) and *computational efficiency* (optimized integral engines) are separable design goals, a lesson reused by the DFT and MD ecosystems.

## 2.11 Lattice field theory (1974–present)

### 2.11.1 Wilson 1974

**Kenneth Wilson's** "Confinement of Quarks" (*Phys. Rev. D* 10, 1974, 2445–2459; src: [D42-B10]) introduced lattice gauge theory: replace continuous spacetime with a discrete lattice, put gauge fields on links as group elements, and evaluate the path integral by Monte Carlo. Wilson's formulation made nonperturbative QCD — the strong-coupling regime where perturbation theory fails — *computable*, and earned the 1982 Nobel Prize (Level A). The lattice also produced the conceptual template for all of Euclidean quantum field theory on computers: Wick rotation to imaginary time turns the path integral into a positive-definite statistical-mechanics partition function, sampleable by Metropolis-type algorithms (Level B; src: [D42-B109], [D42-B110]).

### 2.11.2 Hybrid Monte Carlo

Fermions complicate the sampling because their Grassmann-algebra path integral is replaced by a determinant that is expensive and has no local update structure. The **hybrid Monte Carlo** (HMC) algorithm — **Duane, Kennedy, Pendleton, and Roweth**, "Hybrid Monte Carlo," *Phys. Rev. Lett.* 58, 1987, 2519 — combines molecular-dynamics trajectories through configuration space with Metropolis accept/reject corrections, exploiting Hamiltonian dynamics for large, low-rejection moves while preserving detailed balance exactly (Level A; src: [D42-B109]). HMC's descendants (RHMC, HMC with multiple time steps, force-gradient integrators) remain the engine of lattice QCD and have been exported to statistical mechanics, Bayesian inference, and machine learning (Level B). Lattice QCD's history is a case study in *error-budget engineering*: statistical error, finite-volume error, finite-lattice-spacing error, and quark-mass extrapolation are each quantified and extrapolated to the continuum — the most rigorous V&V culture in physics, treated in Part 8 §8.5.

### 2.11.3 Lattice QCD codes and exascale

Production lattice QCD runs on dedicated international collaborations using codes such as **MILC**, **Chroma**, **Grid**, and GPU-accelerated libraries (**QUDA**) — software whose co-design with leadership-class machines (including exascale systems) makes it the most HPC-integrated physics code family in existence (Level B; src: [D42-B109], [D42-B110]). FLAG (Flavour Lattice Averaging Group) review articles codify the community's data-combination practice — a template for cross-code validation this treatise revisits in Part 8 §8.7.

## 2.12 The HPC era: vector machines to exascale

### 2.12.1 Cray and the vector era

**Seymour Cray's** machines defined supercomputing for two decades: the **CDC 7600** (1974), then the **Cray-1** (delivered to Los Alamos, 1976) — the first commercially successful *vector* processor, with eight vector registers and pipelined functional units, achieving roughly 160 MFLOPS peak (Level B; src: [D42-B62], [D42-B230]). The Cray-1's significance was not just speed but *programming model*: vectorizable Fortran loops mapped onto hardware, making code structure itself a performance technology. The **Cray X-MP** (1982) extended the family toward the gigaflop range, and the Cray-2 (1985) pushed memory hierarchies. The vector era ended as clock speeds hit physical limits and parallelism — not frequency — became the only path forward (Level B).

### 2.12.2 The massively parallel turn

The 1990s replaced vector shared-memory machines with distributed-memory clusters: **Intel Paragon** (i860 nodes), **IBM SP2** (1997, POWER2 + high-speed switch), and **Cray T3D** (1993 — the first production *massively parallel* supercomputer, ~150 GFLOPS class). Crucially, **MPI** (Message Passing Interface), standardized by the MPI Forum in 1994, provided a portable programming model across all these architectures — still the lingua franca of distributed-memory scientific computing (Level A; src: [D42-B103]). The programming-model convergence — Fortran + MPI + optimized libraries (BLAS, LAPACK, FFTW) — created the template in which nearly all production physics codes still run (Level B).

### 2.12.3 TOP500 and benchmarking culture

In June 1993, **Jack Dongarra** (with Erich Strohmaier and Hans Meuer) founded the **TOP500** list, ranking machines by the **LINPACK** dense linear-algebra benchmark — chosen pragmatically because it is easy to run and hard to fake, though famously *not* representative of most physics workloads (Level A; src: [D42-B197], [D42-B231]). TOP500 became the field's scoreboard and its historiography: the list traces the transition from vector ($10^9$ flops, 1980s) through terascale (**ASCI Red**, Intel, 1997, first machine above $10^{12}$) to petascale (**IBM Roadrunner**, 2008, first above $10^{15}$) to exascale (**Frontier**, Oak Ridge National Laboratory, June 2022; **El Capitan**, Lawrence Livermore, November 2024). The Gordon Bell Prize (established 1987) rewards application-level performance records, providing the complementary "real physics" benchmark that TOP500 lacks (Level B).

### 2.12.4 The GPU era and CUDA (2007)

Graphics processing units — designed for pixel shading, not physics — became scientific accelerators when NVIDIA released the **CUDA** programming model in 2007 (CUDA 1.0, Tesla GPU architecture). Earlier general-purpose GPU work had exploited the graphics API itself (the Brook language, 2003), but CUDA's unified compute model — C-like kernels, shared memory, a software-managed cache hierarchy — turned the GPU into a programmable accelerator with an order-of-magnitude energy advantage for data-parallel kernels (Level A; src: [D42-B131], [D42-B210]). The transition was not instant: GPUs won for Monte Carlo, MD, lattice QCD, and dense linear algebra first; CPU–GPU heterogeneous programming (MPI + CUDA, OpenMP offload) became standard by the early 2010s, alongside AMD's ROCm/HIP and Intel's SYCL/oneAPI as competing portable layers (Level B; src: [D42-B211], [D42-B214], [D42-B215]).

### 2.12.5 Exascale: Frontier and El Capitan

The exascale era began in June 2022 when **Frontier** (Oak Ridge; AMD MI250X accelerators) reached #1 on TOP500 with an HPL benchmark of approximately 1.10 exaflops, followed in November 2024 by **El Capitan** (Lawrence Livermore; AMD MI300A) at approximately 1.74 exaflops (Level A; src: [D42-B197], [D42-B231]). These machines introduced problems with no classical analogue: system-wide fault tolerance (a machine with millions of components cannot assume perfection), power envelopes exceeding 20–30 MW, data movement as the dominant cost, and I/O bandwidth too small for the scientific community's archival ambitions — the exascale "data deluge" analyzed quantitatively in Part 10 §10.10. Exascale's arrival marks the end of an era in which single-node simulations sufficed for frontier problems and the beginning of one in which *co-design across hardware, algorithm, and workflow* is mandatory (Level B).

## 2.13 The scientific software era

### 2.13.1 The open-source turn (1980s–1990s)

Scientific software spent its first decades as classified weapons code and proprietary academic artifacts — usable only by the group that wrote it. The open-source movement reversed this: **GNU** (1983–84) and **Linux** (1991) provided free toolchains and kernels; university codes migrated to public repositories; and by the 2000s "publish the code" had become a norm. The cultural shift had a physical consequence: reproducibility stopped being a courtesy and became a precondition for the credibility of simulation results (Level B; src: [D42-B217], [D42-B218]).

### 2.13.2 The framework generation

The 2000s–2010s produced reusable *frameworks* — libraries providing discretization, meshing, solvers, and I/O so that a physicist writes the *problem*, not the infrastructure: **deal.II** (C++ FEM library, Bangerth et al., *ACM TOMS* 2007 [D42-B50]), **FEniCS** (Python/C++ FEM with automated code generation), **MFEM** (modular finite elements, Anderson et al., *Comput. Math. Appl.* 2021 [D42-B51]), **PETSc** (iterative solvers and nonlinear solvers, scalable to exascale [D42-B139]), and **Trilinos** (Sandia's multi-package ecosystem, Heroux et al., Sandia report 2003 [D42-B52]). In parallel, domain codes — **GROMACS** [D42-B23], **LAMMPS** [D42-B22], **NAMD** [D42-B24], **OpenMM** [D42-B25], **OpenFOAM** [D42-B26], **GEANT4** [D42-B30], **OpenMC** [D42-B31] — became the shared instruments of their communities, with formal citation practices (CITATION.cff, JOSS [D42-B175]) treating software as a first-class scientific product (Level B; src: [D42-B171], [D42-B175]).

### 2.13.3 NumFOCUS and scientific-software governance

The sustainability of this ecosystem became a recognized problem: brilliant codes die when their author retires. **NumFOCUS** (founded 2015) institutionalizes open-scientific-software stewardship — fiscal sponsorship, governance models, and shared infrastructure for projects from SciPy to yt (Level A; src: [D42-B171]). The deeper lesson — that scientific software is *infrastructure* deserving of the same institutional support as instruments and beamlines — is now codified in funder policy (NSF's POSE program, DOE's Scientific Discovery through Advanced Computing) and is treated as an open problem in Part 12 §12.7 (Level B).

### 2.13.4 FAIR principles and provenance infrastructure

**Wilkinson et al.**'s **FAIR Guiding Principles** (*Scientific Data* 3, 160018, 2016; src: [D42-B42]) — Findable, Accessible, Interoperable, Reusable — gave the data-management community a checklist; its 2020s extension to **software** and **models** (FAIR4RS) is the direct ancestor of this treatise's Part 10 §10.14 reproducibility infrastructure. Complementary projects — **Software Heritage** (universal source-code archive, Di Cosmo & Zacchiroli 2017 [D42-B44]), **Zenodo** DOIs for software [D42-B173], and workflow engines (**Nextflow** [D42-B48], **Snakemake** [D42-B49]) — built the plumbing that makes a simulation result traceable from equation to dataset to publication (Level B).

## 2.14 The AI/ML era (1980s–2026)

### 2.14.1 Early neural approaches to PDEs (1980s–1990s)

Neural networks met numerical PDEs almost immediately after backpropagation became practical (Rumelhart–Hinton–Williams 1986). **Dissanayake and Phan-Thien** (1994) trained networks to solve PDEs directly; **Lagaris, Likas, and Fotiadis** (1998, *IEEE Trans. Neural Netw.* 9, 987) formulated ODE/PDE solution as optimization of a network with the equation residual in the loss — a conceptual ancestor of PINNs, though limited by then-available hardware and theory (Level B). These early attempts faded not because the idea was wrong but because the supporting theory (approximation theory for operators, automatic differentiation, GPU hardware) did not yet exist (Level B).

### 2.14.2 Physics-informed neural networks (2019)

**Raissi, Perdikaris, and Karniadakis**, "Physics-Informed Neural Networks: A Deep Learning Framework for Solving Forward and Inverse Problems Involving Nonlinear Partial Differential Equations," *J. Comput. Phys.* 378 (2019), 686–707 (src: [D42-B37]) combined a neural-network ansatz with the PDE residual as a loss term plus sparse observational data — enabling both forward solution and *inverse* parameter inference from scarce measurements. PINNs' explosive adoption (and documented difficulties: optimization pathologies, spectral bias, failure on convection-dominated problems) made them the emblem of the new era — a method whose *trustworthiness* is an open question treated in Part 10 §10.11 and Part 12 §12.3 (Level A for the paper; Level D for frontier claims).

### 2.14.3 Operator learning: DeepONet and FNO (2021)

Where PINNs solve one PDE instance per training run, **operator learning** trains a network to approximate the *solution operator* mapping inputs (coefficients, boundary conditions, geometries) to solutions across a family of problems. **Lu et al.**, "Learning Nonlinear Operators via DeepONet Based on the Universal Approximation Theorem of Operators," *Nature Machine Intelligence* 3 (2021), 218–229 [D42-B38], and **Li et al.**, "Fourier Neural Operator for Parametric Partial Differential Equations," ICLR 2021 [D42-B39], demonstrated orders-of-magnitude speedups over classical solvers on parametric PDE benchmarks — with the crucial caveat, developed in Part 6 §6.11, that speed is bought with an approximation error that must itself be verified (Level A; src: [D42-B38], [D42-B39]).

### 2.14.4 ML potentials and foundation models for science

In atomistic simulation, **machine-learned interatomic potentials** closed the accuracy–speed gap that had divided empirical force fields from *ab initio* MD: **Behler and Parrinello**'s neural-network potential (*Phys. Rev. Lett.* 98, 146401, 2007; src: [D42-B33]) mapped local atomic environments to energies, enabling near-DFT accuracy at force-field cost; successors — the **ACE** expansion [D42-B34], **NequIP** [D42-B35], **MACE** [D42-B36] — brought systematic improvability and symmetry-awareness (E(3)-equivariance). At larger scales, **AlphaFold** [D42-B40] and **GNoME** [D42-B41] demonstrated foundation-model-scale scientific discovery — results that are, from this treatise's perspective, *computational physics* at population scale (Level A; the scientific content belongs to D38/D39/D26).

### 2.14.5 AI-for-science initiatives

The 2020s institutionalized the trend: the U.S. **DOE Frontier AI** initiative (announced 2023) dedicates exascale-class resources to AI for science; NSF's **NAIRR** pilot and the EuroHPC AI factories fund shared infrastructure; Aurora (Argonne) and El Capitan-class systems ship with AI workloads as first-class tenants (Level B). The defining research question of this era — *when is an ML surrogate trustworthy enough to substitute for a solver, and how is that established?* — is now central to Parts 10–12 and to every domain's modeling practice.

## 2.15 Historical controversies, abandoned methods, and myths

### 2.15.1 Priority disputes

The history of computing is unusually rich in contested credit, and honest treatment matters because priority shapes what the field *teaches*:

- **The "first computer" dispute.** ENIAC (1945) was long called the first general-purpose electronic computer, but **Konrad Zuse's Z3** (1941) was programmable, binary, and floating-point — earlier in every technical sense that matters — and the **Atanasoff–Berry Computer** (1942) anticipated stored-program concepts. The 1973 *Honeywell v. Sperry Rand* ruling invalidated the Eckert–Mauchly ENIAC patent on grounds of derivation from Atanasoff's work (Level A; src: [D42-B226], [D42-B227]).
- **The "von Neumann architecture" dispute.** The stored-program concept was collective — Eckert and Mauchly's engineering, Burks and Goldstine's logic, von Neumann's synthesis and exposition — yet bears von Neumann's name alone. This treatise follows the corrected historiography [D42-B12], [D42-B129], [D42-B226].
- **The FEM credit question.** Courant's 1943 variational discretization, Clough's 1960 naming and formulation, Turner–Clough–Martin–Topp's Boeing implementation, and Zienkiewicz's generalization are each real and partial; the dispute over "who invented FEM" is resolved by recognizing *different* contributions (idea, name, industrial method, general theory) rather than a single inventor (Level B).
- **The SPH priority question.** Lucy (1977) and Gingold–Monaghan (1977) published independently in the same year; later literature sometimes assigns primacy to one, but the honest record is convergent invention serving different astrophysical problems (Level B).
- **DFT credit.** Hohenberg–Kohn–Sham built on earlier density-matrix and one-particle ideas (Löwdin's work among them); the prize recognizes the *theorems*, not the whole lineage (Level B).

### 2.15.2 Abandoned methods and superseded paradigms

Physics has repeatedly built computational methods that were correct in principle and abandoned in practice: **analog computers** (differential analyzers, electronic analogs) solved ODEs by physical analogy until digital machines outcompeted them by the 1970s; **vectorization-only programming** — writing Fortran to please a Cray — collapsed when clusters replaced vectors; the **Connection Machine's** massively parallel SIMD model (Thinking Machines, 1980s) was technically elegant but commercially uncompetitive against commodity clusters; **special-purpose MD machines** (the APE family, MDGRAPE) were overtaken by GPU-accelerated general-purpose codes; and early **expert-system** approaches to automated physics (1980s AI winter) anticipated, in ambition, today's foundation models (Level B). The common lesson: a method dies not when its mathematics fails but when the *economic and architectural substrate* shifts — which is why Part 10 treats hardware–software–method co-evolution as a first-class subject.

### 2.15.3 Myths and misconceptions in computing history

Several widely repeated claims are simply false and corrupt how students learn the field: ENIAC was *not* the first computer; von Neumann did *not* invent the stored-program computer alone; the FPU team did *not* "discover chaos" (they found recurrence and non-thermalization — chaos theory did not yet exist); GPUs did *not* begin with CUDA (GPGPU used graphics APIs from the early 2000s); and "more transistors = more speed" died with Dennard scaling around 2005, after which parallelism and specialization replaced clock frequency (Level A/B for each). These corrections are not pedantry: each myth encodes a wrong model of *why* computation progressed, and Part 3 §3.14 collects the full list of misconceptions that persist in practice, not just in history.

*Part 2 is complete.* The arc is clear: methods (finite differences, weak forms, Monte Carlo, particles, spectral/DFT/QC/lattice) and machines (relays, tubes, transistors, vectors, clusters, GPUs, exascale) co-evolved, and each era's discoveries — chaos, phase transitions, solitons, quark confinement — were *enabled by* and *shaped by* the machines that computed them. Part 3 now fixes the vocabulary.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*Part 3 establishes the working vocabulary of the discipline. Definitions are precise and operational; derivations are deferred to Parts 4–6, and each concept is flagged with its evidence level and source. The reader should treat this part as the treatise's glossary-with-teeth: every term will be used technically thereafter.*

## 3.1 Discretization taxonomy

### 3.1.1 Mesh-based vs. meshfree vs. particle

A **discretization** is any procedure that replaces a continuous mathematical object — a field $u(\mathbf{x},t)$ on a domain $\Omega$ — by a finite-dimensional representation. The three great families are: **mesh-based** methods (finite differences, finite volumes, finite elements, spectral elements, DG), which partition $\Omega$ into cells/elements and approximate $u$ on them; **meshfree** methods (radial basis functions, moving least squares, generalized finite differences), which use scattered points without a connectivity structure; and **particle** methods (PIC, SPH, MD, tree/FMM), which represent the state directly as particles and reconstruct fields by interpolation or kernel sums (Level B; src: [D42-B65]–[D42-B68], [D42-B90]). The taxonomy is not rigid — SPH is particle *and* meshfree, PIC is particle *and* grid-based — but the organizing question is always: *what carries the approximation?* (geometry, basis functions, or particles).

### 3.1.2 Strong form vs. weak form vs. variational

The **strong form** of a PDE is the differential equation itself, satisfied pointwise: e.g., $\partial_t u + \nabla\cdot\mathbf{f}(u) = 0$. The **weak form** multiplies by a test function $v$ and integrates: $\int_\Omega v\,\partial_t u\,d\Omega + \int_\Omega v\,\nabla\cdot\mathbf{f}\,d\Omega = 0$, then integrates by parts to move derivatives onto $v$ — relaxing the smoothness required of $u$ (Level A; src: [D42-B56], [D42-B76]). A **variational form** is a weak form derived from (or equivalent to) the stationarity of an energy/action functional, as in FEM and Galerkin methods (Level A; src: [D42-B76], [D42-B81]). The progression strong → weak → variational is the conceptual ladder of modern discretization: each step trades pointwise equality for integral equality, gaining geometric flexibility and a route to conservation proofs (Part 5 §5.3).

### 3.1.3 Conforming vs. nonconforming

A discretization is **conforming** when its trial space is a subspace of the continuous solution space (e.g., continuous piecewise-linear FEM functions) and **nonconforming** when it is not (e.g., discontinuous Galerkin, or Crouzeix–Raviart elements) (Level B; src: [D42-B76], [D42-B83]). Nonconformity is not a defect but a design choice: DG methods exploit it for local conservation and shock capturing, while conforming methods exploit it for clean energy estimates. The distinction matters because convergence proofs differ: conforming methods inherit the continuous problem's stability; nonconforming methods require their own discrete stability analysis (Part 4 §4.5).

### 3.1.4 h-, p-, hp-, and r-refinement

Refinement strategies are named by what they change: **h-refinement** reduces the element size $h$ (more, smaller elements); **p-refinement** raises the polynomial degree $p$ on a fixed mesh (higher-order basis, same elements); **hp-refinement** combines both adaptively (spectral-element methods live here); **r-refinement** (relocation) moves nodes without changing their number — redistributing resolution where the solution demands it (Level A; src: [D42-B76], [D42-B85]). Adaptive refinement — choosing *where* to refine by an error indicator — is the industrially dominant strategy and the subject of Part 6 §6.7 (Level B).

## 3.2 Error taxonomy

Every numerical result carries a hierarchy of distinct errors; conflating them is the most common source of wrong conclusions in the field.

### 3.2.1 Truncation error

**Truncation error** (also *discretization error*) is the error introduced by replacing the continuous operator by a discrete one — the difference between the exact solution of the PDE and the exact solution of the discrete equations. It scales with the mesh: for a method of order $p$, it is $O(h^p)$ as defined in §3.4.3 (Level A; src: [D42-B65], [D42-B114]).

### 3.2.2 Roundoff error

**Roundoff error** is the error introduced by representing and operating on real numbers in finite precision. For IEEE binary64 arithmetic (§Part 4 §4.1), the unit roundoff is $u = 2^{-53} \approx 1.11\times10^{-16}$ and machine epsilon $\varepsilon = 2^{-52} \approx 2.22\times10^{-16}$ [D42-B53], [D42-B116]; accumulated over $N$ operations it grows at worst linearly (random-walk $\sqrt{N}$ in favorable cases) but can be amplified catastrophically by ill-conditioned problems (Level A; src: [D42-B114], [D42-B116]).

### 3.2.3 Modeling error

**Modeling error** is the error introduced *before* discretization: the difference between the physical system and the mathematical model (e.g., Navier–Stokes vs. real fluid with rarefied effects; DFT with approximate exchange–correlation vs. exact many-body physics). It is usually the *largest* and least reducible error, and it is the subject of **model-form uncertainty** (§3.9.4) — validation (Part 8 §8.4) addresses it directly (Level B; src: [D42-B123], [D42-B124]).

### 3.2.4 Iteration error

**Iteration error** is the residual error from stopping an iterative algorithm before full convergence — the difference between the current iterate and the exact solution of the discrete system. It is controlled by a convergence tolerance and is conceptually independent of truncation and roundoff; in practice it must be driven below both to be negligible (Level A; src: [D42-B99], [D42-B101]).

### 3.2.5 Total error budget

The **total error** of a simulation is, schematically,

$$E_{\text{total}} \;\lesssim\; \underbrace{E_{\text{model}}}_{\text{physics choice}} \;+\; \underbrace{E_{\text{trunc}}(h)}_{O(h^p)} \;+\; \underbrace{E_{\text{iter}}(\tau)}_{\text{tolerance}} \;+\; \underbrace{E_{\text{round}}(N)}_{\text{precision}} \;+\; \underbrace{E_{\text{stat}}(N_{\text{samp}})}_{\text{Monte Carlo,} \propto 1/\sqrt{N}} \;+\; \underbrace{E_{\text{input}}}_{\text{data/parameters}},$$

where each term has its own control knob (model choice, mesh, tolerance, precision, sample count, input data quality). A defensible result requires demonstrating that the *dominant* error is identified and bounded — the discipline of Part 6 and Part 8. The hierarchy matters: refining $h$ cannot reduce $E_{\text{model}}$; increasing samples cannot fix a biased model; and no amount of precision fixes a wrong equation (Level B; src: [D42-B123], [D42-B124]).

## 3.3 Stability taxonomy

### 3.3.1 von Neumann stability

**von Neumann stability analysis** decomposes the numerical error into Fourier modes and requires that no mode amplify: the amplification factor $G$ per step must satisfy $|G| \le 1 + O(\Delta t)$ for all wavenumbers. It is the workhorse for linear constant-coefficient problems — giving the CFL condition for explicit schemes and the A-stability regions of implicit schemes — but it says nothing about boundary conditions, nonlinearities, or variable coefficients (Level A; src: [D42-B14], [D42-B65], [D42-B119]).

### 3.3.2 Lax equivalence theorem

The **Lax equivalence theorem** states that for a *well-posed linear* problem, consistency + stability $\Rightarrow$ convergence: a consistent scheme that is stable converges to the true solution as $h,\Delta t \to 0$ (Level A; src: [D42-B119], [D42-B120]). It is the theoretical license for the entire numerical-PDE enterprise — and its hypotheses (linearity, well-posedness, constant coefficients for the classical proof) are why nonlinear and non-well-posed problems demand separate arguments.

### 3.3.3 CFL condition

The **Courant–Friedrichs–Lewy (CFL) condition** — $c\,\Delta t/\Delta x \le C$ for wave speed $c$ — requires the numerical domain of dependence to contain the physical one (§2.4.2). It is a *necessary* condition for explicit hyperbolic schemes, not sufficient; implicit schemes relax it at the price of solving a global system each step (Level A; src: [D42-B14], [D42-B65]).

### 3.3.4 Zero-, A-, and L-stability

For ODE integrators, stability is classified by the region of the complex left half-plane where the method's amplification factor satisfies $|R(z)| \le 1$ for $z = \lambda\Delta t$: **zero-stable** (the bare minimum for convergence), **A-stable** (stable for all $\Re z < 0$ — includes implicit trapezoidal and BDF methods up to order 2), and **L-stable** (A-stable plus $R(z) \to 0$ as $z \to -\infty$, strongly damping stiff modes — e.g., backward Euler, SDIRK) (Level A; src: [D42-B94], [D42-B95]). The stiff-problem trade-off — implicit A/L-stable methods allow large steps but cost a linear solve per step — organizes the ODE-method choices of Part 4 §4.3.

### 3.3.5 Nonlinear stability: TVD, entropy, and monotonicity

For nonlinear conservation laws, von Neumann analysis fails; nonlinear stability notions replace it: **TVD** (total variation diminishing — no new oscillations), **monotonicity**, and **entropy stability** (the discrete scheme satisfies a discrete entropy inequality, à la Tadmor) (Level A; src: [D42-B16]–[D42-B20], [D42-B66]). These are the properties that make Godunov-type and ENO/WENO schemes robust for shocks — the theoretical substrate of Part 4 §4.6.

## 3.4 Consistency, convergence, and order of accuracy

### 3.4.1–3.4.3 Consistency, convergence, and order

A scheme is **consistent** if its local truncation error vanishes as $h \to 0$; it is **convergent** if its global error vanishes as $h \to 0$; and it has **order of accuracy $p$** if the global error satisfies $\|u_h - u\| = O(h^p)$ — i.e., halving $h$ reduces error by $\approx 2^p$ (Level A; src: [D42-B65], [D42-B119]). The order is a *theorem about the method*, not a guarantee about a particular run: it assumes smoothness, resolved features, and asymptotic $h$.

**Worked Example 3.1 — Measuring order of accuracy on a known function.** *Setup:* approximate $f'(x)$ for $f(x) = \sin x$ at $x_0 = 0.5$ (dimensionless; $x$ in radians) by the central difference $D_2 = [f(x_0+h) - f(x_0-h)]/(2h)$, whose truncation error is $E = -(h^2/6)f'''(x_0) + O(h^4) = +(h^2/6)\cos x_0 + O(h^4)$ since $f''' = -\cos$. *Exact answer:* $f'(0.5) = \cos 0.5 = 0.8775825619$. Take $h = 0.1$: $f(0.6) = 0.5646424734$, $f(0.4) = 0.3894183423$; $D_2 = (0.5646424734 - 0.3894183423)/0.2 = 0.8761206555$. *Error:* $|0.8761206555 - 0.8775825619| = 1.46\times10^{-3}$. *Prediction:* $E \approx (0.1^2/6)\cos(0.5) = (0.01/6)(0.87758) = 1.46\times10^{-3}$ — agreement to three significant figures. *Unit check:* $h$ in radians is dimensionless; $f'$ has units of $f$ per radian; error is dimensionless. Halving to $h = 0.05$ should quarter the error to $\approx 3.7\times10^{-4}$ — the empirical signature of order $p = 2$. This is the simplest possible convergence study; real studies add Richardson extrapolation and GCI (§3.4.4–3.4.5) (Level A; src: [D42-B65], [D42-B114]).

### 3.4.4 Richardson extrapolation

**Richardson extrapolation** (§2.4.1) combines solutions at two mesh sizes to cancel the leading error term: if $u_h = u + C h^p + O(h^{p+1})$, then $u_{h/2}$ and $u_h$ yield the improved estimate $u \approx u_{h/2} + (u_{h/2} - u_h)/(2^p - 1)$ — order $p+1$ accuracy from order-$p$ data (Level A; src: [D42-B125]). Its dangers — roundoff amplification and sensitivity to non-asymptotic behavior — are treated in Part 6 §6.6.

### 3.4.5 Grid convergence index

The **grid convergence index** (GCI; Roache 1994, Celik et al. 2008) converts a refinement study into a defensible uncertainty estimate: $\text{GCI} = F_s\,|\varepsilon|/(r^p - 1)$ where $\varepsilon$ is the relative difference between fine and medium grids, $r$ the refinement ratio, $p$ the observed order, and $F_s$ a safety factor (typically 1.25) — expressed as a percentage of the fine-grid value (Level A; src: [D42-B125], [D42-B126]). GCI is the standard reporting format for discretization uncertainty in CFD and is adopted in modified form by ASME V&V 20 (Level B; src: [D42-B54]).

## 3.5 Conservation properties

### 3.5.1 Conservation form and flux form

A PDE in **conservation form**, $\partial_t u + \nabla\cdot\mathbf{f}(u) = 0$, states that $u$'s integral over a volume changes only by flux through its boundary — the mathematical expression of a conservation law. **Flux form** is the discrete analogue: the update is written as differences of fluxes at cell faces, $u_i^{n+1} = u_i^n - (\Delta t/\Delta x)(F_{i+1/2} - F_{i-1/2})$, so that summing over all cells telescopes interior fluxes to zero (Level A; src: [D42-B65], [D42-B66]). Finite-volume methods are *defined* by flux form; finite-difference methods must be deliberately cast into it to conserve.

### 3.5.2 Telescoping sums and discrete conservation

The telescoping property — interior face fluxes appearing once with each sign — is the discrete mechanism by which conservation is achieved *exactly* (to roundoff), independent of accuracy order. This is why finite-volume Godunov-type schemes dominate compressible flow: they conserve mass, momentum, and energy by construction, and conservation errors do not accumulate over long integrations (Level A; src: [D42-B66], [D42-B68]).

### 3.5.3 Entropy stability

**Entropy stability** is the requirement that the discrete scheme satisfy a cell entropy inequality — that numerical shocks dissipate entropy at least as fast as physical ones, never less (Tadmor's framework). It converts a nonlinear stability property into a *provable* one for schemes built from entropy-conservative fluxes plus controlled dissipation — the theoretical basis of modern kinetic-energy-preserving and entropy-stable DG/finite-volume schemes (Level A; src: [D42-B20], [D42-B83]).

### 3.5.4 Symplecticity and geometric integration

**Symplectic integrators** — the leapfrog, velocity-Verlet (Störmer–Verlet), and implicit Gauss–Runge–Kutta methods — preserve the *symplectic structure* of Hamiltonian systems: phase-space volume is conserved exactly, and energy error is bounded (no secular drift) over exponentially long times, even though the integrator is only finite-order accurate (Level A; src: [D42-B93], [D42-B94]). For long-time molecular dynamics, planetary dynamics, and any Hamiltonian system, symplecticity is often more valuable than a higher order of accuracy — the canonical example of *structure preservation* outranking raw accuracy (Level B).

### 3.5.5 Conservation of mass, momentum, energy, angular momentum

In particle and continuum methods, conservation of the physically relevant quantities — mass, linear momentum, total energy, angular momentum — is a *design constraint*: MD integrators conserve momentum exactly by Newton's third law and energy to integrator tolerance; SPH conserves mass by construction but conserves energy only approximately (a known, quantified defect); PIC conserves charge to roundoff (Level B; src: [D42-B89]–[D42-B91], [D42-B90]). Violations are not automatically fatal — real physics dissipates energy — but *uncontrolled* violation corrupts long-time statistics, which is why conservation diagnostics are standard V&V checks (Part 8 §8.4).

## 3.6 Parallel computing concepts

### 3.6.1 Shared vs. distributed memory

**Shared-memory** parallelism (threads on one node, OpenMP [D42-B212]) gives low-latency access to a common address space but is limited by coherence and by the node's physical size; **distributed-memory** parallelism (processes on separate nodes, MPI [D42-B103], [D42-B213]) scales arbitrarily but pays communication latency and bandwidth costs at every exchange. Modern machines are hybrids — shared memory within a node (including GPU memory), distributed memory across nodes — and the programming model must respect both levels (Level A; src: [D42-B102], [D42-B103]).

### 3.6.2 SIMD/SIMT vectorization

**SIMD** (single instruction, multiple data) applies one operation to a vector of data in lockstep — the CPU's AVX-512 registers processing 8 doubles at once; **SIMT** (single instruction, multiple threads) is the GPU model — thousands of threads executing the same instruction on different data, with divergence handled by masking (Level B; src: [D42-B102], [D42-B131]). Vectorization is not automatic: the compiler must see contiguous, aligned, dependency-free loops, which is why data layout (struct-of-arrays vs. array-of-structs) is a first-order performance decision (Level B; src: [D42-B132]).

### 3.6.3 Latency vs. bandwidth

**Latency** is the time for one operation to complete; **bandwidth** is the rate at which data can be moved. Modern processors are ~100× faster at arithmetic than memory can feed them — the "memory wall" — so performance is often *bandwidth-bound*, not compute-bound, and the roofline model (§Part 4 §4.15) uses exactly this distinction to predict achievable performance (Level A; src: [D42-B102], [D42-B118]).

### 3.6.4 Strong vs. weak scaling

**Strong scaling** measures speedup at *fixed problem size*: double the processors, halve the wall time ideally; efficiency $\eta_N = T_1/(N\,T_N)$. **Weak scaling** measures speedup at *fixed work per processor*: double the processors and the problem size, keeping time constant; it is the relevant metric for capability-class science where the problem grows with the machine (Level A; src: [D42-B62], [D42-B102]). Most physics codes weak-scale well to thousands of nodes and strong-scale poorly past a few hundred — the gap between the two is the parallel-efficiency frontier (Level B).

### 3.6.5 Amdahl and Gustafson laws

**Amdahl's law** bounds speedup of a fixed-size problem: if fraction $f$ of runtime is parallelizable, $S(p) = 1/((1-f) + f/p)$ for $p$ processors — serial fractions dominate as $p \to \infty$. **Gustafson's law** (1988) reframes for scaled problems: $S(p) = (1-f) + fp$, arguing that as machines grow, the *parallel* fraction grows because users tackle bigger problems — the reconciliation that explains why real codes keep scaling despite Amdahl's pessimism (Level A; src: [D42-B62], [D42-B102]).

### 3.6.6 Communication volume and latency

Parallel efficiency is governed by two distinct costs: **communication volume** (bytes that must move — minimized by good domain decomposition and cache blocking) and **communication latency** (time per message — minimized by overlapping communication with computation and by reducing message count). At exascale, latency hiding through asynchronous progress and communication–computation overlap is a first-order design constraint (Level B; src: [D42-B62], [D42-B103]).

## 3.7 Memory hierarchy

### 3.7.1 Registers, cache, shared memory, global memory

The **memory hierarchy** orders storage by speed and size: registers (~1 cycle, bytes), L1/L2/L3 caches (~10–100 cycles, MB), GPU shared memory (~30 cycles, tens of KB per block), and global/device memory (~500–800 cycles, GB) [D42-B102], [D42-B132]. Each level is ~10× faster and ~10× smaller than the next; the hierarchy is *the* determinant of real-world performance, since arithmetic is nearly free by comparison.

### 3.7.2 NUMA effects

**NUMA** (non-uniform memory access) means that on multi-socket nodes, a core's access to memory attached to another socket costs 2–3× more — so process placement relative to memory matters as much as the algorithm. First-touch placement, `numactl` binding, and MPI rank-to-socket mapping are routine HPC practice (Level B; src: [D42-B102]).

### 3.7.3 The memory bandwidth wall

As noted in §3.6.3, arithmetic throughput has outrun memory bandwidth by ~100×; many exascase codes are **memory-bound** — their FLOPS are limited by bytes moved, not operations performed. This is why "performance" in scientific computing is increasingly measured in *bytes per flop* and why data-layout and fusion optimizations dominate modern code work (Level A; src: [D42-B102], [D42-B118]).

### 3.7.4 Cache blocking and data locality

**Cache blocking** (loop tiling) restructures computation so that data reused within a block stays in cache — turning a bandwidth-bound kernel into a compute-bound one. Data **locality** — temporal (reuse soon) and spatial (access neighbors together) — is the organizing principle; it is why stencil codes are written as cache-blocked sweeps and why unstructured-mesh codes struggle: irregular access defeats prefetching (Level B; src: [D42-B102], [D42-B118]).

## 3.8 Monte Carlo concepts

### 3.8.1 Markov chains and detailed balance

A **Markov chain** is a sequence of states where each depends only on the previous. A chain satisfies **detailed balance** if $\pi_i P_{ij} = \pi_j P_{ji}$ for target distribution $\pi$ and transition kernel $P$ — a sufficient (not necessary) condition for $\pi$ being stationary. The Metropolis acceptance $\min(1, \pi_j/\pi_i)$ is constructed precisely to satisfy it (Level A; src: [D42-B01], [D42-B02], [D42-B92]).

### 3.8.2 Ergodicity and burn-in

**Ergodicity** requires that the chain can reach every state with nonzero probability — the condition that makes the stationary distribution *the* distribution sampled. **Burn-in** is the initial transient discarded before sampling, since the chain starts from an arbitrary state, not from stationarity. Violating ergodicity (e.g., conserving a symmetry the target doesn't have) produces subtly wrong results — a classic failure mode (Level A; src: [D42-B92]).

### 3.8.3 Autocorrelation and effective sample size

Successive MCMC samples are correlated; the **autocorrelation time** $\tau_{\text{int}}$ measures how many steps until samples are effectively independent, and the **effective sample size** is $N_{\text{eff}} = N/(1 + 2\tau_{\text{int}})$ — the quantity that actually determines statistical error. Error bars must be computed from $N_{\text{eff}}$, not $N$; ignoring autocorrelation underestimates errors by large factors near critical points (critical slowing down) (Level A; src: [D42-B92], [D42-B64]).

### 3.8.4 Importance sampling and variance reduction

**Importance sampling** rewrites an expectation as $\langle f \rangle_p = \int f\,p = \int (f\,p/q)\,q$ for a proposal $q$ chosen to reduce variance — sampling where the integrand is large rather than where $p$ is large. Variance-reduction techniques (control variates, stratification, antithetic variates) trade implementation complexity for statistical efficiency — the central craft of Monte Carlo (Level A; src: [D42-B92], [D42-B64]).

### 3.8.5 Rare-event sampling

**Rare-event** problems — barrier crossings, extreme quantiles, first-passage times — defeat naive Monte Carlo because the event occurs too rarely to sample. Techniques include umbrella sampling, transition-path sampling, splitting/RESTART, and weighted ensemble methods; they are essential in chemistry (reaction rates), materials (defect nucleation), and risk analysis, and are treated in Part 7 §7.11 (Level B; src: [D42-B92]).

## 3.9 Uncertainty concepts

### 3.9.1 Aleatoric vs. epistemic uncertainty

**Aleatoric** uncertainty is irreducible — inherent randomness (thermal fluctuations, measurement noise) that no amount of knowledge removes. **Epistemic** uncertainty is reducible — incomplete knowledge (unknown parameters, model-form error, discretization error) that better data or better models can shrink. The distinction matters because the two propagate differently: aleatoric uncertainty averages out with more samples; epistemic uncertainty does not — it requires better models or more informative experiments (Level B; src: [D42-B111], [D42-B123]).

### 3.9.2 Forward propagation

**Forward uncertainty propagation** takes known input uncertainties and computes the resulting output uncertainty: by Monte Carlo sampling of inputs, polynomial chaos expansion, or sensitivity analysis (Sobol indices). It answers "given what we know, what do we know about the output?" (Level A; src: [D42-B111], [D42-B112]).

### 3.9.3 Inverse problems and Bayesian inference

**Inverse problems** infer unknown inputs (parameters, initial conditions, model structure) from observed outputs — formally, Bayesian inference $p(\theta|d) \propto p(d|\theta)p(\theta)$. They are typically ill-posed (non-unique, unstable) and require regularization; they connect simulation to data assimilation in weather prediction, medical imaging, and materials characterization (Level B; src: [D42-B37], [D42-B123]).

### 3.9.4 Model-form uncertainty

**Model-form uncertainty** (MFU) is the uncertainty arising from the *choice* of mathematical model — e.g., using RANS rather than LES for turbulence, or a particular exchange–correlation functional in DFT. It cannot be reduced by mesh refinement or more samples; it is addressed only by model comparison, multi-model ensembles, or higher-fidelity models — and it is usually the dominant uncertainty in engineering prediction (Level B; src: [D42-B123], [D42-B124]).

## 3.10 V&V terminology

### 3.10.1 Code verification vs. solution verification

**Code verification** asks: does the code solve the *discrete* equations correctly? (bugs, convergence tests, manufactured solutions). **Solution verification** asks: is the *discrete* solution close enough to the continuum solution? (mesh/time-step refinement, GCI, iteration error). The ASME V&V 20 taxonomy separates these because they fail independently — a verified code can produce an unverified solution, and vice versa (Level A; src: [D42-B54], [D42-B123]).

### 3.10.2 Validation vs. calibration

**Validation** assesses whether the model represents *reality*, using experimental data *independent* of the data used to build/calibrate the model. **Calibration** adjusts model parameters to fit data — a legitimate activity that is *not* validation, because fitted data cannot independently confirm the model. The distinction is the ethical core of predictive simulation (Level A; src: [D42-B123], [D42-B124]).

### 3.10.3 Blind benchmarking

**Blind benchmarking** withholds the reference solution from the participating code until submission — the computational analogue of a blinded experiment. It is the strongest defense against unconscious tuning to known answers and is increasingly used for community codes (Level B; src: [D42-B123], [D42-B124]).

### 3.10.4 ASME V&V 20 definitions

**ASME V&V 20-2009** (*Standard for Verification and Validation in Computational Solid Mechanics*; src: [D42-B54]) codifies the field's terminology: verification = "the process of determining that a computational model accurately represents the underlying mathematical model and its solution"; validation = "the process of determining the degree to which a model is an accurate representation of the real world." Its CFD analogue is **AIAA G-077** (src: [D42-B55]). These standards are the closest thing the field has to law and are treated in Part 8 §8.3.

## 3.11 Software engineering concepts

### 3.11.1 Version control

**Git** (and predecessors CVS/SVN) provides branching, merging, and history for source code — the infrastructure that makes multi-developer scientific codes tractable and makes every result traceable to an exact code state (Level A; src: [D42-B217]). Branching strategies (feature branches, release branches) are treated in Part 10 §10.12.

### 3.11.2 Semantic versioning

**Semantic versioning** (semver, `MAJOR.MINOR.PATCH`) encodes compatibility in the version number: MAJOR for breaking changes, MINOR for backward-compatible additions, PATCH for fixes. In scientific software — where a "breaking change" can silently alter a published result — semver discipline plus archived releases (Zenodo DOIs) is the minimum reproducibility infrastructure (Level B; src: [D42-B174], [D42-B175]).

### 3.11.3 Reproducibility vs. replicability

**Reproducibility** (same data + same code + same environment → same result) is achievable with containers and pinned dependencies; **replicability** (independent implementation/data → same conclusion) is the stronger scientific standard, analogous to experimental replication. Confusing the two corrupts the literature — a "reproduced" result that was only re-run on the same code proves little (Level B; src: [D42-B45], [D42-B44]).

### 3.11.4 Containers

**Containers** (Docker, Singularity, Apptainer [D42-B179], [D42-B180]) package an application with its full dependency stack into a portable, immutable image — eliminating the "works on my machine" class of irreproducibility and becoming the standard unit of scientific-software deployment on HPC systems (Level A; src: [D42-B180]).

### 3.11.5 Provenance and lineage

**Provenance** records where data/results came from — inputs, code versions, parameters, environment — using standards like W3C PROV-O [D42-B177] and packaging formats like RO-Crate [D42-B176]. **Lineage** is the chain of transformations from raw data to published figure. Without provenance, a simulation result is an assertion; with it, a result is a *checkable claim* (Level B; src: [D42-B176], [D42-B177]).

## 3.12 Data-driven concepts

### 3.12.1 Surrogate models

A **surrogate model** (metamodel, emulator) is a cheap approximation to an expensive simulation — typically a Gaussian process, polynomial chaos expansion, or neural network trained on a limited set of high-fidelity runs. Surrogates enable optimization, uncertainty propagation, and real-time prediction that the full model cannot support; their error must be quantified like any other approximation (Level A; src: [D42-B111], [D42-B38]).

### 3.12.2 Operator learning

**Operator learning** (DeepONet, FNO, §2.14.3) trains networks to approximate *maps between function spaces* — the solution operator $G: a \mapsto u$ of a parametric PDE — rather than single solutions. It is the data-driven analogue of discretization: instead of approximating the operator analytically, it learns it from data (Level A; src: [D42-B38], [D42-B39]).

### 3.12.3 Foundation models

**Foundation models** in science are large pretrained models (AlphaFold-class) that generalize across tasks via scale — a paradigm shift from task-specific surrogates. Their physics fidelity, extrapolation behavior, and verification status are open problems (Part 12 §12.3; Level D for frontier claims; src: [D42-B40], [D42-B41]).

### 3.12.4 Active learning and Bayesian optimization

**Active learning** chooses *which* simulations to run next to maximally reduce model uncertainty; **Bayesian optimization** uses a surrogate's posterior to select the next evaluation. Together they make expensive simulation campaigns efficient — the design-of-experiments layer of modern computational physics (Level B; src: [D42-B111]).

### 3.12.5 Symbolic regression

**Symbolic regression** searches for *interpretable* mathematical expressions fitting data — recovering governing equations or constitutive laws from observations rather than black-box fits. It is the bridge between ML's flexibility and physics' demand for explainable structure (Level B; treated in Part 10 §10.11).

## 3.13 Terminology distinctions

These pairs are routinely confused; each entry gives the operative distinction.

### 3.13.1 Accuracy vs. precision

**Accuracy** is closeness to the *true* value; **precision** is closeness of repeated measurements to *each other*. A precise result can be inaccurate (systematic error); an accurate result need not be precise. In computation, "accuracy" must always be specified relative to *what* — the continuum solution? the exact solution of the discrete equations? the physical reality? (Level B; src: [D42-B123]).

### 3.13.2 Convergence vs. consistency

**Consistency** is a property of the *scheme* (local truncation error → 0 as $h \to 0$); **convergence** is a property of the *computed sequence* (global error → 0). Lax equivalence connects them for linear problems: consistency + stability = convergence. A consistent scheme need not converge if unstable; a convergent scheme must be consistent (Level A; src: [D42-B119]).

### 3.13.3 Stability vs. conservation

**Stability** bounds error growth; **conservation** bounds the change of a physical invariant. A scheme can be stable but non-conservative (errors stay bounded but drift the conserved quantity) or conservative but unstable (the conserved quantity is preserved but the solution blows up). Godunov-type schemes aim for both; most practical schemes compromise one for the other (Level B; src: [D42-B66], [D42-B20]).

### 3.13.4 Verification vs. validation

**Verification** = "are we solving the equations right?" (code vs. math). **Validation** = "are the equations right?" (math vs. reality). Verification is internal and can be exact; validation is external and asymptotic — you can never prove a model correct, only fail to falsify it within a domain (Level A; src: [D42-B54], [D42-B123]).

### 3.13.5 Scalability vs. speedup

**Speedup** is the ratio of old to new runtime for a fixed problem; **scalability** is how speedup (or efficiency) *changes* as resources grow. A code can have great speedup at 4 cores and poor scalability at 4000 — the distinction between "faster" and "scales" (Level B; src: [D42-B102]).

### 3.13.6 Reproducibility vs. replicability

As §3.11.3: **reproducibility** = same code+data+environment → same numbers; **replicability** = independent code/data → same conclusion. Reproducibility is necessary but not sufficient for scientific confidence (Level B; src: [D42-B45]).

## 3.14 Common misconceptions

Each entry states the misconception and its correction.

### 3.14.1 "Finer mesh always better"

False: finer mesh reduces *truncation* error but not *modeling*, *roundoff*, or *iteration* error; it also increases cost and can worsen conditioning. The optimal mesh balances error components (§3.2.5) — often the finest affordable mesh is *not* the best answer (Level B; src: [D42-B123], [D42-B114]).

### 3.14.2 "Stable scheme is accurate scheme"

False: stability is necessary for convergence but says nothing about accuracy order or error magnitude. A first-order upwind scheme is rock-stable and notoriously diffusive; a high-order scheme can be accurate but unstable. Stability and accuracy are orthogonal properties (Level A; src: [D42-B65], [D42-B66]).

### 3.14.3 "Monte Carlo has no error"

False: Monte Carlo has *statistical* error $\propto 1/\sqrt{N}$ — it converges, but slowly, and the error bars are the result, not a nuisance. The method's honesty about uncertainty is its strength, not a defect (Level A; src: [D42-B92]).

### 3.14.4 "GPU is always faster"

False: GPUs excel at data-parallel kernels with high arithmetic intensity; for latency-bound, irregular, or small problems, CPUs win. The roofline model predicts which — and many production codes are CPU-bound despite GPU availability (Level B; src: [D42-B102], [D42-B132]).

### 3.14.5 "More cores always help"

False: Amdahl's law (§3.6.5) bounds speedup by the serial fraction; communication costs (§3.6.6) and memory bandwidth (§3.7.3) create hard ceilings. Exascale machines run many codes *less* efficiently per core than laptops run them per core — efficiency, not peak, is the metric (Level A; src: [D42-B102]).

### 3.14.6 "Validation equals correctness"

False: validation tests a model against *available* experimental data in a *tested* domain. A validated model can fail outside that domain, under different conditions, or for different observables. Validation is necessary evidence, never proof (Level A; src: [D42-B123]).

### 3.14.7 "The code is the documentation"

False: code shows *what* is computed, not *why* or *whether it's right*. Scientific software needs documentation of the mathematical model, discretization choices, error controls, and validation status — the code is the implementation, not the explanation (Level B; src: [D42-B45], [D42-B43]).

### 3.14.8 "Floating point is exact"

False: IEEE 754 binary64 has $\varepsilon \approx 2.22\times10^{-16}$ and non-associative arithmetic ($a+(b+c) \neq (a+b)+c$ in general); every "exact" result is an approximation whose error must be analyzed (§3.2.2; Level A; src: [D42-B53], [D42-B114], [D42-B116]).

### 3.14.9 "Implicit is always better"

False: implicit methods allow large timesteps (unconditionally stable) but cost a global solve per step and can smear physics (numerical diffusion) or fail for nonsmooth problems. Explicit methods are cheaper per step and more accurate for wave-dominated problems but CFL-limited. The choice is problem-dependent (Level B; src: [D42-B65], [D42-B94]).

### 3.14.10 "Spectral methods are magic"

False: spectral methods achieve exponential convergence *for smooth problems on simple geometries*; for shocks, discontinuities, or complex geometry, they require dealiasing, filtering, or domain decomposition that erode the advantage. They are the best tool in their domain, not a universal one (Level A; src: [D42-B85]–[D42-B87]).

### 3.14.11 "AI will replace physics"

False as stated, instructive as aspiration: ML surrogates accelerate and interpolate but do not replace governing equations, dimensional analysis, conservation laws, or experimental validation. The realistic trajectory — ML as a *component* of physics workflows (surrogates, accelerators, discovery tools) — is treated in Part 10 §10.11 and Part 12 §12.3 (Level B; src: [D42-B37]–[D42-B41]).

*Part 3 is complete.* The vocabulary is now fixed: discretization families, error components, stability classes, refinement strategies, conservation mechanisms, parallel models, memory hierarchy, Monte Carlo machinery, uncertainty taxonomy, V&V definitions, software practices, data-driven methods, and the misconceptions to avoid. Part 4 begins the mathematical foundations proper — floating-point arithmetic and error analysis.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          3 (complete); Part 2 (complete)
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–3 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15 complete); Part 3 (§§3.1–3.14 complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 18,505 cumulative of 80,000 target (~23%)
SOURCES CONSULTED:     FPU LA-1940 (1955); Lorenz 1963; Alder–Wainwright 1957/1959; Rahman 1964;
                       Lucy & Gingold–Monaghan 1977; Hohenberg–Kohn 1964; Kohn–Sham 1965;
                       Hamann–Schlüter–Chiang 1979; Vanderbilt 1990; Car–Parrinello 1985;
                       Wilson 1974; HMC (Duane et al. 1987); Barnes–Hut 1986; Greengard–Rokhlin 1987/88;
                       Clough 1960; Turner/Clough/Martin/Topp 1960; Hughes–Cottrell–Bazilevs 2005;
                       CUDA 2007; TOP500 1993–2024 (Frontier, El Capitan); FAIR 2016;
                       Software Heritage 2017; NumFOCUS; IEEE 754-2019; ASME V&V 20-2009;
                       Raissi et al. 2019; Lu et al. 2021; Li et al. 2021; Behler–Parrinello 2007;
                       NequIP/MACE/ACE; AlphaFold 2021; GNoME 2023; DOE Frontier AI 2023
EQUATIONS DOCUMENTED:  total error budget (§3.2.5); order of accuracy (§3.4.3, with Worked Example 3.1);
                       Richardson extrapolation (§3.4.4); GCI (§3.4.5); detailed balance (§3.8.1);
                       effective sample size (§3.8.3); Amdahl/Gustafson (§3.6.5); Lyapunov horizon (§2.6.1)
IMPORTANT CONCEPTS ESTABLISHED: domain co-design; numerical experiment (FPU); chaos vs. finite-precision
                       artifacts; shadowing lemma; FEM weak-form/variational lineage; PIC/SPH/MD/Tree/FMM;
                       DFT/KS/pseudopotential/Car-Parrinello; lattice QCD + HMC; vector→parallel→GPU→exascale;
                       scientific software frameworks; FAIR/provenance; PINNs/operator learning/ML potentials;
                       priority disputes; full Part-3 terminology (discretization, error, stability,
                       convergence, conservation, parallelism, memory, Monte Carlo, uncertainty, V&V,
                       software, data-driven, misconceptions)
CROSS-REFERENCES CREATED: D03 (math), D04 (measurement), D07 (stat mech), D08/D49/D50 (turbulence/chaos),
                       D20 (QM/QC), D24 (quantum computing), D26/D27/D28 (DFT/materials), D31–D35 (astrophysics/NR),
                       D36 (plasma/PIC), D38/D39 (MD/QC/photochemistry), D41 (experimental), D43 (applied),
                       D46/D47 (quantum gravity/string)
UNRESOLVED RESEARCH QUESTIONS: FERMI code scope (§2.10.4, Level D — needs primary documentation at
                       Part 13 archive stage); exact recurrence-time characterization of FPU problem
                       (Level C — parameter-dependent in literature)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-03.md — Part 4 §4.1 (floating-point arithmetic:
                       IEEE 754, rounding modes, subnormals, NaN/Inf, machine epsilon, FMA) and
                       §4.2 (error analysis: forward/backward error, condition number, componentwise
                       vs. normwise, worst-case vs. statistical growth, propagation), per
                       TOC_AND_ALLOCATION.md (~5,250 words for §§4.1–4.2).
```
