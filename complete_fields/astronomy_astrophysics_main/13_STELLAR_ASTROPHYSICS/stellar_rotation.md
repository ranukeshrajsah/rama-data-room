---
domain_id: AA-13-221
title: Stellar Rotation
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/stellar_rotation.md
document_type: document
last_reviewed: 2026-11-24
---

# Stellar Rotation

## Abstract

Stellar rotation is the spin of a star about its axis, ranging from
essentially zero (old, low-mass stars) to near breakup (young massive
stars). Rotation affects stellar structure (oblateness, mixing),
evolution (angular momentum transport, chemical mixing), and
observables (line broadening, variability, magnetic activity). This
treatise covers the physics of stellar rotation: the Roche model,
rotational deformation, angular momentum evolution, rotational mixing
(meridional circulation, shear instability), tidal synchronization in
binaries, asteroseismic constraints on internal rotation, and the
observational evidence (line broadening, starspots, variability).
Rotation is a key parameter in stellar evolution, especially for
massive stars and binaries.

**Keywords:** stellar rotation, angular momentum, oblateness, Roche
model, rotational mixing, meridional circulation, shear instability,
tidal synchronization, asteroseismology, line broadening, starspots

## 1. Definition and Scope

Stellar rotation is the spin of a star about its axis, characterized
by the angular velocity Ω (rad/s) or period P (days). Rotation affects
the star's shape (oblate spheroid), internal structure (centrifugal
force modifies hydrostatic equilibrium), evolution (angular momentum
transport, chemical mixing), and observables (Doppler broadening,
starspots, variability). This treatise covers the physics of stellar
rotation and its effects on structure and evolution. It does not
cover magnetic fields (222) or activity (223) in detail, though they
are linked.

## 2. Historical Origins

- **1850s–1860s** — Kelvin and Helmholtz considered rotating stars.
- **1920s–1930s** — von Zeipel derived the von Zeipel paradox
  (rotating stars in radiative equilibrium are not isothermal).
- **1940s–1950s** — Chandrasekhar, Sweet, Eddington developed theories
  of rotating stars and meridional circulation.
- **1960s–1970s** — Mestel, Endal, Sofia studied angular momentum
  evolution; rotational mixing theory developed.
- **1990s–present** — Asteroseismology (Kepler, TESS) measures internal
  rotation; interferometry resolves oblateness.

## 3. Development of Understanding

- **Roche model** — rotating star approximated as Roche potential;
  gives oblateness and breakup velocity.
- **Angular momentum** — stars are born with angular momentum;
  evolve via magnetic braking, winds, tides, and internal transport.
- **Rotational mixing** — meridional circulation and shear instability
  mix chemical elements; affects surface abundances and evolution.
- **Tidal synchronization** — binaries synchronize rotation with
  orbital period.
- **Asteroseismology** — measures internal rotation profiles.

## 4. Fundamental Physical Principles

- **Centrifugal force** — modifies hydrostatic equilibrium; star
  becomes oblate.
- **Angular momentum conservation** — spin-up during contraction,
  spin-down via winds/magnetic braking.
- **von Zeipel paradox** — rotating stars in radiative equilibrium
  have non-uniform temperature; resolved by meridional circulation.
- **Rotational mixing** — meridional circulation + shear instability.
- **Tidal forces** — synchronize rotation in binaries.
- **Magnetic braking** — stellar winds + magnetic fields remove
  angular momentum.

## 5. Mathematical Foundations

### 5.1 Roche Model and Oblateness

For a rotating star, the effective potential is:

$$\Phi_{eff} = -\frac{GM}{r} - \frac{1}{2}\Omega^2 \varpi^2$$

where ϖ = r sin θ is the distance from the rotation axis. The star
becomes an oblate spheroid with equatorial radius R_eq and polar
radius R_p.

The oblateness is approximately:

$$\frac{R_{eq} - R_p}{R_{eq}} \approx \frac{\Omega^2 R_{eq}^3}{GM}
\approx \frac{v_{eq}^2}{v_{esc}^2}$$

where v_eq = ΩR_eq is the equatorial velocity and v_esc = √(2GM/R_eq)
is the escape velocity.

**Worked example — Vega:** P ~ 0.5 days, v sin i ~ 270 km/s, M ~ 2.1
M☉, R ~ 2.8 R☉. v_eq/v_esc ~ 0.3; oblateness ~0.09 — consistent with
interferometric measurements.

### 5.2 Critical (Breakup) Velocity

The maximum rotation before mass loss:

$$v_{crit} = \sqrt{\frac{GM}{R_{eq}}} \approx \sqrt{\frac{GM}{R_p}}
\approx 400\sqrt{\frac{M/M_\odot}{R/R_\odot}}\ \text{km/s}$$

Stars rotate at up to ~0.9 v_crit; beyond this, mass is lost.

### 5.3 Rotational Mixing

Two main mechanisms:
- **Meridional circulation** — large-scale circulation driven by
  rotation; timescale ~10⁷ yr for solar-type stars.
- **Shear instability** — differential rotation causes turbulent
  mixing; timescale ~10⁵–10⁶ yr.

The mixing timescale is:

$$\tau_{mix} \approx \frac{R^2}{D_{mix}}$$

where D_mix is the diffusion coefficient (~10⁴–10⁶ cm²/s).

### 5.4 Angular Momentum Evolution

The angular momentum evolves via:
- **Magnetic braking** — stellar winds carry away angular momentum;
  Skumanich law: Ω ∝ t^{-1/2}.
- **Disk locking** — disk maintains rotation during PMS.
- **Tidal synchronization** — binaries synchronize.
- **Internal transport** — angular momentum redistributed within star.

### 5.5 Tidal Synchronization

For binaries, tides synchronize rotation with orbital period on
timescale:

$$\tau_{sync} \approx \frac{a^6}{GM^2 R^2}\frac{1}{k_2}
\approx 10^8\left(\frac{P}{10\ days}\right)^{16/3}
\left(\frac{M}{M_\odot}\right)^{-5/3}\ \text{yr}$$

where a is orbital separation, k_2 is the apsidal motion constant.
Close binaries synchronize in <10⁹ yr; wide binaries may not.

**Dimensional check:** Ω [rad/s = s⁻¹]; v [m/s]; τ [s or yr].

## 6. Physical Mechanisms

### 6.1 Rotational Deformation

- **Oblate spheroid** — equatorial bulge; R_eq > R_p.
- **Gravity darkening** — von Zeipel: T_eff ∝ g^{1/4} (radiative
  envelopes); equator cooler, poles hotter.
- **Interferometry** — resolves oblateness (e.g., Achernar, Vega).
- **Spectroscopy** — v sin i from line broadening.

### 6.2 Rotational Mixing

- **Meridional circulation** — Eddington-Sweet circulation; transports
  angular momentum and chemicals.
- **Shear instability** — differential rotation → turbulence.
- **Effects** — surface abundance anomalies (e.g., N enhancement in
  massive stars); extends main-sequence lifetimes.

### 6.3 Angular Momentum Evolution

- **Birth** — stars form with angular momentum from cloud collapse.
- **PMS** — disk locking, magnetic braking.
- **MS** — slow spin-down via winds.
- **Giant** — rapid spin-down as radius increases (conservation of
  angular momentum → slower rotation).
- **Remnants** — white dwarfs slow, neutron stars fast (conservation).

### 6.4 Tidal Interactions

- **Synchronization** — rotation period → orbital period.
- **Circularization** — eccentric orbits circularize.
- **Timescales** — depend on separation, mass, structure.
- **Eccentric binaries** — may remain eccentric if too wide.

### 6.5 Asteroseismology of Rotation

- **Rotational splitting** — oscillation frequencies split by rotation.
- **Internal rotation** — mixed modes probe core rotation.
- **Differential rotation** — surface vs. interior rotation.
- **Results** — cores rotate slower than predicted; angular momentum
  transport efficient.

## 7. Classification Systems

### 7.1 By Rotation Rate

- **Slow rotators** — v sin i < 10 km/s; old, low-mass.
- **Moderate** — 10–100 km/s; solar-type.
- **Fast** — 100–300 km/s; young, massive.
- **Ultra-fast** — >300 km/s; near breakup; rare.

### 7.2 By Rotational Properties

- **Rigid rotation** — solid body.
- **Differential rotation** — latitude-dependent (like Sun).
- **Shellular rotation** — depends on depth only (approximation).
- **Magnetically coupled** — magnetic fields enforce coupling.

### 7.3 By Binary Status

- **Single** — evolves freely.
- **Synchronized** — binary with tidal locking.
- **Pseudosynchronized** — partial synchronization.

## 8. Observational Evidence

- **Line broadening** — v sin i from spectroscopy.
- **Interferometry** — oblateness (Achernar, Vega, Altair).
- **Starspots** — photometric modulation → rotation period.
- **Asteroseismology** — rotational splitting, internal rotation.
- **Binarity** — tidal synchronization, eclipsing binaries.
- **Variability** — rotational modulation, flares.
- **Abundances** — rotational mixing signatures.

## 9. Experimental Methods and Instrumentation

- **High-resolution spectroscopy** — v sin i, line profiles.
- **Interferometry** — CHARA, VLTI for oblateness.
- **Photometry** — starspots, rotation periods.
- **Asteroseismology** — Kepler, TESS.
- **Spectropolarimetry** — magnetic fields.
- **Gaia** — distances, proper motions.

## 10. Theoretical Models

- **Roche model** — rotating star structure.
- **Rotating stellar evolution** — Meynet & Maeder; Geneva models.
- **Rotational mixing** — Maeder & Meynet; Zahn.
- **Angular momentum transport** — magnetic vs. hydrodynamic.
- **Tidal evolution** — Hut, Zahn.
- **Asteroseismic models** — rotation inversion.

## 11. Important Discoveries

- **von Zeipel paradox** — rotating stars not isothermal (1924). [DIRECTLY OBSERVED]
- **Meridional circulation** — Eddington (1925), Sweet (1950). [MULTI-OBSERVATION SUPPORTED]
- **Angular momentum loss** — Skumanich (1972).
- **Interferometric oblateness** — Achernar (Domiciano de Souza
  et al. 2003). [MULTI-OBSERVATION SUPPORTED]
- **Asteroseismic rotation** — Kepler results (e.g., Deheuvels et al.
  2012). [DIRECTLY OBSERVED]
- **Core rotation slowdown** — asteroseismology shows cores rotate
  slower than expected.
- **Tidal synchronization** — binary star studies.

## 12. Major Scientific Contributors

Hugo von Zeipel, Arthur Eddington, Robert Emden, Subrahmanyan
Chandrasekhar, Evgeny Sobolev, Jean-Louis Tassoul, Roger Tayler,
Lester Mestel, Jean-Paul Zahn, Sylvia Ekström, Cyril Georgy,
Georges Meynet, André Maeder, Conny Aerts, Jørgen Christensen-
Dalsgaard.

## 13. Important Objects and Systems

- **Vega** — A0V, rapid rotator (~0.5 days), oblate.
- **Achernar** — B3V, fastest known rotator (~0.5 days).
- **Altair** — A7V, rapid rotator, oblate.
- **The Sun** — differential rotation, ~25-day period.
- **α Centauri A/B** — solar-type, moderate rotation.
- **Kepler-444** — old, slow rotators.
- **Close binaries** — tidally synchronized.
- **RS CVn** — active binaries.
- **Pre-main-sequence stars** — rapid rotation.

## 14. Representative Case Studies

1. **Vega** — A0V; interferometry shows oblateness; v sin i ~ 270 km/s;
   debris disk; rapid rotation affects evolution.
2. **Achernar** — B3V; fastest known rotator (~0.5 days); extreme
   oblateness; near breakup.
3. **The Sun** — differential rotation; tachocline; magnetic activity;
   benchmark for rotation theory.
4. **Kepler red giants** — asteroseismology shows cores rotate slower
   than expected; angular momentum transport puzzle.
5. **RS CVn binaries** — tidally synchronized; active; starspots.

## 15. Current Research

- Asteroseismology of internal rotation (Kepler, TESS, PLATO).
- Interferometry of oblate stars.
- Rotational mixing in massive stars.
- Angular momentum transport mechanisms.
- Tidal evolution in binaries.
- Magnetic braking and activity.
- Rotation in exoplanet host stars.

## 16. Competing Theories

- **Angular momentum transport** — magnetic vs. hydrodynamic vs.
  gravity waves.
- **Rotational mixing** — meridional circulation vs. shear instability.
- **Tidal synchronization** — timescales and mechanisms.
- **Gravity darkening** — von Zeipel vs. more complex models.
- **Differential rotation** — shellular vs. cylindrical.

## 17. Uncertainties and Limitations

- Internal rotation profiles are poorly constrained.
- Angular momentum transport mechanisms are debated.
- Rotational mixing efficiency is uncertain.
- Magnetic field effects are poorly understood.
- Tidal synchronization timescales are uncertain.
- Very rapid rotators are hard to model.
- Inclination (sin i) degeneracy in v sin i.

## 18. Unsolved Problems

- How is angular momentum transported in stellar interiors?
- What causes the slow core rotation in red giants?
- How does rotation affect chemical evolution?
- What is the role of magnetic fields in angular momentum loss?
- How do binaries synchronize and circularize?
- What is the maximum rotation rate?
- How does rotation affect stellar lifetimes?

## 19. Interdisciplinary Relationships

Connects to stellar structure (207), stellar evolution (216),
stellar atmospheres (214), magnetic fields (222), activity (223),
binary stars (225), and asteroseismology. Rotation is a key parameter
in stellar evolution and is linked to magnetic activity and angular
momentum evolution.

## 20. Future Research Directions

PLATO asteroseismology; improved internal rotation measurements;
interferometry of oblate stars; links to magnetic dynamos; binary
evolution models; rotation in exoplanet host stars.

## 21. Comprehensive Synthesis

Stellar rotation affects structure (oblateness, gravity darkening),
evolution (angular momentum transport, chemical mixing), and
observables (line broadening, starspots, variability). Rotation
ranges from essentially zero (old, low-mass) to near breakup (young
massive). Rotational mixing, meridional circulation, and shear
instability transport angular momentum and chemicals. Tides
synchronize rotation in binaries. Asteroseismology reveals that
internal rotation is slower than predicted — a key unsolved problem.
Rotation is linked to magnetic activity and is a crucial parameter
in stellar evolution.

## 26. Rotational Evolution and Angular Momentum Loss

### 26.1 The Skumanich law and gyrochronology

For solar-type stars older than ~500 Myr, the surface rotation velocity
follows the Skumanich (1972) relation:

    v_rot(t) = v_0 (t/t_0)^{−1/2}

Equivalently the rotation period grows as P_rot ∝ t^{1/2}. This is
observed in open clusters of increasing age (α Per ~50 Myr, Pleiades
~125 Myr, Hyades ~625 Myr, M67 ~4 Gyr) and field stars with asteroseismic
ages (MULTI-OBSERVATION SUPPORTED; Barnes 2003; Mamajek & Hillenbrand
2008). The physical origin is angular-momentum loss via magnetized
winds: the wind carries away angular momentum at rate

    J̇ = Ṁ_wind Ω R² (r_A/R)² = Ṁ_wind Ω R_A²

where R_A is the Alfvén radius. For the Sun R_A ≈ 10–20 R☉; for
active M dwarfs R_A can reach ~10–50 R☉, explaining their rapid
spin-down despite low Ṁ (Weber & Davis 1967; Mestel 1968).

### 26.2 Angular momentum transport inside stars

The angular momentum equation in a rotating star is

    ρ d/dt (r²Ω sin²θ) = (1/r²) d/dr (ρ ν_v r⁴ dΩ/dr) + sources

where ν_v is the effective viscosity for angular momentum transport.
Processes that transport angular momentum:

- **Convection**: turbulent viscosity ν_conv ~ v_conv ℓ_conv/3;
  redistributes angular momentum within convective zones on ~
  turnover timescale (years–millennia).
- **Meridional circulation**: Eddington–Sweet circulation velocity
  v_ES ~ Ω²R³/(GM) ~ 10⁻⁵–10⁻³ m/s — very slow; transports angular
  momentum on ~10⁸–10⁹ yr timescale (Tassoul 2000).
- **Shear instability**: when dΩ/dr exceeds a critical value,
  dynamical or secular shear instabilities mix angular momentum
  (Zahn 1992).
- **Magnetic torques**: Tayler–Spruit dynamo generates toroidal
  fields from differential rotation, producing magnetic torques that
  transport angular momentum efficiently (Spruit 2002; Maeder &
  Meynet 2005 — CONTESTED for the strength of the effect).
- **Internal gravity waves**: excited at the convective-radiative
  boundary, they transport angular momentum in radiative zones
  (Talon & Charbonnel 2005; Charbonnel & Lagarde 2010 —
  OBSERVATIONALLY INFERRED from lithium depletion and rotation
  profiles).

The asteroseismic evidence (Kepler red-giant rotation splittings;
Mosser et al. 2012; Gehan et al. 2018) shows core rotation rates
~10× slower than predicted by standard models — evidence for
additional angular-momentum transport (likely magnetic or wave-
driven; CONTESTED mechanism).

### 26.3 Critical rotation and break-up

The critical angular velocity where centrifugal force balances
gravity at the equator:

    Ω_crit = √(GM/R³ · (1−η))   ≈ √(GM/R³)   for small η

where η is the ratio of rotational to gravitational energy
(η ≈ 0.01–0.1 for main-sequence stars). In terms of v_rot:

    v_crit = √(GM/R) · √(2/3) ≈ 440 km/s for the Sun

Stars rotating near v_crit form decretion disks (Be stars), develop
equatorial mass loss, and can be spun down by winds carrying away
excess angular momentum (Langer 1998). The Be phenomenon is linked
to critical rotation: most classical Be stars rotate at 70–95% of
v_crit (Rivinius et al. 2013 — MULTI-OBSERVATION SUPPORTED).

At Ω → Ω_crit the star becomes a "rotator" with a toroidal
configuration; mass loss is enhanced at the equator forming a
decretion disk. The ΩΓ limit (Maeder & Meynet 2000) combines
rotation and Eddington factor:

    L/L_Edd,eff = Γ/(1−Γ) · 1/(1−Ω²/Ω_crit²)  → 1  as Ω → Ω_crit

This is relevant for very massive stars approaching break-up.

## 27. Rotational Mixing and Chemical Evolution

### 27.1 Rotational mixing processes

Rotation induces several mixing mechanisms that transport chemical
elements and angular momentum:

- **Meridional circulation** (Eddington–Sweet): large-scale flows
  from pole to equator and back; timescale τ_ES ~ 10⁸ yr for
  intermediate-mass stars. Efficient in radiative envelopes.
- **Shear mixing**: differential rotation creates turbulence when
  the Richardson number Ri = N²/(dU/dz)² < Ri_crit ≈ 1/4
  (Zahn 1992). Effective diffusion coefficient:

      D_shear ≈ (K/3) · Ri_crit · (dU/dz)²/N²

- **Turbulent diffusion**: convective overshoot and internal gravity
  waves mix at boundaries.
- **Horizontal turbulence**: on isobars, turbulence is strong;
  vertical mixing is suppressed (Zahn 1992).

The total effective diffusion coefficient for chemical transport is

    D_eff ≈ D_conv + D_shear + D_ES + D_wave

(Maeder & Meynet 2000). For main-sequence stars D_eff ~ 10³–10⁵
cm²/s — enough to mix CNO-processed material to the surface in
10⁶–10⁷ yr.

### 27.2 Observational signatures of rotational mixing

Rotational mixing has several observable consequences:

- **Surface nitrogen enrichment**: CNO-processed material (high N/C,
  N/O ratios) reaches the surface in rapidly rotating massive stars.
  Observed in O/B stars with v sin i > 200 km/s (Hunter et al. 2008;
  Brott et al. 2011 — MULTI-OBSERVATION SUPPORTED).
- **Helium enrichment**: He/H increases at the surface due to
  mixing of H-burning products.
- **Lithium depletion**: rotation enhances mixing of Li to hot
  interior where it burns; rapidly rotating stars show lower Li
  (Pinsonneault et al. 1989 — MULTI-OBSERVATION SUPPORTED).
- **Blue loops and evolution tracks**: rotational mixing changes the
  size of blue loops in intermediate-mass stars, affecting Cepheid
  pulsation properties (Anderson et al. 2014 — CONTESTED).

### 27.3 Rotational mixing in massive-star evolution

For massive stars (M > 15 M☉), rotational mixing is crucial because
radiative winds are too weak to remove the H envelope; rotation is
the primary mechanism for producing Wolf–Rayet stars without binary
interaction (Maeder & Meynet 2001 — CONTESTED; most WR stars are
binary-stripped, see stellar_mass_loss.md). Rotating models predict:

- Enhanced N/C and N/O at surface
- Larger convective cores (via mixing of fresh H)
- Longer main-sequence lifetimes (~10–30% extension)
- Different final masses and remnant types

The Geneva models with rotation (Ekström et al. 2012) and MESA
rotating models show that rotation can shift the minimum mass for
WR formation from ~25 M☉ to ~20 M☉ — a significant change in
population synthesis predictions.

## 28. Tidal Synchronization and Circularization

### 28.1 Equilibrium tide theory

Zahn (1975, 1977) derived the tidal synchronization timescale for
stars with convective envelopes:

    1/τ_sync = (3/2) k₂/q (M_env/M) (R/a)⁶ n²/(n_conv) 
    → τ_sync ∝ (a/R)⁶ P_orb² / (k₂ n_conv)

where k₂ ≈ 0.01–0.1 is the apsidal motion constant, q = m₂/m₁, and
n_conv is the eddy viscosity in the convective envelope. For solar-
type stars τ_sync ~ 10⁸–10¹⁰ yr at a = 10 R☉ — too slow for wide
binaries but fast enough for close binaries (P < ~10 days).

For stars with radiative envelopes, the dynamical tide (Zahn 1975;
Goldreich & Nicholson 1977) operates through resonant excitation of
g-modes; the timescale is:

    τ_dyn ∝ (a/R)⁵ (M/m₂)² P_orb^{8/3}

which is much faster than equilibrium tide for radiative stars —
explaining the circularization of massive binaries at larger
separations (Zahn & Bouchet 1989 — MULTI-OBSERVATION SUPPORTED).

### 28.2 Observed tidal effects

- **Circularization cutoff**: binaries with P < ~8–10 days are
  circularized; the cutoff period depends on stellar type and age
  (Meibom & Mathieu 2005 — MULTI-OBSERVATION SUPPORTED).
- **Synchronization**: close binaries show synchronized rotation
  (v_rot ≈ v_orb) for P < ~10 days; wider binaries show partial
  synchronization (Lurie et al. 2017 — OBSERVATIONALLY INFERRED).
- **Tidal asteroseismology**: Kepler found tidally-excited oscillations
  in heartbeat stars (eccentric binaries with periastron passages
  exciting pulsations; Thompson et al. 2012 — DIRECTLY OBSERVED).

### 28.3 Tidal evolution of eccentric binaries

For eccentric binaries, tides circularize the orbit while conserving
angular momentum, leading to:

    a_f = a_i (1−e_i²)   (angular momentum conservation)

so a highly eccentric binary shrinks dramatically during circular-
ization. This is the "Kozai migration" channel for hot Jupiters and
the formation channel for some close binaries (Fabrycky & Tremaine
2007; MULTI-OBSERVATION SUPPORTED via exoplanet eccentricity
distribution).

## 29. Asteroseismic Rotation Measurements

### 29.1 Rotational splitting

For a rotating star, oscillation frequencies split according to the
Ledoux constant C_nl:

    ν_{n,l,m} = ν_{n,l} + m (1−C_{n,l}) Ω/(2π)

where m = −l,…,+l is the azimuthal order, Ω the angular velocity, and
C_{n,l} a mode-dependent constant (~0.5 for p-modes, ~1 for g-modes
in the asymptotic limit). Measuring the splitting δν = ν_{n,l,m+1} −
ν_{n,l,m} gives Ω directly.

For solar p-modes the splitting is ~0.4 μHz near the surface;
for red-giant mixed modes the splitting probes the core rotation
(Mosser et al. 2012; Gehan et al. 2018 — DIRECTLY OBSERVED via Kepler).

### 29.2 Core vs. envelope rotation

Kepler red giants show core rotation rates ~10–100× slower than
main-sequence progenitors, but still ~5–10× faster than the envelope
— evidence for partial angular-momentum transport during the RGB
phase (Mosser et al. 2012; Gehan et al. 2018 — MULTI-OBSERVATION
SUPPORTED). The transport mechanism (magnetic, wave, or turbulent)
is CONTESTED.

For main-sequence stars, asteroseismology measures surface rotation
via p-mode splittings; for subgiants and red giants, mixed modes
probe both core and envelope rotation simultaneously — the only
direct probe of internal rotation in evolved stars.

### 29.3 Gravity-mode asteroseismology

For stars with convective cores (massive stars, γ Doradus, slowly
pulsating B stars), g-modes probe the deep interior rotation. The
g-mode period spacing ΔΠ is sensitive to the Brunt–Väisälä
frequency N, which depends on the mean molecular weight gradient
— a direct probe of chemical mixing and rotation-induced
stratification (Aerts 2021 review; MULTI-OBSERVATION SUPPORTED via
Kepler/TESS g-mode pulsators).

## 30. Rotational Effects on Stellar Structure

### 30.1 Oblateness and gravity darkening

For a rotating star in hydrostatic equilibrium, the effective
gravity at colatitude θ is

    g_eff(θ) = g(1 − (2/3)η_2 P₂(cosθ) + O(η²))

where η_2 ≈ (5/2)(v_eq²R/GM) is the flattening parameter and P₂ the
Legendre polynomial. The polar radius is smaller than equatorial
by ΔR/R ≈ (2/3)η_2 ~ 1–10% for rapid rotators.

Gravity darkening (von Zeipel 1924): the local effective temperature
scales as

    T_eff(θ) ∝ g_eff(θ)^{1/4}   (radiative envelope)
    T_eff(θ) ∝ g_eff(θ)^{β}     β ≈ 0.08–0.25 (convective envelope)

This makes rapidly rotating stars appear brighter at the poles and
dimmer at the equator — a key effect in interferometric observations
of Be stars and rapidly rotating A stars (Monnier et al. 2007 —
DIRECTLY OBSERVED).

### 30.2 Rotational effects on pulsation

Rotation modifies pulsation frequencies through:

- **Rotational splitting** (see §29.1)
- **Mode coupling**: for fast rotators, modes of different l couple
  (the "traditional approximation" breaks down)
- **Coriolis force**: in the rotating frame, the Coriolis parameter
  2Ω/ω determines whether modes are prograde or retrograde

For γ Doradus and SPB stars, rotation is essential for understanding
mode excitation and selection (Aerts 2021).

### 30.3 Rotational effects on mass loss

Rapid rotation enhances mass loss at the equator due to:

- Lower effective gravity → higher Ṁ at equator
- Centrifugal support → reduced effective escape velocity
- Decretion disks for Be stars

The total mass-loss rate for a rotating star is enhanced by factor

    Ṁ_rot/Ṁ_nonrot ≈ 1/(1−Ω²/Ω_crit²)^{α}

where α ~ 0.5–1 depends on the wind mechanism (Langer 1998 —
OBSERVATIONALLY INFERRED).

## 31. Observational Techniques for Rotation

### 31.1 Spectroscopic v sin i

The projected rotational velocity v sin i is measured from spectral
line broadening. For v sin i > ~2 km/s, lines are rotationally
broadened; for v sin i < ~2 km/s, other broadening mechanisms
dominate. The Fourier transform of the line profile gives v sin i
directly (Gray 1976). Macroturbulence adds an additional broadening
component ~5–15 km/s for giants — a major source of uncertainty for
slow rotators.

### 31.2 Photometric rotation periods

Starspot modulation gives rotation periods for active stars. Kepler
and TESS have measured rotation periods for ~100,000+ stars —
the largest rotation sample ever (McQuillan et al. 2014; Reinhold
et al. 2020). Periods range from ~0.1 days (ultra-fast rotators)
to ~100 days (old stars). The period distribution peaks at ~10–30
days for field stars — consistent with gyrochronology.

### 31.3 Interferometry and imaging

Long-baseline interferometry (VLTI, CHARA) resolves the oblateness
of rapidly rotating stars directly. Gravity darkening is measured
by comparing visibilities at different position angles. For Be
stars, the decretion disk is resolved in Hα and near-IR —
the disk size scales as R_disk ~ 3–10 R_star (Rivinius et al.
2013 — DIRECTLY OBSERVED).

### 31.4 Asteroseismic rotation (see §29)

Mode splitting gives interior rotation directly — the only
technique that probes rotation below the photosphere. Applied to
red giants, it reveals the core-envelope rotation contrast;
applied to main-sequence stars, it gives near-surface rotation
for hundreds of Kepler targets.

## 32. Unsolved Problems in Stellar Rotation

1. **Angular momentum transport mechanism**: the 10× discrepancy
   between predicted and observed core rotation rates in red giants
   — the transport mechanism (magnetic, wave, or turbulent) is
   unidentified (CONTESTED).
2. **Rotational mixing efficiency**: the diffusion coefficients for
   rotational mixing are calibrated on few stars; the dependence on
   mass, metallicity, and rotation rate is uncertain.
3. **Tidal synchronization timescales**: the Zahn theory works for
   solar-type binaries but fails for massive binaries — the dynamical
   tide theory needs refinement (Zahn & Bouchet 1989 vs. newer
   hydrodynamic simulations).
4. **Critical rotation and mass loss**: the exact behavior at
   Ω → Ω_crit (decretion disk formation, enhanced mass loss) is
   model-dependent.
5. **Rotation in Population III stars**: the initial rotation
   distribution of the first stars is unknown; affects their
   nucleosynthesis and explosion properties (SPECULATIVE).
6. **Binary tidal evolution**: the interplay of tides, mass transfer,
   and angular momentum loss in close binaries is complex and
   affects the formation of compact-object binaries.

## 22. Bibliography

**Books**
- Tassoul, J.-L. (2000), *Stellar Rotation*, Cambridge Univ. Press.
- Maeder, A. & Meynet, G. (2000), *Stellar Evolution with Rotation*,
  Springer.
- Zahn, J.-P. (2012), *Astrophysical Fluid Dynamics*, Springer.
- Aerts, C., Christensen-Dalsgaard, J., Kurtz, D.W. (2010), *Asteroseismology*,
  Springer.

**Review articles**
- Maeder, A. & Meynet, G. (2000), "Stellar rotation", ARA&A 38, 143.
- Aerts, C. (2021), "Probing the interior physics of stars through
  asteroseismology", Rev. Mod. Phys. 93, 015001.
- Zahn, J.-P. (1992), "Circulation and mixing in stellar interiors",
  ARA&A 30, 107.
- Mathis, S. (2017), "Rotational transport in stellar interiors",
  A&ARv 25, 2.
- Deheuvels, S. et al. (2012), "Seismic evidence for near solid-body
  rotation in Kepler red giants", ApJ 756, 19.
- Gehan, C. et al. (2018), "Internal rotation of main-sequence
  stars", A&A 616, A24.

**Original papers**
- von Zeipel, H. (1924), "The radiative equilibrium of a rotating
  system of gaseous masses", Mon. Not. R. Astron. Soc. 84, 684.
- Eddington, A.S. (1925), "Circulating currents in rotating stars",
  Observatory 48, 73.
- Sweet, P.A. (1950), "The importance of rotation in stellar
  evolution", Mon. Not. R. Astron. Soc. 110, 548.
- Skumanich, A. (1972), "Time scales for CA II emission decay",
  ApJ 171, 565.
- Meynet, G. & Maeder, A. (1997), "Stellar evolution with rotation",
  A&A 321, 465.
- Maeder, A. & Meynet, G. (2001), "Stellar evolution with rotation.
  VII", A&A 373, 555.
- Deheuvels, S. et al. (2012), "Seismic evidence for near solid-body
  rotation in Kepler red giants", ApJ 756, 19.
- Gehan, C. et al. (2018), "Internal rotation of main-sequence
  stars", A&A 616, A24.
- Domiciano de Souza, A. et al. (2003), "The environment of the
  fast rotator Achernar", A&A 407, L47.

**Catalogues/data**
- Kepler/TESS asteroseismic data; interferometric observations;
  spectroscopic surveys.

## 23. Glossary

- **Stellar rotation**: spin about axis.
- **Angular velocity Ω**: rad/s.
- **Period P**: days.
- **v sin i**: projected equatorial velocity.
- **Oblateness**: R_eq − R_p.
- **Roche model**: rotating star approximation.
- **Critical velocity**: breakup velocity.
- **Gravity darkening**: T_eff ∝ g^{1/4}.
- **Meridional circulation**: large-scale circulation.
- **Shear instability**: differential rotation mixing.
- **Angular momentum**: L = IΩ.
- **Magnetic braking**: angular momentum loss via winds.
- **Tidal synchronization**: binary rotation-orbit coupling.
- **Rotational splitting**: oscillation frequency splitting.
- **Differential rotation**: latitude-dependent rotation.
- **Shellular rotation**: depth-dependent rotation.

## 24. Equation and Symbol Index

- Φ_eff = −GM/r − (1/2)Ω²ϖ² — effective potential
- (R_eq − R_p)/R_eq ≈ Ω²R³/GM ≈ v_eq²/v_esc² — oblateness
- v_crit = √(GM/R_eq) ≈ 400√(M/R) km/s — breakup velocity
- τ_mix = R²/D_mix — mixing timescale
- τ_sync ≈ 10⁸(P/10days)^{16/3}(M/M☉)^{-5/3} yr — tidal sync
- Ω ∝ t^{-1/2} — Skumanich law
- L = IΩ — angular momentum
- Δω = mΩ — rotational splitting

Symbols: M (M☉), R (R☉), Ω (rad/s or Hz), P (days), v (km/s),
i (deg), I (kg·m²), L (kg·m²/s), a (m), k_2 (dimensionless),
D_mix (cm²/s), τ (yr), G (SI), g (cm/s²).

## 25. Suggested Further Study

1. Derive the Roche model and oblateness.
2. Study rotational mixing and meridional circulation.
3. Explore asteroseismic rotation measurements.
4. Read Maeder & Meynet or Tassoul.
5. Study tidal synchronization in binaries.

## 33. Selected Additional References (expansion)

- Maeder, A. & Meynet, G. (2000), "Stellar rotation", ARA&A 38, 143.
- Maeder, A. & Meynet, G. (2005), "Stellar evolution with rotation",
  A&A 440, 1041.
- Tassoul, J.-L. (2000), *Stellar Rotation* — comprehensive textbook.
- Ekström, S. et al. (2012), "Grids of stellar models with rotation",
  A&A 537, A146.
- Spruit, H.C. (2002), "Dynamo action by differential rotation",
  A&A 381, 923.
- Zahn, J.-P. (1977), "Tidal friction in close binary stars",
  A&A 57, 383.
- Zahn, J.-P. & Bouchet, L. (1989), "Tidal evolution of close
  binary stars", A&A 223, 112.
- Rivinius, T. et al. (2013), "Classical Be stars", A&ARv 21, 69.
- Aerts, C. (2021), "Probing the interiors of stars through
  asteroseismology", Rev. Mod. Phys. 93, 015001.
- McQuillan, A. et al. (2014), "Rotation periods of 34,030 Kepler
  main-sequence stars", ApJS 211, 24.
