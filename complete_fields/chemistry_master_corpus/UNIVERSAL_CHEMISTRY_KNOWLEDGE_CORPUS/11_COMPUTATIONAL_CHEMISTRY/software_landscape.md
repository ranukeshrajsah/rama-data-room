---
title: "Computational Chemistry Archive — Software Landscape"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/11_COMPUTATIONAL_CHEMISTRY/software_landscape.md
document_type: document
last_reviewed: 2026-11-24
---
# Computational Chemistry Archive — Software Landscape
- Archive ID: COMP-SW (reference note)
- Authoring agent: F1
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: brief comparison of major quantum-chemistry and molecular-
  dynamics packages — license, methods supported, typical use cases.
- Companion files: `comp_chem_methods.md`, `comp_chem_databases.md`.
- General rule: license terms and version numbers change frequently.
  **License and version details marked `(unverified)` should be checked
  against the official project site before commercial or redistribution
  use.** Package names are examples for the workflows in
  `comp_chem_methods.md`; no endorsement implied.







## Quantum chemistry (QM) packages

| Package | License (unverified) | Methods / strengths | Typical use |
|---|---|---|---|
| **ORCA** | Free for academic use; commercial license required (unverified) | Very broad: HF, DFT (incl. range-separated hybrids, double hybrids), MP2, CCSD(T), DLPNO-CCSD(T), CASSCF/CASPT2, semiempirical; geometry opt, TS search, IRC, solvation (CPCM/SMD), MD module, QM/MM interfaces | General-purpose molecular QM — the most common "workhorse" for organic/organometallic thermochemistry, kinetics, spectroscopy |
| **Gaussian** | Commercial (license required) | HF, DFT, MP2, CCSD(T), CIS/TD-DFT, ONIOM, SCRF solvation, composite methods (G4, CBS-QB3, W1) | Industry/academic standard for small–medium molecules; thermochemistry, spectra, reaction paths |
| **Q-Chem** | Free for academic use; commercial license (unverified) | HF, DFT, coupled cluster (incl. EOM-CC for excited states), ADC, multireference methods, implicit solvation, QM/MM, ADMM | Excited states, multireference, large QM/MM, periodic-boundary DFT (for surfaces/liquids) |
| **Psi4** | Open source (BSD-style, unverified) | HF, DFT, MP2, CCSD(T), EOM-CC, ADC, CASSCF, solvation (PCM/CPCM/SMD), response properties, Python-driven workflows | Open-source QC for thermochemistry, spectroscopy, method development; excellent for scripting/automation |
| **NWChem** | Open source (unverified) | HF, DFT, CC, multireference, plane-wave DFT, QM/MM, plane-wave periodic DFT, massive parallelism | Large-scale QM, periodic systems, leadership-class HPC runs |
| **xTB / GFN methods** | Open source (LGPL/GPL-family, unverified) | Semiempirical tight-binding (GFN0-xTB → GFN2-xTB), GFN-FF force field, CREST conformer search, metadynamics | Ultra-fast screening, conformer ensembles, reaction scouting, semiempirical MD |
| **CP2K** | Open source (GPL, unverified) | DFT (GPW/Quickstep), hybrid functionals for periodic systems, QM/MM, AIMD, metadynamics | Condensed-phase AIMD and QM/MM — the standard for periodic/hybrid simulations |
| **Molpro** | Commercial (license required) | High-level coupled cluster, MRCI, explicitly correlated methods, W1/W2 theory | Benchmark thermochemistry, spectroscopy benchmarks |
| **CFOUR** | Free for academic use (unverified) | Coupled-cluster methods, W4 theory, HEAT, high-order correlation | Gold-standard thermochemistry (W4/HEAT) and spectroscopic constants |
| **Turbomole** | Commercial (unverified) | DFT, RI-J/K approximations, TD-DFT, CC, very fast for large molecules | Fast DFT for large organic/organometallic systems |
| **FHI-aims** | Free for academic use (unverified) | Numeric atom-centered orbitals, all-electron + PAW, hybrid DFT, GW, BSE | All-electron periodic + molecular DFT, spectroscopy, surfaces |

## Periodic / plane-wave DFT packages

| Package | License (unverified) | Methods / strengths | Typical use |
|---|---|---|---|
| **VASP** | Commercial (license required) | Plane-wave PAW DFT, hybrid functionals (HSE), GW, BSE, phonons, MD module, VTST | De facto standard for periodic materials — surfaces, catalysis, batteries, bulk properties |
| **Quantum ESPRESSO** | Open source (GPL, unverified) | Plane-wave pseudopotential DFT, hybrid functionals, GW, DFPT phonons, Car–Parrinello MD | Open-source periodic DFT, phonons, response properties, surface science |
| **ABINIT** | Open source (GPL, unverified) | Plane-wave DFT, DFPT, GW, BSE, TD-DFT | Materials properties, spectroscopy, dielectric response |
| **CASTEP** | Commercial (unverified) | Plane-wave pseudopotential DFT, hybrid, GW, TD-DFT, phonons | Materials and surfaces, commercial alternative to VASP |
| **GPAW** | Open source (GPL, unverified) | Real-space grid DFT, PAW, hybrid functionals, GW, electrochemistry tools | Flexible grid-based DFT, Python-driven workflows |
| **SIESTA/BigDFT/FLOW** | Open source (various, unverified) | Numeric atom-orbital / wavelet / real-space DFT | Alternative basis approaches for periodic systems |

## Molecular mechanics / molecular dynamics packages

| Package | License (unverified) | Methods / strengths | Typical use |
|---|---|---|---|
| **GROMACS** | Open source (LGPL, unverified) | Classical MD (AMBER/CHARMM/OPLS/OpenFF-compatible force fields via conversion), enhanced sampling, free-energy tools (PMX, AWH), GPU-optimized | Most widely used MD for biomolecules and materials; excellent performance |
| **AMBER (pmemd/sander + AmberTools)** | AmberTools open source; pmemd commercial-ish licensing varies (unverified) | Classical MD, QM/MM, FEP/TI (pmx, Boresch restraints), implicit-solvent GB/PB, constant pH | Biomolecular simulation, binding free energies, FEP pipelines |
| **OpenMM** | Open source (MIT/LGPL-style, unverified) | Classical MD + custom forces, QM/MM via interfaces, MLIP forces, path-integral MD, GPU/CPU portable | Flexible Python-driven MD; MLIP deployment; multi-platform simulation |
| **LAMMPS** | Open source (GPL, unverified) | Classical + reactive (ReaxFF) + MLIP potentials, huge feature set, materials focus | Materials, polymers, reactive chemistry, MLIP inference at scale |
| **NAMD** | Free for academic use (unverified) | Classical MD, QM/MM (via interfaces), massive scaling on supercomputers | Very large biomolecular systems, petascale runs |
| **CHARMM** | Free for academic use; commercial license (unverified) | Classical MD, free-energy methods, implicit solvent, extensive biomolecular force fields | Biomolecular simulation, free-energy perturbation |
| **DESRES/OpenMM ecosystem** | Mixed open source (unverified) | Distributed ENSEMBLE-driven MD for drug discovery | Pharma-scale conformational sampling |

## ML-potential / ML-for-chemistry frameworks

| Package | License (unverified) | Methods / strengths | Typical use |
|---|---|---|---|
| **NequIP / MACE / Allegro** | Open source (various, unverified) | E(3)-equivariant message-passing networks for interatomic potentials | State-of-the-art MLIPs for molecules, materials, surfaces |
| **SchNetPack / TorchMD-Net / AIMNet** | Open source (unverified) | Continuous-filter / Transformer / other architectures for molecular ML | MLIP training/inference, property prediction |
| **ANI (TorchANI)** | Open source (unverified) | ANI neural-network potentials (ANI-1x/2x/1ccx lineage) | Fast organic-molecule energies/forces |
| **DeepMD-kit** | Open source (LGPL/GPL, unverified) | Deepset/DeePMD potentials, interface to LAMMPS/i-PI/AMBER | Production MLIP training + deployment |
| **GAP/QUIP/gpumd** | Open source (unverified) | Gaussian Approximation Potentials, SOAP descriptors | Kernel-based MLIPs, small-to-medium datasets |
| **sGDML** | Open source (unverified) | Symmetric gradient-domain ML for small molecules | MD17/MD22-style benchmarks, small-molecule dynamics |
| **e3nn / fairchem (FAIRChem) / OrbModels** | Open source (various, unverified) | Foundation-model potentials (UMA, OrbNet, MACE-MP-0, SevenNet, ORB) | Off-the-shelf general-purpose MLIPs covering broad chemistry |
| **ASE** | Open source (LGPL, unverified) | Atomistic Simulation Environment — calculator interface | Glue layer connecting any QM/ML potential to MD/optimization workflows |

## Docking / cheminformatics tools (for context)

| Package | License (unverified) | Typical use |
|---|---|---|
| **AutoDock Vina / smina** | Open source (Apache/GPL-family, unverified) | Fast docking and virtual screening |
| **GOLD** | Commercial (CCDC, license required) | Flexible docking, GOLDscore |
| **Glide** | Commercial (Schrödinger) | SP/XP docking, MM-GBSA |
| **RDKit** | Open source (BSD, unverified) | Cheminformatics core — conformers, fingerprints, ML descriptors |
| **OpenFF / Open Babel / ParmEd / tleap** | Mixed open source | Force-field parameterization, format conversion, system building |

## Quick guidance (non-normative)

- **Small-molecule thermochemistry/kinetics/spectra:** ORCA or Gaussian
  for routine DFT + composite/CC checks; Psi4 for open-source workflows.
- **Excited states/multireference:** Q-Chem, ORCA, Molpro, CFOUR.
- **Periodic materials:** VASP (commercial) or Quantum ESPRESSO/CP2K/
  FHI-aims (open source) depending on hybrid-functional needs.
- **Biomolecular MD/FEP:** GROMACS+pmx, AMBER, OpenMM; CHARMM for
  specialized free-energy work.
- **Reactive/large-scale MD:** LAMMPS (+ReaxFF or MLIP), CP2K for
  AIMD/QM-MM.
- **ML potentials:** NequIP/MACE/Allegro for custom training; OrbNet/
  UMA/SevenNet/MACE-MP-0-style foundation models for quick inference;
  always validate against QM reference on your chemistry.
- **Screening/conformers:** xTB+CREST for cheap ensembles; RDKit+MMFF
  for quick 3D; docking with Vina/smina/GOLD/Glide per license budget.

## Cross-references

- D046 (Computational Chemistry), D047 (Cheminformatics), D099 (AI for
  chemistry), D070/D038/D015 (materials), D083 (structural biology).
- `comp_chem_methods.md` — workflow-level records METHOD-000049–000073.
- `comp_chem_databases.md` — dataset records DATA-000017–000039.
