---
title: "DOMAIN 32 — CLINICAL LABORATORY MEDICINE AND LABORATORY DIAGNOSTICS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_032/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 32 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_07_diagnostics.md` (Department VII)"
---
# DOMAIN 32 — CLINICAL LABORATORY MEDICINE AND LABORATORY DIAGNOSTICS

## Treatise on the Principles, Practice and Interpretation of Clinical Laboratory Testing

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 32 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_07_diagnostics.md` (Department VII)

---







## TREATISE — PART 005: CHAPTERS 42–50 (THERAPEUTIC DRUG MONITORING PHARMACOKINETICS AND TRANSFUSION MEDICINE)

### 42.1 Therapeutic drug monitoring: from principles to equations

Therapeutic drug monitoring (TDM) is the laboratory practice of measuring drug concentrations in biological fluids to optimize dosing — the direct application of pharmacokinetics to clinical laboratory medicine. TDM exists because for a small set of drugs, the relationship between dose, concentration, and effect is sufficiently complex that empirical dosing fails often enough to justify measurement. The drugs requiring TDM share characteristic properties: a narrow therapeutic index (the ratio between toxic and therapeutic concentrations is small), unpredictable pharmacokinetics between individuals (genetic, hepatic, renal, age, drug-interaction variability), and a concentration–effect relationship that is better correlated with measured concentration than with dose.

**The pharmacokinetic framework.** TDM rests on a small set of quantitative models that describe how drug concentration changes over time. The **one-compartment model** treats the body as a single well-mixed volume — appropriate for drugs that distribute rapidly and uniformly (e.g., many aminoglycosides approximately). The **two-compartment model** divides the body into a central compartment (blood and rapidly perfused tissues) and a peripheral compartment (slowly equilibrating tissues) — appropriate for drugs with biphasic decline curves (e.g., vancomycin, digoxin, many anticonvulsants). Real drugs often show three or more compartments, but two-compartment models capture most clinically relevant behavior.

**Fundamental parameters:**

- **Volume of distribution (Vd)** — the apparent volume in which the total amount of drug appears to be dissolved: Vd = dose / plasma concentration at time zero (extrapolated). Large Vd (>1 L/kg) indicates extensive tissue binding (lipophilic drugs, digoxin ~7 L/kg); small Vd (<0.3 L/kg) indicates confinement to plasma/ECF (aminoglycosides ~0.25 L/kg). Vd determines loading dose: LD = Vd × target concentration.
- **Clearance (CL)** — volume of plasma cleared of drug per unit time: CL = dose / AUC (area under the concentration–time curve). CL determines maintenance dose: MD = CL × target Css / bioavailability (F). CL is the sum of all elimination routes — renal (CLr) and nonrenal/hepatic (CLnr).
- **Half-life (t½)** — time for concentration to fall by half: t½ = 0.693 × Vd / CL. Half-life determines dosing interval and time to steady state (≈5 half-lives to reach steady state after starting or changing a dose).
- **Bioavailability (F)** — fraction of administered dose reaching systemic circulation; IV drugs F = 1; oral drugs F < 1 due to incomplete absorption and first-pass metabolism.
- **AUC** — area under the concentration–time curve; proportional to total drug exposure; the pharmacokinetic measure most closely linked to both efficacy and toxicity for many drugs.

**Loading dose and maintenance dose:** The loading dose achieves the target concentration immediately: LD = Vd × Ctarget / F. The maintenance dose replaces drug eliminated per unit time: MD = CL × Ctarget × τ / F (where τ is dosing interval). For intermittent dosing, the peak and trough concentrations fluctuate around the target; for continuous infusion, Css = infusion rate / CL.

**Steady state (Css):** With repeated dosing at fixed intervals, concentrations reach a plateau after ~5 half-lives. At steady state, peak and trough are stable; Css (average) = MD / (CL × τ) × F. Monitoring at steady state is essential — levels drawn before steady state are uninterpretable.

**First-order vs. nonlinear (zero-order/saturable) kinetics:** Most drugs exhibit first-order kinetics — elimination rate proportional to concentration, half-life constant regardless of dose. Phenytoin, salicylate (high doses), and ethanol exhibit **saturable (Michaelis–Menten) kinetics** — elimination capacity is finite; at high concentrations, small dose increases produce large concentration increases. For phenytoin, this means the "therapeutic range" has a nonlinear upper edge: levels above ~20 mg/L enter the saturable zone where toxicity escalates unpredictably. This is why phenytoin dosing requires careful titration and why its "therapeutic range" (10–20 mg/L total, or 1–2 mg/L free) is narrower than it appears.

### 42.2 One-compartment pharmacokinetics: the working equations

For drugs approximated by one-compartment kinetics, the concentration–time profile after a single dose follows first-order elimination:

**C(t) = C₀ × e^(−kt)** where C₀ is the extrapolated initial concentration, k is the elimination rate constant (k = CL/Vd), and t is time.

**Peak and trough at steady state:** For a drug dosed every τ hours, the peak concentration after the nth dose at steady state:

Cmax,ss = (F × Dose / Vd) × 1/(1 − e^(−kτ)) × e^(−k·t′)

where t′ is time from dose to sampling (for trough, t′ = τ). The trough:

Cmin,ss = Cmax,ss × e^(−kτ)

**AUC per interval at steady state:** AUCτ = F × Dose / CL — independent of Vd and τ; proportional to dose. This is why dose adjustments are calculated from CL.

**Practical calculation — aminoglycoside dosing (once-daily gentamicin/tobramycin):** The Sawchuk–Zaske method uses two concentrations (peak and trough) to estimate Vd and CL individually:

- k = ln(Cpeak/Ctrough) / (t_trough − t_peak)
- Vd = Dose / (Cpeak − Ctrough) × (e^(−k·t′) / (1 − e^(−k·t_inf))) where t′ is infusion duration adjustment
- CL = k × Vd
- New dose = target Css × CL × τ / F

These equations allow individualized dosing rather than population-average dosing — the essence of TDM.

**Two-compartment kinetics:** Drugs with distribution phases show a biexponential decline: C(t) = A·e^(−αt) + B·e^(−βt), where α is the fast distribution/elimination phase and β is the slow terminal elimination phase. The terminal half-life (t½β = 0.693/β) governs dosing interval; the early distribution phase must be complete before trough sampling (hence vancomycin troughs drawn ≥1 hour after infusion end; digoxin levels drawn ≥6–8 hours post-dose to avoid distribution-phase artifact).

### 42.3 Protein binding and the free-drug principle

Only **unbound (free) drug** is pharmacologically active and available for elimination. Total drug concentration = bound + free. For highly protein-bound drugs (>80%), small changes in binding produce large changes in free fraction:

- **Hypoalbuminemia** (liver disease, nephrotic syndrome, critical illness, malnutrition) → increased free fraction → increased effect/toxicity at "normal" total levels.
- **Uremia** → uremic toxins displace drug from albumin binding sites → increased free fraction (especially phenytoin, valproate, warfarin).
- **Displacing drugs** (e.g., sulfonamides, NSAIDs displacing warfarin; valproate displacing phenytoin) → increased free fraction.
- **Neonates** → lower albumin, higher free fatty acids → higher free fraction for many drugs.

**Free drug monitoring:** For highly bound drugs with narrow therapeutic index (phenytoin, valproate, warfarin in some contexts), measuring free drug concentration is more informative than total. Equilibrium dialysis is the reference method for free drug measurement; ultrafiltration is faster but can be inaccurate for highly bound drugs. Free drug therapeutic ranges differ from total ranges (e.g., phenytoin free 1–2 mg/L vs. total 10–20 mg/L).

**Clinical consequence:** A patient with hypoalbuminemia on phenytoin may have a "therapeutic" total level of 15 mg/L but a toxic free level because 40% is unbound instead of the usual 10%. Conversely, correcting hypoalbuminemia may raise total levels without changing free levels. This is why TDM interpretation must always consider albumin and clinical context.

### 42.4 Clearance pathways: renal and hepatic

Drug clearance is the sum of renal and nonrenal (hepatic/metabolic) clearance:

**CLtotal = CLrenal + CLnonrenal**

**Renal clearance:** CLr = (amount excreted unchanged in urine per unit time) / plasma concentration. For drugs cleared unchanged by glomerular filtration, CLr ≈ GFR (e.g., aminoglycosides, vancomycin, lithium partially). For drugs with tubular secretion/reabsorption, CLr differs from GFR. Creatinine clearance (CrCl) estimates GFR and is used to adjust renal dosing:

- Cockcroft–Gault: CrCl = [(140 − age) × weight × (0.85 if female)] / (72 × serum creatinine) — historically used for drug dosing; may overestimate in obesity and under-\estimates in sarcopenia.
- CKD-EPI 2021: more accurate for GFR estimation; preferred for CKD staging but drug-dosing equations may differ.

**Hepatic clearance:** CLh = Qh × fu × CLint / (Qh + fu × CLint) — where Qh is hepatic blood flow, fu is unbound fraction, CLint is intrinsic metabolic clearance. High-extraction drugs (CLint >> Qh) have clearance limited by blood flow — insensitive to enzyme inhibition/induction but sensitive to shunting (cirrhosis, portosystemic shunts). Low-extraction drugs (CLint << Qh) have clearance limited by enzyme activity — sensitive to CYP induction/inhibition. This explains why:

- **CYP3A4 inhibitors** (clarithromycin, azoles, protease inhibitors) dramatically increase concentrations of CYP3A4 substrates (simvastatin, tacrolimus, cyclosporine, midazolam) → toxicity.
- **CYP3A4 inducers** (rifampin, carbamazepine, phenytoin, St. John's wort) dramatically decrease concentrations → treatment failure.
- **CYP2D6 inhibitors** (fluoxetine, paroxetine, bupropion) increase concentrations of 2D6 substrates (codeine → morphine, metoprolol, SSRIs).

**Drug interactions in TDM:** The laboratory must recognize when a drug level is uninterpretable because of a known interaction. Examples: simvastatin + clarithromycin → rhabdomyolysis risk; tacrolimus + azoles → nephrotoxicity; warfarin + antibiotics → bleeding; digoxin + amiodarone → digoxin toxicity (amiodarone increases digoxin levels ~70–100% and reduces renal clearance).

### 42.5 Specific drugs requiring TDM

**Digoxin:** Narrow therapeutic index; renal and nonrenal clearance; protein binding ~25%; Vd ~7 L/kg (large tissue distribution). Therapeutic range historically 0.5–2.0 ng/mL; contemporary evidence suggests 0.5–0.9 ng/mL is associated with better outcomes and lower mortality (DIG trial ancillary analyses). Toxicity correlates with levels >2.0 ng/mL but can occur at "therapeutic" levels in hypokalemia, hypomagnesemia, hypothyroidism, or renal failure. Digoxin has active metabolites and endogenous digoxin-like immunoreactive substances (DLIS) that can interfere with immunoassays — spurious elevations occur in renal failure, pregnancy, and critical illness. Digoxin-specific antibody fragments (Fab) treat toxicity by binding digoxin.

**Phenytoin:** Highly protein-bound (~90%); saturable kinetics at higher concentrations; narrow therapeutic range (total 10–20 mg/mL, free 1–2 mg/L). Hypoalbuminemia, uremia, and hepatic dysfunction increase free fraction — total levels may appear therapeutic while free levels are toxic. Phenytoin is a potent CYP inducer — affects warfarin, oral contraceptives, many drugs. Fosphenytoin is a prodrug converted to phenytoin; monitoring uses phenytoin levels.

**Valproate:** Highly protein-bound (~90%); saturable protein binding at higher concentrations (free fraction increases nonlinearly); therapeutic range 50–100 mg/L total, 5–15 mg/L free. Valproate inhibits CYP2C9, CYP2C19, UGT — affects warfarin, lamotrigine, phenytoin. Hepatotoxicity and thrombocytopenia correlate with high levels and polypharmacy.

**Carbamazepine:** Autoinduction (induces its own metabolism over first weeks); therapeutic range 4–12 mg/L; active metabolite carbamazepine-10,11-epoxide (therapeutic range 0.5–4 mg/L); many drug interactions (CYP3A4 substrate and inducer); hyponatremia is a dose-related side effect.

**Lithium:** Narrow therapeutic index; renal clearance ~100%; Vd ~0.8 L/kg; therapeutic range 0.6–1.2 mEq/L (narrower for elderly and renal impairment); toxicity at >1.5 mEq/L; assay interference from high sodium/potassium; lithium distributes into erythrocytes — whole blood levels may differ from plasma; thyroid and renal monitoring required during therapy.

**Vancomycin:** Glycopeptide antibiotic; TDM essential due to nephrotoxicity and nephrotoxic synergy with aminoglycosides; two monitoring approaches: (1) **trough-only** — measure trough before next dose, target 10–20 mg/L (higher for MRSA pneumonia/meningitis 15–20, lower for most indications 10–15); (2) **AUC-guided** — measure two levels (peak and trough or two random levels) and calculate AUC24 using Bayesian software or first-order equations, target AUC24/MIC ≥400 for MRSA. AUC-guided dosing is now preferred by consensus guidelines because it better predicts efficacy and toxicity than trough alone. Nephrotoxicity risk increases with trough >20 mg/L, duration >7 days, concurrent nephrotoxins, and dehydration.

**Aminoglycosides (gentamicin, tobramycin, amikacin):** Concentration-dependent killing; once-daily dosing preferred for most indications; therapeutic targets: gentamicin/tobramycin peak 5–10 mg/L (once-daily) or 4–8 mg/L (multiple-daily), trough <1 mg/L; amikacin peak 15–30 mg/L, trough <5–10 mg/L. Nephrotoxicity and ototoxicity correlate with trough >2 mg/L and cumulative exposure. Extended-interval dosing exploits concentration-dependent killing while minimizing toxicity. For endocarditis or severe sepsis, multiple-daily dosing with tighter trough control (<1–2 mg/L) is used.

**Immunosuppressants (tacrolimus, cyclosporine):** Narrow therapeutic index; CYP3A4 substrates with extensive drug interactions; tacrolimus trough 5–15 ng/mL (varies by transplant and time post-transplant); cyclosporine trough 100–300 ng/mL (varies); both nephrotoxic and neurotoxic; levels must be drawn at consistent times relative to dose; generic substitution is dangerous due to bioavailability differences.

**Anticonvulsants (phenytoin, carbamazepine, valproate, lamotrigine, levetiracetam):** Lamotrigine and levetiracetam have wider therapeutic ranges but are monitored for adherence and toxicity in specific populations. Lamotrigine interacts with valproate (increases levels) and enzyme inducers (decreases levels). Levetiracetam has minimal interactions but renal clearance requires dose adjustment in renal impairment.

**Theophylline:** Narrow therapeutic range (10–20 mg/L); CYP1A2 substrate (smoking induces, fluoroquinolones/cimetidine inhibit); cardiac and CNS toxicity at >20 mg/L; half-life varies widely (8 h nonsmokers, 4 h smokers, prolonged in heart failure/liver disease); monitoring essential for dosing.

### 42.6 Assay methods for TDM

**Immunoassays** are the primary method for most TDM drugs: enzyme-multiplied immunoassay technique (EMIT), fluorescence polarization immunoassay (FPIA), chemiluminescent immunoassay (CLIA), enzyme-linked immunosorbent assay (ELISA). These measure total drug concentration (bound + free). Interferences include:

- **Heterophile antibodies** — human anti-mouse antibodies (HAMA) or rheumatoid factor can cause falsely high or low results in sandwich immunoassays.
- **Biotin interference** — high-dose biotin (supplements >5 mg/day, some diagnostic assays) interferes with streptavidin-biotin-based immunoassays, causing falsely low or high results depending on assay design. Washout period typically 8–72 hours recommended.
- **Metabolite cross-reactivity** — active metabolites may be measured as parent drug (e.g., carbamazepine epoxide, digoxin metabolites) or vice versa.
- **DLIS** — digoxin-like immunoreactive substances cause spurious digoxin elevations in renal failure, pregnancy, critical illness.
- **Hemolysis, lipemia, icterus** — can interfere with spectrophotometric detection.

**Chromatographic methods** (HPLC, LC-MS/MS) are used for drugs with complex metabolism, multiple active metabolites, or when immunoassay interference is suspected. LC-MS/MS is the gold standard for many TDM drugs (immunosuppressants, anticonvulsants, antiarrhythmics) due to higher specificity and ability to measure free drug directly. GC-MS is used for some drugs and metabolites. HPLC-UV is less sensitive but widely available.

**Free drug measurement:** Equilibrium dialysis (reference method, 4–6 hours), ultrafiltration (faster, may be inaccurate for highly bound drugs), ultracentrifugation (research). Free drug assays are available for phenytoin, valproate, warfarin, some immunosuppressants.

**Saliva monitoring:** For some drugs (carbamazepine, phenytoin, theophylline), saliva drug concentration correlates with free plasma concentration and avoids venipuncture — useful for pediatric and outpatient monitoring. Saliva pH affects drug ionization and thus concentration.

### 42.7 TDM interpretation: integrating levels with clinical context

TDM interpretation requires integrating the measured level with clinical status, timing of dose and sample, albumin, renal/hepatic function, interacting drugs, and the patient's clinical response. Key principles:

- **Timing matters:** Trough levels (pre-dose) reflect minimum concentration; peak levels reflect maximum; random levels require interpretation with expected pharmacokinetics. Digoxin must be drawn ≥6–8 hours post-dose; vancomycin trough ≥1 hour after infusion end; tacrolimus/cyclosporine at consistent pre-dose times.
- **Steady state required:** Levels drawn before steady state (≈5 half-lives after dose change) are uninterpretable. For drugs with long half-lives (digoxin ~36–48 h, phenytoin ~22 h), this means waiting several days after dose changes.
- **Clinical correlation:** A "therapeutic" level does not guarantee efficacy — the patient may have infection with susceptible organism but inadequate tissue penetration; a "toxic" level may be necessary for severe infection. Conversely, a "subtherapeutic" level may be appropriate if the patient is clinically improving.
- **Population vs. individual:** TDM population ranges are starting points, not targets. Individual patients may require levels outside the "therapeutic range" for efficacy or toxicity. The therapeutic range is a guide, not a mandate.
- **Dose adjustment:** The Sawchuk–Zaske method or Bayesian software calculates new doses based on measured levels and pharmacokinetic parameters. Bayesian approaches (using population priors and measured levels) are increasingly preferred for vancomycin and aminoglycosides.

### 42.8 Transfusion medicine: the laboratory foundation

Transfusion medicine is the laboratory specialty responsible for ensuring the safety of blood transfusion: blood typing, antibody screening, crossmatching, component preparation, and transfusion reaction investigation. The laboratory's role is to prevent hemolytic transfusion reactions — the most feared complication of transfusion — through rigorous serological testing.

**ABO and Rh typing:** ABO blood groups are determined by red cell antigens (A, B, both, or neither) and corresponding isohemagglutinins (anti-A, anti-B) in plasma. The forward type (red cell antigens) and reverse type (plasma antibodies) must agree. ABO incompatibility causes acute hemolytic transfusion reactions — the most severe type. Rh(D) typing determines D antigen presence; Rh-negative patients should receive Rh-negative blood to prevent alloimmunization (except in emergencies when O-negative is used).

**Antibody screening:** The antibody screen detects unexpected red cell antibodies (alloantibodies) in patient plasma that could cause hemolytic reactions. Methods: immediate spin (IS), indirect antiglobulin test (IAT), enzyme-treated panel cells. Positive screens require antibody identification — testing patient plasma against a panel of reagent red cells to identify the specificity (anti-Kell, anti-Duffy, anti-c, etc.). Clinically significant antibodies (those that react at 37°C and cause hemolysis) require antigen-negative blood.

**Antibody identification:** Panel cells of known antigenic phenotype are tested against patient plasma. Patterns of reactivity identify the antibody specificity. Autocontrol (patient's own cells) distinguishes alloantibodies (patient plasma reacts with panel cells but not own cells) from autoantibodies (patient plasma reacts with own cells). Elution techniques identify antibodies coating the patient's own red cells (DAT-positive).

**Direct antiglobulin test (DAT):** Detects antibody or complement bound to red cell surfaces in vivo. Positive DAT indicates immune hemolysis (autoimmune hemolytic anemia, hemolytic disease of newborn, drug-induced hemolysis, transfusion reaction). The DAT is essential for investigating suspected hemolytic transfusion reactions and for diagnosing autoimmune hemolytic anemia.

**Crossmatch:** The final compatibility check before transfusion. Major crossmatch tests donor red cells against patient plasma; minor crossmatch tests donor plasma against patient red cells (less critical since plasma is largely removed from red cell components). Electronic crossmatch (using antibody screen and blood bank computer) is acceptable when antibody screen is negative and no history of alloantibodies. Immediate spin crossmatch detects ABO incompatibility; IAT crossmatch detects clinically significant antibodies.

**Component therapy:** Whole blood is rarely transfused; components are prepared by centrifugation:

- **Red blood cells (RBCs)** — packed red cells with plasma removed; used for anemia, hemorrhage, surgical blood loss. One unit raises Hgb by ~1 g/dL.
- **Platelets** — used for thrombocytopenia, bleeding, prophylaxis before invasive procedures. One apheresis unit or 4–6 pooled units.
- **Plasma (FFP, cryoprecipitate)** — used for coagulation factor replacement (warfarin reversal, DIC, liver disease, TTP). FFP contains all clotting factors; cryoprecipitate is enriched in fibrinogen, factor VIII, vWF, factor XIII.
- **Cryoprecipitate** — used for fibrinogen replacement (hypofibrinogenemia, DIC, massive transfusion).
- **Granulocytes** — rarely used; for severe neutropenic infections refractory to antibiotics.

**Massive transfusion protocol:** For hemorrhagic shock requiring >10 units RBCs in 24 hours or >4 units in 1 hour. Requires balanced transfusion (RBCs, plasma, platelets in ~1:1:1 ratio for trauma), prevention of hypothermia, acidosis, and hypocalcemia (citrate toxicity from stored blood anticoagulant), and monitoring for transfusion reactions and TRALI/TACO.

### 42.9 Hemolytic transfusion reactions: laboratory investigation

**Acute hemolytic transfusion reaction (AHTR):** Caused by ABO-incompatible transfusion; incidence ~1:38,000–1:100,000; mortality ~10%. Clinical: fever, chills, back pain, hypotension, hemoglobinuria, DIC. Laboratory: hemoglobinemia, hemoglobinuria, elevated LDH, decreased haptoglobin, positive DAT on post-transfusion sample, elution of anti-A or anti-B from patient cells. Prevention: rigorous pretransfusion testing, two-person verification of blood and patient identity at bedside.

**Delayed hemolytic transfusion reaction (DHTR):** Occurs days to weeks after transfusion when a previously undetected or weak antibody causes hemolysis of transfused cells. More common than AHTR in some series; can be severe. Laboratory: falling Hgb, elevated LDH, positive DAT, identification of new or anamnestic antibody. Prevention: extended antigen matching for patients with history of alloantibodies.

**Febrile non-hemolytic transfusion reaction (FNHTR):** Most common reaction; caused by cytokines in stored blood or recipient antibodies to donor leukocytes; presents with fever without hemolysis; treated with antipyretics; leukocyte-reduced blood reduces incidence.

**Allergic reactions:** IgE-mediated reactions to donor plasma proteins; range from urticaria to anaphylaxis; treated with antihistamines and epinephrine for severe reactions; washed RBCs or IgA-deficient blood for recurrent severe reactions.

**TRALI (transfusion-related acute lung injury):** Non-cardiogenic pulmonary edema within 6 hours of transfusion; caused by donor anti-HLA or anti-neutrophil antibodies activating recipient neutrophils; presents with hypoxemia, bilateral infiltrates, hypotension; mortality ~5–10%; treatment is supportive (mechanical ventilation, diuretics are harmful). Prevention: male-only plasma donors, HLA antibody screening.

**TACO (transfusion-associated circulatory overload):** Volume overload from rapid transfusion; presents with hypertension, tachycardia, dyspnea, pulmonary edema; more common in elderly, cardiac patients, renal failure; treated with diuretics and stopping transfusion.

**Transfusion-transmitted infections:** Despite screening, residual risk exists for HIV, hepatitis B/C, West Nile virus, Zika, Babesia, Chagas. Nucleic acid testing (NAT) has reduced window periods for HIV and hepatitis. Pathogen reduction technologies (psoralen + UV light) reduce risk for plasma and platelets.

### 42.10 Special transfusion situations

**Emergency release:** When blood is needed before testing is complete, O-negative RBCs are released (universal donor for RBCs). Emergency release carries risk of ABO-incompatible transfusion; the blood bank must complete testing as soon as possible and switch to type-specific blood.

**Massive transfusion:** See §42.8. Requires coordination between blood bank and clinical team; blood bank must anticipate needs and prepare components proactively.

**Pediatric transfusion:** Neonates and infants require specialized components: irradiated blood (to prevent graft-versus-host disease from donor lymphocytes), CMV-negative blood, leukocyte-reduced blood, volume-reduced components for small patients. Exchange transfusion for hyperbilirubinemia uses type O Rh-negative or ABO-compatible RBCs.

**Intrauterine transfusion (IUT):** For severe fetal anemia (HDFN, parvovirus B19); requires irradiated, CMV-negative, leukocyte-reduced RBCs; performed under ultrasound guidance.

**HLA-matched and HLA-selected platelets:** For patients with refractory platelet refractoriness due to HLA alloimmunization; requires HLA typing of patient and donor.

**Directed donation:** Family members or friends donate specifically for a patient; must undergo same testing as volunteer donors; not recommended for routine use due to higher risk of infectious disease transmission.

### 42.11 Quality management in transfusion medicine

Blood bank quality management includes: personnel competency assessment, equipment maintenance and calibration, reagent quality control (antiserum potency, panel cell antigenic integrity), proficiency testing (CAP, AABB), lookback procedures (investigating transfused patients who later develop antibodies), traceability of all transfusions (from donor to recipient), adverse event reporting to regulatory agencies, and compliance with FDA regulations (21 CFR 606, 607, 610) and AABB standards.

**Lookback:** When a donor is later found to have an infectious disease, all recipients of that donor's blood must be identified and tested. The blood bank maintains records linking donors to recipients for at least 10 years (some jurisdictions require longer).

**Transfusion committee:** Each hospital should have a transfusion committee that reviews transfusion practices, monitors transfusion reactions, audits blood utilization, and implements patient blood management programs to reduce unnecessary transfusions.

### 42.12 Case study: integrating TDM and transfusion medicine

A 68-year-old man with atrial fibrillation on warfarin presents with gastrointestinal bleeding. INR is 8.5. He is on amiodarone (CYP3A4/2C9 inhibitor) and has been taking trimethoprim-sulfamethoxazole for a UTI (also inhibits warfarin metabolism). His albumin is 2.8 g/dL (low). The warfarin level is not routinely measured, but his INR is markedly elevated due to: (1) amiodarone inhibition of CYP2C9, (2) TMP-SMX inhibition of CYP2C9, (3) hypoalbuminemia increasing free warfarin fraction, (4) possible antibiotic effect on gut flora reducing vitamin K synthesis. Management: hold warfarin, give vitamin K (oral or IV depending on severity), consider prothrombin complex concentrate for major bleeding, avoid further interacting drugs, monitor INR closely.

This case illustrates how TDM principles (drug interactions, protein binding, clearance) and transfusion medicine principles (coagulation factor replacement, blood component therapy) converge in clinical practice. The laboratory provides the data; the clinician integrates it into management.

### 42.13 TDM in special populations

Population pharmacokinetic parameters fail most dramatically in populations whose physiology differs from the reference adult. TDM is most valuable precisely in these groups.

**Pediatrics:** Neonates and infants have immature renal and hepatic function — gentamicin half-life may exceed 24 hours in premature neonates versus 2 hours in adults; phenytoin protein binding is reduced (higher free fraction); vancomycin clearance correlates with postmenstrual age. Pediatric dosing is weight-based but clearance per kilogram is higher in young children (1–2 mg/kg/h vancomycin versus 0.75 mg/kg/h in adults). Trough and peak monitoring with age-appropriate targets is standard for aminoglycosides and vancomycin in neonates.

**Pregnancy:** Increased plasma volume, increased GFR, and increased hepatic blood flow alter drug clearance — lamotrigine levels fall by up to 70% during pregnancy (requiring dose doubling), levetiracetam levels decline, lithium clearance increases (levels must be monitored closely because toxicity risk rises postpartum when clearance normalizes). Conversely, protein binding changes and placental transfer complicate interpretation. TDM in pregnancy requires trimester-specific targets.

**Elderly:** Reduced muscle mass lowers creatinine production — serum creatinine may appear "normal" while GFR is markedly reduced (pseudo-normal creatinine), causing drug accumulation. Reduced albumin increases free fraction of highly bound drugs. Polypharmacy multiplies interaction risk. Starting doses should be lower; TDM prevents toxicity.

**Critical illness:** Hypoalbuminemia, capillary leak, organ dysfunction, and extracorporeal therapies (CRRT, ECMO) profoundly alter pharmacokinetics. Augmented renal clearance (ARC) in young septic patients increases drug clearance — standard vancomycin and beta-lactam doses may be subtherapeutic. CRRT removes drugs variably depending on membrane and drug properties. TDM is essential in ICU patients receiving narrow-therapeutic-index drugs.

**Obesity:** Vd and CL scale differently with adipose tissue — hydrophilic drugs (aminoglycosides, vancomycin) distribute in lean body weight; lipophilic drugs distribute in total body weight. Dosing based on total body weight overdoses hydrophilic drugs; dosing based on ideal body weight underdoses in severe obesity. Adjusted body weight or pharmacokinetic modeling improves accuracy.

**Burns and trauma:** Massive fluid shifts, increased capillary permeability, and hypermetabolism alter Vd and CL unpredictably; aminoglycoside and vancomycin levels must be monitored frequently during resuscitation.

### 42.14 Vancomycin AUC-guided dosing: the equations in detail

The shift from trough-based to AUC-guided vancomycin dosing deserves mathematical detail because it exemplifies modern TDM practice. The pharmacodynamic target is AUC24/MIC ≥ 400 (assuming MIC = 1 mg/L by broth microdilution), because vancomycin efficacy is best predicted by the 24-hour area under the concentration–time curve rather than by trough or peak alone.

For a patient receiving intermittent infusions, AUC24 per dosing interval (AUCτ) can be estimated from two measured concentrations. The **linear-log trapezoidal method** approximates AUCτ as the sum of a linear trapezoid during the infusion/distribution phase and a log-linear trapezoid during the elimination phase:

AUCτ ≈ Cmax·t_inf/2 + (Cmax − Cmin)/k + Cmin·(τ − t_inf − t′)

where Cmax is the post-distribution peak, Cmin the trough, k the elimination rate constant (k = ln(Cmax/Cmin)/Δt), t_inf the infusion duration, and t′ the time between infusion end and peak sampling. Multiplying AUCτ by the number of doses per 24 hours (24/τ) gives AUC24.

In practice, **Bayesian forecasting** (software such as DoseMeRx, InsightRX, or TDMx) is preferred: the program uses population pharmacokinetic priors (clearance covariates: weight, age, renal function, CRRT status) and updates the estimate with one or two measured levels to produce an individualized posterior model. Bayesian methods outperform first-order equations when only one level is available, when levels are drawn at nonstandard times, or in ARC/CRRT where population models are uncertain.

Practical implications: a trough of 15 mg/L may correspond to AUC24 of 300–600 depending on the patient's half-life — trough alone cannot distinguish adequate from excessive exposure. Nephrotoxicity correlates with AUC24 > 600–700. Targeting AUC24 400–600 (assuming MIC 1) maximizes efficacy while minimizing toxicity. When the measured MIC is >1, the required AUC increases proportionally — an isolate with MIC 2 requires AUC24 ≥ 800, approaching the toxicity threshold, which is one rationale for using alternative agents (daptomycin, linezolid, ceftaroline) for high-MIC MRSA.

### 42.15 Anticoagulant and antiplatelet laboratory monitoring

Beyond the PT/INR and aPTT covered in earlier chapters, laboratory monitoring of anticoagulants and antiplatelet agents illustrates the same pharmacokinetic principles.

**Unfractionated heparin (UFH):** Monitored by aPTT (or anti-Xa activity for precision). Therapeutic aPTT is typically 1.5–2.5× control, but aPTT is confounded by lupus anticoagulant, factor deficiencies, and acute phase reactants. Anti-Xa levels (target 0.3–0.7 IU/mL for therapeutic UFH) are more specific and are preferred in patients with baseline aPTT abnormalities. UFH has saturable, nonlinear clearance by reticuloendothelial cells — at high doses, clearance becomes dose-dependent, complicating nomogram dosing.

**Low-molecular-weight heparins (LMWH):** Predictable pharmacokinetics — routine monitoring not required except in renal failure (CrCl <30), pregnancy, obesity, and pediatrics. Anti-Xa levels (target 0.5–1.0 IU/mL for twice-daily therapeutic dosing, drawn 4 hours post-dose) guide dosing. Protamine partially reverses UFH but only ~60–75% of LMWH anti-Xa activity.

**Direct oral anticoagulants (DOACs):** Dabigatran (direct thrombin inhibitor), rivaroxaban/apixaban/edoxaban (factor Xa inhibitors). Routine monitoring not needed for most patients, but specific assays exist: diluted thrombin time (dTT) and ecarin clotting time (ECT) for dabigatran; anti-Xa assays calibrated for DOACs for the Xa inhibitors. Standard anti-Xa assays do NOT reliably quantify DOACs unless specifically calibrated — a common source of error. DOAC levels matter in overdose, before urgent surgery, in renal failure, extremes of body weight, and drug interactions (P-gp and CYP3A4 modulation).

**Warfarin beyond INR:** INR is a functional assay sensitive to factor VII early and factors X/II later; it does not linearly reflect warfarin concentration. Protein C/S deficiency paradoxically prolongs INR without reflecting anticoagulant effect; lupus anticoagulant can falsely elevate INR. Chromogenic factor X assays and warfarin-specific immunoassays exist but are rarely needed clinically.

**Antiplatelet agents:** Aspirin effect can be assessed by platelet function assays (VerifyNow, PFA-100) — used in cardiology for clopidogrel resistance evaluation but of limited routine laboratory utility. Genetic testing for CYP2C19 loss-of-function alleles predicts clopidogrel nonresponse and guides selection of prasugrel/ticagrelor — a pharmacogenomic application of laboratory medicine.

### 42.16 Blood donor screening and the safety net

The transfusion safety chain begins with donor selection and testing. Donor screening questionnaires exclude risk behaviors; laboratory testing screens each donation for infectious agents:

- **Serologic tests** — antibodies against HIV-1/2, hepatitis B surface antigen and core antibody, hepatitis C antibody, syphilis (RPR/TPPA), West Nile virus, HTLV-I/II. Nucleic acid testing (NAT) detects viral genomes earlier than serology — HIV-1 NAT reduces the window period from ~22 days (serology) to ~7–10 days; HCV NAT similarly. Some jurisdictions mandate NAT for all donations.
- **Bacterial screening** — platelet concentrates are cultured or tested by rapid methods because platelets stored at room temperature for up to 5 days can support bacterial growth; contamination is the leading infectious risk of platelet transfusion.
- **Emerging threats** — Babesia microti (tick-borne, endemic in Northeastern US), Zika virus, chikungunya, dengue, SARS-CoV-2. Pathogen reduction (amotosalen + UVA for platelets/plasma, riboflavin-based systems) inactivates viruses, bacteria, and parasites without harming blood components — increasingly adopted for plasma and platelets.

Donor deferral policies (permanent vs. temporary, risk-based vs. behavioral) are themselves a subject of laboratory and public health policy; nucleic acid screening and pathogen reduction have reduced reliance on donor deferral as the primary safety barrier.

### 42.17 Component modification: making blood fit the patient

Modern transfusion medicine modifies components to reduce risk and improve efficacy:

- **Leukoreduction** — filtration removes >99.9% of white cells; prevents febrile non-hemolytic reactions, HLA alloimmunization, and CMV transmission risk; now standard for most components in many jurisdictions.
- **Irradiation** — gamma or X-ray exposure inactivates donor lymphocytes; prevents transfusion-associated graft-versus-host disease (TA-GVHD); required for: intrauterine transfusions, neonates, hematopoietic stem cell transplant recipients, Hodgkin lymphoma patients, purine analog recipients (fludarabine, cladribine), and HLA-matched products.
- **Washing** — removes plasma, antibodies, cytokines, and metabolites; indicated for: recurrent severe allergic reactions, paroxysmal nocturnal hemoglobinuria (removes complement), hyperkalemia risk in massive transfusion or neonatal exchange.
- **Volume reduction** — concentrates RBCs for neonatal/infant transfusion to limit fluid load.
- **Cryopreservation** — rare blood types stored in glycerol at −80°C for years; requires deglycerolization before transfusion.
- **Pathogen reduction** — as described in §42.16; does not replace donor testing but adds a safety layer.

Each modification adds cost and processing time and can reduce component shelf life; selection must balance benefit against delay and resource use.

### 42.18 Transfusion thresholds and patient blood management

Restrictive transfusion strategies — transfusing only when clinically indicated rather than at fixed hemoglobin triggers — improve outcomes and conserve blood. Landmark trials (TRICC, TRISS) established:

- **ICU patients:** RBC threshold 7 g/dL (versus 10) reduces mortality and complications; 9 g/dL for patients with acute coronary syndrome.
- **Surgical patients:** Threshold 7–8 g/dL for most; higher (8–10) for orthopedic/cardiac surgery depending on comorbidity.
- **GI bleeding:** Threshold 7 g/dL superior to 9 g/dL.
- **Platelets:** Prophylactic threshold 10,000/μL for stable patients without bleeding or procedures; higher thresholds (20,000–50,000) for procedures, fever, sepsis, or bleeding.
- **FFP:** Only for documented coagulopathy (INR >1.5–1.6 with bleeding or before invasive procedure), not for isolated INR elevation without bleeding; massive transfusion protocols use fixed ratios.
- **Cryoprecipitate:** For fibrinogen <100–150 mg/dL with bleeding or before procedures.

**Patient blood management** integrates preoperative anemia optimization (iron, B12, erythropoietin where appropriate), minimizing diagnostic phlebotomy, cell salvage (autologous transfusion of shed blood), and restrictive transfusion — reducing allogeneic exposure and improving outcomes.

### 42.19 Hemovigilance: the reporting loop

Hemovigilance is the systematic surveillance of transfusion adverse events, analogous to pharmacovigilance for drugs. Each serious reaction (AHTR, TRALI, TACO, TA-GVHD, septic transfusion, TTI) is reported to institutional and national systems (FDA MedWatch, SHOT in the UK, hemovigilance modules of blood services). Aggregate data drive safety interventions: e.g., TRALI mitigation through male-donor plasma and HLA antibody screening; bacterial contamination reduction through culture systems and pathogen reduction; TACO reduction through slower transfusion rates and diuretic protocols. The laboratory is central to hemovigilance because reaction investigation begins with serologic and hematologic testing.

### 42.20 Case exercises: TDM and transfusion medicine

**Case 1.** A 72-year-old woman with a prosthetic mitral valve on warfarin presents for elective surgery. INR is 3.8 (target 2.5–3.5). She also takes amiodarone and recently completed a course of ciprofloxacin. Albumin 3.0 g/dL. Questions: What factors contribute to her elevated INR? How should warfarin be managed perioperatively? Answer framework: multiple CYP2C9 inhibitors (amiodarone, ciprofloxacin) plus hypoalbuminemia increase free warfarin; hold warfarin 5 days pre-op, bridge with LMWH if thrombotic risk high, check INR daily, resume post-op when hemostasis secure.

**Case 2.** A trauma patient receives 12 units RBCs, 8 units FFP, and 1 apheresis platelet pack in the first 6 hours. Repeat labs: platelets 45,000, INR 1.6, fibrinogen 90 mg/dL, calcium 6.8 mg/dL (ionized), temperature 35.1°C, pH 7.18. Questions: What is this coagulopathy? What is the management? Answer framework: trauma-induced coagulopathy — dilutional + consumptive + hypothermic + acidotic; continue balanced component therapy, cryoprecipitate or fibrinogen concentrate for fibrinogen <150, calcium replacement for citrate toxicity, rewarming, avoid acidosis.

**Case 3.** A patient develops fever, rigors, and flank pain 30 minutes into a unit of RBCs. Post-transfusion DAT is positive; eluate shows anti-Jk(a). Patient's antibody screen was negative pre-transfusion but history reveals a transfusion 8 years ago. Questions: What reaction is this? How could it have been prevented? Answer framework: delayed hemolytic transfusion reaction due to anamnestic anti-Jk(a) — antibody was undetectable at pretransfusion testing due to low titer, boosted by re-exposure; prevention requires extended antigen matching (Jk(a)-negative units) for patients with history of alloantibodies.

### 42.22 TDM of biologics: therapeutic antibody monitoring

The expansion of monoclonal antibody therapeutics has created a new TDM domain: **therapeutic drug monitoring of biologics**. Drugs such as infliximab, adalimumab, vedolizumab, ustekinumab, and anti-TNF agents exhibit pharmacokinetics fundamentally different from small molecules: large proteins cleared primarily by the reticuloendothelial system (not kidneys), target-mediated drug disposition (TMDD — the drug binds its target, accelerating clearance when target is abundant), and immunogenicity (antidrug antibodies, ADAs, that neutralize the drug and accelerate its clearance).

**Why monitor:** In inflammatory bowel disease, rheumatoid arthritis, psoriasis, and other indications, loss of response often reflects low drug trough levels or ADA formation rather than true pharmacologic failure. Trough level measurement plus ADA testing distinguishes: adequate drug level without ADA (mechanism failure — switch drug class), low level with ADA (immunogenicity — switch to different molecule or add immunosuppressant), adequate level with ADA (neutralizing antibodies — switch). Without TDM, clinicians empirically escalate dose or switch drugs — costly and sometimes harmful.

**Assay methods:** Drug level by ELISA or electrochemiluminescence (bridging assays calibrated to the specific product); ADA detection by bridging immunoassays (drug-antibody complexes may interfere — acid dissociation or competitive ligand binding assays mitigate this). Timing: trough immediately before next dose; interpret against therapeutic thresholds specific to indication (e.g., infliximab trough >5 μg/mL at week 14 predicts remission in Crohn's disease).

**Pharmacokinetic differences from small molecules:** No meaningful renal clearance (dose adjustment rarely needed in renal failure); protein binding essentially complete; half-lives of weeks; subcutaneous vs. intravenous routes have different bioavailability; co-medication with immunosuppressants (methotrexate, azathioprine) reduces ADA formation and improves drug levels.

### 42.23 Pharmacogenomics as a complement to TDM

Pharmacogenomic testing can predict the pharmacokinetic variability that TDM measures after the fact — converting reactive monitoring into proactive dosing. Key examples relevant to laboratory medicine:

- **CYP2C19 and clopidogrel:** Loss-of-function alleles (*2, *3) reduce active metabolite formation → clopidogrel resistance → increased stent thrombosis/cardiac event risk. Guidelines recommend prasugrel or ticagrelor for CYP2C19 poor/intermediate metabolizers undergoing PCI.
- **CYP2D6 and codeine/tramadol:** Poor metabolizers get inadequate analgesia (codeine → morphine conversion impaired); ultrarapid metabolizers risk morphine toxicity. Alternative analgesics recommended.
- **TPMT/NUDT15 and thiopurines:** Deficient thiopurine methyltransferase → life-threatening myelosuppression from standard azathioprine/6-MP doses in IBD/leukemia. Pre-treatment genotyping guides 10-fold dose reduction.
- **HLA-B*57:01 and abacavir; HLA-B*15:02 and carbamazepine:** Genetic screening prevents hypersensitivity reactions.
- **DPYD and fluoropyrimidines:** Dihydropyrimidine dehydrogenase deficiency → fatal 5-FU/capecitabine toxicity.
- **CYP2C9/VKORC1 and warfarin:** Combined genotype-guided dosing algorithms outperform INR-only initiation, though INR monitoring remains essential.

Pharmacogenomics and TDM are complementary: genotype predicts starting dose; TDM verifies achieved exposure and guides adjustment when genotype, organ function, or interactions deviate from prediction.

### 42.24 Supplement, herbal, and dietary interactions in TDM

Nonprescription substances frequently alter drug levels without appearing in medication reconciliation:

- **St. John's wort** — potent CYP3A4 and P-gp inducer; reduces levels of cyclosporine, tacrolimus, warfarin, oral contraceptives, many antiretrovirals; transplant rejection risk from cyclosporine/tacrolimus reduction is a classic case.
- **Grapefruit juice** — CYP3A4 intestinal inhibition; increases levels of simvastatin, cyclosporine, some calcium channel blockers.
- **Vitamin K supplements** — antagonize warfarin; variable intake makes INR unstable.
- **Iron/calcium/magnesium antacids** — chelate fluoroquinolones and tetracyclines, reducing absorption.
- **High-protein diets and creatine supplements** — increase creatinine generation, affecting eGFR-based drug dosing and TDM interpretation.

Laboratories should suspect supplement interactions when drug levels are unexpectedly low or high without an obvious pharmacologic explanation; clinicians should specifically query supplement use during TDM workups.

### 42.25 Toxicology versus TDM: the concentration continuum

The same analytical methods serve two distinct purposes. **TDM** measures concentrations within or near the therapeutic range to optimize therapy; **toxicology** measures concentrations in overdose, poisoning, or abstinence monitoring. The boundary is contextual: a digoxin level of 3 ng/mL is toxic; a vancomycin level of 60 mg/L may be intentional for severe MRSA infection with close monitoring. Toxicology additionally involves: qualitative screens (immunoassays for drugs of abuse with confirmatory GC-MS/LC-MS/MS), postmortem redistribution principles (drug concentrations change after death — peripheral vs. central blood, vitreous humor), chronic exposure biomarkers (carboxyhemoglobin, methemoglobin, heavy metal accumulation in hair/nails), and workplace/anti-doping testing governed by WADA prohibited lists. The laboratory's role in each context differs: TDM supports therapeutic decisions; toxicology often supports medico-legal determinations requiring chain-of-custody, validated cutoff concentrations, and reporting that distinguishes therapeutic from toxic ranges.

### 42.26 Assay harmonization and external quality assessment in TDM

Drug assays are not standardized the way chemistry analytes are increasingly becoming. Two laboratories measuring the same vancomycin trough may report values differing by 10–30% because immunoassays use different antibodies with different cross-reactivity to metabolites and matrix effects. International units exist for some drugs (digoxin, lithium) but most TDM assays report mass concentrations calibrated against in-house or commercial calibrators. Consequences:

- **Therapeutic ranges are assay-specific.** The vancomycin target AUC assumes MIC by broth microdilution; immunoassay bias shifts the effective target.
- **Method comparison matters when changing platforms.** A patient stable on one assay may appear supratherapeutic after a platform switch — re-baseline after method changes.
- **External quality assessment (EQA)** schemes (CAP TDM surveys, UK NEQAS, INSTAND) distribute blinded samples; laboratories must investigate out-of-range results, as EQA performance predicts patient risk. Persistent EQA failure for a drug assay warrants method review or referral to a reference laboratory.
- **Reference measurement procedures** exist for a few drugs (digoxin by LC-MS/MS candidate reference methods); LC-MS/MS generally shows less bias than immunoassays for highly bound or metabolically complex drugs.

Harmonization efforts (e.g., for immunosuppressants, where inter-laboratory variability has caused clinical harm) illustrate how metrological traceability — the same discipline applied to clinical chemistry reference intervals — extends to TDM.

### 42.27 Antimicrobial TDM: beta-lactams and beyond

Although beta-lactam antibiotics classically do not require routine TDM, pharmacokinetic/pharmacodynamic (PK/PD) principles increasingly justify concentration monitoring in critical illness. Beta-lactams exhibit **time-dependent killing** — efficacy correlates with the percentage of the dosing interval that free drug concentration exceeds the MIC (%fT>MIC), not with peak or AUC. In critically ill patients with augmented renal clearance, standard doses may fail to maintain fT>MIC for the entire interval — associated with treatment failure in severe sepsis.

Strategies to optimize beta-lactam PK/PD include: prolonged or continuous infusion (maintaining concentrations above MIC for the full interval), therapeutic drug monitoring (measuring beta-lactam levels by HPLC or immunoassay — available for piperacillin/tazobactam, meropenem, cefepime), and PK/PD-based dosing using population models and Bayesian forecasting. TDM targets differ by organism and severity: bacteriostatic targets (%fT>MIC ~40–50% for cephalosporins, ~30–40% for penicillins) versus maximal killing (%fT>4×MIC or higher for severe infections and immunocompromised hosts).

For other antimicrobials, TDM principles apply variably: fluconazole (concentration-dependent, AUC/MIC target — trough >10–15 μg/mL for serious candidiasis), posaconazole (prophylaxis trough >0.7–1.0 μg/mL), voriconazole (narrow range 1–5.5 μg/mL — hepatotoxicity >5.5, neurotoxicity >5.5; CYP2C19 polymorphism causes 4-fold variability), linezolid (thrombocytopenia risk with prolonged high levels; trough monitoring controversial), daptomycin (AUC-guided, target AUC/MIC ≥666 for S. aureus bacteremia), and colistin (nephrotoxicity limits; plasma colistin monitoring in research settings). Each drug illustrates how the TDM principles of §42.1–42.5 apply across therapeutic classes.

### 42.28 Summary of Part 005

Part 005 covers two specialized areas of laboratory medicine: therapeutic drug monitoring pharmacokinetics (compartment models, clearance, protein binding, drug interactions, specific drug monitoring, assay methods) and transfusion medicine (blood typing, antibody screening, crossmatching, component therapy, hemolytic reactions, special situations, quality management). These chapters demonstrate how laboratory medicine extends beyond diagnosis into therapeutic monitoring and patient safety.

**Domain status:** Parts 001–005 complete (~33,900 words). Remaining for ~75,000-word target: continued expansion of all chapters, additional specialized installments (e.g., molecular diagnostics depth, microbiology protocols, clinical mass spectrometry, POCT protocols), case-based interpretation exercises, glossary, and bibliography.

