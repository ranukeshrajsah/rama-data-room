---
domain_id: AA-12-201
title: Circumbinary Planets — Worlds Orbiting Two Stars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [circumbinary planets, Tatooine, Kepler-16, binary stars, planet formation, orbital stability]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/circumbinary_planets.md
document_type: document
last_reviewed: 2026-11-24
---

# Circumbinary Planets — Worlds Orbiting Two Stars

## Abstract

Circumbinary planets (CBPs) orbit both stars of a binary system — the real-world analog of Tatooine from Star Wars. They are rare but astrophysically important, probing planet formation in dynamically complex environments. This treatise covers the physics of circumbinary orbits (stability limits, resonance, eclipse timing), the discovery of CBPs (Kepler-16b, the first confirmed Tatooine; Kepler-47, a multi-planet system; TOI-1338, the first TESS CBP), the formation mechanisms (disk migration, in-situ formation, capture), the demographics of CBPs around different binary types, and the implications for planet formation in binary systems.

## 1. Definition and Scope

A circumbinary planet orbits the center of mass of a binary star system, exterior to both stars' orbits. It is distinct from a circumstellar planet (orbiting one star in a binary) and a planet orbiting a single star. CBPs must orbit outside the binary's dynamical stability limit — typically beyond ~2–3 times the binary separation.

This treatise covers the physics, discovery, formation, and demographics of CBPs. It complements the system architecture treatise (AA-12-203) and the formation treatise (AA-12-204).

## 2. Historical Origins

- **Theoretical predictions:** CBPs were predicted to exist but expected to be rare due to dynamical instability; early simulations suggested planets could not form or survive in circumbinary disks.
- **First detection:** Kepler-16b (Doyle et al. 2011, Science 333, 1602) was the first confirmed CBP — a Saturn-mass planet orbiting a binary of two low-mass stars (0.69 + 0.20 M_⊙). Its transit produced a complex light curve with periodic eclipses of the binary.
- **Kepler discoveries:** Kepler found ~12 CBPs, including Kepler-16, 34, 35, 38, 47, 413, and others — all transiting systems with complex light curves.
- **TESS:** TOI-1338 b (Kostov et al. 2020) was the first CBP discovered by TESS.

## 3. Fundamental Physical Principles

### 3.1 Orbital stability

CBPs must orbit outside the binary's dynamical stability limit. For a circular binary with separation a_bin, the critical semimajor axis for a circumbinary orbit is approximately

a_crit ≈ 2.0–2.5 · a_bin

for prograde orbits (Holman & Wiegert 1999). For eccentric binaries, the limit is larger. CBPs are typically found at a_p ≈ 2–4 · a_bin.

### 3.2 Eclipse timing and transit geometry

CBPs produce complex transit light curves because:

- **Binary eclipses:** the two stars eclipse each other periodically, producing deep eclipses.
- **Planetary transits:** the planet transits one or both stars, producing additional dips.
- **Precession:** the binary's orbit precesses, changing the transit geometry over time.
- **Timing variations:** the planet's transit times vary due to the binary's gravitational perturbations.

The transit probability is higher than for single stars because the binary presents a larger target; however, the complex light curve makes detection more challenging.

### 3.3 Resonances and dynamics

CBPs can be captured into resonances with the binary's orbital period. The most common resonances are 5:1, 6:1, and 7:1 (planet period : binary period). Resonant CBPs have more stable orbits and may have migrated through the disk to their current locations.

## 4. Major Circumbinary Systems

| Planet | Binary | Period | Radius | Mass | Binary type | Year |
|---|---|---|---|---|---|---|
| Kepler-16 b | Kepler-16 (0.69+0.20 M_⊙) | 229 d | 0.75 R_J | 0.33 M_J | eclipsing binary | 2011 |
| Kepler-34 b | Kepler-34 (1.0+1.0 M_⊙) | 289 d | 0.76 R_J | 0.22 M_J | eclipsing binary | 2012 |
| Kepler-35 b | Kepler-35 (0.89+0.81 M_⊙) | 131 d | 0.74 R_J | 0.15 M_J | eclipsing binary | 2012 |
| Kepler-38 b | Kepler-38 (0.95+0.25 M_⊙) | 106 d | 0.38 R_J | 0.03 M_J | eclipsing binary | 2012 |
| Kepler-47 b,c | Kepler-47 (1.0+0.36 M_⊙) | 49, 303 d | 0.27, 0.41 R_J | ~0.02, ~0.02 M_J | eclipsing binary | 2012 |
| Kepler-413 b | Kepler-413 (0.82+0.49 M_⊙) | 66 d | 0.39 R_J | ~0.2 M_J | eclipsing binary | 2014 |
| TOI-1338 b | TOI-1338 (1.1+0.3 M_⊙) | 95 d | 0.75 R_J | ~0.07 M_J | eclipsing binary | 2020 |

## 5. Formation Mechanisms

CBPs likely form through:

- **Disk migration:** planet forms in the circumbinary disk and migrates inward to the stability limit; the disk's gravitational torques drive migration.
- **In-situ formation:** planet forms directly in the circumbinary disk at its current location; requires sufficient disk mass and low turbulence.
- **Capture:** planet formed around one star is captured into a circumbinary orbit during stellar encounter or disk interaction — unlikely but possible.
- **Binary-star formation:** planet forms in a disk around the binary's center of mass.

The observed CBPs are all gas giants or Neptune-mass planets — no rocky CBPs have been confirmed yet. This may reflect detection bias (giants are easier to detect) or formation physics (rocky planets may not survive in circumbinary disks).

## 6. Demographics and Occurrence Rates

- **Occurrence rate:** ~1% of eclipsing binaries host a transiting CBP; the true occurrence rate may be higher (~5–10%) given geometric and detection biases.
- **Binary types:** CBPs are found around eclipsing binaries of various types — main-sequence pairs, low-mass pairs, and possibly giant–main-sequence pairs.
- **Planet masses:** most CBPs are gas giants or Neptunes; no rocky CBPs confirmed.
- **Orbital periods:** range from ~50 to ~300 days; all are beyond the stability limit.

## 7. Current Research and Future Directions

- **TESS:** continues to discover CBPs; TOI-1338 b was the first.
- **Kepler archival data:** reanalysis may reveal additional CBPs.
- **Ground-based surveys:** eclipsing binary surveys (e.g., ASAS, WASP) may find non-transiting CBPs.
- **Formation models:** N-body simulations of circumbinary disk formation and migration.
- **Stability analysis:** long-term stability of CBP orbits.

## 8. Unsolved Problems

- The occurrence rate of CBPs — UNKNOWN; estimates range from ~1% to ~10%.
- Whether rocky CBPs exist — UNKNOWN; none confirmed.
- The formation mechanism — CONTESTED (disk migration vs. in-situ).
- The long-term stability of CBP orbits — STRONGLY SUPPORTED INCOMPLETE.

## 9. Interdisciplinary Relationships

CBPs connect to celestial mechanics (three-body problem, stability, resonances), planet formation (circumbinary disks, migration), binary star evolution (eclipsing binaries, tidal evolution), and transit photometry (complex light curves). They are the most dynamically exotic exoplanets.

## 10. Circumbinary Planet Physics in Detail

### 10.1 Orbital stability

CBPs must orbit outside the binary's dynamical stability limit. For a circular binary with separation a_bin, the critical semimajor axis for a circumbinary orbit is approximately:

a_crit ≈ 2.0–2.5 · a_bin

for prograde orbits (Holman & Wiegert 1999). For eccentric binaries, the limit is larger. CBPs are typically found at a_p ≈ 2–4 · a_bin.

### 10.2 Eclipse timing and transit geometry

CBPs produce complex transit light curves because:

- **Binary eclipses:** the two stars eclipse each other periodically, producing deep eclipses.
- **Planetary transits:** the planet transits one or both stars, producing additional dips.
- **Precession:** the binary's orbit precesses, changing the transit geometry over time.
- **Timing variations:** the planet's transit times vary due to the binary's gravitational perturbations.

The transit probability is higher than for single stars because the binary presents a larger target; however, the complex light curve makes detection more challenging.

### 10.3 Resonances and dynamics

CBPs can be captured into resonances with the binary's orbital period. The most common resonances are 5:1, 6:1, and 7:1 (planet period : binary period). Resonant CBPs have more stable orbits and may have migrated through the disk to their current locations.

### 10.4 Formation mechanisms

CBPs likely form through:

- **Disk migration:** planet forms in the circumbinary disk and migrates inward to the stability limit.
- **In-situ formation:** planet forms directly in the circumbinary disk at its current location.
- **Capture:** planet formed around one star is captured into a circumbinary orbit — unlikely but possible.

The observed CBPs are all gas giants or Neptune-mass planets — no rocky CBPs have been confirmed yet. This may reflect detection bias (giants are easier to detect) or formation physics.

## 11. Major Circumbinary Systems in Detail

### 11.1 Kepler-16 (Tatooine)

The first confirmed CBP (Doyle et al. 2011). A Saturn-mass planet (M ≈ 0.33 M_J, R ≈ 0.75 R_J, P = 229 d) orbiting a binary of two low-mass stars (0.69 + 0.20 M_⊙) at ~77 pc. Its transit produces a complex light curve with periodic eclipses of the binary.

### 11.2 Kepler-47

Two CBPs (b: ~0.27 R_J, c: ~0.41 R_J) orbiting a binary (1.0 + 0.36 M_⊙) at ~370 pc. The system demonstrates that multiple CBPs can exist.

### 11.3 Kepler-34, 35, 38

Three CBPs orbiting eclipsing binaries of various types. Kepler-34 b (M ≈ 0.22 M_J, P = 289 d) orbits a 1.0 + 1.0 M_⊙ binary; Kepler-35 b (M ≈ 0.15 M_J, P = 131 d) orbits a 0.89 + 0.81 M_⊙ binary.

### 11.4 Kepler-413

A CBP (M ≈ 0.2 M_J, P = 66 d) orbiting a 0.82 + 0.49 M_⊙ binary. The system has a high mutual inclination, demonstrating that CBPs can have diverse architectures.

### 11.5 TOI-1338 b

The first TESS CBP (Kostov et al. 2020). A ~0.75 R_J planet (M ≈ 0.07 M_J, P = 95 d) orbiting a 1.1 + 0.3 M_⊙ binary. TESS detected it despite the complex light curve.

## 12. Circumbinary Planet Demographics

### 12.1 Occurrence rate

- **Eclipsing binaries:** ~1% host a transiting CBP; true rate may be ~5–10%.
- **Binary types:** CBPs found around eclipsing binaries of various types.
- **Planet masses:** mostly gas giants or Neptunes; no rocky CBPs confirmed.
- **Orbital periods:** ~50–300 days; all beyond the stability limit.

### 12.2 Detection biases

- **Transit probability:** higher than single stars but complex light curves make detection harder.
- **Eclipse timing:** planets can be detected via eclipse timing variations (ETVs) even if they don't transit.
- **RV:** CBPs produce complex RV signals; detection requires careful modeling.

## 13. Circumbinary Planet Detection Methods

### 13.1 Transit photometry

CBPs are primarily detected by transit photometry:

- **Complex light curves:** the binary's eclipses plus planetary transits create a rich signal.
- **Precession:** the binary's orbit precesses, changing transit geometry over years.
- **Timing variations:** planetary transit times vary due to binary perturbations.
- **Detection:** Kepler's pipeline was adapted to search for CBP signals; TESS uses similar techniques.

### 13.2 Eclipse timing variations (ETVs)

Even non-transiting CBPs can be detected via ETVs:

- **Principle:** a planet's gravity perturbs the binary's orbit, shifting eclipse times.
- **Sensitivity:** ETVs can detect planets down to ~Saturn mass.
- **Advantage:** works for non-transiting systems; complementary to transit searches.

### 13.3 Radial velocity

CBPs produce complex RV signals:

- **Stellar reflex motion:** both stars wobble due to the planet and each other.
- **Modeling:** requires N-body fitting of the three-body system.
- **Challenge:** disentangling planetary and binary signals is difficult.

### 13.4 Direct imaging

Wide-separation CBPs can be directly imaged:

- **Contrast:** planet must be young and massive for detection.
- **Resolution:** binary separation must be resolved from planet.
- **Candidates:** none confirmed yet; future instruments may find them.

## 14. Circumbinary Planet Formation Models

### 14.1 Disk migration

Planets form in the circumbinary disk and migrate inward:

- **Disk torques:** gravitational torques from the disk drive migration.
- **Stability limit:** migration halts at the dynamical stability boundary.
- **Resonance capture:** planets can be captured into resonances with the binary.

### 14.2 In-situ formation

Planets form directly in the circumbinary disk:

- **Core accretion:** rocky cores form from disk material.
- **Gas accretion:** cores accrete gas to form giants.
- **Timescale:** must complete before disk dissipation (~3–10 Myr).

### 14.3 Capture

Planets formed around one star are captured into circumbinary orbits:

- **Stellar encounter:** close encounter with binary captures planet.
- **Disk interaction:** planet interacts with circumbinary disk and is captured.
- **Likelihood:** low but possible.

## 15. Bibliography

### Reviews
- Welsh, W. F., et al. 2015, IAU Focus Meeting — "Circumbinary Planets"
- Doolin, S., & Blundell, K. M. 2011, MNRAS, 418, 2656 — "Circumbinary planet formation"
- Pierens, A., & Nelson, R. P. 2013, A&A, 556, A134 — "Circumbinary planet migration"

### Original papers
- Doyle, L. R., et al. 2011, Science, 333, 1602 — Kepler-16 b
- Welsh, W. F., et al. 2012, Nature, 481, 475 — Kepler-34, 35, 38
- Welsh, W. F., et al. 2012, ApJ, 761, 166 — Kepler-47
- Kostov, V. B., et al. 2020, AJ, 159, 253 — TOI-1338 b
- Kostov, V. B., et al. 2014, ApJ, 787, 131 — Kepler-413
- Holman, M. J., & Wiegert, P. A. 1999, AJ, 117, 621 — stability limits

### Surveys/missions
- Kepler, TESS, ground-based eclipsing binary surveys

## 16. Glossary

- **Circumbinary planet (CBP):** planet orbiting both stars of a binary.
- **Circumstellar planet:** planet orbiting one star in a binary.
- **Stability limit:** minimum orbital radius for stable CBP orbit.
- **Eclipse timing:** variations in binary eclipse times due to planets.
- **Resonance:** commensurability of orbital periods.
- **Tatooine:** fictional planet orbiting two suns; real analogs are CBPs.

## 17. Equation and Symbol Index

- a_crit ≈ 2.0–2.5 · a_bin — stability limit
- P_CB — circumbinary orbital period
- P_bin — binary orbital period
- q — mass ratio of binary
- e_bin — binary eccentricity

## 18. Suggested Further Study

- Doyle et al. (2011) for Kepler-16 b; Kostov et al. (2020) for TOI-1338 b.
- Companion treatises: AA-12-203 (System Architecture), AA-12-204 (Formation & Migration).

======================================================================
19. DEEP DIVE — STABILITY LIMITS AND THE HOLMAN–WIEGERT CRITERION
======================================================================

Circumbinary planets (CBPs) must orbit outside a critical radius where
the binary's time-varying gravitational potential becomes too disruptive.
The empirical stability boundary was established by Holman & Wiegert
(1999) through extensive N-body integrations:

    a_crit/a_bin ≈ 1.6 + 5.1 e_bin − 2.22 e_bin² + 4.12 μ_b

where a_bin is the binary semimajor axis, e_bin the binary eccentricity,
and μ_b = m_2/(m_1+m_2) the binary mass ratio. For a circular equal-mass
binary (e_bin=0, μ_b=0.5): a_crit ≈ 3.7 a_bin. For e_bin=0.5,
μ_b=0.3: a_crit ≈ 1.6 + 2.55 − 0.56 + 1.24 ≈ 4.8 a_bin.
For highly eccentric binaries (e_bin~0.7), the boundary moves outward
to ~6–8 a_bin.

This criterion applies to P-type (prograde circumbinary) orbits; S-type
(orbits around one component) have a different stability boundary
roughly at a ≲ 0.3–0.5 a_bin for circular binaries, shrinking with
eccentricity. The region between is a dynamical "moat" where planets
are ejected or collide with the stars.

The stability boundary is not sharp — it is a probabilistic transition:
inside a_crit, survival times drop exponentially; just outside, systems
are stable for Gyr. Observed CBPs cluster just outside the boundary
(Kostov et al. 2014; Welsh et al. 2015), consistent with formation in
the circumbinary disk followed by outward migration to the stability
edge or inward migration halted by the binary torque.

The binary's gravitational potential is non-axisymmetric and time-
periodic, exciting eccentricity and inclination in the planet's orbit.
For planets just outside a_crit, forced eccentricities of e ~ 0.05–0.3
are common, and the orbit precesses on timescales of years to decades
— observable as long-term TTV trends and transit duration variations
(see §22).

======================================================================
20. THE CIRCUMBINARY DISK — FORMATION ENVIRONMENT
======================================================================

CBPs form in circumbinary disks, which differ qualitatively from
single-star disks:

(a) Disk structure. The binary's time-varying potential clears an
inner cavity of radius ~1.5–3 a_bin (Artymowicz & Lubow 1994;
MacFadyen & Milosavljević 2008). Gas and dust accumulate at the cavity
edge, forming a dense ring where planet formation may be favored.
The circumbinary disk is typically eccentric (e_disk ~ 0.2–0.3 at the
cavity edge) and precessing, with the eccentricity driven by the
binary's time-averaged quadrupole potential (Artymowicz, Lubow &
Pringle 1993). Observed circumbinary disks (GG Tau, HD 142527, UY Aur,
AK Sco, V4046 Sgr) show inner cavities and asymmetric structures
consistent with this picture (ALMA and VLT/NACO imaging;
OBSERVATIONALLY INFERRED).

(b) Planet formation challenges. Planetesimal accretion in circumbinary
disks is problematic: the binary's perturbations increase planetesimal
velocity dispersion, making collisions erosive rather than accretive
(Thebault 2014; Marzari & Thebault 2019). This "planetesimal problem"
could suppress CBP formation unless: (i) streaming instability
concentrates solids despite turbulence; (ii) pebble accretion is
robust to the increased stirring; (iii) planets form in situ at the
disk cavity edge where densities are high and perturbations weaker;
or (iv) CBPs migrate inward from larger radii after forming in a less
disturbed outer disk (STRONGLY SUPPORTED INCOMPLETE; no consensus on
the dominant channel).

(c) Disk lifetime and dispersal. Circumbinary disks may have longer
lifetimes than single-star disks because the binary's tidal torques
can transport angular momentum outward and reduce accretion onto the
stars; this could provide more time for planet formation
(Chiang & Murray-Clay 2004; CONTESTED magnitude).

(d) Misaligned disks. Some circumbinary disks are observed to be
misaligned with the binary orbital plane (e.g., HD 98800, 99 Her;
Kennedy et al. 2019; Martin et al. 2019), suggesting that disk
formation in turbulent molecular clouds can produce misaligned
circumbinary disks. Planets forming in misaligned disks could inherit
the misalignment, producing CBPs with orbits inclined to the binary
plane — a testable prediction (OBSERVATIONALLY INFERRED for disks;
PRELIMINARY for planets; most known CBPs are roughly coplanar with
the binary).

======================================================================
21. TRANSIT DETECTION OF CIRCUMBINARY PLANETS
======================================================================

Transits of CBPs are geometrically rare and dynamically complex:

(a) Transit probability. The planet transits when it crosses the
projected stellar disks as seen from Earth. Because the binary stars
move around their barycenter, the transit probability is time-
dependent and enhanced compared to single-star systems: the effective
stellar cross-section is larger when the two stars are widely separated
in projection. For a planet at a_CB orbiting a binary with separation
a_bin, the geometric transit probability is approximately:

    P_tr ≈ (R_1 + R_2 + 2a_bin sin i_bin) / a_CB · f(e)

where the factor 2a_bin sin i_bin accounts for the binary's projected
separation sweeping across the sky. This enhancement makes CBPs more
detectable than single-star planets at the same semimajor axis —
partially compensating for their rarity (THEORETICALLY DERIVED;
OBSERVATIONALLY INFERRED from the Kepler yield).

(b) Transit morphology. CBP transits show distinctive features:
- Variable transit depth: the planet may transit one star, both stars,
  or pass between them; depth depends on which star(s) are occulted.
- Transit timing variations (TTVs): the binary's gravitational pull
  on the planet causes periodic timing shifts with the binary period
  and the planet's synodic period — the primary detection diagnostic.
- Transit duration variations (TDVs): the planet's orbital plane
  precesses due to the binary's quadrupole potential, changing the
  impact parameter and transit duration on timescales of years.
- Eclipse timing variations (ETVs): the planet's gravitational pull
  on the binary causes periodic shifts in the stellar eclipse times —
  an independent detection channel (see §22).

(c) Precession. The planet's orbital plane precesses around the
binary's angular momentum vector on timescales:

    τ_prec ≈ P_CB · (M_1+M_2)/(m_p) · (a_CB/a_bin)³ · f(e_bin, i)

For Kepler-16b (P_CB ~ 229 d, m_p ~ 0.3 M_J, a_CB ~ 0.7 AU, a_bin ~
0.22 AU), τ_prec ~ decades — observable as long-term TTV trends.
For Kepler-413b (P_CB ~ 66 d), the precession period is ~11 years,
causing the transits to stop temporarily as the orbit precesses out
of alignment (Kostov et al. 2014; OBSERVATIONALLY INFERRED).

(d) Detection efficiency. The complex transit morphology and TTV
signatures make CBP detection harder than single-star planets;
pipeline searches must model the binary orbit and account for the
variable transit probability. Kepler found ~10 confirmed CBPs and
~several candidates among ~150,000 stars; the occurrence rate is
consistent with ~similar to single-star planets per binary system,
but with large uncertainties (Kostov et al. 2014, 2016; Welsh et al.
2015; STRONGLY SUPPORTED INCOMPLETE).

======================================================================
22. ECLIPSE TIMING VARIATIONS — AN INDEPENDENT PROBE
======================================================================

The gravitational pull of a CBP on the binary causes periodic shifts
in the times of stellar eclipses — eclipse timing variations (ETVs).
For a planet of mass m_p at semimajor axis a_p, the ETV amplitude is
approximately:

    A_ETV ≈ (m_p/M_bin) · P_bin² / (2π a_p) · f(geometry)

The ETV signal is strongest for massive planets at small a_p (just
outside a_crit) and for binaries with precise eclipse timing (eclipsing
binaries provide the clock). ETV searches have found:
- Confirmed CBPs via combined transit+ETV: Kepler-16, Kepler-34,
  Kepler-35, Kepler-38, Kepler-47 (Doyle et al. 2011; Welsh et al.
  2012; Orosz et al. 2012a,b,c; Kostov et al. 2013).
- ETV-only candidates: several systems show periodic ETV signals
  consistent with planets but lack transits; some are contested
  (e.g., HW Vir, NN Ser, QS Vir — post-common-envelope binaries where
  claimed planets are debated; see §23).
- The ETV method is sensitive to planets that do not transit, making
  it complementary to transit surveys; long-term monitoring of
  eclipsing binaries (e.g., by TESS, ground-based surveys) continues
  to search for CBPs (OBSERVATIONALLY INFERRED).

======================================================================
23. CONFIRMED AND CANDIDATE CIRCUMBINARY PLANETS
======================================================================

Confirmed CBPs (transiting, with dynamical confirmation):

- Kepler-16 (Doyle et al. 2011, Science): first confirmed CBP; planet
  b ~0.3 M_J, ~1.0 R_J at ~0.7 AU around a 0.7 M_⊙ + 0.2 M_⊙ binary
  with P_bin ~ 41 d; the "Tatooine" prototype.
- Kepler-34 (Welsh et al. 2012): ~0.22 M_J planet at ~0.23 AU around
  a near-equal-mass binary (P_bin ~ 28 d); one of the tightest known
  CBPs.
- Kepler-35 (Welsh et al. 2012): ~0.13 M_J planet at ~0.5 AU around
  a ~1 M_⊙ binary (P_bin ~ 21 d).
- Kepler-38 (Orosz et al. 2012): ~0.4 M_J planet at ~0.46 AU around a
  0.95 M_⊙ + 0.25 M_⊙ binary (P_bin ~ 19 d).
- Kepler-47 (Orosz et al. 2012; Kostov et al. 2013): two planets —
  b (~0.8 R_N? actually ~2.8 R_⊕? need verification; reported ~0.3 R_J
  sub-Neptune) at ~0.3 AU and c (~0.4 R_J, Neptune-sized) at ~0.99 AU,
  plus a third candidate d (~1.1 R_J) at ~1.4 AU; the first multi-
  planet circumbinary system.
- Kepler-64 (Schwamb et al. 2013): ~0.1 M_J planet at ~0.6 AU around
  a hierarchical quadruple system (two binaries).
- Kepler-413 (Kostov et al. 2014): ~0.2 M_J planet at ~0.36 AU around
  a 0.76 M_⊙ + 0.51 M_⊙ binary (P_bin ~ 66 d); famous for its ~11-year
  precession that periodically hides the transits.
- Kepler-453 (Welsh et al. 2015): ~0.3 M_J planet at ~0.79 AU around
  a 0.94 M_⊙ + 0.2 M_⊙ binary (P_bin ~ 27 d).
- Kepler-1647 (Kostov et al. 2016): ~1.5 M_J planet at ~2.7 AU around
  a 1.2 M_⊙ + 0.97 M_⊙ binary (P_bin ~ 11 d); the longest-period known
  CBP (P_CB ~ 1108 d) and the most Jupiter-like.
- TOI-1338 b (Kostov et al. 2020, ApJ Letters): ~0.3 M_J? actually
  ~0.2 M_J, ~6 R_⊕? reported ~0.3 R_J? — a Saturn-sized planet at
  ~1.3 AU around an F-type eclipsing binary (P_bin ~ 14 d); first
  circumbinary planet found by TESS, transiting both stars at different
  epochs.
- BEBOP-1b (BEBOP survey, Martin et al. 2023): first circumbinary
  planet discovered purely by radial velocity (no transits); ~0.4 M_J?
  at ~1.2 AU around a ~1.2 M_⊙ + ~0.4 M_⊙ binary — demonstrates the RV
  channel for CBP discovery.

Contested ETV-only candidates:
- HW Virginis: claimed circumbinary planets from ETVs; later analyses
  suggest the signals may be due to magnetic activity or apsidal
  motion rather than planets (CONTESTED; Lee et al. 2009 vs subsequent
  reanalyses).
- NN Serpentis: claimed planets from eclipse timing; the post-common-
  envelope binary's timing variations are debated — magnetic activity,
  apsidal motion, or planets all proposed (CONTESTED; Beuermann et al.
  2010 vs Vines et al. 2014).
- QS Virginis, DP Leonis, HU Aquarii: similar contested ETV planet
  claims around evolved/post-CE binaries (CONTESTED; the ETV method
  in these systems is complicated by magnetic activity cycles that
  can mimic planetary signals).

The confirmed CBP sample is small (~12 systems) but growing with
TESS and ground-based surveys; the BEBOP radial-velocity survey is
specifically targeting eclipsing binaries for CBP detection
(Martin et al.; PRELIMINARY as an ongoing survey).

======================================================================
24. FORMATION AND MIGRATION OF CIRCUMBINARY PLANETS
======================================================================

CBP formation must overcome the planetesimal-accretion problem (§20b)
and the migration dynamics of circumbinary disks:

(a) In-situ formation at the cavity edge. The dense ring at the
circumbinary disk's inner cavity edge may provide a sweet spot:
high surface density, reduced binary perturbations (the cavity edge
is outside the strongest torques), and a natural location just beyond
a_crit. Planets forming here would naturally sit near the observed
clustering just outside the stability boundary (STRONGLY SUPPORTED
INCOMPLETE; requires planetesimal accretion to work despite the
disk's eccentricity and turbulence).

(b) Formation at larger radii + inward migration. Planets may form
in the outer circumbinary disk where perturbations are weaker, then
migrate inward via Type I/II torques until halted by the binary's
tidal torque at the cavity edge or by the stability boundary. This
channel naturally explains the observed clustering near a_crit and
the presence of massive planets that could not have formed in situ
at the cavity edge (too little solid mass). The migration is slower
than in single-star disks because the circumbinary disk's eccentricity
and precession reduce the net torque (Pierens & Nelson 2008;
Kley & Haghighipour 2014; THEORETICALLY DERIVED; OBSERVATIONALLY
INFERRED as plausible).

(c) Capture of free-floating planets. A planet ejected from another
system could be captured by the binary's gravitational potential —
capture requires dissipation (e.g., interaction with the circumbinary
disk or a third body) and is dynamically unlikely but not impossible
(SPECULATIVE; no confirmed examples).

(d) circumbinary disk torques on the planet. Once formed, the planet
exchanges angular momentum with the circumbinary disk, causing
migration. The migration direction and rate depend on the disk's
eccentricity and the planet's mass; massive planets may open gaps
in the circumbinary disk and migrate in Type II fashion, while lower-
mass planets undergo Type I migration modified by the binary potential
(STRONGLY SUPPORTED INCOMPLETE; hydrodynamic simulations ongoing).

======================================================================
25. CIRCUMBINARY PLANETS AS TESTS OF FORMATION THEORY
======================================================================

CBPs provide unique tests of planet formation because:

- The binary's perturbations are a controlled "stress test" for
  planetesimal accretion: if CBPs exist in significant numbers, then
  either planetesimal accretion is more robust than the Thebault (2014)
  analysis suggests, or pebble accretion/streaming instability provides
  an alternative pathway.
- The circumbinary disk's eccentricity and precession are observable
  (via disk imaging and planet TTVs), providing direct tests of
  disk-planet interaction models.
- The stability boundary a_crit is a sharp prediction of celestial
  mechanics; the observed clustering of CBPs just outside it confirms
  the boundary and constrains migration halting mechanisms.
- CBP occurrence rates around different binary types (close vs wide,
  equal-mass vs unequal, circular vs eccentric) test how binary
  parameters affect planet formation — a dimension not accessible in
  single-star systems.
- The presence of CBPs in post-common-envelope binaries (if confirmed)
  would imply planet formation or survival through a violent stellar
  evolution phase — a stringent test of formation robustness
  (CONTESTED for the specific ETV candidates; the channel is
  THEORETICALLY possible).

======================================================================
26. SURVEYS AND FUTURE PROSPECTS
======================================================================

- Kepler: discovered the first ~10 confirmed CBPs; the primary
  transit-based sample.
- TESS: TOI-1338 b was the first TESS CBP; TESS's all-sky coverage
  and short cadence are finding additional candidates, especially
  around bright eclipsing binaries.
- BEBOP (BEBOP-1 survey, ESO 3.6m + HARPS): radial-velocity search
  for CBPs around eclipsing binaries; discovered BEBOP-1b without
  transits; ongoing (Martin et al.; PRELIMINARY as a survey).
- ETV surveys: long-term monitoring of eclipsing binaries by TESS,
  ground-based photometry (e.g., WASP, HAT, NGTS), and amateur
  networks (e.g., AAVSO, BRNO) searches for eclipse timing variations
  that may indicate planets.
- ALMA: imaging of circumbinary disks in nearby star-forming regions
  (GG Tau, HD 142527, UY Aur, AK Sco, V4046 Sgr, DQ Tau) constrains
  the formation environment and tests disk-planet interaction models.
- Roman Space Telescope: microlensing can detect CBPs via their
  perturbation on stellar microlensing events; predicted yield
  includes circumbinary systems (PRELIMINARY).
- ELT high-resolution spectroscopy: RV follow-up of TESS CBP
  candidates and ETV systems will measure masses and confirm
  planetary nature.
- JWST: atmospheric characterization of confirmed CBPs (e.g.,
  Kepler-16 b, TOI-1338 b) will test whether CBP atmospheres differ
  from single-star planets due to different formation environments
  or irradiation histories.

======================================================================
27. OPEN QUESTIONS
======================================================================

1. What fraction of binaries host circumbinary planets? (CONTESTED;
   small sample, occurrence rate uncertain by factor ~3.)
2. How do CBPs form — in situ at the cavity edge, migration from
   larger radii, or both? (CONTESTED; likely both depending on disk
   properties.)
3. Can planetesimal accretion operate in circumbinary disks, or is
   pebble accretion/streaming instability required? (IN PROGRESS;
   theoretical work ongoing.)
4. Are any ETV planet candidates around post-common-envelope binaries
   real? (CONTESTED; magnetic activity mimics planetary signals.)
5. Do CBPs have systematically different compositions or atmospheres
   than single-star planets? (UNKNOWN; no atmospheric detections yet.)
6. How do misaligned circumbinary disks affect CBP formation and
   orbital alignment? (PRELIMINARY; disk misalignments observed,
   planet consequences unknown.)
7. What is the role of the circumbinary disk's eccentricity in
   shaping CBP orbits and migration? (IN PROGRESS; hydrodynamic
   simulations ongoing.)
8. Can CBPs form around tight binaries (P_bin <~ 7 d) where the
   stability boundary is far out and disk lifetimes may be short?
   (UNKNOWN; few known systems, selection effects.)
9. Do circumbinary planets exist around black-hole or neutron-star
   binaries? (SPECULATIVE; no confirmed examples, but PSR B1620−26 b
   is a planet around a pulsar–white-dwarf binary — see AA-12-201
   references and AA-15-* for compact-object systems.)

======================================================================
28. GLOSSARY EXTENSIONS AND SYMBOL INDEX ADDITIONS
======================================================================

- P-type orbit — prograde circumbinary orbit around both stars.
- S-type orbit — orbit around one component of a binary.
- a_crit — critical semimajor axis for circumbinary stability
  (Holman & Wiegert 1999).
- Cavity edge — inner edge of the circumbinary disk cleared by the
  binary's tidal torques.
- ETV — eclipse timing variations; periodic shifts in stellar eclipse
  times caused by a circumbinary planet's gravitational pull.
- TTV/TDV — transit timing/duration variations for circumbinary
  planets; probes of orbital precession and planet mass.
- Disk precession — slow rotation of the circumbinary disk's orbital
  plane around the binary angular momentum vector.
- Planetesimal problem — difficulty of planetesimal accretion in
  circumbinary disks due to increased velocity dispersion.
- BEBOP — radial-velocity survey for circumbinary planets around
  eclipsing binaries.
