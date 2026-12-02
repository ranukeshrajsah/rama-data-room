---
title: "DOMAIN 09 — BIOCHEMISTRY AND CLINICAL BIOCHEMISTRY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_009/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "II — Biological Sciences"
domain: 09 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_02_biological.md` (Domain 9)"
---
# DOMAIN 09 — BIOCHEMISTRY AND CLINICAL BIOCHEMISTRY

## Treatise on the Chemical Basis of Life and Disease

**Department:** II — Biological Sciences
**Domain:** 09 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_02_biological.md` (Domain 9)

---

## TREATISE — PART 003: DETAILED METABOLIC PATHWAYS

*This installment deepens Chapters 3–6 of Part 001, expanding each pathway to enzyme-by-enzyme detail: reaction chemistry, cofactors, regulatory points, tissue distribution, and clinical correlations. Where a chapter in Part 001 gave the map, this part gives the terrain.*

## D3. GLYCOLYSIS: ENZYME BY ENZYME

### D3.1 The ten reactions and their chemistry

Glycolysis converts one molecule of glucose (a six-carbon aldose) to two molecules of pyruvate (a three-carbon α-keto acid) in ten reactions, ten of which are catalyzed by distinct enzymes. The pathway is split into an **investment phase** (reactions 1–5, consuming ATP) and a **payoff phase** (reactions 6–10, producing ATP and NADH). Net yield per glucose: **2 ATP and 2 NADH**.

**Phase I — phosphorylation and ring opening:**

1. **Hexokinase I–IV** (cytoplasm): glucose + ATP → glucose-6-phosphate + ADP. This traps glucose in the cell — G6P cannot cross the membrane — and commits it to metabolism. Four isoenzymes exist: **hexokinase I** (brain, erythrocytes, high-affinity low-Km, inhibited by glucose-6-phosphate — the "housekeeping" form), **hexokinase II** (ubiquitous, insulin-responsive, upregulated in cancer — the "Warburg" isoform), **hexokinase III** (sperm), **glucokinase (hexokinase IV)** (liver and pancreatic β-cells; very high Km ~10 mM, so it only engages at high glucose; not inhibited by G6P — it acts as a glucose sensor). Glucokinase's high Km is why the liver does not phosphorylate glucose at fasting levels, and why β-cells secrete insulin only above a glucose threshold.
2. **Phosphoglucose isomerase (PGI)**: G6P ⇌ fructose-6-phosphate — aldose→ketose isomerization opening the ring for cleavage.
3. **Phosphofructokinase-1 (PFK-1)**: F6P + ATP → fructose-1,6-bisphosphate + ADP. **This is the committed, rate-limiting step of glycolysis.** PFK-1 is a tetrameric allosteric enzyme inhibited by ATP (high energy charge), citrate (TCA intermediate signaling fuel abundance), and H⁺ (acidosis). It is activated by AMP, ADP, fructose-2,6-bisphosphate (F2,6BP — the most potent activator), and inorganic phosphate. F2,6BP is synthesized by **PFK-2** and degraded by **fructose-2,6-bisphosphatase (F2,6BPase)** — both activities residing on a single bifunctional enzyme, **PFKFB** (PFK-2/FBPase-2), whose phosphorylation state is controlled by glucagon/insulin via cAMP/PKA. Glucagon → PKA phosphorylates PFK-2 → kinase activity OFF, phosphatase ON → F2,6BP falls → glycolysis slows, gluconeogenesis accelerates. Insulin → dephosphorylation → kinase ON → F2,6BP rises → glycolysis accelerates. **PFKFB3** is the isoform upregulated in cancer and inflamed tissue and is an active drug target (e.g., 3PO, experimental PFKFB3 inhibitors).
4. **Aldolase**: F1,6BP cleaves between C3–C4 into two triose phosphates — **glyceraldehyde-3-phosphate (G3P)** and **dihydroxyacetone phosphate (DHAP)**.
5. **Triose phosphate isomerase (TPI)**: DHAP ⇌ G3P — only G3P proceeds; TPI is one of the fastest known enzymes (~10⁹ turnovers/sec), diffusion-limited.

**Phase II — oxidation and ATP generation:**

6. **Glyceraldehyde-3-phosphate dehydrogenase (GAPDH)**: G3P + NAD⁺ + Pi ⇌ 1,3-bisphosphoglycerate + NADH + H⁺. The aldehyde is oxidized to a carboxylic acid mixed anhydride with phosphate — a high-energy bond (~ -49 kJ/mol). GAPDH is inhibited by oxidation of its active-site cysteine under oxidative stress; its cytosolic "moonlighting" roles include DNA repair, apoptosis signaling, and iron metabolism.
7. **Phosphoglycerate kinase (PGK)**: 1,3-BPG + ADP → 3-phosphoglycerate + ATP — first substrate-level phosphorylation.
8. **Phosphoglycerate mutase**: 3-PG → 2-PG (phosphate migrates C3→C2 via a 2,3-BPG intermediate).
9. **Enolase**: 2-PG → phosphoenolpyruvate (PEP) + H₂O — dehydration creates the second high-energy phosphate.
10. **Pyruvate kinase (PK)**: PEP + ADP → pyruvate + ATP — second substrate-level phosphorylation. Three isoforms: **PK-M1** (brain/muscle, constitutively active, inhibited by ATP, activated by F1,6BP — feed-forward), **PK-M2** (fetal, tumor — allosterically inhibited, permits accumulation of upstream intermediates for biosynthesis — part of the Warburg effect), **PK-L** (liver, regulated by phosphorylation: glucagon/epinephrine → PKA → phosphorylated → INACTIVE; insulin/low F1,6BP → active). PK deficiency is the most common inherited glycolytic disorder → hemolytic anemia (erythrocytes lack mitochondria and depend entirely on glycolysis for ATP).

### D3.2 Regulated entry points: three irreversible steps

Three reactions have large negative ΔG and are essentially irreversible in vivo: hexokinase, PFK-1, and pyruvate kinase. Gluconeogenesis bypasses exactly these three — which is why those bypasses (glucose-6-phosphatase, F1,6-bisphosphatase, PEP carboxykinase) are the control points of fasting metabolism.

### D3.3 Anaerobic glycolysis and the NAD⁺ problem

Glycolysis requires NAD⁺ as electron acceptor at GAPDH. In aerobic cells NADH is reoxidized by the electron transport chain. In anaerobic conditions (or rapid glycolytic flux exceeding mitochondrial capacity — as in exercising muscle or tumors), NADH must be reoxidized another way or glycolysis stalls:

- **Lactate dehydrogenase (LDH)**: pyruvate + NADH + H⁺ → lactate + NAD⁺. The **Cori cycle** recycles lactate to glucose in liver (see D3.15).
- **Ethanol metabolism**: alcohol dehydrogenase → acetaldehyde → aldehyde dehydrogenase → acetate generates NADH in cytosol, shifting the NADH/NAD⁺ ratio toward lactate production — the mechanism of alcohol-induced lactic acidosis.
- **Glycerol-3-phosphate shuttle** and **malate-aspartate shuttle** move reducing equivalents from cytosolic NADH into mitochondria for aerobic reoxidation. The malate-aspartate shuttle yields ~2.5 ATP per cytosolic NADH (vs ~1.5 via glycerol-phosphate shuttle), because NADH inside mitochondria feeds complex I; the shuttle depends on malate dehydrogenase, GOT (AST), and the aspartate-glutamate carrier (Aralar/citrin — defects cause citrullinemia type II and neonatal intrahepatic cholestasis).

### D3.4 Clinical correlations

- **Glycolytic enzyme deficiencies** — most affect erythrocytes (no alternative ATP source): **pyruvate kinase deficiency** (most common, autosomal recessive, chronic hemolytic anemia with reticulocytosis and gallstones), **glucose-6-phosphate dehydrogenase (G6PD) deficiency** (the most common human enzyme defect — PPP defect but causes hemolysis; see D3.7), PGK/TPI/aldolase deficiencies (rare, neuromuscular disease).
- **Pyruvate kinase deficiency drugs**: mitapivat (PK activator) is now approved for PK deficiency hemolysis — an example of enzyme-targeted therapy restoring pathway flux.
- **Cancer metabolism (Warburg effect)**: proliferating cells upregulate glycolysis even in oxygen (aerobic glycolysis), driven by oncogenic signaling (PI3K/Akt/mTOR, Myc, HIF-1α) that increases GLUT1, HK2, PFKFB3, PKM2, and LDHA expression. The advantage is not ATP yield (glycolysis is inefficient) but rapid generation of glycolytic intermediates for biosynthesis — serine, nucleotides, lipids — plus NADPH via PPP and lactate export acidifying the tumor microenvironment. [¹³C]glucose and lactate imaging (FDG-PET measures glucose avidity) are clinical exploitations.
- **Glycolytic intermediates as drugs targets**: 2-deoxyglucose, lonidamine — experimental.

## D4. GLUCONEOGENESIS: THE FLYING REVERSE PATHWAY

Gluconeogenesis (GNG) synthesizes glucose from non-carbohydrate precursors — lactate, glycerol, and glucogenic amino acids (alanine, glutamine, etc.) — primarily in **liver** (~90%) and **kidney cortex** (~10%, increases in prolonged fasting). It is not a reversal of glycolysis but a pathway sharing seven reversible enzymes and bypassing the three irreversible steps.

### D4.1 The shared reactions and the three bypasses

The reversible reactions run in reverse using the same enzymes: PGK, phosphoglycerate mutase, enolase (PEP formation from 2-PG), PGI, aldolase, TPI. Then:

**Bypass 1 — PEP carboxykinase (PEPCK)**: the two major GNG precursors enter here.
- **Lactate** → (cytosolic LDH) → pyruvate → pyruvate enters mitochondria → **pyruvate carboxylase (PC)** adds CO₂ using biotin + ATP → **oxaloacetate (OAA)** → (mitochondrial PEPCK) OAA + GTP → **PEP + CO₂ + GDP** → PEP exits.
- **Glycerol** → (glycerol kinase) → glycerol-3-P → (cytosolic G3P dehydrogenase) → DHAP → enters at triose level.
- **Glucogenic amino acids** → transamination to pyruvate or TCA intermediates → same as lactate or OAA entry.
PC is activated by acetyl-CoA (the signal "fat is being oxidized, make glucose") and is the first committed step; PEPCK has two isoforms — mitochondrial (rat/mouse predominant) and cytosolic (human predominant; its transcription is induced by glucagon via cAMP/CREB and by cortisol).

**Bypass 2 — fructose-1,6-bisphosphatase (FBPase-1)**: F1,6BP → F6P + Pi — hydrolysis rather than kinase, bypassing PFK-1. FBPase-1 is inhibited by F2,6BP and AMP, activated by citrate — the mirror image of PFK-1 regulation, so the two pathways are reciprocally controlled by the same signals.

**Bypass 3 — glucose-6-phosphatase (G6Pase)**: G6P → glucose + Pi — the final, liver/kidney-specific step that releases free glucose to blood. This is why muscle cannot release glucose (it lacks G6Pase — muscle glycogen is for local use only). Deficiency of G6Pase → **von Gierke disease (glycogen storage disease type I)** — fasting hypoglycemia, hepatomegaly, lactic acidosis, hyperuricemia, hyperlipidemia.

### D4.2 Energetics and regulation

GNG is energetically expensive: per glucose synthesized from 2 pyruvate, ~6 ATP equivalents are consumed (2 for pyruvate carboxylase step counting, 2 GTP for PEPCK, 2 ATP equivalents for the F6P→G6P and G6P→glucose dephosphorylations via ATP→ADP cycles, and the reverse of substrate-level phosphorylations). This is why glycolysis and GNG are reciprocally regulated — futile cycling is prevented by opposing allosteric control of PFK-1/FBPase and PK/PEPCK, plus hormonal control of enzyme levels.

Key hormonal integration: **glucagon** (fasting) → cAMP/PKA → phosphorylates and inactivates pyruvate kinase (blocks glycolysis) and PFKFB (lowers F2,6BP), induces PEPCK transcription (stimulates GNG); **insulin** (fed) → opposite. **Cortisol** and **epinephrine** also stimulate GNG (epinephrine in muscle/liver, cortisol permissively). **Acetyl-CoA** activates PC and inhibits PDH — diverting pyruvate toward OAA when fatty acid oxidation supplies acetyl-CoA. In diabetes, insulin deficiency + glucagon excess → unrestrained hepatic GNG → fasting hyperglycemia; in starvation, after glycogen depletion (~24–48 h), GNG sustains blood glucose ~4 mM while ketone bodies spare glucose for the brain.

### D4.3 Clinical correlations

- **Fructose metabolism**: dietary fructose bypasses PFK-1 regulation entirely — fructokinase → F1P → aldolase B → DHAP + glyceraldehyde → enters at triose level. In the liver this generates unregulated acetyl-CoA → de novo lipogenesis; fructose malabsorption and **hereditary fructose intolerance (aldolase B deficiency)** cause hypoglycemia and liver injury after fructose/sucrose ingestion. High-fructose corn syrup is metabolically distinct from glucose precisely because it bypasses the PFK-1 checkpoint.
- **Alcohol**: ethanol → acetaldehyde → acetate, generating NADH that (a) inhibits fatty acid oxidation (NADH favors reduction), promoting steatosis; (b) favors lactate and glycerol-3-P production; (c) inhibits gluconeogenesis at the G3P dehydrogenase and OAA→malate steps — explaining fasting hypoglycemia in alcoholic patients. **Hypoglycemia** in alcoholics is a GNG failure, not glycogen depletion alone.
- **Pyruvate carboxylase deficiency** → lactic acidosis, hypoglycemia, neurologic deterioration; **PEPCK deficiency** (rare) → fasting hypoglycemia, lactic acidosis; **FBPase-1 deficiency** → neonatal hypoglycemia with lactic acidosis, hyperuricemia.

## D5. THE TRICARBOXYLIC ACID CYCLE: INTERMEDIATES, ANAPLEROSIS, CATAPLEROSIS

### D5.1 The cycle itself

The TCA (Krebs/citric acid) cycle oxidizes acetyl-CoA to 2 CO₂, generating per acetyl-CoA: **3 NADH, 1 FADH₂, 1 GTP** (substrate-level phosphorylation at succinyl-CoA synthetase), and regenerating oxaloacetate. It is mitochondrial matrix chemistry. The eight steps:

1. **Citrate synthase**: OAA + acetyl-CoA + H₂O → citrate + CoA — highly exergonic, the committed step. Inhibited by ATP, NADH, succinyl-CoA, citrate.
2. **Aconitase**: citrate ⇌ isocitrate via cis-aconitate — iron-sulfur enzyme; fluoride inhibits this step (explaining fluoride's use in fluoride-poisoning biochemistry).
3. **Isocitrate dehydrogenase (IDH)**: isocitrate + NAD⁺ → α-ketoglutarate + CO₂ + NADH — second committed step, rate-limiting, allosterically activated by ADP, inhibited by ATP/NADH. IDH1 (cytosolic/NADP⁺) and IDH2 (mitochondrial/NADP⁺) are distinct genes; **IDH1/2 mutations are the most common early mutations in gliomas and acute myeloid leukemia**, producing 2-hydroxyglutarate (2-HG), an oncometabolite that inhibits α-ketoglutarate-dependent dioxygenases → epigenetic dysregulation. IDH-mutant tumors show elevated 2-HG in blood/CSF and are treated with ivosidenib/enasidenib (IDH inhibitors).
4. **α-Ketoglutarate dehydrogenase**: α-KG + CoA + NAD⁺ → succinyl-CoA + CO₂ + NADH — structurally and mechanistically identical to PDH (E1/E2/E3, lipoamide, thiamine-dependent). Inhibited by succinyl-CoA, NADH. Defects cause lactic acidosis + neurologic disease.
5. **Succinyl-CoA synthetase**: succinyl-CoA + GDP + Pi → succinate + CoA + GTP — substrate-level phosphorylation; also generates succinyl-CoA for heme synthesis.
6. **Succinate dehydrogenase (complex II)**: succinate + FAD → fumarate + FADH₂ — dual role: TCA enzyme AND Complex II of ETC, embedded in inner mitochondrial membrane; also produces fumarate for urea cycle.
7. **Fumarase**: fumarate + H₂O → malate.
8. **Malate dehydrogenase**: malate + NAD⁺ → OAA + NADH + H⁺ — regenerates OAA. Although endergonic (ΔG°′ positive), it is driven forward by removal of OAA via citrate synthase and NADH removal by ETC.

### D5.2 Anaplerosis and cataplerosis

The cycle is catalytic — it must be replenished (anaplerosis) and its intermediates can be withdrawn for biosynthesis (cataplerosis).

**Anaplerotic reactions:**
- **Pyruvate carboxylase**: pyruvate + CO₂ + ATP → OAA — the dominant anaplerotic reaction, activated by acetyl-CoA.
- **PEP carboxykinase running in reverse**: PEP + CO₂ + GDP → OAA + GTP (in tissues like adipose where PEPCK direction differs).
- **Glutamate → α-ketoglutarate** via transamination (glutamate dehydrogenase/GOT): amino acid catabolism feeds α-KG.
- **Propionyl-CoA → succinyl-CoA** (odd-chain fatty acids, valine, isoleucine → methylmalonyl-CoA → succinyl-CoA) — requires B12-dependent methylmalonyl-CoA mutase.
- **Aspartate → OAA** via transamination.

**Cataplerotic withdrawals:** citrate → acetyl-CoA for fatty acid/cholesterol synthesis (via ATP-citrate lyase, cytosolic); α-KG → glutamate → glutamine (nitrogen transport); OAA → PEP (gluconeogenesis); succinyl-CoA → heme; fumarate/malate → amino acids (aspartate, asparagine, methionine precursors).

**Compartmentation**: the cycle operates in matrix; the **malate-aspartate shuttle** and **malate-citrate shuttle** transfer reducing equivalents and carbon skeletons across the inner membrane. The citrate shuttle exports citrate to cytosol where ATP-citrate lyase cleaves it to acetyl-CoA for lipogenesis — linking carbohydrate feeding (high citrate when TCA saturated) to fat synthesis, and explaining why high insulin/energy promotes de novo lipogenesis.

### D5.3 Clinical correlations

- **Thiamine deficiency**: PDH, α-KGDH, and branched-chain ketoacid dehydrogenase all require thiamine pyrophosphate — deficiency (beriberi, Wernicke-Korsakoff) → lactic acidosis, high pyruvate, neurologic damage.
- **Mitochondrial disease**: LHON (complex I), MELAS (tRNA mutation → complex I/IV), MERRF — present with lactic acidosis, high lactate:pyruvate ratio (>20 suggests ETC defect), ragged-red fibers, stroke-like episodes.
- **Succinate dehydrogenase mutations** → hereditary paraganglioma/pheochromocytoma syndromes (SDHB most malignant, SDHD highest penetrance) — SDHB loss causes succinate accumulation → HIF stabilization → pseudohypoxia → angiogenic tumors.
- **2-hydroxyglutarate** is now a measurable oncometabolite in AML/glioma plasma and CSF; IDH inhibitor therapy is guided by it.
- **Inherited TCA defects** (rare): fumarase deficiency → encephalopathy; aconitase/IDH3/SDH mutations → leukodystrophy/neurodegeneration.

## D6. OXIDATIVE PHOSPHORYLATION: THE ELECTRON TRANSPORT CHAIN

### D6.1 Complexes I–V in detail

Oxidative phosphorylation couples oxidation of NADH/FADH₂ to ATP synthesis via a proton gradient across the inner mitochondrial membrane. The chain:

**Complex I — NADH dehydrogenase (NADH:ubiquinone oxidoreductase)**: ~45 subunits, ~1 MDa — the largest, most complex, most leaky. Takes electrons NADH → FMN → iron-sulfur clusters → ubiquinone (CoQ), pumping **4 H⁺** per NADH. Inhibited by rotenone, amytal; produces superoxide as side-product (major ROS source). Leaky electrons → superoxide → peroxides → damage; the cell uses superoxide dismutase, glutathione peroxidase, catalase to detoxify.

**Complex II — succinate dehydrogenase**: FAD-linked, feeds FADH₂ (from succinate) electrons directly to CoQ — **pumps no protons** (it's not a proton pump). Inhibited by malonate (competitive with succinate) and TTFA (thenoyltrifluoroacetone).

**Complex III — cytochrome bc1 complex**: transfers electrons CoQH₂ → cytochrome c via the Q-cycle, pumping **4 H⁺** per 2 electrons (i.e., 4 H⁺ per FADH₂-equivalent... more precisely ~4 H⁺ per QH₂ oxidized at Qo site, net 4 H⁺/2e⁻). Inhibited by antimycin A (blocks Qi site), myxothiazol (Qo). Cytochrome c is a mobile intermembrane-space protein shuttling electrons to complex IV.

**Complex IV — cytochrome c oxidase**: accepts electrons from cytochrome c, reduces O₂ to water — pumps **2 H⁺** per 2e⁻ (4 H⁺ per O₂... net ~4 H⁺ per O₂ reduced depending on accounting). Contains heme a, heme a3, CuA, CuB. Inhibited by cyanide (binds heme a3, blocks O₂), carbon monoxide (binds heme iron), azide, hydrogen sulfide, formate.

**ATP synthase (Complex V — F₀F₁-ATPase)**: protons flow down their electrochemical gradient through F₀ (membrane channel, c-ring) into the matrix, driving rotation of the γ shaft; F₁ (matrix) uses the mechanical energy to phosphorylate ADP → ATP. ~3 H⁺ per ATP synthesized (c-ring has ~8–15 subunits depending on species; mammalian ~8 c-subunits → ~2.7 H⁺/ATP theoretical). Uncouplers (DNP, FCCP) dissipate the gradient without making ATP — heat generation (brown fat thermogenesis via UCP1).

### D6.2 Proton stoichiometry and P/O ratios

The proton budget: Complex I pumps 4 H⁺, Complex III pumps 4 H⁺ per 2e⁻, Complex IV pumps 2 H⁺ per 2e⁻. Per NADH (2e⁻ through I→III→IV): 10 H⁺ pumped → ~3 ATP (10/2.7-3.3 H⁺/ATP ≈ 3). Per FADH₂ (via II→III→IV, bypassing I): 6 H⁺ → ~1.5-2 ATP. **P/O ratios**: historically taught as NADH→3, FADH₂→2; modern measurements suggest ~2.5 and ~1.5 respectively due to proton leak, shuttle costs, and ATP synthase stoichiometry. The **malate-aspartate shuttle** (NADH→NADH_mito) gives ~2.5 ATP per cytosolic NADH; the **glycerol-phosphate shuttle** (NADH→FAD→CoQ) gives ~1.5.

### D6.3 Thermodynamic organization

The gradient: electron transfer is exergonic enough to pump protons against a ~200 mV proton-motive force (Δp = Δψ + ΔpH component). The membrane potential (Δψ ~150-180 mV, inside negative) dominates; ΔpH (~0.5-1 unit alkaline inside) adds. ATP synthase harnesses this; the whole system is a reversible-ish near-equilibrium machine — high [ATP]/[ADP][Pi] slows ATP synthesis and can reverse the synthase (hydrolyzing ATP to pump protons), which is how uncoupling proteins and some toxins work. **Uncoupling proteins (UCP1-3)** provide regulated proton leak for thermogenesis (brown fat) and metabolic regulation.

### D6.4 Clinical correlations

- **Mitochondrial myopathies**: LHON (complex I, optic neuropathy), MELAS, MERRF, NARP (complex V), complex IV (COX) deficiency — lactic acidosis, ragged-red fibers, stroke-like episodes, exercise intolerance. Diagnosis: muscle biopsy (histochemistry, biochemical assay of complexes), blood lactate:pyruvate, genetic testing.
- **Drug toxicity**: metformin partially inhibits complex I (explains GI side effects and rare lactic acidosis risk in renal failure); linezolid, nucleoside reverse transcriptase inhibitors (AZT, ddI) inhibit mitochondrial DNA polymerase γ → mitochondrial toxicity (myopathy, neuropathy, lactic acidosis); statins can cause mitochondrial dysfunction contributing to myopathy; valproate inhibits fatty acid β-oxidation and complex activity.
- **Rotenone/piericidin** (rotenone is the active ingredient in some pesticides and was the "MPTP-like" complex I inhibitor in parkinsonism models) — environmental toxin concern.
- **Cyanide/CO poisoning**: complex IV blockade → histotoxic hypoxia — cells can't use O₂ despite adequate delivery; treatment differs (hydroxocobalamin for CN; 100% O₂/hyperbaric for CO; methylene blue for methemoglobinemia which also impairs O₂ delivery).
- **ATP synthase defects** → neuropathy, lactic acidosis, Leigh syndrome.

## D7. THE PENTOSE PHOSPHATE PATHWAY IN DETAIL

### D7.1 Oxidative arm: NADPH generation

The PPP (hexose monophosphate shunt) has two phases. The **oxidative phase** (cytoplasm) converts G6P → ribulose-5-P while generating **2 NADPH per G6P** and releasing 1 CO₂:

1. **G6PD**: G6P + NADP⁺ → 6-phosphoglucono-δ-lactone + NADPH — rate-limiting, **the most common human enzyme deficiency** (~400 million carriers, X-linked recessive).
2. Lactonase → 6-phosphogluconate.
3. **6-phosphogluconate dehydrogenase**: 6PG + NADP⁺ → ribulose-5-P + CO₂ + NADPH.

The CO₂ comes off C1 — this is the pathway by which glucose carbons are counted and lost; it is also a source of ribose-5-P for nucleotide synthesis.

### D7.2 Non-oxidative arm: rearrangement

**Transketolase** and **transaldolase** rearrange pentose phosphates with glycolytic intermediates (F6P, G3P) to produce ribose-5-P (for nucleotides), and to regenerate F6P/G3P for glycolysis. The pathway is flexible: when the cell needs NADPH more than ribose, pentoses recycle back to F6P/G3P (3 pentoses → 2 F6P + 1 G3P), allowing continuous G6P oxidation; when it needs ribose, flux is directed toward pentose production.

### D7.3 NADPH functions — why this pathway matters

- **Reductive biosynthesis**: fatty acid synthesis, cholesterol synthesis — NADPH is the electron donor for reductases.
- **Antioxidant defense**: NADPH maintains reduced glutathione (GSH) via glutathione reductase; GSH is the substrate for glutathione peroxidase which reduces H₂O₂ and lipid peroxides. **G6PD deficiency** → inadequate NADPH → inadequate GSH → oxidative damage to hemoglobin (hemoglobin has no mitochondria and relies on GSH to scavenge ROS) → **episodic hemolytic anemia** triggered by oxidative stress: fava beans, sulfa drugs, primaquine, infections, nitrofurantoin. "Favism." The enzyme assay (quantitative G6PD activity or fluorescent spot test) is diagnostic; heterozygous females show intermediate activity due to lyonization.
- **Nitric oxide synthesis**: NADPH is cofactor for endothelial/nNOS.
- **Steroidogenesis**: NADPH-dependent cytochrome P450 reductase supplies electrons to P450s in adrenal/gonadal steroid synthesis.

### D7.4 Clinical correlations

- **G6PD deficiency** — X-linked; Mediterranean, African, Middle Eastern variants (A- variant common in Africa with milder phenotype; Mediterranean B- variant severe). Neonatal jaundice, chronic hemolysis in severe variants, acute intravascular hemolysis with Heinz bodies after oxidant exposure. Diagnosis: G6PD enzyme assay (false-normal during reticulocytosis — reticulocytes have high enzyme; repeat after hemolysis resolves), smear for bite cells/Heinz bodies (supravital stain).
- **Transketolase deficiency** → Wernicke-like neurodegeneration (also thiamine-dependent step).
- **PPP upregulation in cancer**: tumor cells with high nucleotide/lipid demand upregulate G6PD and 6PGD; G6PD inhibition sensitizes tumors to chemotherapy/radiation (ROS-dependent killing).

## D8. FATTY ACID METABOLISM: OXIDATION AND SYNTHESIS

### D8.1 Activation and mitochondrial import

Fatty acids (FAs) are activated in cytoplasm by **acyl-CoA synthetase** (ATP → AMP + PPi, effectively 2 ATP equivalents): FA + CoA + ATP → acyl-CoA. Long-chain acyl-CoA cannot cross the inner mitochondrial membrane — it must be **carnitine-shuttled**: **carnitine palmitoyltransferase I (CPT1)** on the outer membrane converts acyl-CoA → acylcarnitine (releasing CoA); the **carnitine-acylcarnitine translocase** swaps acylcarnitine in for free carnitine out; **CPT2** on the inner membrane regenerates acyl-CoA inside the matrix. CPT1 is inhibited by **malonyl-CoA** — the key signal that fatty acid synthesis is active, so oxidation and synthesis are reciprocally controlled.

### D8.2 β-Oxidation spiral

In the mitochondrial matrix, fatty acyl-CoA undergoes repeated **β-oxidation cycles** — each cycle removes 2 carbons as **acetyl-CoA** and generates 1 NADH + 1 FADH₂:

1. **Acyl-CoA dehydrogenase (ACAD)** — introduces a trans double bond (C2-C3), electrons → ETF (electron-transferring flavoprotein) → ETF-QO → CoQ (bypasses complex I).
2. **Enoyl-CoA hydratase** — adds water → L-3-hydroxyacyl-CoA.
3. **Hydroxyacyl-CoA dehydrogenase** — oxidizes to 3-ketoacyl-CoA, NAD⁺ → NADH.
4. **β-Ketothiolase (thiolase)** — cleaves with CoA → acetyl-CoA + acyl-CoA shortened by 2 carbons → repeats until acetyl-CoA.

A 16-carbon palmitate → 8 acetyl-CoA + 7 NADH + 7 FADH₂ + 7 cycles. The acetyl-CoA then enters TCA (energy) or, in liver during fasting, ketogenesis.

**Odd-chain fatty acids** (rare in diet, present in dairy/fish) terminate in **propionyl-CoA** (3-carbon) → methylmalonyl-CoA → succinyl-CoA via B12-dependent methylmalonyl-CoA mutase — feeding the TCA cycle directly. **Branched-chain fatty acids** and amino acids (leucine, isoleucine, valine) enter via propionyl-CoA or acetyl-CoA.

### D8.3 Fatty acid synthesis: the cytosolic pathway

De novo lipogenesis is cytosolic, using **NADPH** and **acetyl-CoA** (exported via citrate shuttle):

1. Acetyl-CoA + CO₂ + ATP → **malonyl-CoA** via **acetyl-CoA carboxylase (ACC)** — rate-limiting, allosterically activated by citrate, inhibited by palmitoyl-CoA (end-product feedback) and by glucagon/epinephrine (via PKA phosphorylation → inactivation); insulin activates ACC (dephosphorylation). Malonyl-CoA is also the CPT1 inhibitor — so ACC simultaneously commits to synthesis and blocks oxidation.
2. **Fatty acid synthase (FAS)** — a multifunctional homodimeric enzyme performing all remaining steps: condensation (acetyl + malonyl → acetoacetyl-ACP, releasing CO₂), reduction (NADPH), dehydration, reduction (NADPH) → palmitate (C16). Each cycle adds 2 carbons; 7 cycles → palmitate.
3. Palmitate can be elongated (ER, malonyl-CoA) or desaturated (SCD — stearoyl-CoA → oleate, NADH-dependent, oxygen-dependent, produces palmitoleate too). Very-long-chain FAs (C22-C24) synthesized in peroxisomes.

**Regulation**: insulin activates ACC and FAS transcription (SREBP-1c), glucagon/cortisol inhibit; malonyl-CoA inhibits CPT1; citrate activates ACC while being exported from mitochondria when TCA is saturated. High carbohydrate intake → citrate accumulation → exported → acetyl-CoA + malonyl-CoA → palmitate — the pathway of hepatic steatosis in insulin resistance.

### D8.4 Ketogenesis

When hepatic acetyl-CoA exceeds TCA capacity (fasting, starvation, uncontrolled diabetes, prolonged exercise), the liver produces **ketone bodies**: acetoacetate and β-hydroxybutyrate (via HMG-CoA synthase in mitochondria). Ketone bodies are water-soluble fuels exported to brain, heart, skeletal muscle — sparing glucose and providing ~60-70% of brain energy during prolonged starvation. Regulation: glucagon/low insulin → high FFA delivery + high acetyl-CoA → ketogenesis; insulin suppresses it. **Ketosis vs ketoacidosis**: nutritional ketosis is mild; diabetic ketoacidosis is driven by insulin deficiency + counter-regulatory hormone excess → unrestrained lipolysis + ketogenesis → metabolic acidosis.

### D8.5 Clinical correlations

- **Carnitine deficiency / CPT defects**: primary carnitine deficiency (OCTN2 transporter defect — renal wasting) → hypoketotic hypoglycemia, cardiomyopathy, muscle weakness; CPT1 deficiency → fasting hypoglycemia, cardiomyopathy, hepatic failure; CPT2 deficiency → exercise-induced rhabdomyolysis, myoglobinuria, hypoketotic hypoglycemia; **MCAD deficiency** (medium-chain acyl-CoA dehydrogenase — most common fatty acid oxidation disorder, screened on newborn panel) → hypoketotic hypoglycemia, encephalopathy during fasting/illness; treatment = avoid fasting, carnitine supplementation, MCT oil.
- **Acyl-CoA dehydrogenase deficiencies** — VLCAD (long-chain), SCAD (short-chain), GA-II (ETF/ETF-QO — most severe) → neonatal metabolic crisis; urine organic acids and acylcarnitine profile (tandem mass spectrometry) diagnostic.
- **Peroxisomal disorders**: X-linked adrenoleukodystrophy (ABCD1 — very-long-chain FA accumulation → demyelination), Zellweger spectrum (peroxisome biogenesis) → VLCFA accumulation.
- **Statins** inhibit **HMG-CoA reductase** (rate-limiting cholesterol synthesis) — mechanism of LDL lowering.

## D9. CHOLESTEROL METABOLISM AND HOMEOSTASIS

### D9.1 Cholesterol synthesis: the mevalonate pathway

Cholesterol (C27) is synthesized from **acetyl-CoA** in the cytosol/ER in a multi-step pathway:

1. **HMG-CoA synthase**: 2 acetyl-CoA → HMG-CoA (cytosolic for cholesterol; mitochondrial for ketogenesis — different isozymes).
2. **HMG-CoA reductase (HMGR)**: HMG-CoA + 2 NADPH → mevalonate — **the rate-limiting, committed step**; the target of **statins**. HMGR is a membrane-bound ER enzyme, regulated by:
   - **Feedback inhibition**: cholesterol/oxysterols bind its regulatory domain → ubiquitination → degradation; also allosteric inhibition.
   - **Phosphorylation**: AMP-activated protein kinase (AMPK) phosphorylates → inactivation (energy scarcity → stop cholesterol synthesis); insulin dephosphorylates → activation.
   - **Transcriptional**: SREBP-2 pathway — when cellular cholesterol is low, SREBP-2 is cleaved from SCAP escort in ER → enters nucleus → induces HMGR, LDLR, and other cholesterol genes.
3. Mevalonate → isopentenyl pyrophosphate (IPP) → dimethylallyl PP → farnesyl PP (15C) → squalene (30C, via squalene synthase — another regulated step) → lanosterol (30C) → **27-step conversion to cholesterol** (multiple enzymes, some defective in Smith-Lemli-Opitz — 7-dehydrocholesterol reductase → 7-DHC accumulation).

### D9.2 LDL receptor and cholesterol uptake

Circulating cholesterol is transported in lipoproteins: **LDL** (cholesterol-rich, delivers cholesterol to peripheral tissues via LDL receptor), **HDL** (cholesterol-poor but accepts cholesterol from tissues for reverse transport to liver), VLDL→IDL→LDL cascade (triglyceride-rich → cholesterol-enriched as TG hydrolyzed). **LDL receptor** (LDLR) is a clathrin-mediated endocytosis receptor on hepatocytes and peripheral cells; its ligand is apoB-100 on LDL. Loss-of-function LDLR mutations → **familial hypercholesterolemia** (elevated LDL-C, premature CAD). Gain-of-function PCSK9 (proprotein convertase subtilisin/kexin type 9) promotes LDLR degradation → hypercholesterolemia; **PCSK9 inhibitors** (alirocumab, evolocumab) dramatically lower LDL. **ApoE** mediates remnant/chylomicron clearance — apoE2 (common variant) → type III hyperlipoproteinemia (remnant accumulation, palmar xanthomas, premature vascular disease).

### D9.3 Bile acid synthesis

Cholesterol is the precursor of **bile acids** — the major route of cholesterol excretion (~500 mg/day):

- **Classical pathway (neutral, liver)**: cholesterol → 7α-hydroxylation by **CYP7A1** (rate-limiting, feedback-inhibited by bile acids via FXR) → 7α-hydroxycholesterol → multiple steps → **cholic acid** (via CYP8B1) or **chenodeoxycholic acid** (via oxysterol pathway).
- **Alternative pathway (acidic)**: mitochondrial CYP27A1 initiates in extrahepatic tissues, feeds back to liver.
- Bile acids are conjugated with **glycine or taurine** (by bile acid-CoA:amino acid N-acyltransferase, BAAT) forming bile salts — increasing water solubility and detergent action.
- Bile acids emulsify dietary lipids (micelle formation → lipase access) and are reabsorbed in the ileum via **ASBT** (apical sodium-dependent bile acid transporter) → enterohepatic circulation (~95% recycled, ~5% lost in stool = net cholesterol excretion).
- **FXR** (farnesoid X receptor) is the master bile acid sensor — when bile acids are abundant, FXR induces BSEP (biliary secretion) and FGF19 (ileal hormone that suppresses hepatic CYP7A1 via FGFR4/β-Klotho) → negative feedback; FXR also suppresses SREBP-1c → reduces lipogenesis. FXR agonists (obeticholic acid) treat primary biliary cholangitis; **FASN/ACC inhibitors** and ASBT inhibitors (elobixibat) are emerging.

### D9.4 Clinical correlations

- **Hypercholesterolemia** — FH (LDLR/APOB/PCSK9 mutations), polygenic; measured as LDL-C (Friedewald or direct), apoB, non-HDL-C; treated with statins (HMGR inhibition), ezetimibe (NPC1L1 cholesterol absorption inhibitor in intestine), PCSK9 mAbs, bempedoic acid (ATP-citrate lyase inhibitor — upstream of HMGR, liver-specific), inclisiran (siRNA against PCSK9).
- **Smith-Lemli-Opitz syndrome** — DHCR7 defect → 7-dehydrocholesterol accumulates → multiple malformations, intellectual disability; cholesterol supplementation partially helps.
- **Cerebrotendinous xanthomatosis** — CYP27A1 deficiency → bile acid synthesis defect → xanthomas, cataracts, neurological disease; treated with chenodeoxycholic acid.
- **Bile acid synthesis defects** — CYP7A1 deficiency, BAAT deficiency → cholestasis, fat malabsorption; treated with primary bile acid replacement (chenodeoxycholic/ursodeoxycholic acid).
- **Oxysterols** (24S, 27-hydroxycholesterol) are LXR ligands → regulate ABC transporters, inflammation; elevated oxysterols in atherosclerosis.

## D10. AMINO ACID METABOLISM IN DETAIL

### D10.1 Amino acid classification by metabolic fate

Amino acids partition into: **purely glucogenic** (most — feed pyruvate or TCA intermediates → glucose), **purely ketogenic** (leucine, lysine — → acetoacetate/acetyl-CoA only, cannot make glucose), **both glucogenic and ketogenic** (isoleucine, phenylalanine, tyrosine, tryptophan), and **special** (glycine, cysteine, serine — enter one-carbon metabolism or unusual pathways). This classification determines which amino acids can sustain gluconeogenesis during starvation — explaining why protein restriction patterns matter in urea cycle defects.

### D10.2 Catabolic entry points

- **Transamination**: amino group transferred to α-ketoglutarate (via GOT/AST or GPT/ALT) → glutamate; glutamate dehydrogenase (GDH) releases NH₄⁺ + regenerates α-KG — the entry into nitrogen disposal. Transamination is reversible — the mechanism of amino acid synthesis from keto-acids.
- **Oxidative deamination**: GDH (mitochondrial, NAD⁺/NADP⁺-dependent) is the major ammonia-generating step; also produces FADH₂/NADH.
- **Specialized deaminations**: serine/threonine dehydratase (PLP-dependent); histidase; phenylalanine/tyrosine via P450 systems; tryptophan via tryptophan pyrrolase.

### D10.3 Key amino acid pathways

- **Phenylalanine → tyrosine**: phenylalanine hydroxylase (PAH), tetrahydrobiopterin (BH4)-dependent, iron-containing; tyrosine then → L-DOPA → dopamine/norepinephrine/epinephrine (catecholamines); also melanin and thyroid hormone (via TPO). **PAH deficiency → phenylketonuria (PKU)** — most common aminoacidopathy in screened populations; untreated → severe intellectual disability, musty odor, hypopigmentation; treated with low-phenylalanine diet + BH4 (sapropterin) in responsive variants.
- **Tyrosine degradation**: tyrosine → homogentisic acid (via tyrosinase and homogentisate oxidase); defects → **alkaptonuria** (black urine, ochronotic arthritis — homogentisic acid polymerizes in connective tissue) or **tyrosinemia type I** (fumarylacetoacetate hydrolase defect → succinylacetone accumulation, liver failure; treated with nitisinone + diet).
- **Branched-chain amino acids (BCAA: leucine, isoleucine, valine)**: transamination → branched-chain α-ketoacids → **branched-chain α-ketoacid dehydrogenase (BCKDH)** — the committed step, structurally like PDH/α-KGDH (E1/E2/E3, thiamine, lipoamide, FAD). Defects → **maple syrup urine disease** (MSUD — neonates with maple-syrup odor, encephalopathy, ketoacidosis); treatment = BCAA-restricted diet, thiamine-responsive variant exists.
- **Methionine → SAM → homocysteine**: methionine adenosyltransferase makes **S-adenosylmethionine (SAM)** — the universal methyl donor; after demethylation → **S-adenosylhomocysteine (SAH)** → homocysteine. Homocysteine → methionine (B12/folate-dependent remethylation via methionine synthase) or → cystathionine → cysteine → glutathione (transsulfuration). **Homocysteine elevation** is a marker of B12/folate deficiency, MTHFR variants, renal failure, and independent vascular risk factor (mechanism debated — may be marker rather than cause).
- **Glycine**: smallest amino acid; enters one-carbon metabolism; also neurotransmitter (inhibitory in spinal cord/brainstem), component of collagen (with proline/hydroxyproline — vitamin C-dependent hydroxylation), creatine synthesis (with arginine via AGAT), and porphyrin synthesis (glycine + succinyl-CoA → ALA).
- **Cysteine**: synthesized from methionine via transsulfuration or from dietary cysteine; rate-limiting step for **glutathione** synthesis; **cystathionine β-synthase deficiency** → homocystinuria.
- **Serine**: synthesized from 3-phosphoglycerate (glycolytic intermediate) via phosphoserine pathway; or from glycine (reverse). Serine is a major one-carbon donor (via serine hydroxymethyltransferase → glycine + methylene-THF) and feeds sphingolipid/synthesis of phospholipids.

### D10.4 Urea cycle in detail

The **urea cycle** disposes of ammonia nitrogen — primarily in liver — at the cost of energy:

1. **Carbamoyl phosphate synthetase I (CPS1)**: NH₄⁺ + HCO₃⁻ + 2 ATP → carbamoyl phosphate — mitochondrial, rate-limiting, **N-acetylglutamate (NAG)** activated, only functional when amino acid degradation supplies nitrogen.
2. Carbamoyl phosphate + ornithine → **citrulline** (ornithine transcarbamylase, OTC — X-linked, the most common urea cycle defect).
3. Citrulline exits mitochondria → cytosol.
4. Citrulline + aspartate → **argininosuccinate** (ASS — argininosuccinate synthetase, requires ATP→AMP+PPi).
5. Argininosuccinate → arginine + fumarate (ASL — argininosuccinate lyase; fumarate → malate → OAA feeds TCA — links urea cycle to gluconeogenesis).
6. Arginine + H₂O → ornithine + **urea** (arginase — liver-specific, produces urea for excretion).

Net: 2 N atoms (one from NH₄⁺, one from aspartate) → 1 urea; costs 4 ATP equivalents (CPS1: 2, ASS: 2 via ATP→AMP); ornithine regenerated. **N-acetylglutamate synthase (NAGS)** deficiency → hyperammonemia despite normal CPS1; treated with N-carbamylglutamate (activates CPS1 allosterically — drug mimics NAG).

**Clinical**: urea cycle defects → **hyperammonemia** — plasma ammonia elevated, but unlike liver failure the transaminases may be normal or only modestly elevated (the defect is enzymatic, not hepatocellular); encephalopathy develops (ammonia crosses blood-brain barrier → astrocyte glutamine synthesis → osmotic swelling); treatment = nitrogen scavengers (sodium phenylbutyrate → phenylacetylglutamine, sodium benzoate → hippurate), dialysis for severe hyperammonemia, low-protein diet, liver transplant for severe defects. OTC deficiency is X-linked — males present neonatally; females can be symptomatic (heterozygous carriers). Citrullinemia types I (ASS) and II (citrin — transporter defect → neonatal cholestasis/adult neuropsychiatric); argininosuccinic aciduria; argininemia; hyperornithinemia-hyperammonemia-homocitrullinuria.

## D11. ONE-CARBON METABOLISM: FOLATE, B12 AND METHYLATION

### D11.1 The folate cycle

**Folate** (vitamin B9, tetrahydrofolate/THF) carries one-carbon units at oxidation states from formate (most oxidized) to methyl (most reduced):

- Serine + THF → glycine + **methylene-THF** (serine hydroxymethyltransferase — the major one-carbon entry).
- Methylene-THF → methenyl-THF → methenyl-THF → **methyl-THF** via **methylene-THF reductase (MTHFR)** — the key regulated enzyme, FAD-dependent, produces the methyl donor for homocysteine remethylation.
- Methyl-THF + homocysteine → methionine + THF (via **methionine synthase**, cobalamin/B12-dependent) — regenerates THF.
- Alternative: methylene-THF → 10-formyl-THF → purine synthesis (formyl groups donated to purine ring atoms); methyl-THF also involved.

**Folate deficiency** → impaired thymidylate synthesis (dTMP — requires 5,10-methylene-THF as both methyl donor and reductant via thymidylate synthase) and purine synthesis → **megaloblastic anemia** (impaired DNA synthesis → large immature erythroid precursors) and possibly increased cancer risk (colorectal — folate protects against uracil misincorporation). Deficiency causes: dietary insufficiency, malabsorption (celiac, tropical sprue), drugs (methotrexate inhibits DHFR — the therapeutic basis of chemotherapy; trimethoprim, sulfas), increased demand (pregnancy — neural tube defect prevention via periconceptional folate supplementation).

### D11.2 Vitamin B12 (cobalamin) metabolism

B12 is essential for **two reactions**:

1. **Methionine synthase**: methyl-THF + homocysteine → methionine — cytosolic, uses **methylcobalamin (MeCbl)**.
2. **Methylmalonyl-CoA mutase**: methylmalonyl-CoA → succinyl-CoA — mitochondrial, uses **adenosylcobalamin (AdoCbl, adenosylcobalamin)**.

B12 absorption is complex: dietary B12 bound to food protein → released by gastric acid/pepsin → binds **intrinsic factor** (produced by parietal cells) → ileal cubilin receptor uptake. Deficiency causes:

- **Pernicious anemia** (autoimmune — anti-parietal cell/anti-intrinsic factor antibodies → achlorhydria + no IF → B12 malabsorption) — most common cause in developed world.
- **Gastric surgery** (bariatric, gastrectomy → loss of IF-producing cells).
- **Food-bound malabsorption** (atrophic gastritis, metformin — reduces IF secretion and ileal uptake).
- **Genetic** — transcobalamin II deficiency, Imerslund-Gräsbeck (cubulin defect → B12 malabsorption with proteinuria).
- **Nitrous oxide** inactivates cobalamin → acute functional B12 deficiency (dental/OR abuse).

**B12 deficiency** → impaired methionine synthase → homocysteine accumulates AND methyl-THF cannot be regenerated → functional folate deficiency ("folate trap" — methyl-THF accumulates, THF depleted) → megaloblastic anemia AND methylmalonyl-CoA accumulates → odd-chain FA metabolism impaired → methylmalonic acidemia (MMA). Neurologic: **subacute combined degeneration** — demyelination of dorsal columns and corticospinal tracts (loss of myelin synthesis due to SAM/methionine deficiency) → paresthesias, ataxia, cognitive decline; may precede anemia. Diagnosis: serum B12 (low, but normal B12 can still be deficient — check MMA and homocysteine; MMA elevated in B12 deficiency but not folate deficiency — key discriminator).

### D11.3 Clinical integration

- **Megaloblastic anemia workup**: CBC shows macrocytic anemia (MCV >100 fL), hypersegmented neutrophils; B12 vs folate distinguished by MMA (elevated in B12 deficiency, normal in folate deficiency) and homocysteine (elevated in both); schilling test (historical — now largely replaced by antibody testing).
- **MTHFR C677T** polymorphism (~10-40% population heterozygotes, ~5-15% homozygotes) reduces MTHFR activity ~30-70% → elevated homocysteine → modest vascular risk increase (contested); not routinely treated but relevant to pregnancy (folate supplementation).
- **One-carbon stress in cancer**: rapidly dividing cells need nucleotides → upregulate folate pathway → antifolates (methotrexate, pemetrexed, 5-fluorouracil via thymidylate synthase) exploit this — the biochemical basis of chemotherapy.

## D12. PURINE METABOLISM

### D12.1 De novo synthesis

Purines (adenine, guanine — components of ATP, GTP, NAD, FAD, CoA, nucleic acids) are synthesized **de novo** in most tissues (liver, kidney, intestine, activated immune cells) from scratch — unlike pyrimidines which are made then attached to ribose-PRPP.

- **PRPP** (phosphoribosyl pyrophosphate) — made from ribose-5-P (PPP) + ATP by PRPP synthetase — is the activated ribose donor.
- **De novo pathway**: PRPP + glutamine → 5-phosphoribosylamine (committed step, amidophosphoribosyltransferase — feedback-inhibited by AMP/GMP) → glycine → formyl-THF (10-formyl) → glutamine → aspartate → CO₂ → IMP (inosine monophosphate — first complete purine) → AMP (via adenylosuccinate) or GMP (via xanthosine).
- The pathway is energetically expensive (~6 ATP equivalents per purine) — why salvage pathway (reusing hypoxanthine/guanine via HGPRT/APRT) exists and why proliferating cells prefer salvage.

### D12.2 Salvage and degradation

- **HGPRT** (hypoxanthine-guanine phosphoribosyltransferase): hypoxanthine + PRPP → IMP; guanine + PRPP → GMP — salvages purine bases; deficiency → **Lesch-Nyhan syndrome** (X-linked) — self-mutilation, dystonia, hyperuricemia, intellectual disability; HGPRT-deficient cells accumulate PRPP → drive de novo purine synthesis → hyperuricemia.
- **APRT** (adenine phosphoribosyltransferase): adenine + PRPP → AMP.
- **Adenosine deaminase (ADA)**: adenosine → inosine — deficiency → **severe combined immunodeficiency (SCID)** — toxic adenosine accumulation kills lymphocytes; treated with PEG-ADA enzyme replacement or gene therapy.
- **Purine degradation** → hypoxanthine → xanthine → **uric acid** via **xanthine oxidase** (also produces superoxide and is the target of allopurinol — which inhibits xanthine oxidase → lowers uric acid in gout).

### D12.3 Clinical correlations

- **Gout** — uric acid crystals deposit in joints; hyperuricemia from overproduction (HGPRT deficiency, myeloproliferative disorders, tumor lysis, high-purine diet) or underexcretion (renal, diuretics); treated with allopurinol (xanthine oxidase inhibitor — also used in tumor lysis prophylaxis) or febuxostat.
- **Tumor lysis syndrome** — chemotherapy destroys rapidly dividing cells → massive purine release → hyperuricemia + hyperphosphatemia + hyperkalemia → acute kidney injury; treated with rasburicase (recombinant urate oxidase) + hydration + allopurinol.
- **SCID (ADA deficiency)** — newborn screening can detect; treated with ADA-PEG enzyme replacement or lentiviral gene therapy (Strimvelis — first approved gene therapy for ADA-SCID).
- **Lesch-Nyhan** — HGPRT deficiency; behavioral phenotype (self-injury) is the hallmark; treatment is supportive.

## D13. PYRIMIDINE METABOLISM

### D13.1 De novo synthesis — cytosolic, different from purines

Pyrimidines (cytosine, thymine, uracil — components of RNA/DNA) are synthesized as free bases then attached to PRPP:

- **CPS II** (cytosolic — NOT the mitochondrial urea cycle CPS I): glutamine + HCO₃⁻ + 2 ATP → carbamoyl phosphate — the committed step, inhibited by UTP (feedback).
- Carbamoyl phosphate + aspartate → carbamoylaspartate (aspartate transcarbamylase — ATCase, the classic allosterically regulated enzyme — inhibited by CTP, activated by ATP).
- → dihydroorotate → (dihydroorotate dehydrogenase — mitochondrial, ubiquinone-linked — the only membrane-associated step in pyrimidine synthesis) → **orotate** → orotate phosphoribosyltransferase + PRPP → **UMP** (uridine monophosphate — first complete pyrimidine nucleotide).
- UMP → UDP → UTP → CTP (via CTP synthetase — glutamine + ATP); UDP → dUDP → **thymidine monophosphate (dTMP)** via **thymidylate synthase** — requires **methylene-THF** (folate-dependent methyl donor, oxidized to DHF — why folate deficiency causes both purine AND pyrimidine defects) — the target of **5-fluorouracil** (thymidylate synthase inhibitor) and the rationale for leucovorin rescue.
- dUMP → dUTP → dTTP via ribonucleotide reductase (converts NDP→dNDP — requires thioredoxin/glutaredoxin — target of hydroxyurea).

### D13.2 Degradation and salvage

Pyrimidines degrade to β-alanine (from CTP/UMP) and β-aminoisobutyric acid (from dTMP) — excreted in urine; orotate accumulates in **orotic aciduria**. Salvage: uridine/cytidine kinases phosphorylate nucleosides; thymidine kinase phosphorylates thymidine (target of AZT, acyclovir).

### D13.3 Clinical correlations

- **Orotic aciduria** — UMP synthase deficiency (bifunctional enzyme: orotate phosphoribosyltransferase + OMP decarboxylase) → orotic acid accumulation, megaloblastic anemia unresponsive to B12/folate (because the defect is downstream of folate use); treated with uridine supplementation (bypasses the defect). Distinguished from B12/folate deficiency by massive orotic aciduria with normal B12/folate levels.
- **Hereditary orotic aciduria (urea cycle mimic)**: OTC deficiency can also cause orotic aciduria (carbamoyl phosphate accumulates → diverted to pyrimidine synthesis) — orotic aciduria is a clue to urea cycle defects; distinguish by plasma ammonia (high in urea cycle, normal in orotic aciduria).
- **5-fluorouracil** — thymidylate synthase inhibitor; toxicity managed with leucovorin (folinic acid — provides reduced folate); DPD (dihydropyrimidine dehydrogenase) deficiency → fatal 5-FU toxicity (DPYD pharmacogenetic testing).
- **Ribonucleotide reductase defects** → immunodeficiency (dTMP synthesis impaired → lymphocyte proliferation failure).
- **CPS II deficiency** → intellectual disability, seizures.

## D14. GLYCOGEN METABOLISM

### D14.1 Glycogen structure and function

Glycogen is a branched glucose polymer (α-1,4-linked chains with α-1,6 branches every ~8-12 residues) stored primarily in **liver** (~100 g — maintains blood glucose) and **skeletal muscle** (~400 g — local fuel for contraction). Glycogen is synthesized from UDP-glucose by **glycogen synthase** (extends α-1,4 chains; requires a primer — glycogenin initiates the first 8 glucose residues) and branched by **glycogen branching enzyme** (transfers 7-residue segments to create α-1,6 branches — increases solubility and provides many non-reducing ends for rapid mobilization/degradation).

### D14.2 Glycogenolysis

**Glycogen phosphorylase** cleaves α-1,4 glycosidic bonds from non-reducing ends → glucose-1-P (which isomerizes to G6P via phosphoglucomutase — same enzyme used in both directions). Branches are handled by **debranching enzyme** (α-1,6-glucosidase + 4-α-glucanotransferase — transfers 3 glucose residues to adjacent chain, then hydrolyzes the α-1,6 branch point). Liver glycogen → G6P → glucose-6-phosphatase → free glucose released to blood; muscle glycogen → G6P → glycolysis locally (no G6Pase).

**Regulation**: phosphorylase is activated by phosphorylation (via PKA → phosphorylase kinase → phosphorylase — cAMP cascade downstream of glucagon/epinephrine in liver, epinephrine in muscle) and by AMP (muscle — low energy → active); inhibited by ATP and glucose-6-P (high energy/glucose → inactive). Insulin activates protein phosphatase 1 → dephosphorylates phosphorylase → inactive (glycogenesis favored); also activates glycogen synthase via dephosphorylation. **Glycogen synthase** is activated by dephosphorylation (PP1) and G6P (allosteric), inhibited by phosphorylation (PKA) and G6P depletion.

### D14.3 Clinical correlations

- **Glycogen storage diseases (GSDs)** — defects in glycogen enzymes → organ-specific accumulation:
  - **GSD I (von Gierke)**: glucose-6-phosphatase deficiency → fasting hypoglycemia, hepatomegaly, lactic acidosis, hyperuricemia, hyperlipidemia; treated with frequent feeding/continuous glucose infusion, cornstarch.
  - **GSD II (Pompe disease)**: lysosomal acid α-glucosidase deficiency → glycogen accumulates in lysosomes → cardiomyopathy (infantile lethal) + myopathy; treated with enzyme replacement therapy (alglucosidase alfa) — first GSD with effective ERT.
  - **GSD III (Cori disease)**: debranching enzyme deficiency → hypoglycemia, hepatomegaly, mild myopathy; cannot fully mobilize glycogen (branches accumulate).
  - **GSD IV (Andersen disease)**: branching enzyme deficiency → abnormal glycogen (fewer branches) → cirrhosis, early death.
  - **GSD V (McArdle disease)**: muscle glycogen phosphorylase deficiency → exercise intolerance, myoglobinuria ("second wind" phenomenon), no glycogen breakdown in muscle; lactate does not rise with exercise (blocked at phosphorylase).
  - **GSD VI (Hers disease)**: liver phosphorylase deficiency → mild hypoglycemia, hepatomegaly.
  - **GSD IX**: phosphorylase kinase defects → hypoglycemia, hepatomegaly, mild.
  - **GSD 0 (glycogen synthase deficiency)**: no glycogen accumulation — fasting hypoglycemia only; rare.
- **Diabetes glycogen handling**: insulin stimulates glycogen synthesis; hyperglycemia → excess glycogen deposition → hepatomegaly in poorly controlled diabetes (glycogen is one component of hepatic steatosis alongside fat).

## D15. THE GLUCOSE-ALANINE AND CORI CYCLES

### D15.1 Glucose-alanine cycle (Cahill cycle)

Between muscle and liver, amino acid and glucose metabolism are coupled:

- In **exercising muscle**: pyruvate accumulates from glycolysis; alanine aminotransferase (ALT/GPT) transaminates pyruvate + glutamate → alanine + α-KG. Alanine is released to blood.
- In **liver**: alanine is taken up and transaminated back → pyruvate → gluconeogenesis → glucose released to blood.
- Net effect: muscle exports nitrogen (as alanine) and the carbon skeleton (via pyruvate→glucose) is returned as glucose; the glutamate/α-KG shuttle carries the amino group. This is a major mechanism of gluconeogenesis during prolonged exercise/starvation — alanine is the principal gluconeogenic amino acid.
- **Clinical**: the cycle explains why serum alanine (ALT) reflects both liver injury AND muscle catabolism — ALT is elevated in rhabdomyolysis, not just hepatitis; the glucose-alanine cycle is also relevant in cancer cachexia (tumor-induced muscle wasting → alanine release → hepatic GNG).

### D15.2 Cori cycle (lactic acid cycle)

- In **anaerobic muscle** (or any tissue with NAD⁺ regeneration limited by ETC capacity): pyruvate → lactate via LDH, exporting lactate and NADH-equivalent reducing power.
- Lactate travels to **liver** → converted back to pyruvate (LDH) → gluconeogenesis → glucose → released to blood → muscle reuses glucose.
- Net cost: glycolysis makes 2 ATP per glucose in muscle; GNG costs 6 ATP in liver — **the cycle is energetically wasteful** (4 ATP lost per cycle) — but it allows muscle to keep glycolyzing without mitochondria/oxygen while clearing lactate that would otherwise accumulate → acidosis.
- **Clinical**: elevated lactate in sepsis, shock, hypoxia (type A lactic acidosis — tissue hypoperfusion) or without hypoxia (type B — metformin, thiamine deficiency, mitochondrial disease, malignancy); the Cori cycle activity is reflected in lactate:pyruvate ratio (>20 suggests mitochondrial/ETC defect vs <20 suggests hypoperfusion).
- **Lactate clearance**: the liver clears ~60-70% of lactate; kidney and heart also consume it; lactate is not merely a waste product — it is a fuel (heart preferentially oxidizes lactate) and a signaling molecule (HIF-1α stabilization, histone lactylation — emerging epigenetic role).

### D15.3 Integration

The two cycles together form the inter-organ nitrogen and carbon shuttle that allows muscle to function anaerobically while liver maintains blood glucose — the metabolic basis of the Cahill cycle during prolonged fasting/starvation: adipose tissue releases fatty acids → muscle oxidizes them → muscle releases alanine → liver converts to glucose → brain/erythrocytes use glucose → RBCs release CO₂ — a complete substrate cycle sustaining life without dietary intake for weeks.

---

*End of Part 003. Part 004 will apply enzyme kinetics, electrophoresis, tumor markers, therapeutic drug monitoring, toxicology, metabolic bone disease, porphyria, lysosomal storage screening, and newborn screening chemistry — the clinical biochemistry deepening chapters.*
