---
domain_id: AA-09-139
title: Solar Oscillations and Helioseismology
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [helioseismology, solar oscillations, p-modes, g-modes, sound speed, solar interior]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_oscillations_helioseismology.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Oscillations and Helioseismology

## Abstract

Helioseismology is the study of the Sun's interior using its natural
oscillations — acoustic (p-mode) and gravity (g-mode) waves that are
excited by turbulent convection near the surface and propagate through
the solar interior. By measuring the frequencies of millions of
oscillation modes, we can infer the sound-speed and density profiles
of the Sun's interior with remarkable precision, probing regions
inaccessible to direct observation. Helioseismology has revolutionized
our understanding of solar structure, rotation, and magnetic fields,
confirming the standard solar model and revealing the tachocline —
the thin shear layer where the solar dynamo operates. This treatise
covers solar oscillations, the physics of helioseismology, its
observational methods, and its discoveries.

## 1. Definition and scope

This domain covers solar oscillations (p-modes and g-modes) and
helioseismology: the study of the Sun's interior via oscillation
frequencies. It includes the physics of wave propagation, mode
classification, observational methods (Doppler imaging, intensity
photometry), inversion techniques, and discoveries about solar
structure, rotation, and magnetic fields. It connects to solar
structure (`solar_structure_internal_physics.md`) and energy
transport (`solar_energy_transport.md`).

## 2. Historical origins

- **Leighton, Noyes & Simon (1962)**: first detection of solar
  oscillations (5-minute period) using Doppler spectroscopy.
- **Ulrich (1970)**: theoretical interpretation as acoustic (p-mode)
  oscillations.
- **Deubner (1975)**: first spatially resolved observations of
  oscillations.
- **Duvall & Harvey (1983)**: discovery of global p-modes; opened
  the era of helioseismology.
- **Libbrecht & Woodard (1990)**: global helioseismology; precise
  frequency measurements.
- **SOHO/MDI (1996–present)**: continuous high-precision Doppler
  measurements; revolutionized helioseismology.
- **GONG (1995–present)**: ground-based network; continuous coverage.
- **BiSON (1992–present)**: resonant scattering spectrometer;
  long-term monitoring.
- **SDO/HMI (2010–present)**: higher-resolution oscillation
  measurements.
- **Solar Orbiter/PHI (2020–present)**: polar helioseismology.

## 3. Development of understanding

Solar oscillations were initially seen as noise in Doppler
measurements. Leighton et al. recognized them as coherent
oscillations; Ulrich interpreted them as acoustic modes trapped in
the solar interior. Duvall & Harvey's discovery of global modes
allowed systematic study. The development of inversion techniques
(Gough, Christensen-Dalsgaard) turned frequency measurements into
internal structure profiles. Helioseismology has become the primary
tool for probing the solar interior, complementing standard solar
models and neutrino measurements.

## 4. Fundamental physical principles

1. **Wave propagation in stratified medium.** Acoustic waves
   propagate in the solar interior; they are refracted by the
   increasing sound speed with depth, forming resonant cavities.
2. **Mode trapping.** p-modes are trapped between the surface and
   an inner turning point where their frequency equals the local
   acoustic cutoff frequency; g-modes are trapped in the radiative
   zone.
3. **Excitation.** Turbulent convection near the surface excites
   oscillations; modes are damped by radiative and turbulent
   viscosity.
4. **Resonant cavity.** The Sun acts as a resonant cavity;
   oscillations occur at discrete frequencies determined by the
   internal structure.
5. **Wave equation.** In the adiabatic approximation, the
   oscillation equations reduce to a Sturm-Liouville problem;
   eigenfrequencies depend on c(r), ρ(r), and Γ₁(r).
6. **Rotation splitting.** Solar rotation splits mode frequencies;
   splittings probe the internal rotation profile.

## 5. Mathematical foundations

### 5.1 Oscillation equations

For adiabatic oscillations, the displacement ξ satisfies:
$$\rho \frac{\partial^2 \xi}{\partial t^2} = -\nabla p' + \rho' \mathbf{g} + \frac{1}{\mu_0}(\nabla\times\mathbf{B}')\times\mathbf{B}$$

For non-magnetic, non-rotating Sun, the equations reduce to a
wave equation with sound speed c = √(Γ₁p/ρ):
$$\frac{\partial^2 \xi}{\partial t^2} = c^2 \nabla(\nabla\cdot\xi)$$

### 5.2 p-mode dispersion relation

For high-degree modes, the dispersion relation:
$$\omega^2 = c^2 k^2$$
where ω is angular frequency, k is wavenumber.

### 5.3 Mode frequencies

The eigenfrequencies ν_nlm depend on radial order n, angular degree
l, and azimuthal order m. For the Sun, p-modes have n ~ 1–30,
l ~ 0–1000, frequencies ~1–5 mHz.

### 5.4 Asymptotic relation

For high-degree p-modes, frequencies follow an asymptotic relation:
$$\nu_{nl} \approx \left(n + \frac{l}{2} + \epsilon\right)\Delta\nu - \left(l + \frac{1}{2}\right)^2 D_0$$
where Δν is the large separation (~135 μHz) and D₀ is related to
the sound-speed gradient.

### 5.5 Inversion

Helioseismic inversion uses the linear relationship between
frequency perturbations and structural perturbations:
$$\frac{\delta\omega_{nl}}{\omega_{nl}} = \int_0^{R_\odot} K_{nl}^{c^2}(r) \frac{\delta c^2}{c^2} dr + \int_0^{R_\odot} K_{nl}^{\rho}(r) \frac{\delta\rho}{\rho} dr$$
where K are sensitivity kernels. Inversions use regularized least
squares or optimally localized averages (OLA).

Worked example — sound speed at 0.5 R⊙: SSM gives T ~ 5.8×10⁶ K,
ρ ~ 20 kg m⁻³, μ ~ 0.6. Then $p = \rho kT/(\mu m_u) =
20\times1.38\times10^{-23}\times5.8\times10^{6}/(0.6\times1.66\times10^{-27})
\approx 1.6\times10^{12}$ Pa, and $c = \sqrt{\Gamma_1 p/\rho} =
\sqrt{(5/3)\times1.6\times10^{12}/20} \approx 3.7\times10^{5}$ m s⁻¹
= 370 km s⁻¹. SSM sound speed ranges ~10 km s⁻¹ at the surface
to ~500 km s⁻¹ in the core.

### 5.6 Rotation splitting

Mode frequencies split due to rotation:
$$\nu_{nlm} = \nu_{nl} + m\nu_{nl}\int_0^{R_\odot} K_{nl}^\Omega(r) \Omega(r) dr$$
Splittings probe the internal rotation profile Ω(r).

## 6. Physical mechanisms

### 6.1 p-modes (acoustic modes)

- **Restoring force**: pressure gradient.
- **Propagation**: acoustic waves; trapped between surface and
  inner turning point.
- **Frequencies**: ~1–5 mHz; periods ~3–15 min.
- **Sensitivity**: probe outer ~0.7 R⊙ well; limited sensitivity to
  core.
- **Excitation**: turbulent convection near surface.
- **Observations**: millions of modes; frequencies measured to
  ~0.1 μHz precision.

### 6.2 g-modes (gravity modes)

- **Restoring force**: buoyancy (gravity).
- **Propagation**: trapped in radiative zone; evanescent in
  convective zone.
- **Frequencies**: ~0.1–1 mHz; periods ~1–3 hours.
- **Sensitivity**: probe core directly; extremely hard to detect
  (surface amplitudes ~mm s⁻¹).
- **Status**: claimed detections (e.g., Fossat et al. 2017) but
  PRELIMINARY/CONTESTED.

### 6.3 Mixed modes

- Coupling of p-modes and g-modes in transition regions.
- Probe both envelope and core.
- Important for subgiant and red giant asteroseismology; less
  important for the Sun (p-modes dominate).

### 6.4 Mode excitation and damping

- **Excitation**: turbulent convection near surface; stochastic
  driving.
- **Damping**: radiative damping, turbulent viscosity, mode
  coupling.
- **Lifetimes**: ~days for low-degree modes; shorter for high-degree.

## 7. Classification systems

- By restoring force: p-modes (pressure), g-modes (gravity),
  f-modes (surface gravity).
- By degree: low-degree (l < 3, probe deep interior), medium-degree
  (3 < l < 200), high-degree (l > 200, probe outer layers).
- By radial order: n (number of nodes in radial direction).
- By sensitivity: core-sensitive (low-degree g-modes), envelope-
  sensitive (high-degree p-modes).
- By observability: easily detected (low-degree p-modes), difficult
  (high-degree, g-modes).

## 8. Observational evidence

- **p-mode frequencies**: millions of modes measured; frequencies
  known to ~0.1 μHz. DIRECTLY OBSERVED.
- **Mode splittings**: rotation and magnetic field effects.
  DIRECTLY OBSERVED.
- **f-modes**: surface gravity waves; probe surface structure.
  DIRECTLY OBSERVED.
- **g-modes**: claimed detections; PRELIMINARY/CONTESTED.
- **Sound speed profile**: inverted from p-mode frequencies;
  matches SSM to ~1%. OBSERVATIONALLY INFERRED.
- **Density profile**: inverted from frequencies; matches SSM.
  OBSERVATIONALLY INFERRED.
- **Rotation profile**: differential rotation in envelope;
  near-uniform in radiative zone; core rotation ~2–4× surface.
  OBSERVATIONALLY INFERRED.

## 9. Experimental methods

- **Doppler imaging**: measure line-of-sight velocity oscillations.
- **Intensity photometry**: measure brightness oscillations.
- **Ring-diagram analysis**: local helioseismology; probe specific
  regions.
- **Time-distance helioseismology**: measure wave travel times;
  probe subsurface structure.
- **Fourier analysis**: extract mode frequencies from power spectra.
- **Inversion**: infer internal structure from frequencies.
- **3D simulations**: model oscillation excitation and propagation.

## 10. Instrumentation and measurement

- **SOHO/MDI**: full-disk Doppler velocity; 1024×1024 pixels;
  1-minute cadence.
- **SOHO/GOLF**: resonant scattering spectrometer; low-degree
  modes; long-term stability.
- **SOHO/VIRGO**: intensity photometry; low-degree modes.
- **GONG**: ground-based network of 6 stations; continuous coverage.
- **BiSON**: two-station network; long-term monitoring.
- **SDO/HMI**: higher-resolution Doppler; vector magnetic field.
- **Solar Orbiter/PHI**: polar helioseismology.
- **DKIST**: high-resolution photospheric observations.

## 11. Theoretical models

- **Standard solar models**: predict oscillation frequencies;
  compared with observations.
- **Oscillation codes**: ADIPLS, POSC, Filou; compute eigenfrequencies.
- **Inversion codes**: RLS, OLA, MOLA; infer structure.
- **Excitation models**: stochastic excitation by convection.
- **Damping models**: radiative and turbulent damping.
- **Magnetic field effects**: perturbation of oscillation frequencies.

## 12. Important discoveries

- **5-minute oscillations**: Leighton et al. (1962) discovery;
  acoustic modes.
- **Global p-modes**: Duvall & Harvey (1983); opened helioseismology.
- **Tachocline**: sharp rotation transition at ~0.71 R⊙; dynamo site.
- **Core rotation**: near-uniform rotation in radiative zone;
  core ~2–4× surface rate.
- **Sound speed profile**: matches SSM to ~1%; confirms structure.
- **Density profile**: matches SSM; confirms mass distribution.
- **Solar oblateness**: measured via p-mode splittings; tests
  gravitational theories.
- **Magnetic field effects**: small perturbations to frequencies;
  probe subsurface fields.
- **g-mode claims**: Fossat et al. (2017) claimed detection;
  PRELIMINARY/CONTESTED.

## 13. Major scientific contributors

Leighton, Noyes & Simon (discovery), Ulrich (theory), Deubner
(first resolved observations), Duvall & Harvey (global modes),
Libbrecht & Woodard (precise frequencies), Christensen-Dalsgaard
(inversions, Model S), Gough (inversion theory), Bahcall (SSM
comparison), Howe (rotation profile), Schou (HMI helioseismology),
Kosovichev (local helioseismology), Zhao (time-distance), Gizon
(local helioseismology), Birch (ring-diagram analysis).

## 14. Important objects and systems

- Solar oscillations: p-modes, g-modes, f-modes.
- Helioseismology: study of solar interior via oscillations.
- Tachocline: shear layer at ~0.71 R⊙.
- Standard solar model: predicted internal structure.
- Sound speed profile: c(r) inferred from frequencies.
- Rotation profile: Ω(r) inferred from splittings.

## 15. Representative case studies

- **Tachocline discovery**: helioseismic inversion revealed sharp
  rotation transition at ~0.71 R⊙; dynamo site.
- **Core rotation**: near-uniform rotation in radiative zone;
  contradicts simple angular momentum conservation.
- **Abundance problem**: helioseismic c(r) disagrees with SSM
  using 3D photospheric abundances; unsolved tension.
- **Solar oblateness**: p-mode splittings measure J₂; tests
  gravitational theories.
- **g-mode detection**: claimed by Fossat et al. (2017) via GOLF;
  PRELIMINARY/CONTESTED.
- **Meridional circulation**: inferred from helioseismology;
  important for dynamo.

## 16. Current research

- g-mode detection: claimed but not confirmed at required precision.
- Core rotation: precise measurement of core rotation rate.
- Magnetic field effects: subsurface magnetic field inference.
- Meridional circulation: direct measurement and dynamics.
- Abundance problem: resolution of metallicity discrepancy.
- Local helioseismology: subsurface flows, sunspot structure.
- Polar helioseismology: Solar Orbiter/PHI measurements.

## 17. Competing theories / unresolved tensions

- **g-modes**: claimed detections vs. non-detections; status
  PRELIMINARY/CONTESTED.
- **Core rotation**: near-uniform vs. differential; mechanisms
  for angular momentum transport.
- **Abundance problem**: whether SSM metallicity or opacities are
  wrong.
- **Tachocline thickness**: sharp vs. gradual transition.
- **Meridional circulation**: single-cell vs. multi-cell models.

## 18. Uncertainties and observational limitations

- g-modes extremely hard to detect; surface amplitudes ~mm s⁻¹.
- p-modes probe mainly outer ~0.7 R⊙; limited core sensitivity.
- Mode frequencies affected by magnetic fields; systematic errors.
- Inversion is ill-posed; regularization required.
- Surface effects (superadiabatic layer) affect frequencies.
- Long-term stability of instruments required for precise
  frequencies.

## 19. Unsolved problems

1. Have g-modes been detected? What is the core rotation rate?
2. What is the exact structure of the tachocline?
3. How does the abundance problem affect the SSM?
4. What is the meridional circulation profile?
5. How do magnetic fields affect oscillation frequencies?
6. Can helioseismology probe the deep core directly?

## 20. Interdisciplinary relationships

- Stellar astrophysics: asteroseismology of other stars.
- Fluid dynamics: wave propagation, turbulence.
- Plasma physics: magnetic field effects.
- Mathematical physics: inverse problems, Sturm-Liouville theory.
- Solar physics: structure, rotation, magnetic fields.
- Heliophysics: connection to space weather.

## 21. Future research directions

- Next-generation helioseismology (e.g., improved space
  instruments).
- g-mode detection campaigns.
- Solar Orbiter/PHI polar helioseismology.
- Improved inversion techniques.
- Connection between helioseismology and dynamo models.
- Local helioseismology of active regions.
- Asteroseismology of Sun-like stars.

## 22. Comprehensive synthesis

Helioseismology has revolutionized our understanding of the solar
interior, providing precise measurements of sound speed, density,
rotation, and magnetic field effects. It has confirmed the standard
solar model, revealed the tachocline, and constrained core rotation.
While p-modes dominate observations, g-modes remain elusive but
promising for core diagnostics. Helioseismology is the primary tool
for probing the solar interior and connects directly to solar
structure, dynamics, and the dynamo. Modern instruments (SOHO/MDI,
GONG, BiSON, SDO/HMI) provide continuous high-precision data, while
3D simulations are improving our understanding of mode excitation
and damping.

## 23. Extended physical treatment

### 23.1 Detailed oscillation physics

Solar oscillations are standing waves trapped in the solar interior.
Three types:

**p-modes (pressure modes):**
- Restoring force: pressure gradient
- Propagate as acoustic waves; refracted by increasing sound speed
- Trapped between surface and inner turning point (where ω = c k_r)
- Frequencies ~1–5 mHz; periods ~3–15 min
- Probe outer ~0.7 R⊙ well; limited core sensitivity
- Millions of modes observed; frequencies to ~0.1 μHz

**g-modes (gravity modes):**
- Restoring force: buoyancy (gravity)
- Trapped in radiative zone; evanescent in convective zone
- Frequencies ~0.1–1 mHz; periods ~1–3 hours
- Probe core directly; surface amplitudes ~mm s⁻¹
- Very hard to detect; claimed detections PRELIMINARY/CONTESTED

**f-modes (surface gravity modes):**
- Restoring force: surface gravity and pressure
- Probe surface structure; shallow penetration

### 23.2 Detailed mode classification

Modes labeled by (n, l, m):
- n: radial order (number of radial nodes)
- l: angular degree (number of nodal lines on surface)
- m: azimuthal order (−l to +l)

Low-degree modes (l < 3): penetrate deep; probe core.
Medium-degree (3 < l < 200): probe intermediate depths.
High-degree (l > 200): probe outer layers.

The asymptotic relation for high-degree p-modes:

$$\nu_{nl} \approx \left(n + \frac{l}{2} + \epsilon\right)\Delta\nu
- \left(l + \frac{1}{2}\right)^2 D_0$$

where Δν ≈ 135 μHz is the large separation and D₀ relates to the
sound-speed gradient.

### 23.3 Detailed helioseismic inversion

Inversion uses the linear relationship between frequency perturbations
and structural perturbations:

$$\frac{\delta\omega_{nl}}{\omega_{nl}} = \int_0^{R_\odot}
K_{nl}^{c^2}(r)\frac{\delta c^2}{c^2}dr + \int_0^{R_\odot}
K_{nl}^{\rho}(r)\frac{\delta\rho}{\rho}dr$$

where K are sensitivity kernels. Inversion techniques:

- **Regularized least squares (RLS)**: minimizes residual with
  smoothness constraint.
- **Optimally localized averages (OLA)**: averages kernels to localize
  resolution.
- **MOLA**: multiplicative OLA; faster.
- **Bayesian methods**: incorporate prior information.

The inversion is ill-posed; regularization required. Resolution
~0.05–0.1 R⊙ in outer layers, poorer near core.

### 23.4 Detailed rotation measurements

Mode frequency splittings due to rotation:

$$\nu_{nlm} = \nu_{nl} + m\nu_{nl}\int_0^{R_\odot}
K_{nl}^{\Omega}(r)\Omega(r)dr$$

Splittings probe internal rotation profile Ω(r):

- **Convective envelope**: differential rotation; equator faster
  than poles (~25 vs ~35 days).
- **Tachocline**: sharp transition at ~0.71 R⊙.
- **Radiative zone**: near-uniform rotation; Ω ~ 430 nHz.
- **Core**: Ω ~ 2–4× surface rate; nearly uniform.

Meridional circulation also affects splittings; inferred from
frequency shifts.

### 23.5 Detailed magnetic field effects

Magnetic fields perturb oscillation frequencies:

- **Frequency shifts**: magnetic field changes sound speed and
  adds magnetic pressure; shifts frequencies by ~μHz.
- **Mode coupling**: magnetic field couples modes of different
  degrees; complicates analysis.
- **Subsurface fields**: helioseismology can probe magnetic fields
  below surface; sunspot fields measured.

### 23.6 Detailed g-mode search

g-modes are extremely hard to detect:

- **Surface amplitudes**: ~mm s⁻¹; buried in noise.
- **Lifetimes**: ~months; coherent signals needed.
- **Excitation**: uncertain; may be stochastic.
- **Claims**: Fossat et al. (2017) claimed detection via GOLF;
  PRELIMINARY/CONTESTED.

Future g-mode detection would probe core directly; key for
understanding core rotation and dynamics.

### 23.7 Detailed local helioseismology

Local helioseismology probes specific regions:

- **Ring-diagram analysis**: measures local frequency shifts in
  patches; probes subsurface flows and structure.
- **Time-distance helioseismology**: measures wave travel times;
  probes subsurface structure.
- **Helioseismic holography**: images subsurface structure.

Applications: sunspot subsurface structure, active region flows,
meridional circulation, supergranulation.

### 23.8 Detailed oscillation excitation and damping

- **Excitation**: turbulent convection near surface; stochastic
  driving; modes gain energy randomly.
- **Damping**: radiative damping (photons escape), turbulent
  viscosity, mode coupling.
- **Lifetimes**: ~days for low-degree modes; shorter for high-degree.
- **Line widths**: ~1 μHz for low-degree; broader for high-degree.

### 23.9 Detailed solar cycle helioseismology

Helioseismology probes cycle evolution:

- **Frequency shifts**: solar cycle changes frequencies by ~μHz;
  correlated with magnetic activity.
- **Meridional circulation**: varies over cycle; affects dynamo.
- **Tachocline**: magnetic field storage; dynamo site.
- **Core**: rotation rate may vary; g-modes needed.

### 23.10 Detailed helioseismic observations

- **Doppler imaging**: SOHO/MDI, GONG, BiSON, SDO/HMI; measure
  line-of-sight velocity oscillations.
- **Intensity photometry**: SOHO/VIRGO; brightness oscillations.
- **Ring-diagram analysis**: local frequencies; subsurface flows.
- **Time-distance**: wave travel times; subsurface structure.
- **Holography**: images subsurface structure.

### 23.11 Detailed mode physics

- **p-modes**: acoustic; ~1–5 mHz; probe outer 0.7 R⊙.
- **g-modes**: gravity; ~0.1–1 mHz; probe core; hard to detect.
- **f-modes**: surface gravity; probe surface.
- **Mixed modes**: p-g coupling; probe both envelope and core.

### 23.12 Detailed inversion results

- **Sound speed**: c(r) to ~0.5%; matches SSM to ~1%.
- **Density**: ρ(r) to ~few %; matches SSM.
- **Rotation**: Ω(r); differential envelope, uniform interior.
- **Tachocline**: sharp transition at ~0.71 R⊙.
- **Core**: rotation ~2–4× surface; nearly uniform.

### 23.13 Detailed mode excitation and damping

- **Excitation**: turbulent convection; stochastic driving.
- **Damping**: radiative, turbulent, mode coupling.
- **Lifetimes**: ~days for low-degree; shorter for high-degree.
- **Line widths**: ~1 μHz for low-degree; broader for high-degree.

### 23.14 Detailed solar cycle helioseismology

- **Frequency shifts**: ~μHz; correlated with activity.
- **Meridional circulation**: varies over cycle; affects dynamo.
- **Tachocline**: magnetic field storage; dynamo site.
- **Zonal flows**: migrate with activity belts.

### 23.15 Detailed helioseismology research frontiers

- g-mode detection: core rotation.
- Core dynamics: precise rotation profile.
- Magnetic field effects: subsurface fields.
- Meridional circulation: profile and dynamics.
- Abundance problem: metallicity resolution.
- Local helioseismology: subsurface flows.

## 27. Mode physics and the solar oscillation spectrum

The Sun's oscillation spectrum is rich and structured, and its
detailed interpretation requires understanding the mode taxonomy and
the physical mechanism of excitation.

**Mode types:** The dominant solar oscillations are acoustic p-modes
(pressure-restored), which propagate in the convection zone and
photosphere and are trapped between the surface and an inner turning
point set by the acoustic cutoff. Gravity g-modes, restored by
buoyancy in the radiative interior, are theoretically expected but
have not been unambiguously detected in the Sun — a major open problem
(UNKNOWN; see §30). Mixed modes, which behave as p-modes in the
convection zone and g-modes in the core, are prominent in evolved
stars but in the Sun appear only weakly near the center of the
p-mode spectrum; their absence at detectable amplitude is itself a
constraint on core structure (STRONGLY SUPPORTED INCOMPLETE).
F-modes, surface gravity modes, sample the near-surface layers and
are used to measure subsurface flows and the photospheric radius
(DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Mode excitation:** The p-modes are stochastically excited by
near-surface convection — turbulent granulation and supergranulation
inject energy over a broad frequency band, producing Lorentzian line
profiles in the power spectrum with lifetimes of days to weeks
(DIRECTLY OBSERVED; THEORETICALLY DERIVED). The excitation rate peaks
near 3 mHz (~5-minute period), which is why "5-minute oscillations"
are synonymous with solar p-modes. Mode linewidths increase with
frequency, reflecting stronger damping at higher frequencies
(MULTI-OBSERVATION SUPPORTED).

**Asymptotic theory:** For high-order, low-degree modes, eigenfrequencies
follow the asymptotic relation ν_nl ≈ (n + l/2 + ε) Δν − l(l+1) D0 +
…, where Δν is the large separation (~135 μHz for the Sun, set by
the acoustic travel time across the diameter), n is the radial
order, l the spherical degree, and ε, D0 are structure-dependent
parameters (THEORETICALLY DERIVED; DIRECTLY OBSERVED). The small
separation δν_nl = ν_nl − ν_{n−1,l+2} isolates core structure and is
a standard diagnostic of the central temperature gradient and
composition profile (MULTI-OBSERVATION SUPPORTED). This asymptotic
framework is what makes helioseismology of distant stars possible —
the same diagnostic relations applied to unresolved stellar disks
yield mean densities, ages, and internal rotation via asteroseismology
(Aerts et al. 2010).

**Mode visibility and leakage:** Solar oscillations are observed as
spherical-harmonic velocity fields on the visible disk. Because only
one hemisphere is visible and the spatial resolution is finite,
observed modes are mixtures of true spherical harmonics — "leakage"
introduces cross-talk between modes of different (l, m). HMI's
0.5-arcsec resolution reduces leakage compared to MDI's 4 arcsec,
improving mode purity (DIRECTLY OBSERVED; MULTI-OBSERVATION
SUPPORTED). Line-of-sight projection also couples radial and
horizontal velocity components, requiring geometric corrections
in the analysis pipeline.

## 28. Global helioseismology: frequency analysis in practice

Global helioseismology reduces full-disk Doppler observations to a set
of mode frequencies and splittings. The pipeline:

1. **Time series:** Full-disk Dopplergrams (e.g., HMI 45-second
   cadence, GONG 1-minute cadence, BiSON Sun-as-a-star) are spatially
   decomposed into spherical harmonics to isolate each (n, l, m) mode's
   time series.
2. **Power spectra:** Each mode's power spectrum is fit with a model
   line profile (typically asymmetric Lorentzian) to extract
   frequency, linewidth, and amplitude. Mode asymmetry — the excess
   power on one side of the line — is a known effect of the spatial
   correlation between excitation sources and is modeled empirically
   (DIRECTLY OBSERVED; STRONGLY SUPPORTED INCOMPLETE for the physical
   origin).
3. **Rotational splitting:** Each mode splits into 2l+1 components
   separated in frequency by the rotational splitting coefficient.
   Inverting the splittings yields the internal rotation profile
   Ω(r, θ) — the helioseismic rotation curve (DIRECTLY OBSERVED;
   MULTI-OBSERVATION SUPPORTED for r ≳ 0.2 R_sun).
4. **Structural inversions:** Frequency differences between the Sun
   and a reference model are inverted (via RLS or OLA methods) for
   sound-speed and density profiles c(r), ρ(r), and for the helium
   abundance in the convection zone (Y_CZ ≈ 0.248 ± 0.003;
   MULTI-OBSERVATION SUPPORTED — one of helioseismology's landmark
   results).

**Calibration and systematic errors:** The largest systematic is the
"surface term" — frequency shifts caused by near-surface physics
(superadiabatic convection, magnetic fields, atmospheric structure)
that are not captured by 1D models. Inversions must either restrict to
low-degree modes insensitive to the surface or apply empirical
corrections; residual surface-term uncertainty propagates into
inferred core properties (OBSERVATIONALLY INFERRED; KNOWN LIMITATION).

**Cycle dependence:** Mode frequencies vary with the solar activity
cycle by ~0.1–0.5 μHz, with high-degree modes shifting most — an
"activity effect" that is only partially understood and that must be
removed when comparing epochs for structural inversions
(MULTI-OBSERVATION SUPPORTED; CONTESTED for its physical origin —
proposed causes include magnetic perturbation of the near-surface
layers and changes in convection efficiency).

## 29. Local helioseismology: resolving subsurface structure

Global modes give spherically averaged structure; local
helioseismology uses wave travel times between surface points to
image localized subsurface anomalies.

**Time-distance helioseismology:** Cross-correlating Doppler signals
at pairs of surface points yields the travel-time curve τ(Δ, t) for
waves propagating at various distances Δ. Deviations from a quiet-Sun
reference reveal sound-speed and flow perturbations beneath active
regions — used to image emerging flux tubes before they reach the
surface, sunspot substructure, and the base of the convection zone
(DIRECTLY OBSERVED; Gizon & Birch 2005; MULTI-OBSERVATION SUPPORTED).

**Ring-diagram analysis:** Fourier-analyzing small patches (~15°×15°)
of the disk produces local power spectra in (k, ω) space. The
frequency shifts of these local modes relative to quiet-Sun values
diagnose local flows and structural perturbations — the technique
that established meridional circulation profiles, torsional
oscillation patterns, and the zonal-flow bands that migrate with the
dynamo (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED; Hindman et
al.; Hathaway).

**Far-side imaging:** Time-distance and holographic methods detect
active regions on the far side of the Sun before they rotate into
view — operationally important for space-weather forecasting
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED as a forecasting
tool, with skill documented for far-side active-region detection
since ~2000).

**Holography:** Phase-sensitive holography treats the observed wave
field as an interferogram and reconstructs subsurface sources and
scatterers — used to image emerging flux and to test local dynamo
theories (STRONGLY SUPPORTED INCOMPLETE).

## 30. The deep interior: rotation, composition, and the core

**Differential rotation:** Helioseismology established that the
convection zone rotates differentially (equator faster than poles,
as in the photosphere), while the radiative interior rotates nearly
uniformly at ~430 nHz (period ~27.3 days). The transition — the
tachocline — is a thin shear layer at r ≈ 0.70 R_sun, only ~0.05
R_sun thick (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**The core rotation controversy:** Early inversions (e.g., Elsworth
et al.; Couvidat et al.) suggested the core might rotate faster than
the radiative envelope, but modern HMI analyses with improved mode
sets find the core rotating at roughly the same rate as the
radiative zone, with no significant radial gradient — CONTESTED
between analyses, though the current consensus leans toward
near-uniform core rotation (STRONGLY SUPPORTED INCOMPLETE).

**Composition profile:** Helioseismology plus neutrino fluxes constrain
the helium abundance profile and confirm that the core is enriched in
helium from hydrogen burning (Y_core ≈ 0.64 vs. initial ~0.27;
MULTI-OBSERVATION SUPPORTED). The precise helium abundance in the
convection zone (Y_CZ) is a sensitive test of microscopic diffusion
and of the solar abundance problem — the discrepancy between
helioseismic Y_CZ and values derived from 3D spectral analyses of
photospheric lines (Asplund et al.) that predict a lower heavy-element
abundance Z and a shallower convection zone (CONTESTED; see
solar_structure_internal_physics.md and solar_nuclear_fusion.md).

**g-mode searches:** Gravity modes would directly probe the core's
stable stratification. Decades of searches with GOLF (SOHO), BiSON,
and GONG have produced candidate detections but no universally
accepted detection (UNKNOWN; PRELIMINARY claims exist, e.g., claimed
g-mode asymptotic spacing ~34 μHz from GOLF data, but remain
CONTESTED). The proposed dedicated g-mode mission (e.g., concepts like
SODHA or the low-frequency modes accessible from a Venus-trailing
orbit such as the former SOHO/L5 concepts) is motivated by this gap.

## 31. Magnetohelioseismology and wave-magnetic coupling

Magnetic fields perturb oscillation frequencies and eigenfunctions.
Inversions for subsurface magnetic field strength rely on the fact
that the Lorentz force modifies wave propagation — the "magnetic
perturbation" to frequencies is proportional to field strength in
the weak-field limit but saturates in strong-field regions
(THEORETICALLY DERIVED; STRONGLY SUPPORTED INCOMPLETE as a diagnostic).
Local helioseismology beneath sunspots and active regions shows
systematic travel-time anomalies that are consistent with both
thermal and magnetic perturbations — disentangling the two is an
active research problem (CONTESTED).

Wave absorption by magnetic fields is directly observed: p-modes are
partially absorbed in active regions, producing "acoustic halos" —
regions of enhanced high-frequency acoustic power surrounding active
regions — and "sunspot seismic halos" of reduced power within spots
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED). These phenomena
couple global oscillations to local magnetic structure and may
provide a seismic diagnostic of subsurface flux tubes.

## 32. Instrumentation and data sources for helioseismology

- **SOHO/MDI:** 96-minute cadence full-disk Dopplergrams (1996–2011);
  the foundational dataset for global helioseismology, GOLF
  (Na I D1/D2, 60-second cadence) for low-degree modes and g-mode
  searches, and VIRGO for irradiance context (DIRECTLY OBSERVED).
- **SOHO/GOLF:** Resonance-cell spectrometer measuring disk-integrated
  Doppler shifts of the Na D lines; sensitivity to low-degree modes
  and the primary instrument for g-mode searches (DIRECTLY OBSERVED).
- **SDO/HMI:** 45-second full-disk Dopplergrams at 0.5-arcsec
  resolution since 2010; the current standard for both global and
  local helioseismology (DIRECTLY OBSERVED).
- **GONG:** Six-site ground network (NSO/AURA); 1-minute Dopplergrams
  and magnetograms with near-continuous coverage since 1995; crucial
  for filling SDO data gaps and extending the time base (DIRECTLY
  OBSERVED).
- **BiSON (Birmingham Solar Oscillations Network):** Six-site
  resonant-scattering spectrometer network measuring Sun-as-a-star
  Doppler velocity via potassium lines; extremely stable, sensitive
  to low-degree modes and the longest-running helioseismic dataset
  (DIRECTLY OBSERVED).
- **SDO/AIA, Hinode, STEREO:** EUV imaging provides context for
  local-helioseismology interpretations (e.g., connecting travel-time
  anomalies to magnetic structures) though not primary Doppler
  diagnostics (DIRECTLY OBSERVED).
- **DKIST and future facilities:** High-resolution spectropolarimetry
  will resolve fine-scale oscillatory motions and wave propagation
  in magnetic elements — extending helioseismology to the scales of
  flux tubes and spicules (STRONGLY SUPPORTED INCOMPLETE; PRELIMINARY).

## 33. Helioseismology as a probe of stellar physics

The Sun is the only star whose internal structure can be mapped in
detail, making it the calibration point for all stellar models. The
lessons generalize: the asymptotic mode relation, the use of small
separations for core diagnostics, and the treatment of surface terms
are directly applicable to asteroseismology of solar-type stars
observed by Kepler, TESS, and PLATO (MULTI-OBSERVATION SUPPORTED;
Aerts et al. 2010). Discrepancies between helioseismic solar models
and spectroscopic abundance determinations — the "solar abundance
problem" — have forced revision of standard solar models and raised
questions about opacities, diffusion, and the equation of state that
propagate to all stellar modeling (CONTESTED; see
solar_structure_internal_physics.md).
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Aerts, Christensen-Dalsgaard & Kurtz, *Asteroseismology*
  (Springer, 2010).
- Gough, D. O., "Theoretical aspects of helioseismology," in
  *Hydrodynamic and Magnetodynamic Problems in the Sun and Stars*
  (1986).
- Christensen-Dalsgaard, J., *Lecture Notes on Stellar Oscillations*
  (2003).

### Review articles
- Christensen-Dalsgaard, J., "Helioseismology," Rev. Mod. Phys.
  74, 1073 (2002).
- Basu, S., "Global seismology of the Sun," Living Rev. Sol.
  Phys. 13, 2 (2016).
- Howe, R., "Solar interior structure and rotation," Living Rev.
  Sol. Phys. 6, 1 (2009).
- Gizon, L., & Birch, A. C., "Local helioseismology," Living Rev.
  Sol. Phys. 2, 6 (2005).
- Howe, R., "Solar interior rotation and dynamics," in *The Sun*
  (Cambridge, 2004).

### Original papers
- Leighton, R. B., Noyes, R. W., & Simon, G. W., "Velocity fields
  in the solar atmosphere. I. Preliminary report," ApJ 135, 474
  (1962).
- Ulrich, R. K., "The five-minute oscillations on the solar surface,"
  ApJ 162, 993 (1970).
- Deubner, F. L., "A study of the hydrostatic equilibrium and the
  energy balance of the solar photosphere..." Z. Astrophys. 17, 77
  (1969).
- Duvall, T. L. Jr., & Harvey, J. W., "Seismology of the sun,"
  Nature 302, 24 (1983).
- Libbrecht, K. G., & Woodard, M. F., "Solar seismic studies using
  Mount Wilson Observatory data," Nature 345, 779 (1990).
- Christensen-Dalsgaard, J., et al., "Model of solar oscillations,"
  J. Phys. Colloq. 38, C8-535 (1979).
- Dziembowski, W. A., Goode, P. R., & Schou, J., "Does the sun
  shrink with time?," ApJ 553, 897 (2001).
- Schou, J., et al., "Helioseismic investigation of the dynamics
  of solar active regions," ApJ 649, 1220 (2006).
- Fossat, E., et al., "Asymptotic g modes: evidence for a rotation
  rate of the solar core faster than the envelope," A&A 604, A40
  (2017).
- Howe, R., et al., "The dynamics of the solar radiative zone,"
  ApJ 491, 465 (1997).

### Mission documents / data releases
- SOHO/MDI, GOLF, VIRGO data archives.
- GONG data archive.
- BiSON data archive.
- SDO/HMI data via JSOC.
- Solar Orbiter/PHI data via ESA.

### Web resources
- Living Reviews in Solar Physics; Stanford helioseismology group;
  NSO GONG project.

## 24. Glossary

- **Helioseismology**: study of solar interior via oscillations.
- **p-mode**: acoustic oscillation mode; pressure restoring force.
- **g-mode**: gravity oscillation mode; buoyancy restoring force.
- **f-mode**: surface gravity wave mode.
- **Mode frequency**: eigenfrequency of oscillation mode.
- **Degree (l)**: angular degree; number of nodal lines on surface.
- **Order (n)**: radial order; number of nodes in radial direction.
- **Tachocline**: shear layer at ~0.71 R⊙.
- **Inversion**: inference of internal structure from frequencies.
- **Sound speed profile**: c(r) inferred from frequencies.
- **Rotation profile**: Ω(r) inferred from splittings.
- **Large separation**: Δν ~ 135 μHz; spacing between modes.
- **Small separation**: δν; sensitive to core structure.

## 25. Equation and symbol index

- ∂²ξ/∂t² = c²∇(∇·ξ) — wave equation
- ν_nl ≈ (n + l/2 + ε)Δν − (l + 1/2)²D₀ — asymptotic relation
- δω/ω = ∫K^{c²}δc²/c² dr + ∫K^ρ δρ/ρ dr — inversion
- ν_nlm = ν_nl + mν_nl∫K^Ω Ω dr — rotation splitting
- c = √(Γ₁p/ρ) — sound speed

Symbols: ξ (displacement), c (sound speed, m s⁻¹), ω (angular
frequency), k (wavenumber), n (radial order), l (angular degree),
m (azimuthal order), ν (frequency, Hz), Δν (large separation),
D₀ (asymptotic parameter), K (sensitivity kernel), Ω (rotation
rate), ρ (density), Γ₁ (adiabatic index), p (pressure).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Christensen-Dalsgaard (2002) for helioseismology review.
- Aerts et al. (2010) for asteroseismology.
- Gizon & Birch (2005) for local helioseismology.
- Basu (2016) for global helioseismology review.

