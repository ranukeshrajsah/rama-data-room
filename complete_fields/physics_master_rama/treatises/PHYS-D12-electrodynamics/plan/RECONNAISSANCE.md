---
title: "PHYS-D12 ELECTRODYNAMICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D12-RECON
version: "1.0 — 2026-11-24"
research_cutoff: 2026-11-24
target_treatise_length: "75,000 words (standard D12 allocation per BLUEPRINT §13)"
deliverable_type: "Stage 1 reconnaissance — planning only, no installments."
---
# PHYS-D12 ELECTRODYNAMICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D12-RECON  
**VERSION:** 1.0 — 2026-11-24  
**Research cutoff:** 2026-11-24  
**Target treatise length:** 75,000 words (standard D12 allocation per BLUEPRINT §13)  
**Deliverable type:** Stage 1 reconnaissance — planning only, no installments.

---

## 1. Discipline identity

Electrodynamics is the classical theory of electromagnetic radiation and its sources: how time-dependent charge and current distributions generate propagating fields, how moving charges radiate, how fields carry energy, momentum, angular momentum, and information, and how bounded sources, apertures, guiding structures, and material media shape observable electromagnetic waves. It begins where static/quasistatic electromagnetism ends: Maxwell's equations in **D11** supply the field laws and matter constitutive response, **D16** supplies the covariant spacetime language, and **D12** develops the radiation phenomena those laws predict — retarded potentials, multipole fields, antenna radiation, wave propagation in bounded systems, scattering, radiation by prescribed and accelerated charges, and the classical foundations of synchrotron, bremsstrahlung, Čerenkov, transition, and free-electron-laser sources.

The treatise treats electrodynamics as a **classical field theory with a macroscopic source description**. Point charges and prescribed currents are the primary sources; media enter through constitutive relations established in D11 and specialized material chapters here only where they alter wave/radiation phenomenology. Quantum photon statistics, laser oscillation physics, strong-field QED, plasma kinetic theory, accelerator engineering, and ultrafast quantum optics are not re-derived: they are introduced at the level needed to place classical results in context and then delegated to their authoritative domains.

## 2. Scope

**In scope:**

- Retarded potentials and the Green-function solution of the inhomogeneous Maxwell equations.
- Liénard–Wiechert potentials and fields for a point charge in arbitrary classical motion.
- Radiation zones, near/far field separation, power spectra, angular distributions, polarization, and radiation reaction at classical level.
- Multipole radiation: electric and magnetic dipole, quadrupole, higher multipoles, spherical and Cartesian formulations, selection rules at classical level.
- Antenna theory at introductory–intermediate depth: elementary dipoles, arrays, aperture antennas, radiation impedance, gain/directivity, reciprocity, basic matching.
- Guided and confined waves: transmission-line bridge, waveguides, cavities, resonant modes, cutoff, dispersion, attenuation; deep device engineering → D13/D45.
- Scattering at introductory level: Rayleigh, Mie boundary, Born approximation, radar cross section, diffraction as wave physics; advanced scattering formalism → D20/D21/D42.
- Radiation by moving charges: Larmor formula, relativistic generalization, synchrotron radiation, undulators/wigglers, bremsstrahlung, Čerenkov radiation, transition radiation, radiation from bunches and beams.
- Classical free-electron-laser concepts: coherent emission from relativistic electron beams, undulator radiation, bunching, superradiance at classical level; laser physics proper → D15.
- Electromagnetic energy, momentum, angular momentum carried by radiation; Abraham–Minkowski controversy flagged and boundary-managed.
- Historical development from Maxwell's prediction through Hertz's verification, Larmor/Liénard–Wiechert theory, radio/radar/microwave era, synchrotron-light era, and attosecond/X-ray free-electron-laser era.
- Applications at the physical-principle level: wireless communication, radar, remote sensing, microwave systems, accelerator light sources, medical/industrial radiation sources, plasma diagnostics, astronomical/space radiation.

**Out of scope (deferred):**

| Topic | Owner | D12 treatment |
|---|---|---|
| Maxwell's equations as a complete theory, boundary conditions, polarization/magnetization constitutive theory | **D11** | Used as given; radiation consequences developed here |
| Full circuit theory, devices, noise, signal processing | **D13** | Transmission lines introduced only as bridge to waveguides |
| Geometrical optics, thin-lens imaging, optical instruments, fiber modes | **D14** | D12 covers EM wave propagation; ray optics delegated |
| Quantum optics, laser resonators, nonlinear optics, squeezed states, ultrafast quantum control | **D15** | Classical FEL/radiation-source physics only |
| Covariant electrodynamics, Lorentz transformations, field tensor, relativistic dynamics | **D16** | D12 uses 4-vector notation for radiation formulas but cites D16 for foundations |
| QED, photon quantization, Feynman diagrams, vacuum polarization, strong-field QED | **D21/D22** | Classical radiation only; quantum corrections flagged |
| Plasma waves, two-fluid/MHD theory, instabilities, confinement | **D36** | Plasma radiation/waves introduced phenomenologically only |
| Accelerator lattice design, beam dynamics, collider engineering, FEL facility engineering | **D45** | D12 covers source physics; facilities deferred |
| Precision AMO experiments, laser cooling, optical clocks, frequency combs | **D44** | D12 may reference ultrafast sources but not own AMO metrology |
| Astrophysical source modeling, radiative transfer, multi-messenger astronomy | **D31/D32/D34** | D12 supplies radiation mechanisms; astrophysical modeling deferred |

## 3. Branch/subdiscipline map

1. Radiation formalism (retarded Green functions, potentials, fields, Poynting theorem in radiation zone)
2. Moving-charge radiation (Larmor, Liénard–Wiechert, relativistic generalizations, radiation reaction)
3. Multipole radiation (spherical harmonics, electric/magnetic multipoles, angular momentum carried)
4. Antenna theory (elementary radiators, arrays, aperture antennas, impedance, pattern synthesis)
5. Guided waves (transmission lines, waveguides, modes, cavities, attenuation, dispersion)
6. Scattering and diffraction (boundary conditions, Rayleigh/Mie/Born, radar cross section)
7. Radiation mechanisms in matter and plasmas (bremsstrahlung, Čerenkov, transition radiation, plasma emission intro)
8. Relativistic radiation sources (synchrotron, undulator, wiggler, coherent bunch radiation, classical FEL)
9. Energy/momentum/pressure of radiation fields; Abraham–Minkowski issue
10. Experimental and computational foundations (antenna measurements, anechoic chambers, scattering measurements, time-domain simulation)
11. Applications (communications, radar, sensing, accelerators, light sources, industry, medicine-adjacent)
12. Historical development (ether theory → Maxwell → Hertz → Lorentz/Larmor → radio era → synchrotron era → XFEL/ultrafast era)

## 4. Mathematical prerequisites

Assumed from earlier domains: vector and tensor calculus, Green's functions and distributions (D03); Maxwell equations, boundary conditions, polarization/magnetization, Poynting theorem (D11); Lorentz transformations, four-vectors, retarded-time kinematics at statement level (D16); classical particle mechanics, oscillators, energy methods (D01). D03 supplies authoritative treatments of Fourier transforms, special functions, asymptotic methods, and distributions as needed.

D12 introduces or uses at working level: retarded Green functions for wave equations; Liénard–Wiechert retarded-time differentials; multipole expansions in spherical coordinates; spherical Hankel functions and vector spherical harmonics; antenna pattern/fourier optics methods; transmission-line telegrapher equations; separation of variables in waveguides; Mie scattering coefficients; Fourier and Laplace transforms for radiation spectra; numerical methods only as pointers to D42.

## 5. Notation conventions (fixed for this treatise)

- SI units throughout; c = 299 792 458 m/s exact; ε₀, μ₀, e, m_e, α to CODATA 2022 with uncertainties where quoted.
- Vacuum fields **E**, **B**; potentials V (or φ) and **A**; sources ρ, **J**; polarization **P**, magnetization **M**, **D**, **H** when matter is treated.
- Retarded time t_r = t − |**r** − **r**′(t_r)|/c; source point **r**′, field point **r**.
- Radiation-zone fields: **E**_rad ∝ **n** × (**n** × **F**) structure; far-field amplitude, power pattern, gain G, directivity D, effective aperture A_e.
- Four-vector notation (u^μ, k^μ, F^{μν}) used for compact covariant formulas; definitions tied to D16 conventions.
- Fourier convention: time dependence e^{−iωt} for monochromatic problems unless otherwise stated; phasors used where helpful.
- Cross-section σ has units m²; spectral power dP/dω in W·s; brightness temperature and radiance when discussing sources.
- Cerenkov is spelled with diacritic in running text where typographically convenient; "Čerenkov" and "Cerenkov" are treated as the same phenomenon.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D12 uses Newtonian mechanics for source trajectories; relativistic trajectories stated via D16 |
| D03 Mathematical Physics | D03 owns proofs and general theory of Green functions, distributions, special functions; D12 owns their electromagnetic applications |
| D04 Measurement | D12 defines radiometric/measurable quantities; metrology chains and uncertainty budgets → D04 |
| D11 Electromagnetism | D11 owns Maxwell equations, quasi-statics, matter response, boundary conditions, energy-momentum of fields; D12 owns time-dependent radiation phenomena those laws generate |
| D12 Electrodynamics (self) | Radiation is the organizing concept; electrostatics/magnetostatics remain in D11 except where needed as limits |
| D13 Electronics | D13 owns circuits/devices/noise; D12 stops at transmission-line/waveguide physics and antenna feed principles |
| D14 Classical Optics | D14 owns ray optics, thin-lens instruments, interference/diffraction in optical sense; D12 owns EM scattering/waveguide modes and radiative fields |
| D15 Modern & Quantum Optics | D15 owns lasers, quantum optics, nonlinear optics; D12 owns classical radiated fields and classical FEL/undulator physics |
| D16 Special Relativity | D16 owns covariance foundations; D12 uses them for moving-charge radiation and synchrotron formulas |
| D20 Quantum Mechanics | D20 owns quantum scattering theory; D12 uses Mie/Born as classical wave scattering |
| D21 QFT | D21 owns photons/QED; D12 treats radiation classically and flags quantum regimes |
| D26/D27 Condensed Matter | D12 uses macroscopic dielectric/magnetic response; microscopic band/phonon origins → D27 |
| D29 Superconductivity | Perfect diamagnetism and Meissner response → D29; D12 notes only radiative consequences |
| D36 Plasma Physics | D36 owns plasma kinetic/MHD theory; D12 introduces plasma-wave and plasma-radiation phenomenology only |
| D40 Medical Physics | D12 supplies radiation-production physics; dosimetry/therapy/imaging protocols → D40 |
| D41 Experimental Physics | Generic detector/statistics methodology → D41; EM-specific experiments stay in D12 Part 8 |
| D42 Computational Physics | D42 owns solver development/verification; D12 states physical models and benchmark cases |
| D44 AMO Experimental | D44 owns precision AMO experiments; D12 references ultrafast/X-ray sources as tools |
| D45 Accelerator Physics | D45 owns accelerator/facility engineering; D12 owns synchrotron/undulator/FEL radiation physics |
| D49 Nonlinear Dynamics | D12 flags nonlinear media/chaotic antennas; full nonlinear dynamics → D49 |

## 7. Key figures and canonical contributions (verified)

- **James Clerk Maxwell** — "A Dynamical Theory of the Electromagnetic Field" (1865): predicted propagating electromagnetic waves with speed 1/√(μ₀ε₀); Treatise (1873) consolidated field theory.
- **Heinrich Hertz** — 1886–1888 Karlsruhe experiments and 1888/1890 publications: generated and detected finite-velocity electromagnetic waves, measured approximate speed c, demonstrated reflection/refraction/polarization.
- **Hendrik Lorentz** — electron theory and Lorentz force; local action and moving-charge electrodynamics; *The Theory of Electrons* (1909).
- **Joseph Larmor** — radiation from accelerated ions; Larmor formula; *Aether and Matter* (1900).
- **Alfred-Marie Liénard** — 1898 retarded potentials/fields for an arbitrarily moving point charge.
- **Emil Wiechert** — 1900 independent formulation of retarded potentials; relativistic-covariant precursor work.
- **Max Abraham** — electron dynamics and radiation reaction; Abraham–Minkowski momentum controversy.
- **Hermann Minkowski** — 1908 covariant electrodynamics in moving bodies; spacetime formulation.
- **Oliver Heaviside** — vector notation, operational methods, radiation-reaction and transmission-line reformulation.
- **Pavel Čerenkov, Ilya Frank, Igor Tamm** — Čerenkov effect and theory; Nobel Prize 1958.
- **Vitaly Ginzburg and Ilya Frank** — transition radiation theory (1940s).
- **Julian Schwinger** — classical radiation of accelerated charges, synchrotron-radiation theory (1949).
- **Hansen & Woodyard** — 1938 directional array principle; foundational antenna-array result.
- **Modern figures** — synchrotron-light source builders, XFEL pioneers (e.g., Emma et al. 2010 LCLS result), computational electromagnetics community.

## 8. Landmark experiments/evidence

- **Hertz spark-gap experiments (1886–1888):** generated ~decimeter waves; detected standing waves, reflection, refraction, polarization; inferred propagation speed close to c.
- **Early radio demonstrations (1890s–1900s):** Marconi, Popov, Lodge, Tesla-era transmitters converted Maxwell/Hertz physics into communication; D12 treats them as evidence of radiative fields.
- **Radiation-reaction and spectral measurements:** classical tests of Larmor/Liénard–Wiechert predictions via antenna patterns, accelerator radiation, and synchrotron spectra.
- **Synchrotron radiation discovery/verification:** first observed in accelerators; Schwinger 1949 theory matched spectral/angular distributions; storage-ring light sources became standard instruments.
- **Čerenkov effect:** Čerenkov 1934/1937 observations; Frank–Tamm 1937 theory; used in particle detectors and neutrino telescopes.
- **Transition radiation:** predicted by Ginzburg–Frank; observed in optical/X-ray regimes; used for particle identification.
- **Bremsstrahlung:** Koch–Motz cross-section compilation (1959); thick-target spectra measured with spectrometers.
- **Free-electron laser lasing:** LCLS first lasing 2010 at ångström wavelengths; seeded/hard-X-ray FELs and attosecond pulse production demonstrate classical-to-quantum source frontier.
- **Modern metrology:** calibrated antennas, anechoic chambers, scattering ranges, radiometers, synchrotron/XFEL beam diagnostics.

## 9. Research literature (primary anchors)

**Tier-1 primary sources:** Maxwell 1865; Hertz 1888/1890/1893; Larmor 1897/1900; Lorentz 1909; Heaviside 1893–1912; Liénard 1898; Wiechert 1900; Abraham 1903; Minkowski 1908; Schwinger 1949; Čerenkov 1937; Frank–Tamm 1937; Ginzburg–Frank transition radiation; Emma et al. 2010.

**Tier-2 texts (candidate core set):** Jackson *Classical Electrodynamics* 3rd ed. (esp. ch. 9, 14–16); Griffiths *Introduction to Electrodynamics* 4th ed. (ch. 11); Zangwill *Modern Electrodynamics* (ch. 20–24); Schwartz *Principles of Electrodynamics*; Panofsky & Phillips *Classical Electricity and Magnetism*; Stratton *Electromagnetic Theory*; Landau–Lifshitz *Electrodynamics of Continuous Media*; Harrington *Time-Harmonic Electromagnetic Fields*; Balanis *Antenna Theory*; Stutzman & Thiele *Antenna Theory and Design*; Pozar *Microwave Engineering*; Collin *Foundations for Microwave Engineering*; Silver *Microwave Antenna Theory and Design*; Rybicki & Lightman *Radiation Processes in Astrophysics*; Rohrlich *Classical Charged Particles*.

**Tier-3 reviews/databases:** CODATA 2022; PDG Review of Particle Physics; NIST SI Brochure; Koch & Motz RMP 1959; FEL review literature; synchrotron-source facility documentation (e.g., LCLS, ESRF, Spring-8, SPring-8, APS, Diamond) as institutional evidence rather than primary theory.

**Tier-4 historical:** Whittaker *A History of the Theories of Aether and Electricity*; Darrigol *Electrodynamics from Ampère to Einstein*; Buchwald *From Maxwell to Microphysics*; Siegel *Innovation in Maxwell's Electromagnetic Theory*; Harman *Energy, Force, and Matter*; Frank's UFN conceptual history of Čerenkov radiation.

## 10. Known pitfalls to avoid

- **Retarded-time confusion:** distinguish source time t_r from observation time t; do not mix Galilean and relativistic retardation.
- **Near/far field conflation:** induction (~1/r²) and radiation (~1/r) fields have different physical roles; only radiation fields carry energy to infinity.
- **Larmor formula misuse:** nonrelativistic Larmor formula is not valid for γ≫1; use Liénard generalization and synchrotron limits.
- **Antenna reciprocity overclaim:** reciprocity holds for linear time-invariant antennas under stated conditions; nonlinear/active systems violate naive versions.
- **Multipole parity errors:** electric vs magnetic multipoles differ in parity and selection rules; do not collapse them.
- **Mie vs Rayleigh:** small-particle scattering is not generic dipole scattering; retain full Mie coefficients where size parameter matters.
- **Čerenkov threshold:** condition is v > c/n (phase velocity), not v > c in vacuum; dispersion and absorption matter.
- **Transition radiation vs Čerenkov:** transition radiation arises at boundaries/inhomogeneities even without a single-medium Cherenkov threshold; do not merge the mechanisms.
- **Abraham–Minkowski:** do not present one momentum definition as universally correct; state the controversy and cite modern resolutions cautiously.
- **Classical FEL limits:** classical superradiance/bunching is not the full quantum laser theory; defer gain medium, cavity QED, and quantum statistics to D15/D21.
- **Synchrotron facility details:** do not turn D12 into an accelerator-engineering treatise; D45 owns lattices, RF systems, beam diagnostics.
- **Numerical results:** do not fabricate spectra, cross sections, gains, or facility parameters; quote only sourced values with uncertainty/calibration context.

## 11. Completion criteria for this treatise

All 15 parts developed; target 75,000 words; hierarchical TOC with ~300 leaf topics; `audit/PHYS-D12_AUDIT.md` signed off before COMPLETE status; `00_metadata.json` updated per installment.
