---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D15
department: "III — Electromagnetism and Optics"
domain_number: 15
domain_title: Modern and Quantum Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~8,000 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 6 (see continuity record)"
academic_level: "Postgraduate / research monograph; derivations carried where tractable"
prerequisite_knowledge: "Parts 1–7a of this treatise; nonlinear optics framework (Part 6 §6.4); quantum optics framework (Part 6 §6.5–6.8)"
---
# PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS

```
DOCUMENT ID:            PHYS-D15
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          15
DOMAIN TITLE:           Modern and Quantum Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~8,000 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; derivations carried where tractable
PREREQUISITE KNOWLEDGE: Parts 1–7a of this treatise; nonlinear optics framework (Part 6 §6.4); quantum optics framework (Part 6 §6.5–6.8)
PRIMARY SUBJECTS:       Kerr phenomena (SPM, XPM, FWM, modulation instability, solitons), photon statistics phenomena (antibunching, bunching, sub-Poissonian light, single-photon emission), squeezing generation, cavity-QED phenomena (Purcell, vacuum Rabi, strong coupling, photon blockade), ultrafast phenomena (GVD, compression, HHG, attosecond generation/characterization), coherence phenomena (partial coherence, van Cittert–Zernike, speckle, HBT), quantum imaging (two-photon absorption, ghost imaging, quantum lithography); experimental foundations: blackbody/photoelectric/Compton, maser/laser demonstrations, laser characterization, nonlinear optics experiments, quantum optics experiments, squeezing experiments, cavity-QED experiments, ultrafast experiments, frequency-comb experiments, single-photon/quantum-imaging experiments, measurement uncertainty, reproducibility
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D11, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D40, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Nonlinear Schrödinger equation, modulation-instability gain, second-order correlation functions, squeezing transformations, Jaynes–Cummings dynamics, three-step HHG model, coherence functions, ghost-imaging correlation integrals, shot-noise statistics, Fisher information
EXPERIMENTAL REQUIREMENTS: None assumed; experimental setups and systematic errors are the subject of Part 8
PRIMARY SOURCES:        Hanbury Brown–Twiss 1956 [D15-B20]; Kimble antibunching 1977 [D15-B21]; Grangier 1986 [D15-B22]; Caves 1981 [D15-B23]; Slusher 1985 [D15-B24]; Wu–Kimble 1986 [D15-B25]; Strickland–Mourou 1985 [D15-B26]; Kaertner 1997 [D15-B29]; Jaynes–Cummings 1963 [D15-B30]; Goy Purcell 1983 [D15-B31]; Brune 1996 [D15-B32]; Kwiat 1995 [D15-B40]; Pittman ghost imaging 1995 [D15-B41]; Boto quantum lithography 2000 [D15-B42]; Paul attosecond 2001 [D15-B43]; Hentschel 2001 [D15-B44]; Krausz–Ivanov 2009 [D15-B45]; Michler quantum dot 2000 [D15-B38]
SECONDARY SOURCES:      Siegman [D15-B53]; Milonni & Eberly [D15-B54]; Milonni [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Mandel & Wolf [D15-B61]; Haken [D15-B62]; Boyd [D15-B63]; Agrawal [D15-B64]; Diels & Rudolph [D15-B65]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Haroche & Raimond [D15-B69]; Haus [D15-B71]; Shapiro & Boyd [D15-B72]; Trebino [D15-B73]; Petermann [D15-B75]; Brabec & Krausz [D15-B76]; Delone & Krainov [D15-B77]; Akturk et al. [D15-B78]; Charron [D15-B79]; Degen et al. [D15-B80]; Keiser [D15-B81]
KNOWN LIMITATIONS:      Installments 7–11 pending; Part 7 complete with this installment (Part B §§7.7–7.13), Part 8 delivered (§§8.1–8.12); soliton/NLS theory summarized — full treatment deferred to PHYS-D49; circuit-QED and optomechanics summarized — platform details in PHYS-D24/PHYS-D25
NEXT INSTALLMENT:       PHYS-D15-Inst-07.md (Part 9 Applications §§9.1–9.8)
```

**Installment:** 06 · **Parts covered:** Part 7 Part B (Physical Phenomena §§7.7–7.13, completing Part 7) and Part 8 (Experimental Foundations & Measurement §§8.1–8.12) · **Evidence classification:** Level A for established mathematical physics and experimentally verified results; Level B for domain-specific numerical conventions; Level C where approximations or regime boundaries are stated.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (Part B: §§7.7–7.13)

*Part 7 Part A covered the laser chain through frequency conversion. Part B covers the Kerr/nonlinear phenomena, photon statistics, squeezing, cavity QED, ultrafast phenomena, coherence phenomena, and quantum imaging — the phenomena that distinguish modern quantum optics from classical laser physics.*

## 7.7 Kerr phenomena: SPM, XPM, FWM, modulation instability, and solitons

The χ⁽³⁾ nonlinearities of §5.9 produce a hierarchy of intensity-dependent phenomena in third-order media (Level A; Boyd [D15-B63], Agrawal [D15-B64]):

- **Self-phase modulation (SPM):** a pulse's own intensity profile imprints a time-varying phase φ(t) = −k₀n₂I(t)z, generating new frequencies Δω = −dφ/dt and broadening the spectrum while conserving photon number — the spectral-broadening mechanism of supercontinuum generation. The maximum frequency shift scales as Δω_max ~ k₀n₂I₀/T₀ where T₀ is the pulse duration — shorter pulses and higher intensities give broader spectra (Level A; Agrawal [D15-B64]).
- **Cross-phase modulation (XPM):** one beam phase-modulates another with twice the XPM coefficient of SPM — used for all-optical switching and in multi-wavelength fiber systems.
- **Four-wave mixing (FWM):** the χ⁽³⁾ coupling of four waves ω₁ + ω₂ → ω₃ + ω₄ — degenerate FWM (ω₁ = ω₂ = ω_pump, ω₃ = ω₄ = ω_signal) is the mechanism of parametric amplification in fibers and of squeezed-light generation (§7.9); nondegenerate FWM generates new frequencies.
- **Modulation instability (MI):** the breakup of a continuous wave into a pulse train when anomalous dispersion and SPM balance — the fiber-optic analog of laser mode-locking, described by the nonlinear Schrödinger equation (NLS):

	i∂A/∂z = (β₂/2)∂²A/∂t² − γ|A|²A,

with β₂ the GVD parameter and γ the nonlinear coefficient. MI gain peaks at frequency Ω_M ≈ √(2γP₀/|β₂|) for anomalous dispersion — the physical origin of soliton formation and supercontinuum (Level A; Agrawal [D15-B64]). **Worked example:** for a fiber with γ = 2 W⁻¹m⁻¹, P₀ = 1 kW, β₂ = −20 fs²/m (anomalous at 1.55 µm): Ω_M = √(2×2×1000/20×10⁻³⁰) = √(4×10³²) ≈ 2×10¹⁶ s⁻¹ → frequency shift Δν = Ω_M/2π ≈ 3.2 THz — consistent with observed MI sidebands in kW-pulse fiber experiments (Level C; parameters schematic). Unit check: γ [W⁻¹m⁻¹]×P₀ [W] = m⁻¹; β₂ [s²/m]; ratio = s⁻² → √ = s⁻¹ ✓.

- **Soliton formation:** in the anomalous-dispersion regime, SPM and GVD balance to produce stable pulse propagation — the fundamental soliton of the NLS equation with area theorem ∫γ|A|dz = π (n = 1). Solitons are the basis of soliton mode-locking (§7.4) and soliton-based supercontinuum; higher-order solitons and soliton fission produce the broad spectra of fiber supercontinuum sources (Level A; Agrawal [D15-B64]; deep NLS theory deferred to PHYS-D49).

## 7.8 Photon statistics phenomena: antibunching, bunching, sub-Poissonian light, and single-photon emission

The phenomena of §5.11 acquire physical content in specific sources (Level A; Glauber [D15-B19], Mandel & Wolf [D15-B61], Loudon [D15-B57]):

- **Photon bunching** — thermal light and any chaotic source have g⁽²⁾(0) = 2; Hanbury Brown–Twiss [D15-B20] first measured this for starlight, using intensity correlation (not amplitude) interferometry to overcome atmospheric phase noise — the experiment that founded intensity interferometry.
- **Photon antibunching** — g⁽²⁾(0) < 1, the signature of single-photon emission: Kimble, Dagenais & Mandel [D15-B21] observed g⁽²⁾(0) ≈ 0.5 from a single atom in an optical cavity (resonance fluorescence), later improved toward zero; Grangier, Aspect & Roger [D15-B22] demonstrated antibunching at a beam splitter — a single photon cannot split, so coincident detection at both ports is forbidden.
- **Sub-Poissonian light** — Q < 0, intensity fluctuations below the shot-noise limit — produced by squeezed states (§7.9) and by deterministic single-photon sources; the photon-number analog of quadrature squeezing.
- **Single-photon emission** — two canonical mechanisms: (i) **parametric down-conversion (PDC)** — a χ⁽²⁾ crystal pumped at ω_p spontaneously emits signal–idler photon pairs at ω_s + ω_i = ω_p; detecting one photon heralds the other (Kwiat et al. [D15-B40] demonstrated high-rate polarization-entangled pairs); (ii) **single quantum emitters** — quantum dots (Michler et al. [D15-B38] demonstrated a quantum-dot single-photon turnstile), color centers, and single atoms, which emit one photon per excitation cycle with g⁽²⁾(0) ≈ 0 by construction (Level A; Senellart et al. [D15-B39] review).

The physical distinction: lasers produce *coherent* light (g⁽²⁾(0) = 1) — many photons but classical statistics; single-photon sources produce *quantum* light (g⁽²⁾(0) ≈ 0) — one photon at a time; thermal sources produce *chaotic* light (g⁽²⁾(0) = 2) — photons arrive in bunches. These three statistics exhaust the possibilities for stationary light sources (Level A; Glauber [D15-B19]).

## 7.9 Squeezing: quadrature, amplitude, and generation via χ⁽²⁾/χ⁽³⁾

Squeezing reduces quantum noise in one quadrature below the vacuum level at the expense of the conjugate quadrature — the practical form of the Heisenberg-limit physics of §5.13 (Level A; Caves [D15-B23], Loudon [D15-B57]). The formalism: quadrature operators X₁ = (â + â†)/2, X₂ = (â − â†)/(2i) obey [X₁, X₂] = i/2 (or i/√2 by convention — the uncertainty product is convention-dependent); the vacuum has Var(X₁) = Var(X₂) = 1/4 (or 1/2); a squeezed state has Var(X₁) = e^{−2r}/4, Var(X₂) = e^{+2r}/4 for squeezing parameter r — one quadrature squeezed by factor e^{2r} below vacuum, the other antisqueezed by the same factor, preserving the uncertainty product (Level A; Gerry & Knight [D15-B59], Scully & Zubairy [D15-B58]).

Generation mechanisms: (i) **χ⁽²⁾ parametric down-conversion** — the optical parametric amplifier (OPA) operating below threshold produces two-mode squeezed vacuum: signal and idler modes with correlated photon numbers and squeezed difference quadrature (Wu, Kimble, Hall & Wu [D15-B25]); (ii) **χ⁽³⁾ four-wave mixing** — degenerate FWM in an atomic cavity or fiber produces single-mode squeezing (Slusher et al. [D15-B24]); (iii) **cavity-enhanced** versions of both, where the cavity selects the mode and enhances the nonlinearity (Level A; Boyd [D15-B63], Shapiro & Boyd [D15-B72]). The measurable squeezing level in dB is S = −10log₁₀(Var(X_out)/Var(X_vac)) — modern sources achieve >10 dB, deployed in LIGO for quantum noise reduction (Level A; applications in Part 9 §9.6). The metrological content: squeezing the vacuum port of an interferometer reduces the noise in the phase measurement below shot noise — the practical route to sub-SQL sensitivity (Level A; Caves [D15-B23], Pezzè & Smerzi [D15-B48]). **Worked example:** 6 dB of squeezing reduces Var(X₁) by factor 10^(6/10) ≈ 4 → e^{−2r} = 1/4 → r = ln(4)/2 ≈ 0.69; the conjugate quadrature is antisqueezed by the same factor — the uncertainty product is preserved (Level B; convention-dependent prefactors noted in §5.13).

## 7.10 Cavity QED phenomena: Purcell, vacuum Rabi, strong coupling, and photon blockade

The phenomena of Part 5 §5.12 acquire physical content in specific cavity-QED experiments (Level A; Haroche & Raimond [D15-B69], Purcell [D15-B07]):

- **Purcell enhancement/suppression** — spontaneous emission into the cavity mode is enhanced by F_P (up to ~10³–10⁴ in microcavities, §5.12 worked example) while emission into other modes is suppressed — the atom becomes a single-mode photon source. Verified by Goy, Raimond, Gross & Haroche [D15-B31] in 1983 (Rydberg atoms in a superconducting cavity).
- **Vacuum Rabi splitting** — in the strong-coupling regime (g > κ, γ_⊥), the atom–field system undergoes coherent vacuum Rabi oscillations at Ω_vac = 2g — the quantum signature that the vacuum field itself drives dynamics. Observed as normal-mode splitting in transmission spectra.
- **Strong coupling** — when g exceeds both decay rates, the atom and photon exchange excitation coherently before decaying; the system enters the dressed-state regime of §5.12. Achieved in optical cavities (single atoms), circuit QED (superconducting qubits — pointer to PHYS-D24), and semiconductor microcavities (exciton–polaritons — pointer to PHYS-D27).
- **Photon blockade** — the anharmonic Jaynes–Cummings spectrum (√(n+1) spacing) means that absorbing one photon shifts the system out of resonance for a second — a single-photon switch/blockade, the basis of photon-photon interactions in cavity QED (Level A; Haroche & Raimond [D15-B69]).
- **Cat-state decoherence** — Brune et al. [D15-B32] demonstrated the progressive decoherence of a "meter" in a quantum measurement: Rydberg atoms in a cavity prepared in superposition states (|α⟩ ± |−α⟩ cat states) decohere at a rate proportional to the cat-state separation — direct observation of the quantum-to-classical transition.

The unifying theme: cavity QED makes the vacuum field a dynamical participant — spontaneous emission, which is irreversible noise in free space, becomes coherent reversible dynamics in a high-finesse cavity (Level A; Purcell [D15-B07], Haroche & Raimond [D15-B69]).

## 7.11 Ultrafast phenomena: dispersion, compression, HHG, and attosecond generation/characterization

The ultrafast regime — pulses shorter than ~100 fs — requires the frameworks of §6.7 and produces phenomena invisible to cw optics (Level A; Diels & Rudolph [D15-B65], Brabec & Krausz [D15-B76], Krausz & Ivanov [D15-B45]):

- **Group-velocity dispersion and pulse compression** — GVD (β₂ of §6.7) broadens pulses; the opposite dispersion compresses them. Prism pairs (Fork–Martinez–Gordon [D15-B27]), grating pairs, chirped mirrors, and fiber-grating compressors provide the negative GDD needed to recompress CPA pulses or to generate few-cycle pulses directly.
- **Self-phase modulation and supercontinuum** — SPM (§7.7) broadens the spectrum of a pulse propagating in a nonlinear medium; combined with GVD and FWM, it produces supercontinuum — white-light spanning an octave or more, generated in photonic-crystal fibers at modest pulse energies (Level A; Agrawal [D15-B64]).
- **High-harmonic generation** — the three-step model of §6.7 produces odd harmonics of the fundamental up to the cutoff I_p + 3.2U_p; in gases, phase matching selects specific harmonic orders; in the few-cycle regime, amplitude gating produces isolated attosecond pulses (Level A; Paul et al. [D15-B43], Hentschel et al. [D15-B44], Sansone et al. [D15-B51]).
- **Attosecond pulse generation and characterization** — isolated attosecond pulses (SAPs) are generated by HHG in gases with few-cycle driving pulses and characterized by attosecond streaking (photoelectron momentum modulation by the laser field) or by reconstruction algorithms (FROG-CRAB). The 2001 demonstrations by Paul et al. [D15-B43] (attosecond pulse train) and Hentschel et al. [D15-B44] (attosecond metrology/streaking) opened the field; the 2006 isolated-pulse demonstration by Sansone et al. [D15-B51] completed it (Level A; Krausz & Ivanov [D15-B45] review).
- **Attosecond metrology** — the attosecond pulse train serves as a stroboscope for electron dynamics: photoemission, charge migration, and chemical reactions are probed on the attosecond timescale — the frontier of ultrafast science (Level A; Hentschel et al. [D15-B44], Krausz & Ivanov [D15-B45]).

**Worked example — attosecond pulse duration.** An isolated attosecond pulse of 100 as duration has bandwidth Δν ~ 0.44/τ ~ 4.4×10¹⁵ Hz (transform limit) — spanning ~17 eV at 100 eV photon energy, consistent with the XUV bandwidth of isolated HHG pulses (Level B; Krausz & Ivanov [D15-B45]). Unit check: τ [s], Δν [Hz] = 1/s; 0.44/10⁻¹⁶ s = 4.4×10¹⁵ Hz ✓.

## 7.12 Coherence phenomena: partial coherence, van Cittert–Zernike, speckle, and photon bunching

The coherence phenomena of §6.8 acquire physical content in propagation and scattering experiments (Level A; Mandel & Wolf [D15-B61], Saleh & Teich [D15-B66]):

- **Partial coherence** — real sources are neither perfectly coherent (laser) nor perfectly incoherent (thermal); the degree of coherence |γ⁽¹⁾(r₁,r₂)| varies with position and time, governing interference visibility and beam propagation. The van Cittert–Zernike theorem states that the mutual coherence function of light from an extended incoherent source equals the Fourier transform of its intensity distribution — the foundation of stellar interferometry (Hanbury Brown–Twiss [D15-B20]).
- **Speckle** — coherent light scattered from a rough surface produces a random granular intensity pattern (speckle) because the scattered fields interfere randomly; the speckle contrast C = σ_I/⟨I⟩ = 1 for fully coherent light, C = 0 for incoherent — a direct measure of spatial coherence (Level A; Mandel & Wolf [D15-B61]).
- **Photon bunching (HBT)** — the intensity-correlation measurement of Hanbury Brown & Twiss [D15-B20] that revealed photon statistics; modern HBT measurements verify g⁽²⁾(τ) for quantum sources (§7.8) — the same technique, different physics.
- **Coherence length and time** — the spatial and temporal extents over which phase remains correlated: τ_c ≈ 1/Δν for a source of bandwidth Δν; for a laser Δν ~ kHz–MHz → τ_c ~ µs–ms; for thermal light Δν ~ THz → τ_c ~ fs–ps — the timescale that separates laser from thermal coherence (Level A; Part 3 §3.1).

## 7.13 Quantum imaging phenomena: two-photon absorption, ghost imaging, and quantum lithography

Quantum imaging exploits photon correlations to achieve what classical imaging cannot (Level A; Lugiato & Gatti [D15-B50] — flagged [verify] in bibliography, cited here for the review-level framework only; Pittman et al. [D15-B41], Boto et al. [D15-B42]):

- **Two-photon absorption (TPA)** — the simultaneous absorption of two photons; the TPA rate scales as I² for classical light but as N(N−1) for N-photon entangled states — the N-photon enhancement that enables sub-diffraction imaging (Level A; Boto et al. [D15-B42]).
- **Ghost imaging** — position–momentum entangled photon pairs from PDC: one photon passes through the object and is detected by a bucket detector (no spatial resolution); the other goes to a high-resolution detector; coincidence correlation reconstructs the object's image even though neither detector alone sees it — demonstrated by Pittman et al. [D15-B41] in 1995. The mechanism is quantum correlation, not classical intensity correlation — though classical analogs exist (computational ghost imaging with thermal light), the quantum version offers advantages in noise and resolution (Level A; Pittman et al. [D15-B41]; classical-vs-quantum distinction flagged Level C).
- **Quantum lithography** — Boto et al. [D15-B42] proposed using N-photon entangled states to achieve interference fringes with period λ/(2N) — beating the classical diffraction limit λ/2 by a factor N — the "quantum ruler" that motivated a decade of research. Experimental demonstrations confirmed the principle but practical implementation faces loss and detection-efficiency challenges (Level A for the proposal; Level C for practical viability).

The unifying theme: quantum imaging exploits the *correlations* between photons, not their individual properties — the same entanglement that enables quantum computing, applied to imaging (Level A; Kwiat et al. [D15-B40] for the entangled-photon source, Pittman et al. [D15-B41] and Boto et al. [D15-B42] for the imaging applications).

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

*Part 8 documents the experiments that established the phenomena of Parts 2–7 and the measurement techniques that define what is observable. Each subsection covers the canonical experiments, the apparatus, and the systematic errors that bound the claims.*

## 8.1 Historical experiments: blackbody spectrum, photoelectric effect, Compton scattering

Three experiments founded the quantum theory of light (Level A; Planck [D15-B01], Einstein [D15-B02], Compton [D15-B05], Kuhn [D15-B91]):

- **Blackbody spectrum** — Planck's 1900 fit to the measured blackbody radiation spectrum required the energy-quantization hypothesis E = nhν; the spectrum I(ν,T) ∝ ν³/(e^{hν/kT} − 1) matched experiment to within measurement precision — the first quantitative evidence for quantized energy exchange (Level A; Planck [D15-B01]).
- **Photoelectric effect** — Einstein's 1905 explanation: light arrives in quanta of energy hν; electrons are emitted only if hν > work function, with kinetic energy E_kin = hν − φ independent of intensity — confirmed by Millikan's 1916 measurements (Level A; Einstein [D15-B02]; Millikan's verification is documented in Pais [D15-B92]).
- **Compton scattering** — 1923: X-ray scattering from electrons showed wavelength shift Δλ = (h/m_ec)(1 − cosθ) — direct evidence for photon momentum p = h/λ, completing the particle picture of light (Level A; Compton [D15-B05]).

These experiments established the *particle* aspect of light; the *wave* aspect was established by interference experiments (Young 1801, Michelson 1887) — the wave-particle duality that quantum optics resolves through the quantized field of §5.10 (Level A; Kuhn [D15-B91]).

## 8.2 First maser and laser experiments: ammonia maser, ruby laser, He–Ne, early gas/semiconductor

The experimental chain from maser to laser (Level A; Townes et al. [D15-B09], Maiman [D15-B13], Javan et al. [D15-B15], Bertolotti [D15-B95] — flagged [verify], cited for historical context only):

- **Ammonia maser (1954)** — Townes, Gordon & Zeiger [D15-B09] demonstrated stimulated emission at 24 GHz using NH₃ molecules in a molecular beam; the first device to amplify microwave radiation by stimulated emission — the proof of principle for the maser/laser concept.
- **First laser (1960)** — Maiman [D15-B13] demonstrated ruby laser action: a ruby rod (Cr³⁺:Al₂O₃) pumped by a flashlamp, emitting 694.3 nm pulses of ~1 ms duration and ~10⁴ W peak power — the first optical-frequency stimulated emission.
- **He–Ne laser (1960/61)** — Javan, Bennett & Herriott [D15-B15] demonstrated the first cw gas laser at 632.8 nm using He–Ne collisional pumping — the laser that made the field practical.
- **Early gas/semiconductor lasers** — argon-ion (514.5 nm), He–Cd (442 nm), CO₂ (10.6 µm), and semiconductor diode lasers (GaAs, 1962) followed rapidly — each exploiting a different gain mechanism (Level A; Svelto [D15-B67]).

The progression maser → ruby → He–Ne → semiconductor established the laser as a practical instrument within a decade of the first demonstration (Level A; Nobel lectures [D15-B83]).

## 8.3 Laser characterization: power, linewidth, beam quality (M²), pulse duration

Laser characterization requires measuring four independent properties (Level A; ISO 11146 [D15-B88], Siegman [D15-B53], Diels & Rudolph [D15-B65]):

- **Power/energy** — average power (cw) or pulse energy (pulsed) measured with calibrated photodiodes or thermal/pyroelectric detectors; the light–light curve P_out vs P_pump verifies the rate-equation model (§5.6) and determines slope efficiency.
- **Linewidth** — the spectral width Δν measured by scanning Fabry–Pérot interferometer, heterodyne beat against a reference laser, or self-heterodyne technique; for single-frequency lasers Δν ~ kHz–MHz, for multimode ~GHz; the Schawlow–Townes limit (§5.5) is the theoretical floor.
- **Beam quality M²** — the ratio of the beam's far-field divergence to that of a diffraction-limited Gaussian beam with the same waist; M² = 1 for perfect Gaussian, M² > 1 for real beams — measured by scanning a knife-edge or CCD camera through the focus (Level A; ISO 11146 [D15-B88]).
- **Pulse duration** — for pulses shorter than detector response (~ps), indirect methods are required: **autocorrelation** (second-harmonic generation in a nonlinear crystal with variable delay — measures |∫E(t)E(t+τ)dt|²), **FROG** (frequency-resolved optical gating — spectrally resolved autocorrelation, reconstructs the full field), **SPIDER** (spectral phase interferometry — compares spectral phase at two time delays, reconstructs phase directly) (Level A; Trebino [D15-B73], Akturk et al. [D15-B78]).

**Worked example — autocorrelation vs pulse duration.** For a Gaussian pulse of FWHM τ_p, the intensity autocorrelation has FWHM τ_AC = √2·τ_p; for sech² pulses τ_AC = 1.55·τ_p — the deconvolution factor depends on pulse shape, which is why FROG/SPIDER are preferred for few-cycle pulses where the shape is unknown (Level A; Trebino [D15-B73]).

## 8.4 Nonlinear optics experiments: SHG efficiency, phase-matching curves, OPO thresholds

Nonlinear optics experiments verify the coupled-wave equations of §5.8 (Level A; Boyd [D15-B63], Bloembergen [D15-B17]):

- **SHG efficiency** — measuring the second-harmonic power vs pump power verifies the quadratic dependence P₂ ∝ P₁² at low conversion (undepleted regime) and the saturation at high conversion; the measured efficiency calibrates d_eff and verifies the η_SHG formula of §5.8 (worked example: ~12% for KDP at 100 MW/cm²).
- **Phase-matching curves** — rotating the crystal angle or temperature and measuring SHG efficiency vs angle/temperature produces the characteristic sinc²(ΔkL/2) phase-matching curve; the angular width Δθ ~ λ/(L·∂n/∂θ) sets the acceptance bandwidth; temperature tuning is preferred for narrow-linewidth applications (Level A; Boyd [D15-B63]).
- **OPO thresholds** — the parametric oscillation threshold pump power P_th ∝ 1/(d_eff²L²) — measuring threshold vs crystal length verifies the coupled-mode theory; above threshold, signal/idler powers grow and the output is tunable by phase-matching (Level A; Boyd [D15-B63]).
- **Walk-off and aperture effects** — birefringent phase matching introduces Poynting-vector walk-off that reduces effective interaction length; measuring efficiency vs focusing conditions ( Boyd–Kleinman optimum ) verifies the focused-beam theory (Level B; Boyd [D15-B63]).

## 8.5 Quantum optics experiments: Hanbury Brown–Twiss, photon counting, homodyne, balanced detection

The canonical quantum-optics experiments (Level A; Glauber [D15-B19], Loudon [D15-B57], Scully & Zubairy [D15-B58]):

- **Hanbury Brown–Twiss setup** — two detectors viewing the same source through a beam splitter; coincidence counts vs detector separation/time delay measure g⁽²⁾(τ) — the apparatus that first measured photon bunching (HBT [D15-B20]) and now measures antibunching (Kimble [D15-B21]).
- **Photon counting** — avalanche photodiodes (APDs) or superconducting nanowire single-photon detectors (SNSPDs) count individual photons; the detection efficiency η and dark count rate R_d determine the signal-to-noise; time-correlated single-photon counting (TCSPC) measures arrival-time statistics (Level A; Senellart et al. [D15-B39]).
- **Homodyne detection** — mixing the signal with a strong local oscillator on a beam splitter and measuring the difference photocurrent measures a quadrature X_θ = (âe^{−iθ} + â†e^{iθ})/2; scanning θ reconstructs the quadrature distribution — the method that measured squeezing (Slusher [D15-B24], Wu [D15-B25]).
- **Balanced detection** — subtracting the photocurrents of two detectors viewing the two output ports of a 50/50 beam splitter cancels classical intensity noise, leaving only quantum noise — the method that achieves shot-noise-limited detection for squeezed-light measurement (Level A; Haus [D15-B71]).

Systematic errors: detector dead time biases g⁽²⁾(0) upward; background counts add Poissonian noise; imperfect mode matching reduces measured squeezing; the corrections are standard but must be applied (Level B; Part 8 §8.12).

## 8.6 Squeezing experiments: Slusher 1985, Wu–Kimble 1986, modern sources

The squeezing experiments that established the field (Level A; Caves [D15-B23], Slusher et al. [D15-B24], Wu et al. [D15-B25]):

- **Slusher et al. 1985** — four-wave mixing in an atomic cavity (sodium) produced ~1 dB of squeezing — the first observation of squeezed light, demonstrating that quantum noise could be redistributed below the vacuum level.
- **Wu, Kimble, Hall & Wu 1986** — parametric down-conversion in KTP produced ~2 dB of squeezing — the χ⁽²⁾ route, now the standard for squeezed-light sources.
- **Modern sources** — achieve >10 dB squeezing using periodically poled crystals, monolithic OPOs, and cavity-enhanced FWM; deployed in LIGO for quantum noise reduction (Level A; applications in Part 9 §9.6).

The measurement: homodyne detection of the squeezed quadrature, calibrated against shot noise; the squeezing level in dB is S = −10log₁₀(Var(X_squeezed)/Var(X_vac)) — modern sources achieve S > 10 dB, corresponding to noise reduction by factor >10 (Level A; Caves [D15-B23], Pezzè & Smerzi [D15-B48]).

## 8.7 Cavity QED experiments: Purcell, strong coupling, cat states, circuit QED

The cavity-QED experiments that established the field (Level A; Purcell [D15-B07], Goy et al. [D15-B31], Haroche & Raimond [D15-B69], Brune et al. [D15-B32]):

- **Purcell effect (Goy et al. 1983)** — Rydberg atoms in a superconducting cavity showed enhanced spontaneous emission into the cavity mode — the first verification of Purcell's 1946 prediction.
- **Strong coupling (Rempe et al. 1991, Diedrich & Walther 1987)** — single atoms in optical cavities achieved g > κ, γ_⊥ — vacuum Rabi oscillations observed as normal-mode splitting.
- **Cat-state decoherence (Brune et al. 1996)** — Rydberg atoms in a cavity prepared in superposition states (|α⟩ ± |−α⟩) decohered at a rate proportional to the cat-state separation — direct observation of the quantum-to-classical transition.
- **Circuit QED** — superconducting qubits in microwave cavities achieve strong coupling with g/2π ~ 100 MHz — the platform that now dominates cavity QED (pointer to PHYS-D24).

The common thread: cavity QED makes the vacuum field a dynamical participant — spontaneous emission, irreversible in free space, becomes coherent reversible dynamics in a high-finesse cavity (Level A; Haroche & Raimond [D15-B69]).

## 8.8 Ultrafast experiments: CPA, Ti:sapphire, HHG, attosecond streaking/metrology

The ultrafast experiments that established the field (Level A; Strickland–Mourou [D15-B26], Fork et al. [D15-B27], Kaertner et al. [D15-B29], Paul et al. [D15-B43], Hentschel et al. [D15-B44], Sansone et al. [D15-B51], Trebino [D15-B73]):

- **CPA demonstration (Strickland–Mourou 1985)** — chirped-pulse amplification produced ~1 TW pulses — the technique that made high-intensity ultrafast physics practical (Nobel 2018).
- **Ti:sapphire oscillators** — Kerr-lens mode-locked Ti:sapphire lasers produce ~10 fs pulses at ~80 MHz repetition rate — the workhorse of ultrafast science.
- **HHG in gases** — high-harmonic generation in rare gases produces attosecond pulse trains; the three-step model of §6.7 predicts the cutoff.
- **Attosecond streaking** — photoelectrons emitted by an attosecond pulse are streaked by the laser field, mapping the pulse's temporal profile — the method that characterized the first isolated attosecond pulses.
- **Attosecond metrology** — the attosecond pulse train serves as a stroboscope for electron dynamics — the frontier of ultrafast science.

## 8.9 Frequency comb experiments: octave-spanning comb, absolute frequency, optical clocks

The frequency-comb experiments that revolutionized precision metrology (Level A; Udem et al. [D15-B46] — flagged [verify], cited for the octave-spanning comb result only; Hall et al. [D15-B47], Nobel lectures [D15-B83]):

- **Octave-spanning comb (Udem et al. 1999)** — a mode-locked Ti:sapphire laser with photonic-crystal fiber broadening produced a frequency comb spanning an octave — enabling self-referencing and absolute frequency measurement.
- **Absolute frequency measurement** — the comb's teeth are spaced by the repetition rate f_rep and offset by f_ceo; measuring both against a microwave reference gives absolute optical frequencies — the technique that linked optical and microwave standards.
- **Optical clocks** — frequency combs enabled optical atomic clocks with instability ~10⁻¹⁸ — the most precise measurements in physics (pointer to PHYS-D44).

## 8.10 Single-photon and quantum imaging experiments: Rarity, ghost imaging, quantum lithography

The single-photon and quantum-imaging experiments (Level A; Kwiat et al. [D15-B40], Michler et al. [D15-B38], Pittman et al. [D15-B41], Boto et al. [D15-B42]):

- **Parametric down-conversion sources** — Kwiat et al. [D15-B40] demonstrated high-rate polarization-entangled photon pairs — the source for quantum optics experiments.
- **Quantum dot single-photon sources** — Michler et al. [D15-B38] demonstrated a quantum-dot single-photon turnstile — a deterministic single-photon source.
- **Ghost imaging** — Pittman et al. [D15-B41] demonstrated ghost imaging with entangled photons — the image is reconstructed from coincidence correlations, not direct detection.
- **Quantum lithography** — Boto et al. [D15-B42] proposed quantum lithography with N-photon entangled states — beating the diffraction limit by factor N.

## 8.11 Measurement uncertainty: shot noise, SQL, squeezed-state enhancement, Fisher information

The measurement-uncertainty framework that bounds all optical measurements (Level A; Caves [D15-B23], Pezzè & Smerzi [D15-B48], Giovannetti et al. [D15-B49], Degen et al. [D15-B80]):

- **Shot noise** — the fundamental noise of photon counting: for N detected photons, the phase uncertainty is Δφ ~ 1/√N — the standard quantum limit (SQL) of §5.13.
- **Squeezed-state enhancement** — injecting squeezed vacuum into the unused interferometer port reduces the noise below shot noise — the practical route to sub-SQL sensitivity.
- **Fisher information** — the classical Fisher information F = Σ(∂ln p/∂θ)² sets the Cramér–Rao bound Δθ ≥ 1/√F; for quantum states, the quantum Fisher information F_Q sets the ultimate bound — the framework of quantum metrology (Level A; Pezzè & Smerzi [D15-B48]).
- **Heisenberg limit** — the ideal bound Δφ ~ 1/N for N entangled photons — achievable in principle but fragile to loss (Level A; Giovannetti et al. [D15-B49], Dowling & Doherty [D15-B52]).

## 8.12 Reproducibility and systematic errors in quantum optics experiments

The systematic errors that bound quantum-optics measurements (Level B; Haus [D15-B71], Scully & Zubairy [D15-B58]):

- **Detector inefficiency** — photon-counting detectors have efficiency η < 1; lost photons bias g⁽²⁾(0) upward and reduce measured squeezing — the fair-sampling loophole of quantum optics.
- **Dark counts and background** — detector dark counts add Poissonian noise; background light adds thermal photons — both must be subtracted or bounded.
- **Mode mismatch** — imperfect spatial/spectral mode matching between signal and local oscillator reduces measured squeezing and correlation visibility.
- **Calibration drift** — shot-noise calibration drifts with detector gain and local-oscillator power — requires periodic recalibration.
- **Dead time** — detector dead time biases g⁽²⁾(0) upward for high count rates — must be corrected or avoided by reducing flux.

The reproducibility crisis in quantum optics is less severe than in some fields because the experiments are well-characterized, but the systematic errors are real and must be reported (Level B; this is the experimental counterpart of the theoretical approximations flagged throughout Parts 5–7).

---

*Installment 6 ends at §8.12. Part 7 is complete (§§7.1–7.13); Part 8 is complete (§§8.1–8.12). Installment 7 continues with Part 9 Applications (§§9.1–9.8).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          7 complete (Parts A+B); Part 8 complete
CURRENT CHAPTER:       Ch. 7–8 (Parts 7–8)
COMPLETED SECTIONS:    Part 7 §§7.7–7.13 (Kerr phenomena SPM/XPM/FWM/MI/
                       solitons, photon statistics antibunching/bunching/
                       sub-Poissonian/single-photon emission, squeezing
                       quadrature/amplitude + χ⁽²⁾/χ⁽³⁾ generation,
                       cavity QED Purcell/vacuum Rabi/strong coupling/
                       photon blockade/cat-state decoherence, ultrafast
                       GVD/compression/HHG/attosecond generation +
                       characterization/metrology, coherence partial
                       coherence/van Cittert–Zernike/speckle/HBT,
                       quantum imaging TPA/ghost imaging/quantum
                       lithography); Part 8 §§8.1–8.12 (blackbody/
                       photoelectric/Compton, maser/laser first
                       experiments, laser characterization power/
                       linewidth/M²/pulse duration, nonlinear optics
                       experiments, quantum optics HBT/photon counting/
                       homodyne/balanced detection, squeezing Slusher/
                       Wu–Kimble/modern, cavity QED Purcell/strong
                       coupling/cat-state/circuit QED, ultrafast CPA/
                       Ti:sapphire/HHG/attosecond streaking/metrology,
                       frequency combs/octave/absolute frequency/clocks,
                       single-photon/quantum imaging, measurement
                       uncertainty shot noise/SQL/squeezed/Fisher,
                       reproducibility/systematics)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 9 §§9.1–9.8; Part 10 §§10.1–10.10;
                       Parts 11–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~8,000 (this installment); ~40,200 of 75,000 cumulative (~54%)
SOURCES CONSULTED:     [D15-B01] Planck; [D15-B02] Einstein 1905;
                       [D15-B05] Compton; [D15-B09] Townes maser;
                       [D15-B13] Maiman; [D15-B15] Javan; [D15-B20] HBT;
                       [D15-B21] Kimble antibunching; [D15-B22] Grangier;
                       [D15-B23] Caves; [D15-B24] Slusher; [D15-B25]
                       Wu–Kimble; [D15-B26] Strickland–Mourou;
                       [D15-B27] Fork–Martinez; [D15-B29] Kaertner;
                       [D15-B30] Jaynes–Cummings; [D15-B31] Goy;
                       [D15-B32] Brune; [D15-B38] Michler; [D15-B39]
                       Senellart; [D15-B40] Kwiat; [D15-B41] Pittman;
                       [D15-B42] Boto; [D15-B43] Paul; [D15-B44]
                       Hentschel; [D15-B45] Krausz–Ivanov; [D15-B46]
                       Udem (flagged [verify] — cited for octave-spanning
                       comb result only); [D15-B47] Hall–Ye–Ma;
                       [D15-B48–B49] metrology reviews; [D15-B50]
                       Lugiato–Gatti (flagged [verify] — cited for
                       review-level framework only); [D15-B51] Sansone;
                       [D15-B52] Dowling–Doherty; [D15-B53] Siegman;
                       [D15-B54–B55] Milonni texts; [D15-B56] Fox;
                       [D15-B57] Loudon; [D15-B58] Scully–Zubairy;
                       [D15-B59] Gerry–Knight; [D15-B60] Vogel–Welsch;
                       [D15-B61] Mandel–Wolf; [D15-B62] Haken;
                       [D15-B63] Boyd; [D15-B64] Agrawal; [D15-B65]
                       Diels–Rudolph; [D15-B66] Saleh–Teich; [D15-B67]
                       Svelto; [D15-B68] Demtröder; [D15-B69]
                       Haroche–Raimond; [D15-B71] Haus; [D15-B72]
                       Shapiro–Boyd; [D15-B73] Trebino; [D15-B75]
                       Petermann; [D15-B76] Brabec–Krausz; [D15-B77]
                       Delone–Krainov; [D15-B78] Akturk et al.; [D15-B80]
                       Degen et al.; [D15-B83] Nobel lectures; [D15-B88]
                       ISO 11146; [D15-B91] Kuhn; [D15-B92] Pais;
                       [D15-B95] Bertolotti (flagged [verify] — cited
                       for historical context only)
EQUATIONS DOCUMENTED:  NLS i∂A/∂z = (β₂/2)∂²A/∂t² − γ|A|²A; MI gain
                       Ω_M = √(2γP₀/|β₂|); SPM Δω ~ k₀n₂I₀/T₀; soliton
                       area ∫γ|A|dz = π; g⁽²⁾(0) values (1 coherent,
                       2 thermal, 0 single-photon); squeezing
                       Var(X₁) = e^{−2r}/4, Var(X₂) = e^{+2r}/4;
                       squeezing in dB S = −10log₁₀(Var/Var_vac);
                       Einstein W coefficients; gain g = σΔN;
                       I_sat = hν/(στ₂); autocorrelation τ_AC = √2·τ_p
                       (Gaussian) / 1.55·τ_p (sech²); shot noise
                       Δφ ~ 1/√N; Fisher F = Σ(∂ln p/∂θ)²; SQL vs HL;
                       Compton Δλ = (h/m_ec)(1−cosθ); Planck spectrum
                       I(ν,T) ∝ ν³/(e^{hν/kT}−1)
IMPORTANT CONCEPTS ESTABLISHED: Kerr hierarchy SPM/XPM/FWM/MI/solitons;
                       NLS equation and modulation instability; photon
                       statistics three classes (coherent/thermal/
                       single-photon); antibunching vs bunching vs
                       sub-Poissonian; PDC and quantum-dot single-photon
                       sources; squeezing quadrature/amplitude + dB
                       convention; cavity QED Purcell/vacuum Rabi/strong
                       coupling/photon blockade/cat-state decoherence;
                       ultrafast GVD/compression/HHG/attosecond
                       generation/characterization/metrology; coherence
                       partial coherence/van Cittert–Zernike/speckle/HBT;
                       quantum imaging TPA/ghost imaging/quantum
                       lithography; laser characterization power/
                       linewidth/M²/pulse duration (autocorrelation/
                       FROG/SPIDER); quantum optics experiments HBT/
                       photon counting/homodyne/balanced detection;
                       squeezing experiments Slusher/Wu–Kimble/modern;
                       cavity QED experiments Purcell/strong coupling/
                       cat-state/circuit QED; ultrafast experiments
                       CPA/Ti:sapphire/HHG/attosecond; frequency comb
                       experiments octave/absolute frequency/clocks;
                       single-photon/quantum imaging experiments;
                       measurement uncertainty shot noise/SQL/squeezed/
                       Fisher; reproducibility/systematics
WORKED EXAMPLES:        §7.7 MI gain: γ=2 W⁻¹m⁻¹, P₀=1 kW, β₂=−20 fs²/m
                       → Ω_M ≈ 2×10¹⁶ s⁻¹ → Δν ≈ 3.2 THz; §7.9 squeezing:
                       6 dB → e^{−2r} = 1/4 → r ≈ 0.69; §7.11 attosecond:
                       100 as → Δν ~ 4.4×10¹⁵ Hz (~17 eV at 100 eV);
                       §8.3 autocorrelation: Gaussian τ_AC = √2·τ_p,
                       sech² τ_AC = 1.55·τ_p; §8.4 SHG efficiency ~12%
                       for KDP at 100 MW/cm² (from §5.8); §8.6 squeezing
                       >10 dB modern sources
FIGURES DOCUMENTED:    Figure 7.2 — photon statistics classification
                       (coherent g⁽²⁾=1, thermal g⁽²⁾=2, single-photon
                       g⁽²⁾=0) [D15-B19, B21]; Figure 8.1 — quantum
                       optics experimental setup (HBT + homodyne +
                       balanced detection schematic) [D15-B20, B24, B71]
CROSS-REFERENCES CREATED: PHYS-D24 (circuit QED, quantum networks,
                       quantum key distribution), PHYS-D27 (semiconductor
                       quantum dots, polariton condensates), PHYS-D35
                       (strong-field laser systems), PHYS-D40 (laser
                       materials processing, medical imaging), PHYS-D44
                       (laser cooling, optical clocks, precision
                       metrology), PHYS-D49 (NLS solitons, supercontinuum,
                       laser chaos)
UNRESOLVED RESEARCH QUESTIONS: ghost imaging quantum-vs-classical
                       advantage (classical analogs exist — flagged
                       Level C); quantum lithography practical viability
                       (loss/detection efficiency — flagged Level C);
                       squeezing >10 dB sources (LIGO deployment —
                       Level A for existence, Level B for exact dB);
                       circuit QED platform details (pointer to D24);
                       systematic errors in quantum optics (Level B —
                       well-characterized but must be reported)
KNOWN ERRORS REQUIRING REVIEW: none new; flagged bibliography keys
                       B28/B46/B50/B79/B90/B95 remain deliberately
                       uncited pending Stage-2 verification (B46 and
                       B50 cited with explicit [verify] caveats for
                       specific results only)
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-07.md — Part 9
                       Applications (§§9.1–9.8: laser applications
                       materials processing/surgery/spectroscopy/
                       lithography/printing/pointers, communication
                       fiber-optic/free-space/EDFA/coherent, scientific
                       instrumentation spectroscopy/LIDAR/optical
                       clocks/GW detectors, nonlinear optics
                       applications frequency doubling/OPOs/supercontinuum/
                       THz/OPAs, ultrafast applications femtochemistry/
                       attosecond electron dynamics/precision
                       machining/medical imaging, quantum technologies
                       squeezed-light metrology LIGO/QKD/quantum
                       imaging/single-photon detectors, laser types in
                       industry fiber/diode/excimer, future applications
                       quantum internet/attosecond electronics/VUV/
                       quantum sensors)
```
