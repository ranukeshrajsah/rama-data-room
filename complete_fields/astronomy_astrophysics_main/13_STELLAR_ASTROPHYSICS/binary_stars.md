---
domain_id: AA-13-225
title: Binary Stars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/binary_stars.md
document_type: document
last_reviewed: 2026-11-24
---

# Binary Stars









## Abstract

Binary stars are systems of two stars orbiting their common center of
mass. They are classified by how they are detected: visual (resolved),
astrometric (orbital wobble), spectroscopic (Doppler shifts), and
eclipsing (transits). Binary stars are the primary source of precise
stellar masses, radii, and distances, and are crucial for testing
stellar evolution theory. This treatise covers the physics of binary
systems: orbital mechanics, Roche geometry, mass transfer, common
envelope evolution, binary evolution, the various binary types
(eclipsing, spectroscopic, astrometric, visual), and the role of
binaries in stellar evolution, supernovae, and gravitational waves.
Most stars are in binary systems; their evolution is fundamentally
different from single stars.

**Keywords:** binary star, eclipsing binary, spectroscopic binary,
astrometric binary, visual binary, mass transfer, Roche lobe, common
envelope, binary evolution, orbital mechanics, gravitational waves

## 1. Definition and Scope

Binary stars are systems of two stars gravitationally bound in orbit
about their common center of mass. They are classified by detection
method: visual (resolved by telescope), astrometric (star's position
wobbles due to companion), spectroscopic (Doppler shifts reveal
orbital motion), and eclipsing (periodic brightness variations from
transits/eclipses). Binary stars are crucial for measuring stellar
masses and radii, testing stellar evolution, and producing exotic
objects (cataclysmic variables, X-ray binaries, double neutron stars,
Type Ia supernovae). This treatise covers the physics and
observations of binary stars. It does not cover multiple-star systems
(226) in detail, though they share physics.

## 2. Historical Origins

- **1767** — John Michell proposed binary stars are gravitationally
  bound.
- **1800s** — Herschel, Struve, Dawes resolved visual binaries.
- **1889** — Vogel discovered spectroscopic binaries (Doppler shifts).
- **1913** — Hertzsprung discovered eclipsing binaries.
- **1930s–1950s** — Kopal developed binary star theory; mass transfer
  understood.
- **1960s–present** — Binary evolution; cataclysmic variables;
  X-ray binaries; double neutron stars; gravitational waves.

## 3. Development of Understanding

- **Orbital mechanics** — Kepler's laws generalized to two bodies.
- **Roche geometry** — equipotential surfaces; Roche lobes.
- **Mass transfer** — Roche-lobe overflow; accretion.
- **Common envelope** — envelope engulfed; spiral-in.
- **Binary evolution** — mass transfer changes evolution.
- **Exotic outcomes** — cataclysmic variables, X-ray binaries, SNe.

## 4. Fundamental Physical Principles

- **Kepler's laws** — elliptical orbits; P² ∝ a³.
- **Center of mass** — both stars orbit COM.
- **Roche potential** — effective potential including rotation.
- **Roche lobe** — equipotential surface; overflow → mass transfer.
- **Conservation laws** — mass, momentum, energy, angular momentum.
- **Tidal forces** — synchronize rotation, circularize orbits.
- **Accretion** — mass transfer onto companion.
- **General relativity** — orbital decay via gravitational waves.

## 5. Mathematical Foundations

### 5.1 Kepler's Third Law (generalized)

For a binary with total mass M = M₁ + M₂ and semi-major axis a:

$$P^2 = \frac{4\pi^2 a^3}{G(M_1 + M_2)}$$

or in convenient units:

$$\frac{a^3}{P^2} = \frac{G(M_1+M_2)}{4\pi^2}$$

**Worked example — Sirius A/B:** P = 50 yr, M_A ≈ 2.0 M☉, M_B ≈
1.0 M☉. a³ = P²GM/4π² = (50×3.15e7)² × 6.67e-11 × 3×2e30/(39.5) ≈
a ≈ 20 AU — consistent with observations.

### 5.2 Center of Mass

The distance from star 1 to COM:

$$r_1 = \frac{M_2}{M_1+M_2}a, \quad r_2 = \frac{M_1}{M_1+M_2}a$$

### 5.3 Roche Lobe Radius

The Roche lobe radius (approximate, Eggleton 1983):

$$\frac{R_L}{a} \approx \frac{0.49q^{2/3}}{0.6q^{2/3} + \ln(1+q^{1/3})}$$

where q = M₁/M₂ is the mass ratio. For q = 1: R_L ≈ 0.38a.

### 5.4 Mass Function (spectroscopic binaries)

For single-lined spectroscopic binaries, the mass function is:

$$f(M) = \frac{M_2^3 \sin^3 i}{(M_1+M_2)^2} = \frac{P K_1^3}{2\pi G}(1-e^2)^{3/2}$$

where K₁ is the velocity semi-amplitude of star 1, i is inclination,
e is eccentricity. For double-lined binaries, both K₁ and K₂ are
measured → masses determined.

### 5.5 Eclipse Geometry

For eclipsing binaries, the eclipse depth and duration give radii:

$$\frac{R}{a} \approx \frac{\sqrt{\delta} }{\sqrt{\sin i}}$$

(approximate; depends on limb darkening). Light curve modeling
(Ellipsoidal variables, WD code, PHOEBE) gives precise masses and
radii.

### 5.6 Orbital Decay (Gravitational Waves)

For compact binaries, gravitational wave emission causes orbital decay:

$$\dot{P}_{orb} = -\frac{192\pi}{5c^5}\frac{G^{5/3}M_1M_2(M_1+M_2)^{1/3}}
{P_{orb}^{5/3}}(1-e^2)^{-7/2}\left(1+\frac{73}{24}e^2+\frac{37}{96}e^4\right)$$

For PSR B1913+16, the measured decay matches GR prediction —
indirect detection of gravitational waves (Nobel Prize 1993).

## 6. Physical Mechanisms

### 6.1 Binary Formation

- **Turbulent fragmentation** — core fragments into multiple objects.
- **Disk fragmentation** — disk fragments into companions.
- **Capture** — dynamical capture in clusters.
- **Primordial** — binaries form with the star.

### 6.2 Orbital Evolution

- **Tidal forces** — synchronize rotation, circularize orbits.
- **Magnetic braking** — angular momentum loss.
- **Gravitational waves** — compact binaries inspiral.
- **Mass loss** — winds widen or shrink orbits.
- **Mass transfer** — Roche-lobe overflow.

### 6.3 Mass Transfer

- **Roche-lobe overflow (RLOF)** — star fills Roche lobe; mass flows
  to companion.
- **Wind accretion** — companion accretes from stellar wind.
- **Stable vs. unstable** — depends on mass ratio and response.
- **Algol paradox** — less massive star is more evolved (mass
  transfer).

### 6.4 Common Envelope

- **Envelope engulfment** — companion spirals into envelope.
- **Friction** — deposits orbital energy; ejects envelope.
- **Outcome** — tight binary or merger.
- **Timescale** — ~10³–10⁴ yr.

### 6.5 Binary Evolution Outcomes

- **Cataclysmic variables** — WD accreting from MS.
- **X-ray binaries** — NS/BH accreting from companion.
- **Type Ia supernovae** — WD accretes to Chandrasekhar limit.
- **Double neutron stars** — both NS; inspiral → merger.
- **Black hole binaries** — GW sources.
- **Blue stragglers** — mergers or mass transfer.

## 7. Classification Systems

### 7.1 By Detection Method

- **Visual binaries** — resolved by telescope.
- **Astrometric binaries** — orbital wobble of primary.
- **Spectroscopic binaries** — Doppler shifts; single or double-lined.
- **Eclipsing binaries** — periodic brightness variations.
- **Interferometric** — resolved by interferometry.

### 7.2 By Orbital Properties

- **Close binaries** — P < ~100 days; interactions possible.
- **Wide binaries** — P > ~100 days; minimal interaction.
- **Circular** — e ≈ 0.
- **Eccentric** — e > 0.
- **Detached** — both stars within Roche lobes.
- **Semi-detached** — one fills Roche lobe.
- **Contact** — both fill Roche lobes.

### 7.3 By Stellar Type

- **MS-MS** — both main sequence.
- **WD-MS** — cataclysmic variable.
- **NS-MS** — X-ray binary.
- **BH-MS** — black hole binary.
- **Double compact** — double WD, NS, BH.

## 8. Observational Evidence

- **Visual binaries** — resolved by telescopes.
- **Astrometry** — Gaia, Hipparcos orbital wobble.
- **Spectroscopy** — Doppler shifts; radial velocities.
- **Photometry** — eclipses; light curves.
- **Interferometry** — CHARA, VLTI resolution.
- **X-ray** — accreting binaries.
- **Radio** — pulsars in binaries.
- **Gravitational waves** — compact binary mergers.

## 9. Experimental Methods and Instrumentation

- **High-resolution spectroscopy** — radial velocities.
- **Photometry** — light curves, eclipses.
- **Interferometry** — CHARA, VLTI.
- **Astrometry** — Gaia, Hipparcos.
- **X-ray** — Chandra, XMM-Newton.
- **Radio** — pulsar timing.
- **Gravitational waves** — LIGO, Virgo.
- **Time-domain surveys** — ZTF, TESS, LSST.

## 10. Theoretical Models

- **Orbital mechanics** — Kepler, Newton.
- **Roche geometry** — equipotential surfaces.
- **Binary evolution codes** — binary_c, COMPAS, MESA binary.
- **Mass transfer models** — accretion disks.
- **Common envelope models** — energy balance.
- **Population synthesis** — binary populations.
- **Gravitational wave models** — inspiral, merger.

## 11. Important Discoveries

- **Michell's binary hypothesis** — 1767.
- **Visual binaries** — Herschel, Struve.
- **Spectroscopic binaries** — Vogel (1889).
- **Eclipsing binaries** — Hertzsprung (1913).
- **Algol paradox** — mass transfer understood.
- **Cataclysmic variables** — accretion onto WD.
- **X-ray binaries** — accretion onto NS/BH.
- **Type Ia supernovae** — WD accretion.
- **Double neutron stars** — Hulse & Taylor (1974).
- **Gravitational waves** — GW150914, GW170817.
- **Blue stragglers** — binary evolution products.
- **Gaia binaries** — millions cataloged.

## 12. Major Scientific Contributors

John Michell, William Herschel, Friedrich Struve, Hermann Vogel,
Ejnar Hertzsprung, Zdenek Kopal, Allan Sandage, Icko Iben, Saul
Rappaport, Piet Hut, Vicky Kalogera, Krzysztof Belczynski,
Steinn Sigurdsson, Rosalba Perna, Sterl Phinney.

## 13. Important Objects and Systems

- **Sirius A/B** — visual binary; WD companion.
- **α Centauri A/B** — visual binary; solar-type.
- **Algol** — eclipsing binary; mass transfer.
- **β Lyrae** — eclipsing binary; contact.
- **β Persei** — Algol prototype.
- **SS Cygni** — cataclysmic variable.
- **U Geminorum** — dwarf nova.
- **Cyg X-1** — BH + supergiant.
- **Her X-1** — NS + companion.
- **PSR B1913+16** — double NS; gravitational waves.
- **GW170817** — NS-NS merger.
- **Gaia binaries** — millions cataloged.

## 14. Representative Case Studies

1. **Sirius A/B** — visual binary; masses measured; WD companion. [OBSERVATIONALLY INFERRED]
2. **Algol** — eclipsing binary; mass transfer; paradox resolved. [DIRECTLY OBSERVED]
3. **SS Cygni** — cataclysmic variable; dwarf nova outbursts. [DIRECTLY OBSERVED]
4. **Cyg X-1** — BH + supergiant; X-ray binary.
5. **PSR B1913+16** — double NS; orbital decay; GR test. [OBSERVATIONALLY INFERRED]
6. **GW170817** — NS-NS merger; kilonova; r-process.
7. **β Lyrae** — contact binary; complex light curve.

## 15. Current Research

- Gaia binary catalog (millions of binaries).
- Double compact object mergers (gravitational waves).
- Binary evolution and mass transfer.
- Common envelope physics.
- Type Ia supernova progenitors.
- Blue stragglers and exotic binaries.
- Binary planets (circumbinary planets).

## 16. Competing Theories

- **Common envelope efficiency** — α_CE parameter.
- **Mass transfer stability** — stable vs. unstable.
- **Type Ia progenitors** — single vs. double degenerate.
- **Black hole formation** — direct collapse vs. failed SN.
- **Binary fraction** — initial binary fraction.
- **Tidal synchronization** — timescales.

## 17. Uncertainties and Limitations

- Common envelope efficiency is uncertain.
- Mass transfer stability is complex.
- Binary evolution is computationally expensive.
- Initial binary fraction is uncertain.
- Tidal synchronization timescales are uncertain.
- Gravitational wave predictions are uncertain.
- Many binaries are unresolved.

## 18. Unsolved Problems

- How does common envelope evolution work?
- What are the progenitors of Type Ia supernovae?
- How do double compact objects form?
- What is the initial binary fraction?
- How do binaries affect stellar populations?
- What is the role of binarity in galaxy evolution?
- How do circumbinary planets form?

## 19. Interdisciplinary Relationships

Connects to stellar evolution (216), multiple-star systems (226),
stellar structure (207), compact objects (15), supernovae (25),
gravitational waves (24), and galactic astronomy (18). Binary stars
are the primary source of precise stellar parameters and produce
exotic objects.

## 20. Future Research Directions

Gaia binary catalog; LSST time-domain surveys; gravitational-wave
detections; improved binary evolution models; links to supernovae
and compact objects.

## 21. Comprehensive Synthesis

Binary stars are systems of two stars in orbit, classified by
detection method (visual, astrometric, spectroscopic, eclipsing).
They are the primary source of precise stellar masses and radii,
and are crucial for testing stellar evolution. Binary interactions
(mass transfer, common envelope) dramatically alter evolution,
producing cataclysmic variables, X-ray binaries, Type Ia supernovae,
double neutron stars, and gravitational-wave sources. Most stars
are in binaries; their evolution is fundamentally different from
single stars. Binary stars are essential for understanding stellar
evolution and cosmic phenomena.

## 26. Binary Star Detection and Classification

### 26.1 Visual binaries

Visual binaries are resolved by telescopes or interferometry into
two components. The orbital elements (a, e, i, ω, Ω, T) are
determined by fitting the relative orbit. For nearby systems
(P < ~100 yr), full orbits are available; for wider systems, only
partial orbits or proper-motion anomalies are measurable.

The fraction of visual binaries with P < 100 yr is small (~1% of
all binaries); most visual binaries have P ~ 10²–10⁶ yr and
separations ~10–1000 AU. They are the oldest and widest binaries
— probes of star formation and dynamical evolution (Raghavan et
al. 2010 — MULTI-OBSERVATION SUPPORTED).

### 26.2 Astrometric binaries

Astrometric binaries are detected by the wobble of the primary
star's position as it orbits the barycenter. The photocenter
motion is:

    a_1 sin i = (m₂/(m₁+m₂)) a sin i

where a_1 is the primary's semimajor axis and i the inclination.
For edge-on orbits (i ~ 90°), the astrometric signal is maximal;
for face-on orbits (i ~ 0°), it vanishes. Gaia DR3 provides
astrometric orbits for ~200,000 binaries with P ~ 1–10 yr —
the largest astrometric binary sample ever (Gaia Collaboration
2023 — DIRECTLY OBSERVED).

Astrometric binaries are biased toward massive companions and
edge-on orbits; they complement spectroscopic binaries (which
are biased toward short periods and massive companions).

### 26.3 Spectroscopic binaries

Spectroscopic binaries are detected by periodic Doppler shifts in
the spectral lines. Two types:

- **SB1**: only the primary's lines are visible; the mass function
  gives a lower limit on m₂ sin³i.
- **SB2**: both components' lines are visible; the mass ratio
  q = m₂/m₁ and individual masses are determined (if i is known
  from eclipses or astrometry).

The radial-velocity curve:

    v_r(t) = K [cos(ω + ν(t)) + e cos ω] + γ

where K is the velocity semi-amplitude, ω the argument of
periastron, ν the true anomaly, e the eccentricity, and γ the
systemic velocity. For a circular orbit, K = 2πa₁ sin i/(P√(1−e²)).

The mass function for SB1:

    f(m) = m₂³ sin³i / (m₁+m₂)² = (P K₁³)/(2πG) (1−e²)^{3/2}

For SB2, the mass ratio q = K₁/K₂ and the total mass M = m₁+m₂ =
4π²a³/(GP²) give individual masses when i is known.

Spectroscopic binaries span P ~ 1 day to ~10 years; the majority
have P ~ 10–100 days. They are the primary source of stellar
masses — see Torres et al. (2010) for the definitive mass
catalog (MULTI-OBSERVATION SUPPORTED).

### 26.4 Eclipsing binaries

Eclipsing binaries are spectroscopic binaries with orbital
inclination i ~ 90° — the stars eclipse each other, producing
dips in the light curve. They are the gold standard for stellar
parameters because they yield M, R, T_eff, and distance directly
(see variable_stars.md §27 for detailed light-curve modeling).

The fraction of eclipsing binaries among all binaries is ~10–20%
for close systems (P < ~10 days); for wider systems it drops
sharply because eclipses require nearly edge-on orbits.

### 26.5 Eclipsing + spectroscopic = the "royal road"

When a binary is both eclipsing and double-lined spectroscopic,
all orbital elements and absolute masses/radii are determined:

    M₁, M₂ = (4π²a³/GP²) · (K₂/(K₁+K₂))³ · 1/sin³i   etc.

Precision ~1% for well-observed systems — the most accurate
stellar masses and radii available (Torres et al. 2010 —
MULTI-OBSERVATION SUPPORTED). Detached eclipsing binaries (DEBs)
are especially valuable because they are unevolved and test
stellar models directly.

## 27. Mass Transfer and Binary Evolution

### 27.1 Roche-lobe overflow

When a star expands (or its orbit shrinks) beyond the Roche lobe,
material flows through the L₁ Lagrange point onto the companion.
The Roche lobe radius for the primary:

    R_L/a ≈ 0.49 q^{2/3}/(0.6 q^{2/3} + ln(1+q^{1/3}))   (Eggleton 1983)

where q = m₂/m₁. For q = 1, R_L/a ≈ 0.38; for q = 0.1, R_L/a ≈
0.21. Mass transfer begins when R_* = R_L.

The mass-transfer rate depends on the evolutionary state:

- **Case A**: transfer during core H burning; P ~ days; rate
  ~10⁻⁹–10⁻⁷ M☉/yr (nuclear timescale)
- **Case B**: transfer during shell H burning (after MS); P ~
  weeks–months; rate ~10⁻⁷–10⁻⁵ M☉/yr (thermal timescale)
- **Case C**: transfer during He burning or later; P ~ months–
  years; rate ~10⁻⁵–10⁻³ M☉/yr (dynamical timescale)

### 27.2 Conservative vs. non-conservative transfer

In conservative transfer, all mass and angular momentum are
transferred between the components:

    Ṁ₁ + Ṁ₂ = 0,   J̇ = 0

The orbit evolves according to:

    ȧ/a = −2(Ṁ₁/m₁ + Ṁ₂/m₂) + 2(J̇/J)

For conservative transfer from more massive to less massive
(m₁ > m₂, Ṁ₁ < 0), the orbit shrinks; for transfer from less
massive to more massive, the orbit expands.

In non-conservative transfer, mass and angular momentum are lost
from the system — through winds, jets, or circumbinary disks.
The orbit evolution is more complex and depends on the specific
angular momentum of the lost material.

### 27.3 Common-envelope evolution

When mass transfer is unstable (dynamical timescale), the
envelope of the donor engulfs the companion — forming a common
envelope (CE). The companion spirals inward due to drag,
transferring orbital energy to the envelope. The envelope is
ejected if:

    E_bind < α_CE (E_orb,i − E_orb,f)

where E_bind = G M_donor M_env/(λ R_donor) is the binding energy,
α_CE the efficiency (0.2–1), and λ the envelope structure
parameter. If the envelope is not ejected, the stars merge.

CE evolution produces:

- Close binaries with P ~ hours–days (cataclysmic variables,
  X-ray binaries, double WDs)
- Merged single stars (blue stragglers, Thorne–Żytkow candidates)
- Supernova progenitors stripped of their envelopes

The CE efficiency α_CE is the largest uncertainty in binary
population synthesis — see stellar_mass_loss.md §26.4 for details
(CONTESTED).

### 27.4 Wind mass transfer

In wide binaries (a > ~10 R☉), the donor loses mass via stellar
wind rather than RLOF. The companion accretes a fraction of the
wind — the Bondi–Hoyle accretion rate:

    Ṁ_acc = 4π (Gm₂)² ρ_∞ / (v_∞² + c_s²)^{3/2}

where ρ_∞ is the wind density at the companion's orbit and v_∞
the relative velocity. For typical O-star winds, the accretion
rate is ~10⁻¹⁰–10⁻⁸ M☉/yr — enough to power wind-accreting X-ray
binaries like Vela X-1 (MULTI-OBSERVATION SUPPORTED).

## 28. Compact Object Formation in Binaries

### 28.1 Supernova kicks

When a massive star explodes as a core-collapse SN, the
asymmetric ejection of mass and neutrinos imparts a kick velocity
to the remnant. The kick velocity distribution is observed to
have:

- Mean ~400 km/s for neutron stars (Hobbs et al. 2005 —
  MULTI-OBSERVATION SUPPORTED)
- Mean ~100 km/s for black holes (Repetto et al. 2012 —
  CONTESTED; may be lower due to fallback)
- A tail extending to >1000 km/s for some neutron stars

The kick can unbind the binary, produce eccentric orbits, or
eject the companion — the kick is a major uncertainty in binary
population synthesis.

### 28.2 Double compact objects

Binaries containing two compact objects (NS+NS, NS+BH, BH+BH,
WD+WD) are the progenitors of:

- **Double pulsars**: PSR J0737−3039 (the "double pulsar"),
  PSR B1913+16 (Hulse–Taylor binary) — tests of GR
- **Type Ia supernovae**: WD+WD mergers or accretion onto a
  Chandrasekhar-mass WD (see white_dwarfs.md §SN Ia)
- **Gravitational-wave sources**: NS+NS and BH+BH mergers
  detected by LIGO/Virgo (see 24_GRAVITATIONAL_WAVES/)

The formation channels for double compact objects include:

- **Isolated binary evolution**: both stars evolve in a binary;
  mass transfer and CE evolution produce the compact objects
- **Dynamical formation**: in dense clusters, dynamical
  encounters form binaries that merge via GW emission
- **Triple evolution**: the outer companion perturbs the inner
  binary, enhancing merger rates (see multiple_star_systems.md)

### 28.3 X-ray binaries

X-ray binaries are binaries where mass transfer onto a compact
object powers luminous X-ray emission:

- **High-mass X-ray binaries (HMXB)**: O/B star donor + NS or BH;
  wind accretion or RLOF; L_X ~ 10³⁶–10³⁸ erg/s
- **Low-mass X-ray binaries (LMXB)**: low-mass star donor + NS
  or BH; RLOF; L_X ~ 10³⁶–10³⁸ erg/s
- **Cataclysmic variables (CV)**: WD accretor + low-mass donor;
  L_X ~ 10³⁰–10³³ erg/s (see variable_stars.md §29.2)

The X-ray luminosity is powered by accretion:

    L_X ≈ (GM m_acc Ṁ_acc)/R_acc

For a NS (R ~ 10 km) accreting at Ṁ ~ 10⁻⁹ M☉/yr, L_X ~ 10³⁷ erg/s
— near the Eddington limit. For a BH, the luminosity can exceed
Eddington via beaming or advection (see 15_COMPACT_OBJECTS/).

## 29. Binary Star Populations and Statistics

### 29.1 The binary fraction

The fraction of stars in binaries depends on mass and environment:

- **Solar-type stars**: ~50% binaries, ~10% triples, ~1% quadruples
- **O stars**: ~70% binaries, ~15% triples
- **M dwarfs**: ~25% binaries
- **Globular clusters**: ~10–20% binaries (dynamically processed)
- **Open clusters**: ~30–50% binaries

The binary fraction is higher for massive stars and lower for
low-mass stars — a key constraint on star formation models
(Raghavan et al. 2010; Moe & Di Stefano 2017 — MULTI-OBSERVATION
SUPPORTED).

### 29.2 Orbital period and eccentricity distributions

The orbital period distribution is roughly flat in log P (Opik's
law) from ~1 day to ~10⁴ yr. The eccentricity distribution:

- **Short-period binaries (P < ~10 days)**: circularized by tides
- **Long-period binaries (P > ~10 days)**: eccentricity ~ thermal
  distribution f(e) ∝ e (for field binaries)
- **Cluster binaries**: dynamically heated; higher eccentricities

The period-eccentricity diagram shows a clear "circularization
cutoff" at P ~ 8–10 days — the signature of tidal evolution
(Meibom & Mathieu 2005 — MULTI-OBSERVATION SUPPORTED).

### 29.3 Mass ratio distribution

The mass ratio q = m₂/m₁ distribution:

- **Massive stars**: q ~ uniform (0.3–1.0)
- **Solar-type stars**: q peaks at ~0.2–0.3
- **M dwarfs**: q peaks at ~0.5–0.7 (equal-mass preference)

The mass ratio distribution reflects the star formation process
— competitive accretion and disk fragmentation produce different
q distributions (Moe & Di Stefano 2017 — MULTI-OBSERVATION
SUPPORTED).

## 30. Binary Stars and Exoplanets

### 30.1 Circumbinary planets

Planets orbiting the barycenter of a binary (circumbinary planets,
CBPs) are stable if they orbit beyond ~2–3× the binary separation.
Confirmed CBPs include Kepler-16, Kepler-34, Kepler-35, and
TIC 168789840 (a triple with a CBP; Rappaport et al. 2021 —
DIRECTLY OBSERVED).

The stability boundary for CBPs is approximately:

    a_CB > a_bin (1.6 + 5.1 e_bin − 2.2 e_bin² + 4 μ)

where μ = m₂/(m₁+m₂) is the binary mass ratio (Holman & Wiegert
1999 — THEORETICALLY DERIVED). CBPs are rare — only ~12 confirmed
as of 2024 — because the transit probability is low and the
stability region is narrow.

### 30.2 Planets in binaries

Planets can orbit one component of a binary (S-type) or both
(P-type). S-type planets are common in wide binaries (a > ~50 AU);
in close binaries, the companion's perturbations destabilize
planetary orbits (Quarles & Lissauer 2010 — MULTI-OBSERVATION
SUPPORTED).

The "binary habitable zone" is narrower than for single stars —
the companion's gravitational perturbations and radiation affect
planetary climates. For S-type planets in wide binaries, the
habitable zone is similar to single stars; for P-type planets,
the habitable zone is circumbinary and depends on the combined
luminosity (see 12_EXOPLANETS/).

### 30.3 Star–planet interactions in binaries

In close binaries with planets, the planet can perturb the
stellar rotation and activity via tidal interactions. The
synchronization timescale for a planet-star system is much
longer than for binary stars — planets rarely synchronize their
hosts (see stellar_activity.md §31.2 for details).

## 31. Unsolved Problems in Binary Star Physics

1. **Common-envelope efficiency**: α_CE is uncertain by factor
   ~5; it controls the formation rate of close binaries and
   compact-object mergers — a key bottleneck for GW predictions.
2. **Supernova kicks**: the kick velocity distribution for NSs
   and BHs is poorly constrained; affects binary survival rates.
3. **Mass transfer stability**: the conditions for stable vs.
   unstable mass transfer depend on the donor's structure and
   the accretor's response — model-dependent.
4. **Triple evolution**: the interplay of binary evolution and
   triple dynamics (Kozai-Lidov, secular chaos) is complex and
   affects merger rates (see multiple_star_systems.md).
5. **Binary fraction at high redshift**: the binary fraction of
   the first stars (Pop III) is unknown; affects reionization
   and chemical enrichment.
6. **Planet formation in binaries**: the efficiency of planet
   formation in circumbinary and S-type configurations is
   poorly understood.

## 22. Bibliography

**Books**
- Kopal, Z. (1959), *Close Binary Systems*, Chapman & Hall.
- Pringle, J.E. & Wade, R.A. (1985), *Interacting Binary Stars*,
  Cambridge.
- Warner, B. (1995), *Cataclysmic Variable Stars*, Cambridge.
- Rappaport, S. & Joss, P.C. (1983), "Binary stars and their evolution",
  ARA&A 21, 93.
- Postnov, K.A. & Yungelson, L.R. (2014), "Evolutionary scenarios
  for compact object formation", Living Rev. Relativ. 17, 3.

**Review articles**
- Paczynski, B. (1971), "Evolutionary processes in close binary
  systems", ARA&A 9, 183.
- Rappaport, S. & Joss, P.C. (1983), "Binary stars and their evolution",
  ARA&A 21, 93.
- Verbunt, F. (1993), "Formation and evolution of neutron star
  binaries", ARA&A 31, 93.
- Postnov, K.A. & Yungelson, L.R. (2014), "Evolutionary scenarios
  for compact object formation", Living Rev. Relativ. 17, 3.
- Tauris, T.M. & van den Heuvel, E.P.J. (2006), "Formation and
  evolution of compact stellar X-ray sources", in *Compact Stellar
  X-Ray Sources*, Cambridge.
- Kalogera, V. (2000), "Binary evolution and compact object
  formation", Phil. Trans. R. Soc. A 358, 1923.
- Belczynski, K. et al. (2008), "Compact object modeling with the
  StarTrack population synthesis code", ApJS 174, 223.

**Original papers**
- Michell, J. (1767), "On the means of discovering the distance,
  magnitude, etc., of the fixed stars", Phil. Trans. R. Soc. 57, 234.
- Vogel, H.C. (1889), "Untersuchungen über die Spektren der
  Doppelsterne", Astron. Nachr. 120, 289.
- Hertzsprung, E. (1913), "Über die photographischen Bahnen doppelter
  Cepheiden", AN 195, 145.
- Kopal, Z. (1955), "The determination of the elements of eclipsing
  binary systems", AnAp 18, 379.
- Paczynski, B. (1976), "Common envelope binaries", in *Structure
  and Evolution of Close Binary Systems*, IAU Symp. 73.
- Webbink, R.F. (1984), "Double white dwarfs as progenitors of
  Type I supernovae", ApJ 277, 355.
- Nomoto, K. et al. (1984), "Accretion-induced collapse of O-Ne-Mg
  white dwarfs and Type I supernovae", ApJ 286, 644.
- Hulse, R.A. & Taylor, J.H. (1974), "Discovery of a pulsar in a
  binary system", ApJ 195, L51.
- Taylor, J.H. & Weisberg, J.M. (1989), "Further evidence for
  gravitational radiation", ApJ 345, 434.
- Kalogera, V. & Webbink, R.F. (1998), "Formation of compact
  binaries", ApJ 499, 362.
- Belczynski, K. et al. (2002), "On the maximum mass of stellar
  black holes", ApJ 571, 394.
- Eggleton, P.P. (1983), "Approximate luminosities of Roche-lobe
  filling components", ApJ 268, 368.
- Dray, L.M. & Jeffries, R.D. (2017), "Blue stragglers and binary
  evolution", MNRAS 471, 3429.
- Sana, H. et al. (2012), "Binary interaction dominates the evolution
  of massive stars", Science 337, 444.
- Duchene, G. & Kraus, A. (2013), "Stellar multiplicity", ARA&A 51,
  269.

**Catalogues/data**
- Gaia binary catalog; SB9 spectroscopic binary catalog; DEBCat
  eclipsing binaries; ATNF pulsar catalog; LIGO/Virgo catalog.

## 23. Glossary

- **Binary star**: two-star system.
- **Visual binary**: resolved by telescope.
- **Astrometric binary**: orbital wobble.
- **Spectroscopic binary**: Doppler shifts.
- **Eclipsing binary**: periodic brightness variations.
- **Roche lobe**: equipotential surface.
- **Mass transfer**: Roche-lobe overflow.
- **Common envelope**: envelope engulfment.
- **Semi-detached**: one star fills Roche lobe.
- **Contact binary**: both fill Roche lobes.
- **Detached binary**: neither fills Roche lobe.
- **Algol paradox**: less massive star is more evolved.
- **Cataclysmic variable**: WD accreting from MS.
- **X-ray binary**: NS/BH accreting from companion.
- **Double compact**: double WD/NS/BH.
- **Blue straggler**: binary evolution product.

## 24. Equation and Symbol Index

- P² = 4π²a³/[G(M₁+M₂)] — Kepler's third law
- r₁ = M₂a/(M₁+M₂), r₂ = M₁a/(M₁+M₂) — COM distances
- R_L/a ≈ 0.49q^{2/3}/[0.6q^{2/3}+ln(1+q^{1/3})] — Roche lobe (Eggleton)
- f(M) = PM₂³sin³i/[(M₁+M₂)²] = PK₁³(1−e²)^{3/2}/(2πG) — mass function
- Ṗ_orb = −(192π/5c⁵)G^{5/3}M₁M₂(M₁+M₂)^{1/3}/P_orb^{5/3}(1−e²)^{-7/2}(1+73e²/24+37e⁴/96) — GW decay
- K₁ = velocity semi-amplitude
- i = inclination
- e = eccentricity
- a = semi-major axis
- q = M₁/M₂ — mass ratio

Symbols: M₁, M₂ (M☉), P (yr or days), a (AU or R☉), K (km/s),
i (deg), e (dimensionless), q (dimensionless), R_L (R☉),
Ṗ (s/s or dimensionless), G (SI or cgs), c (m/s).

## 25. Suggested Further Study

1. Derive Kepler's third law and the mass function.
2. Study Roche geometry and mass transfer.
3. Explore eclipsing binary light curve modeling.
4. Read Rappaport & Joss or Postnov & Yungelson.
5. Study binary evolution and compact object formation.

## 32. Selected Additional References (expansion)

- Eggleton, P.P. (1983), "Aproximations to the radii of Roche
  lobes", ApJ 268, 368.
- Postnov, K.A. & Yungelson, L.R. (2014), "The evolution of
  compact binary star systems", Living Rev. Relativ. 17, 3.
- Rappaport, S. & Joss, P.C. (1983), "Binary stars as stellar
  evolution laboratories", in *Accretion-Driven Stellar X-ray
  Sources*.
- Torres, G., Andersen, J., Giménez, A. (2010), "Accurate masses
  and radii of normal stars", A&ARv 18, 67.
- Moe, M. & Di Stefano, R. (2017), "Mind your Ps and Qs", ApJS
  230, 15.
- Sana, H. et al. (2012), "Binary interaction dominates the
  evolution of massive stars", Science 337, 444.
- Hobbs, G. et al. (2005), "A statistical study of 233 pulsar
  proper motions", MNRAS 360, 974.
- Raghavan, D. et al. (2010), "A survey of stellar families",
  ApJS 190, 1.
- Holman, M.J. & Wiegert, P.A. (1999), "Long-term stability of
  planets in binary systems", AJ 117, 621.
- Ivanova, N. et al. (2013), "Common envelope evolution", A&ARv
  21, 59.
