---
title: "DOMAIN 67 — CLINICAL PHARMACOLOGY AND THERAPEUTIC DRUG MONITORING"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_067/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XIV — Pharmacology and Therapeutics"
domain: 67 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_14_pharmacology.md`"
---
# DOMAIN 67 — CLINICAL PHARMACOLOGY AND THERAPEUTIC DRUG MONITORING

## Treatise on the Application of Pharmacological Principles to Individual Patients

**Department:** XIV — Pharmacology and Therapeutics
**Domain:** 67 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_14_pharmacology.md`

---






## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation |
|----|-------|-----------|
| 0 | Domain charter, scope and method | 3,000 |
| 1 | Foundations of clinical pharmacology | 3,500 |
| 2 | Clinical pharmacokinetics and population modeling | 4,500 |
| 3 | Pharmacokinetics in organ dysfunction and critical illness | 4,500 |
| 4 | Pharmacokinetics in special populations | 4,500 |
| 5 | Principles of drug dosing and individualization | 4,500 |
| 6 | Therapeutic drug monitoring: principles, methods and interpretation | 6,000 |
| 7 | Therapeutic drug monitoring of cardiac, anticonvulsant and psychiatric drugs | 5,000 |
| 8 | Therapeutic drug monitoring of antimicrobials and immunosuppressants | 4,500 |
| 9 | Drug interactions in clinical practice | 5,500 |
| 10 | Pharmacogenomics and precision dosing | 4,500 |
| 11 | Antibiotic pharmacokinetics and pharmacodynamics | 3,500 |
| 12 | Chemotherapy and immunosuppressant dosing and monitoring | 3,500 |
| 13 | Drug allergy, adverse reactions and pharmacovigilance | 5,000 |
| 14 | Polypharmacy, medication safety and medication errors | 3,500 |
| 15 | Pharmacoeconomics and drug utilization | 3,000 |
| 16 | Clinical trials, real-world evidence and evidence-based prescribing | 3,500 |
| 17 | Personalized dosing and the future of clinical pharmacology | 3,000 |
| 18 | Synthesis and reference archive | — |
| | **Total** | **~75,000** |

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–5

### 0.1 Domain charter

This treatise examines clinical pharmacology as the discipline that translates the universal principles of pharmacology — what drugs do to the body and what the body does to drugs — into safe, effective, individualized therapy for real patients. Where general pharmacology (Domain 66) treats drug action as a problem of mechanism and dose-response under controlled conditions, clinical pharmacology treats it as a problem of application: how to select the right drug, at the right dose, for the right patient, at the right time, with the right monitoring, in the presence of comorbidities, polypharmacy, organ dysfunction, and genetic variation.

The domain's central objects are the prescription and the patient. A prescription is a decision under uncertainty: the prescriber must predict a patient's pharmacokinetic and pharmacodynamic response using population data, then adjust for what is known or suspected about that individual. Therapeutic drug monitoring (TDM) is the discipline's signature technology — the measurement of drug concentrations in blood at carefully timed intervals to guide dosing of drugs with narrow therapeutic windows. Drug interaction management, adverse drug reaction surveillance, pharmacovigilance, pharmacogenomic testing, and pharmacoeconomic evaluation are the domain's complementary instruments for making drug therapy both effective and safe at scale.

Clinical pharmacology sits at the intersection of four traditions: basic pharmacology (mechanism and modeling), pharmacy (formulation, dispensing, medication management), clinical medicine (diagnosis and treatment goals), and public health (drug safety surveillance, rational drug use, cost). Its practitioners — clinical pharmacologists, clinical pharmacists, pharmacometricians, and increasingly bioinformaticians — work in hospitals, regulatory agencies, the pharmaceutical industry, and health systems research. The domain therefore treats both the individual patient encounter (should this patient receive this dose?) and the population level (should this drug be on formulary? does this safety signal warrant action?) as legitimate objects of study.

The blueprint for this treatise follows the Department XIV architecture: the clinical-pharmacology blueprint chapter groups (CG1–CG20) have been re-organized here into eighteen chapters that progress from foundations through methods (PK, TDM, interaction analysis, pharmacogenomics) to applications (antibiotics, chemotherapy, immunosuppression, allergy, safety, economics) and finally to synthesis. Throughout, the treatise distinguishes carefully between pharmacokinetic facts (which are measurable and modelable), clinical judgment (which integrates evidence with patient values), and regulatory/policy decisions (which allocate risk across populations). Conflating these levels — treating a population-average dose as a mandate, or a single adverse event as proof of causation — is the domain's recurring failure mode, and the treatise is structured to make those distinctions explicit.

### 1.1 Definition and scope

Clinical pharmacology is the branch of pharmacology concerned with the study of drugs in humans — their effects, their fate in the body, their dosage, and their therapeutic and adverse outcomes in clinical populations. Its scope includes:

- **Clinical pharmacokinetics:** how drug absorption, distribution, metabolism, and excretion vary across individuals and disease states, and how that variation can be predicted and managed.
- **Clinical pharmacodynamics:** how drug effects vary across individuals, including concentration-effect relationships, biomarkers, and endpoints.
- **Dose individualization:** renal and hepatic dose adjustment, weight- and surface-area-based dosing, therapeutic drug monitoring, and pharmacogenomic-guided dosing.
- **Drug interaction management:** detection, prediction, and clinical management of pharmacokinetic and pharmacodynamic interactions.
- **Drug safety:** adverse drug reaction detection, causality assessment, reporting, and risk management; medication errors; pharmacovigilance.
- **Special populations:** pediatrics, geriatrics, pregnancy and lactation, obesity, critical illness, organ impairment, HIV, and pharmacogenetic subgroups.
- **Rational prescribing and drug utilization:** evidence-based selection, formulary management, adherence, deprescribing, and polypharmacy.
- **Evaluation methods:** clinical trial design (Phase I–IV), real-world evidence, pharmacoeconomics, and decision support.

Clinical pharmacology differs from clinical pharmacy (which focuses on medication therapy management, dispensing, and patient counseling), from general pharmacology (which covers universal mechanisms), and from clinical medicine (which uses drugs as one tool among many). The boundary is porous — a clinical pharmacologist and a clinical pharmacist may perform identical TDM consultations — but the disciplinary center of gravity differs: clinical pharmacology emphasizes the science of drug behavior and dosing, while clinical pharmacy emphasizes the operational delivery of medication therapy.

### 1.2 Clinical pharmacology as a patient-centered science

The distinctive epistemic feature of clinical pharmacology is that its unit of analysis is the individual patient, not the molecule or the trial population. Population pharmacokinetic (popPK) models — mixed-effects models that estimate both population-typical parameters and individual deviations — were developed precisely because the average patient does not exist. Every dosing decision is therefore an exercise in Bayesian updating: begin with the population prior, incorporate the individual's covariates (weight, renal function, genotype, interacting drugs), and revise with measured concentrations when available.

This framing clarifies why TDM is not merely "checking a level" but a decision problem: the clinician must choose *when* to sample (trough, peak, or random), *which* drug concentrations matter (parent drug, metabolite, or pharmacodynamic surrogate), and *how* to act on the result (adjust dose, change interval, investigate adherence or interactions). The same logic extends to pharmacogenomics: a genotype result is meaningful only insofar as it changes a prescribing decision — a distinction formalized as "clinical utility."

### 1.3 Relationship to the corpus

This domain depends on Domain 66 (general pharmacology) for receptor theory, dose-response principles, and ADME mechanisms; it supplies drug-class pharmacology content that organ-system domains (cardiology, infectious disease, oncology, psychiatry) apply clinically. Toxicology (Domain 69) treats overdose and poisoning in depth — this domain covers therapeutic-range drug safety and the clinical management of adverse effects. Pharmaceutical sciences (Domain 70) cover formulation and delivery; this domain treats the clinical consequences of formulation differences (bioavailability, food effects, extended release). The boundary is methodological: when the question is "how does this drug behave in this patient," this domain owns it; when the question is "how was this formulation designed," Domain 70 owns it.

---

## 2. CLINICAL PHARMACOKINETICS AND POPULATION MODELLING

### 2.1 Why clinical pharmacokinetics differs from textbook pharmacokinetics

Standard pharmacokinetic teaching describes the "average" patient: normal renal function, normal hepatic blood flow, stable physiology, no interacting drugs. Clinical pharmacokinetics begins where that patient disappears. The same drug can produce a tenfold range of exposure across patients, driven by body size, organ function, age, critical illness, drug interactions, and genetics. The clinical pharmacologist's task is to predict and manage this variability rather than merely describe the mean.

The tools of the trade are population pharmacokinetic (popPK) models — typically nonlinear mixed-effects models (NONMEM, Monolix, nlmixr) that estimate a structural model (e.g., one- or two-compartment disposition), a statistical model for between-subject variability, and covariate effects (weight on volume, creatinine clearance on clearance, CYP2C19 genotype on clearance). These models power modern TDM software (e.g., Bayesian forecasting for vancomycin and aminoglycosides) and regulatory dose recommendations.

### 2.2 Sources of pharmacokinetic variability

Pharmacokinetic variability is conventionally partitioned into:

- **Between-subject variability (BSV):** stable differences between patients — genetics, body composition, organ function, age, sex, ethnicity.
- **Within-subject variability (WSV):** fluctuation within a patient over time — adherence, food effects, circadian variation, acute illness.
- **Between-occasion variability (BOV):** differences across dosing occasions — hospital vs. home, fed vs. fasted, interacting drugs started or stopped.

For the prescriber, the practical implication is that a dose producing the target concentration today may not tomorrow if renal function deteriorates, a new CYP inhibitor is added, or the patient misses doses. TDM programs must therefore be paired with clinical reassessment, not treated as a one-time calculation.

### 2.3 Nonlinear pharmacokinetics

Most drugs exhibit linear PK — doubling the dose doubles the exposure. Clinically important exceptions include:

- **Capacity-limited metabolism:** phenytoin (Michaelis–Menten kinetics at therapeutic doses), ethanol, aspirin at high doses. For phenytoin, a small dose increase can produce a disproportionate concentration rise — the basis of its narrow therapeutic index and the reason small maintenance-dose adjustments require level checks.
- **Saturable absorption or transport:** some drugs show dose-dependent bioavailability.
- **Time-dependent kinetics:** autoinduction (carbamazepine, rifampin) and auto-inhibition (some protease inhibitors) change clearance over weeks of therapy.

Nonlinearity is clinically dangerous because population-typical dose predictions fail; TDM or careful titration becomes mandatory.

### 2.4 The Bayesian approach to dosing

Modern TDM increasingly uses Bayesian forecasting: a popPK model is conditioned on the individual's measured concentrations to produce an individualized posterior estimate of clearance and volume, which then predicts the dose needed to achieve a target concentration-time profile. This approach is superior to traditional first-order (Sawchuk–Zaske) methods because it:

- Uses all available levels, not just trough and peak.
- Handles sparse sampling (one level) robustly.
- Incorporates covariates (renal function, weight, interacting drugs) as prior information.
- Can be implemented in bedside software and electronic health record (EHR) clinical decision support.

Bayesian TDM is now standard for vancomycin, aminoglycosides, and increasingly for immunosuppressants (tacrolimus, cyclosporine) and some anticancer drugs (methotrexate rescue, busulfan).

### 2.5 Pharmacokinetic–pharmacodynamic (PK/PD) integration

Concentration alone does not predict effect. The exposure–response relationship depends on the drug's mechanism:

- **Concentration-dependent killing (antibiotics):** effect correlates with peak concentration or AUC/MIC — aminoglycosides, fluoroquinolones, daptomycin, and vancomycin (AUC-guided).
- **Time-dependent killing:** effect correlates with time above MIC — β-lactams, macrolides, clindamycin.
- **Concentration-dependent toxicity:** aminoglycoside nephrotoxicity/ototoxicity, vancomycin nephrotoxicity.

This integration is the foundation of antibiotic dosing (Chapter 11), chemotherapy dosing (Chapter 12), and the interpretation of TDM levels: a "therapeutic" trough may still be subtherapeutic if the AUC/MIC target is not met, and a "supratherapeutic" peak may be acceptable if toxicity markers are absent.

---

## 3. PHARMACOKINETICS IN ORGAN DYSFUNCTION AND CRITICAL ILLNESS

### 3.1 Renal impairment

The kidney is the dominant excretion organ for most renally cleared drugs and active metabolites. Renal impairment reduces clearance of drugs and metabolites in proportion to the loss of glomerular filtration and tubular secretion. Clinical management requires:

- **Estimating renal function accurately.** Cockcroft–Gault (CrCl) remains the standard for drug dosing because most drug-label adjustments were derived with it; CKD-EPI eGFR is preferred for staging chronic kidney disease but may not match the equations used in labeling. In extremes of body size, critical illness, or unstable renal function, measured creatinine clearance (timed urine collection) or measured GFR may be needed.
- **Adjusting dose or interval.** For drugs with narrow therapeutic indices and renally cleared active moieties — aminoglycosides, vancomycin, digoxin, lithium, metformin (contraindicated below eGFR 30), direct oral anticoagulants (dose-reduced in renal impairment), gabapentin, pregabalin, many antivirals — dose reduction or interval prolongation is mandatory.
- **Recognizing accumulation of metabolites.** Morphine's active metabolite morphine-6-glucuronide accumulates in renal failure, causing delayed respiratory depression; pethidine's norpethidine causes seizures; metformin accumulation causes lactic acidosis. The parent drug level may look acceptable while the metabolite is toxic.
- **Dialysis considerations.** Hemodialysis removes many drugs (aminoglycosides, vancomycin, lithium, metformin, some β-lactams) and may require supplemental dosing post-dialysis; peritoneal dialysis removes less. Drugs highly protein-bound or with large volumes of distribution are poorly dialyzable.

### 3.2 Hepatic impairment

The liver performs two clinically distinct functions relevant to drug disposition: **hepatic blood flow** (determines extraction of high-extraction drugs) and **enzyme/transporter activity** (determines metabolism of low-extraction drugs). These fail differently:

- **High-extraction drugs** (e.g., propranolol, morphine, lidocaine, many SSRIs): clearance depends on hepatic blood flow. In cirrhosis with portosystemic shunting and reduced flow, clearance falls even if enzyme activity is preserved; dose reduction is often needed.
- **Low-extraction drugs** (e.g., warfarin, phenytoin, theophylline): clearance depends on intrinsic metabolic capacity. In severe hepatocellular disease, enzyme activity falls; dose reduction is needed.
- **Portosystemic shunting** bypasses first-pass metabolism, increasing oral bioavailability of high-extraction drugs — a patient with cirrhosis may need a lower oral dose of propranolol than predicted from IV data.
- **Hypoalbuminemia** reduces protein binding, increasing free fraction of highly bound drugs (phenytoin, warfarin, valproate). Total drug level may appear therapeutic while free (active) level is toxic, or vice versa.

The Child–Pugh score classifies cirrhosis severity and guides dose adjustment, but it is imperfect; where possible, drug-specific guidance or TDM should be used. Drug-induced liver injury (DILI) is a separate but related concern — monitoring liver enzymes for drugs with known hepatotoxicity (isoniazid, amiodarone, methotrexate, azathioprine) is part of safe prescribing.

### 3.3 Cardiac impairment and heart failure

Heart failure alters drug PK through reduced cardiac output (reduced hepatic and renal perfusion), gut edema (reduced absorption of oral drugs), and altered volume of status (increased volume of distribution for hydrophilic drugs, decreased for lipophilic). Practical consequences:

- Reduced absorption of oral drugs in decompensated heart failure — consider IV or subcutaneous routes when oral bioavailability is unreliable.
- Increased volume of distribution for hydrophilic drugs (aminoglycosides, vancomycin) — loading doses may need adjustment.
- Reduced clearance of renally and hepatically cleared drugs — maintenance doses may need reduction.
- Hypoalbuminemia increases free fraction of protein-bound drugs.

### 3.4 Critical illness and sepsis

Critically ill patients have profoundly altered PK:

- **Augmented renal clearance (ARC):** young, septic patients with hyperdynamic circulation may have CrCl >130 mL/min, causing subtherapeutic concentrations of renally cleared drugs (vancomycin, β-lactams, aminoglycosides). ARC is a major cause of antibiotic treatment failure in ICU.
- **Capillary leak and third-spacing:** increased volume of distribution for hydrophilic drugs.
- **Hypoalbuminemia:** increased free fraction.
- **Organ dysfunction:** combined renal and hepatic impairment.
- **Cytokine effects on CYP:** sepsis and inflammation downregulate CYP3A4 and other enzymes (the "cytokine storm" effect), reducing clearance of CYP-metabolized drugs — a mechanism underlying many drug interactions in critical illness.
- **Drug removal by extracorporeal support:** continuous renal replacement therapy (CRRT), ECMO, and plasmapheresis remove drugs variably; dosing must account for the specific modality.

TDM is often essential in critical illness because population-typical dosing fails in both directions (subtherapeutic from ARC and supratherapeutic from organ failure).

### 3.5 Drug–protein binding alterations in disease

Many drugs bind to albumin and α1-acid glycoprotein. Disease states that alter binding — hypoalbuminemia (liver disease, nephrotic syndrome, critical illness), uremia (altered binding of acidic drugs), acidosis (increased free fraction of weak bases) — change the free (active) fraction. For highly bound drugs with narrow therapeutic indices (phenytoin ~90% bound, warfarin ~99%, valproate ~90%), total levels may be misleading; free drug monitoring is preferred when available.

---

## 4. PHARMACOKINETICS IN SPECIAL POPULATIONS

### 4.1 Pediatrics

Children are not small adults. Developmental pharmacology affects every PK process:

- **Absorption:** gastric pH is higher in neonates (affecting acid-labile drugs), gastric emptying is delayed, intestinal permeability is increased in neonates (risk of toxicity from orally administered toxins and some drugs), and first-pass metabolism is immature.
- **Distribution:** higher total body water (affects water-soluble drugs), lower fat stores, lower albumin (affects binding), immature blood-brain barrier (affects CNS drug penetration).
- **Metabolism:** CYP enzymes develop at different rates — CYP3A7 is dominant in neonates (switches to CYP3A4), CYP2D6 and CYP2C9/2C19 mature over the first year, UGTs are immature (affecting bilirubin conjugation and some drugs like chloramphenicol — "gray baby syndrome").
- **Excretion:** GFR is ~30% of adult values at birth, reaching adult levels by ~1 year; tubular secretion matures later.

Dosing is therefore weight-based (mg/kg) for most drugs, with special rules for neonates, infants, and adolescents. Excipient safety (propylene glycol, benzyl alcohol, sodium) matters in neonates. Many drugs lack pediatric labeling; off-label use is common and requires heightened vigilance.

### 4.2 Geriatrics

Aging affects PK through:

- **Reduced renal function:** GFR declines ~1 mL/min/year after age 40, even without renal disease; creatinine clearance must be estimated, not assumed.
- **Reduced hepatic mass and blood flow:** decreased first-pass metabolism and clearance of high-extraction drugs.
- **Altered body composition:** increased fat (increased volume of distribution for lipophilic drugs), decreased water and muscle (decreased volume for hydrophilic drugs), decreased albumin (increased free fraction).
- **Polypharmacy:** average older adult takes 5+ medications; interaction risk compounds.
- **Pharmacodynamic sensitivity:** increased sensitivity to CNS depressants, anticoagulants, and hypoglycemics; reduced compensatory mechanisms.

The Beers Criteria and STOPP/START criteria identify potentially inappropriate medications in older adults; deprescribing is a core clinical pharmacology intervention. Falls risk from sedatives, hypoglycemia from sulfonylureas and insulin, and bleeding from anticoagulants are the highest-priority safety concerns.

### 4.3 Pregnancy and lactation

Pregnancy alters PK through increased plasma volume (increased volume of distribution), increased GFR (increased renal clearance of many drugs), increased hepatic blood flow and CYP3A4 activity (increased clearance of some drugs), decreased albumin (increased free fraction), and placental transfer of drugs to the fetus.

Key principles:

- **Teratogenicity:** critical windows are organogenesis (weeks 3–8) for structural malformations; later exposure can affect fetal brain development and function. FDA pregnancy categories (A/B/C/D/X) are being replaced by the PLLR (Pregnancy and Lactation Labeling Rule) narrative format.
- **Drugs with known teratogenicity:** thalidomide, isotretinoin, warfarin, valproate, methotrexate, ACE inhibitors/ARBs (fetal renal toxicity), mycophenolate.
- **Drugs requiring dose adjustment in pregnancy:** many antiepileptics (increased clearance), levothyroxine (increased requirement), some antiretrovirals.
- **Lactation:** most drugs pass into breast milk; risk depends on maternal dose, drug properties (molecular weight, protein binding, lipid solubility), and infant factors (age, prematurity, illness). Resources like LactMed guide decisions.

### 4.4 Obesity and bariatric surgery

Obesity alters PK through increased volume of distribution (both fat and lean mass), altered protein binding, and variable effects on clearance. Weight-based dosing requires choosing the right weight descriptor:

- **Total body weight (TBW):** appropriate for some antibiotics (vancomycin in some protocols), some chemotherapy.
- **Adjusted body weight (ABW = IBW + 0.4×(TBW−IBW)):** often used for aminoglycosides and some antimicrobials.
- **Ideal body weight (IBW):** used for some drugs where adipose distribution is irrelevant.
- **Body surface area (BSA):** used for chemotherapy dosing.

Bariatric surgery (Roux-en-Y gastric bypass, sleeve gastrectomy) alters absorption of oral drugs — extended-release formulations, enteric-coated drugs, and drugs requiring specific absorption sites may have reduced bioavailability. TDM and clinical monitoring are essential post-bariatric surgery.

### 4.5 Pharmacogenomic populations

Pharmacogenomic variation creates subpopulations with altered drug response — poor metabolizers (PM), intermediate metabolizers (IM), extensive metabolizers (EM), and ultra-rapid metabolizers (UM) for CYP2D6, CYP2C19, CYP2C9, and others. These variants are covered in Chapter 10 but are a special-population issue because genotype-guided dosing can prevent toxicity (codeine in UM, clopidogrel in PM) or treatment failure (warfarin in VKORC1/CYP2C9 variants).

---

## 5. PRINCIPLES OF DRUG DOSING AND INDIVIDUALIZATION

### 5.1 The dosing decision as a probabilistic problem

Every dosing decision balances efficacy against toxicity under uncertainty. The prescriber must estimate:

- **The target exposure** (concentration, AUC, or pharmacodynamic endpoint) needed for efficacy.
- **The patient's likely PK parameters** (clearance, volume of distribution) given their covariates.
- **The therapeutic index** (ratio of toxic to effective dose) — narrow-index drugs demand more precision.
- **The cost of error** — a missed dose of an antibiotic may be less harmful than a toxic dose of digoxin.

This framing clarifies why "standard" doses exist for population-average patients and why deviations are expected — and often required — for individuals.

### 5.2 Loading doses and maintenance doses

For drugs with long half-lives or narrow therapeutic windows, a **loading dose** achieves target concentrations quickly, followed by a **maintenance dose** to sustain them. The loading dose is calculated from volume of distribution (Vd): LD = Vd × target concentration. Maintenance dose depends on clearance (CL): MD = CL × target concentration × dosing interval / bioavailability.

Failure to give a loading dose for drugs like digoxin, amiodarone, vancomycin, or phenytoin results in delayed therapeutic effect — a common prescribing error. Conversely, omitting a loading dose for drugs with short half-lives (most antibiotics) is appropriate because steady state is reached quickly.

### 5.3 Dose adjustment for organ dysfunction

Renal and hepatic impairment require systematic dose adjustment:

- **Renal:** adjust for CrCl/eGFR using drug-specific tables (e.g., aminoglycoside nomograms, vancomycin AUC-guided dosing, DOAC dose reduction criteria).
- **Hepatic:** use Child–Pugh class or drug-specific guidance; be cautious with high-extraction drugs in cirrhosis.
- **Combined impairment:** reduce doses more aggressively; consider TDM.

### 5.4 Weight-, surface-area-, and age-based dosing

- **Weight-based (mg/kg):** standard for pediatrics, many antimicrobials, emergency drugs.
- **BSA-based (mg/m²):** chemotherapy dosing (with caps for extreme BSA).
- **Age-based:** some drugs have specific age cutoffs (e.g., metformin contraindicated <10 years, some antibiotics not for neonates).
- **Fixed dosing:** increasingly common for adults when PK variability is low and therapeutic index is wide.

### 5.5 Titration and monitoring-driven dosing

For drugs with delayed effects (antidepressants, antiepileptics, immunosuppressants), dosing is titrated to clinical response or biomarker targets rather than fixed doses. Examples:

- **Antidepressants:** titrate to response over 4–6 weeks; TDM for lithium, valproate, some tricyclics.
- **Immunosuppressants:** tacrolimus/cyclosporine dosed to trough levels; mycophenolate to AUC.
- **Chemotherapy:** dose-adjusted by toxicity (e.g., carboplatin by AUC using Calvert formula).
- **Anticoagulants:** warfarin titrated to INR; DOACs dosed by renal function and weight.

### 5.6 Therapeutic drug monitoring as a dosing tool

TDM is the quantitative implementation of dose individualization for narrow-therapeutic-index drugs. It is covered in depth in Chapters 6–8 but the principle here is that TDM converts population-typical dosing into patient-specific dosing by measuring the actual concentration and adjusting accordingly. The decision to use TDM depends on: narrow therapeutic index, availability of a validated assay, a defined target range, evidence that TDM improves outcomes, and feasibility of timely sampling.

### 5.7 Adherence and formulation effects on dosing

Dosing decisions assume the patient takes the drug as prescribed. Nonadherence — intentional (side effects, cost, beliefs) or unintentional (forgetting, complex regimens, cognitive impairment) — undermines both efficacy and safety. Strategies include simplifying regimens, long-acting formulations, combination pills, adherence support (pill boxes, reminders, blister packs), and, where appropriate, long-acting injectables (e.g., antipsychotics, HIV PrEP). Medication adherence monitoring (pill counts, refill data, electronic monitoring, urine drug screens) is part of the clinical pharmacology toolkit.

### 5.8 Drug interactions as a dosing modifier

Drug interactions can require dose adjustment, substitution, or avoidance. They are covered in depth in Chapter 9 but the dosing principle is that interacting drugs must be identified *before* prescribing, not after toxicity occurs. Computerized physician order entry (CPOE) with interaction alerts, pharmacist review, and medication reconciliation at care transitions are the system-level defenses.

### 5.9 Special dosing situations

- **Loading + maintenance for antibiotics:** severe infections may need loading doses for time-critical drugs (vancomycin, aminoglycosides) to achieve rapid target attainment.
- **Continuous vs. intermittent infusion:** β-lactams given by extended/continuous infusion optimize time-above-MIC for resistant organisms.
- **Therapeutic drug monitoring-guided antibiotic dosing:** vancomycin AUC-guided dosing, aminoglycoside peak/trough monitoring.
- **Chemotherapy dose capping:** BSA-based dosing with caps (e.g., carboplatin AUC 6 capped at 700 mg) to limit toxicity in extreme body sizes.
- **Pharmacogenomic dose adjustment:** see Chapter 10.

### 5.10 Rational prescribing checklist

A rational prescription specifies: (1) indication, (2) drug choice (efficacy, safety, cost, patient factors), (3) dose (individualized), (4) route, (5) frequency, (6) duration, (7) monitoring plan (labs, TDM, clinical response), (8) interaction check, (9) allergy check, and (10) patient education. Deviations from this checklist are common and often necessary, but they should be conscious choices, not oversights.

---

## 6. THERAPEUTIC DRUG MONITORING: WHICH DRUGS NEED IT AND HOW LEVELS ARE INTERPRETED

### 6.1 What TDM is and when it is indicated

Therapeutic drug monitoring is the measurement of drug concentrations in a biological fluid — almost always plasma or serum — at a defined time relative to dosing, to guide dose adjustment. TDM is indicated when all of the following hold:

1. **Narrow therapeutic index:** the toxic concentration is close to the effective concentration, so small PK differences matter.
2. **Concentration correlates with effect:** a measurable relationship exists between plasma concentration and clinical effect or toxicity.
3. **Large interindividual PK variability:** the same dose produces widely different concentrations across patients.
4. **No reliable clinical surrogate:** effect cannot be judged by symptoms, signs, or routine labs alone.
5. **Consequences of failure are serious:** toxicity or treatment failure causes significant harm.
6. **Assay availability and turnaround time** make monitoring feasible.

When these conditions hold, TDM converts a population-average dose into an individualized one. When they do not, TDM adds cost and complexity without benefit — a principle that limits TDM to a defined set of drugs despite the temptation to monitor everything.

### 6.2 The canonical TDM drugs

**Digoxin (cardiac glycoside).** Narrow therapeutic index; toxicity (nausea, arrhythmias, visual disturbances) correlates poorly with symptoms and can be fatal. Indications for monitoring: initiation, suspected toxicity, renal impairment (digoxin is renally cleared and has a long half-life ~36–48 h), interacting drugs (amiodarone, verapamil, clarithromycin raise levels), and chronic therapy verification. Trough levels are used; target ~0.5–0.9 ng/mL for heart failure (higher historical ranges are now discouraged because of toxicity without added benefit). Timing: draw ≥6–8 h after the last dose, at steady state (≥7 days without dose change).

**Lithium (bipolar disorder).** Narrow therapeutic index; toxicity causes tremor, ataxia, confusion, seizures, and renal failure. Monitoring is mandatory: lithium levels guide both efficacy and toxicity, and renal and thyroid function must be tracked because lithium causes hypothyroidism and nephrogenic diabetes insipidus. Trough levels are standard; acute target ~0.6–1.2 mEq/L, chronic maintenance ~0.6–0.8 mEq/L. Levels must be drawn 12 h after the last dose (trough), at steady state. Toxicity can occur even at "therapeutic" levels if the patient is dehydrated, has renal impairment, or is on interacting drugs (NSAIDs, thiazides, ACE inhibitors raise lithium; theophylline, caffeine lower it).

**Phenytoin (anticonvulsant).** Nonlinear (Michaelis–Menten) kinetics mean small dose changes produce large concentration changes. Therapeutic range ~10–20 mg/L total, but free (unbound) level is preferred because protein binding varies (hypoalbuminemia, uremia, critical illness). Toxicity (nystagmus, ataxia, drowsiness, cardiac arrhythmias at high levels) correlates with concentration. Monitoring is essential on initiation, after dose changes, in renal/hepatic impairment, and with interacting drugs (enzyme inducers like carbamazepine, rifampin lower levels; inhibitors like amiodarone, fluconazole raise them).

**Vancomycin (glycopeptide antibiotic).** Narrow therapeutic index with nephrotoxicity and ototoxicity risk, plus a narrow efficacy window against MRSA. Modern practice uses **AUC-guided dosing** (target AUC24/MIC 400–600 for MIC=1) rather than trough-only monitoring, because AUC correlates better with efficacy and toxicity. Bayesian software calculates AUC from one or two levels. Trough-only monitoring (target 10–20 mg/L, or 15–20 for serious infections) is still used where AUC is unavailable. Nephrotoxicity risk rises with trough >15–20 mg/L, prolonged therapy, and concomitant nephrotoxins.

**Aminoglycosides (gentamicin, tobramycin, amikacin).** Narrow therapeutic index; nephrotoxicity and ototoxicity are concentration- and duration-dependent. Once-daily dosing with peak/trough monitoring or Bayesian AUC monitoring is standard. Peak (30 min after infusion end) confirms efficacy; trough (just before next dose) must be low (<1 mg/L gentamicin/tobramycin, <4–5 mg/L amikacin) to avoid toxicity. Extended-interval dosing leverages concentration-dependent killing.

**Immunosuppressants (tacrolimus, cyclosporine, sirolimus).** Narrow therapeutic index with a narrow window between rejection (under-immunosuppression) and infection/malignancy (over-immunosuppression). Tacrolimus and cyclosporine require trough-level monitoring at every visit; levels are affected by CYP3A4 inhibitors/inducers (azole antifungals, macrolides, rifampin, St. John's wort), food (grapefruit), and timing relative to dose. Sirolimus has a long half-life and narrow window; levels must be drawn at consistent timing. Mycophenolate is monitored by AUC rather than trough.

**Anticonvulsants (carbamazepine, valproate, phenobarbital, lamotrigine).** Carbamazepine has active metabolites and autoinduction; valproate is highly protein-bound with nonlinear kinetics at high doses; phenobarbital has a very long half-life. All have narrow therapeutic ranges and significant toxicity at high levels.

**Other TDM drugs:** theophylline (narrow index, toxicity causes seizures), methotrexate (high-dose cancer therapy requires leucovorin rescue guided by levels), busulfan (conditioning for transplant, AUC-guided), clozapine (agranulocytosis risk, levels correlate with efficacy), digoxin (as above), and some antiarrhythmics.

### 6.3 Timing of levels — the most common error

TDM levels must be drawn at the correct time relative to dosing:

- **Trough (pre-dose, just before next dose):** standard for most drugs — digoxin (≥6 h post-dose), lithium (12 h post-dose), phenytoin, valproate, carbamazepine, tacrolimus, cyclosporine, vancomycin (historically), aminoglycosides (trough before next dose).
- **Peak:** aminoglycosides (30 min after infusion), some anticonvulsants where peak correlates better with efficacy.
- **Random/steady-state:** for drugs with long half-lives, any time at steady state may suffice if interpreted correctly.
- **AUC-guided:** vancomycin and some antibiotics use Bayesian AUC from 1–2 samples at defined times.

Drawing a level at the wrong time produces a misleading result — a "toxic" level drawn too early after a dose, or a "subtherapeutic" trough drawn before steady state is reached. Steady state is reached after ~4–5 half-lives; for drugs like digoxin (~40 h half-life), this means ≥7–10 days without a dose change.

### 6.4 Interpretation of levels

A level must be interpreted in clinical context, not in isolation:

- **Is the level consistent with the dose and timing?** A high level may indicate toxicity, drug interaction, nonadherence (if drawn at wrong time), or assay interference.
- **Are there clinical signs of toxicity or lack of efficacy?** A level within range but with toxicity symptoms suggests a pharmacodynamic issue, assay error, or metabolite accumulation (e.g., morphine-6-glucuronide in renal failure).
- **Is the patient at steady state?** A level drawn before steady state is reached will be misleadingly low.
- **Are interacting drugs present?** CYP inhibitors raise levels; inducers lower them; displacers increase free fraction.
- **Is protein binding altered?** Hypoalbuminemia, uremia, and acidosis increase free fraction — total levels may be misleading; free drug levels are preferred for highly bound drugs.
- **Is the assay method appropriate?** Immunoassays can cross-react with metabolites; chromatography (HPLC, LC-MS/MS) is more specific.

A level outside the reference range does not automatically require a dose change — clinical judgment integrates the level with the patient's condition, symptoms, and goals of therapy. Conversely, a level within range does not guarantee efficacy or safety; the therapeutic range is a population construct, not an individual guarantee.

### 6.5 Assay methods

- **Immunoassays (EMIT, FPIA, ELISA):** rapid, widely available, but can cross-react with metabolites (e.g., digoxin-like immunoreactive substances, phenytoin metabolites).
- **Chromatography (HPLC, GC, LC-MS/MS):** gold standard for specificity; LC-MS/MS can measure parent drug and metabolites simultaneously; required for some drugs (mycophenolic acid, busulfan).
- **Point-of-care testing:** limited availability; some immunoassays for vancomycin and immunosuppressants.

Assay variability between laboratories is a real issue — therapeutic ranges are method-specific. Clinicians should know which assay their laboratory uses and interpret levels accordingly.

### 6.6 TDM programs and quality

Effective TDM requires: (1) clear indications and protocols, (2) timely sample collection and transport, (3) rapid assay turnaround, (4) clear reporting with interpretive comments, (5) clinician education on interpretation, and (6) quality assurance. TDM programs are most cost-effective in hospitals and transplant centers where narrow-index drugs are used frequently; in primary care, the cost may outweigh the benefit for drugs with wide therapeutic indices.
