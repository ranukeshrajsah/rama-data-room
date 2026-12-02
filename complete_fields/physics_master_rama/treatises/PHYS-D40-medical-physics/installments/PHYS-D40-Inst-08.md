---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "7,482 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 8"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "Classical electromagnetism, quantum mechanics (introductory), nuclear decay,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      7,482 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Exponential attenuation and HVL/TVL; Fourier
                        reconstruction (FBP, Radon transform); k-space phase accrual;
                        parallel-imaging unfolding; Bloch relaxation rates; acoustic
                        impedance and reflection; Doppler shift; coincidence geometry;
                        attenuation correction; compartment kinetics
EXPERIMENTAL REQUIREMENTS: None assumed; protocols and QA procedures developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 35, 49, 60, 62; IAEA TRS-398; IAEA Podgorsak handbook;
                        AAPM task-group reports 40, 53, 106, 142, 148, 155, 184, 219
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Webb; Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Paganetti; Bentel; Van Dyk; Metcalfe/Jones/Smith; Zagzebski;
                        Kremkau; Haacke; Liang & Lauterbur; McRobbie; Huettel
KNOWN LIMITATIONS:      Installments 9–14 pending; Parts 8–14 incomplete;
                        Part 7 complete within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-09.md (Part 8 — experimental foundations, dosimetry, QA)
```

**Installment:** 08 · **Parts covered:** Part 7B (complete — §§7.10–7.15; Part 7 now fully closed) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–7: Parts 1–6 are complete and Part 7A covered radiation production, transport, and therapy phenomena. This installment completes Part 7 by treating the complementary imaging side of the clinical chain: **the same physical interactions — attenuation, scattering, energy deposition, wave propagation — now exploited to form images rather than to deposit dose.** The organizing question mirrors 7A: for each modality, *which physical phenomenon is exploited, which is a nuisance, and which is a hard boundary condition on performance.* In 7B the exploited phenomena are differential attenuation and photoelectric contrast (7.10–7.11), nuclear spin relaxation under magnetic gradients (7.12), piezoelectric transduction and echo timing (7.13), and annihilation photon coincidence (7.14); the nuisances are scatter, beam hardening artifacts, susceptibility, acoustic shadowing, positron range, and septal penetration; the boundary conditions are ionizing dose per image, ~1 mm resolution limits, acoustic attenuation, and tracer-kinetic modeling uncertainty. Carrying forward from 7A: the μ_en/ρ and interaction coefficients of Part 5 now determine *image* contrast rather than dose deposition; FLASH reappears in §7.15 as the emerging-mode bridge between therapy and imaging research.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS OF MEDICAL RADIATION

Part 7 is organized into two halves. **Part 7A (Installment 07)** treated phenomena governing *production, transport, and therapy*: radiation generation (§§7.1–7.3), source delivery (§§7.4–7.5), charged-particle tissue interaction (§7.6), and the biological-mechanical layer of delivered dose (§§7.7–7.9). **Part 7B (this installment)** treats imaging phenomena (§§7.10–7.15): X-ray projection imaging and its detector physics, computed tomography, magnetic resonance imaging, ultrasound, nuclear-medicine emission imaging, and the emerging modalities that blur the diagnostic–therapeutic boundary. The two halves share one formal spine — the physical quantity detected is always a weak, noisy, positionally resolved version of the underlying interaction (photon attenuation, spin relaxation, acoustic echo, annihilation photon), and every reconstruction or display step trades signal, noise, dose, and resolution against one another.

## 7.10 X-ray imaging

### 7.10.1 Projection radiography: geometry, contrast, and magnification

Diagnostic radiography is the oldest clinical exploitation of §7.1's tube: a point-ish source projects an attenuated shadow of the patient onto a detector. Two geometric quantities govern resolution: the **source-to-image distance (SID, typically 100–180 cm)** and the **source-to-object distance**, which together set magnification M = SID/(SID − SOD) and geometric unsharpness u_g ≈ f·d/F as developed in §7.1.4 [D40-B70, Level A for geometry]. Image **contrast** is differential attenuation — the projection signal is I(x) = I₀exp(−∫μ dl) along each ray, so an object is visible when its effective attenuation coefficient μ_eff differs from background. Because photoelectric absorption scales approximately as Z³–Z⁴/E³ (§5.1.4), lowering kVp increases contrast but also dose and noise; the diagnostic sweet spot is set by the tissue contrast and the detector's noise floor, a trade that mammography (§7.10.4) pushes to its limit [Level B]. Scatter is the dominant image-quality degradant: Compton-scattered photons carry no positional information and form a quasi-uniform fog reducing contrast, removed by **anti-scatter grids** — lead septa tilted to pass primary photons while absorbing scatter [D40-B70, Level A mechanism]. Compression of the breast serves the same purpose geometrically by reducing thickness and scatter volume [§7.10.4].

### 7.10.2 Fluoroscopy and dynamic imaging

Fluoroscopy converts the static radiograph into a real-time movie at dose rates far below still-film exposures — historically 10–100 R/min entrance exposure rates, now expressed in air-kerma rate (~mGy/min) with modern pulsed modes [Level B]. The image chain evolved from the direct-view fluorescent screen through the **image intensifier** — an X-ray→visible-light→electron→visible-light cascade — to flat-panel detectors. Image-intensifier DQE is limited by the photocathode quantum efficiency and the minification geometry; flat-panel indirect detectors convert X-rays to visible light in CsI scintillator and read out on a-Si:TFT arrays with DQE ~0.3–0.6 at diagnostic frequencies [Level B]. Pulsed fluoroscopy (pulsed progressive, grid-controlled) cuts dose by synchronizing exposure to cardiac or respiratory phases; last-image-hold and roadmap functions separate display from acquisition. The physics constraint is fundamental: fluoroscopy images anatomy *during motion*, so frame rate, lag (temporal blurring from phosphor or detector persistence ~50–200 ms), and dose-per-frame trade against temporal resolution — the reason interventional fluoro typically runs 7.5–30 fps at entrance air-kerma rates of ~20–100 mGy/min for complex procedures, with peak skin-dose tracking mandatory for long cases [Level B; NCRP 147 framework B60].

### 7.10.3 Angiography

Angiography exploits contrast-media physics: an iodinated agent (typically 300–370 mg I/mL) injected intra-arterially fills the vessel lumen, and because iodine's K-edge is 33.2 keV, the optimal imaging spectrum is low-kVp — 60–90 kVp monoenergetic-ish beams place photon energies just above the iodine K-edge where photoelectric absorption is maximized while patient dose is minimized [D40-B70, Level A for K-edge; Level B for kVp selection]. The **K-edge technique** is the same physical principle as the Mo-anode choice in mammography (§7.1.3): tune the spectrum to the contrast agent's absorption discontinuity. Temporal requirements are extreme — cardiac angiography needs ≥15 fps to freeze motion, and modern systems run 15–30 fps with rotational 3D acquisitions (20–40° arcs in ~5–8 s) that reconstruct a vessel volume by essentially performing on-the-fly CT [Level B]. Dose is the hard boundary: coronary angiography delivers ~1–10 mSv effective dose depending on complexity, dominated by cine acquisition at 10–20× the fluoro dose rate; this is why modern systems enforce dose-area-product (DAP) meters and air-kerma alerts [Level B; B105].

### 7.10.4 Mammography

Mammography is the most stringently optimized projection modality. **Compression** (typically 80–150 N force) flattens the breast to ~2–4 cm thickness, reducing both geometric unsharpness and scatter volume — the physics justification for what is clinically justified as patient comfort [D40-B70, Level A mechanism]. The spectrum is shaped by target-filter pairs: **Mo/Mo or Mo/Rh** (Mo Kα 17.4/17.9 keV just above the breast-tissue photoelectric regime; Rh Kα ~20.2 keV) for thinner/denser breasts, and **W/Rh or W/Ag** for thick breasts where higher energy penetrates [Level A for energies; Level B for selection]. Magnification mammography uses a small focal spot (0.1 mm vs 0.3 mm) and increased OID, accepting ~1.6–2× geometric magnification and ~2–4× dose for microcalcification detail down to ~100–200 µm [Level B]. Scatter rejection relies on high-ratio grids (~4:1–5:1, 30–40 lines/cm) with careful alignment; air-gap technique trades dose for scatter rejection without a grid [Level B]. The clinically decisive quantity is microcalcification conspicuity: calcified lesions (Ca effective Z ~13 vs tissue ~7) give strong photoelectric contrast at these energies, and detection thresholds of ~0.1 mm structures set the spatial-resolution requirement that drives focal spot, detector DQE, and MTF specifications [Level B]. Mean glandular dose per standard two-view exam is ~1.5–4 mGy (Level B, machine-dependent).

### 7.10.5 Film/screen vs digital detectors

The detector chain is where projection radiography meets the general detector physics of Part 3 §3.7 and Part 6 §6.10. **Film/screen** — photographic emulsion on phosphor-coated polyester — was the reference for a century: quantum efficiency of the phosphor (~5–10% absorption per pass, but light trapping gives effective DQE ~0.2–0.35) and the characteristic H&D curve governing contrast and latitude [Level A mechanism; Level B values]. **Computed radiography (CR)** stores the latent image in a photostimulable phosphor plate read out by a laser scanner; **direct radiography (DR)** uses flat-panel a-Si photodiode arrays behind CsI scintillators. The digital chain's advantages are post-processing (window/level, edge enhancement, noise reduction), wide dynamic range eliminating retakes, and electronic archiving — but DQE and MTF must be measured per system, and the **NEQ (noise-equivalent quanta)** formalism of Part 6 §6.10 quantifies how much of the incident quantum information survives to the display [D40-B70, B81, Level A framework]. The clinical consequence: digital systems permit lower exposures for the same display quality, but dose reduction is bounded by the *displayed* noise floor, and "dose creep" — gradual exposure increases as digital systems tolerated them — was a documented failure mode of early CR/DR deployment [Level B].

**Figure 7.3 (described)** — *The six imaging signal chains, unified by attenuation-and-detection physics.* Six panels arranged by excitation source: (a) radiography/fluoroscopy — tube spectrum → patient attenuation → flat-panel scintillator → pixel array; (b) CT — polyenergetic fan beam → water phantom → FBP/iterative reconstruction → slice; (c) MRI — RF pulse trains on B₀ field → k-space → Fourier transform → image; (d) ultrasound — piezoelectric array → acoustic pulses → echo timing → B-mode/Doppler; (e) PET — β⁺ annihilation → two 511 keV photons → coincidence ring → LOR → image; (f) emerging — OCT interferogram / photoacoustic dual-signal / fluorescence emission. Common thread highlighted: every chain ends in a *noisy, positionally resolved measurement* requiring reconstruction or processing, and every chain has one dominant nuisance (scatter, beam hardening, susceptibility, attenuation, positron range, photon diffusion).

## 7.11 CT physics

### 7.11.1 Fan-beam and cone-beam geometry

CT replaces the single projection of §7.10 with ~100–1,000 projections per rotation around the patient. First-generation CT (Hounsfield 1971, Nobel 1979 [D40-B14, Level A history]) used a translate-rotate pencil beam and single detector; third/fourth-generation systems use fan-beam or cone-beam geometry with detector arrays spanning the field — fan angle ~30–60°, 700–1,000 detector channels per row, and multi-detector-row systems covering 4–256 mm of z-extent per rotation [Level B]. The source rotates ~0.3–1 s per revolution while the couch translates (pitch = table travel / beam collimation, typically 0.5–1.5); each projection is a line-integral measurement p(θ,s) = ∫μ(x,y)dl. The data are converted to **Hounsfield units**, HU = 1000(μ − μ_water)/μ_water — a calibrated attenuation scale, not a density, whose absolute calibration depends on the spectrum and phantom used [D40-B70, Level B convention]. Scatter in CT is modest (few %) because of collimation and detector anti-scatter grids, but **beam hardening** (§7.1.5) is the dominant spectral artifact: the polyenergetic beam hardens through the patient, producing cupping (center darker) in head scans and streaks at bone/tissue interfaces, partially corrected by bowtie filtration and software correction [Level B].

### 7.11.2 Filtered backprojection

Reconstruction inverts the Radon transform (Part 4 §4.9): the projection-slice theorem states that a 1-D Fourier transform of each projection yields a slice through the 2-D Fourier transform of the object, so filtered backprojection (FBP) applies a **ramp filter** |ω| to each projection (in Fourier space) and backprojects the result onto the image grid [D40-B70, B71, Level A mathematics]. The ramp filter is required because unfiltered backprojection blurs each point into a streak across the image; but ramp amplification makes FBP noise-sensitive — high-frequency quantum noise dominates, which is why CT image quality is fundamentally a dose–noise–resolution triangle [Level B]. FBP is exact for ideal parallel-beam data but approximate for fan/cone geometry, requiring geometric rebinning or cone-beam FDK corrections [Level B]. Iterative methods below supersede FBP where dose reduction or artifact correction matters.

### 7.11.3 Iterative reconstruction

**Iterative reconstruction** solves the inverse problem statistically: an initial image estimate is forward-projected through a system model (including scatter, beam hardening, detector response, and regularization priors), compared to measured projections, and updated over iterations. Model-based iterative reconstruction (MBIR) and hybrid statistical methods (ASiR, SAFIRE, ADMIRE — vendor names, Level B) reduce noise substantially relative to FBP at equal dose — reported dose reductions of ~30–60% at equivalent image quality, model-dependent [Level B]. The cost is nonlinear artifacts ("plastic" or waxy textures when regularization is aggressive), slower reconstruction, and proprietary algorithms that resist independent verification — a real clinical-physics concern because algorithm choice changes HU values slightly, affecting downstream quantitative uses [Level B]. Statistical reconstruction also enables **low-dose CT protocols** and **metal-artifact reduction** by modeling the artifact in the forward projection [Level B].

### 7.11.4 Dual-energy CT

**Dual-energy CT (DECT)** acquires two datasets at different effective energies — either by fast kVp switching (80/140 kVp within one rotation), dual-source geometry (two tubes at different potentials), or dual-layer/spectral detectors [Level B]. The physics exploits the energy dependence of the two dominant interactions: **photoelectric absorption** scales ~Z³/E³ while **Compton scattering** depends on electron density and varies slowly with energy. Solving the two-measurement system for basis materials (typically water and iodine, or calcium and water) yields **material-decomposed images**: virtual non-contrast images, iodine maps quantifying contrast-agent concentration in mg/mL, virtual monoenergetic images at chosen keV (e.g., 40–70 keV to enhance iodine conspicuity like angiography), and effective-Z maps [D40-B70, B81, Level A physics; Level B implementation]. Applications: renal stone composition (uric acid vs calcium oxalate), gout crystal detection, pulmonary embolism iodine maps, metal-artifact reduction, and opportunistic bone-density estimation [Level B].

### 7.11.5 Photon-counting CT

**Photon-counting CT (PCD)** replaces the energy-integrating scintillator–photodiode chain with direct-conversion semiconductor detectors (Si, CdTe, CZT) that count individual photons and assign them to multiple energy bins (~2–5 thresholds, ~5–20 keV resolution) [Level B]. Removing the scintillator eliminates optical blur → spatial resolution improves toward ~0.25 mm isotropic; removing electronic readout noise improves low-dose performance; and intrinsic spectral information enables material decomposition without dual-kVp switching [Level B]. Early clinical PCD systems (Si-based, ~2021 onward) show dose reductions of ~30–50% and improved iodine detectability; CdTe/CZT large-area detectors remain in development [Level B; research frontier]. The boundary conditions are detector physics: charge sharing and K-escape events blur energy assignment, pulse pileup at high flux, and count-rate limits (~10⁷–10⁸ counts/mm²/s) that constrain tube output — PCD is the clearest example of detector physics (Part 3 §3.7) driving clinical capability [Level B].

## 7.12 MRI physics

### 7.12.1 Precession and resonance

MRI exploits nuclear magnetic resonance of abundant nuclei — overwhelmingly the proton (¹H, spin ½, gyromagnetic ratio γ/2π = 42.577 MHz/T) in water and fat — in strong static fields B₀ of 1.5, 3.0, and increasingly 7.0 T [D40-B15–B17, B81, Level A physics; B82]. In B₀ the proton magnetic moments precess about the field at the **Larmor frequency** ω₀ = γB₀ — at 1.5 T, 63.87 MHz; at 3 T, 127.74 MHz [Level A]. The Bloch equations describe the macroscopic magnetization M: precession about B₀, longitudinal relaxation toward equilibrium with time constant T1, and transverse decay with T2; an RF pulse at ω₀ tips M by a flip angle α = γB₁τ, and the tipped transverse magnetization induces a measurable EMF in a receive coil — the signal source [D40-B81–B83, Level A]. Signal scales roughly with B₀ (SNR ∝ B₀ at fixed voxel and bandwidth, approximately, Level B) and voxel volume; the entire clinical enterprise is acquiring enough phase-encoded data points before the signal decays.

### 7.12.2 Relaxation mechanisms (T1, T2, T2*)

Relaxation is the physical basis of MRI contrast — and its nuisance. **T1 (spin–lattice)** is recovery of longitudinal magnetization as spins exchange energy with their molecular environment; it depends on molecular mobility — the correlation-time spectral density at ω₀ — so fat (~200–300 ms at 1.5 T) and water (~2,000–4,000 ms) differ sharply [Level B typical values]. **T2 (spin–spin)** is decay of transverse coherence from dipole–dipole interactions; it is always shorter than T1 and water-rich tissues have long T2 (~50–200 ms) while tendons/ligaments have very short T2 (~1–5 ms) [Level B]. **T2\*** adds static field inhomogeneity — local B₀ variations from susceptibility differences dephase the signal faster: 1/T2* = 1/T2 + 1/T2,in where T2,in is the inhomogeneity contribution [Level A]. T2* decay is exploited by GRE sequences but limits fat suppression and creates susceptibility artifacts near air–tissue interfaces, surgical clips, and sinuses — the dominant image-quality boundary at 3 T and worse at 7 T [Level B].

### 7.12.3 Pulse sequences (SE, FSE, GRE, EPI)

A **pulse sequence** is a timed train of RF pulses and gradients that weights the image by chosen relaxation times. **Spin-echo (SE)** uses a 90° excitation followed by 180° refocusing pulses that cancel static dephasing, producing pure T2 contrast at TE; **fast/turbo SE (FSE/TSE)** acquires multiple echoes per TR, trading some T2 blur for ~8–32× speed [D40-B82, B83, Level A]. **Gradient-echo (GRE)** omits the 180° pulse — faster, allows small flip angles and 3D acquisitions, but suffers T2* decay and susceptibility; spoiled GRE (FLASH/SPGR) and steady-state free-precession (SSFP: TrueFISP/bSSFP) are workhorses for 3D and cardiac imaging [Level B]. **Echo-planar imaging (EPI)** traverses k-space in a single echo train — tens of ms per slice — enabling fMRI and diffusion at high speed but with severe susceptibility and eddy-current distortions [Level B]. Contrast weighting is controlled by TR (repetition time: short TR → T1 weighting) and TE (echo time: long TE → T2 weighting); inversion-recovery sequences add a 180° pulse with TI (inversion time) to null specific tissues (STIR fat-suppression, FLAIR CSF suppression) [D40-B82, B83, Level A].

### 7.12.4 k-space coverage strategies

MRI does not directly image space: phase-encoding gradients imprint spatial frequency onto the signal, and each acquired echo fills one point of **k-space**, the 2-D Fourier domain of the image. Coverage strategy sets speed, resolution, and artifacts: **Cartesian** filling is robust but slow; **radial** and **spiral** trajectories are motion-robust and intrinsically oversample k-space center (contrast); **partial Fourier** exploits Hermitian symmetry to halve acquisition; **compressed sensing** adds incoherent undersampling + sparsity priors (Level B, research frontier). The k-space center encodes contrast and bulk signal; the periphery encodes resolution — so aggressive acceleration degrades resolution before contrast, a principle exploited by parallel imaging and by real-time MRI for MR-guided therapy [Level A framework].

### 7.12.5 Parallel imaging (SENSE, GRAPPA)

**Parallel imaging** uses the spatial sensitivity of multiple receiver coil elements to unfold aliased images acquired with reduced phase-encoding steps — the acceleration factor R = N_full/N_acquired typically 2–4, with g-factor geometry penalties [D40-B30–B31, Level A method]. **SENSE** unfolds in image space using known coil sensitivities; **GRAPPA** interpolates missing k-space lines from acquired neighbors using autocalibration [Level A]. The speed gain trades SNR (∝√R at best, worse with g-factor) and can amplify artifacts; it is essential for EPI (fMRI, DWI) and for real-time cine MRI [Level B].

### 7.12.6 Diffusion/perfusion/functional imaging (DWI, ASL, BOLD-fMRI)

**Diffusion-weighted imaging (DWI)** sensitizes the signal to Brownian water motion by applying paired diffusion gradients (Stejskal–Tanner, B28 [D40-B28, Level A]): signal attenuation S(b) = S₀ exp(−b·ADC), where b (s/mm²) encodes gradient strength, duration, and spacing, and ADC (apparent diffusion coefficient, mm²/s) quantifies tissue microstructure — restricted diffusion in acute stroke, tumor cellularity, and white-matter tracts (DWI is often the only acute-stroke sequence positive within hours) [Level B]. **Perfusion** methods include DSC (dynamic susceptibility contrast — Gd bolus passage), DCE (dynamic contrast enhancement — T1 shortening kinetics), and ASL (arterial spin labeling — magnetically labeled blood water as endogenous tracer, no contrast agent) [D40-B85, Level B]. **BOLD-fMRI** exploits the paramagnetic deoxyhemoglobin: neural activity increases local blood flow/oxygenation, reducing local deoxyhemoglobin and thus T2* decay — a 1–5% signal change at ~2–3 s hemodynamic lag [D40-B18, B85, Level A mechanism; Level B interpretation caveat]. All functional contrasts are indirect — they measure hemodynamic or diffusional proxies, not neurons directly — a conceptual boundary the corpus keeps explicit [Level A].

### 7.12.7 High-field (3T, 7T) effects

Higher B₀ improves SNR (~∝B₀) and spectral resolution but worsens three physics problems [D40-B83, B84, Level B]. **SAR** (specific absorption rate) scales ~B₀²·B₁² — RF heating limits sequence parameters, especially at 7 T where SAR can exceed regulatory limits (whole-body ≤4 W/kg, head ≤3.2 W/kg per IEC/FDA guidance, Level B) and requires parallel transmit to manage B₁⁺ field inhomogeneity. **Susceptibility** artifacts scale with B₀ — T2* shortening, geometric distortion in EPI, and signal voids near bone/air grow worse. **Chemical shift** displacement (fat–water frequency difference ~3.5 ppm ≈ 440 Hz at 3 T) worsens with field, demanding better fat suppression. T1 values shorten with field (water T1 ~4,000 ms at 1.5 T → ~2,000 ms at 3 T), altering sequence timing. The physics boundary: 7 T doubles SNR again but roughly doubles every artifact; clinical 7 T MRI is justified for high-resolution neuroimaging and spectroscopy, not routine body imaging [Level B].

## 7.13 Ultrasound physics

### 7.13.1 Piezoelectric transducers

Ultrasound generates and detects sound with **piezoelectric crystals** (PZT, PVDF, or single-crystal composites) that convert electrical pulses to mechanical vibrations and returning echoes back to charge — a reversible transduction at the heart of the modality [D40-B86–B88, Level A]. Diagnostic frequencies span ~2–18 MHz (most abdominal/cardiac ~2–5 MHz, superficial/musculoskeletal ~7–18 MHz); at c ≈ 1540 m/s in soft tissue the wavelength λ = c/f is ~0.1–0.75 mm, setting the diffraction-limited lateral resolution at ~λ/2 and the axial resolution at ~c·τ/2 where τ is the pulse duration (typically 1–3 cycles, giving ~0.3–1 mm axial resolution) [Level A for wave physics; Level B for parameters]. A linear or phased array of elements is pulsed with computed delays to synthesize a focused beam; the same elements receive echoes within a time-gain-compensated window. Frame rates are bounded by the two-way travel time: at 5 cm depth, round-trip time = 2·0.05/1540 ≈ 65 µs per line; with ~128–256 lines per frame and sector formats, frame rates of 30–60 fps are achievable — the physics basis of real-time ultrasound [Level B].

### 7.13.2 Beamforming and focusing

**Beamforming** applies per-element delays to steer and focus the transmitted beam; the receive path applies matched delays and sums element signals coherently, synthesizing a focal zone at the depth of interest. Transmit focusing uses a fixed geometric focus (or multiple foci); receive (dynamic) focusing is applied in real time per sample — a key advantage over transmit-only systems [D40-B87, B88, Level A mechanism]. The fundamental trade: **aperture and frequency determine both resolution and penetration** — higher frequency gives finer resolution but attenuation ~α·f·d limits depth; the operator's frequency choice is literally a physics tradeoff between resolving power and echo return. Aperture size trades lateral resolution against depth of field and near-field clutter. Modern systems use synthetic aperture, coded excitation, and spatial compounding — averaging multiple steered frames to suppress speckle noise at the cost of frame rate and motion blur [Level B].

### 7.13.3 Attenuation and time-gain compensation (TGC)

Ultrasound attenuation is roughly **0.5–1.0 dB/cm/MHz** in soft tissue (frequency-dependent absorption plus scattering) [Level B; range across tissues]. An uncorrected 5 MHz beam loses ~5–10 dB per cm... more precisely ~2.5–5 dB/cm, so echoes from 10 cm depth are 25–50 dB weaker than shallow echoes — a dynamic range no amplifier could display. **Time-gain compensation (TGC, also called DGC)** applies depth-dependent gain timed to the expected echo arrival: shallow echoes amplified less, deep echoes more, approximating the inverse attenuation curve [D40-B87, B88, Level A mechanism]. Over-compensation amplifies deep noise; under-compensation leaves deep anatomy invisible. Attenuation also causes **acoustic shadowing** (behind bone/calcification — a diagnostic feature) and **enhancement** (behind fluid — because fluid attenuates less than tissue). Nonlinear propagation at high intensity generates **harmonic frequencies** (2f₀) used in **tissue harmonic imaging** to suppress near-field clutter — the same physical nonlinearity that sets the thermal-index boundary [Level B].

### 7.13.4 Doppler ultrasound (CW, PW, color, spectral)

The **Doppler effect** encodes motion: a moving scatterer shifts the echo frequency by Δf = 2f₀v·cosθ/c (factor 2 for round-trip, θ the beam–velocity angle) [Part 5 §5.7, D40-B87, Level A]. **Continuous-wave (CW) Doppler** uses separate transmit/receive elements with no range resolution — high Nyquist limit but ambiguous range; **pulsed-wave (PW) Doppler** gates a short pulse train at a chosen depth (range gate), trading velocity range for depth selectivity; **color Doppler** autocorrelates an ensemble of pulses per pixel to display mean velocity and variance as a color overlay; **spectral Doppler** displays the full velocity spectrum at one gate for quantitative measurement (e.g., transvalvular gradients) [D40-B87, B88, Level A mechanisms]. The **angle dependency** is the dominant error: Δf ∝ cosθ, so 20° misalignment underestimates velocity by ~6% (cos20° = 0.94), 45° by 29% — hence the clinical rule to keep θ < 60° (cos60° = 0.5, a factor-of-two error) [Level B]. Aliasing occurs when velocity exceeds the Nyquist limit v_N = c·PRF/(4f₀·cosθ) — solved by baseline shift, higher PRF (with range ambiguity), or CW [Level A].

### 7.13.5 Elastography (strain, shear-wave)

**Elastography** images tissue stiffness — the mechanical property the modality otherwise cannot see. **Strain elastography** applies gentle compression (or uses cardiac pulsation) and cross-correlates pre/post-displacement frames to map local strain; stiff lesions deform less than surrounding tissue. **Shear-wave elastography** measures shear-wave propagation speed c_s: an acoustic radiation force or external vibration generates shear waves, and tracking their arrival gives c_s = √(μ/ρ), where μ is shear modulus — converted to Young's modulus E ≈ 3μ for incompressible tissue [D40-B88, Level A physics; Level B implementation]. Liver fibrosis staging, thyroid nodule characterization, and breast lesion assessment are validated applications; the boundary is that strain imaging is qualitative and operator-dependent while shear-wave provides quantitative stiffness in m/s or kPa [Level B].

### 7.13.6 Contrast agents (microbubbles)

**Microbubble contrast agents** — gas-filled (perfluorocarbon or air) phospholipid-shelled spheres ~1–8 µm diameter — are pure ultrasound physics: injected intravenously, they remain intravascular and oscillate nonlinearly in the acoustic field, generating strong harmonic echoes at 2f₀ and 3f₀ that tissue does not produce at the same amplitude [D40-B87, B88, Level A mechanism]. **Contrast-specific imaging** filters for harmonic signal, dramatically improving vascularity detection in liver lesions, myocardial perfusion, and Doppler enhancement. Safety is governed by the **mechanical index (MI)** and **thermal index (TI)** — real-time displayed derated-output indicators standardized by AIUM/NEMA/IEC (B66 [D40-B66, Level A standard]; ter Haar safety text B89). The physics boundary: microbubbles are destroyed by high-MI pulses, enabling **ultrasound-targeted microbubble destruction** for drug delivery research — Level D clinical status [Level D].

**Worked Example 7.4 — Acoustic reflection at a tissue interface.** *Given:* a 5 MHz ultrasound pulse encounters a fat–muscle boundary. Acoustic impedances (soft tissue, Level B [D40-B86, B88]): Z_fat ≈ 1.38 × 10⁶ kg m⁻² s⁻¹ (MRayl), Z_muscle ≈ 1.70 MRayl. *Find:* the fraction of incident intensity reflected at a single interface. *Solution:* intensity reflection coefficient R = ((Z₂ − Z₁)/(Z₂ + Z₁))² = ((1.70 − 1.38)/(1.70 + 1.38))² = (0.32/3.08)² = (0.104)² = 0.0108 — about **1.1% of intensity reflected per interface**. *Interpretation:* an individual soft-tissue interface is acoustically nearly transparent, yet the body contains ~10⁵–10⁶ such interfaces; the echoes that form a B-mode image are the small fraction returning coherently along the beam axis. This explains why ultrasound is exquisitely sensitive to small impedance differences (fat vs muscle, tumor vs parenchyma) yet nearly blind through bone (Z_bone ≈ 6.1–7.8 MRayl gives R ≈ 30–45%, plus total absorption — the acoustic shadowing of §7.13.3). *Unit check:* Z in MRayl (10⁶ kg·m⁻²·s⁻¹); R dimensionless — the impedance units cancel. *Level B for Z values; Level A for formula.*

## 7.14 Nuclear medicine imaging

### 7.14.1 PET physics (annihilation, coincidence detection)

Positron emission tomography images the distribution of β⁺-emitting radiopharmaceuticals. The physics chain: a proton-rich nucleus decays by β⁺ emission (or electron capture); the emitted positron travels a short distance (the **positron range**, ~1 mm for ¹⁸F, up to ~5 mm for high-energy isotopes like ⁸²Rb — Level B) slowing down in tissue; at rest it annihilates with an electron, producing two 511 keV photons emitted nearly **back-to-back** — 180° apart within an **acolinearity** of ~0.25° FWHM (the small non-collinearity from residual electron momentum) [D40-B21, B69, B98, Level A physics]. A ring of coincidence detectors around the patient registers photon pairs within a timing window (~4–6 ns); the **line of response (LOR)** connecting the two detector hits localizes the annihilation to that line, and hundreds of millions of LORs are reconstructed into a 3-D activity image [D40-B21, B22, Level A mechanism]. Clinical PET uses ¹⁸F-FDG (~110-min half-life, produced by cyclotron per §7.3.3); the tracer's biodistribution — glucose metabolism — is the biological signal, while the imaging physics is purely the coincidence detection [D40-B98, B99, Level B].

### 7.14.2 Attenuation and scatter correction in PET

Two physical effects dominate PET quantitation. **Attenuation**: the 511 keV photons must traverse the patient; in water μ ≈ 0.096 cm⁻¹, so a 20 cm path attenuates by exp(−0.096·20) ≈ 0.15 — only ~15% of annihilation photons emerge from deep structures, and the two-photon coincidence probability is the square of single-photon survival (~2% at 20 cm depth) [Level B]. Correction uses the patient's CT scan (CTAC — CT-based attenuation correction) or transmission scanning to estimate the attenuation path for every LOR [D40-B22, Level A]. **Scatter**: Compton-scattered photons that lose their back-to-back correlation but fall within the energy window (~425–650 keV) and timing window create false LORs — scatter fractions of ~10–40% depending on tracer distribution and patient size, corrected by model-based scatter estimation or energy-window methods [Level B]. **Randoms** — two unrelated singles detected within the coincidence window — scale with activity² and are corrected by delayed-window subtraction [Level A]. Accurate corrections are essential because PET quantitation feeds SUV (standardized uptake value) thresholds that drive oncology decisions; uncorrected errors of 10–20% are clinically significant [Level B].

### 7.14.3 Time-of-flight PET

**Time-of-flight (TOF) PET** measures the arrival-time difference Δt of the two 511 keV photons to localize the annihilation *along* the LOR, not just on it: Δx = c·Δt/2 where c ≈ 0.3 mm/ps. With coincidence timing resolution of ~200–400 ps, the position uncertainty along the LOR is ~3–6 cm FWHM — a modest but clinically valuable improvement in effective resolution and, more importantly, a large SNR gain (variance reduction roughly proportional to timing resolution improvement, ~2–4× effective sensitivity at 300 ps) [D40-B108, Level A physics; Level B performance]. TOF-PET enabled lower injected doses or shorter scans — clinically significant for pediatric and total-body imaging. The timing resolution is limited by detector physics (scintillator decay time, SiPM timing jitter, depth-of-interaction uncertainty) and by the fact that photon arrival-time difference also encodes the annihilation's offset from the LOR midpoint [Level B]. The extreme limit — total-body PET (uEXPLORER, ~2 m axial coverage) — exploits TOF sensitivity across the whole body for 40× sensitivity gain [Level B, research frontier].

### 7.14.4 SPECT physics (collimator, orbit, reconstruction)

**Single-photon emission computed tomography (SPECT)** images γ-emitting radiopharmaceuticals — dominated by ⁹⁹ᵐTc (140.5 keV γ, 6 h half-life) — by rotating a planar gamma camera around the patient and reconstructing the 3-D distribution [D40-B23, B69, B72, Level A]. Unlike PET's electronic collimation, SPECT requires a **physical collimator**: a septal array of lead holes that admits only photons traveling along a defined direction. Parallel-hole collimators preserve geometry (narrow field, low sensitivity ~10⁻⁴); fan-beam and converging-hole collimators trade resolution for sensitivity in cardiac and brain imaging [Level B]. The dominant resolution limits are septal penetration (140 keV photons scatter/penetrate thin septa — why ⁹⁹ᵐTc is preferred over higher-energy isotopes), collimator geometry (resolution ~8–15 mm FWHM typical), and scatter [Level B]. The camera orbits ±90–180° acquiring planar images at ~60–120 projections per head; reconstruction uses filtered backprojection or iterative algorithms (OSEM — ordered-subsets expectation maximization) with attenuation and scatter correction from CT (hybrid SPECT/CT) [Level A]. SPECT resolution (~10 mm) is fundamentally worse than PET (~4–5 mm) because of the physical collimator's geometric efficiency–resolution trade — the price of imaging single photons without coincidence [Level B].

### 7.14.5 Radiopharmaceutical kinetics and compartment models

Emission imaging quantifies not just location but *kinetics*: radiopharmaceuticals distribute among organs according to physiological compartments — blood, interstitial fluid, specific receptors, excretion pathways — each with uptake and clearance rates [D40-B64, B65, Level A framework]. The **MIRD formalism** (Part 6 §6.x, B64–B65) relates the time-integrated activity Ã (cumulated activity, the time integral of activity in a source region) to absorbed dose in a target region via S-values (dose per unit cumulated activity): D(r_T) = Σ_S Ã(r_S)·S(r_T←r_S) [D40-B64, B65, Level A]. The **time-integrated activity coefficient** ã = Ã/A₀ normalizes by administered activity, enabling patient-specific dosimetry and therapy planning (Lu-177 therapy, radioembolization) [Level B]. Kinetic modeling fits compartment parameters to dynamic imaging data — e.g., Patlak graphical analysis for FDG net uptake rate — and the accuracy of the time-activity curve directly bounds dosimetric accuracy [Level B]. The boundary: emission images are low-count (PET ~10⁶–10⁷ true coincidences per bed position), so kinetic parameters carry statistical uncertainty that propagates into dose estimates [Level B].

**Worked Example 7.5 — PET attenuation along a path.** *Given:* a tumor at 15 cm depth in tissue approximated as water; 511 keV photon mass attenuation coefficient μ/ρ ≈ 0.0966 cm²/g and ρ ≈ 1.0 g/cm³ → μ ≈ 0.0966 cm⁻¹ [Level B, NIST XCOM B111]. *Find:* probability that *both* annihilation photons reach detectors without interaction (ignoring scatter). *Solution:* single-photon survival P₁ = exp(−μ·15) = exp(−1.449) = 0.235. For two photons traversing similar paths, coincidence survival ≈ P₁² = 0.055 — only **~5.5%** of annihilations in the tumor are detected in true coincidence. *Interpretation:* this is why PET requires attenuation correction — the measured counts underestimate deep activity by ~18× relative to surface — and why dose/sensitivity tradeoffs dominate tracer design. *Unit check:* μ [cm⁻¹] × depth [cm] dimensionless; P₁² dimensionless probability. *Level B for μ; Level A for exponential law.*

## 7.15 Emerging modalities

### 7.15.1 Optical coherence tomography (OCT)

**OCT** is optical interferometry applied to tissue: a broadband near-infrared source (~800–1,300 nm) is split into reference and sample arms; backscattered light from tissue microstructure interferes with the reference only when path lengths match within the coherence length (~1–10 µm), giving **axial resolution of ~5–15 µm** — the highest of any clinical modality — but penetration limited to ~1–2 mm by photon scattering in tissue [Level A physics; Level B parameters]. OCT dominates ophthalmology (retinal layers at cellular resolution) and intravascular imaging (coronary plaque characterization during catheterization); it is the physical complement to ultrasound — higher resolution, shallower penetration [Level B].

### 7.15.2 Photoacoustic imaging

**Photoacoustic imaging** combines optical absorption with acoustic detection: a pulsed laser deposits energy in tissue chromophores (hemoglobin, melanin, contrast agents); thermoelastic expansion launches an acoustic wave detected by an ultrasound transducer. Initial pressure p₀ = Γ·μ_a·F, where Γ is the Grüneisen parameter, μ_a the optical absorption coefficient, and F the optical fluence — so the signal is proportional to *optical absorption* but detected with *acoustic resolution* (~100 µm) and penetration (~5 cm) [Level A physics; Level B implementation]. Photoacoustic imaging uniquely visualizes hemoglobin oxygenation, melanin, and exogenous agents at depth — bridging the optical/acoustic divide [Level B; research frontier for clinical translation].

### 7.15.3 Optical imaging (fluorescence, bioluminescence)

**Fluorescence imaging** excites tissue fluorophores (endogenous or administered — ICG, fluorescein) and detects emitted light; **bioluminescence** detects light produced by enzymatic reactions (luciferase-tagged cells) with no excitation — zero background autofluorescence but extremely low signal [Level A physics; Level B clinical status]. Both are limited to near-surface or intraoperative use because tissue scatters and absorbs photons diffusely — the **diffusion approximation** regime where spatial resolution degrades to ~5–10 mm at 1–2 cm depth and signal falls exponentially [Level B]. Applications: image-guided surgery (fluorescein-guided glioma resection), intraoperative lymph-node mapping, research bioluminescence tomography [Level B].

### 7.15.4 MR-guided radiotherapy (MR-Linac)

**MR-Linac** integrates a diagnostic-quality MRI scanner with a linear accelerator — the Elekta Unity (1.5 T) and ViewRay MRIdian (0.34 T) — enabling *real-time* soft-tissue imaging during beam delivery [D40-B49, B75, Level B]. The physics advantages over conventional IGRT (§7.8): MRI shows soft tissue (prostate, pancreas, liver) without ionizing imaging dose, enables respiratory gating on actual anatomy rather than surrogates, and supports **adaptive replanning** — recalculating the treatment plan on the day's anatomy before each fraction [Level B]. The physics challenges: the magnetic field perturbs electron trajectories in the linac (Lorentz force bends the beam — mitigated by magnetic shielding and Monte Carlo beam modeling, Level B); the RF/magnetic environment constrains the linac design (the Unity's 7 MV beam is deliberately lower energy than standard 6 MV because of the field interaction — Level B); and real-time imaging latency (~0.5–4 s per frame) is the boundary on true real-time adaptation [Level B]. MR-guided RT is the clearest convergence of Part 7B's MRI physics with Part 7A's therapy physics — the imaging chain directly feeds the treatment chain [Level B].

### 7.15.5 FLASH radiotherapy (ultra-high dose rate)

**FLASH radiotherapy** delivers radiation at dose rates exceeding ~40 Gy/s — orders of magnitude above conventional ~0.03–0.10 Gy/s — and the dominant finding is the **FLASH effect**: preferential sparing of normal tissue relative to tumor at equal total dose [D40-B116–B121, Level A observation]. The mechanism is unresolved — candidate hypotheses include transient oxygen depletion in normal tissue (the oxygen effect of §7.7.3 exploited differently at extreme dose rates), reduced reactive-oxygen-species production per unit dose, and immune-mediated effects — currently Level D [B116–B121; Part 6 §6.6.5]. First-in-human evidence: electron FLASH at CHUV Lausanne (2018, 5.6 MeV, B120) and proton FLASH FAST-01 trial (Cincinnati Children's/UC Health, 2023, B121). The physics boundary: achieving FLASH dose rates requires either synchrotron-class sources, modified linacs with high-dose-per-pulse delivery, or pulsed delivery with microsecond-scale pulses — the delivery-physics problem of Part 7A meeting the radiobiological mystery of §7.7. FLASH is the single most consequential open problem spanning Parts 6, 7, and 11 of this treatise [Level D mechanism; Level A clinical observation].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          7B (physical phenomena & mechanisms — imaging — COMPLETE)
CURRENT CHAPTER:       Ch. 7B (Part 7 now COMPLETE — 7A + 7B both finished)
COMPLETED SECTIONS:    Parts 1–6 complete (Inst-01 through Inst-06);
                       Part 7A §§7.1–7.9 (Inst-07) + Part 7B §§7.10–7.15
                       all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 8–14
ACTUAL WORD COUNT:     7,482 (this installment, wc -w; cumulative ~64,438)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B13–B23, B28–B31,
                       B49, B60, B64–B66, B69–B72, B75, B81–B89, B98–B99,
                       B105, B108, B111, B116–B121]
EQUATIONS DOCUMENTED:  Projection attenuation I = I₀exp(−∫μdl); HU =
                       1000(μ−μ_water)/μ_water; geometric magnification
                       M = SID/(SID−SOD); mammographic spectrum selection;
                       FBP ramp filter |ω|; DECT two-measurement basis-
                       material decomposition; PCD multi-bin counting;
                       Larmor ω₀ = γB₀ (42.577 MHz/T); T1/T2/T2* relaxation;
                       signal eq. M_xy ∝ sinα(1−e^(−TR/T1))e^(−TE/T2);
                       k-space Fourier encoding; SENSE/GRAPPA unfolding;
                       DWI S(b) = S₀exp(−b·ADC); BOLD ΔR2*; SAR ∝ B₀²;
                       Doppler Δf = 2f₀v cosθ/c; Nyquist v_N =
                       c·PRF/(4f₀cosθ); shear modulus c_s = √(μ/ρ),
                       E ≈ 3μ; MI/TI indices; acoustic reflection
                       R = ((Z₂−Z₁)/(Z₂+Z₁))²; photoacoustic p₀ = Γμ_aF;
                       annihilation 511 keV + acolinearity ~0.25°;
                       coincidence LOR; CTAC correction; scatter/randoms;
                       TOF Δx = cΔt/2; SPECT collimator geometry;
                       MIRD D(r_T) = Σ Ã(r_S)S(r_T←r_S);
                       time-integrated activity coefficient ã
FIGURES DESCRIBED:     Figure 7.3 — six imaging signal chains (radiography/
                       fluoroscopy, CT, MRI, ultrasound, PET, emerging)
                       unified by attenuation-and-detection physics
WORKED EXAMPLES:       Example 7.4 — fat–muscle acoustic reflection
                       (R = (0.32/3.08)² = 1.1%; unit check Z in MRayl,
                       R dimensionless; Level B Z values); Example 7.5 —
                       PET coincidence survival at 15 cm depth
                       (P₁ = e^(−0.0966·15) = 0.235, P₁² = 5.5%; unit
                       check μ[cm⁻¹]·d[cm] dimensionless; Level B μ)
IMPORTANT CONCEPTS ESTABLISHED: projection radiography geometry and
                       contrast; fluoroscopy dose/frame-rate tradeoffs;
                       angiographic K-edge imaging; mammography
                       compression/spectrum/microcalcification; film vs
                       CR/DR DQE/NEQ; CT fan/cone geometry, FBP, iterative,
                       DECT, PCD; MRI Larmor/precession/T1-T2-T2*, SE/FSE/
                       GRE/EPI, k-space, parallel imaging, DWI/ASL/BOLD/
                       DCE/DSC, high-field SAR/susceptibility; ultrasound
                       piezoelectric, beamforming, TGC, Doppler CW/PW/
                       color/spectral, elastography, microbubbles MI/TI;
                       PET annihilation/coincidence/acolinearity/attenuation/
                       scatter/randoms/TOF; SPECT collimator/orbit/recon;
                       radiopharmaceutical kinetics MIRD/ã; OCT/photoacoustic/
                       optical fluorescence/MR-Linac/FLASH emerging
CROSS-REFERENCES CREATED: Part 5 §5.7 (Doppler/ultrasound equations),
                       §5.9 (dose limits); Part 6 §6.8 (MRI relaxation/
                       diffusion/perfusion models), §6.9 (ultrasound
                       interaction/cavitation/MI/TI), §6.10 (NEQ/DQE);
                       Part 7A §7.1 (tube spectra → imaging spectra),
                       §7.8 (IGRT → MR-Linac), §7.7 (oxygen effect → FLASH);
                       Part 8 (imaging QA protocols), Part 9 (clinical
                       applications), Part 10 (advanced: OCT, PCD,
                       total-body PET, spectroscopy), Part 11 (open
                       problems: FLASH mechanism, PCD, MR-Linac)
UNRESOLVED RESEARCH QUESTIONS: FLASH mechanism (Level D — oxygen
                       depletion vs ROS vs immune; dose-rate threshold
                       ~40 Gy/s Level C); MR-Linac beam–field interaction
                       modeling accuracy (Level B); PCD count-rate limits
                       and charge-sharing correction (Level B); photoacoustic
                       clinical translation depth/sensitivity limits
                       (Level B); total-body PET quantitation challenges
                       (Level B); parallel imaging g-factor/SNR tradeoffs
                       at high acceleration (Level B); microbubble-
                       mediated drug delivery clinical status (Level D)
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-09.md — Part 8
                       (experimental foundations, measurement,
                       dosimetry & QA, ~10,000 words per TOC): primary
                       standards (air kerma, absorbed dose, calibration
                       chain); ionization chambers (Farmer, plane-parallel,
                       thimble); absolute dosimetry protocols (TG-51,
                       TG-106, TRS-398, IPEM); relative dosimetry
                       (phantom scanning, depth-dose, profiles);
                       Monte Carlo dose verification (EGSnrc/BEAMnrc,
                       MCNP, GEANT4/Topas, PRIMO); detector physics
                       (scintillation, semiconductor, gas, EPID,
                       photon-counting); imaging QA (CTDI/DLP/SSDE,
                       TG-23/66/116/204; MRI TG-100; US AIUM/ACR);
                       radiotherapy QA (TG-40/142 machine, TG-53 planning,
                       TG-119/218 patient-specific); measurement
                       uncertainty Type A/B; radiation safety measurement
                       (survey meters, TLD/OSL, electronic dosimeters);
                       clinical audit/accreditation (IAEA QA Centres,
                       AAPM/IAEA audits)
KNOWN ERRORS REQUIRING REVIEW: mammography dose ~1.5–4 mGy and
                       microcalcification threshold ~0.1 mm flagged
                       Level B — machine/protocol-dependent; fluoroscopy
                       entrance air-kerma rates ~20–100 mGy/min flagged
                       Level B — procedure-dependent; CT iterative dose-
                       reduction 30–60% flagged Level B — vendor/algorithm-
                       specific; PCD spatial resolution ~0.25 mm and dose
                       reduction ~30–50% flagged Level B — early clinical
                       systems only; MRI SAR limits (4 W/kg whole-body,
                       3.2 W/kg head) flagged Level B — IEC/FDA guideline
                       values; T1 water values flagged Level B — field-
                       and vendor-dependent; ultrasound attenuation
                       0.5–1.0 dB/cm/MHz flagged Level B — tissue-range;
                       microbubble size 1–8 µm flagged Level B —
                       agent-dependent; PET spatial resolution ~4–5 mm
                       flagged Level B — scanner-dependent; SPECT
                       resolution ~8–15 mm flagged Level B — collimator/
                       energy-dependent; positron range values flagged
                       Level B — isotope-dependent; TOF timing resolution
                       200–400 ps flagged Level B — detector-dependent;
                       photoacoustic penetration ~5 cm flagged Level B —
                       wavelength/tissue-dependent; MR-Linac energies
                       (Unity 7 MV, MRIdian 0.34 T) flagged Level B —
                       verify current product specifications; FLASH
                       threshold ~40 Gy/s flagged Level C — exact clinical
                       definition still evolving; all emerging-modality
                       parameters flagged Level B pending primary
                       literature verification
```
