---
title: "PHYS-D42 COMPUTATIONAL PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "80,000 words | **Installments planned:** 12 | **Research cutoff:** 2026-11-24"
---
# PHYS-D42 COMPUTATIONAL PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 80,000 words | **Installments planned:** 12 | **Research cutoff:** 2026-11-24
**Justification for 80k (vs. standard 75k, BLUEPRINT §13):** D42 is the corpus's
methods backbone — it must cover numerical analysis, HPC systems programming,
V&V, ML-for-science, and scientific software ecosystems, each a book-scale
subject; +5k is the minimum viable coverage. P4, P5, P7, P10 receive elevated
allocations accordingly; P8 is reduced (a methods discipline has "computational
experiments," not wet-lab work — see BLUEPRINT §13 note for D03 precedent).

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D42-Inst-01.md | Front matter, metadata, Part 1 (scope/boundaries), Part 2 Part A (pre-1950 → Monte Carlo era) | 1, 2a | 6,953 actual |
| 02 | PHYS-D42-Inst-02.md | Part 2 Part B (1950s–2026: FPU, chaos, FEM, MD, DFT, HPC, exascale, AI) + Part 3 Concepts | 2b, 3 | 11,552 actual |
| 03 | PHYS-D42-Inst-03.md | Part 4 Sections 4.1–4.2: floating point, error analysis | 4a | 6,923 actual |
| 04 | PHYS-D42-Inst-04.md | Part 4 Sections 4.3–4.9: ODE methods (explicit/implicit/stiff/DAE/symplectic/geometric/exponential/SDC), finite differences, finite volumes, DG, spectral, FEM | 4b | 6,461 actual |
| 05 | PHYS-D42-Inst-05.md | Part 4 Sections 4.10–4.16: LBM, meshfree, Monte Carlo algorithms, particle methods, linear algebra/solvers, HPC algorithms, PDE time integration | 4c | 7,119 actual |
| 06 | PHYS-D42-Inst-06.md | Part 5: governing equations & discretization archive | 5 | 9,000 |
| 07 | PHYS-D42-Inst-07.md | Part 6: theoretical frameworks & models | 6 | ~7,250 |
| 08 | PHYS-D42-Inst-08.md | Part 7: physical phenomena & mechanisms (all §§7.1–7.12) | 7 | ~8,500 |
| 09 | PHYS-D42-Inst-09.md | Part 8 Experimental Foundations + Part 9 Applications | 8, 9 | 9,000 |
| 10 | PHYS-D42-Inst-10.md | Part 10 Part A: HPC systems, GPU programming, exascale, workflows | 10a | 5,000 |
| 11 | PHYS-D42-Inst-11.md | Part 10 Part B: ML/data-driven methods + scientific software ecosystems + reproducibility | 10b | 3,500 |
| 12 | PHYS-D42-Inst-12.md | Parts 11–13: comparative analysis, open problems, reference archive | 11, 12, 13 | 6,000 |
| 13 | PHYS-D42-Inst-13.md | Parts 14–15: critical synthesis + bibliography | 14, 15 | 3,250 |

*Note (2026-11-24 reconciliation): the original 12-installment plan assumed
Inst-03 would cover §§4.1–4.2 and Inst-04 §§4.3–4.15; actual drafting split
Part 4 differently (Inst-03 = §§4.1–4.2, Inst-04 = §§4.3–4.9, Inst-05 =
§§4.10–4.16). The Part-4 detailed tree was renumbered to the section-list
bullet numbering used by the installments; the tree's extra "time
integration for PDEs" content was retained as new §4.16. Total installments
is now 13.*

## Chapter architecture (15-part template instantiated)

**Part 1 — Introduction, Scope & Definition** (~3,500 w)
- 1.1 Formal definition; etymology ("computational" from Latin computare; "physics" from physikos)
- 1.2 Objects of study: algorithms, discretizations, software, hardware, data
- 1.3 Central questions; what computational physics can and cannot answer
- 1.4 Boundaries: methods vs. domain results; vs. mathematics, computer science, engineering
- 1.5 Neighboring fields map; why D42 is the corpus's methodological spine
- 1.6 Branches/subdisciplines overview; contemporary relevance (AI, exascale, digital twins)

**Part 2 — Historical Development** (~6,500 w)
- 2.1 Prehistory: hand computation, difference tables, Fourier's heat work, Babbage/Lovelace
- 2.2 Early machines: Zuse Z3, ENIAC 1945, von Neumann EDVAC 1945, Manchester Baby 1948
- 2.3 Monte Carlo era: Ulam's solitaire insight, Metropolis–Ulam 1949, Metropolis et al. 1953 Ising, RAND reports
- 2.4 Early numerical methods: Richardson extrapolation, CFL 1928, Courant FEM 1943, Southwell relaxation
- 2.5 Los Alamos computing culture: Metropolis, Fermi–Pasta–Ulam 1955, MANIAC
- 2.6 Lorenz 1963 chaos; emergence of nonlinear dynamics numerics
- 2.7 Finite element era: Clough 1960, Turner/Clough/Martin/Topp 1960, Zienkiewicz school
- 2.8 Particle methods: PIC (Birdsall/Marubash), SPH (Lucy/Gingold 1977), MD (Alder–Wainwright 1957, Rahman 1964)
- 2.9 DFT era: Hohenberg–Kohn 1964, Kohn–Sham 1965, Car–Parrinello 1985, plane-wave era
- 2.10 Quantum chemistry codes: Gaussian (Pople), Psi4, Q-Chem, ORCA; MCTDH (Worth/Meyer), FERMI
- 2.11 Lattice field theory: Wilson 1974, HMC, lattice QCD codes
- 2.12 HPC era: Cray-1 1976, XMP 1982, massively parallel 1990s, TOP500 1993, GPU CUDA 2007, exascale Frontier 2022/El Capitan 2024
- 2.13 Scientific software era: open-source movement, deal.II/FEniCS/MFEM/PETSc/Trilinos, NumFOCUS, FAIR principles
- 2.14 AI/ML era: neural nets for PDEs, PINNs 2019, operator learning 2021, ML potentials, foundation models, AI-for-science initiatives
- 2.15 Historical controversies: priority disputes (von Neumann architecture credit, FEM credit, SPH credit), abandoned methods, superseded hardware paradigms

**Part 3 — Fundamental Concepts & Terminology** (~8,000 w)
- 3.1 Discretization taxonomy: mesh-based vs. meshfree vs. particle; strong vs. weak form; conforming vs. nonconforming
- 3.2 Error taxonomy: truncation vs. roundoff vs. modeling vs. iteration error; absolute/relative/global/local
- 3.3 Stability taxonomy: von Neumann stability, Lax equivalence, CFL condition, zero-stability, A-stability, L-stability, absolute stability
- 3.4 Consistency, convergence, order of accuracy; Richardson extrapolation; GCI
- 3.5 Conservation properties: conservation form, flux form, telescoping sums, entropy stability, symplecticity
- 3.6 Parallel computing concepts: shared vs. distributed memory, SIMD/SIMT, latency vs. bandwidth, strong/weak scaling, Amdahl/Gustafson, communication volume/latency
- 3.7 Memory hierarchy concepts: registers, cache, shared memory, global memory, NUMA, memory bandwidth wall
- 3.8 Monte Carlo concepts: Markov chains, detailed balance, ergodicity, burn-in, autocorrelation, effective sample size
- 3.9 Uncertainty concepts: aleatoric vs. epistemic, forward propagation, inverse problems, Bayesian inference
- 3.10 Verification/validation terminology: code vs. solution verification, validation vs. calibration, blind benchmarking, ASME V&V 20 definitions
- 3.11 Software engineering concepts: version control, semantic versioning, reproducibility vs. replicability, containers, provenance
- 3.12 Data-driven concepts: surrogate models, operator learning, foundation models, active learning, symbolic regression
- 3.13 Terminology distinctions table: accuracy vs. precision; convergence vs. consistency; stability vs. conservation; verification vs. validation; scalability vs. speedup
- 3.14 Common misconceptions catalog (~20 items)

**Part 4 — Mathematical Foundations** (~10,500 w)
- 4.1 Floating-point arithmetic: IEEE 754 binary32/binary64, rounding modes, subnormals, NaN/Inf, machine epsilon, unit roundoff
- 4.2 Error analysis: forward error vs. backward error, condition number, componentwise vs. normwise, worst-case vs. statistical error growth
- 4.3 ODE methods: explicit/implicit, Runge–Kutta families, multistep (Adams, BDF), predictor-corrector, stiff solvers (Radau, SDIRK, BDF), DAE methods
- 4.4 ODE advanced: symplectic integrators (leapfrog, Verlet, Yoshida), geometric integration, exponential integrators, spectral deferred corrections
- 4.5 PDE finite differences: stencils, consistency analysis, von Neumann stability, Lax equivalence, dispersion/dissipation relations, compact schemes, Essentially Non-Oscillatory (ENO) differences
- 4.6 PDE finite volumes: Godunov scheme, Riemann solvers (Roe, HLL, HLLC, HLLE, exact), flux limiters, MUSCL, WENO reconstruction, finite volume WENO
- 4.7 Discontinuous Galerkin: weak formulation, Riemann fluxes, time stepping (RKDG, LDG), hp-adaptivity, entropy stable DG
- 4.8 Spectral methods: Chebyshev collocation, Fourier spectral, dealiasing (2/3 rule, phase-shift), spectral elements (Nek5000 lineage), p- vs. h-refinement
- 4.9 Finite element methods: weak form, Galerkin/collocation, isoparametric elements, mixed/hybrid methods, discontinuous Galerkin (cross-ref 4.7), isogeometric analysis, mortar methods
- 4.10 Lattice Boltzmann method: BGK collision, streaming, boundary conditions, asymptotic analysis, entropic LBM
- 4.11 Meshfree methods: radial basis functions (RBF-FD, RBF-PU), moving least squares (MLS), element-free Galerkin, peridynamics
- 4.12 Monte Carlo methods: Metropolis–Hastings, Gibbs sampling, Hamiltonian Monte Carlo, Wang–Landau, transition path sampling, sequential Monte Carlo, multilevel MC
- 4.13 Particle methods: PIC (electrostatic, electromagnetic, Vlasov), SPH (density summation, kernel choice, tensile instability), P3M/PME (Ewald summation), tree codes (Barnes–Hut), fast multipole method (FMM)
- 4.14 Linear algebra: sparse direct (UMFPACK, MUMPS, SuperLU), iterative (CG, GMRES, BiCGStab, MINRES), preconditioning (ILU, algebraic multigrid, domain decomposition), eigenvalue solvers (Lanczos, Arnoldi, LOBPCG), SLEPc
- 4.15 HPC algorithms: parallel decomposition (1D/2D/3D domain decomposition), load balancing, communication patterns (halo exchange, allreduce, allgather), MPI/OpenMP hybrid, GPU kernel design, memory coalescing, occupancy, roofline model, I/O strategies (HDF5, ADIOS, parallel NetCDF), checkpoint/restart
- 4.16 Time integration for PDEs: explicit vs. implicit time stepping, Runge–Kutta discontinuous Galerkin (RKDG), local time stepping, IMEX schemes for stiff problems, exponential time differencing

**Part 5 — Fundamental Laws, Principles & Equations** (~9,000 w)
- 5.1 Conservation-law form: ∂u/∂t + ∇·F(u) = S(u); finite volume semi-discretization
- 5.2 Discrete operators catalog: difference operators, discrete gradients/divergence/curl, mimetic finite differences
- 5.3 Weak formulations: Galerkin, Petrov–Galerkin, least-squares, mixed formulations
- 5.4 Time integration catalog: all major schemes with stability regions and order tables
- 5.5 Riemann problem solutions: exact solver, approximate solvers (Roe, HLLC, HLLE, HLL, Rusanov), wave-speed estimates
- 5.6 Turbulence closure equations: RANS (Boussinesq, k-ε, k-ω), LES (Smagorinsky, dynamic models), DNS requirements
- 5.7 Combustion models: detailed chemistry, skeletal mechanisms, flamelet/progress variable, PDF methods
- 5.8 Multiphase models: VOF, level-set, mixture, Eulerian–Eulerian, Eulerian–Lagrangian
- 5.9 Monte Carlo estimators: Metropolis acceptance probability, detailed balance condition, partition function estimation, free energy perturbation
- 5.10 Molecular dynamics equations: Newton's equations, thermostat/barostat (Nosé–Hoover, Langevin, Parrinello–Rahman), constraint algorithms (SHAKE, LINCS, RATTLE)
- 5.11 Quantum chemistry equations: Kohn–Sham equations, Hartree–Fock, coupled cluster, Møller–Plesset, basis set expansions
- 5.12 Lattice field theory equations: Wilson action, plaquette, HMC Hamiltonian, Hybrid Monte Carlo acceptance
- 5.13 Transport equations: neutron transport (Boltzmann), photon/electron transport, radiation hydrodynamics coupling
- 5.14 Climate/ESM equations: primitive equations, energy balance, tracer transport, coupling interfaces
- 5.15 Equation catalog table with symbols/units/validity/discretization notes

**Part 6 — Theoretical Frameworks & Models** (~7,250 w)
- 6.1 Discretization paradigms: strong form vs. weak form vs. variational vs. probabilistic
- 6.2 Model hierarchy: continuum → discrete → particle → field; when each fails
- 6.3 Multiscale modeling: coupling strategies (domain decomposition, heterogeneous multiscale, equation-free)
- 6.4 Operator splitting: Strang splitting, fractional step methods, IMEX schemes
- 6.5 Adaptive methods: h-refinement, p-refinement, hp-adaptivity, r-adaptivity, goal-oriented adaptation
- 6.6 Verification theory: what it means to verify a code; order-of-accuracy theory; Richardson theory
- 6.7 Validation theory: validation metrics, validation domains, predictive capability maturity
- 6.8 Uncertainty frameworks: forward UQ (Monte Carlo, polynomial chaos, stochastic collocation), inverse UQ (Bayesian inference, ensemble Kalman filter, MCMC)
- 6.9 Surrogate modeling frameworks: Gaussian processes, polynomial chaos, reduced-order models (POD, DMD, autoencoders)
- 6.10 Reproducibility frameworks: FAIR principles, provenance models (W3C PROV, RO-Crate), containerization as epistemic practice
- 6.11 Performance models: roofline, communication models (LogP, LogGP), workload characterization
- 6.12 Open-source sustainability models: governance, funding, community, archival

**Part 7 — Physical Phenomena & Mechanisms** (~8,500 w)
- 7.1 Floating-point phenomena: catastrophic cancellation, denormal flushing, FMA contraction, non-associativity on GPUs
- 7.2 Discretization error phenomena: dispersion (wrong wave speed), dissipation (amplitude decay), numerical diffusion/dispersion, phase error accumulation
- 7.3 Stability phenomena: CFL violation, von Neumann instability, nonlinear instability (aliasing-driven), stiffness-induced failure, positivity preservation failure
- 7.4 Conservation phenomena: conservation-law violation, entropy generation, momentum drift, angular momentum drift, energy drift in symplectic vs. non-symplectic integrators
- 7.5 Shock and discontinuity phenomena: Gibbs phenomenon, oscillations near shocks, shock capturing vs. fitting, entropy-satisfying schemes
- 7.6 Turbulence phenomena: numerical dissipation vs. subgrid dissipation, implicit LES, DNS resolution requirements, wall modeling
- 7.7 Chaos phenomena: sensitive dependence amplification by discretization, shadowing lemma, spurious chaos, Lyapunov exponent computation, finite-precision chaos
- 7.8 Stiffness phenomena: fast modes forcing small timesteps, implicit method order reduction, DAEs and index reduction
- 7.9 Multiscale phenomena: unresolved scale effects, closure problem, scale separation assumptions, homogenization
- 7.10 Parallel phenomena: communication bottlenecks, load imbalance, false sharing, NUMA effects, GPU occupancy limits, I/O contention
- 7.11 Monte Carlo phenomena: autocorrelation, burn-in bias, rare-event sampling, critical slowing down, sign problem
- 7.12 ML artifacts: spectral bias, aliasing in learned operators, extrapolation failure, adversarial examples in scientific ML

**Part 8 — Experimental Foundations & Measurement** (~4,500 w)
- 8.1 Computational experiments taxonomy: verification benchmarks, validation experiments, performance benchmarks, reproducibility studies
- 8.2 Verification benchmarks: manufactured solutions (MMS), order-of-accuracy tests, conservation tests, symmetry tests
- 8.3 Validation benchmarks: Taylor–Green vortex, lid-driven cavity, channel flow, flat plate boundary layer, shock tubes (Sod, Lax, Shu–Osher), Kelvin–Helmholtz, Rayleigh–Taylor, decaying turbulence
- 8.4 Domain-specific benchmark suites: CFD (ERCOFTAC), nuclear (ICSBEP, NNDC), quantum chemistry (GMTKN55, S66, S22), lattice QCD (FLAG), molecular dynamics (LJ benchmarks), astrophysics (Santa Barbara cluster, AGORA)
- 8.5 Hardware benchmarks: LINPACK/HPL, HPCG, Graph500, MLPerf, application benchmarks
- 8.6 Validation experiments: wind tunnel databases (AGARD, ERCOFTAC), hot-wire/PIV measurements, shock-tube data, criticality experiments, protein folding (CASP), materials testing
- 8.7 Blind benchmarking: methodology, historical cases, pitfalls
- 8.8 Measurement uncertainty in computation: floating-point error measurement, timing uncertainty, power/energy metrology, I/O bandwidth measurement
- 8.9 Reproducibility experiments: bitwise vs. statistical reproducibility, container replication studies, workflow provenance audits

**Part 9 — Applications & Technological Implementations** (~4,500 w)
- 9.1 CFD applications: aerodynamics, turbomachinery, combustion, HVAC, marine hydrodynamics, weather prediction
- 9.2 Solid mechanics applications: crashworthiness, metal forming, fatigue, fracture, additive manufacturing
- 9.3 Molecular dynamics applications: drug discovery, materials design, protein folding, electrolyte design
- 9.4 Quantum chemistry applications: catalysis, battery materials, atmospheric chemistry, drug design
- 9.5 Lattice QCD applications: hadron spectrum, nucleon structure, QCD phase diagram, Standard Model tests
- 9.6 Particle physics applications: event generators, detector simulation (GEANT4), collider data analysis
- 9.7 Nuclear engineering applications: reactor design, criticality safety, waste management, medical physics
- 9.8 Astrophysics applications: galaxy formation, star formation, black hole mergers, gravitational wave source modeling
- 9.9 Climate applications: GCMs, ESMs, regional downscaling, extreme event attribution
- 9.10 Biophysics applications: protein dynamics, membrane simulations, drug binding, coarse-grained models
- 9.11 Materials applications: phase field, CALPHAD, cluster expansion, ICME frameworks
- 9.12 Emerging applications: digital twins, exascale workflows, AI-accelerated simulation, quantum-classical hybrid computing

**Part 10 — Advanced & Specialized Topics** (~8,500 w)
- 10.1 HPC hardware architectures: SIMD/SIMT, manycore CPUs, GPUs, TPUs, FPGAs, neuromorphic, quantum-inspired
- 10.2 GPU programming: CUDA cores/wavefronts, memory hierarchy (registers/shared/global), kernel optimization, occupancy, warp divergence, CUDA graphs
- 10.3 Parallel programming models: MPI, OpenMP, OpenACC, Kokkos, RAJA, SYCL, HIP, UPC++, MPI+X
- 10.4 Performance engineering: roofline analysis, communication-avoiding algorithms, cache blocking, vectorization, autotuning (ATLAS, FFTW wisdom, empirical optimization)
- 10.5 Memory and I/O: NUMA, huge pages, memory-mapped I/O, burst buffers, parallel file systems (Lustre, GPFS, WEKA, BeeGFS), object storage, data-centric computing
- 10.6 Scheduling and workflows: batch schedulers (Slurm, PBS, LSF), workflow engines (Nextflow, Snakemake, Parsl, Airflow, Pegasus), DAG scheduling, dataflow programming
- 10.7 Containers and HPC: Docker, Singularity/Apptainer, Charliecloud, Podman, HPC container runtimes, MPI-aware containers
- 10.8 Performance portability: Kokkos, RAJA, SYCL, OpenMP target offload, backend abstraction layers, portability metrics (performance efficiency across architectures)
- 10.9 Profiling and debugging: NVIDIA Nsight, AMD ROCm Profiler, Intel VTune, Score-P/Scalasca, TAU, Allinea/Arm MAP, debuggers (TotalView, DDT), correctness tools (Verifier, CUDA-MEMCHECK)
- 10.10 Exascale challenges: power wall, memory wall, fault tolerance, resilience, in-situ analysis, data deluge, heterogeneous programming, extreme heterogeneity
- 10.11 Scientific software ecosystems: Python scientific stack (NumPy, SciPy, pandas, xarray), compiled languages (C, C++, Fortran, Rust, Julia), performance libraries (BLAS, LAPACK, MKL, OpenBLAS, FFTW, cuBLAS, cuFFT), meshing (Gmsh, TetGen, Netgen), visualization (ParaView, VisIt, VTK, yt, Visit), build systems (CMake, meson, ninja, autotools), package managers (Spack, conda, pip, EasyBuild)
- 10.12 Scientific software governance: NumFOCUS, NumPy/SciPy governance, project sustainability, funding models, academic credit (citation.cff, JOSS, Software Heritage)
- 10.13 Data-driven methods: surrogate modeling (Gaussian processes, kriging, RBF interpolation, polynomial chaos), neural networks for PDEs (MLP, CNN, RNN, transformers, DeepONet, FNO, PINNs), graph neural networks for molecules/materials, active learning (uncertainty sampling, Bayesian optimization), symbolic regression (PySR, SISSO), uncertainty quantification via surrogates, physics-informed ML (constraint embedding, feature engineering), ML interatomic potentials (Behler–Parrinello, ACE, MACE, NequIP, M3GNet, CHGNet), foundation models for science (GNoME, AlphaFold-class)
- 10.14 Reproducibility infrastructure: research objects (RO-Crate), workflow provenance (W3C PROV), FAIR principles (Findable, Accessible, Interoperable, Reusable), DOI for software (Zenodo), CITATION.cff, archival (Software Heritage), notebooks (Jupyter, Binder, Google Colab), literate programming (Knuth), reproducible pipelines (Snakemake, Nextflow, CWL, WDL), cloud computing (AWS, GCP, Azure, NERSC, ACCESS), research data management (DMPs), open hardware (CERN Open Hardware)
- 10.15 Quantum computing integration: quantum-accelerated classical algorithms, quantum simulation of physical systems, hybrid quantum-classical workflows, current limitations and timelines

**Part 11 — Comparative Analysis** (~1,500 w)
- 11.1 D42 vs. D03 (mathematical physics): methods vs. theory
- 11.2 D42 vs. D04 (measurement): computational vs. experimental uncertainty
- 11.3 D42 vs. D41 (experimental physics): computational vs. experimental methods
- 11.4 D42 vs. D08/D09/D20/etc. (domain treatises): methods vs. domain results
- 11.5 D42 vs. computer science: physics-specific numerical methods vs. general CS
- 11.6 D42 vs. engineering simulation: physics rigor vs. engineering pragmatism

**Part 12 — Open Problems & Research Frontiers** (~1,500 w)
- 12.1 Exascale fault tolerance and resilience
- 12.2 Data-centric computing and in-situ analysis
- 12.3 AI/ML for scientific discovery: trust, interpretability, extrapolation
- 12.4 Quantum computing for physics: realistic timelines and use cases
- 12.5 Digital twins and real-time simulation
- 12.6 Reproducibility crisis in computational science
- 12.7 Sustainable scientific software funding
- 12.8 Verification of ML-based models
- 12.9 Multiscale coupling across scales
- 12.10 Exascale data deluge and I/O bottleneck

**Part 13 — Reference & Technical Archive** (~3,000 w)
- 13.1 Glossary (~300 terms)
- 13.2 Equation index
- 13.3 Symbol index
- 13.4 Constants and units tables (IEEE 754 parameters, precision limits)
- 13.5 SI unit conversions for computational quantities
- 13.6 Historical timeline (1945–2026)
- 13.7 Scientist/institution table
- 13.8 Landmark publications table
- 13.9 Benchmark problem catalog
- 13.10 Software package catalog (major codes by domain)
- 13.11 Hardware generations table (ENIAC → Frontier)
- 13.12 Recommended textbooks (annotated)

**Part 14 — Critical Synthesis** (~1,250 w)
- 14.1 Intellectual achievements of computational physics
- 14.2 Most powerful methods and their domains of validity
- 14.3 Strongest verified results (benchmarks, validation successes)
- 14.4 Conceptual limitations (discretization error, modeling error, V&V gaps)
- 14.5 Mathematical limitations (stability, convergence, conditioning)
- 14.6 Unresolved questions and future directions
- 14.7 Relationship with other sciences (mathematics, CS, engineering, domain physics)

**Part 15 — Bibliography** (~2,000 w)
- 15.1 Annotated bibliography with tiers (primary, textbooks, reviews, software documentation, standards)
- 15.2 DOI/ISBN stability audit
- 15.3 Historical source archive
- 15.4 Software citation practices

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 3,500 |
| 2 | 6,500 |
| 3 | 8,000 |
| 4 | 10,500 |
| 5 | 9,000 |
| 6 | 7,250 |
| 7 | 8,500 |
| 8 | 4,500 |
| 9 | 4,500 |
| 10 | 8,500 |
| 11 | 1,500 |
| 12 | 1,500 |
| 13 | 3,000 |
| 14 | 1,250 |
| 15 | 2,000 |
| **Total** | **80,000** |

## Hierarchical topic tree (≥3 levels, ~300 leaves)

```
PHYS-D42 Computational Physics
├── PART 1 — Introduction, Scope & Definition (3,500 w)
│   ├── 1.1 Formal definition
│   │   ├── 1.1.1 Etymology and disciplinary identity
│   │   ├── 1.1.2 Computational physics as methodological science
│   │   └── 1.1.3 Distinction from applied mathematics and CS
│   ├── 1.2 Objects of study
│   │   ├── 1.2.1 Algorithms and discretizations
│   │   ├── 1.2.2 Software and software engineering
│   │   ├── 1.2.3 Hardware and HPC infrastructure
│   │   └── 1.2.4 Data and reproducibility artifacts
│   ├── 1.3 Central questions
│   │   ├── 1.3.1 How to trust a simulation?
│   │   ├── 1.3.2 When is a model adequate?
│   │   └── 1.3.3 What can computation reveal that experiment cannot?
│   ├── 1.4 Boundaries
│   │   ├── 1.4.1 Methods vs. domain results (cross-ref table)
│   │   ├── 1.4.2 vs. D03 mathematical physics
│   │   ├── 1.4.3 vs. D41 experimental physics
│   │   └── 1.4.4 vs. D43 applied physics
│   ├── 1.5 Neighboring fields map
│   │   ├── 1.5.1 Physics domains that consume D42 methods
│   │   └── 1.5.2 Computer science domains that inform D42
│   ├── 1.6 Branches and subdisciplines
│   │   ├── 1.6.1 Numerical analysis
│   │   ├── 1.6.2 HPC and parallel computing
│   │   ├── 1.6.3 V&V and UQ
│   │   ├── 1.6.4 Scientific software engineering
│   │   ├── 1.6.5 Data-driven and ML methods
│   │   └── 1.6.6 Reproducibility infrastructure
│   └── 1.7 Contemporary relevance
│       ├── 1.7.1 Exascale computing
│       ├── 1.7.2 AI for science
│       └── 1.7.3 Open science and FAIR
├── PART 2 — Historical Development (6,500 w)
│   ├── 2.1 Prehistory
│   │   ├── 2.1.1 Hand computation and tables (logarithms, Babbage)
│   │   ├── 2.1.2 Difference methods and Fourier's heat analysis
│   │   └── 2.1.3 Mechanical calculators and analog computers
│   ├── 2.2 Early machines
│   │   ├── 2.2.1 Zuse Z3 (1941)
│   │   ├── 2.2.2 ENIAC (1945)
│   │   ├── 2.2.3 von Neumann EDVAC report (1945)
│   │   └── 2.2.4 Manchester Baby and early stored-program machines
│   ├── 2.3 Monte Carlo era
│   │   ├── 2.3.1 Ulam's solitaire insight (1946)
│   │   ├── 2.3.2 Metropolis–Ulam 1949 paper
│   │   ├── 2.3.3 Metropolis et al. 1953 Ising model
│   │   └── 2.3.4 RAND Corporation reports and early MC applications
│   ├── 2.4 Early numerical methods
│   │   ├── 2.4.1 Richardson extrapolation (1911)
│   │   ├── 2.4.2 CFL condition (1928)
│   │   ├── 2.4.3 Courant FEM (1943)
│   │   └── 2.4.4 Southwell relaxation and early iterative methods
│   ├── 2.5 Los Alamos computing culture
│   │   ├── 2.5.1 MANIAC and early parallel thinking
│   │   ├── 2.5.2 Metropolis's group and Monte Carlo expansion
│   │   └── 2.5.3 Fermi–Pasta–Ulam 1955 paradox
│   ├── 2.6 Chaos emergence
│   │   ├── 2.6.1 Lorenz 1963 and sensitive dependence
│   │   ├── 2.6.2 Early numerical chaos studies
│   │   └── 2.6.3 Shadowing and finite-precision chaos
│   ├── 2.7 Finite element era
│   │   ├── 2.7.1 Clough 1960 and direct stiffness
│   │   ├── 2.7.2 Turner/Clough/Martin/Topp 1960
│   │   ├── 2.7.3 Zienkiewicz school and industrial adoption
│   │   └── 2.7.4 Isogeometric analysis (2005)
│   ├── 2.8 Particle methods
│   │   ├── 2.8.1 PIC: Birdsall and Marubash (early 1960s)
│   │   ├── 2.8.2 SPH: Lucy/Gingold 1977
│   │   ├── 2.8.3 MD: Alder–Wainwright 1957, Rahman 1964
│   │   └── 2.8.4 Tree codes and FMM (1980s–90s)
│   ├── 2.9 DFT era
│   │   ├── 2.9.1 Hohenberg–Kohn 1964
│   │   ├── 2.9.2 Kohn–Sham 1965
│   │   ├── 2.9.3 Plane-wave pseudopotential era (Payne, Ihm, Allan)
│   │   └── 2.9.4 Car–Parrinello 1985 ab initio MD
│   ├── 2.10 Quantum chemistry codes
│   │   ├── 2.10.1 Gaussian (Pople, 1970s)
│   │   ├── 2.10.2 Psi4, Q-Chem, ORCA, NWChem
│   │   ├── 2.10.3 MCTDH (Worth/Meyer, 1990s)
│   │   └── 2.10.4 FERMI and other specialized codes
│   ├── 2.11 Lattice field theory
│   │   ├── 2.11.1 Wilson 1974 lattice gauge theory
│   │   ├── 2.11.2 Hybrid Monte Carlo and its adoption
│   │   └── 2.11.3 Lattice QCD codes and exascale projects
│   ├── 2.12 HPC era
│   │   ├── 2.12.1 Cray-1 (1976), XMP (1982)
│   │   ├── 2.12.2 Massively parallel era (1990s)
│   │   ├── 2.12.3 TOP500 (1993) and Dongarra's role
│   │   ├── 2.12.4 GPU era: CUDA 2007
│   │   └── 2.12.5 Exascale: Frontier 2022, El Capitan 2024
│   ├── 2.13 Scientific software era
│   │   ├── 2.13.1 Open-source movement (1980s–90s)
│   │   ├── 2.13.2 Major frameworks: deal.II, FEniCS, MFEM, PETSc, Trilinos
│   │   ├── 2.13.3 NumFOCUS and governance
│   │   └── 2.13.4 FAIR principles and open science
│   ├── 2.14 AI/ML era
│   │   ├── 2.14.1 Neural networks for PDEs (1980s–2010s)
│   │   ├── 2.14.2 PINNs (Raissi 2019)
│   │   ├── 2.14.3 Operator learning: DeepONet, FNO (2021)
│   │   ├── 2.14.4 ML potentials and foundation models
│   │   └── 2.14.5 AI for Science initiatives (DOE, NSF, EU)
│   └── 2.15 Historical controversies
│       ├── 2.15.1 Priority disputes (von Neumann architecture, FEM, SPH)
│       ├── 2.15.2 Abandoned methods and superseded paradigms
│       └── 2.15.3 Myths and misconceptions in computing history
├── PART 3 — Fundamental Concepts & Terminology (8,000 w)
│   ├── 3.1 Discretization taxonomy
│   │   ├── 3.1.1 Mesh-based vs. meshfree vs. particle
│   │   ├── 3.1.2 Strong form vs. weak form vs. variational
│   │   ├── 3.1.3 Conforming vs. nonconforming
│   │   └── 3.1.4 h-, p-, hp-, r-refinement
│   ├── 3.2 Error taxonomy
│   │   ├── 3.2.1 Truncation error
│   │   ├── 3.2.2 Roundoff error
│   │   ├── 3.2.3 Modeling error
│   │   ├── 3.2.4 Iteration error
│   │   └── 3.2.5 Total error budget
│   ├── 3.3 Stability taxonomy
│   │   ├── 3.3.1 von Neumann stability
│   │   ├── 3.3.2 Lax equivalence theorem
│   │   ├── 3.3.3 CFL condition
│   │   ├── 3.3.4 Zero-, A-, L-stability
│   │   └── 3.3.5 Nonlinear stability (entropy, TVD)
│   ├── 3.4 Consistency and convergence
│   │   ├── 3.4.1 Consistency definition
│   │   ├── 3.4.2 Convergence definition
│   │   ├── 3.4.3 Order of accuracy
│   │   ├── 3.4.4 Richardson extrapolation
│   │   └── 3.4.5 Grid convergence index
│   ├── 3.5 Conservation properties
│   │   ├── 3.5.1 Conservation form and flux form
│   │   ├── 3.5.2 Telescoping sums and discrete conservation
│   │   ├── 3.5.3 Entropy stability
│   │   ├── 3.5.4 Symplecticity and geometric integration
│   │   └── 3.5.5 Momentum/energy/angular momentum conservation
│   ├── 3.6 Parallel computing concepts
│   │   ├── 3.6.1 Shared vs. distributed memory
│   │   ├── 3.6.2 SIMD/SIMT vectorization
│   │   ├── 3.6.3 Latency vs. bandwidth
│   │   ├── 3.6.4 Strong vs. weak scaling
│   │   ├── 3.6.5 Amdahl and Gustafson laws
│   │   └── 3.6.6 Communication volume and latency
│   ├── 3.7 Memory hierarchy
│   │   ├── 3.7.1 Registers, cache, shared memory, global memory
│   │   ├── 3.7.2 NUMA effects
│   │   ├── 3.7.3 Memory bandwidth wall
│   │   └── 3.7.4 Cache blocking and data locality
│   ├── 3.8 Monte Carlo concepts
│   │   ├── 3.8.1 Markov chains and detailed balance
│   │   ├── 3.8.2 Ergodicity and burn-in
│   │   ├── 3.8.3 Autocorrelation and effective sample size
│   │   ├── 3.8.4 Importance sampling and variance reduction
│   │   └── 3.8.5 Rare-event sampling
│   ├── 3.9 Uncertainty concepts
│   │   ├── 3.9.1 Aleatoric vs. epistemic uncertainty
│   │   ├── 3.9.2 Forward propagation (Monte Carlo, polynomial chaos)
│   │   ├── 3.9.3 Inverse problems and Bayesian inference
│   │   └── 3.9.4 Model-form uncertainty
│   ├── 3.10 V&V terminology
│   │   ├── 3.10.1 Code verification vs. solution verification
│   │   ├── 3.10.2 Validation vs. calibration
│   │   ├── 3.10.3 Blind benchmarking
│   │   └── 3.10.4 ASME V&V 20 definitions
│   ├── 3.11 Software engineering concepts
│   │   ├── 3.11.1 Version control (Git) and branching
│   │   ├── 3.11.2 Semantic versioning
│   │   ├── 3.11.3 Reproducibility vs. replicability
│   │   ├── 3.11.4 Containers (Docker, Singularity, Apptainer)
│   │   └── 3.11.5 Provenance and lineage
│   ├── 3.12 Data-driven concepts
│   │   ├── 3.12.1 Surrogate models
│   │   ├── 3.12.2 Operator learning
│   │   ├── 3.12.3 Foundation models
│   │   ├── 3.12.4 Active learning and Bayesian optimization
│   │   └── 3.12.5 Symbolic regression
│   ├── 3.13 Terminology distinctions
│   │   ├── 3.13.1 Accuracy vs. precision
│   │   ├── 3.13.2 Convergence vs. consistency
│   │   ├── 3.13.3 Stability vs. conservation
│   │   ├── 3.13.4 Verification vs. validation
│   │   ├── 3.13.5 Scalability vs. speedup
│   │   └── 3.13.6 Reproducibility vs. replicability
│   └── 3.14 Common misconceptions
│       ├── 3.14.1 "Finer mesh always better" (ignores conditioning, cost)
│       ├── 3.14.2 "Stable scheme is accurate scheme"
│       ├── 3.14.3 "Monte Carlo has no error"
│       ├── 3.14.4 "GPU is always faster"
│       ├── 3.14.5 "More cores always help"
│       ├── 3.14.6 "Validation equals correctness"
│       ├── 3.14.7 "The code is the documentation"
│       ├── 3.14.8 "Floating point is exact"
│       ├── 3.14.9 "Implicit is always better"
│       ├── 3.14.10 "Spectral methods are magic"
│       └── 3.14.11 "AI will replace physics"
├── PART 4 — Mathematical Foundations (10,500 w)
│   ├── 4.1 Floating-point arithmetic
│   │   ├── 4.1.1 IEEE 754 standard (binary32, binary64)
│   │   ├── 4.1.2 Rounding modes and guard digits
│   │   ├── 4.1.3 Subnormals, NaN, Inf
│   │   ├── 4.1.4 Machine epsilon and unit roundoff
│   │   └── 4.1.5 FMA contraction and non-associativity
│   ├── 4.2 Error analysis
│   │   ├── 4.2.1 Forward error vs. backward error
│   │   ├── 4.2.2 Condition number
│   │   ├── 4.2.3 Componentwise vs. normwise error
│   │   ├── 4.2.4 Worst-case vs. statistical error growth
│   │   └── 4.2.5 Error propagation through algorithms
│   ├── 4.3 ODE methods
│   │   ├── 4.3.1 Explicit methods: Euler, RK2, RK4, RKF45
│   │   ├── 4.3.2 Implicit methods: backward Euler, trapezoidal, SDIRK
│   │   ├── 4.3.3 Multistep methods: Adams–Bashforth, Adams–Moulton, BDF
│   │   ├── 4.3.4 Stiff solvers: Radau, SDIRK, BDF, Rosenbrock
│   │   ├── 4.3.5 DAE methods: index reduction, mass matrix
│   │   └── 4.3.6 Adaptive timestepping and error control
│   ├── 4.4 ODE advanced methods
│   │   ├── 4.4.1 Symplectic integrators: leapfrog, Verlet, Yoshida
│   │   ├── 4.4.2 Geometric integration and structure preservation
│   │   ├── 4.4.3 Exponential integrators and ETD schemes
│   │   └── 4.4.4 Spectral deferred corrections
│   ├── 4.5 PDE finite differences
│   │   ├── 4.5.1 Stencil notation and consistency analysis
│   │   ├── 4.5.2 von Neumann stability analysis
│   │   ├── 4.5.3 Lax equivalence theorem
│   │   ├── 4.5.4 Dispersion and dissipation relations
│   │   ├── 4.5.5 Compact finite differences (Lele 1992)
│   │   ├── 4.5.6 Essentially Non-Oscillatory (ENO) differences
│   │   ├── 4.5.7 Weighted ENO (WENO) reconstruction for finite differences
│   │   └── 4.5.8 MIMETIC finite differences
│   ├── 4.6 PDE finite volumes
│   │   ├── 4.6.1 Godunov scheme (1959)
│   │   ├── 4.6.2 Exact Riemann solver
│   │   ├── 4.6.3 Approximate Riemann solvers: Roe, HLL, HLLC, HLLE, Rusanov
│   │   ├── 4.6.4 Flux limiters and TVD schemes
│   │   ├── 4.6.5 MUSCL reconstruction
│   │   ├── 4.6.6 WENO finite volume reconstruction
│   │   ├── 4.6.7 Entropy-stable schemes (Tadmor)
│   │   └── 4.6.8 Positivity-preserving schemes
│   ├── 4.7 Discontinuous Galerkin
│   │   ├── 4.7.1 DG weak formulation
│   │   ├── 4.7.2 Riemann numerical fluxes in DG
│   │   ├── 4.7.3 Time stepping: RKDG, LDG, IMEX-DG
│   │   ├── 4.7.4 hp-adaptivity and p-multigrid
│   │   ├── 4.7.5 Entropy-stable DG
│   │   └── 4.7.6 DG for elliptic and parabolic problems
│   ├── 4.8 Spectral methods
│   │   ├── 4.8.1 Chebyshev collocation
│   │   ├── 4.8.2 Fourier spectral methods
│   │   ├── 4.8.3 Dealiasing: 2/3 rule, phase-shift, padding
│   │   ├── 4.8.4 Spectral element method (Nek5000 lineage)
│   │   ├── 4.8.5 p- vs. h-refinement tradeoffs
│   │   └── 4.8.6 Spectral methods for turbulence and stability
│   ├── 4.9 Finite element methods
│   │   ├── 4.9.1 Weak formulation and Galerkin projection
│   │   ├── 4.9.2 Isoparametric elements
│   │   ├── 4.9.3 Mixed and hybrid methods
│   │   ├── 4.9.4 Discontinuous Galerkin (cross-ref 4.7)
│   │   ├── 4.9.5 Isogeometric analysis
│   │   ├── 4.9.6 Mortar methods and nonconforming meshes
│   │   └── 4.9.7 Adaptive FEM: a posteriori error estimates
│   ├── 4.10 Lattice Boltzmann method
│   │   ├── 4.10.1 BGK collision operator
│   │   ├── 4.10.2 Streaming and boundary conditions
│   │   ├── 4.10.3 Asymptotic analysis to Navier–Stokes
│   │   ├── 4.10.4 Entropic LBM
│   │   └── 4.10.5 LBM for multiphase and complex flows
│   ├── 4.11 Meshfree methods
│   │   ├── 4.11.1 Radial basis functions (RBF-FD, RBF-PU)
│   │   ├── 4.11.2 Moving least squares (MLS)
│   │   ├── 4.11.3 Element-free Galerkin
│   │   ├── 4.11.4 Peridynamics
│   │   └── 4.11.5 Meshfree vs. mesh-based tradeoffs
│   ├── 4.12 Monte Carlo methods
│   │   ├── 4.12.1 Metropolis–Hastings algorithm
│   │   ├── 4.12.2 Gibbs sampling
│   │   ├── 4.12.3 Hamiltonian Monte Carlo
│   │   ├── 4.12.4 Wang–Landau sampling
│   │   ├── 4.12.5 Transition path sampling
│   │   ├── 4.12.6 Sequential Monte Carlo and particle filters
│   │   └── 4.12.7 Multilevel and quasi-Monte Carlo
│   ├── 4.13 Particle methods
│   │   ├── 4.13.1 Particle-in-cell (PIC) for Vlasov–Poisson
│   │   ├── 4.13.2 PIC for Vlasov–Maxwell
│   │   ├── 4.13.3 Smoothed particle hydrodynamics (SPH)
│   │   ├── 4.13.3a SPH kernel choice and tensile instability
│   │   ├── 4.13.4 P3M and PME (Ewald summation)
│   │   ├── 4.13.5 Tree codes (Barnes–Hut)
│   │   └── 4.13.6 Fast multipole method (FMM)
│   ├── 4.14 Linear algebra and solvers
│   │   ├── 4.14.1 Sparse direct solvers (UMFPACK, MUMPS, SuperLU)
│   │   ├── 4.14.2 Iterative solvers (CG, GMRES, BiCGStab, MINRES)
│   │   ├── 4.14.3 Preconditioning (ILU, AMG, domain decomposition)
│   │   ├── 4.14.4 Eigenvalue solvers (Lanczos, Arnoldi, LOBPCG)
│   │   ├── 4.14.5 SLEPc and eigensolver libraries
│   │   └── 4.14.6 Randomized numerical linear algebra
│   ├── 4.15 HPC algorithms
│   │   ├── 4.15.1 Domain decomposition (1D, 2D, 3D)
│   │   ├── 4.15.2 Load balancing and work stealing
│   │   ├── 4.15.3 Communication patterns (halo exchange, collectives)
│   │   ├── 4.15.4 MPI/OpenMP hybrid programming
│   │   ├── 4.15.5 GPU kernel design and optimization
│   │   ├── 4.15.6 Memory coalescing and occupancy
│   │   ├── 4.15.7 Roofline model and performance bounds
│   │   ├── 4.15.8 I/O strategies (HDF5, ADIOS, parallel NetCDF)
│   │   └── 4.15.9 Checkpoint/restart and fault tolerance
│   └── 4.16 Time integration for PDEs
│       ├── 4.16.1 Explicit vs. implicit time stepping
│       ├── 4.16.2 Runge–Kutta discontinuous Galerkin (RKDG)
│       ├── 4.16.3 Local time stepping
│       ├── 4.16.4 IMEX schemes for stiff problems
│       └── 4.16.5 Exponential time differencing
├── PART 5 — Fundamental Laws, Principles & Equations (9,000 w)
│   ├── 5.1 Conservation-law form
│   │   ├── 5.1.1 ∂u/∂t + ∇·F(u) = S(u)
│   │   ├── 5.1.2 Finite volume semi-discretization
│   │   └── 5.1.3 Weak solutions and entropy conditions
│   ├── 5.2 Discrete operators
│   │   ├── 5.2.1 Difference operators catalog
│   │   ├── 5.2.2 Discrete gradient, divergence, curl
│   │   └── 5.2.3 Mimetic finite differences
│   ├── 5.3 Weak formulations
│   │   ├── 5.3.1 Galerkin formulation
│   │   ├── 5.3.2 Petrov–Galerkin formulation
│   │   ├── 5.3.3 Least-squares formulation
│   │   └── 5.3.4 Mixed formulations
│   ├── 5.4 Time integration catalog
│   │   ├── 5.4.1 All major schemes with stability regions
│   │   ├── 5.4.2 Order and stability tables
│   │   └── 5.4.3 Stiffness detection and solver selection
│   ├── 5.5 Riemann problem solutions
│   │   ├── 5.5.1 Exact Riemann solver
│   │   ├── 5.5.2 Roe solver derivation
│   │   ├── 5.5.3 HLLC solver derivation
│   │   ├── 5.5.4 HLLE solver derivation
│   │   └── 5.5.5 Wave-speed estimates (Davis, Einfeldt)
│   ├── 5.6 Turbulence closure equations
│   │   ├── 5.6.1 RANS: Boussinesq, k-ε, k-ω, SST
│   │   ├── 5.6.2 LES: Smagorinsky, dynamic models, wall models
│   │   └── 5.6.3 DNS resolution requirements
│   ├── 5.7 Combustion models
│   │   ├── 5.7.1 Detailed chemistry
│   │   ├── 5.7.2 Skeletal mechanisms
│   │   ├── 5.7.3 Flamelet/progress variable
│   │   └── 5.7.4 PDF methods
│   ├── 5.8 Multiphase models
│   │   ├── 5.8.1 Volume of fluid (VOF)
│   │   ├── 5.8.2 Level-set method
│   │   ├── 5.8.3 Mixture model
│   │   ├── 5.8.4 Eulerian–Eulerian
│   │   └── 5.8.5 Eulerian–Lagrangian
│   ├── 5.9 Monte Carlo estimators
│   │   ├── 5.9.1 Metropolis acceptance probability
│   │   ├── 5.9.2 Detailed balance condition
│   │   ├── 5.9.3 Partition function estimation
│   │   └── 5.9.4 Free energy perturbation
│   ├── 5.10 Molecular dynamics equations
│   │   ├── 5.10.1 Newton's equations of motion
│   │   ├── 5.10.2 Thermostats: Nosé–Hoover, Langevin, Berendsen
│   │   ├── 5.10.3 Barostats: Parrinello–Rahman
│   │   ├── 5.10.4 Constraint algorithms: SHAKE, LINCS, RATTLE
│   │   └── 5.10.5 Long-range electrostatics: Ewald, PME, P3M
│   ├── 5.11 Quantum chemistry equations
│   │   ├── 5.11.1 Kohn–Sham equations
│   │   ├── 5.11.2 Hartree–Fock equations
│   │   ├── 5.11.3 Coupled cluster equations
│   │   ├── 5.11.4 Møller–Plesset perturbation theory
│   │   └── 5.11.5 Basis set expansions
│   ├── 5.12 Lattice field theory equations
│   │   ├── 5.12.1 Wilson action and plaquette
│   │   ├── 5.12.2 Hybrid Monte Carlo Hamiltonian
│   │   ├── 5.12.3 Leapfrog integrator for HMC
│   │   └── 5.12.4 Fermion determinants and algorithms
│   ├── 5.13 Transport equations
│   │   ├── 5.13.1 Neutron transport (Boltzmann equation)
│   │   ├── 5.13.2 Photon/electron transport
│   │   ├── 5.13.3 Radiation hydrodynamics coupling
│   │   └── 5.13.4 Multi-group methods
│   ├── 5.14 Climate/ESM equations
│   │   ├── 5.14.1 Primitive equations
│   │   ├── 5.14.2 Energy balance equations
│   │   ├── 5.14.3 Tracer transport
│   │   └── 5.14.4 Coupling interfaces (atmosphere-ocean-sea ice-land)
│   └── 5.15 Equation catalog table
│       ├── 5.15.1 Symbols, units, validity
│       ├── 5.15.2 Discretization notes
│       └── 5.15.3 Cross-references to domain treatises
├── PART 6 — Theoretical Frameworks & Models (7,250 w)
│   ├── 6.1 Discretization paradigms
│   │   ├── 6.1.1 Strong form methods
│   │   ├── 6.1.2 Weak form methods
│   │   ├── 6.1.3 Variational methods
│   │   └── 6.1.4 Probabilistic methods
│   ├── 6.2 Model hierarchy
│   │   ├── 6.2.1 Continuum → discrete → particle → field
│   │   ├── 6.2.2 When each level fails
│   │   └── 6.2.3 Coarse-graining and homogenization
│   ├── 6.3 Multiscale modeling
│   │   ├── 6.3.1 Domain decomposition coupling
│   │   ├── 6.3.2 Heterogeneous multiscale method (HMM)
│   │   ├── 6.3.3 Equation-free modeling
│   │   └── 6.3.4 Concurrent vs. hierarchical coupling
│   ├── 6.4 Operator splitting
│   │   ├── 6.4.1 Strang splitting
│   │   ├── 6.4.2 Fractional step methods
│   │   └── 6.4.3 IMEX schemes
│   ├── 6.5 Adaptive methods
│   │   ├── 6.5.1 h-refinement
│   │   ├── 6.5.2 p-refinement
│   │   ├── 6.5.3 hp-adaptivity
│   │   ├── 6.5.4 r-adaptivity (moving meshes)
│   │   └── 6.5.5 Goal-oriented adaptation
│   ├── 6.6 Verification theory
│   │   ├── 6.6.1 What it means to verify a code
│   │   ├── 6.6.2 Order-of-accuracy theory
│   │   ├── 6.6.3 Richardson theory
│   │   └── 6.6.4 Verification metrics
│   ├── 6.7 Validation theory
│   │   ├── 6.7.1 Validation metrics and uncertainty
│   │   ├── 6.7.2 Validation domains
│   │   └── 6.7.3 Predictive capability maturity
│   ├── 6.8 Uncertainty frameworks
│   │   ├── 6.8.1 Forward UQ: Monte Carlo, polynomial chaos, stochastic collocation
│   │   ├── 6.8.2 Inverse UQ: Bayesian inference, EnKF, MCMC
│   │   └── 6.8.3 Model-form uncertainty
│   ├── 6.9 Surrogate modeling frameworks
│   │   ├── 6.9.1 Gaussian processes and kriging
│   │   ├── 6.9.2 Polynomial chaos expansion
│   │   ├── 6.9.3 Reduced-order models: POD, DMD, autoencoders
│   │   └── 6.9.4 Multi-fidelity and co-kriging
│   ├── 6.10 Reproducibility frameworks
│   │   ├── 6.10.1 FAIR principles
│   │   ├── 6.10.2 Provenance models (W3C PROV, RO-Crate)
│   │   └── 6.10.3 Containerization as epistemic practice
│   ├── 6.11 Performance models
│   │   ├── 6.11.1 Roofline model
│   │   ├── 6.11.2 Communication models (LogP, LogGP)
│   │   └── 6.11.3 Workload characterization
│   └── 6.12 Open-source sustainability
│       ├── 6.12.1 Governance models
│       ├── 6.12.2 Funding and sustainability
│       └── 6.12.3 Community and contribution models
├── PART 7 — Physical Phenomena & Mechanisms (8,500 w)
│   ├── 7.1 Floating-point phenomena
│   │   ├── 7.1.1 Catastrophic cancellation
│   │   ├── 7.1.2 Denormal flushing
│   │   ├── 7.1.3 FMA contraction
│   │   └── 7.1.4 Non-associativity on GPUs
│   ├── 7.2 Discretization error phenomena
│   │   ├── 7.2.1 Dispersion (wrong wave speed)
│   │   ├── 7.2.2 Dissipation (amplitude decay)
│   │   ├── 7.2.3 Numerical diffusion
│   │   ├── 7.2.4 Numerical dispersion
│   │   └── 7.2.5 Phase error accumulation
│   ├── 7.3 Stability phenomena
│   │   ├── 7.3.1 CFL violation
│   │   ├── 7.3.2 von Neumann instability
│   │   ├── 7.3.3 Nonlinear instability (aliasing)
│   │   ├── 7.3.4 Stiffness-induced failure
│   │   └── 7.3.5 Positivity preservation failure
│   ├── 7.4 Conservation phenomena
│   │   ├── 7.4.1 Conservation-law violation
│   │   ├── 7.4.2 Entropy generation
│   │   ├── 7.4.3 Momentum drift
│   │   ├── 7.4.4 Angular momentum drift
│   │   └── 7.4.5 Energy drift: symplectic vs. non-symplectic
│   ├── 7.5 Shock and discontinuity phenomena
│   │   ├── 7.5.1 Gibbs phenomenon
│   │   ├── 7.5.2 Oscillations near shocks
│   │   ├── 7.5.3 Shock capturing vs. fitting
│   │   └── 7.5.4 Entropy-satisfying schemes
│   ├── 7.6 Turbulence phenomena
│   │   ├── 7.6.1 Numerical dissipation vs. subgrid dissipation
│   │   ├── 7.6.2 Implicit LES
│   │   ├── 7.6.3 DNS resolution requirements
│   │   └── 7.6.4 Wall modeling
│   ├── 7.7 Chaos phenomena
│   │   ├── 7.7.1 Sensitive dependence amplification
│   │   ├── 7.7.2 Shadowing lemma
│   │   ├── 7.7.3 Spurious chaos
│   │   ├── 7.7.4 Lyapunov exponent computation
│   │   └── 7.7.5 Finite-precision chaos
│   ├── 7.8 Stiffness phenomena
│   │   ├── 7.8.1 Fast modes forcing small timesteps
│   │   ├── 7.8.2 Implicit method order reduction
│   │   ├── 7.8.3 DAEs and index reduction
│   │   └── 7.8.4 Stiff decay and L-stability
│   ├── 7.9 Multiscale phenomena
│   │   ├── 7.9.1 Unresolved scale effects
│   │   ├── 7.9.2 Closure problem
│   │   ├── 7.9.3 Scale separation assumptions
│   │   └── 7.9.4 Homogenization
│   ├── 7.10 Parallel phenomena
│   │   ├── 7.10.1 Communication bottlenecks
│   │   ├── 7.10.2 Load imbalance
│   │   ├── 7.10.3 False sharing
│   │   ├── 7.10.4 NUMA effects
│   │   ├── 7.10.5 GPU occupancy limits
│   │   └── 7.10.6 I/O contention
│   ├── 7.11 Monte Carlo phenomena
│   │   ├── 7.11.1 Autocorrelation
│   │   ├── 7.11.2 Burn-in bias
│   │   ├── 7.11.3 Rare-event sampling
│   │   ├── 7.11.4 Critical slowing down
│   │   └── 7.11.5 Sign problem
│   └── 7.12 ML artifacts
│       ├── 7.12.1 Spectral bias
│       ├── 7.12.2 Aliasing in learned operators
│       ├── 7.12.3 Extrapolation failure
│       └── 7.12.4 Adversarial examples in scientific ML
├── PART 8 — Experimental Foundations & Measurement (4,500 w)
│   ├── 8.1 Computational experiments taxonomy
│   │   ├── 8.1.1 Verification benchmarks
│   │   ├── 8.1.2 Validation experiments
│   │   ├── 8.1.3 Performance benchmarks
│   │   └── 8.1.4 Reproducibility studies
│   ├── 8.2 Verification benchmarks
│   │   ├── 8.2.1 Manufactured solutions (MMS)
│   │   ├── 8.2.2 Order-of-accuracy tests
│   │   ├── 8.2.3 Conservation tests
│   │   └── 8.2.4 Symmetry tests
│   ├── 8.3 Validation benchmarks
│   │   ├── 8.3.1 Taylor–Green vortex
│   │   ├── 8.3.2 Lid-driven cavity
│   │   ├── 8.3.3 Channel flow
│   │   ├── 8.3.4 Flat plate boundary layer
│   │   ├── 8.3.5 Shock tubes (Sod, Lax, Shu–Osher)
│   │   ├── 8.3.6 Kelvin–Helmholtz instability
│   │   ├── 8.3.7 Rayleigh–Taylor instability
│   │   └── 8.3.8 Decaying isotropic turbulence
│   ├── 8.4 Domain-specific benchmark suites
│   │   ├── 8.4.1 CFD: ERCOFTAC
│   │   ├── 8.4.2 Nuclear: ICSBEP, NNDC
│   │   ├── 8.4.3 Quantum chemistry: GMTKN55, S66, S22
│   │   ├── 8.4.4 Lattice QCD: FLAG
│   │   ├── 8.4.5 Molecular dynamics: LJ benchmarks
│   │   └── 8.4.6 Astrophysics: Santa Barbara cluster, AGORA
│   ├── 8.5 Hardware benchmarks
│   │   ├── 8.5.1 LINPACK/HPL
│   │   ├── 8.5.2 HPCG
│   │   ├── 8.5.3 Graph500
│   │   ├── 8.5.4 MLPerf
│   │   └── 8.5.5 Application benchmarks
│   ├── 8.6 Validation experiments
│   │   ├── 8.6.1 Wind tunnel databases (AGARD, ERCOFTAC)
│   │   ├── 8.6.2 Hot-wire and PIV measurements
│   │   ├── 8.6.3 Shock-tube data
│   │   ├── 8.6.4 Criticality experiments
│   │   ├── 8.6.5 Protein folding (CASP)
│   │   └── 8.6.6 Materials testing
│   ├── 8.7 Blind benchmarking
│   │   ├── 8.7.1 Methodology
│   │   ├── 8.7.2 Historical cases
│   │   └── 8.7.3 Pitfalls
│   ├── 8.8 Measurement uncertainty in computation
│   │   ├── 8.8.1 Floating-point error measurement
│   │   ├── 8.8.2 Timing uncertainty
│   │   ├── 8.8.3 Power/energy metrology
│   │   └── 8.8.4 I/O bandwidth measurement
│   └── 8.9 Reproducibility experiments
│       ├── 8.9.1 Bitwise vs. statistical reproducibility
│       ├── 8.9.2 Container replication studies
│       └── 8.9.3 Workflow provenance audits
├── PART 9 — Applications & Technological Implementations (4,500 w)
│   ├── 9.1 CFD applications
│   │   ├── 9.1.1 Aerodynamics
│   │   ├── 9.1.2 Turbomachinery
│   │   ├── 9.1.3 Combustion
│   │   ├── 9.1.4 HVAC and building simulation
│   │   ├── 9.1.5 Marine hydrodynamics
│   │   └── 9.1.6 Weather prediction
│   ├── 9.2 Solid mechanics applications
│   │   ├── 9.2.1 Crashworthiness
│   │   ├── 9.2.2 Metal forming
│   │   ├── 9.2.3 Fatigue and fracture
│   │   └── 9.2.4 Additive manufacturing
│   ├── 9.3 Molecular dynamics applications
│   │   ├── 9.3.1 Drug discovery
│   │   ├── 9.3.2 Materials design
│   │   ├── 9.3.3 Protein folding
│   │   └── 9.3.4 Electrolyte design
│   ├── 9.4 Quantum chemistry applications
│   │   ├── 9.4.1 Catalysis
│   │   ├── 9.4.2 Battery materials
│   │   ├── 9.4.3 Atmospheric chemistry
│   │   └── 9.4.4 Drug design
│   ├── 9.5 Lattice QCD applications
│   │   ├── 9.5.1 Hadron spectrum
│   │   ├── 9.5.2 Nucleon structure
│   │   ├── 9.5.3 QCD phase diagram
│   │   └── 9.5.4 Standard Model tests
│   ├── 9.6 Particle physics applications
│   │   ├── 9.6.1 Event generators
│   │   ├── 9.6.2 Detector simulation (GEANT4)
│   │   └── 9.6.3 Collider data analysis
│   ├── 9.7 Nuclear engineering applications
│   │   ├── 9.7.1 Reactor design
│   │   ├── 9.7.2 Criticality safety
│   │   ├── 9.7.3 Waste management
│   │   └── 9.7.4 Medical physics
│   ├── 9.8 Astrophysics applications
│   │   ├── 9.8.1 Galaxy formation
│   │   ├── 9.8.2 Star formation
│   │   ├── 9.8.3 Black hole mergers
│   │   └── 9.8.4 Gravitational wave source modeling
│   ├── 9.9 Climate applications
│   │   ├── 9.9.1 GCMs and ESMs
│   │   ├── 9.9.2 Regional downscaling
│   │   └── 9.9.3 Extreme event attribution
│   ├── 9.10 Biophysics applications
│   │   ├── 9.10.1 Protein dynamics
│   │   ├── 9.10.2 Membrane simulations
│   │   ├── 9.10.3 Drug binding
│   │   └── 9.10.4 Coarse-grained models
│   ├── 9.11 Materials applications
│   │   ├── 9.11.1 Phase field
│   │   ├── 9.11.2 CALPHAD
│   │   ├── 9.11.3 Cluster expansion
│   │   └── 9.11.4 ICME frameworks
│   └── 9.12 Emerging applications
│       ├── 9.12.1 Digital twins
│       ├── 9.12.2 Exascale workflows
│       ├── 9.12.3 AI-accelerated simulation
│       └── 9.12.4 Quantum-classical hybrid computing
├── PART 10 — Advanced & Specialized Topics (8,500 w)
│   ├── 10.1 HPC hardware architectures
│   │   ├── 10.1.1 SIMD/SIMT processors
│   │   ├── 10.1.2 Manycore CPUs
│   │   ├── 10.1.3 GPUs and accelerators
│   │   ├── 10.1.4 TPUs and AI accelerators
│   │   ├── 10.1.5 FPGAs and reconfigurable computing
│   │   ├── 10.1.6 Neuromorphic computing
│   │   └── 10.1.7 Quantum-inspired computing
│   ├── 10.2 GPU programming
│   │   ├── 10.2.1 CUDA cores and wavefronts
│   │   ├── 10.2.2 Memory hierarchy (registers/shared/global)
│   │   ├── 10.2.3 Kernel optimization
│   │   ├── 10.2.4 Occupancy and warp divergence
│   │   └── 10.2.5 CUDA graphs and stream parallelism
│   ├── 10.3 Parallel programming models
│   │   ├── 10.3.1 MPI
│   │   ├── 10.3.2 OpenMP
│   │   ├── 10.3.3 OpenACC
│   │   ├── 10.3.4 Kokkos and RAJA
│   │   ├── 10.3.5 SYCL and HIP
│   │   ├── 10.3.6 UPC++ and other partitioned global address space
│   │   └── 10.3.7 MPI+X hybrid models
│   ├── 10.4 Performance engineering
│   │   ├── 10.4.1 Roofline analysis
│   │   ├── 10.4.2 Communication-avoiding algorithms
│   │   ├── 10.4.3 Cache blocking and data locality
│   │   ├── 10.4.4 Vectorization and SIMD
│   │   └── 10.4.5 Autotuning (ATLAS, FFTW wisdom)
│   ├── 10.5 Memory and I/O
│   │   ├── 10.5.1 NUMA and memory affinity
│   │   ├── 10.5.2 Huge pages and memory-mapped I/O
│   │   ├── 10.5.3 Burst buffers and data staging
│   │   ├── 10.5.4 Parallel file systems (Lustre, GPFS, WEKA, BeeGFS)
│   │   ├── 10.5.5 Object storage and data-centric computing
│   │   └── 10.5.6 I/O middleware (ADIOS, HDF5)
│   ├── 10.6 Scheduling and workflows
│   │   ├── 10.6.1 Batch schedulers (Slurm, PBS, LSF)
│   │   ├── 10.6.2 Workflow engines (Nextflow, Snakemake, Parsl, Airflow, Pegasus)
│   │   ├── 10.6.3 DAG scheduling
│   │   └── 10.6.4 Dataflow programming
│   ├── 10.7 Containers and HPC
│   │   ├── 10.7.1 Docker for science
│   │   ├── 10.7.2 Singularity/Apptainer
│   │   ├── 10.7.3 Charliecloud and Podman
│   │   ├── 10.7.4 HPC container runtimes
│   │   └── 10.7.5 MPI-aware containers
│   ├── 10.8 Performance portability
│   │   ├── 10.8.1 Kokkos and RAJA abstractions
│   │   ├── 10.8.2 SYCL and OpenMP target offload
│   │   ├── 10.8.3 Backend abstraction layers
│   │   └── 10.8.4 Portability metrics (performance efficiency)
│   ├── 10.9 Profiling and debugging
│   │   ├── 10.9.1 NVIDIA Nsight
│   │   ├── 10.9.2 AMD ROCm Profiler
│   │   ├── 10.9.3 Intel VTune
│   │   ├── 10.9.4 Score-P/Scalasca and TAU
│   │   ├── 10.9.5 Allinea/Arm MAP
│   │   ├── 10.9.6 Debuggers (TotalView, DDT)
│   │   └── 10.9.7 Correctness tools (Verifier, CUDA-MEMCHECK)
│   ├── 10.10 Exascale challenges
│   │   ├── 10.10.1 Power wall
│   │   ├── 10.10.2 Memory wall
│   │   ├── 10.10.3 Fault tolerance and resilience
│   │   ├── 10.10.4 In-situ analysis
│   │   ├── 10.10.5 Data deluge
│   │   ├── 10.10.6 Heterogeneous programming
│   │   └── 10.10.7 Extreme heterogeneity
│   ├── 10.11 Scientific software ecosystems
│   │   ├── 10.11.1 Python scientific stack (NumPy, SciPy, pandas, xarray)
│   │   ├── 10.11.2 Compiled languages (C, C++, Fortran, Rust, Julia)
│   │   ├── 10.11.3 Performance libraries (BLAS, LAPACK, MKL, OpenBLAS, FFTW, cuBLAS, cuFFT)
│   │   ├── 10.11.4 Meshing (Gmsh, TetGen, Netgen)
│   │   ├── 10.11.5 Visualization (ParaView, VisIt, VTK, yt)
│   │   ├── 10.11.6 Build systems (CMake, meson, ninja, autotools)
│   │   └── 10.11.7 Package managers (Spack, conda, pip, EasyBuild)
│   ├── 10.12 Scientific software governance
│   │   ├── 10.12.1 NumFOCUS and foundation governance
│   │   ├── 10.12.2 NumPy/SciPy governance model
│   │   ├── 10.12.3 Project sustainability
│   │   ├── 10.12.4 Funding models
│   │   └── 10.12.5 Academic credit (citation.cff, JOSS, Software Heritage)
│   ├── 10.13 Data-driven methods
│   │   ├── 10.13.1 Surrogate modeling (Gaussian processes, kriging, RBF, polynomial chaos)
│   │   ├── 10.13.2 Neural networks for PDEs (MLP, CNN, RNN, transformers)
│   │   ├── 10.13.3 Operator learning (DeepONet, FNO)
│   │   ├── 10.13.4 Graph neural networks for molecules/materials
│   │   ├── 10.13.5 Active learning and Bayesian optimization
│   │   ├── 10.13.6 Symbolic regression (PySR, SISSO)
│   │   ├── 10.13.7 Uncertainty quantification via surrogates
│   │   ├── 10.13.8 Physics-informed ML (PINNs, constraint embedding)
│   │   ├── 10.13.9 ML interatomic potentials (Behler–Parrinello, ACE, MACE, NequIP, M3GNet, CHGNet)
│   │   └── 10.13.10 Foundation models for science (GNoME, AlphaFold-class)
│   ├── 10.14 Reproducibility infrastructure
│   │   ├── 10.14.1 Research objects (RO-Crate)
│   │   ├── 10.14.2 Workflow provenance (W3C PROV)
│   │   ├── 10.14.3 FAIR principles
│   │   ├── 10.14.4 DOI for software (Zenodo)
│   │   ├── 10.14.5 CITATION.cff and software citation
│   │   ├── 10.14.6 Archival (Software Heritage)
│   │   ├── 10.14.7 Notebooks (Jupyter, Binder, Google Colab)
│   │   ├── 10.14.8 Literate programming (Knuth)
│   │   ├── 10.14.9 Reproducible pipelines (Snakemake, Nextflow, CWL, WDL)
│   │   ├── 10.14.10 Cloud computing (AWS, GCP, Azure, NERSC, ACCESS)
│   │   ├── 10.14.11 Research data management (DMPs)
│   │   └── 10.14.12 Open hardware (CERN Open Hardware)
│   └── 10.15 Quantum computing integration
│       ├── 10.15.1 Quantum-accelerated classical algorithms
│       ├── 10.15.2 Quantum simulation of physical systems
│       ├── 10.15.3 Hybrid quantum-classical workflows
│       ├── 10.15.4 Current limitations and timelines
│       └── 10.15.5 Boundary with D24 (quantum information physics)
├── PART 11 — Comparative Analysis (1,500 w)
│   ├── 11.1 D42 vs. D03
│   ├── 11.2 D42 vs. D04
│   ├── 11.3 D42 vs. D41
│   ├── 11.4 D42 vs. domain treatises (D08, D09, D20, D26, D31, D36, D38, D39)
│   ├── 11.5 D42 vs. computer science
│   └── 11.6 D42 vs. engineering simulation
├── PART 12 — Open Problems & Research Frontiers (1,500 w)
│   ├── 12.1 Exascale fault tolerance and resilience
│   ├── 12.2 Data-centric computing and in-situ analysis
│   ├── 12.3 AI/ML for scientific discovery: trust, interpretability, extrapolation
│   ├── 12.4 Quantum computing for physics: realistic timelines
│   ├── 12.5 Digital twins and real-time simulation
│   ├── 12.6 Reproducibility crisis in computational science
│   ├── 12.7 Sustainable scientific software funding
│   ├── 12.8 Verification of ML-based models
│   ├── 12.9 Multiscale coupling across scales
│   └── 12.10 Exascale data deluge and I/O bottleneck
├── PART 13 — Reference & Technical Archive (3,000 w)
│   ├── 13.1 Glossary (~300 terms)
│   │   ├── 13.1.1 Numerical analysis terms
│   │   ├── 13.1.2 HPC terms
│   │   ├── 13.1.3 V&V/UQ terms
│   │   ├── 13.1.4 Software engineering terms
│   │   └── 13.1.5 ML/data-driven terms
│   ├── 13.2 Equation index
│   ├── 13.3 Symbol index
│   ├── 13.4 Constants and units tables
│   │   ├── 13.4.1 IEEE 754 parameters
│   │   ├── 13.4.2 Precision limits
│   │   └── 13.4.3 Unit conversions
│   ├── 13.5 SI unit conversions
│   ├── 13.6 Historical timeline (1945–2026)
│   ├── 13.7 Scientist/institution table
│   ├── 13.8 Landmark publications table
│   ├── 13.9 Benchmark problem catalog
│   ├── 13.10 Software package catalog
│   ├── 13.11 Hardware generations table (ENIAC → Frontier)
│   └── 13.12 Recommended textbooks (annotated)
├── PART 14 — Critical Synthesis (1,250 w)
│   ├── 14.1 Intellectual achievements
│   ├── 14.2 Most powerful methods and validity domains
│   ├── 14.3 Strongest verified results
│   ├── 14.4 Conceptual limitations
│   ├── 14.5 Mathematical limitations
│   ├── 14.6 Unresolved questions and future directions
│   └── 14.7 Relationship with other sciences
└── PART 15 — Bibliography (2,000 w)
    ├── 15.1 Annotated bibliography with tiers
    ├── 15.2 DOI/ISBN stability audit
    ├── 15.3 Historical source archive
    └── 15.4 Software citation practices
```
