---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-01.md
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
actual_word_count: "6,953 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 12 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Broad physics literacy (the reader must recognize the equations being discretized);"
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
ACTUAL WORD COUNT:      6,953 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 12 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Broad physics literacy (the reader must recognize the equations being discretized);
                        algebra, calculus, vector calculus, elementary linear algebra, basic programming literacy
PRIMARY SUBJECTS:       Numerical analysis, discretization, HPC, V&V, UQ, scientific software, ML-for-science
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D07, PHYS-D08, PHYS-D09, PHYS-D20, PHYS-D24,
                        PHYS-D26, PHYS-D31, PHYS-D36, PHYS-D38, PHYS-D41, PHYS-D43, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Numerical linear algebra, ODEs/PDEs at statement level, floating-point arithmetic,
                        probability and statistics, parallel computing fundamentals
EXPERIMENTAL REQUIREMENTS: None assumed; "computational experiments" and benchmarks documented in Part 8
PRIMARY SOURCES:        Metropolis–Ulam 1949; Metropolis et al. 1953; von Neumann EDVAC 1945; CFL 1928;
                        Godunov 1959; IEEE 754-2019; ASME V&V 20-2009
SECONDARY SOURCES:      Numerical Recipes; LeVeque; Hairer & Wanner; Higham; Oberkampf & Roy; Hennessy & Patterson;
                        Aspray; Williams; Ceruzzi; Dongarra TOP500 series
KNOWN LIMITATIONS:      Installments 2–12 pending; Parts 3–15 incomplete; Part 2 history ends at the Monte Carlo era
NEXT INSTALLMENT:       PHYS-D42-Inst-02.md (Part 2 §2.5–2.15 + Part 3 complete)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.4 · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7; bibliography keys [D42-Bnn] per plan/BIBLIOGRAPHY.md.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D42 Computational Physics: Richardson convergence — trapezoid error vs h](assets/plots/convergence.png) <!-- asset:PHYS-D42-convergence.png -->
## 1.1 Formal definition

**Computational physics** is the discipline concerned with the construction, execution, verification, and interpretation of numerical approximations to physical problems: the transformation

$$\text{physical problem} \;\longrightarrow\; \text{mathematical model} \;\longrightarrow\; \text{discretized equations} \;\longrightarrow\; \text{numerical algorithm} \;\longrightarrow\; \text{software} \;\longrightarrow\; \text{result} \;\longrightarrow\; \text{validated claim},$$

and, crucially, the epistemology of each arrow in that chain (Level B; src: [D42-B45], whose best-practices framework this treatise adopts as its working definition).

The word *computational* descends from the Latin *computare* — *com-* (together) + *putare* (to reckon, to think) — the same root as *computer* itself, which originally meant a *human* who performed calculations. The modern sense was fixed only in the 1950s, when "computer" migrated from job title to machine and "computational" became available to denote a method rather than an occupation. *Physics* descends from the Greek *physikos* (φυσικός), itself from *physis* (φύσις, "nature"): the science of nature in its most general sense. Computational physics is therefore, literally, "the reckoning-together with nature" — physics done by machines, but more precisely: physics whose quantitative claims are mediated by algorithms, discretizations, and software whose properties must themselves be understood and controlled.

**What computational physics is.** It is a *methods* discipline. It owns the mathematics of approximation (discretization, error, stability, convergence), the algorithms that implement it, the software and hardware on which it runs, the verification and validation methodology that decides whether a simulation result is trustworthy, the uncertainty quantification that bounds what the result can claim, and the scientific software infrastructure that makes all of this reproducible. It is the only physics domain whose primary object of study is not a physical system but the *process by which physical systems are computed*.

**What computational physics is not.** It is *not* a substitute for theory or experiment. A simulation does not discover new laws; it evaluates the consequences of assumed laws on assumed models. It is *not* a distinct physical theory: the Navier–Stokes equations solved on a supercomputer are the same equations written on a blackboard. It is *not* software engineering in the generic sense: the field's distinguishing content is the mathematical characterization of what the software computes — truncation and roundoff error, stability regions, conservation properties — not merely the craft of writing it. And it is *not* the owner of domain results: the phonon spectrum of silicon computed by density functional theory is a result of condensed-matter physics (D26/D27), reported through DFT methods owned here; the numerical method is ours, the physics is theirs.

## 1.2 Objects of investigation

Computational physics studies, in order of abstraction:

1. **Physical problems and their models** — the continuum equations (ODEs, PDEs, integral equations, stochastic processes) that mathematical physics (D03) has posed but not solved in closed form. D42 asks: what is lost, gained, or distorted when an exact continuum problem is replaced by a discrete computational one?
2. **Discretization schemes** — the mappings from continuous to discrete: finite differences, finite volumes, finite elements, spectral methods, discontinuous Galerkin, lattice Boltzmann, meshfree methods, particle methods, Monte Carlo. Each is a mathematical object with its own consistency, stability, and convergence theory (Parts 4–5).
3. **Numerical algorithms** — the procedures that turn discretized equations into sequences of arithmetic operations: time steppers, iterative solvers, eigensolvers, linear-system solvers, quadrature rules, sampling algorithms, optimization routines (Part 4).
4. **Software systems** — the implementations: programming languages, libraries (BLAS/LAPACK, FFTW, PETSc), frameworks (deal.II, FEniCS, MFEM, OpenFOAM, GROMACS, LAMMPS), build systems, containers, and the engineering practices that make them correct and reproducible (Part 10).
5. **Hardware architectures** — the machines: serial processors, multicore CPUs, GPUs, TPUs, interconnects, memory hierarchies, and the parallel programming models (MPI, OpenMP, CUDA, HIP, SYCL) that expose them (Part 10).
6. **Data and its provenance** — simulation outputs, benchmark datasets, experimental data used for validation, and the metadata and provenance records that make any of it reusable (Part 10 §10.14).
7. **Trust infrastructure** — verification benchmarks, validation hierarchies, uncertainty quantification, reproducibility protocols. This is the epistemic core that distinguishes scientific computation from mere number-crunching (Parts 6, 8).

Explicitly *not* objects: the physical laws themselves (owned by each domain), the mathematical existence theory of PDEs (D03), the metrological definition of the SI (D04), and the design of the hardware at the transistor level (D43).

## 1.3 Central questions

Every subdiscipline of computational physics is an answer to one of five questions:

- **How do we approximate?** — Which discretization, which order of accuracy, which stability constraints? (Parts 4–5.)
- **How do we know the answer is right?** — Verification (is the code solving the equations correctly?) and validation (are the equations describing nature?). (Parts 6, 8.)
- **How much does it cost?** — Floating-point operations, memory traffic, communication volume, wall-clock time, energy. The roofline model and scaling laws formalize this (Part 4 §4.15, Part 10.)
- **How do we trust it under uncertainty?** — Model-form error, discretization error, parameter uncertainty, statistical error: which uncertainties dominate, and how are they propagated to the final claim? (Part 6 §6.8, Part 8.)
- **How do we make it reproducible?** — Bitwise determinism vs. statistical reproducibility, containers, provenance, versioning, archival. A result that cannot be regenerated is not a scientific result. (Parts 6 §6.10, 10 §10.14.)

A sixth, historically emergent question organizes the modern era: **how do we extend computation when hardware and problem sizes outgrow single machines?** — parallel decomposition, exascale resilience, in-situ analysis, and the data deluge (Part 10 §10.10).

## 1.4 Boundaries of the discipline

The scope rulings follow the reconnaissance document's neighbor table (plan/RECONNAISSANCE.md §6). The consistent rule: **D42 owns the method; the domain owns the physics.**

| Neighbor | Boundary ruling |
|---|---|
| **D03 Mathematical Physics** | D03 owns PDE theory, functional analysis, spectral theory — the *why* the equations have the properties they do. D42 owns their numerical approximation. Proofs of existence/uniqueness are cited, not reproved. |
| **D04 Dimensional Analysis & Measurement** | D04 owns metrology and the SI. D42 owns computational uncertainty propagation, floating-point error analysis, and unit-consistency checking of simulations. |
| **D07 Statistical Mechanics** | D07 owns ensemble theory. D42 owns the Monte Carlo and molecular-dynamics algorithms that sample those ensembles. |
| **D08 Fluid Mechanics** | D08 owns the Navier–Stokes physics and turbulence phenomenology (shared with D49/D50). D42 owns CFD discretization: finite volumes, Godunov-type schemes, Riemann solvers, DG, LES closures *as numerical devices*. |
| **D09 Continuum Mechanics** | D09 owns elasticity and continuum physics. D42 owns FEM discretization, solid-mechanics solvers, phase-field numerics. |
| **D20 Quantum Mechanics** | D20 owns QM theory. D42 owns quantum-chemistry implementations: Hartree–Fock, DFT codes, coupled-cluster, MCTDH; lattice QCD algorithms. |
| **D24 Quantum Information** | D24 owns quantum algorithms. D42 covers quantum computing only as emerging *infrastructure* that may affect classical HPC workflows (§10.15). |
| **D31–D35 Astrophysics/Cosmology/GR** | Those domains own the physics. D42 owns N-body, treePM, AMR, SPH, and numerical-relativity infrastructure (BSSN/NRPy+). |
| **D36 Plasma Physics** | Owns kinetic/MHD theory; D42 owns PIC, Vlasov solvers, MHD codes. |
| **D38 Biophysics / D39 Chemical Physics** | Own the molecular physics; D42 owns MD force fields, enhanced-sampling algorithms, quantum-chemistry codes, reaction-path methods. |
| **D41 Experimental Physics** | Owns wet-lab methods and metrology. D42 owns the computational analogue of experiment: verification benchmarks, validation campaigns, blind benchmarking, reproducibility studies (Part 8). |
| **D43 Applied Physics** | Owns engineering applications. D42 owns the computational methods those applications use. |
| **D49 Nonlinear Dynamics** | Owns chaos theory, Lyapunov theory. D42 owns the *numerical* phenomena: finite-precision chaos, shadowing, spurious chaos from discretization (Part 7). |
| **D50 Emergent/Complex Systems** | Owns complexity physics; D42 owns agent-based and network simulation methods. |

Two boundary cases deserve emphasis because they recur throughout the corpus. **Turbulence:** the Navier–Stokes physics and its phenomenology belong to D08/D49/D50, but the *choice and analysis of subgrid closures, numerical dissipation, and DNS resolution requirements* is a numerical-analysis question owned here — flagged at every use. **DFT:** the Hohenberg–Kohn theorem and exchange-correlation physics belong to the condensed-matter domains, but the Kohn–Sham self-consistency cycle, basis sets, pseudopotentials, and parallel eigensolvers are D42 material.

## 1.5 Why computational physics is the methodological spine of the corpus

Every domain in this corpus with quantitative predictions — which is all fifty — now depends on computation. This was not always true: until roughly 1950, computational physics *was* hand calculation; since roughly 2000, it has been indistinguishable from the practice of physics itself. Three structural facts follow.

**First, D42 is a dependency, not a peer.** When D31 simulates galaxy formation, D36 simulates a tokamak, or D38 simulates a protein, the methodological content of those simulations — the discretization, the solver, the scaling, the V&V — is D42's subject. D42 is the only domain whose "results" are methods used by all others; it is the corpus's shared infrastructure.

**Second, D42 is where physics meets its limits of certainty.** A physical law states what *should* happen; a simulation states what a *particular discretized, finite-precision, finite-budget computation* produces. The gap between the two — discretization error, roundoff, model-form error, statistical error, validation uncertainty — is quantified nowhere else in the corpus. Computational physics is the discipline that prices the difference between theory and its computational evaluation.

**Third, D42 is where the epistemology of modern physics is contested.** The reproducibility crisis, the rise of ML surrogates whose physical fidelity is unclear, the exascale transition's effect on what can be simulated at all, and the question of when a simulation constitutes evidence — all are D42 questions with consequences for every domain (Part 12).

## 1.6 Branches and subdisciplines; contemporary relevance

As mapped in the reconnaissance document (plan/RECONNAISSANCE.md §3), the subdiscipline tree has fifteen branches: numerical-analysis foundations; ODE/DAE methods; PDE discretization; particle and Monte Carlo methods; linear algebra and solvers; HPC architecture and programming; performance engineering; V&V methodology; UQ; scientific software engineering; domain-specific method families; data-driven methods; scientific software ecosystems and reproducibility infrastructure; and the history that this installment begins.

Contemporary relevance is unusually high for a methods discipline. Three forces dominate the current era (all documented in detail in later parts):

- **Exascale computing** — Frontier (2022) and El Capitan (2024) crossed the 10¹⁸ floating-point-operations-per-second threshold; the first exascale machines introduced fault-tolerance, power, and data-movement problems with no classical analogue (Level A for the hardware milestone; src: [D42-B197], [D42-B231]).
- **AI-for-science** — neural surrogates, physics-informed neural networks, operator learning, and ML interatomic potentials are now production tools, not curiosities; their trustworthiness is an open problem (Level D for frontier claims; src: [D42-B36]–[D42-B41]).
- **Reproducibility as policy** — FAIR principles, software DOIs, containerization, and workflow provenance have moved from best practice to funder mandate; the infrastructure of trustworthy simulation is itself a research subject (Level B; src: [D42-B42], [D42-B45]).

A fourth, quieter force deserves note: **the dissolution of the boundary between computational and experimental physics.** Digital twins — real-time simulations coupled to physical assets — data assimilation (merging simulation with measurement in weather prediction and reactor monitoring), and surrogate models trained on experimental data have made the simulation itself an instrument. The ASME V&V 20 standard ([D42-B54]) and its CFD analogue AIAA G-077 ([D42-B55]) codify this: a simulation is not a "calculation" but a *measurement-like* activity requiring its own uncertainty budget. The implications for how physics is done — and for what counts as evidence — are treated in Parts 8 and 12.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Installment 1 covers §§2.1–2.4: prehistory, the first electronic machines, the Monte Carlo era, and the early numerical methods — the period roughly 1600–1953. Sections 2.5–2.15 (Los Alamos computing culture through the AI era) continue in Installment 2.)*

## 2.1 Prehistory: hand computation, difference methods, and the first "algorithms"

Before there were machines, there were *algorithms* — and physics was their first sustained consumer.

### 2.1.1 Tables, logarithms, and the human computer

From the 17th century, astronomers and navigators computed with tables. The decisive advance was **John Napier's logarithms** (1614) and Henry Briggs's common logarithms (1617): multiplication reduced to addition, division to subtraction. The physical content was immediate — Kepler used logarithmic tables to process Tycho Brahe's planetary data; Newton used them for his lunar theory. By the 18th century, tables of sines, logarithms, and (after 1770s) lunar and planetary ephemerides were the standard computational infrastructure of physics. The *human computer* — a person, often a woman, performing systematic calculation — became a recognized scientific role: the *Computing Room* of the Royal Observatory at Greenwich (founded 1837), the Harvard College Observatory's "Pickering's harem," and the human computers of the Manhattan Project would all descend from this practice. The mathematics of what a human computer *is* — a sequential executor of deterministic procedures with error-checking protocols — is the direct ancestor of the stored-program computer (Level B; src: [D42-B226], [D42-B227]).

### 2.1.2 Difference methods and the calculus of finite quantities

The numerical solution of differential equations by finite differences is older than calculus itself. **Isaac Newton's method of fluxions** was supplemented, in the *Arithmetica Universalis* (1707) of Whiston and in the work of **Brook Taylor**, by finite-difference approximations: Taylor's series expansion is the continuous ancestor of every finite-difference stencil. **Colin Maclaurin** and, decisively, **Leonhard Euler** discretized time: Euler's method — $y_{n+1} = y_n + h f(t_n, y_n)$ — is the first-order explicit Euler scheme still taught today, and its derivation in *Institutiones calculi differentialis* (1755) is the founding document of numerical ODE integration. The method is unstable for oscillatory problems and inaccurate for stiff ones — limitations that would take two centuries to diagnose — but it established the *paradigm*: replace a differential operator by a local algebraic approximation on a discrete lattice, accept a controlled error, and iterate.

The finite-difference view of the derivative,

$$\frac{df}{dx}\bigg|_{x_i} \approx \frac{f(x_{i+1}) - f(x_{i-1})}{2\Delta x} + O(\Delta x^2),$$

is the ancestor of every stencil in this treatise (Part 4 §4.5). Its error structure — the $O(\Delta x^2)$ remainder — is the first appearance of *truncation error*, the concept that will organize numerical analysis for three centuries.

### 2.1.3 Fourier's heat equation and the spectral insight

**Joseph Fourier's** *Théorie analytique de la chaleur* (1822) is the founding text of both mathematical physics and spectral numerics. Fourier showed that an arbitrary function could be expanded in trigonometric series — the Fourier series — and used this to solve the heat equation analytically. The numerical consequence is profound and often overlooked: Fourier's method reduces a PDE to an infinite system of ODEs in the coefficients; truncating that system at $N$ modes gives a *spectral method* — the highest-order-per-degree-of-freedom discretization known, and the ancestor of today's Fourier and Chebyshev spectral codes (Part 4 §4.8). Fourier's own convergence concerns (whether arbitrary functions admit such expansions) became the **Dirichlet principle** controversy — one of the first mathematical crises of the field, resolved by later work of Riemann, Weierstrass, and Cantor. The episode is a template: the numerical method's validity is exactly as good as the mathematical theory of approximation that underlies it — a lesson that resurfaces with spectral methods, finite elements, and (in the 21st century) neural-network surrogates.

### 2.1.4 Babbage and Lovelace: the first programmable computer designed

**Charles Babbage's** *Difference Engine* (designed 1822–1833) and *Analytical Engine* (designed 1837–1845) are the first designs for general-purpose programmable computation. The Difference Engine automated the method of finite differences — literally computing tables by the difference method of §2.1.2 — and was a special-purpose machine; the Analytical Engine added programmability via punched cards (borrowed from the Jacquard loom), a store (memory), a mill (processor), and conditional branching. Though never completed in Babbage's lifetime (a working Difference Engine No. 1 was built posthumously in 1991 per modern reconstructions — Level B; src: [D42-B226]), the Analytical Engine's architecture is recognizably a stored-program computer.

**Ada Lovelace's** 1843 notes on the Analytical Engine — published as a translation of Menabrea's article with extensive original annotations — contain the first published algorithm intended for a machine (the Bernoulli-number computation) and, more importantly, the first explicit statement that such a machine could manipulate *symbols* according to rules, not merely numbers: "the Analytical Engine weaves algebraical patterns just as the Jacquard loom weaves flowers and leaves" (Level A for the quotation; src: [D42-B226]). Lovelace's insight — that computation is the manipulation of formal symbols — is the philosophical foundation of all of computer science and of this treatise.

The 200-year gap between Babbage's designs and working machines was not conceptual but technological: precision machining, reliable switches, and (above all) a *market* — the demand that only the Manhattan Project and the Cold War would create.

### 2.1.5 The human-computer era and its physics applications

Between Babbage and ENIAC, physics was computed by teams of human computers. The most consequential example for this treatise is the **human computation of the hydrogen bomb**: the Los Alamos "computers" — many of them young women with mathematics degrees — evaluated the equations of state and hydrodynamics of implosion by hand, using Marchant calculators and desk calculators, producing lookup tables that the ENIAC would later compute directly. This experience — that physics problems reduce to sequences of arithmetic, and that those sequences can be organized, checked, and parallelized — is the direct intellectual preparation for the Monte Carlo revolution of §2.3. The human computer was the prototype of both the algorithm and the parallel worker.

## 2.2 The first electronic machines: from Z3 to ENIAC

### 2.2.1 Konrad Zuse's Z3 (1941)

**Konrad Zuse's** Z3, completed in Berlin in 1941, is the first working programmable, fully automatic, digital computer — predating ENIAC by four years. It used electromechanical relays, binary floating-point arithmetic (Zuse invented the floating-point representation independently of later IEEE standardization), and a program stored on punched film. Its physics applications were modest (structural calculations for the German aircraft industry), but its architecture — binary, floating-point, stored-program — anticipated the modern machine. The Z3's wartime isolation and Zuse's postwar emigration to the United States delayed its recognition; it is now regarded as the first true computer (Level A; src: [D42-B226], [D42-B227]).

### 2.2.2 ENIAC (1945): the first general-purpose electronic computer

**ENIAC** — *Electronic Numerical Integrator And Computer* — was designed by **J. Presper Eckert and John Mauchly** at the University of Pennsylvania's Moore School and completed in 1945 (operational 1946). It contained ~18,000 vacuum tubes, weighed ~30 tons, consumed ~150 kW, and performed roughly 5,000 additions per second and ~357 multiplications per second — about a thousand times faster than a human computer with a desk calculator (Level A for the machine's existence and rough performance; src: [D42-B229], [D42-B226]).

ENIAC's first task was the **Los Alamos hydrogen-bomb calculations** — the same hydrodynamics problems that human computers had been doing by hand. The machine's first programmer was **Betty Snyder** (later Holberton), one of six women — Kay McNulty, Betty Jennings, Betty Snyder, Marlyn Wescoff, Fran Bilas, and Ruth Lichterman — who developed ENIAC's programming by deriving its operation from wiring diagrams, since no programming documentation existed. Their work — inventing subroutines, nested loops, and the stored-program concept in practice — was as foundational as the hardware (Level A; src: [D42-B226]).

ENIAC was *not* a stored-program machine in the modern sense: programs were set by physically rewiring plugboards. It was a **fixed-program** machine — programmable in the sense that its connections could be changed, but not in the sense that instructions could be stored in memory alongside data. That limitation was about to be removed.

**Worked Example 2.1 — What did ENIAC actually buy physics? A diffusion-problem estimate.**

*Setup (idealized but dimensionally honest).* Consider the one-dimensional heat equation $\partial_t u = \kappa \partial_{xx}u$ on a rod of length $L = 1\,\text{m}$, discretized on $N = 1{,}000$ interior grid points ($\Delta x = L/(N+1) \approx 1.0\times10^{-3}\,\text{m}$) and integrated for a physical time $T = 1.0\,\text{s}$ with thermal diffusivity $\kappa = 1.0\times10^{-5}\,\text{m}^2\text{s}^{-1}$ (a typical metal). The explicit scheme's stability limit is $\Delta t \leq \Delta x^2/(2\kappa) = (10^{-3})^2/(2\times10^{-5}) = 0.05\,\text{s}$, so roughly $N_t = T/\Delta t \approx 20$–$50$ timesteps suffice (choose 40 for margin). Per timestep, each of the $N = 1{,}000$ points requires about 5 floating-point operations (two differences, two multiplies, one add — order-of-magnitude count). Total arithmetic: $40 \times 1{,}000 \times 5 = 2\times10^{5}$ floating-point operations — call it $2\times10^{5}$ flops.

*Human computer.* A trained human computer with a mechanical calculator sustains perhaps $\sim 1$–$5$ effective flops-equivalent per second for sustained pencil-and-machine work (order of magnitude; Level C — the figure varies widely with task). At $2\times10^{5}$ operations, the task takes $	au_{\text{human}} \sim 4\times10^{4}$–$2\times10^{5}\,\text{s} \approx 11$–$56\,\text{hours}$ of continuous computation — a week of working days for one person, or a day for a small team.

*ENIAC.* At its rated $\sim 5{,}000$ additions/s and $\sim 357$ multiplications/s (Level A for order of magnitude; src: [D42-B229], [D42-B226]), effective throughput for this mixed workload is $\sim 300$–$500$ flops. Wall time: $\tau_{\text{ENIAC}} \approx 2\times10^{5}/400 \approx 500\,\text{s} \approx 8\,\text{minutes}$ — plus the dominant cost in practice: *programming and debugging* the machine, which took days to weeks for a first-time problem.

*Interpretation.* The machine is faster by a factor of $\sim 10^2$–$10^3$ in raw arithmetic, but the *end-to-end* speedup — including programming — is smaller and problem-dependent. This is the first appearance of a lesson this treatise repeats throughout: **the bottleneck in computational physics migrates** — from arithmetic, to programming, to memory, to communication, to data movement, to energy. Each era's "impossible" problem becomes the next era's routine, not because the physics changed but because the bottleneck moved.

### 2.2.3 The von Neumann EDVAC report (1945): the stored-program architecture

In June 1945, **John von Neumann**, consulting at the Moore School, wrote the **"First Draft of a Report on the EDVAC"** — a document describing a machine in which both instructions and data reside in the same memory, the machine fetches and executes instructions sequentially, and the program can modify itself. The report's author was von Neumann, but the ideas were collective: **Mauchly and Eckert** had developed the stored-program concept at Penn, **Presper Eckert** had designed the mercury-delay-line memory, and **John Burks and Herman Goldstine** contributed to the logical design. The "von Neumann architecture" is therefore a team achievement — a fact the history of computing has taken decades to credit correctly (Level A; src: [D42-B12], [D42-B129], [D42-B226]).

The stored-program concept is the single most important architectural idea in computing: it makes the machine *universal* — any computable function can be programmed, not just wired — and it collapses the distinction between data and instructions, enabling everything from compilers to operating systems to the simulation codes of this treatise. Every machine from EDVAC (1949) through the Frontier exascale system (2022) is a descendant.

### 2.2.4 Manchester Baby (1948) and the commercial era

**The Manchester "Baby"** — the Small-Scale Experimental Machine — ran its first stored program on 21 June 1948, testing whether a cathode-ray-tube memory could reliably store a program. It was a proof of concept, not a practical machine, but it demonstrated that the stored-program architecture worked. The **Manchester Mark 1** and **EDSAC** (Cambridge, 1949) followed; EDSAC ran the first regular scientific computing service. In the United States, **UNIVAC I** (1951) was the first commercial computer, sold to the Census Bureau — and, famously, used by CBS to predict the 1952 presidential election (incorrectly, but with a claimed probability that made the prediction famous).

By 1950, the machine was a fact of scientific life; by 1953, it was being used to solve physics problems that were previously impossible. The question was no longer *whether* to compute but *what* to compute — and the first great answer was a method invented at Los Alamos.

**Figure 2.1 — The hardware trajectory (schematic description).** *Description for the print edition:* a semilogarithmic timeline, horizontal axis years 1945–2026, vertical axis sustained floating-point throughput per machine in flops (log₁₀ scale, range $10^2$–$10^{18}$). Marked points: ENIAC 1945 ($\sim 10^2$ effective flops), UNIVAC I 1951 ($\sim 10^2$–$10^3$), IBM 704 1954 ($\sim 10^4$), CDC 6600 1964 ($\sim 3\times10^6$, first supercomputer), Cray-1 1976 ($\sim 10^8$), Intel ASCI Red 1997 ($\sim 10^{12}$, first terascale), IBM Roadrunner 2008 ($\sim 10^{15}$, first petascale), Frontier 2022 and El Capitan 2024 ($\sim 10^{18}$, first exascale). The plotted points lie approximately on a straight line of slope ~0.55 decades/year — the "Kryder-era" doubling roughly every 18 months — with visible plateaus during the 1970s (clock-speed limits) and inflections when parallelism replaced clock speed. The figure is schematic, not a measurement; the TOP500 historical lists ([D42-B197], [D42-B231]) are the authoritative source for exact figures. Its lesson: raw arithmetic improved by sixteen orders of magnitude in 80 years, yet the *cost per useful answer* improved far less — the bottleneck migrated from arithmetic to memory, communication, and energy, exactly as Worked Example 2.1 anticipated.

## 2.3 The Monte Carlo era: from solitaire to the Ising model

### 2.3.1 Ulam's solitaire insight (1946)

**Stanislaw Ulam**, a Polish-American mathematician at Los Alamos, is the inventor of the Monte Carlo method. The story — told by Ulam himself and confirmed by Metropolis — is that in 1946, convalescing from illness, he played solitaire and wondered about the probability of a successful outcome. He realized that rather than enumerate all possible card sequences analytically, one could *sample* them: play many random games and count the fraction that succeed. The same idea applied to neutron transport: instead of solving the Boltzmann transport equation analytically, simulate the random walk of individual neutrons through the reactor geometry.

Ulam's insight was that **random sampling is a numerical method**: the expectation value of a physical quantity can be estimated by averaging over random realizations, with the statistical error decreasing as $1/\sqrt{N}$ — slow but *universal*, requiring no knowledge of the equation's structure beyond how to sample it. This universality is the method's great strength and its great weakness: it applies to problems where nothing else works (high-dimensional integrals, disordered systems, rare events) but converges slowly and produces only statistical, not exact, answers.

### 2.3.2 Metropolis–Ulam 1949: the founding paper

Ulam collaborated with **Nicholas Metropolis** on the mathematical formulation. Their 1949 paper, **"The Monte Carlo Method,"** *Journal of the American Statistical Association* 44, 335–341, is the founding document of the method (Level A; src: [D42-B01]). The paper — written while the method was still classified — describes the application to neutron transport, the connection to the Buffon needle problem and other classical probability puzzles, and the general principle of estimating integrals by random sampling.

The paper's title and the method's name reflect the method's birthplace: the **Monte Carlo casino** in Monaco, suggested by Metropolis's wife, who was a gambler. The name stuck — a reminder that the method's essence is *controlled randomness* applied to deterministic physics.

### 2.3.3 Metropolis et al. 1953: the algorithm

The Monte Carlo method needed an efficient way to sample from a probability distribution — specifically, the Boltzmann distribution of statistical mechanics. **Metropolis, Rosenbluth, Rosenbluth, Teller, and Teller** solved this in their 1953 paper, **"Equation of State Calculations by Fast Computing Machines,"** *Journal of Chemical Physics* 21, 1087–1092 (Level A; src: [D42-B02]).

The paper's key contribution is the **Metropolis algorithm** (also called Metropolis–Hastings when generalized): a Markov-chain Monte Carlo method that generates a sequence of configurations distributed according to the Boltzmann weight $e^{-E/kT}$ by proposing random moves and accepting them with probability $\min(1, e^{-\Delta E/kT})$. The algorithm satisfies *detailed balance* — the condition that guarantees the chain's stationary distribution is the desired one — and *ergodicity* — the condition that guarantees the chain explores the whole space. The paper applied the method to the two-dimensional Ising model, computing the equation of state and specific heat of a ferromagnet — the first Monte Carlo simulation of a phase transition.

Two features of the algorithm deserve emphasis because they recur throughout the treatise. First, it is **local and memoryless**: each step depends only on the current state, not the history — the Markov property that makes the method trivially parallelizable by running many independent chains. Second, it is **exact in the limit**: the acceptance probability is derived, not tuned, so the stationary distribution is exactly the Boltzmann distribution regardless of the proposal mechanism (subject to ergodicity). The price is *correlation*: successive samples are not independent, so the effective sample size is smaller than the number of steps — the autocorrelation problem that Part 7 §7.11 treats as a central Monte Carlo phenomenon.

The 1953 paper is one of the most cited papers in physics; it founded the fields of computational statistical mechanics, lattice field theory, and (through the 1980s) quantum Monte Carlo. The algorithm's elegance — a few lines of code implementing a universal sampling principle — is a model of computational physics at its best.

### 2.3.4 The RAND reports and the method's diffusion

The Monte Carlo method spread rapidly through the national laboratories. **RAND Corporation** reports in the early 1950s applied it to problems in operations research, radiation shielding, and probabilistic risk assessment. The method's universality — its independence from the specific structure of the problem — made it the method of choice for problems that were too high-dimensional or too disordered for analytical or deterministic numerical methods. By the late 1950s, Monte Carlo was a standard tool in neutron transport, radiation protection, and statistical mechanics; by the 1960s, it was being applied to lattice gauge theory (Wilson, 1974) and quantum chromodynamics.

The method's limitations were also recognized early: the $1/\sqrt{N}$ convergence is slow; the results are statistical, not exact; and the method can fail catastrophically on problems with rare events, sign problems, or critical slowing down (Part 7 §7.11). These limitations would drive seven decades of improvements — variance reduction, importance sampling, multilevel methods, and machine-learning-accelerated sampling — but the core idea remains Ulam's: *sample the probability space directly*.

The Monte Carlo era also produced the first *statistical software culture* in physics: results were reported with error bars, convergence was assessed by repeated runs, and the random seed became part of the experimental record. These practices — confidence intervals, seed reporting, variance estimation — are now standard across all of computational physics and are treated systematically in Part 8 §8.8.

### 2.3.5 The Monte Carlo era's computational infrastructure

The Monte Carlo method required not just the algorithm but the *infrastructure* to run it: random number generation, parallel sampling, and the statistical analysis of results. The early computers — ENIAC, MANIAC, the IBM 701/704 series — provided the first platforms; the method's $O(1/\sqrt{N})$ convergence meant that *more samples = better answers*, making it naturally parallel — a property that would make Monte Carlo the first physics method to scale to thousands of processors. The RAND Corporation's early work on random number generation and the Los Alamos development of the **RANF** and **RANMAR** generators established the infrastructure; modern generators (Mersenne Twister, PCG, Philox) are descendants (Level B; src: [D42-B92], [D42-B01]).

Random number generation itself became a research subject: early generators were simple linear congruential generators whose short periods and correlations produced subtly wrong physics results — a lesson in *software correctness* that Part 10 §10.12 treats as a central scientific-software problem. The development of provably good generators (period $2^{19937}-1$ for Mersenne Twister; counter-based generators like Philox for parallel reproducibility) is itself part of computational physics's infrastructure history.

## 2.4 The early numerical methods: the theoretical foundation

While the machines were being built and Monte Carlo was being invented, the mathematical theory of numerical methods was being established — the "why" that would make the "how" rigorous.

### 2.4.1 Richardson extrapolation (1911, 1927)

**Lewis Fry Richardson**, a British meteorologist and mathematician, developed the method of **extrapolation** — estimating the limit of a sequence by combining its terms — in his work on finite-difference solutions of differential equations. Richardson's 1911 paper on the numerical solution of the Poisson equation and his 1927 *The Approximate Arithmetical Solution by Finite Differences of Physical Problems Involving Differential Equations* established the method: if a numerical solution converges as $O(h^p)$, compute it at two grid spacings $h$ and $h/2$, and extrapolate to $h \to 0$. The method remains a standard tool for improving accuracy and estimating error (the grid convergence index, Part 6 §6.6) (Level A; src: [D42-B125], [D42-B64]).

Richardson's work also anticipated the concept of *consistency* — the requirement that the discrete equations approach the continuous ones as the mesh is refined — and *stability* — the requirement that errors not grow without bound. These concepts, formalized later by Lax and others, are the foundation of numerical analysis (Part 4 §4.2). Richardson's method deserves a modern caveat: extrapolation amplifies roundoff error, so it is reliable only when the discretization error dominates and the solution is smooth — conditions that Part 6 §6.6 makes precise through the grid-convergence-index formalism ([D42-B125], [D42-B126]).

### 2.4.2 The CFL condition (1928)

**Richard Courant, Kurt Friedrichs, and Hans Lewy** published "Über die partiellen Differenzengleichungen der mathematischen Physik" in *Mathematische Annalen* 100 (1928), 32–74 — the paper that established the **CFL condition**: for an explicit finite-difference scheme to be stable, the numerical domain of dependence must contain the physical domain of dependence; for the wave equation, this means $c\Delta t/\Delta x \leq 1$, where $c$ is the wave speed (Level A; src: [D42-B14]).

The CFL condition is the most important stability constraint in computational physics — it appears in every explicit scheme for hyperbolic PDEs, from simple finite differences to modern discontinuous Galerkin methods. Its physical meaning is profound: *information cannot propagate faster in the discrete system than in the continuous one* — a numerical analogue of the relativistic speed limit. Violation produces instability, oscillations, and garbage results. The condition is a *necessary* condition for stability; sufficiency requires additional analysis (von Neumann stability, Part 4 §4.5).

### 2.4.3 The Courant–Friedrichs–Lewy legacy and the finite element method (1943)

The same Courant who co-authored the CFL paper made another foundational contribution in 1943: **"Variational Methods for the Solution of Problems of Equilibrium and Vibration"** with **David Hilbert** (actually Courant's student work with Hilbert's influence) introduced the **finite element method** — the idea of subdividing a continuous domain into finite elements and approximating the solution piecewise. The method was developed further by **Raymond Clough** (1950s–60s) and **Olgierd Zienkiewicz** (1960s–present) into the dominant method for structural and solid mechanics (Level A for the 1943 paper's existence; the FEM development timeline is Level B; src: [D42-B76], [D42-B77]).

The finite element method is the second great discretization paradigm after finite differences: where finite differences approximate derivatives on a grid, finite elements approximate the *solution* by piecewise polynomial functions and use the *weak form* of the equations — an integral formulation that requires less smoothness and handles complex geometries naturally. The weak form, introduced systematically by Galerkin in 1915 for solving differential equations approximately, became the mathematical foundation of FEM (Part 4 §4.9).

### 2.4.4 Southwell's relaxation methods (1930s–1950s)

**Richard Southwell**, a British applied mathematician, developed **relaxation methods** for solving elliptic partial differential equations — iterative procedures that solve the equation by relaxing local errors, like a physical system reaching equilibrium. Southwell's methods, developed at Oxford in the 1930s–50s, were the first practical iterative solvers for large systems — the ancestors of today's conjugate-gradient, multigrid, and domain-decomposition methods (Level B; src: [D42-B99], [D42-B101]).

Relaxation methods exploit the *locality* of the problem: instead of solving the global system directly, update each point based on its neighbors, iterate until convergence. The idea — solve a hard global problem by many easy local problems — is the ancestor of *domain decomposition*, *multigrid*, and *operator splitting* (Part 4 §4.14, Part 6 §6.3). Southwell's relaxation was originally a hand-calculation technique: physicists solved Laplace's equation on grids of graph paper, iterating by hand until the solution "relaxed" to equilibrium. When electronic computers arrived, the same algorithms ran at machine speed — the first demonstration that iterative methods, not direct methods, would dominate large-scale computation, a principle that still holds for sparse systems with millions of unknowns.

### 2.4.5 The von Neumann–Richtmyer scheme (1950)

**John von Neumann and Robert Richtmyer** published "A Method for the Numerical Calculation of Hydrodynamics" in *Journal of Applied Physics* 22 (1950), 159–165 — the first stable shock-capturing scheme for the Euler equations of gas dynamics (Level A; src: [D42-B13] discusses the lineage). The scheme introduced *artificial viscosity* — a numerical diffusion term that smears shocks over a few grid cells, preventing oscillations — and established the pattern of *conservation-law discretization* that underlies all modern finite-volume methods (Part 4 §4.6, Part 5 §5.1).

The von Neumann–Richtmyer scheme is historically significant not just for its physics but for its *context*: it was developed at Los Alamos for the hydrogen bomb, using the MANIAC computer — the first stored-program machine at Los Alamos — and it demonstrated that numerical simulation could solve problems of weapons physics that were intractable analytically. The method's artificial-viscosity approach was superseded by Godunov-type Riemann solvers in the 1970s–80s, but its *idea* — add controlled dissipation to capture discontinuities — remains central to modern shock-capturing schemes.

The Monte Carlo era also established the *statistical* character of computational physics: results come with error bars, not exact values; convergence is measured by confidence intervals, not bitwise agreement; and the method's universality means it can be applied to problems where no other method works. These properties — statistical output, natural parallelism, universality — would make Monte Carlo the bridge between the serial era of hand calculation and the parallel era of exascale computing.

## Interim synthesis: method, machine, and epistemology (end of Part 2 Part A)

By 1953, the four threads of this installment's history had converged. The *algorithms* — finite differences (Euler, Richardson), weak-form methods (Courant–Hilbert, Galerkin), iterative solvers (Southwell), shock-capturing (von Neumann–Richtmyer), and stochastic sampling (Metropolis–Ulam) — existed as mathematical objects. The *machines* — Z3, ENIAC, EDVAC, Manchester Baby, MANIAC — existed as hardware capable of executing them at speeds that made previously impossible problems tractable. And the *epistemology* — the understanding that a numerical result is an approximation with quantifiable error, not an exact answer — was emerging from Richardson's extrapolation theory, the CFL stability condition, and the statistical error bars of Monte Carlo.

The convergence was not yet complete: the theory of consistency, stability, and convergence would be formalized by Lax in the 1950s; the finite element method would be systematized by Clough and Zienkiewicz in the 1960s; the first practical verification methodology would wait until the 1990s (Oberkampf, Roache, ASME V&V 20); and the reproducibility infrastructure — containers, provenance, FAIR principles — would arrive in the 2010s. But the essential pattern was set: **physics would henceforth be done by machines, and the machines' outputs would be trusted only insofar as their errors were understood and controlled.** That pattern — compute, verify, validate, quantify uncertainty — is the subject of the remainder of this treatise.

---

*Installment 1 ends at §2.4. Installment 2 continues Part 2 (§2.5 Los Alamos computing culture — Metropolis, Fermi–Pasta–Ulam 1955, MANIAC — through §2.15 historical controversies) and completes Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          2 (historical development, through §2.4)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D42 reconnaissance; TOC/allocation; bibliography (~230 entries);
                       Part 1 complete (§§1.1–1.6); Part 2 §§2.1–2.4 + interim synthesis
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.5–2.15 (FPU 1955 through AI era + controversies);
                       Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 of 80,000 target (~9%)
SOURCES CONSULTED:     Metropolis–Ulam 1949; Metropolis et al. 1953; von Neumann EDVAC 1945;
                       CFL 1928; Godunov 1959; IEEE 754-2019; ASME V&V 20-2009;
                       Aspray 1990; Williams 1997; Ceruzzi 2003; Dongarra TOP500 series;
                       Numerical Recipes; Higham; Oberkampf & Roy
EQUATIONS DOCUMENTED:  finite-difference derivative approximation (2.1.2); CFL condition (2.4.2);
                       Metropolis acceptance probability (2.3.3, verbal); Richardson extrapolation (2.4.1, verbal)
IMPORTANT CONCEPTS ESTABLISHED: computational physics as methods discipline; discretization paradigm;
                       stored-program architecture; Monte Carlo method; detailed balance; truncation error;
                       consistency/stability/convergence; CFL condition; weak form; artificial viscosity;
                       human computer; floating-point arithmetic; verification/validation distinction
CROSS-REFERENCES CREATED: D03 (math physics), D04 (measurement), D07 (stat mech), D08/D49/D50 (turbulence/chaos),
                       D20 (QM/quantum chemistry), D24 (quantum computing), D26/D27 (DFT), D31–D35 (astrophysics),
                       D36 (plasma/PIC), D38/D39 (MD/QC), D41 (experimental), D43 (applied), D46/D47 (quantum gravity/string)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-02.md — Part 2 §2.5 (Los Alamos computing culture:
                       Metropolis, Fermi–Pasta–Ulam 1955, MANIAC) through §2.15 (historical controversies),
                       then Part 3 complete (Fundamental Concepts and Terminology, §§3.1–3.14).
```
