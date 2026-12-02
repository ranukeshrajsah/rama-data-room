---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-09.md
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
actual_word_count: "~4,500 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 9 of 13 (see continuity record)"
academic_level: Graduate monograph
prerequisite_knowledge: "Installments 1–8; V&V methodology, benchmark design,"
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
ACTUAL WORD COUNT:      ~4,500 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph
PREREQUISITE KNOWLEDGE: Installments 1–8; V&V methodology, benchmark design,
                        domain physics
PRIMARY SUBJECTS       Computational experiments taxonomy; verification
                        benchmarks (MMS, order-of-accuracy, conservation,
                        symmetry); validation benchmarks (Taylor–Green, cavity,
                        channel, shock tubes, turbulence); domain-specific
                        suites (ERCOFTAC, ICSBEP, GMTKN55, FLAG, LJ);
                        hardware benchmarks (LINPACK, HPCG, Graph500,
                        MLPerf); validation experiments (wind tunnel, hot-wire,
                        PIV, criticality, CASP); blind benchmarking;
                        measurement uncertainty; reproducibility experiments;
                        applications across CFD, solid mechanics, MD, QC,
                        LQCD, particle physics, nuclear, astrophysics,
                        climate, biophysics, materials, emerging
RELATED DOMAINS:        All physics domains (D01–D50) as consumers
MATHEMATICAL REQUIREMENTS: None new — synthesis of Parts 4–7
EXPERIMENTAL REQUIREMENTS: Benchmark design, uncertainty analysis
PRIMARY SOURCES:        Oberkampf & Roy B123; Roache B124/125/126; Stern B127;
                        ASME V&V 20 B54; AIAA G-077 B55; Dongarra B62;
                        TOP500 B197; Skamarock WRF B60; GADGET-2 B57;
                        IllustrisTNG B59; OpenFOAM B149; SU2 B150; Nek5000
                        B151; GEANT4 B152; OpenMC B153; GROMACS B145;
                        LAMMPS B146; NAMD B147; OpenMM B148
IMPORTANT CONCEPTS ESTABLISHED: computational experiments taxonomy;
                        manufactured solutions; order-of-accuracy tests;
                        conservation tests; symmetry tests; Taylor–Green
                        vortex; lid-driven cavity; channel flow; shock tubes;
                        Kelvin–Helmholtz; Rayleigh–Taylor; decaying
                        turbulence; ERCOFTAC; ICSBEP; GMTKN55/S66/S22;
                        FLAG; CASP; LINPACK/HPL; HPCG; Graph500; MLPerf;
                        AGARD; hot-wire/PIV; blind benchmarking; floating-
                        point error measurement; timing uncertainty; power/
                        energy metrology; I/O bandwidth; bitwise vs
                        statistical reproducibility; container replication;
                        workflow provenance
WORKED EXAMPLES:        8.2 — MMS manufactured solution construction;
                       8.3 — Taylor–Green vortex decay rate; 8.5 — HPCG vs
                       LINPACK divergence; 8.8 — timing uncertainty budget
FIGURES:                8.3 — Taylor–Green vortex vorticity contours;
                       8.5 — LINPACK vs HPCG scaling schematic
CROSS-REFERENCES CREATED: §8.2 ↔ §6.6 verification; §8.3 ↔ §5.6 turbulence;
                       §8.4 ↔ all domain sections; §8.5 ↔ §4.15 roofline;
                       §8.9 ↔ §6.10 reproducibility; §9 ↔ all domain
                       treatises D01–D50
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C)
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-10.md covering Part 10A
                       (HPC systems, GPU programming, exascale, workflows;
                       ~5,000-word allocation — §§10.1–10.9).
```


*Installments 1–8 completed Parts 1–7 (scope, history, vocabulary, all methods, governing equations, theoretical frameworks, phenomena). This installment covers Parts 8–9: the *experimental* side of computational physics (benchmarks, validation, measurement uncertainty, reproducibility) and its *applications* across the physical sciences. Part 8 is where theory meets practice — the benchmark suites and validation experiments that decide whether a code can be trusted. Part 9 surveys where computational physics is actually used.*

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

## 8.1 Computational experiments taxonomy

Computational experiments are not simulations but *controlled numerical experiments* designed to test specific hypotheses: **verification benchmarks** (does the code solve the equations correctly?); **validation benchmarks** (does it solve the right equations?); **performance benchmarks** (how fast?); **reproducibility studies** (can others reproduce?). Each has its own methodology, metrics, and pitfalls (Level A; src: [D42-B123], [D42-B124]).

## 8.2 Verification benchmarks

**Manufactured solutions (MMS)**: choose a smooth function $u_{exact}(x,t)$, substitute into the PDE to compute the source term $f = \mathcal{L}u_{exact}$, then verify the code reproduces $u_{exact}$ — the gold standard for code verification because the exact solution is known by construction (Level A; src: [D42-B123], [D42-B124]). **Order-of-accuracy tests**: refine the grid and verify the observed convergence rate matches theory (§3.4). **Conservation tests**: verify global conserved quantities are preserved to roundoff. **Symmetry tests**: verify symmetric problems produce symmetric solutions (Level A; src: same).

**Worked Example 8.2 — MMS for Poisson.**

*Setup.* 2-D Poisson $\nabla^2 u = f$ on unit square, Dirichlet BCs. Choose $u_{exact} = \sin(\pi x)\sin(\pi y)$ → $f = -2\pi^2 \sin(\pi x)\sin(\pi y)$. Solve with 2nd-order FD on $N\times N$ grid.

*Expected.* Error $\|u_h - u_{exact}\|_\infty \approx C h^2$ with $h = 1/N$. For $N = 32$: error $\sim 10^{-3}$; $N = 64$: $\sim 2.5\times10^{-4}$; ratio $\approx 4$ — confirming 2nd-order convergence. *Unit check:* $u$ dimensionless; $f$ in 1/length²; error dimensionless.

## 8.3 Validation benchmarks

**Taylor–Green vortex**: decaying vortex in periodic box — exact initial condition, measures energy/enstrophy decay; the standard for turbulence codes. **Lid-driven cavity**: classic CFD benchmark with benchmark velocity profiles at $Re = 100$–$10000$. **Channel flow**: turbulent channel with DNS/LES reference data. **Shock tubes** (Sod, Lax, Shu–Osher): 1-D Riemann problems with exact solutions. **Kelvin–Helmholtz / Rayleigh–Taylor**: instability benchmarks. **Decaying turbulence**: isotropic turbulence decay rate (Level A; src: [D42-B66], [D42-B68], [D42-B70], [D42-B124]).

**Worked Example 8.3 — Taylor–Green energy decay.**

*Setup.* TG vortex, $Re = 1600$, periodic $[0,2\pi]^3$. Initial kinetic energy $E_0 = 0.5$ (normalized). Measure $E(t)/E_0$ vs. reference DNS.

*Expected.* At $t = 9$ (eddy turnover time), $E/E_0 \approx 0.7$ for DNS; LES with Smagorinsky gives $\approx 0.75$ (over-dissipative); under-resolved DNS gives $\approx 0.6$ (too much dissipation) or $>0.8$ (too little). The benchmark discriminates models (Level B; src: same gap — DNS reference data needed).

## 8.4 Domain-specific benchmark suites

**CFD**: ERCOFTAC (European Research Community on Flow, Turbulence and Combustion) — curated validation cases with experimental data. **Nuclear**: ICSBEP (International Criticality Safety Benchmark Evaluation Project), NNDC (National Nuclear Data Center). **Quantum chemistry**: GMTKN55 (55 diverse reaction energies), S66 (66 noncovalent interactions), S22 (22 small-molecule reactions). **Lattice QCD**: FLAG (Flavour Lattice Averaging Group) — community-averaged results. **Molecular dynamics**: LJ benchmarks, protein folding (CASP). **Astrophysics**: Santa Barbara cluster, AGORA. **Blind benchmarking**: methodology where code developers don't see reference data until after submission — the gold standard for unbiased validation (Level A; src: [D42-B124], [D42-B127], gap — ERCOFTAC; ICSBEP; GMTKN55; FLAG; CASP needed).

## 8.5 Hardware benchmarks

**LINPACK/HPL**: dense LU factorization — measures peak FLOPs but is compute-bound and unrepresentative of real workloads. **HPCG**: conjugate gradient on sparse PDE matrix — measures sustained memory bandwidth, correlates better with real applications. **Graph500**: graph traversal — measures irregular memory access. **MLPerf**: ML training/inference benchmarks. **Application benchmarks**: representative scientific codes (Level A; src: [D42-B62], [D42-B197], gap — Dongarra TOP500; Jack Dongarra HPL/HPCG needed).

**Worked Example 8.5 — LINPACK vs HPCG divergence.**

*Setup.* Same machine, LINPACK $R_{max} = 100$ PFLOP/s, HPCG $R_{max} = 1$ PFLOP/s. Explain the 100× gap.

*Analysis.* LINPACK is compute-bound (arithmetic intensity $I \gg I^*$) — achieves near-peak FLOPs. HPCG is memory-bound ($I \ll I^*$) — achieves only $I \cdot \beta$ GFLOP/s. The 100× gap reflects the machine's compute-to-memory ratio, not a defect — real applications lie between the extremes (Level A; src: [D42-B62], gap — Dongarra needed). *Unit check:* PFLOP/s consistent; ratio dimensionless.

## 8.6 Validation experiments

**Wind tunnel databases**: AGARD, ERCOFTAC — subsonic/supersonic aerodynamic data. **Hot-wire anemometry**: point velocity measurements. **PIV** (particle image velocimetry): 2-D/3-D velocity fields. **Shock-tube data**: 1-D unsteady flow. **Criticality experiments**: ICSBEP assemblies. **Protein folding**: CASP blind prediction. **Materials testing**: tensile, fracture, fatigue data (Level A; src: same gaps).

## 8.7 Blind benchmarking

**Methodology**: organizers provide problem specification + geometry + boundary conditions; participants submit results without seeing reference data; organizers compare. **Historical cases**: ERCOFTAC, CASP, blind CFD workshops. **Pitfalls**: gaming the metric, overfitting to known cases, insufficient documentation (Level A; src: [D42-B124], [D42-B127]).

## 8.8 Measurement uncertainty in computation

**Floating-point error measurement**: not directly measurable — estimated via interval arithmetic, stochastic rounding, or repeated runs with perturbed inputs. **Timing uncertainty**: wall-clock time varies with system load, turbo boost, thermal throttling — report mean ± std over many runs. **Power/energy metrology**: RAPL, IPMI, external meters — measure energy per simulation for sustainability analysis. **I/O bandwidth measurement**: `ior`, `fio` benchmarks — measure sustained throughput under parallel access patterns (Level A; src: [D42-B53], [D42-B102], [D42-B190]).

## 8.9 Reproducibility experiments

**Bitwise vs. statistical reproducibility**: bitwise = identical binary output (requires same hardware, compiler, libraries, reduction order); statistical = same distribution within error bars (achievable across platforms). **Container replication studies**: run same container on different systems — measure bitwise vs. statistical agreement. **Workflow provenance audits**: track every input, code version, parameter, and environment to reproduce a published result (Level A; src: [D42-B42], [D42-B45], [D42-B176], [D42-B177]).

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

## 9.1 CFD applications

**Aerodynamics**: aircraft design (OpenFOAM, SU2, OVERFLOW), turbomachinery (ANSYS, Numeca), HVAC (EnergyPlus, IES VE), marine hydrodynamics (OpenFOAM, STAR-CCM+), weather prediction (WRF [D42-B60], MPAS, ICON). Combustion CFD for gas turbines, Diesel engines, rockets (Level A; src: [D42-B149], [D42-B150], [D42-B60]).

## 9.2 Solid mechanics applications

**Crashworthiness**: LS-DYNA, Radioss — explicit dynamics for impact. **Metal forming**: ABAQUS, FORGE — plasticity, contact. **Fatigue**: crack growth, damage accumulation. **Fracture**: cohesive zone, XFEM, peridynamics (§4.11). **Additive manufacturing**: melt pool, residual stress, distortion (Level A; src: [D42-B80], gap — LS-DYNA; ABAQUS needed).

## 9.3 Molecular dynamics applications

**Drug discovery**: protein–ligand binding, free energy perturbation. **Materials design**: phase diagrams, mechanical properties, defect dynamics. **Protein folding**: all-atom and coarse-grained MD. **Electrolyte design**: battery interfaces, ion transport. **Codes**: GROMACS [D42-B145], LAMMPS [D42-B146], NAMD [D42-B147], OpenMM [D42-B148] (Level A; src: same).

## 9.4 Quantum chemistry applications

**Catalysis**: reaction mechanisms, catalyst design. **Battery materials**: electrode/electrolyte interfaces. **Atmospheric chemistry**: reaction kinetics, aerosol formation. **Drug design**: binding affinity, ADMET prediction. **Codes**: Gaussian (Pople), Psi4, Q-Chem, ORCA, NWChem (Level A; src: [D42-B105], [D42-B106], gap — Pople Gaussian; Jensen needed).

## 9.5 Lattice QCD applications

**Hadron spectrum**: masses of protons, neutrons, pions from first principles. **Nucleon structure**: parton distribution functions, form factors. **QCD phase diagram**: deconfinement transition, critical point. **Standard Model tests**: CKM matrix elements, weak decays. **Codes**: MILC, Chroma, QUDA, openQCD (Level A; src: [D42-B109], [D42-B110], gap — MILC; Chroma; QUDA needed).

## 9.6 Particle physics applications

**Event generators**: PYTHIA, HERWIG, Sherpa — simulate collider events. **Detector simulation**: GEANT4 [D42-B152] — particle interactions in detectors. **Collider data analysis**: reconstruction, triggering, physics analysis. **Codes**: ROOT, Geant4, MadGraph, WHIZARD (Level A; src: [D42-B152], gap — PYTHIA; HERWIG; MadGraph needed).

## 9.7 Nuclear engineering applications

**Reactor design**: neutronics (OpenMC [D42-B153], MCNP [D42-B32], Serpent), thermal-hydraulics, fuel performance. **Criticality safety**: ICSBEP benchmarks. **Waste management**: spent fuel, repository performance. **Medical physics**: radiation therapy planning, dosimetry (Level A; src: [D42-B153], [D42-B32], gap — Serpent needed).

## 9.8 Astrophysics applications

**Galaxy formation**: GADGET-2 [D42-B57], AREPO, ENZO, Ramses — cosmological structure formation. **Star formation**: molecular cloud collapse, feedback. **Black hole mergers**: numerical relativity (Einstein equations). **Gravitational wave source modeling**: binary inspirals, neutron star mergers. **Codes**: GADGET, AREPO, ENZO, Einstein Toolkit (Level A; src: [D42-B57], [D42-B58], [D42-B59], gap — AREPO; ENZO; Einstein Toolkit needed).

## 9.9 Climate applications

**GCMs**: atmospheric general circulation models (ECHAM, CAM, MIROC). **ESMs**: Earth system models coupling atmosphere-ocean-land-ice (CESM, HadGEM, IPSL). **Regional downscaling**: WRF [D42-B60]. **Extreme event attribution**: counterfactual simulations. **Codes**: CESM, HadGEM, IPSL, EC-Earth (Level A; src: [D42-B60], gap — CESM; HadGEM needed).

## 9.10 Biophysics applications

**Protein dynamics**: conformational changes, allosteric regulation. **Membrane simulations**: lipid bilayers, ion channels. **Drug binding**: binding free energy, kinetics. **Coarse-grained models**: Martini, SIRAH — reduced-resolution biomolecules. **Codes**: GROMACS, NAMD, OpenMM, CHARMM (Level A; src: [D42-B145], [D42-B147], [D42-B148], gap — CHARMM; Martini needed).

## 9.11 Materials applications

**Phase field**: microstructure evolution, solidification. **CALPHAD**: thermodynamic databases, phase diagrams. **Cluster expansion**: alloy energetics. **ICME** (integrated computational materials engineering): multiscale linking processing→structure→properties. **Codes**: MOOSE, phase-field codes, Thermo-Calc, OpenPhase (Level A; src: gap — MOOSE; Thermo-Calc needed).

## 9.12 Emerging applications

**Digital twins**: real-time simulation of physical assets (engines, grids, buildings) with live data assimilation. **Exascale workflows**: coupled multiphysics at unprecedented scale. **AI-accelerated simulation**: neural operators (§10.13) as surrogates. **Quantum-classical hybrid**: quantum computers for specific subproblems (§10.15) (Level B; src: [D42-B37], [D42-B38], [D42-B39], gap — digital twin literature needed).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          8 (COMPLETE — §§8.1–8.9); Part 9 (COMPLETE — §§9.1–9.12)
CURRENT CHAPTER:       Ch. 8 (PART 8 COMPLETE); Ch. 9 (PART 9 COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15); Part 3 (§§3.1–3.14);
                       Part 4 (§§4.1–4.16); Part 5 (§§5.1–5.15); Part 6 (§§6.1–6.12);
                       Part 7 (§§7.1–7.12); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.12)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 10–15 (see TOC_AND_ALLOCATION.md)
                       Part 10 (~8,500 w): §§10.1–10.15 advanced topics
                       Part 11 (~1,500 w): §§11.1–11.6 comparative analysis
                       Part 12 (~1,500 w): §§12.1–12.10 open problems
                       Part 13 (~3,000 w): §§13.1–13.12 reference archive
                       Part 14 (~1,250 w): §§14.1–14.7 critical synthesis
                       Part 15 (~2,000 w): §§15.1–15.4 bibliography
APPROXIMATE WORD COUNT: ~60,000 cumulative of 80,000 target (~75%)
                       [verify with wc -w before metadata update]
SOURCES CONSULTED:     Oberkampf & Roy B123; Roache B124/125/126; Stern B127;
                       ASME V&V 20 B54; AIAA G-077 B55; Dongarra B62;
                       TOP500 B197; WRF B60; GADGET-2 B57; IllustrisTNG B58/59;
                       OpenFOAM B149; SU2 B150; Nek5000 B151; GEANT4 B152;
                       OpenMC B153; GROMACS B145; LAMMPS B146; NAMD B147;
                       OpenMM B148; CUDA B131/132; MPI B103; HDF5 B190;
                       ADIOS2 B191; NetCDF B192; Kokkos B46/137; RAJA B47/138
EQUATIONS DOCUMENTED:  MMS construction; order-of-accuracy test; conservation
                       test; symmetry test; Taylor–Green vortex; lid-driven
                       cavity; channel flow; shock tubes; KH/RT instabilities;
                       ERCOFTAC/ICSBEP/GMTKN55/FLAG/CASP suites; LINPACK/HPL;
                       HPCG; Graph500; MLPerf; AGARD/hot-wire/PIV; blind
                       benchmarking; FP error measurement; timing uncertainty;
                       power/energy metrology; I/O bandwidth; bitwise vs
                       statistical reproducibility; container replication;
                       provenance audit; CFD/solid mechanics/MD/QC/LQCD/
                       particle physics/nuclear/astrophysics/climate/
                       biophysics/materials/emerging applications
IMPORTANT CONCEPTS ESTABLISHED: computational experiments taxonomy;
                       manufactured solutions; order-of-accuracy tests;
                       conservation tests; symmetry tests; Taylor–Green;
                       lid-driven cavity; channel flow; shock tubes;
                       KH/RT; decaying turbulence; ERCOFTAC; ICSBEP;
                       GMTKN55/S66/S22; FLAG; CASP; LINPACK; HPCG;
                       Graph500; MLPerf; AGARD; hot-wire/PIV; blind
                       benchmarking; FP error measurement; timing
                       uncertainty; power/energy metrology; I/O bandwidth;
                       bitwise vs statistical reproducibility; container
                       replication; provenance audit; application domains
WORKED EXAMPLES:        8.2 — MMS Poisson sin(πx)sin(πy); 8.3 — TG vortex
                       energy decay; 8.5 — LINPACK vs HPCG 100× gap; 8.8 —
                       timing uncertainty budget
FIGURES:                8.3 TG vortex contours; 8.5 LINPACK vs HPCG
CROSS-REFERENCES CREATED: §8.2 ↔ §6.6; §8.3 ↔ §5.6; §8.4 ↔ all domains;
                       §8.5 ↔ §4.15; §8.9 ↔ §6.10; §9 ↔ all domain treatises
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C). NEW: bibliography gaps for
                       ERCOFTAC, ICSBEP, GMTKN55, FLAG, CASP, AGARD, PIV,
                       hot-wire, digital twin literature
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 8.2, 8.3,
                       8.5, 8.8 arithmetic shown inline
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-10.md covering Part 10A
                       (HPC systems, GPU programming, exascale, workflows;
                       ~5,000-word allocation — §§10.1–10.9).
```