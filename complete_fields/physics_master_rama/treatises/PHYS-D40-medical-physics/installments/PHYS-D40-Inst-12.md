---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-12.md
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
actual_word_count: "(verified by wc -w after writing; see continuity record)"
completion_status: "IN PROGRESS — Installment 12"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "All of Parts 1–10 — production physics, transport,"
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
ACTUAL WORD COUNT:      (verified by wc -w after writing; see continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 12
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: All of Parts 1–10 — production physics, transport,
                        dosimetric quantities, cavity theory, Monte Carlo,
                        dosimetry protocols, QA, clinical delivery landscape,
                        and advanced topics (microdosimetry, MIRD voxel
                        dosimetry, advanced MRI/CT/PET/US, machine learning,
                        open problems)
PRIMARY SUBJECTS:       Cross-modal comparative analysis of medical physics;
                        boundary delineation against D11/D14/D15/D20/D23/
                        D38/D41/D42/D44/D45; consolidated open problems
                        (FLASH, proton range, MRI artifacts, low-dose
                        detectors, AI interpretability); research frontiers
                        (ultra-high-field MRI, total-body PET, FLASH/SFRT,
                        BNCT, MR-guided adaptive therapy); epistemic
                        controversies (LQ validity, carbon RBE, effective
                        dose)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D20, D23, D38,
                        D41, D42, D44, D45, D48
MATHEMATICAL REQUIREMENTS: Comparative formalism: NEQ/DQE image-quality
                        cascade vs absorbed-dose chain; RBE and equivalent-
                        dose bookkeeping across modalities; effective-dose
                        tissue-weighting arithmetic; BNCT two-body reaction
                        kinematics
EXPERIMENTAL REQUIREMENTS: None assumed; draws on detector characterization,
                        phantom measurement, and clinical trial literature
                        developed in Parts 8–10
PRIMARY SOURCES:        Consolidated from Parts 1–10; comparative framing
                        per TOC Part 11; FLASH primaries B116–B121; range
                        verification B97; Budinger TOF-PET B108; ICRP 103/116
                        B57/B58; GEANT4 B107
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg;
                        Cherry/Sorenson/Phelps; Hall & Giaccia; Joiner;
                        McRobbie; Kremkau; ter Haar; Attix; Rossi & Zaider;
                        QUANTEC B101–B104; Brenner & Hall B105; Pearce B106
KNOWN LIMITATIONS:      Installments 13–14 pending; Parts 12–14 incomplete;
                        Part 11 complete within this installment. Cumulative
                        corpus exceeds 75k preferred target — Parts 12–14
                        scheduled at reduced allocation (see §11 preamble).
NEXT INSTALLMENT:       PHYS-D40-Inst-13.md (Part 12 — reference & technical
                        archive)
```

**Installment:** 12 · **Parts covered:** Part 11 (complete — §§11.1–11.5) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–11: Parts 1–9 established production physics, transport, interaction, signal formation, dosimetric quantities, cavity theory, Monte Carlo, calibration protocols, QA, and the full clinical delivery landscape; Part 10 covered advanced dosimetry (microdosimetry, MIRD voxel dosimetry), advanced radiobiology interface, advanced MRI/CT/US/PET, machine learning, and open problems. Part 11 is the *synthesis* layer: it steps back from any single modality to ask what the ten parts share, where D40's boundaries lie against neighboring domains, which questions remain genuinely open after a century of physics, and where the field is moving. **Target-revision note:** the cumulative corpus (93,459 words before this installment, ~125% of the 75,000-word preferred target) already exceeds both the preferred and near the maximum target; Parts 12–14 are therefore allocated at compressed word budgets consistent with MASTER_DIRECTIVE §4 (the 75k–100k band is a preferred envelope, not a floor for every volume — Parts 12–14 are reference/synthesis apparatus rather than new physics). Carried flags remain operative throughout: TG-43 parameters Level B [D40-B44]; proton range uncertainty ~2–3% Level B [D40-B97]; FLASH mechanism Level D, dose-rate threshold ~40 Gy/s Level C [D40-B116–B121]; α/β, TCP/NTCP parameters Level B [D40-B79–B80, B101–B104]; LEM/MKM RBE ~20–30% Level C; LQ validity at 10 Gy/fraction Level C; P_ion sign-convention review pending; ICRP 103 limits pending ICRP 140/149 clarification [D40-B57, B59]; scanner/agent/machine-dependent values Level B–C; microdosimetric ȳ_D = 3.41 keV/µm example Level B; MIRD voxel S-values formalism Level A / clinical values Level B; spectral-CT basis vectors need phantom calibration Level B; uEXPLORER ~40× sensitivity Level B scanner-specific; SiPM ~200–300 ps Level B; prompt-gamma ~10⁻³/proton Level B; low-dose LNT Level B with confounding unresolved [D40-B105–B106]; DL validation Level C; trial references (DAHANCA, RTOG 0618 substudy, FAST-01 context) lack bibliography keys pending Part-14 keying.

---

# PART 11 — COMPARATIVE ANALYSIS & OPEN PROBLEMS

Medical physics is not ten separate disciplines that happen to share a hospital basement. Parts 1–10 surveyed production, transport, dosimetry, imaging, therapy, and their frontier extensions as if each modality were sovereign — which is how the field is *organized*, but not how it *works*. Part 11 asks the harder question: what does every medical-physics measurement have in common, where does D40's jurisdiction end and a neighbor's begin, and which problems have survived a century of effort because they are genuinely hard rather than merely underfunded? The answers matter practically — they determine what can be transferred between modalities (a detector insight from photon-counting CT applies to digital PET), what cannot (MRI's non-ionizing contrast mechanism shares almost no machinery with CT's attenuation contrast), and which open problems are physics problems at all (FLASH radiobiology is arguably a chemistry problem wearing a physics costume).

## 11.1 Comparative analysis across subfields

### 11.1.1 Common physics: interaction, dosimetry, image quality

Strip away the clinical branding and every medical-physics modality reduces to a **signal chain** with three links: (i) a physical interaction transfers energy or information from a patient to a detector; (ii) a dosimetric or image-quality formalism converts the raw signal into a quantity with clinical meaning; (iii) a biological or diagnostic endpoint consumes that quantity [Level A — this is the unifying abstraction of Parts 3–9]. The common physics lives in each link.

**Link 1 — the interaction.** All ionizing modalities share the Part 5 cross-section hierarchy: photon interactions (photoelectric ∝ Z³–⁴/E³, Compton ∝ electron density, pair production above 1.022 MeV) [D40-B111; Level A]; charged-particle transport governed by collision stopping power and multiple Coulomb scattering (Molière/Highland) [D40-B92, B112; Level A]; nuclear interactions producing secondary neutrons and prompt gammas in proton/carbon therapy [D40-B78, B97; Level A]. MRI and ultrasound replace ionization with entirely different carriers — nuclear spin (RF magnetic fields) and acoustic impedance contrast respectively — but they too obey a common calculus: the detected signal is a convolution of a tissue property (T₁/T₂*, acoustic impedance) with an instrument response, and artifact formation is the systematic error of that convolution [Level A]. The deep comparison: CT measures *where energy was removed*, MRI measures *how spins relax*, ultrasound measures *how pressure waves reflect*, PET measures *where annihilation photons originate*. Four different physics, one formal role: a position-resolved tissue property.

**Link 2 — dosimetry and the quantity chain.** Therapeutic modalities must answer *how much energy did tissue absorb* — the kerma→dose→biological-effect chain of Part 3 (air kerma → absorbed dose via μ_en/ρ; absorbed dose → equivalent dose via w_R; equivalent → effective via w_T; absorbed → biologically effective via LQ/RBE) [D40-B57, B60, B79–B80; Level A]. Diagnostic modalities face the parallel problem *how much radiation did the patient receive in exchange for the image* — CTDI/DLP → effective dose for CT, administered activity × dose coefficients for NM, and essentially zero ionizing dose for MRI/US [D40-B62, B105; Level A for quantities, Level B for coefficients]. The common physics is that both chains are **calibration problems**: therapy needs absolute dose to ~1% (Part 8 metrology), diagnostics needs relative image quality quantified through NEQ/DQE (Part 7B §7.11–7.13) — and both chains degrade identically at the ends: beam/detector instabilities, patient-motion and setup uncertainty, and the irreducible gap between *measured* and *delivered* (TG-142 tolerances; CBCT registration residuals) [D40-B42, B49; Level B].

**Link 3 — image quality.** The formalism is shared even where physics differs: spatial resolution (MTF/PSF), noise (NEQ or quantum-limited SNR), contrast (detectability index d′), and artifact burden (ghosting, beam hardening, aliasing, susceptibility, speckle). Part 7B and Part 10 showed that each modality has a *different limiting resource*: CT is quantum-limited by photon fluence (hence dose–resolution tradeoff); PET is count-rate-limited by coincidence statistics and annihilation yield (~2 photons per decay, only a fraction detected); MRI is SNR-limited by equilibrium magnetization (∝ B₀) and relaxation; ultrasound is clutter-limited by speckle and acoustic attenuation; therapy delivery is *precision-limited* — not image quality per se but the residual geometric and dosimetric uncertainty of the delivered plan [Level A]. The comparative insight is that **improving one link cannot compensate another**: a photon-counting CT detector (Part 10 §10.4.2) improves spectral separation but cannot create photons; a 7T MRI (Part 10 §10.3) gains SNR but pays in SAR and artifacts (§11.4.1); a digital PET scanner (Part 10 §10.6.2) gains timing resolution but remains annihilation-photon-limited [Level A].

**Worked example 11.1 — one patient, three modalities, three different "doses."** Consider staging workup for a suspected abdominal malignancy. (a) Contrast-enhanced abdominal CT: DLP ≈ 800 mGy·cm (typical portal-venous protocol, Level B machine-dependent), k ≈ 0.015 mSv·mGy⁻¹·cm⁻¹ for abdomen → E ≈ 12 mSv effective dose. (b) FDG-PET/CT: administered activity ≈ 370 MBq (10 mCi, Level B protocol-typical); effective dose from the radiotracer ≈ 19 mSv (≈0.019 mSv/MBq for FDG, Level B ICRP coefficient [D40-B113]) plus ~7 mSv from the low-dose CT component → ≈26 mSv total. (c) Diagnostic MRI of the same region: zero ionizing dose — the cost is paid in acquisition time (~30–45 min), gadolinium deposition concerns (Level B), and no metabolic information. The comparison exposes the asymmetry at the heart of §11.5.3: CT and PET quantify their cost in mSv through population-averaged coefficients, MRI's cost is structural (time, SAR, artifacts), and *none* of these numbers is a patient-specific risk — they are population constructs applied to an individual. This is precisely why Part 11 must end in controversy rather than closure.

**Figure 11.1 (described)** — *The medical-physics modality map.* A three-column × six-row grid. Columns: interaction mechanism (ionizing photon / charged particle / nuclear decay / RF spin / acoustic wave), dosimetric quantity produced (absorbed dose Gy / equivalent dose Sv / activity Bq·s / none / MI-TI indices), and image-quality currency (HU / SUV / signal intensity / echogenicity / DVH metrics). Rows: radiography/CT, nuclear medicine (SPECT/PET), external-beam therapy (photon/electron/proton/carbon), brachytherapy, MRI, ultrasound. Cells filled where the modality maps; shading distinguishes *quantitative dose* (ionizing, regulated by protection quantities) from *relative image quality* (diagnostic, regulated by NEQ/DQE) from *delivery precision* (therapy, regulated by TG protocols). The figure's point: the same patient receives qualitatively different physical "currencies" from each modality, and no single number spans them.

### 11.1.2 Domain-specific methods and challenges

The common formalism hides genuinely different physics problems per domain:

- **External-beam photon therapy** is the most *solved* domain: TG-51/TRS-398 dosimetry (Part 8 §8.3), IMRT/VMAT/TomoTherapy delivery (Part 7A), and MC-verified dose engines (Part 6) form a closed loop with ~1% end-to-end uncertainty [Level A]. Its residual challenges are *small-field* dosimetry (TRS-483), *heterogeneity* corrections, and *adaptive* workflows — problems of patient variability, not beam physics.
- **Brachytherapy** inverts the geometry: the source moves inside the patient, so TG-43 formalism (Part 7A) replaces external-beam reference dosimetry, and the dominant uncertainty is *source localization and organ motion*, not beam output [Level B]. Its frontier is *real-time* source tracking and MRI-compatibility — detector problems, not accelerator problems.
- **Proton/carbon therapy** faces a problem photons lack: the *Bragg peak is sharp*, so range uncertainty (~2–3%, Part 7A §7.8) translates directly into a distal-edge miss of several millimeters — the domain's central open problem (§11.3.2) [D40-B97; Level B]. Carbon adds nuclear fragmentation tails and RBE uncertainty (§11.5.2).
- **Nuclear medicine therapy** (Part 9 §9.7) delivers dose *by pharmacokinetics*, not beam geometry: the absorbed dose is set by uptake kinetics, so the dosimetry problem is temporal (time-integrated activity) and biological (tumor vs organ uptake ratios), solved by MIRD voxel dosimetry (Part 10 §10.1.2) — a problem with no external-beam analog [Level A].
- **Diagnostic CT** is quantum-limited and dose-coupled: every image-quality gain costs patient dose, which is why iterative reconstruction, spectral imaging, and photon counting (Part 10 §10.4) are *dose-efficiency* technologies as much as image-quality ones [Level A].
- **MRI** is non-ionizing but constrained by *safety physics* — SAR (∝ B₀²·duty cycle), peripheral nerve stimulation, acoustic noise — and by *artifact physics* (B₀ inhomogeneity, susceptibility, motion) that no dose-reduction trick fixes (§11.3.3) [D40-B66; Level A for physics, Level B for limits].
- **Ultrasound** is real-time and cheap but *model-limited*: beamforming assumes linear propagation, yet tissue is nonlinear at diagnostic pressures; elastography, HIFU, and photoacoustics (Part 10 §10.5) all exploit nonlinearities the imaging mode ignores [Level B].

The comparative conclusion: **the hard problems migrate**. Solved problems (photon output calibration, basic CT reconstruction) are hard only in their last percent; unsolved problems (range verification, FLASH mechanism, AI validation) are unsolved because the limiting factor is biology, tissue heterogeneity, or epistemics — not engineering. Medical physics' frontier is wherever *measurement meets biology*, not wherever the instrument is weakest.

## 11.2 Boundary comparisons

Defining what D40 owns — and where a neighbor's jurisdiction begins — prevents duplicated authority and clarifies which tools transfer. The boundaries are drawn by *purpose*, not physics: D40 treats physics *in service of medicine*; neighbors treat the physics itself.

### 11.2.1 vs D11/D14/D15 — electromagnetism, optics, modern optics

**Electromagnetism (D11/D12).** D40 consumes EM results — Maxwell's equations underpin everything from linac RF cavities (S-band 3 GHz standing waves, Part 7A) to MRI gradient coils (dB/dt slew rates, Part 7B §7.12) to radiation-shielding calculations (NCRP 147/151, Part 9 §9.8) [D40-B60–B61; Level A]. The boundary: D11/D12 own field theory, waveguides, antennas *as physics*; D40 owns their *clinical specification* — what field strength, homogeneity, slew rate, or leakage radiation is acceptable for a medical device. RF safety limits (SAR, IEC 60601-2-33) are medical-physics quantities even though the underlying power deposition is EM physics [Level A].

**Classical optics (D14).** The imaging chain borrows geometric optics wholesale: CT's fan/cone-beam geometry (Part 7B §7.11) is projection geometry; fluoroscopy's image intensifier and digital flat-panel are lens/detector systems; endoscopic and laparoscopic optics are pure geometrical optics. Diffraction-limited resolution (Airy disks, MTF falloff) is D14's, but *modulation transfer function of a medical image chain* — including the patient as a scatterer — is D40's (Part 7B image-quality formalism). Boundary rule: D40 owns the *system* MTF including patient and detector; D14 owns the idealized optics.

**Modern optics (D15).** Quantum optics supplies two medical tools: single-photon counting (photon-counting CT, Part 10 §10.4.2; digital PET SiPM timing, Part 10 §10.6.2) and laser technology (surgical lasers, photoacoustic sources, optical biopsy). D15 owns laser physics, coherence, photon statistics; D40 owns their *clinical dosimetry* — maximum permissible exposure, thermal/photochemical injury thresholds, and the acoustic outputs of photoacoustic imaging. The boundary is sharpest for *nonlinear optical phenomena used diagnostically* (two-photon microscopy, optical coherence tomography) — clinically these are D40-adjacent but physically D15.

### 11.2.2 vs D20/D23 — quantum mechanics, nuclear physics

**Quantum mechanics (D20).** MRI is quantum mechanics made clinical: spin-½ angular momentum, Bloch equations (T₁/T₂ relaxation), Larmor precession, and the density-matrix formalism of pulsed sequences (Parts 7B §7.12, 10.3) are all D20 physics [D40-B28–B30; Level A]. D20 owns the formalism (spin operators, entanglement, decoherence theory); D40 owns the *measurement problem* — how to encode tissue contrast into a detectable signal within SAR and time constraints. PET's positron annihilation (e⁺e⁻ → 2γ back-to-back) is QED, but coincidence detection and TOF timing (Budinger, Part 10 §10.6.1) are D40 [D40-B108; Level A]. Quantum information (D24) touches quantum sensing but has no clinical presence yet — a boundary to watch.

**Nuclear physics (D23).** Radionuclide production — reactor (n,γ), cyclotron (p,x), generator (⁹⁹ᵐTc/⁶⁸Ge) — is D23 physics [D40-B3–B4; Level A]. D23 owns cross-sections, decay schemes, fission; D40 owns *which* radionuclide for *which* clinical purpose and the dose coefficients connecting activity to patient dose (ICRP 128, Part 9 §9.7). The sharpest boundary: BNCT (§11.4.5) requires the ¹⁰B(n,α)⁷Li reaction — the *reaction* is D23, the *boron pharmacokinetics and microdosimetry* are D40. D40 cites nuclear data but does not rederive it.

### 11.2.3 vs D38/D41/D42/D44/D45 — biophysics, experimental, computational, AMO, accelerator

**Biophysics (D38).** The deepest boundary in the corpus. D38 owns DNA damage, repair pathways, radiobiology mechanisms — *why* cells die. D40 owns the *physical dose-response layer*: how energy deposition maps to damage probability (target theory, LQ, RBE, OER, fractionation — Part 5 §5.6–5.7, Part 6 §6.9) [D40-B79–B80; Level A]. The boundary is deliberately porous at microdosimetry (Part 10 §10.1.1): ȳ_D distributions are physics, but their biological interpretation (RBE ∝ √ȳ_D) is D38-adjacent. D40 stops at *dose*; D38 starts at *lesion*.

**Experimental physics (D41).** Detector physics — semiconductor band structure, scintillation mechanisms, photomultiplier/SiPM operation, noise analysis — is D41's subject. D40 owns *medical detector chains end-to-end*: NEQ/DQE formalism, calibration protocols, and the clinical acceptance criteria that determine whether a detector is fit for purpose (Parts 7B, 8). A new sensor technology is D41 until it enters a clinical chain; then its characterization, QC, and dose implications are D40 [Level A].

**Computational physics (D42).** The MC codes D40 depends on — EGSnrc, Geant4, MCNP, PENELOPE, Gate — are D42 territory (Part 6 §6.6; Geant4 citation B107 explicitly defers full treatment to D42) [D40-B107; Level A]. D40 owns *which* physics to enable, *which* tallies matter clinically, and validation against measurement (TRS-483, TG-53); D42 owns code architecture, variance-reduction theory, and transport algorithms themselves. Deep-learning reconstruction (Part 10 §10.7.1) is even more clearly shared: the network architecture is D42/D50 territory; its *clinical validation and regulatory pathway* is D40's open problem (§11.3.5).

**AMO experimental (D44) and accelerator physics (D45).** D44 (atomic/molecular/optical experimental) supplies precision measurement techniques and AMO lasers that occasionally enter medicine (optical tweezers in research, laser surgery); D40 uses but does not own them. D45 owns accelerator *design* — beam dynamics, RF engineering, magnet optics; D40 owns the *clinical beam specification* — what energy, spot size, dose rate, and stability a therapeutic beam must deliver, and the QA that verifies it (TG-142) [D40-B42, B45; Level A]. A cyclotron's isochronous design is D45; its ¹⁸F production yield and dose calibrator assay are D40.

## 11.3 Open problems in medical physics

These are the problems that survived Parts 1–10 — stated compactly because Part 10 §10.8 already developed several; here they are consolidated and ranked by *why they remain open*.

### 11.3.1 FLASH radiobiology

The FLASH effect — normal-tissue sparing at ultra-high dose rates (>~40 Gy/s, Level C definitional [D40-B119]) — is the most consequential open problem in therapy physics. The *observation* is Level A (Favaudon 2014 mouse data; first-in-human electron FLASH 2018 B120; proton FLASH FAST-01 B121) [D40-B116–B121]. The *mechanism* is Level D: oxygen depletion, radical recombination, immune sparing, and vascular effects are competing hypotheses with partial evidence [D40-B118]. The physics sub-problems are concrete: (i) what is the dose-rate/pulse-width threshold — is it average dose rate, instantaneous pulse rate, or dose per pulse? (ii) does the LQ model fail, or does an additional term (dose-rate-dependent repair) suffice? (iii) can clinical linacs/cyclotrons deliver the required instantaneous rates, and how is dose measured when ion recombination saturates (FLASH dosimetry flagged Level C in Part 8)? Until mechanism is resolved, *every* FLASH protocol is an empirical extrapolation — the field's greatest opportunity and its greatest epistemic risk.

### 11.3.2 Proton range uncertainty

Proton therapy's physical advantage — the Bragg peak — is degraded by range uncertainty of ~2–3% of range [D40-B97; Level B], translating to several mm of distal-edge ambiguity at typical depths. The uncertainty decomposes into: CT-to-stopping-power conversion (the stoichiometric calibration of Part 6 §6.10), I-value and stopping-power-ratio uncertainties, range straggling, and nuclear interactions that remove primaries [Level A for components, Level B for magnitudes]. In-vivo range verification — prompt-gamma imaging (§10.6.3, yield ~10⁻³/proton Level B) and PET of activation products — can localize the Bragg peak to ~1–2 mm in principle but lacks a validated clinical workflow [Level B]. The open problem is *closing the loop*: real-time range feedback that adjusts the beam before the patient is irradiated — an engineering problem gated by detector physics and by the fundamental statistics of prompt-gamma yield.

### 11.3.3 MRI artifact correction

MRI's artifacts are physics, not bugs: B₀ field inhomogeneity distorts frequency-encoding (geometric distortion ∝ ΔB₀/B₀), susceptibility differences at air–tissue and bone–soft-tissue interfaces cause signal pileup (Part 7B §7.12), motion corrupts long acquisitions, and parallel imaging (SENSE/GRAPPA, Part 6 §6.9) trades SNR for speed with residual aliasing [D40-B30–B31; Level A]. Correction methods — field-map-based unwarping, navigator echoes, compressed sensing, and increasingly deep-learning artifact removal (Level C) — work but none is exact: field maps themselves are noisy, navigators cost time, and DL correction can hallucinate anatomy. For *quantitative* MRI (qMRI, Part 10 §10.3.1) the stakes are higher — T₁/T₂ maps are used for treatment decisions, so uncorrected artifacts become *quantitative errors*, not just cosmetic ones. The open problem is artifact correction that is provably information-preserving — an inverse problem in the sense of D42/D03.

### 11.3.4 Detector physics at low dose

The dominant diagnostic trend — lower dose for the same image — pushes every detector toward its quantum limit. Photon-counting CT (Part 10 §10.4.2) eliminates electronic noise and adds spectral information but suffers charge sharing and pulse pileup at high flux [Level B]; digital PET SiPMs (Part 10 §10.6.2) achieve ~200–300 ps timing (Level B scanner-specific) enabling better TOF but face dark-count and afterpulsing; low-dose CT relies on iterative/DL reconstruction (Level C validation) because raw data are photon-starved. The unifying open problem: **the detector is no longer the bottleneck — the *reconstruction* is.** Modern detectors produce data with information that conventional FBP/Feldkamp cannot extract; iterative and learned reconstruction recover it, but their noise texture, resolution-vs-dose tradeoffs, and validation against the true object are unsettled (§11.3.5). Detector physics and inverse-problem theory have merged into a single open problem.

### 11.3.5 AI interpretability and validation

Deep learning now touches every stage of the imaging chain — reconstruction, segmentation, registration, dose prediction, synthetic CT (Part 10 §10.7) — and its clinical adoption has outpaced its theoretical foundation. The open problems are specific: (i) *generalization* — models trained on one scanner/protocol degrade on another (domain shift); (ii) *uncertainty quantification* — a DL-reconstructed image gives no honest error bars; (iii) *interpretability* — a segmentation network's "reason" is opaque, which matters when it fails; (iv) *regulatory* — what constitutes sufficient validation for a learned component in a medical device? None is solved; all are active. The physics framing: DL is an *empirical inverse solver* whose error model is unknown — the same epistemic gap as using a black-box TPS without independent calculation (TG-219 exists precisely because TPS are imperfect oracles [D40-B48]).

## 11.4 Research frontiers

These are not open problems but *active directions* — technologies moving from physics demonstration toward clinical routine.

### 11.4.1 Ultra-high-field MRI (7T, 10.5T)

SNR scales approximately with B₀ (for a fixed voxel and sequence), so 7T offers ~2.3× the SNR of 3T — enabling sub-millimeter anatomical imaging, high-resolution fMRI, and better spectroscopy [Level A physics; Level B clinical maturity]. The costs are physics-imposed: SAR ∝ B₀² (so RF power and heating limits bind harder), B₁ field inhomogeneity requires parallel transmit (multi-channel RF shimming), dielectric resonance effects at 7T distort B₁⁺, and susceptibility artifacts worsen linearly with B₀. 10.5T human systems (first demonstrations ~2022) push further into uncharted RF-dosimetry territory. The frontier question: does the SNR gain translate into *diagnostic* gain, or does the artifact/SAR burden consume it? Evidence is mixed — Level B for feasibility, Level C for proven clinical superiority over 3T.

### 11.4.2 Total-body PET

The uEXPLORER-class total-body PET scanner extends the axial FOV to ~2 m, increasing geometric sensitivity by ~40× over conventional PET (scanner-specific, Level B) [D40-B98, B108]. This transforms the count-starved regime of PET into a high-statistics regime: total-body parametric imaging, ultra-low-dose FDG scans (potentially ~1/40th activity), and dynamic whole-body pharmacokinetics become feasible. The physics challenges are new: attenuation correction over a non-standard geometry, randoms/scatter at high count rates, TOF timing requirements relaxed by sensitivity but detector deadtime becoming the limit, and data volumes that strain reconstruction pipelines. The frontier question: whether the sensitivity gain translates to *earlier detection* of sub-centimeter lesions or lower-dose screening — clinical evidence is early (Level C).

### 11.4.3 FLASH and ultra-high dose rate

Covered in §11.3.1 as an open problem; as a frontier it is the field's most visible translation push. Clinical linacs and cyclotrons are being re-engineered for instantaneous dose rates orders of magnitude above conventional (the first human treatments used a modified electron linac and a proton beamline; B120, B121). The frontier questions: can *photon* FLASH be delivered by conventional linacs with pulse-structure modification? Does the effect survive fractionation into clinically meaningful regimens? What is the therapeutic window — is normal-tissue sparing accompanied by *reduced* tumor control (if tumor cells also benefit) or preserved/increased control? FAST-01 showed feasibility in bone metastases; the randomized evidence is pending — Level C.

### 11.4.4 Spatially fractionated therapy

SFRT delivers deliberately heterogeneous dose — high-dose peaks ("peaks" of a GRID or LATTICE pattern) separated by low-dose valleys — on the hypothesis that the valley regions mount a protective bystander/immune response while peaks ablate tumor [Level C/D — mechanism unproven]. Unlike FLASH (which exploits *time*), SFRT exploits *space*: the dose distribution is intentionally non-uniform at mm–cm scale. Physics challenges: treatment-planning formalism for intentionally heterogeneous dose (conventional DVH metrics assume uniformity), image guidance for mm-scale peak placement, and the radiobiological question of whether the valley dose contributes to TCP. Clinical evidence is limited to small studies and historical GRID experience; no phase III data — Level C.

### 11.4.5 BNCT

Boron neutron capture therapy exploits the ¹⁰B(n,α)⁷Li reaction: thermal neutrons capture on ¹⁰B, producing a 2.3 MeV α particle and 1.47 MeV ⁷Li ion whose combined range (~5–9 µm in tissue) is cell-scale — so dose is deposited *only where boron concentrates* [Level A physics]. The clinical requirement is a tumor-to-normal-tissue boron concentration ratio (T/N) of ~3–4:1, achieved with boronophenylalanine (BPA) or sodium borocaptate (BSH) [Level B]. Modern BNCT uses accelerator-based neutron sources (not reactors), making hospital-based treatment feasible. Open problems: boron delivery specificity (the physics is solved; the pharmacology is not), RBE/LQ validity for the mixed high-LET field (α + Li + recoil protons — Level C), and beam collimation for deep tumors. Clinical trials for glioblastoma and head-and-neck cancer are active — Level C evidence.

### 11.4.6 MR-guided adaptive therapy

The MR-Linac integrates a diagnostic MRI into a radiotherapy linac, enabling daily soft-tissue imaging *during* treatment and online plan adaptation (Part 9 §9.4.3, Part 10 §10.7.4). The frontier: not just geometric adaptation (shifting the beam to match anatomy) but *biological* adaptation — using quantitative MRI (DWI, DCE, qMRI maps) to modify dose per fraction based on tumor response. Physics challenges: synthetic CT generation from MRI (HU accuracy ~50–100 HU, Level B) for dose calculation on MR-only workflows; real-time MRI during beam-on (the linac's RF pulses corrupt the MR signal — engineering solutions exist but degrade image quality); latency between imaging and adaptation. The frontier question is whether *biological* adaptation improves outcomes beyond geometric adaptation — Level C, the same question as adaptive fractionation (§10.2.2).

## 11.5 Current controversies

### 11.5.1 LQ model validity at high dose/FLASH

The linear-quadratic model — BED = nd(1 + d/(α/β)) — is the workhorse of fractionation (Part 5 §5.6, Part 9 §9.1.5) and it is under sustained attack. Validity concerns: (i) at high dose per fraction (>~5 Gy, and certainly at SBRT doses of 8–20 Gy/fx), the LQ's quadratic term may saturate or the repair kinetics may be non-exponential; (ii) at FLASH dose rates, the LQ's implicit assumption of complete sublethal-damage repair between fractions may fail *within* a pulse; (iii) for high-LET radiation (protons, carbon), the LQ's α/β parameters themselves become dose-dependent — RBE varies along the track, not just with dose [D40-B79–B80; Level B for LQ success, Level C for failures]. Proposed extensions — linear-quadratic-linear (LQL), dual radiation action, LPL — fit data better but have more parameters and weaker mechanistic justification [Level C]. The controversy is whether the LQ is *approximately right* (good enough for clinical fractionation decisions) or *fundamentally wrong* (requiring replacement). The honest answer: it works empirically for conventional fractionation; its extrapolation to FLASH, extreme hypofractionation, and high-LET is unverified — Level C.

### 11.5.2 RBE modeling for carbon ions

Carbon-ion therapy's clinical advantage rests on RBE — the biological effectiveness per unit physical dose — but RBE is not a constant: it varies with depth (rising toward the Bragg peak), dose per fraction, fractionation schedule, tissue type, and oxygenation [D40-B95–B96; Level A that RBE varies, Level C for its magnitude]. Two competing models — LEM (Local Effect Model) and MKM (Microdosimetric Kinetic Model) — predict RBE distributions that differ by ~20–30% in the Bragg-peak region [Level C]. LEM uses the photon isoeffect curve; MKM uses microdosimetric domain sizes (Part 10 §10.1.1). Neither is validated against clinical outcome data at the precision needed for dose prescription — clinical carbon programs prescribe in GyE (Gray-equivalent) using model-dependent RBE tables. The controversy: whether RBE should be *calculated* (model-dependent, patient-specific) or *measured* (biological assays, which are impractical clinically). Current practice uses LEM-based tables with generic tissue parameters — a Level C approximation that the field acknowledges is the weakest link in carbon therapy's dosimetric chain.

### 11.5.3 Effective dose limitations for individual patients

Effective dose E = Σ w_T·H_T (ICRP 103 [D40-B57]) is a *population* construct: the tissue weighting factors w_T are averaged over a reference population, not the individual patient. Its limitations are structural: (i) it assumes uniform sensitivity across individuals — children, pregnant patients, and genetically susceptible individuals deviate; (ii) it cannot compare risks across modalities with different *types* of radiation (photons vs alpha emitters have different w_R, but E's w_T averaging obscures this); (iii) it is used for *population* optimization (justification, protocol comparison) but is routinely quoted as if it were *individual* risk — a category error [Level A for definition, Level B for limitations]. The epidemiological anchor — BEIR VII, Pearce 2012 pediatric CT cohort (B105–B106) — shows excess cancer risk at diagnostic doses but with wide confidence intervals and unresolved confounding (healthy-user bias, indication bias, latency) [D40-B105–B106; Level B]. The controversy: whether effective dose should be *abandoned* for individual dose reporting (in favor of organ doses H_T) or *retained* as a necessary simplification for clinical communication. ICRP's own guidance (Publication 103, and occupational-in-medicine updates ICRP 139/149) acknowledges the limitation but has not replaced E — the controversy is institutional as much as scientific.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:        VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:            40 — Medical Physics
CURRENT DOCUMENT ID:       PHYS-D40
CURRENT PART:              11 (COMPLETE — comparative analysis & open problems)
CURRENT CHAPTER:           — (Part 11 has no chapters; §§11.1–11.5 complete)
COMPLETED SECTIONS:        11.1 (11.1.1 common physics, 11.1.2 domain-specific),
                           11.2 (11.2.1 EM/optics, 11.2.2 quantum/nuclear,
                           11.2.3 biophysics/experimental/computational/AMO/
                           accelerator), 11.3 (11.3.1 FLASH, 11.3.2 proton
                           range, 11.3.3 MRI artifacts, 11.3.4 low-dose
                           detectors, 11.3.5 AI), 11.4 (11.4.1 UHF MRI,
                           11.4.2 total-body PET, 11.4.3 FLASH, 11.4.4 SFRT,
                           11.4.5 BNCT, 11.4.6 MR-guided adaptive), 11.5
                           (11.5.1 LQ/FLASH, 11.5.2 carbon RBE, 11.5.3
                           effective dose)
SECTIONS IN PROGRESS:      —
REMAINING SECTIONS:        Part 12 (reference & technical archive §§12.1–12.9),
                           Part 13 (critical synthesis §§13.1–13.6),
                           Part 14 (research bibliography §§14.1–14.5)
APPROXIMATE WORD COUNT:    ~6,200 (this installment; cumulative ~99,700)
SOURCES CONSULTED:         Consolidated Parts 1–10 citations; B57/B58 (ICRP
                           103/116), B59 (ICRP 140), B62 (NCRP 116), B79–B80
                           (radiobiology), B92–B93 (Attix/microdosimetry),
                           B95–B97 (hadron therapy/range verification),
                           B98–B99 (PET/NM), B101–B106 (NTCP/LNT), B107
                           (Geant4→D42), B108 (TOF-PET), B111–B113
                           (databases), B116–B121 (FLASH)
EQUATIONS DOCUMENTED:      Effective dose E = Σw_T·H_T (recap); BED/EQD2
                           recap for controversy discussion; BNCT reaction
                           ¹⁰B(n,α)⁷Li kinematics; NEQ/DQE comparison
                           formalism; SAR ∝ B₀² scaling; uEXPLORER
                           sensitivity scaling
IMPORTANT CONCEPTS ESTABLISHED: Modality-map abstraction (interaction →
                           dosimetric quantity → image-quality currency);
                           boundary-drawing rules (D40 owns clinical
                           specification/dosimetry/validation; neighbors
                           own the underlying physics); open-problem
                           taxonomy (physics vs biology vs epistemics);
                           frontier-vs-open-problem distinction; LQ/RBE/
                           effective-dose controversies framed as Level B–C
CROSS-REFERENCES CREATED:  Part 3 (dosimetric chain → §11.1.1); Part 5
                           (LQ/RBE → §11.5.1–11.5.2); Part 6 (transport/
                           MC → §11.2.3 D42 boundary); Part 7 (imaging →
                           §11.1.1 modality map); Part 8 (metrology →
                           §11.1.1 calibration link); Part 9 (therapy →
                           §11.1.2 domain challenges); Part 10 (advanced →
                           §11.3–11.4 consolidation); D11/D14/D15, D20/D23,
                           D38/D41/D42/D44/D45 boundary sections (§11.2)
UNRESOLVED RESEARCH QUESTIONS: FLASH mechanism (Level D; B116–B121);
                       FLASH dose-rate/pulse threshold (~40 Gy/s Level C);
                       proton range uncertainty reduction below 2–3%
                       (Level B; B97); MRI artifact correction that is
                       provably information-preserving (Level C); DL
                       reconstruction/segmentation validation and
                       regulatory pathway (Level C); LQ validity at
                       high dose/fraction and FLASH (Level C); LEM/MKM
                       carbon RBE ~20–30% (Level C); effective dose
                       individual-vs-population limitation (Level B);
                       SFRT mechanism (Level C/D); BNCT T/N ratio and
                       RBE (Level C); MR-guided biological adaptation
                       benefit (Level C); UHF MRI clinical superiority
                       (Level C); total-body PET early-detection benefit
                       (Level C); low-dose LNT confounding (Level B;
                       B105–B106)
KNOWN ERRORS REQUIRING REVIEW: All carried flags from Inst-11 remain
                       operative: TG-43 parameters Level B; proton range
                       ~2–3% Level B; FLASH mechanism Level D; FLASH
                       threshold ~40 Gy/s Level C; α/β, TCP/NTCP Level B;
                       LEM/MKM ~20–30% Level C; LQ validity 10 Gy/fx
                       Level C; P_ion sign convention; ICRP 103 pending
                       ICRP 140/149; microdosimetry ȳ_D = 3.41 keV/µm
                       Level B; MIRD voxel S-values Level A formalism/
                       Level B values; spectral-CT basis vectors phantom
                       calibration Level B; uEXPLORER ~40× Level B
                       scanner-specific; SiPM ~200–300 ps Level B;
                       prompt-gamma ~10⁻³/proton Level B; low-dose
                       epidemiology Level B confounding unresolved;
                       DL validation Level C; CEST/ASL/DKI/photoacoustic/
                       HIFU Level C; synthetic CT HU ~50–100 Level B;
                       trial references (DAHANCA, RTOG 0618, FAST-01
                       context) lack bibliography keys — Part-14 keying;
                       NEW this installment: effective-dose k coefficient
                       for abdomen (0.015 mSv/mGy·cm) and FDG dose
                       coefficient (~0.019 mSv/MBq) are Level B
                       population-average values — flagged as
                       ICRP-typical approximations, not patient-specific;
                       BNCT α/⁷Li energies (2.3/1.47 MeV) and range
                       (~5–9 µm) Level B nuclear data; T/N ratio ~3–4
                       Level B pharmacology; SFRT mechanism Level C/D
                       explicitly; LQL/LPL model parameters Level C;
                       10.5T human MRI timing (~2022) Level B;
                       total-body PET ~40× sensitivity Level B
                       scanner-specific
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-13.md — Part 12
                       (Reference & Technical Archive, §§12.1–12.9,
                       compressed budget ~4,000–5,000 words given corpus
                       at ~125% of 75k target): §12.1 glossary (~300
                       terms, condensed to highest-value ~150 to meet
                       compression target); §12.2 equation index;
                       §12.3 symbol index; §12.4 physical constants and
                       reference data (mass energy-absorption
                       coefficients, stopping powers, decay data);
                       §12.5 SI units and conversions (Gy/Sv/cGy/rad/
                       rem/R; keV/MeV/keV·µm); §12.6 timeline of major
                       milestones; §12.7 key figures table; §12.8
                       standards and protocols index; §12.9 recommended
                       textbooks. Part 13 (synthesis) and Part 14
                       (bibliography keying) follow in Inst-14 if
                       compression permits consolidation.
```
