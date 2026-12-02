---
title: "DOMAIN 40 — NEPHROLOGY, RHEUMATOLOGY AND CLINICAL IMMUNOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_040/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VIII — Internal Medicine and Medical Specialties"
domain: 40 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_08_internal.md` (not yet authored; structure follows MASTER_BLUEPRINT.md registry and Department VIII scope)"
---
# DOMAIN 40 — NEPHROLOGY, RHEUMATOLOGY AND CLINICAL IMMUNOLOGY

## Treatise on Kidney Disease, Joint and Connective Tissue Disease, and Immune-Mediated Illness

**Department:** VIII — Internal Medicine and Medical Specialties
**Domain:** 40 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_08_internal.md` (not yet authored; structure follows MASTER_BLUEPRINT.md registry and Department VIII scope)

---






## TREATISE — PART 005: DIALYSIS MECHANICS IN DEPTH — HEMODIALYSIS PHYSICS, HEMODIAFILTRATION, ACCESS, INTRADIALYTIC COMPLICATIONS, WATER TREATMENT, AND PERITONEAL DIALYSIS

*This installment expands Chapter 7's dialysis coverage into the quantitative and operational detail needed for nephrology-level reasoning: the physics of diffusive and convective clearance, adequacy metrics, hemodiafiltration variants, dialyzer membrane science, dialysate chemistry, water purification, volume assessment, intradialytic complications, vascular access biology, and the peritoneal dialysis platform in parallel detail.*

### 15. Hemodialysis — the physics of solute and water removal

#### 15.1 The dialyzer and its compartments

A hemodialyzer is a hollow-fiber device containing thousands of semipermeable capillaries. Blood flows through the lumina; dialysate flows counter-currently on the shell side. Three transport processes operate across the membrane:

**Diffusion** — solute moves down its concentration gradient. Small solutes (urea, creatinine, potassium, phosphate, bicarbonate) diffuse rapidly; middle molecules (β2-microglobulin, ~11.8 kDa) diffuse slowly; large molecules (cystatin C, protein-bound solutes) are essentially impermeant. Diffusive clearance is highest for small solutes and depends on: membrane surface area, pore size distribution (sieving/sieving coefficient for each solute), blood flow Qb, dialysate flow Qd, and counter-current flow arrangement. Because blood-side and dialysate-side flows are counter-current, the concentration gradient is maintained along the entire fiber length; co-current flow would allow near-equilibration and collapse of the gradient.

**Convection (ultrafiltration)** — hydrostatic pressure gradient drives bulk water movement across the membrane, carrying solutes with it. Solute removal by convection is proportional to the sieving coefficient (SC): the fraction of plasma solute concentration that equals the ultrafiltrate concentration. SC = 1.0 for urea and creatinine; SC ≈ 0.6–0.8 for β2-microglobulin; SC < 0.2 for albumin and larger proteins. Convection is the dominant mechanism for middle-molecule and protein-bound solute removal — which is why hemodiafiltration outperforms conventional HD for these solutes even though total small-solute clearance is similar.

**Adsorption** — some membranes adsorb proteins and endotoxin onto the fiber surface; this contributes modestly to middle-molecule clearance but is not a design goal (it contributes to membrane fouling).

The quantitative backbone of HD prescription is clearance K, conventionally expressed as **Kt/V** — the dimensionless product of dialyzer urea clearance (K), treatment time (t), and the inverse of urea distribution volume (V). V is estimated from body surface area or anthropometric formulas (the Watson formula uses height, weight, and sex; more accurate V estimates exist but Watson is standard). A conventional target is **single-pool Kt/V ≥ 1.2 per session** for thrice-weekly HD (minimum dose ≥1.0 delivered), and **eKt/V ≥ 1.4–1.6** depending on regimen.

**Clearance calculation in practice:** K is computed from the dialyzer's urea mass transfer coefficient K0A, blood-side flow, dialysate flow, and blood water fraction. The formal relation K = Qb · E, where extraction ratio E depends on K0A/Qb and K0A/Qd, is the standard modeling frame; K0A is the mass transfer coefficient times membrane area, measured in vitro at standard conditions and corrected at the bedside by using delivered (not prescribed) Qb and Qd. Modern machines report delivered Kt/V directly from conductivity-based urea kinetic modeling or from pre/post blood urea nitrogen measurements.

**Why small solutes ≠ adequacy:** Kt/V measures urea removal only. It does not capture middle-molecule clearance (HDF improves this without changing Kt/V), phosphate control, volume status, inflammation, or patient-reported outcomes. Guideline discussions increasingly emphasize that Kt/V is a minimum floor, not a target ceiling — patients meeting Kt/V can still be under-dialyzed symptomatically, and some centers measure middle-molecule markers (β2-microglobulin) or use bioimpedance-derived volume and inflammation metrics alongside adequacy.

#### 15.2 Urea reduction ratio and the pool problem

**Urea Reduction Ratio (URR)** is the simplest adequacy surrogate: URR = (pre-dialysis BUN − post-dialysis BUN) / pre-dialysis BUN, expressed as a percentage. For thrice-weekly treatments, URR ≥65% roughly corresponds to spKt/V ≥1.2. URR is biased by: intradialytic protein catabolism (raises post BUN, lowering URR — patients who eat or are catabolic during dialysis appear under-dialyzed), access recirculation (lowers post BUN artificially, inflating URR), and post-dialysis sampling technique (blood must be drawn after slowing blood flow for 15–30 seconds to avoid cardiopulmonary recirculation artifact).

**Single-pool vs equilibrated Kt/V:** During dialysis, urea is removed from the intravascular space faster than it can be replenished from tissue compartments. When dialysis stops, urea rebounds from the tissue reservoir into blood — post-dialysis BUN sampled immediately overestimates clearance. The **equilibrated Kt/V (eKt/V)** accounts for rebound (~30–60% rebound in the first 15–60 minutes; larger rebound with high-efficiency short treatments and high-flux membranes). Tattersall's formula converts single-pool Kt/V to equilibrated: eKt/V ≈ spKt/V − 0.6·K/V + 0.03 (for arterial access). The clinical consequence: a patient with spKt/V 1.2 may have eKt/V ~1.05 — still under the equilibrated target of ~1.05–1.15. Modern kinetic modeling and extended/slow post-dialysis sampling capture rebound directly.

**Kt/V per week vs per session:** Guideline adequacy is expressed per session for conventional schedules; for schedules other than 3×/week, targets are expressed as **standard Kt/V (stdKt/V)** — the continuous-equivalent weekly dose normalized to a continuous clearance. Peritoneal dialysis adequacy uses **weekly Kt/V** (Kt/V per week summed across exchanges), with targets ≥1.7 for CAPD and ≥1.7–1.8 for APD (see §19).

#### 15.3 Hemodiafiltration — adding convection to diffusion

**Hemodiafiltration (HDF)** combines diffusive dialysis with substantial convective ultrafiltration plus replacement of the ultrafiltrate with substitution fluid (sterile, ultrapure dialysate or physiologic electrolyte solution). The net effect: clearance of middle molecules and protein-bound solutes increases substantially — β2-microglobulin clearance roughly doubles; inflammatory cytokines and some protein-bound toxins clear better; intradialytic hypotension may decrease because ultrafiltration is distributed throughout treatment rather than concentrated at the end.

**HDF types:**

- **Post-dilution HDF** — substitution fluid infused into the venous (return) line after the dialyzer; the full blood water flow is available for convection. Requires adequate blood flow (typically ≥300–350 mL/min) and limits ultrafiltration to ~20–25% of plasma water flow to avoid hemoconcentration that concentrates large solutes against the membrane and causes excessive transmembrane pressure. Post-dilution gives the highest convective clearance.
- **Pre-dilution HDF** — substitution fluid infused before the dialyzer dilutes blood entering it; diffusive clearance of small solutes falls (because plasma concentrations are lower entering the dialyzer) but convection is maintained even at lower blood flows and the dilution protects against excessive hemoconcentration. Effective for patients with poor access flow.
- **Mid-dilution HDF** — substitution infused through a port at the dialyzer inlet, between the blood compartment entrance and fiber bundle; an intermediate profile.

**Online HDF** generates substitution fluid on-line from ultrapure dialysate through additional ultrafiltration membranes (substitution fluid produced in real time from the dialysate loop, avoiding storage bags). Because substitution fluid is derived from dialysate, dialysate must be **ultrapure** — bacterial counts <0.1 CFU/mL and endotoxin <0.03 EU/mL (ISO 13959 / AAMI RD52 standards). Online HDF delivers the highest convective doses (substitution volumes 15–25 L per session, or >20 L for high-dose HDF) and is the dominant HDF form in Europe and Japan; it requires machines with ultrafiltration-controlled generation loops and is less common in the US where bagged substitution fluid is used (cost and infrastructure).

**Evidence position:** The HDF literature (ESHOL, Turkish HDF study, CONTRAST, FRENCHIE) shows associations between high-dose HDF and reduced all-cause/cardiovascular mortality in some analyses, with the clearest benefit at higher convective volumes; CONTRAST (low-dose online HDF vs HD) was neutral for its primary endpoint. Guidelines acknowledge HDF as an option for middle-molecule clearance and possibly better hemodynamic tolerance, but the evidence for hard outcomes at standard convective doses remains debated — this is an area where practice varies and evidence is evolving.

#### 15.4 Dialyzer membrane science

**Membrane materials:**

- **Cellulose-based (unmodified cuprophane, cellulose acetate):** hydrophilic, low biocompatibility — activate complement (C3a/C5a), cause leukopenia in the first hour of dialysis, generate reactive oxygen species. Complement activation is clinically relevant early in dialysis (transient neutropenia ~20–40% at 30–60 min, recovering by end of session) but is largely historical since high-flux membranes displaced them.
- **Cellulose triacetate:** modified cellulose with improved biocompatibility, still hydrophilic, intermediate flux.
- **Synthetic high-flux membranes — polysulfone (PSU), polyethersulfone (PES), polyamide (PA), polymethylmethacrylate (PMMA):** hydrophobic or amphiphilic, high-flux (larger pores permitting middle-molecule transport), much better biocompatibility — minimal complement activation, preserved leukocyte function, better biocompatibility scores in vitro and in vivo. Most modern dialyzers are synthetic high-flux.

**High-flux vs low-flux:** High-flux membranes have larger pore size and higher ultrafiltration coefficient — they clear middle molecules (β2-microglobulin) better and are required for HDF. High-flux membranes also permit backfiltration (reverse ultrafiltration) in regions of the dialyzer where transmembrane pressure goes negative — a theoretical channel for endotoxin transfer from dialysate to blood, which is why dialysate quality standards exist regardless of membrane.

**Pore size vs sieving:** The sieving coefficient spectrum is membrane-specific: urea SC ≈1.0, creatinine ≈1.0, β2-microglobulin 0.6–0.8 depending on membrane, albumin 0.02–0.05. Membranes with tighter pores (more selective) reduce albumin loss during HDF; more open membranes clear β2-microglobulin better but risk albumin loss at high substitution rates. Albumin sieving of 0.02–0.03 is acceptable; sustained albumin loss contributes to hypoalbuminemia in high-dose HDF.

**Biocompatibility beyond complement:** Membrane material influences platelet activation, coagulation cascade activation, leukocyte margination, oxidative stress, and cytokine generation. Synthetic high-flux membranes are associated with lower inflammatory markers and possibly better long-term outcomes than cellulose, though outcome differences are confounded by era of use.

**Membrane fouling and performance decay:** Protein adsorption onto fiber surfaces reduces effective clearance during a session — this is why a dialyzer delivers less clearance at minute 240 than minute 30 for the same blood flow; K0A-based prescriptions assume fresh-membrane performance and delivered Kt/V is lower than nominal.

#### 15.5 Dialyzer reprocessing and reuse

Dialyzer reuse — cleaning and sterilizing a dialyzer for subsequent sessions by the same patient — was common in the US through the 1990s–2000s to reduce cost. Modern practice is predominantly **single-use**; reuse requires performance testing (urea clearance verification against labeled K0A, typically requiring ≥90% of original clearance) and formalin or peracetic acid/heat disinfection. Reuse introduced infection risk from inadequate disinfection, reduced middle-molecule clearance as membranes degraded, and is now rare outside specific cost-constrained settings. Reprocessing for multiple patients (central reprocessing services) is essentially obsolete in high-income settings.

#### 15.6 Dialysate composition

Modern dialysate is bicarbonate-based. Key constituents and rationale:

- **Bicarbonate (HCO3−, typically 32–35 mmol/L, machine-adjustable):** corrects metabolic acidosis. Acetate-based dialysate (historical, 35–40 mmol/L acetate) was abandoned because acetate metabolism caused vasodilation, hypotension, nausea, headaches, and cardiac depression; acetate is now essentially absent (<2 mmol/L). Bicarbonate-based dialysate requires careful calcium handling because bicarbonate precipitation with Ca2+/Mg2+ must be prevented — concentrates are acidified or prepared in two parts.
- **Calcium (typically 1.25, 1.5, or 1.75 mmol/L):** dialysate calcium is a gradient tool. Low dialysate calcium (1.25 mmol/L) promotes calcium removal and is favored in patients with vascular calcification/hypercalcemia/hyperparathyroidism; higher (1.75) prevents hypocalcemia and adynamic bone issues in patients needing calcium retention. Calcium balance is also affected by calcium-free vs calcium-based phosphate binders and vitamin D sterols.
- **Potassium (typically 2.0 mmol/L, or K-free):** gradient-based K removal; K-free dialysate (0 mmol/L) used for severe hyperkalemia but risks rapid K shifts and arrhythmia; standard 2 mmol/L balances removal and stability. Individualized K dialysate (3 mmol/L) for patients prone to hypokalemia or arrhythmia.
- **Magnesium (typically 0.5–0.75 mmol/L):** modern dialysate contains magnesium (0.5 or 0.75 mmol/L); Mg-free dialysate used for hypermagnesemia. Mg is increasingly recognized as protective against vascular calcification; low-Mg dialysate may promote calcification.
- **Sodium (typically 136–140 mmol/L, profiling available):** see sodium modeling below.
- **Glucose:** standard dialysate is glucose-free; some low-glucose formulations exist for diabetic patients but are uncommon.
- **Chloride:** dialysate chloride ~98–110 mmol/L; high dialysate chloride contributes to acidosis and possibly cardiovascular effects.

**Sodium modeling / sodium profiling:** Because intradialytic sodium removal contributes to thirst, interdialytic weight gain, and intradialytic hypotension, machines can vary dialysate sodium during treatment — higher early (140–145 mmol/L) to maintain osmotic gradient and prevent hypotension, lower late (135–138) to enhance sodium removal and reduce thirst. The physiology is complex: sodium removal during dialysis drives thirst and interdialytic weight gain; higher dialysate sodium preserves hemodynamic stability but increases sodium loading. Profiling aims to optimize the balance. Conductivity monitoring tracks dialysate sodium/conductivity in real time and can flag proportioning errors.

**Temperature:** Cool dialysate (35.5–36°C vs blood temperature 37°C) improves hemodynamic tolerance — reduces core temperature, decreases vasodilation, improves cardiac contractility and vascular resistance, reducing intradialytic hypotension. Standard practice increasingly uses 35.5–36°C dialysate or blood temperature monitoring modules.

**Ultrafiltration control:** Modern machines control ultrafiltration rate precisely — linear or curved profiles (higher early, lower late, or tailored to patient tolerance). Ultrafiltration rate is expressed mL/h and as mL/kg/h; rates exceeding ~13 mL/kg/h are associated with higher intradialytic hypotension and mortality risk; individualized ultrafiltration modeling based on blood volume monitoring (BVM) adjusts rate to hematocrit-derived blood volume changes.

#### 15.7 Dialysate water quality and treatment

Dialysate is made from treated water meeting strict chemical and microbiological standards — the water treatment chain is a patient-safety-critical system.

**AAMI/ISO standards:** AAMI RD52 and ISO 23500 (hemodialysis water) define maximum contaminant levels: aluminum ≤0.01 mg/L, chloramine ≤0.1 mg/L, copper ≤0.1 mg/L, fluoride ≤0.2 mg/L, lead ≤0.005 mg/L, nitrate ≤2 mg/L (as N), sulfate ≤100 mg/L, zinc ≤0.1 mg/L, bacteria <200 CFU/mL (action level), endotoxin <2 EU/mL for standard dialysate; ultrapure dialysate (required for online HDF and recommended for all patients) demands <0.1 CFU/mL and <0.03 EU/mL. ISO 13959 specifies ultrapure dialysate. These limits exist because dialysate contaminants cross the membrane (especially backfiltration through high-flux membranes) and because pyrogen reactions can occur even without overt infection.

**Treatment train:**

1. **Sediment/particulate filter** — removes rust, sand, large particles.
2. **Carbon filter** — removes chlorine, chloramine, organics; chloramine must be removed because it causes hemolysis and methemoglobinemia.
3. **Water softener** — removes Ca2+/Mg2+ to protect downstream membranes; regenerated with NaCl brine (requires monitoring to prevent NaCl breakthrough).
4. **Reverse osmosis (RO)** — the core barrier; removes 95–99% of dissolved solids, bacteria, endotoxin, most pyrogens; produces product water meeting most chemical standards; monitored by conductivity and rejection percentage.
5. **Deionization (DI) / electrodeionization (EDI)** — mixed-bed ion exchange or EDI polishes RO permeate to ultra-low conductivity (<1 µS/cm); often placed after RO to achieve ultrapure water.
6. **Ultrafiltration (UF) membrane)** — final bacteria/endotoxin barrier in high-purity loops.
7. **UV sterilization** — supplementary bacterial control; UV does not remove endotoxin and does not replace filtration.
8. **Distribution loop** — continuous recirculation to prevent stagnation; loop materials (PVC, stainless) must be validated for leaching; dead legs and low-flow periods promote biofilm.

**Monitoring and validation:** Water testing includes chemical panels (aluminum quarterly, full panel semiannually per CMS/AAMI), microbiological cultures (monthly to quarterly), endotoxin assays, conductivity, and system sanitization logs. Disinfection uses heat (hot water sanitization of loop and machines), chemical (peracetic acid, sodium hypochlorite), or ozone treatment. Validation is a documented process: installation qualification, operational qualification, performance qualification — with ongoing monitoring. CMS Conditions for Coverage require water treatment systems meeting AAMI standards with documented testing.

### 16. Hemodialysis — volume assessment, intradialytic complications, and access

#### 16.1 Volume status and dry weight

**Dry weight** is the post-dialysis weight at which the patient is euvolemic — historically defined clinically (absence of edema, orthostatic tolerance, normal BP) and notoriously imprecise. Modern assessment integrates:

- **Bioimpedance spectroscopy (BIS)** — measures tissue resistance/reactance to estimate extracellular water (ECW) and total body water; BIS-derived ECW/TCW ratio identifies overhydration (ECW/TBW >~0.39–0.40 suggests fluid overload). BIS is used to individualize ultrafiltration targets and detect subclinical overhydration.
- **Lung ultrasound (LUS)** — B-line count (comet-tail artifacts) estimates extravascular lung water; ≥3 B-lines per field in multiple zones suggests pulmonary congestion; increasingly used for volume assessment and decongestion guidance.
- **IVC ultrasound** — collapsibility index predicts volume responsiveness; IVC diameter <21 mm with >50% collapse suggests euvolemia/hypovolemia; dilated non-collapsing IVC suggests hypervolemia (though in ESRD chronic IVC dilation reduces reliability).
- **Clinical signs** — edema, jugular venous pressure, orthostatic symptoms, interdialytic weight gain pattern.
- **Cardiac biomarkers** — NT-proBNP elevated in volume overload but confounded by cardiac disease and residual renal function.

**Interdialytic weight gain (IDWG)** — typically 2–4 kg between sessions; excessive IDWG (>5% body weight) drives aggressive ultrafiltration and intradialytic hypotension; IDWG reflects sodium and water intake, residual urine output, and dialysate sodium removal. Managing IDWG combines dietary sodium restriction, dialysate sodium profiling, and ultrafiltration rate optimization.

#### 16.2 Intradialytic hypotension (IDH)

IDH — systolic BP drop ≥20 mmHg or mean arterial pressure <65–70 mmHg requiring intervention — is the most common intradialytic complication (~20–30% of sessions). Mechanisms: excessive ultrafiltration rate relative to refilling capacity, impaired cardiovascular reserve (diastolic dysfunction, autonomic neuropathy), high-efficiency dialysis, high dialysate temperature, hypovolemia at start, meals during dialysis (splanchnic pooling), and medications (antihypertensives before dialysis, nitrates).

**Prevention strategies:**

- **Ultrafiltration profiling** — lower UF rate early, higher later; or start dialysis below dry weight and tolerate slightly higher dry weight.
- **Sodium modeling/profiling** — higher early dialysate sodium maintains osmotic gradient and refilling; though evidence for outcome benefit is mixed, symptomatic IDH reduction is commonly observed.
- **Cool dialysate (35.5–36°C)** — improves vascular tone and cardiac function; standard preventive measure.
- **Midodrine** — α1-agonist prodrug (vasoconstrictor); 5–10 mg 30–60 min pre-dialysis for refractory IDH; evidence supports symptomatic benefit though long-term outcome data are limited.
- **Bicarbonate correction** — acidosis correction improves cardiac contractility; ensure adequate dialysate bicarbonate.
- **Ultrafiltration rate limits** — keep UF <~10–13 mL/kg/h where possible; extend treatment time if needed.
- **Avoid pre-dialysis hypotensive medications**; schedule antihypertensives appropriately.
- **Food during dialysis** — small meals may help in malnourished patients but can worsen hypotension in susceptible patients.

**Management:** Stop or reduce ultrafiltration, place patient supine/Trendelenburg, administer isotonic saline (100–250 mL boluses), consider midodrine or other vasopressors for refractory cases, reduce blood pump speed, shorten treatment if severe. Frequent IDH is associated with increased mortality, cardiac stunning (repetitive myocardial ischemia during dialysis), and accelerated loss of residual renal function.

#### 16.3 Other intradialytic complications

- **Intradialytic cramps** — painful muscle cramps typically in legs/abdomen late in treatment; associated with rapid ultrafiltration, low sodium dialysate, low serum sodium. Management: reduce UF rate, raise dialysate sodium, hypertonic saline or glucose infusion for severe cases, ensure adequate sodium intake.
- **Intradialytic hypertension** — paradoxical BP rise during or immediately after dialysis; mechanisms include fluid removal triggering renin-angiotensin activation, sympathetic overactivity, dialysate sodium loading, erythropoietin, and pre-existing hypertension. Management: review dry weight (may be set too low), sodium profiling, antihypertensive timing.
- **Intradialytic arrhythmias** — most common during dialysis, especially with rapid K shifts, hypocalcemia, hypoxemia (apnea/hypopnea during sleep in HD patients), electrolyte fluxes, and underlying cardiac disease. Ventricular arrhythmias carry the highest risk; monitoring includes pre/post K, Ca, Mg; consider potassium-free or K-adjusted dialysate in high-risk patients.
- **Intradialytic ischemia/myocardial stunning** — rapid ultrafiltration reduces coronary perfusion; repetitive stunning contributes to long-term cardiac damage. Ultrafiltration rate control and cool dialysate mitigate.
- **Dialysis disequilibrium syndrome (DDS)** — rare, seen in severely uremic patients (high BUN) especially first treatments or in children/AKI-on-HD; rapid osmotic shifts cause cerebral edema → headache, nausea, seizures, coma. Prevention: initial short, low-efficiency treatments with low blood flow; gradual BUN reduction.
- **First-use syndrome** — acute hypersensitivity reaction to dialyzer (new membrane materials, residual sterilants like ethylene oxide); presents with urticaria, bronchospasm, hypotension within first minutes. Management: stop dialysis, supportive care; premedication (antihistamines, steroids) for at-risk patients.
- **Pyrogen reactions** — fever, chills, hypotension from endotoxin-contaminated dialysate or water; prevention via ultrapure water standards; treatment: stop dialysis, cultures, antibiotics if indicated.
- **Air embolism** — air entry via venous access; rare with modern machines (air detectors) but possible during line disconnection or access manipulation; presents with sudden dyspnea, chest pain, cardiovascular collapse; management: clamp venous line, place patient left lateral decubitus/Trendelenburg, 100% O2, hyperbaric oxygen if available.
- **Hemolysis** — from kinked blood lines, excessive negative venous pressure, incorrect dialysate temperature, or chemical contamination; presents with back pain, chest pain, dark urine; management: stop dialysis, check lines, transfuse if severe.

#### 16.4 Vascular access — types, complications, surveillance

**Access hierarchy:** AV fistula (AVF) > arteriovenous graft (AVG) > tunneled catheter > non-tunneled catheter. Fistula-first remains the standard because AVF has lowest infection and thrombosis rates, longest patency, and best outcomes. Fistulas require 6–12 weeks maturation before use.

**AVF complications:**

- **Steal syndrome** — distal ischemia from excessive shunt flow diverting arterial blood from the hand; presents with cool, painful, pale hand; graded by severity; severe cases need access revision/ligation or distal revascularization (DRIL procedure).
- **Aneurysm** — repeated puncture site dilation; usually benign but risk of rupture/infection; managed with buttonhole technique, access rotation, surgical revision for large/symptomatic.
- **Stenosis** — most common AVF failure mechanism; usually juxta-anastomotic (outflow) or cephalic arch; detected by access flow surveillance; treated with angioplasty ± surgical revision.
- **Thrombosis** — often secondary to stenosis; early thrombectomy + angioplasty can salvage; recurrent thrombosis prompts access revision or alternative access.
- **Infection** — less common than grafts/catheters but serious; presents with erythema, warmth, purulence at puncture sites or along vein; may require antibiotics and surgical debridement.
- **High-flow cardiac consequences** — very high flow AVFs (>1.5–2 L/min) contribute to high-output heart failure; may require flow reduction procedures.
- **Cephalic arch stenosis, accessory vein stenosis, central venous stenosis** — anatomic variants affecting patency.

**AVG complications:** infection (higher than AVF due to foreign material), pseudoaneurysm (from repeated puncture), thrombosis (often at venous anastomosis), steal syndrome, seroma, intimal hyperplasia at anastomoses.

**Catheter complications:**

- **Infection** — exit-site infection, tunnel infection, bacteremia; tunneled catheters have lower infection than non-tunneled but still significant; prevention: sterile insertion, chlorhexidine-impregnated dressings, exit-site care with chlorhexidine/mupirocin, antibiotic lock for recurrent bacteremia.
- **Thrombosis** — catheter tip or fibrin sheath occluding flow; managed with thrombolytic (tPA) instillation or catheter exchange.
- **Fibrin sheath** — fibrin deposition along catheter surface creating a one-way valve; causes poor aspiration/inflow; diagnosed by inability to aspirate with normal injection; treated with thrombolysis or exchange.
- **Central venous stenosis** — catheter-induced intimal injury causing SVC/subclavian stenosis; can compromise future AVF creation; prevention: minimize catheter use, prefer right internal jugular/subclavian over subclavian for long-term.
- **Recirculation** — dialyzed blood returning to dialyzer inflow via collateral veins or reversed flow; reduces effective clearance; diagnosed by urea-based recirculation test (>10–15% abnormal); corrected by reversing needles or fixing access.
- **Malposition, kinking, pinch-off syndrome** (subclavian catheters), air embolism at insertion.

**Access surveillance:** Regular monitoring — physical exam (thrill, bruit, arm elevation/augmentation tests), access flow measurement (ultrasound dilution or Transonic), venous pressure monitoring during dialysis, recirculation testing. Stenosis ≥50% with flow <600 mL/min or progressive decline triggers intervention before thrombosis. The goal: intervene on stenosis while the access is still patent (pre-emptive angioplasty), not after thrombosis.

### 17. Peritoneal dialysis — mechanics in depth

Peritoneal dialysis uses the peritoneum as the dialytic membrane — a biological, living membrane that offers unique transport properties and unique complications.

#### 17.1 Transport mechanisms across the peritoneum

Three processes operate simultaneously during a PD exchange:

**Diffusion** — small solutes (urea, creatinine, electrolytes) move down their concentration gradient from blood (peritoneal capillaries) to dialysate across the peritoneal membrane. Diffusion is fast for small solutes and slow for large/middle molecules; the peritoneal membrane's effective surface area is ~1–2 m² (vs ~1.5–2 m² for a dialyzer), but transport is slower because the membrane is thicker and less permeable than synthetic dialyzer membranes.

**Osmotic ultrafiltration** — dialysate contains osmotic agents (dextrose historically, icodextrin for long dwells) that create an oncotic gradient drawing water from peritoneal capillaries into the dialysate. Ultrafiltration rate depends on: osmotic agent concentration (1.36%, 2.27%, 3.86% dextrose — corresponding to ~1.5%, 2.5%, 4.25% glucose historically), membrane transport status, dwell time, and peritoneal absorption. Glucose is absorbed across the membrane during the dwell, dissipating the osmotic gradient over time — this is why long dwells with dextrose lose ultrafiltration and can even cause net fluid absorption (negative UF).

**Convection (solvent drag)** — water movement carries solutes across; for small solutes convection adds to diffusion, for larger solutes convection is the dominant removal mechanism (peritoneal convection is less efficient than HDF convection because peritoneal membrane sieving coefficients for middle molecules are lower).

**The peritoneal equilibration test (PET)** classifies membrane transport status: after a 4-hour 2.27%/3.86% dextrose dwell, dialysate-to-plasma (D/P) ratios for urea, creatinine, and glucose define four categories:

- **High transporter** — rapid solute equilibration (D/P urea >0.81), rapid glucose absorption, poor ultrafiltration on long dwells; best suited to short frequent exchanges (APD with short cycles).
- **High-average transporter** — intermediate; most common.
- **Low-average transporter** — slower equilibration.
- **Low transporter** — slowest solute equilibration, best ultrafiltration preservation on long dwells; may need longer dwells or higher dextrose for UF.

Transport status is determined by effective peritoneal surface area, vascular density, membrane thickness, and aquaporin-mediated free water transport. It is relatively stable over time but can change with peritonitis episodes (membrane damage → faster transport → UF failure) and with time on PD.

#### 17.2 PD solutions — osmotic agents and buffer systems

**Dextrose-based solutions** — traditional PD fluids contain 1.36%, 2.27%, or 3.86% dextrose monohydrate (historically labeled 1.5%, 2.5%, 4.25%). Dextrose provides the osmotic gradient for ultrafiltration. Chronic glucose exposure causes metabolic harm: hyperglycemia risk, weight gain, hypertriglyceridemia, advanced glycation end-product formation, peritoneal membrane damage (fibrosis, angiogenesis, vasculopathy → transport changes and UF failure). This "glucose toxicity" drives the development of glucose-sparing strategies.

**Icodextrin** — a glucose polymer (starch-derived) absorbed slowly via lymphatics rather than rapidly via peritoneum; maintains colloid osmotic pressure over 8–16 hour dwells. Used for the long dwell (overnight in CAPD, last dwell in APD) — particularly valuable in high transporters where dextrose ultrafiltration fails on long dwells. Provides sustained UF with minimal glucose exposure. Contraindicated/cautioned in patients with severe hepatic impairment (icodextrin metabolites interfere with glucose monitoring — falsely elevated readings on some glucometers using GDH-PQQ method).

**Amino acid solutions** — 1.1% amino acid PD fluid provides osmotic activity plus nutritional protein; used as one exchange for malnourished patients or to reduce glucose exposure; may increase BUN (amino acids metabolized to urea) requiring dialysis adequacy monitoring.

**Bicarbonate-based solutions** — modern PD fluids use bicarbonate/lactate buffer systems rather than lactate alone; pH ~5.5–6.0 (still acidic — biocompatibility improved but not perfect); neutral pH solutions (7.0) exist in some markets but are less common.

**Biocompatible solutions** — newer formulations (neutral pH, low GDP — glucose degradation products, low glucose, alternative osmotic agents) aim to reduce peritoneal membrane damage and metabolic harm. GDPs form during heat sterilization of dextrose-containing fluids and drive peritoneal fibrosis/angiogenesis; low-GDP solutions are standard in many regions.

#### 17.3 PD modalities and prescription

- **CAPD (continuous ambulatory peritoneal dialysis)** — manual exchanges 3–5 times daily, each ~2–3 L dwell 4–6 hours; gravity in/out; patient or caregiver performs exchanges; no machine needed.
- **APD (automated peritoneal dialysis)** — cycler performs exchanges overnight while patient sleeps; dry day or one manual daytime dwell; most common PD modality in developed countries; allows more exchanges with shorter dwells; programmable tidal/optimized cycles.
- **CCPD (continuous cycling peritoneal dialysis)** — historical term for nocturnal cycler exchanges plus daytime dwell; essentially APD.
- **IPD (intermittent peritoneal dialysis)** — infrequent exchanges (historical, largely obsolete).
- **TPD (tidal peritoneal dialysis)** — retains residual volume in peritoneum, exchanges partial volumes; used for UF problems or patient comfort.

**Prescription elements:** number of exchanges/day (CAPD 3–5, APD 4–8 cycles), dwell times, solution concentrations (dextrose strength per exchange), icodextrin for long dwell, total daily volume (typically 8–12 L), and adequacy targets (weekly Kt/V urea ≥1.7, creatinine clearance; residual renal function must be preserved — urine output is a major determinant of PD adequacy and survival).

#### 17.4 PD adequacy and residual renal function

PD adequacy is measured by **weekly Kt/V urea** (sum of peritoneal + renal Kt/V across a week) and **weekly creatinine clearance** (peritoneal + renal). Targets: weekly Kt/V ≥1.7 (some centers target ≥1.8–2.0 with residual function), creatinine clearance ≥50 L/week/1.73m² historically but now less emphasized since Kt/V is preferred. Residual renal function contributes disproportionately to clearance — preserving it (through adequate dialysis, avoidance of nephrotoxins, possibly RASi/diuretics, avoidance of over-ultrafiltration) extends technique survival. Measuring residual function requires timed urine collection — challenging in PD but essential for adequate prescription.

#### 17.5 PD complications — infection

**Peritonitis** is the most serious PD complication — infection/inflammation of the peritoneum, typically from touch contamination or transmigration of gut organisms. Diagnosis: cloudy effluent, ≥100 WBC/µL (or >50% PMN) in dialysate, positive culture ideally. ISPD guidelines define:

- **Relapsing** — same organism within 4 weeks of completing treatment.
- **Recurrent** — same organism within 4 weeks of treatment completion but after a ≥2-week antibiotic-free interval.
- **Repeat** — same organism >4 weeks later.
- **Refractory** — failure to respond after 5 days of appropriate antibiotics.
- **Catheter-related** — tunnel or exit-site infection present concurrently.

**Empiric treatment** (ISPD 2022): cover Gram-positive (vancomycin or cefazolin) and Gram-negative (ceftazidime or cefepime or aminoglycoside); intraperitoneal administration preferred (rapid high local concentration); duration typically 2–3 weeks for Gram-positive, 3 weeks for Gram-negative; adjust to culture sensitivities. **Fungal peritonitis** requires antifungal therapy (usually catheter removal plus fluconazole or echinocandin); **polymicrobial** or **enteric** peritonitis raises concern for bowel perforation → urgent evaluation, often catheter removal. **Catheter removal indications:** refractory peritonitis, fungal peritonitis, persistent exit-site/tunnel infection unresponsive to antibiotics, recurrent peritonitis with same organism, peritonitis with bowel leak/perforation.

**Organisms:** Gram-positive (~50–60%): Staphylococcus epidermidis (touch contamination, often catheter-related), S. aureus (exit-site/tunnel, more severe, often requires catheter removal); Gram-negative (~15–20%): Pseudomonas aeruginosa (associated with water contamination, often exit-site infection → catheter removal), E. coli, Klebsiella; fungal (~5%): Candida; polymicrobial/enteric: bowel source concern.

**Exit-site infection** — erythema/purulence at catheter exit; treat with topical mupirocin or oral antibiotics for mild; culture-directed. **Tunnel infection** — erythema/tenderness along subcutaneous tunnel; requires systemic antibiotics and often catheter removal; associated with S. aureus/Pseudomonas.

**Prevention:** sterile connection technique, hand hygiene, exit-site care with chlorhexidine or povidone-iodine, prophylactic antibiotics at insertion, avoiding catheter trauma, patient education, possibly prophylactic antibiotics for procedures (ISPD recommends prophylaxis for invasive procedures and dental work in some cases), and avoiding constipation (reduces bacterial translocation).

**Outcomes:** Peritonitis increases technique failure, hospitalization, mortality; recurrent/refractory episodes accelerate membrane damage and UF failure. Fungal peritonitis carries high mortality and almost always requires catheter removal.

#### 17.6 PD membrane failure and long-term complications

- **Ultrafiltration failure** — inability to achieve net fluid removal despite hypertonic exchanges; causes: fast transport status (rapid glucose absorption), aquaporin dysfunction, increased lymphatic absorption, membrane fibrosis/sclerosis; management: icodextrin, shortened dwells, APD optimization, sometimes transfer to HD.
- **Encapsulating peritoneal sclerosis (EPS)** — rare, devastating complication of long-term PD (typically >5 years, high glucose exposure); peritoneal membrane fibrosis and encapsulation of bowel loops → bowel obstruction, malnutrition, high mortality; prevention: minimizing glucose exposure, considering transfer to HD after long PD vintage; treatment: nutritional support, sometimes surgical enterolysis, immunosuppression (tamoxifen, corticosteroids) with limited evidence.
- **Hernias** — increased intra-abdominal pressure from dialysate volumes → umbilical, inguinal, incisional hernias; manage with smaller volumes, APD, surgical repair if symptomatic.
- **Dialysate leaks** — from catheter site, genital (pleuroperitoneal, peritoneal-pleural) → hydrothorax; diagnosed by dialysate glucose in pleural fluid; manage with reduced dwell volumes, sometimes catheter repositioning.
- **Omental wrap/migration** — omentum wraps catheter tip → poor drainage, UF failure; managed with catheter repositioning or laparoscopic omentopexy.
- **Catheter malfunction** — obstruction from fibrin, constipation (rectal catheter pressure), omental wrap; managed with catheter flush, laxatives, repositioning.
- **Glucose exposure consequences** — weight gain, hypertriglyceridemia, insulin resistance, peritoneal membrane damage; mitigated by biocompatible solutions, icodextrin, amino acids, reduced glucose concentrations, possibly newer osmotic agents.
- **Protein losses** — peritoneal protein loss (5–15 g/day, higher in high transporters) contributes to hypoalbuminemia and malnutrition; manage with adequate protein intake (1.2–1.3 g/kg/day recommended in PD) and possibly amino acid solutions.

#### 17.7 PD patient selection and outcomes vs HD

**PD-favorable factors:** preserved residual renal function, motivated/capable patient or caregiver, good home environment, limited vascular access options, desire for home therapy, some pediatric/young patients, certain occupations. **HD-favorable factors:** severe malnutrition/protein losses, high transport status with UF failure, extensive prior abdominal surgery, severe cognitive impairment without caregiver, inability to perform exchanges.

**Outcomes comparison (PD vs HD):** Early PD survival may be better (preserves residual renal function, better early volume control); long-term HD may have better technique survival (PD technique failure accumulates); PD has higher peritonitis-related hospitalization but lower cardiovascular event rates in some analyses; quality of life often similar or better on PD for suitable patients (home flexibility); PD costs may be lower or comparable depending on system; patient preference strongly favors home-based PD for many; PD preserves residual renal function longer (important for survival and transplant candidacy); transplantation outcomes are similar regardless of modality — PD patients may transplant with residual function intact (urgent transplant still works on PD).

---

### 18. Dialysis dose across schedules — incremental, frequent, and home HD

Conventional thrice-weekly HD is not the only schedule; dose adequacy must be re-expressed for each regimen.

**Incremental hemodialysis** — start with twice-weekly HD in patients with substantial residual renal function (urine output >500–1000 mL/day or significant residual Kt/V contribution); monitor residual renal function closely (timed urine collections every 1–3 months) and increase to thrice-weekly when residual function declines or clinical parameters worsen. Rationale: preserves residual renal function longer (less frequent dialysis → less hemodynamic insult and possibly slower decline), improves quality of life, and reduces treatment burden. Risks: under-dialysis if residual function is overestimated or declines rapidly; requires careful monitoring.

**Short daily HD (5–6×/week, ~2–2.5 hours)** — frequent, shorter treatments; lower ultrafiltration rate per session (better hemodynamic tolerance), better volume control, possibly better middle-molecule clearance, possibly better blood pressure control; requires significant infrastructure commitment.

**Nocturnal HD** — 6–8 hours overnight, 3–6 nights/week; very gentle ultrafiltration rates, excellent volume and solute clearance; associated with improved blood pressure, reduced left ventricular hypertrophy progression, better phosphate control, and possibly improved survival/quality of life in observational studies; most feasible at home or in dedicated units.

**Kt/V targets by schedule:**

- Conventional 3×/week: spKt/V ≥1.2/session or eKt/V ≥1.05–1.15.
- 2×/week incremental: target combined (dialysis + residual) weekly stdKt/V ≥2.0.
- Daily/nocturnal: stdKt/V ≥2.0 weekly.

**stdKt/V (standard Kt/V)** — the continuous-equivalent weekly clearance normalized to a continuous clearance of V; used when schedules deviate from 3×/week; Leypoldt's formula converts intermittent schedules to stdKt/V. For PD, weekly Kt/V directly serves this purpose.

**Prescription worked example — CAPD:** 4 exchanges of 2.5 L, dwell times 4/4/6/8 hours, using 2.27% dextrose for 3 exchanges + icodextrin for long dwell; PET shows high-average transporter; weekly Kt/V measured at 1.85; residual urine 400 mL/day contributing renal Kt/V 0.3; target achieved → maintain prescription, recheck adequacy in 3–6 months or if clinical status changes.

**Prescription worked example — APD:** 5 cycles overnight (2.0–2.5 L, 2–4 hour dwells, varying dextrose 1.36–3.86%) + dry day or one 2.0 L icodextrin daytime dwell; high transporter → short cycles optimize UF; weekly Kt/V 1.9.

**Monitoring schedule for dialysis adequacy:** Kt/V/URR monthly for HD (more frequent if access or prescription changes); monthly for PD; residual renal function (urine volume + timed collection) every 1–3 months especially in incremental HD and PD; clinical assessment of symptoms, volume status, nutrition at every visit.

### 19. Dialysis access planning and the access lifecycle

**Pre-dialysis access planning:** Ideally, vascular access is created 6–12 months before dialysis initiation (fistula maturation time). The "right access, right patient, right time" principle: AVF creation in the non-dominant arm, preserve veins (avoid venipuncture, IVs in potential access arm), early nephrology referral for advanced CKD (GFR <30 mL/min). Access planning considers life expectancy (catheter may be appropriate for limited prognosis), patient preference, anatomy (vessel mapping by ultrasound), and comorbidities (diabetes, obesity, prior surgeries affect outcomes).

**The access lifecycle:** creation → maturation (6–12 weeks for AVF) → surveillance (physical exam + flow monitoring) → intervention (angioplasty, thrombectomy, revision) → abandonment (thrombosis, infection, failure) → alternative access creation. Each access has finite lifespan; preserving future access sites is critical — central venous stenosis from catheters can compromise ipsilateral AVF creation.

**Access flow surveillance thresholds:** AVF flow <600 mL/min or >25% decline over 4 months → consider intervention; AVG flow <600–800 mL/min similar; venous pressure >150–200 mmHg during dialysis suggests outflow stenosis; recirculation >10–15% suggests access dysfunction.

**Interventions:** percutaneous transluminal angioplasty (PTA) for stenosis, surgical revision (patch angioplasty, bypass) for complex lesions, thrombectomy for acute thrombosis, DRIL (distal revascularization-interval ligation) for steal syndrome, access banding for high-flow AVF.

**Catheter insertion technique:** ultrasound-guided, sterile technique, right internal jugular preferred for tunneled catheters (lowest stenosis risk), subclavian acceptable for non-tunneled short-term, avoid subclavian for long-term (high stenosis risk); tunneled catheters have Dacron cuff for tissue ingrowth (infection barrier, fixation); tip position at cavoatrial junction.

**Catheter care:** exit-site care 2–3×/week with chlorhexidine or povidone-iodine; sterile dressing changes; no routine prophylactic antibiotics (except specific protocols); catheter locking with heparin/citrate or antibiotic locks for recurrent bacteremia; avoid unnecessary blood draws and infusions through dialysis catheters.

### 20. Water treatment — detailed component specifications and monitoring

**Component specifications:**

- **Sediment filter:** 5–20 µm nominal; removes particulates that foul downstream components; monitored by pressure differential.
- **Carbon filter:** granular activated carbon; removes chlorine (free and combined), chloramine, organics, some heavy metals; bed depth and contact time critical; breakthrough monitored by chlorine/chloramine testing; carbon exhaustion is a common failure mode — must have redundant beds or monitor closely.
- **Water softener:** ion exchange resin (Na+ for Ca2+/Mg2+); regenerates with NaCl brine; prevents Ca/Mg scaling on RO membrane; monitors include hardness testing of product water and brine concentration; softener exhaustion → Ca/Mg breakthrough → RO fouling.
- **Reverse osmosis:** spiral-wound thin-film composite membrane; removes 95–99% dissolved solids; two-pass systems achieve higher purity; monitored by conductivity (product <10 µS/cm typical), rejection rate, permeate flow; RO membrane fouling/scaling requires periodic cleaning (citric acid, EDTA) and replacement.
- **Deionization/EDI:** mixed-bed ion exchange (cation + anion resins) or electrodeionization (continuous resin regeneration by electric current); produces ultra-low conductivity (<1 µS/cm) water; DI resins exhaust → breakthrough → conductivity spike → must monitor and regenerate/replace; EDI is increasingly preferred over DI for continuous operation without regeneration downtime.
- **Ultrafiltration membrane:** hollow-fiber UF; final barrier for bacteria/endotoxin; produces ultrapure water for online HDF and is the last step before distribution.
- **UV sterilization:** 254 nm germicidal; supplementary bacterial control; does not remove endotoxin or dead bacteria products; positioned after final filtration for maximum effectiveness.
- **Distribution loop:** continuous recirculation at 1.5–3× peak flow; materials: PVC, stainless steel, or validated plastics; loop sanitization (heat or chemical) on schedule; dead legs minimized; flow maintained 24/7 to prevent biofilm.

**Monitoring schedule:**

- **Continuous:** conductivity, pressure, flow, temperature of product water; machine-level dialysate conductivity.
- **Daily:** visual inspection of equipment, logs.
- **Monthly:** microbiological cultures, endotoxin (for ultrapure systems), chlorine/chloramine.
- **Quarterly:** aluminum, full chemical panel, system sanitization validation.
- **Semiannually:** full chemical panel per AAMI/ISO.
- **Annually:** system validation/requalification, membrane integrity testing.

**Failure modes and consequences:** carbon breakthrough → chloramine → hemolysis/methemoglobinemia; softener exhaustion → RO scaling → reduced rejection → chemical contamination; RO failure → broad chemical contamination; DI exhaustion → ionic contamination; biofilm in loop → endotoxin → pyrogen reactions; inadequate sanitization → bacterial endotoxin → pyrogen reactions.

### Tables for Part 005

**Table A — HDF types comparison:**

| Feature | Post-dilution | Pre-dilution | Mid-dilution | Online HDF |
|---|---|---|---|---|
| Substitution point | After dialyzer | Before dialyzer | Mid-dialyzer | On-line from dialysate |
| Requires | Adequate Qb | Any Qb | Moderate Qb | Ultrapure dialysate |
| Convective clearance | Highest | Moderate | Intermediate | Highest |
| Diffusive clearance | Preserved | Reduced | Intermediate | Preserved |
| Hemoconcentration risk | Higher | Lower | Intermediate | Depends |
| Typical substitution | 15–25 L | 15–20 L | 15–20 L | 15–25 L |

**Table B — Dialysate composition reference:**

| Component | Standard | Range/Options | Clinical role |
|---|---|---|---|
| Bicarbonate | 32–35 mmol/L | 28–40 | Acidosis correction |
| Calcium | 1.5 mmol/L | 1.25–1.75 | Gradient Ca removal/retention |
| Potassium | 2.0 mmol/L | 0–3 | K removal control |
| Magnesium | 0.5–0.75 mmol/L | 0–1.0 | Mg balance |
| Sodium | 136–140 | 135–145 profiled | Volume/Na management |
| Glucose | 0 | 0–200 mg/dL | Rarely used |
| Chloride | ~100 | varies | Acidosis contribution |

**Table C — Access complications comparison:**

| Access type | Infection risk | Thrombosis | Other key complications |
|---|---|---|---|
| AVF | Lowest | Moderate | Steal, aneurysm, stenosis |
| AVG | Moderate | Higher | Pseudoaneurysm, seroma, intimal hyperplasia |
| Tunneled catheter | Moderate | Moderate | Fibrin sheath, SVC stenosis, bacteremia |
| Non-tunneled catheter | Highest | Higher | Short-term use only |

**Table D — PD transport status and prescription:**

| Transport status | D/P urea (4h) | UF on long dwell | Best regimen |
|---|---|---|---|
| High | >0.81 | Poor (rapid glucose absorption) | Short frequent APD cycles |
| High-average | 0.65–0.81 | Moderate | APD or CAPD |
| Low-average | 0.50–0.65 | Good | CAPD or APD |
| Low | <0.50 | Best | Long dwells, lower dextrose |

*Part 005 complete. Domain 40 cumulative: ~31,000 words. Remaining: rheumatology CTD deepening (Part 006 in progress), Ch 10–11 nephrology special populations, Ch 24 synthesis, glossary, bibliography.*
