---
title: "DOMAIN 67 — CLINICAL PHARMACOLOGY AND THERAPEUTIC DRUG MONITORING"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_067/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XIV — Pharmacology and Therapeutics"
domain: 67 of 100
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_14_pharmacology.md`"
---
# DOMAIN 67 — CLINICAL PHARMACOLOGY AND THERAPEUTIC DRUG MONITORING

## Treatise on the Application of Pharmacological Principles to Individual Patients

**Department:** XIV — Pharmacology and Therapeutics
**Domain:** 67 of 100
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_14_pharmacology.md`

---

## TREATISE — PART 003: CHAPTERS 6–8 COMPLETION

### Deep TDM Mechanisms: Narrow-Therapeutic-Index Drugs, Antimicrobials, Immunosuppressants and Beyond

Part 001 established the principles of TDM — when a drug needs monitoring, what a level means, and how a level is interpreted. Part 002 surveyed drug interactions, pharmacogenomics, antibiotic PK/PD, and chemotherapy monitoring in breadth. This part completes Chapters 6–8 by treating the canonical narrow-therapeutic-index (NTI) drugs in mechanistic detail: the aminoglycosides and vancomycin (where the PK/PD target determines the monitoring strategy), the cardiac and anticonvulsant drugs (where assay interpretation and timing determine clinical meaning), the psychiatric and pulmonary drugs (where the relationship between level and effect is qualitative rather than quantitative), the immunosuppressants and oncology agents (where the monitoring window is set by toxicity rather than efficacy), and the emerging class of beta-lactam TDM in critical illness. Throughout, the organizing question is the same: *what does the measured concentration tell us that the dose alone cannot?*

---

## 6. TDM PRINCIPLES AND METHODS — OPERATIONAL DETAIL

### 6.1 The narrow therapeutic index as a quantitative concept

A drug has a narrow therapeutic index when the ratio between the minimum effective concentration and the minimum toxic concentration is small — typically less than a factor of two or three in plasma. The consequence is that population-average dosing cannot reliably keep most patients inside the window: normal pharmacokinetic variability (roughly 20–50% coefficient of variation in clearance for most drugs) is large relative to the window width. TDM converts an uncontrolled gamble into a controlled one by measuring where the patient actually sits.

The NTI list is longer than the drugs for which TDM is routine, and the distinction matters. Some drugs are NTI but are *not* routinely monitored because the dose-response relationship is monitored clinically instead (e.g., insulin — the "level" is blood glucose; warfarin — the "level" is INR, which is a pharmacodynamic assay rather than a concentration assay). Some drugs are monitored even though their index is moderate because toxicity is severe or delayed (e.g., methotrexate in high-dose regimens). Some drugs require monitoring only in specific contexts (vancomycin in uncomplicated infections versus continuous-infusion ICU vancomycin; digoxin only when renal function changes or symptoms appear). Rational TDM therefore begins by asking three questions of every candidate drug: (1) is there a defined exposure target linked to efficacy *and* a threshold linked to toxicity? (2) is there an assay that measures the relevant species (parent drug, active metabolite, free fraction) accurately and quickly enough to act on? (3) is the result actionable — does a measured concentration change a management decision that would otherwise be made blindly?

### 6.2 Assay methods and their clinical consequences

Three assay families serve clinical TDM, and the choice of assay determines what the number means.

**Immunoassays** (enzyme-multiplied immunoassay technique, EMIT; fluorescence polarization immunoassay, FPIA; chemiluminescent immunoassays) are the workhorse of hospital and reference laboratories. They are fast (minutes to an hour), moderately specific, and inexpensive per test. Their weakness is cross-reactivity: structurally related compounds — metabolites, co-administered drugs, endogenous substances — can produce falsely elevated results. The classic example is the theophylline assay cross-reacting with caffeine in neonates, and digoxin assays cross-reacting with spironolactone metabolites, producing spuriously "toxic" digoxin levels in heart failure patients on both drugs. Modern digoxin immunoassays have been reformulated to reduce this artifact, but clinicians must still know which assay generated a result when it looks inconsistent with the clinical picture.

**High-performance liquid chromatography** (HPLC) and **liquid chromatography–tandem mass spectrometry** (LC-MS/MS) are the reference methods: highly specific, able to resolve parent drug from metabolite and isobaric interferents, and capable of measuring free (unbound) drug directly. LC-MS/MS is the standard for phenytoin free levels, immunosuppressant levels in many centers, and confirmatory testing of unexpected immunoassay results. Its limitations are cost, throughput, and turnaround time — typically hours to days — which makes it impractical as the sole method for drugs dosed on the same-day result (e.g., aminoglycoside peak/trough dosing). The practical pattern is immunoassay for routine monitoring with LC-MS/MS for confirmation or for drugs where immunoassay cannot measure the relevant species.

**Pharmacodynamic assays** measure effect rather than concentration. INR for warfarin is the canonical example: it integrates drug concentration, vitamin K status, liver function, and interacting drugs into a single functional readout. Anti-factor Xa assays measure heparin and low-molecular-weight heparin activity; aPTT does the same more crudely. Platelet function assays attempt the same for antiplatelets. These assays matter because for some NTI drugs the pharmacodynamic measure is *more* clinically meaningful than the concentration — an INR of 4.0 is dangerous regardless of what the warfarin plasma concentration is.

### 6.3 Free versus total drug levels

Most TDM assays report **total** drug concentration — bound plus unbound. For highly protein-bound drugs (>80% bound: phenytoin ~90%, valproate ~90%, most immunosuppressants), the free fraction is what crosses membranes to reach receptors, and conditions that displace drug from albumin or reduce albumin itself raise the free fraction without changing the total level. Hypoalbuminemia (critical illness, nephrotic syndrome, malnutrition), uremia (which displaces acidic drugs from albumin), and displacement by other highly bound drugs all increase free drug at a given total concentration. For phenytoin this is a well-documented clinical trap: a "therapeutic" total level of 15 µg/mL in a hypoalbuminemic ICU patient may correspond to a toxic free level. The correction is either to measure the free level directly (ultrafiltration or equilibrium dialysis followed by assay) or to apply a validated correction formula — with the caveat that formulas are approximations and free-level measurement is preferred when the assay is available.

### 6.4 Timing of sampling

The timing rules for TDM are PK logic made practical. For drugs given intermittently, a **trough** (pre-dose, immediately before the next administration) reflects the lowest concentration — the relevant measure for time-dependent killers (β-lactams, where efficacy tracks time above MIC) and the best single sample for most NTI drugs. A **peak** (drawn after distribution is complete but before significant elimination — for aminoglycosides typically 30–60 minutes after the end of a 30-minute infusion; for vancomycin, 1–2 hours post-infusion) reflects Cmax and matters for concentration-dependent killers. A **random** level, drawn at a known time post-dose, is the input for Bayesian forecasting and for drugs with long half-lives where trough/peak distinctions blur.

Errors in timing are among the most common causes of misleading TDM results. A "trough" drawn two hours late is not a trough; a gentamicin peak drawn at 15 minutes reflects the distribution phase and underestimates true Cmax; a lithium level drawn before the morning dose is systematically higher than a level drawn 12 hours post-dose. TDM programs therefore standardize draw times, print instructions on the order, and educate nursing staff — the cheapest quality improvement in TDM is a labeled collection time.

### 6.5 Interpretation: from level to action

A TDM level is an input to a Bayesian update, not a verdict. The clinician holds a prior — the patient's expected clearance given weight, renal function, age, interacting drugs, and any previous levels — and the measured level revises it. Two patients with identical vancomycin troughs may need opposite actions if one has rising creatinine and the other does not; two patients with identical digoxin levels may differ in potassium status, which potentiates digoxin toxicity at any level. Interpretation therefore always asks: does the level explain the clinical picture? Is the patient adherent? Are interacting drugs present? Is renal function as assumed? Has the level been drawn at the right time on the right assay? Only after these checks does the level translate into a dose change.

---

## 7. CARDIAC, ANTICONVULSANT AND PSYCHIATRIC DRUGS

### 7.1 Digoxin

Digoxin occupies a peculiar position in the NTI pantheon: it is one of the oldest monitored drugs, its evidence base is thin (no modern RCT establishes a target level), and its therapeutic use has narrowed dramatically. Digoxin is a cardiac glycoside that inhibits Na⁺/K⁺-ATPase, raising intracellular sodium, which in turn raises intracellular calcium via the Na⁺/Ca²⁺ exchanger — increasing contractility (positive inotropy) and slowing AV nodal conduction (useful in atrial fibrillation with rapid ventricular response). Its narrow index reflects the narrow margin between the inotropic/chronotropic benefit and toxicity: the same Na⁺/K⁺-ATPase inhibition that helps the failing heart produces arrhythmias when excessive.

**Target range.** Contemporary practice targets trough concentrations of **0.5–0.9 ng/mL** (some laboratories report ng/mL as equivalent to the older "ng/mL × 1.28 = nmol/L" conversion). This range is deliberately lower than the historical 0.8–2.0 ng/mL because post-hoc analyses of the DIG trial and subsequent observational data suggested that levels above ~1.0 ng/mL associate with increased mortality without added benefit — particularly in heart failure, where the inotropic benefit of digoxin is modest and toxicity risk is real. In atrial fibrillation, where digoxin's benefit is rate control, the same lower range is preferred. Levels above ~2.0 ng/mL are associated with toxicity symptoms in most patients; the toxic threshold varies with potassium status and renal function.

**Toxicity manifestations** span every organ system digoxin touches: cardiac (almost every arrhythmia has been described — premature ventricular contractions, atrial tachycardia with block, bidirectional ventricular tachycardia is pathognomonic), gastrointestinal (anorexia, nausea, vomiting — often the earliest sign), and neurological/visual (yellow-green halos — xanthopsia — confusion, delirium). Toxicity is potentiated by **hypokalemia and hypomagnesemia**, which sensitize the Na⁺/K⁺-ATPase to digoxin's effect; by renal impairment, which reduces digoxin clearance (digoxin is ~60–70% renally eliminated unchanged); and by interacting drugs that raise digoxin levels or its effect (amiodarone, verapamil, diltiazem, quinidine, clarithromycin, itraconazole). A patient on digoxin with a "therapeutic" level of 1.2 ng/mL and a potassium of 2.8 may be profoundly toxic — the level alone never tells the whole story.

**Sampling.** Digoxin has a long distribution phase; levels drawn within 6–8 hours of a dose reflect distribution rather than steady state and overestimate the true trough. Levels should be drawn at least 6–8 hours post-dose, ideally as a true trough before the next dose. Digoxin levels rise during acute illness because tissue binding changes and renal perfusion falls — a level measured during decompensated heart failure may not reflect the level once the patient stabilizes.

**Assay caveats.** Digoxin immunoassays historically cross-reacted with spironolactone and its metabolites, producing falsely elevated levels; modern assays have reduced but not eliminated this problem. When a digoxin level looks unexpectedly high in a patient on spironolactone, confirm by LC-MS/MS or by clinical correlation. Fab fragments (digoxin-specific antibody) used to treat severe toxicity invalidate subsequent digoxin assays entirely — levels become uninterpretable and should not be followed.

**Clinical decision-making.** Digoxin is a second-line agent for heart failure (after guideline-directed medical therapy: ACEi/ARB/ARNI, beta-blocker, MRA, SGLT2i) and a rate-control adjunct in atrial fibrillation (after beta-blockers or non-dihydropyridine calcium channel blockers). Its role has narrowed because evidence shows no mortality benefit and a narrow safety margin. When prescribed, the starting dose is low (typically 62.5–125 µg daily in renal impairment), levels are checked after 5–7 days (time to steady state given the ~36-hour half-life), and any change in renal function, potassium status, or interacting drug triggers re-checking. Toxicity management follows the severity gradient: mild toxicity → stop drug, correct potassium/magnesium; moderate → consider Fab fragments; severe (life-threatening arrhythmia, hemodynamic compromise) → Fab fragments are the definitive antidote, and digoxin assays become meaningless afterward.

### 7.2 Warfarin and INR monitoring

Warfarin is the archetype of a drug monitored by pharmacodynamic rather than pharmacokinetic assay. It is a vitamin K epoxide reductase (VKORC1) inhibitor that prevents γ-carboxylation of vitamin K–dependent clotting factors II, VII, IX, and X — producing anticoagulation by depleting functional clotting factor synthesis. Its narrow index is legendary: the therapeutic INR range for most indications is **2.0–3.0** (mechanical heart valves, recurrent embolism despite therapy, and some antiphospholipid syndrome may target 2.5–3.5; mechanical mitral valves and certain high-risk configurations often target the higher range), while INR >4.0 carries major bleeding risk and INR <2.0 carries thrombotic risk.

**Why INR rather than drug level.** Warfarin plasma concentration varies enormously with dose, yet INR integrates concentration with vitamin K intake, liver function, and interacting drugs. Two patients on identical warfarin doses may have INR 1.5 and 4.0 because one eats a diet rich in vitamin K and the other does not. The INR is therefore the correct monitoring variable — it is the therapeutic target itself, not a surrogate for it.

**Monitoring schedule and targets.** After warfarin initiation, INR is checked frequently (every 1–3 days) until stable, then typically every 4–12 weeks once stable. The therapeutic range is indication-specific and patient-specific: mechanical aortic valve with no other risk factors may target 2.0–3.0; mechanical mitral valve or older-generation mechanical valve typically targets 2.5–3.5; atrial fibrillation targets 2.0–3.0; venous thromboembolism targets 2.0–3.0; antiphospholipid syndrome may target higher depending on the antibody profile and history. The range is individualized — a frail 85-year-old with mechanical valve and prior bleeding may target the low end of the valve range; a young patient with recurrent embolism on adequate INR may need higher intensity or a switch to a DOAC where permissible.

**Factors that destabilize INR.** Diet (variable vitamin K intake — leafy greens, certain oils), interacting drugs (the interaction list for warfarin is the longest of any drug: antibiotics, amiodarone, azoles, anticonvulsants, St John's wort, and dozens more — see Part 004), illness (fever, diarrhea, malnutrition reduce vitamin K and potentiate warfarin), alcohol, and non-adherence all shift INR unpredictably. The clinical skill of warfarin management is anticipating these shifts: antibiotic courses predictably raise INR; starting a new interacting drug requires planned INR rechecks.

**Home INR self-testing.** Patients on long-term warfarin may use FDA-cleared home INR monitors with fingerstick testing, submitting results to an anticoagulation clinic for dose adjustment. Self-testing improves time-in-therapeutic-range (TTR) for motivated patients and reduces clinic visits, but requires demonstrated competence and ongoing quality monitoring. Direct-acting oral anticoagulants (DOACs) have largely displaced warfarin for non-valvular indications precisely because they require no routine monitoring — but warfarin remains necessary for mechanical valves and certain other situations where DOACs are contraindicated.

**Reversal.** Warfarin reversal is a graded response: mild supratherapeutic INR without bleeding → hold dose, repeat INR; significant elevation without bleeding → oral vitamin K; life-threatening bleeding → intravenous vitamin K plus four-factor prothrombin complex concentrate (4F-PCC) or fresh frozen plasma; urgent surgery → same reversal strategy. Reversal agents carry their own risks (thrombosis with PCC, anaphylaxis with vitamin K) and require the same clinical judgment as initiation.

### 7.3 Antiarrhythmic drugs

Antiarrhythmics occupy a monitoring gray zone: most are NTI drugs with severe proarrhythmic toxicity, but few have established TDM target ranges, and the drugs are used less frequently since catheter ablation and catheter-based therapy expanded. Where monitoring applies, it follows the same principles as other NTI drugs.

**Amiodarone** is the most-used antiarrhythmic and among the most toxic. It is a class III agent with class I, II, and IV activity, a very long half-life (weeks to months due to extensive tissue distribution), and a well-known toxicity profile: pulmonary fibrosis (the feared complication, occurring in ~1–5% of long-term users), hepatotoxicity, thyroid dysfunction (both hypo- and hyperthyroidism — amiodarone is ~37% iodine by weight), corneal microdeposits, photosensitivity, and bradycardia. Monitoring is primarily clinical and organ-based rather than level-based: baseline and periodic pulmonary function tests, liver function tests, and thyroid function tests (TSH, free T4, possibly reverse T3), plus ECG for QT prolongation and bradycardia. Amiodarone levels are rarely measured and poorly correlated with effect. Its interactions are extensive (CYP3A4 and P-gp inhibition raise digoxin, warfarin, statin levels; QT-prolonging drugs add arrhythmia risk).

**Other antiarrhythmics** — flecainide, propafenone, sotalol, dofetilide — are class I (sodium channel) or class III (potassium channel) agents with proarrhythmic risk that limits use to patients without structural heart disease. Flecainide levels are occasionally measured (therapeutic ~0.2–1.0 µg/mL) in toxicity or when levels are suspected subtherapeutic, but clinical monitoring (ECG for QRS widening, symptom review) dominates. Sotalol and dofetilide are dosed by QT interval and renal function rather than levels. The general principle: for antiarrhythmics, the ECG and clinical status are the monitoring tools; drug levels play a confirmatory role.

### 7.4 Phenytoin

Phenytoin is the classic nonlinear-kinetics drug — the example that teaches why TDM exists. It is an antiepileptic (class Ib sodium channel blocker) used for focal and generalized tonic-clonic seizures, and historically for arrhythmias. Its therapeutic range is **10–20 µg/mL** (total level), with toxicity emerging above ~20–30 µg/mL.

**Nonlinear kinetics (Michaelis-Menten).** Phenytoin is metabolized by hepatic CYP2C9 and CYP2C19 at capacity-limited (saturable) rates. At low concentrations, metabolism is first-order (constant fraction eliminated per unit time); at therapeutic concentrations, the enzymes approach saturation, and small dose increases produce disproportionately large concentration increases. The practical consequence is that a dose increase of 100 mg/day may raise the level by 3 µg/mL in one patient and 12 µg/mL in another — and the same dose increase in the same patient produces larger level changes as the concentration approaches saturation. Maintenance doses therefore require careful titration with levels checked after each change (steady state takes days because of the long half-life at low concentrations — ~24 hours — but changes nonlinearly at high concentrations). Loading doses are used when rapid control is needed, but even loading is complicated by saturable distribution into tissues.

**Free versus total level.** Phenytoin is ~90% albumin-bound. In hypoalbuminemia (critical illness, burns, nephrotic syndrome, malnutrition, elderly), the free fraction rises, and a "therapeutic" total level may correspond to a toxic free level. Uremia also displaces phenytoin from albumin. For patients with albumin <3.5 g/dL or significant illness, **free phenytoin level** is preferred — therapeutic free range ~1–2 µg/mL (or ~2–4 mg/L depending on units). Free-level assays require ultrafiltration or equilibrium dialysis; if unavailable, correction formulas (e.g., the Sheiner-Tozer equation) estimate the free level from total level, albumin, and renal function, but these are approximations.

**Interactions and autoinduction.** Phenytoin is both a victim and perpetrator of interactions: it induces CYP3A4, CYP2C9, CYP2C19, and UGT, lowering levels of warfarin, oral contraceptives, many antiretrovirals, and other drugs; it is itself induced by enzyme-inducing antiepileptics (carbamazepine, phenobarbital, primidone), rifampin, and St John's wort. Its own level falls when combined with these inducers and rises with inhibitors (fluconazole, amiodarone, isoniazid). The nonlinear kinetics make these interactions particularly dangerous: an inducer that increases metabolism by 20% may have minimal effect at low concentrations but profound effect near saturation.

**Toxicity.** Acute phenytoin toxicity produces nystagmus (early sign), ataxia, diplopia, sedation, and at higher levels coma and respiratory depression. Chronic toxicity produces cerebellar atrophy, peripheral neuropathy, gingival hyperplasia, hirsutism, osteomalacia (vitamin D metabolism induction), and megaloblastic anemia (folate depletion). Phenytoin hypersensitivity syndrome (DRESS-like reaction with fever, rash, lymphadenopathy, organ involvement) is rare but serious and mandates permanent discontinuation. Fosphenytoin, a water-soluble prodrug, is preferred for parenteral use because phenytoin's propylene glycol vehicle can cause hypotension and cardiac arrhythmias at high infusion rates.

### 7.5 Carbamazepine

Carbamazepine is a tricyclic anticonvulsant (sodium channel blocker with additional mechanisms) used for focal seizures, trigeminal neuralgia, and bipolar disorder. Its therapeutic range is **4–12 µg/mL**, but this range is complicated by autoinduction and an active metabolite.

**Autoinduction.** Carbamazepine induces its own metabolism (CYP3A4) over the first weeks of therapy, so levels decline over 2–6 weeks even at constant dose. A level drawn early in therapy may be therapeutic; the same dose weeks later may be subtherapeutic. This autoinduction also affects co-administered drugs. The practical implication is that carbamazepine levels should not be checked until autoinduction is complete (~3–4 weeks after initiation or dose change), and dose adjustments during this period are unpredictable.

**Active metabolite.** Carbamazepine-10,11-epoxide is an active metabolite that accumulates in renal impairment and with certain interacting drugs (valproate inhibits epoxide hydrolase, raising epoxide levels). Epoxide toxicity (diplopia, ataxia, sedation) can occur at "therapeutic" parent drug levels when epoxide is elevated. Some laboratories measure epoxide alongside parent drug; clinicians should suspect epoxide toxicity when symptoms and levels are discordant.

**Interactions.** Carbamazepine is a potent CYP3A4 inducer, lowering levels of warfarin, oral contraceptives, many antiretrovirals, immunosuppressants, and other drugs — interactions that must be managed proactively. It is itself affected by inhibitors (erythromycin, clarithromycin, fluconazole, verapamil) that raise its level and by inducers that lower it.

**Toxicity.** Carbamazepine toxicity produces dizziness, diplopia, ataxia, nausea, and at higher levels coma and respiratory depression. Serious idiosyncratic reactions include Stevens-Johnson syndrome/toxic epidermal necrolysis (especially with HLA-B*1502 in Asian populations — screening is standard before initiation in high-risk ancestry), aplastic anemia, and hyponatremia (SIADH-like effect, particularly in elderly). Hyponatremia is common enough (up to ~40% of patients on carbamazepine) that sodium monitoring is part of routine care.

### 7.6 Valproate

Valproate (valproic acid) is a broad-spectrum antiepileptic (multiple mechanisms: sodium channel blockade, GABA enhancement, HDAC inhibition) used for generalized and focal seizures, bipolar disorder, and migraine prophylaxis. Its therapeutic range is **50–100 µg/mL**, but this range is complicated by protein binding and serious toxicity.

**Protein binding.** Valproate is ~90% albumin-bound, like phenytoin. Hypoalbuminemia and uremia increase the free fraction, making total levels misleading. Free valproate levels are preferred in hypoalbuminemic patients; free therapeutic range is lower than total.

**Toxicity.** Valproate's serious toxicities are dose-related and idiosyncratic: hepatotoxicity (ranging from asymptomatic transaminase elevation to fatal hepatic failure — risk highest in children under 2, polytherapy, mitochondrial disorders, and certain genetic variants), pancreatitis, thrombocytopenia (dose-related, usually mild but can be severe), hyperammonemia (can occur with normal liver tests — measure ammonia when encephalopathy suspected), and neural tube defects in pregnancy (major teratogen — contraindicated or used only with extreme caution in women of childbearing potential unless alternatives fail, with folate supplementation and high-dose folate). Weight gain, hair loss, and tremor are common dose-related effects.

**Interactions.** Valproate inhibits CYP2C9, UGT, and epoxide hydrolase, raising levels of warfarin, lamotrigine (notably — valproate doubles lamotrigine half-life, requiring dose reduction and slow titration to avoid Stevens-Johnson), and other drugs. It is itself affected by enzyme inducers (carbamazepine, phenytoin, rifampin) that lower its level. Valproate + carbamazepine is a particularly risky combination (both can raise epoxide levels and both have idiosyncratic reactions).

### 7.7 Phenobarbital

Phenobarbital is a barbiturate antiepileptic (GABA_A agonist) with a very long half-life (~100 hours in adults, longer in neonates), making it useful for neonatal seizures but burdensome for chronic therapy. Its therapeutic range is **15–40 µg/mL**, though some references use 15–30 µg/mL as the target. Sedation is the dose-limiting toxicity; cognitive effects (memory, attention) occur even at therapeutic levels. Phenobarbital is a potent CYP inducer, lowering levels of warfarin, oral contraceptives, many antiretrovirals, and other drugs — its interaction profile is among the most problematic of any drug. Levels are checked when toxicity is suspected, when interacting drugs are added or removed, and periodically in chronic therapy. Phenobarbital's long half-life means dose changes take weeks to reach steady state, and loading doses are used when rapid control is needed.

### 7.8 Other anticonvulsants and the monitoring spectrum

**Lamotrigine** has a wide therapeutic range and is generally not monitored routinely, but levels may be checked when toxicity is suspected, when interacting drugs change (valproate doubles half-life; enzyme inducers halve it), or in pregnancy (levels fall significantly due to increased clearance — dose increases of 30–50% may be needed). **Levetiracetam** is renally cleared with a wide therapeutic margin; levels are rarely checked except in renal impairment or suspected non-adherence. **Topiramate, zonisamide, lacosamide** are occasionally monitored in specific situations (pregnancy, toxicity, drug interactions) but routine TDM is not standard. The pattern across newer anticonvulsants is that most have wider therapeutic windows than the classic NTI agents, and monitoring is reserved for specific clinical scenarios rather than routine use.

### 7.9 Lithium

Lithium is the prototypical psychiatric NTI drug — narrow index, narrow evidence base for optimal level, and toxicity that can be fatal. It is used for bipolar disorder (acute mania and maintenance), augmentation in treatment-resistant depression, and occasionally for other conditions. Its therapeutic range is **0.6–1.0 mEq/L** for maintenance therapy (some use 0.6–0.8 for elderly or those with side effects; acute mania may target 0.8–1.2), with toxicity emerging above ~1.5 mEq/L and severe toxicity above ~2.0 mEq/L.

**Mechanism and monitoring rationale.** Lithium is a small cation that distributes in total body water, is cleared almost entirely by the kidneys (glomerular filtration with ~80% tubular reabsorption in the proximal tubule), and has no protein binding. Its effect correlates reasonably with serum concentration, though the correlation is imperfect — some patients respond at 0.6, others need 1.0. Levels are checked 5–7 days after initiation or dose change (steady state given ~24-hour half-life), then every 3–6 months when stable, and more frequently during illness, dehydration, interacting drug changes, or dose adjustments.

**Toxicity.** Mild toxicity produces tremor, nausea, diarrhea, and mild confusion. Moderate toxicity adds ataxia, dysarthria, and worsening confusion. Severe toxicity produces seizures, coma, and cardiovascular collapse. Toxicity is potentiated by **dehydration** (reduced renal clearance concentrates lithium), **NSAIDs** (reduce lithium clearance by up to 30%), **ACE inhibitors and ARBs** (reduce clearance), **thiazide diuretics** (increase lithium reabsorption), **metronidazole**, **some antibiotics**, and **low sodium intake** (sodium depletion increases lithium reabsorption). Lithium interacts with virtually every drug class — the interaction list is extensive and requires active management.

**Clinical management.** Lithium initiation requires baseline renal function, thyroid function, calcium, and ECG (for sinus node dysfunction risk in susceptible patients). Maintenance requires periodic monitoring of lithium level, renal function (creatinine, eGFR), thyroid function (lithium causes hypothyroidism in ~20%), and calcium (lithium causes hyperparathyroidism). Toxicity management depends on severity and level: mild toxicity → stop drug, hydrate, correct sodium/potassium; moderate-severe → hospitalization, aggressive hydration, consider hemodialysis (lithium is dialyzable); severe → hemodialysis is definitive. Lithium toxicity is a medical emergency when levels exceed ~2.5 mEq/L or when seizures/coma occur.

**Special populations.** Elderly patients have reduced renal clearance and higher toxicity risk — lower target levels (0.4–0.8) and closer monitoring are standard. Pregnancy requires careful risk-benefit: lithium is teratogenic (Ebstein anomaly risk ~0.1–0.2%, higher than general population but lower than historically feared) — decisions are individualized with fetal echocardiography and level monitoring; breastfeeding requires infant level monitoring. Lithium toxicity in overdose (acute ingestion) differs from chronic accumulation — acute overdose may be managed supportively with hydration since tissue distribution is slow; chronic accumulation (therapeutic misadventure) is more dangerous because lithium is already distributed in tissues.

### 7.10 Clozapine

Clozapine is an atypical antipsychotic used for treatment-resistant schizophrenia — effective where other antipsychotics fail, but with a unique monitoring burden. Its therapeutic range is debated (some use trough 350–600 ng/mL for efficacy, but evidence is mixed); clozapine levels are primarily used to confirm adherence, guide dosing when response is inadequate, and manage toxicity rather than as a routine target.

**Mandatory monitoring — agranulocytosis.** Clozapine causes agranulocytosis (severe neutropenia) in ~0.8% of patients, typically in the first 3 months but possible throughout therapy. Mandatory ANC (absolute neutrophil count) monitoring is required: weekly for the first 6 months, then every 2 weeks for months 6–12, then monthly if stable. ANC thresholds determine whether clozapine can continue, must be interrupted, or must be permanently discontinued. This monitoring is non-negotiable — it is the price of admission for a drug that works when nothing else does.

**Other monitoring.** Clozapine causes myocarditis (typically in the first month — monitor for fever, chest pain, tachycardia, elevated troponin/CRP), seizures (dose-related — EEG if suspected), ileus (can be fatal — monitor for constipation, abdominal distension), metabolic effects (weight gain, diabetes, dyslipidemia — monitor glucose and lipids), and sialorrhea. Smoking induces clozapine metabolism (CYP1A2), so smokers need higher doses; smoking cessation abruptly raises levels and can cause toxicity. Levels are checked when response is inadequate (to distinguish non-adherence from true resistance), when toxicity is suspected, when interacting drugs change, and periodically to guide dosing.

### 7.11 Theophylline

Theophylline is a methylxanthine bronchodilator (phosphodiesterase inhibition + adenosine receptor antagonism) used for COPD and asthma, though its use has declined with inhaled corticosteroids and LABAs. Its therapeutic range is **10–20 µg/mL**, with toxicity emerging above ~20 µg/mL.

**Narrow index and interaction sensitivity.** Theophylline has a narrow therapeutic window and is exquisitely sensitive to CYP1A2 modulation: smoking induces CYP1A2 (smokers need higher doses), cimetidine and fluoroquinolones (ciprofloxacin, enoxacin) inhibit it (levels rise), and many drugs interact. Theophylline toxicity produces nausea, tremor, tachycardia, and at higher levels seizures and ventricular arrhythmias — both dose-related and potentially fatal.

**Monitoring.** Theophylline levels are checked after initiation, after dose changes, when interacting drugs are added or removed, when smoking status changes, and when toxicity is suspected. The drug's narrow index and interaction sensitivity make it a model TDM drug — every interacting drug change requires level rechecking. Extended-release formulations smooth peaks and reduce toxicity; once-daily dosing is common.

---

## 8. ANTIMICROBIALS, IMMUNOSUPPRESSANTS AND SPECIALIZED MONITORING

### 8.1 Vancomycin — AUC-guided dosing as the modern standard

Vancomycin is a glycopeptide antibiotic used for serious Gram-positive infections — MRSA, enterococcal infections, and others. Its monitoring has evolved from trough-only to AUC-guided dosing, and understanding this evolution is essential to modern TDM.

**PK/PD target.** Vancomycin's efficacy correlates with the **AUC/MIC ratio** — the area under the concentration-time curve divided by the MIC of the organism. The target AUC24/MIC is **400–600** (assuming MIC = 1 mg/L by broth microdilution, this translates to AUC24 of 400–600 mg·h/L). This target is associated with improved clinical response and reduced resistance emergence in serious MRSA infections. The AUC/MIC ratio is the pharmacodynamic driver — not the trough, not the peak.

**Why trough-only fell out of favor.** The traditional approach targeted a trough of 15–20 mg/L (for serious infections), based on the assumption that trough correlated with AUC/MIC. It does not — trough correlates imperfectly with AUC because it depends on the dosing interval, infusion duration, and individual PK. Two patients with identical troughs of 15 mg/L may have AUCs of 300 and 600 mg·h/L. The trough-only approach was a pragmatic surrogate that worked reasonably for typical patients on q12h dosing but fails in patients with unusual PK (obesity, renal impairment, ARC, CRRT). AUC-guided dosing directly measures the pharmacodynamic target.

**AUC-guided methods.** Two approaches exist:

1. **Two-level first-order pharmacokinetic method ("two-level method"):** Obtain two concentrations — typically a peak (after distribution) and a trough — and use first-order PK equations to calculate the patient's individual half-life, clearance, and AUC. This requires accurate timing and assumes one-compartment kinetics, which is an approximation for vancomycin (it distributes into tissues with a distribution phase). The method is feasible with basic laboratory equipment and calculation but is error-prone if levels are mistimed.

2. **Bayesian forecasting (preferred):** Use population PK models (e.g., from published vancomycin popPK models) combined with one or two measured levels to estimate the individual's PK parameters and predict AUC. Bayesian software (DoseMeRx, InsightRX, PrecisePK, TDMx, and others) can estimate AUC from a single level drawn at any time post-dose — including a trough or random level — because the population prior constrains the estimate. This is the current standard: it requires fewer levels, tolerates imperfect timing better, and individualizes dosing more accurately than the two-level method. Most hospitals now use Bayesian software for vancomycin TDM.

**Practical dosing.** Vancomycin is typically dosed q8–q12h (or q24h in some protocols) with doses of 15–20 mg/kg based on actual body weight (capped in obesity; some use adjusted body weight for BMI >30). A **loading dose of 25–30 mg/kg** is recommended for serious infections to achieve therapeutic concentrations rapidly — particularly important because vancomycin's efficacy is time-dependent and delays in achieving target exposure worsen outcomes. Loading dose is especially critical in critically ill patients, patients with sepsis, and patients with ARC who clear vancomycin rapidly.

**Toxicity and monitoring.** Vancomycin nephrotoxicity is dose- and duration-related: risk rises with trough >15–20 mg/L (historical threshold), cumulative exposure, concurrent nephrotoxins (aminoglycosides, contrast, NSAIDs), and pre-existing renal impairment. AKI occurs in ~10–30% of patients on prolonged vancomycin, and the risk is higher with AUC >600 mg·h/L. Nephrotoxicity is usually reversible but can be permanent; monitoring renal function (creatinine, urine output) alongside vancomycin levels is essential. Vancomycin also causes "red man syndrome" (infusion-related histamine release — mitigate with slower infusion or antihistamines) and, rarely, DRESS and ototoxicity.

**Special situations.**

- **Obesity:** Vancomycin distributes into adipose tissue; total body weight dosing may overdose. Many protocols use adjusted body weight (IBW + 0.4 × (ABW − IBW)) for BMI >30, though evidence is mixed and some centers use actual body weight with careful TDM.
- **Augmented renal clearance (ARC):** Young, critically ill patients (trauma, burns, sepsis) can have creatinine clearance 1.5–2× normal, clearing vancomycin rapidly and achieving subtherapeutic levels despite standard doses. ARC patients need higher doses (often 20–25 mg/kg q8h or continuous infusion) and more frequent level monitoring. ARC is under-recognized and a common cause of vancomycin treatment failure in young ICU patients.
- **Continuous infusion:** Vancomycin can be given as a continuous infusion (e.g., 30–40 mg/kg/day) to maintain stable concentrations and reduce peaks — continuous infusion achieves the same AUC with lower peak concentrations, potentially reducing nephrotoxicity while maintaining efficacy. TDM for continuous infusion uses a steady-state level (drawn after 24–48 hours) targeting 20–25 mg/L (corresponding to AUC24 of 480–600). Continuous infusion is increasingly popular in ICUs and may simplify TDM.
- **CRRT:** Vancomycin is cleared by continuous renal replacement therapy (CRRT) — dose depends on effluent rate and modality. TDM is essential; levels may be checked daily or more frequently during CRRT initiation or changes. Vancomycin is not significantly dialyzable by intermittent hemodialysis (high protein binding and large Vd), so post-dialysis supplementation is not routinely needed, though levels should be checked after dialysis sessions.
- **Loading dose in all serious infections:** The 25–30 mg/kg loading dose is now standard of care for serious infections — it achieves therapeutic concentrations hours earlier than waiting for accumulation, and delays in therapeutic exposure are associated with worse outcomes in sepsis.

### 8.2 Aminoglycosides — extended-interval dosing and TDM

The aminoglycosides — gentamicin, tobramycin, and amikacin — are concentration-dependent killers whose efficacy is driven by **Cmax/MIC** and whose toxicity (nephrotoxicity, ototoxicity) is driven by trough concentrations. This PK/PD relationship produces a distinctive dosing strategy: **extended-interval (once-daily) dosing**.

**Concentration-dependent killing.** Aminoglycosides kill bacteria more effectively when peak concentrations are high relative to MIC — the higher the Cmax/MIC ratio, the more bacterial killing per dose. They also exhibit a **post-antibiotic effect**: bacterial killing continues for hours after the concentration falls below MIC. These properties favor infrequent, high-dose administration rather than frequent low-dose administration.

**Extended-interval dosing.** Instead of traditional dosing (e.g., gentamicin 1–1.7 mg/kg q8h), extended-interval dosing gives a higher dose once daily (e.g., gentamicin 5–7 mg/kg q24h, tobramycin 5–7 mg/kg q24h, amikacin 15–20 mg/kg q24h). This produces a high peak (maximizing Cmax/MIC and efficacy), a long period below MIC (allowing renal recovery and reducing toxicity), and once-daily dosing that is simpler and may improve adherence. Extended-interval dosing is standard for many indications in patients with normal renal function, though conventional dosing is still used for certain infections (endocarditis, some neonatal infections) and in patients with renal impairment.

**TDM targets.** For extended-interval dosing, the key TDM target is the **trough** — a level drawn before the next dose (typically 8–24 hours post-dose depending on the drug and protocol). The target trough is **<1 mg/L** for gentamicin and tobramycin, and **<5–10 mg/L** for amikacin (some protocols target <5 mg/L). A trough above target indicates accumulation and toxicity risk; a trough below target with appropriate peak suggests the dose may be too low or clearance too high. Peak levels are less commonly checked in extended-interval dosing because the high peak is expected and the trough is the safety-critical measurement; peaks may be checked in specific situations (suspected accumulation, unusual PK, or when efficacy is questioned).

**Conventional dosing.** For patients who cannot receive extended-interval dosing (severe renal impairment, endocarditis requiring synergistic low-level dosing, neonates, certain infections), conventional dosing gives smaller doses more frequently (e.g., gentamicin 1–1.7 mg/kg q8h). TDM then requires both peak and trough: peak drawn 30–60 minutes after end of infusion (target varies by protocol — typically 5–10 mg/L for gentamicin/tobramycin, 15–30 mg/L for amikacin) and trough before next dose (target <2 mg/L for gentamicin/tobramycin, <5–10 mg/L for amikacin). Conventional dosing is more complex and requires more frequent monitoring.

**Toxicity.** Aminoglycoside nephrotoxicity is dose- and duration-related, caused by accumulation in renal proximal tubular cells. Risk factors include prolonged therapy (>7 days), high troughs, concurrent nephrotoxins (vancomycin, contrast, NSAIDs), pre-existing renal impairment, and dehydration. Nephrotoxicity is usually reversible but can be permanent; monitoring renal function alongside levels is essential. Ototoxicity (vestibular and cochlear) is less common but can be permanent — risk increases with high peaks, prolonged therapy, and concurrent ototoxic drugs. Amikacin is less nephrotoxic than gentamicin/tobramycin but more ototoxic at high levels; tobramycin is somewhat less nephrotoxic than gentamicin.

**Special populations.** Neonates have altered PK (larger Vd, immature renal function) and often require conventional dosing with careful TDM. Obese patients may need adjusted body weight dosing. ARC patients clear aminoglycosides rapidly and may need higher doses or more frequent monitoring. Renal impairment requires dose reduction or extended intervals, with TDM essential.

### 8.3 Beta-lactam TDM — the emerging frontier

Beta-lactams — penicillins, cephalosporins, carbapenems, monobactams — are time-dependent killers whose efficacy is driven by **%fT>MIC**: the percentage of the dosing interval that free drug concentration exceeds the MIC. The PK/PD target is typically 40–50% fT>MIC for bacteriostatic effect and 60–100% fT>MIC for bactericidal effect, depending on the drug and organism. Beta-lactams have very wide therapeutic indices — toxicity is rare at standard doses — so TDM was historically unnecessary.

**Why beta-lactam TDM is emerging.** Three forces have changed this. First, critically ill patients have highly variable PK — sepsis, ARC, organ dysfunction, and fluid shifts produce concentrations that vary widely; studies show that 30–50% of critically ill patients receiving standard beta-lactam doses achieve subtherapeutic concentrations, particularly for MICs at the high end of the susceptible range. Second, the rise of resistant organisms (ESBL producers, Pseudomonas with elevated MICs) means that standard doses may not achieve PK/PD targets even in patients with "susceptible" infections. Third, improved assays and Bayesian software have made beta-lactam TDM practical — levels can be measured by immunoassay or LC-MS/MS, and popPK models enable Bayesian forecasting from a single level.

**Strategies to optimize beta-lactam exposure.** Three approaches exist:

1. **Prolonged infusion:** Extending the infusion time (e.g., meropenem 3-hour infusion q8h, piperacillin-tazobactam 4-hour infusion q6h) increases %fT>MIC by keeping concentrations above MIC longer. Prolonged infusion is evidence-based and increasingly standard for critically ill patients and infections with higher MICs.

2. **Continuous infusion:** Continuous infusion maintains a steady concentration, maximizing %fT>MIC. It is particularly attractive for beta-lactams with short half-lives and for patients with ARC. Continuous infusion requires dedicated IV access and careful TDM (steady-state levels) but achieves the highest target attainment.

3. **Dose optimization with TDM:** Using measured levels (typically random or trough levels) with Bayesian forecasting to individualize dose and infusion strategy. This is the most precise approach but requires infrastructure.

**Evidence and status.** Beta-lactam TDM is supported by observational studies and PK/PD modeling; randomized trials are ongoing. The 2020s have seen increasing adoption in ICUs, driven by recognition that subtherapeutic beta-lactam exposure is common and associated with worse outcomes. Beta-lactam TDM is not yet standard of care everywhere but is the direction of travel — the same logic that made vancomycin AUC-guided dosing standard is now being applied to beta-lactams.

### 8.4 Antifungal TDM

**Voriconazole** is the most important antifungal TDM drug. It is a triazole with **nonlinear (saturable) pharmacokinetics** — small dose changes produce disproportionate level changes, similar to phenytoin. It is metabolized by CYP2C19 (with CYP2C9 and CYP3A4 contributions), and CYP2C19 is highly polymorphic — poor metabolizers (common in Asian populations, ~15–20%) have much higher levels than extensive metabolizers. This polymorphism produces enormous interindividual variability: the same dose may produce levels from 0.5 to 5 mg/L. The therapeutic trough range is **1.0–5.5 mg/L** (some use 1–5.5 or 2–6 depending on the assay and infection). Levels below 1 mg/L are associated with treatment failure (particularly in invasive aspergillosis); levels above 5.5 mg/L are associated with neurotoxicity (hallucinations, confusion, visual disturbances) and hepatotoxicity. Voriconazole TDM is standard of care — levels are checked after 2–5 days (steady state given nonlinear kinetics and long half-life), then periodically and after dose changes. Loading doses are used to achieve therapeutic levels rapidly. Voriconazole also has many drug interactions (CYP2C19, CYP2C9, CYP3A4 substrate and inhibitor) and causes QT prolongation.

**Posaconazole** is used for invasive aspergillosis and mucormycosis prophylaxis/treatment. Its absorption is formulation-dependent (delayed-release tablets and IV have good bioavailability; oral suspension has poor and variable absorption). Trough levels are monitored for treatment (target >1.0 mg/L for prophylaxis, higher for treatment — some use >1.25–1.5 mg/L) and are particularly important with the oral suspension. Posaconazole is generally well-tolerated but can cause hepatotoxicity and QT prolongation.

**Isavuconazole** is a newer triazole with predictable PK and fewer interactions than voriconazole. Levels are monitored less routinely but may be checked in specific situations (treatment failure, drug interactions, hepatic impairment). Target trough is ~1–2 mg/L for treatment.

**Itraconazole** requires trough monitoring (>1 mg/L for treatment, >0.5 mg/L for prophylaxis) because absorption is variable and it has a long half-life with tissue accumulation. Terbinafine is an allylamine antifungal with wide therapeutic index — routine TDM is rare. Echinocandins (caspofungin, micafungin, anidulafungin) have predictable PK and are not routinely monitored.

### 8.5 Immunosuppressants — transplant TDM

Immunosuppressants are the NTI drugs of transplant medicine — narrow index, severe toxicity (nephrotoxicity, neurotoxicity, infection), and narrow evidence base for optimal levels. TDM is standard of care and is performed by specialized transplant pharmacists.

**Tacrolimus** is a calcineurin inhibitor used in kidney, liver, heart, and other transplants. It is metabolized by CYP3A4/5 (with CYP3A5 expressors — more common in African ancestry — requiring higher doses), has a narrow therapeutic range (trough typically 5–15 ng/mL depending on transplant type, time post-transplant, and protocol), and causes nephrotoxicity, neurotoxicity (tremor, seizures), hypertension, diabetes, and increased infection risk. Tacrolimus levels are checked frequently — daily to weekly in the early post-transplant period, then monthly to quarterly when stable. Levels are troughs (drawn immediately before the next dose, 12 hours post-dose for twice-daily dosing). Tacrolimus has extensive interactions (CYP3A4 inhibitors raise levels — azoles, macrolides, grapefruit; inducers lower levels — rifampin, phenytoin, St John's wort) and food effects (take consistently with or without food — absorption varies). Toxicity management involves dose reduction, treating the toxicity (e.g., magnesium for hypomagnesemia), and in severe cases switching to an alternative immunosuppressant. Tacrolimus-induced nephrotoxicity must be distinguished from rejection — both raise creatinine, and the distinction guides management (reduce tacrolimus for toxicity, increase for rejection).

**Cyclosporine** is another calcineurin inhibitor, used less commonly than tacrolimus but still important (especially in liver transplant and some protocols). It is metabolized by CYP3A4, has a narrow therapeutic range (trough typically 100–400 ng/mL depending on transplant and time), and causes nephrotoxicity, hypertension, hirsutism, gingival hyperplasia, and hyperlipidemia. Cyclosporine levels are troughs; the drug has extensive interactions (similar to tacrolimus) and food effects. Cyclosporine nephrotoxicity is similar to tacrolimus — dose reduction is the treatment, but distinguishing toxicity from rejection is critical.

**Sirolimus and everolimus** are mTOR inhibitors used in transplant and certain cancers. They have narrow therapeutic ranges (sirolimus trough ~5–15 ng/mL, everolimus ~3–8 ng/mL depending on indication), cause hyperlipidemia, cytopenias, mouth ulcers, and impaired wound healing, and have extensive interactions (CYP3A4 and P-gp substrates). Levels are troughs; monitoring is standard.

**Mycophenolate mofetil/mycophenolic acid** is an antimetabolite immunosuppressant with a wider therapeutic index — routine TDM is less common, but levels may be checked in specific situations (gastrointestinal intolerance suggesting high levels, suspected non-adherence, or when efficacy is inadequate). Mycophenolic acid trough levels >1.5–3.0 mg/L are associated with efficacy; toxicity (GI upset, cytopenias) correlates with higher levels.

**Belatacept** is a costimulation blocker (IV infusion monthly) that does not require TDM — its dosing is fixed by protocol. Its advantage is avoiding calcineurin inhibitor nephrotoxicity; its disadvantage is higher early rejection rates and need for reliable IV access.

### 8.6 Chemotherapy TDM — the oncology overlap

**Methotrexate** high-dose regimens (for leukemia, lymphoma, osteosarcoma, some autoimmune conditions) require intensive TDM because of its narrow therapeutic index at high doses and the need for leucovorin rescue. Methotrexate is a folate antagonist that inhibits dihydrofolate reductase; at high doses it kills rapidly dividing cells but also causes severe toxicity (mucositis, myelosuppression, nephrotoxicity, neurotoxicity) if clearance is delayed. TDM involves measuring methotrexate levels at critical timepoints — typically 24, 48, and 72 hours post-infusion — and adjusting leucovorin rescue based on levels. The nomogram (e.g., the "Bleyer" or institutional nomograms) guides leucovorin dose: higher methotrexate levels require higher leucovorin doses to rescue normal cells while allowing methotrexate to continue killing tumor cells. Delayed clearance (due to renal impairment, drug interactions, or pleural effusions sequestering drug) is the danger — levels that remain high at 48–72 hours predict severe toxicity. **Glucarpidase** (carboxypeptidase G2) is the rescue agent for severely delayed methotrexate clearance — it enzymatically degrades methotrexate to an inactive metabolite, used when levels remain dangerously high despite leucovorin. Methotrexate TDM is a masterpiece of clinical pharmacology — it is the only chemotherapy routinely monitored because its narrow index at high doses and the availability of an effective rescue agent make level-guided dosing feasible and life-saving.

**5-Fluorouracil (5-FU)** is another chemotherapy with TDM potential — it has a narrow therapeutic index with severe toxicity (mucositis, myelosuppression, hand-foot syndrome, cardiac toxicity) at high exposure and reduced efficacy at low exposure. 5-FU is metabolized by dihydropyrimidine dehydrogenase (DPYD); DPD deficiency (genetic or acquired) causes severe toxicity because the drug cannot be cleared. TDM involves measuring 5-FU levels during continuous infusion and adjusting the infusion rate to maintain target exposure (AUC). DPYD testing before 5-FU initiation identifies patients at risk; dose reduction or alternative agents are used for DPD-deficient patients. 5-FU TDM is used in some centers for colorectal cancer regimens, though it is less standardized than methotrexate TDM.

**Busulfan** is an alkylating agent used in conditioning regimens for hematopoietic stem cell transplant. It has a narrow therapeutic index — underdosing risks graft rejection/relapse, overdosing causes severe toxicity (veno-occlusive disease, pulmonary toxicity, seizures). Busulfan TDM involves measuring levels during the first dose and adjusting subsequent doses to achieve target AUC (typically 4,000–6,000 µM·min or similar depending on protocol). This is a specialized TDM application — the drug's narrow index and the critical nature of transplant conditioning make level-guided dosing essential. Phenytoin is often used for seizure prophylaxis during busulfan therapy but induces busulfan metabolism — alternative seizure prophylaxis (levetiracetam, gabapentin) is preferred to avoid this interaction.

**Carboplatin** uses AUC-based dosing (Calvert formula: dose = AUC × (GFR + 25)) rather than BSA-based dosing — this is pharmacokinetic dosing rather than TDM per se, but it is the same principle: individualizing dose based on the patient's clearance (here, renal function as measured by GFR) to achieve target exposure. The Calvert formula replaced BSA dosing because GFR predicts carboplatin clearance better than BSA, and AUC-targeted dosing improves efficacy while reducing toxicity.

### 8.7 Other drugs requiring TDM — the comprehensive NTI list

The complete list of drugs for which TDM is clinically indicated or commonly performed:

**Cardiovascular:** digoxin, warfarin (INR), amiodarone (clinical monitoring), flecainide, propafenone.

**Anticonvulsants:** phenytoin, carbamazepine, valproate, phenobarbital, lamotrigine (specific situations), topiramate (specific situations).

**Psychiatric:** lithium, clozapine, valproate, carbamazepine, lamotrigine.

**Pulmonary:** theophylline.

**Antimicrobials:** vancomycin (AUC-guided), gentamicin, tobramycin, amikacin, voriconazole, posaconazole, itraconazole, isavuconazole (specific situations), beta-lactams (emerging, critical illness).

**Immunosuppressants:** tacrolimus, cyclosporine, sirolimus, everolimus, mycophenolic acid (specific situations).

**Oncology:** methotrexate (high-dose), 5-fluorouracil, busulfan, carboplatin (AUC dosing).

**HIV:** certain antiretrovirals in specific situations (e.g., efavirenz in pregnancy or with drug interactions, though routine TDM is not standard).

**Other:** some hormones (e.g., cortisol in specific situations), some biologics (anti-TNF troughs in IBD/RA — see below).

### 8.8 Biologic drug TDM and anti-drug antibodies

Therapeutic drug monitoring has expanded beyond small molecules to biologics — monoclonal antibodies and other protein drugs — in inflammatory bowel disease, rheumatoid arthritis, psoriasis, and other conditions treated with anti-TNF agents (infliximab, adalimumab), vedolizumab, ustekinumab, and others.

**The problem.** Biologics have variable pharmacokinetics — subcutaneous absorption varies, patients develop anti-drug antibodies (ADA) that neutralize the drug and accelerate clearance, and loss of response is common (30–50% of patients lose response to anti-TNF over time). The clinical question is: is loss of response due to inadequate drug exposure (low trough, ADA positive) or to pharmacodynamic failure (adequate trough, ADA negative)?

**TDM approach.** Measure trough drug concentration and ADA simultaneously. Interpretation:

- **Low trough + ADA positive:** Immunogenicity is the cause — switch to a different biologic class (e.g., from anti-TNF to vedolizumab or ustekinumab) or add an immunosuppressant (methotrexate) to reduce ADA formation.
- **Low trough + ADA negative:** Under-dosing or rapid clearance — increase dose or decrease interval.
- **Adequate trough + ADA negative but loss of response:** Pharmacodynamic failure — consider switching mechanism of action.
- **Adequate trough + ADA positive:** ADA may be non-neutralizing — consider continuing with monitoring or switching.

**Evidence.** TDM-guided dosing of biologics improves outcomes in IBD and RA — proactive TDM (checking levels before loss of response) and reactive TDM (checking when loss of response occurs) both improve remission rates compared to empirical dose escalation. Target troughs vary by drug and indication (e.g., infliximab trough >3–5 µg/mL for IBD, adalimumab >5–8 µg/mL). Biologic TDM is becoming standard in specialty clinics, though access and cost remain barriers.

### 8.9 JAK inhibitors and other targeted therapies

JAK inhibitors (tofacitinib, baricitinib, upadacitinib) are oral small molecules for RA, psoriasis, and other inflammatory conditions. They have predictable PK and are not routinely monitored, but levels may be checked in specific situations (renal impairment, drug interactions, suspected non-adherence, or when response is inadequate). TDM is less established than for biologics but is an area of active research.

### 8.10 The complete NTI drug list — synthesis

For reference, the drugs requiring TDM in routine clinical practice, organized by class:

| Class | Drugs | Target range | Key monitoring considerations |
|-------|-------|--------------|-------------------------------|
| Cardiac | Digoxin | 0.5–0.9 ng/mL | 6–8h post-dose; hypokalemia potentiates; assay interference |
| Anticoagulation | Warfarin | INR 2–3 (or 2.5–3.5) | Pharmacodynamic assay; indication-specific; interactions |
| Antiarrhythmic | Amiodarone | Clinical monitoring | Pulmonary/hepothyroid/hepatic toxicity; QT; interactions |
| Anticonvulsants | Phenytoin | 10–20 µg/mL (total) / 1–2 µg/mL (free) | Nonlinear PK; free level in hypoalbuminemia; autoinduction not applicable |
| | Carbamazepine | 4–12 µg/mL | Autoinduction; epoxide metabolite; hyponatremia |
| | Valproate | 50–100 µg/mL (total) | Free level in hypoalbuminemia; hepatotoxicity; thrombocytopenia |
| | Phenobarbital | 15–40 µg/mL | Long half-life; CYP inducer; sedation |
| Psychiatric | Lithium | 0.6–1.0 mEq/L | Renal clearance; dehydration/NSAIDs/ACEi toxicity; thyroid/renal monitoring |
| | Clozapine | Variable (350–600 ng/mL for efficacy) | Mandatory ANC monitoring; myocarditis; smoking induces |
| Pulmonary | Theophylline | 10–20 µg/mL | CYP1A2 interactions; smoking; seizures/arrhythmias |
| Antimicrobials | Vancomycin | AUC24/MIC 400–600 | AUC-guided (Bayesian preferred); loading dose; ARC; CRRT; nephrotoxicity |
| | Gentamicin/Tobramycin | Trough <1 mg/L (extended interval) | Cmax/MIC; extended-interval; nephro/ototoxicity |
| | Amikacin | Trough <5–10 mg/L | Higher dose; less nephrotoxic; more ototoxic |
| | Voriconazole | Trough 1–5.5 mg/L | Nonlinear PK; CYP2C19 polymorphism; hepatotoxicity/neurotoxicity |
| | Posaconazole | Trough >1 mg/L | Formulation-dependent absorption |
| | Beta-lactams | %fT>MIC 40–100% | Emerging; continuous/prolonged infusion; ARC |
| Immunosuppressants | Tacrolimus | Trough 5–15 ng/mL | CYP3A4/5; nephrotoxicity; rejection vs toxicity |
| | Cyclosporine | Trough 100–400 ng/mL | CYP3A4; nephrotoxicity; hypertension/hirsutism |
| | Sirolimus/Everolimus | Trough 3–15 ng/mL | mTOR; hyperlipidemia; cytopenias; CYP3A4/P-gp |
| | Mycophenolic acid | Trough 1.5–3.0 mg/L | Specific situations; GI/cytopenia toxicity |
| Oncology | Methotrexate (high-dose) | Level-guided leucovorin rescue | 24/48/72h levels; delayed clearance; glucarpidase |
| | 5-Fluorouracil | AUC-guided | DPD deficiency; mucositis/myelosuppression |
| | Busulfan | AUC-guided | Transplant conditioning; narrow index; seizure prophylaxis |
| | Carboplatin | AUC (Calvert formula) | GFR-based dosing; not TDM per se |
| Biologics | Anti-TNF (infliximab, adalimumab) | Trough + ADA | Immunogenicity; loss of response; TDM-guided dosing |
| | Vedolizumab, ustekinumab | Trough + ADA | Similar to anti-TNF |

---

## SUMMARY OF PART 003

This part completed the TDM chapters (6–8) with mechanistic detail on every major narrow-therapeutic-index drug class. The aminoglycosides and vancomycin were treated through their PK/PD targets (Cmax/MIC for aminoglycosides, AUC/MIC for vancomycin) and the resulting dosing strategies (extended-interval aminoglycoside dosing, AUC-guided vancomycin dosing with Bayesian forecasting). The cardiac drugs (digoxin, warfarin/INR, amiodarone) were treated through their specific monitoring logic — concentration for digoxin, pharmacodynamic assay for warfarin, organ-based clinical monitoring for amiodarone. The anticonvulsants (phenytoin, carbamazepine, valproate, phenobarbital) were treated through their kinetic complexities — nonlinear metabolism, autoinduction, active metabolites, protein binding. The psychiatric drugs (lithium, clozapine) were treated through their toxicity profiles and mandatory monitoring requirements. The pulmonary drug (theophylline) was treated through its CYP1A2 sensitivity. The immunosuppressants (tacrolimus, cyclosporine, sirolimus, everolimus, mycophenolate) were treated through their transplant-specific monitoring and toxicity-versus-rejection distinction. The oncology drugs (methotrexate, 5-FU, busulfan, carboplatin) were treated through their specialized TDM applications. The emerging beta-lactam TDM and biologic TDM were treated as the frontier of the field. The complete NTI drug list was synthesized in a reference table.
