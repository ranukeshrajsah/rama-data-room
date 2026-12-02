---
title: "D082 — Metabolic Chemistry and Metabolomics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D082_metabolic_chemistry_metabolomics.md
document_type: document
last_reviewed: 2026-11-24
---
# D082 — Metabolic Chemistry and Metabolomics
- Domain ID: D082
- Department: XVII — Specialized Biological and Medical Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: Q
- Updated: 2026-11-24 (v0.4 expansion: added §12a quantitative worked examples and case studies — Cori-cycle ATP cost, adenylate energy charge, ¹³C mass-isotopomer lactate arithmetic, PKU flux-rerouting case, homocysteine one-carbon bookkeeping)
- Status: draft
- Cross-references: D031 (Biochemistry), D032 (Chemical Biology), D035 (Bioanalytical/Chemical Biology), D046 (Computational Chemistry), D083 (Structural Biology), D084 (Chemical Genetics/Proteomics), D086 (Mass Spectrometry), D087 (NMR), D088 (IR/Raman/UV-Vis), D093/D085 (Safety/Toxicology)

## 1. Definition and Scope

Metabolic chemistry is the study of the network of enzyme-catalyzed chemical reactions — metabolism — by which cells and organisms interconvert energy, carbon skeletons, and nitrogen/ sulfur/phosphorus-containing building blocks. Metabolomics is the large-scale, quantitative measurement of the small-molecule complement of a biological system (the metabolome) and the statistical/computational analysis of how metabolite profiles change with genotype, environment, disease state, or perturbation.

This treatise covers: central carbon metabolism (glycolysis, gluconeogenesis, the tricarboxylic acid cycle, oxidative phosphorylation, pentose phosphate pathway, glycogen metabolism); nitrogen metabolism (amino-acid catabolism, urea cycle, purine/pyrimidine metabolism); lipid metabolism (β-oxidation, ketogenesis, lipogenesis); metabolic integration and regulation (allosteric control, hormones, the fed/fasted state); bioenergetics and thermodynamic bookkeeping (ΔG°′, substrate-level vs oxidative phosphorylation); metabolic diseases as chemistry (diabetes, inborn errors of metabolism); and the metabolomics workflow (sample preparation, analytical platforms LC-MS/MS, GC-MS, NMR, CE-MS; untargeted vs targeted analysis; multivariate statistics; pathway enrichment; the Metabolomics Standards Initiative). Detailed enzyme mechanisms for each step are cross-referenced to D081; detailed analytical methods to D021–D025 and D086–D090.

## 2. Historical Development

- **1780s–1830s — early metabolic chemistry.** Lavoisier established respiration as slow combustion; Liebig distinguished proteins/carbohydrates/fats as dietary classes; Schwann discovered pepsin (1836), extending enzyme concepts to digestion.
- **1897–1907 — Buchmann's zymase, Embden–Meyerhof pathway.** Eduard Buchner's cell-free fermentation (1897); Harden and Young's cofactor discovery (ATP initially "zymophosphate," cozymase = NAD+); Embden, Meyerhof, Parnass and colleagues mapped glycolysis step-by-step through isotopic tracer work (Warburg manometry, 1920s–30s).
- **1930s — the TCA cycle.** Hans Krebs and Kurt Henseleit described the citric acid cycle (1937) using tissue-slice manometry; later confirmed by isotopic labeling (¹⁴C by Krebs, and stable isotopes by others). Oxaloacetate was identified as catalytic.
- **1940s — oxidative phosphorylation.** Keilin rediscovered cytochromes (1925, confirmed 1950s); Mitchell's chemiosmotic hypothesis (1961) postulated the proton-motive force; Boyer, Slater, and others established ATP synthase mechanism (binding-change mechanism, 1990s–2000s, Nobel Prizes 1978/1997/2019).
- **1940s–60s — one-carbon and nucleotide metabolism.** Beadle–Tatum, Horowitz; discovery of folate-dependent one-carbon metabolism; Kornberg's work on nucleotide biosynthesis.
- **1950s — isotopic tracer methods.** ¹³C NMR and ¹⁴C autoradiography became core tools; Katz and Randon first used ¹³C NMR in vivo (1970s); Shulman quantified glycogen synthesis via ¹³C NMR (1980s).
- **1990s–present — metabolomics.** Oliver et al. (1998) coined "metabolomics"; Fiehn, Wishart (HMDB), and others built spectral databases; LC-MS/MS and GC-MS platforms matured; the field now produces tens of thousands of annotated metabolites across species and conditions.

## 3. Mathematical and Physical Foundations

### 3.1 Thermodynamics of metabolism

All metabolic reactions are described by the transformed Gibbs free energy under biochemical standard conditions (pH 7, [Mg2+] ≈ 1 mM, [H2O] and pCO2 effectively constant), denoted ΔG°′. The relationship to equilibrium is

    ΔG = ΔG°′ + RT ln Q,    Q = Π a(products) / Π a(reactants)

and at equilibrium ΔG = 0, so K′_eq = exp(−ΔG°′/RT). ATP hydrolysis is the central energy currency:

    ATP + H2O → ADP + Pi + H+,    ΔG°′ ≈ −30.5 kJ mol⁻¹ (pH 7, ~37 °C, [Mg2+] ~1 mM; literature values range −29 to −33 kJ/mol, use condition-specific values)

The actual free energy of ATP hydrolysis in cells is far more negative (−50 to −65 kJ mol⁻¹) because the mass-action ratio [ATP]/([ADP][Pi]) is far from equilibrium:

    ΔG_ATP = ΔG°′ + RT ln([ADP][Pi]/[ATP])  ≈ −55 kJ mol⁻¹ (typical cell)

This makes ATP hydrolysis effectively irreversible in vivo — a design principle: energy-coupled reactions are driven by coupling, not equilibrium.

### 3.2 Stoichiometry and flux balance

A metabolic network is a directed graph of reactions. For each metabolite i, steady-state requires

    Σ_j S_ij v_j = 0   (no accumulation)

where S_ij is the stoichiometric coefficient of metabolite i in reaction j and v_j is flux. Flux-balance analysis (FBA) adds the objective function (e.g., maximize biomass) and linear constraints on capacities. This formalism — essentially linear programming on the stoichiometric matrix — predicts growth phenotypes, essential genes, and minimal media. Elementary mode analysis and thermodynamic feasibility (ΔG < 0 constraint, ΔG = ΔG°′ + RT ln Q) extend FBA to include regulation.

### 3.3 Energetic bookkeeping

The free-energy efficiency of glucose oxidation can be computed exactly:

    C6H12O6 + 6 O2 → 6 CO2 + 6 H2O    ΔG°′ ≈ −2870 kJ mol⁻¹ (combustion free energy; ΔH ≈ −2800 kJ/mol)

The cell captures this in ATP/GTP. Per mole glucose through glycolysis + TCA + oxidative phosphorylation, the modern consensus yields ~30–32 ATP (P/O ≈ 2.5 for NADH, ~1.5 for FADH2; values vary by shuttle and assumptions — textbook older values 36–38 ATP are outdated). Efficiency is ~30–40% of combustion energy captured as ATP, the rest dissipated as heat.

## 4. Central Carbon Metabolism — Detailed Chemistry

### 4.1 Glycolysis (Embden–Meyerhof pathway)

Cytosolic pathway converting glucose to pyruvate, yielding net 2 ATP + 2 NADH per glucose. All steps are isomerizations, phosphorylations, or aldol/cleavage reactions.

**Energy-investment phase (steps 1–5):**

1. Hexokinase/glucokinase: glucose + ATP → glucose-6-phosphate + ADP. ΔG°′ ≈ −17 kJ/mol (irreversible). Mg2+-dependent; hexokinase inhibited by glucose-6-phosphate (feedback).
2. Phosphoglucose isomerase: G6P ⇌ fructose-6-phosphate (aldose→ketose).
3. Phosphofructokinase-1 (PFK-1, EC 2.7.1.11): F6P + ATP → fructose-1,6-bisphosphate + ADP + H+. ΔG°′ ≈ −14 to −18 kJ/mol — the committed, rate-limiting step; strongly allosterically regulated (activated by AMP, fructose-2,6-bisphosphate, Pi; inhibited by ATP, citrate). PFK-1 is the single most important regulatory enzyme of glycolysis.
4. Aldolase (EC 4.1.2.13): F1,6BP ⇌ DHAP + G3P via a Schiff-base/enamine mechanism (class I) or Zn2+-dependent (class II).
5. Triose-phosphate isomerase: DHAP ⇌ G3P. kcat/Km ~10⁹ M⁻¹ s⁻¹ — the fastest enzyme known (perfect enzyme).

**Payoff phase (steps 6–10):**

6. Glyceraldehyde-3-phosphate dehydrogenase (GAPDH, EC 1.2.1.12): G3P + Pi + NAD+ → 1,3-bisphosphoglycerate + NADH + H+. Mechanism: thioester acyl-enzyme intermediate (Cys149), hydride transfer to NAD+. ΔG°′ ≈ +6 kJ/mol (near equilibrium — driven by step 7).
7. Phosphoglycerate kinase (EC 2.7.2.3): 1,3BPG + ADP → 3-phosphoglycerate + ATP. ΔG°′ ≈ −18.5 kJ/mol — substrate-level phosphorylation, essentially irreversible.
8. Phosphoglycerate mutase: 3PG → 2PG via a bisphosphorylated His intermediate.
9. Enolase: 2PG → phosphoenolpyruvate + H2O. ΔG°′ ≈ +1.6 kJ/mol; requires Mg2+.
10. Pyruvate kinase (EC 2.7.1.40): PEP + ADP → pyruvate + ATP. ΔG°′ ≈ −30 kJ/mol — second irreversible step; allosterically activated by F1,6BP (feed-forward) and inhibited by ATP/alanine.

**Net equation (balanced):**

    C6H12O6 + 2 NAD+ + 2 ADP + 2 Pi → 2 CH3COCOO− (pyruvate) + 2 NADH + 2 ATP + 2 H+ + 2 H2O

(Atoms balance: glucose C6H12O6 + 2 NAD+ + 2 ADP3− + 2 HPO4²− → 2 pyruvate− + 2 NADH + 2 ATP4− + 2 H+ + 2 H2O; phosphate/adenine bookkeeping omitted for clarity — the standard textbook statement is "net 2 ATP + 2 NADH + 2 pyruvate".)

### 4.2 Gluconeogenesis

The reverse of glycolysis for glucose synthesis (liver, kidney cortex), using the same cytosolic enzymes for the reversible steps but bypassing the three irreversible steps:

- **Pyruvate carboxylase** (EC 6.4.1.1, mitochondrial): pyruvate + HCO3− + ATP → oxaloacetate + ADP + Pi. Biotin-dependent carboxylation; activated by acetyl-CoA.
- **PEP carboxykinase** (EC 4.1.1.32/49): OAA + GTP → PEP + GDP + CO2.
- **Fructose-1,6-bisphosphatase** (EC 3.1.3.11): F1,6BP + H2O → F6P + Pi.
- **Glucose-6-phosphatase** (EC 3.1.3.9, ER membrane): G6P + H2O → glucose + Pi — the only enzyme unique to gluconeogenesis's irreversible step; absent in muscle, present in liver/kidney.

Net cost: 6 ATP equivalents (4 ATP + 2 GTP) per glucose synthesized.

### 4.3 Tricarboxylic acid (Krebs) cycle

Mitochondrial matrix pathway oxidizing acetyl-CoA to CO2, generating NADH, FADH2, and GTP. The cycle is catalytic: oxaloacetate is regenerated.

**Eight steps:**

1. **Citrate synthase** (EC 2.3.3.1): acetyl-CoA + OAA + H2O → citrate + CoA + H+. ΔG°′ ≈ −32 kJ/mol (essentially irreversible); ordered ternary mechanism.
2. **Aconitase** (EC 4.2.1.3): citrate ⇌ isocitrate via cis-aconitate; [4Fe-4S] cluster; dehydration–hydration.
3. **Isocitrate dehydrogenase** (EC 1.1.1.42): isocitrate + NAD+ → α-ketoglutarate + CO2 + NADH + H+. ΔG°′ ≈ −8 kJ/mol; rate-regulated.
4. **α-Ketoglutarate dehydrogenase complex** (EC 1.2.4.2): α-KG + CoA + NAD+ → succinyl-CoA + CO2 + NADH + H+. ΔG°′ ≈ −50 kJ/mol; multi-enzyme complex (like PDH), TPP/lipoamide/FAD/NAD+ cofactors.
5. **Succinyl-CoA synthetase** (EC 6.2.1.4/5): succinyl-CoA + Pi + GDP ⇌ succinate + CoA + GTP — substrate-level phosphorylation (GTP, convertible to ATP via nucleoside diphosphate kinase: GTP + ADP ⇌ GDP + ATP).
6. **Succinate dehydrogenase** (EC 1.3.4.1, complex II): succinate + FAD → fumarate + FADH2. Integral membrane protein; FADH2 feeds Q directly (no proton pumping).
7. **Fumarase** (EC 4.2.1.2): fumarate + H2O → malate. Hydration via trans-alkene mechanism; kcat/Km ~10⁸ — near-perfect enzyme.
8. **Malate dehydrogenase** (EC 1.1.1.37): malate + NAD+ → OAA + NADH + H+. ΔG°′ ≈ +29 kJ/mol — unfavorable, pulled by citrate synthase and NADH reoxidation.

**Net per acetyl-CoA:**

    CH3CO-CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O → 2 CO2 + CoA + 3 NADH + 3 H+ + FADH2 + GTP

Atom balance check: acetyl-CoA contributes C2H3O− (as CH3CO−) + CoA; products: 2 CO2 accounts for 2 C, 4 O; water provides O/H; CoA-S-CH3CO hydrolyzes releasing CoA-SH. Standard textbook net equation is well established.

**Regulation:** isocitrate dehydrogenase and α-KGDH inhibited by NADH and ATP, activated by ADP/Ca2+; citrate synthase inhibited by ATP, NADH, succinyl-CoA; pyruvate dehydrogenase (entry point) inhibited by phosphorylation (PDH kinase) and by NADH/acetyl-CoA product inhibition, activated by Ca2+ and pyruvate.

### 4.4 Pyruvate dehydrogenase complex

Links glycolysis to TCA: pyruvate + CoA + NAD+ → acetyl-CoA + CO2 + NADH + H+ (ΔG°′ ≈ −33 kJ/mol). Five cofactors across three enzymes (E1 pyruvate dehydrogenase: TPP; E2 dihydrolipoyl transacetylase: lipoamide, CoA; E3 dihydrolipoyl dehydrogenase: FAD, NAD+). Regulated by phosphorylation (inactivation) and Ca2+/insulin (activation via phosphatase). Deficiency causes lactic acidosis — a primary inborn error.

### 4.5 Oxidative phosphorylation

Electron transport chain (ETC) and ATP synthase (complex V) in the inner mitochondrial membrane:

**Complexes:**

- **Complex I (NADH:ubiquinone oxidoreductase)**: NADH + H+ + Q → NAD+ + QH2. Pumps 4 H+ per NADH. ~45 subunits, contains FMN and 8–9 Fe-S clusters.
- **Complex II (succinate dehydrogenase)**: succinate + Q → fumarate + QH2. No proton pumping (FAD-linked, feeds electrons directly to Q).
- **Complex III (cytochrome bc1)**: QH2 + 2 cyt c(ox) + 2 H+ → Q + 2 cyt c(red) + 4 H+. Q-cycle: for every 2 electrons passed to cytochrome c, 4 H+ are released to the intermembrane space per QH2 oxidized (one QH2's worth pumped effectively twice via the Q-cycle mechanism).
- **Complex IV (cytochrome c oxidase)**: 4 cyt c(red) + O2 + 8 H+(matrix) → 4 cyt c(ox) + 2 H2O + 4 H+(intermembrane space). Pumps 2 H+ per 2e− directly plus translocates charge; overall ~4 H+/2e− pumped plus 2 H+ consumed in water formation per O (total proton-motive accounting: ~10 H+ translocated per NADH, ~6 per FADH2).

Overall redox chemistry:

    NADH + H+ + ½ O2 → NAD+ + H2O    (ΔG°′ ≈ −220 kJ/mol per NADH)
    FADH2 + ½ O2 → FAD + H2O         (ΔG°′ ≈ −160 kJ/mol per FADH2)

**ATP synthase** (F1Fo): the Fo rotor uses the proton-motive force; ~3-4 H+/ATP for transport + synthesis (c-ring stoichiometry: mammalian c-ring has 8 subunits → 8/3 ≈ 2.7 H+/ATP for rotation, plus 1 H+ for Pi/H+ symport ≈ 3.7-4 H+/ATP total accounting varies by textbook). P/O ratios: ~2.5 ATP per NADH, ~1.5 per FADH2 are the modern consensus values (older texts cite 3 and 2; the difference is proton-per-ATP stoichiometry).

**Chemiosmotic equation (Mitchell):**

    Δp = Δψ − (2.303RT/F)·ΔpH     (proton-motive force, in mV or V)

Typical mitochondrial Δp ≈ 150–200 mV; ~200 kJ/mol available per NADH. ATP synthesis:

    ADP + Pi + n H+(in) → ATP + H2O + n H+(out)

Uncouplers (DNP, FCCP, thermogenin/UCP1 in brown fat) dissipate Δp as heat without ATP synthesis — the molecular basis of "uncoupling" and of the safety profile of some rodenticides.

### 4.6 Pentose phosphate pathway

Cytosolic, parallel to glycolysis at G6P. Oxidative phase generates 2 NADPH + CO2 per G6P (via glucose-6-phosphate dehydrogenase, EC 1.1.1.49, rate-limiting and inhibited by NADPH):

    3 G6P + 6 NADP+ → 2 F6P + G3P + 6 NADPH + 3 CO2 + 6 H+

(the nonoxidative phase rearranges pentoses via transketolase/transaldolase). NADPH is the reductant for reductive biosynthesis (fatty-acid synthesis), glutathione reduction (glutathione reductase: GSSG + NADPH + H+ → 2 GSH + NADP+), and NADPH oxidase (phagocyte respiratory burst).

### 4.7 Glycogen metabolism

- **Glycogenesis**: glucose-1-phosphate → UDP-glucose (UDP-glucose pyrophosphorylase) → glycogen synthase adds α(1→4) glucosyl units; branching enzyme adds α(1→6) every ~8–12 residues. Glycogen synthase is activated by dephosphorylation (insulin → PP1) and inhibited by phosphorylation (epinephrine → PKA → phosphorylase kinase).
- **Glycogenolysis**: glycogen phosphorylase releases glucose-1-phosphate from nonreducing ends; debranching enzyme handles α(1→6) branches (transferase + glucosidase activities). Phosphoglucomutase converts G1P → G6P.
- Liver glycogen maintains blood glucose; muscle glycogen fuels glycolysis locally.
- **Glycogen storage diseases** (von Gierke/GSD I: glucose-6-phosphatase deficiency; Pompe/GSD II: acid α-glucosidase deficiency; Cori/GSD III: debranching enzyme deficiency; McArdle/GSD V: muscle phosphorylase deficiency) are canonical inborn errors revealing pathway structure.

## 5. Nitrogen and One-Carbon Metabolism

### 5.1 Amino-acid catabolism

All 20 amino acids are degraded to TCA intermediates or pyruvate. Key chemistry:

- **Transamination**: α-amino acids + α-ketoglutarate ⇌ glutamate + corresponding α-keto acid, catalyzed by PLP-dependent aminotransferases (EC 2.6.x). The PLP Schiff-base mechanism transfers the amino group as a ketimine.
- **Oxidative deamination**: glutamate + NAD(P)+ + H2O → α-KG + NH4+ + NAD(P)H + H+ (glutamate dehydrogenase, EC 1.4.1.x).
- **Urea cycle**: NH4+ + CO2 + aspartate + 3 ATP equivalents → urea + fumarate + 2 ADP + Pi + AMP... The overall stoichiometry (per urea):

      2 NH4+ + HCO3− + 3 ATP + 2 H2O + aspartate → urea + 2 ADP + 2 Pi + AMP + PPi + fumarate + ...

  (Standard textbook net: NH3 + CO2 + 3 ATP → urea + 2 ADP + Pi + AMP + PPi — forms vary in protonation state; see any biochemistry text for exact balance.) Five enzymes: CPS I (mitochondrial, rate-limiting, activated by N-acetylglutamate), OTC, ASS, ASL, arginase. Urea-cycle defects cause hyperammonemia — a medical emergency; treatment includes nitrogen-scavenging drugs (sodium phenylbutyrate → phenylacetylglutamine excretion).

### 5.2 Purine and pyrimidine biosynthesis

De novo purine synthesis assembles IMP on ribose-5-phosphate (PRPP) in 11 steps using glycine, glutamine, aspartate, folate one-carbon units, and CO2; de novo pyrimidine synthesis builds orotate from glutamine + CO2 + aspartate via dihydroorotate dehydrogenase (the target of leflunomide/teriflunomide, mitochondrial ubiquinone-dependent) and orotate phosphoribosyltransferase + orotidine-5′-phosphate decarboxylase (target of 5-fluorouracil→FdUMP, D083/D033 cross-ref). Salvage pathways (HGPRT, APRT, TK) recycle bases; HGPRT deficiency causes Lesch–Nyhan syndrome — the first "inborn error" mapped to a single enzyme defect and a landmark in biochemical genetics.

### 5.3 One-carbon metabolism and folate

Folate (tetrahydrofolate, THF) carries one-carbon units at oxidation states: 5,10-methylene-THF, 10-formyl-THF, 5-methyl-THF. Key enzymes: serine hydroxymethyltransferase (SHMT), methylenetetrahydrofolate reductase (MTHFR — common polymorphism C677T affects folate metabolism and homocysteine levels), methionine synthase (B12-dependent, converts homocysteine → methionine using 5-methyl-THF), thymidylate synthase (uses 5,10-methylene-THF → dTMP). Methotrexate inhibits DHFR; 5-fluorouracil inhibits thymidylate synthase via FdUMP — both are mechanism-based antimetabolites (D033/D034). Homocysteine is a cardiovascular risk marker; B12/folate/B6 deficiencies elevate it.

### 5.4 Lipid metabolism

- **β-Oxidation** (mitochondrial matrix): fatty acids activated to acyl-CoA (fatty-acyl-CoA synthetase, ATP→AMP+PPi), transported into matrix via the carnitine shuttle (CPT1 on outer membrane — inhibited by malonyl-CoA; CPT2 inner), then oxidized two carbons at a time through four reactions (acyl-CoA dehydrogenase → trans-Δ2-enoyl-CoA hydratase → L-3-hydroxyacyl-CoA dehydrogenase → thiolase). Net per cycle: 1 FADH2 + 1 NADH + 1 acetyl-CoA. Palmitate (C16) yields 8 acetyl-CoA + 7 NADH + 7 FADH2.
- **Ketogenesis** (liver mitochondria during fasting): acetyl-CoA → acetoacetate → β-hydroxybutyrate + acetone; HMG-CoA synthase/lyase pathway. Ketone bodies fuel brain/heart during starvation; diabetic ketoacidosis is pathologic accumulation (see D085).
- **Lipogenesis**: acetyl-CoA + CO2 → malonyl-CoA (acetyl-CoA carboxylase, biotin-dependent, activated by citrate/inactive by palmitoyl-CoA and glucagon); malonyl-CoA + acetyl-CoA → palmitate via fatty-acid synthase (multifunctional homodimer with ACP domain; NADPH-dependent reductions). Insulin activates ACC via dephosphorylation.
- **Cholesterol biosynthesis**: ~30 steps from acetyl-CoA via HMG-CoA; rate-limiting HMG-CoA reductase (target of statins — the most prescribed drug class, see D033/D034); SREBP transcriptional regulation.

### 5.5 Gluconeogenic/lipogenic integration

Fed state (high insulin): glucose uptake (GLUT4 translocation), glycolysis, glycogen synthesis, lipogenesis, protein synthesis. Fasted state (high glucagon/epinephrine): glycogenolysis, gluconeogenesis, lipolysis, ketogenesis, protein catabolism. The switch is orchestrated by phosphorylation state (insulin → PP1 dephosphorylation activating ACC, glycogen synthase; glucagon/epinephrine → PKA phosphorylation activating hormone-sensitive lipase, phosphorylase kinase, inhibiting ACC). Metabolic syndrome/diabetes are failures of this switching logic (see D085 for toxicological aspects of metabolic disruptors).

## 6. Metabolomics — The Analytical Science

### 6.1 Definition and workflow

Metabolomics measures the complete small-molecule complement (typically < 1500 Da) of cells, tissues, biofluids, or organisms. The workflow:

1. **Study design** — cohort definition, confounder control, randomization, sample size estimation (power analysis for metabolite discovery).
2. **Sample collection & quenching** — rapid metabolism arrest (liquid N2, cold methanol) is critical; blood uses EDTA/heparin plasma or serum with immediate freezing; urine needs normalization (creatinine or specific gravity).
3. **Extraction** — protein precipitation (cold methanol/acetonitrile), liquid–liquid extraction, solid-phase extraction; choice determines coverage class.
4. **Analytical measurement** — LC-MS/MS (most common), GC-MS (volatile/derivatized), CE-MS, NMR.
5. **Data processing** — peak picking, alignment, normalization, feature extraction; annotation via MS/MS spectral libraries and retention-time prediction.
6. **Statistical analysis** — unsupervised (PCA, PLS-DA, hierarchical clustering), supervised (OPLS-DA, random forests, SVM), pathway enrichment.
7. **Validation** — orthogonal confirmation (targeted assays, authentic standards), biological replication, external cohort.

### 6.2 Analytical platforms

- **LC-MS/MS** — reversed-phase C18 (lipids, xenobiotics), HILIC (polar metabolites), ion-pairing; high-resolution MS (Orbitrap, TOF) for accurate mass; MS/MS for structure. Sensitivity: femtomole–attomole; dynamic range >10⁴.
- **GC-MS** — requires derivatization (silylation, methoximation) for polar metabolites; EI or CI ionization; excellent for sugars, amino acids, organic acids; spectral libraries (NIST, FiehnLib) enable annotation.
- **NMR** — ¹H, ¹³C, ²H; non-destructive, quantitative without calibration curves, but lower sensitivity (μM–mM) than MS; ideal for biofluids and in vivo/ex vivo studies; stable-isotope tracing (¹³C, ²H) measures fluxes directly.
- **CE-MS** — high resolution for charged metabolites (nucleotides, organic acids, peptides); low sample volume.

### 6.3 Coverage and annotation

The human metabolome is estimated at ~40,000–100,000+ small molecules (HMDB v5 lists >200,000 entries including xenobiotics; most are rare or exogenous). A single untargeted LC-MS run detects ~1,000–3,000 features, of which ~30–50% can be annotated to level 1–3 confidence. MSI (Metabolomics Standards Initiative) defines identification levels: Level 1 = confirmed by authentic standard (MS, RT, MS/MS); Level 2 = probable structure; Level 3 = putative class; Level 4 = unknown feature. Only ~5–10% of features reach Level 1 in typical untargeted studies — annotation remains the field's bottleneck.

### 6.4 Statistical methods

- **Preprocessing**: normalization (TIC, probabilistic quotient, median), log transformation, scaling (Pareto, unit variance), batch correction (ComBat, QC-RLSC).
- **Unsupervised**: PCA for variance structure; PLS-DA for supervised separation; scores plots show clustering by phenotype.
- **Feature selection**: VIP scores, fold-change, FDR-corrected p-values (Benjamini–Hochberg: q = p·m/rank).
- **Pathway analysis**: MSEA, GSEA-style metabolite set enrichment; topology-based (impacted pathways) using KEGG/Reactome.
- **Validation**: independent test set, permutation testing, ROC analysis, external cohort replication — mandatory for clinical claims.

### 6.5 Applications

- **Biomarker discovery** — cancer, cardiovascular disease, metabolic syndrome, neurodegeneration (e.g., TMAO as gut-microbiome-derived cardiovascular risk marker).
- **Drug metabolism and pharmacometabolomics** — identifying metabolic phenotypes predicting drug response (e.g., simvastatin myopathy risk via acylcarnitines — unverified specific panel).
- **Nutritional metabolomics** — dietary intake biomarkers (proline betaine for citrus, alkylresorcinols for whole grain).
- **Environmental/metabolic exposure** — xenobiotic metabolites, exposome studies.
- **Microbiome–host interactions** — short-chain fatty acids (acetate, propionate, butyrate) as fermentation products; tryptophan → indole derivatives.
- **Inborn errors of metabolism** — newborn screening (tandem MS for PKU, MSUD, MCAD deficiency, etc.) is a metabolomics application at population scale.

## 6a. Pathway Stoichiometry Tables

The following tables give complete step-by-step stoichiometry for the central pathways, suitable for atom/charge bookkeeping, flux modeling, and problem solving. Cofactor abbreviations: NAD+/NADH, NADP+/NADPH (oxidized/reduced nicotinamide adenine dinucleotide phosphate), FAD/FADH2, FMN, Q/QH2 (ubiquinone/ubiquinol), CoA (coenzyme A), Pi (inorganic phosphate), PPi (pyrophosphate), HCO3− (bicarbonate), TPP (thiamine pyrophosphate), PLP (pyridoxal phosphate), biotin. ATP-equivalents: NADH ≈ 2.5 ATP, FADH2/QH2 ≈ 1.5 ATP via OXPHOS (modern consensus values; see §3.3). ΔG°′ values are standard transformed values at pH 7, ~25–37 °C; literature values vary with conditions — treat as order-of-magnitude unless cited.

### 6a.1 Glycolysis — all ten steps

| Step | Enzyme (EC) | Reaction (balanced) | Cofactors | ΔG°′ (kJ/mol) |
|------|-------------|----------------------|-----------|----------------|
| 1 | Hexokinase (2.7.1.1) / glucokinase (2.7.1.2) | glucose + ATP → glucose-6-phosphate + ADP + H+ | Mg2+ | ≈ −17 (irreversible) |
| 2 | Phosphoglucose isomerase (5.3.1.9) | glucose-6-phosphate ⇌ fructose-6-phosphate | none | ≈ +1.7 (near eq.) |
| 3 | Phosphofructokinase-1 (2.7.1.11) | fructose-6-phosphate + ATP → fructose-1,6-bisphosphate + ADP + H+ | Mg2+ | ≈ −14 to −18 (irreversible, committed) |
| 4 | Aldolase (4.1.2.13) | fructose-1,6-bisphosphate ⇌ glyceraldehyde-3-phosphate + dihydroxyacetone phosphate | none (class II uses Zn2+) | ≈ +24 (unfavorable, pulled by step 5) |
| 5 | Triose-phosphate isomerase (5.3.1.1) | DHAP ⇌ G3P | none | ≈ +7.9 |
| 6 | GAPDH (1.2.1.12) | G3P + Pi + NAD+ ⇌ 1,3-bisphosphoglycerate + NADH + H+ | NAD+, Pi | ≈ +6.3 (near eq.) |
| 7 | Phosphoglycerate kinase (2.7.2.3) | 1,3-BPG + ADP ⇌ 3-phosphoglycerate + ATP | Mg2+ | ≈ −18.5 (irreversible) |
| 8 | Phosphoglycerate mutase (5.4.2.1) | 3-phosphoglycerate ⇌ 2-phosphoglycerate | bisphosphoglycerate cofactor | ≈ +4.4 |
| 9 | Enolase (4.2.1.11) | 2-phosphoglycerate ⇌ phosphoenolpyruvate + H2O | Mg2+ | ≈ +1.6 |
| 10 | Pyruvate kinase (2.7.1.40) | PEP + ADP → pyruvate + ATP | Mg2+, K+ | ≈ −30 (irreversible) |

**Balance check for the net reaction.** Summing steps 1–10 (aldolase cleaves F1,6BP into two triose phosphates, both of which pass through steps 6–10, hence the factor of 2):

    glucose + 2 NAD+ + 2 ADP + 2 Pi + 2 H+ → 2 pyruvate + 2 NADH + 2 H+ + 2 ATP + 2 H2O

In biochemical shorthand (ignoring adenine/nicotinamide bookkeeping and protons): glucose + 2 NAD+ + 2 ADP + 2 Pi → 2 pyruvate + 2 NADH + 2 ATP + 2 H2O. Carbon: 6 → 2×3 ✓. Phosphate: 2 Pi consumed, 2 ATP produced (net phosphate balance closed through the adenine pool). Energy: +2 ATP substrate-level, +2 NADH → +5 ATP via OXPHOS → total ≈ 7 ATP per glucose at the pyruvate stage.

### 6a.2 TCA cycle — all eight steps

| Step | Enzyme (EC) | Reaction (balanced) | Cofactors | ΔG°′ (kJ/mol) |
|------|-------------|----------------------|-----------|----------------|
| 1 | Citrate synthase (2.3.3.1) | acetyl-CoA + oxaloacetate + H2O → citrate + CoA + H+ | none | ≈ −32 (essentially irreversible) |
| 2 | Aconitase (4.2.1.3) | citrate ⇌ cis-aconitate + H2O ⇌ isocitrate | [4Fe-4S] | ≈ +5 (near eq.) |
| 3 | Isocitrate dehydrogenase (1.1.1.42) | isocitrate + NAD+ → α-ketoglutarate + CO2 + NADH + H+ | NAD+, Mn2+/Mg2+ | ≈ −8 |
| 4 | α-Ketoglutarate dehydrogenase (1.2.4.2) | α-ketoglutarate + CoA + NAD+ → succinyl-CoA + CO2 + NADH + H+ | TPP, lipoamide, FAD, NAD+ | ≈ −50 (irreversible) |
| 5 | Succinyl-CoA synthetase (6.2.1.4/5) | succinyl-CoA + Pi + GDP ⇌ succinate + CoA + GTP | Mg2+ | ≈ −4 (reversible; GTP→ATP via NDPK) |
| 6 | Succinate dehydrogenase (1.3.4.1) | succinate + FAD → fumarate + FADH2 (electrons to Q) | FAD, Q | ≈ 0 (near eq.) |
| 7 | Fumarase (4.2.1.2) | fumarate + H2O → L-malate | none | ≈ −4 |
| 8 | Malate dehydrogenase (1.1.1.37) | malate + NAD+ ⇌ oxaloacetate + NADH + H+ | NAD+ | ≈ +29 (unfavorable — pulled forward) |

**Net per acetyl-CoA (balanced):**

    CH3CO–S–CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O
        → 2 CO2 + CoA–SH + 3 NADH + 3 H+ + FADH2 + GTP

Check: carbon 2→2 CO2 ✓; the two carbons lost as CO2 come from isocitrate (step 3) and α-ketoglutarate (step 4); oxaloacetate is regenerated catalytically. Energy harvest per acetyl-CoA: 3 NADH (×2.5 = 7.5), 1 FADH2/QH2 (×1.5 = 1.5), 1 GTP (=1 ATP) → ≈10 ATP equivalents.

### 6a.3 Oxidative phosphorylation — electron/proton bookkeeping

| Complex | Reaction (simplified) | H+ translocated per 2e− |
|---------|------------------------|--------------------------|
| I (NADH:Q oxidoreductase) | NADH + H+ + Q → NAD+ + QH2 | 4 H+ |
| II (succinate:Q reductase) | succinate + Q → fumarate + QH2 | 0 |
| III (bc1, Q-cycle) | QH2 + 2 cyt c(ox) + 2 H+ → Q + 2 cyt c(red) + 4 H+ | 4 H+ |
| IV (cyt c oxidase) | 4 cyt c(red) + O2 + 8 H+(in) → 4 cyt c(ox) + 2 H2O + 4 H+(out) | 4 H+ pumped + 2 H+ consumed in water formation per O |
| V (ATP synthase) | ADP + Pi + n H+(in→out through Fo) → ATP + H2O | consumes pmf |

Per NADH (≈10 H+ translocated total): ~8/3 ≈ 2.7 H+/ATP for Fo rotation (mammalian c8 ring) + ~1 H+ for Pi/H+ symport ≈ ~3.7–4 H+/ATP → 10/3.8 ≈ 2.6–2.7 ATP; consensus P/O ≈ 2.5 accounts for proton leak and slip. Per FADH2 (enters at Q, bypassing complex I): ≈6 H+ → P/O ≈ 1.5–1.6.

### 6a.4 Urea cycle — five enzymes

| Step | Enzyme (EC, location) | Reaction | Energy cost |
|------|------------------------|----------|-------------|
| 1 | Carbamoyl phosphate synthetase I (6.3.4.16, mito matrix) | 2 ATP + NH4+ + HCO3− → carbamoyl phosphate + 2 ADP + Pi | 2 ATP (→ 2 ADP) |
| 2 | Ornithine transcarbamoylase (2.1.3.3, matrix) | carbamoyl-P + ornithine → citrulline | none |
| 3 | Argininosuccinate synthetase (6.3.4.5, cytosol) | citrulline + aspartate + ATP → argininosuccinate + AMP + PPi | 2 ATP equivalents |
| 4 | Argininosuccinate lyase (4.3.2.1, cytosol) | argininosuccinate → arginine + fumarate | none |
| 5 | Arginase (3.5.3.1, cytosol/liver) | arginine + H2O → urea + ornithine | none |
| — | Fumarase + malate dehydrogenase | fumarate → malate → OAA (replenishes TCA) | regenerates OAA |

Net per urea: NH4+ + aspartate-N + CO2(HCO3−) + 3 ATP → urea + fumarate + 2 ADP + Pi + AMP + PPi (protonation-state-dependent; textbook net ≈ 3 ATP equivalents). One N of urea comes from ammonia (via carbamoyl-P), the other from aspartate; fumarate returns to the TCA cycle — the cycle is therefore integrated with central carbon metabolism rather than a standalone pathway.

### 6a.5 β-Oxidation — per cycle and palmitate totals

Each β-oxidation cycle (4 reactions) on an acyl-CoA of length n:

    acyl-CoA(n) + FAD + NAD+ + CoA → acyl-CoA(n−2) + FADH2 + NADH + H+ + acetyl-CoA

Reactions: (i) acyl-CoA dehydrogenase (1.3.8.x) introduces trans-Δ2 double bond (FAD→FADH2, electrons to Q via ETF/ETF-QO); (ii) enoyl-CoA hydratase (4.2.1.x) adds water → L-3-hydroxyacyl-CoA; (iii) hydroxyacyl-CoA dehydrogenase (1.1.1.x) oxidizes to 3-ketoacyl-CoA (NAD+→NADH); (iv) thiolase (2.3.1.x) cleaves with CoA → acetyl-CoA + acyl-CoA(n−2).

For palmitate (C16): activation costs ATP→AMP+PPi (= 2 ATP equivalents), then 7 cycles yield 8 acetyl-CoA + 7 FADH2 + 7 NADH. Total energy: 8 acetyl-CoA → 8×10 = 80 ATP via TCA/OXPHOS; 7 NADH → 17.5; 7 FADH2 → 10.5; minus 2 activation → ≈106 ATP per palmitate (consensus ≈106–108; older texts cite ~129 with P/O 3/2).

Odd-chain fatty acids end in propionyl-CoA → methylmalonyl-CoA → succinyl-CoA (anaplerosis into TCA; requires B12-dependent methylmalonyl-CoA mutase — deficiency causes methylmalonic acidemia).

### 6a.6 Nucleotide biosynthesis — summary stoichiometry

**De novo purines (→ IMP, 11 steps)**: PRPP + glycine + glutamine + aspartate + formyl-THF + CO2 + ATP/GTP → IMP + ... Overall cost ≈ 7 ATP equivalents per IMP (commonly cited 6–7; exact count varies with cofactor bookkeeping — flag as approximate). IMP → AMP requires GTP; IMP → GMP requires ATP + NH3 — a reciprocal energy dependency ensuring balanced pools.

**De novo pyrimidines (→ UMP/CTP)**: glutamine + CO2 + ATP → carbamoyl-P; + aspartate → carbamoylaspartate → dihydroorotate (DHODH, membrane-bound, uses Q) → orotate → orotidine-5′-P (PRPP) → UMP → UDP → UTP → CTP (CTP synthetase: glutamine + ATP + UTP → CTP + ADP + Pi + glutamate).

**Salvage**: HGPRT salvages hypoxanthine/guanine → IMP/GMP (PRPP-dependent); APRT salvages adenine → AMP; TK salvages thymidine → dTMP. Lesch–Nyhan (HGPRT deficiency) shows the salvage pathway is essential for purine homeostasis in brain.

### 6a.7 Lipogenesis and cholesterol — cofactor ledger

Fatty-acid synthesis (cytosolic, NADPH-dependent): acetyl-CoA + HCO3− + ATP → malonyl-CoA + ADP + Pi (acetyl-CoA carboxylase, biotin-dependent); each malonyl-CoA condensation cycle consumes 2 NADPH + 2 H+ and releases CO2 (the carboxylation CO2 is catalytic — fixed by ACC, released on condensation). Palmitate (C16) synthesis requires 8 acetyl units, 14 NADPH, 14 H+, and ~7–8 ATP equivalents (primer activation); cholesterol biosynthesis (~30 steps) consumes ≈3 NADPH and ≈18 ATP equivalents per cholesterol (approximate, literature values vary); HMG-CoA reductase consumes 2 NADPH per mevalonate.

### 6a.8 Gluconeogenesis bypasses — the three irreversible steps revisited

| Bypass | Glycolytic step (irreversible) | Gluconeogenic enzyme(s) | Energy cost per glucose |
|--------|-------------------------------|--------------------------|--------------------------|
| Pyruvate → PEP | Pyruvate kinase (step 10) | Pyruvate carboxylase (6.4.1.1, mito; biotin; activated by acetyl-CoA) + PEP carboxykinase (4.1.1.32/49, uses GTP/ATP) | 2 ATP equivalents (1 ATP + 1 GTP) |
| F1,6BP → F6P | PFK-1 (step 3) | Fructose-1,6-bisphosphatase (3.1.3.11) | none (hydrolysis) |
| G6P → glucose | Hexokinase (step 1) | Glucose-6-phosphatase (3.1.3.9, ER membrane) | none (hydrolysis) |

Reversible steps shared with glycolysis run backward: PGK (3PG + ATP → 1,3-BPG + ADP), PGM, enolase, TPI, aldolase, PGI. Net gluconeogenic cost from pyruvate: 4 ATP + 2 GTP (=6 ATP equivalents) per glucose — versus glycolysis yielding 2 ATP, the cycle glucose → 2 pyruvate → glucose costs a net 4 ATP equivalents and is therefore effectively irreversible as a cycle (futile cycling is possible only under specific regulatory states, e.g., substrate cycling between F6P and F1,6BP amplifying signals at the cost of ATP).

### 6a.9 One-carbon/folate cycle — the THF ledger

THF carries one-carbon units at three oxidation states: 5,10-methylene-THF (most reduced), 5,10-methenyl-THF, 10-formyl-THF (most oxidized), and 5-methyl-THF (terminal methyl donor for methionine synthase). Key interconversions:

    serine + THF →(SHMT, PLP) glycine + 5,10-methylene-THF + H2O
    5,10-methylene-THF + NADP+ →(MTHFD) 5,10-methenyl-THF → 10-formyl-THF
    10-formyl-THF + GAR →(GAR transformylase) fTHF + formyl-GAR  (purine C2/C8)
    5,10-methylene-THF + dUMP →(thymidylate synthase) dTMP + DHF
    5-methyl-THF + homocysteine + B12 →(methionine synthase) methionine + THF
    DHF + NADPH →(DHFR) THF + NADP+

Folate is recycled catalytically; DHFR (target of methotrexate) and thymidylate synthase (target of 5-FU/FdUMP) are the two major drug targets of antimetabolite chemotherapy. MTHFR C677T polymorphism reduces enzyme activity (reported ~30–70% depending on genotype/assay — flag as literature-variable), raising homocysteine and lowering 5-methyl-THF — a pharmacogenomic example linking genotype to metabolic flux.

### 6a.10 Glycogen — synthesis vs degradation balance sheet

Glycogenesis per glucosyl unit: glucose-1-P + UTP → UDP-glucose + PPi (UDP-glucose pyrophosphorylase); UDP-glucose + glycogen(n) → glycogen(n+1) + UDP (glycogen synthase). Cost: 1 UTP (=1 ATP equivalent via nucleoside diphosphate kinase). Glycogenin primes the first ~8 residues. Branching enzyme creates α(1→6) every ~8–12 residues; debranching enzyme (transferase + α-1,6-glucosidase) is required for complete degradation — its absence (Cori disease/GSD III) causes abnormal glycogen structure.

Glycogenolysis per unit: glycogen(n) + Pi → glucose-1-P + glycogen(n−1) (glycogen phosphorylase); G1P → G6P (phosphoglucomutase). No ATP cost — phosphorolysis is energetically favorable; the G6P in liver is dephosphorylated (glucose-6-phosphatase) for export, bypassing PFK-1 so it cannot re-enter glycolysis in liver. Muscle lacks G6Pase → glycogen fuels local glycolysis.

## 6b. Worked Energetic and Flux Examples

**Example 1 — ΔG of a near-equilibrium glycolytic step.** For phosphoglucose isomerase, ΔG°′ ≈ +1.7 kJ mol⁻¹, so K′eq = exp(−1700/(8.314×310)) = exp(−0.659) ≈ 0.52 at 37 °C. In a hepatocyte with [G6P] = 0.5 mM and [F6P] = 1.0 mM, Q = [F6P]/[G6P] = 2.0 > K′eq → ΔG = ΔG°′ + RT ln Q = 1700 + (8.314×310)×ln(2.0) ≈ 1700 + 1785 ≈ +3.5 kJ/mol — slightly unfavorable, but step 3 (PFK-1, ΔG°′ ≈ −16 kJ/mol) pulls the triose pool forward, keeping the isomerase displaced from equilibrium. This is the general principle: near-equilibrium enzymes (ΔG°′ ≈ 0) are regulated by mass action; far-from-equilibrium enzymes (hexokinase, PFK-1, pyruvate kinase) are the committed, regulated steps.

**Example 2 — malate dehydrogenase pulling.** MDH has ΔG°′ ≈ +29 kJ/mol → K′eq ≈ exp(−29000/2577) ≈ 1.3×10⁻⁵ at 37 °C. For forward flux, Q = [OAA][NADH]/([malate][NAD+]) must stay below K′eq. With [malate] = 0.5 mM, [NAD+]/[NADH] = 100 (i.e., [NADH]/[NAD+] = 0.01): need [OAA]/[malate] < 1.3×10⁻⁵/0.01 = 1.3×10⁻³ → [OAA] < 0.65 μM. Physiological OAA is kept at sub-μM levels — the cycle works because OAA is consumed as fast as it is made, by citrate synthase (ΔG°′ ≈ −32 kJ/mol) and by transamination/anaplerotic drains.

**Example 3 — ATP yield per glucose (modern bookkeeping).** Glycolysis: +2 ATP (substrate-level) + 2 NADH (cytosolic). The 2 cytosolic NADH enter mitochondria via malate–aspartate shuttle (≈2.5 ATP each) → 5 ATP; or glycerol-3-phosphate shuttle (≈1.5 each) → 3 ATP. Pyruvate → acetyl-CoA: +2 NADH → 5 ATP. TCA per acetyl-CoA: 3 NADH (7.5) + 1 FADH2/QH2 (1.5) + 1 GTP (1.0) = 10 → ×2 = 20. Total (malate–aspartate): 2 + 5 + 5 + 20 = **32 ATP**; glycerol-3-P shuttle: 2 + 3 + 5 + 20 = **30 ATP**. Older textbooks' "36–38 ATP" used P/O = 3/2 and ignored shuttle cost — outdated.

**Example 4 — energy efficiency.** Glucose combustion ΔG°′ ≈ −2870 kJ/mol. Captured as 32 ATP: vs standard hydrolysis free energy (32 × 30.5 = 976 kJ/mol) efficiency ≈ 34%; vs cellular ΔG_ATP ≈ −50 to −55 kJ/mol (32 × ~52 ≈ 1660 kJ/mol) apparent "efficiency" ≈ 58%. The discrepancy is a bookkeeping convention: ATP is synthesized against a cellular phosphorylation potential far from equilibrium, so each ATP carries more usable free energy in vivo than ΔG°′ suggests. Textbooks typically quote ~30–40% vs ΔG°′.

**Example 5 — steady-state flux balance (FBA miniature).** For a toy network: glucose →(v1) G6P →(v2) lactate, with steady state requiring v1 = v2 for G6P (S·v = 0). If v1 is capped at 10 units and biomass requires 2 units of G6P diverted to (v3) a biomass precursor, then glucose uptake must be ≥12 units. This illustrates why FBA predicts essential genes: knocking out v3's enzyme doesn't change v1/v2 but eliminates biomass — the gene is essential under the objective function.

**Example 6 — ¹³C labeling logic (fluxomics primer).** Feeding [1-¹³C]glucose: glycolysis yields pyruvate labeled at C3 (methyl); PDH decarboxylates C1, so acetyl-CoA carries the label at its methyl carbon; citrate synthase condensation makes citrate prochiral — aconitase acts specifically on the arm derived from acetyl-CoA, so ¹³C appears in defined glutamate carbon positions measurable by ¹³C NMR. The positional labeling pattern is a fingerprint of pathway topology — the basis of ¹³C-MFA for quantifying fluxes (e.g., distinguishing glycolytic vs pentose-phosphate glucose oxidation by the C1/C6 labeling pattern of lactate).

**Example 7 — ketogenesis stoichiometry.** In liver mitochondria during fasting, thiolase condenses 2 acetyl-CoA → acetoacetyl-CoA + CoA; HMG-CoA synthase adds a third acetyl-CoA → HMG-CoA; HMG-CoA lyase cleaves HMG-CoA → acetoacetate + acetyl-CoA. The acetyl-CoA released by the lyase is recycled, so the net reaction is:

    2 acetyl-CoA + H2O → acetoacetate + 2 CoA + 2 H+   (simplified; protonation-state dependent)

β-hydroxybutyrate dehydrogenase then reduces acetoacetate + NADH + H+ → β-hydroxybutyrate + NAD+. Ketone bodies (acetoacetate, β-hydroxybutyrate, and acetone formed by spontaneous decarboxylation of acetoacetate) are water-soluble fuels for brain/heart; in DKA, production exceeds utilization → metabolic acidosis.

**Example 8 — glycogen cost/benefit.** Synthesis costs 1 UTP per glucosyl unit (≈1 ATP equivalent via NDPK); a 10,000-residue glycogen costs ~10,000 ATP equivalents to build but mobilizes at zero ATP cost via phosphorolysis — an energy-storage design where the "cost" is paid upfront and "withdrawal" is free. Liver glycogen (~100 g) can sustain blood glucose for ~12–24 h of fasting; muscle glycogen (~400 g) fuels ~90–120 min of vigorous exercise (approximate physiological values, flagged as order-of-magnitude).

## 6c. Worked Case Studies — Metabolism in vivo

### 6c.1 The Warburg effect as a flux-allocation problem

Cancer cells often display aerobic glycolysis: high glucose uptake and lactate export even in oxygen. Quantitatively, a proliferating cell's glucose carbon is allocated roughly as: ~50–70% to lactate (glycolysis), ~10–30% to pentose phosphate pathway (NADPH + ribose), ~10–20% to TCA/biosynthesis (acetyl-CoA, OAA for lipids/nucleotides) — proportions vary widely by tumor type and are measured by ¹³C-MFA rather than assumed (values flagged as typical ranges, unverified).

The bioenergetic bookkeeping explains why this is not simply "wasteful": glycolysis yields 2 ATP/glucose rapidly (substrate-level, no mitochondria needed — important in hypoxic tumor cores), while PPP yields 2 NADPH/glucose for reductive biosynthesis and ROS defense, and truncated TCA still supplies citrate for lipogenesis and α-KG for amino-acid synthesis. The cost is yield: 32 ATP/glucose via full oxidation vs ~2 ATP + ~4 NADH-equivalents via glycolysis — but proliferating cells need *carbon skeletons and NADPH* more than they need maximum ATP per glucose, and they take up glucose at 10–100× normal rates, compensating energetically by volume. The Warburg phenotype is therefore best modeled as a flux-allocation optimization under biosynthetic demand, not a failure of respiration — supported by the fact that many tumors retain functional mitochondria and that OXPHOS capacity, when present, still contributes substantially to ATP (estimates vary; some tumors are OXPHOS-dependent).

### 6c.2 ¹³C-MFA worked example — quantifying the PPP/glycolysis split

Fed [1-¹³C]glucose to cells and measured ¹³CO2 release vs [U-¹³C]glucose controls. Logic: glycolysis carries glucose C1 through to pyruvate C3 (methyl) — PDH removes it as C1 of pyruvate → unlabeled CO2. The PPP oxidative arm (G6PD → 6-phosphogluconate → ribulose-5-P) **decarboxylates C1 of glucose directly to ¹³CO2** before any glycolytic processing. So:

- If fraction f of glucose goes through the oxidative PPP, the fraction of glucose carbons released as early ¹³CO2 from C1 is ≈ f (each PPP pass releases C1 labeled).
- Measured: cells release ¹³CO2 at rate R = 0.15 × glucose uptake rate (in carbon units). Then f ≈ 0.15 — ~15% of glucose flux through oxidative PPP. (Simplified; real MFA fits a full isotopomer model including scrambling through transketolase/transaldolase and recycling, but the first-order estimate is the standard sanity check.)
- Consequence: NADPH production ≈ 2 × f × glucose uptake; if glucose uptake = 10 pmol/cell/min, NADPH ≈ 3 pmol/cell/min — which must cover reductive biosynthesis (fatty-acid synthesis consumes ~2 NADPH per C2 unit; a cell making ~1 pmol fatty acid/min needs ~2–4 pmol NADPH/min) plus ROS defense — a consistency check that f = 0.15 is physiologically plausible.
- Distinguishing PPP vs glycolysis by lactate labeling: [1-¹³C]glucose → lactate labeled at C3 (methyl) via glycolysis; via PPP-then-reentry, label scrambles to C1/C2/C3 mixtures — the positional isotopomer pattern of lactate is the diagnostic fingerprint used in real MFA software (e.g., INCA, 13CFLUX2).

### 6c.3 Diabetic ketoacidosis — stoichiometry of the anion gap

In DKA, insulin deficiency + counter-regulatory excess drive: lipolysis → FFA delivery to liver → β-oxidation → acetyl-CoA → (because oxaloacetate is diverted to gluconeogenesis) ketogenesis. Net hepatic output: acetoacetate + β-hydroxybutyrate (BHB) + acetone (volatile, exhaled — the "fruity" breath).

- **Acid-base accounting:** acetoacetate (pKa ≈ 3.6) and BHB (pKa ≈ 4.4 for the ketone/acetoacid? — BHB is a hydroxy-acid with effective pKa ~4.4 when considered as acid; at physiological pH both are fully ionized) release H+ → high-anion-gap metabolic acidosis: AG = [Na+] − [Cl−] − [HCO3−] rises above ~12 mEq/L. Each mmol of ketoacid titrates ~1 mmol of bicarbonate buffer capacity.
- **BHB/acetoacetate ratio:** the mitochondrial NADH/NAD+ ratio (high in fasting/ketoacidosis) drives β-hydroxybutyrate dehydrogenase toward BHB — the serum BHB:acetoacetate ratio rises from ~1:1 (fed) to 3–10:1 (severe DKA, unverified literature range). Because standard assays historically measured only acetoacetate (nitroprusside test), BHB-dominant DKA could be underestimated — a measurement artifact with clinical consequences; modern assays measure BHB directly.
- **Quantitative link:** blood β-hydroxybutyrate of ~3 mmol/L (typical moderate DKA) represents ~3 mEq/L of unmeasured anion — consistent with an AG elevation of ~10–15 mEq/L after accounting for lactate and other anions. Insulin therapy reverses the flux allocation (suppresses lipolysis/ketogenesis, restores oxaloacetate → TCA resumes → ketones cleared), while fluids restore perfusion — the treatment targets the *fluxes*, not the accumulated products, which is why bicarbonate is reserved for extreme acidosis.

### 6c.4 Serum-metabolomics case study — type 2 diabetes as a multi-pathway perturbation

A targeted LC-MS/MS panel on fasting serum from T2D vs matched controls (design: n = 50/group, isotope-labeled internal standards, MSI level 1 identification) shows the expected multi-pathway signature:

- **Elevated:** glucose (obviously), branched-chain amino acids (leucine/isoleucine/valine ~1.3–2× — insulin resistance impairs BCAA catabolism in muscle and promotes proteolysis), aromatic amino acids, acylcarnitines (C3–C5 short/medium — incomplete β-oxidation), and specific lipids (diacylglycerols, ceramides — lipotoxicity hypothesis).
- **Decreased:** glutathione-related metabolites, some TCA intermediates, and specific phospholipids.
- **Statistical treatment:** log-transform + Pareto scaling, PLS-DA/OPLS-DA for separation, univariate tests with BH-FDR correction; a model trained on discovery cohort requires external validation cohort before any biomarker claim (per MSI/STROBE guidelines, §9). Typical effect sizes (Cohen's d ~0.5–1.0 for top metabolites) mean n ≈ 50/group gives adequate power for large effects only — a caution against over-claiming from small studies.
- **Interpretation limit:** association ≠ mechanism — elevated BCAAs may be cause (mTOR activation, insulin resistance) or consequence (reduced catabolic clearance); Mendelian randomization and isotopic flux studies are needed to resolve direction. Metabolomics here serves as a *hypothesis generator* ranking pathways for mechanistic follow-up — the honest role of the method.

## 7. Metabolic Diseases — Chemistry in Medicine

- **Diabetes mellitus** — insulin deficiency/resistance → hyperglycemia, ketoacidosis (DKA), advanced glycation end-products (AGEs: nonenzymatic Maillard reaction of glucose with lysine → fluorescent cross-links; receptor RAGE signaling).
- **Inborn errors of metabolism** — PKU (phenylalanine hydroxylase deficiency → mental retardation if untreated; treatment = low-Phe diet + sapropterin), MSUD (branched-chain ketoacid dehydrogenase deficiency → maple syrup odor), MCAD deficiency (medium-chain acyl-CoA dehydrogenase → hypoketotic hypoglycemia), Gaucher/Pompe (lysosomal storage), mitochondrial diseases (MELAS, LHON — ETC defects).
- **Glycogen storage diseases** — as above.
- **Porphyrias** — heme biosynthesis defects (ferrochelatase, uroporphyrinogen decarboxylase) → porphyrin accumulation; photosensitivity, neurovisceral attacks.
- **Lysosomal storage diseases** — ~50 enzymes; substrate accumulation; enzyme replacement therapy and substrate reduction therapy.
- **Mitochondrial diseases** — OXPHOS defects; heteroplasmy (mitochondrial DNA threshold effect); diagnostic via muscle biopsy, genetic testing, metabolite profiling.

## 8. Metabolic Regulation — Quantitative Details

- **Allosteric regulation** — PFK-1 is the master switch: activated by AMP (low energy), fructose-2,6-bisphosphate (insulin signal), Pi; inhibited by ATP (high energy), citrate (biosynthetic precursor abundance). K0.5 shifts of >10-fold are typical for allosteric enzymes.
- **Hormonal control** — insulin (fed): GLUT4 translocation, dephosphorylation of ACC/GSK-3/glycogen synthase via PP1, SREBP activation → lipogenesis; glucagon/epinephrine (fasted): PKA phosphorylation → hormone-sensitive lipase activation, glycogen phosphorylase activation, gluconeogenic enzyme induction.
- **Substrate channeling** — multi-enzyme complexes (PDH, α-KGDH, fatty-acid synthase) channel intermediates without diffusion; metabolons (transient enzyme assemblies) for glycolysis/TCA/fatty-acid oxidation.
- **Compartmentation** — mitochondria vs cytosol (NADH can't cross; malate-aspartate and glycerol-3-phosphate shuttles move reducing equivalents; P/O differs by shuttle — glycerol-3-P yields ~1.5 ATP/NADH vs malate-aspartate ~2.5).
- **Flux control analysis** — distributed control; rate-limiting steps are context-dependent, not single-enzyme.

## 9. Metabolomics Standards and Reproducibility

- **MSI levels** (see §6.3) — required reporting standard.
- **COSMOS/METLIN/HMDB** — spectral and chemical databases; HMDB ~200k compounds, METLIN ~1M.
- **STROBE/metabolomics reporting guidelines** — for clinical studies.
- **Reproducibility crisis** — batch effects, small sample sizes, lack of external validation; the field is moving toward standardized SOPs (e.g., NIST SRM 1950 plasma for inter-lab calibration).
- **Absolute quantification** — isotope-dilution MS (¹³C/²H-labeled internal standards) is gold standard; requires authentic standards and defined calibration curves.

## 10. Safety Considerations

- **Sample handling** — biological samples are biohazards; freeze-thaw cycles degrade metabolites; hemolysis contaminates plasma with RBC metabolites.
- **Inborn errors** — untreated metabolic diseases cause irreversible damage; newborn screening is a public-health safety net.
- **Metabolic disruptors** — xenobiotics interfering with metabolic pathways (see D085 for mechanisms: thyroid disruption, PPAR agonism, mitochondrial toxicity).
- **Ketosis/DKA** — diabetic ketoacidosis is life-threatening; management requires careful insulin/fluid/electrolyte protocol.
- **Toxic metabolites** — methanol → formate (metabolic acidosis, blindness), ethylene glycol → glycolate/oxalate (nephrotoxicity), acetaminophen → NAPQI (hepatotoxicity via CYP2E1 and GSH depletion — D085).

## 11. Frontier Research Directions

- **Single-cell metabolomics** — emerging methods (SCMS, fluorescence sensors) to profile metabolite heterogeneity.
- **Spatial metabolomics** — MALDI-MS imaging, DESI-MS imaging mapping metabolites to tissue regions at ~50–200 μm resolution.
- **Fluxomics** — ¹³C-metabolic flux analysis (MFA) using isotopomer modeling to quantify pathway fluxes in vivo.
- **Real-time metabolomics** — biosensors, microfluidics, continuous microdialysis-MS.
- **Multi-omics integration** — genome + transcriptome + proteome + metabolome causal networks.
- **AI-driven metabolite annotation** — deep learning for MS/MS spectra prediction (CFM-ID, MS2DeepScore), retention-time prediction, de novo structure elucidation.
- **Metabolic engineering** — synthetic biology for production of fuels, pharmaceuticals, materials via engineered pathways (see D036/D049).
- **Metabolic basis of aging** — NAD+ decline, sirtuins, mTOR/AMPK signaling; caloric restriction mimetics.

## 12. Cross-Disciplinary Connections

Metabolic chemistry connects to: **D031** (biochemistry core); **D081** (enzyme mechanisms); **D032/D084** (metabolite profiling as functional readout); **D033/D034** (drug metabolism, prodrug activation, metabolic targeting); **D035** (clinical chemistry — metabolic panels, newborn screening); **D036/D049** (industrial fermentation, metabolic engineering); **D041/D080** (environmental fate of metabolites, water treatment); **D085** (toxicokinetics, metabolic activation of toxins, xenobiotic metabolism); **D086–D090** (analytical platforms); **D046/D047** (computational modeling, FBA, ML annotation); **D098** (dynamic covalent/metabolic chemistry — metabolic labeling).

## 12a. Additional Worked Examples and Case Studies — Energy, Flux, and Tracer Arithmetic

### 12a.1 The Cori cycle — energetic cost of substrate recycling

During intense anaerobic exercise, muscle converts glucose to lactate and exports it to blood; the liver reconverts lactate to glucose (gluconeogenesis), which returns to muscle — the Cori cycle. Per glucose molecule recycled:

- Muscle glycolysis: glucose + 2 ADP + 2 Pi → 2 lactate + 2 ATP (net +2 ATP).
- Liver gluconeogenesis from 2 lactate: costs 4 ATP + 2 GTP ≈ 6 ATP equivalents (see §6a.8 — pyruvate carboxylase ATP, PEP carboxykinase GTP, and the reversed PGK/PK steps).

Net cost per glucose through the cycle = 6 − 2 = **4 ATP equivalents** — the cycle burns energy to move lactate carbon from muscle to liver and back as glucose. Worked: if a working muscle releases lactate at 2.0 mmol/min, the liver must synthesize 1.0 mmol glucose/min, spending 6.0 mmol ATP/min, while the muscle gained only 2.0 mmol ATP/min → net drain 4.0 mmol ATP/min ≈ 0.24 mol ATP over a 1-h bout. Against a daily body ATP turnover of roughly 50–100 mol (order-of-magnitude physiological estimate, unverified), a single hard hour is energetically trivial — but the *organ-level* cost concentrates in the liver, which is why the Cori cycle operates mainly for lactate disposal and glucose sparing rather than as a fuel strategy. The same bookkeeping explains why the glucose–alanine cycle (muscle alanine → liver glucose + urea-nitrogen disposal) is energetically more expensive yet preferred for nitrogen transport: the extra transamination/NADH terms are the price of moving nitrogen safely.

### 12a.2 Energy charge — quantifying metabolic state

Atkinson's adenylate energy charge:

    EC = ([ATP] + 0.5[ADP]) / ([ATP] + [ADP] + [AMP])

Worked example — a hepatocyte with [ATP] = 3.5 mM, [ADP] = 0.40 mM, [AMP] = 0.05 mM (illustrative physiological values, unverified):

    EC = (3.5 + 0.5×0.40) / (3.5 + 0.40 + 0.05) = 3.70/3.95 = 0.937

A starved or hypoxic cell: [ATP] = 0.8, [ADP] = 0.6, [AMP] = 0.4 mM → EC = (0.8 + 0.3)/1.8 = 0.61. Regulated enzymes respond steeply to EC: PFK-1 (glycolysis) is inhibited by ATP and activated by AMP, effectively switching off above EC ≈ 0.85; fructose-1,6-bisphosphatase (gluconeogenesis) shows the reciprocal response; adenylate kinase (2 ADP ⇌ ATP + AMP) buffers the adenylate pool so that EC — not any single nucleotide — is the meaningful signal. The framework explains why cells hold ATP/ADP ratios within a narrow band: small EC excursions (0.9 → 0.8) are amplified into large flux changes at the committed steps — the same amplification principle as allosteric K0.5 shifts (§8).

### 12a.3 ¹³C mass-isotopomer arithmetic — lactate labeling

Worked mass balance on [1-¹³C]glucose (99 atom% ¹³C at C1) fed to cells, extending §6c.2: glycolysis carries glucose C1 to pyruvate C3 (the methyl carbon); PDH removes pyruvate C1, not C3, so the label survives into lactate. Expected mass-isotopomer distribution (MID) of lactate:

- Via pure glycolysis (fraction 1 − f, with f = oxidative-PPP fraction ≈ 0.15 from §6c.2): lactate M+1 ≈ 0.85 × 0.99 ≈ 0.84 — 84% singly labeled, essentially all at the methyl position.
- Via the oxidative PPP: glucose C1 is released as ¹³CO2 before triose formation → products from that glucose are unlabeled (M+0).
- Pentose recycling (transketolase/transaldolase) scrambles label into other carbon positions → small M+2/M+3 contributions and positional isotopomers that unit-mass MS alone cannot distinguish (¹³C NMR or MS/MS is needed for positional information).

So a measured lactate M+1 fraction ≈ 84% (vs the ~1.1% natural-abundance baseline that must be subtracted by correction algorithms) is itself a flux readout: rearranging, f_PPP ≈ 1 − M+1_measured/0.99. A measured M+1 of only 60% would imply f ≈ 0.39. The arithmetic shows how a single mass-spec measurement inverts into a pathway-flux estimate — with caveats: isotope purity <100%, natural-abundance correction, and exchange reactions (e.g., triose-phosphate isomerase scrambling label positions between F6P and GAP) all bias the simple estimate. That is why real MFA fits the full isotopomer model rather than this first-order arithmetic.

### 12a.4 Inborn-error case — phenylketonuria as flux rerouting

Phenylalanine hydroxylase (PAH, EC 1.14.16.1) deficiency blocks Phe → Tyr. The metabolic consequences are a worked example of pathway-block toxicology:

- **Accumulation arithmetic:** normal plasma Phe ≈ 60 μM; untreated classic PKU exceeds ~360 μM (the classic diagnostic threshold; severe cases reach >1 mM). Excess Phe is transaminated to phenylpyruvate, phenyllactate, and phenylacetate — the "mousy" odor of PKU urine — and excreted renally; the transamination secondarily drains α-ketoglutarate and perturbs glutamate/NADH balance.
- **Tyrosine becomes essential:** with PAH blocked, Tyr can only come from diet (PKU diets supply ~40–50 mg/kg/day, guideline-dependent, unverified) — a conditional essentiality created by a single enzyme defect.
- **Mechanism of brain injury:** Phe and its metabolites compete with the large neutral amino acids (Trp, Tyr, Leu, Ile, Val) for the LAT1 transporter at the blood–brain barrier. At plasma Phe >1 mM, brain uptake of Trp and Tyr falls → depletion of serotonin and catecholamine precursors → the neurological phenotype. This is a *transport-competition* mechanism, not direct Phe toxicity — explaining why dietary Phe restriction (targets ~120–360 μM depending on guideline, unverified) prevents damage if started early, while sapropterin (BH4) rescues the subset of patients with residual PAH activity by restoring cofactor supply.
- **Flux logic:** one blocked reaction (v_PAH ≈ 0) reroutes an entire amino-acid economy — substrate accumulates, product becomes essential, and a downstream transport step becomes rate-limiting for brain nutrition. Newborn screening catches the defect within days via the elevated Phe:Tyr ratio on dried blood spots — a metabolomics application decades before the term existed.

### 12a.5 Homocysteine — one-carbon/thiol flux bookkeeping

Plasma total homocysteine (tHcy) sits at the junction of two fates:

- **Remethylation** → methionine: homocysteine + 5-methyl-THF →(methionine synthase, cobalamin-dependent) methionine + THF. Consumes one methyl group per turnover.
- **Transsulfuration** → cysteine: homocysteine + serine →(cystathionine β-synthase, B6-dependent) cystathionine → cysteine + α-ketobutyrate.

Methyl-budget bookkeeping: each methionine→SAM→SAH cycle donates one methyl and regenerates homocysteine; remethylation closes the loop. Folate deficiency traps folate as 5-methyl-THF (the "methyl trap" — THF cannot be regenerated for purine and thymidylate synthesis), so homocysteine rises while methionine/SAM falls; B12 deficiency blocks methionine synthase directly — same tHcy elevation, same downstream hypomethylation. Clinical numbers: normal tHcy ≈ 5–15 μM; >15 μM elevated; >100 μM severe (values unverified, laboratory-dependent). A worked flux point: at tHcy ≈ 15 μM, with methionine synthase operating in the range of its homocysteine Km (order ~5–30 μM, unverified), remethylation capacity is substrate-limited — small further tHcy increases disproportionately favor transsulfuration → cysteine/glutathione flux rises, a compensatory antioxidant response that helps explain why moderate hyperhomocysteinemia correlates with oxidative-stress markers. The clinical lesson mirrors §7: metabolite levels are *flux readouts*, and the same tHcy elevation can arise from three different cofactor defects (folate, B12, or enzyme) — measuring methylmalonic acid and folate distinguishes the mechanism.

## 13. Glossary

- **Metabolome** — complete set of small-molecule metabolites in a system.
- **Anaplerosis** — filling TCA cycle intermediates (e.g., pyruvate carboxylase → OAA).
- **Cataplerosis** — draining TCA intermediates for biosynthesis.
- **P/O ratio** — ATP produced per oxygen atom reduced (per ½ O2); ~2.5 for NADH, ~1.5 for FADH2 (modern values).
- **Substrate-level phosphorylation** — ATP/GTP formation directly coupled to substrate oxidation (PGK, PK, SCS).
- **Oxidative phosphorylation** — ATP synthesis driven by ETC proton gradient.
- **Q10** — rate increase per 10 °C.
- **ΔG°′** — standard transformed Gibbs free energy at pH 7.
- **K′eq** — apparent equilibrium constant under biochemical standard conditions.
- **Hypoketotic hypoglycemia** — hallmark of fatty-acid oxidation defects (MCAD deficiency).
- **Metabolic syndrome** — cluster of insulin resistance, dyslipidemia, hypertension, obesity.
- **Xenobiotic** — foreign compound metabolized by the organism.
- **Isotopomer** — isotopically labeled positional variant of a metabolite.
- **MFA** — metabolic flux analysis using isotope tracers.

## 14. Major Equations

    ATP + H2O → ADP + Pi + H+,  ΔG°′ ≈ −30.5 kJ/mol (pH 7, 37 °C)
    ΔG = ΔG°′ + RT ln Q
    K′eq = exp(−ΔG°′/RT)
    ΔG_ATP(cell) = ΔG°′ + RT ln([ADP][Pi]/[ATP]) ≈ −55 kJ/mol
    C6H12O6 + 6 O2 → 6 CO2 + 6 H2O,  ΔG°′ ≈ −2870 kJ/mol
    Net glycolysis: glucose + 2 NAD+ + 2 ADP + 2 Pi → 2 pyruvate + 2 NADH + 2 ATP + 2 H+ + 2 H2O
    TCA per acetyl-CoA: acetyl-CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O → 2 CO2 + 3 NADH + 3 H+ + FADH2 + GTP + CoA
    NADH + H+ + ½ O2 → NAD+ + H2O (ΔG°′ ≈ −220 kJ/mol)
    Urea cycle net: 2 NH4+ + HCO3− + 3 ATP + 2 H2O + aspartate → urea + fumarate + 2 ADP + 2 Pi + AMP + PPi + ... (protonation-state-dependent; verify exact form)
    P/O ≈ 2.5 (NADH), ~1.5 (FADH2)
    Δp = Δψ − (2.303RT/F)·ΔpH
    Benjamini–Hochberg FDR: q = p·m/rank
    Steady-state flux: S·v = 0
    Gluconeogenesis net cost: 4 ATP + 2 GTP per glucose (≈6 ATP equivalents)
    Ketogenesis net: 2 acetyl-CoA + H2O → acetoacetate + 2 CoA + 2 H+
    Glycogen synthesis: 1 UTP per glucosyl unit; degradation via phosphorylase costs 0 ATP
    ATP yield/glucose: ~30–32 ATP (modern P/O ≈ 2.5 NADH, ~1.5 FADH2; shuttle-dependent)

## 15. Bibliography (representative)

- Lehninger, Nelson, Cox. *Principles of Biochemistry*. W. H. Freeman.
- Berg, Tymoczko, Stryer. *Biochemistry*. W. H. Freeman.
- Marks, D. P. et al. "Metabolomics in precision medicine." *Cell* 163:1168–1207 (2015).
- Want, E. J. et al. "Mass spectrometry-based metabolomics." *Nat. Protoc.* 8:17–32 (2013).
- Sumner, L. W. et al. "Initiative on metabolomics standards (MSI)." *Metabolomics* 3:211–221 (2007).
- Wishart, D. S. "Metabolomics: applications to food science and nutrition research." *Nutrients* 10:730 (2018).
- Fiehn, O. et al. metabolomics reviews in *Metabolomics* journal.
- Human Metabolome Database (HMDB), http://www.hmdb.ca.
- KEGG pathway database, https://www.kegg.jp.
- Beard, D. A. et al. "Thermodynamically constrained metabolic flux analysis." *BMC Bioinformatics* 23:170 (2022) (flux-balance/thermodynamic methods).
