---
domain_id: AA-09-127
title: Solar Structure and Internal Physics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [standard solar model, hydrostatic equilibrium, equation of state, opacity, solar interior, neutrino problem, SSM]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/solar_structure_internal_physics.md
document_type: document
last_reviewed: 2026-11-24
---

# Solar Structure and Internal Physics








## Abstract

The Sun's interior cannot be observed directly; its structure is inferred
from the combination of stellar evolution theory, the equation of state of
ionized matter, laboratory nuclear reaction rates, helioseismology, and
solar neutrino measurements. The standard solar model (SSM) predicts a
dense, hot core fusing hydrogen to helium, a radiative energy-transport
zone occupying most of the radius, a thin convective envelope, and a photosphere
that emits the Sun's visible spectrum. This treatise reviews the physical
principles and governing equations of solar structure — hydrostatic
equilibrium, mass conservation, energy transport, the equation of state, and
nuclear energy generation — the observational constraints (luminosity,
radius, effective temperature, neutrino fluxes, p-mode frequencies), the
history of the model from Lane and Emden through Bahcall and collaborators,
and the current state of agreement and residual tensions (the metallicity
problem, the tachocline, the core rotation profile).

## 1. Definition and scope

This domain covers the Sun's one-dimensional radial structure: the core,
radiative zone, tachocline, convective zone, photosphere as the inner
boundary of the atmosphere proper, and the external layers treated elsewhere
in this department (see `solar_atmosphere.md`, `photosphere.md`,
`chromosphere.md`, `solar_corona.md`). "Solar structure" here means the
static, spherically symmetric zeroth-order model plus its principal
non-spherical perturbations (rotation, magnetic fields, element diffusion).

Scope exclusions: detailed atmospheric spectropolarimetry, coronal heating,
and space weather are treated in sibling domains.

## 2. Historical origins

- **Alhazen and early spectroscopy (10th–17th c.)**: Ibn al-Haytham's *Kitab
  al-Manazir* established geometric optics of the eye; Galileo's telescopic
  observations (1610) showed sunspots — evidence that the Sun is not a
  featureless celestial sphere.
- **Newton's spectrum (1666)** and Fraunhofer's line catalog (1814–15)
  provided the observational substrate of photospheric spectroscopy.
- **Larmor and von Helmholtz contraction hypothesis (1850s)**: Kelvin and
  Helmholtz proposed the Sun is powered by gravitational contraction. For a
  self-gravitating sphere, the Kelvin–Helmholtz luminosity gives a
  Kelvin–Helmholtz timescale of only ~10^7 years, inconsistent with
  geological and biological clocks. The problem remained open until nuclear
  energy was identified.
- **Mayer, Eddington, and the nuclear hypothesis (1920s)**: Eddington in
  1920 proposed hydrogen-to-helium conversion as the stellar energy source;
  Atkinson and Houtermans (1929) and Gamow (1928) proposed quantum tunneling
  through the Coulomb barrier.
- **Hale's work (1908–1925)**: Hale established the 22-year magnetic cycle,
  Zeeman splitting in sunspots (demonstrating intense magnetic fields), and
  the phenomenon now called the Hale cycle.
- **Bahcall's standard solar models (1960s–present)**: John Bahcall and
  collaborators constructed the first modern SSMs; neutrino predictions
  drove the "solar neutrino problem" resolved by neutrino oscillations
  (SNO, 2001–2002).

## 3. Development of scientific understanding

The modern picture emerged in stages: Eddington's stellar model (1926) used
radiation pressure; Chandrasekhar developed the polytropic equation of state;
Schwarzschild (1906) first applied stellar structure equations to the Sun and
concluded a gaseous body with a hot core could radiate for geological
timescales. Post-WWII, the completion of the p-p chain reaction rates by
Fowler and collaborators, plus the discovery that the Sun's chemical
composition is ~71% H / ~27% He by mass, fixed the inputs. Helioseismology
(Duvall & Harvey 1983; Libbrecht & Woodard 1990; SOHO/MDI and GONG from
1995–96) then provided direct measurements of the interior sound-speed
profile, transforming SSMs from extrapolations into testable physical
models. The SNO neutrino measurements confirmed that neutrinos oscillate,
closing the neutrino deficit problem and validating the core temperature and
density at the ~1% level.

## 4. Fundamental physical principles

1. **Gravitational equilibrium (hydrostatic balance).** At every radius r
   the inward gravitational force per unit volume ρ g balances the outward
   pressure gradient:
   dp/dr = −G M(r) ρ / r² .
   The Sun is within ~10⁻³ of exact balance at all times.
2. **Mass continuity.** The Sun has negligible ongoing accretion, so
   dM/dr = 4π r² ρ and M(0)=0, M(R⊙)=M⊙.
3. **Energy transport.** Energy generated in the core (L ≈ L⊙ ≈ 3.828×10²⁶ W)
   is carried outward by radiation (diffusion) in the radiative zone and by
   convection in the outer envelope.
4. **Nuclear statistical equilibrium.** The core composition is set by
   hydrogen burning over ~10¹⁰ yr.
5. **Electron degeneracy is negligible** in the Sun (unlike white dwarfs);
   electrons are nearly fully ionized and behave classically with small
   quantum corrections.
6. **Virial theorem.** For the Sun, U ≈ −2 (K + U_int), and the total
   luminosity is powered by the small residual of nuclear energy release per
   unit rest mass (ε ≈ 0.007 c² per unit mass of hydrogen burned).
7. **Stellar evolution on the main sequence.** The Sun burns hydrogen in a
   core that grows in mass with time as hydrogen is depleted; luminosity
   rises ~10% per Gyr.

## 5. Mathematical foundations

The four coupled stellar-structure equations (in Lagrangian or Eulerian
form):

### 5.1 Mass conservation

$$\frac{dM}{dr} = 4\pi r^{2}\rho(r),\qquad M(0)=0,\ M(R_\odot)=M_\odot = 1.9885\times10^{30}\ \mathrm{kg}.$$

### 5.2 Hydrostatic equilibrium

$$\frac{dp}{dr} = -\frac{G M(r)\rho(r)}{r^{2}} .$$

Derivation: consider a shell of thickness dr, area dA, mass dm = ρ dA dr.
Forces: pressure from below p(r+dr) dA pushes up, pressure from above p(r)
dA pushes down, gravity −G M(r) dm / r² pulls down. Balance:
[p(r+dr)−p(r)] dA = −G M(r) ρ dA dr / r², i.e. dp/dr = −GMρ/r².

Worked example: at r = R⊙/2 ≈ 3.48×10⁸ m, M(r) ≈ 0.39 M⊙
(≈ 7.8×10²⁹ kg), ρ ≈ 150 kg m⁻³ (SSM). Then
g = GM(r)/r² ≈ 6.674×10⁻¹¹ × 7.8×10²⁹ / (3.48×10⁸)² ≈ 4.3×10² m s⁻².
A pressure scale height H = p/(ρg); for p ~ 10¹⁶ Pa at that depth,
H ~ 10¹⁶/(150 × 430) ≈ 1.5×10¹¹ m — larger than the radius, indicating the
core pressure gradient is dominated by the high central pressure. Near the
surface H shrinks to ~150–200 km (photospheric scale height), which is why
the photosphere is geometrically thin.

### 5.3 Energy conservation

$$\frac{dL}{dr} = 4\pi r^{2}\rho(r)\,\epsilon(r)$$

where L(r) is the luminosity crossing radius r and ε(r) is the net specific
energy generation rate (W kg⁻¹). For the Sun, L(R⊙) = L⊙ =
3.828×10²⁶ W. Since ε ≈ 0 in the envelope, L is essentially constant
outside the core.

### 5.4 Energy transport

Radiative diffusion:

$$\frac{dT}{dr} = -\frac{3}{16\pi a c}\frac{\kappa(r)\rho(r) L(r)}{r^{2}T^{3}},$$

where a = 4σ/c = 7.566×10⁻¹⁶ J m⁻³ K⁻⁴ is the radiation constant, c the
speed of light, κ(r) the Rosseland mean opacity (m² kg⁻¹), and T the
temperature. This equation is derived from the frequency-integrated
radiative transfer equation in the diffusion approximation (valid when the
optical depth τ ≫ 1).

Convective transport (when the radiative gradient exceeds the adiabatic
gradient):

$$\nabla_{\rm rad} \equiv \frac{d\ln T}{d\ln p}\Big|_{\rm rad} > \nabla_{\rm ad},$$

with $\nabla_{\rm ad} = (\gamma-1)/\gamma$ for an ideal monatomic gas
(γ = 5/3, so ∇_ad ≈ 0.4; in the partially ionized envelope ∇_ad ≈ 0.2–0.3).

### 5.5 Equation of state

The pressure is the sum of gas and radiation pressure:

$$p = \frac{\rho k_B T}{\mu m_u}\left(1+\sum_i \frac{x_i Z_i^2}{1}\right) + \frac{aT^{4}}{3}$$

more precisely, for a fully ionized mixture,

$$p = \frac{\rho k_B T}{\mu_e m_u} + \frac{\rho k_B T}{\mu_I m_u} + \frac{a T^4}{3},$$

where μ_e ≈ 1.18 and μ_I ≈ 1.29 for solar composition (X=0.71, Y=0.27,
Z=0.02 by mass), m_u the atomic mass unit, k_B Boltzmann's constant.

Corrections include Coulomb interactions (Debye–Hückel / OPAL equation of
state), electron degeneracy (small but non-negligible in the core), and
pressure ionization effects in the envelope. Modern SSMs use OPAL or
MHD EOS tables.

### 5.6 Nuclear energy generation

The p-p chain (see `solar_nuclear_fusion.md` for details) gives an effective
rate approximately

$$\epsilon_{pp} \approx \epsilon_0 \, \rho X^2 T_6^{-2/3} \exp\left(-\frac{33.8}{T_6^{1/3}}\right)\ \mathrm{W\ kg^{-1}}$$

up to normalization (the weak ppI branch dominates; the temperature
exponent ν ≈ 4). The CNO cycle contributes ~1–2% of solar luminosity and
dominates in more massive stars.

## 6. Physical mechanisms: the layers

Standard solar model (Bahcall et al.; Christensen-Dalsgaard et al.):

| Region | Fractional radius | Fractional mass | Character |
|---|---|---|---|
| Core (H burning) | 0–0.20–0.25 | 0–0.34–0.35 | T_c ≈ 1.57×10⁷ K, ρ_c ≈ 150–160 g cm⁻³ |
| Radiative zone | ~0.25–0.71 | ~0.35–0.98 | T decreases outward; κ dominated by bound-bound/bound-free absorption |
| Tachocline | ~0.70–0.72 | — | Thin shear layer between rigid rotation and differential envelope |
| Convective zone | ~0.71–1.0 | ~0.98–1.0 | Superadiabatic near surface; ∇_rad > ∇_ad |
| Photosphere | R⊙ | — | T_eff ≈ 5772 K; τ_Rosseland ≈ 1 |

Key numbers (SSM, e.g. Bahcall 2005; Asplund et al. 2009 composition):
L⊙ = 3.828×10²⁶ W; R⊙ = 6.957×10⁸ m; M⊙ = 1.9885×10³⁰ kg;
T_eff = 5778 K (photosphere); T_c ≈ 1.57×10⁷ K; ρ_c ≈ 153 g cm⁻³;
age of Sun ≈ 4.57–4.60 Gyr; central H mass fraction X_c ≈ 0.34.

## 7. Governing equations: notes on validity and limits

- Hydrostatic equilibrium is an excellent approximation (dynamical timescale
  ~1 h ≪ nuclear timescale ~10¹⁰ yr).
- Spherical symmetry is broken by rotation (v_eq ≈ 2 km s⁻¹, oblateness
  ~10⁻⁷) and magnetic fields; these are perturbations of order 10⁻⁵ or less
  energetically but dynamically important for activity.
- The 1D model assumes no mixing except microscopic diffusion; real mixing
  occurs at the tachocline, in convective overshoot, and possibly in the
  radiative zone ("extra mixing" hinted by light-element depletion).
- The diffusion approximation for radiative transport fails where τ < ~10,
  i.e. near the surface — handled by atmosphere models.
- The equation of state near the surface involves partial ionization and
  molecular formation; modern EOS tables handle this.

## 8. Physical mechanisms: energy transport details

**Radiative zone.** Energy is carried by photons diffusing outward. The
mean free path of a photon at the base of the radiative zone is ~1 cm;
the total number of scatterings/absorption-emission cycles from core to
surface is ~10⁴–10⁵, giving a random-walk time of ~10⁵ yr. The opacity is
dominated by bound-bound and bound-free transitions of C, N, O and other
metals (Z elements) — this is why the "metallicity" (Z/X ratio) is a
critical SSM input. Electron scattering contributes ~20% of opacity in the
deep interior.

**Convective zone.** The Schwarzschild criterion is exceeded because the
high opacity of partially ionized H and He makes ∇_rad > ∇_ad. Convection
is efficient (nearly adiabatic) except in the thin superadiabatic surface
layer. Mixing-length theory (MLT) parameterizes convective flux; modern
SSMs use the Canuto–Mazzitelli or MLT formulations calibrated to the solar
radius and luminosity.

**Tachocline.** At r ≈ 0.71 R⊙ the rotation profile transitions from
near-uniform rotation in the radiative zone to latitudinal differential
rotation in the envelope. The tachocline is thin (perhaps < 0.02 R⊙) and is
widely believed to be where the solar dynamo operates.

## 9. Classification systems

- By energy source: hydrogen burning (main sequence) vs. later He/C burning
  (post-main-sequence).
- By transport mode: radiative vs. convective core/envelope combinations.
- By evolutionary state: zero-age main sequence (ZAMS) vs. present Sun.
- Model variants: "standard" (no overshoot, no rotation) vs. "non-standard"
  (overshoot, rotation, magnetic fields, accretion history).

## 10. Observational evidence

- **Total luminosity and radius**: precisely measured (L⊙ to ~0.01%,
  R⊙ to ~10⁻⁵ relative via TIM/SORCE and astrometry). DIRECTLY OBSERVED.
- **Spectrum**: photospheric absorption lines fix T_eff and surface
  abundances; the solar spectrum is the reference for stellar spectroscopy.
  DIRECTLY OBSERVED.
- **Solar neutrinos**: Homestake, Kamiokande, Super-Kamiokande, SNO,
  Borexino measure pp, pep, ⁷Be, ⁸B neutrino fluxes. Borexino measured the
  complete pp-chain spectrum including the pp and pep components,
  confirming the SSM energy-generation picture. MULTI-OBSERVATION
  SUPPORTED / DIRECTLY OBSERVED (counts).
- **Helioseismology**: p-mode frequencies (~10⁶ modes) constrain the
  sound-speed profile c(r) = sqrt(Γ₁ p/ρ) and the density profile ρ(r).
  DIRECTLY OBSERVED frequencies; interior profiles OBSERVATIONALLY INFERRED.
- **Solar oblateness and gravitational harmonics**: Picard/SODISM and
  helioseismic splitting measure J₂ ~ 2×10⁻⁷. DIRECTLY OBSERVED.

## 11. Experimental methods

- Ground-based and space-based photometry/spectroscopy (SOHO/VIRGO,
  SDO/HMI, BiSON, GONG, BBSO).
- Neutrino detectors: radiochemical (Homestake, Gallex/GNO, SAGE,
  Borexino) and Cherenkov (Kamiokande, Super-K, SNO).
- Asteroseismology of Sun-like stars provides analog constraints.

## 12. Instrumentation and measurement

- **SOHO/MDI and SDO/HMI**: Michelson Doppler Imagers measuring Doppler
  velocity and magnetic field at ~1 arcsec resolution; helioseismic
  pipelines invert frequencies to c(r), ρ(r).
- **GONG/BiSON**: global networks of resonant-scattering spectrometers and
  Doppler monitors providing nearly continuous coverage.
- **Borexino**: liquid-scintillator detector at Gran Sasso measuring
  low-energy solar neutrinos with unprecedented precision.
- **PICARD/SODISM**: measures solar radius and irradiance from space.
- **SDO/AIA, Hinode**: multi-wavelength EUV imaging for atmospheric structure
  (companion domains).

## 13. Theoretical models

- **Standard Solar Models** (Bahcall series; Christensen-Dalsgaard et al.
  1996, "Model S"): calibrated to L⊙, R⊙, Z/X, and age.
- **3D hydrodynamic simulations** of the surface convection zone and
  atmosphere; these predict surface abundances that differ from 1D
  spectroscopy, feeding the "abundance problem" (see §20).
- **Rotating/magnetic SSMs**: include angular momentum transport and
  magnetic field effects; still under development.

## 14. Important discoveries

- **Helioseismic inversion of the tachocline** (1990s): revealed the sharp
  transition at 0.71 R⊙, confirming the site of the dynamo.
- **Resolution of the solar neutrino problem** (2001–2002, SNO): the
  measured neutrino fluxes matched SSM predictions once neutrino flavor
  oscillation was accounted for, validating the core temperature to ~1%.
- **Detection of gravity modes (g modes)**: claimed by several groups
  (e.g., Fossat et al. 2017 via GOLF) but remains PRELIMINARY/CONTESTED.
- **Core rotation**: helioseismology suggests the core rotates at most
  ~2–4× the surface rate (nearly uniform), contradicting simple angular
  momentum conservation expectations. MULTI-OBSERVATION SUPPORTED.

## 15. Major scientific contributors

Eddington (stellar models), Chandrasekhar (EOS, polytropes), Schwarzschild
(first solar model), Gamow & Atkinson (tunneling), Bethe (p-p and CNO
rates, Nobel 1967), Bahcall (SSM series), Christensen-Dalsgaard (Model S,
helioseismology), Duvall & Harvey (p-mode discovery), Libbrecht & Woodard
(global helioseismology), JCD? — also: Ulrich (p-mode theory, 1970),
Leibacher & Stein (p-mode excitation), Buldgen, Basu (inversions),
Gizon & Birch (local helioseismology), Deloye? No. The neutrino side:
Davis (Homestake), Koshiba (Kamiokande), McDonald (SNO), Bellini/Borexino
team.

## 16. Important objects and systems

The Sun is unique among accessible stars: we resolve its disk, measure its
oscillations, and detect its neutrinos. The Sun's internal structure is
the Rosetta Stone for all main-sequence stars of ~1 M⊙.

## 17. Representative case studies

- **The neutrino problem (1968–2002)**: Homestake measured ~1/3 of predicted
  flux; Kamiokande ~1/2; SNO's neutral-current measurement proved the
  missing neutrinos changed flavor. Bahcall's models were vindicated.
- **The abundance problem (2005–present)**: 3D photospheric spectroscopy
  (Asplund et al.) gives Z/X ~ 0.018 vs. older 1D value ~0.023; SSMs with
  the lower metallicity disagree with helioseismic c(r) by ~1–2%. Standard
  resolution attempts: enhanced diffusion, accretion of metal-poor material
  in the early Sun, opacity revisions (O/Ne/Mg opacity ~10–15% increase
  proposed), or underestimated surface abundances. CONTESTED — currently
  unsolved.

## 18. Current research

- High-precision p-mode and g-mode searches; SDO/HMI and future
  instruments.
- Neutrino spectroscopy of CNO-cycle neutrinos (Borexino detected CNO
  neutrinos ~2020, PRELIMINARY→STRONGLY SUPPORTED INCOMPLETE).
- 3D stellar evolution models and improved opacities.
- Solar core rotation and magnetic field generation via MHD simulations.

## 19. Competing theories / unresolved tensions

- **Metallicity/abundance problem**: whether helioseismic discrepancy is
  due to wrong surface Z, wrong opacities, or wrong mixing. CONTESTED.
- **Tachocline thickness and dynamics**: whether it is a sharp or gradual
  transition; role of meridional circulation and magnetic fields.
- **g-mode detection**: claims from GOLF data; not yet confirmed at the
  level needed for precision core diagnostics.
- **Solar "faint young Sun" paradox**: at 4 Gyr ago L⊙ was ~25–30% lower;
  how Earth's climate stayed warm is a planetary-science question but
  depends on the luminosity evolution computed here. STRONGLY SUPPORTED.

## 20. Uncertainties and observational limitations

- No direct imaging of the interior; all structure is inverse-problem
  inference.
- g modes (which probe the core directly) are extremely hard to detect
  (surface amplitudes ~mm s⁻¹, lifetimes ~months).
- Neutrino measurements give only a few integral constraints on T(r), ρ(r)
  in the core.
- The photospheric abundance scale has systematic uncertainties at the
  ~10–20% level for individual elements.
- Magnetic fields, turbulence, and rotation are treated perturbatively;
  their cumulative effect on structure is not fully known.

## 21. Unsolved problems

1. Precise core rotation rate and its history.
2. Thickness and internal dynamics of the tachocline.
3. Resolution of the metallicity problem.
4. Whether the Sun had a fully convective early phase and how its
   lithium/beryllium depletion maps to the history of mixing.
5. Origin of the Sun's surface helium abundance anomaly (Y_surf ≈ 0.248
   vs. primordial 0.25 with diffusion).
6. Whether accretion of planetesimals or metal-poor gas occurred during
   the Sun's early life.

## 22. Interdisciplinary relationships

- Stellar astrophysics: the Sun is the calibration star for all stellar
  models; asteroseismology of exoplanet host stars uses solar physics.
- Nuclear physics: reaction rates (S-factor, screening) from laboratory
  experiments.
- Plasma physics: transport coefficients, MHD.
- Planetary science: solar luminosity evolution and climate.
- Particle physics: neutrino masses and mixing parameters from solar
  neutrinos.

## 23. Future research directions

- Next-generation helioseismology (e.g., improved space Doppler imagers,
  possibly a Solar Dynamics Observatory successor).
- Neutrino spectroscopy: precision CNO neutrino fluxes will test the
  metallicity directly.
- 3D stellar evolution codes coupling hydrodynamics, rotation, and
  magnetism.
- Solar g-mode detection campaigns.

## 23. Extended physical treatment

### 23.1 Detailed derivation of the hydrostatic equation

Starting from the Euler equation in spherical symmetry for a static
star, the radial momentum balance for a mass shell of thickness dr,
cross-sectional area A, and mass dm = ρ A dr is

$$(p+dp)A - pA - \frac{GM(r)dm}{r^2} = 0$$

Dividing by A dr and taking dr → 0 gives

$$\frac{dp}{dr} = -\rho\frac{GM(r)}{r^2} = -\rho g(r).$$

The pressure scale height follows as

$$H_p(r) = \frac{p}{|dp/dr|} = \frac{p r^2}{GM(r)\rho}.$$

At the photosphere H_p ≈ 150 km; at the base of the convection zone
(r ≈ 0.71 R⊙) H_p ≈ 50,000–80,000 km. The pressure at the base of
the convection zone is ~10¹³–10¹⁴ Pa, and the pressure at the center
is ~2.5×10¹⁶ Pa. The ratio of central to surface pressure is of order
10¹⁰, while the central density (~150 g cm⁻³) exceeds the photospheric
density (~10⁻⁷ kg m⁻³ ≈ 10⁻¹⁰ g cm⁻³) by ~10²⁰.

### 23.2 Detailed opacity sources

The Rosseland mean opacity κ_R in the solar interior is a weighted
harmonic mean over frequency:

$$\frac{1}{\kappa_R} = \frac{\int_0^\infty \frac{1}{\kappa_\nu}
\frac{\partial B_\nu}{\partial T} d\nu}{\int_0^\infty
\frac{\partial B_\nu}{\partial T} d\nu}.$$

In the deep core (T ~ 10⁷ K, ρ ~ 150 g cm⁻³), electron scattering
dominates, with κ_es ≈ 0.02(1+X) m² kg⁻¹ ≈ 0.035 m² kg⁻¹ for X = 0.34.
In the radiative zone, bound-free and bound-bound transitions of
C, N, O, Ne dominate; κ_R ranges from ~0.1–10 m² kg⁻¹. Near the base
of the convection zone there is a characteristic opacity peak (the
"Z-bump") caused by partial ionization of heavy elements; this bump
helps set the depth of the convection zone. This is why the
photospheric metallicity Z/X is a critical SSM input: changing Z/X
from 0.023 to 0.018 changes the predicted convection-zone depth and
sound-speed profile in ways that helioseismology can detect.

### 23.3 Detailed nuclear energy generation in the core

The energy generation rate per unit mass ε(r) peaks at the center
(ε_c ≈ 10–20 W kg⁻¹) and falls steeply with radius. Integrating
4πr²ρε dr over the Sun yields L⊙. The temperature exponent of the
p-p chain is ν ≈ 4: a 1% increase in core temperature raises the
energy generation rate by ~4%, while a 1% decrease lowers it by ~4%.
This steep dependence provides a powerful thermostat: if the core
heats, expansion cools it; if it cools, contraction heats it.

The fraction of energy carried by each neutrino species (per the
SSM, Bahcall et al. 2001): pp neutrinos ~91.7% of flux, pep ~0.4%,
⁷Be ~7.4%, ⁸B ~0.005%, hep ~10⁻⁷, CNO ~0.8%. The energy carried away
by neutrinos totals ~2% of the luminosity; the remaining ~98% is
thermalized in the Sun and eventually radiated from the
photosphere.

### 23.4 The Kelvin–Helmholtz timescale in detail

If the Sun were powered by gravitational contraction, the available
energy is the gravitational binding energy. For a uniform-density
sphere of mass M and radius R,

$$|U| = \frac{3GM^2}{5R} \approx 2.3\times10^{41}\ \mathrm{J}.$$

Dividing by L⊙ = 3.828×10²⁶ W gives τ_KH ≈ 6×10¹⁴ s ≈ 1.9×10⁷ yr —
much shorter than the geological age of Earth (~4.5 Gyr) and the
Sun's inferred age (~4.57 Gyr). This discrepancy, known since the
late 19th century, is what forced the adoption of nuclear energy as
the solar power source. Even accounting for the fact that only half
the released gravitational energy is radiated (virial theorem), the
timescale remains ~10⁷–10⁸ yr, far too short.

### 23.5 Detailed helioseismic structure of the interior

The sound speed profile c(r) = √(Γ₁p/ρ) ranges from ~10 km s⁻¹ at the
photosphere to ~500 km s⁻¹ in the core. Helioseismic inversions
(SOI/MDI, GONG, BiSON) map c(r) to ~0.5% precision throughout the
Sun. Key features:

- **Base of convection zone**: c(r) profile shows a sharp transition
  at r ≈ 0.713 R⊙ where ∇ changes character. This agrees with SSM
  predictions to ~0.1% in radius.
- **Tachocline**: rotation profile Ω(r) changes from differential
  (latitude-dependent) in the envelope to nearly uniform in the
  radiative zone over a layer ~0.02–0.05 R⊙ thick.
- **Core**: rotation rate Ω_core ≈ 2–4× Ω_surface; nearly uniform
  within errors. Whether the core rotates rigidly or differentially
  remains under investigation via g-mode searches.

The small separations δν (differences between modes of degree l and
l+2 with the same radial order) are particularly sensitive to the
core; they confirm the SSM's central hydrogen abundance to ~1%.

### 23.6 The metallicity/abundance problem in detail

The "solar abundance problem" arose when 3D hydrodynamic
photospheric models (Asplund et al. 2009) revised the solar surface
abundances downward: Z/X ≈ 0.0183 versus the older 1D value
Z/X ≈ 0.0230. Standard solar models built with the lower metallicity
predict a shallower convection zone and a different c(r) than
helioseismology measures. The discrepancy is ~1–2% in c(r) near the
base of the convection zone — small but highly significant given the
measurement precision.

Proposed resolutions include: (a) increased opacity of O, Ne, and
Mg by ~10–15% (theoretical opacity calculations revised upward);
(b) accretion of metal-poor material during the Sun's early life;
(c) enhanced microscopic diffusion; (d) remaining systematic errors
in 3D abundance determinations; (e) missing physics in the SSM
(e.g., rotation, magnetic fields, waves). This problem is currently
unsolved and is one of the most active areas of solar physics.
CNO neutrino measurements (Borexino, 2020) provide a direct probe of
the core metallicity and may arbitrate between models.

### 23.7 Long-term evolution of the Sun's interior

Over the Sun's ~10 Gyr main-sequence lifetime, the core hydrogen
mass fraction declines from X ≈ 0.71 (ZAMS) to X_c ≈ 0.34 today,
and will reach ~0 at the end of the main sequence. Luminosity
increases roughly linearly with time at ~10% per Gyr. The convection
zone deepens slightly as the Sun evolves. Element settling (diffusion)
alters surface abundances: helium sinks, metals sink, producing a
surface helium abundance Y_s ≈ 0.248 versus the primordial
Y ≈ 0.25 — a subtle but measured effect (helioseismic Y_s =
0.2485 ± 0.0035). Lithium is depleted by a factor ~150 relative to
meteorites due to convective mixing at the base of the convection
zone; beryllium depletion is much smaller, constraining the depth
of mixing.

## 24. Additional numerical detail

### 24.1 Central conditions and gradients

Representative SSM values at the center: T_c ≈ 1.57×10⁷ K,
ρ_c ≈ 153 g cm⁻³, p_c ≈ 2.5×10¹⁶ Pa, X_c ≈ 0.34. The pressure and
density scale roughly exponentially with a scale length comparable
to R⊙; the temperature declines more slowly because radiation
diffusion is efficient. The central energy generation rate is
ε_c ≈ 10–20 W kg⁻¹, and the nuclear burning timescale
τ_nuc = εc²M/L ≈ 10¹⁰ yr sets the main-sequence lifetime.

The mean molecular weight in the core is μ ≈ 0.6–0.7 (higher than
the surface μ ≈ 1.3 because helium accumulates); this affects the
equation of state and sound speed. Element diffusion slowly
increases μ in the core and decreases it near the surface over
the Sun's lifetime.

### 24.2 Helioseismic sound-speed profile

Inversions give c(r) = √(Γ₁p/ρ) with ~0.5% precision. Representative
values: c ≈ 500 km s⁻¹ at r = 0 (core), ~400 km s⁻¹ at 0.2 R⊙,
~300 km s⁻¹ at 0.5 R⊙, ~200 km s⁻¹ at 0.7 R⊙, ~10–20 km s⁻¹ at the
photosphere. The sound-speed gradient dc/dr is largest near the
surface; the second derivative shows a feature at the base of the
convection zone. The agreement between observed and SSM c(r) is
typically ~0.1–1%, with discrepancies concentrated near the
convection-zone base (the abundance problem).

### 24.3 Density and temperature profiles

ρ(r) declines from ~150 g cm⁻³ at center to ~10⁻⁴ kg m⁻³ at
photosphere — 15 orders of magnitude. T(r) declines from
1.57×10⁷ K to 5778 K — factor ~2700. The temperature gradient is
steeper in the envelope than the core; the density gradient is
steepest near the surface. These profiles are tightly constrained
by helioseismology: the sound speed c² = Γ₁p/ρ and the buoyancy
frequency N² = g(1/Γ₁ dlnp/dr − dlnρ/dr) are measured directly.

### 24.4 Neutrino flux predictions

SSM neutrino flux predictions (Bahcall et al. 2001, updated):
pp: 5.95×10¹⁰ cm⁻² s⁻¹; pep: 1.4×10⁸; ⁷Be: 4.86×10⁹;
⁸B: 5.05×10⁶; hep: 7.9×10³; CNO: ~5×10⁸ (model-dependent).
Measured values (Borexino, Super-K, SNO) agree within ~5–10% after
oscillation corrections. The ⁸B flux is the most precisely
measured (~3%); pp flux measured by Borexino (~2020) confirms
the SSM.

### 24.5 The Sun's age and calibration

The SSM is calibrated to four observables: L⊙, R⊙, surface Z/X,
and age (4.567 Gyr from meteoritic Pb-Pb dating). The calibration
determines the initial helium abundance Y₀ ≈ 0.27 and the mixing-
length parameter α ≈ 1.8–2.0. Small changes in inputs produce
small changes in outputs; the model is remarkably robust.

### 24.6 Future solar evolution

Over the next ~5 Gyr, the Sun will: (a) slowly brighten ~10% per
Gyr; (b) deplete core hydrogen; (c) expand slightly; (d) eventually
exhaust core H and begin shell burning, becoming a subgiant then
red giant with R ~ 100–200 R⊙; (e) ignite helium in a degenerate
core (helium flash); (f) ascend the AGB; (g) shed envelope as a
planetary nebula; (h) leave a ~0.6 M⊙ carbon-oxygen white dwarf.
Earth will become uninhabitable in ~1–2 Gyr as the Sun brightens
and oceans evaporate — long before engulfment.

### 24.7 Open questions in solar structure

1. Core rotation rate and its history (g-modes needed).
2. Tachocline thickness and dynamics.
3. Metallicity/abundance problem.
4. Whether the Sun had a fully convective early phase.
5. Surface helium abundance anomaly.
6. Late accretion of metal-poor material.
7. Role of magnetic fields and waves in structure.

## 25. Comprehensive synthesis

The Sun's internal structure is a triumph of multi-constraint modeling:
laboratory nuclear physics sets the energy source; stellar structure
equations set the profile; helioseismology measures it; neutrinos verify
the core. The model is accurate to ~1% in c(r) and ~few % in ρ(r), with the
abundance problem as the principal residual tension. The Sun thus serves as
the benchmark for stellar structure theory, and its internal dynamics —
particularly rotation and magnetism at the tachocline — remain at the
frontier of solar physics.

## 25. Bibliography

### Books
- Bahcall, J. N., *Neutrino Astrophysics* (Cambridge, 1989).
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Kippenhahn & Weigert, *Stellar Structure and Evolution* (Springer).
- Aerts, Christensen-Dalsgaard & Kurtz, *Asteroseismology* (Springer, 2010).
- Maeder, *Physics, Formation and Evolution of Rotating Stars* (Springer).

### Review articles
- Bahcall, J. N., Pinsonneault, M. H., & Basu, S., "Solar models: current
epoch and uncertainties," ApJ 555, 990 (2001).
- Basu & Antia, "Helioseismology and solar abundances," Phys. Rep. 457,
  217 (2008).
- Christensen-Dalsgaard, "Helioseismology," Rev. Mod. Phys. 74, 1073 (2002).
- Asplund, Grevesse & Sauval, "The solar chemical composition," Space Sci.
Rev. 129, 69 (2007).

### Original papers
- Bahcall, J. N., et al., "Standard solar models," ApJS 165, 400 (2006).
- Asplund, M., et al., "The chemical composition of the Sun," ARA&A 47, 481
  (2009).
- Fukuda, Y., et al. (Super-Kamiokande), "Solar ⁸B and hep neutrino
  measurements," PRL 86, 5651 (2001).
- Aharmim, B., et al. (SNO), "Measurement of the rate of ν_e + d → p + p +
e⁻ + ν̄_e interactions," PRL 87, 071301 (2001).
- Bellini, G., et al. (Borexino), "First evidence of pep solar neutrinos by
direct detection in Borexino," PRL 108, 051302 (2012).
- Borexino Collaboration (Agostini et al.), "Experimental evidence of
  neutrinos produced in the CNO fusion cycle in the Sun," Nature 587, 577
  (2020).
- Fossat, E., et al., "Asymptotic g modes: evidence for a rotation rate of
the solar core faster than the envelope," A&A 604, A40 (2017). [PRELIMINARY]

### Mission documents / data releases
- SOHO/MDI and GONG frequency tables (public helioseismic archives).
- SDO/HMI data via JSOC.
- Borexino data releases via collaboration publications.

### Web resources
- NASA/ESA SOHO mission page; Stanford helioseismology group pages.

## 26. Glossary

- **SSM**: standard solar model — calibrated 1D stellar structure model.
- **Helioseismology**: study of solar interior via acoustic oscillation
  frequencies.
- **p-mode**: pressure (acoustic) oscillation mode; p for pressure.
- **g-mode**: gravity (buoyancy) oscillation mode; probes core.
- **Tachocline**: thin shear layer at ~0.71 R⊙ separating radiative and
  convective rotation regimes.
- **Rosseland mean opacity**: frequency-integrated opacity weighting
  harmonic mean; κ_R.
- **Mixing-length theory (MLT)**: parameterized convection model.
- **Metallicity (Z)**: mass fraction of elements heavier than helium;
  Z/X is the heavy-element to hydrogen ratio.

## 27. Equation and symbol index

- dM/dr = 4πr²ρ — mass conservation
- dp/dr = −GMρ/r² — hydrostatic equilibrium
- dL/dr = 4πr²ρε — energy generation
- dT/dr = −(3κρL)/(16πac r²T³) — radiative diffusion
- ∇_rad > ∇_ad — convection criterion
- ε_pp ≈ ε₀ρX²T₆^(−2/3)exp(−33.8/T₆^(1/3)) — p-p chain rate
- c² = Γ₁p/ρ — adiabatic sound speed (helioseismology)

Symbols: r (m), ρ (kg m⁻³), p (Pa), T (K), M (kg), L (W), κ (m² kg⁻¹),
ε (W kg⁻¹), Γ₁ (adiabatic index), ∇ ≡ dlnT/dlnp.

## 28. Suggested further study

- Christensen-Dalsgaard (2002) RMP review for helioseismic formalism.
- Bahcall's review series for SSM evolution.
- Aerts et al. (2010) for asteroseismology methods.
- Stix (2002) for a general solar physics textbook.
