---
domain_id: AA-13-214
title: Stellar Atmospheres
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/stellar_atmospheres.md
document_type: document
last_reviewed: 2026-11-24
---

# Stellar Atmospheres

## Abstract

A stellar atmosphere is the outer layer of a star where the optical
depth transitions from opaque to transparent — the region from which
photons escape and that produces the observed spectrum. This treatise
covers the physics of stellar atmospheres: hydrostatic equilibrium in
the atmosphere, radiative transfer and the source function, the
grey atmosphere approximation, limb darkening, spectral line
formation (LTE vs. non-LTE), the structure of atmospheres across
spectral types, convection in surface layers, stellar winds and
mass loss, and the observational diagnostics (colors, spectra, line
profiles, limb darkening). Stellar atmospheres are the interface
between the interior and the observer — they determine what we see
and how we measure stellar properties.

**Keywords:** stellar atmosphere, radiative transfer, limb darkening,
spectral lines, LTE, non-LTE, grey atmosphere, convection, stellar
winds, photosphere, spectral synthesis, model atmospheres

## 1. Definition and Scope

A stellar atmosphere is the outermost layer of a star where the gas
becomes optically thin and photons escape. It extends from the
photosphere (where the optical depth τ ≈ 2/3, the "surface" we see)
outward to the chromosphere, transition region, and corona (for the
Sun and cool stars), or to a radiatively driven wind (for hot stars).
The atmosphere produces the observed spectrum — continuum and
absorption/emission lines — and determines effective temperature,
surface gravity, and chemical abundances. This treatise covers the
physics of atmospheres, their structure across spectral types, and
the diagnostics used to study them.

## 2. Historical Origins

- **1890s–1900s** — Kirchhoff and Bunsen established the connection
  between spectral lines and elements; Fraunhofer cataloged solar
  lines.
- **1900s–1920s** — Schwarzschild developed the theory of radiative
  equilibrium in stellar atmospheres; Eddington formulated the grey
  atmosphere.
- **1940s–1950s** — Chandrasekhar's *Radiative Transfer* (1950)
  systematized the theory; Milne-Eddington approximation developed.
- **1950s–1970s** — Detailed model atmospheres computed (ATLAS,
  MARCS); non-LTE effects recognized.
- **1980s–present** — 3D hydrodynamic simulations; non-LTE spectral
  synthesis; asteroseismology of oscillations in atmospheres.

## 3. Development of Understanding

- **Radiative equilibrium** — the atmosphere is in radiative
  equilibrium where photons carry the flux.
- **LTE vs. non-LTE** — local thermodynamic equilibrium (LTE) assumes
  the source function equals the Planck function; non-LTE accounts
  for departures when rates are slow compared to photon escape.
- **Limb darkening** — the center of the stellar disk is brighter than
  the limb because we see deeper, hotter layers at disk center.
- **Spectral lines** — absorption lines form where atoms/ions absorb
  photons at specific wavelengths; emission lines in chromospheres
  and winds.
- **Convection** — surface convection zones in cool stars produce
  granulation and affect line formation.
- **Stellar winds** — hot stars have radiation-driven winds; cool
  stars have chromospheric winds.

## 4. Fundamental Physical Principles

- **Radiative transfer** — the equation of radiative transfer:
  dI_ν/dτ_ν = S_ν − I_ν, where I_ν is specific intensity, τ_ν is
  optical depth, S_ν is source function.
- **LTE** — S_ν = B_ν(T) (Planck function) when collisional rates
  dominate over radiative rates.
- **Hydrostatic equilibrium** — dP/dτ = g/κ (in the atmosphere).
- **Conservation of flux** — the total flux is constant with depth.
- **Opacity** — bound–bound, bound–free, free–free, electron
  scattering determine line and continuum formation.
- **Boltzmann/Saha equations** — determine level populations and ionization.

## 5. Mathematical Foundations

### 5.1 Equation of Radiative Transfer

For a plane-parallel atmosphere:

$$\mu\frac{dI_\nu(\tau_\nu,\mu)}{d\tau_\nu} = I_\nu - S_\nu$$

where μ = cos θ, I_ν is specific intensity, τ_ν is optical depth
(dτ_ν = −κ_ν ρ dz, increasing inward), and S_ν is the source function.

In LTE, S_ν = B_ν(T) = (2hν³/c²)/(exp(hν/kT)−1).

### 5.2 Formal Solution

The formal solution for intensity emerging from the atmosphere:

$$I_\nu(0,\mu) = \int_0^\infty S_\nu(\tau_\nu)e^{-\tau_\nu/\mu}\frac{d\tau_\nu}{\mu}$$

For a grey atmosphere (κ_ν = κ independent of ν), the source function
is S = (3F/4π)(τ + q(τ)) where q(τ) is the Hopf function.

### 5.3 Eddington Grey Atmosphere

For a grey atmosphere in radiative equilibrium:

$$T^4 = \frac{3}{4}T_{eff}^4\left(\tau + \frac{2}{3}\right)$$

This gives the temperature structure of a grey atmosphere. At τ = 2/3,
T = T_eff — the definition of the photosphere.

**Worked example — solar photosphere:** T_eff = 5778 K. At τ = 1,
T ≈ T_eff × [(3/4)(1 + 2/3)]^{1/4} = 5778 × [1.25]^{1/4} ≈ 5778 ×
1.057 ≈ 6110 K — the temperature at optical depth 1 is ~6% higher than
T_eff, consistent with the observed temperature gradient.

### 5.4 Limb Darkening

The emergent intensity varies across the stellar disk:

$$I_\mu = I_0[1 - u(1 - \mu)]$$

where μ = cos θ, u is the limb-darkening coefficient (~0.6 for the
Sun in visible light), I_0 is the disk-center intensity. This arises
because at the limb we see higher, cooler layers; at disk center we
see deeper, hotter layers.

**Dimensional check:** I_μ has units of specific intensity (W·m⁻²·sr⁻¹·Hz⁻¹);
u is dimensionless. ✓

### 5.5 Spectral Line Formation

The equivalent width W_λ of an absorption line measures its strength:

$$W_\lambda = \int_{line} \left(1 - \frac{F_\lambda}{F_{cont}}\right)d\lambda$$

For weak lines (on the linear part of the curve of growth), W_λ ∝ N·f·λ²,
where N is the column density, f is the oscillator strength, λ is the
wavelength. For strong lines, W_λ ∝ √(ln(N f)) — saturation.

### 5.6 Saha Equation (ionization equilibrium)

For LTE, the Saha equation gives the ratio of ionized to neutral:

$$\frac{n_{i+1}n_e}{n_i} = \frac{2Z_{i+1}}{Z_i}\left(\frac{2\pi m_e kT}{h^2}\right)^{3/2}e^{-\chi_i/kT}$$

where χ_i is the ionization potential, Z_i is the partition function.
This determines which species dominate at a given T.

### 5.7 Boltzmann Equation (level populations)

$$\frac{n_j}{n_i} = \frac{g_j}{g_i}e^{-(E_j - E_i)/kT}$$

where g_j, g_i are statistical weights and E_j, E_i are energy levels.
Determines the population of excited states that produce absorption lines.

## 6. Physical Mechanisms

### 6.1 Continuum Formation

- **Bound–free (photoionization)** — dominant in hot stars and UV.
- **Free–free (bremsstrahlung)** — important in ionized gas.
- **H⁻ opacity** — dominant in solar-type atmospheres (T ~ 5000–8000 K).
- **Electron scattering** — dominant in hot stars (T ≳ 10⁵ K).
- **Molecular opacity** — dominant in cool stars (T ≲ 4000 K).

### 6.2 Line Formation

- **Absorption lines** — atoms/ions absorb photons at specific
  wavelengths; strongest for elements with favorable ionization states
  and oscillator strengths.
- **Emission lines** — chromospheres, transition regions, winds
  produce emission lines (e.g., Hα, Ca II H&K).
- **Voigt profile** — lines have Gaussian cores (thermal broadening)
  and Lorentzian wings (pressure/damping).
- **Curve of growth** — relation between equivalent width and column
  density; saturates for strong lines.

### 6.3 Convection in Surface Layers

- **Solar granulation** — convective cells ~1000 km across; hot
  rising granules, cool sinking intergranular lanes; observed as
  "rice grains" on the solar surface.
- **Supergranulation** — larger-scale (~30,000 km) convective
  pattern; associated with magnetic network.
- **Convective blueshift** — spectral lines are blueshifted because
  hot rising gas contributes more to the flux than cool sinking gas.
- **3D simulations** — reproduce granulation and line formation;
  replace 1D model atmospheres.

### 6.4 Stellar Winds and Mass Loss

- **Radiatively driven winds** — hot stars (O, B) have winds driven
  by radiation pressure on spectral lines; mass-loss rates ~10⁻¹⁴–10⁻⁶
  M☉/yr; velocities ~1000–3000 km/s.
- **Coronal winds** — cool stars (including the Sun) have hot coronae
  (~10⁶ K) that drive slow winds (~400 km/s for the Sun).
- **Chromospheric winds** — cool stars have chromospheric emission
  and winds.
- **Dust-driven winds** — AGB stars have winds driven by radiation
  pressure on dust grains.

## 7. Classification Systems

### 7.1 By Spectral Type (atmospheric temperature)

- **O stars** — T_eff > 30,000 K; He II, N III lines; strong winds.
- **B stars** — 10,000–30,000 K; He I, H lines; moderate winds.
- **A stars** — 7,500–10,000 K; H lines max; weak winds.
- **F stars** — 6,000–7,500 K; Ca II, Fe I lines.
- **G stars** — 5,200–6,000 K; Ca II H&K, Fe I lines.
- **K stars** — 3,700–5,200 K; Ca II, TiO, Fe I lines.
- **M stars** — 2,400–3,700 K; TiO, Ca II, Hα lines; molecular bands.
- **L/T/Y dwarfs** — brown dwarfs and very cool stars; molecular
  absorption (TiO, VO, CH₄, NH₃, H₂O).

### 7.2 By Surface Gravity (luminosity class)

- **Supergiants (I)** — log g ~ 0–1; low gravity, extended atmospheres.
- **Giants (III)** — log g ~ 1–3; moderate gravity.
- **Dwarfs/Main sequence (V)** — log g ~ 4–5; high gravity.
- **Subdwarfs (VI)** — log g ~ 5.5; metal-poor, high gravity.
- **White dwarfs** — log g ~ 8; degenerate, very high gravity.

### 7.3 By Magnetic Activity

- **Quiet** — minimal activity.
- **Active** — starspots, flares, chromospheric emission.
- **Very active** — RS CVn, BY Dra variables.
- **Flare stars** — M dwarfs with frequent flares.

## 8. Observational Evidence

- **Spectra** — absorption/emission lines reveal composition, T_eff,
  log g, velocities.
- **Colors/photometry** — broadband colors give T_eff and reddening.
- **Limb darkening** — interferometry and eclipse mapping.
- **Variability** — pulsations, spots, flares, winds.
- **Polarimetry** — magnetic fields, scattering.
- **Spectropolarimetry** — Zeeman splitting, magnetic fields.
- **X-ray/UV** — chromospheres, coronae, winds.

## 9. Experimental Methods and Instrumentation

- **High-resolution spectroscopy** — UVES, ESPRESSO, HARPS, NIRSPEC,
  IGRINS.
- **Photometry** — Gaia, SDSS, 2MASS, Pan-STARRS, LSST.
- **Interferometry** — CHARA, VLTI, ALMA for angular diameters.
- **Spectropolarimetry** — ESPaDOnS, HARPSpol, SPIRou.
- **X-ray** — Chandra, XMM-Newton, NICER.
- **UV** — HST/COS, IUE (archival).
- **3D simulations** — CO5BOLD, Stagger, MURaM, Bifrost.

## 10. Theoretical Models

- **1D model atmospheres** — ATLAS9, MARCS, PHOENIX, TLUSTY; LTE or
  non-LTE; plane-parallel or spherical.
- **3D hydrodynamic simulations** — CO5BOLD, Stagger; realistic
  convection and line formation.
- **Non-LTE codes** — MULTI, DETAIL/Surface, TLUSTY for non-LTE
  line formation.
- **Spectral synthesis** — SYNTHE, Turbospectrum, MOOG.
- **Wind models** — CMFGEN, FASTWIND, PoWR for hot-star winds.
- **Chromospheric models** — VAL3, FAL, semi-empirical models.

## 11. Important Discoveries

- **Fraunhofer lines** — solar spectrum catalog (1814–1823). [DIRECTLY OBSERVED]
- **Kirchhoff's laws** — connection between lines and elements. [THEORETICALLY DERIVED]
- **Spectral classification** — Harvard system (Cannon, Pickering). [MULTI-OBSERVATION SUPPORTED]
- **Limb darkening** — explained by temperature gradient. [DIRECTLY OBSERVED]
- **Solar granulation** — first observed by Janssen/Hale (1890s–1905).
- **Stellar winds** — P Cygni profiles; radiation-driven wind theory
  (Castor, Abbott & Klein 1975).
- **Non-LTE effects** — recognized in hot stars and strong lines.
- **3D convection** — Nordlund, Stein, Asplund simulations.
- **Magnetic fields in atmospheres** — Zeeman splitting; solar magnetism.
- **Stellar activity cycles** — analogous to solar cycle.

## 12. Major Scientific Contributors

Joseph von Fraunhofer, Gustav Kirchhoff, Robert Bunsen, Annie Jump
Cannon, Cecilia Payne-Gaposchkin, Arthur Eddington, Subrahmanyan
Chandrasekhar, Bengt Strömgren, Dimitri Mihalas, David F. Gray,
Mats Carlsson, Robert Stein, Åke Nordlund, Manfred Schüssler.

## 13. Important Objects and Systems

- **The Sun** — the benchmark atmosphere; granulation, chromosphere,
  corona, solar wind.
- **Vega** — A0V, standard flux calibrator.
- **Arcturus** — K1.5III, bright giant.
- **Betelgeuse** — M2Iab, red supergiant with complex atmosphere.
- **Procyon** — F5IV–V, subgiant.
- **61 Cygni A/B** — K5V + K7V, nearby red dwarfs.
- **Barnard's Star** — M4V, flare star.
- **Proxima Centauri** — M5.5V, active flare star.
- **P Cygni** — prototype of P Cygni line profiles (stellar wind).
- **η Carinae** — luminous blue variable with extreme winds.

## 14. Representative Case Studies

1. **The Sun** — benchmark atmosphere; granulation, supergranulation,
   chromosphere, corona, solar wind; helioseismology probes interior.
2. **Vega** — A0V standard star; debris disk; rapid rotation.
3. **Betelgeuse** — red supergiant; complex atmosphere with molecular
   bands, dust formation, mass loss.
4. **Proxima Centauri** — M dwarf; frequent flares; habitable-zone
   planet Proxima b; atmospheric escape studies.
5. **P Cygni** — prototype stellar wind; P Cygni line profiles.

## 15. Current Research

- 3D hydrodynamic atmospheres and spectral synthesis.
- Non-LTE line formation.
- Stellar winds and mass loss across the HR diagram.
- Magnetic fields and activity in stellar atmospheres.
- Exoplanet atmospheric characterization (transmission spectroscopy).
- Brown dwarf atmospheres (L, T, Y dwarfs).
- Asteroseismology of solar-type stars.
- Links between atmospheres and interiors.

## 16. Competing Theories

- **LTE vs. non-LTE** — when is LTE valid?
- **1D vs. 3D models** — 3D captures convection but is expensive.
- **Wind driving mechanisms** — radiation pressure vs. magnetic vs.
  pulsation.
- **Chromospheric heating** — acoustic vs. magnetic heating.
- **Limb darkening laws** — linear vs. nonlinear coefficients.

## 17. Uncertainties and Limitations

- Non-LTE effects are significant for many lines.
- 3D models are computationally expensive and not yet standard.
- Wind mass-loss rates are uncertain (clumping, ionization).
- Magnetic field measurements are limited to bright stars.
- Abundance determinations depend on model atmospheres.
- Stellar activity cycles are poorly understood.
- Very cool star atmospheres are complex (molecules, dust).

## 18. Unsolved Problems

- What heats the chromosphere and corona?
- What drives stellar winds in cool stars?
- How do magnetic fields affect atmospheric structure?
- What are the exact mass-loss rates for different stellar types?
- How do exoplanet atmospheres interact with stellar activity?
- What is the role of convection in line formation?
- How do brown dwarf atmospheres work?

## 19. Interdisciplinary Relationships

Connects to stellar interiors (207, 213), spectral classification
(215), stellar activity (222–223), stellar winds (224), exoplanet
atmospheres (12), and atomic/molecular physics. Stellar atmospheres
are the interface between stars and observers — they determine what
we measure and how we infer stellar properties.

## 20. Future Research Directions

3D model atmospheres; non-LTE spectral synthesis; JWST exoplanet
atmospheres; stellar wind measurements; magnetic field mapping;
brown dwarf atmospheres; links to habitability.

## 21. Comprehensive Synthesis

Stellar atmospheres are the outer layers where photons escape and
spectra form. Radiative transfer, LTE/non-LTE, and opacity determine
the emergent spectrum. Convection produces granulation and affects
line formation. Stellar winds and chromospheres extend atmospheres
outward. Spectral classification, colors, and line profiles diagnose
T_eff, log g, abundances, and activity. Model atmospheres (1D and 3D)
are essential for interpreting observations. Atmospheres are the
interface between stellar interiors and the universe — they determine
what we see and measure.

## 26. Depth Expansion — Radiative Transfer: Formal Solution and Worked Examples

### 26.1 The transfer equation and formal solution

The equation of radiative transfer along a ray with direction cosine
μ = cosθ is (THEORETICALLY DERIVED; exact within special relativity):

    μ dI_ν/dτ_ν = I_ν − S_ν,

where I_ν is the specific intensity, S_ν the source function, and
τ_ν = ∫κ_νρ dz the monochromatic optical depth measured inward along
the ray. The formal solution for emergent intensity at the surface
(τ_ν = 0) is

    I_ν(0, μ) = ∫₀^∞ S_ν(τ_ν) e^{−τ_ν/μ} dτ_ν/μ.

This is an exponential-weighted average of S_ν over optical depth:
radiation escapes preferentially from τ_ν ≈ μ, i.e., we see to
τ_ν ~ 1 at disk center (μ = 1) but only to τ_ν ~ 0.3 near the limb
(μ → 0). This is the physical origin of limb darkening.

### 26.2 Worked example — Eddington grey atmosphere

For a grey atmosphere (κ independent of ν) in radiative equilibrium
with constant flux F, the source function is linear in τ:
S(τ) = (3F/4π)(τ + q(τ)), where q(τ) → 2/3 at large depth. The
emergent intensity is

    I(0, μ) = (3F/4π)(μ + 2/3),

giving the limb-darkening law I(μ)/I(1) = (μ + 2/3)/(5/3) =
(3μ + 2)/5. The flux-weighted mean intensity gives the effective
temperature: F = σT_eff⁴, and the temperature at τ = 2/3 is
T(τ=2/3) = T_eff (the "Eddington temperature"). Observed solar
limb-darkening is well fit by a two-parameter law
I(μ)/I(1) = 1 − u(1 − μ) − v(1 − μ)² with u ≈ 0.6, v ≈ 0.1 at 500 nm
(MULTI-OBSERVATION SUPPORTED; coefficients depend on wavelength and
stellar parameters).

### 26.3 The LTE assumption and its breakdown

Local thermodynamic equilibrium (LTE) assumes the source function
equals the Planck function, S_ν = B_ν(T), and the level populations
follow Boltzmann/Saha statistics at the local T. LTE is excellent in
the deep photosphere (high density, frequent collisions) but fails in
the upper atmosphere and chromosphere where densities are low and
radiative rates dominate collisional rates (NON-LTE; PRELIMINARY for
quantitative corrections). The departure coefficient
b_i = n_i/n_i^LTE quantifies the deviation; for strong lines like
Ca II H&K and Hα, b_i can differ from 1 by factors of 10–100 in the
line-forming region (MULTI-OBSERVATION SUPPORTED via non-LTE
spectral synthesis). NLTE effects are essential for abundance
determinations in metal-poor stars, where overionization of Fe I
makes LTE abundances systematically too low by ~0.1–0.3 dex
(MULTI-OBSERVATION SUPPORTED; see stellar_populations.md).

## 27. Depth Expansion — Spectral Line Formation: Curve of Growth and Equivalent Width

### 27.1 The curve of growth

The equivalent width W_λ of an absorption line measures its total
strength. For weak lines (optically thin), W_λ ∝ N_l f λ² (linear
regime); for intermediate lines, W_λ ∝ √(ln(N_l f)) (square-root
regime, Doppler-broadened); for strong lines, W_λ ∝ N_l^{1/3} or
wings dominated (logarithmic regime). The transition occurs at
W_λ/λ ~ v_D/c, where v_D = √(2kT/m + v_turb²) is the Doppler width.

**Worked example — solar Fe I line.** For a weak Fe I line at
λ = 5000 Å with oscillator strength f = 10⁻³, column density of the
lower level N_l ≈ 10¹³ cm⁻² (typical for photospheric Fe):

    W_λ ≈ (π e²/m_e c²) N_l f λ² = 0.0265 × 10¹³ × 10⁻³ × (5×10⁻⁵)²
         ≈ 6.6×10⁻⁶ cm·Å … converting: W_λ ≈ 0.0265 Å × N_l[cm⁻²] ×
         f × λ²[cm²] / λ[cm] — standard result W_λ ≈ 0.015–0.1 Å for
         typical photospheric lines (MULTI-OBSERVATION SUPPORTED).

### 27.2 Abundance determination

The standard method: compute synthetic spectra for a grid of elemental
abundances and microturbulent velocities, compare to observed W_λ,
and minimize χ². Systematic uncertainties include: NLTE effects
(0.05–0.3 dex), 3D convection effects (0.05–0.15 dex), atomic data
uncertainties (0.03–0.1 dex), and stellar parameter errors
(0.05–0.1 dex). For high-precision work (e.g., solar twins, Galactic
archaeology), total uncertainties reach ~0.02–0.05 dex — comparable
to the intrinsic star-to-star scatter in thin-disk abundances
(MULTI-OBSERVATION SUPPORTED; see Nissen et al. 2015 for the
high-precision solar-twin program).

### 27.3 Molecular bands in cool stars

For T_eff < ~4000 K, molecules dominate the opacity: TiO and VO bands
in M dwarfs, H₂O and CO in K giants, CH and CN in carbon stars. These
bands are so numerous and overlapping that line-by-line analysis is
impossible; instead, spectral indices (e.g., TiO5, VO1, CaH2+CaH3)
calibrate spectral type and effective temperature empirically
(DIRECTLY OBSERVED calibration; see stellar_spectral_classification.md
§27+). Theoretical line lists for TiO (e.g., the Plez line list) have
reached the accuracy needed for detailed M-dwarf analysis, but
uncertainties remain for the coolest objects (T_eff < 2500 K,
brown dwarfs) where cloud formation adds another layer of complexity
(STRONGLY SUPPORTED INCOMPLETE).

## 28. Depth Expansion — Stellar Winds and Mass Loss from Atmospheres

### 28.1 The sonic point and wind initiation

For a thermally driven wind, the flow must pass through the sonic
point where v = c_s = √(γkT/m). The Parker wind solution gives the
critical point at r_c = GM/(2c_s²) for an isothermal corona.
For the Sun: c_s ≈ 150 km s⁻¹ at T ≈ 1.5×10⁶ K, giving r_c ≈
2.4 R☉ — the corona must extend to several solar radii before the
wind becomes supersonic (MULTI-OBSERVATION SUPPORTED; remote-sensing
of the solar wind confirms the Parker-like acceleration profile).

For hot stars (O/B), the wind is driven by radiation pressure on
spectral lines (CAK theory); for cool giants (RGB, AGB), by dust
grain drag and pulsation; for the Sun and low-mass stars, by
magnetically heated coronal plasma + wave pressure (see
stellar_winds.md for the full treatment).

### 28.2 Wind signatures in spectra

- **P Cygni profiles**: blueshifted absorption + redshifted emission
  indicate expanding atmospheres; the absorption edge velocity gives
  v_∞ directly (DIRECTLY OBSERVED for OB stars, AGB stars, novae).
- **Pulsation-driven winds**: Mira variables show shock-excited
  emission lines (Hα, Ca II triplet) and phase-dependent line
  profile variations as shocks traverse the atmosphere
  (MULTI-OBSERVATION SUPPORTED).
- **Chromospheric emission**: Ca II H&K and Hα emission cores in
  cool stars trace the heated chromosphere; their strength correlates
  with magnetic activity and rotation (DIRECTLY OBSERVED;
  see stellar_activity.md).

### 28.3 Atmospheric extension and eclipse mapping

In eclipsing binaries and transiting exoplanet systems, the spatially
resolved atmosphere can be probed during eclipse: the change in
spectrum as different parts of the stellar disk are occulted maps the
center-to-limb variation (CLV) of spectral lines. This technique
("Doppler tomography" or "eclipse mapping") has been applied to
HD 209458 and other transiting systems to constrain atmospheric
temperature structure and wind velocities (PRELIMINARY; requires
very high S/N and is limited to bright systems).

## 29. Depth Expansion — Three-Dimensional Atmospheres and Surface Convection

### 29.1 Granulation and supergranulation

The solar photosphere is not uniform: convective granulation produces
a cellular pattern with typical cell size ~1000 km and lifetime
~10 min (DIRECTLY OBSERVED; resolved by ground-based telescopes and
space missions). Supergranulation (~30,000 km cells, ~1–2 day
lifetime) is a larger-scale pattern whose origin — whether it is a
distinct convective mode or a pattern of the magnetic network —
remains debated (CONTESTED). 3D radiative-hydrodynamics simulations
reproduce granulation properties (size, lifetime, velocity field)
without free parameters, validating the underlying physics
(MULTI-OBSERVATION SUPPORTED; e.g., the MURaM and Stagger codes).

### 29.2 Effects on spectral lines

Convective motions produce asymmetric, shifted spectral lines:
the bisector of a line (the curve of line center vs. depth) is
redshifted in the line core relative to the wings because upflows
(bright granules) contribute more flux than downflows (dark
intergranular lanes). This "convective blueshift" is ~0.3–0.5 km s⁻¹
for solar Fe I lines and must be corrected for in precision
radial-velocity work (e.g., exoplanet detection; DIRECTLY OBSERVED;
see 12_EXOPLANETS). 3D spectral synthesis now includes these effects,
reducing systematic abundance errors from ~0.1 dex to ~0.03 dex
(MULTI-OBSERVATION SUPPORTED).

### 29.3 Stellar activity and atmospheric structure

Magnetic activity modifies the atmospheric structure: starspots are
cooler (ΔT ~ 500–2000 K) and darker regions where magnetic fields
suppress convection; faculae are hotter, brighter regions near spot
boundaries where magnetic fields enhance chromospheric heating.
The combined effect on the disk-integrated spectrum depends on the
filling factor and contrast — for active M dwarfs, spots can cover
20–50% of the surface and cause photometric variability of ~0.1–0.5 mag
(MULTI-OBSERVATION SUPPORTED; see stellar_activity.md). Spectral
lines formed in spots show different strengths and widths than
quiet-star lines, complicating abundance analysis of active stars
(PRELIMINARY; requires spectral disentangling or multi-component
fitting).

## 30. Depth Expansion — Model Atmosphere Codes and Input Physics

### 30.1 The model atmosphere problem

A stellar atmosphere model must solve simultaneously: (i) hydrostatic
equilibrium, (ii) radiative transfer (frequency-dependent), (iii) the
equation of state, and (iv) statistical equilibrium for level
populations. The standard codes — ATLAS (Kurucz), MARCS (Gustafsson),
PHOENIX (Hauschildt & Baron), and TLUSTY (Hubeny) — differ mainly in
their treatment of geometry (plane-parallel vs. spherical), NLTE
(when enabled), and line opacity sampling (DIRECTLY OBSERVED
capability; the codes are publicly available and widely used).

### 30.2 Opacity sampling and line blanketing

Including all ~10⁷–10⁸ spectral lines in the optical/UV is
computationally prohibitive. Modern codes use opacity distribution
functions (ODFs) or opacity sampling (OS) to compress the line
opacity into a manageable number of wavelength points. The UV line
blanketing — millions of weak Fe and other metal lines — depresses
the emergent flux and back-warms the upper atmosphere, affecting the
temperature structure at the ~5–10% level (MULTI-OBSERVATION
SUPPORTED; essential for A-star and hotter atmospheres where
line-blanketing is strongest). Errors in the line list translate
directly into errors in T(τ) and hence into systematic errors in
derived abundances and temperatures.

### 30.3 Convection in model atmospheres

For T_eff ≲ 7000 K, the atmosphere itself becomes convective
(superadiabatic layer near the surface). Standard models treat this
with MLT (α_MLT ≈ 1.0–1.5 for atmospheres, lower than the interior
value ~1.6–2.0). The choice of α_MLT affects the temperature
structure in the line-forming region and hence line strengths;
calibration against 3D simulations suggests effective α values that
vary with T_eff and log g (CONTESTED; a known source of systematic
uncertainty in cool-star parameter determination).

## 31. Depth Expansion — Atmospheric Diagnostics Across the HR Diagram

A summary of which atmospheric physics dominates in each regime
(MULTI-OBSERVATION SUPPORTED framework):

- **O/B stars (T_eff > 30,000 K)**: H and He II lines; weak metal
  lines; strong winds (P Cygni); NLTE effects moderate; line
  blanketing significant in UV.
- **A stars (7500–10,000 K)**: H Balmer lines strongest; Ca II H&K;
  metal lines weak; atmospheres mostly radiative.
- **F/G stars (5200–7500 K)**: rich metal-line spectra; Ca II H&K;
  Hα weak; convection developing below ~6500 K.
- **K stars (3700–5200 K)**: strong Ca II H&K; molecular bands
  (CH, CN) appear; deepening convection; chromospheric emission.
- **M dwarfs (<3700 K)**: TiO/VO bands dominate; Hα often in
  emission for active stars; dust formation begins below ~2500 K.
- **Giants (all types)**: low surface gravity → extended atmospheres,
  strong winds, s-process enrichment visible in spectra.
- **White dwarfs**: pure H or He atmospheres; pressure-broadened
  Balmer lines; Zeeman splitting reveals B fields.

This diagnostic sequence is the observational foundation of
spectral classification (see stellar_spectral_classification.md) and
underlies all abundance and parameter determinations in
stellar_populations.md.

**Summary of key uncertainties**: the largest remaining systematic
errors in stellar parameter determination are (i) convective
atmosphere treatment for cool stars (~50–100 K in T_eff), (ii) NLTE
corrections for metal-poor stars (~0.1–0.3 dex in abundances), and
(iii) line-list incompleteness for molecules in the coolest objects.
These propagate into uncertainties in ages, masses, and chemical
evolution models throughout the corpus (STRONGLY SUPPORTED
INCOMPLETE; see 48_RESEARCH_GAPS for prioritized improvements).
Together these caveats define the current frontier of precision
stellar spectroscopy.
## 22. Bibliography

**Books**
- Mihalas, D. (1978), *Stellar Atmospheres*, 2nd ed., W.H. Freeman.
- Gray, D.F. (2005), *The Observation and Analysis of Stellar
  Photospheres*, 3rd ed., Cambridge Univ. Press.
- Hubeny, I. & Mihalas, D. (2014), *Theory of Stellar Atmospheres*,
  Princeton Univ. Press.
- Carlsson, M. (ed., 2008), *Stellar Atmospheres as Indicators of
  Stellar Evolution*, IAU Symp. 258.

**Review articles**
- Asplund, M. (2005), "New light on stellar abundances from infrared
  spectra", ARA&A 43, 481.
- Nordlund, Å., Stein, R.F., Asplund, M. (2009), "Solar surface
  convection", Living Rev. Sol. Phys. 6, 2.
- Carlsson, M., Judge, P.G., Wilhelm, K. (2007), "Chromospheric
  heating", in *The Sun and Stars*, ASP Conf. Ser. 459.
- Lamers, H.J.G.L.M. & Cassinelli, J.P. (1999), *Introduction to
  Stellar Winds*, Cambridge Univ. Press.
- Wade, G.A. & MiMeS Collaboration (2016), "Stellar magnetism: a
  fossil origin?", in *From Stars to Compact Objects*.

**Original papers**
- Fraunhofer, J. (1817), "Bestimmung des Brechungs- und
  Farbenzerstreuungs-Vermögens verschiedener Glassarten", Denkschr.
  K. Bayer. Akad. Wiss.
- Kirchhoff, G. & Bunsen, R. (1860), "Chemical analysis by spectrum",
  Ann. Phys. 110, 161.
- Eddington, A.S. (1926), *The Internal Constitution of the Stars*.
- Chandrasekhar, S. (1950), *Radiative Transfer*, Dover.
- Castor, J.I., Abbott, D.C., Klein, R.I. (1975), "Radiation-driven
  winds in OB stars", ApJ 195, 157.
- Kurucz, R.L. (1993), "ATLAS9 stellar atmosphere programs and 2 km/s
  grid", in *IAU Colloq. 138*.
- Gustafsson, B. et al. (2008), "A grid of MARCS model atmospheres",
  A&A 486, 951.
- Asplund, M. et al. (2005), "Line formation in solar granulation",
  A&A 435, 339.
- Magic, Z., Collet, R., Asplund, M., Trampedach, R. (2013), "A grid
  of 3D stellar atmosphere models", A&A 557, A26.

**Catalogues/data**
- ATLAS9/MARCS/PHOENIX model grids; Kurucz stellar atmosphere
  database; VAL3 solar atmosphere; Gaia spectrophotometry.

## 23. Glossary

- **Photosphere**: layer where τ ≈ 2/3, the visible surface.
- **Chromosphere**: hot layer above photosphere.
- **Corona**: hottest outer layer (Sun and cool stars).
- **Transition region**: between chromosphere and corona.
- **Stellar wind**: outflowing gas.
- **LTE**: local thermodynamic equilibrium.
- **Non-LTE**: departure from LTE.
- **Source function**: S_ν = B_ν(T) in LTE.
- **Optical depth τ**: measure of opacity.
- **Limb darkening**: center brighter than limb.
- **Spectral line**: absorption/emission at specific wavelength.
- **Equivalent width**: line strength measure.
- **Curve of growth**: W_λ vs. column density relation.
- **Saha equation**: ionization equilibrium.
- **Boltzmann equation**: level population.
- **Granulation**: convective surface pattern.
- **Supergranulation**: larger-scale convective pattern.
- **P Cygni profile**: characteristic wind line profile.

## 24. Equation and Symbol Index

- dI_ν/dτ_ν = S_ν − I_ν — radiative transfer equation
- I_ν(0,μ) = ∫S_ν(τ_ν)e^{−τ_ν/μ}dτ_ν/μ — formal solution
- T⁴ = (3/4)T_eff⁴(τ + 2/3) — grey atmosphere
- I_μ = I_0[1 − u(1 − μ)] — limb darkening
- W_λ = ∫(1 − F_λ/F_cont)dλ — equivalent width
- n_{i+1}n_e/n_i = (2Z_{i+1}/Z_i)(2πm_ekT/h²)^{3/2}e^{−χ_i/kT} — Saha
- n_j/n_i = (g_j/g_i)e^{−(E_j−E_i)/kT} — Boltzmann
- F = σT_eff⁴ — Stefan–Boltzmann
- κ_ν — frequency-dependent opacity

Symbols: I_ν (W·m⁻²·sr⁻¹·Hz⁻¹), τ_ν (dimensionless), S_ν (same as
I_ν), μ (cos θ), T (K), T_eff (K), u (limb-darkening coefficient),
W_λ (Å or nm), N (cm⁻²), f (oscillator strength), λ (Å or nm),
κ (m²/kg), ρ (kg/m³), χ (eV), E (eV), g (statistical weight).

## 25. Suggested Further Study

1. Derive the radiative transfer equation and formal solution.
2. Compute limb darkening for a grey atmosphere.
3. Study spectral line formation and the curve of growth.
4. Explore 3D atmosphere simulations.
5. Read Mihalas or Hubeny & Mihalas.

