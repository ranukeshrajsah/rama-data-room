---
title: "Computational Chemistry Archive — Methods and Workflows"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/11_COMPUTATIONAL_CHEMISTRY/comp_chem_methods.md
document_type: document
last_reviewed: 2026-11-24
---
# Computational Chemistry Archive — Methods and Workflows
- Archive ID: METHOD- (computational)
- Authoring agent: F1
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: practical computational-chemistry workflow records for routine
  quantum chemistry (QM), molecular mechanics (MM), and molecular dynamics
  (MD) calculations. Complementary to treatise D046 (Computational
  Chemistry) and D047 (Cheminformatics and Data Science); records here give
  executable procedure-level detail rather than theory.
- General rule: software names are examples only. Method, basis, functional,
  charge, multiplicity, and convergence settings must be recorded with every
  calculation; numerical values below are typical ranges, not guarantees.
  Basis-set and functional names refer to standard published definitions
  (e.g., def2, cc-pVXZ, PBE, B3LYP, ωB97X-V, M06-2X) — verify current versions
  against program manuals before use.
- Companion files: `comp_chem_databases.md`, `software_landscape.md`.

<!-- APPEND -->

### METHOD-000049 — Geometry Optimization (Minimum-Energy Structure)

- **Category:** QM/MM structure determination
- **Aliases:** opt, minimization, geometry relaxation
- **Purpose:** locate a stationary point (local minimum) on the potential
  energy surface (PES); the starting geometry for nearly all downstream
  property calculations. Also used for transition-state guesses and scan
  endpoints.
- **Inputs:** molecular structure (Cartesian or internal coordinates;
  SMILES→3D when starting from databases such as PubChem3D or GEOM);
  charge and spin multiplicity; level of theory (method/basis).
- **Typical software examples:** ORCA, Gaussian, Q-Chem, Psi4, NWChem,
  xTB, CP2K.
- **Procedure outline:** build/clean initial geometry → choose method/basis
  → run optimization with analytic gradients → verify convergence
  (gradient norm, displacement, energy change below thresholds) → confirm
  minimum by frequency calculation (see METHOD-000050).
- **Outputs:** optimized Cartesian coordinates, total energy, gradient
  norm at convergence, optimization trajectory; archive as
  `optfreq`/`opt` log + `.xyz`/`.xyz`-equivalent geometry.
- **Accuracy / cost:** DFT minima typically within ~0.01–0.05 Å bond lengths
  of experiment for well-behaved closed-shell organics at
  B3LYP-D3/def2-TZVP-level `(unverified, method-dependent)`; cost scales
  roughly N³–N⁴ for hybrid DFT in the basis size. Semiempirical (xTB,
  GFN2-xTB) is ~10³–10⁴× cheaper but ~1–10 kcal/mol less reliable on
  energies.
- **Validation:** frequency check (0 imaginary frequencies), RMSD/overlay vs
  experimental or crystal geometry, single-point at higher level for
  energy refinement.
- **Limitations:** finds only *a* local minimum (see conformer search,
  METHOD-000056); fails on floppy molecules, flat PES regions, and when the
  initial guess is poor; dispersion and solvation often needed to get the
  right minimum for noncovalent systems.
- **Cross-references:** D046 (PES, stationary points); D047 (structure
  standardization); METHOD-000050, METHOD-000056, METHOD-000068.

### METHOD-000050 — Frequency and Thermochemistry Calculation

- **Category:** QM/MM property calculation
- **Aliases:** freq, Hessian, vibrational analysis, thermochemistry
- **Purpose:** harmonic vibrational frequencies; zero-point energy (ZPE),
  thermal corrections to enthalpy/entropy/Gibbs free energy at chosen T, p;
  characterization of stationary points (minimum vs. TS).
- **Inputs:** converged optimized geometry; same level of theory as the
  optimization (or documented single-point Hessian); temperature/pressure
  (default 298.15 K, 1 atm); frequency scaling factor if used.
- **Typical software examples:** ORCA, Gaussian, Q-Chem, Psi4, xTB.
- **Procedure outline:** (optional) numerical differentiation of gradients or
  analytic second derivatives → mass-weight Hessian → diagonalize → project
  translations/rotations → apply scaling factor → compute ZPE and thermal
  contributions within rigid-rotor/harmonic-oscillator approximation.
- **Outputs:** list of vibrational frequencies (cm⁻¹), IR intensities,
  thermochemistry block (ZPE, H(T)−H(0), S(T), G(T)); `freq` output file.
- **Accuracy / cost:** harmonic approximation is poor for low-frequency
  modes (<~100 cm⁻¹) and anharmonic X–H stretches; scaled ZPEs typically
  recover ~95–99% of experimental ZPE `(unverified)`; cost is one full
  Hessian — roughly N³–N⁴, comparable to ~3N single-point+gradient steps for
  numerical Hessians (cheaper with analytic second derivatives).
- **Validation:** number of imaginary frequencies (0 for minima, 1 for TS);
  compare scaled frequencies to experimental IR/Raman (see D010, D088);
  check for small/negative eigenvalues indicating incomplete optimization.
- **Limitations:** harmonic model breaks down for large-amplitude motions,
  proton transfers, conformationally flexible molecules; quasi-RRHO or
  hindered-rotor corrections needed for floppy systems; entropy of
  association is notoriously overestimated at harmonic level.
- **Cross-references:** D046 (harmonic approximation, RRHO); D010/D088
  (experimental spectra); METHOD-000049, METHOD-000051–000053.

### METHOD-000051 — Transition-State Search: Nudged Elastic Band (NEB)

- **Category:** reaction-path / TS search
- **Aliases:** NEB, CI-NEB, climbing image NEB, string method (related)
- **Purpose:** find minimum-energy path (MEP) and approximate transition
  state between two known minima (reactant/product) on the PES.
- **Inputs:** optimized reactant and product geometries; interpolation
  scheme (linear or IDPP/geodesic interpolation recommended);
  number of images (typically 8–32); spring/neb forces; level of theory.
- **Typical software examples:** ORCA, ASE (with GPAW/Quantum ESPRESSO/
  ORCA backends), VASP (VTST), CP2K, xtb (`nudged` via extensions).
- **Procedure outline:** generate interpolated images → run NEB optimization
  (parallel images; climbing-image variant drives highest image to saddle)
  → locate maximum-energy image → refine with dimer/QST/quasi-Newton TS
  search → confirm single imaginary frequency (METHOD-000050).
- **Outputs:** MEP as a series of image geometries + energies; estimated
  activation barrier ΔE‡ (electronic) or ΔG‡ after thermochemistry;
  reaction-coordinate diagram.
- **Accuracy / cost:** barrier quality depends entirely on level of theory
  and image density; typical accuracy ±2–5 kcal/mol for DFT reaction
  barriers `(unverified)`; cost ≈ (number of images) × optimization cost —
  the dominant expense of reaction-path studies.
- **Validation:** endpoint check (reactant/product re-optimized), TS
  frequency check, barrier comparison vs experiment/kinetics (Eyring) or
  benchmark sets.
- **Limitations:** requires *both* endpoints — cannot discover unknown
  pathways; fails for multi-step mechanisms without intermediate states;
  spring constants and kinks can trap images; needs care for bond
  rearrangements (use geodesic interpolation).
- **Cross-references:** D046 (MEP, TS theory); D027 (mechanisms); D026
  (kinetics); METHOD-000052, METHOD-000053, METHOD-000054.

### METHOD-000052 — Transition-State Search: Dimer Method

- **Category:** TS search (single-ended, no endpoints needed for climb)
- **Aliases:** dimer, dimer-TS, minimum mode following variants
- **Purpose:** locate a first-order saddle point (TS) starting from a single
  geometry near the ridge, without specifying reactant/product.
- **Inputs:** starting geometry near expected TS (e.g., from NEB image,
  scan, or intuition); level of theory; dimer orientation parameters.
- **Typical software examples:** ORCA (`%method RunTS` variants and dimer
  implementations), GPAW/ASE-based dimer scripts, QC/dimer packages,
  VASP transition-state tools.
- **Procedure outline:** place dimer on PES → rotate/translate dimer to find
  lowest mode → climb along lowest mode while minimizing the other →
  converge to saddle → verify exactly one imaginary frequency.
- **Outputs:** TS geometry, electronic energy, imaginary frequency of the
  reaction coordinate; optionally intrinsic reaction coordinate (IRC) start.
- **Accuracy / cost:** same level-of-theory accuracy as any TS search;
  cost ~ comparable to a geometry optimization per dimer step but converges
  in tens–hundreds of steps; cheaper than NEB when only the saddle matters
  and endpoints are unknown.
- **Validation:** one imaginary frequency whose eigenvector matches the
  expected reaction coordinate; IRC downhill in both directions reaches
  sensible minima (METHOD-000054).
- **Limitations:** converges to *a* saddle — may not be the lowest-energy
  pathway; sensitive to starting point; can stall on flat/degenerate modes;
  needs a reasonable guess to be useful.
- **Cross-references:** D046; METHOD-000051, METHOD-000053, METHOD-000054.

### METHOD-000053 — Transition-State Search: Quasi-Newton / QST Methods

- **Category:** TS search (double-ended or single-ended)
- **Aliases:** QST2, QST3, STQN, Berny TS, eigenvector-following
- **Purpose:** direct saddle-point optimization using approximate Hessian
  information; QST2/QST3 interpolate between reactant and product guesses.
- **Inputs:** reactant + product optimized geometries (QST2/QST3) or a
  single near-TS guess (STQN/eigenvector-following); level of theory.
- **Typical software examples:** Gaussian (QST2/QST3, STQN, Berny), ORCA
  (`%geom inhess` TS modes, STQN variants), Q-Chem, Psi4.
- **Procedure outline:** construct interpolated/guided initial guess →
  quasi-Newton TS optimization with trust radius → verify single imaginary
  frequency → optionally follow IRC.
- **Outputs:** TS geometry, energy, frequency analysis, reaction-path
  eigenvector.
- **Accuracy / cost:** level-of-theory accuracy; cheap relative to NEB for
  small molecules (no image parallelism needed); QST3 (reactant/product +
  interpolated guess) is often the most robust double-ended variant.
- **Validation:** exactly one imaginary frequency; IRC connects to intended
  reactant/product; benchmark vs NEB for tricky cases.
- **Limitations:** needs good guesses; for large/conformationally complex
  systems NEB or growing-string methods are more reliable; interpolation
  can fail when endpoints differ in bonding topology.
- **Cross-references:** D046; METHOD-000051, METHOD-000052, METHOD-000054.

### METHOD-000054 — Intrinsic Reaction Coordinate (IRC) Calculation

- **Category:** reaction-path analysis
- **Aliases:** IRC, reaction path following, steepest-descent path
- **Purpose:** verify that a located TS connects the intended reactant and
  product minima; trace the minimum-energy path downhill in both directions
  from the saddle.
- **Inputs:** converged TS geometry and Hessian (or numerical Hessian);
  step size/orientation; level of theory.
- **Typical software examples:** Gaussian, ORCA, Q-Chem, Psi4, NWChem.
- **Procedure outline:** diagonalize TS Hessian → take step along reaction
  coordinate in both directions → re-optimize each point perpendicular to
  the path (Euler–PC or GS2-type integrators) → continue until both sides
  reach minima → compare endpoints to known reactant/product geometries.
- **Outputs:** sequence of geometries/energies along the IRC, energy profile
  vs. reaction coordinate, confirmation of connectivity.
- **Accuracy / cost:** path quality equals the underlying PES model;
  cost is typically ~10–50 constrained optimizations per direction.
- **Validation:** both ends must converge to the *intended* minima (not
  unrelated isomers); plot energy profile for sanity.
- **Limitations:** can be slow for flat paths or when the path bifurcates;
  standard IRC follows only one path — valley-ridge inflection/bifurcation
  requires special treatment; does not by itself give rates.
- **Cross-references:** D046; METHOD-000051–000053.

### METHOD-000055 — Solvation Single-Point Correction

- **Category:** solvation / property correction
- **Aliases:** CPCM, SMD, COSMO, conductor-like screening, implicit solvent
  SP, ΔG_solv
- **Purpose:** estimate solvation free energies and solution-phase
  properties by re-evaluating gas-phase geometries/energies with an
  implicit solvent model; add ΔG_solv to gas-phase thermochemistry for
  solution-phase reaction free energies.
- **Inputs:** gas-phase optimized geometry + frequencies (typically);
  solvent identity (dielectric constant, e.g., water ε≈78.4, acetonitrile
  ε≈36); level of theory; choice of implicit model.
- **Typical software examples:** Gaussian (SCRF=SMD/CPCM/IEFPCM), ORCA
  (CPCM, SMD), Q-Chem, Psi4 (PCM variants), xtb (`--alpb`/GBSA variants).
- **Procedure outline:** take gas-phase geometry → single-point with
  implicit solvent → extract ΔG_solv → combine with gas-phase G(T) for
  solution-phase ΔG‡/ΔG_rxn; optionally re-optimize geometry in solvent.
- **Outputs:** solvated electronic energy, ΔG_solv, corrected Gibbs free
  energies; per-species solvation contributions when requested.
- **Accuracy / cost:** SMD-type models give ΔG_solv typically within
  ~1–3 kcal/mol for neutral organics `(unverified)`; worse for ions,
  strong H-bond donors/acceptors, and metals; cost is ~one extra
  single-point (CPCM adds modest overhead; SMD slightly more).
- **Validation:** compare ΔG_solv vs experimental hydration free energies
  (NIST/Bordwell datasets) or explicit-solvent benchmarks; check whether
  geometry re-optimization in solvent is needed (large conformational
  response).
- **Limitations:** implicit models miss explicit H-bond networks, ion
  pairing, and solvent reorganization; explicit solvent (MD/FEP) needed for
  quantitative aqueous free energies; charged species are especially
  sensitive to cavity/radii choices.
- **Cross-references:** D046 (implicit vs explicit solvation);
  D056 (solution thermodynamics); METHOD-000058, METHOD-000061.

### METHOD-000056 — Conformer Search / Conformational Ensemble Generation

- **Category:** structure sampling / ensemble generation
- **Aliases:** CREST, CENSO, RDKit ETKDG + MMFF/UFF, CREST-xTB,
  torsion scan + clustering, GFN2-xTB metadynamics sampling
- **Purpose:** generate a Boltzmann-weighted ensemble of low-energy
  conformers for a flexible molecule — the correct starting point for
  conformationally sensitive properties (NMR, docking, pKa, spectra).
- **Inputs:** molecular graph (SMILES); force field (UFF/MMFF for quick
  search, GFN2-xTB or DFT for refinement); RMSD/energy clustering
  thresholds; implicit solvent if desired; optional experimental
  constraints (NOE, J-couplings).
- **Typical software examples:** CREST (with xTB), RDKit (ETKDGv3 +
  MMFF94/UFF), Omega/OpenEye (commercial), MacroModel/Schrödinger,
  GROMACS + gmx distance geometry for peptides.
- **Procedure outline:** embed 3D candidates (distance geometry or
  systematic torsion enumeration) → MM/FF or semiempirical pre-optimization
  → cluster by RMSD → single-point energies at higher level → Boltzmann
  weighting → optional DFT re-ranking.
- **Outputs:** ranked conformer ensemble with relative free energies
  (kcal/mol or kJ/mol), populations, representative structures.
- **Accuracy / cost:** FF-level searches are cheap but energies are
  qualitative; GFN2-xTB conformational energies typically within a few
  kcal/mol of DFT for drug-like molecules `(unverified)`; DFT re-ranking of
  20–200 conformers is the usual cost/accuracy compromise.
- **Validation:** compare computed ensemble-averaged properties vs NMR/IR
  (see D010, D087–D088); check convergence of Boltzmann weights with
  ensemble size; ensure chiral centers/stereochemistry are preserved
  (D018, D047 standardization).
- **Limitations:** sampling completeness is never guaranteed for highly
  flexible molecules (peptides, macrocycles, sugars); implicit-solvent
  conformational preferences may differ from explicit; macrocyclic ring
  conformations are notoriously undersampled.
- **Cross-references:** D046, D047 (conformer generation); D018; D083
  (bioactive conformations); METHOD-000049, METHOD-000055.

### METHOD-000057 — Molecular Docking

- **Category:** structure-based virtual screening / pose prediction
- **Aliases:** docking, pose prediction, virtual screening (structure-based)
- **Purpose:** predict binding poses and approximate binding affinities of
  ligands in a macromolecular binding site; rank large compound libraries.
- **Inputs:** protein target structure (PDB; protonation/tautomer state,
  cofactors, waters decided); ligand library (SDF/MOL2, e.g., from ZINC,
  ChEMBL, GEOM); box definition around active site; search algorithm
  (systematic/Genetic Algorithm in AutoDock, incremental/GOLD-style,
  Glide SP/XP-style, smina/Vina-style); scoring function.
- **Typical software examples:** AutoDock Vina/smina, GOLD, Glide
  (Schrödinger), AutoDock4, LeDock, GNINA (CNN scoring); RDKit for
  preprocessing.
- **Procedure outline:** prepare receptor (add H, assign charges, define
  grid/box) → prepare ligands (protonate, generate conformers, assign
  charges) → rigid-receptor or flexible-side-chain docking → cluster poses
  → score/rank → optional MM/PBSA or FEP refinement of top hits
  (METHOD-000073).
- **Outputs:** ranked poses (SDF/PDB), docking scores, interaction maps,
  pose RMSD vs crystal ligand when available.
- **Accuracy / cost:** pose prediction success (RMSD < 2 Å) is highly
  target-dependent — typical ~60–80% on well-behaved systems
  `(unverified)`; scoring functions rank-order poorly for absolute
  affinities (±2–4 kcal/mol typical); cost is low enough for millions of
  compounds on GPU/CPU clusters.
- **Validation:** redock crystal ligands (self-docking RMSD), enrich known
  actives vs decoys (ROC-AUC/EF), cross-check top poses with MD
  (METHOD-000059) or FEP (METHOD-000061).
- **Limitations:** rigid-receptor approximation misses induced fit; water
  mediation and receptor flexibility often decisive; scoring ≠ binding
  affinity; false positives are routine — docking is a filter, not a
  predictor of activity.
- **Cross-references:** D046 (docking, scoring functions); D047 (library
  prep); D083 (SBDD); databases ZINC/ChEMBL/GEOM (see
  `comp_chem_databases.md`); METHOD-000056, METHOD-000073.

### METHOD-000058 — Molecular Dynamics: System Setup

- **Category:** MD preprocessing
- **Purpose:** build a simulation-ready molecular system: topology,
  coordinates, box, solvent, ions, and parameter assignment for an MD
  production run.
- **Inputs:** molecular structure(s) — protein (PDB), ligand (SDF),
  membrane/nucleic-acid components; force field choice (AMBER/CHARMM/
  OPLS/OpenFF family — see software_landscape.md); solvent model
  (TIP3P, SPC/E, OPC, etc.); box type/size and padding; ionic strength;
  protonation states at target pH; disulfide/metal coordination decisions.
- **Typical software examples:** GROMACS (`gmx pdb2gmx`, pdb2gmx+acpype/
  ParmEd for ligands), AMBER tools (tleap/antechamber + LEaP), OpenMM
  (OpenMM-Setup / openmmforcefields / openff-toolkit), CHARMM-GUI web
  service, LAMMPS (for nonstandard systems), PACKMOL for packing.
- **Procedure outline:** clean/prep structures → assign protonation and
  termini → parameterize with chosen force field → solvate in periodic box
  → neutralize/add ions to target concentration → energy-minimize
  (steepest descent + conjugate gradient) → verify no bad contacts
  (`gmx energy`, Ramachandran/geometry checks) → equilibration plan
  (NVT then NPT).
- **Outputs:** topology file (`.top`/`.prmtop`/`.psf`), coordinate file
  (`.gro`/`.inpcrd`), MD parameter file (`.mdp`/`.in`/`.xml`), ionized
  solvent box, setup log.
- **Accuracy / cost:** setup cost is minutes–hours; the real cost driver is
  force-field and protonation correctness — a bad setup invalidates the
  entire production run regardless of sampling length.
- **Validation:** check total charge = intended, box density ~1 g/cm³
  after NPT, no overlapping atoms (VDW clashes) after minimization,
  protonation states vs pKa predictors (PROPKA-type tools), ligand
  parameters vs QM reference data when available.
- **Limitations:** force fields cannot describe bond breaking, unusual
  oxidation states, or reactive chemistry; membrane/protein-DNA setups need
  specialized builders; parameter transferability for novel chemotypes is
  a known failure mode (see D046 limitations; D083 for force-field-aware
  SBDD).
- **Cross-references:** D046 (MM/MD); D083; METHOD-000059, METHOD-000060,
  METHOD-000072.

### METHOD-000059 — Molecular Dynamics: Production Simulation

- **Category:** MD execution
- **Purpose:** sample configurational space and time-dependent properties
  (conformational dynamics, diffusion, binding-site flexibility,
  thermodynamic observables) at atomistic resolution.
- **Inputs:** equilibrated system from METHOD-000058; ensemble choice
  (NVT/NPT most common; NVE for dynamics checks); thermostat/barostat
  (V-rescale/Nosé–Hoover + Parrinello–Rahman-type; see program manual);
  timestep (1–4 fs typical with constraints/HMR; larger with virtual
  sites/mass repartitioning); total simulation length (ns–µs depending on
  question); trajectory output frequency.
- **Typical software examples:** GROMACS, AMBER (pmemd.cuda), OpenMM
  (GPU-accelerated), NAMD, LAMMPS, DESRES ecosystem; quantum backends
  (CP2K, VASP) for AIMD.
- **Procedure outline:** short NVT equilibration → NPT equilibration
  (density/pressure convergence) → production NPT → save trajectory +
  energies → (optional) replica-exchange or enhanced sampling for rare
  events → analysis (METHOD-000060).
- **Outputs:** trajectory (`.xtc`/`.dcd`/`.h5`), energy logs, final
  structure; throughput on modern GPUs ~100–500 ns/day for ~100k-atom
  systems with OpenMM/AMBER-class codes `(unverified, hardware-dependent)`.
- **Accuracy / cost:** statistical uncertainty, not force-field error, is
  usually the limiting factor for computed averages; sampling ns–µs costs
  hours–days on a single GPU; mm/µs sampling requires specialized hardware
  (Anton-class) or distributed campaigns.
- **Validation:** energy conservation in NVE test, temperature/pressure
  stability, RMSD/RMSF sanity, comparison of computed NMR/NOE/SAXS vs
  experiment where possible.
- **Limitations:** classical force fields miss polarization, charge
  transfer, bond breaking, and quantum nuclear effects (tunneling,
  zero-point leakage into low barriers); rare events (binding,
  conformational transitions) are undersampled — use enhanced sampling
  (METHOD-000061, METHOD-000062); results are ensemble averages and need
  uncertainty estimates (block averaging).
- **Cross-references:** D046; D052 (ensembles); D083; METHOD-000058,
  METHOD-000060, METHOD-000071, METHOD-000072.

### METHOD-000060 — Molecular Dynamics: Analysis

- **Category:** MD post-processing
- **Purpose:** convert raw trajectories into chemically meaningful
  observables: structural stability, dynamics, interactions, and free
  energies.
- **Inputs:** production trajectory + topology; analysis goals (RMSD,
  RMSF, RDF, hydrogen bonds, SASA, PCA, contact maps, MM/PBSA, umbrella/
  WHAM reweighting).
- **Typical software examples:** GROMACS (`gmx` tools: rms, rmsf, rdf,
  hbond, energy, covar, wham, bar), MDAnalysis, MDTraj, VMD, PyEMMA,
  cpptraj (AmberTools), PLUMED for on-the-fly CVs.
- **Procedure outline:** strip solvent/ions if desired → compute structural
  metrics vs time → block-average for uncertainties → compute interaction
  metrics → (for free energies) reweight or integrate PMF → visualize
  (VMD/PyMOL) representative frames.
- **Outputs:** time series, plots, PMF profiles, contact frequency maps,
  representative structures, quantitative tables with uncertainties.
- **Accuracy / cost:** analysis is cheap relative to production; the
  dominant error is sampling error — always report block-averaged standard
  errors; PMF/bar estimates need overlap diagnostics (MBAR overlap
  matrices).
- **Validation:** convergence checks (running averages plateau),
  consistency between independent replicas, sanity of RDF peaks vs known
  coordination shells, comparison of computed vs experimental observables.
- **Limitations:** garbage-in from poorly equilibrated/short trajectories;
  PMF methods (umbrella, metadynamics, FEP) require careful CV choice and
  reweighting; visualization can mislead without quantitative backing.
- **Cross-references:** D046; METHOD-000059, METHOD-000061, METHOD-000062,
  METHOD-000073.

### METHOD-000061 — Free-Energy Perturbation / Thermodynamic Integration (FEP/TI)

- **Category:** alchemical free-energy calculation
- **Purpose:** compute rigorous (within the force field) free-energy
  differences — binding affinities (ΔG_bind), solvation free energies,
  relative binding free energies (RBFE), pKa shifts — by alchemical
  transformation or integration along a coupling parameter λ.
- **Inputs:** MD topology/topology pair for end states; λ schedule (typically
  8–24 intermediate states per leg, electrostatic + vdW decoupling
  separated); force field with small-molecule parameters (OpenFF/GAFF
  families); restraint scheme for binding-site definition.
- **Typical software examples:** GROMACS + pmx (YeaZ/PMX pipeline), AMBER
  (sander/pmemd + pmx or Boresch restraints), OpenMM + openmmtools,
  Schrödinger FEP+, PMX ecosystem; QM-based FEP (e.g., DFT-based FEP
  methods) for higher accuracy.
- **Procedure outline:** define end states and restraint → run λ-window
  MD simulations (both directions where feasible) → analyze with MBAR/
  BAR or integrate dH/dλ → combine legs → apply standard-state and
  restraint corrections → report ΔΔG with uncertainty.
- **Outputs:** ΔG (kcal/mol or kJ/mol) with statistical uncertainty,
  overlap diagnostics, cycle-closure checks for RBFE networks.
- **Accuracy / cost:** modern RBFE pipelines achieve ~1 kcal/mol RMSD vs
  experiment on curated benchmarks `(unverified)`; absolute binding FEP is
  harder; cost is high — each ligand edge can require ~10–100 GPU-hours
  depending on windows and length.
- **Validation:** MBAR overlap matrix (good phase-space overlap between
  neighbors), forward/reverse hysteresis, thermodynamic cycle closure for
  RBFE networks, comparison vs experimental affinities (ChEMBL/BindingDB
  subsets) — see D047.
- **Limitations:** inherits all classical-FF errors (no polarization,
  fixed charges); slow degrees of freedom (water networks, large
  conformational changes) can bias results; absolute ΔG needs careful
  restraint/standard-state treatment; net-charge changes need finite-size
  corrections.
- **Cross-references:** D046 (alchemical methods, FEP/TI); D083; METHOD-
  000058–000060, METHOD-000073.

### METHOD-000062 — Metadynamics / Enhanced Sampling

- **Category:** enhanced sampling / rare-event MD
- **Aliases:** metadynamics, well-tempered metadynamics, umbrella sampling,
  replica exchange MD (REMD), accelerated MD, steered MD
- **Purpose:** overcome sampling limitations of conventional MD by biasing
  the simulation along chosen collective variables (CVs) to reconstruct
  free-energy surfaces (FES) or accelerate rare events (binding,
  conformational transitions, reactions).
- **Inputs:** MD system from METHOD-000058; choice of CVs (distances, RMSD,
  dihedrals, coordination numbers, path CVs); bias parameters (hill height,
  width, deposition stride; bias factor for well-tempered); optional
  multiple walkers/restarts.
- **Typical software examples:** PLUMED (works with GROMACS, LAMMPS, NAMD,
  OpenMM, CP2K), GROMACS-native expanded-ensemble/REMD, AMBER (`pmemd.cuda`
  REMD, accelerated MD), OpenMM + openmmtools, METADyn suite.
- **Procedure outline:** equilibrate unbiased → define CVs → run
  well-tempered metadynamics or umbrella windows → reconstruct free energy
  (`plumed sum_hills`, MBAR for umbrella) → reweight to unbiased ensemble
  → validate CV choice and convergence.
- **Outputs:** FES/Gibbs free-energy surface along CVs, unbiased
  reweighted distributions, transition rates/pathways (with additional
  analysis), convergence diagnostics.
- **Accuracy / cost:** CV quality dominates accuracy — poor CVs give
  hysteresis and hidden barriers; well-tempered metadynamics converges
  asymptotically but still needs long runs (10–100+ ns typical); cost
  scales with number of CVs and walkers.
- **Validation:** compare forward/reverse (well-tempered) estimates,
  check hysteresis in CV space, reproduce known minima/barriers, test
  sensitivity to CV choice and hill parameters.
- **Limitations:** choosing CVs requires chemical insight (this is the main
  failure mode); high-dimensional CV spaces explode computational cost;
  reweighting amplifies statistical noise; not a black-box method.
- **Cross-references:** D046; D052; METHOD-000059, METHOD-000060, METHOD-000061.

### METHOD-000063 — QM/MM Setup and Simulation

- **Category:** hybrid multiscale modeling
- **Purpose:** treat a chemically active region (reaction center, active
  site, chromophore) at QM level while the surrounding environment is
  modeled at MM level — combining electronic accuracy where it matters
  with MM efficiency for the bulk.
- **Inputs:** full system structure; QM region definition (atoms/bonds);
  QM method (DFT functional/basis, or semiempirical/ML potential);
  MM force field for environment; QM/MM coupling scheme (mechanical
  embedding vs electrostatic embedding; link atoms/bonds for covalent
  boundaries); boundary treatment; solvent/ions if explicit.
- **Typical software examples:** CP2K (Quickstep, widely used for
  condensed-phase QM/MM), ORCA+external MM, Q-Chem, AMBER (QM/MM via
  sander/pmemd or external interfaces), GROMACS (via CP2K or i-Pi
  interface), OpenMM (QiMM), LAMMPS (fix qmmm), Tinker-HP.
- **Procedure outline:** prepare MM system → carve QM region → define
  link atoms/capping if needed → assign charges/multiplicity to QM region
  → choose embedding (electrostatic embedding standard) → equilibrate →
  run QM/MM MD or geometry optimization → analyze QM region observables
  (energies, charges, spin, spectra via snapshot averaging).
- **Outputs:** total energies (QM + MM + coupling), QM-region properties
  (spin densities, charges, spectra), trajectories of QM-region
  coordinates; electronic structure data at each frame when stored.
- **Accuracy / cost:** accuracy ≈ QM method for the region (electrostatic
  embedding adds polarization response of environment); cost is dominated
  by QM part — DFT/MM MD is typically ~10–100× slower than pure MM, so
  practical QM/MM MD runs are ~10–100 ps vs µs for MM `(unverified)`;
  semiempirical QM/MM is ~10× cheaper but less accurate.
- **Validation:** check QM-region charge conservation, boundary artifacts
  (link-atom effects), compare QM/MM optimized geometries vs full-QM on
  small analogs, test sensitivity to QM-region size and embedding scheme.
- **Limitations:** QM/MM boundary artifacts for covalent linkages;
  charge transfer across boundary is approximate in mechanical embedding;
  sampling is severely limited by QM cost; force-field quality still
  matters for the MM bulk.
- **Cross-references:** D046 (QM/MM); D083 (enzyme QM/MM studies);
  METHOD-000058–000060, METHOD-000070.

### METHOD-000064 — Basis-Set Extrapolation to the Complete Basis Set (CBS) Limit

- **Category:** QM energy refinement
- **Aliases:** CBS extrapolation, basis-set limit, two-point/three-point
  extrapolation
- **Purpose:** estimate the basis-set-limit energy (infinite basis) from
  calculations at tractable basis-set sizes — removes the largest source
  of basis-set error without computing the full CBS directly.
- **Inputs:** energies computed at a series of systematically improvable
  basis sets (e.g., def2-TZVP, def2-QZVP or cc-pVTZ, cc-pVQZ, cc-pV5Z);
  chosen extrapolation formula (e.g., Helgaker two-point E(L) = E_CBS +
  A·L⁻³ for correlation, or Karton–Martin three-point forms); the
  method/basis must be consistent across points.
- **Typical software examples:** any QM code (ORCA, Gaussian, Q-Chem,
  Psi4, NWChem) — extrapolation is done post hoc in scripts/notebooks;
  Psi4 has `corl` extrapolation utilities; CFOUR for high-order coupled
  cluster.
- **Procedure outline:** run single-point energies (or optimizations) at
  each basis size → apply chosen extrapolation formula pairwise/three-point
  → report E_CBS ± convergence estimate → optionally combine with ZPE and
  thermal corrections.
- **Outputs:** CBS-limit electronic energy, extrapolation diagnostics
  (convergence with basis size), per-method/per-geometry energies.
- **Accuracy / cost:** well-chosen extrapolations recover CBS energies to
  ~0.1–1 kcal/mol for atomization/reaction energies `(unverified)`; cost
  is dominated by the largest basis set (QZ/5Z) — often 10–100× the TZ
  cost; extrapolation only valid for correlation-consistent or
  systematically convergent basis families.
- **Validation:** test extrapolation on systems with known CBS benchmarks
  (GMTKN55, W4-11, HEAT datasets); check stability of extrapolated value
  across different formula choices and basis truncations.
- **Limitations:** only works for correlation-consistent basis families;
  extrapolated energies still carry method error (functional, missing
  dispersion, relativistic effects); cannot fix wrong physics — CBS does
  not mean accurate, just basis-set-converged.
- **Cross-references:** D046 (basis sets, CBS); D007; METHOD-000065,
  METHOD-000066.

### METHOD-000065 — Composite Thermochemical Methods (G4, CBS-QB3, W1/W2/W4)

- **Category:** high-accuracy thermochemistry
- **Aliases:** G4, G4(MP2), CBS-QB3, CBS-APNO, W1, W2, W3, W4, HEAT
- **Purpose:** compute near-chemical-accuracy atomization energies,
  reaction enthalpies, and heats of formation (~1 kcal/mol or better) by
  combining multiple levels of theory, extrapolations, and empirical
  corrections — the gold standard for thermochemical benchmarking.
- **Inputs:** molecular geometry (typically B3LYP/6-31G(2df,p)-optimized
  or specified); atoms for atomization energies; optional isodesmic/
  homodesmotic reaction schemes for larger molecules.
- **Typical software examples:** Gaussian (G4/G4MP2/CBS-QB3 built-in),
  ORCA (G4MP2, composite variants), Q-Chem, Molpro (W1/W2), CFOUR (HEAT,
  W4 theory); CFOUR is the reference code for W-theory/HEAT-style work.
- **Procedure outline:** (program-defined composite recipe) optimize at
  low level → high-level single points (CCSD(T)/CBS or similar) → basis
  extrapolation → core-valence, scalar relativistic, spin-orbit, ZPVE,
  and empirical corrections → assemble total atomization/reaction energy.
- **Outputs:** atomization energy, heat of formation (via atomic
  references), reaction enthalpies/energies, component breakdown
  (SCF, CCSD(T), corrections).
- **Accuracy / cost:** G4-type methods achieve ~1 kcal/mol mean absolute
  deviation on the G3/99 set `(unverified)`; W4/HEAT achieve "sub-kJ/mol"
  for small molecules; cost ranges from hours (G4MP2 on small organics)
  to days-weeks (W4/HEAT on ~10-atom systems) — practical only for
  thermochemical benchmarking and calibration, not production screening.
- **Validation:** performance on G3/99, G4/05, W4-11, HEAT datasets;
  internal consistency of component contributions; comparison vs
  experiment for heats of formation (NIST CCCBDB — see
  `comp_chem_databases.md`).
- **Limitations:** restricted to small molecules (≤~15–20 heavy atoms for
  W4; G4 feasible to ~30–50); inherits limitations of underlying CCSD(T)
  (no strong multireference character); expensive — never a screening
  tool; requires careful treatment of atoms/molecules with large
  multireference character or unusual bonding.
- **Cross-references:** D046 (composite methods); D007; METHOD-000064,
  METHOD-000066.

### METHOD-000066 — DFT Functional Selection and Validation

- **Category:** QM method selection / benchmarking
- **Aliases:** functional benchmarking, method selection, Jacob's ladder
  navigation
- **Purpose:** choose an appropriate density-functional approximation for
  the chemical problem — balancing accuracy for the target property
  (thermochemistry, kinetics, structures, noncovalent interactions,
  spectroscopy) against computational cost.
- **Inputs:** target property and chemical class; system size; required
  accuracy; benchmark dataset relevant to the problem (GMTKN55, S66,
  MGCDB84, TAE140, BH76 barrier sets, etc.); hardware budget.
- **Typical software examples:** any DFT code — functional choice is
  software-independent; ORCA/Gaussian/Q-Chem/Psi4 all ship extensive
  functional libraries; Psi4 + `psi4/pytest` ecosystem for benchmarking.
- **Procedure outline:** define property → shortlist functionals by rung
  (LDA → GGA → meta-GGA → hybrid → range-separated hybrid → double-hybrid
  → dispersion-corrected variants) → test on relevant benchmark subset →
  check known failure modes (self-interaction, dispersion, transition
  metals, charge transfer, multireference) → select with documented
  justification.
- **Outputs:** functional recommendation + benchmark statistics
  (MAE/MSE vs reference), basis-set pairing, known caveats; optionally a
  small validation set of the user's own test cases.
- **Accuracy / cost:** "best" functional is property-dependent — no single
  functional is best for everything; typical hierarchy (unverified):
  ωB97X-V, ωB97M-V, r²SCAN-3c, PBE0-D4, B3LYP-D3(BJ) are strong general
  choices; double hybrids (B2PLYP-D3, DSD-PBEP86) are accurate but
  expensive; cost scales from ~HF-like (GGAs) to ~10–100× (double hybrids).
- **Validation:** benchmark on chemically similar systems, not just
  general sets; check sensitivity of conclusions to functional choice
  (run 2–3 candidates); verify against experiment where available.
- **Limitations:** DFT is formally exact only for ground-state electron
  density — excited states need TD-DFT/other methods; strong correlation
  (bond breaking, diradicals, transition-metal spin states) can defeat any
  single functional; dispersion must be added explicitly (D3/D4, VV10)
  for noncovalent systems.
- **Cross-references:** D046 (Jacob's ladder, functional classes);
  D007; METHOD-000064, METHOD-000065.

### METHOD-000067 — Periodic Boundary Conditions and Plane-Wave DFT Setup

- **Category:** condensed-phase QM setup
- **Aliases:** PBC, periodic DFT, plane-wave, PAW/pseudopotential,
  k-point sampling
- **Purpose:** model extended systems (crystals, slabs, surfaces,
  liquids, interfaces) by tiling a unit cell periodically; use plane-wave
  basis sets (efficient for periodic systems) with pseudopotentials.
- **Inputs:** crystal structure (CIF, e.g., from Materials Project,
  AFLOW, OQMD — see `comp_chem_databases.md`); cell parameters;
  exchange-correlation functional; plane-wave cutoff (E_cut, ~400–800 eV
  typical for PAW potentials `(unverified)`); k-point mesh (Monkhorst–
  Pack); smearing scheme for metals; optional Hubbard U / DFT+U for
  correlated oxides.
- **Typical software examples:** VASP (the de facto standard for periodic
  DFT), Quantum ESPRESSO (open-source), ABINIT, CASTEP, CP2K (GPW/Quickstep
  for hybrid functionals on periodic systems), FHI-aims (numeric atom
  orbitals alternative), GPAW.
- **Procedure outline:** obtain/relax structure → choose functional +
  pseudopotential set → set E_cut and k-mesh (test convergence:
  E_cut, k-density, smearing) → SCF convergence → ionic relaxation
  (optimize cell + positions) → compute target property (energy, band
  structure, DOS, forces, phonons, dielectric, catalytic intermediates).
- **Outputs:** total energies, forces, stress tensor, band structure,
  DOS, relaxed lattice parameters, density/electron density, phonon
  spectra, reaction energies on surfaces.
- **Accuracy / cost:** accuracy depends on functional (PBE misses band
  gaps; HSE06 improves but costs ~10–100×); cost scales with number of
  k-points × plane waves × bands — typical production runs take hours to
  days on HPC for ~100–500 atom cells `(unverified)`; hybrid functionals
  and GW are progressively more expensive.
- **Validation:** convergence tests (E_cut, k-mesh, smearing), compare
  lattice parameters/bulk moduli vs experiment, benchmark functional on
  known materials (Materials Project data), check magnetic ordering and
  charge states for transition-metal oxides.
- **Limitations:** PBE-family functionals systematically underestimate
  band gaps and over-delocalize electrons; van der Waals interactions
  need explicit corrections; strongly correlated systems may require
  DFT+U or beyond-DFT methods; charged defects need careful
  electrostatic corrections; finite-size effects persist for defects,
  polar surfaces, and charged systems.
- **Cross-references:** D046 (periodic systems, plane waves);
  D015 (solid-state inorganic); D038/D070 (materials); databases
  (Materials Project, AFLOW, OQMD) in `comp_chem_databases.md`;
  METHOD-000066.

### METHOD-000068 — Machine-Learned Interatomic Potential: Training

- **Category:** ML for atomistic simulation
- **Aliases:** MLIP training, neural network potential, message-passing
  neural network (MPNN), kernel methods (GAP/SOAP), equivariant networks
  (NequIP, MACE, Allegro), ANI, OrbNet
- **Purpose:** learn a fast surrogate of the QM PES from QM reference data
  so that MD/geometry optimization can run at ~MM cost with near-QM
  accuracy — enabling long simulations, large systems, and high-throughput
  screening.
- **Inputs:** QM training dataset — energies, forces (and optionally
  stresses, charges, dipoles) computed at a defined level of theory
  (e.g., DFT functional/basis, or CCSD(T) for small molecules); reference
  structures spanning the relevant chemical/configurational space
  (equilibrium, distorted, reactive, solvated as needed); chosen
  architecture (SchNet/PhysNet/NequIP/MACE/GAP/ANI-style); train/val/test
  splits.
- **Typical software examples:** NequIP, MACE, Allegro, SchNetPack,
  torchmd-net, ANI (TorchANI), e3nn-based models, GAP (QUIP/gpumd),
  DeePMD-kit, sGDML, AIMNet; data from `comp_chem_databases.md` datasets
  (QM9, ANI-1x, transition1x, SPICE, OMol25, etc.).
- **Procedure outline:** curate/clean QM dataset → featurize (local
  environment descriptors or message passing) → train with energy + force
  loss (forces usually weighted higher) → validate on held-out test set →
  check extrapolation behavior → deploy for MD/optimization (via
  LAMMPS/OpenMM/GROMACS interfaces, or native engines).
- **Outputs:** trained potential file (weights/parameters), training
  curves, validation metrics (energy MAE in meV/atom or kcal/mol, force
  MAE in eV/Å or kcal/mol/Å), uncertainty estimates where available.
- **Accuracy / cost:** in-distribution accuracy can reach ~meV/atom
  energies and ~0.05–0.2 eV/Å forces for well-sampled systems
  `(unverified)`; inference is ~10–1000× faster than DFT, approaching MM
  speed for small models; training cost ranges from hours (small MLPs)
  to GPU-days (large equivariant models on ~10⁵–10⁶ structures).
- **Validation:** held-out test-set errors; comparison of MLIP-optimized
  geometries/MD properties vs QM reference on independent trajectories;
  check for catastrophic extrapolation outside training domain (use
  ensemble disagreement or query-by-committee).
- **Limitations:** no guarantee outside training distribution — MLIPs
  silently fail on unseen chemistry; training data generation is itself
  the expensive QM bottleneck (active learning helps); long-range
  electrostatics and charge transfer are hard for local models; transfer
  between elements/conditions requires retraining or foundation models.
- **Cross-references:** D046 (ML potentials); D099 (AI for chemistry);
  D047; datasets in `comp_chem_databases.md`; METHOD-000069, METHOD-000059.

### METHOD-000069 — Machine-Learned Potential: Inference and Simulation

- **Category:** ML-accelerated atomistic simulation
- **Purpose:** deploy a trained MLIP for geometry optimization, MD, Monte
  Carlo, or property prediction at near-QM accuracy at near-MM cost.
- **Inputs:** trained MLIP (METHOD-000068); system structure(s); chosen
  engine/integration (LAMMPS `pair_style` plugins, OpenMM forces, ASE
  calculators, i-PI for path-integral/quantum-nuclear effects); MD
  parameters (timestep, ensemble, length); uncertainty monitoring if
  available.
- **Typical software examples:** LAMMPS (ML-IAP package: NequIP, MACE,
  Allegro, SNAP), OpenMM (TorchMD-Net, custom forces), ASE + any
  calculator, GROMACS via external interfaces, i-PI (MLP + quantum
  nuclei), SchNetPack for small-molecule properties.
- **Procedure outline:** load MLIP → verify it reproduces QM reference on
  a few test geometries → run MD/optimization → monitor energy
  conservation and any uncertainty metrics → flag frames outside
  training domain → (optional) retrain/extend with new QM data
  (active learning loop back to METHOD-000068).
- **Outputs:** trajectories/optimized geometries with MLIP energies and
  forces; property predictions (energies, forces, stress, spectra via
  snapshots); uncertainty flags.
- **Accuracy / cost:** accuracy is bounded by training-set quality and
  coverage — treat MLIP results as "QM-like within domain, unknown outside";
  cost ~MM-level (ns–µs/day depending on model size and hardware), enabling
  sampling inaccessible to ab initio MD.
- **Validation:** reproduce known experimental/QM benchmarks (lattice
  constants, vibrational frequencies, reaction barriers, RDFs); check
  energy drift in NVE; monitor extrapolation warnings; validate key
  findings with spot-check QM calculations.
- **Limitations:** silent extrapolation failures; cannot describe chemistry
  absent from training data (new elements, new bonding motifs, extreme
  conditions); MLIPs are interpolative — they do not obey conservation
  laws exactly unless constrained by architecture.
- **Cross-references:** D046; D099; METHOD-000068, METHOD-000059, METHOD-000060.

### METHOD-000070 — Potential Energy Surface Scan / Relaxed Scan

- **Category:** QM reaction-path exploration
- **Aliases:** relaxed scan, coordinate driving, scan, PES scan, mapping
- **Purpose:** map the energy profile along one or more internal
  coordinates (bond distance, angle, dihedral, intermolecular separation)
  to locate barriers, minima, and reaction channels — the simplest form of
  reaction-path exploration when NEB endpoints are unknown.
- **Inputs:** initial geometry; scan coordinate(s) and range/step (e.g.,
  distance 1.0–3.0 Å in 0.1 Å steps); which coordinates are constrained
  vs relaxed; level of theory; optional implicit solvent.
- **Typical software examples:** Gaussian (`scan` keyword), ORCA
  (constrained optimization via input constraints), Q-Chem, Psi4,
  xTB (cheap scans for scouting).
- **Procedure outline:** define scan grid → at each point constrain the
  scan coordinate(s) and optimize all others → collect energies → plot
  E vs coordinate → identify minima/maxima → optionally refine TS near
  maxima (METHOD-000052/000053) or connect minima via NEB (METHOD-000051).
- **Outputs:** energy profile (table/plot), constrained geometries at each
  point, estimated barrier heights from the scan, candidate TS/ minima
  for refinement.
- **Accuracy / cost:** scan accuracy = level-of-theory accuracy; cost is
  (# scan points) × (constrained optimization cost) — scans are cheap with
  semiempirical/DFT-TZ and expensive with hybrids on large systems;
  multi-dimensional scans grow combinatorially.
- **Validation:** check that unconstrained degrees of freedom relaxed
  properly at each point; verify scan endpoints match known minima;
  refine any maximum with a proper TS search before reporting barriers.
- **Limitations:** one coordinate at a time misses coupled motions;
  constrained optimizations can fall into unexpected minima; scans give
  upper-bound barriers (true MEP is lower); not a substitute for NEB/IRC
  when the path is unknown.
- **Cross-references:** D046; METHOD-000049, METHOD-000051–000054,
  METHOD-000066.

### METHOD-000071 — Ab Initio / Born–Oppenheimer Molecular Dynamics (AIMD)
- **Category:** first-principles MD
- **Aliases:** AIMD, Born–Oppenheimer MD, Car–Parrinello MD (related),
  i-PI
- **Purpose:** simulate nuclear motion on the *ab initio* PES — capturing
  bond breaking/forming, proton transfer, charge transfer, and electronic
  excitations that classical force fields cannot describe.
- **Inputs:** initial structure(s) + velocities (Maxwell–Boltzmann at
  target T); QM method (DFT functional/basis or semiempirical/xTB for
  speed); cell/solvent if periodic; timestep (~0.5–1 fs typical for AIMD
  with H mass constraints or ~0.25 fs unconstrained); simulation length
  (~10–100 ps typical); thermostat (NVT/NPT).
- **Typical software examples:** CP2K (Quickstep, most common for
  condensed-phase AIMD), Quantum ESPRESSO (Car–Parrinello), VASP (MD
  module), ORCA (MD module), i-PI (path-integral + any QM backend),
  GPAW, FHI-aims; xTB-based "GFN-FF/xtb MD" as cheap semiempirical
  alternative.
- **Procedure outline:** prepare system → equilibrate briefly → run BO
  dynamics (SCF at each step or along trajectory) → analyze nuclear
  trajectories + electronic observables (energies, charges, spin,
  dipoles, spectra via snapshots) → compute time-correlation functions.
- **Outputs:** nuclear trajectories, electronic energies/forces per step,
  time series of electronic properties, diffusion coefficients, RDFs,
  reaction events observed, spectroscopic estimates via snapshot
  averaging.
- **Accuracy / cost:** accuracy = QM method accuracy (functional choice
  critical — see METHOD-000066); cost is ~100–1000× MM MD — AIMD runs
  are typically ps–10s of ps, not ns/µs; semiempirical AIMD (xTB, DFTB)
  extends reach to ~ns at reduced accuracy.
- **Validation:** energy conservation in NVE, SCF convergence per step,
  comparison of RDFs/structural properties vs experiment or MM
  benchmarks, functional benchmarking on the specific chemistry.
- **Limitations:** severe timescale limitation (ps–10s ps); DFT
  functional errors directly propagate to dynamics; SCF convergence
  failures can crash runs; nuclear quantum effects require path-integral
  methods (i-PI); not practical for large biomolecular systems without
  QM/MM.
- **Cross-references:** D046 (AIMD, BO approximation); D030 (photochemistry
  dynamics); D052; METHOD-000058–000060, METHOD-000063.

### METHOD-000072 — QM/MM Molecular Dynamics

- **Category:** hybrid QM/MM dynamics
- **Purpose:** run dynamics where a reactive/active region is treated at
  QM level and the rest at MM — extending AIMD to biomolecular or
  condensed-phase systems by localizing the expensive QM treatment.
- **Inputs:** MM system (METHOD-000058); QM region atoms + method
  (DFT/SE/MLIP); embedding scheme; link atoms if covalent boundary;
  thermostat/barostat; timestep (~0.5–1 fs, limited by QM part); length
  (~10–100 ps typical).
- **Typical software examples:** CP2K (most common for condensed-phase
  QM/MM MD), AMBER (QM/MM via sander/pmemd or external), GROMACS+CP2K or
  i-Pi, OpenMM (QiMM), LAMMPS (fix qmmm), Tinker-HP.
- **Procedure outline:** build QM/MM system → equilibrate MM region →
  run QM/MM MD → analyze QM-region observables (reaction coordinates,
  proton transfers, charges, spectra via snapshots) → optionally compute
  PMF along QM-region CVs.
- **Outputs:** trajectories of QM region + environment, electronic
  properties per frame, reaction free-energy profiles when combined with
  enhanced sampling, spectroscopic predictions.
- **Accuracy / cost:** QM accuracy for the region, MM for bulk; cost is
  ~10–100× pure MM MD — typical runs ~10–100 ps; semiempirical QM/MM
  (xTB, DFTB) reaches ~ns at reduced accuracy.
- **Validation:** QM-region charge/multiplicity stability, boundary
  artifacts, comparison of QM/MM vs full-QM on truncated model systems,
  convergence of QM-region properties with simulation length.
- **Limitations:** QM cost still limits sampling; boundary/link-atom
  artifacts; charge transfer across boundary approximate in mechanical
  embedding; force-field errors in MM bulk persist.
- **Cross-references:** D046 (QM/MM); D083 (enzyme mechanisms); METHOD-
  000063, METHOD-000071.

### METHOD-000073 — MM/PBSA–GBSA Binding Free-Energy Estimate

- **Category:** approximate binding free energy
- **Aliases:** MM/PBSA, MM/GBSA, end-point free energy, LIE (linear
  interaction energy)
- **Purpose:** estimate protein–ligand (or other host–guest) binding
  affinities from MD snapshots using molecular mechanics energies plus a
  continuum-solvent correction — a fast, approximate alternative to FEP.
- **Inputs:** MD trajectories of the complex (and often the apo protein);
  snapshots sampled at intervals; force field; Poisson–Boltzmann or
  generalized-Born solvation model; entropy correction scheme (normal-mode
  analysis or interaction-entropy approximations).
- **Typical software examples:** AmberTools `MMPBSA.py`, GROMACS+APBS or
  g_mmpbsa, OpenMM-based scripts, Schrödinger Prime MM-GBSA, gmx_MMPBSA;
  LIE variants in custom scripts.
- **Procedure outline:** run complex MD → extract snapshots → compute
  gas-phase MM energy terms (vdW + electrostatic) for complex, receptor,
  ligand → add polar solvation (PB or GB) and nonpolar terms → compute
  entropy correction → ΔG_bind = ΔE_MM + ΔG_solv − TΔS → average over
  snapshots.
- **Outputs:** ΔG_bind (kcal/mol or kJ/mol) with standard error, energy
  decomposition (per-residue/per-term), ranked ligand affinities.
- **Accuracy / cost:** typical accuracy ±2–4 kcal/mol vs experiment — good
  for *ranking* congeneric series, poor for absolute affinities
  `(unverified)`; cost is negligible compared to the MD itself (minutes
  per snapshot set on CPU).
- **Validation:** compare rankings vs FEP or experiment on a reference
  set; check convergence with snapshot count; test sensitivity to
  entropy-correction scheme.
- **Limitations:** single-trajectory or limited-ensemble approximation
  misses conformational reorganization; entropy estimates are the weakest
  link; continuum solvation misses explicit water networks; known to
  fail for charged ligands, large conformational changes, and
  metalloproteins.
- **Cross-references:** D046 (end-point free energy); D083; METHOD-
  000059, METHOD-000060, METHOD-000061, METHOD-000057.
