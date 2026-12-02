---
title: "D084 — Chemical Genetics and Proteomics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D084_chemical_genetics_proteomics.md
document_type: document
last_reviewed: 2026-11-24
---
# D084 — Chemical Genetics and Proteomics
- Domain ID: D084
- Department: XVII — Specialized Biological and Medical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: Q
- Updated: 2026-11-24 (v0.4 expansion: added §14a quantitative worked examples and case studies — TMT reporter-ion quantitation, isoTOP-ABPP light/heavy reactivity ratios, CETSA ΔTm→engagement, SPAAC labeling kinetics, native-MS ligand stoichiometry)
- Status: draft
- Cross-references: D026 (Chemical Kinetics), D027 (Reaction Mechanisms), D032 (Chemical Biology), D033 (Medicinal Chemistry), D034 (Pharmaceutical Chemistry), D035 (Bioanalytical/Chemical Biology), D036 (Industrial Chemistry), D046 (Computational Chemistry), D047 (Cheminformatics), D081 (Enzymology), D082 (Metabolomics), D083 (Structural Biology), D086 (Mass Spectrometry), D087 (NMR), D098 (Molecular Machines/Dynamic Chemistry)

## 1. Definition and Scope

Chemical genetics is the use of small molecules — typically drug-like compounds, probes, or inhibitors — to perturb and thereby infer the function of genes, proteins, and pathways, in the manner of classical genetics but applied to the proteome rather than the genome. It encompasses three overlapping activities:

1. **Chemical probe development** — rationally designed molecules that covalently or reversibly engage specific proteins (or classes of proteins), serving as tools for target validation, pathway mapping, and drug discovery.
2. **Chemical proteomics / chemoproteomics** — the systematic identification of a compound's protein targets and off-targets by mass spectrometry, and the global profiling of protein reactivity (the "reactome").
3. **Phenotypic chemical genetics** — screening compound libraries for phenotypes, then identifying the molecular targets (forward genetics by chemistry).

This treatise covers: covalent inhibitor chemistry (mechanism-based inhibitors, irreversible warheads, reversible covalent inhibitors, targeted covalent inhibitors); activity-based protein profiling (ABPP) and quantitative chemoproteomics (isoTOP-ABPP, DIA); click-chemistry-enabled probes (CuAAC, SPAAC, tetrazine ligation) and affinity probes; ligandability and cysteine reactivity; target-engagement assays (CETSA, cellular thermal shift, dose-response shift); proteomics platforms (LC-MS/MS, TMT/iTRAQ, DIA/SWATH, SILAC, label-free); data-analysis concepts (FDR, q-values, missing-value handling); degraders (PROTACs, molecular glues); and the chemical–genetic tools that connect small molecules to biology. It does not cover drug development per se (D033/D034) or metabolomics (D082) in detail, though it intersects both.

## 2. Historical Development

- **19th century — empirical pharmacology.** Ehrlich's "magic bullet" concept; Salvarsan (arsphenamine) as first synthetic chemotherapeutic; early enzyme inhibitors (physostigmine, organophosphates) used without knowing targets.
- **1940s–60s — mechanism elucidation.** Penicillin as mechanism-based inhibitor (Tooke; later shown to acylate PBPs); aspirin's mechanism (Vane, 1971 — irreversible COX acetylation); organophosphate toxicology revealing acetylcholinesterase mechanism (Maya/May 1950s).
- **1970s–80s — targeted inhibitor chemistry.** Captopril (first rationally designed ACE inhibitor, 1975/1981 approval); methotrexate as DHFR inhibitor; the concept of mechanism-based (suicide) inhibitors.
- **1990s — chemical proteomics emerges.** Cravatt's development of activity-based probes (FP-biotin for serine hydrolases, 1999–2001); tandem mass spectrometry (LC-MS/MS) matures; isotope-coded affinity tags (ICAT, 1999); SILAC (Ong et al., 2002).
- **2000s — click chemistry.** Sharpless's CuAAC "click" (2001–2002); Bertozzi's bioorthogonal chemistry (Staudinger ligation, copper-free click for live cells, 2004–2007); azide/alkyne bioorthogonality enabling metabolic labeling.
- **2010s — quantitative chemoproteomics.** Cravatt's isoTOP-ABPP (2010) enabling cysteine-reactivity profiling of hundreds of compounds in cells; Weerapana and others mapping the "cysteinome"; DIA acquisition strategies (SWATH-MS, 2012); TMT 11-plex and beyond.
- **2010s–present — covalent drugs mainstream.** Ibrutinib (2013), osimertinib (2015), sotorasib (2021) — covalent oncology drugs transforming the field; targeted protein degradation (PROTACs, molecular glues like lenalidomide); AlphaFold accelerating target identification.
- **2020s — AI-driven chemical biology.** ML for covalent ligand design, reactivity prediction, protein–ligand affinity; automated chemoproteomics pipelines; single-cell proteomics.

## 3. Mathematical and Physical Foundations

### 3.1 Covalent inhibition kinetics

Irreversible inhibitors follow two-step kinetics:

    E + I ⇌ EI →(kinact) E–I(covalent)

with observed rate constant

    kobs = kinact[I] / (KI + [I])

At [I] << KI, kobs ≈ (kinact/KI)[I] — the second-order rate constant of inactivation (M⁻¹ s⁻¹) measures selectivity. kinact is the maximal inactivation rate (s⁻¹), KI the concentration for half-maximal inactivation.

For mechanism-based (suicide) inhibitors, kinact/KI can exceed 10⁵–10⁶ M⁻¹ s⁻¹ for excellent inhibitors (e.g., penicillin vs PBPs). Partition ratio = kcat/kinact for mechanism-based inhibitors determines whether inhibition or turnover dominates.

Reversible covalent inhibitors (e.g., boronate proteasome inhibitors) have an effective Kd governed by both association and covalent bond formation/hydrolysis:

    Kd_eff ≈ Kd_noncovalent × (koff_covalent / kon_covalent)   (simplified)

Residence time τ = 1/koff can extend to hours–days even for reversible covalent bonds.

### 3.2 Binding thermodynamics (from D083)

All binding — covalent or noncovalent — follows ΔG° = RT ln Kd; covalent Kd values can be extremely low (Kd < 10⁻¹² M effectively irreversible on biological timescales). Covalent bond energies (200–400 kJ/mol) dwarf noncovalent interactions (~1–50 kJ/mol), explaining the potency and selectivity achievable.

### 3.3 Click chemistry kinetics

Copper-catalyzed azide–alkyne cycloaddition (CuAAC):

    R–N3 + HC≡C–R′ →(CuI) 1,4-disubstituted 1,2,3-triazole

Forms exclusively the 1,4-regioisomer; Cu(I) stabilizes the azide and acetylide; kinetics fast (minutes–hours at μM–mM concentrations); requires Cu(I) (generated in situ from CuSO4 + reductant like sodium ascorbate or TCEP).

Strain-promoted azide–alkyne cycloaddition (SPAAC): uses cyclooctynes (DIFO, DBCO, BCN) that react without copper — compatible with live cells. Tetrazine ligation (inverse-electron-demand Diels–Alder): tetrazine + strained alkene → pyridazine; extremely fast (k ~ 10³–10⁶ M⁻¹ s⁻¹) but tetrazines are unstable; used for pretargeted imaging and rapid labeling.

Staudinger ligation: azide + phosphine → iminophosphorane → amide; traceless version yields native amide bond; slower than CuAAC but bioorthogonal without copper.

### 3.4 Mass spectrometry quantitation

Label-free quantification uses extracted ion chromatograms (XIC) peak areas; isotope-labeled quantification uses reporter ions:

- **TMT/iTRAQ**: isobaric tags with reporter ions at m/z 126–131 (TMT6), 127–135 (TMT10/11/16/18); quantitation by reporter-ion intensity ratios; multiplexing up to 18 samples per run.
- **SILAC**: metabolic incorporation of ¹³C/¹⁵C/²H-labeled amino acids; light/medium/heavy channels; requires comparing peak pairs in MS1.
- **DIA/SWATH**: systematic fragmentation of all precursors in defined m/z windows; library-free or library-based extraction; superior reproducibility for large cohorts.

Fold-change and statistical significance require proper normalization (median centering, variance stabilization) and FDR correction (Benjamini–Hochberg).

## 3a. Worked Covalent-Inhibition Kinetics

The following examples work the kinact/KI formalism quantitatively — the same mathematics used in D081 §6.4, here applied to drug-like covalent inhibitors and chemoproteomic probes.

### 3a.1 The kobs saturation curve — what kinact and KI mean physically

For E + I ⇌ EI → E–I(covalent), the observed first-order inactivation rate is

    kobs = kinact·[I] / (KI + [I])

This is a Michaelis-like saturation curve in [I]: at low [I] (<< KI), kobs ≈ (kinact/KI)·[I] — second-order in inhibitor; at high [I] (>> KI), kobs → kinact — every binding event leads to inactivation, and the rate saturates at the chemical step. Worked numbers for a hypothetical inhibitor with KI = 0.5 μM, kinact = 0.02 s⁻¹:

| [I] (μM) | kobs = 0.02·[I]/(0.5+[I]) (s⁻¹) | Enzyme t1/2 = ln2/kobs |
|----------|-------------------------------|-------------------------|
| 0.05 | 0.02×0.05/0.55 = 1.8×10⁻³ | ~6.4 min |
| 0.5 (=KI) | 0.02×0.5/1.0 = 0.010 | ~69 s |
| 5.0 | 0.02×5/5.5 = 0.018 | ~38 s |
| 50 | 0.02×50/50.5 = 0.0198 | ~35 s |

The specificity constant kinact/KI = 0.02/0.5×10⁻⁶ = 4.0×10⁴ M⁻¹ s⁻¹ — comparable to a moderate covalent drug. At cellular inhibitor concentrations of ~1 μM (typical for a 100 nM drug with tissue accumulation), kobs = 0.02×1/1.5 = 0.0133 s⁻¹ → t1/2 ≈ 52 s — target enzyme is fully inactivated within minutes, consistent with once-daily dosing of irreversible drugs.

**Diagnostic power:** the shape of kobs vs [I] distinguishes mechanisms. A hyperbolic saturation (plateau at high [I]) indicates specific binding followed by chemistry (kinact/KI formalism); a linear kobs vs [I] with no saturation suggests nonspecific reactivity (e.g., a promiscuous alkylator); a kobs independent of [I] above a threshold suggests stoichiometric scavenging.

### 3a.2 Enzyme half-life under inactivation — the time dimension of selectivity

Because inactivation is essentially irreversible, the biologically relevant question is not "what fraction is inhibited at equilibrium" (there is none) but "how fast is the enzyme depleted relative to its resynthesis rate." For a target with degradation/resynthesis half-life t1/2,resyn = 24 h and an inactivator with kobs = 0.013 s⁻¹ (t1/2 ≈ 53 s), the enzyme is depleted orders of magnitude faster than it is replaced — pharmacodynamic effect persists until resynthesis. This is why irreversible inhibitors can have pharmacology outlasting plasma exposure by days (e.g., aspirin-acetylated COX-1 stays inhibited until new enzyme is synthesized ~7–10 days for platelets, which lack nuclei and cannot resynthesize COX — the molecular basis of aspirin's irreversible antiplatelet effect lasting the platelet lifespan ~7–10 days).

Conversely, a fast-resynthesizing enzyme (t1/2,resyn ~1 h) with the same kobs recovers within hours of inhibitor clearance — predicting shorter duration of action.

### 3a.3 Partition ratio worked example — suicide inhibitor efficiency

For a mechanism-based inhibitor, each enzyme–inhibitor encounter partitions between two fates: normal turnover (product release, rate kcat) or inactivation (rate kinact). The partition ratio r = kcat/kinact (or kP/kinact using the microscopic rate constants). Worked example: an inhibitor with kinact = 0.05 s⁻¹ acting on an enzyme with kcat = 5 s⁻¹ for the normal reaction → r = 100 — the enzyme turns over ~100 substrate molecules per inactivation event; it is a weak mechanism-based inhibitor despite fast kinact. For comparison, penicillin vs PBPs has r ~ O(1) or less — nearly every encounter acylates and traps the enzyme (the β-lactam ring opens and the acyl-enzyme cannot complete the deacylation/transpeptidation chemistry). Allopurinol→oxypurinol vs xanthine oxidase is another low-partition-ratio case (see D085 §4.2). A practical screen uses r to rank mechanism-based inhibitors: low r = efficient suicide inactivation; high r = mostly turnover with little inactivation (kinact/KI alone can be misleading if kcat is also large).

### 3a.4 Nucleophile pKa — why cysteine is the premier covalent target

The rate of thiolate attack on an electrophile scales with the fraction of cysteine present as RS− (thiolate). By Henderson–Hasselbalch:

    [RS−]/[RSH] = 10^(pH − pKa),   fraction thiolate = 1/(1 + 10^(pKa − pH))

At pH 7.4: a free cysteine (pKa ≈ 8.3) is only ~7% thiolate; a catalytic cysteine with depressed pKa ≈ 5 (e.g., papain Cys25, active-site cysteines in kinases/phosphatases) is ~99.6% thiolate — a ~14-fold higher effective nucleophile concentration, and the thiolate is intrinsically ~10³–10⁴× more nucleophilic than the protonated thiol toward soft electrophiles. Hyperreactive cysteines (pKa 4–7) are precisely the ligandable sites mapped by isoTOP-ABPP; their depressed pKa usually reflects a nearby positive charge or H-bond network stabilizing RS− — which also means the protein has evolved to maintain that nucleophile, making it a validated functional site. This quantitative link between pKa and reactivity is why cysteine pKa prediction (PROPKA, H++ servers on crystal structures) prioritizes covalent-library screening.

### 3a.5 Reversible covalent kinetics — effective affinity and residence time

For a reversible covalent inhibitor forming a thioimidate/thioester with cysteine:

    E + I ⇌(Kd,noncovalent) EI ⇌(kon,c/koff,c) E–I

The overall affinity is Kd,eff ≈ Kd,noncovalent × (koff,c/(kon,c·[nucleophile]...)) — more precisely, the covalent step contributes an effective equilibrium constant Kcov = kon,c/koff,c, so Kd,eff ≈ Kd,noncovalent/Kcov (for the two-step binding). Worked example: a reversible covalent inhibitor with Kd,noncovalent = 10 μM and a covalent equilibrium favoring the bound state by Kcov = 10⁴ gives Kd,eff ≈ 1 nM — nanomolar potency from a micromolar noncovalent binder, which is the strategy behind nirmatrelvir (Mpro) and several BTK/KRAS programs. The safety lever is koff,c: a koff,c = 10⁻³ s⁻¹ gives τ ≈ 17 min (short enough for washout), while koff,c = 10⁻⁶ s⁻¹ gives τ ≈ 11.6 days (functionally irreversible). Tuning koff,c — not just affinity — is the modern design objective for reversible covalent drugs.

### 3a.6 Time-dependent inhibition (TDI) in screening — the IC50-shift assay

Standard reversible-inhibition IC50 is measured with simultaneous inhibitor+substrate addition. For time-dependent inhibitors, preincubating enzyme with inhibitor for time t before adding substrate shifts IC50 leftward. For a simple two-step mechanism with [I] << KI, residual enzyme activity after preincubation t decays as exp(−kobs·t) with kobs = (kinact/KI)[I]. In practice, a ≥3-fold leftward shift of IC50 after 30-min preincubation (relative to a no-preincubation control) is the standard operational criterion for TDI; kinact/KI is then extracted from progress-curve or dilution assays. The classic **dilution test** distinguishes irreversible from tight-binding reversible inhibition: diluting the enzyme–inhibitor mixture into substrate restores activity for reversible inhibitors but not for covalent ones.

## 4. Covalent Probe Chemistry — Detailed Mechanisms

### 4.1 Mechanism-based (suicide) inhibitors

Molecules designed to be recognized and activated by the target enzyme's own catalytic machinery, then form a covalent bond at the active site. Examples:

- **Penicillin/β-lactams**: acylate the active-site Ser of penicillin-binding proteins (PBPs/DD-transpeptidases) via β-lactam ring opening; mechanism-based because the enzyme catalyzes its own inactivation. See D081 §7.1 and D085 for toxicology.
- **Aspirin**: acetylates Ser530 of COX-1/COX-2 irreversibly; mechanism-based.
- **Omeprazole**: activated in acidic parietal-cell canaliculus to sulfenamide that disulfide-bonds Cys815 of H+/K+-ATPase.
- **Mechanism-based P450 inhibitors**: terminal alkynes, methylenedioxyphenyl compounds (e.g., paroxetine, diltiazem), furans oxidized by CYP to reactive intermediates that coordinate heme iron or alkylate apoprotein.
- **Caspase inhibitors**: peptidyl fluoromethyl ketones (Z-VAD-FMK), acrylamide-based covalent inhibitors.
- **Proteasome inhibitors**: bortezomib (boronate, reversible covalent with Thr1 of β5 subunit), carfilzomib (epoxyketone, irreversible), ixazomib.

### 4.2 Irreversible covalent warheads

Electrophilic groups that react with nucleophilic residues (Cys, Lys, Ser, Tyr, His):

- **α,β-Unsaturated carbonyls (Michael acceptors)**: acrylamide, vinyl sulfone, vinyl sulfonamide — react with Cys thiolate via conjugate addition. Kinase inhibitors (ibrutinib, afatinib, osimertinib) exploit Cys near ATP pocket.
- **Haloacetamides/haloacetyls**: chloroacetamide, bromoacetamide — alkylate Cys/Lys/His.
- **Vinyl halides**: vinyl chloride/bromide — radical-mediated.
- **Sulfonyl fluorides**: react with Ser/Thr/Lys/Tyr (sulfur(VI) fluoride exchange, SuFEx); e.g., PMSF (phenylmethylsulfonyl fluoride) — general serine protease inhibitor; more selective variants developed.
- **Fluorosulfates**: similar SuFEx chemistry.
- **β-Lactams, epoxides, aziridines**: ring-opening alkylation of nucleophiles; proteasome (epoxyketone), histone deacetylase inhibitors.
- **Nitriles**: reversible covalent with Cys (thioimidate formation); e.g., some cathepsin inhibitors.
- **Boronic acids/boronates**: form reversible covalent bonds with diols (cis-diols of sugars, sialic acid), proteasome Thr1 (bortezomib), and other nucleophiles; also used in affinity purification (phenylboronic acid binds glycoproteins).
- **α-Ketoamides, α-ketoesters**: reversible covalent with Cys; SARS-CoV-2 Mpro inhibitors (nirmatrelvir).
- **Cyanoacrylamides**: tunable reversible covalent.
- **Disulfide-forming warheads**: e.g., ebselen (Se–S bond), auranofin.
- **Vinyl boronates, trifluoromethyl ketones**: serine protease inhibitors (transition-state analogs).

### 4.3 Reversible covalent inhibitors

Balance potency (covalent-like affinity) with safety (residence time controlled). Examples: nirmatrelvir (Mpro), some BTK inhibitors in development, KRAS G12C inhibitors (sotorasib, adagrasib — covalent with Cys12 of mutant KRAS, a breakthrough for "undruggable" target).

### 4.4 Targeted covalent inhibitors (TCIs) in drug discovery

The key insight: most proteins have noncatalytic cysteines (only ~2–5% ligandable by traditional reversible chemistry). Covalent warheads expand ligandability. Modern TCI design uses: (i) noncovalent binding motif for selectivity + warhead positioned at reactive Cys; (ii) reversible warheads for safety; (iii) structural biology to position warhead (co-crystal structures, cryo-EM). Approved covalent drugs: ibrutinib (BTK), osimertinib (EGFR C797S-resistant mutant target Cys797), afatinib, dacomitinib, zanubrutinib, sotorasib/adagrasib (KRAS G12C), nirmatrelvir (SARS-CoV-2 Mpro), telmisartan (irreversible AT1R via carboxylic acid — actually non-covalent but long residence), paroxetine (weak covalent), aspirin (COX).

### 4.5 Mechanistic walkthroughs of representative covalent inhibitors

Each walkthrough gives the balanced covalent reaction, the kinetic rationale, and the structural basis. Rate constants are substrate/condition-dependent; quoted values are literature-typical and flagged `(unverified)` where approximate.

**(a) Penicillin → penicillin-binding proteins (PBPs/DD-transpeptidases).** The β-lactam ring is strained; the active-site serine of the transpeptidase attacks the β-lactam carbonyl, opening the four-membered ring to form a stable acyl-enzyme (penicilloyl-PBP). Because the normal deacylation/transpeptidation chemistry requires the amine of the donor peptide — which the β-lactam cannot provide — the acyl-enzyme is trapped: a mechanism-based inhibitor where the enzyme catalyzes its own inactivation. Partition ratio r ≈ O(1) or lower (nearly every encounter traps). Kinetic consequence: kobs saturates at kinact ≈ the acylation rate (~10⁻²–10⁻¹ s⁻¹ range, unverified); the inhibitor also has a reversible first step (KI ~ μM range for good PBPs). This single mechanism underlies both antibiotic action (bacterial cell-wall crosslinking failure → lysis) and allergenic/toxic cross-reactivity in mammals (see D085 §5.3 for β-lactam toxicology).

**(b) Aspirin → cyclooxygenase (COX-1/COX-2).** Aspirin's acetyl group is transferred to Ser530 of COX-1 (and the equivalent serine of COX-2) in a two-step mechanism: first reversible binding in the hydrophobic channel, then nucleophilic attack of Ser530 on the ester carbonyl → acetyl-COX + salicylate. The acetyl-enzyme is essentially irreversible (deacetylation t1/2 ~ days–weeks; platelets cannot resynthesize COX → irreversible antiplatelet effect for platelet lifespan ~7–10 days). Kinetic signature: mechanism-based, kinact/KI high for COX-1; COX-2 is inhibited reversibly at higher concentrations — the basis of the COX-1/COX-2 selectivity story (celecoxib exploits a larger COX-2 channel). The aspirin–COX complex also explains why other NSAIDs (ibuprofen, naproxen) compete for the same channel reversibly.

**(c) Bortezomib → 20S proteasome β5 subunit.** Bortezomib's boronic acid forms a reversible covalent bond with Thr1 of the β5 chymotrypsin-like subunit — a tetrahedral boronate adduct mimicking the proteasome's natural peptide-transition state. Reversible covalent: koff ≈ 10⁻⁴–10⁻³ s⁻¹ (τ ~ 20 min–3 h, unverified), giving durable but ultimately reversible inhibition — the design logic that makes proteasome inhibitors usable chronically. Carfilzomib uses an epoxyketone warhead: irreversible ring-opening by Thr1 → morpholino-ketone adduct; greater potency and a different resistance profile (β5 mutations confer carfilzomib but not always bortezomib resistance — a clinically exploited distinction in myeloma).

**(d) Ibrutinib → BTK Cys481.** Ibrutinib's acrylamide warhead undergoes Michael addition to Cys481, a noncatalytic cysteine near the ATP-binding site of Bruton tyrosine kinase. The acrylamide is a soft electrophile matched to the soft thiolate nucleophile; the drug's selectivity comes primarily from the noncovalent binding scaffold positioning the warhead precisely at Cys481 (covalent docking and co-crystal structures confirm the geometry). kinact/KI for BTK is high; off-target kinases with nearby cysteines (e.g., ITK, EGFR Cys797 at high concentrations, BLK) are hit secondarily — the basis of ibrutinib's bleeding/infection side-effect profile. Next-generation BTK inhibitors (acalabrutinib, zanubrutinib) use the same warhead with improved selectivity.

**(e) Sotorasib/adagrasib → KRAS G12C.** The G12C mutation creates a solvent-accessible cysteine in the switch-II pocket of KRAS — historically "undruggable" because the active state hydrolyzes GTP too fast for reversible inhibitors. Sotorasib's acrylamide forms a covalent bond with Cys12 while the noncovalent scaffold binds the GDP-bound (inactive) conformation, trapping KRAS in an off state. This is covalent inhibition of a non-enzyme GTPase — proof that covalent chemistry expands druggable targets beyond enzymes. Resistance emerges via secondary mutations (e.g., Y96D, H95 mutations) and RTK bypass — illustrating that covalent engagement does not guarantee durable pharmacology.

**(f) Nirmatrelvir → SARS-CoV-2 Mpro (3CLpro).** Mpro is a Cys-His catalytic dyad protease essential for viral polyprotein processing. Nirmatrelvir combines a noncovalent peptidomimetic scaffold with a nitrile warhead that forms a reversible covalent thioimidate with the catalytic Cys145. The nitrile gives tunable reversibility (shorter residence than irreversible warheads — a deliberate safety choice for a drug given to millions). The co-formulated ritonavir boosts nirmatrelvir exposure by inhibiting CYP3A4 — a drug–drug interaction managed pharmacokinetically rather than chemically. Mechanistically, Mpro inhibitors are among the best-characterized covalent antivirals, validated by co-crystal structures and enzymatic kinact/KI assays.

**(g) isoTOP-ABPP quantitation math.** In isoTOP-ABPP, light and heavy isotopic tags label cysteines from vehicle- vs compound-treated cells; the heavy:light ratio at each cysteine peptide reports target engagement. A peptide showing heavy:light = 0.2 at compound concentration c means 80% of that cysteine's probe labeling was displaced — operationally, ~80% target engagement (assuming competitive labeling and complete probe reaction). Dose–response across 8–11 compound concentrations yields cellular IC50/EC50 for engagement; the ratio of biochemical kinact/KI to cellular engagement IC50 quantifies cell permeability and competing processes — a compound can have superb biochemical kinact/KI but poor cellular potency if it cannot reach the target.

**(h) PROTACs — the ternary complex as a linked equilibrium, and the hook effect.** A PROTAC P must simultaneously bind target T and E3 ligase E to form the productive T–P–E ternary complex that positions the target lysine for ubiquitination. The relevant equilibria are:

    T + P ⇌(Kd,T) TP          E + P ⇌(Kd,E) EP          TP + E ⇌(Kd*,coop) TPE   (and EP + T ⇌ TPE)

Cooperativity is quantified by α = Kd,T·Kd,E / (Kd,T·Kd,E,ternary-effective) — i.e., the ternary complex is stabilized relative to the sum of binary affinities by a linkage free energy ΔΔG_link = −RT ln(α). Worked example: suppose a PROTAC binds target with Kd,T = 100 nM and E3 with Kd,E = 1 μM; without cooperativity the ternary Kd would be ~10 μM (product of the two affinities divided by a statistical factor). If measured ternary affinity is ~10 nM, α ≈ 1000 — a strong positive linkage driven by the protein–protein interface the PROTAC induces between T and E3 (cryo-EM structures of PROTAC ternary complexes routinely show induced PPI interfaces contributing several kcal/mol). This is why PROTACs can degrade targets whose own ligand binds only weakly — the degradation readout (DC50 for protein loss) can be far lower than either binary Kd.

**The hook effect:** because T–P and E–P binary complexes are dead ends, increasing [P] beyond the optimum *decreases* ternary-complex formation — the dose–response for degradation is bell-shaped. Quantitatively, at [P] >> Kd,T and Kd,E, nearly all T and E are sequestered as TP and EP monomers, and the fraction forming TPE falls as ~1/[P]. The optimum sits near [P] ≈ sqrt(Kd,T·Kd,E·(Kd,ternary/Kd,*)...) — in practice, medicinal chemists optimize linker length/composition to weaken one binary interaction (usually the E3 ligand) so that the ternary complex is favored even at high [P]. The hook effect is a distinctive, testable signature of the two-site mechanism — a degradation curve that rises then falls with dose confirms ternary-complex dependence and rules out simple occupancy-driven inhibition.

**(i) Molecular glues — lenalidomide and cereblon neo-substrate recruitment.** Immunomodulatory drugs (IMiDs: lenalidomide, pomalidomide, thalidomide) bind the E3 ubiquitin ligase substrate receptor cereblon (CRBN, part of the CRL4CRBN complex). X-ray/cryo-EM structures revealed that IMiD binding *creates* a new surface on CRBN that recruits "neo-substrates" — proteins (e.g., the transcription factors IKZF1 and IKZF3) that are degraded only in the presence of drug. The mechanism is a chemically induced protein–protein interaction: the IMiD acts as molecular glue stabilizing the CRBN–neo-substrate interface. Kinetic/structural logic: degradation of IKZF1/3 in multiple myeloma and lymphoma cells is the therapeutic mechanism; the same neo-substrate recruitment explains teratogenicity (thalidomide binds CRBN and recruits cereblon-dependent developmental regulators — the molecular basis of thalidomide embryopathy, see D085 §9). Unlike PROTACs, glues are small, cell-permeable, orally bioavailable, and do not require a linker — but their neo-substrate spectrum is hard to predict, making chemoproteomic neo-substrate mapping (which proteins are depleted in drug-treated cells by quantitative proteomics) the essential validation step.

**(j) JQ1 → BET bromodomains — acetyl-lysine mimicry as probe chemistry.** Bromodomains read histone acetylation marks; the triazolodiazepine scaffold of JQ1 mimics the acetylated lysine ε-ammonium, displacing the conserved asparagine (Asn) that recognizes the acetyl carbonyl in the Kac-binding pocket. JQ1 binds the BD1 domain of BRD4 with Kd ≈ 50–100 nM (literature range, unverified — reported values vary by construct and assay) while showing ~10–50× selectivity over BD2 and weaker affinity for other bromodomain families — a selectivity achieved by exploiting a single tyrosine/valine difference in the binding pocket. JQ1 became the canonical chemical probe for BET biology (displacing BRD4 from chromatin, suppressing MYC-driven transcription in lymphoma models) and seeded a drug class now in clinical trials. The case illustrates probe-design logic: (i) identify a conserved recognition motif (acetyl-lysine), (ii) build an isosteric small molecule, (iii) use structure to engineer family selectivity, (iv) validate engagement by displacement assays (TR-FRET, AlphaScreen) and cellular phenotypes (MYC downregulation). Its known liabilities — rapid metabolism, modest potency, BD1/BD2 ambiguity — also illustrate why probes ≠ drugs and why Chemical Probes Portal annotations matter.

**(k) Fragment → covalent lead: the kinact/KI progression case.** A representative covalent discovery campaign (generalized from published kinase and phosphatase programs) proceeds in stages, each measurable: (1) an electrophilic fragment screen (e.g., chloroacetamide or acrylamide fragments at 10–100 μM) identifies ligandable cysteines by intact-protein MS — hits show covalent adducts on specific peptides; (2) fragments typically show kinact/KI ~10³–10⁴ M⁻¹ s⁻¹ — weak but tractable; (3) structure-guided elaboration adds a noncovalent binding motif (hinge-binding heterocycle for kinases), raising kinact/KI to ~10⁵–10⁶ while improving cellular potency disproportionately because the noncovalent affinity lowers the effective [I] needed at the target; (4) warhead tuning (acrylamide → cyanoacrylamide or nitrile for tunable reversibility) trades kinact for koff to fix a toxicity liability identified in chemoproteomic profiling. The quantitative through-line: cellular EC50 ≈ KI/(kinact/KI) × (cellular exposure correction) — a compound can have excellent kinact/KI but fail if KI is high (needs high exposure) or if efflux lowers intracellular [I]. The take-home is that covalent drug design is a multi-parameter optimization (kinact, KI, koff, selectivity, permeability) — exactly the multi-objective problem chemical genetics was built to measure.

## 5. Activity-Based Protein Profiling (ABPP)

ABPP uses small-molecule probes that (i) bind covalently to active enzymes, (ii) carry a reporter tag (biotin, fluorophore, or alkyne/azide for click-on tagging), and (iii) label only catalytically competent enzymes.

### 5.1 Probe architecture

```
[warhead/reactive group] — [linker] — [tag]  OR  [warhead] — [linker] — [click handle]
```

- **FP-biotin** (Cravatt, 1999): fluorophosphonate warhead labels serine hydrolases; biotin enables streptavidin pulldown → MS identification of the "serine hydrolome."
- **DCG-04, TMR-6, azido probes**: various warheads for cysteine proteases, metalloproteases.
- **Probe with cleavable linker**: enables competitive elution for quantitation (e.g., TEV-cleavable biotin).
- **Two-step probes**: small alkyne/azide probe for cell permeability → click chemistry appends bulky tag (biotin, fluorophore) after fixation/permeabilization.

### 5.2 Quantitative ABPP

isoTOP-ABPP (Cravatt, 2010): cells treated with DMSO or compound at multiple concentrations → probe labeling → click-on isoTOP tag (isotopic tags with light/heavy reporters) → streptavidin enrichment → LC-MS/MS → quantitative comparison of probe labeling across conditions. Identifies targets AND measures target engagement dose-response. Modern variants: DIA-based ABPP, competitive ABPP with TMT.

ABPP has mapped entire enzyme classes: serine hydrolases (~60–100 in human), cysteine proteases (cathepsins, caspases, deubiquitinases), metalloproteases, kinases (via covalent probes), and more recently the "cysteinome" (~10,000 reactive cysteines).

### 5.3 Applications

- **Target deconvolution** — phenotypic screen hits → ABPP identifies mechanism.
- **Selectivity profiling** — off-target identification for drug candidates.
- **Drug target engagement in vivo** — probe occupancy in animal tissues.
- **Disease biology** — activity changes in cancer, inflammation, neurodegeneration.

### 5.4 Worked example — FP-biotin profiling of the serine hydrolome

The fluorophosphonate-biotin (FP-biotin) probe exemplifies ABPP logic end-to-end. Mechanism: the fluorophosphonate group is an active-site-directed serine hydrolase inhibitor — the catalytic serine attacks phosphorus, displacing fluoride (analogous to organophosphate AChE inhibition, D081 §7.6.5, but with a biotin tag for enrichment). Workflow and quantitation:

1. **Labeling:** cell lysate or live cells are treated with FP-biotin (typically 1–10 μM, 1 h); only catalytically active serine hydrolases (esterases, lipases, amidases — the "serinome," ~50–100 human enzymes) are covalently labeled; inactive zymogens or inhibited enzymes are not — the probe reports *activity*, not abundance.
2. **Enrichment:** streptavidin beads pull down biotinylated proteins; on-bead trypsin digestion releases probe-labeled peptides carrying a characteristic mass tag (the probe leaves a diagnostic modification on the active-site serine — a ~mass-shifted peptide detectable by MS).
3. **Identification:** LC-MS/MS of the enriched fraction vs a competition control (excess unlabeled FP or a broad serine-hydrolase inhibitor like PMSF/FP pre-treatment) identifies probe-dependent peptides → protein inference → the serine-hydrolase activity map of that tissue/cell type.
4. **Quantitative extension:** SILAC or TMT labeling of the pulldown compares probe signal across conditions (e.g., disease vs control, drug-treated vs vehicle) → activity changes of specific hydrolases — e.g., altered DAGLα/α/β hydrolase activity in neurological disease models, or compensatory hydrolase upregulation after pharmacological inhibition of one family member.

The key conceptual point: ABPP measures the *functional* proteome subset (active enzymes), which can differ from the expressed proteome — an enzyme can be abundant but inhibited, or low-abundance but hyperactive. This is why ABPP complements (rather than replaces) expression proteomics: together they separate "how much enzyme" from "how much activity."

## 6. Chemical Proteomics Platforms

### 6.1 Workflow overview

```
Cells/tissue → lysis → denaturation → trypsin digestion → peptide cleanup
→ LC separation → MS/MS acquisition → database search → protein inference → quantification → statistics
```

### 6.2 Instrumentation

- **LC-MS/MS**: reversed-phase nanoLC (75 μm columns, 300 nL/min) coupled to high-res MS (Orbitrap, timsTOF). Typical proteome depth: 5,000–12,000 proteins per cell lysate (depending on instrument and acquisition).
- **MALDI-TOF**: faster, lower resolution; imaging (MALDI-MSI) for spatial proteomics.
- **DIA (Data-Independent Acquisition)**: systematic MS/MS of all ions in m/z windows; library-free (DIA-NN, Spectronaut) or library-based; superior reproducibility and quantitation vs DDA for large studies.
- **TMT/iTRAQ**: multiplexed quantitation; TMTpro 16-plex, TMT18plex; reporter-ion interference and ratio compression are known issues.
- **SILAC**: metabolic labeling (¹³C₆-Arg/Lys heavy); accurate quantitation but limited to cell culture.
- **Label-free**: spectral counting or extracted ion chromatograms; simplest but most variable.

### 6.3 Data analysis

- **Search engines**: MaxQuant, Proteome Discoverer, Mascot, MSFragger/Philosopher — assign spectra to peptides; false-discovery rate (FDR) control via target-decoy (1% FDR standard).
- **Protein inference**: peptide-to-protein mapping; shared peptides resolved by parsimony.
- **Quantitation**: intensity-based (LFQ), TMT reporter ratios, SILAC ratios; normalization (median, VSN, LOESS).
- **Missing values**: MNAR (missing not at random — below detection limit) vs MCAR; imputation strategies (MinProb, QRILC) affect results.
- **Differential analysis**: limma, DESeq2-style models for proteomics (MSstats), empirical Bayes; multiple-testing correction (BH-FDR).
- **Pathway enrichment**: GO, KEGG, Reactome, STRING protein-protein interaction networks.

### 6.4 Spatial and single-cell proteomics

- **Imaging mass spectrometry**: MALDI-MSI, DESI-MSI, SIMS — spatial protein maps.
- **CODEX, MIBI, IMC**: multiplexed antibody-based imaging (40+ markers).
- **Single-cell proteomics**: SCoPE-MS, nanoPOTS — ~1,000+ proteins per cell; emerging field.
- **Proximity labeling**: BioID/TurboID (biotin ligase fusion), APEX (peroxidase) — maps protein interactors in living cells.
- **Crosslinking MS (XL-MS)**: DSS, BS3 crosslinkers capture protein–protein interactions and residue-level contacts; informs structural modeling of complexes.

## 7. Click Chemistry and Bioorthogonal Tools

### 7.1 Bioorthogonal reactions

Reactions that proceed in living systems without interfering with native biochemistry:

- **CuAAC**: copper-catalyzed azide–alkyne; requires Cu(I) (toxic to cells at high concentration; used in lysates or fixed cells). Stains: azide/alkyne fluorophores, biotin.
- **SPAAC**: strained cyclooctynes (DBCO, DIFO, BCN) react with azides without catalyst; slower than CuAAC but cell-compatible.
- **Tetrazine ligation**: fastest bioorthogonal reaction (k ~10³–10⁶ M⁻¹s⁻¹); inverse-electron-demand Diels–Alder between tetrazine and strained alkene (norbornene, cyclopropene); tetrazine instability requires fresh preparation.
- **Staudinger ligation**: azide + triarylphosphine → amide; traceless; slower; compatible with live cells but requires high concentrations.
- **Photo-click**: photocaged reagents for spatiotemporal control.

### 7.2 Metabolic labeling applications

- **SILAC** (see §6.2): heavy amino acid incorporation.
- **Azide/alkyne-tagged sugars**: metabolic incorporation of azido sugars (e.g., Ac4ManNAz → sialic acid azide) for glycoprotein labeling; click-on biotin/fluorophore for visualization.
- **Click chemistry for probe tagging**: ABPP two-step probes (alkyne probe → click-on biotin/fluorophore); cleavable linkers for elution.
- **Bioorthogonal cleavage**: trans-cyclooctene/tetrazine for rapid release; used in prodrug activation and imaging.

### 7.3 Degraders — PROTACs and molecular glues

- **PROTACs (PROteolysis TArgeting Chimeras)**: heterobifunctional molecules linking a target-binding ligand to an E3 ligase recruiter (e.g., VHL or cereblon ligand); induce ubiquitination and proteasomal degradation of the target. Catalytic mechanism — sub-stoichiometric degradation. Examples: ARV-110 (AR degrader), KT-474 (IRAK4), clinical trials ongoing.
- **Molecular glues**: small molecules that induce or stabilize protein–protein interactions between target and E3 ligase without bifunctional linker (e.g., lenalidomide/pomalidomide recruit neosubstrates to cereblon CRL4CRBN E3 ligase, degrading IKZF1/3 — mechanism of immunomodulatory drugs IMiDs).
- **Other degradation modalities**: lysosome-targeting chimeras (LYTACs for membrane proteins), autophagy-targeting chimeras (AUTACs), molecular glue degraders.

### 7.4 Chemical probes beyond covalent

- **Photoaffinity probes**: photoreactive groups (benzophenone, diazirine, aryl azide) that upon UV irradiation form covalent bonds with nearby residues — map binding sites of reversible ligands.
- **Affinity probes**: biotin/fluorophore-tagged reversible ligands for pull-down (e.g., biotinylated ATP analogs for kinases; JQ1-biotin for BET bromodomains).
- **Activity-based probes (ABPs)**: covalent mechanism-based (see §5).
- **Bifunctional probes**: combine covalent warhead + reporter + cleavage site.
- **Genetically encoded probes**: fluorescent proteins (GFP etc.), HaloTag, SNAP-tag, CLIP-tag — covalent self-labeling for imaging (see D083 for imaging applications).

## 8. Cysteine Reactivity and Ligandability

### 8.1 The cysteinome

Human proteome has ~200,000 cysteines; only ~10,000–20,000 are "ligandable" (solvent-accessible, sufficiently nucleophilic). Reactivity correlates with pKa: cysteines with depressed pKa (~5–7 vs ~8.3 free) are more nucleophilic at physiological pH. Hyperreactive cysteines cluster in: active sites (catalytic Cys), allosteric sites, and near ligand-binding pockets.

### 8.2 Measuring reactivity

- **IsoTOP-ABPP** (see §5): quantitative cysteine reactivity profiling.
- **Cysteine-reactivity TMT**: cysteine-specific isobaric tags (iodoacetamide/TMT) for global cysteinome mapping.
- **SP3-Rox, DIA-ABPP**: newer multiplexed variants.
- **Ligandability prediction**: ML models trained on ABPP data predict reactive cysteines (e.g., in AlphaFold structures); cysteine-focused libraries (acrylamides, chloroacetamides) enriched for ligandable sites.

### 8.3 Covalent ligand discovery

- **Fragment-based covalent discovery**: screen electrophilic fragments by MS (e.g., NMR, SPR, MS-based assays) → identify reactive cysteines → optimize noncovalent binding.
- **DNA-encoded libraries (DELs)**: billions of compounds screened against targets; hits validated by chemoproteomics.
- **Electrophilic fragment screening**: small warhead-containing fragments (acrylamides, sulfonyl fluorides) covalently label ligandable cysteines; identified by intact-protein MS.
- **Covalent docking**: Glide covalent, AutoDock covalent — predicting warhead pose and reactivity.

### 8.4 Quantitative cysteine-reactivity profiling

The isoTOP-ABPP workflow quantifies reactivity proteome-wide: cells are treated with a cysteine-reactive probe (e.g., iodoacetamide-alkyne or a desthiobiotin warhead) at a fixed concentration; cysteines compete for the probe in proportion to their nucleophilicity and accessibility. After click-chemistry enrichment and LC-MS/MS, each cysteine peptide's heavy:light ratio (from isotopic tags on parallel samples) yields a reactivity score. Two quantitative uses:

1. **Competitive profiling (drug screening):** cells pre-treated with compound at concentration c, then probed. Cysteines whose probe labeling drops dose-dependently are engaged targets. Fitting fractional engagement vs log[c] gives cellular EC50 for each cysteine; the proteome-wide selectivity score (e.g., the "proteome-wide selectivity" metric comparing target EC50 to the median off-target EC50) predicts in vivo selectivity better than biochemical kinact/KI alone.
2. **Reactivity census (the cysteinome):** untreated cells reveal intrinsic reactivity — hyperreactive cysteines (top ~1–5% of ligandable sites) are enriched in catalytic and allosteric pockets and are the first sites hit by electrophilic fragments in DEL/covalent-fragment screens.

A worked selectivity calculation: compound X has cellular EC50 = 10 nM at BTK Cys481, 300 nM at ITK Cys358, 3000 nM at EGFR Cys797 → selectivity window ~30× over the nearest off-target — marginal for a covalent drug (clinical covalent drugs typically need ≥10–100× windows depending on target biology). These numbers are illustrative; real selectivity must be measured, not assumed from docking.

## 9. Target Engagement and Validation

### 9.1 Cellular target engagement assays

- **CETSA (Cellular Thermal Shift Assay)**: ligand binding stabilizes target protein against thermal denaturation; measures target engagement in intact cells by Western blot or MS. Variants: CETSA-MS (proteome-wide thermal shift profiling), live-cell CETSA.
- **Dose-response shift (DRDS)**: cellular potency shifts when target is knocked down (genetic validation); confirms on-target mechanism.
- **NanoBRET / HiBiT target engagement**: luminescence-based intracellular binding assays.
- **Chemoproteomics**: isoTOP-ABPP, DIA-ABPP directly measure target engagement proteome-wide.
- **Resazurin/ATP assays**: functional readouts of target inhibition.
- **CRISPR screens**: genetic validation of chemical-genetic hits.

### 9.2 Selectivity assessment

- **Kinome-wide profiling**: kinobeads, chemical proteomics (e.g., Kinobeads pulldown + MS) for kinase inhibitor selectivity.
- **Global proteome profiling**: TMT/DIA to detect off-target binding.
- **Covalent selectivity**: isoTOP-ABPP measures which cysteines are labeled by a covalent compound.
- **Activity-based functional assays**: enzyme activity panels.

### 9.3 Worked example — CETSA dose-response and TPP logic

In a CETSA experiment, cells are treated with compound at increasing concentrations, heated to a fixed temperature T (chosen between the apo- and holo-protein Tm), and surviving soluble protein is quantified by Western blot or MS. The readout — fraction of target remaining soluble vs log[compound] — is a binding isotherm:

    fraction soluble = 1/(1 + [L]/Kd,app)  (simplified, for a stabilizing ligand)

A compound with Kd,app = 100 nM gives 50% stabilization at 100 nM free compound; if cells require 1 μM extracellular for half-maximal CETSA signal, the ~10× gap indicates poor permeability, efflux, or protein binding — diagnosing *why* cellular potency differs from biochemical potency. TPP extends this proteome-wide: ~500–1000 proteins' thermal stability is measured by MS after compound treatment; targets show ΔTm shifts of ~1–5 °C (a 1 °C shift at Tm ≈ 55 °C corresponds to roughly a ~2–4× change in folded-state stability — order-of-magnitude). TPP's advantage: it detects engagement of targets with no known ligand (phenotypic hits) and does not require the target to be an enzyme — a membrane protein stabilized by a binder shows the same ΔTm signature.

## 10. Phenotypic Chemical Genetics

Forward approach: screen compound libraries for phenotypes (cell viability, reporter expression, imaging phenotypes) → identify targets by chemoproteomics, genetics (CRISPR), or transcriptomics.

- **Phenotypic screening**: high-content imaging, viability assays, reporter genes.
- **Target deconvolution**: chemoproteomics (ABPP, affinity pulldown + MS), thermal proteome profiling (TPP — global CETSA), genetic screens (CRISPR knockout/rescue), transcriptomics.
- **Chemical genetics in model organisms**: C. elegans, Drosophila, zebrafish chemical screens.
- **PROTAC/chemical-genetic hybrids**: covalent PROTACs, photoactivatable degraders.

### 10a. Worked phenotypic case — from screen hit to validated target

A canonical forward-chemistry workflow, made quantitative:

1. **Phenotypic screen.** A 50,000-compound library is screened in a reporter assay (e.g., NF-κB luciferase in stimulated cells); 0.2% hit rate → ~100 hits; after counter-screen (cytotoxicity, reporter artifact, aggregation filter — e.g., removing compounds with >20% inhibition of a control luciferase or detergent-sensitive aggregation) → ~15 tractable chemotypes.
2. **Target deconvolution, three orthogonal routes.** (a) *Chemoproteomics:* isoTOP-ABPP/DIA-ABPP on the top 5 compounds shows one compound engages a single hyperreactive cysteine on protein X with cellular EC50 = 30 nM and ≥30× selectivity over the next target — consistent with on-mechanism. (b) *Genetics:* siRNA knockdown of X phenocopies the compound's reporter suppression (≥70% knockdown → ~70% phenotype reduction); CRISPR knockout of X abolishes compound response. (c) *Biochemistry:* recombinant X enzyme assay confirms direct inhibition (IC50 ≈ 50 nM, matching cellular EC50 — no permeability gap).
3. **Validation logic.** Three independent methods converging (chemoproteomic engagement + genetic necessity + biochemical potency + matching potency) is the standard for declaring a validated target — the Chemical Probes Portal "probe" criteria applied to a phenotypic hit. A compound that engages X covalently but fails the genetic test (knockdown doesn't reproduce phenotype) is demoted — engagement ≠ function.
4. **Statistics caution.** With ~100 primary hits, multiple-testing control matters: at α = 0.05 uncorrected, ~5 false positives expected; BH-FDR at q = 0.05 plus orthogonal confirmation is the minimum bar. Dose–response curves (8-point, duplicate) separate specific from nonspecific hits — flat or biphasic curves flag aggregation/cytotoxicity artifacts.

This pipeline — phenotype → engagement → genetics → biochemistry — is the operational definition of chemical genetics: the small molecule is the perturbagen, and convergence across methods is the evidence.

## 11. Applications

- **Drug discovery** — target identification, lead optimization, selectivity profiling, biomarker discovery; covalent drugs for "undruggable" targets (KRAS, EGFR mutants).
- **Chemical biology research** — mapping enzyme activities, signaling pathways, post-translational modifications.
- **Disease biology** — activity-based profiling of disease states (cancer metabolism, neuroinflammation).
- **Chemical genetics in agriculture** — herbicide/pesticide target identification (see D078).
- **Tool compound development** — chemical probes deposited in public repositories (Chemical Probes Portal, Probe Miner).
- **Chemical epigenetics** — covalent inhibitors of epigenetic writers/erasers/readers (bromodomain inhibitors like JQ1, HDAC inhibitors).

## 12. Safety Considerations

- **Covalent inhibitors** — off-target covalent binding can cause idiosyncratic toxicity; reversible covalent design and comprehensive chemoproteomics profiling are essential. Examples: some early covalent drugs had off-target toxicity (e.g., certain BTK inhibitors' off-target kinases).
- **Click chemistry reagents** — Cu(I) toxicity (mitochondrial damage); use copper-free alternatives in cells.
- **Probe compounds** — many are research tools, not drugs; safety data often lacking; handle as potent bioactive agents.
- **PROTACs** — catalytic degradation can cause profound pharmacology; E3 ligase choice affects tissue specificity and toxicity.
- **Occupational exposure** — potent covalent inhibitors (e.g., proteasome inhibitors like bortezomib) are hazardous drugs requiring containment.

## 13. Frontier Research Directions

- **Covalent ligandability expansion** — beyond cysteine: lysine, serine, tyrosine, histidine covalent chemistry; SuFEx and other hypervalent chemistries.
- **AI-driven covalent design** — ML predicting covalent ligandability, warhead optimization, selectivity.
- **Single-cell chemoproteomics** — proteome-wide covalent profiling in single cells.
- **Spatial chemoproteomics** — imaging covalent probe distribution in tissues.
- **Degrader expansion** — targeted degradation of "undruggable" proteins, non-proteasomal degradation (lysosome, autophagy).
- **Chemical genetics of phase separation** — small molecules modulating condensate formation.
- **Covalent RNA targeting** — RNA-targeting covalent chemistry emerging.
- **Ultra-large DEL screening** — billions to trillions of compounds for covalent and noncovalent targets.
- **Photopharmacology** — light-activated covalent inhibitors for spatiotemporal control.
- **PROTAC and molecular glue clinical translation** — first approvals expected soon; expanding degrader modalities.

## 14. Cross-Disciplinary Connections

Chemical genetics/proteomics connects to: **D026/D027** (kinetics of covalent inhibition, mechanisms); **D032** (chemical biology core); **D033/D034** (drug discovery, covalent drugs); **D035** (bioanalytical methods, LC-MS/MS); **D036** (industrial biocatalysis, enzyme inhibitors in agriculture); **D046/D047** (computational design, ML, DEL analysis); **D081** (enzyme mechanisms and covalent inhibition); **D082** (metabolite profiling as functional readout); **D083** (structural biology of covalent complexes, binding thermodynamics); **D085** (toxicity of covalent inhibitors, mechanism-based toxicity); **D086–D090** (mass spec, NMR, imaging); **D098** (dynamic covalent chemistry, molecular machines).

## 14a. Additional Worked Examples and Quantitative Case Studies

### 14a.1 Isobaric-tag quantitation — TMT reporter-ion arithmetic

In TMT/iTRAQ workflows, each channel contributes a reporter ion (m/z 126–135 for TMT10/11/16/18) in the low-mass region of the same MS2 spectrum; the reporter-ion intensities ARE the quantitation. Worked dataset — one peptide measured in 3 conditions × 3 replicates (arbitrary intensity units):

    Condition   Replicates                    Mean
    Control     12000, 11000, 12500          11833
    Treated     45000, 48000, 51000          48000
    Vehicle     11000, 10500, 11800          11100

- Fold-change treated/vehicle = 48000/11100 = 4.32; treated/control = 4.06.
- Replicate CV: treated sd ≈ 3000 → CV ≈ 6% — good precision.
- Significance: log2 ratios per channel vs pooled reference; with n = 3 per group an illustrative two-sided t-test gives p ~ 0.002; across ~5000 quantified proteins, BH-FDR at q = 0.05 controls the false-discovery rate — at uncorrected α = 0.05 you would expect ~250 false positives.

Two quantitative pitfalls: (i) **ratio compression** — co-isolated interfering ions inflate all channels toward the mean, compressing true fold-changes (a true 10× can appear as 6–8×); MS3 or multi-notch acquisition mitigates it. (ii) **Reporter-ion dynamic range** — the most intense channel can suppress weaker ones; normalization to total reporter intensity per spectrum and median-ratio normalization across runs correct loading differences. The arithmetic rule: quantitation is only as good as the isolation purity — hence modern workflows report isolation window (e.g., 0.4–1.6 Th) and co-isolation percentage as QC metrics.

### 14a.2 isoTOP-ABPP reactivity profiling — light/heavy ratio worked

isoTOP-ABPP quantifies cysteine reactivity proteome-wide by differential isotopic tagging: light probe (natural-abundance iodoacetamide-alkyne) vs heavy probe (¹³C₆/¹⁵N₂ or d₄-lysine analog). Workflow: lysate split into DMSO-vehicle and inhibitor-treated arms; light probe labels the vehicle arm, heavy probe labels the treated arm; the samples are mixed, digested, and LC-MS/MS quantifies light/heavy ratios per cysteine-containing peptide.

Worked peptide-level readout:

    Peptide (protein X, catalytic Cys)   Light   Heavy(+inh)   H/L ratio
    Vehicle control                      5000    4800         0.96   → cysteine fully reactive (free)
    + inhibitor 1 μM                     5000    400          0.08   → ~92% occupancy of that Cys

Interpretation arithmetic: residual reactivity = (H/L treated)/(H/L vehicle) ≈ 0.08/0.96 ≈ 0.08 → the inhibitor blocks ~92% of labeling → target engagement ≈ 92% at 1 μM. Selectivity: scan all ~3000 quantified cysteine peptides; a compound is typically called selective if <~5 peptides show >4-fold ratio shifts (unverified — screening conventions vary). Two mechanistic diagnostics fall out of the same data: (i) **reversibility test** — pre-incubate lysate with inhibitor, wash out, then probe: covalent engagement persists (ratio stays low) while reversible binding washes away (ratio returns to ~1); (ii) **competitive displacement** — excess parent compound added in the probe step competes for the same cysteine, confirming the labeled residue is the binding site. The heavy/light design cancels run-to-run LC-MS variance because both channels co-elute — the same co-isolation logic as SILAC/TMT but at the level of individual cysteine residues, which is why isoTOP-ABPP (Weerapana et al., *Nature* 2011) became the standard for chemoproteomic selectivity assessment.

### 14a.3 CETSA — melting-curve shift to engagement, worked

The cellular thermal shift assay reads target engagement as a thermal-stability shift: cells or lysate are heated across a temperature gradient, then soluble protein is separated from aggregated protein (centrifugation + Western blot or MS readout). Ligand binding stabilizes the folded state → the melting curve shifts right → ΔTm = Tm(+ligand) − Tm(apo).

Worked example — a protein with apo Tm = 52 °C shows apparent Tm = 56 °C in cells treated with 10 μM compound → ΔTm = +4 °C. Thermodynamic link (linearized Gibbs–Helmholtz, order-of-magnitude): for unfolding with ΔH_unfold ≈ 200 kJ/mol (typical for a single domain, unverified):

    ΔΔG_stab ≈ ΔH_unfold × ΔTm/Tm = 200000 J/mol × 4/325 ≈ 2.5 kJ/mol

— a modest stabilization, consistent with μM-range engagement rather than nM affinity. Key controls that make the assay quantitative: (i) dose–response — CETSA EC50 tracks cellular target engagement and should approximate biochemical Kd adjusted for permeability and free fraction; (ii) competition — excess unlabeled ligand abolishes the shift, proving the stabilization is specific binding rather than indirect proteostasis stress; (iii) isoform/proteome resolution — running CETSA with isoform-specific antibodies or MS readout (thermal proteome profiling, TPP) detects on-target vs off-target stabilization across the proteome, hundreds of shifted proteins per compound. The assay's limitation: it reports stabilization, which requires the ligand to bind the folded state and can miss binders of unfolded/IDP regions or cryptic pockets that exist only in the bound state — orthogonal methods (ABPP, biochemical assay) remain necessary.

### 14a.4 Bioorthogonal labeling kinetics — matching timescales

Click chemistry is fast, but metabolic incorporation is slow — overall labeling efficiency is set by the slower step. Worked SPAAC example:

- **Metabolic step:** cells fed peracetylated N-azidoacetylmannosamine (perAc4ManNAz, 50 μM, 48 h) incorporate azide-modified sialic acid (SiaNAz) into glycans. Reported incorporation is typically ~10–50% of total sialic acids (unverified, cell-type dependent). If incorporation follows pseudo-first-order saturation with k_obs ≈ 0.02 h⁻¹, t1/2 ≈ 35 h → after 48 h, fraction of plateau = 1 − e^(−0.96) ≈ 62%; extending to 72 h gives ~76% — diminishing returns explain why 48–72 h labeling is standard.
- **Click step:** cell-surface azides are then reacted with a dibenzocyclooctyne (DIBO/DIFO) fluorophore or biotin reagent. SPAAC second-order rate constants are ~0.2–1 M⁻¹ s⁻¹ for strained cyclooctynes (unverified literature range; much slower than CuAAC but copper-free for live cells). At [reagent] = 10 μM, k_obs = k·[reagent] ≈ 10⁻⁵–10⁻⁶ s⁻¹ → t1/2 ≈ 8–19 h — too slow for routine use, which is why experiments use ~50–100 μM reagent (k_obs ~10⁻⁴ s⁻¹ → t1/2 ~2 h) or label for several hours.

The quantitative lesson: the metabolic step (days) dominates the overall timescale while the click step (hours) is nearly quantitative for surface glycans but slower for intracellular azides. Practical fixes match reagent kinetics to biology — more strained reagents (e.g., bicyclo[6.1.0]nonyne/BCN), higher reagent concentration, or faster bioorthogonal pairs such as tetrazine ligation with trans-cyclooctene (k ~ 1–10 M⁻¹ s⁻¹, used for in vivo pretargeting). Slow bioorthogonal reactions are acceptable for stable metabolic labels but fail for transient signals — reagent choice is a kinetic-matching problem, not just a chemoselectivity one.

### 14a.5 Case study — native MS ligand-binding stoichiometry

Native (non-denaturing) mass spectrometry preserves noncovalent complexes into the gas phase, so ligand binding appears as discrete mass shifts:

Worked example — a 38,420 Da kinase (average mass) titrated with a 487.3 Da ligand:

- 1:1 complex expected at 38,420 + 487.3 = 38,907.3 Da; 2:1 complex at 39,394.6 Da. Common Na⁺/K⁺ adducts (+22.99/+38.96 Da) complicate naive mass assignment — high-resolution instruments are needed to resolve the adduct envelope.
- At [L] = 10 μM the spectrum shows peaks at apo, +1L, and +2L with intensity ratio ≈ 1 : 2.3 : 0.7 → populations ∝ intensities (assuming similar ionization) → bound fractions → apparent Kd via a 1:1 binding isotherm fit. The +2L peak directly demonstrates two binding sites; comparing its intensity to the square of the +1L intensity reveals cooperativity (deviation from statistical binding = positive or negative cooperativity).

Titration series ([L] = 0.1, 1, 10, 100 μM) yields a binding curve in the gas phase — Kd values typically agree with solution ITC within ~2–10×, with the caveat that gas-phase dissociation during ionization/desolvination can *overestimate* Kd (complexes weaken in vacuum); gentle source conditions (low collision energy, nano-ESI) minimize this. Native MS uniquely reports stoichiometry, cooperativity, and oligomeric state in one experiment — used for fragment screening (weak μM–mM binders detected by intensity shift), PROTAC ternary-complex verification, and antibody–antigen complex characterization.

### 14a.6 Case study — click-enabled target identification: pulldown enrichment arithmetic

Activity-based or affinity probes bearing a bioorthogonal handle (azide/alkyne, DBCO/alkyne) are used to fish out their protein targets from lysate, then identify them by LC-MS/MS. The quantitative readout is enrichment:

Worked example — a 2 h pulldown of a probe-treated lysate vs a DMSO-vehicle control, both clicked to biotin-alkyne resin and analyzed by label-free MS:

    Protein            Vehicle intensity   Probe intensity   Enrichment (FC)
    Target X           12,000              480,000           40×
    Off-target Y       200,000             220,000           1.1×
    Background Z       50,000              55,000            1.1×

- Target X shows 40× enrichment — the signature of specific capture; statistical significance via t-test/permutation across replicates plus BH-FDR across the proteome.
- Off-target Y at 1.1× is within run-to-run variance (typical LFQ CV ~10–20%) → dismissed.
- The discriminating metric is *enrichment ratio vs abundance*: a highly abundant protein needs proportionally larger FC to be meaningful, which is why SAINT (Significance Analysis of Interactome) scores combine FC, reproducibility across replicates, and spectral counts rather than FC alone.

Two quantitative cautions: (i) **stoichiometry** — if the probe engages target X covalently at ~90% occupancy (§14a.2) but X is only ~1% of total lysate protein, the pulldown still works because the resin concentrates the bound fraction; pulldown sensitivity is set by probe occupancy × protein abundance × MS detection limit, not by affinity alone. (ii) **click efficiency** — incomplete labeling (§14a.4 kinetics) proportionally reduces pulldown yield; a 50% click gives a 2× weaker enrichment but unchanged *ratio*, which is why enrichment (not absolute intensity) is the robust metric. Negative controls are mandatory: a catalytically dead probe (e.g., FP-biotin with the reactive group blocked, or a non-binding warhead analog) should show ~1× enrichment for all proteins — any protein enriched by the dead probe is a resin/artifact binder, not a target. This control logic is the same convergence-of-evidence principle as §10a, applied at the pulldown step.

### 14a.7 Worked example — selectivity window arithmetic for covalent inhibitors

For a covalent inhibitor, the relevant selectivity question is not "does it bind the target" but "at what concentration does it engage off-targets" — a dose–occupancy calculation:

Worked example — inhibitor with kinact/KI = 10⁶ M⁻¹ s⁻¹ for target X (cellular resynthesis t1/2 ~24 h) and kinact/KI = 10⁴ M⁻¹ s⁻¹ for the nearest off-target Y (resynthesis t1/2 ~8 h). In the linear regime ([I] << KI), kobs = (kinact/KI)·[I]; at [I] = 100 nM = 10⁻⁷ M:

- kobs(X) = 10⁶ × 10⁻⁷ = 0.1 s⁻¹ → enzyme inactivation t1/2 = ln2/kobs ≈ 6.9 s — essentially instant; target X is knocked out many times over within the 4-h exposure window (values chosen to make the arithmetic transparent; real kinact/KI values vary by orders of magnitude).
- kobs(Y) = 10⁴ × 10⁻⁷ = 10⁻³ s⁻¹ → inactivation t1/2 ≈ 693 s ≈ 11.6 min → over 4 h, Y activity decays to e^(−0.001×14400) = e^(−14.4) ≈ 6×10⁻⁷ — also fully inactivated.

Corrected logic — the selectivity window comes from *resynthesis*: even if both enzymes are inactivated, the phenotypic consequence depends on the fraction of total enzyme activity lost over the dosing interval, weighted by each protein's resynthesis rate. Target X with t1/2(protein) = 24 h recovers slowly → sustained pharmacology; off-target Y with t1/2 = 8 h resynthesizes 3× faster → partial recovery between doses. The selectivity metric is therefore kinact/KI ratio (100× here) *modified by* resynthesis rates — a 100-fold biochemical selectivity can erode to ~30-fold effective selectivity when the off-target turns over faster, and widen if the target is long-lived. This is why proteomics (which off-targets get engaged at all) and PK/PD modeling (how long engagement persists vs resynthesis) must be combined — a purely biochemical selectivity ratio overstates cellular selectivity for fast-turnover off-targets and understates it for stable ones. The same occupancy-vs-resynthesis logic underlies PROTAC design (§7.3): degradation selectivity depends on ternary-complex formation *and* target resynthesis rate.

## 15. Glossary

- **ABPP** — activity-based protein profiling; covalent probes labeling active enzymes.
- **isoTOP-ABPP** — isotopic tagging quantitative ABPP for dose–response target engagement.
- **Covalent inhibitor** — irreversibly (or reversibly) bonds to target protein.
- **Mechanism-based inhibitor** — activated by target enzyme's catalytic machinery before covalent inactivation ("suicide inhibitor").
- **Warhead** — electrophilic group forming covalent bond with nucleophilic residue.
- **kinact/KI** — second-order inactivation rate constant (M⁻¹ s⁻¹); selectivity metric.
- **TCI** — targeted covalent inhibitor; designed covalent drug.
- **PROTAC** — proteolysis-targeting chimera; bifunctional degrader.
- **Molecular glue** — small molecule inducing protein–E3 ligase interaction.
- **Click chemistry** — bioorthogonal fast reactions (CuAAC, SPAAC, tetrazine ligation).
- **Bioorthogonal** — reaction compatible with living systems.
- **CETSA** — cellular thermal shift assay; measures target engagement via thermal stabilization.
- **TPP** — thermal proteome profiling; proteome-wide CETSA.
- **TMT/iTRAQ** — isobaric tandem mass tags for multiplexed quantitation.
- **SILAC** — stable isotope labeling by amino acids in cell culture.
- **DIA/SWATH** — data-independent acquisition mass spectrometry.
- **FDR** — false discovery rate; statistical threshold for peptide/protein identifications.
- **Ligandability** — propensity of a protein site to bind a drug-like molecule.
- **Cysteinome** — the set of ligandable cysteines in the proteome.
- **Photoaffinity probe** — photoreactive ligand for covalent target mapping.
- **Affinity probe** — reversible ligand with reporter tag for pull-down.

## 16. Major Equations

    kobs = kinact[I]/(KI + [I])              (irreversible inhibition)
    kinact/KI — second-order inactivation constant (M⁻¹ s⁻¹)
    koff = Kd·kon; τ = 1/koff                (reversible binding kinetics)
    ΔG° = RT ln Kd                            (binding free energy)
    CuAAC: R–N3 + HC≡C–R′ → triazole          (click chemistry)
    SPAAC: strained cyclooctyne + azide → triazole (no Cu)
    Tetrazine + strained alkene → pyridazine   (inverse-electron-demand Diels–Alder)
    Reporter-ion ratios for TMT/iTRAQ quantitation
    BH-FDR: q = p·m/rank                      (multiple-testing correction)
    MS intensity ∝ peptide abundance          (label-free quantitation approximation)
    Residence time τ = 1/koff                 (covalent and noncovalent)

## 17. Bibliography (representative)

- Cravatt, B. F. et al. "Activity-based protein profiling: the serine hydrolases." *PNAS* 2001; "Activity-based protein profiling." *Nat. Biotechnol.* 34:659–665 (2016).
- Weerapana, E. et al. "Quantitative reactivity profiling predicts functional cysteines in the proteome." *Nature* 471:230–234 (2011).
- Sharpless, K. B. "Click chemistry." *Angew. Chem. Int. Ed.* 41:2596–2612 (2002).
- Bertozzi, C. R. "Bioorthogonal chemistry." *Bioconjugate Chem.* 22:1870–1885 (2011).
- Szychowski, J. et al. "Target identification and mechanism of action of vimpidine." *ACS Chem. Biol.* 5:50–62 (2010) (isoTOP-ABPP).
- Arrowsmith, C. H. et al. "The Toronto recommendations on chemical probes." *Nat. Chem. Biol.* 11:521–523 (2015).
- Bondeson, D. P. et al. "Catalytic in vivo protein degradation by small-molecule PROTACs." *Nat. Chem. Biol.* 11:611–617 (2015).
- Békés, M. et al. molecular glues reviews (*Nat. Rev. Drug Discov.*).
- Zeng, X. et al. KRAS G12C covalent inhibitors (sotorasib/adagrasib) — *N. Engl. J. Med.* 2021.
- Martinez Molina, D. et al. "Monitoring drug target engagement in cells and tissues using the cellular thermal shift assay." *Science* 341:84–87 (2013) (CETSA).
- Gillingham, D. et al. DIA-MS reviews; Gillet, L. C. et al. "Targeted data extraction of the MS/MS spectra generated by DIA." *Mol. Cell. Proteomics* 11:O111.016717 (2012) (SWATH).
- Chemical Probes Portal (https://www.chemicalprobes.org).
- UniProt/Swiss-Prot for protein annotations; PRIDE/ProteomeXchange for data deposition.
