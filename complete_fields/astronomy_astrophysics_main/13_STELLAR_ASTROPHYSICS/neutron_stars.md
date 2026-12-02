---
domain_id: AA-13-220
title: Neutron Stars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/neutron_stars.md
document_type: document
last_reviewed: 2026-11-24
---

# Neutron Stars

## Abstract

Neutron stars are the ultra-dense remnants of massive stars
(M ≳ 8–25 M☉) that have undergone core-collapse supernovae. They have
masses ~1.4 M☉, radii ~10 km, and densities ~10¹⁴–10¹⁵ g/cm³ —
matter compressed to nuclear densities. This treatise covers the
physics of neutron stars: the equation of state of dense matter,
neutron degeneracy and superfluidity, magnetic fields and pulsars,
rotation and spin-down, structure (crust, core), cooling, binary
systems, and gravitational-wave constraints. Neutron stars are the
most extreme observable objects — natural laboratories for nuclear
physics, general relativity, and dense matter.

**Keywords:** neutron star, degenerate matter, nuclear density,
equation of state, pulsar, magnetar, superfluid, superconductor,
core collapse, TOV equation, gravitational waves, mass-radius relation

## 1. Definition and Scope

Neutron stars are the compact remnants of massive stars that have
undergone core-collapse supernovae. They consist mostly of neutrons
with a small fraction of protons, electrons, and exotic particles,
compressed to nuclear densities (~2.8 × 10¹⁴ g/cm³). They have masses
~1.4 M☉ (range ~1.2–2.3 M☉), radii ~10–13 km, and surface gravities
~10¹¹–10¹² cm/s². This treatise covers their physics, structure, and
observations. It does not cover black holes or gravitational waves
detection in detail (24_GRAVITATIONAL_WAVES).

## 2. Historical Origins

- **1932** — Chadwick discovered the neutron.
- **1934** — Baade & Zwicky proposed neutron stars form in supernovae.
- **1939** — Oppenheimer & Volkoff solved the relativistic structure
  equations (TOV equation).
- **1967** — Hewish & Bell discovered pulsars — rotating neutron
  stars.
- **1970s–1980s** — Binary neutron stars, X-ray binaries, magnetars.
- **1990s–present** — RXTE, Chandra, NICER; gravitational waves
  from neutron-star mergers (GW170817).

## 3. Development of Understanding

- **Core collapse** — massive star's Fe core collapses; protons and
  electrons combine into neutrons; core rebounds → supernova.
- **Degenerate matter** — neutron degeneracy pressure supports the
  star against gravity.
- **TOV equation** — relativistic generalization of hydrostatic
  equilibrium.
- **Pulsars** — rotating, magnetized neutron stars; lighthouse model.
- **Magnetars** — neutron stars with extreme magnetic fields
  (~10¹⁴–10¹⁵ G).
- **Binary neutron stars** — inspiral and merger; gravitational waves.
- **Equation of state** — unknown at supranuclear densities;
  constrained by observations.

## 4. Fundamental Physical Principles

- **General relativity** — strong gravity requires GR; TOV equation.
- **Degeneracy pressure** — neutron degeneracy supports the star.
- **Nuclear physics** — dense matter EOS; superfluidity, superconductivity.
- **Electromagnetism** — magnetic fields ~10¹²–10¹⁵ G.
- **Rotation** — millisecond to second periods.
- **Strong nuclear force** — determines EOS at high density.
- **Weak interactions** — beta equilibrium, neutrino emission.

## 5. Mathematical Foundations

### 5.1 Tolman–Oppenheimer–Volkoff (TOV) Equation

The relativistic hydrostatic equilibrium equation for neutron stars:

$$\frac{dP}{dr} = -\frac{G(\rho + P/c^2)(m + 4\pi r^3 P/c^2)}
{r^2(1 - 2Gm/rc^2)}$$

where P is pressure, ρ is mass-energy density, m(r) is enclosed mass,
r is radius, c is light speed, G is gravitational constant.

**Dimensional check:** dP/dr [Pa/m = kg·m⁻²·s⁻²]; RHS:
G(ρ+P/c²)(m+4πr³P/c²)/[r²(1-2Gm/rc²)] → (m³/kg/s²)(kg/m³)(kg)/
(m²·dimensionless) = kg/(m²·s²) = Pa/m. ✓

This replaces Newtonian hydrostatic equilibrium; GR corrections are
~10–30% for neutron stars.

### 5.2 Mass–Radius Relation

The TOV equation with an EOS gives M(R). Different EOSs give
different M–R relations:
- **Soft EOS** — smaller radius for given mass.
- **Stiff EOS** — larger radius.
- **Maximum mass** — ~2–3 M☉ depending on EOS.

Observations constrain M–R: NICER measures radii via pulse profile
modeling; gravitational waves constrain tidal deformability.

### 5.3 Neutron Star Structure

A neutron star has layers:
- **Atmosphere** — thin (~cm), composed of H/He/C.
- **Outer crust** — ions in electron gas; neutron drip at ~10¹¹ g/cm³.
- **Inner crust** — neutron-rich nuclei + superfluid neutrons +
  superconducting protons.
- **Outer core** — superfluid neutrons + superconducting protons.
- **Inner core** — possibly exotic matter (quark matter, hyperons,
  pion condensate).

### 5.4 Pulsar Spin-Down

A pulsar loses rotational energy via magnetic dipole radiation:

$$\dot{E} = -\frac{d}{dt}\left(\frac{1}{2}I\Omega^2\right)
= -I\Omega\dot{\Omega} = \frac{2}{3c^3}B^2 R^6 \Omega^4 \sin^2\alpha$$

where I ~ 10⁴⁵ g·cm² is the moment of inertia, Ω is angular velocity,
B is magnetic field, R is radius, α is inclination angle.

The spin-down luminosity is:

$$\dot{E} = 4\pi^2 I \dot{P}/P^3$$

For the Crab pulsar (P = 33 ms, Ṗ = 4.2×10⁻¹³):
Ė ≈ 4π² × 10⁴⁵ × 4.2e-13/(0.033)³ ≈ 4.6×10³⁸ erg/s.

### 5.5 Magnetic Field Estimate

From spin-down:

$$B \approx 3.2\times10^{19}\sqrt{P\dot{P}}\ \text{G}$$

For Crab: B ≈ 3.2e19 × √(0.033 × 4.2e-13) ≈ 3.2e19 × 1.2e-7 ≈
3.8×10¹² G — typical pulsar field.

### 5.6 Tidal Deformability

For binary neutron stars, the tidal deformability Λ measures how much
a star deforms in the companion's gravitational field:

$$\Lambda = \frac{2}{3}k_2\left(\frac{c^2 R}{GM}\right)^5$$

where k_2 is the Love number (~0.1 for neutron stars). Λ constrains
the EOS; GW170817 gave Λ ~ 300–800 for a 1.4 M☉ star.

**Worked example — typical neutron star:** M = 1.4 M☉, R = 12 km.
Mean density = 1.4 × 2e33/(4/3π(1.2e6)³) ≈ 2.8e33/7.2e18 ≈ 3.9e14
g/cm³ — ~1.4× nuclear density. Surface gravity g = GM/R² ≈
6.67e-8 × 2.8e33/(1.2e6)² ≈ 1.3e14 cm/s² ~ 10¹¹ g_earth.

## 6. Physical Mechanisms

### 6.1 Core Collapse

- **Iron core collapse** — Fe core exceeds ~1.4 M☉; collapses
  dynamically.
- **Neutronization** — protons + electrons → neutrons + neutrinos;
  core becomes neutron-rich.
- **Core bounce** — nuclear density reached; core rebounds → shock.
- **Supernova explosion** — shock revives; ejects envelope.
- **Neutron star formation** — collapsed core remains.

### 6.2 Equation of State

At nuclear densities, matter is a mixture of neutrons, protons,
electrons, and possibly exotic particles (hyperons, quarks, pions).
The EOS is uncertain; constrained by:
- **Maximum mass** — ~2–3 M☉.
- **Radius** — ~10–13 km.
- **Tidal deformability** — from GW170817.
- **Cooling** — neutrino emission.

### 6.3 Superfluidity and Superconductivity

- **Neutron superfluidity** — neutrons pair (¹S₀ in crust, ³P₂ in
  core); affects cooling, glitches, oscillations.
- **Proton superconductivity** — protons pair; affects magnetic
  field evolution.
- **Consequences** — suppressed specific heat, enhanced neutrino
  emission, glitch mechanism.

### 6.4 Magnetic Fields

- **Normal pulsars** — B ~ 10¹¹–10¹³ G.
- **Magnetars** — B ~ 10¹⁴–10¹⁵ G; soft gamma repeaters, anomalous
  X-ray pulsars.
- **Field decay** — ohmic decay over ~10⁷ yr.
- **Field evolution** — accretion can bury/amplify fields.

### 6.5 Rotation

- **Normal pulsars** — P ~ 0.1–10 s.
- **Millisecond pulsars** — P ~ 1–10 ms; spun up by accretion.
- **Spin-down** — magnetic dipole radiation + particle winds.
- **Glitches** — sudden spin-ups; superfluid vortex unpinning.
- **Precession** — possible free precession.

### 6.6 Cooling

- **Neutrino cooling** — dominates for first ~10⁵ yr; modified Urca
  or direct Urca process.
- **Photon cooling** — dominates later; surface radiation.
- **Superfluid effects** — suppress specific heat and neutrino rates.
- **Heating** — magnetic field decay, accretion, internal friction.

## 7. Classification Systems

### 7.1 By Magnetic Field

- **Normal pulsars** — B ~ 10¹¹–10¹³ G.
- **Magnetars** — B ~ 10¹⁴–10¹⁵ G; SGRs, AXPs.
- **High-B pulsars** — B ~ 10¹³–10¹⁴ G.
- **Low-B pulsars** — B ~ 10⁸–10¹⁰ G; recycled.

### 7.2 By Spin Period

- **Normal pulsars** — P ~ 0.1–10 s.
- **Millisecond pulsars** — P ~ 1–10 ms; recycled.
- **Sub-millisecond** — theoretical; none observed.

### 7.3 By Emission Mechanism

- **Radio pulsars** — coherent radio emission.
- **X-ray pulsars** — accretion-powered.
- **Magnetars** — magnetic-field-powered bursts.
- **Thermal emitters** — cooling neutron stars.
- **Central compact objects** — in supernova remnants.

### 7.4 By Binary Status

- **Isolated** — single neutron stars.
- **Binary** — with MS companion, WD, or NS.
- **X-ray binaries** — accreting.
- **Double neutron stars** — both NS; inspiral → merger.

## 8. Observational Evidence

- **Pulsars** — radio pulses; timing gives P, Ṗ, B, mass.
- **X-ray** — accreting neutron stars, magnetars, cooling NS.
- **Gravitational waves** — GW170817 (NS-NS merger).
- **NICER** — pulse profile modeling → M–R.
- **Spectroscopy** — thermal emission, atomic lines.
- **Timing** — glitches, precession, orbital parameters.
- **Binaries** — masses from orbital dynamics.
- **Supernova remnants** — associated pulsars.
- **Cooling** — surface temperatures over time.

## 9. Experimental Methods and Instrumentation

- **Radio telescopes** — Arecibo, Parkes, FAST, CHIME, LOFAR.
- **X-ray observatories** — Chandra, XMM-Newton, NICER, NuSTAR.
- **Gravitational waves** — LIGO, Virgo, KAGRA.
- **Gamma-ray** — Fermi, INTEGRAL for magnetars.
- **Optical** — HST for companions, supernova remnants.
- **Timing** — precise pulsar timing arrays.
- **Interferometry** — rare; VLBI for pulsar distances.

## 10. Theoretical Models

- **TOV equation** — relativistic structure.
- **EOS models** — APR, SLy, MS1, etc.
- **Cooling models** — Page, Yakovlev, Potekhin.
- **Magnetosphere models** — pulsar emission.
- **Superfluid models** — pairing gaps, glitches.
- **Binary evolution** — population synthesis.
- **MHD simulations** — magnetar bursts, flares.

## 11. Important Discoveries

- **Neutron discovery** — Chadwick (1932).
- **Neutron star proposal** — Baade & Zwicky (1934).
- **TOV equation** — Oppenheimer & Volkoff (1939).
- **Pulsars** — Hewish & Bell (1967).
- **Crab pulsar** — associated with SN 1054.
- **Binary pulsars** — Hulse & Taylor (1974); PSR B1913+16. [DIRECTLY OBSERVED]
- **Millisecond pulsars** — Backer et al. (1982).
- **Magnetars** — Duncan & Thompson (1992).
- **GW170817** — first NS-NS merger (2017).
- **NICER M–R** — pulse profile modeling (2021+).
- **Glitches** — superfluid vortex model.
- **kilonovae** — GW170817 electromagnetic counterpart. [DIRECTLY OBSERVED]

## 12. Major Scientific Contributors

J. Robert Oppenheimer, George Volkoff, Jocelyn Bell Burnell,
Anthony Hewish, Russell Hulse, Joseph Taylor, Stanislaw Paczynski,
Robert Duncan, Christopher Thompson, Vicky Kaspi, Duncan Lorimer,
Victoria Kaspi, Scott Ransom, Maura McLaughlin, Sanja Damour.

## 13. Important Objects and Systems

- **Crab Pulsar** — PSR B0531+21; ~33 ms; SNR.
- **Vela Pulsar** — PSR B0833−45; ~89 ms; nearby SNR.
- **PSR B1913+16** — Hulse–Taylor binary; GR tests.
- **PSR J0737−3039** — double pulsar; best GR tests.
- **PSR J1909−3744** — millisecond pulsar; PTA.
- **Magnetars** — SGR 1806−20, 1E 1048.1−5937.
- **GW170817** — NS-NS merger; kilonova.
- **NICER targets** — PSR J0030+0451, PSR J0740+6620.
- **X-ray binaries** — Her X-1, Cen X-3.
- **Central compact objects** — Cas A, etc.

## 14. Representative Case Studies

1. **Crab Pulsar** — ~33 ms; SNR; synchrotron nebula; glitching. [DIRECTLY OBSERVED]
2. **PSR B1913+16** — Hulse–Taylor binary; orbital decay matches GR;
   Nobel Prize 1993. [DIRECTLY OBSERVED]
3. **PSR J0737−3039** — double pulsar; mass ratio, GR tests.
4. **GW170817** — NS-NS merger; kilonova; r-process; tidal
   deformability.
5. **PSR J0030+0451** — NICER M–R measurement.
6. **Magnetar SGR 1806−20** — giant flare 2004; B ~ 10¹⁵ G.
7. **Her X-1** — X-ray pulsar; accreting NS.

## 15. Current Research

- NICER mass–radius measurements.
- Gravitational waves from NS mergers.
- Pulsar timing arrays (NANOGrav, IPTA).
- Magnetar bursts and flares.
- Neutron star cooling.
- Equation of state constraints.
- Exoplanets around pulsars (pulsar planets).
- Fast radio bursts (possible magnetar origin).

## 16. Competing Theories

- **Equation of state** — many models; constrained by observations.
- **Supernova mechanism** — neutrino-driven vs. magnetorotational.
- **Magnetar bursts** — crust cracking vs. magnetic reconnection.
- **Glitch mechanism** — vortex unpinning vs. starquakes.
- **r-process site** — NS mergers vs. rare SNe.
- **Precession** — free vs. forced.

## 17. Uncertainties and Limitations

- EOS at supranuclear densities is unknown.
- Maximum mass is uncertain (~2–3 M☉).
- Radius is uncertain (~10–13 km).
- Internal composition is uncertain.
- Magnetic field evolution is uncertain.
- Supernova mechanism is not fully understood.
- Cooling models have uncertainties.

## 18. Unsolved Problems

- What is the equation of state of dense matter?
- What is the maximum mass of neutron stars?
- What is the internal composition (hyperons, quarks)?
- How do magnetars produce bursts?
- What causes glitches?
- How do neutron stars cool?
- What is the origin of fast radio bursts?
- How are neutron stars born?

## 19. Interdisciplinary Relationships

Connects to stellar evolution (216), supernovae (25), compact objects
(15), gravitational waves (24), nuclear physics (dense matter, 23),
general relativity (21), and cosmology (r-process, 20). Neutron stars
are natural laboratories for extreme physics.

## 20. Future Research Directions

NICER and future X-ray timing missions; LIGO/Virgo/KAGRA O4; pulsar
timing arrays; magnetar monitoring; improved EOS constraints; links
to gravitational waves and cosmology.

## 21. Comprehensive Synthesis

Neutron stars are the ultra-dense remnants of massive star core
collapse, supported by neutron degeneracy pressure and described by
the TOV equation. They have masses ~1.4 M☉, radii ~10 km, and densities
~nuclear. They manifest as pulsars (rotating, magnetized), magnetars
(extreme fields), X-ray binaries, and gravitational-wave sources.
Their equation of state is unknown at supranuclear densities and is
constrained by mass–radius measurements (NICER), gravitational waves
(GW170817), and cooling. Neutron stars are natural laboratories for
nuclear physics, general relativity, and dense matter.

## 26. Depth Expansion — The TOV Equation: Worked Examples and Numerical Integration

### 26.1 The equation and boundary conditions

The Tolman–Oppenheimer–Volkoff equations in Schwarzschild coordinates
(THEORETICALLY DERIVED from Einstein's field equations for a static,
spherically symmetric perfect fluid) are

    dP/dr = −(G m(r) ρ(r)/r²)(1 + P/(ρc²))(1 + 4πr³P/(m(r)c²))
            (1 − 2Gm(r)/(rc²))⁻¹,

    dm/dr = 4πr² ρ,

with P the pressure, ρ the total mass–energy density (including
internal energy via ρ = ρ₀ + u/c²), m(r) the enclosed gravitational
mass, and the three correction factors encoding special-relativistic
(P/ρc²) and general-relativistic (compactness 2Gm/rc²) effects. The
boundary conditions are m(0) = 0 and P(R) = 0, which defines the
stellar radius R.

### 26.2 Worked example — Newtonian limit

For a nonrelativistic star (P ≪ ρc², 2Gm/rc² ≪ 1), the TOV equation
reduces to hydrostatic equilibrium dP/dr = −Gmρ/r². For a constant-density
star of mass M and radius R, integrating gives the central pressure

    P_c = (3/8π) GM²/R⁴.

For a 1.4 M☉ neutron star with R = 12 km:

    P_c = (3/8π)(6.67e-11)(1.4×1.989e30)²/(1.2e4)⁴
        ≈ (0.119)(6.67e-11)(7.76e60)/(2.07e16)
        ≈ 2.97e33 Pa ≈ 3×10³³ Pa ≈ 3×10³⁴ dyn cm⁻² (cgs).

The full GR correction increases this by a factor ~2–3 because the
(1 − 2Gm/rc²)⁻¹ term diverges as the star approaches the Buchdahl
limit 2Gm/Rc² < 8/9. At R = 12 km, 2GM/Rc² = 2(6.67e-11)(2.78e30)/
(1.2e4·9e16) ≈ 0.34 — moderately relativistic.

### 26.3 Worked example — maximum mass

The maximum mass of a neutron star depends on the equation of state.
For a simple polytrope P = Kρ^Γ, the maximum mass scales as
(M_Ch-like) M_max ∝ K^{3/2} — but for realistic EOS the result is
obtained by integrating the TOV equations with tabulated P(ρ).
Observationally, the highest precisely measured neutron-star masses
are:

- PSR J0740+6620: M = 2.08 ± 0.07 M☉ (Shapiro delay; DIRECTLY OBSERVED)
- PSR J0348+0432: M = 2.01 ± 0.04 M☉ (Shapiro delay; DIRECTLY OBSERVED)
- PSR J1614−2230: M = 1.97 ± 0.04 M☉ (Shapiro delay; DIRECTLY OBSERVED)

These establish M_max ≳ 2.0 M☉ (MULTI-OBSERVATION SUPPORTED), ruling
out soft EOS such as pure neutron matter with hyperon softening at
low density. GW170817's tidal deformability constraint Λ(1.4 M☉) ≤
~800 (PRELIMINARY; refined analyses give Λ ≈ 300–500) requires a
moderately stiff EOS. The NICER radius measurements of
PSR J0030+0451 (R = 12.71^{+1.14}_{−1.19} km) and PSR J0740+6620
(R ≈ 13.7^{+2.6}_{−1.5} km) are consistent with R ≈ 12–13 km for
1.4–2.0 M☉ stars (MULTI-OBSERVATION SUPPORTED; PRELIMINARY for
J0740+6620 due to larger uncertainties).

## 27. Depth Expansion — Pulsar Spin-Down and Timing

### 27.1 The spin-down luminosity

A rotating magnetic dipole loses energy at the rate

    Ė = (2/3c³) B² R⁶ Ω⁴ sin²α = 4π² I Ṗ/P³,

where I ≈ (2/5)MR² ≈ 10⁴⁵ g cm² is the moment of inertia, P the spin
period, Ṗ its derivative, B the surface dipole field, and α the
magnetic obliquity. Equating the two expressions and solving for B
(the "characteristic age" formula):

    B = 3.2×10¹⁹ √(P Ṗ)  gauss   (P in s, Ṗ dimensionless).

For the Crab pulsar (P = 0.033 s, Ṗ = 4.2×10⁻¹³):

    B = 3.2×10¹⁹ √(0.033×4.2e-13) ≈ 3.8×10¹² G,
    τ_c = P/(2Ṗ) ≈ 1240 yr — consistent with the known age of the
    1054 AD supernova remnant (DIRECTLY OBSERVED; validates the
    dipole-braking model for young pulsars).

### 27.2 Braking index and magnetic field evolution

The braking index n = ΩΩ̈/Ω̇² = 2 + Ṗ/(2Ω̈)… more precisely
n = P P̈/Ṗ². For pure dipole braking n = 3; observed values are
n ≈ 2.3–2.9 for most pulsars (DIRECTLY OBSERVED; e.g., Crab n = 2.51),
deviating from 3 due to magnetic field decay, particle winds, or
obliquity evolution (STRONGLY SUPPORTED INCOMPLETE — the deviation
mechanism is not settled). Timing noise and glitches (sudden spin-ups
of Δν/ν ~ 10⁻⁹–10⁻⁶ followed by exponential recovery) provide direct
probes of the neutron-star interior superfluid (see §28).

### 27.3 Millisecond pulsars and recycling

Millisecond pulsars (MSPs; P ~ 1–10 ms) are spun up by accretion in
low-mass X-ray binaries: the accreted matter transfers angular
momentum at a rate sufficient to reach the equilibrium spin period
P_eq where the magnetospheric radius equals the corotation radius:

    P_eq ≈ 2π (GM)^{5/7} μ^{6/7} / (Ṁ^{3/7} (GM/R)^{3/7}) … 

simplified: P_eq ~ 1–10 ms for B ~ 10⁸–10⁹ G and Ṁ ~ 10⁻⁹ M☉/yr.
The observed MSP magnetic fields (B ~ 10⁸–10⁹ G, inferred from spin
down) are 10³–10⁴× weaker than normal pulsars, confirming the
recycling scenario (MULTI-OBSERVATION SUPPORTED; e.g., PSR J0437−4715
P = 5.76 ms, B ≈ 3×10⁸ G). MSPs are the most stable clocks known and
enable pulsar-timing-array searches for nanohertz gravitational waves
(see 24_GRAVITATIONAL_WAVES).

## 28. Depth Expansion — Neutron Star Interiors: Superfluidity, Glitches, and Thermal Evolution

### 28.1 Superfluid neutrons and glitches

Below the critical temperature T_c ~ 10⁹–10¹⁰ K (a few × 10⁸–10⁹ K in
the crust, ~10⁹–10¹⁰ K in the core), neutrons pair into Cooper pairs
and form a superfluid (THEORETICALLY DERIVED; DIRECTLY OBSERVED
indirectly via glitches and cooling). The superfluid neutrons rotate
via an array of quantized vortices; because the vortices are pinned to
the crustal lattice, the superfluid can store angular momentum that is
suddenly released during glitches — observed as spin-ups of
Δν/ν ~ 10⁻⁹–10⁻⁶ occurring every ~1–10 yr in young pulsars
(DIRECTLY OBSERVED; e.g., Vela glitches every ~2–3 yr with
Δν/ν ~ 2×10⁻⁶). The glitch recovery timescales (days to months)
constrain the crust–core coupling and the vortex creep parameters
(MULTI-OBSERVATION SUPPORTED; quantitative models remain
STRONGLY SUPPORTED INCOMPLETE).

### 28.2 Thermal evolution and cooling

Neutron stars cool via neutrino emission from the core (URCA and
modified URCA processes) and photon emission from the surface. The
surface temperature T_s relates to the internal temperature T_i via
the relation T_s ∝ T_i^{0.5–0.55} (depending on envelope composition;
THEORETICALLY DERIVED). Young pulsars (t < 10⁵ yr) cool rapidly via
the direct URCA process if the proton fraction exceeds the direct-URCA
threshold x_p > 1/9 — the observation that some young pulsars are
cooler than others may indicate direct URCA in more massive stars
(STRONGLY SUPPORTED INCOMPLETE). The temperature–age relation is a
key diagnostic of the EOS: stiffer EOS → larger radius → faster
neutrino cooling. X-ray observations of neutron-star surface
temperatures (Chandra, XMM-Newton, NICER) provide the observational
constraints (MULTI-OBSERVATION SUPPORTED).

### 28.3 Crust physics and magnetic field evolution

The neutron-star crust (outer ~1 km, ρ ~ 10¹¹–10¹⁷ g cm⁻³) is a Coulomb
lattice of neutron-rich nuclei. Its properties — shear modulus,
breaking strain (~0.1; PRELIMINARY), and impurity content — determine
glitch sizes, starquake energetics, and magnetic-field burial timescales.
The magnetic field in the crust decays via Ohmic dissipation and Hall
drift on timescales of 10⁴–10⁷ yr depending on temperature and field
geometry (THEORETICALLY DERIVED; CONTESTED whether this explains the
observed field decay in old pulsars). Magnetar bursts may be powered
by crustal fractures (starquakes) releasing magnetic energy, or by
magnetospheric reconnection — the two models make different
predictions for burst spectra and periodicity that are being tested
with NICER and FAST (PRELIMINARY).

## 29. Depth Expansion — Neutron Star Formation Channels and Population Synthesis

### 29.1 Core-collapse supernovae

The standard channel: massive stars (M ≳ 8–10 M☉) develop an Fe core
that collapses when it exceeds the Chandrasekhar mass. The collapse
bounces at nuclear density (ρ ~ 2–3×10¹⁴ g cm⁻³), launching a shock
that — after neutrino heating revives it — ejects the envelope and
leaves a neutron star of ~1.2–2.0 M☉ (THEORETICALLY DERIVED; the
explosion mechanism itself is STRONGLY SUPPORTED INCOMPLETE —
state-of-the-art 3D simulations still do not robustly produce
explosions across the full progenitor mass range). The neutron-star
mass function peaks near ~1.35 M☉ with a tail to ~2 M☉
(MULTI-OBSERVATION SUPPORTED from binary pulsar masses).

### 29.2 Electron-capture and accretion-induced collapse

In the narrow mass range ~8–10 M☉, the core may collapse via
electron capture on ²⁴Mg/²⁰Ne before reaching Fe — producing a
lower-mass neutron star with a smaller kick (PRELIMINARY; candidate
events include SN 1054/Crab and some low-luminosity SNe).
Accretion-induced collapse of a massive white dwarf in a binary
could also produce a neutron star, but no confirmed case exists
(UNKNOWN; candidate events such as the possible collapse of
V445 Pup remain unverified).

### 29.3 Binary neutron stars and gravitational waves

The double-pulsar PSR J0737−3039 (P_A = 22.7 ms, P_B = 2.77 s) has
a total mass of 2.59 M☉ and will merge in ~85 Myr, emitting
gravitational waves that have already been detected indirectly via
orbital decay matching GR to 0.05% (DIRECTLY OBSERVED; Nobel Prize
2020). GW170817 (2017) was the first NS–NS merger detected in
gravitational waves and across the electromagnetic spectrum — it
produced a kilonova (AT2017gfo), short gamma-ray burst GRB 170817A,
and heavy elements via the r-process (DIRECTLY OBSERVED;
see 38_ELEMENTAL_AND_ISOTOPIC_ORIGINS). The NS–NS merger rate
inferred from GW170817 is ~10–1700 Gpc⁻³ yr⁻¹ (PRELIMINARY;
large uncertainty due to single-event statistics), consistent with
the observed Galactic binary pulsar population.

### 29.4 Neutron star–black hole mergers

GW200105 and GW200115 (2020) were the first confident NS–BH merger
detections, with component masses ~1.4–2.0 M☉ (NS) and ~5–9 M☉ (BH).
No electromagnetic counterpart was detected, consistent with the
BH swallowing the NS without tidal disruption (PRELIMINARY; the
absence of ejecta constrains the BH spin and the NS EOS). These
events probe the lower edge of the BH mass gap and the NS maximum
mass simultaneously.

## 30. Depth Expansion — Magnetar Burst Physics and Fast Radio Burst Connection

### 30.1 Magnetar burst taxonomy

Magnetars exhibit three classes of high-energy bursts (DIRECTLY
OBSERVED; taxonomy MULTI-OBSERVATION SUPPORTED):

- **Short bursts**: ~0.1–1 s duration, luminosity ~10³⁶–10³⁸ erg s⁻¹,
  occurring in storms of hundreds to thousands of events. Attributed
  to crustal fractures (starquakes) or magnetospheric reconnection
  releasing magnetic energy (STRONGLY SUPPORTED INCOMPLETE — the two
  mechanisms predict different spectra and periodicities).
- **Intermediate bursts**: ~seconds to minutes, luminosity up to
  ~10⁴¹ erg s⁻¹.
- **Giant flares**: ~0.2–0.5 s initial spike releasing ~10⁴⁴–10⁴⁶ erg,
  followed by a pulsating tail lasting ~minutes powered by the
  trapped fireball. Only three confirmed events: SGR 0526−66 (1979),
  SGR 1900+14 (1998), SGR 1806−20 (2004, the most energetic at
  ~2×10⁴⁶ erg isotropic equivalent).

### 30.2 The magnetar–FRB connection

The April 2020 detection of a millisecond radio burst from SGR
1935+2154 by CHIME and STARE2 (FRB 200428) demonstrated that at least
some fast radio bursts originate from magnetars (DIRECTLY OBSERVED;
PRELIMINARY extrapolation to the extragalactic FRB population —
cosmological FRBs may have different progenitors). The FRB-like burst
from SGR 1935+2154 had a luminosity ~10³⁴ erg s⁻¹ in radio, far below
the giant-flare energetics, suggesting a coherent emission mechanism
— likely synchrotron maser emission from a relativistic blast wave
or magnetic reconnection in the magnetosphere (STRONGLY SUPPORTED
INCOMPLETE; multiple competing models exist).

### 30.3 Magnetar quiescent emission

Magnetars in quiescence emit persistent X-ray luminosity
L_X ~ 10³³–10³⁵ erg s⁻¹ — 10–1000× higher than ordinary pulsars of
similar age — powered by magnetic-field decay rather than rotational
energy (DIRECTLY OBSERVED; the decay timescale τ_B ~ 10⁴–10⁵ yr for
B ~ 10¹⁵ G is consistent with Ohmic + Hall decay in the crust).
The quiescent spectra show blackbody components with kT ~ 0.3–0.5 keV
from the hot polar caps heated by returning currents, plus a power-law
tail from magnetospheric emission (MULTI-OBSERVATION SUPPORTED).

## 31. Depth Expansion — Neutron Star Equation of State: Competing Models

The EOS of supranuclear-density matter is unknown from first
principles; several families of models bracket the possibilities
(STRONGLY SUPPORTED INCOMPLETE — all are phenomenological):

- **Nucleonic EOS**: matter composed of neutrons, protons, electrons,
  and muons. Stiffness varies with the nuclear symmetry energy and
  three-body forces; typical maximum masses 1.8–2.3 M☉, radii
  11–14 km for 1.4 M☉ (THEORETICALLY DERIVED; calibrated to nuclear
  scattering data).
- **Hyperonic EOS**: includes Λ, Σ, Ξ hyperons at ρ ≳ 2–3×10¹⁴ g cm⁻³.
  Hyperon softening typically reduces M_max below 2 M☉ unless strong
  hyperon–hyperon repulsion is included (CONTESTED; the observed
  2 M☉ pulsars disfavor the softest hyperonic EOS).
- **Quark-matter EOS**: deconfined u, d, s quarks (possibly in a
  color-superconducting phase). Can be stiff enough for M_max > 2 M☉;
  hybrid stars with quark cores are a viable alternative
  (STRONGLY SUPPORTED INCOMPLETE).
- **Boson/condensate models**: pion or kaon condensates soften the EOS;
  generally disfavored by the 2 M☉ constraint but not excluded
  (PRELIMINARY).

The NICER + GW170817 combination currently favors R(1.4 M☉) ≈
11.8–13.1 km and Λ(1.4 M☉) ≈ 300–600, consistent with moderately stiff
nucleonic or hybrid EOS (MULTI-OBSERVATION SUPPORTED; PRELIMINARY
pending more events and improved NICER analyses).
## 22. Bibliography

**Books**
- Shapiro, S.L. & Teukolsky, S.A. (1983), *Black Holes, White Dwarfs,
  and Neutron Stars*, Wiley.
- Glendenning, N.K. (2000), *Compact Stars*, Springer.
- Haensel, P., Potekhin, A.Y., Yakovlev, D.G. (2007), *Neutron Stars 1*,
  Springer.
- Weber, F. (1999), *Pulsars as Astrophysical Laboratories for Nuclear
  and Particle Physics*, IoP.
- Kaspi, V.M. & Beloborodov, A.M. (2017), "Magnetars", ARA&A 55, 261.

**Review articles**
- Lattimer, J.M. & Prakash, M. (2004), "The physics of neutron stars",
  Science 304, 536.
- Lattimer, J.M. & Prakash, M. (2016), "The equation of state of hot,
  dense matter and neutron stars", Phys. Rep. 621, 127.
- Haensel, P., Potekhin, A.Y., Yakovlev, D.G. (2007), *Neutron Stars 1*,
  Springer.
- Kaspi, V.M. & Beloborodov, A.M. (2017), "Magnetars", ARA&A 55, 261.
- Lorimer, D.R. & Kramer, M. (2004), *Handbook of Pulsar Astronomy*,
  Cambridge.
- Ransom, S.M. (2018), "Pulsar timing arrays", in *Gravitational Wave
  Astrophysics*, Springer.
- Abbott, B.P. et al. (LIGO/Virgo, 2017), "GW170817: observation of
  gravitational waves from a binary neutron star inspiral", Phys.
  Rev. Lett. 119, 161101.

**Original papers**
- Baade, W. & Zwicky, F. (1934), "On supernovae", Proc. Nat. Acad.
  Sci. 20, 254.
- Oppenheimer, J.R. & Volkoff, G.M. (1939), "On massive neutron
  cores", Phys. Rev. 55, 374.
- Hewish, A., Bell, S.J., Pilkington, J.D.H., et al. (1968), "Observation
  of a rapidly pulsating radio source", Nature 217, 709.
- Hulse, R.A. & Taylor, J.H. (1974), "Discovery of a pulsar in a
  binary system", ApJ 195, L51.
- Taylor, J.H. & Weisberg, J.M. (1989), "Further evidence for
  gravitational radiation", ApJ 345, 434.
- Backer, D.C., Kulkarni, S.R., Heiles, C., Davis, M.M., Goss, W.M.
  (1982), "A millisecond pulsar", Nature 300, 615.
- Duncan, R.C. & Thompson, C. (1992), "Formation of very strongly
  magnetized neutron stars", ApJ 392, L9.
- Yakovlev, D.G. & Pethick, C.J. (2004), "Neutron star cooling", ARA&A
  42, 169.
- Page, D., Lattimer, J.M., Prakash, M., Steiner, A.W. (2004),
  "Minimal cooling of neutron stars", ApJS 155, 623.
- Riley, T.E. et al. (NICER, 2019), "A NICER view of PSR J0030+0451",
  ApJL 887, L21.
- Miller, M.C. et al. (NICER, 2019), "The radius of PSR J0030+0451
  from NICER data", ApJL 887, L24.
- Abbott, B.P. et al. (2017), "GW170817: measurement of neutron star
  radii and equation of state", Phys. Rev. Lett. 119, 161101.
- Drout, M.R. et al. (2017), "Light curves of the neutron star merger
  GW170817/SSS17a", Science 358, 1570.
- Coulter, D.A. et al. (2017), "Swope Supernova Survey 2017a (SSS17a)",
  Science 358, 1556.
- Kasen, D. et al. (2017), "Origin of the heavy elements in binary
  neutron-star mergers", Nature 551, 80.

**Catalogues/data**
- ATNF Pulsar Catalogue; LIGO/Virgo catalog; NICER observations;
  XMM-Newton/Chandra archives.

## 23. Glossary

- **Neutron star**: degenerate neutron-rich remnant.
- **TOV equation**: relativistic hydrostatic equilibrium.
- **Equation of state (EOS)**: P(ρ) for dense matter.
- **Pulsar**: rotating magnetized neutron star.
- **Magnetar**: neutron star with extreme B field.
- **Millisecond pulsar**: recycled, spun-up pulsar.
- **Superfluid**: neutron pairing in interior.
- **Superconductor**: proton pairing.
- **Core collapse**: Fe core collapse → SN → NS.
- **Glitch**: sudden spin-up.
- **Spin-down**: rotational energy loss.
- **Tidal deformability**: Λ = (2/3)k_2(c²R/GM)^5.
- **Kilonova**: EM counterpart of NS merger.
- **Direct/modified Urca**: neutrino cooling processes.
- **Moment of inertia**: I ~ 10⁴⁵ g·cm².
- **Love number**: k_2 for tidal deformability.

## 24. Equation and Symbol Index

- dP/dr = −G(ρ+P/c²)(m+4πr³P/c²)/[r²(1−2Gm/rc²)] — TOV
- dm/dr = 4πr²ρ — mass continuity
- R ∝ M^{-1/3} — mass–radius (approximate)
- M_max ~ 2–3 M☉ — maximum mass
- Ė = −IΩΩ̇ = (2/3c³)B²R⁶Ω⁴sin²α — spin-down power
- B ≈ 3.2×10¹⁹√(PṖ) G — magnetic field estimate
- Λ = (2/3)k_2(c²R/GM)^5 — tidal deformability
- g = GM/R² — surface gravity
- ρ̄ = 3M/(4πR³) — mean density

Symbols: M (M☉), R (km), P (Pa or dyn/cm²), ρ (g/cm³), m (M☉),
r (km), c (m/s), G (cgs or SI), B (G), Ω (rad/s), I (g·cm²),
Ṗ (s/s), α (deg), k_2 (dimensionless), Λ (dimensionless),
ν (Hz), t (yr), E (erg or J).

## 25. Suggested Further Study

1. Solve the TOV equation for a simple EOS.
2. Study pulsar timing and spin-down.
3. Explore mass–radius constraints from NICER and GW.
4. Read Lattimer & Prakash reviews or Shapiro & Teukolsky.
5. Study superfluidity and glitches.

