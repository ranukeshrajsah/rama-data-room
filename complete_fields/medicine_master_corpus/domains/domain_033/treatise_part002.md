---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part002.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 33 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 002"
blueprint_reference: "`blueprint/department_07_diagnostics.md`"
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise on the Physics, Practice, Interpretation and Future of Medical Imaging

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 33 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 002
**Blueprint reference:** `blueprint/department_07_diagnostics.md`

---

## TREATISE — PART 002: ADVANCED IMAGING, INTERVENTIONAL RADIOLOGY, REGIONAL IMAGING AND MODERN PRACTICE

### 5 (continued) Magnetic resonance imaging: advanced tissue characterization and clinical protocols

#### 5.8 Clinical protocol architecture

MRI examination design is protocol-driven: each clinical question maps to a sequence combination. A standard brain MRI includes sagittal T1 (anatomy), axial T2/FLAIR (pathology), axial DWI/ADC (restricted diffusion), axial GRE/SWI (blood products, calcification), and post-contrast 3D T1 (enhancing lesions). Spinal protocols image sagittal T1/T2/STIR over the region of interest plus axial T2 through levels of interest. MSK protocols use PD-weighted sequences with fat saturation in at least two planes plus targeted sequences (e.g., MR arthrography with intra-articular gadolinium for labral/rotator-cuff detail).

Sequence parameters interact: TR controls T1 weighting (long TR → less T1 weighting); TE controls T2 weighting (long TE → more T2 weighting). Flip angle matters in gradient-echo (low flip → T2\*-weighted "FLASH/GRASS"; high flip → T1-weighted "SPGR/MPRAGE"). Parallel imaging (SENSE/GRAPPA) uses multiple receiver coils to undersample k-space → faster scans at cost of some SNR and possible aliasing artifacts.

#### 5.9 MRI safety deep-dive

The physics of the static field creates unique hazards: ferromagnetic objects experience force proportional to field gradient (projectile effect — documented deaths from oxygen cylinders); time-varying gradient fields induce currents in conductive loops (nerve stimulation, rare burns at skin loops or tattoos with metallic pigment); RF fields deposit energy measured as **SAR** (specific absorption rate, W/kg; FDA limits whole-body ≤4 W/kg, head ≤3 W/kg averaged over 15 min). Quench events release cryogenic helium — an asphyxiation hazard in enclosed rooms. Screening is therefore a formal process: MRI safety questionnaire, verification of implant MR-conditionality (manufacturer conditional labeling specifies field strength and sequence restrictions), and — for orbit — plain radiograph to exclude occult metallic foreign body before any head/neck scan.

---

### 6 Nuclear medicine: PET, SPECT and radionuclides

#### 6.1 Physical principles

Nuclear medicine images *function*, not anatomy: a radiopharmaceutical — a biologically targeted molecule labeled with a radioactive isotope — is administered (IV, oral, inhaled), distributes according to physiology/metabolism/receptor binding, and its decay emits photons detected externally.

**Gamma camera** (Anger camera): a large sodium-iodide crystal converts gamma photons to light flashes; an array of photomultiplier tubes behind a lead collimator (parallel holes for planar imaging, converging/fan-beam for SPECT) localizes each event by centroid of light distribution. Energy window discrimination (photopeak ±10–20%) rejects scattered photons.

**SPECT**: gamma camera rotated 180–360° around the patient acquires projections; tomographic reconstruction (FBP or iterative — e.g., OSEM with attenuation and scatter correction) produces transaxial slices — true 3D functional images. SPECT/CT combines the functional map with CT anatomy for attenuation correction and localization.

**PET**: positron emitters (¹⁸F, ⁶⁸Ga, ¹¹C, ¹³N, ¹⁵O) decay by β⁺ emission; the positron annihilates with an electron within ~1–3 mm, producing two 511-keV photons emitted at ~180°. **Coincidence detection** (ring of detectors around the patient) identifies paired events arriving within a nanosecond window and ~180° apart → line of response; tomographic reconstruction yields images. No collimator is needed (inherent electronic collimation) → higher sensitivity than SPECT but requires on-site or regional cyclotron for short-lived isotopes (¹⁸F half-life 110 min).

**PET/CT** and **PET/MRI** hybridize functional PET data with anatomic CT/MRI — the current clinical standard.

#### 6.2 Key radionuclides and radiopharmaceuticals

| Isotope | Half-life | Emission | Agent | Application |
|---------|-----------|----------|-------|-------------|
| ⁹⁹ᵐTc | 6 h | γ 140 keV | sestamibi, MDP, MAA, DTPA, pertechnetate | myocardial perfusion, bone scan, lung V/Q, renal, thyroid, WBC |
| ¹²³I | 13 h | γ 159 keV | sodium iodide | thyroid uptake/scan (less internal dose than ¹³¹I) |
| ¹³¹I | 8 d | β⁻ + γ | sodium iodide, MIBG, tositumomab | thyroid therapy, neuroendocrine therapy, radioimmunotherapy |
| ¹⁸F | 110 min | β⁺ | FDG | oncology, neurology, cardiology (workhorse PET) |
| ⁶⁸Ga | 68 min | β⁺ | DOTATATE, PSMA-11 | neuroendocrine tumors, prostate cancer |
| ¹¹¹In | 2.8 d | γ | octreotide, ibritumomab | neuroendocrine, lymphoma therapy planning |
| ²⁰¹Tl | 73 h | γ | thallous chloride | historical myocardial perfusion |
| ⁶⁷Ga | 78 h | γ | gallium citrate | infection/inflammation imaging (largely replaced) |
| ¹⁵³Sm, ⁹⁰Y | days–2.7 d | β⁻ | samarium lexidronam, Y-90 microspheres | bone pain palliation, radioembolization (theranostics) |

**¹⁸F-FDG** (fluorodeoxyglucose): glucose analog trapped in cells after hexokinase phosphorylation (cannot proceed to glycolysis — "metabolic trapping"). Uptake proportional to glucose metabolism → malignant tumors (Warburg effect), activated inflammatory cells, brain, myocardium. Standard oncology PET.

#### 6.3 Clinical applications

- **Oncology (PET/CT)**: initial staging (lung, lymphoma, melanoma, colorectal, breast, esophageal, head/neck, pancreatic, ovarian), restaging, treatment response assessment (often earlier than anatomic change — PERCIST criteria), recurrence detection, radiation therapy planning, biopsy guidance. Physiologic uptake sites that mimic disease: brain, myocardium (variable — often suppressible), brown fat (symmetric supraclavicular/mediastinal; can be suppressed with warm environment or β-blockers), renal excretion, bowel, salivary glands, muscle (post-exercise).
- **Neuroendocrine tumors**: ⁶⁸Ga-DOTATATE PET targets somatostatin receptor 2 → detects well-differentiated NETs with superior sensitivity to FDG for indolent disease; pairs with ¹⁷⁷Lu-DOTATATE therapy (theranostics — same target for imaging and treatment).
- **Prostate cancer**: ⁶⁸Ga-PSMA-11 PET detects prostate-specific membrane antigen → superior to conventional imaging for biochemical recurrence, staging high-risk disease; PSMA PET/CT or PET/MRI.
- **Neurology**: FDG PET for epilepsy focus localization (interictal hypometabolism), dementia differential (Alzheimer's posterior cingulate/temporoparietal hypometabolism), brain tumor grading support.
- **Cardiology**: myocardial viability (FDG uptake in hypoperfused-but-viable myocardium on MPS/FDG PET); MPI with ⁹⁹ᵐTc sestamibi (SPECT or PET).
- **SPECT applications**: myocardial perfusion imaging (stress/rest — ischemia, infarct), bone scintigraphy (metastases — "superscan" in prostate/breast; osteomyelitis, fracture, Paget's), V/Q lung scan (PE — with CTPA largely replaced but still useful in pregnancy/renal failure), renal scans (MAG3/DMSA for function/obstruction/cortical scars), thyroid uptake (hyperthyroid workup), labeled WBC scans (infection), Meckel's diverticulum, parathyroid (sestamibi).

#### 6.4 Quantification and reporting

PET images can be displayed as SUV (standardized uptake value): SUV = tissue activity concentration / (injected dose / body weight). SUVmax is the standard semi-quantitative metric for lesion characterization and response assessment (PERCIST: ≥30% and ≥0.8 SUL unit change = response). Harmonization matters: uptake time (typically 60±10 min post-FDG injection), blood glucose (should be <200 mg/dL), and scanner calibration affect comparability.

#### 6.5 Safety and radiation

Effective doses: FDG PET/CT ~10–25 mSv (dominated by CT component; PET alone ~5–7 mSv). Total-body PET scanners (long axial FOV, uEXPLORER-class) improve sensitivity ~40× → lower dose or faster scans. Radiation safety follows ALARA (Ch. 10); breastfeeding guidance exists per isotope (e.g., FDG: interrupt ~12–24 h). Patients should be warm, quiet, and fast 4–6 h pre-FDG (reduces muscle uptake).

---

### 7 Interventional radiology

#### 7.1 Scope and principles

Interventional radiology (IR) performs minimally invasive procedures under imaging guidance — the bridge between diagnosis and surgery. Core principles: percutaneous access, image-guided needle/device placement, and therapeutic delivery — all performed with the same imaging modalities (fluoroscopy, CT, ultrasound, MRI guidance).

#### 7.2 Diagnostic interventions

- **Image-guided biopsy**: fine-needle aspiration (FNA), core needle biopsy (automated or vacuum-assisted), and incisional/excisional techniques under US, CT, or MRI guidance. Applications: lung nodule (transthoracic — pneumothorax risk ~15–25%), liver lesion, renal mass (US/CT-guided), breast (stereotactic — see Ch. 8), bone lesion, lymph node, pancreatic mass (EUS-guided FNA — endoscopic, not IR), soft-tissue mass. Tract seeding risk is low (~0.01% for core biopsy; debated for FNA — NCCN considers tract seeding not a contraindication for most cancers when needle tract can be excised).
- **Fluoroscopy-guided procedures**: upper GI series/enteroclysis for obscure GI bleeding localization; ERCP adjuncts.
- **Drainage**: percutaneous abscess drainage (US/CT-guided catheter — pigtail catheters), pleural effusion/empyema (pigtail or small-bore catheter vs chest tube), biliary drainage (PTC/PTBD — percutaneous transhepatic cholangiography/drainage for obstruction), nephrostomy (obstructed infected kidney), ascites drainage.

#### 7.3 Vascular interventions

- **Angiography**: catheter-based contrast injection — diagnostic gold standard for many vascular questions; adjuncts: CO₂ or gadolinium for iodinated-allergy/renal-failure patients.
- **Angioplasty and stenting**: peripheral arterial disease (iliac, femoropopliteal, renal), dialysis access salvage, vertebral/carotid (protected), subclavian steal. Drug-coated balloons reduce restenosis.
- **Embolization**: hemorrhage control (trauma — Gelfoam, coils, particles), variceal bleeding (BRTO/TIPS adjuncts), uterine fibroid embolization (UFE), prostatic artery embolization (BPH), AVMs/AVFs (nidal embolization — Onyx, n-BCA), bronchial artery embolization for hemoptysis, portal vein thrombosis/TIPS creation, pre-operative embolization (renal cell carcinoma, meningioma).
- **Thrombolysis/thrombectomy**: catheter-directed thrombolysis (tPA infusion), mechanical thrombectomy for PE (catheter-directed), DVT thrombolysis (pharmacomechanical — CDT), stroke thrombectomy (within 24 h window for selected patients — major advance).
- **TIPS** (transjugular intrahepatic portosystemic shunt): creates shunt between portal and hepatic veins for refractory variceal bleeding/ascites; requires careful patient selection (MELD score thresholds).
- **Chemoembolization (TACE)**: intra-arterial chemotherapy + embolic particles for hepatocellular carcinoma and neuroendocrine metastases; drug-eluting beads (DEB-TACE) variant.
- **Radioembolization (Y-90)**: microspheres loaded with yttrium-90 deliver targeted internal radiation — lobar or segmental treatment for HCC, colorectal liver mets, NETs; requires careful lung-shunt assessment.
- **Ablation**: thermal (radiofrequency RFA, microwave MWA), cryoablation, irreversible electroporation (IRE — spares vessels/nerves), laser — for liver, kidney, lung, bone tumors, thyroid (RFA for benign thyroid nodules), prostate.

#### 7.4 Non-vascular interventions

- **Vertebroplasty/kyphoplasty**: cement injection for osteoporotic compression fractures — pain relief; kyphoplasty adds balloon cavity creation for height restoration.
- **Biopsy of deep structures** avoiding surgery; **percutaneous nephrolithotomy (PCNL)** drainage/staging for large stones; **biliary stenting**; **cyst sclerotherapy** (renal, peritoneal).
- **Genicular artery embolization** for knee OA (emerging); **prostatic artery embolization**; **renal denervation** (hypertension — catheter-based radiofrequency/ultrasound ablation of renal sympathetic nerves).

#### 7.5 IR safety

Bleeding risk (coagulopathy correction — platelets >50,000, INR <1.5 typically), infection (sterile technique, antibiotic prophylaxis for biliary/bowel procedures), contrast reactions (premedication, CO₂/gadolinium alternatives, hydration for nephropathy prevention), radiation dose (IR procedures can be lengthy — dose tracking mandatory), and organ injury (pneumothorax after lung biopsy, bile leak after PTC, nontarget embolization).

---

### 8 Regional imaging I: breast, musculoskeletal and neuroradiology

#### 8.1 Breast imaging

**Screening mammography**: low-dose X-ray of compressed breast — two views per breast (craniocaudal CC and mediolateral oblique MLO). Compression spreads tissue (reduces dose and motion blur), separates overlapping structures. Digital breast tomosynthesis (3D mammography) reconstructs thin slices → fewer false positives, better detection in dense tissue. Screening reduces breast-cancer mortality ~20–30% in randomized trials (age 50–69 strongest evidence; 40–49 individualized). Double reading improves sensitivity.

**Diagnostic mammography + ultrasound**: diagnostic workup for palpable lumps, nipple discharge, asymmetry. Ultrasound distinguishes cystic vs solid; BI-RADS ultrasound categories. MRI (contrast-enhanced, high-risk screening and problem-solving): detects occult cancers in dense breasts and BRCA carriers; extremely sensitive but lower specificity.

**Breast biopsy**: stereotactic (mammography-guided) for microcalcifications; US-guided core biopsy standard for masses; MRI-guided for MRI-only lesions. Vacuum-assisted excision for benign lesions.

**BI-RADS lexicon** (ACR Breast Imaging Reporting and Data System): standardized assessment categories 0 (incomplete — needs more imaging), 1 (negative), 2 (benign), 3 (probably benign — <2% malignancy, 6-month follow-up), 4 (suspicious — biopsy recommended; subdivided 4A/4B/4C by likelihood), 5 (highly suggestive of malignancy ≥95%), 6 (known biopsy-proven malignancy). Management is explicitly tied to category — a model for structured reporting.

#### 8.2 Musculoskeletal imaging

**Radiography** remains first-line for fractures, dislocations, arthritis: cortical disruption, periosteal reaction, alignment, joint space narrowing, osteophytes, erosions (rheumatoid — periarticular, MCP/PIP; psoriatic — "pencil-in-cup"), sacroiliitis (bilateral symmetric in AS), bone tumors (Codman triangle, sunburst, onion-skin — Ewing), metabolic bone disease.

**CT**: complex fractures (intra-articular step-off, pelvic ring), spine trauma, bone tumor characterization (matrix — osteoid vs chondroid), postoperative hardware (limited by metal artifact — MAR helps).

**Ultrasound**: dynamic assessment — tendon tears (rotator cuff, Achilles), bursitis, tenosynovitis, joint effusions, guided injections/aspirations, pediatric hip (DDH screening), muscle/tendon injuries.

**MRI**: soft-tissue and marrow — bone contusions (bone bruise pattern in ACL tear), occult fractures, stress fractures (marrow edema + periosteal reaction before radiographic change), meniscal/ligamentous tears, labral pathology, osteomyelitis (marrow edema + enhancement + sinus tract), tumor staging (skip lesions, soft-tissue extension, neurovascular involvement), AVN (serpiginous margin), transient osteoporosis.

**Bone scintigraphy**: whole-body metastasis screen (prostate, breast); SPECT/CT improves localization. **PET/CT**: lymphoma, sarcoma, myeloma staging, infection.

**DXA (dual-energy X-ray absorptiometry)**: osteoporosis diagnosis — T-score ≤−2.5 at lumbar spine/femoral neck = osteoporosis; FRAX integrates clinical risk factors.

#### 8.3 Neuroradiology

**CT**: acute stroke (non-contrast excludes hemorrhage; early signs — loss of gray-white differentiation, hyperdense artery sign, ASPECTS scoring); CTA for large-vessel occlusion; subarachnoid hemorrhage (hyperdense cisterns — "blood in the spaces"); trauma (skull fractures, contusions, epidural/subdural hematoma — biconvex vs crescentic), mass effect, midline shift; hydrocephalus (enlarged ventricles, transependymal edema); tumors (calcium, edema, mass effect — but soft-tissue characterization limited); PTC for CSF leak.

**MRI**: the definitive brain modality —
- **Stroke**: DWI-positive acute infarct within minutes (ADC restriction); PWI-DWI mismatch identifies salvageable penumbra (thrombectomy selection); GRE/SWI detects hemorrhagic transformation.
- **Tumors**: glioma vs metastasis vs lymphoma (restricted diffusion, enhancement patterns); meningioma (dural tail, homogeneous enhancement); pituitary (sagittal/coronal thin-section post-contrast); acoustic neuroma (CPA cistern/ Internal auditory canal — thin T2 CISS/FIESTA shows cranial nerves); medulloblastoma (posterior fossa, restricted diffusion in children).
- **Demyelination**: MS plaques — periventricular ovoid T2/FLAIR hyperintensities "Dawson fingers" (perivenular), juxtacortical, infratentorial, spinal cord — DIS/DIT criteria (McDonald) for diagnosis; enhancing = active.
- **Infection**: brain abscess — ring enhancement with restricted central diffusion (pus), T2 hypointense rim; meningitis (leptomeningeal enhancement post-contrast, FLAIR hyperintensity); encephalitis (temporal lobe T2/FLAIR hyperintensity — HSV pattern).
- **Degenerative**: Alzheimer's — medial temporal lobe atrophy; vascular dementia — subcortical white-matter disease; normal-pressure hydrocephalus — ventriculomegaly out of proportion to sulcal atrophy + DESH sign.
- **Spine**: disc herniation (posterior annular tear, sequestration), spinal stenosis (thecal sac compression), cord compression (signal change — myelomalacia), syringomyelia, Chiari malformation, spinal tumors.
- **Pediatric**: corpus callosum anomalies, cortical malformations, craniosynostosis, leukodystrophies.

**Angiography**: CTA/MRA for aneurysms (3D TOF-MRA or CTA — detection threshold ~3 mm), AVMs (nidus, feeding/draining vessels), venous sinus thrombosis (CTV or MRV — filling defect), dissection.

**Nuclear**: FDG PET for glioma grading/recurrence vs radiation necrosis (spectroscopy/metabolic adjuncts), epilepsy foci; DaTscan (¹²³I-ioflupane) for Parkinsonian syndromes (dopamine transporter deficiency).

---

### 9 Regional imaging II: cardiothoracic, GI/GU and pediatric imaging

#### 9.1 Cardiothoracic imaging

**Chest radiography**: the most common exam — pneumonia, heart failure (cephalization, Kerley B lines, cardiomegaly, effusions), pneumothorax, masses, TB, occupational disease. Systematic interpretation as detailed in §2.6.

**CT chest**:
- Lung cancer screening: annual low-dose CT for high-risk smokers — NELSON/NLST criteria; Lung-RADS classification (1–4X management categories) standardizes nodule follow-up.
- Solitary pulmonary nodule: size-based follow-up (Fleischner Society guidelines — <6 mm generally no follow-up in low-risk; ≥8 mm PET/CT or biopsy).
- Interstitial lung disease: HRCT patterns — UIP (basal/subpleural reticulation, honeycombing, traction bronchiectasis, temporal heterogeneity), NSIP (ground-glass + reticulation), organizing pneumonia (peribronchovascular consolidation), hypersensitivity pneumonitis.
- Pulmonary embolism: CTPA — filling defects in pulmonary arteries; RV/LV ratio for severity.
- Airways: bronchiectasis (signet-ring, tram-track), air trapping, emphysema (low attenuation, bullae), airways disease.
- Pleural disease: effusion characterization, thickening, mesothelioma.

**Cardiac imaging**:
- **Echocardiography** (ultrasound): first-line cardiac imaging — LVEF, wall motion, valves, pericardium, shunts; TTE vs TEE (transesophageal — better resolution, requires sedation); stress echo.
- **Cardiac CT**: coronary calcium scoring (non-contrast), CTA for coronary stenosis, congenital anomalies, aortic disease; high radiation/contrast load limits routine use.
- **Cardiac MRI**: gold standard for function, viability, cardiomyopathy characterization (ischemic vs non-ischemic patterns — LGE distribution), myocarditis, amyloid (ECV mapping), congenital heart disease; stress perfusion CMR.
- **Nuclear cardiology**: SPECT/PET myocardial perfusion imaging (rest/stress — ischemia and infarct-viability); gate SPECT for function; FDG PET for cardiac sarcoid/infection.

#### 9.2 Gastrointestinal and genitourinary imaging

**Upper GI / barium studies**: largely replaced by endoscopy but still used — upper GI series/enteroclysis for mucosal detail (Crohn's strictures, ulcer pattern), small-bowel follow-through/enterography (MR enterography preferred for Crohn's — no radiation, better soft-tissue), esophageal motility (barium swallow — achalasia bird-beak, Zenker diverticulum, webs), swallow studies for aspiration.

**CT abdomen/pelvis**: workhorse — appendicitis (dilated non-filling appendix >6 mm, periappendiceal fat stranding; CT or graded-compression US first in pregnancy/children), bowel obstruction (transition point, closed loop, ischemia — pneumatosis, portal venous gas, lack of enhancement), inflammatory bowel disease (bowel wall thickening, fat wrapping, skip lesions, fistulas, abscesses), diverticulitis, pancreatitis (peripancreatic fat stranding, necrosis — non-enhancing areas), liver lesions (characterization by enhancement pattern), renal colic (stone size/location, hydronephrosis, perinephric stranding; low-dose CT protocols), trauma, oncology staging.

**MRI abdomen**: superior soft-tissue contrast — liver lesion characterization (LI-RADS, see §11), pancreatic cystic lesions (Sendai/Fukuoka guidelines — worrisome features), rectal cancer staging (tumor height, mesorectal fascia involvement, nodal status — determines treatment), prostate (PI-RADS), female pelvis (fibroids, endometriosis, adnexal masses — IOTA/ADNEX criteria), MR enterography for Crohn's.

**CT urography**: replaces IVU — excretory-phase urography for urothelial carcinoma, hematuria workup, stone characterization, transplant planning.

**Ultrasound GU**: renal (hydronephrosis, cysts — Bosniak classification: I–II simple, IIF indeterminate, III–IV complex/malignant → biopsy), bladder (wall thickening, masses, post-void residual), prostate (transrectal — limited screening value), testicular (masses — urgent referral).

**Nuclear GU**: DMSA renal cortical scintigraphy (pyelonephritis scars, differential function), MAG3 renography (obstruction vs dilated non-obstructed — drainage curves), PSMA PET for prostate cancer, FDG for urothelial/renal cell carcinoma staging.

#### 9.3 Pediatric imaging

Children are not small adults — smaller structures, higher radiosensitivity, different pathology spectrum, need for sedation/immobilization, and distinct protocols.

**Dose minimization is paramount**: pediatric CT protocols use weight-based kVp/mA (typically 80–100 kVp), iterative reconstruction; ultrasound and MRI preferred whenever possible (no ionizing radiation); radiographs use collimation and gonadal shielding where feasible (shielding controversial for CT).

**Age-specific pathology**:
- **Neonatal**: surfactant deficiency (RDS — ground-glass, air bronchograms), meconium aspiration, neonatal pneumonia (group B strep), NEC (pneumatosis intestinalis — gas in bowel wall — emergency), congenital diaphragmatic hernia.
- **Infant/child**: intussusception (target/coil-spring sign — US first-line, air enema therapeutic), pyloric stenosis ("olive" mass, target/doughnut sign on US), malrotation/midgut volvulus (upper GI series — corkscrew, duodenal-jejunal junction position), appendicitis (US first, CT only if equivocal), croup (steeple sign), epiglottitis (thumb sign), bronchiolitis (peribronchial cuffing, hyperinflation), otitis media.
- **Neuro**: craniosynostosis, sagittal sinus thrombosis (MRI/MRV), shaken baby (subdural hematomas, retinal hemorrhages), leukodystrophy, hydrocephalus (rapid head growth, splayed sutures, sun-setting eyes).
- **MSK**: DDH (hip ultrasound Graf classification — universal screening in some countries; Pavlik harness treatment), SCFE (slipped capital femoral epiphysis — Klein line on frog-leg view), Perthes disease, osteomyelitis (metaphyseal predilection — transphyseal vessels), Ewing sarcoma vs osteosarcoma (Codman triangle vs sunburst), child abuse skeletal survey.
- **Abdomen**: Wilms tumor, neuroblastoma (calcification, crosses midline — vs Wilms which respects midline), hepatoblastoma, choledochal cyst, hydronephrosis ( antenatal/postnatal US surveillance).

**Pediatric-specific modalities**: fast MRI protocols (feed-and-sleep, no sedation), MR enterography for IBD, whole-body MRI for cancer screening in high-risk syndromes, pediatric nuclear medicine with weight-based dosing.

---

### 10 Radiation protection, artifacts and contrast safety

#### 10.1 Radiation biology and dose limits

**Deterministic effects** (tissue reactions): threshold-dependent, severity increases with dose — erythema (2–5 Gy skin), cataract (~0.5–5 Gy lens), sterility (~2.5–3.5 Gy gonads). **Stochastic effects** (cancer, heritable): no threshold assumed — probability increases with dose; LNT (linear no-threshold) model governs radiation protection.

**Regulatory limits** (ICRP/NRC-style; typical occupational limits):
- Effective dose: 20 mSv/year averaged over 5 years (max 50 mSv in any single year)
- Equivalent dose limits: lens 20 mSv/year; skin 500 mSv/year; extremities 500 mSv/year
- Public: 1 mSv/year
- Pregnant worker: embryo/fetus ≤1 mSv during entire pregnancy (after declaration)

**Dose descriptors**: air kerma (mGy), absorbed dose, equivalent dose (Sv = Gy × radiation weighting factor; X/γ = 1), effective dose (mSv — tissue-weighted sum reflecting stochastic risk), CTDIvol and DLP for CT, dose-area product (DAP, Gy·cm²) for fluoroscopy, entrance surface dose (ESD) for radiography.

#### 10.2 ALARA in practice

**ALARA** (As Low As Reasonably Achievable): every exposure must be justified (benefit > risk) and optimized (lowest dose achieving diagnostic quality).

Strategies:
- **Justification**: clinical indication documented; appropriateness criteria (ACR Appropriateness Criteria, ACR Select, Choosing Wisely — "don't image for uncomplicated low-back pain <6 weeks", "no imaging for simple syncope without red flags", "no routine pre-op chest X-ray in asymptomatic patients"); decision support in CPOE.
- **Optimization**: collimation (restrict beam to region of interest), filtration (added filtration hardens beam, reduces skin dose), technique selection (kVp/mAs optimization), grid use only when needed, distance (inverse-square), shielding (lead aprons 0.25–0.5 mm Pb equivalent; thyroid shields; gonadal shields where they don't obscure anatomy), pulsed fluoroscopy, last-image hold, virtual collimation, dose modulation (automatic exposure control, tube current modulation).
- **Personnel protection**: time, distance, shielding — minimize time in beam, maximize distance (inverse-square), wear protective apparel; lead glasses for lens protection; badge monitoring (whole-body + collar/fetal badges); scatter awareness (patient is the main scatter source — staff should step away when possible).
- **Patient protection**: dose registries (track cumulative dose); informed consent for high-dose procedures; pregnancy screening (pregnancy test for women of childbearing age before CT — institutional policy); pediatric protocols; follow-up imaging review (justified vs wasted).

**Cumulative dose awareness**: oncology patients may receive dozens of CT/PET scans — lifetime dose tracking matters; imaging appropriateness reviews (peer review, RADPEER scoring) identify over- and under-utilization.

#### 10.3 Artifacts: systematic catalog

**Radiography**: motion blur, under/overexposure, positioning errors (rotation, incomplete inspiration), grid cutoff (off-level/ off-focus), double exposure, processing artifacts (film), detector artifacts (DR — dead pixels, bad columns), scatter/fog, anode heel effect.

**CT**: beam hardening (dark bands/streaks — posterior fossa, shoulders; corrected by software), partial volume averaging (thin structures blurred with neighbors), motion (respiratory — misregistration between slices, "windmill" on MPR; cardiac — ECG gating; metal — severe streaking; MAR algorithms help), ring artifacts (detector calibration errors — concentric rings), aliasing (undersampling in helical), windmill artifact on MPR, cone-beam artifacts (wide-detector scanners).

**Ultrasound**: acoustic shadowing (bone/gas/stones), reverberation (multiple reflections — comet-tail, ring-down), mirror artifact, speed-of-sound error, slice-thickness artifact, anisotropy (tendon angle dependence), side-lobe artifacts, clutter.

**MRI**: motion (patient, pulsatile CSF, bowel peristalsis — ghosting along phase-encode direction), susceptibility (metal — geometric distortion near interfaces; air-tissue boundaries — sinuses, skull base), chemical shift artifact (fat-water misregistration at high field — bright/dark bands at organ boundaries; mitigated by fat saturation or higher bandwidth), wrap-around/aliasing (FOV smaller than anatomy — phase-encoding oversampling), truncation/Gibbs ringing (sharp interfaces — "ringing" near skull), zipper artifact (RF interference — extraneous lines), radiofrequency noise, gradient coil failure artifacts, parallel imaging artifacts (SENSE/GRAPPA — aliasing, SNR loss, residual aliasing), slab boundary artifacts (3D sequences), B0 inhomogeneity shading.

#### 10.4 Contrast reactions and safety

**Iodinated contrast (IV)**:
- Mechanisms: direct histamine release, complement activation, IgE-mediated allergy (true allergy rare ~0.6–3% any reaction; severe anaphylaxis ~0.04%), idiosyncratic.
- Reaction grades (ACR Manual): mild (urticaria, nausea, flushing — observe), moderate (bronchospasm, facial/laryngeal edema, hypotension — treatment), severe (anaphylaxis — epinephrine first-line, airway, IV fluids), life-threatening (cardiac arrest — resuscitation).
- Risk factors: prior contrast reaction (3–8× risk — premedication with corticosteroids ± antihistamines reduces but doesn't eliminate), asthma, atopy, mast cell disorders (elevated tryptase — higher risk), age extremes.
- Nephrotoxicity: contrast-associated AKI (CA-AKI) — risk highest with eGFR <30, diabetes+CKD, dehydration, high contrast volume; preventive: hydration (isotonic saline), minimize contrast volume, hold nephrotoxins, avoid in AKI. Gadolinium-group agents cause NSF (nephrogenic systemic fibrosis — fibrosing disorder in severe renal failure — historical linear agents; macrocyclics safe).
- Extravasation: large-volume infiltration → compartment syndrome risk (hand, foot); monitor injection site; warm compresses, elevation.
- Premedication protocols: prednisone 50 mg PO at 13h, 7h, 1h pre + diphenhydramine; or IV methylprednisolone regimen; for breakthrough reactions.

**Gadolinium**: NSF (avoided with macrocyclic agents + eGFR screening), allergic reactions (rare — similar grading; premedication for prior reaction), gadolinium deposition (brain — minimize repeated linear-agent use; no known clinical consequence but prudent avoidance), pregnancy (avoid unless essential — crosses placenta).

**Barium**: aspiration → chemical pneumonitis (mortality historically high; water-soluble contrast preferred in high-aspiration-risk patients), peritoneal spillage → granulomatous peritonitis (use water-soluble if perforation suspected), constipation/impaction (elderly, dehydration — treat with hydration, laxatives).

**Microbubble ultrasound contrast**: extremely safe (no nephrotoxicity, no ionizing radiation); rare anaphylactoid reactions (~0.01%); contraindications: right-to-left shunt caution (theoretical), severe pulmonary hypertension.

**Emergency preparedness**: contrast reaction carts with epinephrine, airway equipment, IV fluids; trained personnel; post-reaction monitoring (reactions can be biphasic — delayed reactions hours later); documentation and communication to future providers.

---

### 11 Artificial intelligence and structured reporting

#### 11.1 AI in medical imaging

**Definitions**: AI/ML in imaging = algorithms trained on large datasets to detect, classify, or quantify imaging findings. Deep learning (convolutional neural networks, transformers, vision-language models) dominates current applications.

**Applications by stage**:
- **Detection/classification (CAD — computer-aided detection)**: mammographic mass/microcalcification detection (FDA-approved CAD systems since 1998 — improved sensitivity but increased false positives), lung nodule detection on CT, hemorrhage detection on head CT (triage — flag acute hemorrhage for priority reading), fracture detection, intracranial hemorrhage, pulmonary embolism detection on CTPA, colon polyp detection on CT colonography.
- **Quantification**: brain volumetry (atrophy measurement for Alzheimer's/dementia), lesion segmentation (MS plaques, tumor burden — RECIST automation), cardiac function (automated LVEF), bone density (automated DXA analysis), body composition.
- **Workflow**: priority worklists (critical findings flagged first — stroke, hemorrhage, PE), protocol selection, dose optimization, report drafting (voice recognition + LLM-assisted structured reports).
- **Generative AI**: LLM-based report generation from structured findings, patient-facing report simplification, automated differential generation, vision-language models interpreting images directly (research stage — performance approaching but not exceeding radiologists on selected tasks; not yet autonomous).

**Evidence and limitations**: most AI tools perform well on curated datasets but show performance degradation on external data (dataset shift — different scanners, protocols, populations); regulatory approval varies (FDA SaMD — Software as a Medical Device); liability questions unresolved (who is responsible for AI errors — radiologist, vendor, institution?); bias in training data (underrepresentation of certain populations → poorer performance); "automation bias" — radiologists may over-rely on AI outputs; interpretability limited (black-box models); FDA-cleared tools require radiologist oversight — AI augments, not replaces.

**Implementation challenges**: integration with PACS/RIS, validation on local data, monitoring for drift, governance (AI committees, model cards, bias audits), cost-effectiveness evidence (many tools show sensitivity gains without outcome benefit yet).

#### 11.2 Structured reporting and standardized lexicons

Structured reporting converts free-text dictation into coded, standardized data — enabling data mining, quality metrics, AI training, and consistent communication.

**Reporting systems by modality/domain**:
- **BI-RADS** (breast imaging — detailed in §8.1): 0–6 categories with explicit management; includes MRI BI-RADS too.
- **LI-RADS** (liver imaging): categorizes observations in at-risk patients (cirrhosis, HBV) as LR-1 (definitely benign) through LR-5 (definitely HCC — noninvasive diagnosis possible without biopsy in appropriate context) and LR-M (probably/malignant-not-specific-for-HCC); LR-TIV for tumor-in-vein. Standardizes HCC diagnosis across radiologists — critical for transplant eligibility.
- **PI-RADS** (prostate MRI): 1–5 scale for clinically significant cancer likelihood — PI-RADS 1 (very low), 2 (low), 3 (equivocal/intermediate), 4 (high), 5 (very high); guides biopsy decisions; based on T2, DWI/ADC, DCE.
- **Lung-RADS** (lung cancer screening): 1–4X categories — 1–2 negative/benign (12-month follow-up), 3 probably benign (6-month), 4 suspicious (3-month or PET/CT/biopsy), 4X highly suspicious (additional features — spiculation, GGN doubling <1 year). Standardizes screening nodule management per ACR.
- **O-RADS** (ovarian-adnexal): risk stratification for adnexal lesions — O-RADS 1–5; guides follow-up vs surgical referral.
- **TI-RADS** (thyroid ultrasound): composition, echogenicity, shape, margin, echogenic foci → TR1–TR5; TR1–TR2 benign (no FNA), TR4–TR5 biopsy per size thresholds.
- **Bosniak classification** (renal cysts): I–IV categories — I–II simple benign (no follow-up), IIF probably benign (follow-up imaging), III–IV complex (surgical evaluation or biopsy).
- **RADS systems generally**: CAD-RADS (coronary CTA stenosis — 0–5 categories + modifiers N/X), C-RADS (CT colonography — 0–4), PI-RADS, VI-RADS (bladder MRI), Lung-RADS, LI-RADS, O-RADS, TI-RADS, Bosniak, BI-RADS — a family of standardized reporting lexicons.

**Structured report templates**: embedded in reporting systems (voice recognition macros, decision-support). Benefits: consistency, completeness (checklist effect — reduces missed findings), data mining (outcomes research, AI training), billing/coding support, communication clarity. Challenges: template rigidity vs narrative nuance, dictation efficiency, learning curve.

**Critical findings communication**: standardized escalation policies — radiologist must directly communicate critical findings (e.g., tension pneumothorax, aortic dissection, intracranial hemorrhage) to treating clinician with read-back verification; documentation of communication in report; escalation algorithms if unreachable.

#### 11.3 Emerging directions: quantitative biomarkers, theranostics and foundation models

**Quantitative imaging biomarkers**: radiomics extracts hundreds-to-thousands of quantitative features from images (shape, texture, intensity histograms) to build predictive models — e.g., predicting tumor mutation status, treatment response, or prognosis from CT/MRI texture. Deep-learning features ("deep radiomics") supersede hand-crafted features but inherit the same challenges: reproducibility across scanners/protocols, validation, and clinical utility. Efforts to standardize (IBSI — Image Biomarker Standardization Initiative; QIBA — Quantitative Imaging Biomarkers Alliance) address these barriers.

**Theranostics**: the pairing of diagnostic and therapeutic radiopharmaceuticals targeting the same biomarker — ⁶⁸Ga-DOTATATE imaging predicts ¹⁷⁷Lu-DOTATATE therapy response in neuroendocrine tumors; ⁶⁸Ga-PSMA imaging guides ¹⁷⁷Lu-PSMA therapy in prostate cancer; ¹³¹I-MIBG for pheochromocytoma/neuroblastoma. This "see what you treat" paradigm personalizes systemic radionuclide therapy.

**Foundation models and vision-language models**: large multimodal models trained on millions of images + reports can generate reports, answer questions about images, and perform zero-/few-shot tasks — early research shows strong performance on report generation and abnormality detection, but hallucination risk, dataset bias, and lack of prospective validation preclude autonomous clinical use. The likely trajectory: AI handles routine detection/quantification/triage while radiologists focus on complex synthesis, procedure guidance, and multidisciplinary consultation — a redistribution rather than elimination of expertise.

---

### 12 Synthesis and reference archive

This domain has established the conceptual framework for diagnostic imaging: images as representations produced by physical processes with known failure modes; modality selection driven by physics and clinical question rather than habit; ALARA as the ethical and regulatory foundation of every exposure; structured reporting as the communication standard that makes imaging data actionable; and artificial intelligence as augmentation rather than replacement of radiologist expertise. Together, these principles define radiology as a diagnostic discipline — distinct from anatomy textbooks (which teach what structures exist) and pathology atlases (which teach what disease looks like in tissue) — whose object of study is the *in vivo visualization of disease and physiology*. Future installments will deepen: comprehensive normal anatomy and pathology atlases by modality; detailed acquisition protocols; quantitative imaging biomarkers; theranostics; radiation biology at the cellular level; and the emerging frontier of foundation models for imaging.

*Part 002 complete (~6,000 words): advanced MRI sequences/protocols, nuclear medicine (PET/SPECT/radionuclides), interventional radiology, breast/musculoskeletal/neuroradiology, cardiothoracic/GI-GU/pediatric imaging, radiation protection (ALARA, dose limits), artifact catalog, contrast reactions, AI applications, and structured reporting (BI-RADS, LI-RADS, PI-RADS, Lung-RADS, O-RADS, TI-RADS, Bosniak, CAD-RADS). Next installment (Part 003): deepening chapters — comprehensive modality-specific normal anatomy atlases, expanded pathology correlations by organ system, quantitative imaging biomarkers, theranostics, and the synthesis/reference archive to complete the ~75,000-word target.*
