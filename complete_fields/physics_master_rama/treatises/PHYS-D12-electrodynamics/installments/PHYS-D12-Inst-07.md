---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,750"
actual_word_count: "7,116 (this installment, wc -w; cumulative 51,683 in continuity record)"
completion_status: "IN PROGRESS — Installment 7"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,750
ACTUAL WORD COUNT:      7,116 (this installment, wc -w; cumulative 51,683 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 4–6 of this treatise (mathematical methods, governing equations, frameworks); Part 7 §§7.1–7.6 (phenomenology of single sources, antennas, guided waves, scattering, accelerated charges, medium radiation); Part 8 (measurement methods); Part 5 §5.9 approximation hierarchy
PRIMARY SUBJECTS       Completion of Part 7 phenomena: coherent/collective radiation (bunch form factors, superradiance, classical FEL), radiation pressure and field momentum in media, plasma-adjacent emission, relativistic beaming and retarded-time kinematics, frequency-domain vs time-domain descriptions, and the boundaries of classical electrodynamics; then Part 9 — applications: communications, radar/remote sensing, navigation, microwave technology, accelerators and light sources, industrial/medical-adjacent radiation, scientific instrumentation, and frontier applications (metamaterials, quantum sensing)
RELATED DOMAINS:        PHYS-D11, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D17, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D27, PHYS-D31, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Bunch form factors, aberration and Doppler transformations, Fourier bandwidth relations, Poynting-vector radiation pressure, thermal bremsstrahlung emissivity, radar equation, aperture synthesis Fourier relations (Parts 4–5, 7)
EXPERIMENTAL REQUIREMENTS: None assumed; this installment applies the measurement results documented in Part 8 to technology and draws on cited experimental literature
PRIMARY SOURCES        Madey theorem [B67]; Bonifacio–Pellegrini–Narducci high-gain FEL theory [B68]; Sokolov–Ternov quantum synchrotron radiation [B69]; LCLS first lasing [B18]; FEL review [B45]; facility documentation [B46, B47]; Čerenkov monograph [B40]; radiation-processes monograph [B36]; Landau–Lifshitz Continuous Media [B25] and Classical Theory of Fields [B26]; de Kronig dispersion relation [B70]; Jones–Richards radiation-pressure experiment [B66]; CODATA 2022 [B41]; PDG [B42]; NIST SI [B43]
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (70 verified entries, keys [D12-B01]–[D12-B70])
KNOWN LIMITATIONS:      Installments 8–10 pending; Parts 10–15 deferred; facility parameters (brightness, repetition rate, FEL pulse energy, laser intensity) are representative engineering values flagged Level B–C and must be verified against current facility documentation at use time; the Inst-06 continuity record's "§§7.7–7.14" pointer is realized here as TOC subsections §7.7–§7.12 (six remaining Part-7 topics); Abraham–Minkowski momentum remains unresolved (Level C/D) — full treatment deferred to Part 10–11
NEXT INSTALLMENT:       PHYS-D12-Inst-08.md (Part 10 all advanced topics §§10.1–10.10: radiation reaction, covariant theory, synchrotron/undulator details, coherent emission, Mie/physical optics, irregular waveguides, dispersive media, ultrafast radiation, inverse problems, computational electrodynamics; then Part 11 §§11.1–11.4 comparative analysis)
```

**Installment:** 07 · **Parts covered:** Part 7 §§7.7–7.12 (completing Part 7) and Part 9 §§9.1–9.6 · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# INLINE TABLE OF CONTENTS (this installment)

- **Part 7 — Physical Phenomena and Mechanisms (completed)**
  - 7.7 Coherent and collective radiation — 7.7.1 bunch radiation and the form factor; 7.7.2 superradiance and the classical free-electron laser
  - 7.8 Radiation pressure and momentum — 7.8.1 radiation pressure on absorbers and reflectors; 7.8.2 field momentum in media and the Abraham–Minkowski question
  - 7.9 Plasma-adjacent radiation — free-free, cyclotron, and synchrotron emission in ionized media
  - 7.10 Relativistic beaming and aberration — 7.10.1 headlight effect and Doppler factors; 7.10.2 retarded-time kinematics
  - 7.11 Frequency-domain vs time-domain — 7.11.1 monochromatic sources and phasors; 7.11.2 transient and pulse radiation
  - 7.12 Failure modes and limits — where classical electrodynamics fails and where it hands off
- **Part 9 — Applications and Technological Implementations**
  - 9.1 Communications and sensing — 9.1.1 wireless communication; 9.1.2 radar and remote sensing; 9.1.3 navigation and timing
  - 9.2 Microwave and guided-wave technology — 9.2.1 microwave circuits; 9.2.2 cavities and resonators in power devices
  - 9.3 Accelerator and light-source physics — 9.3.1 synchrotron light sources; 9.3.2 free-electron lasers; 9.3.3 accelerator diagnostics
  - 9.4 Industrial and medical-adjacent radiation — 9.4.1 non-destructive testing; 9.4.2 radiation sources in medicine
  - 9.5 Scientific instrumentation — 9.5.1 particle detectors; 9.5.2 radio astronomy
  - 9.6 Future applications — 9.6.1 metamaterials and transformation optics; 9.6.2 quantum sensing with classical EM

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (completion)

*(This installment finishes Part 7 with the collective, energetic, kinematic, and epistemic edges of classical radiation theory. §§7.7–7.12 address what happens when the single-particle picture of §§7.1–7.6 is generalized: many charges radiating coherently, fields exerting mechanical force, emission inside plasmas, ultrarelativistic geometry, aperiodic sources, and finally the limits where the classical theory itself must be handed off.)*

## 7.7 Coherent and collective radiation

### 7.7.1 Bunch radiation

Every result of §§7.1–7.6 was derived for one charge, one dipole, or one mode. Real sources contain ~10⁹–10¹¹ charges, and the question of how their radiation adds is the physics of *collective* emission. The far-zone field of N charges at positions **r**_j radiating is, by superposition,

**E**_rad ∝ Σ_j e^{i**k**·**r**_j} e^{−iωt_j} ,

so the radiated energy separates into an *incoherent* part, linear in N, and a *coherent* part governed by the **bunch form factor**

F(ω) = (1/N) Σ_j e^{iωt_j} ,

with total power P(ω) ≈ N P₁(ω) [1 + (N−1)|F(ω)|²]. The physics is transparent: when |F(ω)| → 1 — i.e., when all charges emit in phase within a fraction of a wavelength — the power scales as N² rather than N, an enhancement of order N. For a Gaussian longitudinal bunch with rms length σ_z, |F(ω)|² = exp(−ω²σ_z²/c²) = exp[−(2πσ_z/λ)²], so coherent emission is significant only for wavelengths comparable to or larger than the bunch length [D12-B19, B21, B45; Level A].

**Worked example 7.7-1 — coherent THz enhancement (units checked).** A storage-ring bunch of N = 10⁹ electrons has σ_z = 30 μm (roughly a 100 fs bunch at light speed; cσ_t = 3×10⁸ m/s × 100×10⁻¹⁵ s ≈ 30 μm ✓). At λ = 300 μm (1 THz): 2πσ_z/λ = 2π × 30/300 = 0.63, so |F|² = e^{−0.39} ≈ 0.67, and the coherent-to-incoherent power ratio is N|F|² ≈ 10⁹ × 0.67 ≈ 6.7×10⁸. At λ = 30 μm (10 THz): 2πσ_z/λ = 6.28, |F|² ≈ 6×10⁻¹⁸, and the emission is effectively incoherent. This is why coherent terahertz synchrotron sources require sub-100-fs bunches while optical and X-ray wavelengths are always incoherent at the bunch level — the X-ray coherence of light sources comes from a different mechanism entirely (§7.7.2) [D12-B45, B47; Level A for the form-factor physics; Level B–C for the specific facility bunch parameters].

Two consequences deserve emphasis. First, coherent emission is *directionally* selective: F(ω) couples to the longitudinal bunch profile, and transverse structure enters through the transverse form factor, so coherent sources can be engineered by bunch shaping — a standard technique at THz beamlines [Level B]. Second, the N² scaling has a hard ceiling set by energy conservation: the coherent enhancement cannot exceed the energy available in the bunch's kinetic degrees of freedom, which is precisely the mechanism the classical FEL exploits (§7.7.2).

### 7.7.2 Superradiance and the classical free-electron laser

**Classical superradiance** — coherent spontaneous emission amplified by collective interaction — appears whenever a relativistic bunch traverses a periodic structure (undulator) or radiates in a cavity. The microscopic engine is the *bunching instability*: the emitted radiation field acts back on the electrons through the ponderomotive force, density-modulating the bunch at the radiation wavelength; the modulated current then radiates in phase, reinforcing the field. This is a classical collective instability of the Vlasov–Maxwell system, not a quantum effect — though its description is formally identical to Dicke superradiance in the classical limit [D12-B45, B67, B68; Level B].

The quantitative theory has two regimes. In the *low-gain* regime, Madey's theorem states that the small-signal gain is proportional to the derivative of the spontaneous (single-electron) undulator spectrum evaluated at the radiation frequency — a result obtained by a Weizsäcker–Williams equivalent-photon calculation and confirmed experimentally across the microwave-to-optical range [D12-B67; Level A]. In the *high-gain* regime, where the gain per pass is large, the Bonifacio–Pellegrini–Narducci analysis shows the instability grows exponentially with gain length set by the beam density, and the radiation slips relative to the electrons by one wavelength per undulator period — the *slippage* that ultimately limits the achievable microbunching and pulse duration [D12-B68; Level B]. Saturation occurs when the microbunched current's energy extraction balances the ponderomotive bunching force, giving output powers limited by beam quality rather than by quantum statistics.

The first demonstration at X-ray wavelengths was the LCLS free-electron laser at SLAC (first lasing, 2010), which reached saturation in a single pass through a long undulator chain and opened the attosecond-X-ray era described in §8.6 [D12-B18; Level A for the event]. Modern X-ray FELs (European XFEL, SACLA, SwissFEL, PAL-XFEL) operate in both SASE (self-amplified spontaneous emission, starting from shot noise) and seeded configurations, with facility parameters — pulse energies of tens to hundreds of μJ, durations of a few femtoseconds to sub-100-as, repetition rates of Hz to MHz — that are representative of the state of the art as of the 2026 cutoff but must be verified against current facility documentation before numerical use [D12-B45, B46; Level B–C]. The boundary to quantum descriptions (photon statistics, shot-noise seeding statistics, Sokolov–Ternov self-polarization [D12-B69]) belongs to D15 and D21; the classical framework developed here is the correct and sufficient description for the high-gain FEL's essential physics [D12-B45, B67, B68; Level B].

*Figure 7.7-1 (description).* *Bunch form factor and FEL regimes.* Panel (a): |F(ω)|² = exp[−(2πσ_z/λ)²] plotted logarithmically versus λ/σ_z for Gaussian bunches of σ_z = 1, 10, and 100 μm; horizontal line marks |F|² = 0.5, crossed at λ ≈ 5.3σ_z, illustrating that coherent enhancement survives only for wavelengths a few times the bunch length. Panel (b): schematic gain-versus-distance curves for a FEL: low-gain linear regime (Madey) versus high-gain exponential SASE regime (BPN), with saturation power marked; slippage length annotated as the distance over which radiation overtakes electrons by one resonant wavelength. Axes labeled in dimensionless units λ/σ_z and normalized gain length; curves computed from the stated formulas [D12-B45, B67, B68], not measured data. (Level B)

## 7.8 Radiation pressure and momentum

### 7.8.1 Radiation pressure

The Poynting vector carries not only energy but momentum: the field momentum density is **g** = **S**/c², and a plane wave of intensity I deposits momentum flux I/c per unit area per unit time on an absorbing surface — radiation pressure p_rad = I/c. For a perfectly reflecting surface oriented normally, the reflected wave carries momentum in the opposite direction, doubling the pressure: p_rad = 2I/c [D12-B19, B25; Level A]. These are the limits; real surfaces interpolate through the material's reflectivity and the polarization dependence of the reflected field.

The canonical natural example is sunlight. With the solar constant S₀ ≈ 1361 W/m² at Earth's orbit [Level B; value per standard references], the radiation pressure is ≈ 4.5 μN/m² on an absorber and ≈ 9.1 μN/m² on a perfect reflector — small, but cumulative and free. **Worked example 7.8-1 (units checked).** A solar sail of area A = 100 m² and total mass m = 20 kg (sail plus payload) at 1 AU experiences force F = 2S₀A/c = 2 × 1361 × 100 / (3×10⁸) ≈ 9.1×10⁻⁴ N ≈ 0.91 mN, giving acceleration a = F/m ≈ 4.5×10⁻⁵ m/s² — about 5 μg. Sustained for one year (~3.15×10⁷ s) this yields Δv ≈ 1400 m/s without propellant, which is why radiation-pressure propulsion (solar sails, demonstrated at flight scale by JAXA's IKAROS mission) remains a credible deep-space concept [Level B for the physics, Level B–C for mission performance]. Laboratory laser radiation pressure reaches far higher intensities — optical tweezers and levitated-mirror experiments routinely work at pressures of order Pa — but the governing formula is identical [D12-B25; Level A].

### 7.8.2 Field momentum in media and the Abraham–Minkowski question

Inside a material medium, the identification of electromagnetic momentum density is ambiguous at the level of the microscopic bookkeeping: the Abraham form **g**_A = **E**×**H**/c² and the Minkowski form **g**_M = **D**×**B** differ by a factor involving the refractive index, and the difference is absorbed by the mechanical momentum of the medium's polarization and magnetization currents [D12-B25, B26; Level C]. The question is not semantic: it determines the predicted force on a dielectric interface illuminated by light — the celebrated *radiation pressure on a dielectric block* — and the momentum carried by light in a medium, relevant to optical manipulation and to the correct accounting in Čerenkov and transition radiation (where the emitted radiation's momentum budget must close) [D12-B25, B40; Level C].

The decisive experiment was Jones and Richards' 1954 measurement of radiation pressure on a transparent dielectric, which found forces consistent with the Minkowski momentum for the *total* force on the block while the momentum density inside remained formally ambiguous [D12-B66; Level B as experimental result, Level C as interpretation]. Modern analysis (including experiments with submerged mirrors and with optical fibers, and the resolution that Abraham's form governs the *field* momentum while Minkowski's governs the momentum *transported through* the medium in certain senses) has narrowed but not fully closed the debate; the correct treatment depends on whether the medium is treated as part of the system or as a boundary — a distinction that recurs in the Abraham–Minkowski literature and is flagged here as Level C/D pending the fuller comparative treatment in Parts 10–11 [D12-B25, B26, B66; Level C/D].

## 7.9 Plasma-adjacent radiation

A plasma — an ionized gas in which collective electromagnetic effects dominate because the Debye length exceeds the interparticle spacing — is the natural environment of much of astrophysics and of fusion research. Its radiation physics is developed authoritatively in D36 (plasma physics) and D31/D32 (astrophysics); what belongs here are the *radiation-process* results, which are classical electrodynamics applied to a magnetized, thermal ensemble of charges.

Three emission channels organize the subject [D12-B36; Level A]. **Free-free (thermal bremsstrahlung):** collisions of thermal electrons with ions produce a continuum spectrum with emissivity j_ν ∝ n_e n_i Z² T^{−1/2} e^{−hν/k_BT} ḡ_ff(ν,T), where ḡ_ff is the velocity-averaged Gaunt factor — approximately constant at low frequency and suppressing high-frequency emission exponentially. This is the continuum radiation of H II regions, the solar corona, and magnetically confined fusion plasmas, and it is the physical basis of X-ray plasma diagnostics [Level A for the emissivity scaling; Level B for applications]. **Cyclotron emission:** nonrelativistic electrons gyrating in a magnetic field radiate at harmonics of the cyclotron frequency ω_c = eB/m_e ≈ 1.76×10¹¹ B[T] rad/s (≈ 28 GHz per tesla); mildly relativistic electrons produce the synchrotron-like harmonics that generate solar radio bursts, and electron cyclotron emission is used as a nonperturbative electron-temperature diagnostic in tokamaks because its harmonic structure encodes T_e and B [Level B]. **Synchrotron emission:** relativistic electrons and cosmic rays in magnetic fields produce the broadband, polarized continuum of supernova remnants, active galactic nuclei, and pulsar wind nebulae — the astrophysical applications of §7.5's formulas, including self-absorption turnovers and the Razin–Tsytovich suppression of low-frequency emission in dense plasmas [D12-B36; Level A for the mechanism, Level B for specific source models].

The boundary is clean: D12 supplies the single-particle and collective radiation formulas; D36 owns the kinetic theory, dielectric response, and wave modes of the plasma itself. The two meet most sharply in the dielectric response functions that modify the emitted spectrum — the same Kramers–Kronig machinery of §4.3 applied to a plasma's permittivity [D12-B70; Level A].

## 7.10 Relativistic beaming and aberration

### 7.10.1 The headlight effect and Doppler factors

Relativistic motion concentrates radiation. Two effects combine: *aberration* — angles transform by cosθ = (cosθ′ + β)/(1 + βcosθ′), so emission isotropic in the charge's rest frame is concentrated into a forward cone of half-angle ≈ 1/γ in the lab frame — and the *relativistic Doppler shift*, which boosts photon energies by γ(1 + βcosθ′) in the forward direction. The result, already implicit in the Liénard formula's (1 − βcosθ)^{−5} angular denominator (§5.3), is the headlight effect: half of a relativistic charge's radiated power lies within θ ≲ 1/γ of its direction of motion [D12-B19, B21, B36; Level A].

**Worked example 7.10-1 (units checked).** For β = 0.9, γ = (1−β²)^{−1/2} = 1/√0.19 ≈ 2.29. A photon emitted at θ′ = 90° in the rest frame appears in the lab at cosθ = (0 + 0.9)/(1 + 0) = 0.9, i.e., θ ≈ 25.8° ≈ 1.13/γ — consistent with the ~1/γ cone rule (1/γ = 0.436 rad ≈ 25.0°). The lab-frame photon energy is E = γE′(1 + β·0) = 2.29E′: even a photon emitted perpendicular to the motion is blue-shifted by the full γ factor, while a forward-emitted photon (θ′ = 0) gains γ(1+β) ≈ 4.35×. This is why synchrotron and Čerenkov sources are observed as narrow beams and why relativistic jets appear superluminal (§7.10.2) [D12-B21, B36; Level A].

A second kinematic consequence is *aberration of the apparent source position*: a moving emitter's radiation reaching an observer at a single instant was emitted from different retarded positions, compressing or stretching the apparent motion. For a charge in circular motion this produces the characteristic relativistic beaming pattern of pulsar and synchrotron sources, and for jets it produces apparent transverse velocities exceeding c — an optical illusion, not a violation, since the apparent velocity is a projection of retarded-time geometry [D12-B21, B36; Level B]. The full treatment of apparent positions (Terrell–Penrose rotation and related effects) belongs to the relativistic-kinematics literature of D16 [Level B].

### 7.10.2 Retarded-time kinematics

The retarded-time equation t_r = t − |**r** − **r**_q(t_r)|/c is an implicit, generally transcendental condition. Its solution — required for every application of the Liénard–Wiechert fields — encodes causality: the field at (r, t) depends only on the charge's state at the single retarded instant (for a point charge; extended sources integrate over the intersection of the past light cone with the source's world-tube) [D12-B08, B09, B21; Level A].

Two phenomenological consequences follow. First, the retarded-position mapping is non-injective for relativistic motion: portions of a trajectory can contribute multiple retarded times to a single observation point, producing the folded, multi-valued apparent trajectories seen in superluminal-source analyses and in the detailed structure of synchrotron pulse profiles [Level B]. Second, the radiation-reaction problem — already flagged in §6.3 — is inherently a *history* problem: the Abraham–Lorentz–Dirac force depends on the derivative of acceleration, i.e., on the trajectory's past, and the retarded-time formalism is the classical precursor of the Feynman–Wheeler absorber picture and of the modern effective-field-theory treatment deferred to Part 10 [D12-B23, B26, B37; Level C/D]. For prescribed (externally driven) sources, the retarded-time kinematics of §§5.2 is complete and exact; self-consistency is where the classical theory begins to strain (§7.12) [Level B].

## 7.11 Frequency-domain vs time-domain

### 7.11.1 Monochromatic sources

The phasor formalism of §4.3 — representing every field as Re{**E**(**r**)e^{−iωt}} — is exact for strictly periodic sources and is the natural language of waveguides, cavities, and antennas (§§7.2–7.3). The physical content is that a monochromatic source radiates at one frequency with a fixed phase relation, so the time-averaged Poynting vector is (1/2)Re{**E**×**H***} and the complex power S = VI*/2 for peak phasors (without the ½ for rms phasors) — the bookkeeping that makes Smith-chart and network analysis possible [D12-B27, B30; Level A]. No physical source is perfectly monochromatic; the phasor description is the narrow-band limit of the general Fourier treatment, valid when the bandwidth is small compared with the carrier [Level A].

### 7.11.2 Transient and pulse radiation

Aperiodic sources — a single bunch passage, a spark, an ultrashort laser pulse — have continuous spectra given by the Fourier transform of the source time profile. The bandwidth–duration product sets the resolution limit: for a Gaussian pulse Δν·Δt ≈ 0.44, and the general inequality Δν·Δt ≳ 1/(4π); no classical source can be simultaneously arbitrarily short and arbitrarily narrowband [D12-B19, B70; Level A].

**Worked example 7.11-1 (units checked).** An XFEL pulse of duration Δt = 10 fs = 1.0×10⁻¹⁴ s has minimum bandwidth Δν ≈ 0.44/Δt ≈ 4.4×10¹³ Hz = 44 THz. At carrier photon energy 8 keV, ν = E/h ≈ 8000 eV / 4.136×10⁻¹⁵ eV·s ≈ 1.93×10¹⁸ Hz, so the fractional bandwidth is Δν/ν ≈ 2.3×10⁻⁵, and in energy units ΔE = hΔν ≈ 4.136×10⁻¹⁵ × 4.4×10¹³ ≈ 0.18 eV. This is why attosecond X-ray pulses are nearly transform-limited yet carry ~10⁻⁴ relative bandwidth — the Fourier relation is the binding constraint on pulse compression, and carrier-envelope-phase effects become relevant below ~two optical cycles [D12-B18, B46; Level B]. Bremsstrahlung is the extreme aperiodic case: the collision time profile (~10⁻¹⁷–10⁻¹⁶ s for atomic collisions) Fourier-transforms to the featureless 1/ω spectrum of §7.5.1 — the same mathematics, different source [D12-B17, B63; Level A].

The frequency-domain/time-domain duality is also the practical bridge between the radiation formulas of Part 5 and the pulsed sources of Part 9: antenna patterns are frequency-domain objects (patterns at each ω), while FEL pulses, radar chirps, and GNSS codes are time-domain waveforms whose spectra must be engineered within the bandwidth–duration bound [Level A].

## 7.12 Failure modes and limits

Classical electrodynamics is a theory of *prescribed or self-consistently coupled continuous sources* in *classical fields*. Its failure modes are as instructive as its successes:

**(a) Radiation reaction and self-force.** The Abraham–Lorentz–Dirac equation of §6.3 produces runaway solutions and pre-acceleration acausality; the Landau–Lifshitz reduction is an effective theory valid when the radiation-reaction force is small compared with the applied force. The natural scale is the classical electron radius r_e = e²/(4πε₀mc²) ≈ 2.82 fm [D12-B41; Level A], and self-energy divergences require renormalization — the first hint that the classical point electron is internally inconsistent. Status: Level C as classical physics, Level B as motivation for QED.

**(b) Strong-field breakdown.** The Schwinger critical field E_S = m_e²c³/(eħ) ≈ 1.3×10¹⁸ V/m, corresponding to intensity I_S ≈ 4.6×10²⁹ W/m², marks where the QED vacuum itself becomes nonlinear: virtual pairs polarize, the vacuum birefringence becomes measurable, and electron–positron pair production from the vacuum becomes possible [D12-B41, B42; Level B for the field/QED physics, Level C for facility proximity]. The relevant dimensionless parameter for an electron in a field is χ = γE⊥/E_S; laser facilities reaching intensities ~10²³ W/cm² produce E ~ 10¹⁵ V/m, so χ ≳ 1 for γ ≳ 10³ — the strong-field QED regime is entered by GeV-class electrons in the most intense laser fields, an active research frontier owned jointly with D21/D22 [Level B/C].

**(c) Single-photon and low-occupation regime.** Classical fields assume large photon occupation numbers. When the mean photon number per mode approaches unity — single-photon detectors, quantum optics, quantum information — the classical description must be replaced by quantized fields: boundary at D15/D21/D24/D25 [Level A as a boundary statement].

**(d) Matter-response breakdown.** The constitutive relations ε(ω), μ(ω) of D11 assume linear, local response; at atomic scales, in strongly driven or correlated systems, and in plasmas, the response becomes nonlinear, nonlocal, and history-dependent — boundaries owned by D27, D36, and D50 respectively [Level B].

**(e) Quantum corrections to radiation formulas.** Synchrotron radiation acquires spin-dependent and recoil corrections when the critical photon energy approaches the electron energy (ħω_c ~ γm_ec²); the Sokolov–Ternov calculation gives the self-polarization of synchrotron beams and the quantum-corrected spectrum [D12-B69; Level B]. These corrections are small for most light sources but essential at the highest-energy colliders.

Classical electrodynamics thus remains the correct effective theory for essentially all of Parts 7–9's applications; its failure modes define the handoff surfaces to D15, D21, D22, D24, D27, and D36 — the subject of the comparative analysis in Part 11.

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

*(Part 9 applies the phenomena of Part 7 and the measurements of Part 8 to technology. The organizing principle is that every application is a specific realization of the radiation, guided-wave, scattering, or source physics already developed; no new physics is introduced. Facility parameters are representative values at the 2026 cutoff, flagged Level B–C where they should be verified at use time.)*

## 9.1 Communications and sensing

### 9.1.1 Wireless communication

Modern wireless systems are applied antenna physics. A handset or base-station antenna is a resonant structure (typically a printed dipole, patch, or array element) whose pattern, impedance, and efficiency are governed by §7.2; the link budget is the radar equation of §9.1.2 with the roles of target and observer exchanged. The physics-level content of MIMO and beamforming is the array factor of §7.2.2: N elements with controlled phases synthesize gain ∝ N toward a desired direction while nulling interferers, at the cost of the grating-lobe constraint d < λ/2 and mutual-coupling perturbations [D12-B28, B29, B33; Level A]. Massive-MIMO and millimeter-wave systems push these constraints to their limits — at 28 GHz, λ ≈ 10.7 mm, so half-wavelength spacing is ~5 mm and arrays of hundreds of elements fit in a handset — which is why antenna physics, not circuit physics, is the binding constraint on wireless evolution [Level B for system parameters; Level A for the underlying antenna physics]. Channel modeling, modulation, and coding are D13 territory; the electromagnetic foundation is entirely within this treatise [Level A].

### 9.1.2 Radar and remote sensing

Radar is the scattering phenomenology of §7.4 turned into a measurement instrument. The radar equation for a monostatic system is

P_r = P_t G_t G_r λ² σ / [(4π)³ R⁴ L] ,

where P_t is transmitted power, G_t, G_r the antenna gains, σ the radar cross section (§7.4.3), R the range, and L the system losses [D12-B28, B33; Level A]. The R⁴ dependence — one R² for spreading on transmit, one for spreading on receive — is the fundamental reason radar range is limited and why aperture size is so valuable: gain ∝ A/λ² makes large antennas and short wavelengths (millimeter-wave radar) exponentially more capable per unit power [Level A].

Remote sensing exploits the same physics at planetary scales: synthetic-aperture radar (SAR) synthesizes a large aperture by coherently combining returns from a moving platform, using the phase history of each resolution cell — the same Fourier aperture-synthesis mathematics as radio interferometry (§9.5.2) applied to a side-looking geometry [D12-B19, B35; Level B for SAR specifics]. Weather radar interprets the Rayleigh/Mie scattering regimes of §7.4.1–7.4.2: cloud droplets are Rayleigh scatterers (hence the λ⁻⁴ blue-sky analog in radar), while hail and large drops enter the Mie regime, producing the polarization signatures used for hydrometeor classification [Level B]. Altimetry radar measures range by pulse timing to centimeter precision, limited ultimately by the bandwidth–duration bound of §7.11.2 [Level B].

### 9.1.3 Navigation and timing

Global navigation satellite systems (GNSS) are a timing-and-ranging application of radio-wave propagation. Each satellite broadcasts a coded signal whose arrival time, corrected for the satellite clock, yields a pseudorange; four or more pseudoranges solve for position and clock offset. The physics corrections are precisely the propagation effects of this treatise: the ionospheric delay is dispersive (∝ 1/ν², correctable by dual-frequency reception), the tropospheric delay is nondispersive but weather-dependent, and relativistic corrections — special-relativistic time dilation and general-relativistic gravitational redshift, ~38 μs/day net for GPS satellites — must be applied at the nanosecond level to achieve meter-class ranging [D12-B19; Level A for the propagation physics; Level B for system specifics; GR corrections are D17's domain]. The codes themselves are time-domain waveforms (§7.11.2) designed for autocorrelation sharpness within the allocated bandwidth [Level B].

## 9.2 Microwave and guided-wave technology

### 9.2.1 Microwave circuits

The transmission-line and waveguide physics of §§7.3.1–7.3.2 is the foundation of all microwave engineering. Transmission lines (microstrip, stripline, coaxial) carry signals on printed circuits at frequencies where the wavelength is comparable to board dimensions; waveguides carry power at higher frequencies and powers where conductor losses and power handling dominate. Filters are resonator banks — coupled cavities or transmission-line resonators whose frequency selectivity is set by the Q of §7.3.3; directional couplers, power dividers, and circulators are mode-coupling devices governed by the orthogonality relations of §4.5 [D12-B27, B30, B31, B32; Level A].

Isolators and circulators require nonreciprocity, which classical reciprocal Maxwell theory does not provide — they exploit magnetized ferrites whose permeability tensor breaks time-reversal symmetry, a boundary that belongs to D27 (magnetic materials) but whose microwave implementation is entirely within guided-wave physics [Level B]. The lumped-element boundary of §5.9.2 is the practical dividing line: below ~λ/10 structures behave as circuits, above it they must be treated as distributed wave systems — the transition that Pozar's microwave-engineering curriculum is built around [D12-B30; Level A].

### 9.2.2 Cavities and resonators in power devices

High-power microwave sources are resonant and beam-wave interaction devices built directly on §7.3's modal theory. The **klystron** is a velocity-modulation amplifier: an input cavity's gap velocity-modulates an electron beam, the beam's density bunches during drift through a drift space (the ballistic analog of the FEL bunching of §7.7.2), and an output cavity extracts the coherent RF power; multi-cavity klystrons reach peak powers of megawatts to gigawatts in pulsed service at frequencies from UHF to millimeter-wave [D12-B30, B31; Level B for device details]. The **magnetron** is a self-excited crossed-field oscillator: electrons in crossed E×B fields execute cycloidal orbits that synchronize with the π-mode standing wave of a cylindrical cavity array — the same cavity-resonance physics as §7.3.3 with the beam as the active medium; magnetrons are the workhorse of consumer microwave ovens (2.45 GHz) and of radar transmitters [D12-B30; Level B].

Particle accelerators themselves are large-scale applications of cavity physics: traveling-wave and standing-wave accelerating structures are waveguides or cavity chains loaded with irises or cells that shape the axial field; the accelerating mode is a TM-like cavity resonance (§7.3.3) whose phase velocity is matched to the particle velocity, and superconducting versions achieve quality factors Q ~ 10⁹–10¹⁰ that make high-duty-cycle operation possible [D12-B31, B32; Level A for the cavity physics, Level B–C for facility parameters; accelerator engineering proper is D45].

## 9.3 Accelerator and light-source physics

### 9.3.1 Synchrotron light sources

Every circular accelerator that stores relativistic electrons or positrons is inherently a synchrotron radiation source (§7.5.2). Third-generation light sources use dedicated storage rings with bending magnets and insertion devices — undulators and wigglers — to produce tunable, polarized, high-brightness beams from the infrared to hard X-rays. The critical photon energy of a bending magnet is E_c = (3/2)ħcγ³/ρ; for a 2 GeV electron ring (γ ≈ 3915) with bend radius ρ = 20 m: E_c ≈ 1.5 × 197.3 eV·nm × (3915)³/(20×10⁹ nm) ≈ 1.5 × 197.3 × 6.0×10¹⁰/2.0×10¹⁰ ≈ 0.89 keV — soft X-rays, which is why insertion devices are essential for hard X-rays [D12-B39, B47; Level B for the example parameters].

Insertion devices work by the undulator physics of §7.5.3: the periodic magnetic field produces coherent radiation at harmonics of the fundamental, with brightness (flux per unit area, solid angle, and bandwidth) exceeding bending-magnet sources by orders of magnitude. Typical third-generation source brightnesses are ~10²⁰ photons/(s·mm²·mrad²·0.1% BW) — representative values that vary by facility and must be verified at use time [D12-B47; Level B–C]. The beamlines that use this light are precision optical systems (monochromators, mirrors, focusing) whose design belongs to D14; the source physics is entirely this treatise [Level A–B].

### 9.3.2 Free-electron lasers

The FEL is the collective-radiation physics of §7.7.2 turned into a user facility. SASE FELs start from shot noise and reach saturation through exponential gain in a long undulator; seeded FELs inject a coherent seed (laser or harmonic) to improve stability and longitudinal coherence; harmonic lasing and self-seeding extend the reach to shorter wavelengths. The LCLS demonstration of 2010 [D12-B18] proved that classical bunching physics scales to the X-ray regime, and current XFELs deliver femtosecond-to-attosecond pulses with peak brightness many orders of magnitude above synchrotron sources [D12-B45, B46; Level B for the physics, Level B–C for facility parameters]. High-gain harmonic generation in gases — the table-top attosecond source — is the boundary case where the classical FEL picture meets single-atom strong-field physics and belongs to D15 [Level B].

### 9.3.3 Accelerator diagnostics

Accelerator beams cannot be touched, so their properties are measured through the radiation and fields they produce. **Beam-position monitors** are pickups: the beam's image charge induces signals on four electrodes around the pipe, and the ratio of opposite-electrode signals gives transverse position with micron precision — a direct application of the beam's electromagnetic field as a non-perturbing probe [D12-B19, B45; Level B]. **Synchrotron-light diagnostics** image the beam's own radiation: pinhole cameras, interferometers, and streak cameras measure transverse profile, emittance, and bunch length using the source itself as the diagnostic [Level B]. **Coherent synchrotron radiation** — the bunch form factor of §7.7.1 — provides a non-destructive bunch-length monitor when σ_z is comparable to the observed wavelength [Level B]. **Beam-loss monitors** detect stray radiation and secondary particles when the beam hits apertures, protecting the machine and the physics [Level B]. These diagnostics are the experimental foundation on which the light-source parameters of §9.3.1–9.3.2 are certified; their metrological chain is Part 8's subject applied to beams [Level B].

## 9.4 Industrial and medical-adjacent radiation

### 9.4.1 Non-destructive testing

Industrial applications exploit the penetration and sensitivity of the phenomena of Part 7. **Radar level sensing** uses time-of-flight or frequency-modulated continuous-wave radar (the §7.11.2 bandwidth–duration trade-off) to measure liquid and solid levels in tanks, through walls and vapors that defeat ultrasonic or optical methods [Level B]. **Ground-penetrating radar** transmits nanosecond pulses and images reflections from subsurface interfaces; penetration depth is limited by soil attenuation and the scattering physics of §7.4, with resolution set by bandwidth — the practical application of the Mie/Rayleigh regimes to geophysics [Level B; D37 owns geophysical detail]. **Microwave imaging** uses non-ionizing radiation for security screening and industrial inspection; its resolution is diffraction-limited by the aperture–wavelength relation of §7.2.3, which is why millimeter-wave imaging (λ ~ mm) achieves cm-scale resolution with modest apertures [Level B]. **Microwave heating** — the 2.45 GHz magnetron of §9.2.2 driving dielectric loss in water-rich materials — is the industrial-scale application of electromagnetic energy deposition, with applications from food processing to plasma generation [Level B; plasma physics is D36].

### 9.4.2 Radiation sources in medicine

Medical X-ray production is bremsstrahlung physics (§7.5.1) industrialized: an electron beam of 50–150 kV (diagnostic) or MeV (therapy) energies strikes a high-Z target (tungsten), producing a bremsstrahlung continuum with characteristic lines superimposed; the tube's spectrum, filtration, and focal spot determine image quality and dose, and the physics is precisely the Bethe–Heitler thick-target theory of §5.7.1 [D12-B17, B63; Level A for the mechanism, Level B for device specifics]. **Linear accelerators for radiotherapy** are the §9.2.2 cavity structures operating at S-band (3 GHz) or C-band (6 GHz) frequencies, producing pulsed electron or photon beams with MeV energies for external-beam therapy; intensity-modulated and image-guided techniques modulate the beam spatially and temporally within the classical electrodynamics framework [Level B; clinical physics, dosimetry, and treatment planning are D40's authoritative domain]. **Nuclear medicine** uses radioactive sources rather than EM generation, but its imaging (SPECT/PET) is gamma-ray detection — outside classical electrodynamics' generation scope, noted here only for boundary clarity [Level B].

## 9.5 Scientific instrumentation

### 9.5.1 Particle detectors

High-energy physics instrumentation is Čerenkov and transition-radiation physics (§7.6) engineered for particle identification. **Ring-imaging Čerenkov (RICH) detectors** measure the Čerenkov cone angle θ_c = arccos(1/nβ), converting it to a velocity measurement; combined with momentum from tracking, they yield mass identification — the LHCb RICH system and the IceCube in-ice array are canonical implementations [D12-B40; Level A for the physics, Level B for detector specifics]. **Threshold Čerenkov counters** use radiators of chosen n to discriminate particles above/below a velocity threshold; **differential Čerenkov counters** image the ring radius for finer resolution [Level B]. **Transition-radiation detectors** exploit the γ-dependent TR yield of §7.6.2 to separate electrons from pions at colliders, using stacks of radiators and X-ray detection [Level B]. Scintillation and semiconductor detectors extend the toolkit but belong to D41's experimental-methods domain [Level B].

### 9.5.2 Radio astronomy

Radio astronomy is antenna physics scaled to cosmic distances. A single dish antenna has gain G ≈ 4πA/λ² (§7.2.3) and angular resolution θ ≈ λ/D; at λ = 21 cm (the hydrogen line) with D = 100 m, θ ≈ 0.21/100 ≈ 2.1 mrad ≈ 0.12° — the diffraction limit that makes single dishes insufficient for detailed imaging [D12-B28, B33; Level A]. **Aperture synthesis** overcomes this by interferometry: signals from pairs of antennas (baselines) are cross-correlated, and the measured complex visibilities are Fourier-transformed to reconstruct the sky image — the van Cittert–Zernike theorem applied to astronomy. The effective aperture is the maximum baseline, so Earth-diameter baselines (VLBI) achieve microarcsecond resolution, and arrays like ALMA synthesize apertures of kilometers [D12-B19, B35; Level B for interferometric specifics]. The sensitivity limit is set by the system temperature and the radiometer equation — a statistical treatment belonging to D07/D41, but the electromagnetic foundation (antenna patterns, mutual coupling, ionospheric propagation) is entirely within this treatise [Level A–B].

## 9.6 Future applications

### 9.6.1 Metamaterials and transformation optics

Metamaterials are artificial media whose effective ε(ω) and μ(ω) are engineered through subwavelength structure rather than atomic composition — the boundary between this treatise and D28/D30's materials domains, but whose wave-propagation physics is classical electrodynamics. Negative-index media (ε < 0, μ < 0 simultaneously) support backward-wave propagation and sub-diffraction focusing (the "perfect lens" of Pendry); transformation optics uses coordinate-mapping equivalence to design cloaks and concentrators; and microwave-frequency metamaterial devices (superlenses, cloaks, absorbers) have been demonstrated experimentally [D12-B35, B25; Level B for the physics and demonstrations, Level C for optical-frequency practicality]. The fundamental constraint is causality: Kramers–Kronig relations (§4.3) bind any passive medium's ε(ω), μ(ω) to their loss, imposing bandwidth–thickness limits on any metamaterial response — the same analyticity that underlies all dispersion theory [D12-B70; Level A]. Superoscillatory and time-varying media extend the frontier but remain active research [Level C/D].

### 9.6.2 Quantum sensing with classical EM

The boundary between classical and quantum electromagnetics is itself an application frontier. **Microwave quantum illumination** proposes using entangled microwave photon pairs to enhance radar detection of weak reflectors in high-noise environments — a claimed quantum advantage that remains under active experimental investigation and is properly owned by D24 [Level D/E; speculative]. **Squeezed-state microwave receivers** and **quantum-limited amplifiers** approach the standard quantum limit for weak-signal detection, relevant to dark-matter searches and quantum communication [Level B/C; D24/D25 domains]. **Atom interferometry and optical clocks** use laser light as a precision ruler — the ultimate application of classical wave physics to metrology, bridging to D44's AMO experimental domain [Level B]. These frontier applications share a common structure: classical EM provides the carrier and the measurement apparatus; quantum mechanics provides the noise floor or the signal enhancement [Level B as boundary statement].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          Parts 1–9 complete; Parts 10–15 pending
CURRENT CHAPTER:       Ch. 7 (completed) and Ch. 9
COMPLETED SECTIONS:    Part 7 §§7.7–7.12 (completing Part 7):
                       coherent/collective radiation — bunch
                       radiation with form factor F(ω),
                       coherent N² enhancement, worked example
                       (N=10⁹, σ_z=30 μm: |F|²=0.67 at λ=300 μm,
                       coherent/incoherent ratio ~6.7×10⁸);
                       classical superradiance and FEL
                       (Madey theorem, BPN high-gain theory,
                       SASE, slippage, saturation; LCLS 2010);
                       radiation pressure (I/c absorber, 2I/c
                       reflector; solar-sail worked example:
                       0.91 mN on 100 m² sail at 1 AU);
                       Abraham–Minkowski field momentum
                       (Jones–Richards 1954, Level C/D); plasma-
                       adjacent radiation (free-free thermal
                       bremsstrahlung, cyclotron ω_c = eB/m_e,
                       synchrotron; D36 boundary); relativistic
                       beaming (aberration, Doppler, headlight
                       ~1/γ cone; worked example β=0.9,
                       θ' = 90° → θ ≈ 25.8°); retarded-time
                       kinematics (implicit equation,
                       non-injective mapping, superluminal
                       apparent velocities); frequency vs time
                       domain (phasors, bandwidth-duration
                       ΔνΔt ≈ 0.44; worked example 10 fs pulse
                       → Δν ≈ 44 THz, ΔE ≈ 0.18 eV at 8 keV);
                       failure modes (radiation reaction,
                       Schwinger field E_S ≈ 1.3×10¹⁸ V/m,
                       single-photon regime, matter-response
                       breakdown, quantum synchrotron
                       corrections); Part 9 all applications:
                       wireless communication (MIMO/beamforming
                       array physics); radar and remote sensing
                       (radar equation, SAR, weather radar);
                       GNSS navigation (pseudorange, ionospheric
                       delay, relativistic corrections);
                       microwave circuits (transmission lines,
                       waveguides, filters, circulators);
                       cavity power devices (klystron, magnetron,
                       accelerator structures); synchrotron light
                       sources (critical energy E_c, insertion
                       devices, brightness); free-electron
                       lasers (SASE/seeded/harmonic); accelerator
                       diagnostics (BPMs, light diagnostics,
                       coherent SR bunch monitors); non-destructive
                       testing (GPR, microwave imaging, radar
                       level sensing); medical radiation sources
                       (X-ray tubes, linac radiotherapy, D40
                       boundary); particle detectors (RICH,
                       threshold/differential Čerenkov, TRD);
                       radio astronomy (single dishes,
                       aperture synthesis, VLBI); metamaterials
                       and transformation optics (negative index,
                       cloaking, causal bounds); quantum sensing
                       (microwave quantum illumination, squeezed
                       receivers, atom interferometry)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 10 all advanced topics (§§10.1–10.10:
                       radiation reaction/self-force, covariant
                       radiation theory, synchrotron/undulator
                       details, coherent emission/FEL physics,
                       advanced scattering, irregular waveguides,
                       dispersive/anisotropic media, ultrafast
                       radiation, inverse problems, computational
                       electrodynamics); Part 11 comparative
                       analysis; Parts 12–15 per TOC
APPROXIMATE WORD COUNT: 7,116 this installment (wc -w);
                       cumulative 51,683 of 75,000, ~69%
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B70];
                       primary anchors used this installment:
                       Madey [B67], Bonifacio–Pellegrini–Narducci
                       [B68], Sokolov–Ternov [B69], LCLS [B18],
                       FEL review [B45], facility documentation
                       [B46, B47], Čerenkov monograph [B40],
                       radiation processes [B36], Landau–Lifshitz
                       [B25, B26], de Kronig [B70], Jones–Richards
                       [B66], Hofmann [B39], Jelley [B40],
                       Jackson [B19], Zangwill [B21], Panofsky–
                       Phillips [B23], Rohrlich [B37], CODATA
                       2022 [B41], PDG [B42], NIST SI [B43]
EQUATIONS DOCUMENTED:  bunch form factor F(ω) and coherent N²
                       enhancement; Gaussian bunch |F|² =
                       exp[−(2πσ_z/λ)²]; Madey gain theorem;
                       radiation pressure p = I/c (absorber)
                       and 2I/c (reflector); solar-sail
                       acceleration a = 2IA/(mc); Jones–Richards
                       radiation pressure experiment;
                       free-free emissivity j_ν ∝ n_e n_i Z²
                       T^{−1/2} e^{−hν/kT} ḡ_ff; cyclotron
                       frequency ω_c = eB/m_e ≈ 28 GHz/T;
                       aberration cosθ = (cosθ′+β)/
                       (1+βcosθ′); relativistic Doppler E =
                       γE′(1+βcosθ′); headlight ~1/γ cone;
                       retarded-time equation t_r = t −
                       |r − r_q(t_r)|/c; bandwidth–duration
                       ΔνΔt ≈ 0.44; radar equation P_r =
                       P_t G_t G_r λ²σ/[(4π)³R⁴L];
                       synchrotron critical energy E_c =
                       (3/2)ħcγ³/ρ; Schwinger field E_S =
                       m_e²c³/(eħ) ≈ 1.3×10¹⁸ V/m;
                       χ = γE⊥/E_S
CROSS-REFERENCES CREATED: D13 (circuit/device boundary),
                       D14 (optical beamlines), D15 (attosecond/
                       quantum light), D16 (relativistic
                       kinematics), D17 (GNSS GR corrections),
                       D21/D22 (QED strong-field), D24/D25
                       (quantum sensing boundary), D27 (magnetic
                       materials/circulators), D31/D32 (plasma
                       astrophysics), D36 (plasma theory),
                       D37 (GPR), D40 (medical physics),
                       D41 (detector methods), D44 (AMO
                       metrology), D45 (accelerator engineering)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in
                       complex/dispersive media (Level C/D,
                       carried); classical radiation-reaction
                       consistency beyond Landau–Lifshitz
                       (Part 10); strong-field QED at χ ≳ 1
                       (Part 10–12, Level B/C); quantum
                       corrections to classical FEL (Level B);
                       metamaterial causal bounds (Level C);
                       microwave quantum illumination advantage
                       (Level D/E, D24); facility parameter
                       values (brightness, pulse energy,
                       repetition rate) are Level B–C and must
                       be verified at use time
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-08.md —
                       Part 10 all advanced topics (§§10.1–10.10:
                       Abraham–Lorentz–Dirac radiation reaction
                       and self-force regularization; covariant
                       Green function and radiation invariants;
                       exact synchrotron spectrum (Airy
                       functions), undulator harmonics; form
                       factors and classical FEL pendulum
                       equation; Mie details and physical
                       optics/GTD; irregular waveguides and
                       EM bandgap structures; dispersive/
                       anisotropic media and causal bounds;
                       attosecond pulse production and
                       few-cycle effects; inverse source and
                       scattering reconstruction; MoM/FDTD/FEM
                       computational electrodynamics and
                       multiscale modeling) then Part 11
                       comparative analysis (§§11.1–11.4:
                       D12 vs D11/D13/D14/D15/D16/D21/D36/D41/
                       D42/D44/D45 boundaries and relationships).
```

*Installment 7 completes Part 7 (all phenomena and mechanisms §§7.1–7.12) and completes Part 9 (all applications and technological implementations §§9.1–9.6). Installment 8 covers all of Part 10 (advanced and specialized topics) and all of Part 11 (comparative analysis). Parts 12–15 remain: open problems, reference archive, synthesis, and bibliography.*
