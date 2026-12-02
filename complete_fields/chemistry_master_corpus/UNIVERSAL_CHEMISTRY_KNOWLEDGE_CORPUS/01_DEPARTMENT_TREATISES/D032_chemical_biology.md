---
title: "D032 — Chemical Biology"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D032_chemical_biology.md
document_type: document
last_reviewed: 2026-11-25
---
# D032 — Chemical Biology
- Domain ID: D032
- Department: VII — Biological, Medical and Pharmaceutical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (specialist agent G — v0.4 expansion: Hill-slope
  dose–response analysis, FRET binding math, free-drug/target-engagement
  correction, PROTAC DC50/Dmax worked example)
- Authoring agent: G (specialist agent for D031–D035)
- Status: draft
- Cross-references: D031, D033, D034, D035, D081, D082, D083, D084, D085

## 1. Definition and scope

Chemical biology is the discipline that applies the principles and tools of
chemistry — synthesis, reaction mechanism, physical-organic chemistry,
analytical chemistry, and computational modeling — to interrogate, perturb, and
understand biological systems. Where biochemistry (D031) describes the
chemistry of life as it exists, chemical biology asks how small molecules can
be designed to modulate, report on, or reprogram that chemistry.

The field's unifying logic is the **small-molecule perturbation paradigm**:
biology tells you a process matters; chemistry provides the reagents to test
it. Chemical biology sits between biochemistry and pharmacology: it shares
pharmacology's goal of modulating targets but pursues mechanistic questions
("what does this protein do?") as much as therapeutic ones ("can we drug it?").
Its modern scope includes chemical probes, covalent inhibitors, activity-based
protein profiling, chemical genetics, chemical proteomics, bioorthogonal
chemistry, and small-molecule imaging.

## 2. Historical development

- **Natural products as tools**: curare (tubocurarine), atropine, and morphine
  were used pharmacologically before their molecular targets were known.
  Dale and Loewi's experiments (early 1900s) used pharmacological probes to
  establish chemical neurotransmission — a landmark chemical-biology argument.
- **Mechanism-based probes**: penicillin's serendipitous discovery (Fleming
  1928) and its later use as an active-site probe for penicillin-binding
  proteins (PBP) and transpeptidases; Tosyl-L-phenylalanine chloromethyl
  ketone (TPCK) as a serine-protease inhibitor.
- **Activity-based protein profiling (ABPP)**: Cravatt's group developed
  activity-based probes in the 1999–2000s, using covalent warheads that label
  the active site of enzyme families, enabling proteome-wide profiling of
  serine hydrolases, cysteine proteases, and metalloproteases.
- **Chemical genetics**: Hartwell, Rinehart, and others championed small
  molecules as complements to genetics for dissecting pathways (yeast
  screens, "phenotypic screening" at scale).
- **Click chemistry**: Sharpless's CuAAC and copper-free SPAAC reactions
  (2000s) made bioorthogonal ligation routine, enabling live-cell labeling,
  protein–protein interaction mapping, and targeted therapeutics (PROTACs,
  antibody–drug conjugates).
- **Chemical epigenetics and PTM biology**: development of inhibitors and
  probes for histone-modifying enzymes (HDACs, methyltransferases) and for
  the "writers/readers/erasers" of post-translational modifications.
- **Targeted protein degradation**: PROTACs (Crews, 2001 onward) and molecular
  glues (thalidomide derivatives, IMiDs) redirected the ubiquitin–proteasome
  system to degrade proteins, opening a new modality distinct from inhibition.

## 3. Mathematical and quantitative foundations

Chemical biology is quantitative at three levels:

- **Binding and occupancy**: ligand–protein association follows mass action;
  fractional occupancy θ = [L]/(K_D + [L]) for simple binding, modified by
  cooperativity (Hill coefficient n_H). Cellular potency is governed by
  free (unbound) drug concentration, not total.
- **Enzyme inhibition**: Cheng–Prusoff equation converts IC₅₀ to K_i under
  competitive conditions: K_i = IC₅₀/(1 + [S]/K_m). Dose–response curves fit
  to Hill equations; EC₅₀ vs K_d distinctions matter for functional assays.
- **Reaction kinetics of probes**: second-order rate constants k_inact/K_I
  for covalent inhibitors determine labeling efficiency; selectivity is the
  ratio of k_inact/K_I across competing targets.
- **Chemoproteomics quantification**: stable isotope labeling (SILAC, TMT,
  iTRAQ) and label-free LC-MS quantification compare probe-treated vs control
  proteomes; enrichment ratios identify targets.
- **Structure–activity relationships**: Hammett σ, ρ constants for electronic
  effects; Hansch π (hydrophobicity), σ, MR (molar refractivity) multiparameter
  QSAR; ligand efficiency LE = ΔG/HA = −RT ln(K_d)/N_heavy_atoms.

## 4. Physical and chemical principles underlying probes

A chemical probe must satisfy core criteria (often summarized as the
"rule of three" for chemical probes):

1. **Potency and selectivity** — binds the intended target at low nM–µM
   concentrations with minimal off-target activity.
2. **Mechanism of action** — a well-defined interaction (covalent, allosteric,
   orthosteric) that produces a measurable phenotype.
3. **Traceability** — a way to detect the probe: a handle (biotin, alkyne,
   azide), a fluorophore, a photoaffinity group, or a measurable phenotypic
   readout.

Key chemical reactions used in live systems:

- **Copper-catalyzed azide–alkyne cycloaddition (CuAAC)**: forms a stable
  1,2,3-triazole; the bioorthogonal classic. Copper toxicity limits in vivo
  use.
- **Copper-free SPAAC**: strained cyclooctynes react with azides without
  copper; widely used in live cells and animals.
- **Staudinger ligation**, **photo-click** reactions, and **tetrazine
  ligations** (inverse-electron-demand Diels–Alder; among the fastest
  bioorthogonal reactions) expand the toolkit.
- **Photoaffinity labeling**: diazirine or benzophenone groups generate
  reactive carbenes/nitrenes upon UV irradiation to trap the target.
- **Covalent warheads**: acrylamides (Michael acceptors targeting cysteine
  thiols), epoxides, boronic acids (proteasome, serine proteases), α,β-
  unsaturated carbonyls, and electrophilic phosphonates/fluorophosphonates
  (serine hydrolases).

## 5. Classes of chemical tools and probes

### 5.1 Covalent inhibitors and probes

Covalent drugs were historically avoided but are now a major modality
(e.g., ibrutinib, osimertinib, KRAS-G12C inhibitors sotorasib and adagrasib —
all approved medicines). Design principle: choose a warhead matched to a
nucleophilic residue (Cys, Ser, Lys, Tyr, His) near the binding site, with
the non-covalent recognition element providing selectivity. KRAS-G12C
inhibitors exemplify the "first-in-class" success: the mutated cysteine is
essentially unique, enabling otherwise "undruggable" targets.

### 5.2 Activity-based protein profiling (ABPP)

ABPP probes combine: (a) a recognition element that directs the probe to a
protein family; (b) a reactive warhead that forms a covalent bond with the
catalytic residue; (c) a reporter handle (biotin/azide/alkyne). Applied to
serine hydrolases (FP-biotin probes), cysteine proteases (DCG-04), and
metalloproteases, ABPP has mapped enzyme activities in disease models and
discovered off-target effects of drugs.

### 5.3 Chemical genetics and phenotypic screening

Small molecules are screened in cells, organoids, or model organisms for a
desired phenotype; hits are then traced to targets via pull-down, chemoproteomics,
or genetics (resistance mutations). This target-agnostic approach has yielded
drugs for intractable phenotypes (e.g., rapamycin's discovery from a soil
bacterium screen; iPSC reprogramming by small molecules).

### 5.4 Chemical tools for epigenetics

Small molecules targeting histone deacetylases (HDAC inhibitors such as
vorinostat — approved for cutaneous T-cell lymphoma), histone methyltransferases,
bromodomain readers (e.g., JQ1 and successors as BET inhibitors), and DNA
methyltransferases probe chromatin biology. "Epigenetic drugs" blur the line
between chemical biology and medicine.

### 5.5 Bioorthogonal and click chemistry

Click reactions operate alongside biology without interfering. Applications:
live-cell imaging of glycans and lipids, pulse-chase labeling of newly
synthesized proteins (e.g., noncanonical amino acid incorporation via
orthogonal tRNA/synthetase pairs — "genetic code expansion"), and in vivo
tracing of biomolecules.

### 5.6 Small-molecule imaging and biosensors

- **Fluorescent probes**: environment-sensitive dyes, activity-based
  fluorogenic substrates for proteases/lipases, and organelle-targeted dyes
  (MitoTracker, LysoTracker).
- **Fluorescent proteins**: GFP and derivatives enable genetic tagging;
  biosensors such as GCaMP (calcium), Clomeleon, and FRET-based reporters
  report second messengers in real time.
- **Chemiluminescent and bioluminescent probes**: luciferin analogs,
  firefly luciferase reporters.
- **Photoactivatable probes**: caged compounds release active species upon
  light; optogenetics uses genetically encoded light switches.
- **Raman probes**: alkyne-tagged molecules give sharp Raman bands for
  imaging metabolites and drugs in cells without fluorophores.

### 5.7 Targeted protein degradation and induced proximity

PROTACs (proteolysis-targeting chimeras) are heterobifunctional molecules:
one end binds the protein of interest, the other recruits an E3 ubiquitin
ligase, inducing ubiquitination and proteasomal degradation. Molecular glues
(e.g., lenalidomide) stabilize E3–substrate interactions. Degradation offers
advantages over inhibition: catalytic, substoichiometric, removes scaffolding
functions. Approved PROTACs include ARV-471 (estrogen receptor degrader, in
trials; status evolving — verify).

### 5.8 Screening technologies and assay formats

Chemical biology's discovery engine combines chemistry with biology at scale:

- **High-throughput screening (HTS)**: libraries of 10⁴–10⁶ compounds are
  tested in biochemical or cell-based assays, typically in 384- or 1536-well
  microtiter plates. Assay formats include absorbance, fluorescence
  (fluorescence polarization, FRET, time-resolved FRET), luminescence
  (luciferase, AlphaScreen), and label-free methods (surface plasmon
  resonance imaging, mass spectrometry). Hit rates of 0.01–1% are typical;
  primary hits undergo confirmatory dose–response testing.
- **Fragment-based drug discovery (FBDD)**: low-molecular-weight fragments
  (MW < 300 Da) are screened by NMR, X-ray crystallography, or SPR; hits
  (often mM–µM affinity) are grown/merged into lead compounds. Fragment
  efficiency (ligand efficiency) is high because fragments explore chemical
  space efficiently — the basis of libraries such as the ZINC fragment
  collection and the EU-Open Fragment Library.
- **DNA-encoded libraries (DELs)**: billions of compounds are synthesized on
  DNA tags and screened in pools; the encoding allows deconvolution of
  enriched binders by sequencing. DELs cover chemical space inaccessible to
  conventional screening but require robust assay conditions.
- **Phenotypic screening**: cell- or organism-based screens without a defined
  target; hits are mechanism-deconvoluted afterwards. Historically produced
  many first-in-class drugs (e.g., the antidiabetic metformin's mechanism
  was long debated; artemisinin's discovery combined phenotypic screening
  with natural-product chemistry).
- **Chemogenomics**: screening compound libraries against panels of related
  proteins (kinases, GPCRs, ion channels) to map ligand–target relationships
  across families.

### 5.9 Chemical tools for nucleic acids and RNA biology

- **Small-molecule RNA binders**: RNA-targeting small molecules are harder
  than protein ligands because RNA lacks deep hydrophobic pockets; successes
  include antibiotics (tetracycline binding the ribosome) and ribocil
  inhibitors of riboswitches.
- **Morpholinos and antisense oligonucleotides**: synthetic nucleic-acid
  analogs that hybridize to mRNA to modulate splicing or block translation;
  used in research and therapeutics (e.g., nusinersen for spinal muscular
  atrophy — approved 2016).
- **CRISPR-based chemical screens**: CRISPR knockout/activation screens are
  now routinely combined with small-molecule treatment to identify genes
  mediating drug response or resistance.
- **RNA imaging**: molecular beacons, Spinach/Spinach2 aptamers, and
  fluorogenic RNA tags enable live-cell RNA visualization.

## 5.10 Mechanistic probes and kinetic methods

Chemical biology also dissects mechanism at the chemical level:

- **Kinetic isotope effects (KIEs)**: replacing H with D at a reacting center
  slows bond cleavage; measuring k_H/k_D distinguishes rate-limiting steps
  and reveals tunneling. Combined with site-directed mutagenesis, KIEs
  identify catalytic residues.
- **Stereochemical probes**: chiral substrates and inhibitors reveal the
  three-dimensional requirements of active sites (e.g., the "stereospecificity
  constant" of horse liver alcohol dehydrogenase).
- **Mechanism-based (suicide) inhibitors**: molecules that are activated by
  the target enzyme into reactive species that covalently modify it —
  e.g., the classic penicillin–serine trap; used to label and inhibit
  specific enzyme classes irreversibly.
- **Isotopic labeling and pulse-chase**: ¹³C, ¹⁵N, ²H, and ¹⁸O tracers map
  atom fate through metabolic and biosynthetic pathways (the foundation of
  metabolic flux analysis, see D082).
- **Crosslinking mass spectrometry**: bifunctional reagents freeze transient
  protein–protein and protein–ligand interactions for structural analysis.

### 5.11 Bioorthogonal reaction mechanism detail

The bioorthogonal reactions all share the requirement of proceeding
rapidly and selectively in water at ambient temperature without
interfering with native biochemistry.

**Copper-catalyzed azide–alkyne cycloaddition (CuAAC).** Mechanism:
Cu(I) (typically generated in situ from CuSO₄ by a reducing agent such as
sodium ascorbate, or supplied as a Cu(I)–ligand complex such as
TBTA/THPTA/BTTAA to keep copper bioavailable and less toxic) coordinates
the terminal alkyne, forming a **copper acetylide**. The azide then
coordinates to a second Cu(I) center, and a concerted cycloaddition —
proceeding through a dicopper intermediate — forms the 1,4-disubstituted
1,2,3-triazole ring. The CuAAC is essentially irreversible, bioorthogonal,
and the triazole product is metabolically stable — ideal for tagging
biomolecules. Drawback: Cu(I) is toxic to cells and can oxidize, so
CuAAC is largely confined to fixed cells, lysates, and in vitro work.

**Copper-free SPAAC.** Strained cyclooalkynes (dibenzocyclooctynes DBCO,
difluorocyclooctynes DIFO, cyclooctynes OCT) possess ~15–18 kcal/mol of
ring strain that is released on cycloaddition, letting the azide–alkyne
reaction proceed without any catalyst at rates up to ~10² M⁻¹s⁻¹.
Sulfur/fluorine substitution tunes both reactivity and stability —
DIFO is more reactive but less stable than DBCO. SPAAC enabled live-cell
and in vivo labeling (imaging glycan dynamics, tracing lipid turnover)
that CuAAC cannot.

**Tetrazine ligation.** An inverse-electron-demand Diels–Alder reaction
between an electron-poor 1,2,4,5-tetrazine and a strained/trans-cycloalkene
or norbornene, followed by retro-Diels–Alder extrusion of N₂. Second-order
rate constants reach 10³–10⁶ M⁻¹s⁻¹ — orders of magnitude faster than
CuAAC/SPAAC — making it the reaction of choice for *in vivo* kinetics
imaging, pretargeted radiopharmaceuticals, and rapid labeling of dilute
analytes. The tetrazine is the "click handle" consumed on reaction;
norbornene/TCO partners are genetically encodable.

**Staudinger ligation and phosphine chemistry.** Azides react with
triarylphosphines to form iminophosphoranes that hydrolyze to amines
(classic Staudinger) or, with appropriately positioned ester traps,
undergo intramolecular aza-ylide formation and hydrolysis to give a
traceless amide (traceless Staudinger ligation). Orthogonal to click
chemistry because it uses P(III) rather than azides; phosphines are
bioorthogonal but air-sensitive.

**Photo-click and photochemical ligation.** UV or visible light activates
di-azirines (→ nitrile imines), diazirines (→ carbenes), benzophenones
(→ diradicals/nitrenes), or thiol–ene pairs. Photoaffinity labeling uses
these for covalent target capture; photocaged compounds release active
drugs on illumination, enabling spatiotemporal control.

### 5.12 Worked example — fluorescence polarization (FP) binding assay

FP is a homogeneous (no-wash) binding assay widely used in chemical
biology and screening. Principle: a small fluorescent tracer (e.g., a
fluorescein-labeled ligand, ~0.5–1 kDa) tumbles rapidly in solution and
shows low polarization; when it binds a large protein (>50 kDa), its
rotational correlation time slows and polarization rises. The assay:

1. Fixed concentration of fluorescent tracer + protein + test compound.
2. If the test compound competes the tracer off the protein, the tracer
   tumbles freely → polarization drops → displacement detected.
3. Polarization P = (I_∥ − I_⊥)/(I_∥ + I_⊥) is measured in mP units
   (millipolarization; 1 P = 1000 mP).

Worked calculation: tracer alone gives P = 30 mP; tracer + protein
(fully bound) gives P = 250 mP. A displacement curve gives IC₅₀ for the
competitor; convert to K_i via Cheng–Prusoff. FP's advantages: homogeneous
format (no separation step → high throughput, low volume ~10–30 µL in
384-well), real-time, and the fluorescence-intensity channel can be read
in parallel for quality control (inner-filter and compound fluorescence
interference are the two common artifacts — test compounds that fluoresce
at the tracer wavelength produce false signals).

Time-resolved FRET (TR-FRET) improves on this by using lanthanide donors
(long-lived emission, µs-scale) and acceptors excited only by FRET —
virtually eliminating autofluorescence and compound interference; it is
the dominant homogeneous format in modern screening campaigns. AlphaScreen
(luminescent oxygen-channeling beads) similarly gives amplified,
wash-free signal for protein–protein and protein–DNA interactions.

### 5.13 Chemical tools for membrane proteins, transporters, and ion channels

Membrane proteins — receptors, transporters, ion channels — are the
targets of ~30–50% of marketed drugs but are underrepresented in
chemical-biology toolkits because purified protein is scarce and
assays are hard. Specialized approaches:

- **Thermostabilization assays**: membrane proteins are notoriously
  unstable outside the lipid bilayer; compounds that bind and
  stabilize the folded state raise the apparent T_m (melting
  temperature). A cellular or nanodisc-based thermal-shift assay
  (CETSA variant) can detect ligand binding without purification —
  the basis of "thermal proteome profiling" applied to membrane
  proteomes.
- **Nanodisc reconstitution**: membrane proteins are embedded in
  lipid nanodiscs (small lipid-bilayer patches stabilized by scaffold
  proteins such as MSP1D1) for solution-phase assays — SPR, ITC, NMR,
  and cryo-EM of ligand-bound states become feasible without
  detergents that perturb the protein.
- **Voltage-clamp and automated electrophysiology**: ion-channel
  blockers are assayed by patch clamp or automated platforms
  (QPatch, SyncroPatch, IonWorks) measuring current blockade;
  state-dependent blockers (e.g., local anesthetics binding the open
  inactivated state of Na_v channels) require voltage-protocol
  design, not just concentration–response.
- **Transporter assays**: uptake/efflux measured in cell monolayers
  (MDCK, Caco-2) or membrane vesicles; inhibitors of P-gp, BCRP, and
  OATP are profiled because transporter pharmacology governs both
  efficacy (e.g., statin uptake via OATP1B1) and drug–drug
  interactions (P-gp inhibition raising digoxin levels).
- **GPCR pharmacology**: BRET/FRET biosensors report receptor
  conformation and G-protein coupling in live cells; biased ligands
  (selective for G-protein vs β-arrestin pathways) are discovered by
  comparing cAMP vs β-arrestin-recruitment readouts — functional
  selectivity beyond simple binding affinity.
- **Covalent capture of transient states**: photoaffinity probes or
  covalent warheads trap GPCRs/transporters in specific conformational
  states for structural analysis — the strategy that produced the
  first GPCR–ligand cryo-EM structures with bound small molecules.

The common thread: membrane-protein chemistry requires *context* —
lipid environment, membrane potential, conformational state — that
soluble-protein biochemistry assumes away; chemical biology supplies
the tools (nanodiscs, liposomes, electrophysiology, state-dependent
probes) that restore that context.

## 6. Structure–activity and molecular recognition

- **Ligand efficiency** LE = −RT ln(K_d)/N_heavy_atoms normalizes potency by
  size; values ~0.3–0.5 kcal mol⁻¹ per heavy atom are typical of good leads.
- **Lipophilicity** (logP/logD) governs cell permeability but also promiscuity
  and toxicity; the "ligand efficiency–lipophilicity" trade-off (LLE = pIC50 −
  logP, ligand lipophilicity efficiency) is a key medicinal-chemistry metric.
- **Protein–ligand interactions**: hydrogen bonds, hydrophobic contacts,
  aromatic stacking, salt bridges, and halogen bonds; desolvation penalties
  often dominate binding free energy.
- **Allostery**: binding at sites distal to the active site modulates
  function; allosteric probes reveal regulatory networks.
- **Covalent recognition**: proximity of a nucleophilic residue to the bound
  ligand ("cysteine accessibility" profiling, e.g., isoTOP-ABPP, CysTMT,
  SP3-Rox) maps ligandable cysteines proteome-wide.

## 7. Analytical and experimental methods

- **Mass spectrometry**: the workhorse of chemoproteomics. LC–MS/MS after
  probe enrichment (pull-down with streptavidin/avidin beads, or on-bead
  digestion) identifies covalently modified peptides; search for mass shifts
  corresponding to the probe adduct. TMT/iTRAQ or label-free quantitation
  measures probe engagement across conditions.
- **Cellular thermal shift assay (CETSA)**: ligand binding stabilizes a
  protein against heat denaturation; measurable by Western blot or MS;
  works in live cells (CETSA-MS) for target engagement without modification.
- **Photoaffinity labeling**: UV-activated probes crosslink target;
  identification by MS or Western blot.
- **Surface plasmon resonance (SPR)** and **isothermal titration calorimetry
  (ITC)**: direct measurement of binding affinity and thermodynamics.
- **NMR spectroscopy**: fragment-based screening by ligand-observed NMR;
  STD (saturation transfer difference) identifies binding epitopes.
- **X-ray crystallography and cryo-EM**: co-crystal structures of
  probe–target complexes; cryo-EM increasingly resolves ligand-bound states.
- **Genetic-chemical epistasis**: combining chemical perturbation with
  knockouts/mutations to order pathway components.

## 8. Quantitative applications and case studies

- **Kinase inhibitor selectivity profiling**: kinase inhibitors are routinely
  profiled against panels of kinases (e.g., KINOMEscan, DiscoverX assays) to
  map polypharmacology — clinically relevant both for efficacy (multi-target
  drugs like sorafenib) and for off-target toxicity (e.g., imatinib's off-target
  kinases).
- **ABPP drug profiling**: serine hydrolase probes revealed that the FAAH
  inhibitor BMS-986019 was highly selective, while earlier inhibitors
  (e.g., some carbamate compounds) had broad off-target profiles.
- **Natural-product mechanism elucidation**: bioorthogonal probes of
  complex natural products (e.g., salinosporamide A, a proteasome inhibitor)
  identified targets and mechanism.
- **Chemical probes for undruggable targets**: molecular glues (e.g.,
  lenalidomide → cereblon neosubstrates IKZF1/3, GSPT1 degradation) showed
  that proteins without classic pockets can be drugged by induced proximity.

### 8.1 Case study — covalent warhead chemistry in depth

Covalent inhibitors combine a **recognition element** (provides affinity
and selectivity) with a **warhead** (reactive group that forms a bond with
a nucleophilic residue). The design problem is two-dimensional: the
recognition element positions the warhead within bonding distance of the
nucleophile, and the warhead's intrinsic reactivity must be low enough that
only the pre-bound, correctly oriented complex reacts — the "proximity
effect" that gives selectivity.

Mechanistic detail for the major warhead classes:

- **Acrylamides (Michael acceptors)**: the β-carbon of the α,β-unsaturated
  amide is electrophilic; a cysteine thiolate performs conjugate addition
  (Michael addition) forming a thioether. Reversibility is essentially nil
  under physiological conditions. The warhead's reactivity is tuned by the
  Michael-acceptor electronics: electron-withdrawing substituents increase
  k_inact but decrease selectivity; overly reactive warheads are scavenged
  by glutathione before reaching the target. The acrylamide warhead in
  osimertinib targets Cys797 of EGFR; in ibrutinib it targets Cys481 of
  BTK; in sotorasib/adagrasib it targets the engineered Cys12 of mutant
  KRAS G12C.
- **Epoxides/aziridines**: ring strain makes the carbon electrophilic;
  nucleophilic attack opens the ring. Used in ABPP probes (e.g., FP probes
  for serine hydrolases use fluorophosphonate, see below).
- **Fluorophosphonates (e.g., FP-biotin)**: the P–F bond is activated
  toward nucleophilic attack by the serine hydroxyl of hydrolases;
  mechanism-based labeling of the catalytic Ser. These probes label the
  *entire* serine-hydrolase family — the power of ABPP is that the warhead
  targets a conserved catalytic mechanism, while the recognition element
  and linker determine which family members are enriched.
- **Boronic acids/acids bioisosteres**: form reversible covalent adducts
  with serine or lysine (e.g., bortezomib's boronic acid binds the
  proteasome β5 subunit Thr1 hydroxyl); tunable residence time.
- **Vinyl sulfonamides, chloroacetamides, propiolamides**: alternative
  cysteine-reactive groups with different intrinsic reactivity profiles
  (propiolamides often give faster, less selective labeling).

**The G12C case study**: KRAS was long "undruggable" — picomolar-affinity
GTP binding, no deep pocket. The G12C mutation creates a cysteine at
position 12 near the switch-II pocket. Sotorasib (AMG 510) binds the
GDP-bound inactive state of KRAS-G12C, positioning its acrylamide warhead
to covalently engage Cys12; the covalent bond traps KRAS in an inactive
conformation, blocking effector (RAF/MAPK) signaling. Adagrasib (MRTX849)
uses a related strategy with a different acrylamide geometry. Both are
approved (2021, 2022) and exemplify covalent design against a previously
intractable target — though resistance mutations (e.g., secondary KRAS
mutations, RTK amplification) limit durability (mechanism evolving —
verify current clinical status).

### 8.2 Case study — PROTAC and induced-proximity mechanism

A PROTAC is a heterobifunctional molecule: **ligand–linker–E3-recruiting
ligand**. Mechanism:

1. PROTAC binds the protein of interest (POI) via ligand A and an E3
   ubiquitin ligase (e.g., VHL or cereblon) via ligand B, forming a
   **ternary complex**. This is catalytic, not stoichiometric: one PROTAC
   can induce many degradation cycles.
2. The E3 ligase transfers ubiquitin chains onto lysine residues of the
   POI (requires the POI to present accessible Lys residues in the right
   geometry).
3. The ubiquitinated POI is recognized by the 26S proteasome, which
   unfolds and degrades it; ubiquitin is recycled.
4. PROTAC dissociates and repeats.

Key design constraints: linker length/geometry must allow both proteins to
be bound simultaneously without steric clash; "cooperative binding" can
increase ternary-complex affinity beyond the sum of the two binary
affinities; the POI must be ubiquitinylatable; the PROTAC itself must be
cell-permeable and stable. Degradation (DC50) and potency (Dmax) metrics
differ from occupancy-based inhibition; because degradation is catalytic,
substoichiometric PROTAC concentrations can fully deplete a target —
unlike an inhibitor that must occupy every target molecule.

Molecular glues (e.g., lenalidomide, pomalidomide) are smaller: they bind
cereblon and induce neo-substrate recruitment (IKZF1/3 transcription
factors, GSPT1), achieving degradation without a bifunctional tether —
therapeutically approved in myelodysplastic syndrome and multiple myeloma.

### 8.3 Case study — activity-based probe design and chemoproteomic validation

A well-designed ABPP experiment requires controls that a casual reading
misses:

- **Probe**: recognition element + warhead + handle (biotin/azide/alkyne
  for pull-down; fluorophore for in-gel scanning).
- **In-gel readout**: SDS-PAGE of probe-labeled lysates shows fluorescent
  bands at target masses; competition with excess unlabeled inhibitor
  abolishes the band, proving the signal is specific active-site labeling,
  not artifact.
- **Pull-down + LC-MS/MS**: biotinylated probe captures labeled proteins on
  streptavidin beads; on-bead tryptic digestion and MS identify the
  covalently modified peptides by the probe's mass shift — mapping the
  exact labeled residue.
- **Quantitative comparison**: SILAC or TMT labeling compares probe-treated
  vs vehicle across biological states (e.g., drug-treated vs naive cells,
  disease vs control tissue) to find activities that change.
- **Off-target honesty**: the probe's own selectivity must be established
  with competition and genetic controls (knockout/knockdown of candidate
  targets should abolish labeling); a probe that labels 50 hydrolases is a
  family profiler, not a single-target tool.

Applied example: FP-biotin probes mapped the serine-hydrolase activity of
the endocannabinoid hydrolases FAAH and MAGL in brain, revealing that the
FAAH inhibitor BMS-986019 is highly selective whereas earlier carbamate
inhibitors had broad off-target hydrolysis profiles — a chemoproteomic
result directly informing drug safety.

### 8.4 Worked quantitative examples

**IC₅₀ → K_i conversion.** In a competitive assay at [S] = 5 µM with
K_m = 10 µM, an inhibitor gives IC₅₀ = 200 nM. Then K_i = IC₅₀/(1 + [S]/K_m)
= 200/(1 + 0.5) = 133 nM. If the same inhibitor were assayed at [S] = K_m,
its apparent IC₅₀ would be 200 nM — a 1.5× assay-condition artifact that
the Cheng–Prusoff correction removes.

**Occupancy and free-drug principle.** A drug with K_d = 1 nM at 90%
receptor occupancy requires [L] = 9·K_d = 9 nM *free* drug. If plasma
protein binding is 99% (f_u = 0.01), total plasma concentration must be
~900 nM to maintain 9 nM free — illustrating why total-drug measurements
mislead pharmacology.

**Covalent inactivation kinetics.** For a time-dependent inhibitor,
k_obs = k_inact·[I]/(K_I + [I]). At [I] = K_I, k_obs = k_inact/2 — half
the maximal inactivation rate. The second-order efficiency k_inact/K_I
determines how low a concentration is needed for complete labeling in a
given time; selectivity between two cysteine targets is the ratio of their
k_inact/K_I values. An inhibitor with k_inact = 0.05 min⁻¹ and
K_I = 100 nM has k_inact/K_I = 5×10⁵ M⁻¹min⁻¹; a competing target with
k_inact/K_I 100× lower gives ~100-fold selectivity under matched exposure.

**Dose–response (Hill).** A compound gives EC₅₀ = 30 nM with Hill
coefficient n_H = 1. At [drug] = 300 nM (10× EC₅₀, n=1):
Y/Y_max = 300¹/(30¹+300¹) = 300/330 ≈ 0.91 — about 91% maximal effect.
With n_H = 2 the same concentration gives Y/Y_max = 300²/(30²+300²) =
0.99 — positive cooperativity steepens the curve, common for multi-site
binding or signal amplification.

**Ligand efficiency check.** A fragment with K_d = 200 µM has
ΔG_binding = RT ln(K_d/C°) ≈ RT ln(2×10⁻⁴) ≈ −21 kJ/mol ≈ −5.0 kcal/mol
(at 298 K). With 15 heavy atoms, LE ≈ 5.0/15 ≈ 0.33 kcal mol⁻¹ per heavy
atom — near the typical fragment range. Growing the fragment to
K_d = 10 nM (ΔG ≈ −45.7 kJ/mol ≈ −10.9 kcal/mol) with 25 heavy atoms gives
LE ≈ 10.9/25 ≈ 0.44 kcal/mol/HA — a well-optimized lead.

### 8.5 Worked example — from screening hit to validated chemical probe

A typical chemoproteomic hit-to-probe workflow, with the quantitative
decisions at each gate:

1. **Primary screen**: 50,000-compound library in a biochemical assay
   (e.g., a fluorescence-polarization binding assay for a kinase).
   Hit rate ~0.1% → ~50 primary hits at >50% inhibition at 10 µM.
2. **Confirmatory dose–response**: 12-point curves in triplicate; hits
   with IC₅₀ < 1 µM and Hill slope 0.8–1.2 retained → ~8 compounds.
3. **Counter-screen for promiscuity**: test against a panel of related
   kinases; a compound active against >10 kinases at similar potency is a
   PAINS/aggregator suspect (test with detergent, reducing agent, and
   time-dependence assays).
4. **Cellular target engagement**: CETSA or cellular thermal shift shows
   whether the compound engages the target in cells at achievable
   concentrations; a biochemical IC₅₀ of 50 nM with no cellular shift
   suggests permeability or efflux problems.
5. **Mechanism**: is the inhibition reversible? Measure IC₅₀ after
   pre-incubation/dilution — a left-shift indicates time-dependent
   (covalent) inhibition; measure kobs at several [I] to extract
   k_inact/K_I.
6. **Probe conversion**: install a handle (biotin/azide) or photoaffinity
   group; confirm the modified probe retains potency; run ABPP pull-down +
   LC-MS/MS to confirm the labeled residue is the intended cysteine.
7. **Cellular phenotype**: genetic rescue — does siRNA knockdown of the
   target phenocopy the compound? Does overexpression rescue? This is the
   chemical-genetic epistasis test that distinguishes on-target mechanism
   from off-target toxicity.

The gate-keeping principle: **potency without engagement is not a probe,
and engagement without a phenotype is not a tool.** A validated probe must
satisfy the rule-of-three criteria in §4 at every stage.

### 8.6 Case study — quantitative binding kinetics by SPR

Surface plasmon resonance measures binding in real time: ligand is
immobilized on a sensor chip, analyte flows over it, and the SPR angle
shift reports mass bound. A typical sensorgram has three phases —
association, steady state, and dissociation — from which two rate
constants are extracted:

- **k_on** (association, M⁻¹s⁻¹): slope of the association phase divided
  by analyte concentration at low occupancy.
- **k_off** (dissociation, s⁻¹): exponential decay of the dissociation
  phase.
- **K_D = k_off/k_on**: the equilibrium dissociation constant.

Worked example: a protein target immobilized on a CM5 chip is exposed to
analyte at 100 nM. Association reaches half-maximal response at ~40 s;
fitting gives k_on = 3×10⁵ M⁻¹s⁻¹. After switching to buffer, the
signal decays with t½ ≈ 92 s, giving k_off = ln2/92 ≈ 7.5×10⁻³ s⁻¹.
Then K_D = 7.5×10⁻³ / 3×10⁵ ≈ 2.5×10⁻⁸ M = 25 nM. Note that K_D ≠ k_on
dependency alone: a slow k_off can compensate for a slow k_on. Two
compounds with identical K_D = 25 nM but different kinetics —
(compound A: k_on 1×10⁶, k_off 2.5×10⁻²) vs (compound B: k_on 3×10⁴,
k_off 7.5×−⁴) — have very different cellular behavior: A reaches
occupancy quickly but loses it fast (relevant for pulse inhibition),
while B equilibrates slowly but stays bound (relevant for sustained
target engagement). Residence time τ = 1/k_off is increasingly used as
a design parameter for covalent and slow-off-rate drugs.

SPR's chemical-biology caveats: (a) avidity artifacts if the ligand is
immobilized at high density (rebinding during dissociation inflates
apparent affinity); (b) mass-transport limitation at high analyte
concentration and slow k_on underestimates k_on — diagnosed by
flow-rate dependence; (c) immobilization can perturb the binding site;
reference subtraction and oriented capture (e.g., anti-His antibody
capturing His-tagged protein) mitigate these.

### 8.7 Case study — ABPP experiment producing a quantitative selectivity claim

Suppose an FP-biotin probe labels serine hydrolases in mouse brain
lysate. In-gel fluorescence shows ~40 labeled bands. The
selectivity question is answered quantitatively by competition: pre-
treating lysate with excess unlabeled parent inhibitor (100× its IC₅₀)
should abolish labeling of the *intended* targets while sparing
probe-artifact bands. LC-MS/MS of the streptavidin pull-down then
gives, for each labeled peptide, an enrichment ratio:

R = (probe signal / DMSO control signal) after TMT or label-free
quantitation. A target with R = 45 and a competition ratio
R(+inhibitor)/R(−inhibitor) = 0.08 is a high-confidence on-target;
a band with R = 3 and competition ratio 0.9 is non-specific labeling
(stickiness, not active-site engagement). Applied to the FAAH/MAGL
example: FP probes revealed that the FAAH inhibitor BMS-986019 reduced
FAAH labeling >90% at doses that left MAGL and other brain serine
hydrolases essentially unlabeled — the chemoproteomic evidence for its
clinical selectivity — while earlier carbamate FAAH inhibitors showed
broad labeling across dozens of hydrolases, predicting off-target
liabilities that later emerged in trials.

The quantitative discipline matters because ABPP without competition
and without MS identification is just a gel pattern; with both, it is a
proteome-scale selectivity map — the same standard applied to drug
candidates' kinome profiling.

### 8.8 Case study — phenotypic screen to mechanism: the artemisinin and iPSC-reprogramming paradigms

Two landmark examples show target-agnostic chemical biology:

**Artemisinin.** Tu Youyou's group screened ~2,000 traditional Chinese
medicine extracts for antimalarial activity in mice (phenotypic screen),
identified qinghaosu (artemisinin) from *Artemisia annua*, and — after
mechanistic work showed the endoperoxide bridge is activated by
intraparasitic heme iron to generate carbon-centered radicals that
alkylate parasite proteins — developed artesunate, now the front-line
treatment for drug-resistant *Plasmodium falciparum*. The chemical-
biology lesson: the screen found the phenotype; mechanism-of-action
work (heme-mediated activation, protein alkylation) came later and
informed resistance monitoring.

**Small-molecule iPSC reprogramming.** Yamanaka's factors (Oct4, Sox2,
Klf4, c-Myc) reprogram somatic cells to pluripotency. Chemical biologists
asked whether small molecules could substitute for viral gene delivery.
Screens identified combinations — e.g., valproic acid (HDAC inhibitor,
chromatin opening), CHIR99021 (GSK3 inhibitor), and others — that enhance
or partially replace reprogramming factors. Mechanistic deconvolution
traced each compound to chromatin-modifying or signaling targets,
demonstrating that epigenetic state, not just transcription-factor
expression, gates cell fate. These chemical tools are now standard in
reprogramming protocols and illustrate the screen→target→mechanism
workflow at its best.

### 8.9 Case study — DNA-encoded library (DEL) screening math

A DEL of 10⁸ compounds is built as a split-and-pool synthesis on a DNA
tag: each compound carries a unique ~20-nucleotide barcode encoding its
synthesis history. Screening: incubate the pooled library with purified
target protein, pull down binders on affinity resin, wash, and sequence
the DNA of bound material by NGS. If 50,000 unique barcodes are
recovered from the pulldown and 30,000 from the input, enrichment for
each compound is E_i = freq_bound,i / freq_input,i; compounds with
E_i above a statistical threshold (typically >10-fold with replicates)
are resynthesized off-DNA and validated biochemically. A hit at E = 50
with a confirmed IC₅₀ of 200 nM becomes a lead; the DEL advantage is
coverage — 10⁸ compounds is far beyond HTS capacity — while its
weakness is that the DNA tag and bead context can create artifacts
(multivalent display, tag-dependent binding), so off-DNA
resynthesis/validation is mandatory. DELs have yielded clinical
candidates (e.g., agents from GSK's and X-Chem's DEL platforms —
clinical status evolving, verify).

### 8.10 Worked example — competitive binding and selectivity window

Two related kinases share a conserved ATP pocket. A compound has
K_i = 5 nM against kinase A and K_i = 500 nM against kinase B — a
100-fold biochemical selectivity window. In cells, the achievable
selectivity is smaller: if the compound's free intracellular
concentration reaches 50 nM (10× K_i,A but only 0.1× K_i,B), kinase A
is 91% inhibited (fractional inhibition = [I]/(K_i+[I]) = 50/55 ≈ 0.91)
while kinase B is only ~9% inhibited (50/550 ≈ 0.09). The *cellular*
selectivity window is therefore set by free concentration relative to
both K_i values and by target expression levels — a kinase expressed
10× higher needs proportionally more inhibitor to reach the same
occupancy. This is why biochemical selectivity ratios (e.g., kinome
scan selectivity scores, often reported as S(10) = number of kinases
inhibited >10-fold less potently than the primary target) must be
combined with cellular target-engagement data (CETSA, nanoBRET) before
claiming selectivity.

### 8.11 Case study — covalent probe engagement kinetics in cells

A reversible binder's occupancy follows θ(t) → θ_eq with a rate set by
k_on·[L] + k_off. A covalent inhibitor behaves differently: binding is
two-step — reversible recognition (fast) then irreversible inactivation
(slow) — described by the Kitz–Wilson equation for time-dependent
inhibition:

ln([E]_active remaining fraction) = −k_inact·[I]·t / (K_I + [I])  (simplified;
exact treatment uses k_obs = k_inact[I]/(K_I+[I]))

Worked example: a probe has k_inact = 0.1 min⁻¹ and K_I = 500 nM. At
[I] = 5 µM (10× K_I): k_obs = 0.1 × 5000/(500+5000) ≈ 0.091 min⁻¹ →
95% inactivation in t = ln(20)/0.091 ≈ 33 min. At [I] = 500 nM = K_I:
k_obs = 0.05 min⁻¹ → 95% inactivation needs ~60 min. This is why
covalent probes are typically applied at concentrations ≥10× K_I for
30–60 min — and why *washout* experiments distinguish covalent from
reversible binding: after removing free compound, a covalent adduct
persists while reversible occupancy decays with k_off. The same math
applies to drug dosing: a covalent drug's pharmacodynamic duration is
set by target resynthesis rate, not plasma half-life — the principle
behind ibrutinib's once-daily dosing despite a ~5 h plasma t½
(unverified exact value) because BTK resynthesis takes days.

### 8.12 Case study — chemically induced dimerization (CID) as a signaling tool

FK506 (tacrolimus) and rapamycin analogs (rapalogs) are the classic CID
molecules: FK506 binds FKBP12, and the complex binds calcineurin —
but rapamycin/rapalogs instead bind FKBP12 *and* FRB (FKBP12-rapamycin
binding domain of mTOR), forming a ternary complex that inhibits mTOR.
Engineered versions exploit this: **FKBP–FRB CID systems** let
researchers induce protein–protein interactions on demand — fusing
FKBP to protein A and FRB to protein B, then adding rapalog induces
the A–B complex within minutes, recruiting signaling complexes or
membrane domains to ectopic sites. Applications: inducible recruitment
of kinases to membranes, optogenetic-like control of transcription
(e.g., recruiting a transcriptional activator to a promoter), and
studying phase separation. The quantitative readout is the induced
interaction's K_d (rapalog–FKBP ~ nM; ternary-complex cooperativity can
be strong) and the induced proximity's local concentration — sometimes
the effective local concentration exceeds 1 mM, driving interactions
that are impossible at bulk concentrations. CID is the conceptual
ancestor of PROTACs: both use small-molecule-induced proximity, but
CID assembles signaling complexes reversibly while PROTACs trigger
irreversible degradation.

### 8.13 Worked example — interpreting an ABPP dose–response and a covalent IC₅₀

An ABPP probe at fixed concentration gives band intensity vs competing
inhibitor concentration. Data (normalized intensity):

| [inhibitor] (nM) | band intensity |
|---|---|
| 0 | 100% |
| 10 | 85% |
| 30 | 55% |
| 100 | 25% |
| 300 | 10% |
| 1000 | 4% |

Fitting a Hill curve gives IC₅₀ ≈ 35 nM for this probe competition.
For a *reversible* inhibitor this IC₅₀ ≈ K_i adjusted by Cheng–Prusoff;
for a *covalent* competitor the IC₅₀ depends on pre-incubation time
because inactivation is time-dependent — at fixed probe concentration,
longer pre-incubation shifts the curve left. The diagnostic test:
repeat at 2× pre-incubation time; if IC₅₀ halves, the inhibitor is
time-dependent (covalent or slow-binding); if IC₅₀ is unchanged,
it is reversible. This is the standard first-pass mechanism
discrimination in chemoproteomics — and why reported covalent-drug
potencies must always specify pre-incubation time and washout.

### 8.14 Worked example — Hill-slope analysis of a dose–response curve

Dose–response data are routinely fit to the four-parameter logistic:

E = E_min + (E_max − E_min) / (1 + (EC₅₀/[L])^h)

where h is the Hill slope and EC₅₀ is the ligand concentration producing
half-maximal effect. The Hill slope is mechanistically informative:
h ≈ 1 ⇒ single binding site, non-cooperative; h > 1 ⇒ positive
cooperativity, multiple binding sites, or signal amplification; h < 1 ⇒
negative cooperativity, heterogeneous receptor population, or partial
agonism.

**Worked calculation.** Suppose a kinase inhibitor gives: at 0.1, 1, 10,
100 nM, fractional inhibition of 0.05, 0.25, 0.75, 0.95. Test whether a
simple hyperbolic (h = 1) model with EC₅₀ = 3 nM fits: predicted
inhibition at [L] = 10 nM = 10/(3+10) = 0.77 (observed 0.75 ✓); at
1 nM = 0.25 (observed 0.25 ✓); at 100 nM = 0.97 (observed 0.95 ✓);
at 0.1 nM = 0.032 (observed 0.05). Residuals are small but systematic at
the low end — suggesting either h slightly > 1 or an E_min offset.
Fitting with h free typically returns h ≈ 1.1–1.3 for ATP-competitive
kinase inhibitors, which mechanistically reads as mild cooperativity or,
more commonly, assay noise plus a shallow low-concentration tail. The
point of the exercise: report EC₅₀ **with** h and its confidence
interval — two datasets with identical EC₅₀ but h = 0.7 vs 1.8 imply very
different target biology.

Two derived quantities matter for probe quality: **pEC₅₀** = −log₁₀(EC₅₀)
in molar units (10 nM → pEC₅₀ 8.0; 100 nM → 7.0) for SAR ranking, and
**selectivity window** = ratio of off-target to on-target IC₅₀ values —
a probe with IC₅₀ = 10 nM at target and 1 µM at the nearest off-target
has a 100-fold window, conventionally considered the minimum for
cellular probe use.

### 8.15 Worked example — fluorescence anisotropy and FRET binding math

**Fluorescence polarization (FP)** signal is proportional to the
rotational correlation time τ_c of the fluorophore: small free ligand
rotates fast (low anisotropy r), large protein-bound ligand rotates slow
(high r). The bound fraction f_b relates to measured anisotropy r_obs by

r_obs = r_free + f_b·(r_bound − r_free)

so f_b = (r_obs − r_free)/(r_bound − r_free). **Worked calculation.** A
fluorescein-labeled peptide tracer (MW ~2 kDa) has r_free = 0.05; bound
to a 60 kDa protein r_bound = 0.25. At a protein concentration where
r_obs = 0.15, f_b = (0.15−0.05)/(0.25−0.05) = 0.5 — half the tracer is
bound. If the tracer concentration is 5 nM and the protein 10 nM with a
1:1 K_d, then [PL] = 2.5 nM, [P_free] = 7.5 nM, K_d = (7.5 × 2.5)/2.5 =
7.5 nM — recovered exactly, validating the linear FP response over the
mid-range. FP works only when the molecular-weight change upon binding is
large (> ~10 kDa difference or ≥3-fold size change); it fails for
small-molecule–small-protein pairs.

**FRET** efficiency E = 1/(1 + (r/R₀)⁶) depends steeply on donor–acceptor
distance r relative to the Förster radius R₀ (typically 5–6 nm for
common dye pairs, e.g., CFP–YFP R₀ ≈ 4.9 nm). The r⁶ dependence gives
FRET its ~2–10 nm dynamic range and its sensitivity to small
conformational changes — a 0.5 nm change in r around R₀ changes E from
~0.5 to ~0.67, a ~30 % signal change that is easily measurable. This is
the physical basis of biosensor design (e.g., Ca²⁺ sensors where Ca²⁺
binding changes linker length and hence E).

### 8.16 Worked example — free-drug correction and target engagement

The **free-drug hypothesis** states only unbound drug engages the target.
In plasma, protein binding (albumin, α₁-acid glycoprotein) sequesters drug;
the unbound fraction f_u = 1/(1 + [P]/K_d,plasma) where [P] is binding
protein concentration. **Worked calculation.** A compound is 99 % bound
in human plasma (f_u = 0.01) and has a biochemical IC₅₀ = 10 nM in
buffer. Its *unbound* IC₅₀ = 10 nM × 0.01 = 0.1 nM-equivalent potency in
terms of free concentration — but in whole blood the *total* concentration
needed to produce the same free concentration is 100-fold higher:
to achieve free IC₅₀ = 0.1 nM you need total [I] = 0.1/0.01 = 10 nM.
Thus plasma protein binding inflates apparent total-drug IC₅₀ by exactly
1/f_u — a frequently misinterpreted source of "assay discrepancy."

In cells, engagement is further modulated by uptake and efflux
transporters, so cellular IC₅₀ (e.g., by NanoBRET or CETSA) often
differs from biochemical IC₅₀ by 10–100× even when the compound is
potent. **CETSA** (cellular thermal shift assay) measures target
stabilization against a thermal denaturation curve: ligand binding raises
the apparent T_melt by ~1–8 °C. A ligand that shifts T_melt by ≥2 °C at
10 µM is considered engaged; dose–response CETSA (CETSA dose–response,
or "2D-CETSA") yields an EC₅₀ for target engagement in cells that can be
compared directly to the cellular phenotypic IC₅₀ — agreement supports
on-target mechanism; disagreement suggests off-target or PK-limited
effect. The quantitative comparison is: if cellular phenotypic IC₅₀ ≪
cellular engagement EC₅₀, the phenotype is likely off-target; if
engagement EC₅₀ ≈ phenotypic IC₅₀ < biochemical free IC₅₀, the compound
is engaging its target but the biochemical assay underestimates potency
(possibly due to assay conditions, ATP competition, or protein-binding
corrections).

### 8.17 Worked example — PROTAC degradation potency: DC₅₀ and Dmax

Degraders are quantified differently from inhibitors. Standard readouts:

- **DC₅₀** (degradation concentration 50 %): concentration giving 50 %
  target-protein reduction (analogous to IC₅₀ but measuring protein
  level, not activity).
- **Dmax** (maximal degradation): the plateau of degradation, often
  < 100 % because degradation and synthesis reach a new steady state —
  residual protein = synthesis rate / (degradation rate + residual
  synthesis). A Dmax of 85 % means 15 % of protein is still being made
  faster than it is degraded at saturating degrader.

**Worked calculation.** Target protein has synthesis rate k_syn =
1 arbitrary unit·h⁻¹ and baseline degradation k_deg = ln(2)/t_½. If
baseline t_½ = 24 h, k_deg = 0.0289 h⁻¹; steady-state [P]₀ = k_syn/k_deg
≈ 34.6 units. A PROTAC accelerates degradation to k_deg′ = 10×k_deg
= 0.289 h⁻¹; new steady state [P]′ = k_syn/k_deg′ = 3.46 units — a
90 % reduction (Dmax = 90 %) achieved only if degradation is fully
saturated. If the PROTAC also partially inhibits the target's activity
or the cell compensates by upregulating synthesis (k_syn → 1.5×), the
achievable Dmax drops to ~85 % — illustrating why Dmax is a systems
property, not just a binding property. The hook-effect: at very high
[PROTAC], ternary complex formation decreases because each PROTAC molecule
must simultaneously bind target and E3 ligase; excess PROTAC saturates
each binding site separately, forming binary complexes that cannot
bridge — producing a bell-shaped dose–response curve for degradation.
This is a diagnostic signature unique to induced-proximity mechanisms
and is routinely used to confirm PROTAC/MG-D mode of action.

### 8.18 Worked example — SPR kinetic selectivity vs equilibrium selectivity

SPR (surface plasmon resonance) reports k_on (M⁻¹s⁻¹), k_off (s⁻¹),
and K_D = k_off/k_on — kinetic parameters that reveal selectivity
mechanisms invisible to equilibrium IC₅₀. Two inhibitors can have
identical K_D but different k_off: a "kinetic selectivity" advantage
for the slower-off binder because target engagement duration is
~1/k_off.

**Worked calculation.** Inhibitor A: k_on = 10⁶ M⁻¹s⁻¹, k_off = 0.01 s⁻¹
→ K_D = 10 nM, residence time τ = 1/k_off = 100 s. Inhibitor B:
k_on = 10⁵ M⁻¹s⁻¹, k_off = 0.001 s⁻¹ → same K_D = 10 nM but τ = 1000 s.
At a cellular target concentration and dosing interval, B occupies the
target ~10× longer per binding event — the basis of "kinetic selectivity"
drug design (e.g., some BTK inhibitors are optimized for slow off-rates).
The dissociation half-life t_½ = ln2/k_off = 69 s for A vs 693 s for B.

For covalent inhibitors, the relevant kinetic parameter is
k_inact/K_I (second-order inactivation rate, M⁻¹s⁻¹), the covalent
analog of k_cat/K_M. A compound with K_I = 1 µM and k_inact = 0.1 s⁻¹
has k_inact/K_I = 10⁵ M⁻¹s⁻¹ — comparable to a diffusion-limited
reversible binder. Selectivity between two cysteine-containing targets
depends on both the reversible recognition step (K_I) and the chemical
step (k_inact), which is why warhead tuning alone cannot guarantee
selectivity: the non-covalent recognition pharmacophore dominates.

### 8.19 Worked example — assay quality: Z′ factor and signal window

High-throughput screens quantify assay quality with the **Z′ factor**:

Z′ = 1 − 3(σ_p + σ_n)/|μ_p − μ_n|

where σ and μ are standard deviations and means of positive (p) and
negative (n) controls. Z′ ≥ 0.5 is the conventional HTS threshold;
Z′ = 1 is ideal. **Worked calculation.** Positive control mean
50,000 RFU (σ = 2,000); negative control mean 5,000 RFU
(σ = 1,000): Z′ = 1 − 3(2000+1000)/|50000−5000| = 1 − 9000/45000
= 0.80 — excellent. If σ doubles to 4,000/2,000: Z′ = 1 − 18000/45000
= 0.60 — still acceptable but approaching the limit. This is why
assay developers optimize signal window (μ_p − μ_n) and minimize
variance — the two levers of Z′.

### 8.20 Worked example — ITC binding thermodynamics

Isothermal titration calorimetry measures heat released/absorbed on
each injection, yielding K_a (association constant), ΔH, and
TΔS. ΔG = −RT ln K_a = ΔH − TΔS. **Worked calculation.** A ligand
with K_d = 100 nM → K_a = 10⁷ M⁻¹ → ΔG(298 K) = −RT ln K_a =
−(8.314 × 298 × ln 10⁷) = −(2477 × 16.12) ≈ −39.9 kJ·mol⁻¹.
If ITC gives ΔH = −25 kJ·mol⁻¹ (exothermic), then
TΔS = ΔH − ΔG = −25 − (−39.9) = +14.9 kJ·mol⁻¹ → ΔS = +50 J·mol⁻¹K⁻¹
— binding is enthalpy-driven with a favorable entropy term
(hydrophobic effect / desolvation). The thermodynamic signature
informs optimization: increasing ΔH magnitude (more H-bonds) is
generally more robust to temperature than relying on ΔS, and
fragment-to-lead growing that adds enthalpic interactions tends to
improve affinity more predictably than adding lipophilic contacts
(entropy-driven but often non-specific). ITC is the gold-standard
label-free method precisely because it resolves ΔH and ΔS, not just
K_d — two ligands with identical K_d can have very different
thermodynamic origins and thus different optimization paths.

### 8.21 Worked example — target occupancy from free-drug concentration

For a reversible 1:1 inhibitor, fractional target occupancy is:

θ = [I]_free / ([I]_free + K_d,intrinsic)

where [I]_free is the unbound inhibitor concentration at the target
site. **Worked calculation.** A compound has K_d = 5 nM (biochemical,
corrected for assay conditions) and achieves unbound plasma C_avg,ss
= 25 nM. Predicted occupancy θ = 25/(25+5) = 83 %. For ≥90 %
occupancy you need [I]_free ≥ 9×K_d (since θ = 0.9 → [I] = 9K_d).
With K_d = 5 nM, target unbound C_avg ≈ 45 nM for 90 % coverage.

Two corrections matter: (1) plasma protein binding — if f_u = 0.02,
total C_avg needed = 45/0.02 = 2.25 µM; (2) tissue partitioning —
unbound concentration in the target tissue may differ from plasma
unbound by the K_p,uu ratio. For covalent inhibitors occupancy is
better described by the irreversible rate equation:

fraction inactivated = k_inact·[I]/(K_I + [I]) · t  (pseudo-first-order
in the limit of excess [I])

so even brief exposure can inactivate a large fraction if k_inact is
large — which is why covalent occupancy depends on AUC of free drug,
not just C_max. These equations are the quantitative bridge between
"potency" (biochemical numbers) and "efficacy" (cellular/animal
outcomes): a compound with K_d = 1 nM but f_u = 0.001 and poor
tissue penetration may achieve less target coverage than a K_d = 20 nM
compound with f_u = 0.5 and favorable K_p,uu.

### 8.22 Worked example — residence time and dosing-interval design

For reversible inhibitors, the pharmacologically relevant kinetic
quantity is the **residence time** τ = 1/k_off (mean bound duration
per encounter) and its half-life t_½,off = ln2/k_off. **Worked
calculation.** Compound A: k_off = 0.1 s⁻¹ → τ = 10 s,
t_½ = 6.9 s. Compound B: k_off = 0.001 s⁻¹ → τ = 1000 s,
t_½ = 693 s (~11.6 min). Both can have K_d = 10 nM if their k_on
differs correspondingly (k_on,A = 10⁷ M⁻¹s⁻¹; k_on,B = 10⁵ M⁻¹s⁻¹),
but B stays bound ~100× longer — it tolerates lower free
concentrations between doses because each binding event persists.

The dosing-interval implication: target coverage θ(t) between doses
decays as free drug clears, but bound drug dissociates with k_off —
effective pharmacological offset after the last dose is governed by
max(drug elimination t_½, k_off). For a fast-clearing compound
(elimination t_½ = 2 h) with slow off-rate (t_½,off = 12 h), the
pharmacodynamic effect persists ~12 h after plasma levels fall —
the "kinetic selectivity" advantage exploited by drugs like
ibrutinib (covalent) and some slow-off kinase inhibitors. Conversely,
a fast-off compound (k_off = 1 s⁻¹, t_½,off = 0.7 s) loses effect
almost immediately when free concentration drops — its dosing must
maintain trough coverage, driving BID/TID regimens. Residence-time
descriptors (τ, k_off) should accompany K_d/K_i in probe and drug
reports because two molecules with identical equilibrium potency
can differ 100-fold in duration of action.

## 9. Structure–property relationships

Chemical biology's central S-P problem is **probe design**:

- Reagent properties: permeability (often assessed by parallel artificial
  membrane permeability assay, PAMPA, or cell-based assays), stability,
  solubility, and cell toxicity (CC₅₀).
- Selectivity determinants: covalent warhead reactivity (kinact/K_I),
  recognition-element complementarity, and cellular context (target
  expression, competing nucleophiles like glutathione).
- Fluorophore/probe payload effects: adding a handle changes molecular
  properties; control experiments with inactive analogs (e.g., enantiomer
  or warhead-deficient) are mandatory.

## 10. Advanced models and frontier research

- **AI-driven probe and drug design**: machine-learning models trained on
  chemoproteomics data predict off-targets; generative models propose
  PROTACs and covalent inhibitors.
- **Single-cell chemical biology**: spatially resolved metabolomics and
  imaging mass spectrometry of drug distribution in tissues.
- **Covalent chemoproteomics at scale**: global cysteine-reactivity maps
  (proteome-wide ligandability) enable rational covalent drug design.
- **Synthetic lethality via chemistry**: chemical screens in genetically
  defined backgrounds find synthetic-lethal interactions (e.g., PARP
  inhibitors in BRCA-mutant cancers).
- **Molecular glues and induced proximity**: expanding E3 ligases and
  proximity-inducing modalities (degraders of transcription factors,
  degraders targeting RNA-binding proteins via chimeric RNA-targeting
  molecules such as ribonuclease-targeting chimeras, RIBOTACs).
- **Chemically induced dimerization (CID)**: small molecules inducing
  protein–protein interactions (e.g., FK506/rapamycin analogs binding
  FKBP/FRB) to control signaling, gene expression, and epigenetic states.
- **Electrophilic natural products and hormesis**: reactive metabolites
  (e.g., isothiocyanates from cruciferous vegetables) that modify cysteines;
  debated dose–response (hormesis) remains an active research area.

### 10.1 Case study — proteome-wide cysteine ligandability mapping

A recurring question in covalent drug design is: *which proteins are
ligandable?* The cysteine-reactivity chemoproteomics platforms answer
this proteome-wide:

- **isoTOP-ABPP**: cells are treated with a cysteine-reactive
  iodoacetamide-alkyne probe (light or heavy isotope versions), then a
  test compound. Cysteines already occupied by the compound can't be
  labeled by the probe. Comparing heavy/light ratios by LC-MS/MS
  quantifies which cysteines the compound engages — yielding a
  selectivity map of ligandable cysteines across thousands of proteins.
- **CysTMT / SP3-Rox**: mass tags or cleavable tags similarly quantify
  cysteine occupancy after compound treatment, enabling competition
  chemoproteomics at scale.
- **Global reactivity maps**: these platforms revealed that only a
  minority of the ~200,000 human cysteines are hyper-reactive enough
  to be ligandable under physiological conditions; reactive cysteines
  cluster near active sites and protein–protein interfaces — providing
  a rational basis for covalent drug discovery against "undruggable"
  targets (the strategy that produced sotorasib/adagrasib for KRAS-G12C).

Quantitative output: for each detected cysteine peptide, a ligandability
score and a compound-engagement score (fold-change in probe labeling
between DMSO and compound-treated). A compound engaging its intended
cysteine shows a strong dose-dependent loss of probe labeling
(typically >50% at ≥10× cellular K_d); off-target engagement appears
as lower-magnitude, less dose-dependent shifts. The maps also flag
"hyper-reactive" cysteines prone to nonspecific covalent binding —
a liability check before committing chemistry resources to a series.

### 10.2 Frontier method — covalent fragment screening and residue-level SAR

Modern covalent fragment screens combine the throughput of fragments
with the sensitivity of covalent capture: a library of ~1,000 weakly
binding fragments (mM–µM affinity) each bearing a mild electrophile is
incubated with target protein; mass spectrometry detects which
fragments covalently label which residue. Because covalent capture is
irreversible, even transient-binding fragments are trapped — this
overcomes the weak-affinity problem of reversible fragment screens.
Hits are then elaborated: the non-covalent recognition element is grown
to improve affinity while the warhead stays fixed, with k_inact/K_I
as the optimization metric. Residue-level SAR emerges when the same
fragment series is tested against target mutants (e.g., Cys→Ala at the
labeled residue should abolish labeling — the genetic-control
discipline that makes covalent SAR mechanistically credible).

## 11. Safety and ethical considerations

Chemical biology tools are research reagents; misuse concerns include:

- Bioactive natural products (e.g., botulinum toxin mechanisms studied via
  probes) have dual-use potential; all work under institutional biosafety and
  export-control review.
- In vivo probe deployment requires pharmacokinetic evaluation; covalent
  probes can be immunogenic or idiosyncratically toxic.
- No synthesis instructions for toxins or controlled substances are provided;
  consult authoritative sources (CDC select-agent list, DEA scheduling,
  institutional IBC/IACUC).

## 12. Cross-disciplinary connections

Chemical biology draws on and feeds: medicinal chemistry (D033) — probe
selectivity becomes drug selectivity; pharmaceutical chemistry (D034) —
formulation of bioactive molecules; analytical chemistry (D035) — the
measurement technologies; biochemistry (D031) — the target systems;
chemical genetics (D084) — the genetic complement; computational chemistry
(D046) — docking, free-energy perturbation, PROTAC design.

## 13. Major equations and formulas

- Fractional occupancy: θ = [L]/(K_D + [L])
- Cheng–Prusoff: K_i = IC₅₀/(1 + [S]/K_m) (competitive inhibition)
- Hill equation: Y = Y_max·X^n/(EC₅₀^n + X^n)
- Ligand efficiency: LE = −RT ln(K_d)/N_heavy_atoms
- Ligand lipophilicity efficiency: LLE = pIC₅₀ − logP
- Second-order inactivation: k_obs = k_inact·[I]/(K_I + [I])
- Delta of Gibbs binding: ΔG = RT ln(K_d/C°)
- Beer–Lambert (for probe quantitation): A = εbc

## 14. Glossary

- **ABPP**: activity-based protein profiling.
- **Bioorthogonal reaction**: chemical reaction that proceeds in living
  systems without interfering with native biochemistry.
- **Chemical probe**: a small molecule designed to bind a specific protein and
  report on or perturb its function.
- **Click chemistry**: modular, high-yielding reactions (CuAAC, SPAAC,
  tetrazine ligation) used for bioconjugation.
- **Covalent inhibitor**: molecule forming a covalent bond with its target.
- **IsoTOP-ABPP / SP3-Rox / CysTMT**: chemoproteomic methods profiling
  ligandable cysteines.
- **Molecular glue**: small molecule inducing E3 ligase–substrate interaction.
- **PROTAC**: proteolysis-targeting chimera; heterobifunctional degrader.
- **SAR**: structure–activity relationship.
- **Target engagement**: the degree to which a compound binds its intended
  target in cells.
- **Warhead**: reactive group of a covalent inhibitor.

## 15. Bibliography and authoritative sources

- Singh, J., Petter, R.C., Baillie, T.A., Whitty, A., "The modern paradigm
  for covalent drug discovery," *Nature Reviews Drug Discovery* (2011).
- Cravatt, B.F., Sorensen, E.J., "Chemical biology: probing cellular
  chemistry in vivo," *Cell* (2000).
- Sharpless, K.B., "Click chemistry," Nobel Lecture (2002).
- Crews, C.M., "Induced protein degradation: an emerging drug discovery
  paradigm," *Chemistry & Biology* (2007).
- Bantscheff, M., et al., "Quantitative chemical proteomics strategies,"
  *Molecular & Cellular Proteomics* (2012).
- Wymann, M.P., Schneiter, R., "Chemoproteomics and drug discovery,"
  *Chemical Biology & Drug Design* (2008).
- NCI/DTP Developmental Therapeutics Program; PubChem BioAssay database;
  ChEMBL database for bioactivity data.
- IUPAC terminology for click and bioorthogonal chemistry.
