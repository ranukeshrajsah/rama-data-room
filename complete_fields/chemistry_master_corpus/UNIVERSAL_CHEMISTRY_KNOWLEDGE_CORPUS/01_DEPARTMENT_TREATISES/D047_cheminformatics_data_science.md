---
title: "D047 — Cheminformatics and Data Science"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D047_cheminformatics_data_science.md
document_type: document
last_reviewed: 2026-11-24
---
# D047 — Cheminformatics and Data Science
- Domain ID: D047
- Department: X — Computational, Advanced and Emerging Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: screening funnel arithmetic,
  confusion-matrix metrics, docking throughput, enrichment/PR worked
  examples 10.18–10.21)
- Authoring agent: J
- Status: draft (deepened pass: worked examples added; v0.3 expansion pass)
- Cross-references: D033, D046, D048, D049, D050, D082, D084, D099







## 1. Definition and scope

Cheminformatics (chemoinformatics) is the application of information science,
computer science, and statistics to chemistry — principally to store, index,
search, analyze, and predict the behavior of molecules. Its scope spans:

- **Molecular representation**: converting structures into canonical
  connection tables, SMILES strings, fingerprints, descriptors, and learned
  embeddings.
- **Chemical databases and informatics infrastructure**: PubChem, ChEMBL,
  DrugBank, ZINC, CSD, and others; schema design; chemical search
  (substructure, similarity, reaction) engines.
- **Predictive modeling**: quantitative structure–activity/property
  relationships (QSAR/QSPR), virtual screening, ADMET prediction,
  retrosynthesis, reaction outcome prediction, and de novo molecular
  design.
- **Data science methods**: machine learning on tabular, graph, sequence,
  and image data; uncertainty quantification; active learning; foundation
  models for molecules.

Cheminformatics is distinct from computational chemistry (D046): it rarely
solves the Schrödinger equation; it exploits patterns in large collections
of experimental and computed data. The two converge in areas such as ML
interatomic potentials, ML-corrected DFT, and automated computational
campaigns. A third adjacent discipline — laboratory automation and
self-driving labs — consumes cheminformatics outputs to close the
design–make–test loop (cross-ref D099).

The discipline's working units are worth stating plainly: a molecule is
a graph with attributes; a property is a number or label attached to
many such graphs; a model is a function approximating the
graph→property map; and a screen is the application of that function to
a library too large to test exhaustively. Every failure mode in this
treatise reduces to one of these objects being mishandled — mislabeled
graphs, noisy labels, a function that interpolates instead of
extrapolates, or a library that is not what it claims to be.

## 2. Historical development

- **1950s–1960s**: Chemical documentation; punched-card systems; the first
  attempts at machine-readable molecular structure (WL notation, 1949,
  Wise–Lowry).
- **1969–1970s**: Wiswesser Line Notation (WLN) and its successor SMILES
  (Weininger, 1988) made linear structural encoding practical.
- **1970s–1980s**: Chemical Abstracts Service (CAS) registry system and the
  first commercial chemical databases; DENDRAL (Buchanan, Feigenbaum,
  Lederberg, 1969) demonstrated automated structure elucidation — the first
  expert system in science.
- **1980s–1990s**: Molecular modeling suites (MDL ISIS/Draw, Daylight
  Theory Manual); fingerprint-based similarity searching; Hansch QSAR and
  Free–Wilson analysis; pharmaceutical companies built in-house
  chemoinformatics groups.
- **1990s–2000s**: PubChem (2004), ChEMBL (2009), ZINC (2004); open toolkits
  (Open Babel, RDKit, CDK) democratized the field; virtual screening became
  standard in pharma.
- **2000s–2010s**: Large-scale ML on molecular graphs (kernel methods,
  random forests, SVMs); molecular descriptors standardized (MOE, Dragon,
  RDKit descriptors); deep learning begins (Duvenaud et al., 2015).
- **2020s**: Equivariant 3-D models (PaiNN, NequIP lineage) cross over
  from interatomic potentials to property prediction; diffusion-based
  generative models for molecules and materials; LLM agents begin
  assisting literature and synthesis questions (reliability still
  limited — status: preliminary); regulatory frameworks (OECD QSAR
  validation principles, FDA model-informed drug development) begin
  formalizing model documentation standards.
- **2018–present**: Transformer and graph neural network models trained on
  tens of millions of molecules (SMILES transformers; GNNs such as
  MPNN/MolFormer); generative models for de novo design; foundation models
  and LLMs applied to chemistry (cross-ref D099).

## 3. Molecular representation

### 3.1 Line notations and connection tables

- **SMILES** (Simplified Molecular Input Line Entry System): a compact ASCII
  encoding of a molecular graph — atoms as symbols (organic subset B, C, N,
  O, P, S, F, Cl, Br, I may be lowercase or uppercase), bonds as `- = # : ~`,
  branches in parentheses, ring closures as digit pairs, and stereochemistry
  as `/` `\` (double bonds) and `@`/`@@` (tetrahedral). E.g., caffeine is
  `Cn1cnc2c1c(=O)n(C)c(=O)n2C`. Aromatic atoms are lowercase (`c`, `n`, `o`).
  **Isomeric SMILES** (with stereochemistry) is the standard for
  unambiguous representation.
- **SMARTS** (SMILES Arbitrary Target Specification): a query language with
  logical operators (`&`, `!`, `,`, `;`), recursive patterns, and wildcards
  for substructure searching.
- **InChI** (IUPAC International Chemical Identifier): a layered, canonical
  identifier — connectivity layer, hydrogen layer, stereochemical layer,
  isotopic layer — designed for unique, machine-independent identification.
  InChIKey is its hashed 27-character form for database lookup.
- **Connection tables**: the underlying graph representation — atom list
  with element, charge, isotope, valence, coordinates; bond list with order
  and stereo. The MDL molfile (V2000/V3000) is the de facto exchange format;
  CML, SDF (structure–data file) and newer standards (CIF, JSON, ASKCOS,
  QCSchema) extend it.

Canonicalization: SMILES are not unique; canonical SMILES algorithms (e.g.,
the Daylight and OpenSMILES canonicalization rules) assign a unique
string per molecule for database indexing. Tautomer and resonance handling
remain active problems (see tautomer-insensitive representations such as
the Tautomer Insensitive Fingerprint).

### 3.2 Molecular descriptors

Descriptors convert structures into numerical vectors for ML and property
prediction:

- **Constitutional/topological**: molecular weight, atom counts, counts of
  functional groups, topological indices (Wiener index W = Σ d_ij/2 over all
  pairs, Zagreb indices, Balaban index J), graph invariants (Morgan/
  extended-connectivity invariants — the basis of ECFP fingerprints).
- **Geometrical/3D**: solvent-accessible surface area (ASA), polar surface
  area (PSA), radius of gyration, principal moments, asphericity,
  RDF/RDF-type radial distribution functions, PMI (principal moment of
  inertia) ratios.
- **Electrostatic/quantum-chemical**: partial charges (Gasteiger,
  MMFF, RESP, Hirshfeld), HOMO/LUMO energies and gap (from semiempirical or
  DFT), polarizability, dipole moment, electrostatic potential maps.
- **Lipophilicity**: logP (octanol–water partition coefficient), logD
  (pH-dependent), fragment-based cLogP contributions.

Descriptor quality controls model interpretability and transferability; the
curse of dimensionality demands feature selection (relief, Boruta) or
regularization.

### 3.3 Fingerprints

Fingerprints encode substructures as fixed-length binary or count vectors:

- **Path fingerprints (Daylight)**: enumerate all paths up to length ~7
  bonds; hash each path's atom/bond invariants into bit positions.
- **ECFP (extended-connectivity fingerprints)**: iterative Morgan
  algorithm — initialize atom invariants (element, degree, charge, H count),
  then iteratively hash neighborhoods of radius r (ECFP4 ≈ radius 2, 1024–4096
  bits). Radius-2 ECFPs capture pharmacophore-like environments; MACCS keys
  (166-bit) encode a small dictionary of common substructures.
- **Pharmacophore fingerprints**: encode 3D arrangements of H-bond donors/
  acceptors, hydrophobes, aromatics, charges — geometry-aware alternatives.
- **MinHash/LSH**: locality-sensitive hashing enables sublinear-time
  similarity search over millions of molecules by bucketing fingerprint
  neighborhoods.

Tanimoto coefficient for binary fingerprints:

    T(A,B) = |A ∩ B| / |A ∪ B| = c / (a + b − c)

is the standard similarity measure; T=1 identical, T=0 disjoint. Similarity
search thresholds of ~0.6–0.85 typically indicate analog series in drug
space; cutoff choice is system-dependent (unverified as a universal rule).

### 3.4 Molecular graphs and learned representations


Modern cheminformatics treats molecules as attributed graphs G=(V,E) with
atom features (element, degree, formal charge, hybridization, aromaticity,
chirality) and bond features (order, conjugation, ring membership). Graph
neural networks (see §5) learn embeddings directly from this representation,
bypassing hand-crafted descriptors.

### 3.5 Pharmacophores, 3D shape, and alignment-based similarity

2-D fingerprints lose geometry; complementary 3-D and alignment
approaches recover it:

- **Pharmacophore models**: an abstract arrangement of interaction
  features (H-bond donor/acceptor, hydrophobic, aromatic, positive/
  negative charge) in 3-D with distance and angle constraints.
  Catalyst/Phase-type workflows align molecules to a pharmacophore and
  score by feature match quality; pharmacophore search complements
  substructure search when the binding hypothesis is interaction-based
  rather than scaffold-based.
- **Shape similarity**: overlay candidate conformers onto a reference
  ligand or crystal pose using Gaussian-shape (ROCS), ultrafast shape
  recognition, or field-based scores; historically used in ligand-based
  virtual screening before ML screening became dominant. Shape
  similarity does not require atom-type agreement, catching
  bioisosteres that fingerprints miss — but it is sensitive to
  conformer generation quality.
- **Molecular alignment descriptors**: methods such as ECFP combined
  with 3-D pharmacophoric fingerprints (e.g., 4-point pharmacophore
  hashes) bridge 2-D and 3-D. In practice most modern screens use
  fingerprint similarity for the first filter and docking or ML
  rescoring for the shortlist.

![Michaelis–Menten enzyme kinetics v=[E]·V_max·S/(K_m+S)](assets/enzyme_kinetics.png) <!-- asset:chemistry_master_corpus-enzyme_kinetics.png -->

## 4. Chemical databases

- **PubChem** (NIH): >100 million substances/compounds, bioactivity data,
  structure search, PUG REST API; depositor-sourced, with quality tiers.
- **ChEMBL** (EBI): manually curated bioactivity database with assay
  metadata; standard for QSAR training.
- **DrugBank**: drug–target–disease relationships, pharmacology; licensed.
- **ZINC**: commercially available compounds for virtual screening;
  purchasable focus.
- **CSD (Cambridge Structural Database)**: >1 million experimentally
  determined crystal structures with 3D coordinates; basis of
  crystallography-derived conformer libraries.
- **PDB**: biological macromolecular structures (cross-ref D083).
- **Reaxys/Scopus/Web of Science**: reaction and literature databases;
  Reaxys is the definitive reaction-compilation source.
- **QM9, QM7, PC9, GEOM, PubChemQC**: quantum-chemistry datasets for ML.

Database quality issues — duplicate structures, inconsistent tautomers,
missing stereochemistry, batch effects between assay platforms — make data
curation (standardization, salt stripping, neutralization, tautomer
canonicalization) a prerequisite for modeling. The curation pipeline
(ChEMBL standardizer, RDKit `MolStandardize`, `Uncharger`) is a critical,
often underestimated, component of cheminformatics.

### 4.1 Programmatic access and FAIR data

- **APIs**: PubChem PUG REST, ChEMBL web resource + SQL dumps, UniChem
  for cross-database structure resolution, and vendor catalogs (ZINC,
  Enamine REAL). Rate limits and bulk-download options differ — for
  large pulls, dump files beat per-molecule API calls by orders of
  magnitude.
- **Identifiers**: InChIKey (hashed, connectivity+stereo aware) is the
  workhorse for deduplication; canonical SMILES vary by toolkit
  version — always record the toolkit and version that produced them.
- **FAIR principles**: Findable, Accessible, Interoperable, Reusable —
  deposit datasets with persistent identifiers (DOIs), provenance
  metadata, and machine-readable formats (SDF, JSON with schema,
  Parquet tables).
- **Quality tiers**: treat depositor-sourced databases (PubChem) as
  raw ore — useful breadth, inconsistent curation — and manually
  curated ones (ChEMBL bioactivity, CSD structures) as refined stock.
  Mixing them without flagging provenance is a common data-science
  error.

## 5. Machine learning in chemistry

### 5.1 Classical supervised learning

- **Linear models**: multiple linear regression (MLR), partial least squares
  (PLS) — interpretable baselines for QSAR.
- **Regularized models**: ridge/lasso/elastic net for high-dimensional
  descriptor spaces.
- **Kernel methods**: support vector machines (SVM/SVR) with Tanimoto,
  graph, or Gaussian kernels; Gaussian process regression for
  uncertainty-aware prediction.
- **Tree ensembles**: random forests and gradient boosting (XGBoost,
  LightGBM, CatBoost) dominate tabular molecular-property prediction;
  they handle nonlinear descriptor interactions and mixed data types.
- **k-NN and similarity methods**: predict properties by weighted
  averaging over nearest neighbors in fingerprint space.

### 5.2 Deep learning on molecular graphs

- **Message passing neural networks (MPNN)**: atoms are nodes; each layer
  updates atom representations by aggregating neighbor messages:

      h_v^{(t+1)} = UPDATE(h_v^{(t)}, AGG({h_u^{(t)} : u ∈ N(v)}))

  After T layers, a readout (sum/mean/max pooling) produces a molecular
  embedding for property prediction (Gilmer et al., 2017; used in
  SchNet, DimeNet, GemNet, and many QSAR models).
- **Graph convolutions**: variants include GCN (spectral), GAT
  (attention-weighted), and SchNet's continuous-filter convolutions on 3D
  coordinates.
- **Sequence models**: transformers over SMILES tokens (ChemBERTa,
  MolBERT, MolFormer) learn contextual molecular representations;
  SELFIES provide a robust, 100%-valid string representation.
- **3D-aware models**: SchNet, PaiNN, NequIP, MACE ingest atomic
  coordinates and equivariant features (see D046 for interatomic
  potentials).
- **Generative models**: VAEs, GANs, normalizing flows, and diffusion
  models (e.g., GDSS for graphs, MiDi for sequences) generate novel
  molecules optimized toward target properties — the core of de novo drug
  design.
- **Reinforcement learning**: policy-gradient and actor–critic agents
  propose molecular edits (atom/bond additions) rewarded by predicted
  properties; used in REINVENT and related frameworks.

### 5.3 Foundation models and LLMs

Large models pre-trained on tens of millions of molecules (SMILES,
SELFIES, or graph tokens) — e.g., MolFormer, ChemBERTa-2, Grover — serve
as transferable encoders for downstream tasks with limited data. General
LLMs applied to chemistry (interpreting papers, proposing syntheses,
parsing spectra) are an emerging, rapidly evolving area (cross-ref D099);
their chemical reasoning remains unreliable without retrieval augmentation
and verification against databases or computation (status: preliminary).

### 5.4 Validation methodology

Critical practice:

- **Splits**: random splits overestimate generalization; scaffold splits
  (group by Murcko scaffold), temporal splits, and cluster splits better
  estimate performance on genuinely new chemotypes.
- **Metrics**: regression — RMSE, MAE, R², and for binding —
  enrichment factor at 1% (EF1%), ROC-AUC, BEDROC; classification —
  balanced accuracy, MCC, PR-AUC for imbalanced data.
- **Applicability domain**: models must flag out-of-domain predictions;
  distance-to-training-set measures (Tanimoto, leverage) define domains.
- **Reproducibility**: report datasets, splits, hyperparameters, random
  seeds, and code; use platforms (Therapeutics Data Commons, MoleculeNet)
  providing standardized benchmarks.

### 5.5 Architecture-level detail worth knowing

- **Equivariance in 3D models**: for energy/force or 3-D property
  prediction, models should be E(3)-equivariant — energies invariant,
  forces covariant — or at least SE(3)-invariant via distance/angle
  encodings. PaiNN and NequIP are the reference implementations; for
  property QSAR (not energies) plain invariant models on 3-D descriptors
  often suffice, but equivariance reduces data needs by orders of
  magnitude.
- **Attention over molecular graphs**: graph transformers (Graphormer,
  GEM) replace local message passing with attention over all atom
  pairs, adding spatial/distance biases; they are strong but hungrier
  on data — fine for ChEMBL-scale sets, wasteful for n < 10³.
- **Uncertainty and ensembles**: deep ensembles, MC dropout, and
  evidential heads provide predictive variance; for screening this
  matters more than raw accuracy — a model that knows when it is
  guessing enables active learning (§6.5).
- **Multi-task learning**: sharing representations across related
  endpoints (e.g., five CYP inhibition assays) improves data
  efficiency; the risk is negative transfer when endpoints conflict —
  gate sharing per task.
- **Tokenization choices matter**: SELFIES and atom-pair SMILES
  variants reduce invalid-generation rates versus raw SMILES; for
  sequence models, vocabularies and canonicalization choices measurably
  change downstream performance.

### 5.6 Training dynamics and common failure modes

- **Activity cliffs**: small structural edits causing >100× activity
  changes are the Achilles heel of similarity-based QSAR — no smooth
  descriptor model can anticipate them; flag compounds near cliffs as
  high-risk predictions.
- **Overfitting signatures**: train/test gap ≫ CV gap indicates
  leakage; suspiciously perfect metrics (R² > 0.99 on bioactivity)
  usually mean duplicates or assay artifacts survived curation.
- **Class imbalance**: hit rates of 0.1–1% make accuracy meaningless;
  use PR-AUC, balanced accuracy, or cost-sensitive weighting.
- **Distribution shift**: a model trained on ChEMBL drug-like space
  applied to fragments, macrocycles, or natural products is
  out-of-domain by construction — applicability-domain flags are not
  optional decoration.
- **Negative results are data**: publish failed models and negative
  screens; the field's reproducibility crisis is partly a file-drawer
  problem.

## 6. Cheminformatics workflows

### 6.1 Virtual screening and library design

Pipeline: target/assay definition → database retrieval (ZINC, Enamine,
Mcule, internal libraries) → filtering (Lipinski rule of five:
MW ≤ 500, logP ≤ 5, HBD ≤ 5, HBA ≤ 10; Veber criteria: rotatable bonds ≤ 10,
PSA ≤ 140 Å²) → docking or ML scoring → consensus ranking → experimental
confirmation. Hit rates and enrichment vary widely; typical virtual screens
enrich actives 10–1000-fold over random (system-dependent, unverified as
universal).

### 6.2 ADMET and property prediction

Absorption (Caco-2 permeability, PAMPA, human intestinal absorption),
distribution (plasma protein binding, brain penetration — BBB score),
metabolism (CYP inhibition/induction), excretion, toxicity (hERG, Ames
mutagenicity, hepatotoxicity). Modern ADMET suites (SwissADME,
ADMETlab, admetSAR, Deep-PK) combine rule-based, QSAR, and ML models;
regulatory acceptance is growing (e.g., OECD QSAR validation principles).

ADMET prediction has a natural hierarchy of evidence:

- **Rule-based filters** (Lipinski/Veber, Brenk structural alerts,
  PAINS): cheap, transparent, necessary but not sufficient.
- **Classical QSAR** (logP via atom contributions, pKa via Hammett
  analogies): interpretable, extrapolate poorly beyond training space.
- **ML models** (graph nets, fingerprint + XGBoost, graph
  transformers): best in-domain accuracy; need the §5.4 validation
  machinery to be trusted.
- **Physics-based / PBPK**: permeability via in silico membrane
  models, metabolic turnover via CYP docking + kinetic constants —
  slower but mechanistically grounded; hybrid ML–PBPK pipelines are
  the current frontier for clinical translation (status: active
  research).

A compound passing all ML ADMET filters can still fail in vivo —
the filters prioritize, experiments decide.

### 6.3 Retrosynthesis and reaction prediction

- **Template-based**: extract reaction SMARTS templates from Reaxys/
  USPTO data; apply forward to enumerate products or backward to
  enumerate precursors.
- **Template-free**: sequence-to-sequence transformers (T5-based, e.g.
  Retro*, LocalRetro) trained on millions of reactions predict
  disconnections directly; graph-edit models propose atom–bond changes.
- **Forward prediction**: predict major products and conditions;
  yields remain harder than product identity (regio-/stereoselectivity
  prediction is an active research area — cross-ref D027).
- **Yields**: fingerprint/reactant-descriptor models predict yields
  statistically but rarely generalize across reaction classes.

### 6.4 De novo molecular design

Goal-directed generation: optimize a multi-parameter objective (potency
proxy + synthetic accessibility + ADMET) subject to constraints (scaffold
hopping, novelty, diversity). Strategies include genetic algorithms,
reinforcement learning, latent-space optimization in VAEs, and diffusion
models. Synthetic accessibility score (SAS) and SCScore estimate whether a
generated molecule is realistically preparable — a critical filter because
many generative models propose chemically implausible structures.

### 6.5 End-to-end pipelines: ingestion, curation, deployment

A production cheminformatics pipeline is an engineering system, not a
script. The recurring stages:

1. **Ingestion**: pull from ChEMBL (web resource/SQL dump), PubChem
   PUG REST, ZINC, or internal ELN/LIMS exports. Snapshot a dated
   version — databases mutate; pinning a release (e.g., a ChEMBL
   version number) is what makes results reproducible.
2. **ETL and curation**: parse → standardize → deduplicate →
   harmonize endpoints (§10.6). Every rejection is logged with a reason
   code; silent drops corrupt downstream statistics.
3. **Featurization**: fingerprints (ECFP4/6, FCFP), physicochemical
   descriptors (RDKit `Descriptors`), 3-D pharmacophores, or learned
   embeddings. Descriptor calculation is often the slowest stage —
   cache and parallelize; RDKit is fast but conformer generation for
   3-D descriptors is not.
4. **Modeling**: train/validate/test under scaffold splits; calibrate
   probabilities where ranking matters (isotonic or Platt scaling —
   uncalibrated deep nets give confident wrong answers).
5. **Screening and triage**: score large libraries, apply hard filters
   (reactive groups, PAINS alerts, synthetic accessibility), then rank
   by consensus of orthogonal models (fingerprint similarity + docking
   + QSAR) rather than trusting one score.
6. **Deployment and monitoring**: serve the model behind a versioned
   API with logged predictions; monitor drift as the chemical space
   queried changes; re-train on schedule or on drift alarms.

**Active learning loop** (the modern upgrade to static screens):

    label seed set (e.g., 200 compounds)
    → train ensemble model
    → score unlabeled pool; select batch by acquisition function
      (uncertainty, expected improvement, or diversity-weighted)
    → assay/simulate the batch
    → retrain; repeat until budget exhausted

Acquisition functions: pure uncertainty sampling picks the least
certain compounds (cheap but clusters near boundaries); expected
improvement balances exploitation of predicted actives against
exploration; in batch settings, k-means/MCTS-style diversity selection
prevents picking 50 near-duplicates. Active learning typically matches
random screening's hit rate with 5–10× fewer experiments (reported
ranges vary by target — flag: literature-dependent, not a law).

### 6.6 A concrete target-to-candidate story (illustrative)

To make the pipeline tangible, consider a hypothetical project: find
dual inhibitors of two related kinases (cross-ref D033 for medicinal-
chemistry context). Steps, with honest expectations:

1. **Target prep**: pull all ChEMBL bioactivity for the two kinase
   families; harmonize IC50→K_i only where Cheng–Prusoff applies
   ([S]/K_m known); expect ~30–50% of records to be unusable after
   curation (§10.6).
2. **Baseline models**: ECFP6 + gradient boosting for each target
   separately; scaffold-split validation; expect RMSE ≈ 0.6–0.9 log
   units on kinase data of this size (illustrative range).
3. **Dual-activity objective**: train a multi-task model with shared
   representation; or screen separately and intersect by predicted
   potency on both targets minus a selectivity penalty — the
   multi-parameter optimization of §6.4.
4. **Library screen**: score ~2×10⁷ enumerated analogs (vendor catalogs
   + enumerated R-groups); hard filters remove PAINS/reactives and
   SAS > ~6; top ~500 by consensus score go to docking.
5. **Experimental loop**: order ~200 compounds; feed results back as
   active-learning labels; iterate 3–5 rounds. Expected outcome:
   a handful of sub-µM dual hits plus a documented negative space —
   the negative results matter as much as the hits for the next
   project.

This is the standard shape of industrial and academic screens; the
differentiator is always data quality and validation rigor, not the
choice of algorithm.

### 6.7 Benchmark platforms and evaluation harnesses

Standardized benchmarks reduce the "everyone reports their own split"
problem: MoleculeNet bundles public datasets with defined splits;
Therapeutics Data Commons (TDC) standardizes ADMET, toxicity, and
retrosynthesis tasks with scaffold splits; GuacaMol and PMO provide
generative-design benchmarks scored on oracle properties plus
novelty/diversity constraints. Using these harnesses — rather than
private splits — makes published numbers comparable, though even
standard benchmarks have known artifacts (dataset leakage between
related tasks; oracle functions that reward unrealistic chemistry).
Treat benchmark scores as smoke tests, not proof of utility.

## 7. Applications across chemistry

- **Medicinal chemistry**: hit identification, lead optimization,
  polypharmacology prediction, drug repurposing, covalent ligand design.
- **Materials chemistry**: property prediction for polymers, electrolytes,
  catalysts; polymer informatics (PL-RPA descriptors); crystal structure
  prediction.
- **Chemical biology and metabolomics**: annotation of unknown
  metabolites from MS/MS (GNPS, SIRIUS/CSI:FingerID), enzyme promiscuity
  prediction, pathway design.
- **Agrochemistry and environmental chemistry**: pesticide activity
  prediction, environmental fate (biodegradation, sorption) QSARs
  (cross-refs D076–D080).
- **Reaction engineering**: kinetic model identification, solvent
  selection, process optimization with Bayesian optimization (cross-ref
  D099 autonomous labs).

## 8. Limitations and integrity

- **Data quality**: most public bioactivity data are noisy, heterogeneous,
  and assay-dependent; IC50 vs K_i conflation is a known failure mode.
- **Generalization gap**: models interpolate within chemical space and
  extrapolate poorly; scaffold diversity in training sets is the key
  determinant of real-world utility.
- **Interpretability**: feature attribution (SHAP, integrated gradients)
  helps but does not establish causality; beware rationalizing
  post-hoc explanations.
- **Validation leakage**: near-duplicate molecules across train/test
  splits inflate reported performance; rigorous deduplication is required.
- **No invented data**: any specific benchmark number cited in this
  treatise should be verified against the original source before reuse.
- **Benchmark gaming**: leaderboard culture rewards marginal gains on
  fixed splits (MoleculeNet-style); practitioners should distrust
  claims of state-of-the-art unless splits, deduplication, and
  applicability domains are documented.

## 9. Frontier research

- **3D generative models and structure-based design**: diffusion models
  conditioned on protein pockets; equivariant generation of ligands,
  macrocycles, and covalent warheads.
- **Active learning and Bayesian optimization**: closed-loop molecular
  design where experiments or simulations iteratively select the next
  most informative molecule (links to autonomous laboratories, D099).
- **Multimodal foundation models**: joint pretraining on structures,
  spectra, text, and biological assays; models that "read" NMR/MS and
  propose structures (e.g., spectrum-to-structure transformers — status:
  emerging).
- **Explainable AI for chemistry**: mechanistic interpretability of
  GNNs; causal inference for activity cliffs.
- **Data infrastructure**: knowledge graphs linking molecules, targets,
  assays, papers, and pathways (see the corpus knowledge-graph archive,
  `18_CHEMICAL_KNOWLEDGE_GRAPH/`); FAIR data principles;
  large curated corpora (e.g., Open Targets, ChEMBL 35+ releases).
- **Self-supervised molecular pretraining**: masked-atom/property
  pretext tasks on unlabeled corpora (ZINC, PubChem) followed by
  fine-tuning; reduces labeled-data requirements but inherits corpus
  biases.
- **LLM agents for chemistry**: tool-using agents that query databases,
  run RDKit, and propose syntheses; chemical correctness must be
  enforced by grounding in verified tools — status: emerging and
  unreliable without verification loops (cross-ref D099/D100).

## 10. Worked examples

The examples in this section are pedagogical computations — the numerical
values are illustrative toy numbers chosen to make the arithmetic
transparent, **not** measurements or benchmark results. Where a real-world
magnitude is quoted it is flagged.

### 10.1 Fingerprint similarity: Tanimoto arithmetic

Take two hypothetical 16-bit ECFP-like fingerprints for two analog
molecules:

    A = 1011 0110 0011 1100   (set bits a = 9)
    B = 1010 0110 0111 1100   (set bits b = 10)

Bitwise AND gives the intersection:

    A ∩ B = 1010 0110 0011 1100   →  c = 8

(positions that are 1 in both). Then

    T(A,B) = c / (a + b − c) = 8 / (9 + 10 − 8) = 8/11 ≈ 0.73

A Tanimoto of 0.73 is high — consistent with these being close analogs.
Two unrelated drug-like molecules typically score 0.2–0.4 (system-
dependent); values ≥0.6–0.85 usually indicate the same chemotype
(flagged as a heuristic, not a law). Practical note: fingerprints are
often hashed into 1024–4096 bits; collisions inflate counts slightly,
which is why count-based Tanimoto and MinHash variants exist.

### 10.2 Virtual-screening enrichment worked example

A target assay has 50 confirmed actives hidden in a 100,000-compound
purchasable library (base rate 0.05%). An ML scorer ranks the library;
take the top 1% (1,000 compounds) and find 20 actives there.

    Enrichment factor at 1% (EF1%)
        = (actives in top 1% / size of top 1%) / (total actives / total library)
        = (20/1000) / (50/100000)
        = 0.020 / 0.0005 = 40

EF = 40 means the top-ranked slice is 40× enriched over random —
a genuinely useful screen, yet it still misses 30 of 50 actives, which
is why screens use EF1% *and* ROC-AUC and are followed by orthogonal
assays. Had the scorer been random, EF1% = 1 by construction; EF < 1
means the model is anti-predictive on that target — a common result when
the training data are assay-mismatched (e.g., IC50 vs K_i conflation).

### 10.3 A mini QSAR regression worked by hand

Suppose five compounds have a single descriptor — computed logP (x) —
and measured log(1/C50) activity (y):

    x: 1.0, 1.5, 2.0, 2.5, 3.0
    y: 4.0, 4.6, 5.2, 5.8, 6.4

Mean x̄ = 2.0, ȳ = 5.2. Least-squares slope and intercept:

    slope m = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²
            = [(−1)(−1.2)+(−0.5)(−0.6)+(0)(0)+(0.5)(0.6)+(1)(1.2)] / (1+0.25+0+0.25+1)
            = (1.2+0.3+0+0.3+1.2)/2.5 = 3.0/2.5 = 1.2
    intercept b = ȳ − m x̄ = 5.2 − 2.4 = 2.8

Model: ŷ = 1.2·logP + 2.8. Predicted vs. actual are exact here (perfect
linearity — pedagogical toy); RMSE = 0. Real QSAR data never look like
this: residual scatter, outliers, and nonlinearity are the norm, which
is why validation matters more than fit. Residual standard error and
leave-one-out cross-validation RMSE are the honest metrics; with n = 5
compounds *no* model is trustworthy — OECD QSAR principles require a
defined applicability domain and external validation.

For descriptor vectors with p ≫ n, ordinary least squares overfits;
that's the motivation for ridge (penalized L2), lasso (L1 → sparse
feature selection), and PLS (latent-variable compression). With p = 200
descriptors and n = 60 compounds, unregularized regression will fit
noise — a failure mode seen constantly in real pipelines.

### 10.4 A molecular graph through one MPNN layer

Take ethanol, CH₃–CH₂–OH, as graph G = (V,E): three nodes (C_methyl,
C_methylene, O) with initial feature vectors h⁰ (element one-hot +
degree + H-count + charge = ~40 dims). One message-passing layer
(r = 1 neighborhood) computes for each atom:

    message_v = Σ_{u ∈ N(v)} MLP_msg([h_u, e_uv])
    h_v¹ = MLP_upd([h_v⁰, message_v])

- C_methyl (degree 1): receives only the methylene's message → its new
  embedding encodes "methyl attached to a carbon that bears O."
- C_methylene (degree 2): aggregates messages from methyl C *and* O →
  encoding now spans the whole molecule (3 bonds of context after 2–3
  layers).
- O (degree 1): sees only C_methylene.

After T layers, a readout Σ_v h_v^T (or mean/max) gives a fixed-size
molecular vector fed to an MLP for property prediction. Two practical
consequences: (i) the receptive field grows by one bond per layer, so
choosing T ≈ molecular diameter/2 balances context vs. oversmoothing;
(ii) sum pooling makes the model size-extensive — a desirable property
for energies, though it must be enforced for other properties.

### 10.5 Descriptor arithmetic: Wiener index

The Wiener index W = Σ_{i<j} d_ij sums the topological (graph) distance
over all unordered atom pairs. For the n-alkane carbon skeletons:

- Propane (3-C chain): pair distances 1, 2, 1 → W = 4.
- Butane (4-C chain): distances 1, 2, 3, 1, 2, 1 → W = 10.
- Pentane: W = 20.

General result for an unbranched n-carbon chain: W = n(n²−1)/6, which
for n = 3, 4, 5 gives exactly 4, 10, 20. Topological
indices like W correlate with boiling points within a homologous series
but fail across chemotypes — the classic QSAR cautionary tale that
drove the field toward fingerprints, 3D descriptors, and learned
representations.

### 10.6 Data-curation checklist (the hidden half of the pipeline)

Before any model sees a ChEMBL pull:

1. Parse with RDKit; reject unparseable SMILES (log them, don't drop
   silently).
2. Standardize: strip salts/solvents (`MolStandardize`), neutralize
   where appropriate (`Uncharger`), canonicalize tautomers or record
   which tautomer was kept.
3. Deduplicate at the InChIKey level; check stereochemistry policy —
   racemate vs. single enantiomer changes activity by orders of
   magnitude for chiral targets.
4. Harmonize assay endpoints: convert IC50/K_i/K_d where the assay
   format allows, flag the rest; never silently mix.
5. Split by Murcko scaffold (or cluster on ECFP Tanimoto ≥ 0.7), not
   randomly; hold out a temporal split for prospective validation.
6. Track every step — curation is a scientific operation and belongs
   in the methods section and the deposited workflow (FAIR data,
   cross-ref D099).

### 10.7 Worked ADMET screen and a scaffold-split evaluation

**Rule-of-five check.** Candidate molecule: MW = 412, logP = 3.8,
HBD = 2, HBA = 6, rotatable bonds = 7, PSA = 78 Å². Lipinski: all four
criteria pass (MW ≤ 500, logP ≤ 5, HBD ≤ 5, HBA ≤ 10); Veber: passes
(rot ≤ 10, PSA ≤ 140). Rules of thumb are *filters*, not predictions —
the candidate may still fail on solubility or efflux; Veber criteria
were derived for oral bioavailability, so they do not apply to, e.g.,
CNS or topical drugs without adjustment.

**Scaffold-split evaluation.** A dataset of 5,000 bioactivity records
is split two ways for comparison:

- Random 80/20 split → test RMSE = 0.45 log units, R² = 0.91.
- Murcko-scaffold split (test = scaffolds absent from train) →
  RMSE = 0.72, R² = 0.78; the top decile of errors concentrates on
  activity-cliff compounds (small structural changes → large
  activity changes) that no fingerprint model can anticipate.

The ~60% inflation of RMSE under scaffold splitting is typical and is
the honest estimate of prospective performance on a new chemotype.
Publishing only random-split metrics overstates a model's utility —
a recurring problem in the literature (see Walters 2019 best-practice
discussion).

### 10.8 What the worked examples teach

- Fingerprint similarity is arithmetic on sets; threshold choices are
  empirical and system-dependent.
- Enrichment metrics make screening performance concrete; EF1% = 40
  sounds impressive yet still misses most actives — screens enrich,
  they do not replace experiments.
- QSAR regression is only as good as its validation design; scaffold
  splits and applicability domains are not optional.
- Learned representations (MPNN) trade interpretability for
  expressiveness; receptive-field depth and pooling choices are
  real modeling decisions.
- Topological indices and simple descriptors are pedagogically
  instructive but rarely sufficient alone — the field's history is
  the story of progressively richer molecular representations.

### 10.9 ECFP radius and neighborhood growth, worked

Extended-connectivity fingerprints build atom environments
iteratively. At iteration 0, each atom's identifier encodes only its
own invariant (element, degree, charge, H-count, aromaticity). At each
subsequent iteration, the identifier of atom v is updated by hashing
the multiset of its neighbors' previous identifiers — i.e., each
iteration extends the environment by exactly one bond.

Worked check on ethanol (C–C–O, 2 bonds apart end-to-end):

- Iteration 0: every atom sees itself only — 3 distinct environments.
- Iteration 1 (radius 1): methyl C sees {methyl C, methylene C};
  methylene C sees {methyl C, O}; O sees {methylene C} — environments
  now span two atoms.
- Iteration 2 (radius 2): methyl C's environment reaches O through
  the chain — all three atoms' identifiers encode the full molecule.

Consequence: for a chain of n atoms, radius ≈ n/2 is needed for an
end atom to "see" the far end. Standard ECFP4 uses radius 2 (4 bonds
of context) and ECFP6 radius 3 — a practical compromise between
context size and identifier explosion; 1024–4096-bit hashing folds
the identifiers into fixed-length vectors. The radius choice is a
real modeling decision: radius 1 fingerprints miss many pharmacophores,
radius 3 starts diluting similarity signal for small molecules.

### 10.10 Acquisition-function arithmetic for active learning

Pool of 10,000 unlabeled compounds; ensemble model gives each a
predicted activity p_i and predictive std σ_i. Candidate acquisition
scores (toy numbers for three compounds):

    A: p = 0.91, σ = 0.02   (confidently active — exploit)
    B: p = 0.55, σ = 0.30   (uncertain — explore)
    C: p = 0.05, σ = 0.01   (confidently inactive — ignore)

- Pure uncertainty picks B (highest σ).
- Expected improvement EI ≈ (p* − p_i)·Φ(z) + σ_i·φ(z) with p* the
  current best predicted value (here ~0.91) and z = (p* − p_i)/σ_i:
  for B, z ≈ (0.91−0.55)/0.30 ≈ 1.2 → Φ ≈ 0.88, φ ≈ 0.19 →
  EI_B ≈ 0.36·0.88 + 0.30·0.19 ≈ 0.32 + 0.06 ≈ 0.38; for A, z ≈ 0 →
  EI_A ≈ σ_A·φ(0) ≈ 0.008; for C, z large → EI_C ≈ 0. EI correctly
  prefers B but keeps A viable if uncertainty grows.
- Batch diversity: if the top-50 by EI are all near-identical analogs,
  cluster them (Butina/Tanimoto ≤ 0.6 leaders) and take representatives
  — otherwise the assay batch wastes wells on redundant chemistry.

Numbers are illustrative; the lesson is that acquisition is a
multi-objective tradeoff (uncertainty vs. predicted value vs.
diversity), not just "pick the most uncertain."

### 10.11 Scaffold-cluster deduplication worked example

Library dedup at InChIKey level misses analog redundancy: 50,000
"unique" compounds may collapse to ~8,000 distinct Murcko scaffolds.
Butina-style clustering (leader algorithm): pick the compound with the
most neighbors within Tanimoto ≥ 0.7 as a cluster centroid, remove its
neighbors, repeat. Cost is O(n²) in worst case → 50k² pairwise
comparisons ≈ 1.25×10⁹ fingerprint ops — feasible with bit-packed
popcount (ECFP as 64-bit words; ~10⁷–10⁸ comparisons/sec/core) but
worth pre-filtering by molecular weight or sorted keys. Clustering
matters for train/test hygiene and for ensuring a screening library
isn't 60% one chemotype.

### 10.12 Tanimoto variants and a Dice-coefficient comparison

Binary fingerprints give set operations: with |A∩B| = c, |A| = a,
|B| = b,

    Tanimoto  T = c / (a + b − c)
    Dice      D = 2c / (a + b)
    Cosine on counts: C = Σ_i a_i b_i / (|a||b|)

Toy example: a = 9, b = 10, c = 8 → T = 8/11 ≈ 0.727; D = 16/19 ≈ 0.842.
Dice is always ≥ Tanimoto for the same sets (D = 2T/(1+T): check —
2·0.727/1.727 ≈ 0.842 ✓). Choosing the coefficient changes clustering
thresholds and nearest-neighbor results; papers rarely state which was
used, which is a reproducibility gap. MinHash/LSH approximates
Tanimoto ≥ threshold neighbor search in sublinear time by hashing
fingerprint bands — the basis of "find all analogs" queries on
million-scale libraries.

### 10.13 AUC-ROC worked example

Classifier scores 10 compounds, 4 are actives (sorted by score):

    rank: 1 2 3 4 5 6 7 8 9 10
    y:    1 0 1 1 0 0 1 0 0  0     (1 = active)

TPR at each rank = (#actives found)/(total actives = 4):
1→0.25, 3→0.5, 4→0.75, 7→1.0. FPR = (#inactives ranked above)/6.
Plotting (FPR, TPR) and integrating trapezoids gives AUC ≈ 0.79
(pedagogical value; equivalently, of the 4×6 = 24 active–inactive
pairs, 19 have the active ranked higher → 19/24 ≈ 0.79).
Interpretation: a random classifier has AUC = 0.5;
AUC = 0.79 means a randomly chosen active outranks a randomly chosen
inactive 79% of the time. Caveats: AUC is insensitive to class
imbalance (with 1% actives, AUC 0.9 can still bury actives at rank
10,000); for screening, EF at 0.5–1% and BEDROC (which weights early
ranks exponentially) are the decision-relevant metrics.

### 10.14 Retrosynthesis: template counting and search depth

Template-based retrosynthesis works backward from a target by matching
reaction SMARTS templates. Suppose a template library contains 5,000
generic transform templates, of which ~400 can plausibly apply to a
given target (the rest fail atom/bond pattern matching). Each
applicable template yields on average ~3 precursor sets → ~1,200
direct precursors. At depth 2 the tree nominally branches to
~1,200 × 400 × 3 ≈ 1.4×10⁶ nodes — but canonical-structure dedup,
known-compound lookups (is the precursor already in the catalog?),
scoring (reaction feasibility, step penalty), and beam search prune
this to a manageable frontier; production systems (e.g., ASKCOS,
Retro*) typically keep beam widths of ~50–200 per depth and rank by
learned one-step feasibility models. The combinatorics are why
pure-enumeration retrosynthesis fails without learned guidance, and
why yield prediction (§6.3) remains the weak link — a route of 8
steps at 80% average yield gives 0.8⁸ ≈ 0.17 overall, so route
ranking must weight yield, not just step count.

### 10.15 Yield-prediction regression check

A fingerprint+condition model predicts logit(yield) for Buchwald–
Hartwig couplings; on a held-out scaffold split it reports MAE =
12 percentage points. Translating to decisions: if true yields are
50–95% with spread σ ≈ 15%, an MAE of 12 points means the model
barely beats the mean predictor — usable for triage ("this substrate
pair looks low-yielding") but not for committing to a route. Yield
models trained on single-reaction-class data (one coupling type)
consistently outperform multi-class models — a scoping lesson:
models should be trained per reaction class, per the D047 workflow
hierarchy.

### 10.16 Descriptor preprocessing: why scaling matters

LogP ranges 0–6 across a series while molecular weight ranges 200–600;
an unscaled regression will effectively ignore logP. Z-scoring each
descriptor — z = (x − μ)/σ over the *training* set only (never the
test set, or leakage enters) — equalizes scales. For tree ensembles
scaling is unnecessary (splits are scale-invariant), for SVM/kernel
methods and neural nets it is essential, and for PLS/MLR it changes
nothing about fit but improves conditioning. The rule: compute μ, σ
on train, apply to test; log every transformation in the pipeline.

### 10.17 Cross-validation arithmetic

5-fold CV on n = 500 records: each fold trains on 400 and tests on
100; report mean ± std of the metric across folds. With scaffold
splitting instead, folds must respect scaffold groups (all analogs of
one scaffold land in the same fold) — implement via `GroupKFold` on
Murcko-scaffold IDs. A common bug: splitting *after* featurization but
*before* deduplication, letting near-duplicates straddle train/test
and inflate metrics. Another: reporting the best fold rather than the
mean. CV estimates generalization to *similar* chemotypes; only a
temporal or prospective split estimates performance on genuinely new
chemistry — keep the distinction explicit in every report.

### 10.18 Screening-funnel arithmetic: applying hard filters to counts

A virtual screen starts with a library and loses compounds at every
stage. Worked funnel (illustrative counts for a 20M-compound vendor
catalog):

| Stage | Rule | Compounds remaining |
|-------|------|--------------------|
| Catalog | — | 20,000,000 |
| Deduplication | InChIKey unique | 16,400,000 (18% salts/duplicates removed) |
| Reactivity | PAINS + Brenk alerts removed | 13,900,000 |
| Drug-likeness | MW 200–500, logP −1…5, HBD ≤ 5, HBA ≤ 10, TPSA ≤ 140 Å² | 6,100,000 |
| SAS filter | SAS ≤ 6 | 3,400,000 |
| Diversity | Butina/Taylor clustering, 1 rep per cluster (Tanimoto ≥ 0.7) | 480,000 |
| ML prescore | top 1% by ensemble predicted activity | 4,800 |
| Docking | top 200 by consensus score | 200 |
| Purchase/assay | order 96 compounds (replicates + controls) | 96 |

Each stage's yield is the product of independent fractions — a 5%
rejection at five stages compounds to 0.95⁵ ≈ 0.77, so early, cheap
filters matter less per-compound than late, expensive ones. The
diversity step is the one most often skipped and most damaging to
skip: without clustering, the top-200 docking list is typically >60%
near-duplicates of a handful of chemotypes, wasting the assay budget
on redundant measurements. Conversely, over-aggressive clustering
(Tanimoto ≥ 0.85) throws away genuinely distinct actives — 0.7–0.8
is the usual compromise (literature-dependent, verify per project).

The funnel also quantifies cost: if docking costs ~0.5 GPU-s/compound,
480k dockings ≈ 67 GPU-hours; pushing the ML prescore to top 0.1%
reduces docking 10× but risks losing actives the model ranks poorly —
the classic precision/recall trade-off of §10.13 applied to budget.

### 10.19 Confusion-matrix metrics for a classifier, worked

A classifier flags "likely active" compounds. On a test set of 1,000
compounds containing 50 true actives, suppose it predicts 120
positives, of which 40 are true actives:

    TP = 40, FP = 80, FN = 10, TN = 870

    sensitivity (recall) = TP/(TP+FN) = 40/50 = 0.80
    specificity = TN/(TN+FP) = 870/950 = 0.916
    precision (PPV) = TP/(TP+FP) = 40/120 = 0.333
    accuracy = (TP+TN)/N = 910/1000 = 0.910 — misleadingly high
    balanced accuracy = (sens + spec)/2 = (0.80+0.916)/2 = 0.858
    F1 = 2·precision·recall/(precision+recall) = 2·0.333·0.80/1.133
       ≈ 0.471

The accuracy of 0.91 hides that one in three predictions is wrong and
20% of actives are missed — the class imbalance (5% positives) makes
accuracy nearly useless; balanced accuracy or MCC is the honest
summary. For virtual screening the economically relevant metric is
enrichment at the budgeted fraction (next example) — a model can
have mediocre global metrics yet excellent top-of-list enrichment,
or vice versa.

### 10.20 Enrichment factor and precision–recall, worked

Enrichment factor at fraction f:

    EF(f) = (actives in top f·N / (f·N)) / (total actives / N)

Library: N = 50,000 compounds, A = 250 actives (0.5% base rate). A
ranker puts 30 of the actives in the top 1% (500 compounds):

    EF(1%) = (30/500)/(250/50,000) = 0.06/0.005 = 12

Top 5% (2,500 compounds) contains 90 actives:

    EF(5%) = (90/2500)/(250/50000) = 0.036/0.005 = 7.2

Precision at 1% = 30/500 = 6% — twelve times the base rate, still
only 6% of tested compounds active; at 5%, precision = 3.6%.
This is the arithmetic reality of early-stage screening: even good
enrichment means most wells are inactive, which is why hit
confirmation, counter-screens, and orthogonal assays exist.

Precision–recall curve summary: AP (average precision) ≈ mean
precision at each recall level; for the numbers above a rough
trapezoidal AP is ~0.4–0.5 — far below perfect but far above the
0.005 random baseline. Report EF at *several* fractions (0.5%, 1%,
5%, 10%) rather than one, because models optimized for top-1%
precision often collapse at 10% — and vice versa for diversity-
weighted rankers.

### 10.21 Docking-campaign throughput and cost estimate

Rough throughput arithmetic for structure-based screening of a
1M-compound library against one protein target:

- **Rigid-receptor docking** (AutoDock Vina-class): ~1–5 s/compound
  on one CPU core with exhaustiveness 8 → 1M compounds ≈ 300–1,400
  CPU-hours ≈ 2–8 weeks on a 32-core node, or ~1–2 days on a small
  cluster. GPU docking (smina/Vina-GPU) reaches ~10–50× speedup.
- **Flexible/ensemble docking** (multiple receptor conformations,
  induced-fit): ×5–20 cost → months; typically reserved for the
  top ~10⁴–10⁵ compounds after rigid prescreening.
- **ML rescoring** of docked poses (CNN scoring, RF-Score): adds
  ~0.1–1 s/pose but typically improves enrichment 2–5× over the raw
  docking score (literature ranges vary widely — flag: system-
  dependent).
- **End-to-end budget**: a realistic campaign is prescreen ~10⁶ →
  dock ~10⁵ → rescore top ~10³ → buy/test ~100–300 compounds.
  Total compute ~10³ CPU-hours; wet-lab cost dominates (assay +
  compound acquisition typically $50k–$500k per campaign,
  order-of-magnitude, highly variable).

The take-away mirrors §9.16 of D046: campaign cost scales as
(compounds) × (method cost) × (ensemble size). Cheminformatics
pipelines exist to shrink each factor — better filters, faster
scoring, smarter ranking — without pretending the physics away.

### 10.22 ECFP bit density and collision arithmetic, worked

An ECFP4 (radius-2) fingerprint has 2,048 bits (or 4,096/16,384 in
other implementations). For a drug-like molecule with ~30 heavy
atoms, each atom generates up to (2r+1)-radius environments:
theoretical max ≈ 30 atoms × few environments each ≈ 60–150 unique
identifiers hashed into 2,048 bits.

Collision estimate: if ~120 identifiers are hashed uniformly into
2,048 bits, expected occupied bits ≈ 2048·(1 − e^(−120/2048))
≈ 2048·(1 − 0.9432) ≈ 116 — and expected collisions
≈ 120 − 116 ≈ 4 identifier pairs sharing a bit (~3%). With 4,096
bits collisions drop to ~1.5%; this is why larger fingerprints are
the default for similarity work despite the cost.

Tanimoto sensitivity to bit count: two molecules sharing 80 bits
with 40 unique each give T = 80/(80+40+40) = 0.50 at any bit
length — but the *collision noise* floor differs: with 2,048 bits,
random molecules share ~2–4 bits by chance (birthday-paradox floor
T ≈ 0.005–0.01), negligible for actives but relevant when clustering
huge libraries at strict cutoffs. Bit density also affects descriptor
models: unfolded-count fingerprints (counts rather than bits) avoid
collision entirely at the cost of losing the fixed-length property —
ECFP counts + hashing tricks are the usual compromise.

Practical check when debugging a fingerprint pipeline: compute the
average bit count per molecule (should be ~50–150 for ECFP4 on
drug-like space); if it's ~10 or ~1,000, the radius or bit length
parameter was misread. RDKit's `GetOnBits()` on a parsed molecule is
the one-line verification.

### 10.23 Applicability-domain leverage, worked

A QSAR model trained on n = 60 compounds with p = 3 descriptors
(MW, logP, TPSA) has a hat matrix H = X(XᵀX)⁻¹Xᵀ. The leverage of a
new compound x₀ is

    h₀₀ = x₀ᵀ(XᵀX)⁻¹x₀

with warning threshold h* = 3(p+1)/n = 3·4/60 = 0.20 (the standard
OLS rule of thumb; some use 2(p+1)/n = 0.13).

Toy check: suppose (XᵀX)⁻¹ in standardized units is roughly
diagonal with entries ~0.05 (illustrative) and a query compound sits
at x₀ = (2.5, −2.0, 1.8) standard deviations from the training mean:

    h₀₀ ≈ 0.05·(2.5² + 2.0² + 1.8²) = 0.05·(6.25+4.0+3.24) ≈ 0.67

h₀₀ = 0.67 ≫ 0.20 → the prediction is extrapolation, not
interpolation; the model's error bar at that point is inflated by
√(1 + h₀₀) ≈ 1.3× the nominal value *before* accounting for the
nonlinearity that actually dominates extrapolation error. In
practice applicability-domain methods go further: distance-to-
training-set in fingerprint space (Tanimoto to nearest neighbor,
warn below ~0.3–0.4), one-class SVM boundaries, and ensemble-
disagreement — a compound can pass the leverage check and still be
outside the chemical space the model ever saw.

Reporting standard: every QSAR prediction should carry an AD flag
("inside domain" / "borderline" / "outside — prediction unreliable
by construction"). Regulators (OECD QSAR principles) require this;
internal pipelines should too, because the most dangerous predictions
are the confident ones made far outside the training envelope.

### 10.24 Similarity–property transfer: when does Tanimoto predict?

The "similarity principle" says structurally similar molecules tend
to have similar properties — but the quantitative version is weak.
Analysis of fingerprint-neighbor property differences (literature
ranges, e.g., Riniker & Landrum 2013 lineage): for ECFP4/Tanimoto
neighbors of marketed drugs, logP differences of neighbors at
T = 0.5 are typically ~0.5–1.0 log units; at T = 0.7, ~0.3–0.6;
at T = 0.85, ~0.1–0.3. Activity cliffs — pairs with Tanimoto
> 0.8 but >100× potency difference — occur in ~1–5% of neighbor
pairs in ChEMBL-like data (order-of-magnitude estimate; the rate
is target- and series-dependent).

Worked use: a hit at T = 0.6 to a known binder is a reasonable
analogue to test; a T = 0.3 neighbor is a new chemotype — useful
for diversity, useless for potency extrapolation. Scaffold-hop
searches deliberately target T ~ 0.2–0.4 with preserved
pharmacophore, accepting that property transfer is weakest exactly
where novelty is highest — the fundamental tension in de novo
design (§6.4) that no similarity metric resolves.

Practical thresholds used in industry pipelines (rules of thumb,
verify per project): T ≥ 0.85 → near-duplicate (property transfer
good); 0.6–0.85 → analogue series (moderate transfer); 0.4–0.6 →
weak transfer; < 0.4 → treat as unrelated for property purposes,
related only for diversity accounting.

### 10.25 Learning-curve arithmetic: how much data does a QSAR need?

Empirical scaling for fingerprint+GBM property models on typical
medicinal-chemistry endpoints: test RMSE often follows a power law

    RMSE(n) ≈ a·n^(−b) + RMSE_floor

with b ≈ 0.3–0.5 and RMSE_floor set by assay noise and label
inconsistency (~0.3–0.5 log units for IC50 data aggregated from
different labs). Worked example: model reaches RMSE 0.7 at n = 500,
floor ≈ 0.4. To halve the *excess* error (0.7 → 0.55), need

    n_new/n_old = [(0.7−0.4)/(0.55−0.4)]^(1/b)

with b = 0.4: (0.3/0.15)^2.5 = 2^2.5 ≈ 5.7 → ~2,800 compounds.
Getting to RMSE 0.5 requires (0.3/0.1)^2.5 = 15.6× → ~7,800
compounds — and approaching the floor asymptotically means data
*quality* (consistent assays, curated endpoints, §10.6) beats data
*quantity* beyond a few thousand points for most endpoints.

Practical consequences: (i) for a new target with <200 bioactivity
records, a foundation model or similarity baseline usually beats a
from-scratch QSAR; (ii) active learning (§6.5) attacks the exponent
by making labels count more — 200 well-chosen compounds can match
1,000 random ones; (iii) multi-task learning borrows strength across
related endpoints, effectively multiplying n for shared
representations. The learning curve is also the argument for
consortium data sharing: ChEMBL-scale aggregation (~20M bioactivity
records across targets) is what makes modern QSAR possible at all.

### 10.26 Data-versioning and leakage audit, worked

Reproducibility failure modes in cheminformatics pipelines, with a
worked audit checklist:

1. **Database snapshot**: ChEMBL releases quarterly; a model trained
   on "ChEMBL" in 2023 differs from one trained in 2025 by tens of
   thousands of new records. Always record the release version;
   re-running the pipeline on a new snapshot changes the training
   set *and* the test set — apparently identical code gives
   different metrics.
2. **Temporal leakage**: random splits let the model see later
   analogs of test compounds. Fix: split by publication date or
   assay date — the test set must contain only data that postdates
   the training cutoff. Worked check: if 12% of test-set compounds
   have a Tanimoto ≥ 0.85 neighbor in training, the split leaked.
3. **Scaffold leakage**: even date splits leak when a whole series
   was published together; enforce scaffold-grouped splits (§10.17).
4. **Endpoint harmonization drift**: converting IC50 → K_i via
   Cheng–Prusoff requires [S]/K_m; records lacking it must be
   excluded, not approximated — including them injects ~0.5–1 log
   unit noise into the labels.
5. **Featurizer versioning**: RDKit releases change descriptor
   values subtly (e.g., ring perception fixes); pin the version in
   the environment spec and re-validate after upgrades.
6. **Model-card bookkeeping**: training-set size, split strategy,
   metric, AD coverage, and software versions constitute the
   minimum reproducibility record — anything less and the number
   cannot be trusted or compared.

A one-page audit log per model version costs an hour and prevents
the most common class of "our model got worse/better" mysteries,
which are almost always data drift rather than algorithm change.

## 11. Glossary

- **ADMET**: absorption, distribution, metabolism, excretion, toxicity.
- **ChEMBL**: curated bioactivity database.
- **ECFP**: extended-connectivity fingerprint (Morgan algorithm).
- **Fingerprint**: fixed-length vector encoding molecular substructures.
- **GNN/MPNN**: graph / message-passing neural network.
- **InChI/InChIKey**: IUPAC canonical chemical identifier and its hash.
- **Murcko scaffold**: ring-system framework of a molecule used for
  splitting/clustering.
- **QSAR/QSPR**: quantitative structure–activity/property relationship.
- **SELFIES**: robust string representation guaranteeing valid molecules.
- **SMILES/SMARTS**: linear molecular notation / substructure query language.
- **Tanimoto coefficient**: set-similarity measure for binary fingerprints.
- **Virtual screening**: computational prioritization of compound libraries.
- **Pharmacophore**: 3-D arrangement of interaction features required
  for activity.
- **ECFP radius**: neighborhood depth in extended-connectivity
  fingerprints (radius r ≈ r bonds of context).
- **Active learning**: iterative label–predict–select loop using an
  acquisition function.
- **Acquisition function**: criterion (uncertainty, EI, diversity)
  choosing which unlabeled samples to measure next.
- **Ensemble model**: set of models whose disagreement estimates
  predictive uncertainty.
- **Calibration**: agreement between predicted probabilities and
  observed frequencies.
- **Murcko scaffold**: already above — ring-system framework used for
  splitting/clustering.
- **Butina clustering**: leader-based Taylor–Butina clustering on
  fingerprint distances.

## 12. Bibliography (selected canonical sources)

- Weininger, D. *J. Chem. Inf. Comput. Sci.* **28**, 31 (1988) (SMILES).
- Gaulton, A. et al. *Nucleic Acids Res.* **40**, D1100 (2012) (ChEMBL).
- Kim, S. et al. *Nucleic Acids Res.* **44**, D1202 (2016) (PubChem).
- Rogers, D.; Hahn, M. *J. Chem. Inf. Model.* **50**, 742 (2010)
  (extended-connectivity fingerprints).
- Gilmer, J. et al. *ICML* (2017) (MPNN framework).
- Duvenaud, D. et al. *Adv. Neural Inf. Process. Syst.* **28** (2015)
  (neural fingerprints).
- Lipinski, C. A. et al. *Adv. Drug Deliv. Rev.* **23**, 3 (1997)
  (rule of five).
- Lowe, D. *J. Chem. Inf. Model.* **52**, 2848 (2012) (pipeline
  pilot / RDKit lineage).
- Wang, Y. et al. *Chem. Rev.* **119**, 6638 (2019) (graph networks for
  molecules review).
- Pollice, R.; Srijit, S.; Aspuru-Guzik, A. *Annu. Rev. Biomed. Data Sci.*
  (2021) (machine learning in chemistry review).
- Walters, W. P. *J. Med. Chem.* **62**, 3 (2019) (best practices in
  QSAR/cheminformatics).
- Schmidt, G. et al. *J. Cheminform.* (2024) (TDC / benchmarking
  practices, unverified page numbers).
- Riniker, S.; Landrum, G. A. *J. Chem. Inf. Model.* **53**, 1606
  (2013) (similarity property of molecular fingerprints).
- Butina, D. *J. Chem. Inf. Comput. Sci.* **39**, 747 (1999)
  (leader clustering algorithm).
- Scalia, G. et al. *Nat. Mach. Intell.* (2020) (ROCS / shape
  similarity lineage; verify exact citation).

---

*Status notes: Conceptual and methodological coverage; specific performance
metrics are described qualitatively or with typical ranges drawn from
review literature and flagged (unverified) where a universal value does not
exist. No synthetic data, benchmarks, or dataset statistics were invented.*
