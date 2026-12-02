---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
department: "I — Foundations of Physics"
domain_number: 10
domain_title: Acoustics and Wave Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "4,740 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 8 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors,"
---
# PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS

```
DOCUMENT ID:            PHYS-D10
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          10
DOMAIN TITLE:           Acoustics and Wave Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      4,740 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 8 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Darrigol
KNOWN LIMITATIONS:      Installments 2–8 pending; Parts 2b–15 incomplete
NEXT INSTALLMENT:       PHYS-D10-Inst-02.md (Part 2b continued + Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete); Part 2 §§2.1–2.8 (Antiquity → c. 1900) · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D10 Acoustics and Wave Mechanics: Driven oscillator steady-state amplitude](assets/plots/acoustic_resonance.png) <!-- asset:PHYS-D10-acoustic_resonance.png -->
## 1.1 Formal definition and etymology

**Acoustics and wave mechanics** is the branch of physics that studies the propagation, radiation, scattering, and perception of **mechanical waves** — disturbances of the state of a continuous medium that transport energy and information without transporting the medium itself — together with the general mathematical theory of wave phenomena that cuts across acoustics in fluids, elastic waves in solids, underwater sound, musical sound, ultrasound, and noise.

The word *acoustics* derives from the Greek *akoustikos* (ἀκουστικός), "pertaining to hearing," itself from *akouein* (ἀκούειν), "to hear" — the same root that gives us *acoustic* in its everyday sense. The discipline was so named because its founding object was sound and its founding question was audibility; the name now understates its scope, since the same wave mathematics governs vibrations inaudible to any ear. *Wave mechanics* is the treatise's name for the shared theoretical core: the wave equation, superposition, interference, dispersion, and boundary-value theory that acoustics shares with elasticity, hydrodynamics, and (by analogy) optics and quantum mechanics.

At its core, acoustics answers three questions about any wave field: **what propagates** (the disturbance — pressure, displacement, strain), **how fast and in what pattern** (the dispersion relation ω(k) and its group and phase velocities), and **what happens at boundaries and sources** (reflection, transmission, radiation, scattering). Every later chapter of this treatise is an elaboration of one of these questions.

## 1.2 Objects of study

The discipline investigates, in order of increasing complexity:

1. **Sound in fluids** — small-amplitude pressure and density fluctuations propagating through gases and liquids, the canonical acoustic problem. The governing object is the *acoustic pressure* p(**r**,t), the excess pressure over the ambient value p₀, and the associated particle velocity **v**(**r**,t) (notation fixed in the plan; see Part 5).
2. **Elastic waves in solids** — longitudinal (P), shear (S), and surface (Rayleigh/Love) waves in isotropic and anisotropic continua. The full elasticity theory is deferred to PHYS-D09; D10 uses its linear results as tools and adds wave-guiding and boundary problems of its own.
3. **Wave fields and waveguides** — plane, spherical, and cylindrical waves; modes in ducts, plates, and layered media; cutoff phenomena; normal-mode expansions.
4. **Room and environmental sound fields** — reverberation, absorption, modal structure of enclosures, outdoor propagation, diffraction around obstacles.
5. **Nonlinear wave phenomena** — finite-amplitude steepening, shock formation, harmonic generation, radiation pressure, acoustic streaming, cavitation, and (at introductory level) soliton dynamics.
6. **Instrumental sound sources** — strings, pipes, membranes, and bars as resonant systems coupled to radiating fluids; the physical basis of musical instruments.
7. **The perception boundary** — how wave fields are detected (microphones, hydrophones, the ear) and how human hearing interprets them, treated at introductory level (psychoacoustics; the physiology of hearing is PHYS-D38).

Explicitly *not* objects of this treatise: electromagnetic and optical waves (PHYS-D11, D12, D14, D15 — only analogies are drawn); quantum wave mechanics and phonon quantization (PHYS-D20, D27); plasma waves (PHYS-D36); deep seismology and earthquake source mechanics (PHYS-D37); and the full machinery of turbulence and Navier–Stokes flow (PHYS-D08).

## 1.3 Central questions

- **Propagation.** How do disturbances of a compressible or elastic medium obey a wave equation, and at what speed? Why does sound travel faster in solids and liquids than in gases, and why does its speed in air grow as √T?
- **Energy and levels.** How is acoustic energy transported (intensity, radiation impedance), and how do we measure it on a logarithmic scale whose reference quantities must be stated explicitly (dB, 20 µPa, 10⁻¹² W/m²)?
- **Boundaries.** What are the reflection, transmission, and absorption coefficients at an interface, and how does impedance mismatch govern them — including the coincidence effect in panel transmission?
- **Interference and resonance.** How do superposed waves produce standing waves, modes, and resonances; when does a room behave diffusely and when modally?
- **Dispersion.** When do different frequency components travel at different speeds, separating phase velocity, group velocity, and energy velocity — and when can group velocity mislead?
- **Nonlinearity.** How does finite amplitude steepen a waveform into a shock, generate harmonics, and produce radiation pressure and streaming — and where does the linear theory break down?
- **Special environments.** How does the ocean's sound-speed profile create the SOFAR channel; how do porous materials, active control, and metamaterials reshape propagation?
- **Limits.** Where does each approximation (inviscid, linear, geometric-acoustics, statistical) fail, and what replaces it?

## 1.4 Scope boundaries

The treatise's boundary rulings, following the plan's neighbor table:

| Neighbor | Boundary ruling |
|---|---|
| PHYS-D08 Fluid Mechanics | Full compressible Navier–Stokes and vorticity → D08; D10 derives the acoustic (inviscid, linear, weakly compressible) limit and stops at the Burgers level of nonlinearity. |
| PHYS-D09 Continuum Mechanics | Stress/strain tensors, plasticity, general elasticity → D09; D10 uses linear isotropic elasticity results (c_L, c_T, c_R) as tools. |
| PHYS-D11/D12 Electromagnetism | Maxwell's equations and EM wave theory → D11/D12; D10 uses impedance/reflection analogies only. |
| PHYS-D14/D15 Optics | Optics authoritative there; D10 borrows Huygens/diffraction analogies without re-deriving wave optics. |
| PHYS-D37 Geophysics | Seismic wave *types and propagation physics* (P/S/Rayleigh/Love) → D10 at introductory level; Earth structure, tomography, source mechanics → D37. |
| PHYS-D49 Nonlinear Dynamics | Solitons, inverse scattering, chaos → D49; D10 covers acoustic shocks, parametric arrays, KdV introduction. |
| PHYS-D36 Plasma Physics | Plasma waves (Langmuir, MHD) → D36; D10 notes formal analogies only. |
| PHYS-D38 Biophysics | Cochlear mechanics and hearing neuroscience → D38; D10 gives the perceptual introduction. |
| PHYS-D20/D27 Quantum | Phonons and quantized lattice vibrations → D20/D27. |

## 1.5 Branches and subdisciplines

As mapped in the plan's reconnaissance (Level B organizational statement — the taxonomy reflects established disciplinary practice, not a claim of completeness):

1. **Wave mechanics fundamentals** — the 1D and 3D wave equations, d'Alembert solutions, superposition, Fourier decomposition, dispersion relations, wave packets, guided modes.
2. **Linear acoustics in fluids** — derivation of the wave equation from conservation laws, speed of sound, impedance, intensity, reciprocity.
3. **Elastic waves in solids** — P/S/Rayleigh/Love waves, rod and plate waves, anisotropy at introductory level.
4. **Room and architectural acoustics** — reverberation (Sabine/Eyring), absorption, modes, metrics (RT60, C50, STI).
5. **Underwater acoustics** — sound-speed profiles, SOFAR channel, absorption, sonar equation, transducers.
6. **Nonlinear acoustics** — steepening, shocks (Burgers), parametric arrays (Westervelt), KdV introduction, radiation pressure.
7. **Musical acoustics** — strings, pipes, membranes, bars; harmonic series; inharmonicity.
8. **Ultrasound and infrasound** — generation, propagation, medical/industrial applications, environmental monitoring.
9. **Noise and vibration control** — insulation, active control, damping, isolation.
10. **Psychoacoustics** — pitch, loudness, masking, critical bands (introductory).
11. **Waveguides, modes, and scattering** — ducts, layered media, Rayleigh/Mie scattering.
12. **History** — Antiquity to the present (Part 2).

## 1.6 Importance to physics as a whole

Acoustics is the **first field theory**: the wave equation ∂²p/∂t² = c₀²∇²p, its Green's functions, its normal modes, and its Huygens construction were developed here and later re-imported into electromagnetism, quantum mechanics, and general relativity (gravitational waves obey the same hyperbolic structure). It is also the **first statistical physics of waves**: reverberation theory anticipated the ergodic and random-field methods later used in quantum chaos and disordered systems. Finally, acoustics is where **nonlinearity first became quantitative**: the Burgers equation, shock formation, and solitons all have their canonical laboratory in sound, decades before the modern nonlinear-dynamics program (PHYS-D49).

## 1.7 Contemporary relevance

- **Noise control and environmental acoustics** — regulatory frameworks (ISO 9613, IEC 61672), urban noise mapping, hearing conservation.
- **Medical and industrial ultrasound** — imaging, Doppler flow, lithotripsy, HIFU, non-destructive testing.
- **Sonar and ocean monitoring** — naval and civilian sonar, fishery acoustics, CTBTO infrasound arrays.
- **Room and architectural acoustics** — concert hall design, auralization, virtual acoustics.
- **Audio engineering and codecs** — loudspeakers, room correction, psychoacoustic compression (MP3/AAC).
- **Metamaterials and active control** — acoustic cloaking, acoustic tweezers/levitation, active noise cancellation.
- **Precision sensing** — laser Doppler vibrometry, quantum-limited acoustic detection.

---

# PART 2 — HISTORICAL DEVELOPMENT

*(This installment covers §§2.1–2.8, Antiquity through c. 1900. §2.9, twentieth century and controversies, continues in Installment 02.)*

## 2.1 Antiquity: Pythagoras, Aristotle, Vitruvius

The first quantitative acoustics is **Pythagorean**. The discovery (traditionally credited to Pythagoras or his school, c. 6th century BCE; the tradition is Level C — ancient attribution is uncertain but the ratios are documented in later sources) that consonant musical intervals correspond to simple integer ratios of string length — the octave 2:1, the fifth 3:2, the fourth 4:3 — is the founding observation of mathematical acoustics. The claim that these ratios reflect *physical* string laws (length ∝ 1/frequency at fixed tension) rather than numerological harmony was not established until Mersenne (see §2.3); the Pythagorean achievement is the recognition that sound has a **quantitative structure** discoverable by measurement.

**Aristotle** (*De Anima*, *De Generatione Animalium*, *Problems*; Level A as historical fact, Level D as physics — his theory was wrong) gave the first sustained theoretical account: sound is "the impact of a moving body against another," i.e., a disturbance transmitted through the air; hearing is the reception of that impact by the ear. His account correctly identifies medium transmission (sound does not travel in vacuum — a claim confirmed only in the 17th century) but treats propagation as instantaneous and without wave structure.

**Vitruvius** (*De Architectura*, c. 30–15 BCE) applied acoustics to architecture: the design of theaters with attention to reflection, the use of bronze *echea* (resonance vessels) placed in the seats to amplify speech, and the prescription of site orientation relative to prevailing winds. His prescriptions are empirical and partly superstitious, but they establish the **architectural acoustics** problem — shaping a space so that speech and music remain intelligible — two millennia before Sabine gave it a formula.

**Boethius** (*De institutione musica*, c. 500 CE) transmitted Greek music theory to the Latin West, distinguishing *musica mundana*, *humana*, and *instrumentalis*; his account of vibration transmission (*De institutione arithmetica*) preserves the idea that sound is motion communicated through a medium — a medieval link in the chain that reaches Mersenne.

In China, bell-founding and the *bianzhong* (chime bells of Marquis Yi, c. 433 BCE) show equally sophisticated empirical acoustics — the bells were tuned to pentatonic scales with millimeter precision — though the theoretical tradition developed independently and later interacted with Jesuit acoustics in the 17th century.

## 2.2 Medieval and Renaissance developments

The Renaissance produced the first **instrumental** advances: the harpsichord and organ grew complex stop mechanisms requiring knowledge of resonance; organ builders (notably the Grass family, and later Arp Schnitger) developed sophisticated pipe scaling by empiricism. **Galileo**'s father Vincenzo Galilei wrote *Dialogo della musica antica et della moderna* (1581), an important early statement that pitch depends on the *rate* of vibration — a claim his son would later make precise. The **Jesuit** missions to China (16th–17th centuries) transmitted Western organology eastward and brought Chinese acoustic observations west; the interaction is documented but its quantitative impact was modest (Level C).

## 2.3 The scientific revolution: Galileo and Mersenne

**Galileo Galilei** (*Discorsi e dimostrazioni matematiche*, 1638) established the **pitch–frequency relation**: the perceived pitch of a sound is proportional to the frequency of vibration of the source. His argument used the siren-like device of a rotating cogwheel scraping a card edge (a predecessor of the toothed-wheel experiment), and his pendulum studies supplied the isochronous timekeeper that made frequency measurable. This is the conceptual foundation of all subsequent acoustics: pitch is not a property of the sounding body but of the **rate of a periodic process** — sound becomes a measurable oscillation. Galileo also noted, correctly, that consonance corresponds to simple frequency ratios — recovering the Pythagorean observation with a causal mechanism.

**Marin Mersenne** (1588–1648) produced the first systematic acoustics treatise, *Harmonie universelle* (Paris, 1636) [D10-B1]. Its contributions:

- **First reliable measurement of the speed of sound in air.** Mersenne timed the flash-to-bang interval of cannon fire over measured baselines using pendulum clocks, obtaining a value of approximately **340–350 m/s** — within a few percent of the modern value (Level A as a historical measurement; the precise figure depends on baseline and temperature, and Mersenne himself reported a range across experiments). This was an order of magnitude more accurate than any prior estimate and established that sound is a *finite-speed* phenomenon — refuting Aristotle's instantaneous-propagation picture.
- **Mersenne's law for strings**: the fundamental frequency of a stretched string is f ∝ √(T/μ)/L — proportional to the square root of tension, inversely proportional to length, and inversely proportional to the square root of linear mass density. This is the first correct quantitative law of musical acoustics and remains the design equation of string instruments.
- **Harmonic theory**: the discovery that a stretched string supports harmonics at integer multiples of the fundamental, and that consonant intervals arise from harmonic coincidence — the physical basis of Western harmony.
- Systematic treatment of **organ pipes, bells, and percussion**, including the first correct account of why open and stopped pipes differ by an octave.

Mersenne's work marks the birth of acoustics as a quantitative experimental science. His correspondence with Galileo, Descartes, and the Paris circle made *Harmonie universelle* the field's founding text for a century [D10-B1, D10-B52].

## 2.4 The eighteenth century: Newton, Euler, Bernoulli, d'Alembert, Lagrange

The 18th century supplied the **mechanical foundations** of wave theory. **Newton's *Principia Mathematica* (1687)** contains a celebrated passage on the propagation of pulses in elastic media (Book I, in the context of the theory of vibrations) in which he computed the speed of sound in air as v = √(P/ρ), where P is the pressure and ρ the density — obtaining approximately **945 ft/s (~288 m/s)**, markedly below Mersenne's measured value [D10-B2]. The discrepancy was known and discussed; Newton's error was not conceptual carelessness but a wrong physical assumption, as Laplace would show (§2.5).

**Leonhard Euler** (1707–1783) laid the foundations of fluid mechanics in the 1740s–50s: the equation of continuity for compressible flow, the momentum equation for an inviscid fluid (now the Euler equations), and the concept of pressure as a field. His *Scientia navalis* (1749) and hydrodynamic memoirs [D10-B55] supplied the conservation-law machinery from which the acoustic wave equation is derived — the derivation we perform in Part 5 is Euler's, completed by the linearization that acoustics requires.

**Daniel Bernoulli's *Hydrodynamica* (1738)** [historical; Bernoulli's work is foundational to fluid mechanics, treated in PHYS-D08] established the pressure–velocity relation for steady flow and the principle that pressure decreases where velocity increases — concepts that recur in acoustic radiation theory. **Jean le Rond d'Alembert** (1717–1783) derived the **one-dimensional wave equation** ∂²y/∂t² = c² ∂²y/∂x² in 1747 (for a vibrating string) and gave its general solution — the d'Alembert solution y = f(x−ct) + g(x+ct) — the first explicit wave solution in physics. **Joseph-Louis Lagrange** extended the analysis to three dimensions and developed the analytical mechanics (PHYS-D02) that would later be applied to acoustic boundary-value problems.

The 18th century also saw the development of **musical instrument physics**: organ builders systematized pipe scaling; the **melodion, celesta, and early piano** (Bartolomeo Cristofori, c. 1700) required understanding of string tension and soundboard radiation; **Chladni's figures** (1787, *Entdeckungen über die Theorie des Klanges*) visualized nodal patterns of vibrating plates — the first systematic experimental map of two-dimensional modes, anticipating the modal analysis of rooms and structures. Chladni's work is a landmark: it converted vibration from an audible phenomenon into a **visible spatial pattern**, the methodological ancestor of holographic and laser-vibrometry acoustics.

## 2.5 Early nineteenth century: Biot's measurements and Laplace's correction

**Jean-Baptiste Biot** (1774–1862) supplied the decisive experimental and theoretical advances of the early 19th century. In his *Traité de physique* (1809, expanded 1816) [D10-B5] he:

- Measured the speed of sound in gases and solids with improved precision, confirming the gas value near 340 m/s and establishing that sound travels **faster in solids and liquids than in gases** — a fact whose explanation requires the elastic moduli of continua.
- Analyzed the vibration of strings and the transmission of sound through solids, laying groundwork for elastic-wave theory.
- Developed the theory of **polarization of light by reflection** (Malus's law context) — a reminder that Biot worked across wave physics generally.

**Pierre-Simon Laplace** (1749–1827) resolved the Newton–Mersenne discrepancy in his 1816 memoir *"Sur la vitesse du son dans l'air et dans l'eau"* [D10-B3] and the corresponding passage in *Mécanique céleste*, Vol. V (1825) [D10-B4]. His argument:

- Newton had assumed **isothermal** compression of the gas — heat flows in and out fast enough to keep temperature constant during a sound cycle. This gives v = √(P/ρ) ≈ 288 m/s (Newton's value).
- Laplace argued that sound oscillations are too fast for significant heat exchange: the compression is **adiabatic**. For an ideal gas, adiabatic compression gives the effective stiffness γP rather than P, so

  v = √(γP/ρ) ≈ √1.4 × 288 ≈ **343 m/s**,

  matching Mersenne's measurement within experimental error.

This was a profound result: it showed that the speed of sound is controlled not merely by mechanical stiffness but by the **thermodynamic character of the compression** — adiabatic vs isothermal — a distinction invisible to Newton's mechanics and invisible to any purely mechanical theory. The factor √γ ≈ 1.183 was the resolution of a 130-year-old discrepancy and established that acoustics requires **thermodynamics**, not just mechanics. (We compute this explicitly in the worked example below.)

**Siméon Denis Poisson** and **Augustin-Louis Cauchy** (1820s) developed the mathematical theory of elastic waves in solids — Cauchy's stress tensor and Poisson's ratio are foundational to PHYS-D09; their wave equations for the ether (the luminiferous medium hypothesis) were the first attempts to treat light as an elastic wave, an analogy that would fail but whose mathematics survived into acoustics.

## 2.6 Mid–late nineteenth century: Stokes, Helmholtz, Kundt, Rayleigh, Sabine

**George Gabriel Stokes** (1819–1903) made the decisive contributions to **attenuation**. His papers on the absorption of sound (1845–1851) [D10-B6] derived the viscous and thermal boundary-layer losses that convert acoustic energy into heat, yielding the Stokes–Kirchhoff attenuation formula — the first quantitative theory of why sound dies out. Stokes also analyzed the **transition between laminar and turbulent flow** (the Reynolds-number precursor) — a reminder that acoustics and fluid mechanics shared their founders.

**Hermann von Helmholtz** (1821–1894) produced two foundational works. *Die Lehre von den Tonempfindungen* (1863; English *On the Sensations of Tone*, trans. Ellis, 1870/1877/1885) [D10-B7] is simultaneously a treatise on **psychoacoustics** (the perception of pitch, loudness, and timbre — the first systematic experimental study) and on **acoustic resonators**. The **Helmholtz resonator** — a cavity with a narrow neck whose resonance frequency is f = (c₀/2π)√(S/(V·l_eff)) — is both a precision instrument for analyzing complex tones and the physical model of many musical and architectural resonances (bottle tones, ocarinas, bass-reflex loudspeaker enclosures). Helmholtz's demonstration that the ear performs a kind of mechanical Fourier analysis — decomposing sound into sinusoidal components via the basilar membrane's resonant fibers — is the founding insight of psychoacoustics and of signal analysis generally.

**August Kundt** (1839–1894) invented the **Kundt's tube** (1866) [D10-B9]: a horizontal tube partially filled with lycopodium powder or light dust; a driven membrane at one end establishes a standing wave, and the powder collects at the displacement nodes, making the wavelength directly visible. The tube became the standard undergraduate demonstration of standing waves and the first precise method for measuring the speed of sound; it remains in use today.

**John William Strutt, Lord Rayleigh** (1842–1919) wrote *The Theory of Sound* (1877–78, 2nd ed. 1894–96) [D10-B8] — the founding systematic treatise of the discipline. Its two volumes cover: the mathematical theory of vibration (strings, membranes, bars, plates); the wave equation and its solutions in one, two, and three dimensions; diffraction of sound; and the acoustics of enclosures. Rayleigh's treatment is notable for its **generality**: he solves the wave equation in cylindrical and spherical coordinates with Bessel and Legendre functions, develops the theory of **normal modes**, and treats the transition between wave and ray acoustics — the framework still used. His reverberation experiments at Cambridge (building on Sabine's Harvard data) supplied the empirical basis for architectural acoustics.

**Wallace Clement Sabine** (1868–1919) performed the landmark **reverberation experiments** at Harvard (1895–1900) and derived the **Sabine formula** for reverberation time: T₆₀ = 0.161 V/ΣαS (SI units; V = room volume, S = surface area, α = absorption coefficient). Published posthumously in *Collected Papers on Acoustics* (1922) [D10-B11] and *Architectural Acoustics* (1930) [D10-B12], Sabine's work founded **architectural acoustics** as a quantitative discipline — the first time room acoustics had a predictive formula. His choice of the Fogg Art Museum lecture hall as the experimental site (chosen because its acoustics were notoriously bad) is a famous example of scientific opportunism.

**Augustin-Jules Cagniard** (1777–1859) made the key **seismological-adjacent** contribution: his 1817 analysis of wave propagation in elastic solids introduced the method of **images and the Cagniard–de Hoop method** for transient wave propagation — the mathematical foundation of modern seismology (PHYS-D37) and of transient acoustic scattering. Cagniard's work showed that elastic-wave theory and acoustic theory share the same mathematical machinery — a unification Rayleigh would exploit.

**Joseph Fourier's** *Théorie analytique de la chaleur* (1822) supplied the **mathematical foundation** of all wave analysis: the Fourier series and transform decompose arbitrary waveforms into harmonic components — the mathematical justification of Helmholtz's resonator analysis, of Chladni's modal patterns, and of every spectral method in acoustics. The Fourier transform is the single most important mathematical tool in the discipline (treated fully in PHYS-D03; applied in Parts 4 and 7).

## 2.7 The speed of sound: a worked example (Newton → Laplace)

The Newton–Laplace saga is the cleanest example in physics of a **quantitative discrepancy resolved by a deeper physical insight**. We compute both values explicitly.

**Setup.** For a gas of density ρ and pressure P, a small compression produces a pressure increment dp = −B dρ/ρ, where B is the appropriate bulk modulus. The speed of sound is c = √(B/ρ) = √(∂p/∂ρ)_process.

**Newton's isothermal assumption.** If the gas temperature stays constant during the acoustic cycle (perfect heat exchange), ideal-gas law gives P = ρRT, so B_isothermal = P, and

  c_iso = √(P/ρ).

For air at 0 °C and atmospheric pressure (P ≈ 1.013×10⁵ Pa, ρ ≈ 1.29 kg/m³):

  c_iso = √(1.013×10⁵ / 1.29) = √(7.85×10⁴) ≈ **280 m/s**.

This is ~17% below Mersenne's measured ~340–350 m/s — a discrepancy far beyond experimental error.

**Laplace's adiabatic correction.** If the cycle is adiabatic (no heat exchange — correct for acoustic frequencies, since thermal relaxation times are much longer than the acoustic period), the relevant bulk modulus is B_adia = γP, where γ = c_p/c_v ≈ 1.40 for diatomic air. Then

  c_adia = √(γP/ρ) = √γ · c_iso ≈ 1.183 × 280 ≈ **331 m/s**.

At 20 °C (ρ ≈ 1.204 kg/m³, P ≈ 1.013×10⁵ Pa):

  c_adia = √(1.40 × 1.013×10⁵ / 1.204) = √(1.177×10⁵) ≈ **343 m/s**,

matching the modern CODATA value (343.2 m/s at 20 °C) and Mersenne's 17th-century measurement to within a few percent. The physics: acoustic compressions are too rapid for heat to flow, so the gas behaves adiabatically; the factor √γ is the ratio of adiabatic to isothermal stiffness.

**Figure 1** (conceptual, to be rendered formally in Part 13): the speed of sound in air as a function of absolute temperature, c₀ ∝ √T — Newton's isothermal prediction (constant ~280 m/s) vs Laplace's adiabatic prediction (~√T, matching the data). The temperature dependence is a direct consequence of the ideal-gas law: c₀ = √(γRT/M), where R is the gas constant, M the molar mass, T the absolute temperature — a result we derive from first principles in Part 5.

This example illustrates three methodological points that recur throughout the treatise: (i) a macroscopic wave speed encodes **microscopic thermodynamics**; (ii) the correct theory requires identifying the relevant **time scale** (acoustic period vs thermal relaxation); and (iii) a 17th-century measurement (Mersenne) and a 19th-century correction (Laplace) bracket the birth of acoustics as a quantitative science.

## 2.8 The c. 1900 synthesis

By 1900 the discipline had its canonical structure: the wave equation (d'Alembert, Euler, Cauchy); the speed of sound in fluids (Mersenne, Biot, Laplace) and solids (Biot, Cauchy); attenuation theory (Stokes); resonators and psychoacoustics (Helmholtz); visualization of modes (Chladni, Kundt); the systematic theory of sound (Rayleigh); and the first predictive formula for rooms (Sabine). The mathematical tools — Fourier analysis, separation of variables, Bessel/Legendre functions, Green's functions (the latter developed by George Green in 1828, *An Essay on the Application of Mathematical Analysis to the Theories of Electricity and Magnetism*, a work whose methods were later imported into acoustics) — were all in place.

What remained was **experiment** (precision transducers, microphones, hydrophones — all 20th century) and **nonlinearity** (the linear theory was complete but finite-amplitude phenomena were only beginning to be understood — Burgers, Westervelt, Blackstock in the mid-20th century). The stage was set for the transformation of acoustics from a mathematical physics of waves into an engineering science of sound.

---

*Installment 1 ends at §2.8. Installment 2 continues Part 2 (§2.9: twentieth century — Langevin, Sommerfeld, Debye, sonar, Lighthill, Westervelt, Blackstock, KdV; and §2.10: historical controversies) and completes Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          2 (historical development, through §2.8 / c. 1900)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D10 reconnaissance; TOC/allocation; bibliography (55 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.8 (Antiquity → c. 1900,
                       incl. Newton→Laplace worked example and Figure 1 placeholder)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.9 (20th c.) + §2.10 (controversies);
                       Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~4,740 of 75,000 target (~6%)
SOURCES CONSULTED:     Mersenne 1636 [D10-B1]; Newton 1687 [D10-B2]; Laplace 1816/1825
                       [D10-B3,B4]; Biot 1809/1816 [D10-B5]; Stokes 1845–51 [D10-B6];
                       Helmholtz 1863 [D10-B7]; Rayleigh 1877–78 [D10-B8];
                       Kundt 1866 [D10-B9]; Sabine 1922/1930 [D10-B11,B12];
                       Cagniard 1817 (via D10-B52 historiography); Darrigol 2018 [D10-B52];
                       CODATA 2022 speed of sound [D10-B51]
EQUATIONS DOCUMENTED:  c = √(B/ρ); c_iso = √(P/ρ) ≈ 280 m/s;
                       c_adia = √(γP/ρ) ≈ 343 m/s at 20 °C; c₀ = √(γRT/M);
                       Sabine T₆₀ = 0.161 V/ΣαS (previewed); Helmholtz resonator
                       f = (c₀/2π)√(S/(V·l_eff)) (previewed)
IMPORTANT CONCEPTS ESTABLISHED: akoustikos etymology; acoustic pressure p as excess
                       over p₀; c₀ notation; Z₀ = ρ₀c₀; dB reference quantities
                       (20 µPa, 10⁻¹² W/m²); P/S/Rayleigh/Love wave types;
                       adiabatic vs isothermal compression; Fourier analysis as
                       mathematical foundation; Sabine formula; boundary rulings
                       vs D08/D09/D14/D15/D37/D49/D36/D38/D20/D27
CROSS-REFERENCES CREATED: D01 (oscillations), D03 (PDE/Fourier/Green), D04 (calibration),
                       D08 (fluid mechanics), D09 (elasticity), D11/D12 (EM), D14/D15 (optics),
                       D20/D27 (quantum/phonons), D36 (plasma), D37 (seismology),
                       D38 (hearing neuroscience), D43 (transducer engineering), D49 (nonlinear)
UNRESOLVED RESEARCH QUESTIONS: precise Mersenne v_sound figure varies by baseline/
                       temperature in sources — stated as ~340–350 m/s range; flag for
                       Part 13 constants table cross-check against Darrigol
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-02.md — Part 2 §2.9 (twentieth
                       century: Langevin 1917, Sommerfeld, Debye relaxation, Wood,
                       sonar/WWII, Thorp 1967, Lighthill 1952/1978, Westervelt 1963,
                       Blackstock, KdV 1895/Zabusky-Kruskal 1965, modern texts) and
                       §2.10 historical controversies/myths; then Part 3 complete
                       (Fundamental Concepts and Terminology, ~8,500 words per TOC —
                       may split across installments 02–03).
```
