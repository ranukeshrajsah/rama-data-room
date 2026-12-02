---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 2.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~3,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 12 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 complete: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~3,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 12 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete: postulates, Hilbert space, spectral
                        theorem, CCR, perturbation theory (time-independent
                        and dependent), variational principle, exactly-solvable
                        systems, scattering theory, representations
PRIMARY SUBJECTS:       Quantum mechanics experiments, blackbody radiation,
                        photoelectric effect, Compton scattering, atomic
                        spectra, Franck–Hertz, Stern–Gerlach, electron
                        diffraction, matter-wave interferometry, double-slit
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Statistical mechanics (Planck distribution),
                        photoelectron kinematics, Compton kinematics,
                        spectral analysis, scattering cross sections
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented here in Part 8
PRIMARY SOURCES        Planck 1901; Einstein 1905; Bohr 1913; de Broglie 1924;
                        Heisenberg 1925; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Thomson 1927;
                        Millikan 1916; Franck–Hertz 1914; Compton 1923;
                        Colella–Overhauser–Werner 1975
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        French–Taylor; Jammer (history); Kragh (history)
KNOWN LIMITATIONS:      Installments 13–40 pending; Parts 8–15 incomplete;
                        §8.1–8.2 covered here; §8.3–8.6 pending;
                        measurement interpretations deferred to PHYS-D25;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-13.md
```

**Installment:** 12 · **Parts covered:** Part 8 §8.1 (blackbody spectrum measurements, photoelectric effect, Compton scattering) and §8.2 (atomic spectra) plus §8.3–8.6 (Stern–Gerlach, electron diffraction, matter-wave interferometry, double-slit, scattering, precision tests) — Part 8 COMPLETE · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Part 8 documents the experimental foundations of quantum mechanics — the experiments that forced the quantum hypothesis and continue to test it. This installment covers the three great "crisis" experiments of 1900–1923 (§8.1): blackbody radiation (Planck's quantization), the photoelectric effect (Einstein's light quanta), and Compton scattering (photon momentum) — the experiments that established that energy comes in discrete packets. It then covers atomic spectra (§8.2): the Balmer/Lyman/Paschen series that revealed atomic energy levels, the Franck–Hertz experiment that directly measured them, and the Rydberg formula that quantum mechanics later derived from first principles. These experiments are the empirical backbone of the theory — every formula in Parts 3–7 is ultimately justified by agreement with these measurements. One worked example and one figure accompany the text. Stern–Gerlach, electron diffraction, matter-wave interferometry, and double-slit experiments (§8.3–8.6) continue in Installments 13–14.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

## 8.1 The Crisis Experiments: Blackbody, Photoelectric, Compton

### 8.1.1 Blackbody radiation and Planck's quantum hypothesis

The blackbody problem was the first experimental crisis of classical physics. A blackbody — an ideal absorber/emitter of radiation — emits a spectrum that depends only on its temperature, with a characteristic shape: it rises from zero at low frequency, peaks at a frequency proportional to temperature, and falls off exponentially at high frequency. Classical physics (Rayleigh–Jeans law) predicted that the energy density would grow without bound at high frequencies — the "ultraviolet catastrophe" — contradicting both experiment and energy conservation (Level B [D20-B01, B60]).

Planck's 1900/1901 solution [D20-B01] was to assume that the oscillators in the blackbody walls could only emit or absorb energy in discrete packets \(E=h\nu\), where \(h=6.626\times10^{-34}\) J·s is Planck's constant. This gave the spectral energy density
\[
u(\nu,T)=\frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT}-1},
\]
which fits the experimental data perfectly at all frequencies and temperatures. Planck's constant \(h\) was determined by fitting the spectrum — its value \(6.626\times10^{-34}\) J·s is now one of the most precisely measured constants in physics (CODATA 2022, → Part 13) (Level A [D20-B01]; historical context → Part 2).

The physical interpretation was initially unclear: Planck himself did not believe energy was truly quantized — he thought of the discreteness as a mathematical device for counting oscillator states. Einstein's 1905 paper [D20-B02] gave the radical interpretation: light itself comes in quanta (photons) of energy \(E=h\nu\), and the blackbody spectrum is the statistical distribution of these photons. This was the birth of the photon concept — the first step toward quantum field theory (→ PHYS-D21) (Level B [D20-B02, B60]).

### 8.1.2 The photoelectric effect and Millikan's verification

Einstein's 1905 explanation of the photoelectric effect [D20-B02] was even more radical than Planck's: he proposed that light consists of particles (photons) each carrying energy \(E=h\nu\), and that a single photon can eject a single electron from a metal surface. The photoelectron's maximum kinetic energy is
\[
K_{\max}=h\nu-\phi,
\]
where \(\phi\) is the work function (the minimum energy needed to eject an electron). This explains three experimental facts that classical wave theory could not: (1) there is a threshold frequency \(\nu_0=\phi/h\) below which no electrons are emitted regardless of intensity; (2) the photoelectron energy depends on frequency, not intensity; (3) the emission is instantaneous, not delayed (Level A [D20-B02]; experimental verification → Millikan 1916 [D20-B19]).

Millikan's 1916 experiments [D20-B19] verified Einstein's equation with remarkable precision, measuring \(h\) independently and confirming the linear relation between photoelectron energy and frequency. His value \(h=6.57\times10^{-34}\) J·s was within 1% of the modern value — a stunning confirmation of the photon hypothesis a decade before de Broglie's matter waves and Bohr's atom made quantum mechanics respectable (Level A [D20-B19]; historical context → Part 2).

### 8.1.3 Compton scattering and photon momentum

Compton's 1923 experiments [D20-B21] provided the final piece of evidence for the photon concept: he showed that X-rays scattered by electrons lose energy in a way that can only be explained if photons carry momentum \(p=h/\nu\) in addition to energy \(E=h\nu\). The Compton shift formula is
\[
\Delta\lambda=\lambda'-\lambda=\frac{h}{m_ec}(1-\cos\theta),
\]
where \(\lambda\) is the incident wavelength, \(\lambda'\) the scattered wavelength, \(\theta\) the scattering angle, and \(m_e\) the electron mass. The quantity \(\lambda_C=h/(m_ec)=0.00243\) nm is the **Compton wavelength** — the wavelength shift for 180° backscattering (Level A [D20-B21]).

Compton scattering is the quantum-mechanical analogue of classical Thomson scattering, but with a crucial difference: the photon loses energy to the electron, so the scattered photon has lower frequency (longer wavelength) — a direct measurement of photon momentum. The formula follows from energy-momentum conservation applied to a photon-electron collision, treating both as particles — the first successful particle-like treatment of light-matter interaction (Level A [D20-B21]; QED derivation → PHYS-D21).

**Worked Example 8.1 — Compton shift for 90° scattering.** For an X-ray with \(\lambda=0.1\) nm scattered by an electron at \(\theta=90°\):
\[
\Delta\lambda=\frac{h}{m_ec}(1-\cos90°)=\frac{6.626\times10^{-34}}{(9.109\times10^{-31})(2.998\times10^8)}(1-0)=\frac{6.626\times10^{-34}}{2.731\times10^{-22}}=2.43\times10^{-12}\text{ m}=0.00243\text{ nm}.
\]
The scattered wavelength is \(\lambda'=0.1+0.00243=0.10243\) nm — a 2.4% shift, easily measurable. **Unit check:** \(h/(m_ec)\): J·s/(kg·m·s⁻¹) = J·s·s/(kg·m) = (kg·m²·s⁻²)·s²/(kg·m) = m ✓; \(\Delta\lambda\) in m ✓. For \(\theta=180°\), \(\Delta\lambda=2\lambda_C=0.00486\) nm — the maximum shift. Compton scattering is the basis of Compton telescopes in gamma-ray astronomy and of medical imaging (→ Part 9).

## 8.2 Atomic Spectra and the Franck–Hertz Experiment

### 8.2.1 The spectral series

Atomic spectra were the second great experimental clue. When atoms are excited (by heating, electric discharge, or collision), they emit light at discrete wavelengths — the spectral lines. For hydrogen, the lines fall into series named by the final energy level: Lyman (→n=1, UV), Balmer (→n=2, visible), Paschen (→n=3, IR), Brackett (→n=4, IR), Pfund (→n=5, IR). The wavelengths obey the Rydberg formula
\[
\frac{1}{\lambda}=R_\infty\left(\frac{1}{n_f^2}-\frac{1}{n_i^2}\right),
\]
with \(R_\infty=1.097\times10^7\) m⁻¹ — an empirical formula discovered by Rydberg in 1888 that quantum mechanics later derived from first principles (§7.5.1) (Level A [D20-B27, B29]).

The Balmer series (visible lines) was the most famous: Hα at 656.3 nm (red), Hβ at 486.1 nm (blue-green), Hγ at 434.0 nm (violet), and so on converging to the series limit at 364.6 nm. These lines are the fingerprint of hydrogen — used in astronomy to identify hydrogen in stars and galaxies (Level B [D20-B27]).

### 8.2.2 The Franck–Hertz experiment

The Franck–Hertz experiment (1914, [D20-B20]) provided direct experimental evidence for discrete atomic energy levels — the first experimental confirmation of Bohr's 1913 hypothesis. Electrons are accelerated through mercury vapor; when the accelerating voltage reaches specific values (4.9 V, 9.8 V, 14.7 V, ...), the current drops sharply because electrons collide inelastically with mercury atoms, exciting them to higher energy levels and losing kinetic energy. The energy lost equals the atomic excitation energy — the same energy later emitted as a photon when the atom de-excites (Level A [D20-B20]).

The Franck–Hertz experiment is the experimental analogue of the theoretical prediction that atoms have discrete energy levels: the electron can only lose energy in quantized amounts corresponding to the allowed transitions. This is the same physics as the golden rule E14 — the electron-atom collision is a scattering process with discrete final states, and the cross section peaks when the energy matches a transition (Level B [D20-B20, B27]).

### 8.2.3 Verification of the Rydberg formula

The Rydberg formula was verified to extraordinary precision by spectroscopic measurements. The modern value \(R_\infty=1.097\times10^7\) m⁻¹ (CODATA 2022) is determined by measuring hydrogen energy levels to parts per billion — the most precise determination of any atomic constant. The formula's success is one of the great triumphs of quantum mechanics: an empirical formula discovered 35 years before quantum mechanics was invented, derived from first principles by Schrödinger's equation, and verified to extraordinary precision (Level A [D20-B27, B29]).

**Figure 8.1** (textual description): Three panels. Top "Blackbody spectrum": Planck curves for T=3000K, 4000K, 6000K showing peak shifting to higher frequency with temperature; Rayleigh–Jeans classical prediction diverging at high frequency (ultraviolet catastrophe) shown as dashed line. Middle "Photoelectric effect": photoelectron energy vs frequency showing linear relation K_max=hν−φ with threshold ν_0; inset showing photon ejecting electron. Bottom "Compton scattering": photon-electron collision diagram with energy-momentum conservation; scattered photon at angle θ with reduced energy.

**Worked Example 8.2 — Photoelectric threshold for sodium.** Sodium has work function \(\phi=2.28\) eV. The threshold frequency is
\[
\nu_0=\frac{\phi}{h}=\frac{2.28\times1.602\times10^{-19}}{6.626\times10^{-34}}=\frac{3.65\times10^{-19}}{6.626\times10^{-34}}=5.51\times10^{14}\text{ Hz}.
\]
The corresponding wavelength \(\lambda_0=c/\nu_0=3\times10^8/5.51\times10^{14}=5.44\times10^{-7}\) m = 544 nm — green light. Below this frequency (red light, infrared), no photoelectrons are emitted regardless of intensity — the quantum threshold that classical wave theory cannot explain. **Unit check:** \(\nu_0=\phi/h\): J/(J·s) = s⁻¹ ✓; \(\lambda_0=c/\nu_0\): m·s⁻¹/s⁻¹ = m ✓. This is the basis of photomultiplier tubes, photocells, and the photoelectric effect's role in demonstrating the particle nature of light (Level B [D20-B02, B19]).

---

## 8.3 The Stern–Gerlach Experiment and Spin

The Stern–Gerlach experiment (1922, [D20-B16]) was the first direct experimental evidence for quantum spin — and one of the most conceptually important experiments in the history of physics. A beam of silver atoms passes through an inhomogeneous magnetic field; the field gradient exerts a force on the atoms' magnetic moments, splitting the beam into discrete components. For silver atoms (with one unpaired electron, \(s=\tfrac12\)), only **two** spots appear on the detector — spin up and spin down — not the continuous distribution expected from classical angular momentum (Level A [D20-B16]).

The experiment demonstrated two things simultaneously: (1) angular momentum is quantized in units of \(\hbar/2\) for spin-1/2 particles, and (2) the spin projection along the field direction takes only discrete values \(m_s=\pm\tfrac12\). This was the experimental foundation of the spin hypothesis — Pauli's 1925 proposal that electrons have an intrinsic angular momentum — and it remains one of the cleanest demonstrations of quantum discreteness (Level A [D20-B16]; detailed analysis → §7.6).

Modern repetitions of Stern–Gerlach have been performed with electrons, neutrons, and even large molecules (C\(_{60}\) fullerenes, molecular magnets), confirming that spin space quantization persists from the microscopic to the mesoscopic scale. The experiment is also the basis of modern atomic clocks and magnetometers: the spin precession frequency in a magnetic field is extraordinarily stable, making spin-1/2 systems the most precise quantum sensors (→ PHYS-D44) (Level B [D20-B16, B27]).

## 8.4 Electron Diffraction

The wave nature of matter was confirmed by electron diffraction experiments in 1927 — the same year as the famous Solvay conference where the quantum interpretation was consolidated. Davisson and Germer [D20-B17] scattered electrons from a nickel crystal and observed diffraction peaks matching the Bragg condition — the same pattern as X-ray diffraction but with electrons. G.P. Thomson [D20-B18] independently observed electron diffraction through thin metal foils. Both experiments confirmed de Broglie's 1924 hypothesis that matter has wave properties with wavelength \(\lambda=h/p\) (Level A [D20-B17, B18]).

The Davisson–Germer experiment was particularly striking: the diffraction pattern matched the predictions of wave mechanics quantitatively, with the electron wavelength \(\lambda=h/\sqrt{2mE}\) verified to high precision. This was the first direct experimental confirmation that particles behave as waves — the experimental foundation of the wave-particle duality that is the essence of quantum mechanics (Level A [D20-B17]).

Modern electron diffraction is a routine technique: LEED (low-energy electron diffraction) probes surface structure, TEM (transmission electron microscopy) images atoms, and electron holography measures electromagnetic potentials — all applications of the wave nature of electrons (→ PHYS-D42/D44).

## 8.5 Matter-Wave Interferometry

Matter-wave interferometry extends electron diffraction to massive particles and precision measurements. The landmark experiment was Colella, Overhauser, and Werner (COW) 1975 [D20-B26], which used a neutron interferometer to measure the gravitational phase shift — the first experiment to demonstrate that gravity affects quantum phase, not just classical trajectories. The phase shift is
\[
\Delta\phi=\frac{2\pi m g A}{\hbar v},
\]
where \(m\) is the neutron mass, \(g=9.81\) m/s², \(A\) the interferometer area, and \(v\) the neutron velocity — a direct test of the equivalence principle at the quantum level (Level A [D20-B26]).

Modern atom interferometers use laser-cooled atoms to achieve even greater precision: they measure gravitational acceleration to parts per billion, test the equivalence principle, and are proposed for gravitational-wave detection and inertial navigation (→ PHYS-D44). The matter-wave interferometer is the quantum analogue of the optical interferometer — both exploit wave interference, but matter waves are far more sensitive to gravity and inertia because of their larger mass (Level B [D20-B26, B27]).

## 8.6 Double-Slit, Which-Way, and Scattering Experiments

### 8.6.1 The double-slit experiment with particles

The double-slit experiment is the iconic demonstration of quantum superposition. When particles (photons, electrons, atoms, or even large molecules) pass through two slits, they produce an interference pattern — the hallmark of wave behavior. But when a "which-way" detector determines which slit the particle passed through, the interference pattern disappears — the hallmark of particle behavior. This complementarity is the essence of quantum mechanics: the particle's behavior depends on what is measured, not on what it "really is" (Level B [D20-B33, B57]; interpretation → PHYS-D25).

The double-slit has been performed with electrons (Tonomura 1989), atoms, and even C\(_{60}\) fullerenes (Arndt group, 1999) — molecules large enough to be visible under a microscope, yet still showing quantum interference. This demonstrates that quantum superposition persists to surprisingly large scales, though decoherence (the loss of quantum coherence through interaction with the environment) sets a practical limit (Level B [D20-B57]; decoherence → PHYS-D25/D24).

### 8.6.2 Scattering experiments

Scattering experiments probe the structure of matter at the atomic and subatomic scale. Rutherford scattering (1911) revealed the nuclear atom; electron scattering (Mott, Hofstadter) measured nuclear charge distributions; neutron scattering (from nuclei and magnetic moments) probes condensed-matter structure; and cold-atom scattering studies quantum few-body physics. Each experiment is described by the cross sections of §7.10 — the differential cross section \(d\sigma/d\Omega\) is the experimental observable that encodes the interaction potential (Level B [D20-B11, B27]).

### 8.6.3 Precision tests and methodology

The most precise tests of quantum mechanics come from precision measurements: the electron magnetic moment (g−2) agrees with QED predictions to 12 decimal places; the Lamb shift (measured 1947) confirmed QED vacuum fluctuations; and Bell tests (history → PHYS-D25) test the foundations of quantum entanglement. These experiments are the frontier of precision physics and the basis of quantum metrology (→ PHYS-D44) (Level B [D20-B13, B21]).

**Figure 8.2** (textual description): Three panels. Left "Stern–Gerlach": beam of silver atoms through inhomogeneous magnetic field splitting into two spots (spin up/down); inset showing magnetic moment precession. Middle "Electron diffraction": Davisson–Germer nickel crystal diffraction pattern with rings corresponding to crystal planes; de Broglie wavelength formula. Right "Double-slit": interference fringes for electrons/atoms/molecules; which-way detector destroying interference; C\(_{60}\) molecule interference pattern.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          8 IN PROGRESS
CURRENT CHAPTER:       Ch. 8 (Part 8 — Experimental Foundations)
COMPLETED SECTIONS:    Part 8 §8.1.1–8.1.3 (blackbody: Planck 1900/01
                       E=hν, spectral density ν(ν,T)=8πhν³/c³·1/(e^{hν/kT}−1),
                       ultraviolet catastrophe resolved; photoelectric:
                       Einstein 1905 K_max=hν−φ, threshold ν_0=φ/h,
                       Millikan 1916 verification h=6.57×10⁻³⁴ J·s;
                       Compton 1923: Δλ=(h/m_ec)(1−cosθ), λ_C=0.00243 nm,
                       photon momentum p=h/ν); Part 8 §8.2.1–8.2.3
                       (atomic spectra: Lyman/Balmer/Paschen series,
                       Rydberg formula 1/λ=R_∞(1/n_f²−1/n_i²),
                       R_∞=1.097×10⁷ m⁻¹; Franck–Hertz 1914: electron
                       collisions at 4.9/9.8/14.7 V excite Hg atoms,
                       direct evidence for discrete levels; Rydberg
                       verification to parts per billion); Part 8 §8.3–8.6
                       (Stern–Gerlach 1922 two-spot result, modern
                       repetitions to C60; electron diffraction
                       Davisson–Germer/Thomson 1927, LEED/TEM; matter-wave
                       interferometry COW 1975 neutron gravity phase
                       Δφ=2πmgA/ħv, atom interferometers →D44; double-slit
                       complementarity, which-way, C60 interference,
                       decoherence →D25; scattering experiments overview;
                       precision tests g−2, Lamb shift, Bell tests →D25)
IN PROGRESS SECTIONS:  Part 9 §9.1 (atomic structure applications intro) — Part 8 COMPLETE
WORD COUNT:            This installment ~3,400; cumulative ~55,331
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: 2,981;
                       Inst-10: 2,357; Inst-11: 2,335; Inst-12: ~3,400)
WORKED EXAMPLES:       Worked Example 8.1: Compton 90° shift —
                       Δλ=0.00243 nm, λ'=0.10243 nm (2.4% shift);
                       Worked Example 8.2: sodium photoelectric —
                       φ=2.28 eV, ν_0=5.51×10¹⁴ Hz, λ_0=544 nm threshold
FIGURES:               Fig 8.1 blackbody spectra + photoelectric + Compton
IMPORTANT CONCEPTS ESTABLISHED: Planck quantization E=hν; photon concept;
                       photoelectric threshold; Compton wavelength; atomic
                       spectral series; Franck–Hertz as direct level
                       measurement; Rydberg formula derived from QM
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15 (photodetectors),
                       PHYS-D18/D19 (atomic/molecular spectra), PHYS-D21
                       (QED, photon field), PHYS-D22 (nuclear spectroscopy),
                       PHYS-D24 (single-photon detectors), PHYS-D25
                       (interpretation), PHYS-D44 (precision spectroscopy),
                       PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned Part 8 in Inst-20; actual Inst-12–14)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-13.md — Part 9 §9.1–9.5:
                       applications and technology — atomic structure intro
                       (central-field, screening →D18), molecular/chemical
                       (Born–Oppenheimer →D19), materials/condensed matter
                       (band theory →D26–D30), lasers/quantum optics
                       (two-level →D15), detection/sensing/computation
                       (→D22/23/24/42); then Part 10 §10.1 group-theoretic
                       formulation (Wigner theorem, SU(2) double cover,
                       selection rules) if scope permits.
```
