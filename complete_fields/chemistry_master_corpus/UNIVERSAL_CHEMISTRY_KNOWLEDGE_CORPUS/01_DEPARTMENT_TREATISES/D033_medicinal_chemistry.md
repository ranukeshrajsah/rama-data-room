---
title: "D033 — Medicinal Chemistry and Drug Design"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D033_medicinal_chemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D033 — Medicinal Chemistry and Drug Design
- Domain ID: D033
- Department: VII — Biological, Medical and Pharmaceutical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (specialist agent G — v0.4 expansion: logD/
  lipophilicity worked examples, pH-partition tissue distribution,
  CYP-inhibition DDI prediction, EC50/pEC50 therapeutic-index calc)
- Authoring agent: G (specialist agent for D031–D035)
- Status: draft
- Cross-references: D031, D032, D034, D035, D080, D085

## 1. Definition and scope

Medicinal chemistry is the science of designing, synthesizing, and optimizing
small molecules (drugs) that interact with biological targets to produce a
therapeutic effect. It sits at the intersection of organic chemistry,
pharmacology, biochemistry, and clinical science. "Drug design" is the
deliberate, hypothesis-driven process of creating molecules with desired
activity, selectivity, and safety; "medicinal chemistry" encompasses the
whole optimization cycle from hit to clinical candidate.

The discipline distinguishes itself from chemical biology (D032) in intent:
chemical biology makes probes to understand biology; medicinal chemistry makes
drugs to change biology for therapeutic benefit. The two share techniques —
SAR, screening, covalent design — but medicinal chemistry adds the hard
constraints of ADMET (absorption, distribution, metabolism, excretion,
toxicity), manufacturability, and regulatory requirements.

Scope includes: drug discovery and development pipelines; structure–activity
relationships; pharmacophores and bioisosteres; structure-based and ligand-
based design; prodrug and formulation strategies (link to D034); ADMET
optimization; and drug classes across therapeutic areas (antibacterials,
antivirals, anticancer, CNS, cardiovascular, metabolic).

## 2. Historical development

- **Empirical era**: willow bark → salicin → aspirin (1897, Hoffmann);
  morphine isolated (1805, Sertürner); quinine from cinchona bark. Drugs were
  used without molecular understanding.
- **Receptor concept**: Ehrlich's "magic bullet" (1908) and Langley/Clark's
  receptor theory; Ahlquist's α/β adrenergic receptors (1948) opened rational
  design.
- **Quantitative SAR**: Hansch's π/σ/MR multiparameter approach (1960s);
  Topliss operational schemes; Craig plots. Transition from empirical to
  quantitative design.
- **Structure-based drug design (SBDD)**: first enabled by protein
  crystallography — early successes include captopril (ACE inhibitor,
  1970s–80s, from snake venom peptides rationalized by structure), and
  later HIV protease inhibitors designed against the crystal structure
  (e.g., ritonavir, saquinavir, 1990s).
- **Genomics era**: human genome project (2003) identified thousands of
  targets; target validation became the bottleneck rather than target
  discovery.
- **Fragment-based design**: grew from academic screening to industry
  standard in the 2000s (e.g., vemurafenib's origin in fragment growing).
- **Covalent renaissance**: from avoidance to deliberate design —
  ibrutinib (2013), osimertinib (2015), and KRAS-G12C inhibitors
  (sotorasib 2021, adagrasib 2022) validated targeted covalent drugs.
- **Degradation and induced proximity**: PROTACs and molecular glues
  (lenalidomide, 2006 approval for myelodysplastic syndrome) created a new
  modality; first PROTAC clinical candidates entered trials in the 2020s.
- **AI era**: deep-learning models (AlphaFold structures, generative design,
  graph neural networks for property prediction) increasingly inform
  medicinal chemistry decisions.

## 3. Mathematical and quantitative foundations

- **Dose–response and potency**: biological response vs concentration fits a
  sigmoidal curve; EC₅₀ is the concentration giving half-maximal effect,
  IC₅₀ for inhibition. The Cheng–Prusoff correction (K_i = IC₅₀/(1+[S]/K_m)
  for competitive inhibition) converts assay readouts to affinity estimates.
- **pKi and pKd**: negative logarithms of inhibition/dissociation constants;
  each log unit is a 10-fold change in potency.
- **Hill equation**: Y = Y_max·X^n/(EC₅₀^n + X^n), where n (Hill coefficient)
  indicates cooperativity (n = 1 for simple binding; n > 1 for positive
  cooperativity).
- **Thermodynamics**: ΔG° = −RT ln K_a = RT ln K_d relates affinity to
  free energy; ligand efficiency LE = −ΔG°/N_heavy_atoms.
- **Lipinski's rules** (§6) and related filters are empirical but predictive.
- **QSAR**: Hansch equation log(1/C) = aπ + bσ + cMR + ... + constant;
  modern machine-learning models use molecular descriptors and fingerprints.
- **pH–partition and ionization**: Henderson–Hasselbalch determines the
  charged/uncharged ratio at physiological pH, which governs passive
  membrane permeability (see §9).

## 4. Physical and chemical principles of drug–target interaction

A drug must reach its target in vivo at sufficient free concentration and
bind specifically. The key physical-organic concepts:

- **Molecular recognition**: drugs bind protein pockets, enzyme active sites,
  ion channels, transporters, and receptors through the sum of weak
  noncovalent interactions: hydrogen bonds, ionic interactions, hydrophobic
  contacts, van der Waals forces, and occasionally halogen bonds or
  cation–π interactions.
- **Desolvation and entropy**: binding requires displacing ordered water;
  the hydrophobic effect often dominates ΔG. Conformational entropy loss
  upon binding is a major penalty; rigidification strategies recover it.
- **Lipophilicity**: logP/logD measures partitioning between octanol and
  water; moderate lipophilicity is needed for membrane permeability, but high
  logP correlates with promiscuity, metabolic instability, and toxicity.
- **Ionization**: most drugs are acids or bases; at pH 7.4 the charged
  species predominates for strong acids/bases, limiting passive diffusion.
  The uncharged fraction is the membrane-permeable species.
- **Stereochemistry**: many drugs are chiral; enantiomers can have different
  potency, metabolism, and toxicity (e.g., thalidomide disaster, 1960s;
  S-warfarin is more potent than R). Regulatory agencies require
  stereochemical characterization.
- **Covalent vs noncovalent**: most drugs bind reversibly; covalent drugs
  form irreversible (or slowly reversible) bonds, offering prolonged
  pharmacodynamics but raising safety concerns.

## 5. The drug discovery and development pipeline

The journey from target to marketed drug typically takes 10–15 years and
costs billions of dollars (estimates vary; ~$2–3 billion is commonly cited
for fully loaded cost, unverified for current year):

1. **Target identification and validation**: genetic, proteomic, and
   phenotypic evidence that modulating a target will treat disease.
2. **Hit finding**: HTS (10⁵–10⁶ compounds), fragment screening, DELs,
   virtual screening, natural products.
3. **Hit-to-lead**: optimize potency, selectivity, and early ADMET;
   establish SAR.
4. **Lead optimization**: iterative cycles of synthesis, assay, and
   structure-based design; produce a preclinical candidate.
5. **Preclinical development**: in vitro ADMET, animal PK/PD/toxicology,
   formulation, GMP manufacture.
6. **Clinical trials**: Phase I (safety, dose), Phase II (efficacy signal),
   Phase III (confirmatory efficacy vs standard of care); regulatory
   submissions (IND, NDA/BLA).
7. **Approval and post-marketing**: pharmacovigilance, Phase IV studies.

Attrition is severe: most failures occur in clinical trials for lack of
efficacy or unexpected toxicity. The overall probability of success from
first-in-human to approval is commonly cited at ~10% (unverified; varies by
therapeutic area and source).

## 6. Drug-like properties and molecular filters

**Lipinski's Rule of Five** (Lipinski, 1997) — empirical rules for oral
absorption:

- Molecular weight < 500 Da
- LogP < 5
- Hydrogen-bond donors ≤ 5
- Hydrogen-bond acceptors ≤ 10

Violations don't preclude oral activity but flag likely permeability/metabolism
problems. Related rules: Veber's criteria (rotatable bonds ≤ 10, polar
surface area ≤ 140 Å²); Ghose, Egan, and Muegge filters; the rule of
three for fragments (MW < 300, logP ≤ 3, HBD/HBA ≤ 3 each).

**Physicochemical property ranges** for marketed oral drugs (typical,
unverified exact boundaries): MW 200–500 Da; logP 1–4; TPSA < 90 Å² for
CNS penetration; HBD ≤ 1–2 for CNS drugs (to cross the blood–brain barrier).

**Solubility and dissolution**: aqueous solubility must support absorption;
salt forms, prodrugs, and formulation strategies (D034) address poor
solubility. The Biopharmaceutics Classification System (BCS) classifies
drugs by solubility and permeability: I (high solubility, high permeability),
II (low solubility, high permeability), III (high solubility, low
permeability), IV (low solubility, low permeability).

## 7. Structure–activity relationships (SAR) and medicinal chemistry optimization

SAR is the empirical foundation: systematic structural variation and
biological testing reveal which parts of a molecule control potency,
selectivity, and ADMET.

- **Pharmacophore**: the essential 3D arrangement of atoms/interactions
  required for activity. Derived from SAR, alignment of active analogs, or
  structure-based design.
- **Scaffolds and privileged structures**: common core structures (e.g.,
  benzodiazepine, purine, β-lactam) recur across drug classes.
- **Substituent effects**: systematic variation of electronic (Hammett σ),
  steric (Taft Es), and hydrophobic (π) parameters tunes potency and
  selectivity.
- **Isosteres and bioisosteres**: groups with similar physical properties
  that preserve activity while improving ADMET. Examples: carboxylic acid →
  tetrazole, sulfonamide, or acylsulfonamide (improved metabolic stability,
  similar charge); ester → amide; phenyl → pyridine (reduced lipophilicity,
  added H-bond acceptor).
- **Homologation and ring expansion/contraction**: changing linker length
  or ring size tunes geometry and conformational freedom.
- **Salt formation**: converting a basic drug to a hydrochloride/sulfate or
  an acidic drug to a sodium/potassium salt improves solubility and
  stability; most marketed drugs are administered as salts.

## 8. Structure-based and ligand-based drug design

- **Structure-based drug design (SBDD)**: uses X-ray crystallography, cryo-EM,
  or NMR structures of the target to design complementary ligands. Methods:
  docking ( Glide, AutoDock, GOLD), molecular dynamics, free-energy
  perturbation (FEP) calculations, fragment growing/linking guided by
  electron density.
- **Ligand-based design**: when no structure exists, use known actives —
  pharmacophore modeling, QSAR, similarity searching, scaffold hopping.
- **De novo design**: computational generation of novel scaffolds filling
  a binding pocket (e.g., LUDI, SPROUT historically; modern AI generators).
- **Allosteric design**: targeting regulatory sites distal from the active
  site can achieve selectivity unavailable orthosterically (e.g., Gleevec's
  DFG-out binding to inactive kinase conformations).
- **Covalent design**: choose warheads matched to nucleophilic residues
  (Cys, Ser, Lys, Tyr, His) positioned near the binding site; tune
  reactivity so binding is selective and the covalent step is essentially
  irreversible but specific (kinact/K_I optimization).

### 8.1 Drug-design case studies

**Captopril — the first rationally designed ACE inhibitor.** The design
logic: snake-venom peptides (e.g., teprotide, BPP-9a from *Bothrops*
jararaca) inhibit angiotensin-converting enzyme; crystallographic and
biochemical analysis showed the key pharmacophore is a proline carboxylate
mimicking the C-terminus of angiotensin I. Medicinal chemists converted
the peptide into a small molecule: captopril = D-2-methyl-3-mercaptopropanoyl
-L-proline. The thiol (–SH) coordinates the catalytic Zn²⁺ of ACE; the
proline occupies the S1′ pocket; the D-configured α-methyl gives the
correct 3D orientation. Captopril is orally active, ~30× more potent than
teprotide on a molar basis, and established structure-based design as a
viable paradigm. Later ACE inhibitors (enalapril, lisinopril) replaced the
thiol with carboxylate bioisosteres to improve stability and reduce side
effects (thiol → rash, taste disturbance, neutropenia rarely).

**Statins — from fungal metabolite to best-selling drug class.**
Compactin (ML-236B) from *Penicillium citrinum* was the first HMG-CoA
reductase inhibitor but caused animal toxicity; lovastatin (from *Aspergillus
terreus*) and then semi-synthetic/synthetic analogs (pravastatin,
simvastatin, atorvastatin, rosuvastatin) refined the pharmacophore: a
hydroxyl-glutarate (or difluorophenyl-hydroxy-heptenoic acid) head group
that mimics the enzyme's natural substrate HMG-CoA and coordinates the
catalytic lysine/aspartate residues, fused to a hydrophobic ring system
that fills the enzyme's large hydrophobic pocket. Atorvastatin adds a
fluorophenyl and pyrrole to improve potency and pharmacokinetics;
rosuvastatin's sulfonamide improves solubility. SAR lesson: potency gains
came from filling the hydrophobic pocket while preserving the acidic
head-group pharmacophore — and every clinically used statin is administered
as the pharmacologically active (3R,5S)-diol after in vivo lactone
hydrolysis or as the acid form.

**HIV protease inhibitors — structure-based design at speed.** Once the
HIV-1 protease crystal structure was solved (1990), medicinal chemists
designed peptidomimetic inhibitors: the enzyme cleaves peptide bonds, so
the drug mimics the tetrahedral transition state. Ritonavir, saquinavir,
and indinavir all contain hydroxyethylamine or hydroxyethylene
isosteres replacing the scissile peptide bond; the hydroxyl coordinates
the catalytic aspartates. Later drugs (darunavir) added a bis-tetrahydro-
furan group filling the S2 pocket. The 1990s HIV-protease program remains
the canonical example of structure-based design under crisis urgency.

**Imatinib — kinase selectivity via induced fit.** Imatinib binds the
inactive DFG-out conformation of Abl kinase: the aminopyrimidine forms
H-bonds to the hinge region, the tolyl group packs into a hydrophobic
pocket exposed only in the inactive conformation, and the piperazine
solubilizes the molecule. This conformational selectivity explains why
imatinib is relatively selective for Abl despite the conserved ATP pocket
across kinases — a lesson that binding a *specific conformation*, not just
a pocket, can generate selectivity. Resistance (T315I gatekeeper mutation)
drove second-generation inhibitors (nilotinib, dasatinib, bosutinib).

**β-Lactam antibiotics — mechanism-driven SAR.** Penicillins, cephalosporins,
carbapenems, and monobacatams all share a strained four-membered β-lactam
ring fused to a second ring. Mechanism: the β-lactam carbonyl is part of an
amidelactam system that is a poor amide (the N lone pair is delocalized into
the strained ring, and the carbonyl is twisted out of conjugation), making it
highly electrophilic. Penicillin-binding proteins (PBPs) are D-Ala-D-Ala
transpeptidases that cross-link peptidoglycan; the β-lactam acylates the
active-site serine, forming a stable ester adduct that cannot be hydrolyzed
back — irreversible inhibition of cell-wall synthesis. SAR: the acyl side
chain controls spectrum and β-lactamase stability; the fused ring system
controls chemical stability (penicillins acid-labile, cephalosporins more
stable); clavulanic acid is a mechanism-based β-lactamase inhibitor
(suicide substrate) co-formulated with amoxicillin. This is the paradigm of
a mechanistic class where the pharmacophore is defined by the warhead +
the geometry required to present it to the enzyme.

**Omeprazole — prodrug design for acid lability and targeting.** The
proton-pump inhibitors (omeprazole, esomeprazole, lansoprazole,
pantoprazole) are benzimidazole prodrugs: the pyridine N and
benzimidazole ring are acid-labile and would degrade in gastric acid
before reaching the parietal cell. The marketed formulation is an
enteric-coated granule that dissolves only at intestinal pH, then the
drug diffuses into parietal cells where the acidic canaliculus (pH ~1)
activates it: protonation of the benzimidazole triggers ring opening to
a sulfenamide/sulfenic-acid species that forms a **disulfide bond with
Cys813 of the H⁺/K⁺-ATPase α-subunit** — an irreversible covalent
inhibition lasting ~48 h despite the drug's short plasma half-life
(~1 h). This exemplifies a design principle: pharmacodynamic duration
need not track pharmacokinetic half-life when the target engagement is
covalent and the target turnover is slow (the pump's half-life of
resynthesis is days). Esomeprazole is the S-enantiomer of omeprazole —
a rare case where enantiopure formulation improved clinical
consistency because omeprazole interconverts between enantiomers
under acidic conditions, so separating them in vivo is imperfect
(unverified nuance).

**Aspirin — irreversible mechanism and the COX selectivity story.**
Aspirin (acetylsalicylic acid) acetylates Ser530 of cyclooxygenase-1
(COX-1) and COX-2, irreversibly blocking arachidonic-acid access to the
cyclooxygenase active site. Because platelets lack a nucleus and cannot
resynthesize COX-1, a single dose disables platelet thromboxane A₂
production for the platelet's ~7–10 day lifespan — the molecular basis
of aspirin's irreversible antiplatelet effect at low dose (81 mg).
At higher doses the same mechanism inhibits COX-2 (inducible at
inflammation sites), giving analgesia but also the GI toxicity that
arises from losing COX-1's cytoprotective prostaglandins. This led to
the "coxib" class (rofecoxib, celecoxib) designed to be COX-2-selective
— rofecoxib's withdrawal (2004) for cardiovascular risk taught that
COX-2 selectivity is not the same as safety, because COX-2-derived
prostacyclin (PGI₂) is cardioprotective while TXA₂ is prothrombotic.
SAR lesson: enzyme acetylation by an ester is a warhead mechanism
discovered empirically and only later understood structurally.

**Oseltamivir — transition-state mimicry against neuraminidase.**
Influenza neuraminidase cleaves terminal sialic acid residues from
host cell receptors, releasing progeny virions. Oseltamivir's
3-pentylamino group was designed to fill the enzyme's hydrophobic
pocket (from the natural product GS-4104 work), while its carboxylate
mimics the sialic-acid transition state; the amine forms a salt with
the carboxylate for solubility, requiring the phosphate prodrug
(oseltamivir phosphate) for oral delivery. The drug is a competitive,
reversible inhibitor — effective only in the early window of infection
before viral load peaks, illustrating the PK/PD principle that
efficacy depends on dosing timing relative to disease biology, not
just potency.

**Metformin — the drug whose mechanism took 60 years.** Metformin
(biguanide, derived from galegine in *Galega officinalis*) lowers
hepatic glucose output and improves insulin sensitivity. Its molecular
target was debated for decades (complex I inhibition, mitochondrial
glycerophosphate dehydrogenase, lysosomal PEN2–ATM axis). The current
consensus (mechanism still partially debated — flagged): metformin
accumulates in hepatocytes via OCT1 and mildly inhibits mitochondrial
complex I, raising the AMP/ATP ratio → AMPK activation → suppression
of gluconeogenic gene expression (PEPCK, G6Pase) and reduced hepatic
glucose output. The lesson: a drug can be clinically validated for
decades before its mechanism is molecularly resolved — phenotypic
success does not require mechanistic certainty, though mechanism
enables rational combination and safety prediction.

## 9. ADMET: absorption, distribution, metabolism, excretion, toxicity

ADMET optimization is where most drug candidates fail:

- **Absorption**: oral bioavailability depends on dissolution, intestinal
  permeability (transcellular passive diffusion vs paracellular vs
  transporter-mediated), and first-pass metabolism. P-glycoprotein (P-gp)
  efflux and CYP3A4 gut metabolism limit many drugs.
- **Distribution**: volume of distribution, plasma protein binding
  (albumin, α1-acid glycoprotein), tissue penetration, blood–brain barrier
  (requires low MW, low HBD, moderate logP). Plasma protein binding > 99%
  can limit free drug.
- **Metabolism**: primarily hepatic CYP450 enzymes (CYP3A4, CYP2D6,
  CYP2C9, CYP2C19, CYP1A2, CYP2C8, CYP2B6). Phase I reactions (oxidation,
  reduction, hydrolysis) introduce functional groups; Phase II reactions
  (glucuronidation, sulfation, glutathione conjugation, acetylation)
  conjugate for excretion. Metabolites can be active, inactive, or toxic
  (e.g., acetaminophen's NAPQI).
- **Excretion**: renal (glomerular filtration, secretion, reabsorption)
  and biliary/fecal routes. Half-life determines dosing frequency.
- **Toxicity**: off-target pharmacology, reactive metabolites, hERG
  channel inhibition (QT prolongation — a common attrition cause),
  idiosyncratic liver/kidney toxicity, immunogenicity, genotoxicity,
  teratogenicity (e.g., thalidomide).

**Henderson–Hasselbalch and ionization for permeability**:
For a base BH⁺ ⇌ B + H⁺, the fraction uncharged is:

f_uncharged = 1/(1 + 10^(pKa − pH))  [for bases]

and for an acid HA ⇌ A⁻ + H⁺:

f_uncharged = 1/(1 + 10^(pH − pKa))  [for acids]

Only the uncharged species crosses membranes passively; this explains why
strong acids/bases have poor oral absorption and why pKa tuning is a key
design lever.

### 9.1 Worked pharmacokinetic and ionization calculations

**Ionization at physiological pH — propranolol (a base).** Propranolol is
a secondary amine with pKa ≈ 9.4 (of its conjugate acid BH⁺). At pH 7.4:

f_uncharged = 1/(1 + 10^(9.4 − 7.4)) = 1/(1 + 100) ≈ 0.0099 — about 1% of
propranolol is uncharged at pH 7.4. Despite this small fraction,
propranolol crosses membranes well because it is lipophilic (logP ≈ 3.5)
and is a CYP2D6 substrate; the uncharged fraction is what partitions, and
the equilibrium between charged/uncharged is rapidly maintained. This
illustrates that pKa alone doesn't determine permeability — lipophilicity
of the neutral species matters too. Contrast with a strong base like
metformin (pKa ~12.4): f_uncharged ≈ 10⁻⁵ at pH 7.4, and metformin indeed
requires transporter-mediated uptake (OCT1) rather than passive diffusion.

**First-order elimination and half-life.** For a drug with first-order
elimination, C(t) = C₀·e^(−kt) and t½ = ln 2/k. Example: a drug shows
C₀ = 8 mg/L at t = 0 and C = 2 mg/L at t = 12 h. Then k = ln(8/2)/12 =
ln 4/12 = 1.386/12 ≈ 0.116 h⁻¹, so t½ = 0.693/0.116 ≈ 6.0 h. After 4
half-lives (~24 h) only 1/16 of the initial concentration remains — the
rule of thumb that ~94% is eliminated after 4 t½.

**Loading dose and maintenance dose (one-compartment, IV).**
- Loading dose D_L = V_d × C_target / F. For V_d = 50 L, target
  C = 10 mg/L, F = 1 (IV): D_L = 500 mg to reach the target immediately.
- Maintenance dose rate R₀ = CL × C_ss / F. With CL = 5 L/h and target
  C_ss = 10 mg/L: R₀ = 50 mg/h. The dosing interval τ and dose D relate
  through average steady-state concentration C_ss,avg = F·D/(CL·τ), so
  for τ = 6 h: D = C_ss,avg × CL × τ / F = 10 × 5 × 6 = 300 mg every
  6 h.
- Accumulation factor at steady state: 1/(1 − e^(−kτ)). For t½ = 6 h and
  τ = 6 h: e^(−kτ) = e^(−0.693) = 0.5 → accumulation factor = 2 — peak
  concentrations at steady state are ~2× the first-dose peak.

**AUC and bioavailability.** For an oral dose D with F = 0.5 and
CL = 5 L/h: AUC = F·D/CL. For D = 300 mg: AUC = 150/5 = 30 mg·h/L.
Comparing oral vs IV AUC gives F directly:
F = (AUC_oral/dose_oral)/(AUC_iv/dose_iv).

**Therapeutic index.** TI = TD₅₀/ED₅₀ (or LD₅₀/ED₅₀ in animals). A drug
with ED₅₀ = 10 mg and TD₅₀ = 100 mg has TI = 10 — narrow-therapeutic-index
drugs (digoxin, lithium, warfarin, phenytoin) have TI ≈ 2–3 and require
TDM (see D035). The therapeutic window is the plasma concentration range
between minimum effective and minimum toxic concentrations; it must be
wide enough to accommodate PK variability (genetics, food, drug
interactions).

**CYP-mediated drug interaction magnitude.** If a drug is a CYP3A4
substrate and a co-administered inhibitor raises its AUC 5-fold, its
effective dose increases 5-fold — potentially pushing it from therapeutic
to toxic. This is why CYP3A4 inhibitors (azole antifungals, macrolides,
grapefruit juice furanocoumarins) carry extensive interaction warnings;
the mechanism is mechanism-based inactivation or competitive inhibition of
the enzyme, reducing first-pass and systemic clearance.

### 9.2 ADMET case study — the hERG/QT attrition problem

The most instructive ADMET failure mode is cardiotoxicity via the hERG
potassium channel. hERG (Kv11.1, "human ether-à-go-go-related gene")
encodes the channel responsible for the cardiac action-potential
repolarization current IKr. Many structurally diverse drugs —
antihistamines (terfenadine, astemizole), antipsychotics
(thioridazine), antibiotics (erythromycin, moxifloxacin), and many kinase
inhibitors — bind the channel's central cavity and block it. Blockade
delays ventricular repolarization, prolonging the QT interval on the ECG;
in susceptible patients this can trigger torsades de pointes, a fatal
ventricular arrhythmia.

Medicinal-chemistry countermeasures:

- **In vitro screening**: patch-clamp or automated electrophysiology
  (QPatch, IonWorks) measures hERG IC₅₀ early; compounds with IC₅₀ <
  ~10 µM at unbound therapeutic concentrations are typically dropped or
  modified. The margin is computed as hERG IC₅₀ / unbound C_max.
- **Structural mitigation**: hERG binding correlates with lipophilicity
  and basic amine pKa (the channel cavity is hydrophobic with aromatic
  residues); reducing logP, removing the basic nitrogen, or adding a
  polar substituent that disrupts cavity binding often fixes the liability
  while retaining target potency — a classic multi-parameter optimization
  (potency vs logP vs hERG vs metabolic stability).
- **Regulatory gate**: ICH S7A/S7B require hERG data and thorough QT (TQT)
  studies before approval; moxifloxacin remains approved *with* a known QT
  effect because its benefit/risk is favorable — illustrating that hERG
  liability is a risk to be managed, not an absolute bar.

This case exemplifies the central ADMET lesson: **the most potent,
selective compound can still fail because of an off-target interaction
unrelated to the disease biology** — which is why ADMET profiling runs in
parallel with potency optimization from hit-to-lead onward.

### 9.3 PK modeling — beyond one-compartment kinetics

The one-compartment model (§9.1) treats the body as a single well-mixed
volume; most real drugs need richer models.

**Two-compartment model.** After IV bolus, plasma concentration falls
bi-exponentially:

C(t) = A·e^(−αt) + B·e^(−βt)

where α (distribution phase) is fast — drug equilibrates between plasma
and tissues — and β (terminal elimination phase) is slow. Worked
example: a drug shows C(t) = 8·e^(−1.2t) + 2·e^(−0.1t) mg/L. Early
samples (t < 1 h) are dominated by the α term; the terminal t½ =
ln2/0.1 ≈ 6.9 h. If dosing is guided by a single-compartment fit to
late samples, the early distribution phase is missed and peak-related
toxicity is underestimated — a classic bioanalytical error. Two-
compartment models matter for drugs with rapid tissue distribution
(lipophilic CNS drugs) or enterohepatic recycling.

**Multiple-dose accumulation.** For first-order elimination with dosing
interval τ, the accumulation factor at steady state is
R_ac = 1/(1 − e^(−kτ)) = 1/(1 − 2^(−τ/t½)). Worked example: t½ = 8 h,
τ = 12 h → 2^(−1.5) = 0.354 → R_ac = 1/0.646 ≈ 1.55. Peak
concentrations at steady state are ~55% higher than after the first
dose. For t½ = 24 h and τ = 12 h: 2^(−0.5) = 0.707 → R_ac ≈ 3.4 —
steady state requires ~4–5 days of dosing before concentrations
stabilize, which is why TDM samples are drawn only after ≥4–5 half-lives
(see D035). The fraction of steady state reached after n doses is
1 − e^(−nkτ) = 1 − 2^(−nτ/t½).

**Free-drug principle and protein binding.** Only unbound drug is
pharmacologically active and cleared. For a drug 98% bound to albumin
(f_u = 0.02) with total C_ss = 5 mg/L, free concentration = 0.1 mg/L.
If a drug–drug interaction displaces 50% of bound drug (e.g., a highly
bound NSAID competing for albumin sites), free fraction doubles to 0.04
— doubling pharmacodynamic effect *without* changing total
concentration, a classic source of interaction toxicity (e.g., warfarin
displacement by sulfonamides). This is why total-drug TDM can mislead
for highly bound drugs.

**Clearance components.** Total clearance CL = CL_renal + CL_hepatic +
CL_other. Hepatic clearance follows the well-stirred model:
CL_h = Q_h · f_u · CL_int / (Q_h + f_u · CL_int), where Q_h is hepatic
blood flow (~90 L/h, unverified for standard value), f_u the unbound
fraction, and CL_int the intrinsic metabolic clearance. For a low-
extraction drug (f_u·CL_int ≪ Q_h), CL_h ≈ f_u·CL_int — clearance is
capacity-limited and sensitive to enzyme inhibition; for a high-
extraction drug (f_u·CL_int ≫ Q_h), CL_h ≈ Q_h — clearance is flow-
limited and insensitive to inhibition (first-pass extraction ratio
E = CL_h/Q_h). This distinction predicts which drugs are vulnerable to
CYP inhibition (low-extraction) vs which are saturated by blood flow
(high-extraction like propranolol).

**Therapeutic drug monitoring implications.** The PK/PD index —
%fT>MIC (time above MIC for β-lactams), AUC/MIC (fluoroquinolones,
vancomycin), or C_max/MIC (aminoglycosides) — determines which plasma
measurement best predicts efficacy, which in turn determines sampling
time. This is the pharmacometric bridge between the PK models above and
the clinical assays of D035.

## 10. Drug classes and representative examples

Medicinal chemistry spans all therapeutic areas. Representative classes:

- **Antibacterials**: β-lactams (penicillins, cephalosporins — inhibit
  transpeptidases), fluoroquinolones (DNA gyrase/topoisomerase IV),
  macrolides (50S ribosome), sulfonamides (dihydropteroate synthase),
  linezolid (50S), daptomycin (membrane).
- **Antivirals**: nucleoside analogs (acyclovir, AZT), protease inhibitors
  (HIV), neuraminidase inhibitors (oseltamivir), polymerase inhibitors
  (remdesivir), direct-acting antivirals for HCV (sofosbuvir).
- **Anticancer**: alkylating agents, antimetabolites (methotrexate, 5-FU),
  targeted kinase inhibitors (imatinib, gefitinib, osimertinib),
  PARP inhibitors (olaparib), immunomodulators (lenalidomide), antibody–
  drug conjugates.
- **CNS drugs**: SSRIs, benzodiazepines, antipsychotics, anticonvulsants —
  require blood–brain barrier penetration.
- **Cardiovascular**: ACE inhibitors (captopril, lisinopril), ARBs,
  β-blockers, statins (HMG-CoA reductase inhibitors), anticoagulants
  (warfarin, DOACs).
- **Metabolic/diabetes**: metformin (complex mechanism; mitochondrial
  complex I inhibition debated), GLP-1 receptor agonists, SGLT2 inhibitors,
  DPP-4 inhibitors.
- **Anti-inflammatory**: NSAIDs (COX inhibitors), corticosteroids,
  biologics (TNF inhibitors).

### 10.1 SAR worked example — reading a substituent series

A classic medicinal-chemistry exercise is interpreting a homologous
series. Suppose a lead series of benzamide inhibitors of a target
enzyme is tested and yields:

| R group | logP | IC₅₀ (nM) | Note |
|---|---|---|---|
| H | 1.2 | 8000 | unsubstituted |
| 4-CH₃ | 1.7 | 2500 | small hydrophobic gain |
| 4-OCH₃ | 1.6 | 1200 | H-bond acceptor helps |
| 4-CF₃ | 2.5 | 400 | strong electron-withdrawing + lipophilic |
| 4-NO₂ | 1.4 | 9000 | polar but too electron-poor; desolvation penalty |
| 4-NH₂ | 0.9 | 50000 | basic amine — likely ionized, poor passive uptake |

Reading the SAR: potency tracks both lipophilicity (logP) and the
ability to make a polar interaction in the binding pocket. 4-CF₃ is best
because it fills a hydrophobic subpocket while the C–F bonds provide
weak dipolar contacts without desolvation cost; 4-NO₂ is too polar to
desolvate; 4-NH₂ is protonated at pH 7.4 (pKa ~5–6 of the anilinium, so
partially charged) and adds an H-bond donor where the pocket wants an
acceptor. This is the physical-organic logic behind SAR: each substituent
changes electronics (Hammett σ), lipophilicity (π), and sterics (Es/MR)
in predictable directions, and the medicinal chemist trades potency
against ADMET — the best *drug* is rarely the most potent *inhibitor*.

**From potency to drug-likeness.** The 4-CF₃ analog (IC₅₀ = 400 nM,
MW ≈ 300 Da, logP 2.5, HBD 1, HBA 2) passes Ro5 comfortably, has good
membrane permeability, but CF₃ groups are metabolic soft spots (oxidation
to CF₃OH/COOH can occur) — a metabolic-stability assay (human liver
microsomes, t½ of parent depletion) would be run before advancing. If
microsomal t½ < 10 min, the team might replace CF₃ with Cl or OC₆H₄-F
(fluorophenyl) to block metabolism.

### 10.2 Deep dive — oral anticoagulants: warfarin vs DOACs

The anticoagulant class illustrates how mechanism drives PK/PD and
safety design:

- **Warfarin** inhibits vitamin K epoxide reductase (VKORC1),
  depleting reduced vitamin K needed for γ-carboxylation of clotting
  factors II, VII, IX, X. It is a racemate: S-warfarin is ~3–5× more
  potent than R and is metabolized by CYP2C9 (genetic polymorphisms —
  *CYP2C9*2/*3 — cause bleeding risk); both enantiomers inhibit CYP2C9,
  creating self-inhibition. Monitoring is by INR; the narrow
  therapeutic index and extensive food/drug interactions (vitamin K
  intake, amiodarone, metronidazole) make it high-maintenance.
- **Direct oral anticoagulants (DOACs)**: dabigatran (direct thrombin
  inhibitor, a benzamidine prodrug dabigatran etexilate), rivaroxaban/
  apixaban/edoxaban (factor Xa inhibitors). Advantages: fixed dosing,
  no routine monitoring, fewer food interactions. Disadvantages:
rivaroxaban/apixaban are CYP3A4/P-gp substrates with interaction
warnings; dabigatran is P-gp-dependent and renally cleared (dose-
reduce in renal impairment); no widely used reversal agents existed
for years (idarucizumab for dabigatran; andexanet alfa for factor Xa
inhibitors — availability varies). The SAR/design lesson: replacing
an indirect, cofactor-dependent mechanism (warfarin) with direct
enzyme inhibition simplified monitoring but introduced renal/
transporter dependencies and reversal-agent gaps — trade-offs
inherent to mechanism changes.

### 10.3 Deep dive — CNS drugs and blood–brain-barrier rules

CNS penetration is governed by the BBB's tight junctions and efflux
pumps. Empirical rules (all approximate, not absolute):

- MW < ~450–500 Da; logP 1–3 (or logD at pH 7.4 in similar range);
- H-bond donors ≤ 1–2 (the strongest single predictor — each donor
  costs ~1 log unit of permeability); H-bond acceptors ≤ ~4–7;
- TPSA < ~90 Å² (some analyses suggest ≤60–70 Å² for good CNS
  penetration — values vary by dataset, verify);
- Avoid P-gp substrates (many CNS drugs are P-gp substrates requiring
  inhibition strategies or structural modification).

Design consequence: CNS-active drugs are typically small, lipophilic,
weakly polar molecules — which also makes them promiscuous binders
and metabolically labile. Conversely, peripherally restricted drugs
(e.g., many antihistamines designed to avoid sedation) are engineered
*against* BBB penetration by adding H-bond donors or raising TPSA —
"peripheral restriction" as a deliberate design goal for GI,
cardiovascular, or peripherally acting targets.

### 10.4 PBPK modeling — when one-compartment models fail

Physiologically based pharmacokinetic (PBPK) models represent the body
as compartments corresponding to real organs/tissues (liver, kidney,
brain, fat, etc.) connected by blood flows, with tissue:plasma
partition coefficients estimated from physicochemical properties.
PBPK is used when:

- **First-pass metabolism is complex**: oral bioavailability
  F = F_a · F_g · F_h where F_a is fraction absorbed, F_g escapes gut
  metabolism (CYP3A4), F_h escapes hepatic extraction. A drug with
  F_a = 0.9 but F_g = 0.3 and F_h = 0.4 has F = 0.108 — explaining
  why a "well-absorbed" drug can have 10% oral bioavailability.
- **Pediatric/geriatric extrapolation**: organ weights and blood
  flows scale with age; PBPK predicts pediatric doses before trials.
- **Drug–drug interactions**: PBPK models CYP inhibition/induction
  dynamically, predicting time-course of interaction rather than a
  static fold-change.
- **Special populations**: renal/hepatic impairment adjust clearance
  parameters mechanistically rather than empirically.

Worked first-pass example: a drug with hepatic extraction ratio
E_h = 0.6 (CL_h = 0.6·Q_h) and intestinal availability F_g = 0.5 has
oral bioavailability F ≈ F_a · F_g · (1 − E_h) = 1.0 · 0.5 · 0.4 =
0.20. Giving the same dose IV bypasses all first-pass losses →
AUC_iv is 5× AUC_oral, so F = 0.2 confirmed. This is why high-
extraction drugs (propranolol, lidocaine, morphine) show large
oral–IV AUC differences and why formulation strategies targeting
lymphatic absorption or enteric protection can rescue bioavailability.

### 10.5 Drug resistance and combination therapy — the medicinal-chemistry view

Resistance is an evolutionary response to selection pressure, and its
molecular mechanisms fall into classes that medicinal chemists can
anticipate and counter:

- **Target modification**: point mutations in the drug-binding site
  reduce affinity. Examples: HIV reverse transcriptase mutations
  (M184V) confer lamivudine resistance by sterically blocking the
  nucleoside analog; EGFR T790M (gatekeeper) reduces osimertinib/
  earlier-inhibitor binding; KRAS secondary mutations bypass
  sotorasib/adagrasib. SAR countermeasure: design inhibitors that
  bind alternative conformations or exploit the mutant residue
  itself (the G12C strategy — using the mutation as the handle).
- **Target amplification/overexpression**: more target requires more
  drug; MET amplification drives EGFR-inhibitor resistance in
  lung cancer — addressed by combination therapy (EGFR + MET
  inhibition) rather than a single more-potent EGFR inhibitor.
- **Bypass pathway activation**: the cell reroutes signaling around
  the blocked node (e.g., BRAF inhibition in melanoma activates
  RTK/RAS feedback → combined BRAF + MEK inhibition delays resistance).
- **Drug efflux/inactivation**: P-gp/MRP overexpression pumps drug
  out; β-lactamases hydrolyze β-lactams (countered by β-lactamase
  inhibitors like clavulanate, avibactam); metabolic inactivation
  (e.g., thiopurine methyltransferase polymorphisms affect
  azathioprine activation).
- **Sanctuary sites**: the CNS, sanctuaries behind barriers, or
  dormant cell populations evade drugs that don't penetrate or
  require active proliferation (e.g., quiescent tumor cells resist
  cell-cycle-specific agents).

**Combination therapy rationale**: combining drugs with independent
mechanisms reduces the probability of simultaneous resistance
mutations (if resistance to drug A requires probability p_A and to
drug B requires p_B, dual therapy selects for p_A·p_B — multiplicative
suppression) and can be synergistic when mechanisms are complementary
(e.g., β-lactam + β-lactamase inhibitor; nucleoside + non-nucleoside
HIV reverse-transcriptase inhibitors; BRAF + MEK inhibitors). The
medicinal-chemistry challenge is matching PK profiles so both drugs
achieve therapeutic exposure simultaneously — a formulation and PK
problem as much as a pharmacology one.

### 10.6 Worked example — lipophilicity (logP, logD) and its consequences

**logP** (octanol/water partition coefficient) is measured at a fixed
pH where the compound is fully in one ionization state; **logD** is the
pH-dependent distribution coefficient that accounts for ionization.
For a monoprotic base B with pK_a(conjugate acid) = 8.5:

logD(pH 7.4) = logP + log(1/(1 + 10^(pK_a − pH)))
            = logP − log(1 + 10^(8.5−7.4))
            = logP − log(1 + 12.6) = logP − 1.13

So a base with logP = 3.0 has logD₇.₄ ≈ 1.87 — ionization at physiological
pH *lowers* effective lipophilicity by ~1 log unit. For an acid HA with
pK_a = 4.4: logD₇.₄ = logP + log(1/(1 + 10^(pH − pK_a))) = logP −
log(1 + 10³) ≈ logP − 3.0 — acids are essentially fully ionized at
physiological pH and show very low logD regardless of logP. This is why
logD₇.₄, not logP, is the property that correlates with human
permeability, metabolic stability, and tissue distribution.

Rule-of-thumb correlations (established trends, not laws): logD₇.₄
> 3 → high microsomal turnover, hERG liability, low solubility;
logD₇.₄ < −1 → poor passive permeability, rapid renal clearance;
the "sweet spot" for oral CNS drugs is often logD₇.₄ ≈ 1–3 combined
with PSA < 90 Å² and MW < 450 (Lipinski/Veber-derived heuristics).
Measured values are preferred to calculated (cLogP); the fragment-based
methods (e.g., Wildman–Crippen, cLogP in RDKit) can err by ±1 log unit
on charged or H-bond-dense molecules.

### 10.7 Worked example — pH partition and tissue distribution

For a weak base (pK_a 8.5) distributing between plasma (pH 7.4) and an
acidic compartment such as gastric lumen (pH 1.5) or lysosome (pH ~5):

Unionized fraction at pH 7.4: f_u_plasma = 1/(1 + 10^(8.5−7.4))
= 1/(1+12.6) = 0.073
Unionized fraction at pH 5.0: f_u_lys = 1/(1 + 10^(8.5−5.0))
= 1/(1+316) = 0.00316

The unionized species partitions by logP; total concentration ratio
base/lysosome ≈ (f_u_plasma/f_u_lys) × partition ≈ 23 × partition —
bases accumulate ~20–100× in acidic organelles (lysosomotropic
distribution), which is exploited by lysosomotropic drugs (e.g.,
chloroquine) but also causes lysosomal phospholipidosis toxicity for
highly basic amines. The same math explains why weak acids accumulate in
*alkaline* compartments and why urine pH changes alter renal reabsorption
of weak electrolytes (ion trapping): a weak acid (pK_a 3.4, e.g.,
aspirin-like) is 99 % ionized at urine pH 5 and 5, so it is poorly
reabsorbed — alkalinizing urine (pH ~7) increases ionization further and
enhances excretion, a clinical maneuver in salicylate poisoning.

### 10.8 Worked example — CYP inhibition and drug–drug interaction prediction

The standard static model for reversible CYP inhibition risk:

R₁ = 1 + [I]/K_i   (decision criterion: R₁ ≥ 1.02 triggers further study)

where [I] is the relevant inhibitor concentration. For CYP3A4 the FDA
guidance uses two concentrations: hepatic inlet [I]_inlet,max =
(I_max + F_a·k_a·Dose/Q_h) — approximated conservatively as
Dose/250 mL for oral dosing — and intestinal [I]_gut = Dose/250 mL.

**Worked calculation.** A drug dosed at 400 mg with measured K_i = 0.5 µM
against CYP3A4: [I]_gut ≈ 400 mg / 250 mL ≈ 1.6 mM = 1600 µM;
R₁,gut = 1 + 1600/0.5 = 3201 — a massive flag for intestinal CYP3A4
inhibition. Hepatic: if I_max (unbound systemic C_max) = 2 µM,
R₁ = 1 + 2/0.5 = 5 → also above 1.02. Conclusion: expect clinically
relevant CYP3A4 DDI — co-administered CYP3A4 substrates (e.g., midazolam,
a sensitive probe) could show AUC increases of several-fold. The clinical
translation uses the index inhibitor data: midazolam AUC ratio ≈
1 + [I]/K_i,u corrected for intestinal/hepatic components; observed
ratios > 5× are "strong" inhibitors (index classification), 2–5×
"moderate," 1.25–2× "weak" per FDA DDI guidance. Time-dependent
inhibition (mechanism-based inactivation) is assessed separately by
k_obs = k_inact·[I]/(K_I + [I]) and is often the dominant DDI mechanism
for azole antifungals, macrolides, and ritonavir.

### 10.9 Worked example — EC₅₀, pEC₅₀, and therapeutic index from dose–response data

Given a hypothetical enzyme-activity assay: inhibitor concentrations
(0, 0.01, 0.1, 1, 10, 100 µM) give % activity (100, 95, 88, 62, 21, 3).
Fit E = 100/(1 + ([I]/IC₅₀)^h): IC₅₀ ≈ 1.2 µM (interpolating: at 1 µM,
activity 62 % → close to 50 %), h ≈ 1.0–1.2. pIC₅₀ = −log₁₀(1.2×10⁻⁶)
≈ 5.92.

**Therapeutic index (TI)** = TD₅₀/ED₅₀ (or LD₅₀/ED₅₀ in animals);
modern practice uses the **selectivity window** across targets and the
safety-margin ratio between efficacious unbound exposure and the
lowest-observed-adverse-effect exposure. Worked example: drug achieves
50 % target inhibition at free C_avg = 0.1 µM; hERG IC₅₀ = 10 µM →
100-fold margin in biochemical terms; but if brain penetration is high
and hERG liability in cardiomyocytes is the concern, the relevant margin
is unbound myocardial exposure vs hERG IC₅₀ — a distribution problem,
not just a potency problem. This is why medicinal chemists report
pIC₅₀/pK_i values alongside logD₇.₄ and predicted unbound C_max — the
three numbers together bound the therapeutic window.

### 10.10 Worked example — blood–brain barrier permeability calculation

The BBB is a lipid barrier; passive permeability correlates with
unbound lipophilicity and molecular size. A widely used rule (Wager/
CNS-MPO-derived heuristics, established as trends rather than laws):
CNS drugs typically have MW < 450, logD₇.₄ < 3, PSA < 90 Å²,
HBD ≤ 1 (one H-bond donor), HBA < 7–10.

**Worked calculation.** Candidate CNS compound: MW 380, logD₇.₄ = 2.1,
PSA = 78 Å², HBD = 1, HBA = 5, pK_a(base) = 7.8. Fraction unionized in
plasma = 1/(1+10^(7.8−7.4)) = 0.72 — mostly unionized, favorable for
membrane partition. In brain interstitial fluid (pH 7.3): similar
unionization. Estimated K_p,uu (unbound brain-to-plasma ratio) for a
passively permeating compound ≈ 1 if no active transport; observed K_p,uu
≪ 1 suggests efflux (P-gp/BCRP) or low permeability; K_p,uu ≫ 1 suggests
uptake transport or lysosomal trapping. A base with pK_a 8.5+ would
accumulate in acidic lysosomes of brain cells — explaining why many
basic amines show high total brain concentration but low unbound
synaptic concentration (the relevant metric for receptor engagement).

**Worked example — efflux liability.** If a compound is a P-gp
substrate, its effective brain exposure is reduced by the efflux ratio
ER = P_app(B→A)/P_app(A→B) measured in Caco-2 or MDCK-MDR1 assays;
ER > 2 flags efflux. Medicinal chemists reduce efflux by lowering
PSA, reducing HBD count, or introducing efflux-evading substitution
patterns — but every change trades against potency, making CNS SAR a
multi-objective optimization.

### 10.11 Worked example — metabolic soft spots and structure–metabolism relationships

Microsomal stability is measured as intrinsic clearance CL_int or as
% remaining after 30-min incubation with pooled human liver
microsomes (HLM). **Worked calculation.** Compound A: 85 % remaining
in HLM → low turnover; Compound B: 10 % remaining → high turnover.
The relationship to in vivo hepatic clearance uses the well-stirred
model (see D034/D035 for PK): CL_h ≈ Q_h·f_u·CL_int/(Q_h + f_u·CL_int).
With Q_h ≈ 90 L/h/70kg, f_u = 0.05, and CL_int,B ≈ 50 µL/min/mg ×
20 mg microsomal protein/g liver × 1500 g liver ≈ high — Compound B is
a high-clearance drug needing high doses or sustained-release
formulation.

Common soft spots: benzylic/allylic C–H (hydroxylation), N-dealkylation
of tertiary amines (CYP3A4/2D6), aromatic hydroxylation para to
electron-donating groups, O-dealkylation of aryl ethers. Blocking
strategies: fluorine substitution at the soft spot (C–F bond strength
~485 kJ/mol vs C–H ~413, and fluorine is a poor CYP substrate due to
strong C–F bond), deuteration (kinetic isotope effect slows C–D bond
cleavage ~5–10× — the basis of deuterated drugs like deutetrabenazine),
or bioisosteric replacement. The quantitative goal: reduce CL_int by
>5× while maintaining potency — measured as the ratio of HLM
stability to biochemical IC₅₀ in SAR tables.

### 10.12 Worked example — ligand efficiency and lipophilic efficiency in lead optimization

**Ligand efficiency** LE = −ΔG°/N_heavy_atoms = RT·ln(K_a)/N_HA
(kcal·mol⁻¹ per heavy atom); typical hit-to-lead LE > 0.3
kcal/mol/HA, declining as molecules grow. **Lipophilic ligand
efficiency** LLE = pIC₅₀ − logD₇.₄ (or pK_i − logP) — potency
per unit lipophilicity; LLE > 5 is the conventional target because
lipophilicity drives promiscuity, microsomal turnover, and hERG
binding more than potency alone.

**Worked calculation.** Fragment hit: MW 220, 16 heavy atoms,
K_d = 10 µM → ΔG = RT ln K_d... precisely: ΔG° = RT ln(K_d in M)
= 0.592 × ln(10⁻⁵) kcal/mol ≈ 0.592 × (−11.51) ≈ −6.8 kcal/mol →
LE = 6.8/16 = 0.43 — good fragment. Optimized lead: MW 380, 27
heavy atoms, K_d = 10 nM → ΔG = 0.592 × ln(10⁻⁸) ≈ 0.592 × (−18.4)
≈ −10.9 kcal/mol → LE = 10.9/27 = 0.40 — efficiency retained despite
11 extra atoms; excellent optimization. Contrast a lipophilic
analogue: MW 420, logD = 4.2, K_d = 5 nM → pIC₅₀ ≈ 8.3,
LLE = 8.3 − 4.2 = 4.1 — below the 5.0 threshold, flagging
promiscuity/metabolic risk even though potency improved. This is
why SAR tables report pIC₅₀, logD, LE, and LLE together: a compound
can "win" on potency while losing on developability.

### 10.13 Worked example — fragment growing and the efficiency budget

Fragment-based design starts with weak (mM–µM) binders verified by
X-ray/NMR/cryo-EM and grows them toward the binding pocket.
**Worked example.** A 12-heavy-atom fragment binds at K_d = 2 mM
(ΔG ≈ 3.8 kcal/mol, LE ≈ 0.32 — marginal but growable). Medicinal
chemistry adds a morpholine solubilizing group (+8 atoms) reaching
K_d = 40 µM: ΔG = 0.592 × ln(4×10⁻⁵) ≈ 0.592 × (−10.13) ≈ −6.0
kcal/mol; LE = 6.0/20 = 0.30 — efficiency dropped because the added
atoms bought mostly desolvation, not new contacts. Iteration adds a
hydrogen-bonding pyridine in the hinge region reaching K_d = 2 µM
(20 atoms, ΔG ≈ 7.7 kcal/mol, LE = 0.39) — efficiency *recovered*
because the new atoms form specific interactions. The budget rule:
each added heavy atom should contribute ≥ ~0.3 kcal/mol of binding
free energy; atoms that don't pay their way are removed. This
quantitative discipline — tracking LE/LLE per iteration — is what
distinguishes efficient FBDD campaigns from undirected SAR
exploration, and why crystallographic fragment hits with modest
LE but excellent vectors into unexplored pocket regions are valued
over higher-affinity but vectorless hits.

### 10.14 Worked example — PK/PD projection: Emax model and target coverage

The Emax model links concentration to effect:

Effect = E_max · C^h / (EC₅₀^h + C^h)

where C is the *effect-site* (usually unbound plasma surrogate)
concentration. **Worked calculation.** A kinase inhibitor shows in a
cell assay: E_max = 100 % inhibition, EC₅₀ = 50 nM (cellular, free-
drug corrected), h ≈ 1. Human PK projection: dose 400 mg QD,
F = 0.6, CL = 8 L/h, Vd = 200 L → C_avg,ss = F·Dose/(CL·τ) =
0.6×400/(8×24) = 240/192 = 1.25 mg/L = 1250 µg/L ≈ 2.7 µM total;
with f_u = 0.05 → unbound 135 nM. Effect = 100 × 135/(50+135) =
73 % inhibition at average — below the ≥90 % typically desired for
oncology. Options: raise dose (400→600 mg → unbound ~200 nM →
80 %), shorten interval (200 mg BID → higher C_avg), or improve
potency (EC₅₀ 50→20 nM → 87 % at same exposure). This is the
quantitative loop medicinal chemists run: measured cellular EC₅₀ +
predicted human unbound exposure → projected % effect → dose or
chemistry iteration. The same framework underlies the "minimum
effective concentration" and "minimum toxic concentration" boundaries
of the therapeutic window — when projected effect at the toxic
threshold exposure exceeds the desired effect, the molecule is
dead; when margin is wide, it advances.

### 10.15 Worked example — dose adjustment in organ impairment

For drugs cleared predominantly by one organ, dose adjustment
follows the change in clearance: Dose_new = Dose_normal ×
(CL_impaired/CL_normal) for linear PK. **Worked calculation.** A
drug with CL_normal = 10 L/h dosed 200 mg BID. In moderate renal
impairment (CrCl 30 mL/min vs normal ~100), if CL_renal fraction
is 80 % and renal function is reduced ~70 %, total CL falls to
10 × (0.2 + 0.8×0.3) = 4.4 L/h → dose = 200 × 4.4/10 = 88 mg BID
(or extend interval to QD at 176 mg). For hepatic impairment
(Child–Pugh B), well-stirred model: CL_h = Q·f_u·CL_int/(Q+f_u·CL_int);
if CL_int falls 50 % and f_u·CL_int ≪ Q (low-extraction drug),
CL_h halves → dose halves. High-extraction drugs (f_u·CL_int ≈ Q)
are insensitive — CL ≈ Q, unchanged by enzyme loss, which is why
propofol needs no Child–Pugh adjustment while midazolam (low
extraction) does. The calculation must also account for protein-
binding shifts in uremia/hepatic disease (f_u rises → free fraction
doubles → effect doubles at same total concentration) — renal
impairment can *increase* free drug even as total CL falls, making
simple CL-ratio dosing conservative or, for highly bound drugs,
dangerously wrong. This is why FDA labels specify adjustment by
measured CrCl/eGFR category rather than a single formula.

## 11. Prodrugs and specialized strategies

- **Prodrugs**: inactive precursors converted to active drug in vivo to
  improve absorption, reduce toxicity, or target specific tissues. Examples:
  valacyclovir (ester prodrug of acyclovir for oral bioavailability),
  codeine (prodrug of morphine via CYP2D6), oseltamivir phosphate,
  dabigatran etexilate, tenofovir disoproxil fumarate.
- **Soft drugs**: designed to be rapidly metabolized to inactive products,
  reducing systemic exposure (e.g., esmolol, a short-acting β-blocker).
- **Targeted delivery**: antibody–drug conjugates (ADCs), liposomal
  formulations, nanoparticles, and prodrugs cleaved by tumor-specific
  enzymes.
- **Chronotherapy and controlled release**: formulation strategies
  (link to D034) modulate release timing.

### 11.1 Worked example — prodrug design logic

**Valacyclovir (val-GCV).** Acyclovir is a potent antiviral but poorly
absorbed orally (~10–20% bioavailability) because its guanosine-like
structure is too polar. Valacyclovir is the L-valyl ester of acyclovir's
5'-hydroxyl: the amino acid ester is recognized by intestinal peptide
transporters (PEPT1), boosting absorption ~3–5-fold; once inside cells,
esterases hydrolyze the valine to release acyclovir, which is then
phosphorylated by viral thymidine kinase (the selectivity step — only
HSV/VZV-infected cells activate the drug). The design balances three
properties: transporter recognition (requires the α-amino acid motif),
enzymatic lability (ester must hydrolyze), and stability in the gut
lumen (must survive transit to the transporter).

**Tenofovir prodrugs — the bis-phosphonate problem.** Tenofovir itself
has two phosphonate groups — too polar for oral absorption. Tenofovir
disoproxil fumarate (TDF) masks both phosphonates as isopropyl esters
plus a fumarate counterion; after absorption, esterases remove the
prodrug groups to expose tenofovir, which is then phosphorylated to the
active diphosphate by cellular kinases. TAF (tenofovir alafenamide)
improved on TDF by masking only the *first* phosphate as an alanine
phenylamide: TAF is taken up into cells by lymphocytes/macrophages and
cleaved intracellularly, so active drug concentrates in HIV/HBV-infected
cells while plasma tenofovir levels stay low — dramatically reducing the
kidney/bone toxicity of TDF. The SAR lesson: prodrug design is not just
"mask polarity" but *where and when* the mask comes off determines
tissue selectivity and toxicity.

**Codeine → morphine.** Codeine is a 3-methyl ether of morphine,
converted to morphine by CYP2D6 O-demethylation. It is an example of an
accidental prodrug: codeine itself is a weak opioid, but ~5–10% of
patients are CYP2D6 ultrarapid metabolizers who convert it rapidly and
experience morphine-level respiratory depression, while poor
metabolizers get almost no analgesia — pharmacogenomic variability that
motivated codeine's restriction in children. The same CYP2D6 dependence
explains drug–drug interactions (paroxetine/fluoxetine inhibit 2D6 and
reduce codeine efficacy).

## 12. Experimental and analytical methods

- **In vitro assays**: biochemical (enzyme activity, receptor binding),
  cell-based (viability, reporter gene, imaging), and tissue assays.
- **In vivo models**: rodent PK/PD, disease models (xenografts, transgenic
  mice), microdosing studies.
- **Analytical chemistry**: LC-MS/MS for drug quantitation and metabolite
  ID, NMR for structure confirmation, HPLC for purity.
- **Computational**: molecular docking, molecular dynamics, FEP,
  ADMET prediction (QSAR models for CYP inhibition, hERG, solubility),
  generative AI for de novo design.
- **Biomarkers**: pharmacodynamic markers guide dose selection in trials.

## 13. Safety, regulatory, and ethical considerations

- Drug development is heavily regulated (FDA, EMA, ICH guidelines); GLP/GMP
  compliance is mandatory.
- Clinical trial ethics: informed consent, equipoise, vulnerable populations.
- Post-marketing surveillance detects rare adverse events (e.g.,
  rofecoxib withdrawal for cardiovascular risk).
- Drug pricing and access are major policy issues; generics and biosimilars
  expand access.
- No synthesis instructions for controlled substances, poisons, or
  weapons are provided; all work must comply with institutional and legal
  requirements.

## 14. Applications across therapeutic areas

Medicinal chemistry underpins virtually all modern pharmacotherapy: from
small-molecule antibiotics and antivirals to targeted cancer therapies,
CNS drugs, cardiovascular agents, and metabolic disease treatments. The
field continues to expand into areas traditionally considered "undruggable":
transcription factors, intrinsically disordered proteins, protein–protein
interactions, and RNA targets — enabled by covalent drugs, degraders,
allosteric modulators, and new modalities.

## 15. Frontier research

- **AI-driven drug discovery**: generative models (e.g., diffusion models,
  transformer-based SMILES generators), AlphaFold-enabled SBDD,
  protein–ligand co-folding (e.g., Boltz-1, Chai-1).
- **Targeted protein degradation**: PROTACs, molecular glues, and related
  modalities (molecular glues for transcription factors; degraders of
  scaffolding proteins that lack enzymatic pockets).
- **Covalent drugs beyond cysteine**: lysine, tyrosine, histidine, serine
  targeting via new chemistries (e.g., N-sulfamation, photoredox-activated
  warheads).
- **Allosteric and cryptic pockets**: discovering hidden binding sites
  revealed by molecular dynamics or cryptic-pocket algorithms.
- **RNA-targeting small molecules**: ribocil-class inhibitors, RNA-targeted
  degraders.
- **Antibody–drug conjugates and bispecifics**: expanding the druggable
  universe beyond small molecules.
- **Polypharmacology by design**: rationally designed multi-target drugs
  (e.g., kinase inhibitors with beneficial polypharmacology).

## 16. Cross-disciplinary connections

Medicinal chemistry integrates: biochemistry (D031) — target biology;
chemical biology (D032) — probe and screening technology; pharmaceutical
chemistry (D034) — formulation and manufacturing; bioanalytical/clinical
chemistry (D035) — PK/PD measurement; pharmacology — dose–response and
mechanisms of action; toxicology — safety assessment; regulatory science —
approval pathways.

## 17. Major equations and formulas

- ΔG° = −RT ln K_a = RT ln K_d
- Hill equation: Y = Y_max·X^n/(EC₅₀^n + X^n)
- Cheng–Prusoff: K_i = IC₅₀/(1 + [S]/K_m)
- Lipinski's Rule of Five: MW < 500; logP < 5; HBD ≤ 5; HBA ≤ 10
- Ligand efficiency: LE = −RT ln(K_d)/N_heavy_atoms
- Ligand lipophilicity efficiency: LLE = pIC₅₀ − logP
- Fraction uncharged (base): f_u = 1/(1 + 10^(pKa − pH))
- Fraction uncharged (acid): f_u = 1/(1 + 10^(pH − pKa))
- BCS classification (solubility × permeability)
- First-order elimination: C(t) = C₀·e^(−kt); t½ = ln2/k

### 17.1 Worked QSAR example — Hansch multiparameter equation

The classical Hansch QSAR relates biological activity to physicochemical
descriptors:

log(1/C) = a·π + b·σ + c·MR + ... + ρ₀

where C is the molar concentration producing a standard biological
effect, π is the hydrophobic substituent constant, σ the electronic
(Hammett) constant, MR molar refractivity (steric bulk), and ρ₀ the
intercept (intrinsic activity of the parent). A fitted equation for a
hypothetical series might read:

log(1/C) = 0.8·π − 1.2·σ + 0.05·MR + 4.0   (R² = 0.85, n = 20)

Interpretation: activity increases with lipophilicity (positive π
coefficient — the pocket rewards hydrophobic contacts), *decreases* with
electron-withdrawing substituents (negative σ coefficient — electron-rich
groups are favored, consistent with a donor H-bond or π-interaction),
and is weakly increased by steric bulk (small MR coefficient — a pocket
with room to accommodate larger groups). The residual standard error of
~0.4 log units means predictions are reliable only to within ~2.5-fold —
QSAR interpolates within a series; it does not extrapolate reliably to
new scaffolds. Modern ML QSAR replaces hand-picked descriptors with
fingerprints/graph features but inherits the same limitation: training
data defines the chemical space where predictions are valid.

### 17.2 The target product profile — defining "drug-like" before chemistry

Before a program starts, teams write a **Target Product Profile (TPP)**:
a document specifying the desired clinical profile — indication,
route, dosing regimen, efficacy bar, safety margins, and the patient
population. The TPP converts vague goals into quantitative
constraints that guide every downstream decision:

- **Route and regimen**: oral once-daily requires high oral
  bioavailability, long half-life (t½ ≳ 12–24 h to keep fluctuation
  low), and low food effect; an IV biologic has entirely different
  constraints (stability, aggregation, immunogenicity).
- **Potency bar**: the required K_i/IC₅₀ is set by the target's
  biology — a target requiring >95% occupancy 24 h/day needs
  K_d ≪ unbound C_ss; the TPP translates "effective dose" into a
  PK/PD target.
- **Safety margins**: hERG margin (IC₅₀/C_max,u), CYP inhibition
  margins, genotoxicity alerts (structural alerts per ICH M7), and
  therapeutic index define the acceptable risk envelope.
- **Developability filters**: solubility ≥ dose/dissolution volume,
  chemical/metabolic stability (human liver microsome t½ > ~30 min),
  polymorph/ salt-form landscape, manufacturability (no genotoxic
  impurities, scalable synthesis).

The TPP is why medicinal chemistry is not "make the most potent
molecule": a compound that is 10× more potent but has hERG liability,
poor solubility, or a CYP3A4 interaction is a *worse* drug candidate
than a less potent but cleaner molecule. The TPP disciplines SAR to
optimize the *profile*, not a single parameter.

## 18. Glossary

- **ADMET**: absorption, distribution, metabolism, excretion, toxicity.
- **Bioavailability (F)**: fraction of administered dose reaching systemic
  circulation.
- **Bioisostere**: different atoms/groups with similar properties that
  preserve biological activity.
- **Hit / lead / candidate**: stages of drug optimization.
- **IC₅₀**: concentration inhibiting 50% of activity.
- **K_i**: inhibition constant; true affinity measure for inhibitors.
- **Ligand efficiency**: binding free energy per heavy atom.
- **pKa**: acid dissociation constant; determines ionization at pH 7.4.
- **Pharmacophore**: minimal 3D arrangement of features required for
  activity.
- **Prodrug**: inactive precursor metabolized to active drug.
- **SAR**: structure–activity relationship.
- **Scaffold**: core molecular framework bearing substituents.

## 19. Bibliography and authoritative sources

- Patrick, G.L., *An Introduction to Medicinal Chemistry*, 6th ed., Oxford
  University Press (2017).
- Silverman, R.B., *The Organic Chemistry of Drug Design and Drug Action*,
  3rd ed., Elsevier (2004).
- Wermuth, C.G., *The Practice of Medicinal Chemistry*, 2nd ed., Academic
  Press (2008).
- Lipinski, C.A., et al., "Experimental and computational approaches to
  estimate solubility and permeability in drug discovery and development
  settings," *Advanced Drug Delivery Reviews* (1997) — origin of Ro5.
- Hughes, J.P., et al., "Physiochemical drug properties associated with
  in vivo toxicological outcomes," *Bioorganic & Medicinal Chemistry
  Letters* (2008).
- Kola, I., Landis, J., "Can the pharmaceutical industry reduce attrition
  rates?" *Nature Reviews Drug Discovery* (2004).
- DiMasi, J.A., et al., "Innovation in the pharmaceutical industry,"
  *Journal of Health Economics* (2016).
- FDA guidance documents; ICH guidelines M3, S7, E9.
- PubChem, ChEMBL, DrugBank, Therapeutic Target Database (TTD).
