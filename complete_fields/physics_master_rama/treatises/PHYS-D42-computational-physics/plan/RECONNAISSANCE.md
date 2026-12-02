---
title: "PHYS-D42 COMPUTATIONAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D42-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "80,000 words (12 installments)"
blueprint_slot: "Department IX — Experimental, Computational and Applied Physics; order position 41/50 (deliberately late: requires broad physics literacy to be concrete)"
---
# PHYS-D42 COMPUTATIONAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D42-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 80,000 words (12 installments)
**Blueprint slot:** Department IX — Experimental, Computational and Applied Physics; order position 41/50 (deliberately late: requires broad physics literacy to be concrete)

## 1. Discipline identity

Computational physics is the discipline concerned with turning physical theory into
quantitative predictions, insights, and engineering designs through numerical
computation. It is the *methodological* science of physics: where every other
domain treats physical laws and phenomena, D42 treats the transformation
`physical problem → mathematical model → discretized equations → numerical
algorithm → software → result → validated claim`. It owns generic numerical
methods, verification & validation (V&V), high-performance computing (HPC),
uncertainty quantification (UQ), scientific software engineering, and the
computational infrastructure on which all modern physics depends.

D42 is consulted by every domain with modeling needs. It does **not** own the
physics results of domain-specific simulations; it owns the methods by which
those simulations are constructed, executed, and trusted.

## 2. Scope

**In scope:**
- Numerical analysis foundations: floating-point arithmetic (IEEE 754), roundoff
  and conditioning, truncation error, consistency/stability/convergence,
  Lax equivalence, order of accuracy, Richardson extrapolation, adaptive
  methods, stiff ODEs, chaotic-system numerics.
- Discretization methods: finite differences (compact/high-order), finite
  volumes (Godunov, Riemann solvers Roe/HLLC/HLLE, WENO), discontinuous
  Galerkin, spectral methods (Chebyshev/Fourier/spectral elements), lattice
  Boltzmann, finite elements (introductory — full FEM theory may cross-ref
  D09/D03), meshfree methods (RBF/MLS), isogeometric analysis, particle
  methods (PIC/SPH/P3M/PME), Monte Carlo methods (Metropolis–Hastings, Gibbs,
  HMC), molecular dynamics integrators (symplectic/constraint).
- HPC: parallel architectures (SIMD/SIMT), MPI/OpenMP/CUDA/HIP, GPU
  programming, memory hierarchy, roofline model, strong/weak scaling, Amdahl/
  Gustafson laws, domain decomposition, load balancing, communication
  (collectives/RDMA), I/O (HDF5/ADIOS), parallel file systems, batch
  schedulers (Slurm/PBS), containers (Docker/Singularity/Apptainer),
  performance portability (Kokkos/RAJA), profiling (Nsight/VTune/Score-P),
  exascale challenges, fault tolerance, in-situ analysis, workflow engines.
- Verification & validation: V&V methodology (Oberkampf), code verification,
  method of manufactured solutions, order-of-accuracy tests, benchmark
  problems, grid convergence studies (GCI/Richardson), UQ (ASME V&V 20),
  validation against experiment, blind benchmarking, reproducibility,
  software engineering for science (VCS, testing, documentation, FAIR
  principles).
- Domain-specific method *families* (methods owned here; results owned by the
  domain treatise): CFD (incompressible/compressible NS, RANS/LES/DNS,
  combustion models, multiphase VOF/level-set/mixture, acoustics FDTD/FEM/BEM),
  solid mechanics (FEM/phase field/crystal plasticity), molecular dynamics
  (force fields, enhanced sampling: metadynamics/umbrella/REMD), quantum
  chemistry (DFT/hybrid/CC/MP2, MCTDH/FSSH), lattice field theory (Wilson/HMC),
  particle physics (event generators/GEANT4), radiation transport
  (MCNP/Serpent/Geant4), nuclear engineering system codes, astrophysics
  (SPH/AMR/treePM), cosmology N-body, biophysics coarse-graining, climate
  GCMs/ESMs, materials CALPHAD/phase field/cluster expansion.
- Data-driven and ML methods for physics: surrogate modeling (GP/kriging/RBF),
  neural networks for PDEs (MLP/CNN/RNN/transformers), PINNs, operator
  learning (DeepONet/FNO), graph neural networks, active learning, Bayesian
  optimization, symbolic regression (PySR/SISSO), UQ via Monte Carlo
  propagation, physics-informed ML, ML interatomic potentials
  (Behler–Parrinello/ACE/MACE/NequIP), foundation models for science.
- Scientific software ecosystems: Python (NumPy/SciPy/JAX/PyTorch), C/C++/
  Fortran/Rust/Julia, BLAS/LAPACK/MKL/OpenBLAS/FFTW, meshing (Gmsh/TetGen/
  Netgen), visualization (ParaView/VisIt/VTK/yt), build systems
  (CMake/meson/ninja), package managers (Spack/conda/pip), repositories
  (GitHub/GitLab/Software Heritage), documentation (Sphinx/Doxygen), project
  governance (NumFOCUS), licensing, sustainability (deal.II, FEniCS, MFEM,
  PETSc, SLEPc, HYPRE, Trilinos).
- Reproducibility infrastructure: RO-Crate, W3C PROV provenance, FAIR
  principles, DOI for software (Zenodo), CITATION.cff, Software Heritage,
  Jupyter/Binder, literate programming, Snakemake/Nextflow/CWL/WDL, cloud
  computing, DMPs, open hardware.

**Out of scope (deferred):**
- Domain-specific simulation *results* and domain-specific physics → the
  respective domain treatise (e.g., Navier–Stokes physics → D08; turbulence
  phenomenology → D49/D50; DFT theory → D26/D27/D39 boundary; see §5).
- Quantum computing algorithms → **D24** (D42 covers only classical and
  quantum-accelerated classical computing at the infrastructure level).
- AI/ML theory and foundations → **D24/D50**; D42 covers ML *as applied to
  physics computation*.
- HPC hardware engineering, chip design, interconnect physics → **D43**.
- Statistics foundations → **D04/D07** (D42 uses statistics as a tool).
- Experimental physics methods → **D41**; D42 covers computational
  analogues of experiments (benchmarks, validation campaigns).
- Mathematical physics foundations (PDE theory proofs, functional analysis
  depth) → **D03** (D42 uses numerical analysis results as stated tools).

## 3. Branch/subdiscipline map

1. Numerical analysis foundations (error, stability, convergence, conditioning)
2. ODE and DAE methods (explicit/implicit, stiff, symplectic, adaptive)
3. PDE discretization (FDM, FV, FEM, spectral, DG, LBM, meshfree, IGA)
4. Particle and Monte Carlo methods (MD, PIC, SPH, Metropolis, HMC)
5. Linear algebra and solvers (sparse/direct/iterative/eigen)
6. HPC architecture and programming (parallel, GPU, memory, I/O)
7. Performance engineering (scaling, roofline, profiling, portability)
8. Verification & validation methodology
9. Uncertainty quantification
10. Scientific software engineering (VCS, testing, CI, documentation)
11. Domain-specific computational methods (CFD, MD, QC, lattice QCD,
    transport, astrophysics, climate, materials)
12. Data-driven and ML methods for physics
13. Scientific software ecosystems and reproducibility infrastructure
14. Historical development (hand calculation → ENIAC → von Neumann
    architecture → Monte Carlo → Fermi–Pasta–Ulam → Lorenz → FEM → PIC → MD →
    lattice QCD → DFT → HPC → TOP500 → GPU → exascale → AI)
15. Open problems and frontiers (exascale fault tolerance, AI-for-science,
    quantum computing integration, digital twins, exascale data deluge)

## 4. Mathematical prerequisites

- **D03 Mathematical Physics:** PDE classification, Fourier analysis, linear
  algebra (eigenvalues, iterative methods), functional analysis (weak
  formulations, Sobolev spaces), asymptotics, special functions.
- **D04 Dimensional Analysis & Measurement:** units, error propagation,
  significant figures — foundational for V&V and UQ.
- **D07 Statistical Mechanics:** ensembles, partition functions — needed for
  Monte Carlo and MD interpretation.
- **D20 Quantum Mechanics:** wavefunctions, operators, expectation values —
  needed for DFT, quantum chemistry, lattice QCD methods.
- **Programming literacy assumed:** variables, functions, arrays, loops,
  basic debugging. D42 introduces numerical programming conventions but does
  not teach programming from scratch (that belongs to a CS curriculum, not a
  physics treatise).
- **Broad physics literacy:** the reader must be able to recognize the
  physical equations being discretized; D42 does not re-derive the physics.

## 5. Notation conventions (fixed for this treatise)

- Scalar fields: lowercase italic (u, ρ, φ); vector fields: bold lowercase
  (**u**, **v**); tensors: bold uppercase or index notation.
- Continuous operators: capital calligraphic or upright (ℒ, 𝒟); discrete
  approximations: same letter with grid subscript or superscript (u_j^n,
  D_x u_i).
- Time levels: superscript n; space indices: subscript i,j,k or (i,j,k).
- Grid spacing: Δx, Δt, Δξ; mesh size h.
- Error norms: ‖·‖₂ (discrete L2), ‖·‖_∞ (max norm), L2(Ω).
- Floating-point: IEEE 754 double precision (binary64); unit roundoff
  u = 2⁻⁵³; machine epsilon ε_mach = 2⁻⁵².
- Parallel: N_p processors; speedup S_p = T_1/T_p; efficiency E_p = S_p/N_p.
- SI units throughout; computational quantities often dimensionless or in
  code units — flagged explicitly.
- Citation style: (Level A; src: Author Year) for scientific claims;
  (Level B; src: ...) for engineering practice.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D01 uses Newtonian mechanics; D42 covers numerical integration of ODEs that arise. No re-derivation of mechanics. |
| D02 Analytical Mechanics | D02 owns variational principles; D42 covers numerical implementation of variational integrators. |
| D03 Mathematical Physics | D03 owns PDE theory, Green's functions, special functions; D42 owns their numerical approximation. |
| D04 Measurement | D04 owns metrology; D42 owns computational uncertainty propagation. |
| D07 Statistical Mechanics | D07 owns ensemble theory; D42 owns Monte Carlo sampling of ensembles. |
| D08 Fluid Mechanics | D08 owns Navier–Stokes physics; D42 owns CFD discretization methods (FVM, DG, LES models as *numerical* closures). Turbulence physics → D49/D50. |
| D09 Continuum Mechanics | D09 owns elasticity/continuum physics; D42 owns FEM discretization and solid-mechanics solvers. |
| D20 Quantum Mechanics | D20 owns QM theory; D42 owns quantum chemistry codes, DFT implementation, lattice QCD algorithms. |
| D24 Quantum Information | D24 owns quantum algorithms; D42 covers quantum computing *infrastructure* only where it affects classical HPC (e.g., quantum-accelerated eigensolvers as emerging hardware). |
| D26/D27 Condensed Matter/Solid State | Own band structure physics; D42 owns DFT codes, tight-binding implementations. |
| D31–D35 Astrophysics/Cosmology/GR | Own the physics; D42 owns N-body/treePM/AMR/SPH methods, GR numerical relativity infrastructure (BSSN/NRPy+). |
| D36 Plasma Physics | Owns MHD/kinetic theory; D42 owns PIC, MHD codes, Vlasov solvers. |
| D37 Geophysics | Owns seismic wave physics; D42 owns FDTD/FEM seismology codes. |
| D38 Biophysics | Owns biomolecular physics; D42 owns MD force fields, enhanced sampling, coarse-graining methods. |
| D39 Chemical Physics | Owns reaction dynamics; D42 owns quantum chemistry codes, reaction-path methods. |
| D41 Experimental Physics | Owns experimental methods; D42 owns computational validation methodology. |
| D43 Applied Physics | Owns engineering applications; D42 owns the computational methods used. |
| D49 Nonlinear Dynamics | Owns chaos theory; D42 owns numerical chaos (Lyapunov exponents, shadowing, bifurcation continuation). |
| D50 Emergent/Complex Systems | Owns complexity physics; D42 owns agent-based and network simulation methods. |

## 7. Key figures and their canonical contributions (verified)

- **ENIAC (1945):** Eckert & Mauchly, first general-purpose electronic
  computer; demonstrated feasibility of large-scale numerical computation.
- **von Neumann architecture (1945):** John von Neumann, "First Draft of a
  Report on the EDVAC"; stored-program concept that defines modern computers.
- **Monte Carlo (1949):** Stanislaw Ulam & Nicholas Metropolis, "The Monte
  Carlo Method," J. Amer. Statist. Assoc. 44, 335–341; invented at Los
  Alamos for neutron transport.
- **Metropolis et al. (1953):** "Equation of State Calculations by Fast
  Computing Machines," J. Chem. Phys. 21, 1087–1092; first Metropolis
  algorithm for Ising model.
- **Fermi–Pasta–Ulam (1955):** Los Alamos report LA-1940; nonlinear lattice
  paradox that seeded soliton theory and chaos research.
- **Alder & Wainwright (1957, 1959):** hard-sphere molecular dynamics phase
  transition, J. Chem. Phys. 27, 1208; 31, 459.
- **Rahman (1964):** liquid argon MD with Lennard-Jones potential,
  Phys. Rev. 136, A405.
- **Lorenz (1963):** "Deterministic Nonperiodic Flow," J. Atmos. Sci. 20,
  130–141; butterfly effect, strange attractor.
- **Hohenberg & Kohn (1964):** "Inhomogeneous Electron Gas," Phys. Rev. 136,
  B864–B871; DFT foundation theorem.
- **Kohn & Sham (1965):** Phys. Rev. 140, A1133–A1138; practical DFT scheme.
- **Car & Parrinello (1985):** Phys. Rev. Lett. 55, 2471–2474; ab initio
  molecular dynamics.
- **Wilson (1974):** "Confinement of Quarks," Phys. Rev. D 10, 2445–2459;
  lattice gauge theory.
- **Godunov (1959):** first-order finite volume scheme for conservation
  laws, Mat. Sb. 47.
- **Courant, Friedrichs & Lewy (1928):** CFL stability condition.
- **Roe (1981):** approximate Riemann solver, J. Comput. Phys. 43, 357.
- **Shu (1998):** WENO schemes, ICASE Report 98-53.
- **Fischer et al. (2003):** spectral element method for Navier–Stokes,
  J. Fluid Mech. 481, 55–88.
- **CUDA (2007):** NVIDIA CUDA release; GPU general-purpose computing.
- **TOP500 (1993–present):** Dongarra, Meuer & Strohmaier; semiannual
  supercomputer rankings.
- **Frontier (2022) / El Capitan (2024):** first exascale systems on
  TOP500.
- **Kokkos/RAJA:** performance-portability programming models (Edwards et
  al. 2014; Beckingsale et al. 2018).
- **GROMACS (1991–present):** Berendsen, van der Spoel, van Drunen; now
  Abraham et al. 2015 SoftwareX.
- **LAMMPS (1995):** Plimpton, J. Comput. Phys. 109, 769.
- **NAMD (1999–present):** Phillips et al. 2005 J. Comput. Chem. 26, 1781.
- **OpenMM (2008–present):** Eastman et al. 2017 PLoS Comput. Biol.
- **OpenFOAM (1989–present):** Weller et al. 1998 Comput. Methods Appl.
  Mech. Eng. 53, 1.
- **SU2:** Economon et al. 2016 AIAA J. 54, 828.
- **Nek5000:** Fischer, Lottes, Kerkemeier; spectral element CFD.
- **GEANT4 (2003):** Allison et al. 2006 IEEE Trans. Nucl. Sci. 53, 270.
- **MCNP:** Briesmeister, Los Alamos report LA-UR-83-5894 (1983).
- **OpenMC (2015):** Romano & Forget, Ann. Nucl. Energy 82, 90.
- **deal.II, FEniCS, MFEM, PETSc, SLEPc, HYPRE, Trilinos:** major open
  scientific software frameworks (see bibliography).
- **NumFOCUS:** nonprofit supporting open scientific Python (founded 2012).

## 8. Landmark "experiments" (computational benchmarks)

Computational physics does not have wet-lab experiments in the traditional
sense; its "experimental" layer is:
- **Verification benchmarks:** manufactured solutions, Taylor–Green vortex,
  lid-driven cavity, shock tubes (Sod, Lax), Gresho vortex, Kelvin–Helmholtz
  instability, Rayleigh–Taylor, decaying isotropic turbulence.
- **Validation experiments:** wind tunnel data, hot-wire anemometry, PIV,
  shock-tube measurements, neutron transport benchmarks (ICSBEP), criticality
  benchmarks (NNDC), protein folding benchmarks (CASP), quantum chemistry
  benchmark sets (GMTKN55, S66), lattice QCD hadron spectrum.
- **Hardware benchmarks:** LINPACK, HPL, HPCG, MLPerf, Graph500, cosmology
  application benchmarks.
- **Reproducibility studies:** bitwise reproducibility, container-based
  replication, workflow provenance audits.

## 9. Research literature (primary anchors)

Tier-1 primary: Metropolis & Ulam 1949; Metropolis et al. 1953; Alder &
Wainwright 1957/1959; Rahman 1964; Fermi–Pasta–Ulam 1955 (LA-1940); Lorenz
1963; Wilson 1974; Hohenberg & Kohn 1964; Kohn & Sham 1965; Car & Parrinello
1985; von Neumann 1945 EDVAC report; Godunov 1959; CFL 1928; Roe 1981; Shu
1998; Dongarra TOP500 papers; Kokkos 2014; RAJA 2018.

Tier-2 texts (candidate set, verified real):
- Numerical ODEs: Hairer & Wanner I/II; Butcher; Ascher & Petzold.
- Numerical PDEs: LeVeque FDM/FVM; Toro; Durran; Gustafsson et al. "Time
  Dependent Problems and Difference Methods"; Strikwerda "Finite Difference
  Schemes and Partial Differential Equations"; Morton & Mayers "Numerical
  Solution of Partial Differential Equations".
- FEM: Zienkiewicz, Taylor & Zhu; Hughes; Bathe; Belytschko, Liu & Moran;
  Donea & Huerta; Brenner & Scott "The Mathematical Theory of Finite Element
  Methods".
- Spectral: Trefethen "Spectral Methods in MATLAB"; Boyd "Chebyshev and
  Fourier Spectral Methods"; Gottlieb & Orszag.
- Monte Carlo / MD: Frenkel & Smit; Allen & Tildesley; Tuckerman; Leimkuhler
  & Reich; Binder & Heermann "Monte Carlo Simulation in Statistical Physics".
- CFD: Ferziger & Peric; Hirsch; Fletcher; Blazek; Patankar "Numerical Heat
  Transfer and Fluid Flow"; Tannehill, Anderson & Pletcher "Computational
  Fluid Mechanics and Heat Transfer".
- Quantum chemistry: Jensen "Introduction to Computational Chemistry"; Cramer
  "Essentials of Computational Chemistry"; Helgaker, Jørgensen & Olsen
  "Molecular Electronic-Structure Theory"; Szabo & Ostlund "Modern Quantum
  Chemistry".
- Lattice QCD: Gattringer & Lang "Quantum Chromodynamics on the Lattice";
  DeGrand & DeTar "Lattice Methods for Quantum Chromodynamics".
- HPC: Hennessy & Patterson "Computer Architecture"; Dongarra et al. "Applied
  Parallel Computing"; Gropp, Lusk & Skjellum "Using MPI"; Pacheco "Parallel
  Programming with MPI"; Nvidia CUDA documentation.
- V&V/UQ: Oberkampf & Roy; ASME V&V 20-2009; AIAA G-077-1998; Roache "Verification
  and Validation in Computational Science and Engineering"; Saltelli et al.
  "Global Sensitivity Analysis"; Xiu "Numerical Methods for Stochastic
  Computations".
- Scientific software: Wilson et al. "Best Practices for Scientific
  Computing" (PLoS Biol. 2014); ACM "Artifact Review" guidance; NumFOCUS
  documentation.

Tier-3: TOP500 reports; DOE ASCR reports; vendor documentation (NVIDIA CUDA,
AMD ROCm); journal SoftwareX, JOSS, Computer Physics Communications.

## 10. Known pitfalls to avoid

- **Conflating discretization error with roundoff** — separate them rigorously
  (order-of-accuracy tests vs. conditioning analysis).
- **Mistaking stability for accuracy** — Lax equivalence requires consistency
  + stability + well-posedness; a stable scheme can be inconsistent.
- **Presenting "the" finite element method** — FEM is a family (Galerkin,
  discontinuous, mixed, isogeometric); specify which.
- **HPC folklore** — "more cores = faster" ignores communication, memory
  bandwidth, and Amdahl limits; always cite scaling laws.
- **V&V cargo cult** — grid convergence index alone is not validation;
  validation requires comparison with experiment or analytical solution.
- **Numerical diffusion presented as physical** — first-order upwind is
  stable but overly diffusive; flag when used.
- **Monte Carlo without error bars** — MC results are meaningless without
  confidence intervals; always report variance.
- **GPU/CPU equivalence claims** — floating-point non-associativity means
  GPU and CPU results differ; bitwise reproducibility requires care.
- **Software sustainability** — citing "the code" without version, DOI, or
  container is not reproducible science.
- **Quantum computing hype** — near-term quantum computers do not replace
  classical HPC for physics; present realistic timelines.
- **AI/ML as physics** — ML potentials and surrogates are approximations with
  known failure modes; they are tools, not theories.
- **Attribution errors** — Monte Carlo was Ulam's idea, Metropolis's
  algorithm; Fermi–Pasta–Ulam was a Los Alamos summer project, not a single
  author's work; von Neumann architecture was a team effort (Mauchly, Eckert,
  Burks, Goldstine, Sharpe).
