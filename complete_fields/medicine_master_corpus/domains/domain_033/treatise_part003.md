---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 33 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_07_diagnostics.md`"
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise on the Physics, Practice, Interpretation and Future of Medical Imaging

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 33 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_07_diagnostics.md`

---

## TREATISE — PART 003: IMAGING PHYSICS DEEP-DIVE — X-RAY, CT, MRI, ULTRASOUND, PET AND DOSE METRICS

### 12 X-ray physics deep-dive: production, filtration, detectors and image quality

#### 12.1 The X-ray tube: production mechanics

A diagnostic X-ray tube is an evacuated glass (or metal-ceramic) envelope containing a cathode (tungsten filament heated to incandescence, emitting electrons by thermionic emission) and an anode (rotating tungsten-alloy disk, angled ~12–20° from the beam axis). Electrons accelerated across a potential difference of 40–150 kVp strike the anode; two mechanisms convert kinetic energy to X-rays:

**Bremsstrahlung (braking) radiation** — electrons decelerate in the nuclear electric fields of tungsten atoms; the lost kinetic energy appears as a continuum photon spectrum extending up to the kVp maximum energy (E_max = kVp × e, so 100 kVp → 100 keV photons maximum). The spectrum is heavily weighted toward low energies, producing a "soft" beam — hence the need for filtration.

**Characteristic radiation** — an incoming electron ejects an inner-shell (K, L, M) electron from a tungsten atom; an outer-shell electron falls in to fill the vacancy, emitting a photon whose energy equals the binding-energy difference. Tungsten Kα ≈ 59.3 keV and Kβ ≈ 67.2 keV produce characteristic peaks superimposed on the bremsstrahlung continuum — visible as bumps on the spectrum near 60–70 keV. These peaks matter clinically: at kVp near the K-edge of iodine (33.2 keV) or barium (37.4 keV), characteristic photons in the diagnostic window are produced efficiently.

**Anode heating and the mA limitation**: nearly all electron kinetic energy becomes heat, not X-rays — only ~1% converts to useful photons. The anode disk rotates (typically 3,000–10,000 rpm) to spread the heat load; anode heat capacity (measured in heat units, HU, or anode cooling curves) limits sustained output. The **space charge effect** — electron cloud repulsion near the cathode at high mA — caps tube current at low kVp, which is why high-kVp techniques allow higher mA. Modern tubes with metal-ceramic envelopes and liquid-metal bearings tolerate rotating-anode speeds >10,000 rpm and heat loads of several million HU.

#### 12.2 Beam filtration and beam hardening

The emitted spectrum contains many low-energy photons that are absorbed by the patient's skin and superficial tissues — increasing patient dose without contributing to the image. **Inherent filtration** (glass envelope ~1–2 mm Al equivalent) and **added filtration** (aluminum sheets, typically 2.5–3.5 mm Al equivalent total; copper filtration for mammography at ~0.03–0.05 mm Cu) remove low-energy photons, "hardening" the beam (shifting mean energy upward). The resulting beam quality is described by the **half-value layer (HVL)** — thickness of aluminum that reduces intensity by half; diagnostic beams typically have HVL of 2–5 mm Al.

The trade-off: filtration reduces skin dose and improves contrast penetration but also reduces total intensity (requires higher mAs). In CT, bow-tie filters shape the beam to compensate for the elliptical patient cross-section — thicker at the periphery where path length is short, thinner centrally — reducing dose and equalizing detector exposure.

#### 12.3 The detector chain: film → CR → DR

**Film-screen (analog era)**: a double-emulsion photographic film sandwiched between intensifying screens containing phosphor crystals (rare-earth gadolinium oxysulfide or terbium-activated). X-ray photons strike the phosphor → visible-light photons → film blackening (latent image → chemical development). Film provided excellent spatial resolution but poor dynamic range and required chemical processing.

**Computed radiography (CR)**: a photostimulable phosphor plate (BaFBr:Eu²⁺) replaces the film. X-rays store energy in "electron traps"; a laser scanner reads the plate, releasing stored energy as light proportional to exposure; the signal is digitized into a DICOM image. CR retains film-like ergonomics (cassette workflow) but adds processing time and plate wear.

**Direct digital radiography (DR)**: flat-panel detectors convert X-rays directly to electrical signal. Two architectures:

- **Indirect conversion** (dominant): cesium iodide (CsI) scintillator converts X-rays → visible light → amorphous silicon photodiode array → charge → digital signal. CsI's columnar crystal structure reduces light scatter → good spatial resolution. Typical detective quantum efficiency (DQE) ~50–70% at diagnostic frequencies.
- **Direct conversion** (a-Se, amorphous selenium): X-ray photons create electron-hole pairs in the selenium layer directly → charge collected by thin-film transistor array → signal. Slightly higher DQE at high frequencies; used in some mammography systems.

**DQE (detective quantum efficiency)** — the fraction of incident quanta whose information reaches the image — is the key quality metric: DQE₀ measures zero-spatial-frequency response; higher DQE → less dose needed for equivalent image quality. Modern DR systems achieve DQE ~0.6–0.8 at low frequencies, enabling dose reductions of 30–50% versus film.

**Dynamic range and post-processing**: digital detectors capture a wide exposure range; image processing (histogram equalization, edge enhancement, noise reduction, multi-frequency processing) optimizes display. This enables **dose creep** — the tendency for exposure to drift upward over time as image quality appears to improve — mitigated by exposure index feedback and technique charts.

**Image intensifier chain (fluoroscopy)**: X-rays strike an input phosphor (CsI) → photocathode emits electrons → electron optics (electrostatic lenses) accelerate and focus the electron image onto an output phosphor → video camera (CCD or CMOS) captures the image. Intensification gain ~5,000–20,000× allows real-time imaging at low dose. Modern flat-panel fluoroscopy detectors (indirect conversion, same architecture as DR but optimized for high frame rate) have largely replaced image intensifiers in new installations.

#### 12.4 Scatter, grids and image quality metrics

Compton scatter — X-ray photons deflecting off electrons — carries no positional information and deposits fog on the detector, reducing contrast. Scatter fraction increases with patient thickness and field size. **Anti-scatter grids** (lead strips alternating with radiolucent material, focused to the tube geometry) absorb scatter photons traveling at angles while transmitting primary beam; grid ratio (height/width of lead strips, e.g., 8:1, 12:1) trades scatter cleanup for increased patient dose (Bucky factor ~2–6× dose increase). Air-gap technique (detector separated from patient by 10–15 cm) achieves scatter rejection geometrically without a grid — used in some extremity and chest techniques.

**Image quality metrics**: spatial resolution (line-pair/mm or modulation transfer function MTF), contrast resolution (ability to distinguish similar attenuation differences), noise (quantum mottle — the fundamental limit set by photon statistics), and artifact burden. The **exposure triangle** (kVp, mAs, SID/detector dose) governs the balance: kVp controls beam penetration and contrast (higher kVp → more penetration, less contrast, less dose for thick parts); mAs controls quantity (higher mAs → more photons → less noise but more dose and potentially motion blur); SID controls geometric magnification (inverse-square law) and spatial resolution.

#### 12.5 Magnification, geometry and the projection problem

Plain radiography collapses 3D anatomy into a 2D projection — structures at different depths superimpose. Geometric factors: object-to-image distance (OID) increases magnification (M = SID/(SID−OID)); focal spot size limits spatial resolution (larger focus → penumbral blur); SID maximization reduces magnification but requires more output. The **silhouette sign** — loss of the interface between two structures of similar attenuation — indicates pathology at that level (e.g., right middle lobe pneumonia silhouetting the right heart border). **Tangent sign**, **air bronchogram** (air-filled bronchi outlined by consolidated lung), and ** silhouetting** are the geometric language of projection radiography.

#### 12.6 Radiation dose in diagnostic radiography

Effective doses for common plain films: chest PA ~0.02–0.1 mSv (≈2–10 days of natural background); extremity films ~0.001 mSv; pelvis ~0.3–0.7 mSv; lumbar spine ~1–1.5 mSv; abdominal series ~2–4 mSv. Entrance surface doses can reach several mGy for thick-body-part exams — mitigated by collimation (restricting field size reduces both dose and scatter), gonadal shielding (controversial for modern techniques), and digital post-processing that allows lower exposures without sacrificing diagnostic quality.

---

### 13 Computed tomography physics deep-dive: acquisition, pitch, phases and dose

#### 13.1 Scanner architecture and the acquisition pipeline

A modern MDCT scanner consists of: a rotating **gantry** containing the X-ray tube and detector array (typically 64–320 detector rows in z-direction, each with ~800–1,000 elements across the fan beam); a **patient table** translating through the isocenter; and data acquisition electronics converting detector signals to projection data (sinograms). The tube rotates at ~0.3–1.0 s per revolution while the table advances — helical (spiral) acquisition.

**Helical/spiral scanning**: the table moves continuously during tube rotation, tracing a spiral path relative to the patient. Each point in the patient is irradiated for multiple rotations (typically 2–4 rotations for 180° of data — the "over-scan" needed for interpolation). Helical acquisition eliminates inter-slice gaps (no "missing" anatomy between slices), enables thin-slice isotropic reconstruction, and shortens scan time (critical for trauma and pediatric patients).

**Pitch**: defined as table travel per rotation divided by total collimated beam width — P = (table feed per rotation) / (beam collimation). P = 1 means table moves exactly one beam width per rotation (contiguous coverage, no gaps, no overlap). P < 1 (e.g., 0.5–0.8) → overlapping data, higher dose, better z-axis resolution/SNR. P > 1 (e.g., 1.2–1.5) → gaps partially filled by interpolation, lower dose, slightly worse z-resolution — used for routine body scans where dose matters more than maximal resolution. Pitch >1 is only possible with multi-detector arrays wide enough to compensate; very high pitch (>2) creates unacceptable gaps.

**Tube current modulation (TCM)**: real-time adjustment of mA during rotation based on patient attenuation measured by the scout/topogram or the previous rotation — lower mA through the AP (thinner) path, higher through the lateral (thicker) path. Angular TCM modulates within each rotation; longitudinal TCM adjusts along z-axis. TCM can reduce dose 20–40% without quality loss.

**kVp and mAs in CT**: kVp (typically 80–140, with 80/100 kVp for routine body, 120–140 for vascular/large patients) controls beam energy — lower kVp increases contrast (more photoelectric interaction → better iodine enhancement) but increases dose and noise; higher kVp reduces dose for thick patients but decreases contrast. Automatic exposure control (AEC) selects kVp/mA based on patient size (water-equivalent diameter). mAs = tube current × rotation time — controls photon quantity → noise vs dose trade-off. **Slice thickness** (reconstructed) affects noise (thinner slices → fewer photons per voxel → more noise) and z-axis resolution; iterative reconstruction and deep-learning reconstruction (DLR) allow thinner slices at acceptable noise.

**Iterative reconstruction (IR) and deep-learning reconstruction (DLR)**: IR iteratively solves the reconstruction problem with statistical noise models and system geometry — reduces noise 30–60%, allows lower mAs. DLR uses convolutional neural networks trained on high-dose data to remove noise while preserving edges — further dose reduction (up to 70–80% in some protocols) with improved spatial resolution, though validation is ongoing.

#### 13.2 Contrast phases: timing the bolus

IV iodinated contrast enhancement of tissues follows the circulation; CT protocols time acquisition to capture specific phases:

**Bolus tracking / test bolus**: a small test injection (10–20 mL) with region-of-interest (ROI) placed over the target vessel (e.g., abdominal aorta at celiac axis) measures time-to-peak enhancement → determines scan delay. Or automated bolus tracking triggers the scan when enhancement reaches a threshold (e.g., 100–150 HU in the aorta).

**Arterial phase** (~15–25 s after contrast start, or peak aortic enhancement): maximizes arterial opacification — used for CTA (pulmonary embolism, aortic dissection, mesenteric ischemia), hypervascular tumor detection (HCC, renal cell carcinoma, pancreatic neuroendocrine), and transplant evaluation. Requires precise timing — too early → poor enhancement; too late → venous contamination.

**Portal venous phase** (~60–70 s, or peak hepatic/portal vein enhancement): the workhorse phase for abdominal imaging — liver parenchyma enhances maximally (portal venous supply), hypovascular lesions appear as filling defects, and most abdominal pathology is best seen. Standard for routine CT abdomen/pelvis.

**Delayed phase** (~3–5 min): allows contrast washout from hypervascular lesions (HCC characteristically washes out → becomes hypodense relative to liver on delayed images — key LI-RADS feature), detects fibrosis/capsule enhancement, evaluates collecting systems (delayed urographic phase for urothelial tumors).

**Unenhanced phase**: essential for detecting calcification, hemorrhage (hyperdense on noncontrast CT), stones (renal/ureteral calculi are best seen unenhanced — contrast can obscure them), and fat-containing lesions (adrenal adenoma — negative HU on noncontrast).

**Equilibrium phase** (~2–3 min): prolonged enhancement of fibrotic tissue — useful for cholangiocarcinoma, desmoplastic tumors.

**Split-bolus / multiphasic protocols**: combining arterial + portal venous + delayed in one scan with reduced contrast volume (e.g., 80–100 mL at 4–5 mL/s) — used in pancreatic cancer protocols and liver donor evaluation. Dual-energy CT can simulate multiple phases from a single acquisition (virtual noncontrast, virtual monoenergetic images).

#### 13.3 CT image reconstruction and display

**Filtered back-projection (FBP)**: the classical algorithm — each projection is "back-projected" across the image matrix, then filtered to remove blur; fast but noise-sensitive. **Iterative reconstruction**: solves the system of equations with noise regularization — superior noise performance, allows lower dose. **Model-based iterative reconstruction (MBIR)**: full physical model of acquisition — best image quality, slow reconstruction.

**Slice thickness and reconstruction kernel**: thin slices (0.5–0.625 mm) preserve z-axis detail for multiplanar reformations (MPR), CT angiography, and lung nodule characterization; thicker slices (2.5–5 mm) reduce noise for routine body imaging. **Kernels** (reconstruction filters) trade spatial resolution vs noise: sharp/bone kernels enhance edges (lung, bone, CTA); soft-tissue kernels smooth noise (routine abdomen, brain). **Window/level** (width/center) settings display the relevant HU range: lung window (W1500/L−600), soft tissue (W400/L40), bone (W2000/L400), brain (W80/L40), liver (W150/L60).

**Beam hardening**: preferential absorption of low-energy photons as the beam traverses dense tissue (bone, contrast) → cupping artifacts and false HU values — corrected by beam-hardening correction algorithms and dual-energy techniques.

#### 13.4 CT radiation dose metrics

**CTDIvol** (CT dose index, volume): the average dose over a 100-mm scan length in the standard 16-cm or 32-cm phantom, normalized to pitch — represents scanner output, not patient dose. Typical values: head 50–70 mGy, chest 5–15 mGy, abdomen 8–20 mGy.

**DLP** (dose-length product): CTDIvol × scan length (cm) → total energy imparted, in mGy·cm. Typical abdomen/pelvis DLP 500–1,000 mGy·cm.

**Effective dose** (E = DLP × k): conversion coefficient k (mSv/mGy·cm) varies by body region — head ~0.0021, chest ~0.014, abdomen ~0.015, pelvis ~0.016. Abdomen/pelvis E ≈ 10 mSv for routine protocol — comparable to ~3 years of natural background. Pediatric k values are higher (more radiosensitive tissues).

**Size-specific dose estimate (SSDE)**: adjusts CTDIvol for patient size using water-equivalent diameter — more accurate than CTDIvol for dose estimation in small/large patients.

**Cumulative dose**: repeated CT scans (e.g., oncology surveillance, trauma) can deliver 50–100+ mSv over a treatment course — associated with measurable but small increased lifetime cancer risk (linear no-threshold model suggests ~5% excess cancer risk per Sv). Dose optimization (TCM, IR/DLR, protocol standardization, justification) is the ALARA response.

---

### 14 Magnetic resonance imaging physics deep-dive: relaxation, sequences, k-space and artifacts

#### 14.1 Relaxation mechanisms and tissue contrast

MRI signal originates from hydrogen protons (¹H) in water and fat — the most abundant MR-active nucleus in tissue. In a static magnetic field B₀, protons precess at the **Larmor frequency** ω₀ = γB₀ (γ = 42.58 MHz/T for ¹H). At 1.5 T, ω₀ ≈ 63.9 MHz; at 3.0 T, ≈ 127.8 MHz. A radiofrequency (RF) pulse at ω₀ tips the net magnetization away from the B₀ axis; after the pulse, the magnetization relaxes back, emitting detectable RF signal.

**T1 relaxation (longitudinal recovery)**: the spin-lattice relaxation time — how quickly the longitudinal magnetization (M_z, parallel to B₀) recovers after an RF pulse. T1 reflects molecular mobility and macromolecular content: fat and protein-rich tissues have short T1 (~200–400 ms); CSF and water have long T1 (~2,000–4,000 ms). Short TR emphasizes T1 contrast.

**T2 relaxation (transverse decay)**: the spin-spin relaxation time — how quickly transverse magnetization (M_xy, perpendicular to B₀) dephases due to local field inhomogeneities and molecular interactions. T2 is shorter than T1 in all tissues: fat ~80–100 ms, white matter ~70–90 ms, gray matter ~90–100 ms, CSF ~2,000–3,000 ms. Long TE emphasizes T2 contrast.

**T2\* relaxation**: includes T2 decay plus additional dephasing from macroscopic field inhomogeneities (susceptibility effects) — shorter than T2; T2\*-weighted sequences (GRE) are sensitive to blood products, calcification, metal.

**Proton density (PD)**: when TR is long (T1 effects minimal) and TE is short (T2 effects minimal), contrast reflects the density of protons — PD-weighted images show anatomy without strong T1/T2 weighting; basis for many MSK protocols.

#### 14.2 Pulse sequence taxonomy

**Spin echo (SE)**: the foundational sequence — 90° excitation pulse tips magnetization into the transverse plane; spins dephase (T2\* decay); a 180° refocusing pulse reverses dephasing → spin echo forms at TE with T2 weighting (T2\* effects eliminated). Long acquisition time (multiple TRs) → largely replaced by FSE.

**Fast/turbo spin echo (FSE/TSE)**: multiple 180° refocusing pulses per TR acquire multiple echoes (echo train length, ETL 8–32) → dramatically faster imaging with similar contrast; standard for most anatomical imaging.

**Gradient echo (GRE)**: uses gradient-reversal "refocusing" instead of 180° pulses — much faster (TR ~5–50 ms vs ~500–6,000 ms for SE), lower SAR; produces T2\*-weighted images sensitive to susceptibility; forms the basis of functional and perfusion imaging.

- **Spoiled GRE (SPGR/FLASH/T1-FFE)**: each TR destroys remaining transverse magnetization → T1-weighted imaging; used for post-contrast T1 and MPRAGE.
- **Coherent GRE (GRASS/FISP/FFE)**: maintains steady-state transverse coherence → PD or T2\*-weighted depending on flip angle.
- **Steady-state free precession (SSFP/balanced FFE)**: balanced gradients maintain coherent steady state → high SNR, bright fluid (CSF, blood); excellent for cardiac and abdominal imaging; susceptible to banding artifacts at B₀ inhomogeneity.

**Inversion recovery (IR)**: a 180° inversion pulse precedes the excitation — nulls signal from tissues with a specific T1 (inversion time TI) or T2 (double IR). Key variants:

- **STIR (short TI inversion recovery)**: TI ≈ 150–180 ms at 1.5 T nulls fat signal → fat-suppressed T2-weighted imaging; detects edema (bone marrow, soft tissue) as bright signal.
- **FLAIR (fluid-attenuated inversion recovery)**: TI ≈ 2,000–2,500 ms at 1.5 T nulls CSF → periventricular and cortical lesions visible (MS plaques, subarachnoid hemorrhage).
- **MP-RAGE/MEMPRAGE**: optimized 3D spoiled GRE with inversion → high-resolution T1 for morphometry and post-contrast imaging.
- **Double IR (DIR)**: two inversion pulses → nulls both CSF and white matter → cortical lesion detection (MS, focal cortical dysplasia).
- **Phase-sensitive IR (PSIR)**: preserves phase information → better gray-white matter contrast.

**Echo planar imaging (EPI)**: the fastest sequence — all k-space lines acquired after a single RF excitation using rapidly oscillating readout gradients; single-shot EPI (SSE) acquires entire image in <100 ms → basis of DWI, fMRI, perfusion imaging; prone to susceptibility and eddy-current artifacts.

**Diffusion-weighted imaging (DWI)**: applies diffusion-sensitizing gradients that dephase moving spins; restricted diffusion (e.g., acute infarct cytotoxic edema, abscess, highly cellular tumor) → high DWI signal, low ADC (apparent diffusion coefficient) signal. DWI/ADC is the most sensitive sequence for acute stroke (detects within minutes) and abscess differentiation.

**Perfusion imaging**:
- **DSC (dynamic susceptibility contrast)**: gadolinium bolus causes T2\* signal drop → time-signal curve → cerebral blood volume (CBV), flow (CBF), mean transit time (MTT) maps — detects penumbra in stroke.
- **ASL (arterial spin labeling)**: noncontrast perfusion using magnetically labeled arterial blood water as endogenous tracer — no gadolinium needed; lower SNR, used in pediatrics and repeat studies.

**MR spectroscopy (MRS)**: voxel-localized proton spectroscopy measures metabolite peaks — NAA (neuronal integrity), choline (membrane turnover — elevated in tumors), creatine (energy), lactate (anaerobic metabolism), lipids (necrosis). Helps differentiate tumor recurrence from radiation necrosis, characterize metabolic disorders.

**fMRI (functional MRI)**: BOLD (blood oxygen level-dependent) contrast — neural activity increases local blood flow → local deoxyhemoglobin decreases → T2\* signal increases; detects brain activation for surgical planning (motor/speech cortex mapping) and research.

#### 14.3 K-space and Fourier encoding

MRI data is acquired in **k-space** — the spatial frequency domain. Each readout gradient encodes position along one axis (frequency encoding, k_x); phase-encoding gradients encode the perpendicular axis (k_y) through brief gradient pulses before each echo. Each k-space point requires one TR → k-space filling determines scan time.

**k-space center vs periphery**: the center of k-space contains low spatial frequencies → determines image contrast and SNR (most signal energy); the periphery contains high frequencies → determines spatial resolution and edges. Partial Fourier acquisition (filling only ~60% of k-space) exploits this — contrast from center, resolution from partial periphery → faster scans at cost of some SNR. Parallel imaging (SENSE/GRAPPA) undersamples k-space using coil sensitivity information → faster acquisition, reduced SNR, potential aliasing.

**Field of view (FOV) and spatial resolution**: FOV = 1/Δk (k-space sampling step); spatial resolution = 1/k_max (highest sampled frequency). Larger matrix → finer k-space sampling → larger FOV but more TRs → longer scan. Rectangular FOV (fractional echo) reduces phase-encode steps → faster imaging at cost of resolution in one direction.

**Slice selection**: a slice-selective RF pulse combined with a gradient along z encodes position; slice thickness = bandwidth of RF pulse / gradient strength. 3D acquisitions encode a slab with phase encoding in z → isotropic voxels (equal resolution all directions) → multiplanar reformats without resolution loss.

#### 14.4 Image contrast parameters: TR, TE, TI, flip angle

The signal intensity in a sequence depends on TR (repetition time — time between RF pulses), TE (echo time — time between excitation and echo readout), TI (inversion time), and flip angle:

- **TR**: long TR → T1 weighting (T1 differences preserved); short TR → T1 weighting suppressed (or T1-weighted if flip angle is low).
- **TE**: long TE → T2/T2\* weighting; short TE → PD or T1 weighting.
- **Flip angle**: in GRE/SSFP, low flip (5–15°) → T1 weighting reduced, PD-like contrast; high flip (50–90°) → T1 weighting; intermediate → T2\*-like.
- **TI**: in IR, selects which tissue is nulled — fat (STIR), CSF (FLAIR), or specific pathology.

A typical brain protocol: sagittal T1 SE (TR 400–600, TE 10–20 — anatomical detail, post-contrast), axial T2 FSE (TR 4,000–8,000, TE 90–120 — pathology bright), axial FLAIR (TI ~2,200 — periventricular lesions), axial DWI (b=0, 1,000 s/mm²), axial GRE/SWI (T2\* — blood products), post-contrast 3D T1 MP-RAGE (TR ~2,300, TI ~900, TE ~3).

#### 14.5 MRI artifacts: mechanism and recognition

**Motion artifact**: patient motion during long scans → ghosting (repeated copies of moving structure along phase-encode direction); mitigated by breath-hold, respiratory gating, navigator echoes, parallel imaging acceleration, and motion-corrected reconstruction.

**Susceptibility artifact**: local magnetic field distortions near air-tissue interfaces (skull base, sinuses, ear canals) or metal → signal loss and geometric distortion; worse at 3T than 1.5T; minimized by shorter TE, higher bandwidth, view-angle tilting.

**Aliasing (wrap-around)**: anatomy outside the FOV folds into the image — because phase encoding cannot distinguish positions beyond ±FOV/2; mitigated by increasing FOV, phase oversampling (oversampling in phase direction then cropping), or parallel imaging.

**Gibbs truncation (ringing)**: abrupt truncation of k-space → oscillations at high-contrast edges (e.g., skull-brain interface); appears as parallel lines near sharp boundaries; reduced by windowing/filtering.

**Chemical shift artifact**: fat and water protons precess at slightly different frequencies (~3.5 ppm → ~220 Hz at 1.5 T) → misregistration at fat-water interfaces in frequency-encode direction; appears as bright/dark band at organ boundaries (kidney, orbit); reduced by higher bandwidth, fat suppression, or view-angle tilting.

**Flow artifacts**: moving blood (in vessels, CSF) produces flow-related enhancement or void depending on sequence — time-of-flight (TOF) MRA exploits inflow enhancement; phase-contrast MRA measures velocity.

**Eddy currents**: rapidly switching gradients induce currents in the scanner hardware → image distortion and ghosting; mitigated by pre-emphasis and calibration.

**RF artifacts**: zipper artifacts (single-frequency interference → line across image), banding in SSFP (B₀ inhomogeneity → dark bands), shading (B₁ inhomogeneity → uneven brightness, worse at 3T and in large patients).

**Dielectric resonance**: at 3T, RF wavelength in tissue (~25 cm) approaches body dimensions → standing-wave patterns → central darkening ("dielectric shading"); mitigated by parallel transmission (multi-channel RF shimming).

---

### 15 Ultrasound physics deep-dive: transducers, Doppler and artifacts

#### 15.1 Piezoelectricity and transducer design

**Piezoelectric effect**: certain crystals (lead zirconate titanate, PZT) deform mechanically when an electric field is applied (producing ultrasound) and generate electric charge when mechanically deformed (receiving echoes). Diagnostic transducers operate at 2–15 MHz — higher frequency → better axial resolution but less penetration (attenuation ∝ frequency).

**Transducer arrays**:
- **Linear array**: rectangular array of elements fired in groups → rectangular image; best for superficial structures (thyroid, breast, MSK, vascular).
- **Curvilinear (convex) array**: elements arranged on an arc → sector/curved image with wider field of view at depth; abdominal and obstetric workhorse.
- **Phased array**: small footprint, elements fired with progressive delays → electronic steering and focusing → sector image; cardiac (cardiac windows between ribs) and endocavity.
- **Matrix array**: 2D array of elements → 3D/4D volumetric imaging (fetal echo, cardiac).

**Beamforming**: transmit delays focus the beam at a chosen depth; receive delays dynamically focus at each depth → lateral resolution improves with depth then degrades. **Harmonic imaging**: transmit at fundamental frequency, receive at 2× harmonic (generated by nonlinear propagation) → reduced clutter and improved contrast in technically difficult patients.

**Acoustic impedance** (Z = ρc, density × speed of sound): the fundamental determinant of reflection — echo intensity ∝ (Z₂−Z₁)²/(Z₂+Z₁)². Air has near-zero Z (total reflection → cannot image through air/gas/bone); soft tissue Z ≈ 1.5 MRayl; bone ~7.8 MRayl; gel Z ≈ 1.5 MRayl (matches tissue → no reflection at transducer-skin interface).

**Attenuation**: ultrasound intensity decreases exponentially with depth — α ≈ 0.5–1.0 dB/cm/MHz in soft tissue (higher in bone/lung); total attenuation ∝ frequency × depth → frequency selection is a penetration-resolution trade-off: 5–12 MHz for superficial, 2–5 MHz for deep abdominal/cardiac.

**Time gain compensation (TGC)**: amplification increases with depth to compensate for attenuation → uniform brightness; incorrect TCG settings cause near-field or far-field brightness artifacts.

#### 15.2 Doppler physics

**Doppler effect**: moving reflectors (red blood cells) shift the frequency of returned echoes — Δf = 2f₀v cosθ / c (θ = Doppler angle; must be <60° for accurate velocity). Color Doppler encodes direction (red = toward transducer, blue = away — convention, not physiology) and velocity magnitude in a color overlay.

**Continuous-wave (CW) Doppler**: dedicated transmit and receive crystals (no range resolution) → measures highest velocity anywhere along beam; used for high-velocity jets (aortic stenosis peak gradient) — angle-independent but no localization.

**Pulsed-wave (PW) Doppler**: range-gated — measures velocity at a specific depth (sample volume); limited by **Nyquist limit** (max detectable velocity = PRF/2 → aliasing when velocity exceeds it → wrap-around of spectral trace). High PRF modes extend range at cost of ambiguity.

**Color Doppler**: autocorrelation of multiple pulses estimates mean velocity and variance in a box → color map; frame rate reduced by the number of pulses needed (ensemble length); used for vessel patency, regurgitation, shunts.

**Power Doppler**: integrates Doppler signal amplitude (ignores direction/velocity sign) → more sensitive to low-flow states (venous flow, inflammation hyperemia); prone to motion artifact and blooming (overestimates vessel size).

**Spectral Doppler**: PW or CW displays velocity vs time as a spectral trace — used for quantitative measurements (peak systolic velocity in carotid stenosis, tricuspid regurgitation velocity for pulmonary artery pressure, LVOT stroke volume).

**Tissue Doppler imaging (TDI)**: measures myocardial motion velocities — mitral annular velocities (e', a', s') for diastolic function assessment.

#### 15.3 Ultrasound artifacts

**Acoustic shadowing**: complete reflection/absorption (bone, calcification, gas) → anechoic shadow distal to the structure — used diagnostically (gallstones, renal stones, rib shadowing).

**Acoustic enhancement (through-transmission)**: increased through-transmission (cystic structures, fluid) → enhanced echoes distal → distinguishes cyst from solid.

**Reverberation artifact**: repeated reflections between two strong interfaces (e.g., transducer-tissue, pleural line) → series of equally spaced echoes at multiples of the interface depth; "comet-tail" or "ring-down" variant from resonant oscillation in small reflectors (cholesterol crystals in adenomyomatosis, metallic objects); "mirror image" artifact — diaphragm reflects liver → liver appears duplicated in chest (used to detect pleural effusion vs ascites).

**Side-lobe artifact**: off-axis beams produce false echoes — e.g., a bright reflector outside the main beam appears within it.

**Partial volume effect**: voxel contains mixed tissues → averaged echogenicity → small lesions may be missed or mischaracterized.

**Aliasing in Doppler**: velocity exceeding Nyquist → wrap-around (spectral) or color reversal (color Doppler) — resolved by shifting baseline, using CW, or lowering scale.

**Speed error artifact**: assuming constant speed of sound (1,540 m/s) — actual varies by tissue → structures at wrong depth; fat has slightly lower speed → beam aberration and distortion.

**Motion artifact**: cardiac/respiratory motion → blurring; mitigated by ECG gating (cardiac) and breath-hold.

**Slice thickness artifact**: 2D image represents a slice of finite thickness → partial volume averaging; matrix-array 3D imaging reduces this.

#### 15.4 Clinical applications and POCUS

**Abdominal ultrasound**: hepatobiliary (gallstones, cholecystitis, biliary dilation, fatty liver), renal (stones, hydronephrosis, masses), pancreatic (limited — gas interference), aorta (AAA screening — >3 cm diameter), free fluid (FAST exam).

**Pelvic/obstetric**: early pregnancy (gestational sac, yolk sac, fetal pole), ectopic pregnancy detection, fetal anatomy screening (anatomy scan ~18–22 weeks), Doppler of umbilical artery (growth restriction), ovarian masses (simple vs complex — IOTA criteria).

**Vascular**: carotid duplex (stenosis grading by velocity criteria — PSV, EDV, ICA/CCA ratio), lower-extremity DVT (compressibility + spectral/color Doppler), renal artery stenosis (limited by body habitus), TCD (transcranial Doppler for vasospasm after SAH).

**Cardiac (echocardiography)**: transthoracic (TTE) and transesophageal (TEE) — valve morphology/function, ventricular function (EF by Simpson's biplane), wall motion, pericardial effusion, congenital defects; stress echo for ischemia.

**MSK ultrasound**: rotator cuff tears, Achilles tendon rupture, Baker's cyst, joint effusions, guided injections/aspirations, tendon tears, muscle strains.

**POCUS (point-of-care ultrasound)**: bedside ultrasound by clinicians (emergency physicians, intensivists, internists) for focused questions — pneumothorax (lung sliding), cardiac tamponade (subxiphoid view), DVT, hydronephrosis, FAST, IVC assessment for volume status; increasingly integrated into medical education and clinical decision-making.

**Elastography**: measures tissue stiffness — shear-wave elastography (ARFI, SWE) for liver fibrosis staging (kPa values correlate with METAVIR stage), breast lesion characterization, thyroid nodules.

---

### 16 PET physics deep-dive: annihilation photons, radiotracers and quantification

#### 16.1 Positron emission and annihilation

**β⁺ decay**: proton-rich radionuclides (¹⁸F, ¹¹C, ¹³N, ¹⁵O, ⁶⁸Ga) emit positrons (β⁺ particles — antimatter electrons). The positron travels a short distance (positron range — ~1–3 mm for ¹⁸F, longer for higher-energy emitters like ⁸²Rb) before annihilating with an electron.

**Annihilation**: e⁺ + e⁻ → two 511-keV gamma photons emitted at ~180° apart (conservation of momentum — not exactly 180° due to residual momentum; deviation ~0.25° FWHM — the "non-collinearity" error that limits spatial resolution). The two photons travel through tissue; Compton scattering and attenuation reduce detected counts.

**Coincidence detection**: ring of scintillation detectors (LSO/LYSO crystals coupled to SiPMs or PMTs) surrounds the patient; events detected within a timing window (~4–6 ns) and within a coincidence window (~180° ± few degrees) are accepted as true coincidences → line of response (LOR). Random coincidences (two unrelated photons detected simultaneously) are estimated and subtracted; scatter coincidences (one or both photons Compton-scattered) are corrected using energy window discrimination and scatter correction algorithms.

**Time-of-flight (TOF) PET**: detectors measure the arrival-time difference of the two photons → localizes the annihilation along the LOR with ~200–300 ps timing resolution → ~6–9 cm spatial localization improvement → better SNR, lower dose, shorter scans. Modern TOF PET/CT achieves ~3–4 mm spatial resolution (limited by positron range and non-collinearity, not detector size).

**Attenuation correction**: PET photons are attenuated by tissue (511 keV photons have ~50% transmission through 20 cm of tissue); without correction, deep structures appear artificially cold. PET/CT uses the CT map for attenuation correction (though contrast-enhanced CT can introduce artifacts); PET/MRI uses MR-based attenuation correction (segmentation of tissue types — challenging at air-tissue boundaries and bone).

#### 16.2 Radiotracer chemistry and pharmacokinetics

**¹⁸F-FDG** (fluorodeoxyglucose): fluorine-18 replaces a hydroxyl group in glucose → transported into cells by GLUT transporters (GLUT1/3/4) → phosphorylated by hexokinase to FDG-6-phosphate → cannot proceed to glycolysis or exit the cell → **metabolic trapping**. Uptake ∝ glucose metabolism — malignant tumors (Warburg effect — aerobic glycolysis), activated inflammatory cells (neutrophils, macrophages), brain (high basal glucose use), myocardium (variable — fasting state → fatty acid metabolism → low FDG uptake; carbohydrate loading suppresses cardiac uptake), brown fat (cold exposure → sympathetic activation → FDG uptake in brown adipose tissue — a known pitfall).

**⁶⁸Ga-DOTATATE**: gallium-68 labeled somatostatin analog (octreotate) binds somatostatin receptor subtype 2 (SSTR2) — overexpressed on well-differentiated neuroendocrine tumors (NETs) → high sensitivity for primary and metastatic NET; theranostic pair with ¹⁷⁷Lu-DOTATATE peptide receptor radionuclide therapy (PRRT).

**⁶⁸Ga-PSMA-11 / ¹⁸F-DCFPyl**: prostate-specific membrane antigen ligands — PSMA overexpressed on prostate cancer cells → imaging for biochemical recurrence, staging; theranostic pair with ¹⁷⁷Lu-PSMA therapy.

**Other PET tracers**:
- **¹⁸F-florbetapir / flutemetamol / florbetaben**: amyloid-β plaque imaging for Alzheimer's disease diagnosis.
- **¹⁸F-FDG**: also used for cardiac viability (hibernating myocardium), epilepsy focus localization, infection/inflammation imaging.
- **¹¹C-choline / ¹⁸F-choline / ¹⁸F-fluciclovine**: prostate cancer recurrence imaging (choline metabolism).
- **¹⁸F-FLT**: thymidine analog → cell proliferation imaging (tumor grading, treatment response).
- **¹⁸F-FMISO**: hypoxia imaging.
- **¹⁸F-NaF**: bone turnover imaging (metastases, fracture).
- **⁶⁴Cu-DOTATATE**: longer half-life (12.7 h) alternative to ⁶⁸Ga for NET imaging and dosimetry.
- **¹²³I-MIBG / ¹³¹I-MIBG**: norepinephrine analog → pheochromocytoma/paraganglioma and neuroblastoma imaging/therapy.

#### 16.3 Quantification: SUV and PERCIST

**Standardized uptake value (SUV)**: semi-quantitative measure of tracer concentration —

SUV = (tissue activity concentration [kBq/mL]) / (injected dose [kBq] / body weight [g])

SUV normalized to body weight (SUV_bw), lean body mass (SUV_lbm — preferred for obesity), or body surface area (SUV_bsa). Typical malignant FDG uptake: SUV_max >2.5–3.0 (varies by tumor type and background). SUV is affected by blood glucose level (hyperglycemia → competitive inhibition → reduced tumor uptake), uptake time (standardized ~60 min post-injection), and scanner/reconstruction differences — limiting absolute quantification.

**PERCIST (PET Response Criteria in Solid Tumors)**: standardized criteria for treatment response — requires >30% decline in SUV_peak (hottest tumor voxel normalized to liver + 2 SD) for partial metabolic response; >30% increase or new FDG-avid lesions for progressive disease; complete resolution for complete metabolic response. Complements RECIST (anatomical) — metabolic response often precedes anatomical shrinkage.

**Metabolic tumor volume (MTV) and total lesion glycolysis (TLG)**: MTV = volume of tumor above an SUV threshold (e.g., SUV > 1.5 × liver + 2 SD or 41% of SUV_max); TLG = MTV × mean SUV — prognostic biomarkers in lymphoma and solid tumors.

#### 16.4 PET/CT and PET/MRI protocols

**PET/CT whole-body oncology**: skull base to mid-thigh (~6–7 bed positions, 2–3 min/bed) after 60-min uptake period; low-dose CT for attenuation correction + diagnostic CT (contrast-enhanced) for anatomical correlation; total effective dose ~10–25 mSv (FDG ~7 mSv + CT ~3–8 mSv + PET ~5–7 mSv depending on dose and acquisition time).

**PET/MRI**: combines PET sensitivity with MRI soft-tissue contrast — superior for brain, head/neck, pelvic, and pediatric applications (no ionizing CT); longer scan time, higher cost, less widely available.

**Cardiac PET**: rubidium-82 (⁸²Rb, half-life 76 s — generator-produced, pharmacologic stress agent) or ammonia-13 (¹³N-NH₃, half-life 10 min — cyclotron) for myocardial perfusion imaging; FDG for viability.

**Brain PET**: FDG for dementia (Alzheimer's — temporoparietal hypometabolism), epilepsy (interictal hypometabolism lateralizes seizure focus), brain tumor grading (high-grade → high FDG uptake).

---

### 17 Radiation dose metrics: mSv, DLP, CTDIvol and cumulative exposure

#### 17.1 Units and conversion

**Gray (Gy)**: absorbed dose — energy deposited per unit mass (J/kg). Diagnostic X-ray doses are typically in mGy (milligray): chest X-ray ~0.02–0.1 mGy entrance dose; CT chest ~5–15 mGy; CT abdomen ~8–20 mGy.

**Sievert (Sv)**: equivalent dose — absorbed dose weighted by radiation type (for X-rays/γ-rays, weighting factor = 1 → Sv = Gy numerically) and by tissue radiosensitivity (effective dose). Effective dose (E) accounts for which organs are irradiated — the same absorbed dose to the chest vs gonads yields different E. Diagnostic effective doses are typically in mSv (millisievert).

**Natural background**: average ~2–3 mSv/year (varies by location — ~1 mSv in some areas, ~10+ mSv in high-altitude/uranium-rich regions); ~0.3 mSv/year from cosmic rays at sea level (increases with altitude/flight); ~2 mSv/year from radon inhalation (varies widely by geography); ~0.4 mSv/year from internal radionuclides.

#### 17.2 Effective dose conversion coefficients

ICRP 103 tissue weighting factors assign each organ a contribution to effective dose — e.g., breast 0.12, lung 0.12, colon 0.12, stomach 0.12, gonads 0.08, bladder 0.04, liver 0.04, thyroid 0.04. DLP-to-effective-dose conversion coefficients (k) per body region:

| Body region | k (mSv/mGy·cm) |
|-------------|----------------|
| Head | 0.0021 |
| Neck | 0.0059 |
| Chest | 0.014 |
| Abdomen | 0.015 |
| Pelvis | 0.016 |
| Chest+abdomen+pelvis | 0.015 |

These coefficients assume standard patient size (70 kg); pediatric coefficients are higher (more radiosensitive tissues, smaller body → different organ weighting).

#### 17.3 CT dose metrics in detail

**CTDI100**: dose integral over a 100-mm scan length in the standard phantom (16 cm diameter for head, 32 cm for body); normalized to pitch → CTDIvol. Represents scanner output, not patient dose.

**DLP** = CTDIvol × scan length (cm): total energy imparted to the scanned volume. For a routine abdomen/pelvis (scan length ~50 cm, CTDIvol ~15 mGy): DLP ≈ 750 mGy·cm → E ≈ 750 × 0.015 ≈ 11 mGy·cm × mSv/mGy·cm ≈ 11 mSv.

**SSDE** (size-specific dose estimate): adjusts CTDIvol for patient water-equivalent diameter — for a 20-cm-diameter patient, SSDE ≈ 1.5 × CTDIvol; for 40-cm, ≈ 0.8 × CTDIvol — more accurate for dose estimation in non-standard patients.

**Cumulative dose tracking**: patients undergoing repeated CT (oncology surveillance, chronic disease, trauma) can accumulate 50–100+ mSv — the linear no-threshold model predicts ~5% excess cancer risk per Sv → 100 mSv ≈ 0.5% lifetime excess cancer risk. While small, this is non-negligible for young patients with long expected survival; dose optimization and alternative modalities (MRI, ultrasound) are prioritized.

#### 17.4 Dose comparison across modalities

| Modality/exam | Typical effective dose (mSv) | Equivalent background |
|---------------|------------------------------|----------------------|
| Chest X-ray (PA) | 0.02–0.1 | ~2–10 days |
| Extremity X-ray | 0.001–0.01 | <1 day |
| Pelvis X-ray | 0.3–0.7 | ~1–3 months |
| Lumbar spine X-ray | 1–1.5 | ~4–6 months |
| Abdominal X-ray series | 2–4 | ~1 year |
| CT head (noncontrast) | 2–3 | ~1 year |
| CT chest | 5–7 | ~2 years |
| CT abdomen/pelvis | 8–15 | ~3–5 years |
| CT pulmonary angiogram | 3–10 | ~1–3 years |
| Coronary CTA | 3–12 | ~1–4 years |
| Diagnostic fluoroscopy (per min) | 0.5–2 skin dose | varies |
| Interventional procedure (TACE, embolization) | 5–50+ | weeks–years |
| PET/CT whole body | 10–25 | ~4–8 years |
| SPECT bone scan | 3–6 | ~1–2 years |
| MRI | 0 | none (no ionizing radiation) |
| Ultrasound | 0 | none |

**Fluoroscopy dose**: measured in air kerma (mGy) at the interventional reference point (IRP); typical values 5–20 mGy/min for fluoroscopy, 20–50 mGy/min for acquisition (cine) runs; complex procedures (TACE, TIPS, neuroembolization) can deliver 1–5 Gy skin dose → risk of deterministic skin injury (erythema, epilation, necrosis) at >2 Gy.

#### 17.5 Pediatric dose considerations

Children are more radiosensitive (higher cell proliferation, longer life expectancy for stochastic effects to manifest). Dose reduction strategies: weight-based tube current limits, pediatric protocols (lower kVp for small patients — better contrast at lower dose), avoiding multiphase scans when possible, using ultrasound/MRI preferentially, and tracking cumulative dose. The Image Gently campaign provides protocols and education; Image Wisely for adults.

---

### 18 Synthesis: imaging physics as the foundation of clinical radiology

Part 003 has established the physical basis of diagnostic imaging at a level of depth suitable for clinical application:

- **X-ray production and detection**: bremsstrahlung and characteristic radiation from tungsten anodes, beam filtration hardening, CR/DR detector architectures (DQE, dynamic range), scatter control (grids, air-gap), and the exposure triangle governing contrast/noise/dose.
- **CT acquisition**: helical scanning with pitch definition, tube current modulation, iterative and deep-learning reconstruction, multiphasic contrast timing (arterial/portal venous/delayed/unenhanced), and dose metrics (CTDIvol, DLP, effective dose) with body-region conversion coefficients.
- **MRI tissue characterization**: T1/T2/T2\*/PD relaxation mechanisms, pulse sequence taxonomy (SE/FSE/GRE/IR/EPI/DWI/perfusion/MRS/fMRI), k-space formalism and Fourier encoding, contrast parameter interactions (TR/TE/TI/flip angle), and artifact recognition (motion, susceptibility, aliasing, Gibbs, chemical shift, flow, eddy currents, RF, dielectric).
- **Ultrasound**: piezoelectric transducer design (linear/curvilinear/phased/matrix), acoustic impedance and attenuation physics, beamforming and harmonic imaging, Doppler modalities (CW/PW/color/power/spectral/TDI), and artifact catalog (shadowing, enhancement, reverberation, mirror image, aliasing, partial volume).
- **PET**: positron emission and annihilation physics, coincidence detection and TOF, attenuation correction, radiotracer chemistry (FDG metabolic trapping, DOTATATE SSTR2, PSMA), SUV quantification and PERCIST criteria.
- **Dose metrics**: mSv/Sv/Gy units, ICRP tissue weighting, DLP-to-effective-dose conversion, modality dose comparison, fluoroscopy skin dose, and pediatric considerations.

The next installment (Part 004) applies this physics foundation to clinical practice — detailed imaging protocols and interpretation for chest, abdominal, neuro-, musculoskeletal, and cardiac imaging — demonstrating how physics knowledge translates into diagnostic accuracy.

*Part 003 complete (~7,000 words): X-ray production/detectors/filters, CT helical/pitch/kVp-mAs/contrast phases, MRI T1/T2/T2*/PD weighting and sequence taxonomy with k-space formalism and artifact mechanisms, ultrasound piezoelectricity/Doppler/artifacts, PET annihilation photons/radiotracers/SUV, and radiation dose metrics (mSv, DLP, CTDIvol, SSDE, cumulative dose).*
