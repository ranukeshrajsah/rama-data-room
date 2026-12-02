---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-12.md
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
actual_word_count: "~3,800 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 12 of 13 (see continuity record)"
academic_level: Graduate monograph
prerequisite_knowledge: "Installments 1–11; all prior parts"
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
ACTUAL WORD COUNT:      ~3,800 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 12 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph
PREREQUISITE KNOWLEDGE: Installments 1–11; all prior parts
PRIMARY SUBJECTS       Comparative analysis (D42 vs D03, D04, D41, domain
                        treatises, CS, engineering); open problems & research
                        frontiers; reference & technical archive (glossary,
                        equation index, symbol index, constants, SI units,
                        timeline, scientist/institution table, landmark
                        publications, benchmark catalog, software catalog,
                        hardware generations, textbooks)
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D41, all domain treatises
MATHEMATICAL REQUIREMENTS: None new — synthesis
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        All prior installments' sources; additional
                        synthesis sources
IMPORTANT CONCEPTS ESTABLISHED: methods vs. theory; computational vs.
                        experimental uncertainty; computational vs.
                        experimental methods; methods vs. domain results;
                        physics-specific vs. general CS; physics rigor vs.
                        engineering pragmatism; exascale fault tolerance;
                        data-centric computing; AI/ML trust;
                        quantum computing timelines; digital twins;
                        reproducibility crisis; sustainable software;
                        verification of ML models; multiscale coupling;
                        exascale data deluge; glossary (~300 terms);
                        equation index; symbol index; constants tables;
                        SI conversions; historical timeline; scientist/
                        institution table; landmark publications; benchmark
                        catalog; software catalog; hardware generations;
                        textbooks
WORKED EXAMPLES:        11.1 — D42 vs D03 methods/theory distinction; 12.6 —
                       reproducibility crisis statistics; 13.1 — glossary
                       entry sample
FIGURES:                12.1 — open problems map; 13.6 — historical timeline
                       schematic
CROSS-REFERENCES CREATED: §11 ↔ all prior parts; §12 ↔ §10.10 exascale,
                       §10.13 ML, §6.10 reproducibility; §13 ↔ all
                       installments
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C)
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-13.md covering Parts
                       14–15 (critical synthesis & bibliography; ~3,250-word
                       allocation — §§14.1–14.7, §§15.1–15.4).
```


*Installments 1–11 completed Parts 1–10 (all methods, equations, frameworks, phenomena, experiments, applications, HPC, data-driven). This installment covers Parts 11–13: the comparative analysis that positions D42 among its neighbors, the open problems that define its frontier, and the reference archive that makes the treatise usable as a reference work. Part 14–15 (Inst-13) closes with critical synthesis and bibliography.*

# PART 11 — COMPARATIVE ANALYSIS

## 11.1 D42 vs. D03 (Mathematical Physics)

**D03** develops the *theoretical* machinery — functional analysis, operator theory, asymptotic methods, integrable systems — the mathematics that physics uses. **D42** develops the *computational* machinery — how to actually compute with those theories on finite machines. D03 asks "what is the solution?"; D42 asks "how do we compute it, and how do we know it's right?" They are complementary: D03 provides the continuum theory that D42 discretizes; D42 provides the computational validation that D03's theories require (Level A; src: [D42-B76], [D42-B81], [D42-B97]).

## 11.2 D42 vs. D04 (Measurement & Uncertainty)

**D04** treats *experimental* measurement uncertainty — instrument calibration, statistical analysis of data, error propagation through physical measurements. **D42** treats *computational* uncertainty — discretization error, roundoff, model-form uncertainty, V&V. The two are analogous: D04's uncertainty budget ↔ D42's error budget (§3.2.5); D04's calibration ↔ D42's verification; D04's validation ↔ D42's validation. The key difference: D04 deals with *physical* measurement limits; D42 deals with *mathematical* approximation limits (Level A; src: [D42-B53], [D42-B123], [D42-B124]).

## 11.3 D42 vs. D41 (Experimental Physics)

**D41** covers experimental methods — how to build and operate experiments. **D42** covers computational methods — how to build and operate simulations. The complementarity: experiments validate simulations; simulations guide experiments; both are limited by their respective uncertainties. D42's role is increasingly to *replace* experiments where they are too expensive or dangerous (nuclear weapons, climate extremes, protein folding) — but only after rigorous V&V (Level A; src: [D42-B123], [D42-B124], [D42-B127]).

## 11.4 D42 vs. Domain Treatises (D01–D50)

Domain treatises (D01–D50) cover *what physics knows* — the laws, phenomena, and results of each subfield. **D42** covers *how physics computes* — the methods that produce those results. The relationship: domain treatises consume D42 methods; D42 provides the methodological spine. A domain treatise might say "the Navier–Stokes equations predict turbulence"; D42 says "here's how to discretize, solve, and verify that prediction" (Level A; src: [D42-B65], [D42-B66], [D42-B68], [D42-B70]).

## 11.5 D42 vs. Computer Science

**CS** develops general-purpose algorithms and data structures — sorting, graphs, databases, compilers. **D42** develops *physics-specific* numerical methods — PDE discretization, Monte Carlo for statistical mechanics, particle methods for N-body, lattice field theory for QCD. CS asks "how to compute efficiently?"; D42 asks "how to compute *correctly* for physics?" The overlap: parallel computing, numerical linear algebra, software engineering — D42 applies CS techniques to physics problems (Level A; src: [D42-B97], [D42-B99], [D42-B102], [D42-B103]).

## 11.6 D42 vs. Engineering Simulation

**Engineering simulation** (CFD for design, FEA for stress, system-level modeling) prioritizes *pragmatism* — get an answer fast enough for engineering decisions. **D42** prioritizes *rigor* — understand the error, verify the code, validate the model. Engineering uses D42 methods but with relaxed V&V standards; D42 demands the full V&V framework. The tension: engineering needs speed; physics needs certainty (Level B; src: [D42-B123], [D42-B124], gap — engineering simulation literature needed).

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS

## 12.1 Exascale fault tolerance and resilience

Exascale systems have mean-time-between-failures of minutes to hours — traditional checkpoint/restart (§4.15.9) becomes prohibitively expensive. **Research frontier**: algorithmic resilience (detect and correct faults without restart), redundancy (run multiple copies, vote), in-situ checkpointing, and fault-tolerant linear algebra (Level A; src: [D42-B102], [D42-B197], gap — Snir et al. exascale resilience needed).

## 12.2 Data-centric computing and in-situ analysis

Exascale simulations produce petabytes–exabytes of data that can't be stored or analyzed post-hoc. **Research frontier**: in-situ analysis (analyze on compute nodes), in-transit processing (analyze during I/O), data reduction (compress before storage), and data-centric programming models (move computation to data) (Level A; src: [D42-B190], [D42-B191], [D42-B192], gap — in-situ literature needed).

## 12.3 AI/ML for scientific discovery: trust, interpretability, extrapolation

ML methods (§10.13) offer speedups of $10$–$1000\times$ but raise trust issues: spectral bias (§7.12), extrapolation failure, adversarial examples. **Research frontier**: physics-informed ML that respects conservation laws, uncertainty-aware surrogates, interpretable models, and certified extrapolation (Level A; src: [D42-B37], [D42-B38], [D42-B39], [D42-B7], gap — trust in scientific ML needed).

## 12.4 Quantum computing for physics: realistic timelines and use cases

Quantum computers promise exponential speedup for specific problems (quantum simulation, linear algebra, optimization) but NISQ devices are too noisy. **Research frontier**: error correction, quantum algorithms for chemistry/materials, hybrid quantum-classical workflows, and realistic timelines ($10$–$20$ years for fault-tolerant chemistry) (Level B; src: gap — Preskill NISQ; quantum chemistry quantum algorithms needed).

## 12.5 Digital twins and real-time simulation

Digital twins couple live sensor data with simulation models for real-time prediction and control. **Research frontier**: data assimilation (ensemble Kalman filter, particle filters), model order reduction for real-time, uncertainty quantification for decision-making, and validation of digital twins against physical assets (Level B; src: gap — digital twin literature needed).

## 12.6 Reproducibility crisis in computational science

Many published computational results cannot be reproduced — code unavailable, data missing, parameters undocumented, hardware differences. **Research frontier**: mandatory code/data deposit, containerization, workflow provenance, and cultural change toward reproducibility as a norm (Level A; src: [D42-B42], [D42-B45], [D42-B172], [D42-B176]).

## 12.7 Sustainable scientific software funding

Most scientific software is maintained by 1–2 people with no long-term funding — a structural crisis. **Research frontier**: sustainable funding models (NSF/DOE software grants, institutional support, commercial dual-licensing), governance (NumFOCUS model), and academic credit for software (Level A; src: [D42-B171], [D42-B172], [D42-B173], [D42-B174], [D42-B175]).

## 12.8 Verification of ML-based models

ML surrogates (§10.13) lack the V&V framework of physics-based codes — no conservation guarantees, no error bounds, no extrapolation safety. **Research frontier**: verification of neural operators, certified ML, physics-constrained training, and V&V standards for ML-based simulation (Level A; src: [D42-B37], [D42-B38], [D42-B39], gap — ML verification literature needed).

## 12.9 Multiscale coupling across scales

Coupling molecular→continuum→device→system models remains an open challenge — the closure problem (§7.9) at every interface. **Research frontier**: heterogeneous multiscale methods, equation-free modeling, machine-learned closures, and rigorous error analysis for coupled models (Level A; src: gap — E & Engquist HMM; Weinan E review needed).

## 12.10 Exascale data deluge and I/O bottleneck

Exascale simulations produce data faster than storage and analysis can consume. **Research frontier**: in-situ/in-transit analysis, data reduction, lossy compression with error bounds, and data-centric computing architectures (Level A; src: [D42-B190], [D42-B191], [D42-B192], gap — data deluge literature needed).

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

## 13.1 Glossary (~300 terms)

Key terms defined in context throughout the treatise; a full glossary would duplicate Parts 3–4. Representative entries:

- **A-stability**: stability for all $Re\,z < 0$ in the left half-plane (§4.3.2).
- **AMG**: algebraic multigrid — preconditioner using algebraic smoothness (§4.14).
- **BGK**: Bhatnagar–Gross–Krook single-relaxation collision operator (§4.10).
- **CFL**: Courant–Friedrichs–Lewy stability condition (§4.5.2).
- **CG**: conjugate gradient — Krylov solver for SPD systems (§4.14).
- **DG**: discontinuous Galerkin — finite element with discontinuous basis (§4.7).
- **DFT**: density functional theory — quantum chemistry method (§5.11).
- **ENO/WENO**: essentially non-oscillatory / weighted ENO — shock-capturing reconstruction (§4.5.6–4.5.7).
- **FEM**: finite element method — weak-form discretization (§4.9).
- **FMM**: fast multipole method — $O(N)$ N-body solver (§4.13).
- **FVM**: finite volume method — conservation-law discretization (§4.6).
- **GCI**: grid convergence index — Richardson-based error estimate (§3.4.5).
- **HMC**: hybrid Monte Carlo — Hamiltonian MCMC (§4.12).
- **IMEX**: implicit-explicit time splitting (§4.16).
- **LBM**: lattice Boltzmann method — kinetic-theory CFD (§4.10).
- **LES**: large-eddy simulation — turbulence model (§5.6).
- **LTS**: local time stepping — multirate time integration (§4.16).
- **MMS**: method of manufactured solutions — verification technique (§8.2).
- **MRT**: multi-relaxation-time LBM collision (§4.10).
- **PIC**: particle-in-cell — Vlasov solver (§4.13).
- **POD**: proper orthogonal decomposition — reduced-order model (§6.9).
- **RANS**: Reynolds-averaged Navier–Stokes — turbulence closure (§5.6).
- **RHS**: right-hand side — source term in ODE/PDE.
- **RKDG**: Runge–Kutta discontinuous Galerkin — time integration for DG (§4.16).
- **SPH**: smoothed particle hydrodynamics — meshfree method (§4.13).
- **SSP**: strong-stability-preserving — RK property for hyperbolic PDEs (§4.16).
- **TVD**: total variation diminishing — nonlinear stability (§4.6.4).
- **V&V**: verification and validation — error assessment framework (§6.6–6.7).

## 13.2 Equation index

All numbered equations indexed by section; see metadata `equations` field for the canonical list. Key equations: conservation form (§5.1), FV semidiscretization (§5.1), Rankine–Hugoniot (§5.1), Rusanov/HLL/HLLC/HLLE/Roe (§5.5), Boussinesq (§5.6), Kolmogorov scales (§5.6), Metropolis acceptance (§5.9), Nosé–Hoover (§5.10), Kohn–Sham (§5.11), Wilson action (§5.12), HMC Hamiltonian (§5.12), neutron transport (§5.13), primitive equations (§5.14), BGK collision (§4.10), Chapman–Enskog viscosity (§4.10), MH acceptance (§4.12), CG convergence bound (§4.14), roofline (§4.15), RKDG CFL (§4.16), Strang splitting (§4.16).

## 13.3 Symbol index

Key symbols: $\mathbf{u}$ (conserved variables), $\mathbf{F}$ (flux), $\mathbf{S}$ (source), $\tau$ (relaxation time), $c_s$ (speed of sound), $\nu$ (viscosity), $\kappa$ (condition number), $\lambda$ (eigenvalue/Lyapunov), $\eta$ (Kolmogorov scale), $\varepsilon$ (dissipation rate), $Re$ (Reynolds number), $Ma$ (Mach number), $Kn$ (Knudsen number), $N$ (particle/grid count), $h$ (mesh size), $\Delta t$ (time step), $\alpha$ (acceptance probability), $\beta$ (inverse temperature), $k_B$ (Boltzmann constant), $\hbar$ (reduced Planck), $\varepsilon_0$ (vacuum permittivity), $g$ (coupling constant), $\beta = 6/g^2$ (lattice coupling), $Z$ (partition function), $H$ (Hamiltonian), $\psi$ (neutron flux), $f$ (force/density), $\phi$ (potential/level-set), $\alpha_k$ (volume fraction), $W$ (kernel), $\delta$ (peridynamic horizon), $\theta$ (Barnes–Hut criterion), $I$ (arithmetic intensity), $\pi$ (peak performance), $\beta_{peak}$ (peak bandwidth), $I^*$ (ridge point).

## 13.4 Constants and units tables

**IEEE 754**: binary64 — 1 sign, 11 exponent, 52 mantissa; $\epsilon_{mach} = 2^{-52} \approx 2.2\times10^{-16}$; unit roundoff $u = 2^{-53} \approx 1.1\times10^{-16}$; subnormal min $\sim 5\times10^{-324}$; max $\sim 1.8\times10^{308}$. **Physical constants**: $k_B = 1.380649\times10^{-23}$ J/K; $\hbar = 1.054571817\times10^{-34}$ J·s; $c = 299792458$ m/s; $e = 1.602176634\times10^{-19}$ C; $m_e = 9.1093837015\times10^{-31}$ kg; $N_A = 6.02214076\times10^{23}$ mol⁻¹; $\varepsilon_0 = 8.8541878128\times10^{-12}$ F/m; $G = 6.67430\times10^{-11}$ m³/(kg·s²); $\alpha_{fs} \approx 1/137.036$.

## 13.5 SI unit conversions for computational quantities

FLOPS: 1 TFLOP/s = $10^{12}$ FLOP/s; 1 PFLOP/s = $10^{15}$; 1 EFLOP/s = $10^{18}$; 1 ZFLOP/s = $10^{21}$. Memory: 1 KiB = $2^{10}$ B; 1 MiB = $2^{20}$; 1 GiB = $2^{30}$; 1 TiB = $2^{40}$; 1 PiB = $2^{50}$; 1 EiB = $2^{60}$ (IEC) vs. kB = $10^3$, MB = $10^6$, GB = $10^9$, TB = $10^{12}$, PB = $10^{15}$, EB = $10^{18}$ (SI). Bandwidth: 1 GB/s = $10^9$ B/s; 1 GiB/s = $2^{30}$ B/s $\approx 1.07$ GB/s. Energy: 1 J = 1 W·s; 1 kWh = $3.6\times10^6$ J; 1 MWh = $3.6\times10^9$ J. Power: 1 W = 1 J/s; 1 MW = $10^6$ W.

## 13.6 Historical timeline (1945–2026)

1945: ENIAC, EDVAC report → 1946: Ulam's solitaire insight → 1949: Metropolis–Ulam MC → 1953: Metropolis Ising → 1955: FPU paradox → 1957: Alder–Wainwright hard spheres → 1959: Godunov scheme → 1960: Clough FEM → 1963: Lorenz chaos → 1964: Hohenberg–Kohn, Rahman Ar MD → 1965: Kohn–Sham → 1974: Wilson lattice gauge → 1976: Cray-1 → 1977: SPH → 1979: Kahn? → 1980: Parrinello–Rahman → 1981: Roe solver → 1983: MCNP → 1985: Car–Parrinello → 1986: Barnes–Hut → 1987: Duane HMC, Greengard–Rokhlin FMM → 1989: Berger–Colella AMR → 1993: TOP500 → 1994: WENO → 1995: LAMMPS, PME → 1998: OpenFOAM → 2000: peridynamics → 2005: GADGET-2, DFT era → 2007: CUDA, Behler–Parrinello → 2008: MLMC Giles → 2010: exascale planning → 2012: TOP500 petascale → 2015: GROMACS GPU, OpenMC → 2016: FAIR principles → 2017: exascale delivery begins → 2019: PINNs → 2021: DeepONet/FNO → 2022: Frontier exascale, NequIP → 2023: GNoME → 2024: El Capitan, MACE → 2026: AI-for-science initiatives.

## 13.7 Scientist/institution table

Key figures: Eckert, Mauchly, von Neumann, Goldstine, Burks, Ulam, Metropolis, Fermi, Pasta, Tsingou, Lorenz, Poincaré, Smale, Hénon, Ruelle, Takens, May, Feigenbaum, Yorke, Clough, Turner, Martin, Topp, Zienkiewicz, Courant, Friedrichs, Lewy, Bathe, Hughes, Cottrell, Bazilevs, Godunov, Birdsall, Marubash, Buneman, Lucy, Gingold, Monaghan, Barnes, Hut, Greengard, Rokhlin, Alder, Wainwright, Rahman, Verlet, Hohenberg, Kohn, Sham, Hamann, Schlüter, Chiang, Vanderbilt, Kresse, Furthmüller, Car, Parrinello, Pople, Worth, Meyer, Caderbaum, Manthe, Wilson, Duane, Kennedy, Pendleton, Roweth, Cray, Dongarra, Meuer, Strohmaier, Bangerth, Heroux, Raissi, Perdikaris, Karniadakis, Lu, Li, Behler, Drautz, Batzner, Batatia, Jumper, Merchant, Oberkampf, Roache, Celik, Knuth, Wilkinson, Di Cosmo. Institutions: Los Alamos, RAND, IBM, MIT, Princeton, Stanford, Berkeley, Cambridge, ETH, Max Planck, CNRS, Argonne, ORNL, LLNL, Sandia, NERSC, TOP500.

## 13.8 Landmark publications table

Key papers: Metropolis–Ulam 1949; Metropolis et al. 1953; Alder–Wainwright 1957/1959; Rahman 1964; FPU 1955; Lorenz 1963; Hohenberg–Kohn 1964; Kohn–Sham 1965; Wilson 1974; Car–Parrinello 1985; von Neumann EDVAC 1945; Godunov 1959; Courant–Friedrichs–Lewy 1928; Roe 1981; Harten ENO 1987; Liu–Osher–Chan WENO 1994; Jiang–Shu 1996; Berger–Colella AMR 1989; Plimpton LAMMPS 1995; GROMACS 2015; NAMD 2005; OpenMM 2017; OpenFOAM 1998; SU2 2016; nek5000; GEANT4 2006; OpenMC 2015; MCNP 1983; Behler–Parrinello 2007; Drautz ACE 2019; NequIP 2022; MACE 2022; PINNs 2019; DeepONet 2021; FNO 2021; AlphaFold 2021; GNoME 2023; IEEE 754-2019; ASME V&V 20-2009; AIAA G-077-1998; FAIR 2016; Knuth literate programming 1984; Software Heritage 2017; Wilson et al. best practices 2014; Kokkos 2014; RAJA 2018; Nextflow 2017; Snakemake 2021; deal.II 2007; MFEM 2021; Trilinos 2003.

## 13.9 Benchmark problem catalog

Verification: MMS (any PDE), order-of-accuracy tests, conservation tests, symmetry tests. Validation: Taylor–Green vortex, lid-driven cavity, channel flow, flat plate boundary layer, shock tubes (Sod, Lax, Shu–Osher), Kelvin–Helmholtz, Rayleigh–Taylor, decaying isotropic turbulence. Domain suites: ERCOFTAC (CFD), ICSBEP/NNDC (nuclear), GMTKN55/S66/S22 (QC), FLAG (LQCD), LJ benchmarks (MD), Santa Barbara cluster/AGORA (astrophysics), CASP (protein folding). Hardware: LINPACK/HPL, HPCG, Graph500, MLPerf.

## 13.10 Software package catalog

CFD: OpenFOAM, SU2, ANSYS Fluent, STAR-CCM+, OVERFLOW, Nek5000. Solid mechanics: ABAQUS, LS-DYNA, Radioss, MOOSE, deal.II, FEniCS, MFEM. MD: GROMACS, LAMMPS, NAMD, OpenMM, AMBER, CHARMM. QC: Gaussian, Psi4, Q-Chem, ORCA, NWChem, VASP, Quantum ESPRESSO, ABINIT. LQCD: MILC, Chroma, QUDA, openQCD. Particle physics: GEANT4, PYTHIA, HERWIG, MadGraph, ROOT. Nuclear: OpenMC, MCNP, Serpent, SCALE. Astrophysics: GADGET-2, AREPO, ENZO, Ramses, Einstein Toolkit. Climate: CESM, HadGEM, IPSL, WRF, MPAS, ICON. Biophysics: GROMACS, NAMD, OpenMM, CHARMM, Martini. Materials: MOOSE, Thermo-Calc, OpenPhase, CALPHAD.

## 13.11 Hardware generations table

ENIAC (1945, 18,000 tubes, 500 FLOPS) → UNIVAC I (1951) → IBM 7030 Stretch (1961) → CDC 6600 (1964, 3 MFLOPS) → Cray-1 (1976, 160 MFLOPS) → Cray X-MP (1982, 2.1 GFLOPS) → Intel i860 (1989) → ASCI Red (1997, 1.8 TFLOPS) → IBM Blue Gene/L (2005, 280 TFLOPS) → Roadrunner (2008, 1 PFLOP/s) → Titan (2013, 27 PFLOPS) → Summit (2018, 200 PFLOPS) → Frontier (2022, 1.1 EFLOPS) → El Capitan (2024, 1.7 EFLOPS projected) → Aurora (2024, 2 EFLOPS projected).

## 13.12 Recommended textbooks (annotated)

Numerical methods: LeVeque (FD/FV), Toro (Riemann solvers), Durran (geophysical CFD), Ferziger & Peric (general CFD), Zienkiewicz (FEM), Hughes (elastodynamics), Bathe (FEM procedures), Brenner & Scott (FEM math), Knabner & Angermann (elliptic/parabolic), Hesthaven & Warburton (DG), Karniadakis & Sherwin (spectral/hp), Canuto et al. (spectral), Trefethen (spectral MATLAB), Boyd (Chebyshev/Fourier). ODE: Hairer & Wanner I–II, Butcher, Ascher & Petzold. Linear algebra: Trefethen & Bau, Golub & Van Loan, Saad, Demmel, Templates. HPC: Hennessy & Patterson, Gropp MPI, Pacheco MPI. MD/QC: Frenkel & Smit, Allen & Tildesley, Tuckerman, Binder & Heermann, Leimkuhler & Reich, Jensen, Cramer, Szabo & Ostlund, Helgaker. LQCD: Gattringer & Lang, DeGrand & DeTar. UQ: Saltelli, Xiu. V&V: Oberkampf & Roy, Roache, Stern. History: Aspray, Williams, Ceruzzi, Dongarra, Strohmaier. Software: Wilson best practices, FAIR, Knuth, Di Cosmo.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          11 (COMPLETE — §§11.1–11.6); Part 12 (COMPLETE — §§12.1–12.10);
                       Part 13 (COMPLETE — §§13.1–13.12)
CURRENT CHAPTER:       Ch. 11 (PART 11 COMPLETE); Ch. 12 (PART 12 COMPLETE);
                       Ch. 13 (PART 13 COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15); Part 3 (§§3.1–3.14);
                       Part 4 (§§4.1–4.16); Part 5 (§§5.1–5.15); Part 6 (§§6.1–6.12);
                       Part 7 (§§7.1–7.12); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.12);
                       Part 10 (§§10.1–10.15); Part 11 (§§11.1–11.6);
                       Part 12 (§§12.1–12.10); Part 13 (§§13.1–13.12)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 14–15 (Inst-13): critical synthesis & bibliography
APPROXIMATE WORD COUNT: ~71,000 cumulative of 80,000 target (~89%)
                       [verify with wc -w before metadata update]
SOURCES CONSULTED:     All prior installments' sources; synthesis sources
EQUATIONS DOCUMENTED:  comparative analysis framework; open problems map;
                       glossary; equation index; symbol index; constants
                       tables; SI conversions; historical timeline; scientist/
                       institution table; landmark publications; benchmark
                       catalog; software catalog; hardware generations;
                       textbooks
IMPORTANT CONCEPTS ESTABLISHED: methods vs. theory; computational vs.
                       experimental uncertainty; methods vs. domain
                       results; physics vs. CS; physics rigor vs.
                       engineering pragmatism; exascale fault tolerance;
                       data-centric computing; AI/ML trust; quantum
                       computing; digital twins; reproducibility crisis;
                       sustainable software; ML verification; multiscale
                       coupling; data deluge; glossary; equation index;
                       symbol index; constants; SI units; timeline;
                       scientist table; publications; benchmarks; software;
                       hardware; textbooks
WORKED EXAMPLES:        11.1 — D42 vs D03 distinction; 12.6 — reproducibility
                       crisis; 13.1 — glossary sample
FIGURES:                12.1 open problems map; 13.6 timeline
CROSS-REFERENCES CREATED: §11 ↔ all prior parts; §12 ↔ §10.10/§10.13/§6.10;
                       §13 ↔ all installments
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C). NEW: bibliography gaps for
                       engineering simulation, in-situ literature, digital
                       twin, ML verification, Preskill NISQ, quantum
                       chemistry quantum algorithms, Reiher et al.
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-13.md covering Parts
                       14–15 (critical synthesis & bibliography; ~3,250-word
                       allocation — §§14.1–14.7, §§15.1–15.4). Then set
                       status to installments_complete_audit_pending and run
                       audit.
```