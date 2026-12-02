---
title: "DOMAIN 09 — BIOCHEMISTRY AND CLINICAL BIOCHEMISTRY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_009/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
department: "II — Biological Sciences"
domain: 09 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 004"
blueprint_reference: "`blueprint/department_02_biological.md` (Domain 9)"
---
# DOMAIN 09 — BIOCHEMISTRY AND CLINICAL BIOCHEMISTRY

## Treatise on the Chemical Basis of Life and Disease

**Department:** II — Biological Sciences
**Domain:** 09 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 004
**Blueprint reference:** `blueprint/department_02_biological.md` (Domain 9)

---


## TREATISE — PART 004: CLINICAL BIOCHEMISTRY — ENZYME KINETICS, TUMOR MARKERS, DRUG MONITORING AND TOXICOLOGY

*Part 003 detailed the metabolic machinery. This installment deepens the clinical laboratory: enzyme kinetics as the quantitative foundation of diagnostic enzymology, protein electrophoresis, tumor markers, therapeutic drug monitoring, toxicology, metabolic bone disease, porphyria, lysosomal storage screening, and newborn screening — with a synthesis and glossary closing the domain so far.*

## D15. ENZYME KINETICS AND DIAGNOSTIC ENZYMOLOGY

### D15.1 Michaelis-Menten kinetics

The catalytic rate of an enzyme-catalyzed reaction follows saturation kinetics — rate rises with substrate concentration then plateaus at Vmax when all enzyme is bound:

**v = Vmax · [S] / (Km + [S])**

- **Vmax** — maximum velocity when enzyme is saturated; proportional to [E]total.
- **Km** — Michaelis constant; substrate concentration at half-Vmax; a measure of apparent affinity (lower Km = higher affinity for most enzymes). At [S]=Km, v=Vmax/2.
- **kcat** — turnover number (molecules substrate per enzyme per second at saturation); **kcat/Km** — the specificity constant — measures catalytic efficiency and substrate preference at low [S].
- Lineweaver-Burk double-reciprocal plots (1/v vs 1/[S]) linearize the equation — historically used for kinetic analysis but amplify error at low [S]; modern assays use nonlinear fitting.

**Physiological relevance**: most enzymes operate far below saturation in vivo ([S] << Km), so small changes in substrate or enzyme level produce near-proportional changes in rate — which is why serum enzyme levels (released from damaged cells) are sensitive markers of tissue injury.

### D15.2 Inhibition — the clinical pharmacology of enzyme assays

Inhibitors reduce enzyme activity by different mechanisms, distinguishable by how they affect apparent Km and Vmax:

- **Competitive inhibition**: inhibitor competes with substrate for the active site. Increasing [S] outcompetes inhibitor → Vmax unchanged (reachable at high [S]), apparent Km increased. Classic examples: **malonate** inhibits succinate dehydrogenase (competes with succinate); **methotrexate** inhibits DHFR (competes with folate); many drugs are competitive enzyme inhibitors.
- **Noncompetitive inhibition**: inhibitor binds elsewhere (allosteric site) → reduces Vmax without changing Km; cannot be overcome by substrate. Pure noncompetitive is rare; most real inhibitors are **mixed** — bind both active and allosteric sites with different affinities → both Km and Vmax change.
- **Uncompetitive inhibition**: inhibitor binds only the enzyme-substrate complex (ES) → decreases both Vmax and Km; rare but seen with some inhibitors.
- **Irreversible inhibition**: covalent modification of active site → permanent inactivation. Examples: **aspirin** acetylates COX-1/2 serine → irreversible platelet inhibition (~7-10 day effect — platelet lifespan); **organophosphates** phosphorylate acetylcholinesterase serine → irreversible until new enzyme synthesized (~weeks); **penicillin** acylates transpeptidase; **PPIs** (omeprazole) irreversibly inhibit H⁺/K⁺-ATPase; **clopidogrel** active metabolite irreversibly blocks P2Y12.

**Diagnostic relevance**: endogenous inhibitors affect measured enzyme activity — e.g., hemolysis releases substances that interfere; lipemia/hemolysis/icterus interfere with photometric assays; heterophile antibodies cause falsely elevated immunoassays (e.g., troponin, hCG — "hook effect" at very high analyte also causes falsely low results in one-step assays). Understanding inhibition types is essential for interpreting drug-enzyme interactions and designing assays.

### D15.3 Allosteric regulation

Many metabolic enzymes are regulated allosterically — binding of effector molecules at sites distinct from the active site changes activity without covalent modification:

- **Homotropic** effectors — substrate itself activates (positive cooperativity — sigmoidal kinetics, e.g., hemoglobin though not an enzyme; PFK-1 shows cooperativity for F6P).
- **Heterotropic** effectors — different molecules: **activators** (F2,6BP for PFK-1, AMP/ADP for PFK-1, citrate for ACC, acetyl-CoA for pyruvate carboxylase) and **inhibitors** (ATP, citrate for PFK-1, palmitoyl-CoA for ACC, malonyl-CoA for CPT1).
- **Covalent regulation** — phosphorylation/dephosphorylation (glycogen phosphorylase, pyruvate kinase, ACC, HMGR, PFKFB), acetylation, ubiquitination (HMGR degradation).
- **Allosteric enzymes show sigmoidal kinetics** rather than Michaelis-Menten hyperbola — the velocity curve is S-shaped, with a threshold effect; this allows sensitive switching between active/inactive states and is exploited in drug design targeting allosteric sites (e.g., PFKFB3 inhibitors, IDH inhibitors).

### D15.4 Isoenzymes and tissue markers

Isoenzymes are different gene products catalyzing the same reaction but with different tissue distribution, kinetic properties, or regulatory characteristics — clinically exploited to localize tissue injury:

**Creatine kinase (CK)**:
- **CK-MM** — skeletal/cardiac muscle, ubiquitous; **CK-MB** — cardiac muscle (~20% of cardiac CK) — the classic cardiac marker (now superseded by troponin for MI diagnosis but still used for reinfarction and CK-MB mass assays); **CK-BB** — brain, smooth muscle, GI — normally absent in serum.
- CK-MB rises within 3-6 h of MI, peaks 12-24 h, returns to baseline in 48-72 h; CK total peaks later and stays elevated longer; CK-MB/total CK ratio >2.5% suggests cardiac source, <2.5% suggests skeletal muscle.
- **Macro-CK** — CK bound to IgG (type 1) or mitochondrial CK oligomers (type 2) — causes persistently elevated CK without disease; must be recognized to avoid misdiagnosis.

**Lactate dehydrogenase (LDH)**:
- Five isoenzymes (LDH-1 through LDH-5) formed by combining M (muscle) and H (heart) subunits; LDH-1 = H4 (heart, RBC), LDH-5 = M4 (liver, skeletal muscle).
- **LDH-1 > LDH-2** ("flipped ratio") is classically associated with **MI** (though troponin superseded it); also hemolysis (RBC LDH-1), megaloblastic anemia, renal infarction.
- **LDH-5 predominance** → liver disease, skeletal muscle injury, hemolysis can also elevate.
- LDH is extremely nonspecific — elevated in virtually any tissue injury, hemolysis, malignancy, megaloblastic anemia; mainly useful as a general marker of cell turnover, not for localization without isoenzyme electrophoresis.

**Other clinically important enzymes**:
- **Aspartate aminotransferase (AST)** — mitochondrial + cytosolic; heart, liver, muscle, RBC; rises in hepatitis, MI (replaced by troponin), muscle injury.
- **Alanine aminotransferase (ALT/GPT)** — cytosolic, liver-predominant; more liver-specific than AST.
- **Alkaline phosphatase (ALP)** — liver/bone/intestinal/placental isoforms; GGT distinguishes hepatic vs bone source.
- **Amylase/lipase** — pancreatic; lipase more specific for acute pancreatitis.
- **Aldolase, enolase, pyruvate kinase** — tumor markers (neuroblastoma, small cell lung cancer, respectively) — rarely used now.
- **Acetylcholinesterase** — measured in organophosphate poisoning (depressed RBC AChE indicates significant exposure; butyrylcholinesterase/pseudocholinesterase is more sensitive early marker).
- **Glucose-6-phosphate dehydrogenase (G6PD)** — quantitative assay for deficiency before oxidative drugs (primaquine, rasburicase, certain antibiotics).
- **Porphobilinogen deaminase, ALA dehydratase, uroporphyrinogen decarboxylase** — porphyria screening.
- **Lysosomal enzymes** (acid α-glucosidase, α-galactosidase A, iduronate-2-sulfatase, etc.) — newborn screening for lysosomal storage diseases via dried blood spot enzyme assays.

**Interpretive principles**: isoenzyme patterns allow tissue localization when the enzyme is nonspecific (LDH, ALP, CK); but isoenzyme electrophoresis has been largely replaced by immunoassays and mass spectrometry; the biochemical logic — that different tissues express different enzyme variants with different kinetic/regulatory properties — underlies all enzyme-based diagnostics.

## D16. PROTEIN ELECTROPHORESIS

### D16.1 Serum protein electrophoresis (SPEP)

Serum total protein is separated by charge/mass into fractions on agarose or cellulose acetate gel (or capillary electrophoresis — now more common):

- **Albumin** (~60%, 3.5-5.5 g/dL) — smallest, most negatively charged at pH 8.6 → migrates fastest; main oncotic protein; carrier for drugs/bilirubin/calcium/FA.
- **α1-globulins** — α1-antitrypsin (protease inhibitor), α1-acid glycoprotein; increase in inflammation.
- **α2-globulins** — haptoglobin, ceruloplasmin, α2-macroglobulin; increase in inflammation, decrease haptoglobin in hemolysis (haptoglobin binds free hemoglobin → cleared → low haptoglobin is a hemolysis marker).
- **β-globulins** — transferrin (iron transport — increases in iron deficiency), complement C3/C4, β-lipoprotein; β-γ bridging in liver disease.
- **γ-globulins** — immunoglobulins (IgG, IgA, IgM) — polyclonal in inflammation/infection, monoclonal spike in plasma cell dyscrasias.

### D16.2 Clinical patterns

- **Polyclonal gammopathy** — diffuse γ increase — chronic inflammation, infection, autoimmune disease, cirrhosis (hypergammaglobulinemia is characteristic of cirrhosis — immunoglobulins from chronic antigenic stimulation by gut-derived toxins bypassing failing liver).
- **Monoclonal gammopathy** — sharp "M-spike" in γ or β-γ region — **multiple myeloma, monoclonal gammopathy of undetermined significance (MGUS), Waldenström macroglobulinemia, AL amyloidosis, heavy chain disease**. Confirmed by **immunofixation** (identifies heavy/light chain type) and **serum free light chain assay** (κ/λ ratio — more sensitive for light chain disease). Quantification guides prognosis (e.g., >3 g/dL M-protein + CRAB features → myeloma).
- **Hypogammaglobulinemia** — decreased γ — immunodeficiency (Bruton's X-linked agammaglobulinemia — no B cells → very low IgG/IgM; common variable immunodeficiency; IgA deficiency — most common immunodeficiency).
- **A:G ratio reversal** — albumin low + globulins high → cirrhosis, nephrotic syndrome (albumin loss), chronic inflammation.
- **β-γ bridging** — liver disease (polymerized IgA).

### D16.3 Urine protein electrophoresis

Detects **Bence Jones protein** (free immunoglobulin light chains — κ or λ) in urine — characteristic of multiple myeloma; also detects tubular proteinuria (low-molecular-weight proteins like β2-microglobulin — overflow in myeloma, or endogenous overproduction). **Urine albumin:creatinine ratio** quantifies albuminuria for CKD staging.

### D16.4 Capillary electrophoresis and immunoassays

Modern protein analysis uses **capillary zone electrophoresis (CZE)** — higher resolution, faster, smaller sample volume, automated; separates proteins by charge/size with UV detection. **Mass spectrometry** (MALDI-TOF, LC-MS/MS) identifies proteins by mass — used for monoclonal protein identification, hemoglobin variants, and increasingly for protein biomarkers.

## D17. TUMOR MARKERS

### D17.1 General principles

Tumor markers are substances produced by or released from tumor cells (or host response) that can be measured in blood/urine/tissue. Their clinical utility is limited by: (a) **lack of specificity** — most are elevated in benign conditions; (b) **lack of sensitivity** — many tumors don't produce them; (c) they are best used for **monitoring treatment response and detecting recurrence**, not screening or diagnosis (with exceptions like PSA screening debate, AFP in hepatocellular carcinoma surveillance). A marker is useful if it correlates with tumor burden, responds to therapy, and predicts recurrence.

### D17.2 Major markers

**Carcinoembryonic antigen (CEA)**:
- Glycoprotein normally produced by fetal GI tract; expressed by colorectal cancer (~70%), pancreatic, gastric, lung, breast cancers.
- Serum CEA >5 ng/mL (upper limit of normal) suggests malignancy; levels correlate with tumor burden; used primarily for **post-treatment monitoring of colorectal cancer** (rising CEA after resection → recurrence); also elevated in smoking, COPD, inflammatory bowel disease, pancreatitis, cirrhosis — nonspecific.
- CEA is not recommended for screening (insufficient sensitivity/specificity).

**Alpha-fetoprotein (AFP)**:
- Fetal liver protein; elevated in **hepatocellular carcinoma (HCC)** (~60-70% of HCCs produce AFP), **yolk sac tumors**, germ cell tumors, and in pregnancy (normal fetal), hepatic regeneration after hepatitis/cirrhosis.
- Used for **HCC surveillance** in cirrhosis (AFP + ultrasound every 6 months); AFP >400 ng/mL highly suggestive of HCC but not diagnostic (imaging required); also monitored in testicular cancer (non-seminomatous germ cell tumors) and yolk sac tumors.
- In pregnancy, AFP is part of the **quad screen** (with hCG, estriol, inhibin-A) for Down syndrome risk (low AFP → risk) and neural tube defect risk (high AFP → risk).

**CA-125**:
- Mucin glycoprotein expressed by ovarian, endometrial, fallopian tube, and other epithelial cancers; also expressed in normal tissues (peritoneum, pleura, pericardium) → elevated in benign conditions: menstruation, endometriosis, PID, ovarian cysts, ascites, heart failure, cirrhosis, peritoneal dialysis.
- Primarily used for **monitoring ovarian cancer treatment response and detecting recurrence**; not recommended for general screening (low sensitivity for early-stage disease, poor specificity); FDA approved for postmenopausal women with pelvic mass to assess likelihood of malignancy.

**CA19-9**:
- Sialylated Lewis antigen (sialyl-Lewis a) expressed by pancreatic, biliary, gastric, colorectal cancers; also elevated in pancreatitis, cholangitis, biliary obstruction, liver disease.
- Most useful for **pancreatic cancer monitoring** — high levels (>1000 U/mL) suggest advanced disease; not useful for screening (low sensitivity for early pancreatic cancer); also monitored in cholangiocarcinoma and colorectal cancer.

**Prostate-specific antigen (PSA)**:
- Serine protease produced by prostate epithelium; elevated in prostate cancer, benign prostatic hyperplasia, prostatitis, recent ejaculation, catheterization, cycling.
- Used for prostate cancer screening (controversial — USPSTF recommends shared decision-making for 55-69; routine screening not recommended >70) and for monitoring treatment response/recurrence.
- **Free PSA ratio** helps distinguish cancer (low free:total ratio ~<0.10) from BPH; **PSA velocity/density** (PSA per prostate volume on ultrasound) improves specificity; **4Kscore** and **PHI** (prostate health index — combines total/free PSA, proPSA, tPSA) improve risk stratification.

**Human chorionic gonadotropin (hCG)**:
- Glycoprotein hormone (α + β subunits) produced by placenta and by trophoblastic tumors (choriocarcinoma, germ cell tumors, some lung cancers).
- Used for: pregnancy testing/monitoring (quantitative hCG trends — doubling every 48h in early viable pregnancy; plateau/fall suggests ectopic/miscarriage), gestational trophoblastic disease monitoring (choriocarcinoma — hCG is both diagnostic and therapeutic target), germ cell tumor monitoring (hCG + AFP together), and as tumor marker in testicular cancer.
- β-hCG subunit is more specific than total hCG; "hook effect" in very high hCG (choriocarcinoma) can cause falsely low one-step assay results → dilute sample or use different assay.

**Other markers**:
- **CA15-3** — breast cancer monitoring (less sensitive than CEA/CA27.29).
- **CA27.29** — breast cancer monitoring.
- **HE4** — ovarian cancer (used with CA125 in ROMA algorithm for ovarian cancer risk).
- **NSE (neuron-specific enolase)** — small cell lung cancer, neuroblastoma.
- **ProGRP (pro-gastrin-releasing peptide)** — small cell lung cancer.
- **CYFRA21-1, SCC antigen** — non-small cell lung cancer (CYFRA21-1 for squamous, SCC for squamous cell).
- **AFP, hCG, LDH** — germ cell tumor panel.
- **β-hCG, inhibin** — ovarian sex cord-stromal tumors.
- **Calcitonin** — medullary thyroid cancer.
- **Thyroglobulin** — differentiated thyroid cancer monitoring (after thyroidectomy + RAI ablation).
- **Neuron-specific markers** — chromogranin A (neuroendocrine tumors).

**Clinical principle**: tumor markers are adjuncts to diagnosis, not replacements — a rising marker with negative imaging should prompt investigation; a normal marker does not exclude malignancy; serial trends are more informative than single values; reference intervals vary by assay and should be method-specific.

## D18. THERAPEUTIC DRUG MONITORING (TDM)

### D18.1 Principles of TDM

Therapeutic drug monitoring measures drug concentrations to optimize efficacy and minimize toxicity when: (a) the drug has a **narrow therapeutic index** (small difference between effective and toxic concentrations); (b) there is a **documented concentration-effect relationship**; (c) pharmacokinetics vary widely between patients (due to genetics, organ function, drug interactions, adherence); (d) the drug is difficult to monitor clinically (toxicity may be subtle or delayed). TDM is most established for: digoxin, lithium, phenytoin, valproate, carbamazepine, aminoglycosides (gentamicin, tobramycin), vancomycin, tacrolimus, cyclosporine, theophylline, methotrexate (high-dose), sirolimus, everolimus.

### D18.2 Specific drugs

**Digoxin**:
- Cardiac glycoside inhibiting Na⁺/K⁺-ATPase → increased intracellular Na⁺ → reduced Na⁺/Ca²⁺ exchanger activity → increased intracellular Ca²⁺ → increased contractility (positive inotrope); also slows AV node conduction (rate control in AF).
- Narrow therapeutic index: therapeutic ~0.5-2.0 ng/mL; toxicity >2.0 (some say >1.5 in elderly/renal impairment). Toxicity: nausea, vomiting, visual disturbances (yellow-green halos — xanthopsia), arrhythmias (bigeminy, AV block, ventricular tachycardia).
- Pharmacokinetics: oral bioavailability ~60-80%, long half-life ~36-48h (longer in renal impairment — renally cleared), steady state ~5-7 days; **measure trough level before next dose** (steady state); distribution phase causes initially high levels — wait ≥6h post-dose for accurate level; renal function is the main determinant — dose adjust in CKD; drug interactions (amiodarone, verapamil, quinidine increase levels — P-gp inhibition; diuretics cause hypokalemia → increased toxicity).
- Digoxin-specific Fab antibody fragments (Digibind) for severe toxicity/life-threatening arrhythmia — bind digoxin → inactive complex → renal excretion.

**Lithium**:
- Mood stabilizer for bipolar disorder; mechanism involves inhibition of inositol monophosphatase, GSK-3β, and effects on neurotransmitter release.
- Narrow therapeutic index: therapeutic 0.6-1.2 mmol/L (some labs 0.8-1.2); toxicity >1.5, severe >2.0. Toxicity: nausea, tremor, confusion, ataxia, seizures, coma; chronic toxicity → nephrogenic diabetes insipidus, hypothyroidism, hyperparathyroidism.
- Pharmacokinetics: oral bioavailability ~100%, ~half-life 18-36h (longer in elderly/renal impairment), steady state ~5-7 days; **measure trough 12h after last dose**; renal clearance is primary — dose adjust in CKD; dehydration, NSAIDs, ACE inhibitors, thiazides reduce lithium clearance → toxicity; sodium depletion increases reabsorption.
- Monitoring: trough level every 3-6 months when stable, more frequently during titration/illness/medication changes; also monitor TSH, creatinine, calcium periodically.

**Phenytoin**:
- Anticonvulsant; blocks voltage-gated Na⁺ channels → stabilizes neuronal membranes.
- **Nonlinear (saturable) pharmacokinetics** — zero-order elimination at therapeutic concentrations → small dose changes cause large level changes; therapeutic 10-20 µg/mL (total); free (unbound) 1-2 µg/mL — **phenytoin is highly protein-bound (~90%)** → hypoalbuminemia, uremia, pregnancy increase free fraction → measure free phenytoin in these conditions.
- Toxicity: nystagmus (>20), ataxia (>30), confusion/coma (>40); chronic → gingival hyperplasia, hirsutism, osteomalacia, folate deficiency, lymphadenopathy, drug-induced lupus.
- Drug interactions: many — CYP induction (phenytoin induces its own metabolism → autoinduction), warfarin, oral contraceptives, many anticonvulsants.

**Valproate (valproic acid)**:
- Broad-spectrum anticonvulsant; also mood stabilizer, migraine prophylaxis; mechanism involves Na⁺ channel blockade, GABA enhancement, HDAC inhibition.
- Therapeutic 50-100 µg/mL (total); free fraction ~10% (hypoalbuminemia increases free); toxicity: tremor, drowsiness, thrombocytopenia, hepatotoxicity (idiosyncratic — monitor LFTs), pancreatitis, hyperammonemia (measure ammonia if suspected — can occur with normal LFTs), teratogenic (neural tube defects — avoid in pregnancy).
- Pharmacokinetics: oral bioavailability good, half-life ~9-16h, steady state ~3-5 days; highly protein-bound (~90%); drug interactions (enzyme inhibition — increases warfarin, phenytoin levels; carbapenems reduce levels).

**Carbamazepine**:
- Anticonvulsant, mood stabilizer, trigeminal neuralgia; Na⁺ channel blocker.
- Therapeutic 4-12 µg/mL; autoinduction of metabolism (CYP3A4) → levels fall over first weeks — monitor during titration; toxicity: diplopia, ataxia, hyponatremia (SIADH-like), aplastic anemia (rare but serious — monitor CBC), Stevens-Johnson syndrome (HLA-B*1502 association in Asian populations — genetic screening before use in high-risk populations).
- Drug interactions: potent CYP3A4 inducer — many interactions (reduces warfarin, oral contraceptives, many drugs).

**Aminoglycosides (gentamicin, tobramycin, amikacin)**:
- Bactericidal antibiotics binding bacterial 30S ribosome; used for serious Gram-negative infections.
- Narrow therapeutic index: toxicity = nephrotoxicity (proximal tubule damage → rising creatinine) and ototoxicity (vestibular/cochlear — irreversible).
- Pharmacokinetics: IV only, poor oral bioavailability, renal clearance, half-life ~2h (normal renal function, longer in renal impairment); **once-daily dosing** is standard (extended interval — maximizes concentration-dependent killing, allows drug-free interval for renal recovery) — target peak (30 min post-infusion) 5-10 µg/mL for gentamicin/tobramycin, trough (<1 µg/mL) undetectable.
- Monitoring: peak/trough levels in renal impairment, prolonged therapy (>5-7 days), or when toxicity suspected; also monitor creatinine daily.

**Vancomycin**:
- Glycopeptide antibiotic for MRSA, C. difficile (oral), other Gram-positive infections; inhibits cell wall synthesis (binds D-Ala-D-Ala).
- Narrow therapeutic index: target trough 10-15 µg/mL (serious infections 15-20) for intermittent dosing; AUC-guided dosing (AUC/MIC ≥400) is now preferred for serious infections — requires two levels (peak/trough) or Bayesian software.
- Toxicity: nephrotoxicity (rising creatinine — worse with concomitant aminoglycosides/piperacillin-tazobactam/contrast), ototoxicity (rare), "red man syndrome" (infusion reaction — histamine release, not allergy).
- Pharmacokinetics: IV only, renal clearance, half-life ~4-6h (normal renal function); monitor trough before next dose; adjust for renal function; continuous infusion alternative (target steady-state 20-25 µg/mL).

**Tacrolimus (FK506)**:
- Calcineurin inhibitor immunosuppressant — prevents T-cell activation; used in transplant (liver, kidney, heart, lung) and some autoimmune diseases.
- Narrow therapeutic index: target trough 5-15 ng/mL (varies by transplant type/time post-transplant); toxicity: nephrotoxicity (common — vasoconstriction + direct tubular toxicity), neurotoxicity (tremor, seizures), hyperglycemia, hypertension, hyperkalemia, diarrhea.
- Pharmacokinetics: oral bioavailability variable (~25%, food decreases absorption — take fasting), half-life ~12h, CYP3A4 substrate — many drug interactions (azole antifungals, macrolides, calcium channel blockers increase levels; rifampin, carbamazepine, phenytoin decrease); monitor trough before next dose; also monitor creatinine, glucose, potassium.

### D18.3 TDM methodology

- **Specimen timing**: trough (immediately before next dose) for most drugs; peak for aminoglycosides (30 min post-infusion); steady state required (≥4-5 half-lives); timing relative to dose is critical — a "level" without timing context is uninterpretable.
- **Assays**: immunoassays (EMIT, FPIA — most common), HPLC (more specific), LC-MS/MS (gold standard for many drugs — most accurate, less interference); therapeutic ranges are method-specific — a level from one assay may not be comparable to another.
- **Free vs total drug**: highly protein-bound drugs (phenytoin, valproate, some others) → measure free (unbound) levels in hypoalbuminemia, renal failure, pregnancy, critical illness.
- **Pharmacokinetic calculations**: clearance (CL = dose/AUC), volume of distribution (Vd = dose/C0), half-life (t½ = 0.693·Vd/CL); loading dose = Vd × target concentration / bioavailability; maintenance dose = CL × target concentration / bioavailability.

## D19. TOXICOLOGY

### D19.1 General principles

Clinical toxicology distinguishes **acute poisoning** (single large exposure) from **chronic exposure** (occupational, environmental, iatrogenic). Laboratory assessment depends on the toxin: some are measured directly (heavy metals, drugs, CO-hemoglobin, methemoglobin), others by biomarkers of effect (liver enzymes for hepatotoxins, ECG for cardiotoxins), others by history + clinical syndrome (many toxins have no routine assay). The principle: **treat the patient, not the level** — clinical severity guides management more than absolute concentration.

### D19.2 Heavy metals

**Lead**:
- Sources: old paint (pre-1978), lead pipes/solder, batteries, contaminated soil, traditional remedies/cosmetics, occupational.
- Toxicity: inhibits δ-aminolevulinic acid dehydratase (ALAD) and ferrochelatase → impaired heme synthesis → **elevated blood lead → elevated zinc protoporphyrin (ZPP)/free erythrocyte protoporphyrin (FEP)** (zinc substitutes for iron in protoporphyrin when ferrochelatase inhibited) → also microcytic anemia (may mimic iron deficiency but iron studies show adequate iron); neurotoxicity (children — developmental delay, IQ loss; adults — peripheral neuropathy, encephalopathy), nephrotoxicity, hypertension, gout (saturnine gout — lead nephropathy → urate retention).
- Measurement: **blood lead level (BLL)** — the standard; ≥5 µg/dL is elevated (CDC reference), ≥45 µg/dL requires chelation, ≥70 µg/dL medical emergency; ZPP/FEP is a screening adjunct (reflects recent exposure + heme pathway effect but less sensitive than BLL); X-ray fluorescence for bone lead burden (research).
- Treatment: remove source, chelation therapy (succimer/DMSA oral for moderate, EDTA or BAL for severe); children with BLL ≥45 µg/dL → chelation.

**Mercury**:
- Forms: elemental (Hg⁰ — vapor, occupational/dental), inorganic (Hg²⁺ — batteries, thermometers historically, industrial), organic (methylmercury — fish bioaccumulation; ethylmercury — thimerosal preservative historically).
- Toxicity: elemental Hg → acute inhalation causes chemical pneumonitis; chronic vapor exposure → tremor, erethism (neuropsychiatric — "mad hatter"), gingivostomatitis (mercurial line on gums); inorganic → corrosive GI, acute tubular necrosis; methylmercury → severe neurotoxicity (developmental — Minamata disease; fetal brain vulnerability — prenatal exposure → cognitive deficits, cerebral palsy; adult → paresthesias, ataxia, visual field constriction, hearing loss).
- Measurement: **blood mercury** — reflects recent exposure (half-life ~60 days for inorganic/elemental, months for methylmercury); **urine mercury** — reflects chronic inorganic/elemental exposure (24-h or spot urine normalized to creatinine); hair mercury — historical exposure (months); speciation matters — methylmercury vs inorganic have different toxicities and treatments.
- Treatment: remove source; chelation (DMPS, DMSA) for significant inorganic/elemental poisoning; methylmercury — supportive (chelation less effective once in CNS); selenium supplementation may help (selenium binds mercury).

**Arsenic**:
- Sources: contaminated water (groundwater in South Asia — Bangladesh crisis), industrial (smelting, pesticides historically), wood preservatives (chromated copper arsenate), traditional medicines.
- Forms: inorganic arsenic (arsenate As⁵⁺, arsenite As³⁺ — most toxic) vs organic (arsenobetaine in seafood — relatively nontoxic but confounds urine testing).
- Toxicity: acute → GI (vomiting, diarrhea, "rice water" stools), cardiac (QT prolongation, arrhythmias), encephalopathy; chronic → **skin changes** (hyperpigmentation with hypopigmented spots — "raindrop" pigmentation, hyperkeratosis of palms/soles, Bowen disease → squamous cell carcinoma), peripheral neuropathy (sensory > motor), hepatotoxicity, increased cancer risk (skin, lung, bladder).
- Measurement: **24-hour urine arsenic** (speciated — inorganic vs organic; seafood consumption causes transient organic arsenic elevation — abstain 48-72h before testing); hair/nails — chronic exposure (months); blood — only acute (half-life short ~4h).
- Treatment: remove source; chelation (DMSA, DMPS) for significant acute poisoning; chronic — source removal + monitoring for skin changes/cancer.

**Other heavy metals**:
- **Cadmium** — occupational (batteries, pigments, plating); accumulates in kidney (metallothionein binding) → proximal tubule dysfunction → proteinuria (low-molecular-weight — β2-microglobulin), bone disease (osteomalacia — "Itai-itai" disease in Japan); measured in urine/blood; half-life ~10-30 years in kidney.
- **Chromium** — hexavalent chromium (Cr⁶⁺ — industrial, stainless steel welding) → carcinogenic (lung cancer); trivalent (Cr³⁺ — nutritional supplement, low toxicity); measured in blood/urine; speciation matters.
- **Aluminum** — dialysis patients (dialysate contamination historically) → dialysis encephalopathy, osteomalacia; measured in serum (dialysis patients); deferoxamine challenge test historically.
- **Thallium** — rodenticide (banned but still used); severe neurotoxicity + alopecia (hair loss — distinctive); measured in urine/blood/hair; treated with Prussian blue.

### D19.3 Alcohol biomarkers

**Direct biomarkers** (detect alcohol or its metabolites):
- **Blood alcohol concentration (BAC)** — direct measurement; legal/forensic; clinical utility limited to acute intoxication assessment.
- **Urine alcohol** — detects recent drinking (hours).
- **Ethyl glucuronide (EtG)** and **ethyl sulfate (EtS)** — direct metabolites of ethanol; EtG detectable in urine ~80 hours, hair ~weeks-months; used for monitoring abstinence (alcohol use disorder treatment, liver transplant candidacy); **phosphatidylethanol (PEth)** — a direct phospholipid metabolite of ethanol incorporated into RBC membranes; detectable in blood ~2-4 weeks after drinking; more specific than EtG/EtS for chronic use (less affected by incidental alcohol exposure — mouthwash, hand sanitizer); **carbohydrate-deficient transferrin (CDT)** — ethanol inhibits glycosylation of transferrin → increased CDT fraction; reflects heavy drinking over 2-4 weeks; used alongside others.
- **Fatty acid ethyl esters (FAEE)** — ethanol metabolites in hair/nails; reflect chronic use.

**Indirect biomarkers** (reflect alcohol's physiological effects):
- **GGT** — induced by chronic alcohol use (also by drugs, biliary disease); sensitive but not specific.
- **Mean corpuscular volume (MCV)** — alcohol inhibits DNA synthesis in erythroid precursors → macrocytosis; also elevated in B12/folate deficiency — nonspecific.
- **AST:ALT ratio** — alcoholic hepatitis classically >2 (AST > ALT; both <300 typically); mitochondrial AST release.
- **Elevated triglycerides, uric acid** — alcohol effects.
- **CDT + GGT + MCV combination** improves specificity for chronic alcohol use.

**Interpretation**: PEth is emerging as the best single marker for chronic alcohol use (detects ~4-6 drinks/day over prior 2-4 weeks); EtG/EtS best for recent use; CDT best for heavy chronic use; combination approaches maximize sensitivity/specificity.

### D19.4 Drugs of abuse testing

**Specimens**: urine (most common — noninvasive, detects recent use 1-7 days depending on drug), blood (detects current intoxication, shorter window), oral fluid/saliva (detects very recent use ~24-48h), hair (detects chronic use months), sweat patches.

**Common drugs and detection windows** (urine, approximate):
- **Opiates/opioids**: morphine, codeine (natural opiates — detected ~2-3 days); heroin (detected as morphine metabolite ~2-3 days); synthetic opioids (oxycodone, hydrocodone, fentanyl — need specific assays; fentanyl ~1-2 days); methadone, buprenorphine (longer).
- **Cannabinoids (THC)**: urine detection ~3-30 days depending on use pattern (occasional ~3 days, chronic ~30 days); blood ~hours-days; oral fluid ~24-48h; hair ~months.
- **Cocaine**: urine ~2-4 days (benzoylecgonine metabolite); blood ~hours; oral fluid ~24-48h; crack cocaine metabolizes to same.
- **Amphetamines/methamphetamine**: urine ~1-3 days; MDMA ~1-3 days.
- **Benzodiazepines**: urine ~1-7 days depending on half-life (long-acting like diazepam ~7 days, short-acting ~1 day); blood ~hours-days.
- **Barbiturates**: urine ~2-7 days.
- **Phencyclidine (PCP)**: urine ~1-2 weeks.
- **LSD**: urine ~1-3 days.

**Testing methods**: immunoassay (screen — fast, cheap, some false positives/negatives) → **confirmatory GC-MS or LC-MS/MS** (specific, definitive); urine is standard but subject to adulteration (dilution, substitution, adulterants — check creatinine, specific gravity, pH, oxidants); oral fluid less prone to adulteration; hair less affected but external contamination possible.

**Cutoff concentrations** (SAMHSA standardized for workplace): opiates 2000 ng/mL, cocaine 300 ng/mL, amphetamines 1000 ng/mL, THC 50 ng/mL, benzodiazepines 300 ng/mL, PCP 25 ng/mL, methadone 300 ng/mL — these are screening cutoffs; confirmatory testing uses lower cutoffs for identification.

**Clinical interpretation**: positive drug screen ≠ intoxication or impairment (detects exposure, not current impairment); false positives possible (certain medications, foods — poppy seeds contain morphine, some antibiotics cross-react); therapeutic drug use (prescribed opioids, benzodiazepines) will be positive — context matters; chain-of-custody required for forensic/legal testing.

### D19.5 Carbon monoxide and methemoglobinemia

**Carbon monoxide poisoning**:
- CO binds hemoglobin with ~200-250× greater affinity than O₂ → carboxyhemoglobin (COHb) — shifts oxyhemoglobin dissociation curve left → reduced O₂ delivery to tissues → histotoxic hypoxia.
- Sources: incomplete combustion (fires, generators, grills in enclosed spaces, faulty furnaces, car exhaust), cigarette smoke (~5-10% COHb in smokers).
- Symptoms: headache, nausea, dizziness, confusion ("flu-like" — classic for low-level exposure); cherry-red skin (late, severe); coma, seizures in severe.
- Measurement: **COHb%** — co-oximetry (multiwavelength spectrophotometry — part of ABG or dedicated co-oximeter); normal non-smoker <2%, smoker up to ~10%; >10% symptomatic, >25% severe, >50% potentially fatal.
- Treatment: 100% O₂ (reduces COHb half-life from ~4-6h to ~40-80 min); hyperbaric O₂ for severe poisoning, pregnancy, neurological symptoms (reduces half-life to ~20 min, reduces neurological sequelae).

**Methemoglobinemia**:
- Methemoglobin (MetHb) is hemoglobin with Fe³⁺ instead of Fe²⁺ → cannot bind O₂ → functional anemia even with normal hemoglobin concentration; brown/blue-gray skin discoloration, chocolate-brown blood, dyspnea, confusion, coma.
- Causes: **congenital** (cytochrome b5 reductase deficiency — autosomal recessive; hemoglobin M variants — autosomal dominant) vs **acquired** (oxidizing agents — nitrates/nitrites, dapsone, benzocaine/prilocaine, aniline dyes, amyl nitrite "poppers", sulfonamides, chlorates; infants more susceptible — lower reductase activity + fetal hemoglobin more easily oxidized).
- Measurement: **MetHb%** — co-oximetry; normal <1-2%; symptomatic usually >10-15%; pulse oximetry is unreliable (reads falsely high — SpO₂ may show ~85% regardless of MetHb% — "saturation gap" between SpO₂ and calculated SaO₂ from ABG).
- Treatment: **methylene blue 1-2 mg/kg IV** — activates NADPH-dependent methemoglobin reductase → reduces MetHb; **contraindicated in G6PD deficiency** (NADPH-dependent → can cause hemolysis — use ascorbic acid instead); supportive (O₂); remove offending agent.
- **Sulfhemoglobinemia** — similar presentation, caused by sulfur incorporation into hemoglobin (sulfonamides, phenacetin) — does not respond to methylene blue; permanent until RBC turnover.

## D20. METABOLIC BONE DISEASE: LABORATORY EVALUATION

### D20.1 Overview

Bone is metabolically active — constantly remodeled by osteoblasts (bone formation) and osteoclasts (bone resorption). The biochemical markers reflect this turnover; clinical bone disease diagnosis combines imaging (DXA for osteoporosis), biochemical markers, and clinical context.

### D20.2 Calcium, phosphate, vitamin D, PTH

- **Serum calcium** — ~50% protein-bound (albumin), 40% free (ionized — the physiologically active fraction), 10% complexed; total calcium must be corrected for albumin (corrected Ca = measured Ca + 0.8×(4.0 - albumin)); **ionized calcium** is the gold standard in critical illness, hypoalbuminemia, acid-base disturbances (acidosis increases ionized fraction).
- **Phosphate** — regulated by PTH, FGF23, vitamin D; low in hyperparathyroidism, vitamin D deficiency, Fanconi syndrome, refeeding; high in renal failure (decreased excretion), hypoparathyroidism, tumor lysis, rhabdomyolysis.
- **Vitamin D (25-OH vitamin D)** — the storage form, reflects vitamin D status (from sun + diet + supplements); 1,25-(OH)₂ vitamin D (calcitriol) is the active form — measured in specific situations (renal failure, sarcoidosis, granulomatous disease — extrarenal 1α-hydroxylase produces excess calcitriol → hypercalcemia).
- **PTH (parathyroid hormone)** — the master calcium regulator; increases calcium by mobilizing bone, increasing renal calcium reabsorption, activating vitamin D (1α-hydroxylase); decreases phosphate (renal phosphate wasting). PTH measurement requires intact PTH assay (1-84 fragment); **PTH-related peptide (PTHrP)** is the humoral hypercalcemia of malignancy marker — measured when PTH is suppressed but calcium is high (suggests non-PTH-mediated hypercalcemia — PTHrP, vitamin D, etc.).

### D20.3 Bone turnover markers

- **Formation markers**: bone-specific alkaline phosphatase (BSAP), osteocalcin, procollagen type I N-terminal propeptide (P1NP) — reflect osteoblast activity; P1NP is the most sensitive/specific formation marker.
- **Resorption markers**: tartrate-resistant acid phosphatase (TRAP), C-terminal telopeptide of type I collagen (CTX/β-CTX), N-terminal telopeptide (NTX) — reflect osteoclast activity; used to monitor osteoporosis treatment response (anti-resorptive therapy reduces CTX/NTX).
- Clinical use: monitoring osteoporosis treatment (teriparatide increases P1NP, decreases CTX; bisphosphonates decrease both; denosumab decreases CTX), diagnosing Paget disease (markedly elevated ALP with normal GGT → bone source), monitoring metabolic bone diseases.

### D20.4 Clinical patterns

- **Primary hyperparathyroidism** — elevated calcium + elevated or inappropriately normal PTH → PTH-secreting adenoma (most common), hyperplasia, carcinoma; symptoms: "stones, bones, abdominal groans, psychiatric overtones" (nephrolithiasis, bone pain/osteoporosis, abdominal pain, depression); treated with parathyroidectomy if symptomatic or calcium >1 mg/dL above upper limit.
- **Primary hypoparathyroidism** — low calcium + low PTH → postsurgical (thyroidectomy), autoimmune, DiGeorge syndrome; treated with calcium + active vitamin D (calcitriol).
- **Secondary hyperparathyroidism** — elevated PTH with low/normal calcium → vitamin D deficiency, CKD (phosphate retention → FGF23 → decreased calcitriol → hypocalcemia → PTH rises), malabsorption; CKD-MBD (mineral and bone disorder) — elevated phosphate, low calcium, elevated PTH, elevated FGF23.
- **Vitamin D deficiency** — low 25-OH vitamin D → secondary hyperparathyroidism → osteomalacia (adults — defective mineralization → bone pain, proximal myopathy, Looser zones on X-ray) or rickets (children — growth plate abnormalities); treated with vitamin D repletion.
- **Osteoporosis** — low bone mass + microarchitectural deterioration → fragility fractures; diagnosed by DXA T-score ≤-2.5; biochemical markers may be normal or show increased resorption.
- **Paget disease** — disorganized bone remodeling → markedly elevated ALP (bone source), normal GGT, bone pain, deformity, high-output heart failure; treated with bisphosphonates.
- **Hypophosphatemic disorders** — X-linked hypophosphatemia (PHEX mutation → FGF23 excess → renal phosphate wasting → rickets/osteomalacia), oncogenic osteomalacia (tumor-produced FGF23).
- **FGF23** — phosphaturic hormone produced by osteocytes; increases with phosphate load, CKD, iron deficiency; inhibits renal phosphate reabsorption and calcitriol synthesis; elevated in CKD-MBD and hypophosphatemic rickets.

## D21. PORPHYRIA: LABORATORY DIAGNOSIS

### D21.1 The heme biosynthetic pathway

Heme synthesis occurs in all cells but most actively in erythroid precursors (hemoglobin) and liver (cytochromes, catalase, etc.):
- **ALA synthase** (rate-limiting, PLP-dependent) — glycine + succinyl-CoA → δ-aminolevulinic acid (ALA); inhibited by heme (feedback); induced by drugs (barbiturates, sulfonamides) → porphyric crisis.
- ALA → porphobilinogen (PBG) via ALA dehydratase (also known as porphobilinogen synthase; inhibited by lead → lead poisoning causes ALA accumulation).
- 4 PBG → hydroxymethylbilane (PBG deaminase — also called uroporphyrinogen I synthase) → uroporphyrinogen III (via uroporphyrinogen III cosynthase) → coproporphyrinogen III (via uroporphyrinogen decarboxylase — the enzyme defective in **porphyria cutanea tarda**) → protoporphyrinogen IX (via coproporphyrinogen oxidase — mitochondrial) → **protoporphyrin IX** (via protoporphyrinogen oxidase) → **heme** (via ferrochelatase — inserts Fe²⁺; inhibited by lead).

### D21.2 Porphyria classification and laboratory findings

Porphyrias are classified as **acute** (neurovisceral — abdominal pain, neuropsychiatric symptoms, autonomic instability) vs **cutaneous** (photosensitivity — skin fragility, blistering, hyperpigmentation) vs **mixed**.

**Acute intermittent porphyria (AIP)** — most common acute porphyria; **PBG deaminase (uroporphyrinogen I synthase) deficiency** — autosomal dominant, low penetrance; attacks precipitated by drugs (barbiturates, sulfonamides, antiepileptics), fasting, alcohol, hormonal changes; during attack: **urine PBG massively elevated** (may be normal between attacks), urine turns dark on standing (PBG oxidizes to porphyrins), serum/urine ALA elevated; treatment = IV hemin (inhibits ALA synthase) + glucose loading + remove precipitant.

**Hereditary coproporphyria (HCP)** — coproporphyrinogen oxidase deficiency; acute attacks + cutaneous photosensitivity; urine coproporphyrin elevated.

**Variegate porphyria (VP)** — protoporphyrinogen oxidase deficiency; acute + cutaneous; fecal protoporphyrin elevated.

**Porphyria cutanea tarda (PCT)** — **uroporphyrinogen decarboxylase deficiency** — most common porphyria; acquired (hepatic — liver disease, alcohol, estrogen, hepatitis C, hemochromatosis) or familial (autosomal dominant); chronic blistering photosensitivity on sun-exposed skin; **urine uroporphyrin elevated** (isomer I predominates — key diagnostic finding); plasma porphyrins elevated; treated with phlebotomy (reduce iron) or low-dose hydroxychloroquine + sun protection.

**Erythropoietic protoporphyria (EPP)** — ferrochelatase deficiency (or ALAS2 gain-of-function) — childhood onset; painful photosensitivity (protoporphyrin absorbs light → ROS → burning pain, not blistering); **erythrocyte protoporphyrin markedly elevated**; treated with afamelanotide (melanocortin analog — increases melanin) + beta-carotene + sun protection.

**Congenital erythropoietic porphyria (CEP/Günther disease)** — uroporphyrinogen III cosynthase deficiency — severe; massive porphyrin accumulation → red urine, severe photosensitivity, erythrodontia (red teeth), hemolytic anemia; extremely rare.

### D21.3 Laboratory diagnosis

- **Urine PBG** — screen for acute porphyria during attack (must be collected during symptoms — PBG normal between attacks); Watson-Schwartz test (screening) → quantitative PBG confirmation.
- **Urine porphyrins** — pattern identifies specific porphyria (coproporphyrin for HCP, uroporphyrin for PCT, mixed for VP).
- **Fecal porphyrins** — protoporphyrin for VP, coproporphyrin for HCP.
- **Plasma porphyrins** — elevated in PCT, EPP; fluorescence at neutral pH is characteristic of PCT plasma.
- **Erythrocyte porphyrins** — protoporphyrin for EPP, zinc protoporphyrin for lead poisoning (different porphyrin — zinc instead of iron).
- **Enzyme assays** — confirm specific defects (PBG deaminase for AIP, UROD for PCT, ferrochelatase for EPP).
- **Genetic testing** — confirms diagnosis, identifies carriers, guides family screening.

### D21.4 Clinical management principles

- **Acute attacks**: remove precipitating drugs (barbiturates, sulfonamides — provide safe alternatives), IV glucose (suppresses ALA synthase), IV hemin (arginine/heme — inhibits ALA synthase, reduces porphyrin precursor production), analgesia (often requires opioids — safe in porphyria), treat hyponatremia (SIADH-like — avoid free water).
- **Cutaneous**: sun protection (protective clothing, broad-spectrum sunscreen), treat underlying liver disease (PCT), phlebotomy/hydroxychloroquine for PCT.
- **Prevention**: avoid porphyrinogenic drugs (provide list — "porphyria safe" drug list), maintain adequate nutrition (fasting triggers attacks), genetic counseling.

## D22. LYSOSOMAL STORAGE DISEASES: ENZYME SCREENING

### D22.1 Principles

Lysosomal storage diseases (LSDs) are inherited disorders of lysosomal enzymes or transporters → substrate accumulation in lysosomes → progressive organ dysfunction. Most are autosomal recessive (except Fabry — X-linked; Hunter — X-linked). Diagnosis traditionally requires enzyme assay in leukocytes/fibroblasts/cultured cells — invasive and slow. **Newborn screening** now uses **dried blood spot (DBS) enzyme assays** — small blood spots on filter paper, multiplexed LC-MS/MS or fluorometric assays measure multiple lysosomal enzyme activities simultaneously.

### D22.2 Major LSDs and enzyme defects

**Pompe disease (GSD II)** — acid α-glucosidase (GAA) deficiency → glycogen accumulation in lysosomes → infantile form (cardiomyopathy, hypotonia — lethal by ~1 year without ERT) vs late-onset (progressive myopathy, respiratory failure); screened on some NBS panels; treated with alglucosidase alfa (ERT) + miglustat (substrate reduction).

**Fabry disease** — α-galactosidase A (GLA) deficiency → globotriaosylceramide (Gb3) accumulation → X-linked; neuropathic pain, angiokeratomas, corneal whorls, renal failure, cardiomyopathy, stroke; treated with agalsidase alfa/beta (ERT) or migalastat (pharmacological chaperone — for amenable mutations).

**Gaucher disease** — glucocerebrosidase (GBA) deficiency → glucocerebroside accumulation → hepatosplenomegaly, cytopenias, bone disease, neurological (type 2/3); treated with ERT (imiglucerase, taliglucerase alfa), substrate reduction (miglustat, eliglustat), or substrate reduction therapy; common in Ashkenazi Jewish population (carrier frequency ~1/15).

**Niemann-Pick disease types A/B** — acid sphingomyelinase (SMPD1) deficiency → sphingomyelin accumulation → hepatosplenomegaly, neurodegeneration (type A — severe, lethal in childhood; type B — visceral only, milder); treated with olipudase alfa (ERT for type B).

**Mucopolysaccharidoses (MPS)** — lysosomal enzymes degrade glycosaminoglycans (GAGs); deficiencies → GAG accumulation → skeletal dysplasia, organomegaly, cognitive decline, corneal clouding:
- MPS I (Hurler/Scheie) — α-L-iduronidase deficiency.
- MPS II (Hunter) — iduronate-2-sulfatase deficiency — X-linked.
- MPS III (Sanfilippo) — four enzymes (heparan sulfate degradation).
- MPS IV (Morquio) — N-acetylgalactosamine-6-sulfatase or β-galactosidase.
- MPS VI (Maroteaux-Lamy) — N-acetylgalactosamine-4-sulfatase.
- MPS VII (Sly) — β-glucuronidase deficiency.
- Treated with ERT (laronidase for MPS I, idursulfase for MPS II, etc.) or hematopoietic stem cell transplantation; some with substrate reduction (elosulfase for MPS IVA).

**Krabbe disease** — galactocerebrosidase (GALC) deficiency → psychosine accumulation → severe demyelination → infantile onset (lethargy, irritability, developmental regression, death by ~2 years) or late-onset; screened on some NBS panels (NY included it); treated with hematopoietic stem cell transplantation if diagnosed presymptomatically + UCB + gene therapy (FDA-approved 2024 for infantile Krabbe).

**Metachromatic leukodystrophy (MLD)** — arylsulfatase A (ARSA) deficiency → sulfatide accumulation → demyelination → motor/cognitive decline; late-infantile form (most common — onset ~18 months, death by ~5 years); juvenile/adult forms; treated with HSCT or gene therapy (investigational).

**Tay-Sachs disease** — hexosaminidase A (HEXA) deficiency → GM2 ganglioside accumulation → neurodegeneration → infantile form (most common in Ashkenazi Jewish — carrier frequency ~1/27) → developmental regression, cherry-red spot on macula, death by ~4 years; late-onset forms milder; carrier screening common; no effective treatment (substrate reduction investigational).

**Sandhoff disease** — hexosaminidase A and B deficiency (HEXA + HEXB) → similar to Tay-Sachs but more severe.

**Gaucher, Pompe, Fabry, Krabbe, MLD, Tay-Sachs** are the LSDs most commonly included in expanded NBS panels — driven by availability of treatments (ERT, HSCT, gene therapy) making early diagnosis actionable.

### D22.3 Screening methodology

- **Dried blood spot (DBS) enzyme assays**: blood spot on filter paper → punch 3.2mm disc → extract enzymes → measure activity by fluorometric or LC-MS/MS methods → compare to cutoff → abnormal → confirmatory testing (leukocyte enzyme assay, genetic testing).
- **Multiplexed panels**: LC-MS/MS can measure multiple lysosomal enzymes in a single DBS sample (e.g., 6-plex or 10-plex LSD panels) — efficient screening.
- **Challenges**: enzyme activity varies with storage temperature, hematocrit, sample quality; pseudodeficiency alleles (reduced enzyme activity without disease — common in some populations); false positives require confirmatory testing; cutoff establishment requires large reference populations.
- **Confirmatory testing**: leukocyte or fibroblast enzyme assay (gold standard), molecular genetic testing (identifies specific mutation, guides family screening, predicts phenotype/severity), biomarker measurement (e.g., lyso-Gb3 for Fabry, chitotriosidase for Gaucher, heparan sulfate for MPS III).

## D23. NEWBORN SCREENING: CHEMICAL ANALYSIS

### D23.1 Principles

Newborn screening (NBS) is a public health program testing all newborns (typically 24-48h after birth, via heel-stick dried blood spot on filter paper) for treatable conditions where early detection prevents death/disability. The **Recommended Uniform Screening Panel (RUSP)** in the US includes ~35 conditions across metabolic, endocrine, hematologic, immunologic, and lysosomal categories. Criteria for inclusion: treatable, early detection beneficial, test reliable, cost-effective.

### D23.2 Metabolic conditions screened

**Amino acid disorders** (measured by tandem mass spectrometry — MS/MS):
- **Phenylketonuria (PKU)** — elevated phenylalanine → intellectual disability if untreated; treated with low-phenylalanine diet.
- **Maple syrup urine disease (MSUD)** — elevated leucine/isoleucine/valine → encephalopathy; treated with BCAA-restricted diet.
- **Homocystinuria** — elevated methionine → vascular/ocular/skeletal complications; treated with B6, betaine, methionine restriction.
- **Tyrosinemia type I** — elevated succinylacetone → liver failure; treated with nitisinone + diet.
- **Citrullinemia, argininosuccinic aciduria** — urea cycle disorders → hyperammonemia; treated with nitrogen scavengers, diet, transplant.
- **Nonketotic hyperglycinemia** — elevated glycine → encephalopathy; treated with dextromethorphan, benzoate.

**Organic acid disorders** (MS/MS):
- **Methylmalonic acidemia (MMA)** — elevated methylmalonic acid → metabolic acidosis, hyperammonemia; treated with B12 (if responsive), carnitine, diet.
- **Propionic acidemia** — elevated propionyl metabolites → metabolic acidosis; treated with diet, carnitine.
- **Multiple carboxylase deficiency** — elevated organic acids → treated with biotin.
- **Glutaric acidemia type I** — elevated glutaric acid → encephalopathy; treated with diet, carnitine, riboflavin (if responsive).

**Fatty acid oxidation disorders** (MS/MS acylcarnitine profile):
- **MCAD deficiency** — most common FAO disorder → hypoketotic hypoglycemia during fasting/illness; treated by avoiding fasting (frequent feeding), carnitine supplementation.
- **VLCAD, LCHAD, SCAD, GA-II (multiple acyl-CoA dehydrogenase deficiency)** — similar presentation; treated similarly.

**Endocrine disorders**:
- **Congenital hypothyroidism** — low T4/TSH → intellectual disability if untreated; treated with levothyroxine — most cost-effective NBS condition.
- **Congenital adrenal hyperplasia (CAH)** — elevated 17-hydroxyprogesterone → ambiguous genitalia, salt-wasting crisis; treated with glucocorticoid/mineralocorticoid replacement + surgery.

**Hemoglobinopathies** (HPLC or isoelectric focusing):
- **Sickle cell disease** — HbS → vaso-occlusive crises, stroke; treated with hydroxyurea, transfusions, transplant.
- **Beta-thalassemia** — reduced HbA → microcytic anemia; treated with transfusions, chelation.
- **Hemoglobin C, E, variants** — variable severity.

**Other conditions**:
- **Cystic fibrosis** — elevated immunoreactive trypsinogen (IRT) → pancreatic insufficiency, lung disease; treated with pancreatic enzymes, CFTR modulators.
- **Severe combined immunodeficiency (SCID)** — T-cell receptor excision circles (TRECs) low → fatal infections if undetected; treated with HSCT — HSCT within first 3.5 months is curative.
- **Critical congenital heart disease (CCHD)** — pulse oximetry screening (not biochemical but part of NBS) → ductal-dependent lesions.

### D23.3 Analytical methods

- **Tandem mass spectrometry (MS/MS)** — measures amino acids and acylcarnitines in dried blood spots; single punch can screen for 20+ metabolic disorders simultaneously; the technology revolutionized NBS in the 1990s.
- **HPLC/IEF** — hemoglobin variants; separates HbA, HbF, HbS, HbC, HbE, etc.
- **Fluorometry/chemiluminescence** — TSH, 17-OHP, IRT measurement.
- **TREC quantification** — real-time PCR measuring T-cell receptor excision circles → SCID screening.
- **Pulse oximetry** — CCHD screening (right hand + foot SpO₂ — difference >3% suggests ductal-dependent lesion).

### D23.4 Clinical impact

NBS has dramatically improved outcomes for screened conditions: PKU prevents intellectual disability; congenital hypothyroidism prevents cretinism; MCAD prevents death from fasting hypoglycemia; SCID enables curative HSCT before infections; cystic fibrosis enables early nutritional/pulmonary intervention. The program's success depends on: early specimen collection (24-48h — too early misses some conditions, too late misses treatment window), reliable follow-up of abnormal results, and access to treatment centers.

---

## SYNTHESIS: THE ARCHITECTURE OF CLINICAL BIOCHEMISTRY

This treatise has traced biochemistry from molecular mechanism (Part 001-003) to clinical measurement (Part 004). The unifying principles:

1. **Mechanism predicts measurement**: knowing that ALT is a cytosolic liver enzyme released on hepatocyte injury explains why ALT rises in hepatitis but not in cholestasis alone; knowing that PBG accumulates only during acute porphyria attacks explains why urine PBG must be collected during symptoms; knowing that methemoglobin cannot be detected by standard pulse oximetry explains the "saturation gap" in co-oximetry.

2. **Pathway thinking generates diagnostic patterns**: hyperammonemia with normal transaminases → urea cycle defect (enzymatic) not liver failure (hepatocellular); orotic aciduria with normal B12/folate → urea cycle defect diverting carbamoyl phosphate to pyrimidine synthesis; lactate:pyruvate ratio >20 → mitochondrial ETC defect; elevated MMA with normal homocysteine → B12 deficiency (not folate).

3. **The laboratory is a measurement system**: every result reflects a chain — collection, transport, preparation, analysis, calibration, interpretation — each capable of error; reference intervals are method- and population-dependent; the same analyte measured by different assays may give different results; clinical decisions require understanding the measurement's limitations, not just its numeric value.

4. **Therapeutic monitoring closes the loop**: TDM demonstrates that pharmacokinetics (absorption, distribution, metabolism, excretion) determine whether a drug reaches therapeutic concentrations; narrow therapeutic index drugs require measurement because clinical effects (toxicity) may not be apparent until levels are dangerous; drug interactions, organ function, and genetic variation (pharmacogenomics) create interpatient variability that monitoring addresses.

5. **Newborn screening exemplifies preventive biochemistry**: the ability to measure dozens of analytes from a single blood spot enables detection of treatable conditions before symptoms develop — the ultimate goal of clinical biochemistry is not diagnosis of established disease but prevention of disease through early detection and intervention.

The treatise has covered the core of biochemistry and clinical biochemistry: biomolecular foundations, metabolic pathways, enzyme kinetics, clinical laboratory tests, therapeutic monitoring, and toxicology. Future installments will deepen remaining areas: metabolomics and proteomics (emerging technologies), pharmacogenomics and personalized biochemistry, advanced structural biochemistry, therapeutic biochemistry (enzyme replacement, gene therapy, substrate reduction), and the expanding role of mass spectrometry and molecular diagnostics in clinical biochemistry.

---

## GLOSSARY OF KEY TERMS (Parts 003–004)

**A**: Acetyl-CoA — two-carbon activated acetate, central metabolic intermediate. Acyl-CoA — fatty acid activated with CoA. ALA — δ-aminolevulinic acid, heme precursor. ALP — alkaline phosphatase. ALT — alanine aminotransferase. AMPK — AMP-activated protein kinase. APOE — apolipoprotein E. APRT — adenine phosphoribosyltransferase. AST — aspartate aminotransferase.

**B**: BCKDH — branched-chain ketoacid dehydrogenase. BHB — β-hydroxybutyrate. BLL — blood lead level. BUN — blood urea nitrogen.

**C**: CA19-9 — carbohydrate antigen 19-9. CA-125 — cancer antigen 125. CA15-3 — cancer antigen 15-3. CEA — carcinoembryonic antigen. CK — creatine kinase. CK-MB — creatine kinase muscle/brain isoenzyme. COHb — carboxyhemoglobin. CPS I — carbamoyl phosphate synthetase I (mitochondrial, urea cycle). CPS II — carbamoyl phosphate synthetase II (cytosolic, pyrimidine synthesis). CPT1/CPT2 — carnitine palmitoyltransferase 1/2. CRT — calreticulin. CSF — cerebrospinal fluid. CZE — capillary zone electrophoresis. CYFRA21-1 — cytokeratin fragment 21-1.

**D**: DHF — dihydrofolate. DHFR — dihydrofolate reductase. DHPG — dihydroxyphenylglycol. DMSA — dimercaptosuccinic acid (chelator). DPD — dihydropyrimidine dehydrogenase.

**E**: EtG — ethyl glucuronide. EtS — ethyl sulfate. ETF — electron-transferring flavoprotein.

**F**: FAEE — fatty acid ethyl ester. FAP — familial adenomatous polyposis. FGF23 — fibroblast growth factor 23. FSH — follicle-stimulating hormone. FT4 — free thyroxine.

**G**: G6PD — glucose-6-phosphate dehydrogenase. GAPDH — glyceraldehyde-3-phosphate dehydrogenase. GGT — gamma-glutamyl transferase. GLA — α-galactosidase A. GLP-1 — glucagon-like peptide-1. GnRH — gonadotropin-releasing hormone. GOT — glutamate oxaloacetate transaminase (AST). GPT — glutamate pyruvate transaminase (ALT). GST — glutathione S-transferase.

**H**: HbA1c — glycated hemoglobin. hCG — human chorionic gonadotropin. HDL — high-density lipoprotein. HE4 — human epididymis protein 4. HGPRT — hypoxanthine-guanine phosphoribosyltransferase. HMG-CoA — 3-hydroxy-3-methylglutaryl-CoA. HMGR — HMG-CoA reductase. HOMA-IR — homeostatic model assessment of insulin resistance. HPLC — high-performance liquid chromatography. HSD — hydroxysteroid dehydrogenase.

**I**: IDH — isocitrate dehydrogenase. IgA — immunoglobulin A. IgE — immunoglobulin E. IgG — immunoglobulin G. IgM — immunoglobulin M. INR — international normalized ratio. IRT — immunoreactive trypsinogen. ITC — indirect antiglobulin test.

**J**: JVP — jugular venous pressure.

**K**: KIM-1 — kidney injury molecule-1. K⁺ — potassium.

**L**: LDH — lactate dehydrogenase. LDL — low-density lipoprotein. LH — luteinizing hormone. Lp(a) — lipoprotein(a). LPH — lipoprotein lipase. LC-MS/MS — liquid chromatography-tandem mass spectrometry. LFT — liver function test.

**M**: MCAD — medium-chain acyl-CoA dehydrogenase. MCV — mean corpuscular volume. MCV — methylmalonic acid. ME — mevalonate. MetHb — methemoglobin. MMA — methylmalonic acidemia. MSUD — maple syrup urine disease. MTHFR — methylene-THF reductase.

**N**: NADH — nicotinamide adenine dinucleotide (reduced). NADPH — nicotinamide adenine dinucleotide phosphate (reduced). NBS — newborn screening. NDI — nephrogenic diabetes insipidus. NDI — nephrogenic diabetes insipidus. NGAL — neutrophil gelatinase-associated lipocalin. NMDA — N-methyl-D-aspartate. NPSLE — neuropsychiatric systemic lupus erythematosus. NSE — neuron-specific enolase. NT-proBNP — N-terminal pro-B-type natriuretic peptide.

**O**: OAT — organic anion transporter. OTC — ornithine transcarbamylase. OUC — outer urinary concentration.

**P**: PAH — phenylalanine hydroxylase. PBG — porphobilinogen. PCOS — polycystic ovary syndrome. PCT — porphyria cutanea tarda. PEth — phosphatidylethanol. PFAS — per- and polyfluoroalkyl substances. PHI — prostate health index. Pi — inorganic phosphate. PKU — phenylketonuria. PON1 — paraoxonase 1. PRPP — phosphoribosyl pyrophosphate. PSA — prostate-specific antigen. PTH — parathyroid hormone. PTHrP — PTH-related peptide.

**Q**: QTc — corrected QT interval.

**R**: RAAS — renin-angiotensin-aldosterone system. RAS — renin-angiotensin system. RBC — red blood cell. RDA — recommended dietary allowance. RDS — respiratory distress syndrome. RNP — ribonucleoprotein. ROMA — risk of ovarian malignancy algorithm. RPE — retinal pigment epithelium. RTA — renal tubular acidosis. RUSP — Recommended Uniform Screening Panel.

**S**: SAM — S-adenosylmethionine. SAH — S-adenosylhomocysteine. SCID — severe combined immunodeficiency. SHBG — sex hormone-binding globulin. SIADH — syndrome of inappropriate antidiuretic hormone. SIBO — small intestinal bacterial overgrowth. SLE — systemic lupus erythematosus. SPEP — serum protein electrophoresis. T3 — triiodothyronine. T4 — thyroxine. TBG — thyroxine-binding globulin. TDM — therapeutic drug monitoring. TgAb — thyroglobulin antibody. TIBC — total iron-binding capacity. TPO — thyroid peroxidase. TPOAb — TPO antibody. TRAb — TSH receptor antibody. TREC — T-cell receptor excision circle. TSH — thyroid-stimulating hormone. TSHR — TSH receptor. TT4 — total T4.

**U**: UDP — uridine diphosphate. UGT — UDP-glucuronosyltransferase. UK — urinary ketone. UTI — urinary tract infection. UWorld — United World (approximation).

**V**: VLDL — very-low-density lipoprotein. VMA — vanillylmandelic acid.

**W**: WHO — World Health Organization.

---

*End of Part 004. Remaining blueprint extensions for future installments: metabolomics and proteomics, pharmacogenomics, therapeutic biochemistry (enzyme replacement, gene therapy, substrate reduction therapy), advanced structural biochemistry, clinical case studies, and the full bibliography with verified citations.*
