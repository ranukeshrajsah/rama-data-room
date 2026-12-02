---
title: "DOMAIN 18 — CARDIOVASCULAR AND HEMODYNAMIC PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_018/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 18 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 007 (deepening pass)"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 18)"
---
# DOMAIN 18 — CARDIOVASCULAR AND HEMODYNAMIC PHYSIOLOGY

## Treatise on the Heart, Vessels, Blood and the Circulation of the Body

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 18 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 007 (deepening pass)
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 18)

---

## TREATISE — PART III-E: THE CIRCULATION AS A CONTROL SYSTEM

*Parts I–II established the pump, the conduit, the blood and the hemodynamic grammar. Parts III-A through III-D added pharmacology, coronary and valvular detail, ECG and devices, and the emergency physiology of arrest. This part asks a higher-order question: the circulation is not merely a set of components but a closed-loop control system with sensors, integrators, effectors and characteristic oscillations. Chapters 40–43 treat the cardiovascular system as an engineering object—feedback loops, organ crosstalk, environmental responses, and the quantitative methods by which we infer its hidden state. Part III-F (next installment) closes the deepening pass with the master glossary, bibliography and final synthesis.*

---

### CHAPTER 40 — FEEDBACK CONTROL OF THE CIRCULATION: SENSORS, GAINS AND OSCILLATIONS

#### 40.1 Why the circulation is a control problem

The cardiovascular system faces a control problem of unusual difficulty. The controlled variable—arterial pressure—must be held near a set point (roughly 90–120 mmHg systolic in the short term) despite disturbances that range from the gravitational stress of standing, through hemorrhage of up to 30% of blood volume, to the metabolic demands of maximal exercise in which cardiac output rises sixfold. The actuators—heart rate, contractility, arteriolar tone, venous capacitance—are fast but limited. The disturbances are large, fast and unpredictable. The system therefore requires feedback, and it has evolved at least four layers of it.

In control-theoretic terms, the cardiovascular system is a **multi-input, multi-output, nonlinear, time-varying plant**. Blood pressure is not the only regulated variable: cardiac output, regional flows, filling pressures, oxygen delivery and acid–base status are all simultaneously regulated, often at the expense of one another. This is why simple models fail: the "controller" is really a committee of controllers whose outputs are weighted by the prevailing physiological state.

#### 40.2 The sensors: where the system measures itself

Feedback requires measurement, and the cardiovascular system has a distributed sensor array:

**Arterial baroreceptors** — the high-pressure sensors:
- Located in the carotid sinus (internal carotid artery bifurcation, innervated by glossopharyngeal nerve, CN IX) and aortic arch (innervated by vagus, CN X).
- Respond to stretch of the arterial wall—i.e., to pulse pressure and mean pressure. Firing rate rises sigmoidally with pressure, with a maximum sensitivity (steepest slope) around MAP 90–100 mmHg.
- Transmit via nucleus tractus solitarius (NTS) → medulla → sympathetic outflow ↓ and parasympathetic (vagal) outflow ↑ when pressure rises.
- Adaptation: baroreceptors reset to a new set point over hours–days (e.g., in chronic hypertension the baroreflex operates around a higher pressure). This is why baroreflex activation alone cannot cure hypertension—it resets.

**Low-pressure cardiopulmonary receptors** — the volume sensors:
- Located in atria (Bainbridge reflex sites), ventricles, and pulmonary vessels (vagal and sympathetic afferents).
- Respond to stretch/filling—i.e., to central blood volume and filling pressures rather than pressure per se.
- Atrial stretch → increased heart rate (Bainbridge reflex, modest effect) and ANP release → natriuresis.
- Ventricular mechanoreceptors (especially LV and RV) mediate the Bezold–Jarisch reflex: intense ventricular stretch or ischemia → vagal activation → bradycardia and vasodilation—a protective reflex that can trigger syncope in inferior MI or with nitroglycerin.
- Chemoreceptors in the heart respond to metabolic byproducts (adenosine, lactate, H⁺, K⁺) during ischemia → angina sensation and reflex sympathetic activation.

**Peripheral chemoreceptors** — the metabolic sensors:
- Carotid bodies (glossopharyngeal) and aortic bodies (vagus) sense arterial PO₂ (<60 mmHg), PCO₂ (>45 mmHg), and pH (<7.35).
- Hypoxia → hyperventilation + sympathetic activation → ↑HR, ↑contractility, vasoconstriction in non-essential beds → blood shunted to heart and brain.
- The carotid body is the body's most sensitive hypoxia sensor—one of the few tissues that increases firing when PO₂ falls rather than when it rises.

**Central chemoreceptors** — the CO₂/pH sensors:
- Located on the ventrolateral medullary surface, respond to CSF [H⁺] (driven by PaCO₂ and metabolic acidosis).
- Primary driver of resting ventilatory drive; hypoxia adds to but does not replace CO₂ drive.
- Response is rapid (minutes) and powerful—CO₂ retention is a common cause of hypertension (sleep apnea) and of peri-arrest deterioration.

**Renal sensors** — the slow sensors:
- Macula densa cells in the distal tubule sense tubular NaCl delivery → tubuloglomerular feedback and renin release.
- Juxtaglomerular cells sense renal perfusion pressure directly.
- Intrarenal baroreceptors and sympathetic nerves modulate renin.
- These feed the RAAS, which is the *slow* controller of blood volume and pressure—minutes to days, not milliseconds.

#### 40.3 The integrators: where signals are processed

Sensor signals converge in the **medulla oblongata**—the cardiovascular control center:

- **Nucleus tractus solitarius (NTS)**: first synapse for all baroreceptor and chemoreceptor afferents; integrates and projects to the dorsal motor nucleus of the vagus (parasympathetic outflow) and rostral ventrolateral medulla (RVM, sympathetic outflow).
- **Caudal ventrolateral medulla (CVLM)**: GABAergic relay that *inhibits* the RVM—baroreceptor activation → CVLM → RVM inhibition → ↓sympathetic tone. The CVLM is the "brake" on sympathetic outflow.
- **Rostral ventrolateral medulla (RVM)**: the "accelerator"—contains C1 catecholaminergic neurons that project to the intermediolateral cell column of the spinal cord → sympathetic preganglionic neurons → postganglionic noradrenergic fibers to heart, vessels, kidney.
- **Hypothalamus**: higher-order integration—stress, temperature, osmolarity, circadian rhythm modulate the medullary centers. The dorsomedial hypothalamus and periaqueductal gray matter generate patterned responses (defense response, passive coping, flight-or-flight).

The autonomic output is not a simple reflex arc—it is a **pattern generator**: the medulla produces coordinated combinations of sympathetic and parasympathetic activity that vary with the physiological context (exercise, stress, sleep, postural change).

#### 40.4 The effectors: how commands change hemodynamics

The controller's outputs act on the plant through four effector arms:

**Heart rate** (chronotropy):
- Sympathetic → ↑SA node firing rate (NE → β₁ → ↑If, ↑Ca²⁺ currents) → faster depolarization.
- Parasympathetic → ↓SA node firing rate (ACh → M₂ → ↓cAMP → ↓If, ↑K⁺ conductance) → slower depolarization.
- The SA node is *dual-innervated*—the only cardiac tissue with significant vagal input—making heart rate the fastest effector (latency <1 s).

**Contractility** (inotropy):
- Sympathetic → β₁ → ↑cAMP → ↑Ca²⁺ transient amplitude → ↑dP/dt, ↑EF, ↑SV at any given preload.
- Parasympathetic → minimal direct effect on ventricular contractility (vagal fibers mostly innervate atria and SA/AV nodes).
- Contractility changes take ~seconds (second-messenger cascade) and are the primary mechanism of exercise CO augmentation.

**Vascular tone** (vasomotor):
- Sympathetic → α₁ → VSMC contraction → ↑SVR → ↑DBP/MAP.
- Sympathetic → β₂ → VSMC relaxation in skeletal muscle and coronary beds → local vasodilation.
- Parasympathetic → minimal direct vascular effect (except genitalia, salivary glands).
- Vasomotor changes take ~seconds–minutes (Ca²⁺ signaling, myosin light chain kinase).

**Venous capacitance** (venous tone):
- Sympathetic → α₁ on venous VSMC → venoconstriction → ↓venous capacitance → ↑venous return → ↑preload → ↑SV.
- This is the "volume reservoir" lever—the splanchnic venous bed alone holds ~30% of blood volume and can be recruited in seconds.
- Parasympathetic → no significant venous effect.

The four effectors act in parallel and with different latencies—HR is fastest (<1 s), contractility and vascular tone intermediate (seconds), venous tone slowest (tens of seconds). This creates a **staged response**: HR responds first, then contractility and resistance, then volume redistribution.

#### 40.5 The baroreflex in detail: gain, latency and limits

The arterial baroreflex is the best-characterized feedback loop in physiology:

- **Gain**: the change in heart rate per unit change in blood pressure. Normal gain ~−1 to −3 bpm/mmHg (i.e., a 10 mmHg pressure rise → HR falls 10–30 bpm). Gain is highest at rest and lowest during exercise (baroreflex is *reset* upward during exercise—the set point rises to allow the pressure and HR needed for perfusion).
- **Latency**: afferent (carotid sinus → NTS) ~50–100 ms; efferent (RVM → heart) ~100–200 ms; total ~150–300 ms. This is fast enough to buffer the pressure transient of each heartbeat and the slower transient of postural change.
- **Range**: baroreceptors operate over a pressure range of ~60–180 mmHg MAP. Outside this range they saturate—below 60 they fire minimally (can't buffer further hypotension), above 180 they fire maximally (can't buffer further hypertension).
- **Adaptation**: sustained pressure change → receptor firing resets to the new level → the reflex no longer opposes the change. This is why chronic hypertension is *not* maintained by baroreceptor failure—it is maintained by renal-pressure-natriuresis resetting and vascular remodeling.

#### 40.6 Spontaneous oscillations: Mayer waves and the 0.1 Hz rhythm

Blood pressure and heart rate are not constant—they oscillate spontaneously at characteristic frequencies:

- **Mayer waves (~0.1 Hz, period ~10 s)**: slow oscillations in arterial pressure driven by the baroreflex loop itself—the delay in the feedback loop creates a limit cycle. Amplitude ~5–10 mmHg in normotensive adults, larger in hypertension and heart failure.
- **Respiratory sinus arrhythmia (~0.25 Hz)**: heart rate rises with inspiration (venous return ↑ → Bainbridge reflex; also lung stretch → vagal withdrawal) and falls with expiration. Amplitude ~50–100 ms RR interval in young adults, reduced with age and autonomic dysfunction.
- **Traube–Hering waves (~0.2–0.3 Hz)**: respiratory modulation of arterial pressure—BP rises during inspiration (transient increase in LV stroke volume) and falls during expiration.

These oscillations are not noise—they are **biomarkers of autonomic function**. Reduced HRV (heart rate variability) predicts mortality after MI, in heart failure, and in diabetes. HRV is essentially a measure of the baroreflex's dynamic responsiveness.

#### 40.7 Multi-loop control: how the layers interact

The cardiovascular control system operates at multiple time scales:

| Time scale | Mechanism | Variable | Effect |
|------------|-----------|----------|--------|
| Milliseconds–seconds | SA node automaticity, conduction | HR | Immediate rate adjustment |
| Seconds–minutes | Baroreflex, chemoreflex, Bainbridge | HR, SVR, contractility | Pressure and flow buffering |
| Minutes–hours | RAAS, ADH, natriuretic peptides | Blood volume | Volume expansion/contraction |
| Hours–days | Renal pressure–natriuresis | Blood volume, SVR | Chronic pressure set point |
| Days–weeks | Vascular remodeling, cardiac hypertrophy | Vessel structure, pump structure | Long-term adaptation |

The layers are nested: fast loops buffer fast disturbances, slow loops set the operating point for the fast loops. This is why acute hemorrhage triggers immediate baroreflex compensation (HR ↑, SVR ↑) while chronic heart failure triggers RAAS activation (volume ↑, remodeling) over days.

#### 40.8 Control failure: when feedback becomes pathology

- **Baroreflex failure** (e.g., after carotid body tumor resection, radiation, or autonomic neuropathy): loss of buffering → exaggerated BP swings, orthostatic hypotension, supine hypertension.
- **Baroreflex resetting gone wrong**: in heart failure, the baroreflex defends a *higher* pressure (to maintain coronary perfusion) → sustained sympathetic activation → remodeling → worse failure—a feedforward loop that becomes maladaptive.
- **Chemoreflex overdrive**: in heart failure and sleep apnea, chronic hypoxia/hypercapnia → sustained chemoreflex activation → sympathetic overdrive → arrhythmias and remodeling.
- **Oscillation instability**: in severe heart failure and some arrhythmias, the baroreflex loop becomes unstable → large Mayer waves, alternating BP, pulseless electrical activity-like states.

The principle: **the control system is robust but not infallible. Disease often represents a control loop that has been reset, overloaded, or destabilized.**

---

### CHAPTER 41 — ORGAN CROSSTALK: THE CARDIOVASCULAR SYSTEM IN THE BODY ECONOMY

#### 41.1 The circulation is not an island

The cardiovascular system does not regulate itself in isolation—it is embedded in a network of organ systems that consume, produce and signal to it. The pump–conduit–controller model must be extended to include the *plant* it serves and the *organs* that regulate it. This chapter treats four major axes of organ crosstalk: cardiorenal, cardiorespiratory, neurocardiac, and gut–liver–cardiovascular.

#### 41.2 The cardiorenal axis: heart and kidney as partners in volume control

The heart and kidney are the two volume controllers—the heart by pumping, the kidney by retaining or excreting. Their coupling is so intimate that a dedicated syndrome exists:

**Cardiorenal syndrome (CRS)** — bidirectional heart–kidney failure:
- **Type 1 (acute cardiorenal)**: acute decompensated HF → renal hypoperfusion → AKI. Mechanism: low CO → ↓renal perfusion pressure; high CVP → renal venous congestion (the kidney is extremely sensitive to *backward* pressure—renal perfusion pressure = MAP − CVP, and high CVP directly reduces GFR); neurohormonal activation (RAAS, sympathetic) → renal vasoconstriction; diuretic resistance.
- **Type 2 (chronic cardiorenal)**: chronic HF → progressive CKD. Mechanism: sustained renal hypoperfusion + venous congestion → nephron loss → CKD → fluid retention → worse HF.
- **Type 3 (acute renocardiac)**: AKI → cardiac dysfunction. Mechanism: uremic toxins → myocardial depression; hyperkalemia → arrhythmias; fluid overload → pulmonary edema; acidosis → decreased contractility.
- **Type 4 (chronic renocardiac)**: CKD → cardiac disease. Mechanism: hypertension, anemia (↓O₂ delivery), mineral–bone disorder (vascular calcification), uremic cardiomyopathy.
- **Type 5 (secondary CRS)**: systemic disease (sepsis, amyloidosis, diabetes) → simultaneous heart and kidney failure.

**The renal–cardiovascular feedback loop**:
- Kidneys sense perfusion pressure → RAAS → angiotensin II (vasoconstriction + aldosterone → Na⁺ retention) → ↑BP and ↑volume → ↑CO → restores renal perfusion.
- Kidneys sense volume → ANP/BNP → natriuresis → ↓volume → ↓CO → restores volume balance.
- Kidneys sense Na⁺ delivery → tubuloglomerular feedback → afferent arteriole dilation/constriction → GFR autoregulation.
- The kidney is the *slow but powerful* controller of the circulation—its influence operates over hours to days and dominates the chronic pressure set point (Guyton's pressure–natriuresis, Ch 8).

**Therapeutic implications**:
- **Diuretics**: loop diuretics (furosemide) block Na⁺–K⁺–2Cl⁻ cotransport in the thick ascending limb → natriuresis → ↓volume → ↓preload → ↓HF symptoms. But they also activate RAAS (volume contraction → renin release) → can worsen long-term outcomes if used alone.
- **RAAS blockade**: ACE inhibitors/ARBs/ARNIs block the RAAS → ↓afterload + ↓remodeling + ↓renal fibrosis; SGLT2 inhibitors → natriuresis + ↓intrarenal pressure + metabolic benefits. These drugs exploit the cardiorenal coupling for therapeutic benefit.
- **Renal denervation**: catheter-based ablation of renal sympathetic nerves → ↓RAAS activation + ↓sympathetic overdrive → modest BP reduction in resistant hypertension. Evidence for outcome benefit is still evolving.

#### 41.3 The cardiorespiratory axis: heart and lungs as coupled pumps

The heart and lungs are mechanically coupled through the thorax:

**Respiratory sinus arrhythmia** (RSA):
- Heart rate rises with inspiration (negative intrathoracic pressure → ↑venous return → Bainbridge reflex; lung stretch → vagal withdrawal) and falls with expiration.
- RSA amplitude is a marker of vagal tone—reduced in aging, diabetes, heart failure, and autonomic neuropathy.
- RSA is *normal* in young healthy adults; its absence is a sign of autonomic dysfunction.

**Mechanical ventilation and hemodynamics**:
- Positive-pressure ventilation → ↑intrathoracic pressure → ↓venous return → ↓preload → ↓CO. In hypovolemia or RV failure, this can cause profound hypotension.
- PEEP (positive end-expiratory pressure) → sustained ↑intrathoracic pressure → ↓venous return + ↑RV afterload (if lung overdistended) → ↓CO.
- Spontaneous breathing trial → negative intrathoracic pressure → ↑venous return → ↑CO → can precipitate pulmonary edema in LV failure.
- The principle: **the ventilator is a hemodynamic intervention**—its settings determine venous return, RV afterload and LV preload.

**Obstructive sleep apnea (OSA) and cardiovascular disease**:
- Recurrent airway collapse → hypoxia + hypercapnia + arousal → sympathetic surge → BP spikes (often to 200/120 mmHg) → repetitive ischemia-reperfusion → endothelial dysfunction, AF, hypertension, HF.
- OSA is a *modifiable cardiovascular risk factor*—CPAP treatment reduces BP, AF recurrence, and possibly CV events.

**Pulmonary circulation coupling**:
- The pulmonary circulation is a low-pressure, high-compliance circuit that receives the entire RV output.
- In LV failure → ↑PCWP → ↑pulmonary venous pressure → pulmonary edema → hypoxia → pulmonary vasoconstriction (hypoxic pulmonary vasoconstriction) → ↑PVR → RV afterload ↑ → RV failure (the "vicious cycle" of biventricular failure).
- In pulmonary hypertension → ↑PVR → RV afterload ↑ → RV dilation → septal shift → LV filling impaired → ↓CO.

#### 41.4 The neurocardiac axis: brain–heart interactions

The brain modulates the heart through autonomic, endocrine and immune pathways:

**Stroke–heart syndrome (neurogenic stunned myocardium)**:
- Acute CNS injury (stroke, SAH, TBI) → massive sympathetic discharge → catecholamine surge → myocardial stunning → LV dysfunction, troponin elevation, ECG changes, pulmonary edema.
- Mechanism: direct sympathetic innervation + circulating catecholamines → calcium overload → myocyte injury → stunning (not necrosis—usually reversible).
- Takotsubo cardiomyopathy is the *stress-induced* variant—apical ballooning triggered by emotional or physical stress, often in postmenopausal women.

**Autonomic neuropathy**:
- Diabetic autonomic neuropathy → loss of vagal tone → resting tachycardia, orthostatic hypotension, silent ischemia (no angina), gastroparesis, neurogenic bladder.
- Cardiovascular autonomic neuropathy predicts mortality in diabetes—HRV <15 ms (or absent) is a marker of severe neuropathy.

**Depression and cardiovascular disease**:
- Depression → sympathetic overactivity + HPA axis activation + inflammation + platelet activation → ↑CV risk. The mechanism is partly behavioral (medication non-adherence, inactivity) and partly biological (autonomic dysfunction, inflammation).

**The brain–heart axis in critical illness**:
- Brain death → loss of hypothalamic–pituitary control → diabetes insipidus, thyroid dysfunction, adrenal insufficiency → cardiovascular collapse.
- Therapeutic hypothermia post-arrest → reduces cerebral metabolic rate but also affects cardiac function (bradycardia, reduced contractility).

#### 41.5 The gut–liver–cardiovascular axis: the splanchnic circulation

The splanchnic circulation (gut, liver, spleen, pancreas) is the body's largest venous reservoir and a major source of cardiovascular regulation:

**Portal hypertension and the cirrhotic circulation**:
- Liver cirrhosis → ↑portal resistance → portal hypertension → collateral circulation (varices, splenorenal shunts) → portosystemic shunting → encephalopathy, variceal bleeding.
- Cirrhotics have a *hyperdynamic* circulation—low SVR, high CO, low BP—due to splanchnic vasodilation (NO overproduction, bacterial translocation → inflammation).
- Hepatorenal syndrome: splanchnic vasodilation → effective arterial volume ↓ → RAAS activation → renal vasoconstriction → AKI. Treatment: vasoconstrictors (terlipressin, norepinephrine, octreotide) + albumin to restore effective volume.

**The gut–heart axis**:
- Gut ischemia → bacterial translocation → endotoxemia → systemic inflammation → myocardial depression, vasodilation, coagulopathy.
- Short bowel syndrome → malabsorption → micronutrient deficiencies (thiamine, B12, iron) → cardiac dysfunction.
- Gut microbiome → metabolites (TMAO, SCFAs, bile acids) → endothelial function, inflammation, atherosclerosis. TMAO (from choline/carnitine by gut bacteria) predicts cardiovascular events.

**Splanchnic blood flow and exercise**:
- During exercise, splanchnic blood flow falls by 50–70% (sympathetic vasoconstriction) → blood redirected to skeletal muscle. This is the "steal" phenomenon in reverse—splanchnic vasoconstriction protects core organs by sacrificing gut perfusion.
- Postprandial splanchnic hyperemia → transient increase in CO and mesenteric blood flow; in HF patients this can precipitate ischemia or arrhythmias.

#### 41.6 The hematologic–cardiovascular axis: blood as the medium

Blood is both the medium of transport and a signaling system:

**Viscosity and shear stress**:
- Blood viscosity affects shear stress on the endothelium → NO release → vasodilation. High viscosity (polycythemia, hypergammaglobulinemia) → ↑SVR → ↑BP; low viscosity (anemia) → ↓SVR → ↓BP (but ↓O₂ delivery dominates).
- Erythrocyte deformability affects microcirculatory flow—sickle cell disease → rigid RBCs → microvascular occlusion → tissue ischemia.

**Hemoglobin–oxygen coupling**:
- O₂ delivery = CO × CaO₂ = CO × (1.34 × Hb × SaO₂ + 0.003 × PaO₂). In anemia, CO rises compensatorily (low SVR → ↑venous return → ↑SV) but O₂ delivery remains limited.
- The Fick relationship: VO₂ = CO × (CaO₂ − CvO₂) → CO = VO₂ / (CaO₂ − CvO₂). This is the basis of the Fick CO measurement and of understanding why anemia requires higher CO for the same VO₂.

**Thrombosis and the circulation**:
- Virchow's triad: stasis (AF, venous insufficiency), endothelial injury (hypertension, smoking), hypercoagulability (cancer, inherited thrombophilia) → thrombosis.
- Arterial thrombosis → MI, stroke, limb ischemia; venous thrombosis → DVT, PE; microvascular thrombosis → TTP, DIC, catastrophic APS.

#### 41.7 The endocrine–cardiovascular axis: hormones as hemodynamic signals

- **Insulin**: promotes Na⁺ retention (sympathetic activation, Na⁺/K⁺ ATPase) → hypertension in metabolic syndrome. Insulin resistance → hyperinsulinemia → sympathetic overactivity + endothelial dysfunction.
- **Thyroid hormone**: hyperthyroidism → ↑contractility, ↑HR, ↓SVR → high-output HF; hypothyroidism → ↓contractility, ↓HR, ↑SVR → low-output HF.
- **Cortisol**: chronic elevation → hypertension, insulin resistance, visceral adiposity, atherosclerosis. Cushing's syndrome → hypertension + metabolic syndrome.
- **Estrogen**: protective in premenopausal women (NO-mediated vasodilation, HDL elevation); postmenopausal loss → ↑CV risk.
- **Growth hormone**: excess (acromegaly) → cardiomyopathy, hypertension; deficiency → ↓CO.

#### 41.8 The immune–cardiovascular axis: inflammation as a hemodynamic force

- **Sepsis**: cytokine storm (TNF-α, IL-1, IL-6) → vasodilation (NO overproduction), myocardial depression (TNF-α → calcium handling impairment), capillary leak → distributive shock.
- **Atherosclerosis**: chronic low-grade inflammation → endothelial dysfunction → plaque formation → rupture → thrombosis.
- **Autoimmune disease**: SLE → accelerated atherosclerosis; rheumatoid arthritis → ↑CV risk; scleroderma → pulmonary hypertension.
- **Immunotherapy**: checkpoint inhibitors → myocarditis, pericarditis, arrhythmias.

---

### CHAPTER 42 — CIRCULATORY RESPONSES TO ENVIRONMENTAL AND METABOLIC STATES

#### 42.1 The circulation as an adaptive system

The cardiovascular system does not operate at a single set point—it adapts continuously to environmental and metabolic demands. This chapter treats the major adaptive responses: fasting/metabolic switching, cold and thermoregulation, altitude (beyond Ch 12), circadian variation, sleep, dehydration, microgravity, and heat stress.

#### 42.2 Fasting, feeding and metabolic switching

**Postprandial state** (fed):
- Splanchnic blood flow ↑50–100% → mesenteric hyperemia → transient ↑CO (5–10%) and ↑HR.
- Insulin → Na⁺ retention → ↑volume → ↑BP (postprandial hypotension in autonomic failure).
- Gut hormones (GLP-1, CCK, peptide YY) → modulate satiety and gut motility; GLP-1 has direct vasodilatory effects.

**Fasting state** (fasted):
- Splanchnic blood flow maintained (gut needs glucose for enterocytes) but skeletal muscle flow ↓.
- Ketone bodies (β-hydroxybutyrate) → alternative fuel for heart and brain → ↓glucose dependence → ↓insulin → ↑lipolysis → ↑free fatty acids → ↑myocardial O₂ consumption (fatty acids are less O₂-efficient than glucose).
- Prolonged fasting → autophagy → reduced cardiac mass (reverse remodeling? debated).

**Metabolic switching and the heart**:
- The heart is a "metabolic omnivore"—uses glucose, fatty acids, ketones, lactate depending on availability.
- In HF, the heart shifts from fatty acid oxidation (efficient but O₂-hungry) to glucose oxidation (less efficient but less O₂-demanding)—the "metabolic switch" is adaptive in ischemia but maladaptive chronically.
- SGLT2 inhibitors → ketone body elevation → improved cardiac efficiency (the "thrifty substrate" hypothesis).

#### 42.3 Cold exposure and thermoregulation

**Cold stress**:
- Cold → cutaneous vasoconstriction (α₁-mediated) → ↓skin blood flow → ↓heat loss → core temp maintained.
- Cold → shivering → ↑muscle O₂ consumption → ↑CO demand.
- Cold → sympathetic activation → ↑HR, ↑contractility, ↑SVR → ↑BP (cold pressor test raises BP ~20–30 mmHg).
- Cold → RAAS activation → Na⁺ retention → chronic BP elevation.
- Cold-induced vasodilation (CIVD): after initial vasoconstriction, paradoxical vasodilation to prevent frostbite—mediated by nitric oxide and prostaglandins.

**Thermoregulatory hemodynamics**:
- Core temp 37°C → thermoneutral zone; below → vasoconstriction; above → vasodilation.
- Heat stress → cutaneous vasodilation → ↑skin blood flow (up to 8 L/min at max) → ↓central blood volume → ↓preload → ↓CO → orthostatic intolerance.
- Heat + exercise → competing demands (muscle vs. skin) → reduced exercise capacity, risk of heat stroke.
- Sweating → fluid loss → hypovolemia → ↓CO → ↓BP → syncope if uncompensated.

#### 42.4 Altitude: chronic hypoxia and circulatory adaptation

(Expanding Ch 12 — acute vs. chronic altitude physiology)

**Acute altitude exposure** (<24–48 h):
- Hypoxia → peripheral chemoreflex → ↑ventilation → ↓PaCO₂ → respiratory alkalosis → cerebral vasoconstriction → headache (AMS).
- Hypoxia → pulmonary vasoconstriction → ↑PVR → ↑RV afterload → ↑PA pressure → RV strain → high-altitude pulmonary edema (HAPE) in susceptible individuals.
- Hypoxia → ↑HR, ↑contractility → ↑CO (compensatory) → ↑O₂ delivery.
- Hypoxia → diuresis (RAAS suppression, ANP release) → ↓volume → ↓CO → part of acclimatization.

**Chronic altitude adaptation** (>days–weeks):
- Erythropoiesis → ↑Hb → ↑O₂ carrying capacity (polycythemia; altitude natives have higher Hb than sea-level natives).
- 2,3-BPG ↑ → right-shifted O₂ dissociation curve → better tissue O₂ unloading.
- Pulmonary vascular remodeling → persistent pulmonary hypertension → RV hypertrophy → cor pulmonale risk.
- Capillary density ↑ (angiogenesis) → improved O₂ diffusion.
- Metabolic shift → increased glucose utilization, decreased fatty acid oxidation.

**High-altitude populations**:
- Andeans (Peruvian/ Bolivian): higher Hb, higher SaO₂, more pulmonary hypertension, lower exercise capacity.
- Tibetans (Sherpa): lower Hb (more efficient O₂ use), lower pulmonary artery pressure, higher NO production, better exercise capacity.
- Ethiopians (Amhara): intermediate phenotype.
- The "altitude paradox": different populations have evolved different solutions to the same hypoxic stress—evidence of convergent vs. divergent evolution.

#### 42.5 Circadian variation: the 24-hour circulatory cycle

**Normal circadian rhythm**:
- BP peaks in the morning (~10 AM, "morning surge") → nadir at night (~3 AM).
- HR follows similar pattern (higher during day, lower at night).
- Mechanisms: cortisol awakening response, sympathetic activation on waking, sleep-stage-dependent autonomic changes, RAAS circadian rhythm.
- "Non-dipping" (nocturnal BP fall <10%) → increased CV risk (predicts stroke, MI, HF).

**Shift work and circadian disruption**:
- Night shift → misaligned circadian rhythms → ↑sympathetic tone, ↑inflammation, ↑BP, ↑CV risk.
- Jet lag → transient autonomic dysregulation → arrhythmias, BP instability.
- Sleep deprivation → ↑ghrelin, ↓leptin → obesity → hypertension; ↑sympathetic tone → ↑HR, ↑BP; impaired glucose tolerance → diabetes risk.

**Sleep and the circulation**:
- Sleep → parasympathetic dominance → ↓HR, ↓BP, ↓CO (10–20% reduction).
- REM sleep → sympathetic surges → BP and HR spikes → arrhythmias, plaque rupture risk.
- Sleep apnea → repetitive hypoxia → sympathetic surges → hypertension, AF, HF.

#### 42.6 Dehydration, heat stress and volume depletion

**Dehydration** (water loss >1–2% body weight):
- Plasma volume ↓ → ↓venous return → ↓preload → ↓SV → ↓CO → ↓BP.
- Baroreflex → ↑HR, ↑SVR → compensatory; thirst → fluid intake.
- Severe dehydration → orthostatic hypotension, syncope, AKI.

**Heat exhaustion and heat stroke**:
- Heat exhaustion: volume depletion + heat stress → hypotension, tachycardia, weakness → cool fluids, rest.
- Heat stroke: core temp >40°C + CNS dysfunction → multi-organ failure → mortality 30–50%; cardiovascular collapse due to vasodilation + hypovolemia + myocardial injury.

**Exercise-associated hyponatremia**:
- Excessive water intake during prolonged exercise → dilutional hyponatremia → cerebral edema → seizures, death.
- Mechanism: ADH secretion (stimulated by exercise, pain, nausea) → water retention > Na⁺ loss.

#### 42.7 Microgravity and the cephalad fluid shift

**Spaceflight hemodynamics**:
- Microgravity → loss of hydrostatic pressure gradient → fluid shifts cephalad (head and chest) → facial edema, nasal congestion, "puffy face, chicken legs."
- Central blood volume ↑ → atrial stretch → ANP release → diuresis → ↓total blood volume (10–15% over days).
- ↑central venous pressure initially → then adaptation via diuresis.
- Orthostatic intolerance on return to Earth → reduced blood volume + autonomic dysfunction → syncope on standing.
- Cardiac atrophy → reduced mass (disuse) → ↓stroke volume → ↓exercise capacity.

**Countermeasures**: exercise (resistive + aerobic), fluid loading, compression garments, lower body negative pressure (LBNP), salt supplementation.

#### 42.8 The pregnant circulation: revisiting Ch 12 and Ch 30

**Pregnancy hemodynamics** (beyond Parts I–II):
- Plasma volume ↑40–50% → hemodilution → ↓Hb (physiologic anemia).
- CO ↑30–50% (peak ~28 weeks) → ↑HR, ↑SV, ↓SVR (progesterone → vasodilation).
- MAP initially falls (vasodilation) then rises (volume expansion); preeclampsia → hypertension + proteinuria + organ dysfunction.
- Supine hypotensive syndrome → IVC compression by uterus → ↓venous return → ↓CO → syncope; relieved by left lateral position.
- Peripartum cardiomyopathy → dilated cardiomyopathy → HF; usually recovers but can be fatal.

#### 42.9 The athlete's circulation: exercise training adaptation

**Endurance athlete's heart**:
- ↑LV mass (eccentric hypertrophy) → ↑SV → ↑CO at rest and exercise.
- ↓HR (resting bradycardia 40–60 bpm) → ↑SV → same CO.
- ↑VO₂max → ↑O₂ delivery → ↑exercise capacity.
- "Athlete's heart" is *physiologic*—distinguished from pathology by normal diastolic function, normal filling pressures, and normal biomarkers.

**Strength/power athlete**:
- ↑LV mass (concentric hypertrophy) → ↑wall thickness → ↑SVR → hypertension risk.
- Higher BP at rest and exercise.

---

### CHAPTER 43 — QUANTITATIVE METHODS: MEASURING WHAT THE CIRCULATION IS DOING

#### 43.1 The measurement problem

The cardiovascular system is a dynamic, three-dimensional, nonlinear system. We cannot measure it directly—we must infer its state from indirect observations. This chapter treats the quantitative methods used to measure hemodynamics: pressure, flow, resistance, compliance, and the derived indices that guide clinical decisions.

#### 43.2 Direct pressure measurement

**Invasive (gold standard)**:
- **Arterial line**: continuous BP via catheter in radial/femoral artery → beat-to-beat MAP, SBP, DBP, pulse pressure. Used in ICU, OR, shock.
- **Central venous catheter (CVC)**: CVP via catheter in SVC/IVC → right atrial pressure → estimate of RV preload and volume status.
- **Pulmonary artery catheter (PAC)**: measures RA, RV, PA, PCWP pressures → CO (via thermodilution or Fick), SVR, PVR, mixed venous O₂. The "right heart cath" is the gold standard for hemodynamic assessment but is invasive and carries risk.

**Non-invasive**:
- **Sphygmomanometry**: auscultatory (Korotkoff sounds) or oscillometric (oscillation amplitude) → SBP/DBP. Accurate to ±5–10 mmHg; affected by cuff size, position, technique.
- **Finger plethysmography**: photoplethysmography (PPG) → pulse waveform → BP estimation (calibrated to cuff or oscillometric).
- **Pulse wave velocity (PWV)**: measure pulse transit time between two arterial sites → estimate of arterial stiffness → surrogate for BP and CV risk.

#### 43.3 Flow measurement

**Direct (gold standard)**:
- **Fick method**: CO = VO₂ / (CaO₂ − CvO₂). Requires measurement of VO₂ (expiratory gas analysis), arterial O₂ content (ABG + Hb), and mixed venous O₂ content (PA catheter). The Fick is the *gold standard* for CO because it is independent of geometric assumptions.
- **Thermodilution**: inject cold saline into RA → measure temperature change in PA → Stewart–Hamilton equation → CO. Requires PAC; accurate for steady-state but affected by tricuspid regurgitation and rapid changes.
- **Indicator dilution**: inject dye (indocyanine green) or cold saline → measure concentration curve → area under curve → CO. Gold standard for research but invasive.

**Non-invasive**:
- **Echocardiographic Doppler**: measure flow velocity (LVOT, RVOT, mitral, tricuspid, aortic, pulmonary) → SV = CSA × VTI → CO = SV × HR. Requires good acoustic windows; operator-dependent.
- **Thoracic impedance (ICG)**: measure thoracic impedance changes with each beat → estimate SV and CO. Non-invasive but less accurate than echo or Fick.
- **Pulse contour analysis (PiCCO, Vigileo, FloTrac)**: analyze arterial pressure waveform → estimate SV, CO, SVR. Requires calibration (PiCCO) or is uncalibrated (FloTrac); affected by arrhythmias, vasoconstriction, low CO.
- **MRI phase-contrast**: measure flow velocity in aorta/pulmonary artery → CO. Gold standard for research; expensive, time-consuming.

#### 43.4 Derived hemodynamic indices

**Systemic vascular resistance (SVR)**:
- SVR = 80 × (MAP − CVP) / CO (in dyn·s·cm⁻⁵).
- Normal SVR ~900–1400 dyn·s·cm⁻⁵.
- Low SVR (<800): sepsis, anaphylaxis, liver failure, AV fistula, early SIRS.
- High SVR (>1400): hypertension, hypovolemia, cardiogenic shock, cold shock.

**Pulmonary vascular resistance (PVR)**:
- PVR = 80 × (mPAP − PCWP) / CO.
- Normal PVR <250 dyn·s·cm⁻⁵ (or <3 Wood units).
- High PVR: pulmonary hypertension (primary or secondary to LV failure, lung disease, PE).

**Cardiac power output (CPO)**:
- CPO = (MAP × CO) / 451 (in watts).
- Normal CPO ~1.0–1.5 W.
- CPO <0.6 W: severe cardiogenic shock (SCAI stage C/D).
- CPO is a better prognostic marker than CO alone because it integrates pressure and flow.

**Oxygen delivery (DO₂)**:
- DO₂ = CO × CaO₂ = CO × (1.34 × Hb × SaO₂ + 0.003 × PaO₂).
- Normal DO₂ ~900–1100 mL/min.
- DO₂ <600 mL/min: critical tissue hypoxia → anaerobic metabolism → lactic acidosis.

**Oxygen extraction ratio (O₂ER)**:
- O₂ER = (CaO₂ − CvO₂) / CaO₂ = VO₂ / DO₂.
- Normal O₂ER ~25–30%.
- O₂ER >40%: increased extraction (hypovolemia, low CO, high demand); O₂ER >60%: critical.

**Mixed venous oxygen saturation (SvO₂)**:
- SvO₂ = CvO₂ / CaO₂ ≈ 70–75% (or ScvO₂ from SVC ~65–70%).
- SvO₂ <60%: low O₂ delivery or high O₂ consumption → shock, sepsis, severe anemia.
- SvO₂ >80%: high O₂ delivery or low consumption → sepsis (impaired utilization), hyperoxia, liver failure.

**Transpulmonary thermodilution (PiCCO)**:
- Gold standard for CO/SVR/SVV measurement; requires central venous + arterial catheter; provides continuous CO, SV, SVV, EVLW (extravasular lung water).

#### 43.5 Arterial waveform analysis

The arterial pressure waveform contains information about cardiac function and vascular properties:

**Systolic upstroke (dicrotic notch)**:
- Rapid upstroke → contractile function (dP/dt max).
- Slurred upstroke → AS, LV dysfunction, low SV.
- Pulsus parvus et tardus → severe AS.
- Pulsus bisferiens → AR or HOCM.
- Pulsus alternans → severe LV failure.
- Pulsus paradoxus → tamponade, asthma, PE (>10 mmHg inspiratory drop).

**Dicrotic notch and diastolic decay**:
- Dicrotic notch → aortic valve closure → marker of end-systole.
- Diastolic decay slope → arterial compliance (steeper = stiffer arteries = higher pulse pressure).
- Anacrotic notch → proximal obstruction (AS).

**Pulse pressure amplification**:
- Peripheral arteries (radial, femoral) have higher pulse pressure than central (aorta) due to wave reflection.
- Augmentation index (AIx) → measure of wave reflection → marker of arterial stiffness → CV risk.
- Pulse pressure amplification ratio → central vs. peripheral pulse pressure → surrogate for vascular age.

#### 43.6 Echocardiographic hemodynamics (expanding Ch 29)

**Left ventricular function**:
- EF (ejection fraction): SV/EDV → normal >55%; <40% = HFrEF; 40–50% = HFmrEF; >50% = HFpEF.
- GLS (global longitudinal strain): −18 to −22% normal; >−16% = impaired; more sensitive than EF.
- Diastolic function: E/A ratio, E/e′ ratio, LAVI, TR velocity → grade I–III diastolic dysfunction.

**Right ventricular function**:
- TAPSE (tricuspid annular plane systolic excursion): >17 mm normal; <17 = RV dysfunction.
- S′ (systolic velocity): >9.5 cm/s normal.
- RV FAC (fractional area change): >35% normal.
- RVSP (RV systolic pressure): estimated from TR jet + RAP → surrogate for PA systolic pressure.

**Valvular hemodynamics**:
- AS severity: Vmax, mean gradient, AVA (continuity equation), AVAi, DVI.
- AR severity: vena contracta width, PISA, regurgitant volume/area.
- MS severity: MVA (planimetry), mean gradient, PHT.
- MR severity: EROA, regurgitant volume/area, flail leaflet.

**Pulmonary hemodynamics**:
- mPAP: estimated from TR jet + RAP.
- PAWP: estimated from E/e′ ratio or directly by echo.
- PVR: estimated from TR jet + IVC + RVOT velocity.

#### 43.7 Invasive hemodynamic assessment (expanding Ch 27)

**Right heart catheterization (RHC)**:
- Indications: unexplained HF, pulmonary hypertension evaluation, shock, pre-transplant assessment, congenital heart disease.
- Measurements: RA, RV, PA (systolic/diastolic/mean), PCWP, CO, SvO₂, mixed venous O₂.
- Derived: SVR, PVR, TPG, DO₂, VO₂, CPO, shock index (HR/SBP).
- Waveforms: RA (a, v waves), RV (systolic upstroke), PA (dicrotic notch), PCWP (a, v waves).

**Left heart catheterization (LHC)**:
- Indications: ACS, pre-PCI, valvular disease, cardiomyopathy, congenital heart disease.
- Measurements: LV pressures, aortic pressures, CO (Fick or thermodilution), coronary angiography.
- Derived: LVEDP, LVEDV (via conductance catheter), SV, EF, SVR, coronary flow reserve.

#### 43.8 Biomarkers: the biochemical window into hemodynamics

**Troponin** (cTnI, cTnT):
- Marker of myocardial necrosis → MI, myocarditis, PE, HF, sepsis, renal failure.
- High-sensitivity troponin (hs-cTn) → detects smaller infarcts → earlier diagnosis.
- Delta troponin (rise/fall over 1–3 h) → distinguishes acute from chronic elevation.

**BNP/NT-proBNP**:
- Marker of ventricular stretch → HF, volume overload, renal failure, sepsis.
- BNP <100 pg/mL → low likelihood of HF; BNP >400 pg/mL → high likelihood.
- NT-proBNP more stable, longer half-life → better for chronic HF monitoring.

**Lactate**:
- Marker of tissue hypoxia → shock, sepsis, hypoperfusion, seizures, drugs.
- Lactate >2 mmol/L → tissue hypoxia; >4 mmol/L → severe shock; clearance <2 mmol/L/h → poor prognosis.
- Type A (anaerobic, hypoxia) vs. Type B (non-hypoxic, drugs, liver disease, malignancy).

**SvO₂/ScvO₂**:
- Marker of O₂ delivery vs. consumption → shock, sepsis, HF.
- SvO₂ <60% → critical; ScvO₂ <65% → high O₂ extraction.

#### 43.9 Imaging modalities

**Echocardiography** (expanding Ch 29):
- TTE (transthoracic): first-line, non-invasive, real-time, no radiation.
- TEE (transesophageal): higher resolution, better for valves, endocarditis, aortic dissection.
- Stress echo: exercise or dobutamine stress → assess for ischemia, viability, dynamic obstruction.

**Cardiac MRI**:
- Gold standard for LV/RV volumes, EF, myocardial mass, scar, viability.
- Phase-contrast flow → CO, valvular regurgitation, shunts.
- T1/T2 mapping → edema, fibrosis, amyloidosis.

**CT**:
- Coronary CT angiography (CCTA) → coronary anatomy, plaque, stenosis.
- CT pulmonary angiography (CTPA) → PE.
- CT for aortic dissection, pulmonary hypertension, congenital heart disease.

**Nuclear cardiology**:
- Myocardial perfusion imaging (MPI) → ischemia, infarct, viability.
- PET → viability, inflammation, hibernation.
- MUGA → EF, wall motion.

#### 43.10 Hemodynamic modeling: from measurements to mechanisms

**Windkessel models**:
- 2-element Windkessel: compliance + resistance → predicts pressure decay.
- 3-element Windkessel: compliance + resistance + characteristic impedance → more accurate.
- Parameters estimated from pressure waveform → arterial stiffness, wave reflection.

**Lumped-parameter models**:
- Model the circulation as resistors (resistance vessels), capacitors (compliant vessels), inductors (blood inertia), and pressure sources (heart).
- Used to simulate BP, CO, regional flows under different conditions.
- Limitations: assume linearity, lumped parameters, no spatial heterogeneity.

**Distributed-parameter models**:
- Model the circulation as a network of tubes with distributed resistance, compliance, inertia.
- More accurate for wave propagation, reflection, regional differences.
- Computationally expensive; used for research, not clinical decision-making.

**Machine learning**:
- ML models trained on large datasets → predict CO, SVR, outcomes from routinely available data.
- Potential for real-time hemodynamic monitoring without PAC.
- Limitations: black-box nature, need for validation, risk of bias.

#### 43.11 The limits of measurement

Every hemodynamic measurement is an inference, and every inference has error:

- **Temporal vs. spatial resolution**: invasive catheters give beat-to-beat pressure but only at the catheter tip; echo gives spatial mapping but frame-rate-limited temporal resolution; MRI gives both but averages over cardiac cycles.
- **The averaging problem**: most "pressures" are time-averaged over a cardiac cycle—true instantaneous pressure varies by ~40 mmHg within each beat. Clinical decisions are made on means, which is correct for perfusion but obscures pulsatility effects (e.g., cerebral autoregulation responds to pulse pressure, not just MAP).
- **The observer effect**: measurement itself can alter the system—arterial lines cause thrombosis and infection; PACs cause arrhythmias and pulmonary infarction; even cuff inflation transiently occludes the brachial artery.
- **The population vs. individual problem**: normal ranges are population means; an individual patient's "normal" may differ. A MAP of 65 is adequate for most but lethal for a patient with chronic hypertension whose autoregulatory curve has shifted rightward.
- **The missing variable problem**: we measure pressure, flow, and derived indices—but we cannot directly measure tissue perfusion, microvascular flow, or cellular O₂ utilization. SvO₂ is a surrogate; lactate is a surrogate; urine output is a surrogate. The true endpoint—adequate cellular metabolism—is inferred, not measured.

The principle: **hemodynamic monitoring is a window, not a photograph.** It reveals the state of the system at a moment, through a particular lens, with a particular error. Clinical judgment integrates the measurement with the clinical context—the trend over time, the response to therapy, and the patient's trajectory.

---

### Worked examples — Part III-E (control systems)

**Example 28 — Baroreflex gain calculation.** Supine: MAP 85, HR 70. Stand: MAP 70, HR 95. Baroreflex gain = ΔHR/ΔMAP = (95−70)/(70−85) = 25/−15 = −1.67 bpm/mmHg. Normal gain is −1 to −3; this patient has normal baroreflex function. If gain were −0.5, the patient would have impaired baroreflex (e.g., autonomic neuropathy).

**Example 29 — SVR calculation.** MAP 75, CVP 12, CO 4.5 L/min → SVR = 80×(75−12)/4.5 = 80×63/4.5 = 1120 dyn·s·cm⁻⁵. Normal SVR (~900–1400) → this is a normotensive patient with normal vascular tone. If SVR were 600, it would suggest vasodilation (sepsis); if 1800, vasoconstriction (hypovolemia or cardiogenic shock).

**Example 30 — DO₂ calculation.** CO 5.0 L/min, Hb 12 g/dL, SaO₂ 98% → CaO₂ = 1.34×12×0.98 + 0.003×100 = 15.75 + 0.3 = 16.05 mL/dL → DO₂ = 5.0×16.05×10 = 802 mL/min. Below normal (~900–1100) → marginal O₂ delivery; if CO falls to 4.0 → DO₂ = 642 mL/min → critical hypoxia.

**Example 31 — SvO₂ interpretation.** SvO₂ 55% → low → high O₂ extraction (CO low, demand high, or both) → shock, sepsis, severe anemia. SvO₂ 85% → high → low O₂ extraction (sepsis with impaired utilization, hyperoxia, liver failure) or high CO with low demand.

**Example 32 — Cardiorenal syndrome type 1.** HF patient: MAP 65, CVP 20, CO 3.5 → renal perfusion pressure = MAP − CVP = 45 mmHg → below autoregulatory range → AKI. Treatment: diuresis (↓CVP), vasodilators (↓afterload), inotropes if needed → restore renal perfusion pressure.

---

## INTERIM NOTE — PART III-E (CONTROL SYSTEMS)

This part adds Chapters 40–43 to the deepening pass: feedback control of the circulation (sensors, integrators, effectors, baroreflex dynamics, spontaneous oscillations, multi-loop control), organ crosstalk (cardiorenal, cardiorespiratory, neurocardiac, gut–liver–cardiovascular, hematologic–cardiovascular, endocrine–cardiovascular, immune–cardiovascular axes), environmental and metabolic responses (fasting, cold, altitude, circadian variation, sleep, dehydration, microgravity, pregnancy, athlete's heart), and quantitative methods (pressure, flow, resistance, compliance measurement; derived indices; imaging; biomarkers; hemodynamic modeling). All content is analyzed through the pump–conduit–controller framework and the quantitative discipline of pressure, flow, resistance and cardiac output determinants.

**Domain status after Part 007**: ~25,800 (Parts I–II) + ~6,500 (Part III-A) + ~6,300 (Part III-B) + ~6,650 (Part III-C, ECG/devices) + ~6,640 (Part III-D, emergencies) + ~7,000 (Part III-E, control systems) ≈ **~59,000 words**. The ~75,000-word target still requires ~16,000 more words—Part III-F (glossary, bibliography, final synthesis) and a final quality audit.

*End of Part III-E (CONTROL SYSTEMS). All values are population means for a 70-kg adult unless stated; clinical values vary. This is educational physiology, not clinical guidance.*
