---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 33 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_07_diagnostics.md` (Domain 33 scope: imaging/radiology within the diagnostic engine of the corpus)"
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise on the Physics, Practice, Interpretation and Future of Medical Imaging

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 33 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_07_diagnostics.md` (Domain 33 scope: imaging/radiology within the diagnostic engine of the corpus)

---







## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation |
|----|-------|-----------|
| 0 | Domain charter, scope and method | 2,000 |
| 1 | History and guiding principles of diagnostic imaging | 5,000 |
| 2 | Plain radiography: physics, technique and contrast | 7,000 |
| 3 | Computed tomography: physics, protocols and dose | 7,000 |
| 4 | Ultrasound: principles, modes and Doppler | 7,000 |
| 5 | Magnetic resonance imaging: physics, sequences and contrast | 7,000 |
| 6 | Nuclear medicine: PET, SPECT and radionuclides | 6,000 |
| 7 | Interventional radiology: guidance, biopsy, drainage, embolization | 7,000 |
| 8 | Regional imaging I: breast, musculoskeletal and neuroradiology | 10,000 |
| 9 | Regional imaging II: cardiothoracic, GI/GU and pediatric imaging | 10,000 |
| 10 | Radiation protection, artifacts and contrast safety | 5,000 |
| 11 | Artificial intelligence and structured reporting | 5,000 |
| 12 | Synthesis and reference archive | — |
| | **Total** | **~75,000** |

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–5 (opening)

### 0.1 Domain charter

Diagnostic imaging is the branch of medicine that visualizes the interior of the living body without opening it. It is simultaneously a physics enterprise — the conversion of X-rays, sound, radiofrequency pulses, gamma photons, and magnetic fields into interpretable images — and a clinical discipline — the selection, performance, interpretation, and communication of findings that guide diagnosis and therapy.

This domain treats radiology as a coherent scientific field with its own epistemology. An image is not a picture of disease; it is a *representation* produced by a physical process with known artifacts, limitations, and failure modes. The radiologist's craft lies in understanding both what the image can show and what it cannot. Three principles organize the entire treatise:

1. **Images are data, not truth.** Every modality encodes tissue properties (attenuation, acoustic impedance, relaxation times, tracer uptake) indirectly. Interpretation is an act of inference under uncertainty, governed by Bayesian reasoning about pre-test probability.
2. **Indication precedes technique.** The central clinical skill is deciding *whether* to image, *which* modality, and *when* — a decision that must weigh diagnostic yield against cost, radiation exposure, contrast risk, and the consequences of incidental findings. Imaging without clinical question is waste; imaging without follow-through is harm.
3. **Modality selection follows physics.** Each modality answers different questions: radiographs show anatomy and gross morphology; CT shows cross-sectional attenuation detail; ultrasound shows real-time soft-tissue motion and Doppler flow; MRI shows biochemical tissue contrast; nuclear medicine shows function and metabolism. The skilled imager chooses the tool whose physics matches the clinical question.

The domain draws on the physics archive (X-ray production and interaction, ultrasound propagation, magnetic resonance), the anatomy atlas, the disease encyclopedia, the signs/symptoms archive (for clinical indications), the guidelines archive (appropriateness criteria such as ACR Appropriateness Criteria and Choosing Wisely), the devices archive (imaging hardware), and the epidemiology archive (test performance, screening metrics).

### 0.2 Scope and boundaries

This domain covers: the physics principles underlying each modality; acquisition techniques and protocols; normal anatomy and systematic interpretation; disease patterns by organ system; interventional procedures performed under imaging guidance; radiation protection; artifacts and pitfalls; contrast agent safety; artificial intelligence applications; and structured reporting systems.

Boundary with adjacent domains: **Domain 32 (laboratory diagnostics)** covers in vitro tests; imaging covers in vivo visualization. **Domain 34 (pathology)** owns tissue diagnosis — imaging frequently *leads to* biopsy but does not replace histology. **Domain 31 (clinical reasoning)** owns the diagnostic process; this domain owns the investigative arm of that process. Radiation biology and protection physics are treated here at the clinical level; deeper physics lives in the physics archive.

### 0.3 Method

Each modality chapter follows a consistent architecture: physical principle → instrumentation → image formation and appearance → normal anatomy → systematic interpretation → clinical indications and protocols → artifacts and limitations → safety. Regional chapters are organized by organ system and integrate modalities rather than repeating them. Where appropriate, chapters cite key quantitative relationships (e.g., Hounsfield units, Doppler equations, T1/T2 relaxation times) because in radiology, numbers are part of the craft.

---

### 1. History and guiding principles of diagnostic imaging

#### 1.1 Before radiography: the search for inner vision

The desire to see inside the living body is ancient. Hippocratic and Galenic medicine proceeded by palpation, percussion, and auscultation — indirect inference from surface signs. Percussion (Auenbrugger, 1761; popularized by Corvisart) inferred thoracic pathology from resonance; Laennec's stethoscope (1816) extended hearing into the chest. These were functional probes, not images. Attempts to visualize directly failed because the body is opaque. Even after the discovery of electricity and electromagnetism in the nineteenth century, medicine lacked a penetrating radiation.

#### 1.2 The discovery of X-rays and the birth of radiology

In November 1895, Wilhelm Conrad Röntgen, experimenting with Crookes tubes in Würzburg, observed that a fluorescent screen glowed when placed near the tube even when the tube was covered in black cardboard. He concluded that a new, highly penetrating "X" radiation was being produced. On December 22, 1895, he produced the first radiograph — of his wife Anna Bertha's hand, showing her wedding ring and bones — and within weeks the discovery was announced. Röntgen declined to patent, and within a year X-ray apparatus were manufactured worldwide.

The clinical adoption was astonishingly fast and simultaneously reckless. Within months, radiographs were used for foreign bodies, fractures, and tuberculosis. The first radiation injuries — epilation, dermatitis, and eventually carcinoma — appeared within a decade, teaching medicine its first lesson about radiation dose, decades before dose concepts existed. Antoine Béclère established the first radiology department in Paris (1897); the American Roentgen Ray Society was founded in 1900; the first American Board of Radiology certification dates to 1934.

#### 1.3 The analogue century: fluoroscopy, tomography and film

Early fluoroscopy used barium platinocyanide screens; the patient became the image receptor, and radiologists worked in dim rooms (an early form of radiation protection — distance and shielding — was learned by experience). Image intensifiers (1950s) made fluoroscopy practical and safe enough for routine use. Conventional tomography (linear/planigraphic tomography, 1930s–1970s) blurred out-of-plane structures by moving the tube and film in opposition, producing a "slice" — a conceptual bridge to CT.

Film-screen radiography dominated until the digital revolution. The last decade of the twentieth century saw computed radiography (CR, 1980s), digital radiography (DR, direct flat-panel detectors, late 1990s), and picture archiving and communication systems (PACS) replace film. Digital detectors decouple image acquisition from display, enable post-processing (windowing, magnification, edge enhancement), reduce repeat rates, and enable enterprise-wide distribution — the substrate on which modern radiology operates.

#### 1.4 The tomographic revolution

**Computed tomography.** Hounsfield and Cormack independently developed the mathematics of tomographic reconstruction (Nobel Prize, 1979). The first clinical CT scanner (Atkins Research, London, 1971; EMI) produced axial images of the head in ~4.5-minute scans. The third generation (rotate-translate) design and then helical/spiral scanning (1987) reduced scan times to seconds. Multidetector CT (MDCT, 1998 onward) acquired multiple slices simultaneously, enabling sub-millimeter isotropic voxels, fast coverage, and CT angiography. Modern CT is the workhorse of emergency and oncologic imaging.

**Magnetic resonance imaging.** Nuclear magnetic resonance, discovered by Bloch and Purcell (Nobel 1952), was adapted for imaging by Lauterbur (1973, zeugmatography) and Mansfield (1977, echo-planar imaging; Nobel 2003). MRI reached clinical practice in the 1980s. Its superb soft-tissue contrast, lack of ionizing radiation, and multiplanar capability made it indispensable for brain, spine, musculoskeletal, and pelvic imaging. Rapid gradients, phased arrays, parallel imaging, and later compressed sensing pushed resolution and speed.

**Ultrasound.** Diagnostic ultrasound developed from sonar principles; the first medical applications appeared in the 1940s–1950s (Dussik attempted brain imaging through the skull, 1942, with limited success). Real-time B-mode imaging emerged in the 1960s–70s; Doppler ultrasound followed. Its safety (no ionizing radiation), portability, low cost, and real-time capability secured it as the first-line modality in obstetrics, abdominal, vascular, and cardiac imaging worldwide.

**Nuclear medicine.** The gamma camera (Anger, 1958) enabled planar scintigraphy. Single-photon emission computed tomography (SPECT) followed in the 1970s. Positron emission tomography (PET), based on coincidence detection of annihilation photons from positron emitters (notably ¹⁸F-FDG, introduced clinically in the 1990s), revolutionized oncology, neurology, and cardiology by imaging metabolism rather than anatomy.

**Interventional radiology.** Image-guided procedures emerged alongside each modality: percutaneous biopsy under fluoroscopy/CT (1970s), angioplasty (Grüntzig, 1977, initially fluoroscopic), embolization, and eventually the full spectrum of minimally invasive therapy including TIPS, Y-90 radioembolization, and image-guided ablation.

#### 1.5 Guiding principles of modern radiology

- **Justification and optimization** (ALARA — see Ch. 10): every exposure must be justified by a clinical question and kept as low as reasonably achievable.
- **Systematic interpretation**: a disciplined search pattern (e.g., the ABCDE approach to the chest radiograph) prevents satisfaction-of-search errors.
- **Correlation**: imaging findings must be correlated with clinical history, laboratory data, and prior imaging; the same opacity means different things in different patients.
- **Communication**: the radiology report is a medical-legal document with defined structure; critical findings require direct communication.
- **Incidental findings**: modern imaging detects abundant incidental findings; radiologists must distinguish actionable from ignorable, balancing benefit against cascade harm.

#### 1.6 The contemporary landscape

Radiology today is digital, networked, subspecialized, and AI-augmented. Worklist-driven PACS/RIS integration, voice recognition dictation, enterprise imaging, and cloud distribution have transformed workflow. Radiology information systems track appropriateness metrics; dose registries (e.g., ACR DIR) monitor exposure. Subspecialization (neuroradiology, musculoskeletal, cardiothoracic, breast, pediatric, interventional, nuclear) mirrors clinical specialization. The interpretive bottleneck — radiologist time — has made computer-aided detection, AI triage, and automated reporting active frontiers (Ch. 11).

---

### 2 Plain radiography: physics, technique and contrast

#### 2.1 X-ray production

X-rays are produced when fast electrons strike a target (anode). In an X-ray tube, thermionic emission releases electrons from a heated cathode filament; a potential difference (typically 50–150 kVp) accelerates them across the tube gap to impact the rotating tungsten anode. Two processes generate the emitted spectrum:

- **Bremsstrahlung** ("braking radiation"): electrons decelerate in the nuclear Coulomb field of tungsten atoms, emitting a continuous spectrum of photons up to the maximum energy set by the kVp.
- **Characteristic radiation**: an electron ejects an inner-shell (K or L) electron from a tungsten atom; an outer electron fills the vacancy, emitting a photon of discrete energy (Kα ≈ 59 keV for tungsten, Kβ ≈ 67 keV). Characteristic peaks superimpose on the bremsstrahlung continuum.

Total photon output scales roughly with tube current (mA) × exposure time (s) × kVp². The rotating anode (typically 3,000–10,000 rpm) spreads heat over a focal track, permitting higher mA without melting.

#### 2.2 Interaction with tissue: attenuation

Diagnostic X-ray photons (energies ~20–150 keV) interact with tissue primarily by:

- **Photoelectric effect**: the photon is completely absorbed; probability ∝ Z³/E³ (atomic number cubed, energy cubed inverse). Dominant at low energies and in high-Z materials (bone, iodine, barium). Photoelectric absorption produces the highest image contrast — the basis for contrast agents.
- **Compton scattering**: the photon scatters off a loosely bound electron, losing energy and changing direction; probability depends mainly on electron density and is roughly independent of Z. Compton scatter reaching the detector adds noise and reduces contrast; it is the dominant interaction at higher energies and in low-Z tissue (fat, muscle, lung).

The linear attenuation coefficient μ describes the probability of interaction per unit path length. The **Beer–Lambert law** governs transmission:

> I = I₀ · e^(−μx)

where I₀ is incident intensity, I is transmitted intensity, and x is thickness. Different tissues have different μ: cortical bone (~1.5–2 cm⁻¹ effective at diagnostic energies) attenuates strongly; soft tissue (~0.18–0.20 cm⁻¹) moderately; fat (~0.18) slightly less than muscle; air (~0.0004) negligibly. The *ratio* of attenuations creates image contrast: bone appears white (radiopaque), air black (radiolucent), soft tissues in shades of gray.

**K-edge**: iodine (33.2 keV) and barium (37.4 keV) have K-edges just above typical average beam energies; tuning kVp near the K-edge maximizes photoelectric absorption and hence contrast. This is why iodine contrast works so well and why low-kVp techniques enhance it.

#### 2.3 Image formation and the projection problem

A radiograph is a **two-dimensional projection** of a three-dimensional object: all structures along the beam path are superimposed. This is the fundamental limitation of plain film — a rib fracture may be hidden behind the heart; a lung nodule projected over the hilum may be invisible. The radiographer compensates by obtaining multiple projections (e.g., PA and lateral chest; AP, lateral, and oblique ankle views) so overlapping structures can be separated in at least one view.

Image receptor systems:

- **Film-screen** (historical): X-rays expose silver halide crystals in intensifying screens; light emitted by screens exposes the film. Film has high spatial resolution (~5–10 lp/mm) but narrow dynamic range and requires chemical processing.
- **Computed radiography (CR)**: a photostimulable phosphor plate stores the latent image; a laser scans it, releasing stored energy as light proportional to dose; the signal is digitized.
- **Direct radiography (DR)**: flat-panel detectors (amorphous selenium or cesium iodide scintillator + amorphous silicon photodiodes) convert X-ray energy directly to digital signal. DR offers wide dynamic range, post-processing, dose efficiency, and instant availability.

Detector dose efficiency determines the patient dose needed: more efficient detectors → lower mAs → lower dose. Modern DR panels are ~2–3× more dose-efficient than film-screen.

#### 2.4 Technique factors and the exposure triangle

Three operator-controlled variables govern exposure:

- **kVp (kilovoltage peak)**: controls beam penetration and contrast. Higher kVp → more penetration, lower contrast (longer-scale grays), lower dose for a given detector exposure. Lower kVp → higher contrast but more dose and more motion blur sensitivity. The "15% rule": increasing kVp by 15% halves required mAs.
- **mAs (milliampere-seconds)**: tube current × time; controls the *number* of photons and thus image noise. More mAs → less noise, higher dose.
- **SID (source-to-image distance)**: standard 100 cm for chest, 180 cm for some extremity work; inverse-square law governs intensity.

**Automatic exposure control (AEC)** terminates exposure when the detector receives a preset dose; modern systems use multi-cell ionization chambers or detector feedback. For portable AP films (chest, abdomen) there is no AEC — technique is set manually or by technique charts based on patient thickness.

**Grid**: a lead-strip lattice between patient and detector absorbs scatter (which would otherwise fog the image), at the cost of requiring higher mAs. Ratio (height/thickness) and frequency (lines/cm) characterize grids; focused grids must match beam angle.

#### 2.5 Positioning and projections

Standard projections and their indications:

- **Chest PA**: patient faces the detector; heart appears smaller and truer in size; standard view for most indications. **AP** (portable): magnifies heart, used for supine/ill patients.
- **Lateral chest**: separates anterior from posterior mediastinum; localizes lesions seen on PA film.
- **Decubitus**: patient lies on side with horizontal beam; detects free air (pneumoperitoneum — left lateral decubitus shows air under the right hemidiaphragm) or pleural effusion layering.
- **Abdominal series**: supine + erect (or decubitus) for free air; KUB (kidneys, ureters, bladder) for stones.
- **Extremities**: orthogonal views (AP + lateral or oblique) plus joint above and below.

#### 2.6 Plain radiograph interpretation: the chest film

The chest radiograph remains the single most common radiologic examination and the best teaching vehicle for systematic interpretation. A disciplined approach:

1. **Technical quality**: adequate penetration (vertebral bodies visible behind heart but not too black), adequate inspiration (≥9–10 posterior ribs above diaphragm), correct rotation (medial clavicular heads equidistant from spinous processes).
2. **Airways**: trachea midline; carina at T5–T7; main bronchi patent; no endotracheal tube malposition.
3. **Bones and soft tissues**: ribs, clavicles, humeri, spine; soft-tissue silhouettes, subcutaneous emphysema.
4. **Cardiac silhouette**: cardiothoracic ratio (CTR) >0.5 on PA suggests cardiomegaly; aortic knob, pulmonary arteries.
5. **Mediastinum**: width <8 cm at level of aortic arch; prevascular, paravertebral, subcarinal regions; lymphadenopathy.
6. **Hila and lungs**: hila symmetric; vascular markings; lung fields for masses, nodules, infiltrates, effusions, pneumothorax.
7. **Diaphragm and costophrenics**: right hemidiaphragm higher (liver); costophrenic angles sharp.

Key patterns: **airspace disease** (lobar consolidation — air bronchograms; bronchopneumonia — patchy), **interstitial disease** (reticular, nodular, Kerley B lines in edema), **pleural effusion** (meniscus sign, blunted costophrenic angle), **pneumothorax** (visceral pleural line, absent lung markings peripherally), **cardiomegaly**, **mediastinal widening** (aortic dissection, lymphadenopathy, mass).

#### 2.7 Contrast agents in radiography

Two families of positive contrast:

- **Iodinated contrast** (IV, intrathecal): water-soluble organic iodine compounds. Mechanism: iodine's high Z and K-edge produce photoelectric absorption → opacifies vessels, collecting systems, GI lumen, CNS spaces depending on route. Used for CT, IVU (largely superseded by CT urography), myelography, arthrography, hysterosalpingography, sialography. Osmolality matters: high-osmolar agents (HOCM) caused severe reactions; low-osmolar non-ionic agents (LOCM) are standard. Iso-osmolar agents exist for special populations.
- **Barium sulfate**: insoluble, inert suspension for GI tract (upper GI series, barium swallow, small bowel follow-through, barium enema). Not absorbed — safe even if aspirated (though aspiration causes chemical pneumonitis requiring treatment). Water-soluble contrast (Gastrografin/gastromiro) used when perforation is suspected or for post-surgical checks because barium extravasation in the peritoneum causes severe granulomatous peritonitis.

Negative contrast: air, CO₂, and other gases (pneumoperitoneum studies, pneumothorax induction, double-contrast barium studies where air coats mucosa after barium, arthrograms with air).

#### 2.8 Fluoroscopy

Fluoroscopy provides real-time X-ray imaging using an image intensifier or flat-panel detector coupled to a television chain. Modern systems add **last-image hold**, **pulsed fluoroscopy** (reduces dose vs continuous), **collimation**, and **automatic brightness control**. Dose rates: continuous fluoroscopy ~2–5 mGy/min at the patient entrance; pulsed modes reduce this several-fold. Indications: barium studies, voiding cystourethrography (VCUG), hysterosalpingography, GI fluoroscopy, positioning for interventional procedures, orthopaedic manipulation/reduction.

#### 2.9 Limitations and pitfalls of plain radiography

- **Projection superimposition** — the central limitation; small lesions hide behind bone/heart/vessels.
- **Low contrast resolution** — cannot distinguish soft-tissue planes; CT/MRI required for that.
- **Dose considerations** — chest radiograph ~0.02–0.1 mSv (background-equivalent days); extremity films lower; but cumulative occupational exposure matters for staff.
- **False negatives** — small nodules, early pneumonia, early interstitial disease can be missed; satisfaction-of-search errors common.
- **False positives** — nipple shadows mimicking nodules, skin folds mimicking pneumothorax, cervical ribs mimicking apical masses, bone islands mimicking metastases.

---

### 3 Computed tomography

#### 3.1 Physical principle: from projections to slices

CT reconstructs cross-sectional images from multiple X-ray projections acquired at many angles around the patient. The fundamental equation is the **Radon transform**: each projection measures line integrals of attenuation through the body. Reconstruction — historically filtered back-projection (FBP), now predominantly iterative reconstruction (IR) and deep-learning reconstruction (DLR) — inverts this to produce a map of linear attenuation coefficients.

The output is calibrated in **Hounsfield units (HU)**, defined by the CT number:

> HU = 1000 × (μ_tissue − μ_water) / μ_water

Thus water = 0 HU by definition, air = −1000 HU, cortical bone ~+400 to +1000+ HU, soft tissues typically −50 to +100 HU (fat ~−100, muscle ~+40, blood ~+30–50, enhancing vessels higher). HU values are the quantitative language of CT interpretation and the basis for windowing.

#### 3.2 Scanner architecture and acquisition

Modern MDCT gantries have 64–320 detector rows; tube rotation times 0.25–0.5 s. Acquisition modes:

- **Axial (step-and-shoot)**: table stationary during rotation, advances between rotations — largely historical.
- **Helical (spiral)**: continuous tube rotation with simultaneous table translation; pitch = table travel per rotation / total collimated beam width. Pitch 1.0 gives contiguous data; pitch >1 faster but with interpolation gaps; pitch <1 oversampling for dose efficiency.
- **Dual-source CT**: two tube-detector pairs at 90° enable high temporal resolution (freeze cardiac motion) and fast scanning.
- **Photon-counting CT (PCCT)**: emerging detector technology counting individual photons with energy discrimination — improved contrast, reduced artifacts, lower dose. Clinical systems began deployment in the early 2020s.

**Scan modes by clinical purpose**:

- **Non-contrast**: baseline anatomy; renal stones (hyperdense), hemorrhage (hyperdense acute blood), lung nodules, calcium scoring.
- **Contrast-enhanced**: iodinated IV contrast timed to phases — arterial (CTA), portal venous (abdomen oncology standard), delayed/excretory (urography, fibrosis).
- **Multiphasic**: multiple contrast phases in one session (e.g., liver: arterial + portal venous + delayed for HCC characterization).
- **CT angiography (CTA)**: rapid bolus tracking or test-bolus timing; thin slices (0.5–1 mm), high spatial resolution; post-processing: MIP (maximum intensity projection), MPR (multiplanar reformats), VR (volume rendering), curved planar reformats for vessels.

#### 3.3 Radiation dose and optimization

CT delivers the highest per-examination doses in diagnostic imaging:

- Head CT ~2 mSv; chest CT ~7 mSv; abdomen/pelvis CT ~10 mSv; CT pulmonary angiography ~5–7 mSv; multiphasic liver ~20–30 mSv. (Effective dose estimates; actual DLP and CTDIvol measured per scan.)
- Compared with background radiation ~3 mSv/year and chest radiograph ~0.02–0.1 mSv, a single abdominal CT equals roughly 3 years of background.

**Dose metrics**:
- **CTDIvol** (mGy): standardized dose descriptor from a 16-cm or 32-cm phantom.
- **DLP** (mGy·cm): CTDIvol × scan length; proportional to energy imparted.
- **Effective dose** (mSv): DLP × region-specific conversion factor k (e.g., chest 0.014, abdomen 0.015, pelvis 0.019 mSv·mGy⁻¹·cm⁻¹).

**Dose reduction strategies**:
- **Tube current modulation (TCM)**: mA varies with patient attenuation around rotation and along z-axis — the single most effective automated method.
- **kVp selection**: lower kVp (80–100) for smaller patients/thinner body parts improves contrast at lower dose; higher for large patients.
- **Iterative reconstruction / deep-learning reconstruction**: allows diagnostic images at 30–70% lower dose by modeling noise statistics rather than amplifying it (unlike FBP, where dose reduction → noise). Model-based IR and DLR (e.g., vendor implementations) have demonstrated major dose reductions while preserving or improving low-contrast detectability.
- **Scan range limitation**: scanning only the region of interest; avoiding multiphasic when single-phase suffices.
- **Alternative modality selection**: ultrasound or MRI for populations where dose accumulates (children, young adults, oncology surveillance).

**Special populations**: pediatric CT requires weight/size-based protocols (typically 80–100 kVp, weight-based mAs); neonates are especially radiosensitive. Pregnant patients: CT only when the clinical benefit clearly outweighs fetal dose (~1–10 mGy depending on protocol); MRI without contrast is the preferred cross-sectional modality in pregnancy.

#### 3.4 CT interpretation principles

- **Windowing**: display parameters — window width (WW) and window level (WL). Soft-tissue windows (WW ~350–400, WL ~40–60) for mediastinum/abdomen; lung windows (WW ~1500–2000, WL ~−600) for lung parenchyma; bone windows (WW ~2000–4000, WL ~300–500); brain windows (WW ~80, WL ~40). Changing windows reveals different structures in the same data.
- **Systematic search**: organ-by-organ review; comparison with priors is essential.
- **Contrast phases**: arterial phase shows arteries and hypervascular lesions; portal venous shows parenchyma and most pathology; delayed shows fibrosis, washout, collecting systems.
- **Pitfalls**: partial-volume averaging (thin structures averaged with neighbors), beam-hardening artifact (especially posterior fossa, shoulders — dark bands/streaks), motion artifact (respiratory, cardiac unless gated), metal artifact (streaking from orthopedic hardware/dental work — mitigated by MAR algorithms and dual-energy CT virtual monoenergetic images), pseudoenhancement of renal cysts on low-kVp scans.

#### 3.5 Major clinical applications

- **Emergency**: non-contrast head CT for hemorrhage/infarct early signs; CT pulmonary angiography for PE; CT for trauma (whole-body pan-scan protocols debated); appendicitis (though ultrasound/MRI preferred in pregnancy and children); obstruction (transition point, closed-loop).
- **Oncology**: staging (TNM), response assessment (RECIST criteria), surveillance; multiphasic liver protocol characterizes HCC (arterial enhancement + portal venous washout) vs hemangioma (peripheral nodular discontinuous enhancement with centripetal fill-in).
- **Cardiovascular**: coronary calcium scoring (non-contrast, Agatston score), CTA for coronary stenosis and aortic disease (dissection, aneurysm).
- **Chest**: lung cancer screening (low-dose CT, annual, ages 50–80, ≥20 pack-year history — NLST/NELSON criteria); solitary pulmonary nodule characterization; ILD high-resolution CT.

#### 3.6 CT angiography

CTA exploits rapid iodinated contrast bolus and thin-slice acquisition to produce angiographic images without catheterization. Timing methods: bolus-tracking (region-of-interest trigger at threshold enhancement) or test-bolus. Reconstruction: sub-millimeter axial, coronal, sagittal MPRs; maximum intensity projections for vessel overview; volume-rendered 3D for surgical/anatomic planning; curved MPRs for vessel walls. Applications: pulmonary embolism (CTPA), aorta (dissection, aneurysm), coronary arteries, renal arteries, carotid/vertebral, run-off for peripheral vascular disease, pre-operative planning (TAVR, EVAR, transplant).

#### 3.7 Dual-energy and photon-counting CT

Dual-energy CT (DECT) uses two kVp spectra (dual-source, dual-layer detector, or rapid kVp switching) to decompose materials by their energy-dependent attenuation. Post-processing: virtual monoenergetic images (reduce beam-hardening and metal artifact; optimize iodine conspicuity at ~40–70 keV), material decomposition (iodine maps, calcium–water, uric acid), and effective Z maps. Clinical uses: gout (urate deposition), kidney stones (composition), pulmonary embolism in renal failure (lower contrast dose possible), virtual non-contrast imaging. Photon-counting CT extends this with true spectral resolution and higher spatial resolution at lower dose.

---

### 4 Ultrasound

#### 4.1 Physical principles

Ultrasound imaging uses high-frequency sound waves (typically 2–15 MHz diagnostic range) emitted by piezoelectric crystals in the transducer. When alternating voltage is applied, the crystals deform and emit pressure waves; returning echoes deform the crystals and generate voltage signals. Round-trip time determines depth:

> depth = (speed of sound × time) / 2

Speed of sound in soft tissue ≈ 1,540 m/s (the value the scanner assumes for all tissue). Attenuation in soft tissue is approximately 0.5–1 dB/cm/MHz — the reason higher frequencies give better resolution but less penetration: a 12 MHz probe images ~4–5 cm deep; a 3.5 MHz probe images ~15–20 cm.

**Acoustic impedance** Z = density × speed of sound. Reflection at interfaces depends on the impedance *difference*: large differences (soft tissue–air, soft tissue–bone) reflect strongly (appear bright); small differences (liver–kidney) reflect weakly (appear gray). This is why gas and bone obscure ultrasound — they reflect nearly all the energy.

**Attenuation mechanisms**: absorption (energy converted to heat), scattering, and reflection. Acoustic power is kept low (thermal and mechanical indices displayed on screen per FDA regulation — the "ALARA" of ultrasound); mechanical index and thermal index indices guide safe scanning, especially for fetal imaging.

#### 4.2 Image formation modes

- **A-mode (amplitude)**: one-dimensional echo amplitude vs depth — historical, now used mainly in ophthalmology (biometry) and some specialty probes.
- **B-mode (brightness)**: the clinical standard — each echo plotted as a brightness dot at its depth; scanning builds a 2D image in real time (30–60+ frames/s). Sector, linear, and curvilinear array transducers produce different field shapes.
- **M-mode (motion)**: B-mode line sampled over time — displays motion patterns; used for cardiac valve motion, fetal heart, and diaphragm.
- **Doppler** (see below), **elastography** (measures tissue stiffness — shear-wave and strain imaging; used for liver fibrosis, thyroid nodules, breast lesions), **contrast-enhanced ultrasound** (microbubble agents for perfusion imaging — increasingly used in liver, kidney, pediatric cardiac).

#### 4.3 Doppler ultrasound

The **Doppler effect**: frequency shift Δf = 2·f₀·v·cosθ / c, where f₀ is transmitted frequency, v is blood velocity, θ the Doppler angle, c the speed of sound. The angle correction is critical — velocity measurements are accurate only within ~60° of the vessel axis.

Modes:

- **Color Doppler**: velocity and direction encoded as color overlay (red = toward transducer, blue = away by convention) on B-mode. Semi-quantitative; angle-independent display but velocity estimates still angle-dependent.
- **Spectral Doppler**: pulsed-wave (PW, range-gated at a specific depth, aliasing above the Nyquist limit), continuous-wave (CW, no range resolution, no aliasing, measures highest velocities — for stenotic jets), and high-PRF PW.
- **Power Doppler**: more sensitive to low velocities and flow; no velocity/direction info — good for slow flow (renal transplant, testicular torsion, inflammatory hyperemia).

**Hemodynamic assessment**: spectral Doppler measures velocities to calculate stenosis (carotid: peak systolic velocity thresholds; renal artery stenosis: renal-aortic ratio; portal vein; DVT).

#### 4.4 Clinical applications

- **Obstetrics**: first-line for fetal anatomy, growth, amniotic fluid, placenta, fetal well-being; no ionizing radiation; limitations: maternal habitus, fetal position, oligohydramnios degrade image quality.
- **Abdomen**: liver, gallbladder/biliary (stones, cholecystitis — sonographic Murphy sign), pancreas (often limited by bowel gas), kidneys (stones, obstruction, cysts — Bosniak classification), spleen, aorta, appendix (graded compression technique).
- **Pelvis**: transabdominal (full bladder acoustic window) and transvaginal (higher resolution, endocavitary); uterine fibroids, ovarian masses (IOTA criteria), early pregnancy, ectopic, postpartum hemorrhage.
- **Vascular**: carotid/vertebral duplex, lower-extremity arterial and venous (DVT) studies, renal transplant surveillance, dialysis access surveillance.
- **Superficial structures**: thyroid (nodules → TI-RADS), breast (dense tissue limits, see Ch. 8), musculoskeletal (tendons, ligaments, joint effusions, Baker's cysts), scrotum/testis (torsion emergency), skin/soft tissue masses.
- **Point-of-care ultrasound (POCUS)**: FAST exam (focused assessment with sonography for trauma — Morison's pouch, splenorenal, pelvis, pericardium), eFAST (adds pneumothorax/pleural views), lung ultrasound (B-lines for pulmonary edema, lung point for pneumothorax), cardiac (LV function, pericardial effusion, IVC volume status), biliary (acute cholecystitis), renal (hydronephrosis), vascular access guidance.

#### 4.5 Artifacts and limitations

- **Acoustic shadowing**: complete beam blockage behind highly attenuating structures (bone, gas, calculi) — gallstones, renal stones, ribs cast shadows.
- **Reverberation**: repeated reflections between two strong reflectors produce repeating echoes at increasing depth — common with gas or metal.
- **Mirror artifact / comet-tail**: repeated reflection off a strong reflector creates false deep structures.
- **Speed-of-sound artifacts**: assumption of 1,540 m/s fails in fat (1,450) and muscle (1,580) → edge shadowing, misregistration.
- **Slice-thickness / side-lobe artifacts**, **anisotropy** in MSK imaging (tendons appear differently depending on beam angle — heel-toe maneuver needed).
- **Operator dependence**: image quality and interpretation depend heavily on operator skill — the modality's greatest strength (real-time) and weakness (reproducibility).

#### 4.6 Advantages and limitations summary

Advantages: no ionizing radiation; real-time dynamic imaging; portable; inexpensive; Doppler gives hemodynamics; excellent for superficial and fluid-filled structures; safe in pregnancy. Limitations: cannot penetrate bone/gas; limited field of view; operator-dependent; lower spatial resolution than CT/MRI for deep anatomy; obesity degrades image quality.

---

### 5 Magnetic resonance imaging: basics

#### 5.1 Nuclear magnetic resonance: the physical basis

Atomic nuclei with odd numbers of protons or neutrons possess spin and thus a magnetic moment; in tissue, the relevant nucleus is **hydrogen (¹H, the proton)**, abundant in water and fat. Placed in a strong static magnetic field B₀ (clinical MRI: 1.5 or 3.0 Tesla; 0.5T open systems; experimental 7T+), the proton magnetic moments align preferentially with the field — a small net magnetization M_z along the field axis.

A **radiofrequency (RF) pulse** at the **Larmor frequency** ω₀ = γ·B₀ (γ = 42.58 MHz/T for ¹H; thus 63.9 MHz at 1.5T, 127.8 MHz at 3.0T) tips M_z into the transverse plane. After the pulse ends, the transverse magnetization decays (T2/T2*) and M_z recovers (T1) — the two relaxation processes that generate image contrast. Gradient coils superimpose spatially varying fields so that the resonant frequency encodes position; signal is acquired in k-space and Fourier-transformed into an image.

#### 5.2 Relaxation times: the source of contrast

- **T1 relaxation (longitudinal)**: recovery of M_z toward equilibrium via energy exchange with the molecular lattice. Fat has short T1 (~250–400 ms) → appears bright on T1-weighted images; water has long T1 (~3,000–4,000 ms) → appears dark. CSF is dark on T1.
- **T2 relaxation (transverse)**: decay of transverse magnetization via spin-spin interactions and local field inhomogeneities. Water has long T2 (~80–120 ms) → bright on T2-weighted images; fat has short T2 (~60–80 ms) → intermediate/dark. CSF is bright on T2.
- **T2\***: faster decay including magnetic field inhomogeneity effects; basis of gradient-echo imaging; highly sensitive to blood products, calcification, air-tissue interfaces.

Tissue contrast emerges from the *differences* in T1 and T2. Pathology typically increases water content → prolongs T1 and T2 → appears dark on T1, bright on T2. This is why T2-weighted imaging is the workhorse of MRI pathology detection.

#### 5.3 Pulse sequences: the imaging vocabulary

A **pulse sequence** specifies RF pulses, gradient manipulations, and timing parameters (TR = repetition time, TE = echo time) that determine weighting and contrast.

- **Spin-echo (SE)**: 90° pulse → 180° refocusing pulse → echo at TE. The 180° pulse corrects static field inhomogeneity → true T2 weighting. Slow (long TR/TE) → largely historical except specialized uses.
- **Fast/turbo spin-echo (FSE/TSE)**: multiple 180° refocusing pulses per TR acquire multiple echoes → fills k-space faster; standard for most clinical T2 imaging.
- **Gradient-echo (GRE)**: no 180° pulse; fast TR/TE → T1-weighted or T2\*-weighted depending on parameters. Basis of MPRAGE (3D T1), SWI (susceptibility-weighted imaging — exquisitely sensitive to blood products, iron, calcification), and many functional sequences.
- **Inversion recovery (IR)**: an initial 180° inversion pulse nulls a chosen tissue's signal at a chosen TI (inversion time). Variants:
  - **STIR (short TI inversion recovery)**: TI ~150–180 ms nulls fat → fat suppression without contrast; great for marrow, soft-tissue edema, nerve imaging.
  - **FLAIR (fluid-attenuated inversion recovery)**: TI ~2,000–2,500 ms nulls CSF/free water → lesions adjacent to CSF (periventricular plaques in MS, subarachnoid hemorrhage, leptomeningeal disease) become conspicuous; the workhorse of brain MRI.
  - **PSIR, DIR, MPRAGE** variants for specific suppressions.

Typical brain protocol: axial T2 (or FSE T2), FLAIR, DWI (diffusion-weighted — see below), GRE/SWI, post-contrast T1 (MPRAGE). Spine: sagittal T1, T2, STIR. MSK: PD (proton-density) with fat saturation in multiple planes.

#### 5.4 Advanced tissue characterization

- **Diffusion-weighted imaging (DWI)**: sensitizes signal to random Brownian motion of water. Restricted diffusion (abscess pus, highly cellular tumors, acute stroke cytotoxic edema) → bright on DWI with low ADC (apparent diffusion coefficient) values. Acute stroke: DWI bright within minutes, ADC dark — the emergency sequence. Prostate (PI-RADS) and liver lesion characterization also rely on DWI/ADC.
- **Perfusion imaging**: DSC (dynamic susceptibility contrast — gadolinium bolus, T2\* signal drop), ASL (arterial spin labeling — no contrast, labels arterial blood), DCE (dynamic contrast-enhanced — T1-weighted repeated acquisitions; pharmacokinetic parameters Kᵗʳᵃⁿˢ, vₑ for tumor characterization — used in PI-RADS).
- **MR spectroscopy**: chemical-shift information from metabolite peaks (NAA, choline, creatine, lactate, lipid) — differentiates tumor vs radiation necrosis, abscess vs tumor.
- **Functional MRI (fMRI)**: BOLD (blood-oxygen-level-dependent) contrast detects task-evoked or resting-state neural activity — presurgical mapping of eloquent cortex, language localization.
- **MR angiography**: time-of-flight (TOF — inflow enhancement, no contrast), phase-contrast (velocity-encoded), and contrast-enhanced MRA — for aneurysms, stenosis, dissection, AVMs.

#### 5.5 Gadolinium-based contrast agents

Gadolinium (Gd³⁺) is paramagnetic — unpaired electrons create a local magnetic field that shortens T1 relaxation of nearby water protons → T1-weighted signal enhancement. Clinical agents are chelated to prevent free Gd³⁺ toxicity (nephrogenic systemic fibrosis risk with older linear agents in renal failure).

Classes:
- **Extracellular fluid (ECF) agents**: gadodiamide, gadoversetamide, gadobenate, gadobutrol, gadoteridol — distribute in extracellular space; excreted renally; enhance vessels, inflamed/infarcted tissue, tumors with blood-brain barrier disruption, enhancing MS plaques.
- **Hepatobiliary agents**: gadoxetate disodium (Eovist/Primovist), gadobenate — taken up by hepatocytes and excreted in bile → functional liver imaging (hepatocellular carcinoma detection: arterial enhancement + hepatobiliary phase hypointensity "washout").
- **Blood-pool / macrocyclic agents**: longer vascular residence; some used for MRA.
- **Tissue-specific**: ferumoxytol (iron oxide — taken up by macrophages; lymph node imaging, off-label CNS/vascular uses).

Safety: NSF risk essentially eliminated with macrocyclic agents and current guidelines (screen renal function for eGFR <30). Gadolinium deposition in brain (dentate nucleus, globus pallidus) documented with repeated linear-agent exposure — macrocyclics show minimal deposition. Allergic reactions are rare (~0.01–0.1% severe); premedication protocols for prior reactions. NSF history is a landmark cautionary tale in contrast safety (Ch. 10).

#### 5.6 Safety and contraindications

- **Absolute**: ferromagnetic metallic foreign bodies (especially intraorbital — need orbital X-ray before orbital MRI), certain pacemakers/ICDs (conditional MR-conditional devices exist; need device interrogation), cochlear implants (mostly contraindicated), some aneurysm clips (older; modern titanium clips generally MR-safe — verify).
- **Relative**: claustrophobia (open systems or sedation; newer wide-bore 70 cm systems help), pregnancy (avoid gadolinium unless essential — crosses placenta; non-contrast MRI generally safe), severe renal impairment (gadolinium caution), body habitus (table weight limits ~180–250 kg, bore diameter limits).
- **The MRI environment**: the 5-gauss line, projectile effect (oxygen tanks become missiles — a real safety hazard), quench risk (helium release → asphyxiation risk; emergency quench button).

#### 5.7 Advantages and limitations

Advantages: superior soft-tissue contrast (brain, MSK, pelvis); multiplanar acquisition; no ionizing radiation; functional information (DWI, perfusion, spectroscopy); MRA without ionizing radiation. Limitations: long scan times (claustrophobia, motion sensitivity — breath-hold or gating required); bone and air appear signal-void (cortical bone detail poor vs CT); susceptibility artifacts near metal/air-tissue interfaces (dental work, surgical clips); higher cost; contraindications with implants; gadolinium considerations.

---

*Part 001 complete (~5,600 words): domain charter, master hierarchy (~75,000-word target across 13 chapter groups), and Chapters 0–5 opening — history and guiding principles, plain radiography, CT, ultrasound, and MRI basics. Next installment (Part 002): completion of MRI (advanced sequences detail), then nuclear medicine, interventional radiology, and the regional imaging chapters (breast/musculoskeletal, neuroradiology, cardiothoracic, GI/GU, pediatric), radiation protection, artifacts, contrast reactions, AI, and structured reporting.*
