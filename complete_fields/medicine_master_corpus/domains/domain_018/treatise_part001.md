---
title: "DOMAIN 18 — CARDIOVASCULAR AND HEMODYNAMIC PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_018/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 18 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 18)"
---
# DOMAIN 18 — CARDIOVASCULAR AND HEMODYNAMIC PHYSIOLOGY

## Treatise on the Heart, Vessels, Blood and the Circulation of the Body

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 18 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 18)

---






## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation |
|----|-------|-----------|
| 0 | Domain charter, scope, method and notation | 2,500 |
| 1 | The cardiovascular system as an integrated pump and conduit | 4,000 |
| 2 | Cardiac muscle physiology: excitation–contraction coupling and the Frank–Starling mechanism | 6,000 |
| 3 | The cardiac cycle, pressure–volume relations and cardiac work | 6,000 |
| 4 | Cardiac electrophysiology: action potentials, conduction system and the ECG | 5,500 |
| 5 | Hemodynamic principles: pressure, flow, resistance, compliance and Ohm's-law analogs | 5,500 |
| 6 | Blood: composition, rheology, hemostasis and fibrinolysis | 6,000 |
| 7 | Vascular function: wall structure, endothelium, smooth muscle and autoregulation | 6,000 |
| 8 | Blood pressure regulation: neural, hormonal, renal and volume mechanisms | 6,000 |
| 9 | The microcirculation: exchange, Starling forces and lymphatic return | 5,000 |
| 10 | Regulation of cardiac output: preload, afterload and contractility | 5,000 |
| 11 | Distribution of cardiac output and the regional circulations | 4,500 |
| 12 | Exercise and environmental hemodynamics | 4,500 |
| 13 | Shock: hypovolemic, cardiogenic, distributive and obstructive states | 5,500 |
| 14 | Heart failure: pathophysiology, classification and maladaptive remodeling | 6,000 |
| 15 | Arrhythmia mechanisms and their hemodynamic consequences | 4,500 |
| 16 | Valvular heart disease: hemodynamics of stenosis and regurgitation | 4,500 |
| 17 | Congenital heart disease: physiology of shunts, obstructions and single ventricles | 4,000 |
| 18 | Clinical hemodynamic monitoring and derived indices | 4,500 |
| 19 | Cardiovascular disease states: hypertension, ischemia and vascular disorders | 4,000 |
| 20 | Fetal, neonatal and aging cardiovascular physiology | 3,000 |
| 21 | Synthesis: the circulation as a controlled system | 2,500 |
| | **Total** | **~91,000 core + extensions to ~75–90k published** |

*Note on allocation:* the blueprint (department_04_physiology.md, Domain 18) specifies 15 chapters totaling ~71,000 words plus ~4,000 words of extensions (fetal/neonatal ~2,000; aging ~1,000; exercise ~1,000). This treatise reorganizes that material into 22 chapters for finer granularity, merging the blueprint's electrophysiology, diagnostics and pharmacology content into physiology-focused chapters while preserving every required subject. Final published total will be held near the blueprint's ~75,000 words; the table above shows planned depth.

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–9 (PARTIAL)

### 0.1 Domain charter

This domain treats the function of the heart, blood vessels and blood: how the heart generates pressure and flow, how the vascular tree distributes and regulates that flow, how blood itself is composed and regulated, and how the entire system responds to changing demands and pathological insults. It sits at the integrative apex of human physiology: every organ's function depends on the perfusion this system delivers, and virtually every disease process — from sepsis to cancer — leaves a hemodynamic signature.

Cardiovascular physiology occupies a distinctive methodological position in the corpus. It is simultaneously:

- **A mechanics discipline** — the circulation is a pump, a network of elastic tubes, a fluid, and a set of valves; its analysis requires pressure–flow–resistance relations, compliance, and conservation laws.
- **An electrical discipline** — cardiac contraction is triggered by propagating electrical waves through specialized tissue, making arrhythmia a fundamentally hemodynamic phenomenon.
- **A chemistry discipline** — endothelial signaling, neurohormonal regulation, coagulation and metabolism are molecular events with system-level consequences.
- **A control-systems discipline** — blood pressure, cardiac output and regional perfusion are defended by layered feedback loops operating over milliseconds to days.

The governing epistemic rule of this domain: *every statement is quantitative where possible*. Cardiovascular physiology is unusually amenable to numbers — pressures in mmHg, flows in L/min, resistances in dyn·s·cm⁻⁵ or Wood units, compliances in mL/mmHg — and clinical medicine inherits this quantification. Where the blueprint and the literature disagree, or where values vary with body size, posture and measurement method, the variation is stated rather than hidden.

Scope boundaries: this domain covers normal physiology and the physiological mechanisms of disease (pathophysiology). Detailed disease taxonomy, pharmacotherapy and device therapy belong to clinical domains; this treatise treats drugs and devices only insofar as they reveal mechanism. Cardiac anatomy is assumed from Domain 11/12 material.

### 0.2 Notation and conventions

Throughout: pressures in mmHg (1 mmHg ≈ 133.3 Pa), flows in L/min, cardiac output denoted **CO** or **Q**, pressures subscripted by site (RA, RV, PA, LA, LV, Ao), and the hydraulic analogy to Ohm's law stated as **ΔP = Q × R** (or Q = ΔP/R), with resistance R = 8ηL/πr⁴ (Poiseuille) governing arteriolar flow. All resting values refer to a 70-kg adult at rest, supine unless stated: heart rate ~70/min, stroke volume ~70 mL, cardiac output ~5.0 L/min, mean arterial pressure ~93 mmHg (MAP ≈ DBP + ⅓ pulse pressure ≈ 93 mmHg for 120/80).

### 0.3 The state of the art and open problems

Modern cardiovascular physiology rests on a century of cumulative evidence — Frank's ventricular function curves (1895), Starling's law of the heart (1918), Wiggers' cardiac cycle diagram (1915), Bayliss & Starling's pressure–volume work, and the pressure–volume loop formalism of Suga and Sagawa (1970s). Open problems include: the molecular basis of length-dependent activation (Frank–Starling at the sarcomere level), the mechanisms of heart failure with preserved ejection fraction, the drivers of vascular stiffness in aging, and the translation of population hemodynamic targets to individual patients. Each chapter marks its evidence base and its uncertainties explicitly.

---

## CHAPTER 1 — THE CARDIOVASCULAR SYSTEM AS AN INTEGRATED PUMP AND CONDUIT

### 1.1 Overview

The cardiovascular system is a closed loop — except for the pulmonary circuit's gas exchange — in which a muscular pump drives a cellular fluid through a branching conduit lined by a signaling endothelium. Its mass is ~5 kg (heart ~300 g, blood ~5 L, vessel wall the remainder), yet it services every cell in the body within seconds. This chapter establishes the system's quantitative organization before subsequent chapters dissect each element.

### 1.2 The pump

The heart is two pumps in series within one organ. The right heart (RA → RV → pulmonary artery) receives systemic venous return at near-zero pressure and ejects it into the pulmonary circuit at mean pulmonary arterial pressure (mPAP) of ~15 mmHg (range 10–20). The left heart (LA → LV → aorta) receives pulmonary venous return and ejects into the systemic circuit at aortic pressure ~120/80 mmHg. Because the two ventricles contract simultaneously, the system functions as a dual pump with matched but distinct pressure regimes: the right ventricle generates only ~25% of the pressure the left ventricle does, reflecting the low resistance of the pulmonary circuit.

### 1.3 The conduit

Vessel categories by structure and function:

| Segment | Function | Typical pressures (mmHg) | Notes |
|---------|----------|---------------------------|-------|
| Aorta / large arteries | Windkessel: store systolic output, deliver steady flow | 120/80 | ~5% of cross-sectional area |
| Arterioles (10–100 µm) | Resistance vessels; distribute flow | ~40–20 mean | Site of ~60–70% of total peripheral resistance |
| Capillaries | Exchange | ~30 arteriolar → ~15 venular | Wall = one endothelial cell |
| Venules / veins | Collect and capacitance | ~15 → 0 (CVP) | Veins hold ~60–70% of blood volume |
| vena cava / right atrium | Return | 0–4 | Central venous pressure (CVP) |

The cross-sectional area of the circulation expands ~1000-fold from aorta to capillaries and contracts again toward the vena cava; flow velocity is inversely proportional (continuity equation, Q = A·v). This geometry is why capillary transit time (~1–3 s) permits diffusion exchange while aortic velocity (~40 cm/s) does not.

### 1.4 Blood as the transported medium

Blood is a suspension — ~45% formed elements (hematocrit; ~99% erythrocytes) in ~55% plasma — carrying oxygen (hemoglobin-bound), CO₂, nutrients, hormones, heat and waste. Its non-Newtonian rheology (shear-thinning, Fahraeus–Lindqvist effect in microvessels) becomes relevant in Chapter 5. Total blood volume is ~70 mL/kg (~5 L in a 70-kg adult), distributed ~75% in the venous/systemic capacitance side and ~25% arterial/pulmonary.

### 1.5 The system as a regulated whole

Three feedback domains keep the pump and conduit matched: (1) **local autoregulation** of each organ's flow (myogenic and metabolic, seconds); (2) **baroreflex** control of arterial pressure (seconds–minutes, neural); (3) **volume/pressure-natriuresis** control of body fluid and long-term pressure (hours–days, renal/hormonal). Failure of matching produces the disease states catalogued in Chapters 13–16.

### 1.6 Quantitative system overview

At rest the numbers form a coherent picture: CO 5.0 L/min = SV 70 mL × HR 70/min. Mean arterial pressure ≈ CO × total peripheral resistance (TPR): 93 mmHg ≈ 5.0 L/min × ~18.5 mmHg·min/L (≈1,240 dyn·s·cm⁻⁵). The same CO traverses the pulmonary circuit at ~15 mmHg mean because pulmonary vascular resistance is only ~1/8 of systemic. Oxygen delivery = CO × arterial O₂ content (~200 mL/L) ≈ 1000 mL O₂/min; resting extraction ~25% (mixed venous O₂ saturation ~75%). These relationships — not the heart alone — define cardiovascular adequacy.

### 1.7 Clinical correlates

Understanding the pump/conduit as one system explains classic bedside phenomena: why heart failure produces both low forward flow (hypoperfusion) and backward congestion (elevated venous pressures); why hemorrhage first lowers CVP before blood pressure; why the jugular venous pressure estimates right atrial pressure. Each will be developed quantitatively in later chapters.

---

## CHAPTER 2 — CARDIAC MUSCLE PHYSIOLOGY: EXCITATION–CONTRACTION COUPLING AND THE FRANK–STARLING MECHANISM

### 2.1 Cardiac muscle as an electrically excitable syncytium

Cardiac muscle differs from skeletal muscle in four ways decisive for physiology: (1) automaticity — pacemaker cells generate their own action potentials; (2) syncytial contraction — gap-junction (connexin-43) coupling makes atrial muscle and ventricular muscle functional syncytia, with the fibrous skeleton and AV node providing the only normal electrical delay; (3) a prolonged action potential (~200–300 ms ventricular) with a plateau phase that prevents tetany and keeps the ventricle refractory throughout systole; (4) dependence on extracellular Ca²⁺ for contraction (EC-coupling), making contractility calcium-sensitive and therefore pharmacologically tunable.

### 2.2 The ventricular action potential

Phase 0: fast Na⁺ influx (upstroke ~100–500 V/s). Phase 1: transient K⁺/Cl⁻ efflux (brief repolarization notch). Phase 2 (plateau): balance of inward L-type Ca²⁺ current (ICa,L) and delayed rectifier K⁺ currents (IKr, IKs) — duration set by Ca²⁺ influx, which is why catecholamines and digitalis act here. Phase 3: K⁺ efflux repolarizes; phase 4: stable resting potential near −90 mV maintained by IK1.

Pacemaker (SA/AV nodal) cells have a fundamentally different AP: no fast Na⁺ current; slow Ca²⁺-mediated upstroke; diastolic depolarization driven by If (funny current, HCN channels), ICa,T, and decay of IK — the mechanism underlying automaticity and heart-rate control (Chapter 4).

### 2.3 Excitation–contraction coupling (ECC)

The canonical sequence: AP depolarizes the T-tubule membrane → L-type Ca²⁺ channels open → Ca²⁺ influx triggers Ca²⁺-induced Ca²⁺ release from the sarcoplasmic reticulum via ryanodine receptors (RyR2) → cytosolic Ca²⁺ rises from ~0.1 µM to ~1–2 µM → Ca²⁺ binds troponin C → tropomyosin shift exposes actin sites → cross-bridge cycling and contraction → SERCA2a reuptake (assisted by phospholamban regulation) and Na⁺/Ca²⁺ exchanger (NCX) extrude Ca²⁺ → relaxation.

Three features make cardiac ECC distinct: (1) **Ca²⁺-induced Ca²⁺ release** amplifies a small trigger into a large SR release — gain of ~4–6; (2) the SR holds ~70% of releasable Ca²⁺, so SERCA function is rate-limiting at high heart rates; (3) the same Ca²⁺ that activates contraction also activates calcineurin/NFAT and CaMKII pathways driving hypertrophic remodeling — ECC and remodeling are mechanistically coupled.

### 2.4 Force–frequency and the length–tension relation

Isolated cardiac muscle obeys a length–tension curve: active force peaks at sarcomere length ~2.2 µm (optimal thick–thin filament overlap); overstretch reduces force (descending limb), unlike skeletal muscle. In the intact heart this translates to the **Frank–Starling mechanism** (below). Separately, increasing stimulation frequency raises force (treppe/staircase) up to ~150–180/min via increased Ca²⁺ loading — clinically relevant as "force-frequency" augmentation, distinct from sympathetic effects.

### 2.5 The Frank–Starling mechanism

Starling's law ("the energy of contraction is a function of the length of the muscle fiber") states that within physiological limits, the heart pumps what it receives: increased end-diastolic volume (EDV/venous return) stretches sarcomeres, increasing Ca²⁺ sensitivity of troponin C and optimizing cross-bridge geometry, raising stroke volume so that output matches input.

Mechanistically, length-dependent activation involves: (a) reduced interfilament spacing at longer sarcomere lengths, increasing Ca²⁺ sensitivity; (b) titin-based passive tension; (c) stretch-activated channels and integrin/integrin-linked signaling. The result is the **ventricular function curve** — stroke volume (or SV index) rises with filling pressure up to a plateau at LVEDP ~15–25 mmHg, then falls (overstretch/failure).

Quantitatively, in a normal heart SV rises ~1 mL per ~2–3 mmHg rise in LVEDP over the operating range — the curve is steep near the origin and flattens at high filling. The Frank–Starling mechanism is the primary **beat-to-beat matching** mechanism between venous return and output; it is why the circulation can tolerate transient imbalances without pressure collapse.

### 2.6 Contractility (inotropy) and its indices

Contractility is the intrinsic, load-independent ability to generate force — the y-intercept of the Starling curve. It is increased by sympathetic stimulation (β₁-receptor → Gs → adenylyl cyclase → cAMP → PKA → phosphorylates L-type Ca²⁺ channels, phospholamban, troponin I, myosin-binding protein C), digitalis (Na⁺/K⁺-ATPase inhibition → ↑intracellular Na⁺ → ↓NCX extrusion → ↑Ca²⁺), and Ca²⁺ sensitizers; decreased by acidosis, hypoxia, β-blockade, and failing myocardium. Clinically, contractility is indexed by ejection fraction (EF = SV/EDV), end-systolic elastance (Ees), and dP/dt.

### 2.7 Cardiac muscle energetics

Cardiac work per beat ≈ pressure × volume ejected (stroke work) plus kinetic terms; myocardial oxygen consumption (MVO₂) is driven mainly by wall stress (∝ pressure × radius / thickness, Laplace's law), heart rate, and contractility — but *not* by external work efficiency alone. Cardiac efficiency is only ~20–25%: most MVO₂ funds electromechanical coupling and Ca²⁺ cycling. This explains why increased heart rate or contractility raises oxygen demand disproportionately — the basis of ischemic risk during tachycardia or inotropes (Chapter 19).

### 2.8 Clinical correlates

- **Length-dependent activation failure** contributes to the inability of the failing heart to augment output with exercise.
- **Force–frequency** explains why severe tachycardia (>150/min) reduces filling time and output despite rising contractility.
- **Ca²⁺-dependence** is why hypocalcemia reduces contractility (and why calcium-channel blockers are negative inotropes) and why digoxin's narrow therapeutic window reflects narrow cytosolic Ca²⁺ control.
- The **descent of the Starling curve in failure** (flattened, right-shifted) underlies the hemodynamics of heart failure (Chapter 14).

---

## CHAPTER 3 — THE CARDIAC CYCLE, PRESSURE–VOLUME RELATIONS AND CARDIAC WORK

### 3.1 The Wiggers cycle

The cardiac cycle organizes mechanical and electrical events into repeating phases. For the left heart at rest (HR ~70/min, cycle length ~0.86 s):

| Phase | LV pressure (mmHg) | Events |
|-------|--------------------|--------|
| Atrial systole | 5–12 | Atrial contraction tops off LV filling (~15–25% of SV, more at high HR) |
| Isovolumetric contraction | 8 → ~80 | AV valves close (S1); all valves closed; pressure rises at constant volume |
| Rapid ejection | 80 → ~120 | Aortic valve opens when LV > aortic (~80); fast ejection (~70% of SV) |
| Reduced ejection | 120 → ~100 | Aortic valve closes at dicrotic notch (S2) when LV < aortic |
| Isovolumetric relaxation | ~100 → ~8 | All valves closed; rapid pressure fall |
| Rapid filling | ~8 → ~8 | MV opens; suction filling (early rapid filling wave) |
| Diastasis | ~8 | Slow filling; pressure equilibrates LA≈LV |
| Atrial systole | 5–12 | "a" wave contribution |

Right heart pressures are ~5–25 mmHg across the same phases — the entire RV cycle operates below 25 mmHg because pulmonary resistance is low.

### 3.2 The pressure–volume (PV) loop

The PV loop is the cardiac cycle's most compact quantitative representation. Axes: LV volume (mL) vs. LV pressure (mmHg). Four segments:

- **Diastolic filling curve** (EDPVR, end-diastolic pressure–volume relation): exponential — compliance falls as volume rises; LVEDP 5–12 mmHg at EDV ~120 mL.
- **Isovolumetric contraction** (vertical upstroke at EDV).
- **Systolic ejection**: pressure rises to peak ~120 mmHg then falls; volume falls from EDV ~120 to ESV ~50 mL; the upper-right corner traces the end-systolic pressure–volume relation (ESPVR), the load-independent measure of contractility (slope = Ees, normally ~1.5–2.5 mmHg/mL).
- **Isovolumetric relaxation + diastolic filling** (horizontal return at low pressure).

Loop area = stroke work per beat (pressure × volume ≈ 1.0–1.3 J at rest; ≈ 5–8 J/min at CO 5 L/min against MAP ~93 mmHg). The loop's width (SV) and height (pressure) decompose cardiac output determinants; its position shifts with preload (right/left along EDPVR), afterload (slope of ESPVR intersection with arterial load), and contractility (ESPVR slope/position).

### 3.3 Preload, afterload, contractility — the PV-loop grammar

- **Preload** ≈ LVEDV (or LVEDP via EDPVR): end-diastolic stretch. Increased venous return shifts the loop right; decreased preload shrinks SV along the Frank–Starling curve.
- **Afterload** ≈ aortic pressure / arterial elastance: the opposition the ventricle must overcome to eject. Increased afterload lowers SV and raises ESV (loop moves up the ESPVR to a higher end-systolic volume) and raises MVO₂.
- **Contractility** = ESPVR slope/intercept: inotropy rotates the ESPVR counterclockwise; the loop's height and width increase at any given filling.

These three determinants, plus heart rate, fully determine cardiac output: CO = HR × SV, and SV is set by the intersection of the Frank–Starling relation and the arterial load. This is the analytical skeleton for Chapter 10 and for every hemodynamic state in Part 002.

### 3.4 Heart sounds and clinical correlates

S1 (AV valve closure + onset of isovolumetric contraction) and S2 (semilunar closure + dicrotic notch) bracket systole; S3/S4 reflect early/late diastolic filling. Murmurs are pressure gradients across abnormal valves — laminar flow becomes turbulent when velocity exceeds a critical Reynolds number or when a stenotic orifice forces high velocity. The physiology of murmurs is treated with valvular disease (Chapter 16); here it suffices that murmurs are *hemodynamic* phenomena — audible consequences of altered pressure–flow relations.

### 3.5 Cardiac work, efficiency and coronary supply–demand

Stroke work = ∫P dV over ejection ≈ MAP × SV ≈ 93 mmHg × 70 mL ≈ 8.7 J? — correctly, ≈ 1.1 J per beat (93 mmHg ≈ 12.4 kPa; 12.4 kPa × 0.070 L = 0.87 J), ~60 J/min at 70/min. Cardiac efficiency ≈ external work / MVO₂ ≈ 20–25%. Coronary blood flow (~250 mL/min at rest, ~4–5% of CO) is delivered mainly in diastole (LV intramural vessels compressed during systole) at a driving pressure of aortic diastolic pressure (~80 mmHg) minus right atrial pressure; flow autoregulates across perfusion pressures ~60–130 mmHg. The supply–demand balance — demand driven by wall stress, HR, contractility; supply by diastolic pressure gradient — is the core of ischemic pathophysiology (Chapter 19).

### 3.6 Remodeling

Chronic changes in loading (pressure overload → concentric hypertrophy; volume overload → eccentric hypertrophy) or injury (infarction → scar + dilation) shift the PV loop's operating range. Remodeling is initially compensatory (normalizing wall stress via Laplace's law: σ ∝ PR/2h) but eventually maladaptive — the substrate of heart failure (Chapter 14).

---

## CHAPTER 4 — CARDIAC ELECTROPHYSIOLOGY

### 4.1 Automaticity and the pacemaker hierarchy

The heart's electrical activity is self-generated. The SA node (right atrial wall, ~60–100/min intrinsic) normally dominates by fastest diastolic depolarization; the AV node (~40–60/min) and Purkinje/ventricular escape foci (~20–40/min) are latent pacemakers suppressed by overdrive suppression — the basis of subsidiary rhythms when higher centers fail.

Pacemaker AP: slow diastolic depolarization (phase 4) driven by If (HCN-channel Na⁺/K⁺ inward current, activated by hyperpolarization and sympathetic stimulation via cAMP), T-type Ca²⁺ channels, and decaying K⁺ conductance. Sympathetic stimulation raises rate (and contractility); vagal stimulation slows SA node and, critically, prolongs AV nodal conduction — the physiological basis of the PR interval's rate-dependence.

### 4.2 The conduction system

SA node → atrial myocardium (rapid, Bachmann's bundle interatrial conduction) → AV node (slow, ~0.1 m/s; provides the obligatory ~0.1 s delay enabling atrial emptying) → His bundle → bundle branches → Purkinje network (fastest, ~2–4 m/s) → ventricular myocardium apex-to-base (endocardium-to-epicardium). Conduction velocities: atrial ~0.5–1 m/s, AV node ~0.05 m/s, Purkinje ~4 m/s.

### 4.3 The ECG as a hemodynamic instrument

The ECG records the summed extracellular currents of depolarization/repolarization:

- **P wave**: atrial depolarization (onset of atrial systole).
- **PR interval** (120–200 ms): AV nodal delay — the electrical correlate of atrial–ventricular mechanical synchrony.
- **QRS** (<120 ms): ventricular depolarization; direction/magnitude encode axis and hypertrophy.
- **QT interval**: ventricular depolarization + repolarization; corrected QT (QTc) flags repolarization vulnerability to torsades.

Intervals matter hemodynamically: PR prolongation delays ventricular filling contribution of atrial contraction; QRS widening (bundle branch block) desynchronizes contraction, reducing SV and promoting mitral regurgitation; AF abolishes atrial transport, reducing CO ~10–20% (more at high HR when diastasis filling is lost).

### 4.4 Reentry, triggered activity and automaticity — arrhythmia mechanisms

Three mechanisms generate arrhythmias: (1) **reentry** — a unidirectional conduction block plus slowed conduction creates a circulating wavefront; requires substrate (scar, fibrosis) and a trigger (premature beat); the mechanism of most VT/VF. (2) **Triggered activity** — early afterdepolarizations (EADs, phase 2/3, prolonged repolarization, e.g., long QT) and delayed afterdepolarizations (DADs, phase 4 Ca²⁺ overload, digoxin toxicity) cause pause-dependent or rate-dependent beats. (3) **Abnormal automaticity** — enhanced phase-4 slope or ectopic foci (digoxin-induced delayed afterdepolarizations, ischemic tissue).

Antiarrhythmic drugs map to these mechanisms via the Vaughan Williams classes (Chapter 15 details clinical correlations). Hemodynamic consequence is universal: any arrhythmia that compromises diastolic filling time, AV synchrony, or ventricular coordination reduces stroke volume — the bridge from electrophysiology to hemodynamics developed in Chapters 13–15.

### 4.5 Clinical correlates

- **Heart block** (AV nodal disease) prolongs PR or dissociates atria from ventricles; hemodynamic impact scales with loss of atrial contribution and escape-rhythm rate.
- **Atrial fibrillation**: loss of atrial kick + irregular RR intervals → variable filling → variable SV (pulse deficit); the most common sustained arrhythmia.
- **Ventricular tachycardia/fibrillation**: loss of coordinated ejection → CO collapses within seconds; VF is cardiac arrest.

---

## CHAPTER 5 — HEMODYNAMIC PRINCIPLES: PRESSURE, FLOW, RESISTANCE, COMPLIANCE

### 5.1 Definitions and units

- **Pressure**: force per unit area; in the circulation measured as the height of a fluid column → mmHg. Distinguish **pressure** (driving force), **flow** (volume per time, L/min), and **velocity** (distance per time, cm/s; Q = A·v).
- **Resistance** (R): opposition to flow, R = ΔP/Q. Systemic vascular resistance SVR = (MAP − CVP)/CO ≈ 93 mmHg / 5.0 L/min ≈ 18.6 mmHg·min/L = ~1,240 dyn·s·cm⁻⁵. Pulmonary vascular resistance PVR ≈ (mPAP − PAWP)/CO ≈ (15−8)/5 ≈ 1.4 mmHg·min/L (~90 dyn·s·cm⁻⁵) — roughly 1/13 of systemic.
- **Compliance** (C): ΔV/ΔP — vessel distensibility. Venous compliance is ~20× arterial; veins are the capacitance reservoir.
- **Impedance**: frequency-dependent opposition (relevant to pulsatile flow and wave reflection).

### 5.2 Ohm's law analog

The hemodynamic Ohm's law is **Q = ΔP/R** — identical in form to electrical I = V/R. MAP = CO × SVR + CVP (CVP ≈ 0–4 mmHg usually neglected). This single equation organizes clinical reasoning: low MAP can arise from low CO (pump failure), high SVR (vasoconstriction), or both; high MAP from high CO (hyperdynamic states: sepsis early, thyrotoxicosis, AV fistula) or high SVR (hypertension). The equation is exact only for steady flow through rigid tubes; pulsatility and compliance modify it (wave reflection, Windkessel).

### 5.3 Poiseuille's law and its limits

For laminar flow in a rigid tube: **Q = π·ΔP·r⁴ / (8·η·L)** — flow is proportional to the *fourth power* of radius and inversely to viscosity η and length. Consequences: arteriolar radius changes of 10% alter flow ~46%; viscosity matters (hematocrit, plasma proteins); the law fails in vivo because vessels are distensible, flow is pulsatile, and the microcirculation has low Reynolds number where Fahraeus–Lindqvist and cell–vessel interactions dominate. Poiseuille remains the conceptual basis for why arterioles — short, numerous, muscular — are the resistance vessels.

### 5.4 Arterial pressure: systolic, diastolic, pulse pressure, MAP

- **Systolic** (~120 mmHg): peak LV ejection pressure.
- **Diastolic** (~80 mmHg): aortic pressure at valve closure / end-diastole; reflects runoff and arterial compliance.
- **Pulse pressure** (40 mmHg): SV / arterial compliance; widened by stiff arteries (aging, atherosclerosis) or high SV.
- **MAP** ≈ DBP + ⅓(SBP−DBP) ≈ 93 mmHg — the pressure governing organ perfusion (approximately the time-weighted mean; in tachycardia MAP → closer to mid-pressure, diastolic dominance lost).

The aorta acts as a **Windkessel**: ~50% of stroke volume is stored in arterial wall stretch during systole and discharged during diastole, converting pulsatile LV output into near-continuous capillary flow. Arterial compliance C ≈ SV/pulse pressure ≈ 70 mL/40 mmHg ≈ 1.75 mL/mmHg. Stiffening (elastin fragmentation, collagen, calcification) raises pulse pressure, reduces diastolic pressure, and increases LV afterload — the central hemodynamic lesion of aging and hypertension.

### 5.5 Venous pressure and capacitance

CVP (central venous pressure ≈ right atrial pressure) ~0–4 mmHg supine, ~6–10 mmHg standing (hydrostatic column adds ~0.77 mmHg/cm vertical height). Venous pressure is low because veins are highly compliant: the same volume produces ~20-fold less pressure rise than in arteries. Venoconstriction (α-adrenergic, sympathetic) mobilizes ~5–10% of blood volume from capacitance vessels — a rapid volume buffer. Mean circulatory filling pressure (MCFP, ~7 mmHg) is the equilibrium pressure if the heart stopped; it reflects stressed blood volume and is the reference for Guyton's analysis of venous return.

### 5.6 Cardiac output measurement

- **Fick principle**: CO = O₂ consumption / (arterial − mixed venous O₂ content difference). Direct, accurate; requires O₂ consumption measurement.
- **Indicator dilution** (thermodilution, dye): inject cold saline into RA, measure temperature curve downstream — standard in cath labs.
- **Echocardiography**: SV from LVOT area × VTI; EF from biplane volumes.
- **Pulse-contour / pulse-pressure analysis**, **Doppler** (LVOT/PA flow), and **impedance cardiography** for noninvasive estimation.

Each method measures flow under assumptions (steady flow, complete mixing); discrepancies reveal clinical states (e.g., severe TR invalidates thermodilution).

### 5.7 Clinical hemodynamic phenotypes

| State | CO | SVR | MAP | Signature |
|-------|-----|-----|-----|-----------|
| Normal | 5 | ~18 | 93 | — |
| Hypovolemic shock | ↓ | ↑ | ↓ | Low CVP, cold skin |
| Cardiogenic shock | ↓↓ | ↑↑ | ↓↓ | Low CO, high filling pressures |
| Septic/distributive | ↑ or ↓ | ↓↓ | ↓ or ↓↓ | Warm, wide pulse pressure |
| Hypertension | n or ↑ | ↑↑ | ↑↑ | High SVR |
| Hyperdynamic (AV fistula, thyrotoxic) | ↑↑ | ↓ | ↑ or n | Bounding pulses |

This table is the clinical payoff of Chapter 5 — every subsequent chapter instantiates one of these phenotypes.

---

## CHAPTER 6 — BLOOD: COMPOSITION, RHEOLOGY, HEMOSTASIS AND FIBRINOLYSIS

### 6.1 Composition

Blood (~5 L) separates into ~55% plasma and ~45% formed elements (hematocrit; lower in women, ~37–47% vs. 42–52% in men). Plasma: ~92% water, ~7–8% proteins (albumin ~60% of protein, ~35–50 g/L; globulins incl. immunoglobulins; fibrinogen ~2–4 g/L), electrolytes (Na⁺ ~140 mmol/L, Cl⁻ ~100, HCO₃⁻ ~24, Ca²⁺ ~2.5 total with ~1.1 ionized), glucose ~5 mmol/L, lipids, waste products, hormones. Formed elements: erythrocytes (~5×10¹²/L, biconcave discs ~7.5 µm, lifespan ~120 days, no nucleus), leukocytes (~7×10⁹/L, innate + adaptive), platelets (~250×10⁹/L, 2–4 µm fragments of megakaryocytes, lifespan ~8–10 days).

### 6.2 Erythrocytes and oxygen carriage

Hemoglobin (~150 g/L, tetrameric, ~4 O₂ binding sites, cooperativity → sigmoidal dissociation curve) carries ~98% of blood O₂; dissolved O₂ is negligible (~0.3 mL/dL). O₂ content = 1.34 mL O₂/g Hb × Hb (g/dL) × saturation + dissolved. The P₅₀ (~26.6 mmHg) shifts left with alkalosis, hypothermia, low 2,3-BPG (facilitating fetal uptake) and right with acidosis, fever, high 2,3-BPG (Bohr effect) — matching O₂ unloading to tissue metabolism. Erythropoietin (renal, hypoxia-induced via HIF) drives marrow production; reticulocyte count ~1% reflects turnover. Anemia reduces O₂ content; polycythemia raises viscosity (η rises steeply above Hct ~50–55%) — both alter the hemodynamic equations of Chapter 5.

### 6.3 Rheology

Blood is non-Newtonian: apparent viscosity depends on shear rate and hematocrit. At high shear (large arteries), viscosity ~3–4× plasma (~1.2–1.4 cP vs plasma ~1.0 cP at 37 °C). In microvessels, the **Fahraeus–Lindqvist effect** — RBCs migrate to the axis, leaving a low-viscosity plasma layer — reduces apparent viscosity dramatically in vessels <~300 µm, protecting microcirculatory flow. At very low shear or high Hct, RBC aggregation (rouleaux) raises viscosity — relevant in stasis and cold agglutination. The Fåhraeus effect: tube Hct < discharge Hct in small tubes. These properties mean Poiseuille's constant-viscosity assumption fails in the microcirculation — handled in Chapter 9.

### 6.4 Hemostasis — the phases

Hemostasis converts bleeding to clot formation in seconds and is organized in overlapping phases:

1. **Vascular spasm**: local smooth-muscle contraction (myogenic + neural + serotonin/TxA₂ from platelets) reduces blood loss.
2. **Primary hemostasis**: platelet adhesion (vWF–GPIb at high shear), activation (shape change, granule release of ADP, TxA₂, serotonin), aggregation (GPIIb/IIIa–fibrinogen bridges) → platelet plug. Deficiency → bleeding despite normal coagulation (von Willebrand disease, Glanzmann thrombasthenia).
3. **Secondary hemostasis (coagulation cascade)**: sequential zymogen activation generating thrombin, which converts fibrinogen → fibrin and activates factor XIII (cross-linking) and platelets.
4. **Fibrinolysis and repair**: plasmin degrades fibrin (tPA-activated); PAI-1 restrains it; the balance determines patency vs. thrombosis.

### 6.5 The coagulation cascade

Classically taught as intrinsic (contact activation: XII→XI→IX→VIII) and extrinsic (tissue factor–VIIa) pathways converging on factor X → prothrombin → thrombin → fibrin. Modern view: the **extrinsic pathway initiates** coagulation (TF-FVIIa is the primary physiological trigger at injury), the intrinsic pathway amplifies via the tenase complex (IXa-VIIIa) and intrinsic tenase feedback, and both converge on the **prothrombinase complex** (Xa-Va on phospholipid surface) generating a burst of thrombin. Vitamin K γ-carboxylates factors II, VII, IX, X (and protein C/S) — the target of warfarin; heparin potentiates antithrombin (inhibits IIa and Xa); DOACs inhibit specific factors. The cascade's cell-based assembly (platelet/phospholipid surfaces, calcium-dependent complexes) means clotting is localized to injury sites.

### 6.6 Fibrinolysis

Plasminogen → plasmin (tissue plasminogen activator, tPA, endothelial; urokinase). Plasmin degrades fibrin → fibrin degradation products (D-dimer, the diagnostic signature of active fibrinolysis). Regulation: PAI-1 (inhibits tPA), α₂-antiplasmin, TAFI. Physiological balance: spontaneous microthrombi form constantly and are cleared; failure → thrombosis (DVT, PE, MI, stroke); excess → bleeding (DIC — disseminated consumption of factors and platelets).

### 6.7 Clinical hemostatic phenotypes

| Defect | Bleeding pattern | Key tests |
|--------|------------------|-----------|
| Platelet defect | Mucocutaneous, petechiae | Platelet count, aggregometry |
| Coagulation factor deficiency | Deep tissue/joint, delayed | PT/INR, aPTT, factor assays |
| von Willebrand disease | Mixed mucosal | vWF antigen/activity, ristocetin |
| Hypercoagulable | Thrombosis | D-dimer, thrombophilia panel |
| DIC | Both | ↑D-dimer, ↓fibrinogen, ↑PT |

Hemostasis is also a hemodynamic phenomenon: stasis (low flow promotes clotting — Virchow's triad: stasis, endothelial injury, hypercoagulability), turbulence at bifurcations and stenoses promotes platelet activation — the mechanical basis of thrombosis at atherosclerotic plaques (Chapter 19).

---

## CHAPTER 7 — VASCULAR FUNCTION: WALL STRUCTURE, ENDOTHELIUM, SMOOTH MUSCLE AND AUTOREGULATION

### 7.1 The three-layer wall and its functional gradient

Arteries have tunica intima (endothelium + subendothelium), media (smooth muscle + elastic laminae; proportion declines from aorta → muscular arteries → arterioles), adventitia (collagen, nerves, vasa vasorum). The functional specialization follows structure: elastic arteries (aorta, carotid, pulmonary) store stroke volume via elastin recoil (Windkessel); muscular arteries distribute; arterioles (10–100 µm) generate ~60–70% of SVR through smooth-muscle tone; capillaries exchange; veins capacitance. Veins have thin media, large adventitia, valves preventing retrograde flow, and operate at low pressure — their smooth muscle controls capacitance more than resistance.

### 7.2 The endothelium as an organ

The endothelium is a monolayer covering ~4000–7000 m² with ~10¹³ cells — a distributed endocrine/paracrine organ. It releases:

- **Vasodilators**: nitric oxide (NO, from L-arginine via eNOS; cGMP in smooth muscle → relaxation; half-life ~seconds, acts locally); prostacyclin (PGI₂, cAMP pathway); EDHF (endothelium-derived hyperpolarizing factor, K⁺ channels).
- **Vasoconstrictors**: endothelin-1 (ET-1, potent, sustained; raised in hypertension, heart failure); thromboxane A₂ (platelet-derived, also pro-aggregatory); angiotensin II (also systemic RAAS); ROS.
- **Anti-thrombotic/fibrinolytic surface**: thrombomodulin–protein C activation, tissue factor pathway inhibitor (TFPI), tPA release, heparan sulfate.
- **Barrier and transport**: fenestrations in some beds; glycocalyx layer modulating permeability and mechanotransduction.

Endothelial dysfunction — reduced NO bioavailability from oxidative stress, inflammation, hyperglycemia, hypertension — is the earliest common pathway of atherosclerosis, hypertension and heart failure (Chapters 13–14, 19).

### 7.3 Vascular smooth muscle and vasomotion

VSMC contraction is cytosolic Ca²⁺-dependent (calmodulin–MLCK → myosin light-chain phosphorylation) with Ca²⁺-sensitization (Rho kinase, PKC). Tone is set by: myogenic response (stretch → depolarization → contraction, Bayliss effect — stabilizes flow against pressure changes), metabolic signals (adenosine, K⁺, CO₂, H⁺ from active tissue → local dilation), neural (sympathetic α₁ constricts; β₂ dilates), and endothelial factors. Basal vascular tone exists even without neural/humoral input — vessels are actively constricted at rest.

### 7.4 Autoregulation

Autoregulation maintains near-constant flow across perfusion pressure changes (~60–130 mmHg in most organs; brain ~60–150, kidney ~80–180):

- **Myogenic**: vascular smooth muscle contracts when transmural pressure rises (Bayliss) — intrinsic to the vessel wall.
- **Metabolic**: tissue metabolites (adenosine, lactate, K⁺, CO₂) accumulate when flow falls, dilating local vessels; conversely high flow washes them out → constriction. Dominant in heart, brain, muscle.
- **Tubuloglomerular feedback** (kidney-specific): macula densa senses NaCl delivery → adenosine constricts afferent arteriole.

Autoregulation operates below the baroreflex in hierarchy — local flow control is largely independent of systemic pressure. It fails at extremes: pressure below autoregulatory range → ischemia; above → hyperperfusion/injury (breakthrough in hypertensive encephalopathy).

### 7.5 Flow–pressure relationships and critical closing pressure

Arterial pressure–flow curves are nonlinear: at low pressure, flow approaches zero at a **critical closing pressure** (~20–30 mmHg in some beds) because precapillary sphincters and collapseable vessels close. Above the autoregulatory plateau, flow rises steeply. This nonlinearity means hypotension disproportionately reduces organ flow — the physiological basis of shock thresholds (Chapter 13).

### 7.6 Clinical correlates

- **Atherosclerosis** begins in intima with endothelial dysfunction and LDL retention; plaque rupture exposes subendothelial collagen/TF → platelet adhesion + coagulation → thrombosis → the acute coronary syndrome mechanism.
- **Vasospasm** (Prinzmetal angina, Raynaud phenomenon) is smooth-muscle hyperreactivity — local, reversible flow reduction.
- **Hypertension** involves increased SVR from structural remodeling + increased tone; endothelial dysfunction impairs NO-mediated dilation.
- **Sepsis** produces pathological vasodilation via NO/ROS, cytokines, K⁺ channels — distributive shock (Chapter 13).

---

## CHAPTER 8 — BLOOD PRESSURE REGULATION

### 8.1 The control problem

Arterial pressure must stay within ~80–120/50–90 mmHg despite posture changes, exercise, hemorrhage and sodium intake. Regulation is layered: **rapid neural** (seconds), **intermediate hormonal** (minutes–hours), **slow volume/renal** (hours–days). Guyton's central insight: long-term pressure is determined by the balance of sodium/water intake and renal excretion — the **pressure–natriuresis** mechanism — while short-term pressure is neural and vascular.

### 8.2 Baroreceptors and the baroreflex

Stretch receptors in carotid sinus (CN IX) and aortic arch (CN X) fire proportionally to arterial stretch (rate + magnitude). Signals via glossopharyngeal/vagus → nucleus tractus solitarius → vagal and sympathetic outflow:

- **Pressure ↑** → ↑firing → ↑vagal tone, ↓sympathetic → ↓HR, ↓contractility, ↓SVR → pressure ↓.
- **Pressure ↓** → ↓firing → ↑sympathetic → ↑HR, ↑contractility, ↑SVR → pressure ↑.

The reflex operates over ~1–3 cardiac cycles (~1 s). It resets (adapts) in chronic hypertension — firing threshold shifts right, so it defends the *elevated* pressure, not normal pressure — a reason baroreflex alone cannot treat hypertension. Baroreflex fails in orthostasis, carotid sinus hypersensitivity, and after carotid surgery.

### 8.3 Chemoreceptors

Peripheral chemoreceptors (carotid/aortic bodies) sense PaO₂ (<60 mmHg), PaCO₂ (>40 mmHg), pH and catecholamines; central chemoreceptors sense CSF pH (CO₂). Their primary output is respiratory drive; they also raise sympathetic tone during hypoxia — contributing to the pressor response of hypoxemia and the hypertensive response to hypercapnia.

### 8.4 The renin–angiotensin–aldosterone system (RAAS)

Triggered by: ↓renal perfusion pressure, ↓NaCl at macula densa, β₁-adrenergic stimulation. Cascade:

- Renin (juxtaglomerular cells) → cleaves angiotensinogen → **angiotensin I** → ACE (endothelial, lung) → **angiotensin II**.
- **Ang II** effects: potent vasoconstriction (AT₁ receptors, ↑SVR); stimulates aldosterone (adrenal zona glomerulosa → Na⁺ retention, K⁺/H⁺ excretion); stimulates ADH release; stimulates thirst; causes cardiac/vascular remodeling; negative feedback on renin.
- **Aldosterone**: ↑distal Na⁺ reabsorption (ENaC) → water follows → ↑volume.

RAAS is the principal chronic pressure–volume regulator: it raises both pressure (vasoconstriction) and volume (Na⁺/water retention). Pharmacological blockade (ACE inhibitors, ARBs, MRAs, renin inhibitors) is a cornerstone of hypertension and heart-failure therapy — proof that RAAS is pathologically overactive in those states.

### 8.5 Natriuretic peptides

Atrial natriuretic peptide (ANP, atrial myocytes, released by atrial stretch) and B-type NP (BNP, ventricular myocytes) are counter-regulatory: they cause natriuresis and diuresis (direct renal effect + suppress RAAS + vasodilation), lowering volume and pressure. They are diagnostic biomarkers (BNP/NT-proBNP for heart failure) and their elevation reflects wall-stretch — the heart's own "volume alarm." Their therapeutic analogs (nesiritide) have limited use; sacubitril (neprilysin inhibitor, raises endogenous ANP/BNP) is used in HFrEF.

### 8.6 Vasopressin, thirst and volume sensing

Vasopressin (ADH, posterior pituitary) acts on V₂ receptors (renal collecting ducts → water reabsorption) and V₁ receptors (vasoconstriction). Osmolality (hypothalamic osmoreceptors) and volume (low-pressure baroreceptors, RAAS-mediated Ang II) drive ADH. Thirst responds to osmolality and Ang II. These are the final defense against volume depletion — powerful but slow, and overridden by RAAS in chronic states.

### 8.7 Blood pressure variability and circadian rhythm

BP varies with: circadian rhythm (dipping ~10–20% at night — non-dippers have ↑cardiovascular risk), posture (orthostatic drop ~5–10 mmHg normally, >20 mmHg = orthostatic hypotension), exercise (↑CO and MAP), meal (postprandial redistribution), and stress (sympathetic surge). Loss of nocturnal dipping, excessive variability, and morning surge are independent risk markers — BP is a dynamic regulated variable, not a fixed setpoint.

### 8.8 Integration: Guyton's pressure–natriuresis

Guyton's analysis showed that long-term arterial pressure is determined by the renal function curve relating pressure to sodium/water excretion: at higher pressure, more Na⁺/water excreted → volume falls → pressure falls. The setpoint is the pressure at which intake = excretion. RAAS shifts this curve (less excretion at any pressure → higher equilibrium); natriuretic peptides shift it oppositely; hypertension is a *reset* of this curve to a higher equilibrium. This is why dietary sodium and renal function dominate long-term BP — and why the kidney is central to hypertension pathogenesis.

### 8.9 Clinical correlates

- **Orthostatic hypotension**: baroreflex/volume failure; common in elderly, diabetics (autonomic neuropathy), on antihypertensives.
- **Hypertension**: sustained elevation of the pressure–natriuresis setpoint; mechanisms include RAAS overactivity, sympathetic overdrive, renal sodium handling, vascular stiffness, and endothelial dysfunction.
- **Heart failure**: RAAS and sympathetic activation are compensatory short-term but maladaptive long-term — driving remodeling and progression (Chapter 14).
- **Drug targets**: every major antihypertensive class maps to a mechanism in this chapter (diuretics → volume; ACEi/ARB → RAAS; beta-blockers → sympathetic; CCB → VSMC; ARBs/MRA → aldosterone).

---

## CHAPTER 9 — THE MICROCIRCULATION

### 9.1 Structure and scale

The microcirculation (arterioles 10–100 µm → capillaries ~5–8 µm → venules 10–50 µm) services ~10¹⁰ capillaries covering ~700 m². It is where exchange happens and where local flow is matched to local metabolism — the finest level of cardiovascular control. Precapillary sphincters and pericytes (contractile cells on capillaries) provide local flow control; arterioles are the resistance vessels feeding capillary beds.

### 9.2 Exchange: diffusion, filtration, pinocytosis

Capillary exchange operates by four mechanisms:

- **Diffusion** (dominant for O₂, CO₂, glucose, most solutes): driven by partial-pressure/concentration gradients; lipid-soluble substances cross membranes directly; the glycocalyx and endothelial thickness set diffusion distance (~0.5 µm for continuous capillaries).
- **Bulk flow (filtration/reabsorption)**: net fluid movement governed by Starling forces (below).
- **Pinocytosis/transcytosis**: vesicular transport for large molecules (insulin, antibodies).
- **Fenestrated/sinusoidal capillaries**: kidneys, intestines, endocrine glands have fenestrations for high permeability; liver sinusoids and marrow allow cell passage.

O₂ delivery to tissue ≈ capillary O₂ content × flow; extraction rises as PO₂ falls along the capillary (axial gradient ~100 mmHg arteriolar → ~20 mmHg venular).

### 9.3 Starling forces and capillary fluid exchange

Net filtration across the capillary wall is governed by the balance of hydrostatic and oncotic pressures:

**Net filtration ≈ Kf × [(Pc − Pi) − σ(πc − πi)]**

where Pc = capillary hydrostatic (~35 mmHg arteriolar → ~15 mmHg venular, mean ~25), Pi = interstitial hydrostatic (~0–2, can be negative in some tissues), πc = plasma oncotic (~28 mmHg, from proteins), πi = interstitial oncotic (~0–5, low due to lymphatic drainage). Kf = filtration coefficient, σ = reflection coefficient (~0.9 for protein).

Direction: filtration dominates at the arteriolar end (Pc high); reabsorption at the venular end (Pc low). Net result: slight net filtration (~2–4 L/day) balanced by lymphatic return — the microcirculation normally leaks a small net volume that the lymphatics must clear. Increased Pc (venous hypertension, heart failure) → edema; decreased πc (hypoalbuminemia, liver disease, nephrotic syndrome) → edema; lymphatic obstruction → lymphedema.

### 9.4 Rheology and the Fahraeus–Lindqvist effect

In vessels <~300 µm, erythrocytes migrate toward the axis, leaving a cell-free plasma layer near the wall; apparent viscosity falls dramatically. In capillaries (~5–8 µm, barely wider than an RBC ~7.5 µm), RBCs deform and travel single-file — the Fåhraeus effect reduces tube hematocrit below discharge hematocrit. These microvascular rheological adaptations maintain flow despite high nominal viscosity — and fail in sickle-cell disease (rigid RBCs occlude), polycythemia (hyperviscosity), and severe anemia (reduced O₂ content despite low viscosity).

### 9.5 Pericytes, precapillary sphincters and local control

Pericytes encircle capillaries and regulate diameter (contractile, respond to local signals); precapillary sphincters at capillary entrances gate flow. Local control integrates metabolic (tissue O₂/CO₂/adenosine), myogenic (pressure), and neural/humoral signals. Capillary recruitment — opening of previously closed capillaries — matches perfused surface area to metabolic demand (e.g., muscle exercise, coronary flow).

### 9.6 The lymphatic system as the overflow valve

Lymphatics collect the ~2–4 L/day net capillary filtrate plus proteins that cannot diffuse back. Initial lymphatics are blind-ended, overlapping endothelial flaps; contraction of lymphatic smooth muscle + skeletal muscle pump + respiratory pump drive flow against low pressure; lymph passes through nodes (immune surveillance) → thoracic duct → venous angle. Lymphatic failure → protein-rich lymphedema; lymph also returns ~25% of daily fluid turnover — an underappreciated limb of volume homeostasis.

### 9.7 Clinical correlates

- **Edema**: heart failure (↑Pc venous), cirrhosis (↓πc + portal hypertension), nephrotic syndrome (↓πc), lymphedema (obstruction), inflammation (↑Kf, ↑Pi).
- **Diabetic microangiopathy**: basement membrane thickening, pericyte loss, impaired autoregulation → retinopathy, nephropathy.
- **Sickle-cell disease**: rigid RBCs → vaso-occlusion in microcirculation.
- **Ischemia–reperfusion**: microvascular no-reflow, endothelial damage, leukocyte plugging.

---

## NEXT INSTALLMENT NOTE

Part 002 will complete Chapters 10–21 of the hierarchy: integrative cardiac output regulation, distribution of cardiac output, exercise hemodynamics, the four shock states, heart failure pathophysiology, arrhythmia mechanisms, valvular and congenital hemodynamics, clinical hemodynamic monitoring, and the hemodynamic equations (Ohm's-law analog, pressure–flow relationships) that unify the domain — plus synthesis and PROGRESS tracking.

---

*End of Part 001. All values are population means for a 70-kg adult at rest; individual and clinical values vary. This is educational physiology, not clinical guidance.*
