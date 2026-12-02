---
title: "Computational Chemistry Archive — Key Databases and Datasets"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/11_COMPUTATIONAL_CHEMISTRY/comp_chem_databases.md
document_type: document
last_reviewed: 2026-11-24
---
# Computational Chemistry Archive — Key Databases and Datasets
- Archive ID: DATA- (computational)
- Authoring agent: F1
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: curated record of major computational-chemistry databases and
  ML-training datasets. Each record gives contents, format, access, and
  typical use. Record IDs continue the DATA- scheme (DATA-000017 onward)
  after the environmental archive's DATA-000001–000016.
- Companion files: `comp_chem_methods.md`, `software_landscape.md`.
- General rule: database sizes, download sizes, and access terms change;
  verify current details on the project site before use. "Typical use"
  reflects common practice, not endorsement. Many databases require
  citation of the original publication — check the site's terms.

<!-- APPEND -->

### DATA-000017 — NOMAD Repository

- **Full name:** NOvel MAterials Discovery (NOMAD) repository, FAIRmat /
  NOMAD-CoE
- **Contains:** a large, heterogeneous archive of computational materials
  data — DFT/QM/MD/ML calculations, inputs, outputs, parsed metadata,
  workflows, notebooks; also experimental data. One of the broadest
  materials-science repositories.
- **Format:** raw files (inputs, outputs, scripts) + normalized
  `metainfo`/Elasticsearch-indexed entries; downloadable as ZIP bundles;
  API and web interface for query.
- **Access:** free, open access; web search + REST API + Python clients
  (`nomad`/`fairmat`); bulk download of dataset entries.
- **Typical use:** finding published DFT/MD data on materials and
  molecules; benchmarking new codes; retrieving structures + energies for
  ML training; provenance/QA checks via stored raw inputs.
- **Cross-references:** D046, D047, D099; METHOD-000067–000069.

### DATA-000018 — Materials Project (MP)

- **Full name:** Materials Project (materialsproject.org), LBNL
- **Contains:** computed properties of ~150k+ inorganic crystal
  structures — formation energies, band structures, DOS, elastic tensors,
  dielectric, magnetic ordering, phase diagrams, surface data
  (some via MP-API/applications); powered by high-throughput GGA/GGA+U
  DFT (VASP-class).
- **Format:** web app + MP-API (Python `mp-api` client); structures as
  POSCAR/CIF via pymatgen `MPRester`; downloadable JSON/CSV summaries.
- **Access:** free with API key (registration); bulk data via API and
  figshare dumps; citations required.
- **Typical use:** screening candidate materials for batteries, catalysts,
  photovoltaics, dielectrics; phase-diagram/thermodynamic stability
  checks; training-set generation for MLIPs and property predictors;
  starting structures for further DFT.
- **Cross-references:** D015, D038, D040, D070; METHOD-000067; see also
  AFLOW/OQMD records below.

### DATA-000019 — AFLOW (Automatic FLOW for Materials Discovery)

- **Full name:** AFLOW Consortium / AFLOW.org (Northeastern University)
- **Contains:** one of the largest computed materials databases —
  several million+ calculated entries spanning crystal structures,
  thermodynamic/elastic/electronic/magnetic properties, phonons for a
  subset, and generated prototype libraries; consistent high-throughput
  DFT workflows.
- **Format:** web portal + REST API (`aflowlib`); structures as
  AFLOW-standard cells (CIF/AURL); Python clients (`aflow`/`pyAFLOW`
  variants).
- **Access:** free for research; API key; bulk export via REST/command-line
  tools; citations required.
- **Typical use:** large-scale materials screening and ML training; phase
  stability/enthalpy lookups; prototype-based structure prediction;
  high-throughput workflow definitions.
- **Cross-references:** D015, D038, D070; METHOD-000067.

### DATA-000020 — OQMD (Open Quantum Materials Database)

- **Full name:** OQMD, Materials Project precursor group (UCSD/SFI)
- **Contains:** DFT-calculated thermodynamic properties of ~1M+ compounds
  (unaries through multicomponent) — formation energies, stability,
  band gaps, magnetic moments, prototype labels; broad chemical coverage
  including intermetallics and unusual chemistries often absent from
  ICSD-based sets.
- **Format:** web app + REST API; structures as CIF/POSCAR via qmpy
  ecosystem; downloadable tables.
- **Access:** free; API and web; citations required.
- **Typical use:** phase stability and formation-energy screening;
  convex-hull construction; high-throughput thermochemistry; training
  data for composition-property models; checking whether a composition is
  already computed.
- **Cross-references:** D015, D038; METHOD-000067.

### DATA-000021 — Materials Cloud Archive / MC3D

- **Full name:** Materials Cloud Archive (materialscloud.org), PSId/
  MARVEL
- **Contains:** curated repository for computational materials-science
  data — raw inputs/outputs, AiiDA provenance graphs, published datasets,
  and the MC3D density-functional database (3D crystal structures +
  computed properties, including beyond-DFT data for selected systems).
- **Format:** web portal + API + `materials-cloud` Python clients;
  downloadable archives (tar/zip) with full provenance.
- **Access:** free, open; DOI-minted records for citable datasets.
- **Typical use:** retrieving reproducible QM/MD inputs and outputs;
  provenance-aware workflows; benchmarking; supplementing MP/AFLOW/OQMD
  with higher-level or niche calculations.
- **Cross-references:** D046, D099 (FAIR data); METHOD-000067–000069.

### DATA-000022 — NIST CCCBDB (Computational Chemistry Comparison and Benchmark Database)

- **Full name:** NIST Computational Chemistry Comparison and Benchmark
  Database (cccbdb.nist.gov)
- **Contains:** experimental and *calculated* thermochemical data —
  heats of formation, entropies, heat capacities, vibrational frequencies,
  rotational constants, electronic energies, ionization potentials —
  computed at many levels of theory for thousands of small molecules;
  includes experimental values for comparison.
- **Format:** web query interface; downloadable tables (text/CSV);
  per-species and per-property lookups.
- **Access:** free, public (NIST); no registration required for basic use.
- **Typical use:** validating composite methods (G4/W1 — see
  METHOD-000065), benchmarking DFT functionals (METHOD-000066), checking
  thermochemistry of small molecules, vibrational-frequency scaling
  factors.
- **Cross-references:** D046, D004, D086; METHOD-000064–000066.

### DATA-000023 — PubChem3D

- **Full name:** PubChem3D (pubchem.ncbi.nlm.nih.gov), NCBI/NCATS
- **Contains:** computed 3D conformers for millions of PubChem
  substances — generated by MMFF94s minimization of PubChem conformers
  (and some DFT-refined subsets); also torsion preferences, shape
  fingerprints, and 3D similarity tools.
- **Format:** SDF/MOL2 conformer files via PUG-REST/PUG-View; CSV
  metadata; downloadable bulk sets; 3D descriptors via API.
- **Access:** free; REST API + bulk FTP downloads; no key required for
  public data.
- **Typical use:** 3D starting structures for docking (METHOD-000057),
  conformer generation baselines, shape similarity, providing
  MMFF-level geometries when no crystal structure exists.
- **Cross-references:** D047 (databases), D083; METHOD-000056, 000057.

### DATA-000024 — ChEMBL

- **Full name:** ChEMBL (www.ebi.ac.uk/chembl), EMBL-EBI
- **Contains:** manually curated bioactivity database — ~2M+ compounds,
  ~20k+ targets, millions of activity measurements (IC50, Ki, EC50,
  etc.) extracted from literature; includes drug annotations, mechanisms
  of action, ADMET endpoints.
- **Format:** PostgreSQL dump + web app + REST API + Python client
  (`chembl_webresource_client`); downloadable flat files (SQLite/MySQL
  dumps).
- **Access:** free (CC-BY-SA for some content — check terms); API key
  recommended.
- **Typical use:** ligand libraries for docking/ML (METHOD-000057),
  activity-cliff analysis, QSAR/ML model training (D047), target
  annotation, ADMET modeling.
- **Cross-references:** D033, D047, D083; METHOD-000057, 000061, 000073.

### DATA-000025 — ZINC (ZINC20 / ZINC22)

- **Full name:** ZINC database (zinc.docking.org), UCSF
- **Contains:** commercially-available compound libraries in
  docking-ready 3D — ZINC20 (~1.4B+ purchasable compounds, protonated
  3D conformers at pH 7.4); ZINC22 adds make-on-demand enumeration;
  subsets like ZINC-22-H / "fragments", "lead-like", "drug-like".
- **Format:** SDF/MOL2/TNT downloads by subset; REST API + `zinc` Python
  tools; AWS open-data mirror for bulk.
- **Access:** free for academic use; bulk downloads via AWS/HTTP;
  citation required.
- **Typical use:** ultra-large virtual screening libraries for docking
  (METHOD-000057), fragment/lead-like subset generation, decoy
  generation for ML benchmarks.
- **Cross-references:** D033, D047, D083; METHOD-000056, 000057.

### DATA-000026 — GEOM (Drug-Like Conformer Ensemble Dataset)

- **Full name:** GEOM dataset (github.com/learningmatter-mit/geom), MIT
- **Contains:** ~133k drug-like molecules (from ChEMBL) each with an
  ensemble of ~30 low-energy 3D conformers — generated by CREST-xTB +
  DFT single points; the standard training set for 3D molecular ML
  (conformer generation, property prediction, diffusion models).
- **Format:** HDF5 (`drugs/`, `drugs_rdkit/`); `rdkit`-readable SMILES +
  3D coords + energies; loader utilities in the repo.
- **Access:** free, open (GitHub); cite the GEOM paper.
- **Typical use:** training/evaluating conformer-generation models
  (DGM, GeoDiff, Torsional Diffusion), 3D property prediction, MLIP
  training on drug-like chemistries.
- **Cross-references:** D047, D099; METHOD-000056, 000068.

### DATA-000027 — QM9

- **Full name:** QM9 dataset (quantum-machine.org / Berlin), University
  of Basel/Toronto
- **Contains:** ~134k small organic molecules (C, H, O, N, F; ≤9 heavy
  atoms) with QM properties computed at B3LYP/6-31G(2df,p) — energies,
  HOMO/LUMO, dipole, polarizability, enthalpy, ZPVE, atomization energy;
  3D geometries (DFT-optimized + original).
- **Format:** XYZ + tabulated properties (CSV/HDF5 via QM9 databases);
  `deepchem`/`qm9` loaders.
- **Access:** free; hosted at quantum-machine.org and mirrored in
  various ML repos.
- **Typical use:** canonical benchmark for molecular ML property
  prediction (energies, orbitals, polarizability); baseline for
  equivariant GNNs (SchNet, NequIP, GemNet); surrogate-PES prototyping.
- **Cross-references:** D046, D047, D099; METHOD-000068, 000069.

### DATA-000028 — QM7-X

- **Full name:** QM7-X dataset (Phys. Chem. Chem. Phys., 2021), University
  of Basel/Maastricht
- **Contains:** ~4.2M DFT calculations on ~42k small organic molecules
  (≤7 heavy atoms, CHONFCl) — equilibrium + nonequilibrium geometries with
  energies, forces, multipole moments, polarizabilities, Wiberg bond
  orders, RESP charges, at PBE0+MBD level; designed for MLIP and
  response-property training.
- **Format:** HDF5/SQLite tables; XYZ-like structure files + property
  arrays; loaders via `qm7x` scripts or `deepchem`.
- **Access:** free, open; cite the QM7-X paper.
- **Typical use:** training MLIPs and ML response-property models;
  force-field development; testing equivariant architectures on forces
  and multipoles.
- **Cross-references:** D046, D047, D099; METHOD-000068.

### DATA-000029 — GDB-9 / GDB-17

- **Full name:** GDB databases (gdb.unibe.ch), University of Bern
  (van Tilborg/Wyss group)
- **Contains:** enumerated drug-like molecular graphs — GDB-9 (~2B
  molecules, ≤9 heavy atoms, enumerated from a fragment vocabulary);
  GDB-17 (~166B molecules, ≤17 heavy atoms) — the chemical space
  enumeration underlying many generative/ML datasets; subsets like
  GDB-11 (~26M) with 3D structures.
- **Format:** SMILES lists (gzipped); GDB-11 adds 3D coordinates;
  downloadable via the GDB portal.
- **Access:** free for academic use; bulk downloads; cite GDB papers.
- **Typical use:** chemical-space coverage analysis, generative-model
  training (D047), exhaustive enumeration of small drug-like space,
  decoy/negative sampling.
- **Cross-references:** D047, D099; METHOD-000056.

### DATA-000030 — ANI-1x / ANI-2x / ANI-1ccx

- **Full name:** ANI datasets (github.com/aiqm/ANI-1x_data, MIT),
  Olexandr Isayev group
- **Contains:** ANI-1x (~5M DFT ωB97x/6-31G* calculations on drug-like
  molecules sampled from GDB-11 + normal modes); ANI-2x (~8.9M
  calculations extending to S, F, Cl); ANI-1ccx (CCSD(T)/CBS
  single-points for ~500k structures for transfer learning).
- **Format:** XYZ + energy/force arrays; HDF5/npz; `torchani` loaders.
- **Access:** free, open (GitHub); cite ANI papers.
- **Typical use:** training the ANI neural-network potentials (METHOD-
  000068), MLIP benchmarks, transfer-learning datasets.
- **Cross-references:** D046, D047, D099; METHOD-000068, 000069.

### DATA-000031 — transition1x / Transition1x / ANI-1x reaction data

- **Full name:** Transition1x dataset (github.com/aspuru-guzik-group/
  transition1x), University of Toronto
- **Contains:** ~10k organic reactions — reaction pathways with
  reactant/product/TS and NEB-interpolated structures, energies, and
  forces at ωB97x/6-31G(d) level; designed for ML models of reaction
  barriers and TS search.
- **Format:** HDF5/NPZ + XYZ; reaction SMILES + atom-mapped reaction;
  loaders provided.
- **Access:** free, open (GitHub); cite the Transition1x paper.
- **Typical use:** training ML models for barrier prediction, TS
  generation, reaction-path surrogates; evaluating equivariant models on
  reactive trajectories.
- **Cross-references:** D046, D027; METHOD-000051–000054, 000068.

### DATA-000032 — MD17 / MD22

- **Full name:** MD17 and MD22 datasets (github.com/atomistic-
  machine-learning), University of Basel
- **Contains:** ab initio MD trajectories for small molecules — MD17
  (8 molecules, ethanol/malonaldehyde/naphthalene etc., at
  PBE+vdW-TS / CCSD(T) reference); MD22 extends to larger biomolecules
  (Ac-Ala3-NHMe, Stachyose, AT-AT etc.) with DFT references.
- **Format:** XYZ trajectories + energies/forces; standard ML benchmark
  loaders (`schnetpack`, `torchmd-net`, `nequip`).
- **Access:** free, open; cite the MD17/MD22 papers.
- **Typical use:** canonical benchmark for MLIP fitting of forces and
  energies; evaluating architecture generalization to unseen conformers.
- **Cross-references:** D046; METHOD-000068, 000069.

### DATA-000033 — SPICE (Small-molecule PerIodic table dataset for
  ChEmical accuracy)

- **Full name:** SPICE dataset (github.com/openmm/spice), OpenMM/Rockefeller
- **Contains:** ~1.1M DFT calculations on ~110k small molecules —
  drug-like, biomolecular fragments, ionic species — with energies,
  forces, and charges at ωB97M-D3(BJ)/def2-TZVPPD level; includes
  conformational, normal-mode, dimer, and solvated subsets; designed for
  training general small-molecule MLIPs.
- **Format:** HDF5 + XYZ; `openmm`/`openff` tooling; `mace`/`nequip`
  loaders.
- **Access:** free, open; cite the SPICE paper.
- **Typical use:** training general-purpose organic MLIPs (MACE, ORB,
  UMA-style models), evaluating transferability across chemical space.
- **Cross-references:** D046, D047; METHOD-000068, 000069.

### DATA-000034 — PCQM4Mv2 / PCQM4Mv2-M

- **Full name:** PCQM4Mv2 (ogb.stanford.edu / Microsoft Academic —
  now hosted at `pcqm4mv2` mirrors), Open Graph Benchmark
- **Contains:** ~3.4M molecules from PubChem with DFT properties —
  HOMO/LUMO energies, HOMO-LUMO gap, dipole moment, at
  B3LYP/6-31G(d) level; PCQM4Mv2-M is the molecule-only subset; includes
  3D coordinates for structure-based models.
- **Format:** CSV/parquet + SDF coordinates; OGB dataset loaders;
  `dgl`/PyG examples.
- **Access:** free; download via OGB site / HuggingFace mirrors.
- **Typical use:** large-scale molecular property prediction benchmark;
  training GNNs for HOMO/LUMO/gap; surrogate models for virtual
  screening.
- **Cross-references:** D046, D047; METHOD-000068.

### DATA-000035 — Open Catalyst Project (OC20 / OC22 / ODAC23)

- **Full name:** Open Catalyst Project (opencatalystproject.org), Meta/
  CMU/Caltech
- **Contains:** large-scale DFT datasets for heterogeneous catalysis —
  OC20 (~1.2M DFT relaxations on ~55 surfaces × adsorbates), OC22
  (oxides), ODAC23 (CO2/CO reduction); energies, forces, adsorbate
  configurations for training MLIPs of catalytic systems.
- **Format:** LMDB/ASE databases; ASE-readable atoms objects; Python
  loaders (`ocp` package).
- **Access:** free; download via project site / AWS; cite OCP papers.
- **Typical use:** training MLIPs for surface chemistry and catalysis
  (METHOD-000068/000069); catalyst screening; surface-adsorbate
  property prediction.
- **Cross-references:** D029, D070; METHOD-000067, 000068.

### DATA-000036 — QMugs / QM7b / QM8 (small-molecule QM sets)

- **Full name:** QMugs (github.com/xiaoqianj/QMugs), QM7b, QM8 (quantum-
  machine.org)
- **Contains:** QMugs — ~665k drug-like molecules with ~19 quantum-
  chemical properties (energies, charges, dipoles, solvation, spectra
  proxies) at PM7/DFT levels; QM7b — ~7k molecules with many-body
  properties (polarizability, dispersion coefficients); QM8 — ~22k
  molecules with excited-state properties (E1, f1 oscillator strengths).
- **Format:** CSV/HDF5/XYZ; standard `deepchem`/`qm` loaders.
- **Access:** free, open; cite respective papers.
- **Typical use:** multi-property molecular ML benchmarks; QM7b for
  dispersion/response models; QM8 for excited-state property prediction
  (TD-DFT-level properties).
- **Cross-references:** D046, D047; METHOD-000068.

### DATA-000037 — PubChemQC / PubChemQC PM6 / B3LYP

- **Full name:** PubChemQC (pubchemqc.riken.jp), RIKEN
- **Contains:** quantum-chemical properties for ~3M+ PubChem compounds —
  optimized geometries, HOMO/LUMO, dipole, etc., computed at PM6
  semiempirical (fast, ~millions) and B3LYP/6-31G* (smaller subsets);
  includes torsion/rotational data for some entries.
- **Format:** web portal + downloadable SDF + property tables; REST API.
- **Access:** free for academic use; bulk downloads; cite PubChemQC
  papers.
- **Typical use:** fast semiempirical geometries/properties for large
  libraries; training data for cheap property models; pre-screening
  before expensive DFT.
- **Cross-references:** D046, D047; METHOD-000049, 000056, 000068.

### DATA-000038 — ioChem-BD / iBART / BigQM (niche QM datasets)

- **Full name:** ioChem-BD (iochem-bd.org), BigQM, iBART datasets —
  assorted community QM repositories
- **Contains:** ioChem-BD — community database of QM calculations on
  molecules and clusters (geometries, energies, properties, software
  provenance); BigQM — ~350k DFT calculations on large drug-like
  molecules (up to ~100+ atoms) at ωB97X-D/def2-SVP; iBART —
  biomolecular QM datasets for ML.
- **Format:** web portal + downloadable files (XYZ, CSV, HDF5); APIs
  vary by dataset.
- **Access:** free, open; cite respective projects.
- **Typical use:** larger-molecule QM training data (BigQM for
  drug-sized MLIPs), community-shared calculations, niche chemical
  spaces not covered by QM9/ANI/SPICE.
- **Cross-references:** D046, D047; METHOD-000068.

### DATA-000039 — OrbNet / OrbNet-Equi datasets (model + data lineage)

- **Full name:** OrbNet family (orbnet.github.io / MIT), Fei Han et al.
- **Contains:** not a database per se but a family of ML models and
  associated training data lineage — OrbNet-Equi trained on SPICE-like
  QM data; "OrbNet Denali" is a large foundation model trained on
  tens of millions of DFT calculations covering most of the periodic
  table and broad chemical space.
- **Format:** model weights + inference code (PyTorch); training-data
  lineage documented in papers; usable via `orbmodels`/ASE calculators.
- **Access:** free, open source (weights + code); cite OrbNet papers.
- **Typical use:** off-the-shelf MLIP inference for organic/inorganic
  systems without training your own; comparison baseline for custom
  MLIPs (METHOD-000068/000069).
- **Cross-references:** D046, D099; METHOD-000068, 000069.






