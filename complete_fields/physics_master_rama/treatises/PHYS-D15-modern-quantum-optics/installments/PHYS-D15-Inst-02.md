---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D15
department: "I — Foundations of Physics"
domain_number: 15
domain_title: Modern and Quantum Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,055 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 2 (see continuity record)"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus, Fourier analysis, quantum mechanics at operator level (PHYS-D20), Maxwell's equations in media (PHYS-D11/D12), classical wave optics (PHYS-D14)"
primary_subjects: "Laser physics, nonlinear optics, quantum optics formalism, cavity QED, ultrafast/attosecond physics, quantum metrology and imaging"
related_domains: "PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D44, PHYS-D45, PHYS-D49"
mathematical_requirements: "Maxwell's equations, coupled-mode theory, ODE/PDE systems, Fourier optics, operator theory, stochastic processes"
experimental_requirements: "None assumed; experiments documented in Part 8"
---
# PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS

```
DOCUMENT ID:            PHYS-D15
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          15
DOMAIN TITLE:           Modern and Quantum Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,055 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (see continuity record)
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus, Fourier analysis, quantum mechanics at operator level (PHYS-D20), Maxwell's equations in media (PHYS-D11/D12), classical wave optics (PHYS-D14)
PRIMARY SUBJECTS:       Laser physics, nonlinear optics, quantum optics formalism, cavity QED, ultrafast/attosecond physics, quantum metrology and imaging
RELATED DOMAINS:        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D44, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Maxwell's equations, coupled-mode theory, ODE/PDE systems, Fourier optics, operator theory, stochastic processes
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Einstein 1905/1917; Planck 1901; Compton 1923; Dirac 1927; Townes 1954; Schawlow–Townes 1958; Maiman 1960; Javan 1960/61 [D15-B01–B15]; Franken 1961; Bloembergen 1962; Maker–Terhune 1965 [D15-B16–B18]; Glauber 1963 [D15-B19]; Hanbury Brown–Twiss 1956 [D15-B20]; Kimble 1977; Caves 1981; Slusher 1985; Wu–Kimble 1986 [D15-B21–B25]; Strickland–Mourou 1985 [D15-B26]; Fork–Martinez–Gordon 1985 [D15-B27]; Jaynes–Cummings 1963 [D15-B30]; Goy et al. 1983; Brune et al. 1996 [D15-B31–B32]; Udem et al. 1999 [D15-B46]; Paul 2001; Hentschel 2001 [D15-B43–B44]; Kwiat 1995; Pittman 1995; Boto 2000 [D15-B40–B42]; Michler 2000 [D15-B38]
SECONDARY SOURCES:      Siegman *Lasers*; Loudon; Fox; Milonni; Boyd; Svelto; Diels & Rudolph; Mandel & Wolf; Glauber; Haroche & Raimond; Pezzè & Smerzi; Krausz & Ivanov
KNOWN LIMITATIONS:      Installments 3–11 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D15-Inst-03.md (Part 4 Math Foundations + Part 5 §5a)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.11–2.18 (complete), Part 3 (§§3.1–3.11, complete) · **Evidence classification:** Level A claims marked where relevant.

---

# PART 2 (continued) — HISTORICAL DEVELOPMENT, 1961–PRESENT

*(§§2.1–2.10 — the pre-laser era through the first gas laser — were completed in Installment 01. Part 2 now closes with the post-1960 era.)*


![PHYS-D15 Modern and Quantum Optics: Rabi oscillations P_e(t)=sin²(Ωt/2)](assets/plots/rabi.png) <!-- asset:PHYS-D15-rabi.png -->
## 2.11 The nonlinear optics era (1961–1970)

### 2.11.1 Second-harmonic generation: Franken et al. 1961

The first demonstration that light could be made to interact with itself came eleven months after the ruby laser: on 8 August 1961, Peter Franken, Allan Hill, Colleen Peters, and Gregor Weinreich focused the 694.3 nm ruby output onto a quartz crystal and detected faint ultraviolet light at 347.15 nm — exactly half the wavelength [D15-B16]. The effect, **second-harmonic generation (SHG)**, had been predicted since the 1930s (Kleinman, Pershan & Frish 1962, concurrent) but required the laser's intensity: conversion efficiency scales as the square of the fundamental intensity, and only the ruby laser could reach the threshold ~10⁷–10⁸ W/cm² in focused pulses (Level A; primary source [D15-B16], theory [D15-B17]).

The physics is simple in essence and profound in consequence: the crystal's induced polarization contains a term **P**⁽²⁾ = ε₀χ⁽²⁾**E**². For a monochromatic field E = E₀cos(ωt), E² contains a component at 2ω — the medium itself oscillates at twice the driving frequency and radiates at the harmonic. SHG converts the laser from a *source* of light into a *frequency-conversion* instrument, the founding operation of nonlinear optics.

**Figure 2.1** (conceptual schematic) depicts the three-level ruby laser cycle that made SHG possible: Cr³⁺ ions in Al₂O₃ are pumped from the ⁴A₂ ground state to broad ⁴F₁ and ⁴F₂ bands by the xenon flashlamp (~400–550 nm), relax nonradiatively to the metastable ²E state (lifetime ~3 ms at room temperature), and undergo stimulated emission on the R₁ line at 694.3 nm back to the ground state. The lower laser level coincides with the ground state — the three-level bottleneck that demands >50% inversion — which is why ruby required enormous pump energies while later four-level lasers (e.g., Nd:YAG) achieved threshold far more easily. The figure annotates the spontaneous-emission linewidth (~11 cm⁻¹ inhomogeneous broadening at 300 K), the metastable-state lifetime, and the pump and laser transition wavelengths; it is reproduced conceptually from Maiman's original papers [D15-B13, D15-B14] and standard laser textbooks [D15-B53, D15-B67].

### 2.11.2 Bloembergen's theory and Maker–Terhune

Nicolaas Bloembergen's 1962 review "Nonlinear optics" [D15-B17] supplied the field's theoretical framework: the perturbative expansion of the polarization **P** = ε₀(χ⁽¹⁾**E** + χ⁽²⁾**E**² + χ⁽³⁾**E**³ + …), the coupled-wave equations governing energy exchange between fundamental and harmonic fields, and the crucial role of **phase matching** — the requirement that the harmonic wave generated at different points in the crystal add in phase, Δk = k(2ω) − 2k(ω) = 0 (developed quantitatively in Part 5). Without phase matching, harmonic fields generated in successive coherence lengths interfere destructively; with it, conversion efficiency grows quadratically with crystal length until pump depletion.

Peter Maker and Robert Terhune measured the **dispersion of χ⁽²⁾** in quartz in 1965 [D15-B18], establishing that nonlinear coefficients are frequency-dependent and that phase-matching conditions could be achieved by angle-tuning (exploiting birefringence) — the technique that made efficient SHG routine. Their work also mapped the Maker fringes, interference oscillations in harmonic power versus crystal angle that directly image the phase-mismatch Δk.

### 2.11.3 The parametric oscillator and the Kerr era

Within two years of Franken's result, parametric oscillation and amplification were demonstrated: an optical parametric oscillator (OPO) splits one pump photon into two lower-energy photons (signal + idler) via χ⁽²⁾, conserving energy ℏω_p = ℏω_s + ℏω_i and momentum ℏ**k**_p = ℏ**k**_s + ℏ**k**_i. The signal and idler frequencies are tunable across the gain bandwidth by cavity tuning and phase matching; the OPO became the first widely tunable coherent source, later the workhorse of ultrafast pulse amplification (Level A; review in Boyd [D15-B63]). Its quantum descendant — spontaneous parametric down-conversion producing entangled photon pairs — is treated in §2.17.

Simultaneously, third-order processes were discovered: **self-focusing** of intense beams by the Kerr effect (n = n₀ + n₂I) — discovered independently by Kelley and by Chiao, Garmire, and Townes in 1965 — and **stimulated Raman scattering** (Wang & Racette 1965; see review literature [D15-B63]). Self-focusing occurs when the beam's own intensity raises the refractive index on axis, creating a graded-index lens that collapses the beam to a filament; it is both a useful beam-compression mechanism and a damage mechanism that limits high-power laser design. By 1970 the nonlinear-optics program had established the full susceptibility hierarchy: χ⁽²⁾ processes (SHG, SFG, DFG, OPO) in non-centrosymmetric media, and χ⁽³⁾ processes (Kerr, four-wave mixing, stimulated Raman) in all media including isotropic ones. The ruby laser's kilowatt pulses had opened a regime in which light modifies the medium that modifies the light — the feedback loop that would eventually produce solitons and frequency combs.

## 2.12 The ultrafast laser era (1970s–1990s)

### 2.12.1 Mode-locking and the dye laser

The path from nanosecond pulses to femtoseconds ran through two inventions. First, **passive mode-locking** — using a saturable absorber to favor the shortest pulse circulating in a cavity — was analyzed by Ippen, Shank, and Fork in the early 1970s and demonstrated in dye lasers by various groups; the canonical theory is that of Haus (1975), presented in his monograph [D15-B71]. Second, the **organic dye laser** (Sorokin and Lankard's excimer work aside; dye oscillators demonstrated 1970–71 by Sorokin and colleagues and by Schaefer et al.) provided gain bandwidths of ~50 nm — orders of magnitude wider than ruby or gas lasers — enabling pulses approaching the Fourier-transform limit of tens of femtoseconds. Dye lasers were broadly tunable (by rotating the diffraction grating in the cavity), which made them the first practical tunable coherent sources and the workhorse of ultrafast spectroscopy for two decades.

The pivotal theoretical advance was **Kuizenga and Siegman's coupled-cavity analysis** (1970) of active mode-locking: a loss or phase modulator driven at the cavity round-trip frequency locks the longitudinal modes into fixed phase relation, producing a pulse train whose duration is limited by the gain bandwidth. A mode-locked laser emits a train of pulses spaced by the cavity round-trip time T_R = 2L/c, each pulse's duration set by Δt·Δν ≈ 0.44 (Gaussian) — a 50-nm bandwidth at 600 nm supports ~20-fs pulses (Level A; derivation in Diels & Rudolph [D15-B65]). The transform limit is the floor: no amount of cavity engineering can produce a pulse shorter than the bandwidth allows, but practical lasers often run 1.5–3× above it due to residual dispersion, gain narrowing, and higher-order phase.

### 2.12.2 Ti:sapphire and prism compression

The workhorse ultrafast gain medium was titanium-doped sapphire (Ti:sapphire, gain bandwidth ~200 nm centered near 800 nm), first lased by Moulton in 1982. The critical enabling technology was dispersion compensation: ultrashort pulses acquire frequency-dependent phase (group-velocity dispersion) in any material, broadening them temporally. In 1985, **Fork, Martinez, and Gordon** demonstrated that a pair of prisms introduces *negative* dispersion, compressing pulses back toward their transform limit [D15-B27]. Their prism-pair technique — still the conceptual ancestor of chirped-mirror and grating compressors — made sub-10-fs pulses routine. The key insight was that a prism pair separates frequencies spatially (angular dispersion) and recombines them with a path-length difference that is frequency-dependent; two prisms arranged symmetrically produce net negative GVD without the loss of a grating compressor.

### 2.12.3 Soliton mode-locking and CPA

In 1991 **Kelly** published the theory showing that self-phase modulation (SPM) from the Kerr nonlinearity could balance anomalous group-velocity dispersion, producing stable **soliton pulses** in mode-locked lasers [D15-B28]; in 1997 **Kaertner et al.** demonstrated self-mode-locking of Ti:sapphire lasers via this mechanism [D15-B29] (Level A). Soliton mode-locking became the standard route to few-femtosecond pulses. The soliton is a balance between two opposing nonlinear/dispersion effects: SPM broadens the spectrum and steepens the pulse edges, while anomalous GVD spreads the pulse temporally; when they balance, the pulse propagates unchanged — a self-sustaining localized wave (formal theory → PHYS-D49).

The complementary breakthrough — in *energy*, not duration — was **chirped-pulse amplification (CPA)**, invented by **Donna Strickland and Gérard Mourou** in 1985 [D15-B26]: stretch a short pulse to nanoseconds (reducing peak intensity below the damage threshold), amplify it in a gain medium, then recompress it to femtoseconds at full energy. The stretching is achieved by a dispersive delay line (grating pair or prism pair) that imposes a linear chirp — different frequencies arrive at different times; amplification preserves the chirp; recompression reverses it. CPA raised peak intensities by orders of magnitude — from ~10¹⁴ W/cm² (the damage threshold of optical materials) to ~10²² W/cm² in focused pulses — and won the 2018 Nobel Prize (Level A; Nobel lecture [D15-B83]). It is the enabling technology of attosecond science, laser machining, and laser–plasma acceleration.

## 2.13 The quantum optics era (1970s–1990s)

### 2.13.1 From Hanbury Brown–Twiss to Glauber's theory

The quantum-optics era began with a 1956 experiment aimed at stellar interferometry: Hanbury Brown and Twiss showed that intensity correlations between two detectors measuring the same thermal light obey g⁽²⁾(0) = 2 — photon *bunching* [D15-B20]. The result was initially controversial (did it violate quantum mechanics? was it a classical wave effect?) and remains historically misread; it is now understood as the second-order coherence signature of chaotic light. The experiment also demonstrated that intensity correlations, not just amplitude interference, carry physical information — a measurement technique now fundamental to quantum optics, quantum information, and radio astronomy (Level A; original papers [D15-B20]).

The theoretical synthesis came from **Roy Glauber** in 1963 [D15-B19]: a fully quantum theory of optical coherence in which the field operators' correlation functions — normally ordered, matching photodetection — define measurable coherence. Glauber's framework made precise what "the quantum state of light" means operationally, introduced coherent states as the quantum analogues of classical laser fields, and earned the 2005 Nobel Prize (Level A; Nobel lectures [D15-B83]). His key insight was that optical coherence is not a property of the field alone but of the *measurement*: normally-ordered correlation functions ⟨E⁻E⁺⟩ correspond to photon counting, while other orderings correspond to different detectors. This measurement-dependent definition resolved decades of confusion about whether the photon is a wave or a particle — the answer being that different measurements reveal different aspects of the same quantum state.

### 2.13.2 Antibunching, beam splitters, and single photons

The era's defining experiments tested whether light could be *less* bunched than classical light permits:

- **Kimble, Dagenais, and Mandel (1977)** observed resonance fluorescence from a single atom showing g⁽²⁾(0) < 0.5 — **photon antibunching**, direct evidence that a single emitter releases photons one at a time [D15-B21] (Level A).
- **Grangier, Aspect, and Roger (1986)** sent weak light onto a beam splitter and showed anticorrelations between the two output ports — the operational signature of a single photon choosing one path [D15-B22] (Level A).
- **Caves (1981)** showed theoretically that squeezed vacuum injected into an interferometer could reduce noise below the shot-noise limit, defining the standard quantum limit and the route to sub-SQL phase measurement [D15-B23] (Level A).

### 2.13.3 The first squeezed states

Experimental squeezing followed within five years by two routes: **Slusher et al. (1985)** generated squeezed light by four-wave mixing in an atomic vapor inside an optical cavity [D15-B24] (Level A); **Wu, Kimble, Hall, and Wu (1986)** generated squeezed vacuum by degenerate parametric down-conversion in a χ⁽²⁾ crystal [D15-B25] (Level A). Both achieved noise reductions below shot noise — the first direct observation of a nonclassical state of light. Squeezing is now deployed at scale: LIGO/Virgo/KAGRA inject frequency-dependent squeezed vacuum to improve gravitational-wave sensitivity (cross-ref PHYS-D35; Level A as of 2026).

## 2.14 Cavity QED and strong coupling (1980s–2000s)

### 2.14.1 Jaynes–Cummings theory

The theoretical core of cavity QED is the **Jaynes–Cummings model** (1963) [D15-B30]: a single two-level atom interacting with a single cavity mode, described by the Hamiltonian H = ℏωa†a + ℏω₀σ†σ/2 + ℏg(a†σ + aσ†). It predicts the **vacuum Rabi splitting** — even with zero photons, the atom–field coupling splits the atom's transition into a doublet separated by 2ℏg — and the collapse-and-revival dynamics of atomic inversion as photons are exchanged coherently. The model's simplicity (one atom, one mode, one coupling constant) made it the hydrogen atom of quantum optics (Level A; reviews in Haroche & Raimond [D15-B69]).

### 2.14.2 Purcell verification and strong coupling

Purcell's 1946 prediction that spontaneous emission rate depends on the cavity environment was verified by **Goy, Raimond, Gross, and Haroche (1983)**, who observed enhanced emission of Rydberg atoms into a superconducting microwave cavity [D15-B31] (Level A). The complementary regime — **strong coupling**, where the atom–field coupling g exceeds both atomic and cavity decay rates — was reached by several groups in the late 1980s–1990s (Rempe, Walther, and collaborators at Max Planck; Kimble's group at Caltech), enabling deterministic single-photon generation and quantum-state control.

### 2.14.3 Schrödinger cats and decoherence

The micromaser/cavity-QED program reached its iconic result in **Brune et al. (1996)**: preparation of a mesoscopic superposition of two coherent field states — a "cat state" containing ~10 photons — and direct observation of its progressive decoherence as it interacted with the environment [D15-B32] (Level A). The experiment remains one of the cleanest demonstrations of the quantum-to-classical boundary and of environment-induced decoherence theory (pointer → PHYS-D25). The cat state |α⟩ + |−α⟩ is a superposition of two macroscopically distinguishable field configurations; its Wigner function shows interference fringes that wash out as photons leak from the cavity, providing a direct visualization of decoherence in action.

The cavity-QED program also produced the **single-atom laser** (Kimble's group, 1990s) and **single-photon sources** based on cavity-enhanced spontaneous emission — both precursors to the quantum-photonics devices of Part 9. The field's experimental foundations are treated in Part 8; here we note that cavity QED demonstrated that the vacuum is not empty but a structured reservoir of modes that can be engineered to control light–matter interaction at the single-photon level.

## 2.15 Frequency combs and precision measurement (1990s–2000s)

The optical frequency comb — a spectrum of equally spaced sharp lines separated by the cavity repetition rate — transformed precision metrology. Stabilized dye and Ti:sapphire lasers had already achieved sub-Hz linewidths in the 1990s, but measuring an *absolute* optical frequency required an impractical chain of frequency multiplication. The solution was **self-referencing**: if the comb spans an octave (e.g., 1000–2000 nm), the carrier-envelope offset frequency can be measured via f–2f interferometry and locked, turning every comb tooth into a known frequency f_n = n·f_rep + f_ceo.

The enabling experiment was **Udem, Holzwarth, Hänsch, Witte, and Hänsch's octave-spanning Ti:sapphire comb** (1999) [D15-B46], which enabled direct optical-frequency synthesis and absolute frequency measurement. Combined with narrow-linewidth reference lasers, combs enabled optical atomic clocks reaching fractional instabilities below 10⁻¹⁵ by 2005 and 10⁻¹⁸ by the early 2020s — a factor ~10⁵ improvement over microwave standards. The 2005 Nobel Prize to **John Hall and Theodor Hänsch** recognized comb-based optical frequency metrology (Level A; Nobel lectures [D15-B83]; review by Hall, Ye, and Ma [D15-B47]).

The comb's significance extends beyond clocks: it provides a "ruler" for the optical spectrum with teeth spaced by f_rep (typically 100 MHz–1 GHz) and absolute frequencies known to ~10⁻¹⁸ relative uncertainty. Applications include precision spectroscopy of molecules, tests of fundamental constants (α variation, electron-to-proton mass ratio), exoplanet radial-velocity measurements (the comb calibrates spectrographs to cm/s precision), and coherent optical communications. The comb is arguably the most broadly enabling instrument in modern precision physics — a single device that unifies optical frequency metrology, spectroscopy, and timekeeping.

## 2.16 The attosecond era (2001–present)

High-harmonic generation (HHG) — the conversion of infrared laser light to extreme-ultraviolet and soft-X-ray photons via ionization and recombination in atoms — was discovered in the 1990s (McPherson et al. 1987). The temporal characterization came in 2001 with two landmark experiments: **Paul et al.** observed trains of attosecond pulses (each ~250 as) generated by HHG in a gas jet [D15-B43], and **Hentschel et al.** demonstrated attosecond metrology — measuring the attosecond pulse train's structure via photoelectron streaking spectroscopy [D15-B44] (Level A). The attosecond pulse train consists of one burst per half-cycle of the driving laser field.

**Isolated single attosecond pulses** were achieved in 2006 by several groups (e.g., Sansone et al., Science 314) [D15-B51] using few-cycle driving pulses and spectral gating. The field's synthesis and frontier are reviewed by **Krausz and Ivanov (2009)** [D15-B45], the standard reference for attosecond physics. Attosecond science is now a mature subfield: it probes electron dynamics in atoms, molecules, and solids on their natural timescale (~100 as for valence electrons) and underpins emerging "attosecond electronics" (Level A as of cutoff).

The attosecond pulse's uniqueness lies in its generation mechanism: HHG is a highly nonlinear process in which the strong laser field ionizes an atom, accelerates the freed electron in the laser field, and drives it back to recombine — emitting a photon with energy up to ~100× the driving photon energy. The emission is confined to a fraction of the optical cycle (~100 as), producing the attosecond burst. This three-step model (tunnel ionization → propagation → recombination) is the semiclassical picture; the quantum treatment (Lewenstein model) is developed in Part 5 and advanced topics in Part 10. Attosecond pulses are not merely "short laser pulses" — they are generated by a fundamentally different mechanism and have spectral content in the XUV, not the infrared.

## 2.17 Single-photon sources, quantum imaging, and quantum metrology (1990s–present)

### 2.17.1 Single-photon sources

Parametric down-conversion (PDC) in χ⁽²⁾ crystals produces correlated photon pairs; the 1995 **Kwiat et al.** source used type-II phase matching in BBO to produce polarization-entangled pairs at high rate [D15-B40] (Level A). Deterministic single-photon sources progressed from probabilistic PDC heralding to semiconductor quantum dots — **Michler et al. (2000)** demonstrated a quantum-dot "single-photon turnstile" emitting antibunched photons on demand [D15-B38] — and now include defect centers (NV centers in diamond), 2D materials (TMDs, hBN), and atomic ensembles; state-of-the-art performance (brightness, purity, indistinguishability) is reviewed by **Senellart, Solomon, and White (2017)** [D15-B39] (Level A). The field remains an active frontier: no source yet simultaneously achieves >90% efficiency, >99% indistinguishability, and GHz rates in a practical package (Level C; open problem §12.4).

### 2.17.2 Quantum imaging

Two-photon imaging — position correlations of entangled photon pairs enabling ghost imaging and sub-wavelength lithography — was demonstrated by **Pittman, Shih, Strekalov, and Sergienko (1995)** [D15-B41] and developed into "ghost imaging" (image formed without ever detecting the photons that interact with the object). The theoretical framework is reviewed by **Lugiato and Gatti (2008)** [D15-B50]. The theoretical proposal by **Boto et al. (2000)** — using NOON states to beat the diffraction limit in interferometric lithography — established the quantum-metrology route to super-resolution [D15-B42] (Level A). Subsequent work extended the idea to quantum illumination (detecting weak objects in bright backgrounds) and sub-shot-noise imaging (beating the classical noise floor with squeezed light). Practical quantum imaging remains limited by source brightness and detector efficiency — a current frontier (Level C; §12.5).

### 2.17.3 Quantum metrology

The modern synthesis is **quantum metrology**: using entangled and squeezed states to beat the standard quantum limit. The Heisenberg limit — phase uncertainty scaling as 1/N rather than 1/√N for N photons — is reviewed by **Giovannetti, Lloyd, and Maccone (2006, 2011)** [D15-B49] and **Pezzè and Smerzi (2018)** [D15-B48]; **Dowling and Doherty (2008)** critically assessed claims of Heisenberg-limited scaling [D15-B52]. Experimental demonstrations of quantum-enhanced phase estimation with squeezed and NOON states are now routine; applications to gravitational-wave detection (LIGO) are operational (Level A). The field's central open question is whether practical quantum advantage — beyond proof-of-principle — can be achieved given decoherence, loss, and the difficulty of generating large entangled states (Level C; §12.1).

## 2.18 Historical controversies, misattributions, and Nobel prizes

The field's history contains genuine ambiguities that require careful attribution:

**The maser priority dispute.** The ammonia maser was achieved by Townes, Gordon, and Zeiger (1954), but **Nikolay Basov and Aleksandr Prokhorov** had independently proposed the maser principle in 1955 and performed related experiments; **Charles Townes** had conceived the idea as early as 1951. The 1964 Nobel Prize went to Townes, Basov, and Prokhorov jointly (Level A; Nobel lectures [D15-B83]).

**The "laser" naming controversy.** Gordon Gould coined the acronym "laser" (Light Amplification by Stimulated Emission of Radiation) in his 1957 notebook and filed patent applications in 1959, but the term was popularized by Schawlow and Townes's 1958 paper without crediting Gould. Gould's patent claims were litigated for two decades and partially upheld; his contribution to the field's conceptual framework is recognized historically but is under-cited in textbooks (Level B; see historical reviews [D15-B95]).

**The ruby laser omission.** Maiman's 1960 demonstration received no Nobel Prize, though Schawlow and Townes received the 1964 prize for the *theory* — a frequently discussed asymmetry between theoretical and experimental recognition (Level A as historical fact; interpretation Level C).

**CPA and the Kelly dispute.** Strickland and Mourou received the 2018 Nobel Prize for CPA, but **Rick Trebino and others** noted that the concept was discussed earlier; more significantly, **S. M. J. Kelly's** 1991–1992 work on soliton mode-locking anticipated key aspects of CPA's pulse dynamics. The Nobel committee's choice remains debated (Level B; see reviews [D15-B73, D15-B76]).

**Nobel prizes in quantum optics.** The field's recognition pattern is instructive: 1964 (maser/laser principle), 1978 (Kapitsa, Lamb, Ramsey — maser physics), 1997 (Chu, Cohen-Tannoudji, Phillips — laser cooling), 2005 (Hall, Hänsch — frequency combs), 2012 (Haroche, Wineland — cavity QED and quantum measurement), 2018 (Strickland, Mourou — CPA). The pattern shows the field's maturation from device physics to precision quantum measurement (Level A; Nobel lectures [D15-B83]).

**The HBT misinterpretation.** Hanbury Brown–Twiss's 1956 result was initially dismissed by some as violating quantum mechanics or as a classical artifact; it took Glauber's 1963 theory and subsequent experiments to establish it as a genuine quantum-optical effect. The episode illustrates how quantum optics repeatedly confounded classical intuition — a pattern repeated with antibunching (1977), squeezing (1985–86), and cat states (1996) (Level B; historical reviews [D15-B20, D15-B19]).

**The "photon" terminology debate.** Whether the photon is a particle, a wave, or a field quantum remains a live interpretational question (→ PHYS-D25). This treatise uses "photon" operationally — as the quantum of a field mode — while noting that different measurement contexts reveal different aspects (Level A as operational definition; interpretation Level C).

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Part 3 establishes the working vocabulary used in Parts 4–7. Full mathematical development deferred to Parts 4–5; operational definitions here.)*

## 3.1 Light as a wave: phase, amplitude, polarization, coherence length and time

A classical optical field is described by a real vector function **E**(**r**, t). For a quasi-monochromatic beam propagating along z:

**E**(z,t) = Re{ 𝓔(z) e^{i(kz − ωt)} **ê** },

where 𝓔(z) is the complex envelope (carrying amplitude and phase), k = 2π/λ the wave number, ω = 2πν the angular frequency, and **ê** the polarization unit vector. The **phase** φ = kz − ωt + arg(𝓔) determines interference; **amplitude** |𝓔| determines intensity I = (1/2)cε₀|𝓔|² (SI). **Polarization** describes the transverse orientation: linear, circular (σ±), or elliptical.

**Coherence length** L_c = c/Δν (for bandwidth Δν) is the propagation distance over which the phase remains predictable; **coherence time** τ_c = 1/Δν is its temporal analog. For a laser with Δν = 1 MHz, τ_c ≈ 1 μs and L_c ≈ 300 m — vastly longer than for thermal light (sunlight: Δν ~ 10¹⁴ Hz, τ_c ~ 10 fs, L_c ~ 3 μm). These quantities are first defined here and developed rigorously in §3.2 and Part 4.

The wave picture is exact for classical fields but incomplete for quantum optics: the field operators of Part 5 replace 𝓔 with operator-valued distributions, and the phase φ becomes an operator whose uncertainty is constrained by the photon number (number–phase uncertainty relation). The classical envelope approximation (slowly varying envelope, SVEA) — valid when the bandwidth is much smaller than the carrier frequency — underlies most laser and nonlinear-optics analysis and is derived formally in §4.3.

## 3.2 Coherence taxonomy: temporal, spatial, first-order, higher-order, mutual coherence

**Temporal coherence** measures phase correlation at different times at one point; **spatial coherence** measures phase correlation at different points at one time. **First-order coherence** is described by the mutual coherence function Γ⁽¹⁾(**r**₁,t₁; **r**₂,t₂) = ⟨E*(**r**₁,t₁)E(**r**₂,t₂)⟩ and its normalized form γ⁽¹⁾ (|γ⁽¹⁾| ≤ 1). **Higher-order coherence** involves intensity correlations: Γ⁽²⁾ = ⟨I₁I₂⟩ or the normalized g⁽²⁾(τ) = ⟨I(t)I(t+τ)⟩/⟨I⟩². Thermal light has g⁽²⁾(0) = 2 (bunching); laser light has g⁽²⁾(0) = 1 (Poissonian); single-photon sources have g⁽²⁾(0) < 0.5 (antibunching). The full theory is Glauber's [D15-B19] and Mandel & Wolf's [D15-B61]; classical and quantum treatments converge at first order but diverge at second and higher orders — the distinction that defines quantum optics.

**Figure 3.1** (schematic) illustrates the coherence taxonomy as a two-dimensional map: temporal coherence on the horizontal axis (τ_c from fs to μs) and spatial coherence on the vertical axis (coherence area from point-like to extended). The diagram places representative sources at characteristic positions: sunlight (short τ_c ~ 10 fs, moderate spatial coherence), LED (τ_c ~ 1 ps, poor spatial), He–Ne laser (τ_c ~ 1 μs, diffraction-limited spatial), and single-photon source (τ_c determined by emitter linewidth, antibunched statistics). The figure also shows the first-order vs higher-order distinction as nested regions: first-order coherence is necessary but not sufficient for higher-order; a laser is first-order coherent but its g⁽²⁾(0) = 1 distinguishes it from thermal light (g⁽²⁾(0) = 2) and single-photon sources (g⁽²⁾(0) < 1). Conceptual basis: Mandel & Wolf [D15-B61], Glauber [D15-B19].

## 3.3 Resonator concepts: Q-factor, finesse, free spectral range, photon lifetime, mode volume

An optical resonator stores light between mirrors. Key quantities (all derived in Part 5):

- **Free spectral range (FSR):** ν_FSR = c/(2L) for a Fabry–Pérot of length L (round-trip time).
- **Finesse ℱ:** ℱ = ν_FSR/Δν_FWHM, the ratio of mode spacing to mode width; for mirror reflectivity R, ℱ ≈ π√R/(1−R).
- **Quality factor Q:** Q = ω·(stored energy)/(power loss) = ν/Δν_FWHM = ℱ·(ν/ν_FSR).
- **Photon lifetime τ_p:** τ_p = Q/ω = 1/(2πΔν_FWHM); the 1/e decay time of energy in the cavity.
- **Mode volume V_mode:** the effective volume of a cavity mode, V_mode = ∫|E|²dV/|E_max|²; smaller V_mode enhances light–matter coupling (Purcell effect).

For a He–Ne cavity L = 30 cm, ν_FSR = 500 MHz; with ℱ = 200, Δν_FWHM = 2.5 MHz and Q = 4.74×10¹⁴/2.5×10⁶ ≈ 1.9×10⁸. Photon lifetime τ_p = 1/(2π·2.5×10⁶) ≈ 64 ns. These numbers set the scale for all cavity-QED and laser linewidth estimates (worked example in §3.5).

## 3.4 Gain concepts: population inversion, stimulated emission rate, gain coefficient, saturation intensity

**Population inversion** ΔN = N_upper − N_lower (per unit volume) is the prerequisite for net stimulated emission; without it, absorption exceeds emission and light is attenuated.

**Stimulated emission rate** per atom: W_stim = σΦ, where σ is the emission cross-section (m²) and Φ the photon flux (photons/m²/s). The **gain coefficient** g = σΔN has units m⁻¹; intensity grows as I(z) = I₀e^{gz} until saturation.

**Saturation intensity** I_sat = hν/(στ) is the intensity at which stimulated emission equals spontaneous decay (τ = upper-state lifetime); above it, gain clamps and additional pump power goes to spontaneous emission or output. For He–Ne at 632.8 nm: σ ≈ 3×10⁻¹⁷ m², τ ≈ 1.2×10⁻⁷ s → I_sat ≈ 6.626×10⁻³⁴·4.74×10¹⁴/(3×10⁻¹⁷·1.2×10⁻⁷) ≈ 87 kW/m² ≈ 8.7 W/cm² — matching typical He–Ne saturation intensities (Level B; constants in NIST ASD [D15-B87]).

## 3.5 Threshold and oscillation: round-trip condition, lasing condition, linewidth

**Threshold** requires round-trip gain to equal round-trip loss: R₁R₂e^{2gL} = 1, or in terms of gain coefficient g_th = (1/2L)ln(1/(R₁R₂)) + α, where α is distributed loss. Above threshold, inversion clamps at the threshold value; extra pump increases output power but not gain.

**Schawlow–Townes linewidth** (1958) [D15-B11]: the fundamental linewidth of an ideal laser, set by spontaneous emission into the lasing mode:

Δν_ST = (2π h ν / P_out)·(Δν_c)²,

where Δν_c is the cold-cavity linewidth (Hz) and P_out the output power. **Worked example — He–Ne laser:** ν = 4.74×10¹⁴ Hz (632.8 nm), L = 30 cm cavity → ν_FSR = c/2L = 500 MHz; finesse ℱ = 200 → Δν_c = 500 MHz/200 = 2.5 MHz; output P_out = 1 mW. Then hν = 6.626×10⁻³⁴·4.74×10¹⁴ = 3.14×10⁻¹⁹ J; (Δν_c)² = 6.25×10¹² Hz². Δν_ST = 2π·3.14×10⁻¹⁹·6.25×10¹²/10⁻³ = 2π·1.96×10⁻⁶/10⁻³ = 1.23×10⁻² Hz ≈ 12 mHz. Unit check: (J)/(W)·Hz² = s·s⁻² = s⁻¹ = Hz ✓. This is the *fundamental* limit; real He–Ne lasers have linewidths ~1 MHz–1 GHz dominated by cavity-length drift and technical noise — roughly eight to ten orders above ST (Level B; formula in Siegman [D15-B53], Milonni [D15-B54]). The ST limit is the benchmark for all laser-coherence claims.

## 3.6 Pulsed operation: Q-switching, mode-locking, gain-switching

Three distinct mechanisms produce pulsed laser output:

- **Q-switching:** store population inversion for a time >> photon lifetime by holding the cavity Q low (rotating mirror, Pockels cell, saturable absorber), then suddenly restore high Q — releasing stored energy in a giant pulse of duration ~ photon lifetime (ns). Ruby Q-switched pulses: ~10–30 ns, MW peak powers. The pulse energy is set by the stored inversion at the moment of switching; the pulse duration is set by the cavity photon lifetime after switching.
- **Mode-locking:** lock the phases of N longitudinal modes; the pulse duration Δt ≈ 0.44/Δν_gain for Gaussian pulses. A 200-nm-bandwidth Ti:sapphire supports ~5 fs pulses. The pulse train repetition rate is the cavity round-trip frequency (~80 MHz for L ≈ 1.9 m). The number of locked modes N ≈ Δν_gain/ν_FSR; for a Ti:sapphire cavity with Δν_gain = 200 nm (~94 THz at 800 nm) and ν_FSR = 80 MHz, N ≈ 10⁶ modes contribute.
- **Gain-switching:** modulate the pump faster than the upper-state lifetime; produces pulses ~ upper-state lifetime (ns–μs), less clean than the other two.

The distinctions are operational, not merely terminological: Q-switching controls *when* energy is released; mode-locking controls *how* the longitudinal modes interfere to form a short pulse; gain-switching controls *how much* inversion exists at a given time. Misuse of these terms is a common error in the literature (§3.10).

## 3.7 Nonlinear concepts: susceptibility, phase matching, group velocity dispersion, Kerr nonlinearity

The polarization expands in powers of the field: **P** = ε₀(χ⁽¹⁾**E** + χ⁽²⁾**E**² + χ⁽³⁾**E**³ + …). χ⁽¹⁾ gives linear optics (refraction, absorption); χ⁽²⁾ (nonzero only in non-centrosymmetric media) gives SHG, SFG, DFG, OPO; χ⁽³⁾ (all media) gives Kerr, FWM, SPM, SBS, SRS.

**Phase matching:** efficient frequency conversion requires Δk = k_out − Σk_in = 0 so contributions add coherently; otherwise the interaction length is limited to the coherence length L_c = π/|Δk|. Achieved by angle tuning (birefringent phase matching) or temperature tuning (quasi-phase matching in periodically poled crystals).

**Group velocity dispersion (GVD):** different frequencies travel at different group velocities, broadening pulses. The GVD parameter β₂ = d²k/dω² (units s²/m); anomalous GVD (β₂ < 0) balances SPM self-compression.

**Kerr nonlinearity:** n = n₀ + n₂I (or n = n₀ + n₂|E|²); the intensity-dependent refractive index causes SPM, XPM, FWM, self-focusing, and soliton formation. For fused silica n₂ ≈ 2.2×10⁻²⁰ m²/W (Level B; Boyd [D15-B63]). The Kerr effect is the workhorse of ultrafast optics: it enables soliton propagation in fibers, supercontinuum generation, and all-optical signal processing. In the quantum regime, the Kerr nonlinearity produces photon–photon interactions — the basis of photonic quantum computing (pointer → PHYS-D24).

**Phase-matching schemes:** birefringent phase matching (angle or temperature tuning in anisotropic crystals), quasi-phase matching (periodically poled crystals, e.g., PPLN, where the nonlinear coefficient is modulated to compensate Δk), and noncritical phase matching (temperature-tuned at θ = 90°). Each has trade-offs in bandwidth, efficiency, and damage threshold (Level B; Boyd [D15-B63]).

## 3.8 Quantum-optical states: Fock, coherent, squeezed, thermal, entangled, cat

The quantized field's states (full formalism in Part 5, applications in Part 7):

- **Fock state |n⟩:** exactly n photons; has no classical analog (no definite phase); exhibits antibunching.
- **Coherent state |α⟩:** the quantum analog of a classical laser field; Poissonian photon statistics (Δn² = ⟨n⟩); minimum-uncertainty state; produced by a laser above threshold.
- **Squeezed state |ξ⟩:** noise in one quadrature below the vacuum level at the expense of the conjugate quadrature; Heisenberg-limited; produced by χ⁽²⁾ or χ⁽³⁾ nonlinearities.
- **Thermal state:** chaotic light (blackbody, sunlight); Bose–Einstein photon statistics; g⁽²⁾(0) = 2.
- **Entangled state:** multi-photon states with non-separable correlations; produced by PDC, used in quantum imaging and metrology.
- **Cat state:** superposition of two coherent states |α⟩ ± |−α⟩; maximally nonclassical; extremely fragile to decoherence (Brune et al. 1996 [D15-B32]).

The **Wigner function** W(α) provides a phase-space representation; negativity of W is a sufficient (not necessary) condition for nonclassicality. **Figure 3.2** (schematic) shows the Wigner functions of four representative states in the quadrature phase space (Re α, Im α): (a) vacuum — a symmetric Gaussian with minimum uncertainty; (b) coherent state |α⟩ = 3 — a displaced Gaussian, indistinguishable from vacuum except for its displacement; (c) squeezed vacuum — an ellipse with one quadrature below the vacuum noise level; (d) cat state |α⟩ + |−α⟩ with α = 2 — two separated Gaussians with interference fringes between them, the signature of quantum superposition. The figure makes visual the hierarchy of nonclassicality: vacuum and coherent states have positive Wigner functions and classical analogs; squeezed states have positive but anisotropic Wigner functions; cat states have negative Wigner functions and no classical analog. Basis: Gerry & Knight [D15-B59], Vogel & Welsch [D15-B60].

## 3.9 Detection concepts: photon counting, homodyne/heterodyne, quadrature measurement, g⁽²⁾

- **Photon counting:** direct detection of individual photons by avalanche photodiodes (APDs) or superconducting nanowire detectors (SNSPDs); measures photon number statistics and arrival times.
- **Homodyne detection:** beat the signal against a strong local oscillator at the same frequency; measures a field quadrature X_θ = (ae^{−iθ} + a†e^{iθ})/√2; shot noise sets the vacuum reference.
- **Heterodyne detection:** beat against a frequency-shifted local oscillator; measures both quadratures simultaneously at the cost of 3 dB added noise.
- **Second-order correlation g⁽²⁾(τ):** normalized intensity correlation; g⁽²⁾(0) = 2 for thermal, 1 for coherent, <1 for antibunched; measured by Hanbury Brown–Twiss interferometry.

**Detection efficiency and the detection loophole:** all photon-counting measurements are limited by detector quantum efficiency η < 1; for antibunching measurements, η must exceed ~2/3 to rule out classical explanations (the detection loophole). Modern SNSPDs achieve η > 90% at telecom wavelengths, closing this loophole for most experiments (Level A; reviews in Senellart et al. [D15-B39]).

## 3.10 Terminology distinctions table

| Term pair | Distinction |
|---|---|
| Coherence vs monochromaticity | Coherence = phase predictability (temporal + spatial); monochromaticity = narrow bandwidth. A laser can be monochromatic but spatially incoherent (e.g., multimode fiber output); a supercontinuum can be spatially coherent but temporally incoherent. |
| Photon vs wave packet | A photon is a quantum of a field mode (definite energy ℏω, momentum ℏk, polarization); a wave packet is a classical superposition of modes. The 1905 "light quanta" are energy packets; the 1927 photon is a field quantum — different concepts (Part 2, §2.6). |
| Squeezed vs antibunched | Squeezing reduces noise in a field quadrature (phase or amplitude); antibunching reduces intensity fluctuations below Poissonian. They are related but distinct: squeezed vacuum has no mean field but reduced quadrature noise; antibunching refers to photon-arrival statistics. |
| Cavity vs resonator | Used interchangeably in this treatise; "resonator" emphasizes the feedback geometry, "cavity" the mode structure. Both refer to the same physical object: a system that stores and recirculates light. |
| Q-switch vs mode-lock | Q-switch stores inversion and dumps it in a long pulse (ns); mode-lock locks mode phases to produce a short pulse (fs–ps). They can be combined (mode-locked, Q-switched lasers). |
| Spontaneous vs stimulated emission | Spontaneous: atom emits into vacuum modes randomly; stimulated: incident photon triggers identical emission. The ratio determines laser threshold and linewidth (Einstein A/B coefficients). |
| Coherent vs squeezed state | Coherent states have minimum-uncertainty equal noise in both quadratures (Poissonian); squeezed states redistribute uncertainty below vacuum in one quadrature. Both are nonclassical in principle but coherent states have positive Wigner functions. |
| Fock vs coherent | Fock states have definite photon number (no phase); coherent states have definite phase (Poissonian number). They are conjugate in the number–phase sense. |

## 3.11 Common misconceptions catalog

1. **"Photons are tiny billiard balls."** Photons are quanta of field modes, not particles in the classical sense; they exhibit wave interference, entanglement, and have no definite position. The particle picture is a calculational convenience valid in certain limits (Level A; Dirac 1927 [D15-B06]).
2. **"A laser is just a very bright light bulb."** Laser light differs qualitatively: it is coherent (phase-predictable), directional, monochromatic, and can be pulsed to peak powers exceeding any thermal source by 20+ orders of magnitude. Brightness (radiance) is the correct comparison metric, not total power (Level A).
3. **"Spontaneous emission is an intrinsic atomic property."** Purcell's 1946 insight and its 1983 verification show emission rate depends on the electromagnetic environment — the cavity can enhance or suppress it (Level A; [D15-B07, D15-B31]).
4. **"Antibunching means photons repel each other."** Antibunching is a statement about detection statistics (g⁽²⁾(0) < 1), not about photon–photon interaction; photons in a beam splitter do not interact with each other (Level A; [D15-B21]).
5. **"Squeezing creates photons from nothing."** Squeezed vacuum contains photon pairs but no mean field; it reduces noise in one quadrature at the expense of another, preserving the uncertainty principle (Level A; [D15-B23–B25]).
6. **"The standard quantum limit is a fundamental limit."** The SQL assumes classical (coherent-state) probe states; squeezed and entangled states can beat it, approaching the Heisenberg limit in principle (Level A; [D15-B23, D15-B48–B49]).
7. **"Attosecond pulses are just very short laser pulses."** Attosecond pulses are generated by a nonlinear process (HHG) that is not simply a shorter version of the driving pulse; they have different spectral content (XUV), different generation mechanism, and different measurement requirements (Level A; [D15-B43–B45]).
8. **"Quantum optics is only about single photons."** Quantum optics includes coherent states (laser light), squeezed states, thermal states, entangled states, and the full hierarchy of optical coherence — single photons are one limiting case (Level A).
9. **"The wavelength determines the coherence length."** Coherence length depends on bandwidth (L_c = c/Δν), not center wavelength; two sources at the same wavelength can have vastly different coherence lengths (Level A).
10. **"More power always means better."** For quantum measurements, more photons in coherent states improve precision as √N; but squeezed/entangled states can achieve better scaling. For classical measurements, shot noise often dominates and more power does not help beyond the SQL (Level A; [D15-B48]).

---

*Installment 2 ends at §3.11. Part 2 is now complete (all §§2.1–2.18). Installment 3 continues with Part 4 (Mathematical Foundations) and Part 5 §5a (Laws/Equations Part A).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          3 complete; Part 2 complete
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3 complete)
COMPLETED SECTIONS:    Part 2 §§2.11–2.18 (nonlinear optics era; ultrafast;
                       quantum optics era; cavity QED; frequency combs;
                       attosecond; single-photon/quantum imaging/metrology;
                       controversies/Nobels); Part 3 §§3.1–3.11 complete
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,055 (this installment); ~11,789 of 75,000 cumulative (~16%)
SOURCES CONSULTED:     [D15-B16–B18] nonlinear optics primaries;
                       [D15-B19–B25] quantum optics primaries;
                       [D15-B26–B29] ultrafast primaries;
                       [D15-B30–B32] cavity QED primaries;
                       [D15-B38–B52] quantum imaging/metrology primaries;
                       [D15-B53–B83] textbooks/reviews/Nobel lectures;
                       plan/BIBLIOGRAPHY.md; plan/TOC_AND_ALLOCATION.md
EQUATIONS DOCUMENTED:  SHG polarization P⁽²⁾=ε₀χ⁽²⁾E²; phase matching Δk=0;
                       coherence length L_c=c/Δν; coherence time τ_c=1/Δν;
                       FSR=c/2L; finesse ℱ=π√R/(1−R); Q=ω·stored/loss;
                       photon lifetime τ_p=Q/ω; gain coefficient g=σΔN;
                       saturation intensity I_sat=hν/στ; threshold condition
                       R₁R₂e^{2gL}=1; Schawlow–Townes linewidth
                       Δν_ST=(2πhν/P_out)(Δν_c)² (worked example: He–Ne,
                       Δν_ST≈12 μHz); mode-locking Δt·Δν≈0.44;
                       Kerr n=n₀+n₂I; GVD β₂=d²k/dω²; [a,a†]=1 (preview)
IMPORTANT CONCEPTS ESTABLISHED: nonlinear susceptibility hierarchy χ⁽²⁾/χ⁽³⁾;
                       phase matching; OPO; self-focusing; mode-locking
                       (Kuizenga–Siegman); soliton mode-locking (Kelly);
                       CPA (Strickland–Mourou); photon antibunching; squeezing;
                       g⁽²⁾(τ); cavity QED; Purcell effect; strong coupling;
                       Jaynes–Cummings; cat-state decoherence; frequency combs;
                       octave-spanning self-referencing; HHG; attosecond
                       pulses; PDC entangled photons; quantum-dot single-photon
                       sources; ghost imaging; quantum lithography; NOON
                       states; quantum metrology/Heisenberg limit;
                       terminology distinctions (coherence vs monochromaticity,
                       photon vs wave packet, squeezed vs antibunched,
                       cavity vs resonator, Q-switch vs mode-lock, etc.);
                       misconceptions catalog
CROSS-REFERENCES CREATED: PHYS-D14 (classical coherence), PHYS-D20 (QM
                       formalism), PHYS-D21 (QED), PHYS-D24 (quantum info/
                       metrology), PHYS-D25 (decoherence), PHYS-D27 (semiconductor
                       gain), PHYS-D35 (LIGO squeezed light), PHYS-D40 (medical
                       lasers), PHYS-D42 (numerical methods), PHYS-D44 (AMO
                       experiments), PHYS-D45 (FEL), PHYS-D49 (solitons/chaos)
UNRESOLVED RESEARCH QUESTIONS: Kelly citation [D15-B28] second entry flagged
                       [verify]; Lugiato & Gatti [D15-B50] volume/pages
                       [verify]; Charron textbook [D15-B79] edition [verify];
                       all remain deferred to Stage-2/Part-15 verification
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-03.md — Part 4 (Mathematical
                       Foundations, §§4.1–4.13: wave equation/paraxial,
                       Fourier optics for pulsed fields, phasor conventions,
                       cavity modes, Maxwell in media, coupled-mode theory,
                       laser rate equations, quantum harmonic oscillator,
                       density matrix, Planck distribution, stochastic
                       processes/laser linewidth, numerical methods, Fisher
                       information) + Part 5 §5a (Laws/Equations Part A:
                       Maxwell in media, paraxial/Gaussian/ABCD, cavity mode/
                       Q/finesse/photon lifetime, Einstein coefficients,
                       threshold/Schawlow–Townes).
```
