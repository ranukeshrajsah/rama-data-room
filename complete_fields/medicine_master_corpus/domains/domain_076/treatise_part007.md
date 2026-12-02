---
title: "DOMAIN 076 — PREVENTIVE MEDICINE AND DISEASE PREVENTION"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_076/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XVI — Preventive Medicine and Health Promotion"
domain: 076 of 100
status: "IN PROGRESS — Part 007 (deepening pass)"
continues: "Parts 001–006 (foundations, vaccines, screening science, governance, systems/equity)"
---
# DOMAIN 076 — PREVENTIVE MEDICINE AND DISEASE PREVENTION

## Treatise — PART 007: PRECISION PREVENTION — RISK PREDICTION, GENETICS, PHARMACOGENOMICS, AND THE MACHINE LEARNING FRONTIER

**Department:** XVI — Preventive Medicine and Health Promotion
**Domain:** 076 of 100
**Status:** IN PROGRESS — Part 007 (deepening pass)
**Continues:** Parts 001–006 (foundations, vaccines, screening science, governance, systems/equity)

---

This installment develops the precision-prevention agenda in full: quantitative risk-prediction models that convert population averages into individual probabilities; hereditary cancer syndromes and genetic counseling; carrier screening and population genomics; polygenic risk scores and their unresolved utility; pharmacogenomics as applied to preventive prescribing; and the machine-learning, big-data, microbiome, and epigenetic frontier. The unifying question is whether individualization — matching the intensity, timing, and modality of prevention to each person's measured risk — improves population outcomes without amplifying inequity.

## PART A — RISK PREDICTION MODELS

### A.1 What risk models are and why prevention needs them

Every preventive intervention is justified by a denominator: at what risk does the intervention's benefit exceed its harms? Population guidelines answer this for an average person; risk models answer it for a specific one. A risk model is a mathematical function that maps a set of measured inputs — age, sex, blood pressure, cholesterol, smoking history, family history — to an estimated probability of a future event (cardiovascular event, cancer diagnosis, fracture) within a defined time horizon.

Two model families dominate:

- **Cox proportional-hazards and logistic-regression models** (traditional epidemiologic): estimate relative and absolute risk from a small set of validated predictors. Examples: the Framingham risk equations, QRISK, ACC/AHA Pooled Cohort Equations (PCE), the Gail model, FRAX.
- **Machine-learning and ensemble models** (modern): use hundreds of variables, nonlinear interactions, and sometimes imaging or genetic data. Examples: risk calculators derived from EHR data, deep-learning mammography risk models, recurrent neural networks for CKD progression.

The precision-prevention thesis is that matching intervention intensity to predicted risk — statin therapy for the high-risk, aspirin for the borderline, screening interval by risk — yields more benefit per unit harm than uniform guidelines. Whether that thesis survives contact with implementation, calibration, and equity constraints is the subject of this part.

### A.2 Cardiovascular risk models

**Framingham Risk Score (FRS):** the original 10-year coronary heart disease risk equation, derived in the Framingham Heart Study cohort (n~5,000). Inputs: age, sex, total cholesterol, HDL, systolic BP (treated/untreated), smoking, diabetes. It revolutionized prevention by making risk quantification routine — but it is now known to miscalibrate in contemporary populations (cholesterol treatment has lowered event rates since derivation) and to omit risk factors (family history, hs-CRP, Lp(a), social determinants).

**Pooled Cohort Equations (PCE):** the 2013 ACC/AHA equations used in the 2013 cholesterol guidelines; derived from ~25,000 participants across four US cohorts (ARIC, CHS, CARDIA, Framingham). Predicts 10-year ASCVD (fatal + nonfatal MI, stroke, CHD death) for ages 40–79 without diabetes or prior ASCVD. Validated in multiethnic cohorts including African American and Hispanic/Latino groups. Known limitation: overestimates risk in modern statin-treated populations; the 2018 cholesterol guideline update added a "risk discussion" step precisely because PCE alone was causing statin over-prescribing debates.

**QRISK3 (UK):** the model underlying NICE guidelines; predicts 10-year CVD risk for ages 25–84, incorporating additional predictors: family history of premature CVD, BMI, chronic kidney disease, atrial fibrillation, systemic lupus, severe mental illness, migraine, corticosteroid use, erectile dysfunction, and social deprivation score. QRISK3 is recalibrated annually to UK population data and is freely available — a model of transparent, auditable risk prediction. It demonstrates the principle that risk models can incorporate social determinants, not just biomarkers.

**SCORE2 / SCORE2-OP (Europe):** the 2021 ESC replacement for the older SCORE charts; recalibrated to 21st-century European cohorts with lower event rates, extended to ages 70–89 (SCORE2-OP), and includes smoking and diabetes interactions. Adopted across Europe; illustrates how risk models must be periodically re-derived as populations change.

**PREVENT equations (2023):** the AHA's newest model, derived from ~6.5 million adults in the OneHeartCare and OptumLabs cohorts; predicts 10- and 30-year CVD and total CVD (including heart failure) risk, with and without eGFR and social deprivation index (SDI) as optional inputs. Notably, PREVENT was designed with equity in mind — the SDI variable allows risk estimation that accounts for neighborhood-level deprivation, which predicts events independent of individual risk factors. Whether adding SDI improves or merely re-encodes inequity is a live debate.

### A.3 Diabetes and metabolic risk models

- **ADA risk test / FINDRISC:** simple questionnaire-based screens for type 2 diabetes risk (age, BMI, waist, physical activity, diet, family history, history of high glucose). FINDRISC was developed in Finnish cohorts and validated internationally.
- **QDiabetes:** UK model predicting 10-year T2D risk; inputs include BMI, ethnicity, family history, smoking, hypertension treatment, social deprivation.
- **METS-IR / HOMA-IR:** research-level insulin-resistance indices; increasingly used in studies but not routine screening.
- **Metabolic syndrome criteria:** not a "model" but a risk-cluster definition (central obesity, elevated triglycerides, low HDL, hypertension, elevated fasting glucose) — predicts diabetes and CVD roughly 2–3×; used clinically rather than for precise prediction.

### A.4 Cancer risk models

**Gail model (breast cancer):** the canonical breast-cancer risk model; inputs: age, age at menarche, age at first live birth, number of first-degree relatives with breast cancer, prior breast biopsies and atypia, race/ethnicity. Estimates 5-year and lifetime risk; the >1.67% 5-year threshold historically defined "high risk" for chemoprevention trials (tamoxifen/raloxifene). Limitations: does not include BRCA status, mammographic density, lifestyle factors, or polygenic risk; derived in largely white cohorts.

**Tyrer-Cuzick (IBIS):** more comprehensive breast risk model incorporating family history in detail, BRCA1/2 mutation status (as input), mammographic density, BMI, hormone use, and polygenic risk score. Used clinically in high-risk clinics; predicts 10-year and lifetime risk more accurately than Gail.

**Colorectal cancer risk models:** NCI CRC risk assessment tool (uses family history, lifestyle factors); validated in multiple cohorts; informs colonoscopy timing for intermediate-risk patients.

**Prostate cancer risk calculators:** PCPT-RC and others combine PSA, age, race, family history, DRE findings, prior biopsy to estimate biopsy yield — used to decide who needs MRI-targeted biopsy rather than systematic biopsy.

**Lung cancer risk models:** the PLCOm2012 model outperformed USPSTF eligibility criteria alone for identifying high-risk patients for LDCT; the 2021 USPSTF expansion to 50–80/20-pack-years was partly driven by modeling showing expanded eligibility improves mortality benefit at acceptable false-positive cost.

### A.5 Fracture risk — FRAX

The WHO FrAX tool (2008) predicts 10-year probability of major osteoporotic fracture (hip, spine, wrist, humerus) and hip fracture specifically. Inputs: age, sex, weight, height, prior fragility fracture, parental hip fracture, smoking, alcohol, rheumatoid arthritis, secondary osteoporosis causes, and optionally femoral-neck BMD (DXA T-score). FRAX was deliberately designed to work *without* BMD — using clinical risk factors alone — so that fracture risk can be estimated where DXA is unavailable (LMICs, rural settings). Treatment thresholds (e.g., 3% hip / 20% major osteoporotic fracture over 10 years in the US) determine who gets pharmacotherapy. FRAX illustrates a core precision-prevention principle: when a cheap clinical algorithm approximates an expensive test, use the algorithm first.

### A.6 Model validation — the discipline that makes or breaks precision prevention

A risk model is only as good as its calibration and discrimination in the population where it is applied:

- **Discrimination (C-statistic / AUC):** how well the model ranks individuals by risk. Most CVD models achieve C-statistics of 0.70–0.78 — good but far from perfect. A C-statistic of 0.75 means the model correctly orders risk for ~75% of patient pairs; substantial misclassification remains.
- **Calibration:** does predicted probability match observed event rates? Models derived in one population often miscalibrate in another — Framingham overpredicts in contemporary low-risk populations; QRISK recalibrates annually for this reason. Miscalibration is more dangerous than poor discrimination: a well-discriminating but miscalibrated model can systematically over- or under-treat.
- **Transportability:** models derived in high-income cohorts perform worse in LMIC populations with different risk-factor profiles (e.g., South Asian populations have higher CVD risk at lower BMI — models must include ethnicity terms or be re-derived).
- **Temporal drift:** as prevention improves and risk-factor distributions shift, models degrade; scheduled re-derivation is required (SCORE→SCORE2, PCE→PREVENT).

### A.7 The precision-prevention decision framework

For any risk-stratified prevention strategy, five questions must be answered:

1. Does the model improve discrimination over simpler approaches (age+sex alone)?
2. Is the model calibrated in the target population?
3. Does acting on model output change management in a way that improves outcomes?
4. Does risk stratification widen or narrow equity gaps?
5. Does the added complexity cost more than the benefit gained?

Most current models pass question 1 modestly, question 2 only in their derivation populations, and questions 3–5 variably. Precision prevention is real but partial — the gap between the marketing of "personalized prevention" and the evidence base is one of this domain's persistent tensions.

## PART B — HEREDITARY CANCER SYNDROMES AND GENETIC TESTING

### B.1 The logic of genetic prevention

Most chronic disease is multifactorial — hundreds of common variants each contributing small effects, plus environment. A minority of disease burden, however, is concentrated in rare high-penetrance mutations: single-gene variants that confer dramatically elevated lifetime risk. Identifying carriers before cancer develops enables interventions impossible at population scale: intensive surveillance (annual MRI breast screening for BRCA carriers), risk-reducing surgery (bilateral mastectomy, salpingo-oophorectomy), chemoprevention (tamoxifen for BRCA carriers), and cascade testing of at-risk relatives.

Genetic testing for cancer susceptibility is the purest form of precision prevention: the test identifies a molecular cause, the intervention targets the specific risk pathway, and the benefit is measured in prevented cancers — not merely better risk estimates.

### B.2 High-penetrance cancer susceptibility syndromes

**BRCA1 and BRCA2:** autosomal-dominant tumor-suppressor mutations. BRCA1 carriers: ~55–72% lifetime breast cancer risk (vs. ~12% general population), ~39–44% ovarian cancer risk (vs. ~1%), elevated pancreatic and (for BRCA2) male breast/prostate risks. BRCA2: breast risk ~45–69%, ovarian ~11–17%. Management: annual breast MRI + mammography from age 25–30, transvaginal ultrasound + CA-125 from 30–35 (limited efficacy), risk-reducing salpingo-oophorectomy at 35–40 (BRCA1) or 40–45 (BRCA2), consideration of risk-reducing mastectomy, PARP inhibitor sensitivity if cancer develops. Testing criteria: personal/family history thresholds (NCCN criteria), Ashkenazi Jewish ancestry (1 in 40 carrier rate), triple-negative breast cancer <60, ovarian cancer at any age, male breast cancer, pancreatic cancer with family history. Ashkenazi founder mutations (185delAG, 5382insC, 6174delT) account for ~2.5% of Ashkenazi ancestry carriers.

**Lynch syndrome (hereditary nonpolyposis colorectal cancer, HNPCC):** autosomal-dominant DNA mismatch-repair (MMR) gene mutations — MLH1, MSH2, MSH6, PMS2, EPCAM. Lifetime CRC risk 10–80% depending on gene and sex; endometrial cancer risk up to 60% in women; ovarian, gastric, urinary tract, sebaceous (Muir-Torre) risks. Management: colonoscopy every 1–2 years starting age 20–25 (vs. 10-year intervals for average risk), aspirin 600 mg daily (CAPP2 trial showed ~50% CRC reduction), annual endometrial sampling post-menopause, transvaginal ultrasound. Tumor screening: MSI/IHC on all CRC and endometrial cancers <70 — universal tumor screening is the efficient detection strategy.

**Familial adenomatous polyposis (FAP):** APC gene mutation; hundreds to thousands of colorectal adenomas developing in teens–20s; near-100% CRC risk without colectomy. Management: prophylactic total colectomy typically in late teens/early 20s; duodenal surveillance (upper endoscopy) for periampullary adenomas; desmoid tumor risk; thyroid cancer screening.

**Li-Fraumeni syndrome:** TP53 mutation; lifetime cancer risk ~90% by age 60 across multiple organs (breast, soft tissue sarcoma, brain, adrenocortical, leukemia). Whole-body MRI surveillance protocols are being evaluated; radiation exposure must be minimized (avoid CT where MRI/ultrasound suffices).

**MEN syndromes:** MEN1 (menin gene — parathyroid, pituitary, pancreatic tumors), MEN2 (RET proto-oncogene — medullary thyroid carcinoma, pheochromocytoma). RET testing drives prophylactic thyroidectomy timing in MEN2 — a gene test that dictates surgical timing, the most direct genotype-to-phenotype intervention in medicine.

**Other actionable syndromes:** CDH1 (hereditary diffuse gastric cancer — prophylactic gastrectomy), PALB2 (breast/pancreatic risk intermediate between BRCA and population), ATM and CHEK2 (moderate penetrance breast cancer risk), RB1 (retinoblastoma survivors — lifelong sarcoma/melanoma surveillance), DICER1, BAP1, PTEN (Cowden — breast/thyroid/endometrial), hereditary diffuse gastric cancer, hereditary leiomyomatosis and renal cell cancer (HLRCC, FH gene).

### B.3 Genetic counseling — the essential adjunct

Genetic testing without counseling is malpractice-adjacent: results have psychological, familial, reproductive, and insurance implications that require expert communication.

**Pre-test counseling components:**
- Family history assessment (three-generation pedigree, ideally drawn by a genetic counselor).
- Risk assessment: probability of finding a pathogenic variant (Bayesian models — BRCAPRO, MYRIAD, PREMATOR).
- Informed consent: possible outcomes (positive, negative, VUS), implications for patient and relatives, insurance/privacy protections (GINA in the US), data-sharing policies.
- Test selection: single-gene vs. multi-gene panel vs. exome; panels have higher yield but more VUS and incidental findings.

**Post-test counseling:**
- Result interpretation: pathogenic variant, likely pathogenic, VUS (do NOT manage as positive), negative (does not eliminate risk — residual family-history risk may remain).
- Management implications: surveillance protocols, surgical options, chemoprevention.
- Cascade testing: at-risk relatives offered testing — each identified carrier enables testing their relatives, compounding benefit.
- Psychological support: distress is common but usually transient; genetic counseling improves coping and family communication.

**Direct-to-consumer testing:** 23andMe and similar offer limited BRCA testing (only 3 founder mutations) — negative results can be falsely reassuring (a negative 23andMe BRCA test does not exclude BRCA mutations). DTC pharmacogenomic tests are largely unvalidated for clinical use.

### B.4 Variants of uncertain significance (VUS)

~10–20% of genetic tests return VUS — variants whose clinical significance is unknown. Management: do not treat as pathogenic; reclassify over time as evidence accumulates (VUS reclassification programs downgrade ~90% to benign over years). VUS results generate anxiety, unnecessary procedures, and family-testing cascades of uncertain value — a major counseling challenge and a source of iatrogenic harm.

### B.5 Incidental and secondary findings

Multi-gene panels and exome sequencing return findings unrelated to the indication — e.g., a BRCA panel ordered for breast cancer risk may reveal a TP53 variant (Li-Fraumeni) or an LDLR variant (familial hypercholesterolemia). ACMG recommends reporting 73 actionable genes (v3.2 list) regardless of indication — genes with established interventions. The ethical tension: patients consented to cancer-risk testing may not want cardiac or metabolic findings; the ACMG framework argues actionable findings justify disclosure regardless, with pre-test consent covering this possibility.

### B.6 Carrier screening — population genomics for reproduction

Carrier screening identifies healthy people who carry one copy of a recessive disease allele — relevant when two carriers conceive:

- **Cystic fibrosis (CFTR):** most common severe recessive disease in European ancestry (~1/25 carrier rate); carrier screening offered preconception/pregnancy; if both partners carriers, 25% affected-child risk; options include IVF with PGT, adoption, donor gametes, or acceptance.
- **Spinal muscular atrophy (SMN1):** carrier rate ~1/40–1/60; leading genetic cause of infant death; carrier screening now routinely offered alongside CF.
- **Tay-Sachs, sickle cell, thalassemia:** ancestry-targeted screening; historically mandated by community programs (Dor Yeshorim in Orthodox Jewish communities achieves near-universal Tay-Sachs prevention).
- **Expanded carrier screening (ECS):** panels of 100–500 conditions offered regardless of ancestry — detects more carriers but raises questions about conditions of variable severity, incomplete penetrance, and uncertain clinical validity.
- **Down syndrome, trisomy 18/13:** screening via NIPT (cell-free DNA) — not carrier screening but prenatal screening; high sensitivity/specificity; positive results require diagnostic confirmation (CVS/amniocentesis).

The prevention logic is unique: carrier screening prevents disease in the *next generation* — a form of primordial prevention applied to reproduction.

### B.7 Pharmacogenomics — matching drugs to genotypes

Pharmacogenomics (PGx) is precision prevention's therapeutic cousin: using genotype to predict drug response and prevent adverse events or treatment failure.

**Established PGx applications relevant to prevention and chronic-disease management:**

- **CYP2C19 and clopidogrel:** ~25–50% of patients are CYP2C19 loss-of-function carriers with reduced clopidogrel activation; for secondary CVD prevention, alternatives (prasugrel, ticagrelor) or higher clopidogrel doses may be indicated — CPIC guidelines provide dosing recommendations.
- **SLCO1B1 and statins:** the *5 allele reduces hepatic statin uptake, raising myopathy risk ~4–17×; statin choice/dose can be guided — directly relevant to preventive statin prescribing.
- **VKORC1 and CYP2C9 and warfarin:** genotype-guided warfarin dosing reduces time-in-therapeutic-range and bleeding — the original PGx success story (though clinical benefit has been modest in trials).
- **CYP2D6 and codeine/tramadol:** ultrarapid metabolizers get dangerously high morphine levels (FDA boxed warning for children post-tonsillectomy); poor metabolizers get inadequate analgesia.
- **HLA-B*57:01 and abacavir:** mandatory screening before abacavir — prevents fatal hypersensitivity.
- **HLA-B*15:02 and carbamazepine:** screening prevents Stevens-Johnson syndrome in Asian ancestry populations.
- **DPYD and fluoropyrimidines:** DPYD deficiency causes severe 5-FU toxicity; dose reduction prevents life-threatening myelosuppression.
- **TPMT/NUDT15 and thiopurines:** guides azathioprine/6-MP dosing in IBD/allergy.
- **CYP2C9/VKORC1 and direct oral anticoagulants:** less relevant — DOACs bypass CYP metabolism.

**Implementation status:** PGx testing is recommended by CPIC (Clinical Pharmacogenetics Implementation Consortium) for ~30 gene-drug pairs; preemptive testing panels (testing many genes at once before drugs are needed) are being evaluated to overcome the "too late to test" problem — you need the genotype *before* prescribing, not after an adverse event.

**Limitations:** most PGx variants are common (unlike rare cancer mutations), effect sizes are modest, implementation infrastructure is lacking, and cost-effectiveness is unproven for most pairs. PGx is precision prevention in its most practical near-term form — but still ahead of its evidence base in routine care.

### B.8 Population genomic screening and newborn screening

**Newborn screening (NBS):** the original population genomic prevention program — heel-prick blood spot tested for 30–60 conditions (varies by state/country) within days of birth. Conditions screened (phenylketonuria, congenital hypothyroidism, sickle cell disease, cystic fibrosis, medium-chain acyl-CoA dehydrogenase deficiency, severe combined immunodeficiency, spinal muscular atrophy in some states) are treatable if detected early — preventing intellectual disability, organ damage, or death. NBS is the most successful population screening program ever implemented — it demonstrates that genetic screening works when: the condition is severe, the test is cheap and rapid, treatment exists and is effective, and the window for intervention is narrow and well-defined.

**Genomic newborn sequencing:** pilot programs sequencing the entire exome/genome of newborns identify ~3–5% with actionable findings — but raise ethical questions: incidental findings, uncertain significance variants, privacy, and the psychological burden on parents. Most programs use targeted gene panels rather than whole-genome sequencing.

**Population genomic screening for cancer:** population-based BRCA screening (offering testing to all Ashkenazi Jewish women, or all women regardless of ancestry) is being evaluated — models suggest it may be cost-effective in high-prevalence populations but raises questions about equity (who pays, who benefits) and the psychological impact of population-wide genetic testing.

## PART C — POLYGENIC RISK SCORES

### C.1 What PRS are

Genome-wide association studies (GWAS) have identified thousands of common variants — each with tiny individual effect — that collectively predict disease risk. A polygenic risk score (PRS) sums these variants (weighted by effect size) into a single number estimating an individual's genetic predisposition relative to population average.

PRS exist for: coronary artery disease, type 2 diabetes, breast cancer, prostate cancer, colorectal cancer, atrial fibrillation, Alzheimer's disease, BMI/obesity, major depression, inflammatory bowel disease, and dozens more.

### C.2 The promise

- **Risk stratification within populations:** PRS can identify the top 1% of individuals with CAD risk equivalent to heterozygous familial hypercholesterolemia — people who would never qualify for statins under current guidelines but who might benefit.
- **Refining screening:** PRS-enhanced models (e.g., Tyrer-Cuzick + PRS for breast cancer) improve risk prediction; PRS + mammographic density is a powerful combination.
- **Motivation:** some evidence suggests telling people their genetic risk increases motivation for lifestyle change — though results are mixed.

### C.3 The problems

- **Ancestry bias:** ~80% of GWAS participants are of European ancestry. PRS accuracy is substantially lower in African, Hispanic, and East Asian populations — the same inequity problem that plagues all genomic medicine, amplified because PRS are *portable* scores that don't recalibrate automatically.
- **Modest independent value:** most PRS add only ~5–15% improvement in risk discrimination (AUC increase ~0.02–0.05) beyond traditional risk factors. A PRS for CAD may move a person from "average" to "high" risk category, but traditional factors (smoking, BP, cholesterol) remain far more modifiable.
- **Clinical utility unproven:** no randomized trial has shown that PRS-guided prevention improves outcomes. Knowing you're high-risk doesn't tell you *what to do differently* beyond what risk factors already indicate.
- **Psychological burden:** high PRS can cause anxiety, fatalism, or unhealthy behaviors ("genetic determinism" — "my genes cause it, why bother"); low PRS can cause complacency ("my genes protect me").
- **Insurance and discrimination:** PRS could theoretically be used by insurers; GINA covers health insurance but not life, disability, or long-term care insurance.

### C.4 Where PRS might fit

The most defensible current use: **refining risk in intermediate-risk individuals** — e.g., a person with borderline breast cancer risk (Gail 1.5% 5-year) whose PRS pushes them into high-risk territory might warrant MRI screening; a person with intermediate CVD risk whose PRS is high might warrant earlier statin discussion. PRS as a *tiebreaker*, not a primary screening tool, is the emerging consensus.

## PART D — AI, BIG DATA, AND MACHINE LEARNING IN PREVENTION

### D.1 EHR-based prediction

Electronic health records contain decades of longitudinal data on millions of patients — diagnoses, labs, medications, procedures, vitals, social data. Machine-learning models trained on EHRs can predict future events with discrimination that often exceeds traditional risk models:

- **CVD prediction:** deep-learning models using EHR data predict 10-year ASCVD with AUC ~0.78–0.82 vs. ~0.75 for PCE; some incorporate unstructured data (clinical notes via NLP) and imaging.
- **Diabetes prediction:** ML models on EHR + claims data predict incident T2D with AUC ~0.80–0.85.
- **CKD progression:** models predict eGFR decline and kidney failure; used in nephrology referral decisions.
- **Hospital readmission:** LACE index and ML variants predict 30-day readmission — relevant to tertiary prevention.
- **Cancer risk:** mammography-based ML (e.g., Mirai, validated in >280,000 women) predicts 5-year breast cancer risk from a single mammogram image alone — outperforms clinical risk models by incorporating imaging features invisible to radiologists.

### D.2 Why ML models outperform traditional models

ML models exploit data dimensions unavailable to regression models: nonlinear interactions, hundreds of variables, unstructured text, imaging patterns, temporal sequences. A mammogram contains information about breast density, tissue patterns, and subtle parenchymal features that predict cancer risk beyond what clinical variables capture — the image is a risk biomarker.

### D.3 The implementation gap

Despite superior discrimination, ML risk models face barriers:

- **Calibration and drift:** ML models trained on one health system may miscalibrate in another; models degrade as practice patterns change.
- **Bias and fairness:** models trained on predominantly white, insured, urban populations may perform worse in underrepresented groups — the "algorithmic bias" problem documented in dermatology AI (lower accuracy on dark skin), risk prediction (underestimating Black patients' needs because the model learns that Black patients historically receive less care), and sepsis prediction (higher false-positive rates in some groups).
- **Explainability:** clinicians cannot interpret why an ML model assigns a risk score — the "black box" problem undermines trust and informed consent.
- **Regulatory pathway:** FDA has cleared some AI diagnostic tools but few risk-prediction models; the regulatory framework for clinical decision support is evolving.
- **Workflow integration:** a risk score is useless if no one acts on it — integrating ML predictions into EHR workflows with actionable recommendations is the unsolved implementation problem.
- **Evidence standard:** most ML risk models are validated retrospectively; few have prospective RCT evidence that acting on predictions improves outcomes.

### D.4 Big data and federated learning

- **Population health analytics:** health systems analyze EHR data to identify care gaps, predict disease outbreaks, and target interventions — population-level precision prevention.
- **Federated learning:** training ML models across multiple institutions without sharing raw patient data — addresses privacy concerns while enabling large-scale model development.
- **Wearable data:** continuous glucose monitors, activity trackers, sleep monitors generate dense longitudinal data — potential for real-time risk prediction and just-in-time interventions (e.g., stress management prompts when HRV drops).
- **Social determinants data:** integrating neighborhood-level data (food access, pollution, crime, walkability) into risk models — acknowledging that individual risk is shaped by environment.

### D.5 Digital health devices and continuous monitoring

Precision prevention is shifting from episodic measurement (annual labs, clinic visits) to continuous monitoring:

**Consumer wearables:**
- **Activity trackers:** step counts, heart rate, sleep duration/quality — moderate accuracy for population surveillance, limited accuracy for clinical decisions; evidence for health outcomes is mixed (STEP trial showed no significant difference in 30-minute activity increases vs. usual care).
- **Continuous glucose monitors (CGMs):** originally for diabetes management; now used by non-diabetics for "metabolic awareness" — real-time glucose response to food, exercise, sleep. Evidence for preventive benefit is early; potential for personalized nutrition ("precision nutrition").
- **Smartwatches and ECG:** atrial fibrillation detection (Apple Heart Study, Fitbit Heart Study — large pragmatic trials showing feasible AF detection but unclear whether it improves outcomes); fall detection in elderly.
- **Blood pressure wearables:** cuffless BP estimation from PPG signals — improving accuracy; potential for continuous hypertension monitoring.

**Remote patient monitoring (RPM):** FDA-cleared devices for chronic disease management — blood pressure cuffs, weight scales, pulse oximeters, CGMs transmitting data to clinicians. CMS reimburses RPM CPT codes — creating financial incentive for continuous monitoring. Evidence for preventive benefit in hypertension, CHF, and diabetes is growing but not definitive.

**Digital therapeutics (DTx):** FDA-cleared software interventions — reSET for substance use disorder, Somryst for chronic insomnia, Pear Therapeutics' various products (several companies have gone bankrupt, illustrating the gap between regulatory clearance and commercial viability). DTx for prevention (digital smoking cessation, weight loss, sleep) is emerging but evidence is limited.

**Mobile health apps:** thousands of health apps claim to promote prevention — few have rigorous evidence; app quality varies enormously; most lack clinical validation; the "app store" model doesn't ensure safety or efficacy.

### D.6 AI in prevention — ethics, regulation, and accountability

**Regulatory frameworks:**
- **FDA:** regulates AI/ML as Software as a Medical Device (SaMD) when it diagnoses, treats, or drives clinical decisions; "clinical decision support" tools that provide recommendations to clinicians (not patients) have more flexible oversight; the FDA's AI/ML SaMD action plan addresses adaptive algorithms that learn and change after deployment.
- **HIPAA and privacy:** health data from wearables, apps, and digital health tools may not be covered by HIPAA if collected by non-covered entities — a significant privacy gap.
- **Algorithmic accountability:** proposed regulations (EU AI Act, state laws) would require bias audits, transparency, and human oversight for high-risk AI systems including health risk prediction.

**Ethical issues:**
- **Informed consent:** patients may not understand that their data is used to train AI models; dynamic consent models are being explored.
- **Bias and discrimination:** AI systems trained on biased data can perpetuate or amplify health disparities — algorithmic fairness requires diverse training data and ongoing monitoring.
- **Liability:** when an AI model misses a cancer or underestimates risk, who is responsible — the developer, the clinician, the health system? Legal frameworks are unsettled.
- **Transparency:** "black box" AI decisions conflict with medical ethics principles of autonomy and informed consent — explainable AI (XAI) research aims to make model outputs interpretable.

### D.7 Validation and real-world evidence for AI prevention

The gap between AI model performance in research and clinical benefit is widening:

- **Retrospective validation:** most AI risk models are validated on historical data — they predict what *would have happened* to patients in the dataset, not what *will happen* when clinicians act on predictions.
- **Prospective trials needed:** to prove AI-guided prevention works, we need RCTs where one arm receives AI risk scores + interventions and the other receives usual care — measuring outcomes (disease incidence, mortality, costs), not just prediction accuracy.
- **Real-world evidence (RWE):** post-market surveillance of deployed AI tools — tracking whether predictions translate to better outcomes, whether biases emerge in practice, whether clinicians actually use the tools.
- **Adaptive AI:** models that learn and update after deployment — FDA's "Predetermined Change Control Plan" allows AI/ML models to be updated without full re-approval if changes are predefined — but raises questions about who validates updates.
- **Human-AI collaboration:** the optimal model may be human + AI — clinicians using AI as decision support rather than replacement; studies show AI + clinician often outperforms either alone, but workflow integration determines whether benefits are realized.

## PART E — MICROBIOME, EPIGENETICS, AND THE EXPOSOME

### E.1 The microbiome as a prevention target

The human microbiome — ~38 trillion bacteria, viruses, and fungi, concentrated in the gut — is increasingly recognized as a modifiable risk factor for chronic disease:

- **Gut microbiome and metabolic disease:** dysbiosis (microbial imbalance) is associated with obesity, T2D, IBD, and cardiovascular disease; short-chain fatty acid production (butyrate) is protective; microbiome composition predicts glycemic response to food in some studies.
- **Microbiome and cancer:** Fusobacterium nucleatum promotes colorectal cancer; gut microbiome modulates immunotherapy response; intratumoral microbiome is an active research area.
- **Microbiome and mental health:** the gut-brain axis; microbiome composition correlates with depression and anxiety; psychobiotics (probiotics for mental health) are early-stage.
- **Interventions:** probiotics, prebiotics, fecal microbiota transplantation (FMT — established for recurrent C. difficile, experimental for IBD, metabolic syndrome, and even depression), dietary fiber (feeds beneficial bacteria), fermented foods.

**Prevention status:** microbiome-based prevention is promising but unproven — no microbiome intervention has demonstrated disease-prevention efficacy in rigorous trials. The microbiome is a *target*, not yet a *tool*.

### E.2 Epigenetics — the interface of genes and environment

Epigenetic modifications — DNA methylation, histone modification, non-coding RNA — regulate gene expression without changing DNA sequence. They are the molecular interface between genetics and environment:

- **Developmental programming:** fetal and early-life exposures (nutrition, stress, toxins) alter epigenetic marks, affecting lifelong disease risk — the "developmental origins of health and disease" (DOHaD) hypothesis.
- **Aging clocks:** DNA methylation patterns predict biological age; Horvath clock and GrimAge correlate with mortality and disease risk — potential biomarkers for prevention efficacy.
- **Transgenerational effects:** some epigenetic marks may be transmitted across generations — grandmaternal nutrition affecting grandchild health (Dutch Hunger Winter studies).
- **Reversibility:** unlike genetic mutations, epigenetic marks are potentially reversible — dietary, exercise, and pharmacological interventions may "reset" epigenetic age.

### E.3 The exposome — total environmental exposure

The exposome is the totality of environmental exposures (chemical, physical, biological, social) over a lifetime — the "environmental genome" complementing the human genome. Exposome research is nascent but aims to capture the cumulative environmental determinants of disease that genomic and lifestyle data miss: air pollution, endocrine disruptors, pesticides, heavy metals, noise, social stress, and the built environment. Wearable sensors, geospatial data, and biomonitoring are beginning to measure exposome components — a frontier for precision environmental prevention.

### E.4 Mental health and behavioral precision prevention

Precision prevention is extending beyond physical disease to mental health and behavior:

**Digital phenotyping:** passive smartphone data — typing patterns, GPS movement, social media activity, sleep patterns — can detect depression, anxiety, and psychosis risk before clinical symptoms emerge; studies show digital phenotyping can predict depressive episodes with moderate accuracy, but privacy concerns and limited clinical validation restrict use.

**Polygenic risk for mental illness:** PRS for major depression, schizophrenia, and bipolar disorder exist but have poor clinical utility — mental illness is highly polygenic with low heritability explained by common variants; PRS explain <5% of variance.

**Wearable-based mental health monitoring:** heart rate variability, sleep disruption, and activity changes detected by wearables correlate with mood episodes in bipolar disorder and depression; "digital biomarkers" for mental health are being studied but not yet clinically validated.

**Behavioral precision prevention:** just-in-time adaptive interventions (JITAIs) — interventions delivered at the moment of need based on real-time data (e.g., smoking cessation app that detects stress via HRV and delivers a coping prompt; weight loss app that detects restaurant proximity and suggests healthy options). JITAIs are the cutting edge of behavioral precision prevention — moving from "one-size-fits-all" programs to dynamically tailored interventions.

## PART F — CLIMATE CHANGE, ENVIRONMENT, AND GLOBAL PREVENTION

### F.1 Climate change as a health threat

Climate change is the defining population-health challenge of the 21st century — and its health effects are largely preventable through mitigation and adaptation:

**Direct effects:**
- Heat-related illness and death: extreme heat kills more people than any other weather hazard in most regions; heat waves caused >61,000 excess deaths in Europe in 2022 alone; outdoor workers, elderly, and low-income populations are most vulnerable.
- Vector-borne disease expansion: malaria, dengue, West Nile, Lyme disease, and tick-borne illnesses expanding geographically and temporally as vectors' ranges shift.
- Waterborne disease: flooding contaminates water supplies; cholera outbreaks follow climate-driven disasters.
- Air pollution: climate change worsens ozone and particulate matter — respiratory and cardiovascular disease.

**Indirect effects:**
- Food insecurity and malnutrition: drought, flood, and temperature shifts reduce crop yields; climate change threatens nutrition security.
- Mental health: climate anxiety, eco-grief, displacement trauma, and community disruption.
- Health system strain: disasters overwhelm health infrastructure; supply chain disruption affects medications and equipment.

**Prevention strategies:**
- Mitigation: reduce greenhouse gas emissions (energy transition, transportation, agriculture, industry) — the ultimate prevention for climate-driven disease.
- Adaptation: heat action plans, early warning systems, vector control, climate-resilient health infrastructure.
- Health system decarbonization: health care contributes ~4–5% of global emissions; "green" health systems reduce their own footprint.
- Co-benefits: active transportation (walking/cycling) reduces emissions AND chronic disease; plant-based diets reduce emissions AND metabolic disease; energy-efficient housing reduces emissions AND respiratory disease.

### F.2 Environmental prevention beyond climate

- **Air pollution:** WHO estimates 7 million premature deaths/year from ambient and household air pollution; PM2.5 causes cardiovascular and respiratory disease, cancer, and cognitive decline; interventions: clean cookstoves, air quality regulation, low-emission zones, clean energy transitions.
- **Water, sanitation, hygiene (WASH):** unsafe water causes ~500,000 diarrheal deaths/year; interventions: water treatment, sanitation infrastructure, hygiene promotion — among the most cost-effective health interventions globally.
- **Occupational health:** workplace exposures (asbestos, silica, chemicals, noise, ergonomic hazards) cause substantial disease burden; occupational health services, PPE, engineering controls, and exposure limits prevent work-related disease.
- **Built environment:** walkable neighborhoods, green space, food access, housing quality — the "social determinants" made physical; zoning and urban planning are prevention tools.
- **Chemical safety:** pesticides, endocrine disruptors, heavy metals — regulation (REACH in EU, TSCA in US), biomonitoring, and exposure reduction.

### F.3 Global prevention priorities

- **Vaccination campaigns:** Gavi, the Vaccine Alliance; COVAX; polio eradication (near-complete); measles elimination efforts; HPV vaccination scale-up (single-dose HPV vaccine now recommended by WHO for girls 9–14).
- **Neglected tropical diseases (NTDs):** preventive chemotherapy (mass drug administration for lymphatic filariasis, onchocerciasis, schistosomiasis, soil-transmitted helminths); vector control (bed nets for malaria); WASH interventions.
- **Malaria:** RTS,S and R21 vaccines (first malaria vaccines, 2021/2023); bed nets, indoor residual spraying, seasonal chemoprevention; artemisinin resistance monitoring.
- **Health systems strengthening:** primary health care (Alma-Ata/Astana declarations); health workforce; supply chains; health information systems; universal health coverage.
- **WHO "best buys":** cost-effective interventions including tobacco taxation, alcohol control, salt reduction, immunization, hypertension/diabetes management, cervical cancer screening, childhood nutrition — the global prevention priority list.

### F.4 Antimicrobial resistance — the prevention crisis

Antimicrobial resistance (AMR) is arguably the greatest global health threat after climate change — and it is substantially a *prevention failure*:

- **Scale:** AMR caused ~1.27 million deaths in 2019 (Lancet study); projections suggest 10 million deaths/year by 2050 if unchecked; common infections (UTIs, pneumonia, sepsis, gonorrhea) are becoming untreatable.
- **Causes:** antibiotic overuse in humans (especially inappropriate prescribing for viral infections), agricultural use (antibiotics in livestock feed — ~70% of antibiotics sold in the US are for animals), and environmental contamination.
- **Prevention strategies:**
  - **Antimicrobial stewardship:** programs in hospitals and clinics to optimize antibiotic use — right drug, right dose, right duration; "start smart, then focus" approaches.
  - **Vaccination:** preventing infections reduces antibiotic demand — pneumococcal, influenza, Hib, and COVID vaccines are AMR prevention tools.
  - **Diagnostics:** rapid diagnostic tests to distinguish bacterial from viral infections — reduce unnecessary antibiotic prescribing.
  - **Infection prevention and control (IPC):** hand hygiene, isolation, environmental cleaning — prevent transmission of resistant organisms (especially in hospitals).
  - **Regulation:** restricting antibiotic use in agriculture (EU banned growth-promoter antibiotics in 2006); prescription-only antibiotic sales.
  - **New drug development:** economic incentives needed — antibiotics are less profitable than chronic-disease drugs; subscription models ("Netflix" model for antibiotics) are being piloted.

AMR prevention is a stark reminder that prevention is not only about chronic disease — infectious disease prevention through stewardship, vaccination, and IPC is equally critical.

## PART G — SYNTHESIS: THE PRECISION PREVENTION PARADOX

### G.1 The promise vs. the reality

Precision prevention promises to match intervention to individual risk — delivering more benefit with less harm by targeting those who need it most. The reality is more nuanced:

- **Risk models work but imperfectly:** C-statistics of 0.70–0.80 mean substantial misclassification; calibration fails outside derivation populations.
- **Genetic testing works for rare high-penetrance syndromes:** BRCA, Lynch, FAP management is established and effective — but these explain <10% of cancer burden.
- **PRS adds modest value:** improves discrimination slightly; ancestry bias limits global applicability; clinical utility unproven.
- **PGx is practical but incremental:** prevents adverse events; doesn't fundamentally change prevention strategy.
- **ML models outperform but don't implement:** superior discrimination on retrospective data; few prospective outcome trials; workflow integration unsolved.
- **Microbiome/epigenetics/exposome are frontier science:** promising targets; no proven preventive interventions yet.

### G.2 The equity paradox

Precision prevention could reduce inequity (better targeting of limited resources to those at highest risk) or amplify it (genomic tools that work poorly in underrepresented populations; ML models trained on biased data; precision medicine accessible only to the wealthy). The equity outcome depends on deliberate design choices — equitable representation in research cohorts, calibration in diverse populations, and access policies that don't stratify by income or geography.

### G.3 The Rose paradox revisited

Rose's insight — that population strategies often outperform high-risk strategies — applies directly to precision prevention. A population strategy (e.g., salt reduction, tobacco taxation) shifts the entire risk distribution and benefits everyone including those not yet "high-risk"; a precision strategy (e.g., statins for the top 20% risk) concentrates benefit on those already identified as high-risk. Precision prevention is most powerful when it *identifies* people for whom population strategies are insufficient — the "high-risk remainder" after population-level improvements — not when it replaces population strategies entirely.

### G.4 Risk communication — the missing link

Precision prevention produces numbers — probabilities, risk scores, genetic variants — but numbers do not change behavior unless they are communicated effectively:

- **Absolute vs. relative risk:** "Your risk is doubled" sounds alarming but may mean 2% → 4%; "Your risk is 4% over 10 years" is more informative; clinicians must communicate absolute risk in understandable terms.
- **Icon arrays and visual aids:** showing 100 people with 4 highlighted as "will develop disease" is more understandable than "4% risk" — visual risk communication improves comprehension and decision-making.
- **Natural frequencies vs. probabilities:** "1 in 25 people like you will develop this" is more intuitive than "4% probability" — natural frequencies reduce cognitive burden.
- **Uncertainty communication:** risk models have confidence intervals; communicating uncertainty honestly builds trust but may reduce perceived credibility — the tension between honesty and persuasion.
- **Genetic risk communication:** "You have a BRCA1 mutation" requires explanation of what it means (high but not certain risk), what it doesn't mean (not a diagnosis), and what options exist (screening, surgery, surveillance) — genetic counselors specialize in this communication.

### G.5 The way forward

1. **Implement what works now:** genetic testing for hereditary cancer syndromes (established benefit); PGx for high-risk drug-gene pairs (clopidogrel-CYP2C19, statin-SLCO1B1); risk models that are validated and calibrated in the target population.
2. **Prove before promoting:** PRS, ML risk models, microbiome interventions, and exposome-based prevention require prospective outcome trials before routine adoption.
3. **Design for equity:** diverse research cohorts, equitable access, and explicit equity evaluation in every precision-prevention program.
4. **Integrate, don't replace:** precision prevention complements population prevention — the optimal strategy combines both.
