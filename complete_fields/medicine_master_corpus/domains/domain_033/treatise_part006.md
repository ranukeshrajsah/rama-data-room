---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 33 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 006"
blueprint_reference: "`blueprint/department_07_diagnostics.md`"
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise on the Physics, Practice, Interpretation and Future of Medical Imaging

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 33 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 006
**Blueprint reference:** `blueprint/department_07_diagnostics.md`

---

## TREATISE — PART 006: QUALITY ASSURANCE, NORMAL ANATOMY ATLAS AND MUSCULOSKELETAL ONCOLOGY IMAGING

### 31 Quality assurance and physics testing protocols for imaging equipment

#### 31.1 The QA framework: acceptance, commissioning and routine testing

Quality assurance (QA) in medical imaging ensures that equipment performs within specification, images are diagnostically adequate, and patients receive safe, accurate examinations. The framework has three phases:

**Acceptance testing**: performed at installation before clinical use — verifies the equipment meets manufacturer specifications; comprehensive testing of all parameters (mechanical, electrical, dosimetric, image quality); establishes baseline performance values for future comparisons; required by regulatory bodies (FDA, ACR accreditation, state health departments).

**Commissioning**: additional testing beyond acceptance — protocol optimization for the specific patient population, workflow validation, staff training verification, and initial protocol documentation; some jurisdictions require commissioning before clinical use.

**Routine QA**: periodic testing after installation — detects performance drift before it affects clinical images; frequency depends on modality, equipment age, and regulatory requirements (annual for most modalities, daily/weekly for some parameters); documented in a QA log with action thresholds.

**Quality control (QC)**: daily/weekly checks by technologists — screen calibration, phantom images, collimation verification, artifacts check; catches gross failures (detector element failure, table malfunction, contrast injector failure).

#### 31.2 ACR and AAPM QA guidelines

**ACR (American College of Radiology) accreditation**: requires annual phantom testing for CT, MRI, mammography, and other modalities; phantom images evaluated by ACR physicists for image quality parameters (contrast, resolution, uniformity, artifacts); accreditation required for Medicare reimbursement and many insurance contracts.

**AAPM (American Association of Physicists in Medicine) reports**: task group reports provide detailed testing protocols —
- **TG-1**: general QA program design
- **TG-18**: CT QA (uniformity, high-contrast resolution, low-contrast detectability, noise, dose)
- **TG-51**: radiation dosimetry (calibration of therapy beams — adapted for diagnostic dosimetry)
- **TG-244**: CT dose monitoring and reporting
- **TG-284**: MRI QA (acceptance testing, routine QA, artifact analysis)
- **AAPM Report No. 1**: diagnostic X-ray imaging QC procedures
- **AAPM Report No. 12**: radiographic QC (craniocaudal phantom)
- **AAPM Report No. 74**: CT performance evaluation
- **AAPM Report No. 100**: PET/CT performance evaluation

**IEC and ISO standards**: international standards for equipment safety and performance — IEC 60601 (medical electrical equipment safety), IEC 61223 (acceptance and routine testing of medical imaging equipment), IEC 61217 (radiation therapy equipment geometry), ISO 13485 (quality management systems for medical devices).

#### 31.3 CT quality assurance protocols

**Daily QC** (before first patient):
- **Tube warm-up**: specified warm-up exposures to stabilize tube temperature.
- **Air calibration**: scan air phantom — verify CT numbers are accurate (water = 0 HU ± 5 HU, air = −1000 HU ± 5 HU); detects detector drift.
- **Table increment accuracy**: verify table movement matches prescription.
- **Collimation check**: verify beam collimation matches displayed field size.

**Weekly QC**:
- **Water phantom scan**: uniformity check (center vs periphery — <±5 HU variation), CT number accuracy at multiple locations, noise level.
- **High-contrast resolution**: line-pair pattern or bar pattern — verify spatial resolution meets specification (~0.5–0.625 mm for modern scanners).
- **Low-contrast detectability**: phantom with low-contrast objects — verifies lesion detectability at clinical dose levels.
- **Artifact check**: scan phantom and inspect for ring artifacts (detector element failure), streak artifacts (calibration error), windmill artifacts (over-ranging in helical mode).

**Annual QC**:
- **Geometric accuracy**: laser alignment, isocenter verification, gantry tilt.
- **Dose output**: CTDI measurement with ionization chamber — verify displayed dose matches actual output within ±20%.
- **Slice thickness verification**: effective slice thickness measurement using wire or bead phantom.
- **Image uniformity**: comprehensive phantom scan — center, periphery, corners.
- **Noise and dose**: noise level at standard protocol — verify dose reduction techniques (IR, TCM) maintain acceptable noise.
- **Automatic exposure control (AEC)**: verify tube current modulation responds correctly to patient size — scan phantoms of different diameters, verify mA varies appropriately.
- **Contrast injector**: flow rate accuracy, pressure limits, injection timing synchronization.

**CT-specific artifacts to monitor**: ring artifacts (detector calibration — recalibration required), streak artifacts (metal, motion, beam hardening), windmill artifacts (over-ranging in helical — visible on coronal/sagittal reformats), partial volume artifacts (thin slices through small structures), cupping artifacts (beam hardening — corrected by reconstruction algorithm), metal artifacts (streaking — reduced by dual-energy, MAR algorithms).

#### 31.4 MRI quality assurance protocols

**Daily QC**:
- **Ghosting check**: scan standard phantom — check for ghosting artifacts (RF interference, gradient instability).
- **Table movement**: verify smooth table movement and positioning accuracy.
- **Coil integrity**: visual inspection for damage; test each coil element.
- **Cryogen level**: helium level monitoring (quench risk if low).
- **System checks**: automated system diagnostics (gradient performance, shim quality, RF amplifier).

**Weekly/monthly QC**:
- **ACR phantom or equivalent**: standardized phantom with resolution insert, contrast insert, uniformity regions — measures geometric accuracy, high-contrast resolution, low-contrast detectability, image uniformity, slice thickness, ghosting ratio, signal-to-noise ratio (SNR).
- **ACR phantom analysis software**: automated analysis of phantom images — reports pass/fail for each parameter; required for ACR accreditation.
- **Slice thickness accuracy**: verify prescribed slice thickness matches actual (ramp phantom or bead phantom).
- **Geometric distortion**: verify spatial accuracy — grid phantom or ACR phantom landmarks.
- **SNR measurement**: signal-to-noise ratio at standard protocol — detect coil or amplifier degradation.

**Annual QC**:
- **Magnetic field homogeneity**: B0 field map — shim quality verification.
- **Gradient performance**: gradient linearity, slew rate, eddy current compensation.
- **RF system**: transmit/receive gain calibration, coil sensitivity maps.
- **Specific absorption rate (SAR)**: verify SAR monitoring and limits (IEC 60601-2-33 — 3.2 W/kg whole-body, 10 W/kg head averaged over 10 min).
- **Helium level and quench system**: verify quench pipe integrity, oxygen depletion monitor.

**MRI-specific artifacts to monitor**: motion artifacts (patient movement — mitigate with breath-hold, gating, motion correction), susceptibility artifacts (metal — reduce with SE sequences, view-angle tilting), aliasing/wrap-around (FOV smaller than anatomy — increase FOV or use saturation bands), Gibbs/truncation artifacts (finite k-space sampling — increase matrix or apodization), chemical shift artifacts (fat-water frequency difference — fat saturation, higher bandwidth), flow artifacts (pulsatile flow — flow compensation, presaturation), eddy current artifacts (gradient switching — pre-emphasis compensation), RF artifacts (interference — Faraday cage, line filters), dielectric artifacts (standing waves at 3T — dielectric pads, parallel imaging).

#### 31.5 Ultrasound quality assurance protocols

**Daily QC**:
- **Screen/monitor check**: verify grayscale and color display uniformity — test patterns (Society of Motion Picture and Television Engineers — SMPTE pattern or equivalent).
- **Transducer inspection**: visual inspection for cracks, delamination, cable damage.
- **Preset verification**: verify preset parameters match protocol (depth, gain, focal zone, dynamic range).
- **Output display standard**: verify maximum output intensity (MI) and thermal index (TI) display accuracy — safety monitoring for bioeffects.

**Weekly/monthly QC**:
- **Phantom testing**: tissue-mimicking phantom with anechoic and hyperechoic targets — measures axial/lateral resolution, contrast resolution, penetration, uniformity, geometric accuracy, dead zone.
- **Doppler verification**: flow phantom with known velocity — verify velocity accuracy, angle correction, spectral Doppler accuracy.
- **Penetration test**: verify maximum depth of visualization at standard settings.
- **Uniformity check**: verify image uniformity across field of view — detect transducer element failure.

**Annual QC**:
- **Output power measurement**: hydrophone or radiation force balance — verify acoustic output within FDA limits (MI ≤1.9, TI limits by application).
- **Frequency response**: verify transducer frequency spectrum matches specification.
- **Beam profile**: verify beam width and steering accuracy.
- **Electromagnetic compatibility**: verify no interference with other equipment.

**Ultrasound-specific artifacts to monitor**: reverberation (multiple reflections between transducer and strong reflector), acoustic shadowing (attenuation behind bone/air/calcium — expected but verify not excessive), enhancement (increased through-transmission behind fluid — verify not artifactual), mirror image (reflector below strong reflector — diaphragm-liver interface), aliasing (Doppler velocity exceeding Nyquist — adjust scale or use continuous-wave), partial volume (slice thickness averaging — adjust focus/depth), speed error (tissue assumed 1540 m/s — fat/muscle variations cause misregistration), side-lobe artifacts (off-axis beams creating false structures), clutter (low-level signals from moving tissue — filter or reduce gain).

#### 31.6 Other modalities: radiography, fluoroscopy, nuclear medicine, mammography

**Radiography (X-ray)**:
- **Daily**: screen/monitor calibration (digital), collimation accuracy, table movement, processor QC (for film-screen — largely obsolete).
- **Weekly/monthly**: phantom image (step wedge — verify density/contrast, resolution pattern — verify spatial resolution, uniformity — verify exposure uniformity), AEC performance (verify exposure consistency across different body parts), focal spot size (star pattern or slit camera).
- **Annual**: output consistency (mR/mAs linearity), HVL (half-value layer — beam quality), beam alignment (light field vs radiation field coincidence), table bucky motion.

**Fluoroscopy**:
- **Daily**: image quality, collimation, last-image-hold function.
- **Monthly**: dose rate measurement (mGy/min at reference point), field size accuracy, grid performance.
- **Annual**: automatic brightness control (ABC) verification, spot-film device accuracy, C-arm geometry (isocenter, angulation).

**Nuclear medicine (gamma camera, SPECT, PET)**:
- **Daily**: uniformity check (intrinsic and extrinsic — flood field), energy window calibration, peaking.
- **Weekly**: system sensitivity (cps/MBq), spatial resolution (line source or point source), tomographic uniformity (SPECT).
- **Annual**: tomographic resolution, scatter fraction (PET), count rate performance (PET), SUV calibration (PET — verify SUV calculation accuracy with known activity phantom).

**Mammography**:
- **Daily**: phantom image (ACR phantom — verify contrast, resolution, artifacts), processor QC, screen-film contact (for CR/DR — cassette defect check).
- **Weekly**: AEC performance, compression force accuracy, light field alignment.
- **Monthly**: dose measurement (mean glandular dose — MGD), beam quality (HVL), target/filter verification.
- **Annual**: ACR accreditation phantom testing, image quality evaluation, repeat analysis.

#### 31.7 Display and workstation QA

**Display QA**: medical-grade monitors (LCD with calibration) require calibration to DICOM GSDF (Grayscale Standard Display Function) — luminance response curve matching human perception; calibration maintained by internal photometer or external calibrator.

**Daily**: visual inspection for dead pixels, uniformity, and brightness.
**Monthly**: luminance measurement at maximum and minimum (verify contrast ratio ≥250:1 for primary diagnostic monitors), grayscale response check (DICOM test pattern — verify GSDF compliance), spatial resolution.
**Annual**: comprehensive evaluation — luminance uniformity across screen, temporal stability, geometric distortion, refresh rate.

**PACS/workstation QA**: verify image display accuracy (pixel spacing, zoom, window/level), network connectivity, storage integrity, backup systems, and cybersecurity (access controls, audit trails, encryption).

#### 31.8 QA documentation and incident learning

QA records must document: test date, equipment ID, technologist/physicist performing test, test parameters, measured values, action taken (if any), and sign-off. Deviations from expected values trigger corrective action — repeat test, service call, or clinical suspension until resolved.

**Incident learning**: near-miss and adverse event reporting — wrong-patient imaging, wrong-protocol imaging, contrast reactions, equipment failures, interpretation errors; root-cause analysis identifies system weaknesses; quality improvement initiatives reduce recurrence.

**Repeat analysis**: track repeat examination rates by modality, protocol, and technologist — high repeat rates indicate protocol issues, equipment problems, or patient factors (motion, positioning); target <5% repeat rate for most modalities.

#### 31.9 Phantom design and test parameter details

**CT phantoms**: cylindrical or elliptical water-equivalent phantoms (16 cm diameter for head, 32 cm for body) containing:
- **Uniformity inserts**: homogeneous water region — measures CT number accuracy (water = 0 HU) and uniformity (variation <±5 HU center vs periphery).
- **High-contrast resolution inserts**: bar patterns or line-pair patterns of decreasing spacing (0.3–2.0 mm) — measures spatial resolution; modern CT should resolve ~0.5–0.6 mm line pairs.
- **Low-contrast resolution inserts**: cylindrical objects of varying diameter (2–20 mm) and contrast difference (5–20 HU below water) — measures low-contrast detectability; clinically relevant for lesion detection.
- **Dose measurement insert**: ion chamber or solid-state detector at center — measures CTDI.
- **Artifact test sections**: air bubbles, metal pins — verify absence of ring/streak artifacts.

**MRI phantoms**: ACR phantom or equivalent large cylindrical phantom containing:
- **Resolution insert**: grid of holes or lines of varying size — measures high-contrast spatial resolution.
- **Contrast insert**: low-contrast objects of varying size and contrast — measures low-contrast detectability.
- **Uniformity sections**: large homogeneous regions — measures image uniformity and ghosting ratio.
- **Slice thickness ramp**: angled slice through ramp — measures actual slice thickness vs prescribed.
- **Geometric accuracy grid**: fiducial markers at known positions — measures geometric distortion.

**Ultrasound phantoms**: tissue-mimicking material (attenuation ~0.5 dB/cm/MHz — matching soft tissue) containing:
- **Anechoic targets**: cyst-mimicking spheres of varying size — measures contrast resolution, penetration.
- **Hyperechoic targets**: wire or bead targets — measures axial and lateral resolution, slice thickness.
- **Geometric accuracy targets**: known-distance fiducials — measures distance measurement accuracy.
- **Doppler flow channel**: tube with flowing fluid at known velocity — measures Doppler accuracy.

**Radiography phantoms**: step wedge (density step — measures contrast/density response), resolution pattern (line pairs — measures spatial resolution), uniformity section (measures exposure uniformity).

#### 31.10 Regulatory and accreditation frameworks

**Regulatory bodies**:
- **FDA (US)**: regulates medical device manufacturing and marketing; requires 510(k) clearance or PMA (premarket approval) for new equipment; post-market surveillance for adverse events.
- **State health departments**: vary by state — some require annual physics testing by qualified medical physicist, others rely on accreditation; Texas, California, and New York have strict requirements.
- **Joint Commission**: hospital accreditation — requires documented QA program, equipment maintenance records, staff competency verification.
- **ACR accreditation**: voluntary but required for Medicare reimbursement — annual phantom testing for CT, MRI, mammography, nuclear medicine, radiation therapy.
- **MQSA (Mammography Quality Standards Act)**: federal law for mammography facilities — requires annual accreditation, quarterly medical physicist review, technologist competency testing.

**DICOM standards**: Digital Imaging and Communications in Medicine — defines image format, network communication, and data management for medical imaging; ensures interoperability between equipment from different vendors; DICOM GSDF (Grayscale Standard Display Function) for display calibration; DICOM SR (Structured Reporting) for structured reports (BI-RADS, LI-RADS).

**IEC/ISO standards**: IEC 60601-1 (general safety), IEC 60601-2-28 (diagnostic X-ray equipment), IEC 60601-2-33 (MR equipment — SAR limits, acoustic noise), IEC 61223 (acceptance and constancy testing), ISO 13485 (quality management systems), ISO 14971 (risk management).

**AAPM task group reports** (key references): TG-1 (QA program design), TG-18 (CT QA), TG-51 (dosimetry), TG-56 (treatment planning QA), TG-66 (radiotherapy QA), TG-74 (CT performance evaluation), TG-100 (IMRT QA), TG-150 (small field dosimetry), TG-142 (accelerator QA), TG-198 (megavoltage imaging), TG-244 (CT dose monitoring), TG-284 (MRI QA), Report No. 1 (diagnostic X-ray QC), Report No. 12 (radiographic QC), Report No. 74 (CT performance), Report No. 100 (PET/CT performance).

**Qualified medical physicist (QMP)**: required by regulation in many jurisdictions — certified by ABR (American Board of Radiology), ABMP (American Board of Medical Physics), or equivalent; responsible for acceptance testing, annual physics surveys, dose calibration, shielding calculations, and regulatory compliance.

---

### 32 Normal anatomy atlas and systematic interpretation: what "normal" looks like on each modality

#### 32.1 The normal chest radiograph

**PA and lateral views**: verify patient positioning (no rotation — medial ends of clavicles equidistant from spinous processes; adequate inspiration — 8–10 posterior ribs visible; no lordosis/kyphosis — scapulae rotated out of lung fields).

**Trachea and mediastinum**: trachea midline or slightly right of midline (aortic arch), carina at T5–T7 level; mediastinal contours — right paratracheal stripe (thin line along right trachea — widened suggests lymphadenopathy or mass), aortic knob (left superior mediastinum), cardiophrenic angles (fat pads — triangular densities at cardiophrenic sulci).

**Hilar structures**: right hilum normally slightly lower and larger than left; pulmonary artery segment (left hilum) and right interlobar pulmonary artery — vascular markings taper peripherally; bronchovascular bundles visible but not prominent.

**Lung fields**: clear and symmetric; peripheral vascular markings decrease in caliber toward periphery; costophrenic angles sharp (meniscus of pleura visible); diaphragmatic contours smooth — right hemidiaphragm 1–2 cm higher than left; no focal opacities, masses, or cavitary lesions.

**Bones and soft tissues**: clavicles symmetric, ribs intact without fractures or destructive lesions, thoracic spine aligned; soft tissues — neck (trachea, thyroid not visible unless enlarged), axillae (no masses), chest wall (no subcutaneous emphysema or masses).

**Normal variants to recognize**: pectus excavatum (funnel chest — posterior sternum depression), pectus carinatum (pigeon chest — anterior protrusion), cervical rib (extra rib from C7 — may compress brachial plexus/vessels), azygos lobe (right paratracheal fissure — variant of right upper lobe), scimitar syndrome (partial anomalous pulmonary venous return — right pulmonary vein drains to IVC — "scimitar" sign on CXR).

#### 32.2 Normal CT anatomy: head, chest, abdomen

**Noncontrast head CT — normal**:
- **Gray-white differentiation**: gray matter (cortex, basal ganglia) hyperdense (~35–45 HU) relative to white matter (~20–30 HU); basal ganglia (caudate, putamen, globus pallidus) visible as distinct structures; internal capsule appears as dark band between gray matter structures.
- **Ventricles**: lateral ventricles (frontal horns anteriorly, occipital horns posteriorly), third ventricle (midline, between thalami), fourth ventricle (posterior fossa, between cerebellar hemispheres); normal size varies with age — enlarged in atrophy, small in hydrocephalus.
- **CSF spaces**: sulci and gyri visible; Sylvian fissures (lateral sulci) separating temporal from frontal/parietal lobes; interhemispheric fissure midline.
- **Bones**: skull vault intact, no fractures; paranasal sinuses aerated (air-filled — black); mastoid air cells aerated; orbits contain globes (soft tissue density) surrounded by fat (dark).
- **Normal variants**: calcified pineal gland (midline, posterior third ventricle — present in ~60% adults), choroid plexus calcification (intraventricular — common, benign), dural calcification (falx, tentorium — increases with age).

**Chest CT — normal**:
- **Lung parenchyma**: homogeneous aeration (−800 to −900 HU); bronchovascular markings visible centrally, tapering peripherally; fissures (major — oblique fissure separating upper from lower lobes; minor — horizontal fissure separating right upper from middle lobe) appear as thin lines; no focal opacities, nodules, or cysts.
- **Mediastinum**: trachea (air-filled, midline), esophagus (posterior to trachea — soft tissue density, often collapsed), aortic arch (left superior mediastinum — enhances with contrast), descending aorta (left paravertebral), SVC/right atrium (right side — contrast-enhanced), main pulmonary artery (anterior to ascending aorta).
- **Heart**: four chambers visible on axial images — RV anterior, LV posterior-left, RA right, LA posterior; papillary muscles and trabeculations visible; no pericardial effusion (pericardium thin — <2 mm).
- **Pleura**: thin line outlining lung; costophrenic angles sharp; no pleural thickening or effusion.

**Abdomen/pelvis CT — normal** (portal venous phase, contrast-enhanced):
- **Liver**: homogeneous enhancement (~100–120 HU portal venous); hepatic veins enhance (drain to IVC); portal vein enhances; no focal lesions; liver edge smooth.
- **Spleen**: homogeneous enhancement, slightly lower than liver (~90–110 HU); size <13 cm; no focal lesions.
- **Pancreas**: homogeneous enhancement (~80–100 HU); head, body, tail visible; main pancreatic duct <3 mm (not normally visualized unless dilated); no peripancreatic fat stranding.
- **Kidneys**: bilateral, symmetric; cortex enhances (~150–200 HU arterial, ~100–120 HU portal venous); medulla slightly less; collecting system not dilated (<5 mm); no stones (hyperdense on noncontrast), no masses.
- **Adrenals**: bilateral, inverted-Y or V shape; limbs <10 mm thick; homogeneous enhancement; no nodules.
- **Bowel**: small bowel — valvulae conniventes (mucosal folds), normal caliber (<3 cm jejunum, <2.5 cm ileum); colon — haustra (sacculations), haustral folds; no wall thickening (>3 mm abnormal), no obstruction (no dilated loops with air-fluid levels), no free air (pneumoperitoneum — dark crescent under diaphragm).
- **Bladder**: distended, fluid-filled (urine — near-water density ~0–20 HU on noncontrast, dark on enhanced); wall thin (<3 mm); no masses, no stones.
- **Vessels**: aorta (enhancing, ~20–25 mm diameter at renal level — aneurysm if >3 cm), IVC (right of aorta, slightly smaller), renal arteries/veins (bilateral), iliac vessels (bifurcation at L4).
- **Bones**: vertebral bodies intact, no compression fractures; no lytic or sclerotic lesions; sacroiliac joints intact.

#### 32.3 Normal MRI anatomy: brain and MSK

**Brain MRI — normal**:
- **T1-weighted**: gray matter gray, white matter bright (myelin — short T1); CSF dark (long T1); fat bright; bone cortex dark, marrow bright; gray-white differentiation clear.
- **T2-weighted/FLAIR**: gray matter gray, white matter darker; CSF bright on T2, dark on FLAIR (CSF suppression); pathology typically bright on T2/FLAIR.
- **DWI**: normal brain parenchyma shows mild restriction in some regions (corpus callosum, cerebellum); acute infarct = bright DWI + dark ADC.
- **Normal variants**: prominent perivascular spaces (Virchow-Robin — CSF-filled spaces around vessels — common in basal ganglia, centrum semiovale), cavum septum pellucidum (midline CSF space — variant), mega cisterna magna (enlarged posterior fossa CSF space — benign), benign enostosis (bone island — sclerotic focus in skull/mandible — benign).

**Knee MRI — normal**:
- **Menisci**: triangular, low-signal (dark) on all sequences — medial and lateral menisci; body, horns, roots intact; no signal extending to articular surface.
- **Ligaments**: ACL (dark band from femoral notch to tibial spine — intact, no discontinuity), PCL (dark band posterior), MCL/LCL (dark bands along joint periphery — intact).
- **Cartilage**: smooth, low-signal layer covering articular surfaces — no focal defects, no full-thickness loss.
- **Bone marrow**: homogeneous fatty signal (bright on T1, intermediate on T2); no edema (STIR hyperintensity), no fracture lines.
- **Joint space**: no effusion (small physiologic fluid OK — <3 mm), no loose bodies, no Baker's cyst unless small asymptomatic.

#### 32.4 Normal ultrasound anatomy: abdomen and pelvis

**Liver**: homogeneous echotexture, slightly hyperechoic to renal cortex; smooth capsule; portal vein and hepatic veins patent; no focal lesions; size <16 cm midclavicular line.

**Gallbladder**: anechoic (black), distended (fasting — up to 10 cm long, 4 cm wide); wall thin (<3 mm); no stones (hyperechoic with acoustic shadowing), no pericholecystic fluid, no sludge (layered low-level echoes in dependent portion).

**Kidneys**: bilateral, bean-shaped; cortex and medulla differentiation (medulla hypoechoic to cortex); sinus (central echogenic region — collecting system, fat, vessels); no hydronephrosis (collecting system not dilated — anechoic central structures), no stones (hyperechoic with shadowing), no masses.

**Spleen**: homogeneous, hyperechoic to liver; size <13 cm; no focal lesions.

**Pancreas**: variable visualization — head, body, tail; homogeneous echotexture; main duct not normally visualized (<2 mm); no masses, no ductal dilation, no peripancreatic fluid.

**Bladder**: distended, anechoic; wall thin (<3 mm); no masses, no stones, no trabeculation.

**Gynecologic organs (female pelvis)**: uterus — anteverted/retroverted (normal variants), homogeneous myometrium, endometrium thickness varies with menstrual phase (thin postmenopausal, thick premenstrual); ovaries — bilateral, almond-shaped, follicles visible; no adnexal masses, no free fluid (unless ovulation — small physiologic fluid OK).

**Prostate (transrectal)**: peripheral zone (posterior — normally hypoechoic on T2), central zone (anterior — surrounds urethra); homogeneous echotexture; no focal lesions; size normal (volume <25 cc — though varies with age).

#### 32.5 Systematic interpretation principles across modalities

**Always compare with prior imaging**: stability over time is powerful evidence of benignity (e.g., lung nodule stable for 2 years = benign; liver lesion stable for 5 years = benign); change suggests active pathology or treatment response.

**Correlate with clinical context**: imaging findings must be interpreted in clinical context — a lung nodule in a smoker vs a never-smoker has different significance; an adrenal nodule in a patient with known cancer vs a healthy patient has different implications; an incidental finding may warrant different management based on patient risk factors.

**Use structured reporting**: BI-RADS (breast), LI-RADS (liver), PI-RADS (prostate), Lung-RADS (lung screening), TI-RADS (thyroid), Bosniak (renal cysts), CAD-RADS (coronary), O-RADS (ovarian), ACR incidental findings guidelines — standardized categories reduce variability and guide management.

**Know your normal variants**: pseudolesions (hepatic artery calcification mimicking stone, gastric bubble mimicking mass, rib lesion mimicking pulmonary nodule), anatomic variants (accessory spleen, horseshoe kidney, situs inversus), and artifacts (motion, metal, partial volume) must be recognized to avoid misdiagnosis.

**Multi-modality correlation**: when imaging is equivocal, a different modality may resolve the question — CT for bone detail, MRI for soft tissue, ultrasound for real-time/functional assessment, PET for metabolic activity; the "one modality fits all" approach leads to unnecessary additional studies or missed diagnoses.

#### 32.6 Normal echocardiography findings

**Standard views and normal measurements**:
- **Parasternal long axis**: LVEDD ~4.5–5.5 cm, LVESD ~2.5–3.5 cm, IVS ~0.6–1.1 cm, posterior wall ~0.6–1.1 cm, aortic root ~2.5–4.0 cm, LA ~2.5–4.0 cm; no regional wall-motion abnormalities (all segments contract synchronously).
- **Apical 4-chamber**: biplane EF ≥55%; LV/RV size ratio ~2:1; no significant tricuspid regurgitation (TR jet <2.5 m/s — normal), no mitral regurgitation (MR — at most trace/physiologic), no aortic regurgitation (AR — at most trace).
- **Doppler measurements**: mitral inflow E velocity ~0.6–1.0 m/s, A velocity ~0.3–0.7 m/s, E/A ratio 1–2 (age-dependent); e' velocity >8 cm/s (septal), >10 cm/s (lateral); E/e' <8 suggests normal filling pressures; tricuspid regurgitation velocity <2.8 m/s (PASP <35 mmHg); aortic valve: peak velocity <2 m/s, mean gradient <20 mmHg, AVA >2.0 cm² (no significant AS).

**Normal variants**: prominent moderator band (RV trabeculation — mimic of mass), Chiari network (fenestrated membrane in RA — artifact), lipomatous hypertrophy of interatrial septum (fatty infiltration — mimic of mass), prominent Thebesian veins (small coronary sinus communications — mimic of abnormal flow).

#### 32.7 Normal nuclear medicine and PET findings

**Bone scan (⁹⁹ᵐTc-MDP)**: symmetric uptake in axial skeleton (skull, spine, ribs, pelvis) and proximal appendicular skeleton (shoulders, hips, knees); sternum shows characteristic "H" or "tie" pattern; mandible shows "U" shape; normal variant: uptake in costochondral junctions (children — growth plates), sternoclavicular joints, sacroiliac joints.

**Thyroid scan (⁹⁹ᵐTc-pertechnetate or ¹²³I)**: butterfly-shaped thyroid with symmetric lobes connected by isthmus; homogeneous uptake; normal variants: pyramidal lobe (thyroglossal duct remnant — anterior midline), lingual thyroid (ectopic — base of tongue — absent thyroid in neck).

**V/Q scan**: ventilation (⁹⁹ᵐTc-DTPA aerosol or ¹³³Xe gas) and perfusion (⁹⁹ᵐTc-MAA) images should match — matched defects suggest parenchymal disease, mismatched defects (ventilation normal, perfusion absent) suggest PE; normal variants: apical cap (decreased apical perfusion — gravity-dependent), breast attenuation artifact (anterior defect — reposition or use SPECT).

**FDG-PET**: physiologic uptake in brain (high — gray matter metabolism), heart (variable — myocardium uses glucose; fasting reduces uptake), liver (moderate — homogeneous), spleen (moderate), kidneys/collecting system (excretion — variable), bladder (excretion — high), bowel (variable — smooth muscle activity), bone marrow (low-moderate); brown fat activation (cold exposure, anxiety — symmetric uptake in supraclavicular, paraspinal, mediastinal fat — can mimic malignancy — mitigate with warm room, beta-blockers, or delayed imaging).

**Myocardial perfusion**: uniform uptake at rest and stress; reversible defects (stress defect, rest normal) = ischemia; fixed defects (stress and rest defect) = infarction/scar; normal variant: breast attenuation (anterior wall defect — reposition or use PET).

#### 32.8 Regional systematic interpretation: chest, abdomen, neuro, MSK

**Chest — systematic approach**:
1. **Airways**: tracheal position, carina angle, bronchovascular markings — look for deviation (mass effect, atelectasis), narrowing (stenosis), or abnormal markings (peribronchial cuffing — edema, bronchiectasis).
2. **Bones/soft tissues**: clavicles, ribs, spine — fractures, destructive lesions, masses; soft tissues — chest wall masses, subcutaneous emphysema.
3. **Cardiac silhouette**: CTR (>0.5 on PA = cardiomegaly), contours (left atrial enlargement → double density, right ventricular enlargement → boot shape), aortic knob, pulmonary artery segment.
4. **Diaphragms/angles**: hemidiaphragm position (right higher than left), costophrenic angle sharpness (blunting = effusion), subpulmonic effusion.
5. **Lungs/mediastinum/hila**: parenchymal opacities (consolidation, GGO, nodules, masses, cavitation), pleural surfaces (thickening, effusion, pneumothorax), mediastinal/hilar widening (lymphadenopathy, mass, vascular anomaly).

**Abdomen — organ-by-organ approach**:
- **Liver**: size, contour, enhancement, focal lesions — characterize with multiphasic CT or MRI (LI-RADS for at-risk patients).
- **Biliary tree**: CBD diameter (<6 mm normal, >8 mm suggests obstruction), intrahepatic ducts (not normally visible — dilation suggests obstruction), gallbladder (wall thickness, stones, pericholecystic fluid).
- **Pancreas**: size, contour, enhancement — look for masses (hypoenhancing on portal venous = adenocarcinoma; hyperenhancing on arterial = neuroendocrine), ductal dilation (main duct >3 mm), peripancreatic fat stranding (inflammation), pseudocysts.
- **Spleen**: size (<13 cm), enhancement, focal lesions — look for infarcts (wedge-shaped defects), lymphoma, metastases.
- **Kidneys**: size, contour, enhancement, collecting system — hydronephrosis (dilated collecting system), stones (hyperdense on noncontrast), masses (complex cyst vs solid — Bosniak classification), renal artery stenosis (small kidney, delayed enhancement).
- **Adrenals**: size, shape (inverted-Y), enhancement — nodules (adenoma HU ≤10, metastasis variable, pheochromocytoma intense enhancement + T2 hyperintensity).
- **Bowel**: wall thickness (>3 mm abnormal), caliber (dilated = obstruction/ileus), enhancement, mesenteric fat stranding, free air/fluid, lymphadenopathy.
- **Peritoneum**: free fluid (ascites — look for liver/spleen tip floating), free air (pneumoperitoneum — crescent under diaphragm), peritoneal nodules (carcinomatosis — omental cake).

**Neuro — systematic approach**:
- **Parenchyma**: gray-white differentiation, sulci/gyri symmetry, mass effect (midline shift, ventricular compression), edema (T2/FLAIR hyperintensity).
- **Ventricles/CSF**: size (enlarged = atrophy or hydrocephalus), position (midline shift suggests mass effect), contents (blood on SWI = hemorrhage, restricted diffusion = abscess/empyema).
- **Extra-axial spaces**: epidural/subdural hematoma (biconvex vs crescentic), subarachnoid hemorrhage (hyperdensity in sulci/cisterns), meninges (enhancement = meningitis/meningioma).
- **Vasculature**: circle of Willis (TOF-MRA), major vessels (stenosis, dissection, aneurysm).
- **Bones/sinuses**: skull fractures, sinuses (air-fluid levels = sinusitis, opacification = tumor/inflammation), mastoids (coalescent mastoiditis = infection).

**MSK — regional approach**:
- **Bones**: cortex integrity (continuous dark line on MRI), marrow signal (T1 fatty = normal; T1 hypointensity = edema/tumor/infiltration), trabecular pattern (lytic vs blastic lesions), periosteal reaction (solid vs laminated vs sunburst vs Codman triangle — suggests tumor/infection/inflammation).
- **Joints**: joint space width (narrowing = cartilage loss), subchondral bone (sclerosis = osteoarthritis; erosions = inflammatory arthritis), effusion (fluid in dependent recesses), synovium (thickening/enhancement = synovitis), ligaments/tendons (continuity, signal, caliber).
- **Soft tissues**: muscle (signal, atrophy, fatty infiltration), tendons (continuity, caliber, signal), ligaments (integrity), bursae (fluid distension), neurovascular bundles.

---

### 33 Musculoskeletal oncology imaging: primary bone tumors, metastases and response assessment

#### 33.1 Primary bone tumors: classification and imaging features

**Benign bone tumors** (WHO classification by biological behavior — benign, intermediate, malignant):

**Benign, latent** (no growth potential, incidental):
- **Enostosis (bone island)**: sclerotic focus within medullary cavity — compact bone — incidental, no treatment.
- **Bone infarct**: serpiginous sclerotic rim with lucent center — metaphyseal, distal femur/humerus; may calcify.

**Benign, active** (growing but limited by natural boundaries — cortex intact):
- **Osteoid osteoma**: <2 cm nidus with surrounding reactive sclerosis; painful (night pain relieved by NSAIDs); CT shows nidus (lucent center with mineralization) with extensive surrounding sclerosis; MRI shows extensive marrow edema disproportionate to size.
- **Osteoblastoma**: >2 cm similar to osteoid osteoma but less painful, less surrounding sclerosis; can be aggressive locally.
- **Chondroblastoma**: epiphyseal location (unusual for benign tumors), eccentric lytic lesion with sclerotic rim, calcifications ("rings and arcs"), bone marrow edema; occurs in skeletally immature patients.
- **Giant cell tumor of bone (GCTB)**: epiphyseal/metaphyseal, eccentric, lytic with cortical thinning but intact cortex; soap-bubble appearance; "overhanging edge" sign; can be locally aggressive, rare metastasis to lung.
- **Aneurysmal bone cyst (ABC)**: expansile lytic lesion with internal septations and fluid-fluid levels (MRI); metaphyseal; can cause pathologic fracture; can be associated with GCTB or other lesions (secondary ABC).
- **Simple bone cyst (unicameral)**: central metaphyseal lytic lesion in children; "fallen fragment" sign (fragment within cyst after fracture); usually asymptomatic unless fracture.
- **Enchondroma**: intramedullary cartilaginous lesion — lytic with chondroid matrix calcifications ("rings and arcs," "popcorn"); benign but can undergo malignant transformation to chondrosarcoma (risk factors: size >5 cm, axial skeleton, pain, endosteal scalloping >2/3 cortical thickness); multiple enchondromas → Ollier disease or Maffucci syndrome (with hemangiomas — higher malignant risk).

**Intermediate/malignant potential**:
- **Chondrosarcoma**: malignant cartilage tumor — most common primary bone malignancy in adults; central (medullary) or peripheral (surface); cartilage matrix calcifications ("rings and arcs"); cortical destruction, soft-tissue mass, periosteal reaction; grades I–III (increasing cellularity/atypia — grade III has myxoid/fibrous areas); prognosis: 10-year survival ~80% grade I, ~60% grade II, ~30% grade III.
- **Osteosarcoma**: malignant osteoid-producing tumor — most common primary bone malignancy in children/young adults; metaphyseal (around knee — distal femur, proximal tibia); sunburst/spiculated periosteal reaction ("sunburst" or "Codman triangle"); mixed lytic/blastic lesion with soft-tissue mass and matrix mineralization; secondary osteosarcoma (Paget's disease, radiation-induced); telangiectatic osteosarcoma (cystic — differential with ABC).
- **Ewing sarcoma**: small round blue cell tumor — diaphyseal/metaphyseal, permeative lytic destruction, "onion skin" periosteal reaction (lamellated — though not specific); soft-tissue mass out of proportion to bone destruction; "saucerization" of cortex; children/young adults; associated with EWSR1-FLI1 translocation.
- **Chordoma**: notochordal remnant — sacrococcygeal or clival location; lobulated soft-tissue mass with bone destruction; chondroid or myxoid matrix (chordoma vs chondrosarcoma at clivus); slow-growing but locally aggressive; high recurrence rate.
- **Adamantinoma**: tibial diaphysis, lytic with "soap-bubble" appearance; fibrous stroma with epithelial-like cells; low-grade but locally aggressive.

#### 33.2 Metastatic bone disease

**Incidence**: bone is the third most common site of metastasis (after lung and liver); common primary tumors: breast (most common — 70–80% of patients with advanced breast cancer develop bone mets), prostate (osteoblastic — sclerotic), lung, thyroid, renal cell, multiple myeloma (primary bone marrow malignancy — lytic lesions without reactive sclerosis).

**Imaging patterns**:
- **Lytic (osteolytic)**: bone destruction without reactive sclerosis — breast, lung, thyroid, renal cell, multiple myeloma; "punched-out" lesions without sclerotic rim; pathologic fracture risk (especially vertebral bodies, femoral neck, humeral head).
- **Blastic (osteoblastic/sclerotic)**: increased bone density — prostate, breast (mixed), Hodgkin lymphoma, osteosarcoma metastasis, Paget's disease; "ivory vertebra" (diffuse sclerosis of single vertebra — prostate mets or Hodgkin).
- **Mixed**: both lytic and blastic components — breast cancer, some lung cancers.

**Distribution**: axial skeleton (spine — lumbar most common, then thoracic, cervical; pelvis; ribs; skull) > appendicular (proximal femur, proximal humerus); red marrow distribution (axial skeleton in adults, proximal appendicular in children); "seed and soil" hypothesis — tumor cells preferentially metastasize to specific organs based on microenvironment compatibility.

**Complications**:
- **Pathologic fracture**: fracture through metastatic lesion — Mirel score predicts fracture risk (location, pain, lesion size, cortical destruction); impending fracture criteria: cortical destruction >50%, lesion >2.5 cm in femur, pain with weight-bearing; prophylactic fixation vs palliative fixation decision.
- **Spinal cord compression**: epidural tumor extension → cord compression — emergency; MRI is diagnostic (T2 hyperintensity in cord = myelomalacia); treatment: steroids, radiation, surgical decompression.
- **Hypercalcemia of malignancy**: lytic bone destruction → calcium release → hypercalcemia — emergency; treatment: hydration, bisphosphonates/denosumab, calcitonin.

#### 33.3 MRI protocols for musculoskeletal oncology

**Standard MSK tumor MRI protocol**:
- **T1-weighted (noncontrast)**: anatomy, marrow signal (tumor replaces fatty marrow → T1 hypointensity), cortical integrity (cortex dark on T1), fat-suppressed or STIR (edema — tumor and reactive marrow edema appear bright).
- **T2-weighted**: tumor characterization (cartilage tumors — lobulated high T2 signal; myeloma — low T2 signal; Ewing — heterogeneous high T2).
- **DWI/ADC**: cellularity assessment — high-grade tumors restrict diffusion (low ADC); low-grade tumors less restriction; treatment response monitoring (increasing ADC = necrosis/response).
- **Post-contrast T1**: enhancement pattern (homogeneous vs heterogeneous vs peripheral/rim); identifies viable tumor vs necrosis post-treatment.
- **Multiplanar**: axial, coronal, sagittal — assess extent in all planes for surgical planning.

**Specific tumor MRI features**:
- **Osteosarcoma**: large metaphyseal mass with cortical destruction, soft-tissue component, heterogeneous signal (necrosis, hemorrhage, matrix mineralization — signal void on all sequences), extensive marrow edema, skip lesions (satellite lesions in same bone — 5–10%).
- **Ewing sarcoma**: diaphyseal mass with permeative bone destruction, large soft-tissue component (out of proportion to bone involvement), heterogeneous signal, extensive marrow edema.
- **Chondrosarcoma**: lobulated mass with chondroid matrix (high T2 signal — "arcs and rings" on MRI), septal enhancement, cortical destruction if high-grade; low-grade chondrosarcoma may be nearly indistinguishable from enchondroma — biopsy required.
- **GCTB**: eccentric epiphyseal/metaphyseal lesion, low-to-intermediate T1/T2 signal (hemosiderin — blooming on GRE/SWI), heterogeneous enhancement, cortical thinning with intact cortex, fluid-fluid levels if secondary ABC component.
- **Myeloma**: multiple punched-out lytic lesions (skull — "raindrop" appearance), diffuse marrow replacement (T1 hypointensity throughout), low T2 signal (high cellularity), enhancement; "punched-out" lesions without sclerotic rim (vs metastases which may have reactive sclerosis).
- **Lymphoma of bone**: primary bone lymphoma — large soft-tissue mass with relatively preserved cortex (permeative rather than destructive), homogeneous enhancement, marrow replacement; secondary lymphoma — multiple lesions.

#### 33.4 Staging and response assessment

**Enneking staging system** (musculoskeletal tumors):
- **Stage I**: low-grade (G1), localized (T1 — intracompartmental, or T2 — extracompartmental), no metastasis (M0) — benign or low-grade malignancy.
- **Stage II**: high-grade (G2), localized (T1 or T2), no metastasis — high-grade malignancy without metastasis.
- **Stage III**: any grade, any extent, with metastasis (M1) — metastatic disease.

**Surgical margin assessment** (Enneking classification):
- **Intralesional**: within tumor — high recurrence risk.
- **Marginal**: through reactive zone — acceptable for benign, high recurrence for malignant.
- **Wide**: through normal tissue outside reactive zone — adequate for malignant.
- **Radical**: entire compartment removed — best for high-grade malignancy.

**Response assessment — RECIST 1.1** (Response Evaluation Criteria in Solid Tumors):
- **Complete response (CR)**: disappearance of all target lesions.
- **Partial response (PR)**: ≥30% decrease in sum of longest diameters of target lesions.
- **Progressive disease (PD)**: ≥20% increase in sum of longest diameters (with ≥5 mm absolute increase) or new lesions.
- **Stable disease (SD)**: neither PR nor PD.

**Bone-specific response criteria**: lytic lesions may show "flare" on bone scan during healing (increased uptake despite response — pseudoprogression); MRI DWI/ADC and post-contrast T1 more reliable for response assessment than size alone; PET/CT (FDG) shows metabolic response before anatomic change.

**Post-treatment imaging**: post-surgical changes (surgical bed, hardware artifact — metal artifact reduction techniques), post-radiation changes (marrow edema — expected early, resolves over months; pathologic fracture risk during healing), post-ablation (ablation zone — expected non-enhancement; peripheral nodular enhancement = recurrence).

#### 33.5 Additional tumor types and clinical scenarios

**Pediatric bone tumors**:
- **Osteosarcoma** (most common pediatric bone malignancy — adolescents, metaphyseal around knee); **Ewing sarcoma** (children/young adults, diaphyseal, "onion skin" periosteal reaction); **Langerhans cell histiocytosis** (skull "punched-out" lesions, vertebral collapse — "vertebra plana"); **aneurysmal bone cyst** (expansile, fluid-fluid levels); **unicameral bone cyst** (proximal humerus/femur metaphysis — "fallen fragment"); **fibrous dysplasia** (ground-glass matrix, "shepherd's crook" deformity of proximal femur — McCune-Albright if polyostotic with café-au-lait spots and endocrine dysfunction); **non-ossifying fibroma** (cortical, eccentric, multiloculated — benign, may fracture); **osteochondroma** (exostosis — cartilage-capped bony projection — most common benign bone tumor — malignant transformation rare).

**Metastatic patterns by primary tumor**:
- **Breast cancer**: most common source of bone metastases; mixed lytic/blastic; axial skeleton predominant; complications: pathologic fracture, cord compression, hypercalcemia; imaging: FDG-PET for staging, CT for anatomic extent, MRI for symptomatic sites.
- **Prostate cancer**: osteoblastic (sclerotic) metastases — "ivory vertebra" (diffuse sclerosis), pelvic bones; PSMA-PET for staging; bone scan for extent; complications: pathologic fracture, cord compression.
- **Lung cancer**: lytic or mixed metastases; FDG-PET for staging; bone scan or PET for skeletal survey.
- **Renal cell carcinoma**: hypervascular lytic metastases — intense enhancement on CT/MRI; clear cell subtype most vascular; can have IVC tumor thrombus extension.
- **Thyroid cancer**: lytic metastases — papillary/follicular differentiated; I-131 therapy for iodine-avid disease; ultrasound for cervical nodes.
- **Multiple myeloma**: primary bone marrow malignancy — "punched-out" lytic lesions without reactive sclerosis; diffuse marrow replacement; CRAB criteria (hyperCalcemia, Renal insufficiency, Anemia, Bone lesions); imaging: skeletal survey (low-dose whole-body CT or MRI — more sensitive than plain films), FDG-PET for extent and response.

**Soft-tissue sarcomas**: arise from mesenchymal tissue — liposarcoma (fat-containing — variable differentiation), leiomyosarcoma (smooth muscle — retroperitoneal/pelvic), synovial sarcoma (periarticular — calcifications, "biphasic" MRI signal), malignant peripheral nerve sheath tumor (NF1 association — "dumbbell" shape through neural foramina), undifferentiated pleomorphic sarcoma (most common — older adults, deep soft tissue); imaging: MRI is modality of choice (size, extent, neurovascular involvement, compartment involvement — determines surgical resectability); staging: chest CT for pulmonary metastases (most common site), FDG-PET for grading and response.

**Bone infections**: osteomyelitis — acute (hematogenous — metaphyseal in children, vertebral in adults; subperiosteal abscess, sequestrum/involucrum) vs chronic (sinus tract, involucrum, sequestrum, sclerotic bone); imaging: MRI (marrow edema — STIR hyperintensity, enhancement), CT (cortical destruction, sequestrum, involucrum, cloaca), bone scan (increased uptake — nonspecific); complications: pathologic fracture, growth disturbance (pediatric).

#### 33.6 Radiation therapy planning and post-treatment surveillance imaging

**Radiation therapy planning**: imaging defines target volumes and organs at risk —
- **Simulation CT**: noncontrast CT scan in treatment position → used for dose calculation; sometimes MRI fusion (for better soft-tissue contrast — prostate, brain) or PET fusion (for metabolic target definition — FDG-avid tumor).
- **Target volume definition**: GTV (gross tumor volume — visible tumor), CTV (clinical target volume — GTV + microscopic extension), PTV (planning target volume — CTV + setup margin); organs at risk (OAR) — spinal cord, lungs, heart, kidneys, bowel — dose constraints limit toxicity.
- **Image-guided radiation therapy (IGRT)**: daily imaging (kV cone-beam CT, MV portal imaging, fiducial markers, surface-guided) → verify patient positioning and target localization → allows smaller PTV margins → higher dose to tumor with less margin for error.
- **Adaptive radiotherapy**: repeat imaging during treatment → adjust plan if anatomy changes (tumor shrinkage, weight loss, organ motion) → maintains target coverage while reducing normal tissue dose.

**Post-radiation imaging changes**:
- **Early (weeks–months)**: skin changes (erythema, desquamation), mucosal changes, marrow edema (T2/FLAIR hyperintensity — expected, resolves over months), radiation pneumonitis (ground-glass opacities in radiation field — resolves or progresses to fibrosis), radiation esophagitis (wall thickening, ulceration).
- **Late (months–years)**: radiation fibrosis (volume loss, architectural distortion, traction bronchiectasis in lung; skin contracture; retroperitoneal fibrosis), telangiectasia (chronic skin changes), osteoradionecrosis (bone death — especially mandible after head/neck RT), secondary malignancy (sarcoma, carcinoma — latency 5–30 years), vascular changes (accelerated atherosclerosis, telangiectasia), neurocognitive effects (white matter changes on MRI — demyelination).

**Post-treatment surveillance**: baseline imaging at 3–6 months post-treatment (post-surgical baseline — establishes new normal), then periodic surveillance (every 3–6 months for 2 years, then annually — depends on tumor type and risk); surveillance imaging detects recurrence early — local recurrence (at surgical bed/radiation field), regional recurrence (lymph nodes), distant metastases (most common site depends on primary).

**Response assessment during treatment**: imaging at mid-treatment (after 2–4 cycles chemotherapy or mid-radiation) → early response assessment (imaging response correlates with outcome — responders have better prognosis); FDG-PET shows metabolic response before anatomic change (PERCIST criteria — >30% decrease in SULpeak = metabolic response); functional MRI (DWI/ADC, perfusion) shows early cellular/microvascular changes.

**Imaging in treatment decision-making**: imaging findings influence treatment selection — resectable vs unresectable (imaging defines extent), organ-sparing vs radical surgery (imaging defines margins), neoadjuvant therapy response (imaging predicts pathologic response — complete pathologic response = no viable tumor at surgery), clinical trial eligibility (imaging-defined measurable disease per RECIST).

---

### 34 Synthesis: quality assurance, normal anatomy and musculoskeletal oncology

Part 006 completes the deepening of Domain 033 with three comprehensive chapters:

- **Quality assurance and physics testing**: the three-phase QA framework (acceptance, commissioning, routine), ACR accreditation and AAPM task group protocols, modality-specific QA schedules (CT daily/weekly/annual tests — air calibration, water phantom, AEC, dose output; MRI — ACR phantom, SAR, ghosting; ultrasound — phantom resolution/penetration, output power; radiography/fluoroscopy/nuclear medicine/mammography), display QC (DICOM GSDF calibration), PACS QA, and QA documentation/incident learning.
- **Normal anatomy atlas and systematic interpretation**: normal findings on each modality — chest radiograph (ABCDE approach, normal variants), head CT (gray-white differentiation, normal variants), chest/abdomen CT (organ-by-organ normal attenuation and enhancement), brain/knee MRI (T1/T2 signal characteristics, normal variants), abdominal/pelvic ultrasound (organ echotexture, normal variants); systematic interpretation principles (prior comparison, clinical correlation, structured reporting, normal variant recognition, multi-modality correlation).
- **Musculoskeletal oncology imaging**: primary bone tumor classification (benign — osteoid osteoma, GCTB, enchondroma, ABC; malignant — osteosarcoma, Ewing sarcoma, chondrosarcoma, chordoma), imaging features by modality (CT patterns, MRI signal characteristics), metastatic bone disease (lytic/blastic/mixed patterns, distribution, complications — pathologic fracture, cord compression, hypercalcemia), MRI protocols for tumor characterization and response monitoring (T1/STIR/DWI/post-contrast), Enneking staging, surgical margin classification, RECIST criteria, and post-treatment imaging assessment.

These chapters provide the quality infrastructure, normal baseline knowledge, and specialized oncology protocols that complete the clinical depth of the imaging domain — ensuring that radiologists and referring physicians have the tools to distinguish normal from abnormal, verify equipment performance, and manage the full spectrum of musculoskeletal pathology.

*Part 006 complete (~7,000 words): quality assurance protocols (acceptance/commissioning/routine, ACR accreditation, CT/MRI/US/nuclear medicine/mammography QA schedules, display/PACS QA), normal anatomy atlas (CXR, head/chest/abdomen CT, brain/knee MRI, abdominal/pelvic US — normal findings and variants), and musculoskeletal oncology imaging (primary bone tumor classification, metastatic patterns, MRI protocols, Enneking staging, RECIST response assessment, post-treatment imaging).*
