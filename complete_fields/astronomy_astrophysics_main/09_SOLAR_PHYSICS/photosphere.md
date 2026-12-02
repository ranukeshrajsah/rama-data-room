---
domain_id: AA-09-131
title: Photosphere
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [photosphere, solar spectrum, limb darkening, granulation, sunspots, magnetogram, effective temperature]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/photosphere.md
document_type: document
last_reviewed: 2026-11-24
---

# Photosphere

## Abstract

The photosphere is the Sun's visible surface — the layer where the
optical depth to space is approximately unity and where the bulk of the
solar spectrum is formed. With an effective temperature of ~5778 K, a
thickness of ~500 km, and a density of ~10⁻⁴ kg m⁻³ at its base, it is
simultaneously the most directly observable part of the Sun and a complex
interface where convection, radiation, and magnetism interact. This
treatise covers the photosphere's structure, radiative transfer, spectral
line formation, convective granulation, sunspots and magnetic features,
helioseismic diagnostics, and its role as the boundary between the solar
interior and the upper atmosphere.

## 1. Definition and scope

This domain covers the photosphere: the deepest atmospheric layer where
the continuum optical depth τ_Rosseland ≈ 1, the temperature is ~5800 K,
and the solar spectrum (continuum plus absorption lines) is formed. It
includes the photospheric magnetic field, sunspots, faculae, granulation,
helioseismology, and the photosphere's role in energy transport. The
chromosphere and corona are treated in sibling domains
(`chromosphere.md`, `solar_corona.md`).

## 2. Historical origins

- **Fraunhofer (1814–1815)**: cataloged ~574 absorption lines in the
  solar spectrum; established that the lines are solar (not atmospheric)
  via observation at high altitude.
- **Kirchhoff (1859)**: explained absorption lines as transitions in a
  cooler gas in front of a hotter continuum source — the foundation of
  stellar spectroscopy.
- **Limb darkening**: Janssen (1868) and others showed the solar disk
  edge is darker, implying a temperature gradient.
- **Hale (1908)**: Zeeman effect in sunspot spectra — discovered the
  intense magnetic fields in sunspots (~3000 G).
- **Eddington (1926)**: developed the theory of stellar atmospheres;
  recognized the photosphere as the layer where τ ≈ 1.
- **Unsöld, Milne, Eddington (1940s)**: developed LTE and non-LTE
  radiative transfer theory for stellar atmospheres.
- **Vernazza, Avrett & Loeser (VAL, 1981)**: constructed the first
  semi-empirical photospheric model consistent with observations.
- **Space missions (1960s–present)**: SOHO/MDI, SDO/HMI, Hinode/SOT,
  DKIST — continuous high-resolution imaging and magnetic field
  mapping.

## 3. Development of understanding

The photosphere was initially understood as a simple blackbody surface.
The discovery of absorption lines (Fraunhofer) and their explanation
(Kirchhoff) transformed it into a spectroscopic laboratory. Hale's
Zeeman measurements revealed magnetic fields. The development of
quantitative radiative transfer theory (Milne-Eddington, LTE, non-LTE)
allowed detailed modeling of line formation. Modern 3D radiative
hydrodynamic simulations (Nordlund, Stein, Asplund) reproduce
granulation and line profiles from first principles, while helioseismology
uses photospheric oscillations to probe the interior.

## 4. Fundamental physical principles

1. **Optical depth definition.** The photosphere is defined by
   τ_Rosseland ≈ 1 — the layer where photons can escape. The Rosseland
   mean opacity weights the frequency-dependent opacity by the
   Planck function's temperature derivative.
2. **Limb darkening.** The solar disk center is brighter than the limb
   because we see deeper (hotter) layers at disk center and shallower
   (cooler) layers near the limb. The specific intensity I_ν(μ) depends
   on μ = cos θ (angle from disk normal).
3. **Local thermodynamic equilibrium (LTE).** In the deep photosphere,
   collisional rates are high enough that level populations follow
   Boltzmann/Saha distributions at local T and n. This breaks down in
   the upper photosphere and chromosphere.
4. **Radiative transfer.** Specific intensity obeys:
   dI_ν/ds = −κ_νρ(I_ν − S_ν), with source function S_ν ≈ B_ν(T) in LTE.
5. **Convective energy transport.** Granulation is the surface signature
   of the underlying convective zone; hot granules rise, cool
   intergranular lanes sink.
6. **Magnetic field effects.** The photospheric magnetic field is
   measured via the Zeeman effect; sunspots are strong-field
   concentrations where convection is suppressed.

## 5. Mathematical foundations

### 5.1 Rosseland optical depth

$$\tau_{\rm Ross} = \int_r^\infty \kappa_{\rm Ross} \rho \\, dr'$$

where κ_Ross is the Rosseland mean opacity. The photosphere is at
τ_Ross ≈ 2/3 (where we "see" the Sun) or τ_Ross ≈ 1 (conventional
definition).

### 5.2 Eddington-Barbier relation

The emergent intensity at frequency ν approximates the source function
at optical depth τ_ν ≈ μ:
$$I_\nu(\mu) \approx S_\nu(\tau_\nu = \mu)$$
This explains limb darkening: at limb (μ → 0), we see higher, cooler
layers.

### 5.3 Limb darkening law

$$I(\mu)/I(1) = 1 - u(1 - \mu)$$
where u ≈ 0.6 for the Sun (empirical). More precisely, quadratic or
cubic laws are used.

### 5.4 Hydrostatic equilibrium in the photosphere

$$\frac{dp}{dz} = -\rho g$$

The pressure scale height H_p = p/(ρg) ≈ 150 km near the photosphere.
The temperature scale height H_T = T/|dT/dz| ≈ 100–200 km.

### 5.5 Radiative equilibrium temperature

The effective temperature T_eff is defined by:
$$\sigma T_{\rm eff}^4 = \frac{L_\odot}{4\pi R_\odot^2}$$
For the Sun: T_eff = (3.828×10²⁶ / (4π × (6.957×10⁸)² × 5.670×10⁻⁸))^{1/4}
≈ 5778 K.

### 5.6 Zeeman effect

The Zeeman splitting of spectral lines:
$$\Delta\lambda = \frac{e\lambda^2 B}{4\pi m_e c^2} g_{\rm eff}$$
For Fe I 5250 Å, g_eff ≈ 3, B = 3000 G = 0.3 T:
Δλ ≈ (1.6×10⁻¹⁹ × (5.25×10⁻⁷)² × 0.3 / (4π × 9.11×10⁻³¹ ×
(3×10⁸)²)) × 3 ≈ 4.7 pm ≈ 47 mÅ — measurable.

### 5.7 Granulation and convective velocities

Granule size ~1000 km, lifetime ~10 min, velocity ~1–2 km s⁻¹.
Supergranulation ~30,000 km, lifetime ~1–2 days, velocity ~0.5 km s⁻¹.

## 6. Physical mechanisms

### 6.1 Continuum formation

The continuum is formed by H⁻ bound-free and free-free absorption,
plus Rayleigh scattering. The continuum optical depth reaches unity at
the photosphere.

### 6.2 Line formation

Absorption lines form when atoms in the photosphere absorb continuum
photons at specific wavelengths. The line strength depends on:
- Element abundance
- Excitation/ionization state (temperature, electron pressure)
- Doppler broadening (thermal + turbulent + rotational)
- Pressure broadening (collisional, Stark)

Key lines: Hα (6563 Å, chromosphere), Ca II H&K (3968/3933 Å,
chromosphere/photosphere), Fe I lines (photospheric magnetometry),
Na I D (5890/5896 Å), Mg I b (5173 Å).

### 6.3 Granulation

- Driven by convection from the underlying convective zone.
- Hot granules (T ~ 100 K hotter than average) rise; cool intergranular
  lanes (T ~ 300 K cooler) sink.
- Scale ~1000 km, lifetime ~10 min.
- Visible in white light and Doppler velocity maps.
- The superadiabatic layer just below the photosphere is where
  convection becomes inefficient; this affects spectral line formation.

### 6.4 Sunspots

- Cool (T ~ 4000 K) magnetic concentrations in active regions.
- Umbra: central dark core, B ~ 3000 G, convection suppressed.
- Penumbra: surrounding filamentary structure, B ~ 1000–2000 G,
  partial convection.
- Wilson effect: sunspots appear depressed because we see deeper
  (cooler) layers.
- Zeeman splitting measures field strength.

### 6.5 Faculae and plage

- Bright magnetic regions in active regions; hotter than quiet Sun.
- Appear bright near limb due to reduced limb darkening at inclined
  viewing.
- Associated with enhanced chromospheric emission.

### 6.6 Magnetic field

- Photospheric field ranges from ~1 G (quiet Sun) to ~3000 G
  (sunspot umbrae).
- Organized into flux tubes, network, active regions.
- Measured by Zeeman effect in spectral lines (e.g., Fe I 5250 Å,
  6173 Å; Ni I 6768 Å).

## 7. Classification systems

- By optical depth: photosphere (τ ~ 1), deeper layers (τ > 1),
  upper atmosphere (τ < 1).
- By temperature: photosphere (~5800 K), sunspots (~4000 K),
  faculae (~6300 K).
- By magnetic activity: quiet Sun, network, plage, sunspots,
  active regions.
- By spectral features: continuum, absorption lines, emission lines.
- By spatial scale: granulation (~1000 km), supergranulation
  (~30,000 km), active regions (~100,000 km), sunspot groups.

## 8. Observational evidence

- **Solar spectrum**: thousands of absorption lines; well-calibrated
  reference for stellar spectroscopy. DIRECTLY OBSERVED.
- **Limb darkening**: temperature gradient; measured precisely.
  DIRECTLY OBSERVED.
- **Granulation**: directly imaged; Doppler velocity maps. DIRECTLY
  OBSERVED.
- **Sunspots**: dark regions with magnetic fields; Zeeman
  splitting. DIRECTLY OBSERVED.
- **Magnetograms**: full-disk magnetic field maps from MDI/HMI.
  DIRECTLY OBSERVED.
- **Helioseismology**: p-mode frequencies probe interior structure.
  DIRECTLY OBSERVED.
- **Irradiance**: total ~1361 W m⁻²; variations track magnetic activity.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **Spectroscopy**: high-resolution absorption line spectroscopy;
  line profile analysis.
- **Imaging**: white-light, narrow-band, Doppler velocity imaging.
- **Polarimetry**: Zeeman and Hanle effects for magnetic fields.
- **Helioseismology**: Doppler velocity oscillation measurements.
- **Radiative transfer modeling**: LTE and non-LTE codes.
- **3D simulations**: radiative hydrodynamic codes (MURaM, Bifrost,
  CO5BOLD, STAGGER).

## 10. Instrumentation and measurement

- **SDO/HMI**: full-disk Doppler velocity and magnetic field;
  1 arcsec resolution; 45 s cadence.
- **SDO/AIA**: multi-wavelength EUV/UV imaging.
- **Hinode/SOT**: high-resolution photospheric imaging and
  spectropolarimetry.
- **SOHO/MDI**: predecessor to HMI; helioseismology.
- **GONG, BiSON**: ground-based Doppler networks.
- **DKIST**: 4-m solar telescope; high-resolution photospheric
  and chromospheric observations.
- **Ground-based**: SST, GREGOR, DST, THEMIS.

## 11. Theoretical models

- **LTE atmospheric models**: VAL, Kurucz, MARCS grids.
- **Non-LTE models**: MULTI, RH, NICOLE codes.
- **3D radiative hydrodynamic simulations**: MURaM, Bifrost, CO5BOLD,
  STAGGER — reproduce granulation and line formation from first
  principles.
- **Magnetohydrodynamic simulations**: include magnetic fields;
  sunspot formation, flux emergence.
- **Helioseismic inversion**: sound-speed and density profiles from
  p-mode frequencies.

## 12. Important discoveries

- **Fraunhofer lines**: cataloged absorption lines; foundation of
  stellar spectroscopy.
- **Limb darkening**: temperature gradient in photosphere.
- **Zeeman effect in sunspots**: Hale's 1908 discovery of strong
  magnetic fields.
- **Sunspot cycle**: 11-year cycle of sunspot number.
- **Granulation**: surface convection; first resolved by Janssen
  (1891).
- **Helioseismology**: p-mode oscillations; interior probing.
- **Solar irradiance variations**: TSI varies with magnetic activity
  by ~0.1%.
- **3D simulations**: reproduction of granulation and line profiles
  from first principles.

## 13. Major scientific contributors

Fraunhofer (line catalog), Kirchhoff (line explanation), Janssen
(granulation), Hale (Zeeman effect, sunspot magnetic fields),
Eddington (stellar atmospheres), Unsöld (atmospheric models),
Vernazza, Avrett & Loeser (VAL models), Nordlund, Stein & Asplund
(3D simulations), Duvall & Harvey (p-mode discovery), Libbrecht &
Woodard (global helioseismology), Christensen-Dalsgaard (Model S).

## 14. Important objects and systems

- The Sun's photosphere: unique resolved stellar surface.
- Sunspots: magnetic concentrations; diagnostics of dynamo.
- Active regions: magnetic flux emergence; flare/CME sources.
- Quiet Sun: baseline photospheric conditions.
- Supergranulation: large-scale convective pattern.

## 15. Representative case studies

- **The solar spectrum as reference**: thousands of lines used to
  calibrate stellar spectroscopy; abundances determined from photospheric
  lines.
- **Sunspot magnetic fields**: Zeeman splitting measures ~3000 G;
  sunspots are the most intense magnetic concentrations on the Sun.
- **Granulation and convection**: 3D simulations reproduce observed
  granule sizes, lifetimes, and velocity fields.
- **Helioseismic probing**: p-mode frequencies constrain interior
  structure to ~1% precision.
- **Solar irradiance variations**: TSI varies ~0.1% over the solar
  cycle, correlated with magnetic activity.

## 16. Current research

- High-resolution photospheric observations with DKIST.
- 3D MHD simulations of sunspot formation and evolution.
- Improved magnetic field measurements (Zeeman, Hanle, scattering
  polarization).
- Surface abundance determinations from 3D models.
- Connection between photospheric field and coronal/heliospheric
  structure.
- Solar cycle prediction from photospheric magnetic field evolution.

## 17. Competing theories / unresolved tensions

- **Surface abundances**: 3D models give different abundances than 1D;
  affects SSM metallicity.
- **Sunspot formation**: how flux tubes emerge and form stable
  sunspots; simulation challenges.
- **Supergranulation mechanism**: origin not fully understood; may be
  linked to magnetic flux transport.
- **Photospheric heating**: role of acoustic waves vs. magnetic
  processes in the upper photosphere.

## 18. Uncertainties and observational limitations

- Line formation depends on 3D atmospheric structure; 1D models have
  systematic errors.
- Magnetic field measurements are limited to certain spectral lines
  and heights.
- Small-scale magnetic fields below resolution limits.
- The photosphere is a boundary layer; its structure depends on
  boundary conditions from below and above.
- Helioseismology probes only the sound-speed and density profiles;
  the detailed convective velocity field is not directly measured.

## 19. Unsolved problems

1. Precise solar surface abundances and their effect on the SSM.
2. Sunspot formation and stability mechanisms.
3. Origin and dynamics of supergranulation.
4. Small-scale magnetic field distribution and its role in heating.
5. Connection between photospheric magnetism and coronal heating.

## 20. Interdisciplinary relationships

- Stellar astrophysics: photospheres of all stars.
- Atomic physics: line formation, ionization balance.
- Plasma physics: magnetic fields, MHD.
- Fluid dynamics: convection, turbulence.
- Heliophysics: magnetic activity and space weather.
- Spectroscopy: stellar spectroscopy calibration.

## 21. Future research directions

- DKIST high-resolution observations of photospheric and chromospheric
  structure.
- Next-generation spectropolarimeters for magnetic field measurements.
- 3D MHD simulations of the full atmosphere.
- Improved abundance determinations from 3D models.
- Solar cycle prediction improvements.
- Connection to coronal and heliospheric physics.

## 22. Comprehensive synthesis

The photosphere is the Sun's visible surface and the foundation of
solar physics. It is where the solar spectrum is formed, where
convection is directly observable, where magnetic fields are measured,
and where helioseismology probes the interior. Modern 3D simulations
reproduce its structure from first principles, while space missions
provide continuous high-resolution observations. The photosphere is
simultaneously a boundary layer, a spectroscopic laboratory, a magnetic
field laboratory, and a window into the solar interior. Its study
underpins our understanding of all stars.

## 23. Extended physical treatment

### 23.1 Detailed photospheric structure

The photosphere is defined by the condition τ_Rosseland ≈ 1, where
photons can escape to space. Its vertical structure is stratified:

- **Bottom** (τ ~ 10): T ~ 8000–10,000 K; dense; continuum forms;
  convection efficient.
- **τ = 1 surface**: T ~ 5800 K; where we "see" the Sun.
- **Top** (τ ~ 0.01): T ~ 4000–5000 K; temperature minimum region;
  transition to chromosphere.

The pressure scale height H_p ≈ 150 km; the photosphere is
geometrically thin (~500 km) compared to the solar radius
(6.96×10⁵ km) — aspect ratio ~10⁻³.

### 23.2 Detailed continuum formation

The photospheric continuum is formed primarily by:

- **H⁻ bound-free absorption**: dominant opacity source in the
  optical/near-IR; H⁻ forms when neutral H captures a second electron.
- **H⁻ free-free absorption**: contributes at longer wavelengths.
- **Rayleigh scattering**: by neutral H and He; important in blue.
- **Bound-free edges**: H (3646 Å), He, metals.

The continuum optical depth reaches unity at different heights for
different wavelengths: blue continuum forms higher (cooler) than
red continuum — this is part of the limb darkening effect.

### 23.3 Detailed line formation

Absorption lines form when atoms in the photosphere absorb continuum
photons at specific wavelengths. Key broadening mechanisms:

- **Doppler broadening**: thermal motion; Δλ_D = λ₀√(2kT/mc²) ~
  0.01–0.1 Å for typical lines.
- **Turbulent broadening**: macroscopic velocities; ~1–2 km s⁻¹.
- **Pressure broadening**: collisions; Stark effect for hydrogen;
  van der Waals for metals; Lorentzian wings.
- **Rotational broadening**: solar rotation; ~2 km s⁻¹ at equator.
- **Zeeman splitting**: magnetic field; measures B.

The line strength depends on: element abundance, excitation/ionization
state (temperature, electron pressure), and the source function.

### 23.4 Detailed granulation physics

Granulation is the surface manifestation of convection:

- **Granules**: bright, hot (~100 K above mean), rising plasma;
  ~1000 km diameter; lifetime ~10 min; velocity ~1–2 km s⁻¹.
- **Intergranular lanes**: dark, cool (~300 K below mean), sinking
  plasma; converge at boundaries; magnetic field concentrates here.
- **Supergranulation**: larger cells ~30,000 km; lifetime ~1–2 days;
  velocity ~0.5 km s⁻¹; magnetic network at boundaries.
- **Mesogranulation**: intermediate scale ~5000–10,000 km; debated
  existence.

3D radiative hydrodynamic simulations (MURaM, Bifrost, CO5BOLD)
reproduce granulation properties from first principles: granule
size, lifetime, velocity field, and spectral line profiles.

### 23.5 Detailed sunspot physics

Sunspots are magnetic concentrations where convection is suppressed:

- **Umbra**: T ~ 4000–4500 K; B ~ 2500–3500 G; convection suppressed;
  vertical field; darkest region.
- **Penumbra**: T ~ 5000–5500 K; B ~ 1000–2000 G; inclined field;
  partial convection; Evershed flow (~1–2 km s⁻¹ outward).
- **Light bridges**: bright structures crossing umbra; may indicate
  convective intrusion or flux emergence.
- **Pores**: small spots without penumbra; B ~ 1000–2000 G.

The Wilson effect: sunspots appear depressed ~1000–2000 km because
we see deeper (cooler) layers where magnetic field is stronger.

### 23.6 Detailed magnetic field measurements

Photospheric magnetic field is measured by the Zeeman effect:

$$\Delta\lambda = \frac{e\lambda^2 B}{4\pi m_e c^2} g_{\rm eff}$$

For Fe I 5250 Å, g_eff ≈ 3; B = 3000 G = 0.3 T gives
Δλ ≈ 47 mÅ — easily measured.

Common lines: Fe I 5250 Å, 6173 Å; Ni I 6768 Å; Fe I 6301/6302 Å.
Vector magnetograms measure all three components of B; suffer from
180° azimuth ambiguity, resolved by nonlinear force-free extrapolation
or acute-angle methods.

### 23.7 Detailed helioseismology of photosphere

Photospheric oscillations (p-modes) probe the interior:

- **p-modes**: acoustic waves; frequencies ~1–5 mHz; periods
  ~3–15 min; excited by turbulent convection.
- **f-modes**: surface gravity waves; probe surface structure.
- **g-modes**: gravity waves; probe core; very hard to detect.

Mode frequencies are measured to ~0.1 μHz precision; millions of
modes provide detailed interior structure. Local helioseismology
(ring diagrams, time-distance) probes subsurface structure beneath
specific regions (sunspots, active regions).

### 23.8 Detailed photospheric heating

The photosphere is heated from below by the interior flux; it does
not require additional heating. However, the upper photosphere
and temperature minimum region may be heated by acoustic waves
and magnetic processes. The transition to chromospheric heating
occurs above the temperature minimum.

### 23.9 Detailed photospheric composition

The photospheric spectrum provides the reference for stellar
abundances. Key elements: H (most abundant), He (second), C, N, O,
Ne, Mg, Si, Fe (metals). Abundances determined from line strengths
require non-LTE corrections and 3D atmospheric models.

The solar metallicity Z/X ≈ 0.018–0.023 (depending on method); this
is a critical input for standard solar models and is currently
the subject of the "abundance problem."

### 23.10 Detailed photospheric energy transport

The photosphere is where interior energy escapes as radiation.
Energy transport through the photosphere:

- **Radiative**: photons diffuse through atmosphere; dominant in
  continuum formation.
- **Convective**: granulation carries energy from below; surface
  signature of convection zone.
- **Conductive**: negligible in photosphere.
- **Magnetic**: magnetic fields modify transport; suppress
  convection in sunspots.

Net flux ~σT_eff⁴ = 6.3×10⁷ W m⁻²; integrated gives L⊙.

### 23.11 Detailed photospheric oscillations

Photospheric oscillations (p-modes) probe interior:

- **p-modes**: acoustic waves; ~1–5 mHz; excited by convection.
- **f-modes**: surface gravity waves; probe surface structure.
- **g-modes**: gravity waves; probe core; very hard to detect.

Mode frequencies measured to ~0.1 μHz; millions of modes;
helioseismology uses them to infer interior structure.

### 23.12 Detailed photospheric magnetic features

- **Quiet Sun**: ~1 G; network fields ~10–50 G.
- **Plage**: bright regions; ~100–500 G.
- **Sunspots**: umbra ~3000 G; penumbra ~1000–2000 G.
- **Faculae**: bright magnetic regions; brighten near limb.
- **Flux tubes**: concentrated magnetic field; ~kG fields.

### 23.13 Detailed photospheric composition

Photospheric spectrum provides solar abundances:

- **H**: most abundant; ~71% by mass.
- **He**: second; ~27% by mass.
- **Metals**: C, N, O, Ne, Mg, Si, Fe; ~2% by mass.
- **Abundance determination**: line strengths + atmospheric models.

3D models give lower abundances than 1D; affects SSM metallicity.

### 23.14 Detailed photospheric observations

- **White-light**: full-disk imaging; sunspots, faculae.
- **Spectroscopy**: absorption lines; abundances, velocities.
- **Magnetograms**: magnetic field; vector field.
- **Polarimetry**: Zeeman, Hanle effects.
- **Helioseismology**: Doppler velocity oscillations.

### 23.15 Detailed photospheric role in solar activity

Photosphere is where magnetic field emerges and activity originates:

- **Flux emergence**: flux tubes emerge here; form active regions.
- **Sunspots**: magnetic concentrations; flare/CME sources.
- **Faculae**: bright magnetic regions; TSI variation.
- **Oscillations**: p-modes probe interior and drive dynamics.
- **Space weather**: photospheric field drives coronal activity.

## 27. Granulation and magnetoconvection in detail

The photosphere's dominant visual feature is granulation — the
cellular pattern of bright rising granules and dark sinking
intergranular lanes produced by thermal convection. Granules have
typical sizes of ~1,000–1,500 km (increasing with distance from disk
center due to projection), lifetimes of ~5–15 minutes, and vertical
velocities of ~1–2 km s⁻¹ upflow in granules and ~2–3 km s⁻¹ downflow
in lanes (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Radiative MHD simulations:** The benchmark for understanding
granulation is the work of Stein & Nordlund and successors, who ran
the first 3D radiative MHD simulations of the solar surface convection
(Nordlund, Stein & Asplund 2009; MULTI-OBSERVATION SUPPORTED). These
simulations reproduce granulation morphology, line profiles, and the
statistical properties of the velocity and intensity fields with
remarkable fidelity — establishing that granulation is a
radiatively driven, compressible convection phenomenon, not a
simple mixing-length process. The simulations show that intensity
contrast is a sensitive diagnostic of the thermal structure and that
the emergent spectrum depends on the correlation between temperature
and velocity fields in a way that 1D models cannot capture
(THEORETICALLY DERIVED; DIRECTLY OBSERVED validation).

**Mesogranulation and supergranulation:** Above the granule scale,
two larger cellular patterns exist. Mesogranulation (~5,000–10,000 km,
lifetimes ~30–60 min) is observed in Doppler and intensity maps but
its physical origin — whether it is a distinct convective scale, a
nonlinear interaction of granules, or a pattern of exploding
granules — remains debated (CONTESTED; MULTI-OBSERVATION SUPPORTED
for existence). Supergranulation (~30,000 km, lifetimes ~1–2 days) is
best observed in Doppler velocity and magnetic field maps; it is the
dominant scale for magnetic flux transport, with horizontal flows of
~0.3–0.5 km s⁻¹ carrying flux to the network boundaries where it
concentrates and intensifies (DIRECTLY OBSERVED; MULTI-OBSERVATION
SUPPORTED). The supergranulation mechanism — whether it is a
large-scale convection mode, a nonlinear interaction of smaller
scales, or a manifestation of Rossby-wave instability — is
unresolved (CONTESTED).

**Magnetoconvection regimes:** When magnetic flux concentrations are
added to the convection, the surface organizes into distinct regimes.
In weak-field regions, convection is barely perturbed; in
intermediate fields (~100–1,000 G), magnetic tension inhibits
convection and produces dark lanes with reduced intensity (faculae
precursors); in strong fields (>1,000 G, sunspot umbrae), convection
is suppressed almost entirely and energy transport becomes
radiative and convective overshoot (MULTI-OBSERVATION SUPPORTED;
THEORETICALLY DERIVED). The transition between these regimes maps
onto the observed magnetic feature morphology — pores, faculae,
sunspots — providing a unified framework (STRONGLY SUPPORTED
INCOMPLETE).

## 28. Photospheric spectral diagnostics in detail

The photospheric spectrum encodes the thermal, dynamic, and magnetic
state of the surface layer. Key diagnostics:

**Continuum and limb darkening:** The continuum intensity at disk
center (~6,400 K effective temperature) decreases toward the limb,
where we see higher, cooler layers — the classic limb-darkening law.
Precise measurements (e.g., from SDO/HMI and ground-based
photometry) constrain the temperature gradient and validate 1D and
3D model atmospheres; deviations from simple linear limb-darkening
laws reveal the granulation's center-to-limb variation (DIRECTLY
OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Absorption line formation:** Most photospheric lines form in
Local Thermodynamic Equilibrium (LTE) or mild departures, but strong
lines (e.g., Ca II H&K wings, Na D, Mg b) show significant
non-LTE effects. Line profiles are broadened by thermal motions
(Doppler width ~1 km s⁻¹ for Fe I at 6,000 K), microturbulence
(~1 km s⁻¹), macroturbulence (~2 km s⁻¹), and Zeeman splitting in
magnetic regions (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).
The equivalent width of a line depends on the abundance of the
element, the temperature structure, and the microturbulence —
the classic degeneracy that makes abundance determination difficult
(CONTESTED; see solar_nuclear_fusion.md and solar_structure_internal_
physics.md for the abundance problem).

**Velocity fields:** Doppler shifts of photospheric lines measure
convective velocities, oscillations, and large-scale flows. The
convective blueshift of weak lines (formed deeper, sampling more of
the upflowing granules) versus redshift of strong lines (formed
higher, sampling more downflowing lanes) is a well-known diagnostic
of the depth dependence of convection (DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED; e.g., Dravins 1982 and successors).
Supergranular flows produce systematic Doppler signals of ~0.3–0.5
km s⁻¹ that are the basis of local helioseismology ring-diagram
analysis (see solar_oscillations_helioseismology.md).

**Magnetic diagnostics:** Photospheric magnetometry relies on the
Zeeman effect in Fe I lines (6301/6302 Å, 15648/15652 Å), Fe II,
and Ti II lines. The 15648/15652 Å near-IR lines are favored by DKIST
because they have high Landé factors and weaker scattering
polarization, improving sensitivity to weak fields (STRONGLY
SUPPORTED INCOMPLETE; see solar_magnetic_fields.md for the full
treatment of diagnostics).

## 29. Photospheric magnetic features

**Faculae:** Bright magnetic features outside sunspots, visible
near the limb where the contrast against the darkened background is
enhanced. They are magnetic flux concentrations (kG fields in
intergranular lanes) that are hotter than the surrounding photosphere
because magnetic inhibition of convection reduces the efficiency of
cooling — the "hot wall" effect. Faculae contribute significantly to
solar irradiance variations, especially at UV wavelengths
(MULTI-OBSERVATION SUPPORTED; DIRECTLY OBSERVED).

**Network and internetwork fields:** The photospheric magnetic field
is organized into a network of concentrated flux at supergranular
boundaries (network fields, ~1–2 kG in intergranular lanes) and a
pervasive weaker internetwork field (~100–300 G, mostly horizontal,
covering ~20–30% of the surface). The network is visible in Ca II K
and in magnetograms as a reticulated pattern; the internetwork is
resolved only by high-resolution instruments like Hinode/SP and
DKIST (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED; see
solar_magnetic_fields.md §30).

**Pores and micropores:** Small dark magnetic features (pore size
~1,000–5,000 km, micropores ~500–1,000 km) that are the precursors
or remnants of sunspots. They have magnetic fields of ~1–2 kG and
show partial suppression of convection — dark because of reduced
energy transport, not because of lower temperature alone (DIRECTLY
OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Light bridges:** Bright intrusions within sunspot umbrae or
penumbrae, associated with strong convection and often with
emerging flux or light-bridge Evershed flows. They represent the
partial restoration of convection within an otherwise suppressed
magnetic environment (DIRECTLY OBSERVED; STRONGLY SUPPORTED
INCOMPLETE for their role in sunspot decay and flux emergence).

## 30. Photospheric oscillations and wave diagnostics

The photosphere is the primary source of the Sun's acoustic
oscillations (p-modes) and hosts a rich spectrum of magnetoacoustic
waves. Key observational facts:

- **P-mode power spectrum:** The full-disk Doppler power spectrum
  shows the p-mode ridges at frequencies 1.5–5 mHz, with the dominant
  power near 3 mHz (~5-minute period). High-degree modes (l > 200)
  are visible in local helioseismology but not in global analyses
  due to spatial resolution limits (DIRECTLY OBSERVED;
  MULTI-OBSERVATION SUPPORTED; see
  solar_oscillations_helioseismology.md for the full treatment).
- **Acoustic halos:** Regions of enhanced high-frequency acoustic
  power surrounding active regions — interpreted as either
  mode-conversion of fast magnetoacoustic waves or scattering by
  magnetic field concentrations (MULTI-OBSERVATION SUPPORTED;
  CONTESTED for the mechanism).
- **Photospheric waves in magnetic elements:** Small-scale magnetic
  elements (bright points, network fields) support transverse
  oscillations and longitudinal waves with periods of tens of seconds
  to minutes. These waves carry energy upward and are a candidate
  source for chromospheric and coronal heating (STRONGLY SUPPORTED
  INCOMPLETE; see chromosphere.md §29).
- **Evershed flow:** The systematic outflow in sunspot penumbrae
  (~1–2 km s⁻¹ at the outer penumbra, decreasing inward) is observed
  in Doppler and in intensity as moving bright grains. Its physical
  origin — whether it is a siphon flow driven by the penumbral
  magnetic topology or a consequence of overturning convection in
  inclined magnetic fields — is debated (CONTESTED; DIRECTLY
  OBSERVED).

## 31. Radiative equilibrium and energy balance

The photosphere is where the Sun's interior energy is radiated to
space. The total solar irradiance (TSI) at 1 AU averages
~1,361 W m⁻², corresponding to an effective temperature of
~5,778 K. The photospheric energy balance requires that the
radiative flux emerging from the photosphere equals the total
energy generated in the interior — a constraint that validates the
standard solar model (MULTI-OBSERVATION SUPPORTED; see
solar_structure_internal_physics.md).

The photosphere is not in strict radiative equilibrium: convection
transports energy efficiently, and the temperature gradient is
subadiabatic in granules and superadiabatic in intergranular lanes.
The mean thermal structure is determined by the balance of radiative
cooling, convective energy transport, and the opacity's dependence
on temperature and density — a coupling that 3D MHD simulations
handle explicitly (THEORETICALLY DERIVED; DIRECTLY OBSERVED
validation).

The TSI varies by ~0.1% over the solar cycle (~1.3 W m⁻² peak-to-peak)
and by ~0.3% over the 11-year cycle in UV wavelengths — variations
driven primarily by facular and sunspot contributions, with the
facular brightening dominating over sunspot darkening at cycle
maximum (MULTI-OBSERVATION SUPPORTED; see solar_activity_cycles.md
and solar_terrestrial_interactions.md).

## 32. Open problems in photospheric physics

1. **The solar abundance problem:** 3D non-LTE spectroscopic
   analyses yield lower heavy-element abundances than older 1D LTE
   analyses, conflicting with helioseismic constraints on the
   convection-zone depth and helium abundance. The resolution —
   whether it lies in the spectroscopic analysis, the opacities, or
   the solar model — is a major open problem (CONTESTED; see
   solar_nuclear_fusion.md §30 and solar_structure_internal_physics.md).
2. **Small-scale dynamo:** Whether the quiet-Sun internetwork field
   is generated locally by turbulent dynamo action or is shredded
   from larger-scale flux is unresolved; the energy density and
   spatial spectrum of the small-scale field are not yet fully
   characterized (CONTESTED; STRONGLY SUPPORTED INCOMPLETE).
3. **Supergranulation mechanism:** The physical origin of
   supergranulation — whether it is a distinct convective mode,
   a nonlinear interaction, or a Rossby-wave instability — remains
   unknown (CONTESTED).
4. **Convective overshoot and tachocline structure:** The details
   of how convection penetrates into the stable radiative interior,
   and the resulting chemical mixing at the tachocline, are not
   fully understood and affect the solar model's sound-speed
   profile (STRONGLY SUPPORTED INCOMPLETE).
5. **Magnetic flux emergence rate:** The rate at which new magnetic
   flux emerges through the photosphere and its relation to the
   global dynamo is not well constrained; the observed emergence
   rate may be insufficient to account for the total flux required
   by surface flux transport models (CONTESTED).

## 33. Missions and instruments for photospheric science

- **SDO/HMI:** Full-disk vector magnetograms and Dopplergrams at
  0.5-arcsec resolution, 45-second cadence — the primary dataset for
  photospheric dynamics, magnetic field, and helioseismology
  (DIRECTLY OBSERVED).
- **Hinode/SOT:** Broadband filtergrams and the Spectro-Polarimeter
  (Fe I 6301/6302 Å) for high-resolution photospheric magnetometry
  and vector field measurements (DIRECTLY OBSERVED).
- **DKIST:** The 4-meter solar telescope with ViSP (visible
  spectropolarimetry), Cryo-NIRSP (near-IR), and VTF (tunable filter)
  providing diffraction-limited photospheric observations at
  0.03-arcsec resolution — resolving the smallest magnetic and
  convective scales (DIRECTLY OBSERVED; first light 2022).
- **GONG:** Six-site network of 1-meter telescopes providing
  full-disk Dopplergrams and magnetograms for helioseismology and
  space weather (DIRECTLY OBSERVED).
- **SOLIS:** NSO's Vector Spectromagnetograph providing full-disk
  vector magnetograms in Fe I 6302 Å and chromospheric He I 10830 Å
  (DIRECTLY OBSERVED).
- **SOHO/MDI:** The predecessor to HMI, providing full-disk
  magnetograms and Dopplergrams 1996–2011 (DIRECTLY OBSERVED).
- **PICARD/SODISM:** High-precision photometry for TSI and spectral
  irradiance measurements (DIRECTLY OBSERVED).
- **SORCE/TIM:** Total Irradiance Monitor providing the most
  precise TSI record (DIRECTLY OBSERVED).
- **Ground-based:** SST/CRISP and CHROMIS, DST/IBIS, McMath-Pierce
  Fourier Transform Spectrometer, and the new Daniel K. Inouye
  Solar Telescope's instrument suite (DIRECTLY OBSERVED).
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- de la Cruz Rodríguez & van Noort, *The Solar Atmosphere* (Cambridge).
- Gray, D. F., *The Observation and Analysis of Stellar Photospheres*
  (Cambridge).
- Aschwanden, M., *Physics of the Solar Corona* (Springer, 2004).

### Review articles
- Nordlund, R., Stein, R., & Asplund, M., "Solar surface convection,"
  Living Rev. Sol. Phys. 6, 2 (2009).
- Asplund, M., "Accurate solar abundances," ARA&A 43, 481 (2005).
- Solanki, S. K., "Sunspots: an overview," ARA&A 41, 207 (2003).
- Basu, S., "Global seismology of the Sun," Living Rev. Sol. Phys.
  13, 2 (2016).

### Original papers
- Fraunhofer, J., *Bestimmung des Brechungs- und Farbenzerstreuungs-
  Vermögens des Glases...* (1814-1815).
- Kirchhoff, G., "Über den Zusammenhang zwischen Emission und
  Absorption von Licht und Wärme," Ann. Phys. 186, 416 (1860).
- Hale, G. E., "On the probable existence of a magnetic field in
  sun-spots," ApJ 28, 315 (1908).
- Unsöld, A., "The continuous spectrum of the solar photosphere,"
  Z. Astrophys. 21, 1 (1943).
- Vernazza, J. E., Avrett, E. H., & Loeser, R., "Structure of the
  solar chromosphere. III.," ApJS 45, 635 (1981).
- Duvall, T. L. Jr. & Harvey, J. W., "Observations of solar oscillations
  of five-minute period," Nature 321, 500 (1986).
- Libbrecht, K. G. & Woodard, M. F., "Solar seismic studies using
  Mount Wilson Observatory data," Nature 345, 779 (1990).
- Asplund, M., Grevesse, N., & Sauval, A. J., "The solar chemical
  composition," Space Sci. Rev. 129, 69 (2007).

### Mission documents / data releases
- SDO/HMI data via JSOC.
- SOHO/MDI data archive.
- Hinode/SOT data via JAXA/NAOJ.
- DKIST data via NSO.

### Web resources
- Living Reviews in Solar Physics; NSO DKIST science pages;
  Stanford helioseismology group.

## 24. Glossary

- **Photosphere**: visible surface; τ_Rosseland ≈ 1; T ≈ 5800 K.
- **Limb darkening**: darker disk edge due to temperature gradient.
- **Granulation**: convective cells ~1000 km; hot granules, cool lanes.
- **Supergranulation**: larger-scale pattern ~30,000 km.
- **Sunspot**: cool magnetic concentration; umbra and penumbra.
- **Faculae**: bright magnetic regions near active regions.
- **Plage**: chromospheric brightening over faculae.
- **Zeeman effect**: splitting of spectral lines by magnetic field.
- **Effective temperature**: T_eff defined by σT⁴ = L/(4πR²).
- **Rosseland mean opacity**: frequency-integrated opacity for
  radiative diffusion.
- **LTE**: local thermodynamic equilibrium; level populations follow
  Boltzmann/Saha.

## 25. Equation and symbol index

- τ_Ross = ∫κ_Ross ρ dr — Rosseland optical depth
- I_ν(μ) ≈ S_ν(τ_ν = μ) — Eddington-Barbier relation
- I(μ)/I(1) = 1 − u(1−μ) — limb darkening law
- dp/dz = −ρg — hydrostatic equilibrium
- σT_eff⁴ = L⊙/(4πR⊙²) — effective temperature
- Δλ = eλ²B g_eff/(4πm_ec²) — Zeeman splitting
- dI_ν/ds = −κ_νρ(I_ν − S_ν) — radiative transfer

Symbols: τ (optical depth), κ (opacity), ρ (density), I_ν (specific
intensity), S_ν (source function), μ (cosine of viewing angle), u
(limb darkening coefficient), g (gravity), B (magnetic field), g_eff
(effective Landé factor), T_eff (effective temperature).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Gray (2005) for stellar photospheres.
- Nordlund, Stein & Asplund (2009) for convection simulations.
- Asplund (2005) for solar abundances.
- Solanki (2003) for sunspots.

