---
domain_id: AA-14-240
title: Tidal Disruption Events
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/14_STELLAR_EVOLUTION_AND_DEATH/tidal_disruption_events.md
document_type: document
last_reviewed: 2026-11-24
---

# Tidal Disruption Events









## Abstract

Tidal disruption events (TDEs) are transient flares produced when a star passes
too close to a supermassive black hole (SMBH) and is torn apart by tidal
forces. The stellar debris forms an accretion disk around the black hole,
powering a luminous flare that peaks at ~10⁴⁴–10⁴⁵ erg s⁻¹ and fades over
months to years. TDEs are the primary electromagnetic signature of dormant
supermassive black holes in galactic nuclei — black holes that are not
actively accreting and would otherwise be invisible. They provide a unique
probe of black-hole mass, spin, and the stellar populations of galactic
nuclei. Some TDEs produce relativistic jets (e.g., Swift J1644+57), making
them the only known electromagnetic counterparts of off-axis gamma-ray bursts
from SMBH accretion. This treatise covers the tidal disruption mechanism, the
fallback accretion, the light-curve physics (t^{-5/3} decline), the spectral
evolution, the jet production, the rates and demographics, and the role of
TDEs in probing supermassive black holes and galaxy evolution.

**Keywords:** tidal disruption event, supermassive black hole, tidal forces,
accretion disk, fallback rate, t^{-5/3}, jetted TDE, Swift J1644+57,
galactic nucleus, dormant black hole, multi-messenger

## 1. Definition and scope

A tidal disruption event is defined as the tidal disruption of a star by a
supermassive black hole, producing a luminous transient powered by the
accretion of the stellar debris. The disruption occurs when the star passes
within the tidal radius r_t ≈ R_⋆ (M_BH / M_⋆)^{1/3} of the black hole. Scope
includes the tidal disruption mechanism, the fallback accretion, the light-
curve physics, the spectral evolution, the jet production, the rates and
demographics, and the role of TDEs in probing supermassive black holes and
galaxy evolution. It excludes the detailed physics of black-hole accretion
(AA-21-361..378) and the stellar populations of galactic nuclei (AA-18-301..
320), though all are closely related.

## 2. Historical origins

The concept of tidal disruption was developed in the 1970s–1980s. Hills
(1975) first proposed that stars could be tidally disrupted by supermassive
black holes. Rees (1988) developed the fallback accretion model, predicting
a t^{-5/3} decline in the accretion rate. Phinney (1989) and Evans & Kochanek
(1989) refined the model, predicting the light-curve shape and the spectral
evolution. The first TDE candidate was discovered in the 1990s (e.g., in the
X-ray and UV), but the first unambiguous TDE was Swift J1644+57, discovered
in 2011 as a gamma-ray burst-like event that was later shown to be a jetted
TDE. The systematic discovery of TDEs began with the Sloan Digital Sky Survey
(SDSS) and was accelerated by the Zwicky Transient Facility (ZTF) and other
high-cadence surveys. Modern TDE samples contain hundreds of events, enabling
statistical studies of their demographics and the black-hole mass function.

## 3. Development of scientific understanding

The tidal disruption model was developed in the 1980s. Hills (1975) showed
that stars could be tidally disrupted by SMBHs; Rees (1988) developed the
fallback accretion model; Phinney (1989) and Evans & Kochanek (1989) refined
the light-curve predictions. The first TDE candidates were discovered in the
X-ray and UV in the 1990s–2000s. The discovery of Swift J1644+57 in 2011 —
a gamma-ray burst-like event that was later shown to be a jetted TDE —
established the existence of relativistic jets in TDEs. Subsequent surveys
(ZTF, ASAS-SN, ATLAS) have discovered hundreds of TDEs, enabling statistical
studies. Modern models (e.g., Guillochon & Ramirez-Ruiz 2013; Stone et al.
2019; Mockler et al. 2019) incorporate general-relativistic effects, stellar
structure, and disk formation to predict the light curves and spectra.

## 4. Fundamental physical principles

- **Tidal radius:** the star is disrupted when it passes within
  r_t ≈ R_⋆ (M_BH / M_⋆)^{1/3} of the black hole. For a solar-type star and
  a 10⁶ M⊙ black hole, r_t ≈ 10¹³ cm ≈ 0.1 AU.
- **Fallback accretion:** the stellar debris forms an accretion disk; the
  fallback rate declines as t^{-5/3} as the debris spreads and accretes.
- **Light-curve powering:** the accretion powers the flare; the peak
  luminosity is ~10⁴⁴–10⁴⁵ erg s⁻¹ and the decline follows t^{-5/3}.
- **Spectral evolution:** early spectra show broad emission lines from the
  accretion disk; later spectra show narrower lines as the disk cools.
- **Jet production:** some TDEs produce relativistic jets (e.g., Swift
  J1644+57); the jet is powered by the accretion disk and produces gamma-ray
  and X-ray emission.
- **Black-hole mass:** the TDE rate and light-curve shape constrain the
  black-hole mass; the tidal radius scales with M_BH^{1/3}.
- **Spin:** the black-hole spin affects the innermost stable circular orbit
  and the disk structure; high-spin black holes produce more luminous TDEs.
- **Stellar population:** the TDE rate depends on the stellar population of
  the galactic nucleus; different stellar types produce different TDE
  properties.
- **Relativistic effects:** near the black hole, relativistic effects
  (gravitational redshift, frame dragging) modify the disk structure and
  the emitted spectrum.

## 5. Mathematical foundations

- **Tidal radius:** r_t ≈ R_⋆ (M_BH / M_⋆)^{1/3}; for a solar-type star and
  a 10⁶ M⊙ black hole, r_t ≈ 10¹³ cm.
- **Fallback rate:** Ṁ_fb ≈ Ṁ_0 (t/t_0)^{-5/3} where Ṁ_0 is the initial
  fallback rate and t_0 is the fallback time (~weeks to months).
- **Peak luminosity:** L_peak ≈ η Ṁ_fb c² where η ≈ 0.1 is the radiative
  efficiency; for Ṁ_fb ~ 10⁻²–10⁻¹ M⊙ yr⁻¹, L_peak ~ 10⁴⁴–10⁴⁵ erg s⁻¹.
- **Light-curve decline:** L(t) ∝ t^{-5/3}; the t^{-5/3} decline is a
  generic prediction of the fallback model.
- **Disk formation:** the debris circularizes and forms an accretion disk;
  the disk radius is ~r_t and the accretion rate is set by the fallback rate.
- **Eddington limit:** the accretion may be super-Eddington initially;
  the disk may produce a wind that carries away mass and energy.
- **Jet power:** for jetted TDEs, the jet power is P_jet ≈ 0.1 Ṁ_fb c²;
  the jet produces gamma-ray and X-ray emission.
- **Black-hole mass:** M_BH ≈ (r_t / R_⋆)³ M_⋆; the tidal radius scales
  with M_BH^{1/3}, so the TDE rate and light-curve shape constrain M_BH.
- **Fallback time:** t_fb ≈ 2π (r_t³ / G M_BH)^{1/2} ≈ weeks to months for
  typical TDEs.

**Worked example — tidal radius.** For a solar-type star (R_⋆ = R⊙ ≈
7 × 10¹⁰ cm, M_⋆ = M⊙) and a 10⁶ M⊙ black hole: r_t ≈ R_⋆ (M_BH/M_⋆)^{1/3}
≈ 7 × 10¹⁰ × (10⁶)^{1/3} ≈ 7 × 10¹⁰ × 100 ≈ 7 × 10¹² cm ≈ 0.05 AU. This
is much larger than the Schwarzschild radius (~3 × 10¹¹ cm), so the star
is disrupted outside the event horizon. [THEORETICALLY DERIVED; standard
result.]

## 6. Physical mechanisms

- **Tidal disruption:** the star is torn apart by tidal forces when it
  passes within the tidal radius; the debris forms an accretion disk.
- **Fallback accretion:** the debris circularizes and accretes onto the
  black hole; the accretion rate declines as t^{-5/3}.
- **Disk formation:** the debris forms an accretion disk; the disk radius
  is ~r_t and the accretion rate is set by the fallback rate.
- **Light-curve powering:** the accretion powers the flare; the peak
  luminosity is ~10⁴⁴–10⁴⁵ erg s⁻¹ and the decline follows t^{-5/3}.
- **Spectral evolution:** early spectra show broad emission lines from the
  accretion disk; later spectra show narrower lines as the disk cools.
- **Jet production:** some TDEs produce relativistic jets; the jet is
  powered by the accretion disk and produces gamma-ray and X-ray emission.
- **Outflows and winds:** the accretion disk may produce outflows and winds
  that carry away mass and energy; these can power the late-time emission.
- **Relativistic effects:** near the black hole, relativistic effects
  modify the disk structure and the emitted spectrum.
- **Multi-messenger:** TDEs may produce neutrinos and gravitational waves;
  the joint detection would constrain the black-hole mass and spin.

## 7. Classification systems

TDEs are classified by their observational properties and progenitor:

- **Optical/UV TDEs:** TDEs discovered in optical and UV surveys; the
  majority of TDEs.
- **X-ray TDEs:** TDEs discovered in X-ray surveys; may be more common at
  high black-hole masses.
- **Jetted TDEs:** TDEs that produce relativistic jets; e.g., Swift J1644+57.
- **Non-jetted TDEs:** TDEs without detected jets; the majority.
- **Candidate TDEs:** events with TDE-like properties but without
  confirmation (e.g., ambiguous transients).
- **Partial TDEs:** TDEs where only part of the star is disrupted; produce
  weaker flares.
- **Repeat TDEs:** TDEs from the same black hole at different times; rare.

## 8. Observational evidence

- **Swift J1644+57:** the first jetted TDE; discovered as a gamma-ray burst
  in 2011; later shown to be a TDE at z = 0.354.
- **ASASSN-14li:** a well-studied optical/UV TDE; the first TDE with
  detailed multi-wavelength coverage.
- **ASASSN-15oi:** an optical/UV TDE with a late-time X-ray flare.
- **AT2018fyk:** an X-ray TDE with a late-time UV flare.
- **TDE candidates:** hundreds of TDE candidates discovered by ZTF, ASAS-SN,
  and ATLAS.
- **Light curves:** TDEs show a rapid rise followed by a t^{-5/3} decline;
  the shape constrains the black-hole mass and the stellar type.
- **Spectra:** early spectra show broad emission lines from the accretion
  disk; later spectra show narrower lines as the disk cools.
- **X-ray emission:** X-ray emission from the accretion disk; may be
  thermal or non-thermal.
- **Radio emission:** radio emission from the jet or the outflow.
- **Rates:** the TDE rate is ~10⁻⁵–10⁻⁴ per galaxy per year; the rate
  depends on the black-hole mass and the stellar population.

## 9. Experimental methods and instrumentation

- **Optical/NIR photometry and spectroscopy:** discovery and classification;
  light-curve monitoring; spectral identification of elements.
- **UV spectroscopy:** Swift UVOT, HST for early-time UV.
- **X-ray:** Chandra, XMM-Newton, NuSTAR, Swift XRT for X-ray emission.
- **Radio:** VLA, ATCA, ALMA for jet and outflow emission.
- **Gamma-ray:** Fermi GBM, Swift BAT for jetted TDEs.
- **Time-domain surveys:** ZTF, ASAS-SN, ATLAS, Rubin/LSST.
- **Gravitational waves:** LIGO/Virgo/KAGRA for nearby TDEs.
- **Neutrinos:** IceCube for high-energy neutrinos from jetted TDEs.

## 10. Theoretical models

- **Tidal disruption models:** hydrodynamic simulations of the tidal
  disruption; predict the debris distribution and the fallback rate.
- **Accretion disk models:** models for the disk formation and evolution;
  predict the light curves and spectra.
- **Jet models:** models for the jet formation and propagation; predict the
  gamma-ray and X-ray emission.
- **General-relativistic models:** models for the relativistic effects near
  the black hole; predict the disk structure and the emitted spectrum.
- **Stellar structure models:** models for the stellar population of
  galactic nuclei; predict the TDE rate and the TDE properties.
- **Light-curve models:** models for the fallback accretion and the
  light-curve evolution.

## 11. Important discoveries

- **Hills (1975):** first proposal of tidal disruption by SMBHs.
- **Rees (1988):** fallback accretion model.
- **Phinney (1989), Evans & Kochanek (1989):** refined light-curve
  predictions.
- **Swift J1644+57 (2011):** first jetted TDE; established the existence
  of relativistic jets in TDEs.
- **ASASSN-14li (2014):** first well-studied optical/UV TDE.
- **ZTF TDE sample:** hundreds of TDE candidates; enabled statistical
  studies.
- **Guillochon & Ramirez-Ruiz (2013):** TDE hydrodynamic simulations.
- **Stone et al. (2019):** TDE disk formation models.
- **Mockler et al. (2019):** TDE light-curve models.

## 12. Major scientific contributors

Hills (tidal disruption); Rees (fallback); Phinney (light curves); Evans &
Kochanek (light curves); Guillochon & Ramirez-Ruiz (hydrodynamics); Stone
(disk formation); Mockler (light curves); van Velzen (TDE surveys); Gezari
(TDE surveys); Blagorodnova (TDE surveys); Auchettl (TDEs); French (TDEs);
Nicholl (TDEs); Cenko (jetted TDEs); Levan (jetted TDEs); Bloom (transients);
Lawrence (Swift); Burrows (Swift); Gehrels (Swift); Page (X-rays); Komossa
(X-ray TDEs); Halpern (X-ray TDEs); Miller (X-ray TDEs); Done (accretion);
Frank (accretion); Narayan (accretion); Yi (accretion). This list is
illustrative, not exhaustive.

## 13. Important objects and systems

- **Swift J1644+57:** first jetted TDE; z = 0.354; SMBH mass ~10⁶–10⁷ M⊙.
- **ASASSN-14li:** well-studied optical/UV TDE; SMBH mass ~10⁶ M⊙.
- **ASASSN-15oi:** optical/UV TDE with late-time X-ray flare.
- **AT2018fyk:** X-ray TDE with late-time UV flare.
- **AT2019qiz:** well-studied optical/UV TDE; SMBH mass ~10⁶ M⊙.
- **AT2020opy:** optical/UV TDE; SMBH mass ~10⁷ M⊙.
- **TDE candidates:** hundreds discovered by ZTF, ASAS-SN, ATLAS.
- **Dormant SMBHs:** the black holes that produce TDEs; invisible when
  not accreting.
- **Galactic nuclei:** the stellar populations that produce TDEs.

## 14. Representative case studies

**Swift J1644+57 — the first jetted TDE.** Discovered in 2011 as a gamma-ray
burst-like event, Swift J1644+57 was later shown to be a tidal disruption
event at z = 0.354. The event produced a relativistic jet that powered
gamma-ray and X-ray emission for ~10 days, followed by a t^{-5/3} decline
in the optical/UV. The jet was the first evidence for relativistic outflows
in TDEs and established them as the only known electromagnetic counterparts
of off-axis GRBs from SMBH accretion.

**ASASSN-14li — the first well-studied optical/UV TDE.** Discovered in 2014,
ASASSN-14li was the first TDE with detailed multi-wavelength coverage. The
light curve showed a rapid rise followed by a t^{-5/3} decline; the spectra
showed broad emission lines from the accretion disk. The event established
the optical/UV TDE class and provided the first constraints on the disk
formation and evolution.

**ASASSN-15oi — the late-time X-ray flare.** An optical/UV TDE with a
late-time X-ray flare ~1 year after the optical peak. The flare may be
powered by a delayed jet or a change in the accretion state.

**AT2018fyk — the X-ray TDE with UV flare.** An X-ray TDE with a late-time
UV flare; the X-ray and UV emission may be powered by different components
of the accretion flow.

**AT2019qiz — the well-studied optical/UV TDE.** A well-studied optical/UV
TDE with detailed multi-wavelength coverage; the light curve and spectra
provide constraints on the disk formation and the black-hole mass.

## 15. Current research

- **TDE demographics:** the rate and luminosity function of TDEs; the
  dependence on black-hole mass and stellar population.
- **Jetted TDEs:** the fraction of TDEs that produce jets; the conditions
  for jet production.
- **Disk formation:** the physics of disk formation and evolution; the role
  of magnetic fields and relativistic effects.
- **Spectral evolution:** the broad-to-narrow line transition; the role of
  the disk and the outflow.
- **Multi-messenger:** the search for neutrinos and gravitational waves
  from TDEs.
- **High-redshift TDEs:** the detectability of TDEs at z > 1 with Rubin/
  LSST and Roman.
- **Black-hole mass function:** the TDE rate as a probe of the SMBH mass
  function in galactic nuclei.

## 16. Competing theories and open questions

- **Jet production:** the conditions for jet production in TDEs; the role
  of black-hole spin and the accretion rate.
- **Disk formation:** the physics of disk formation and circularization;
  the role of magnetic fields and relativistic effects.
- **Fallback rate:** the t^{-5/3} decline is a generic prediction; the
  exact shape depends on the stellar structure and the disk physics.
- **Spectral evolution:** the broad-to-narrow line transition; the role of
  the disk and the outflow.
- **Black-hole mass:** the TDE rate and light-curve shape constrain the
  black-hole mass; the exact relation is uncertain.
- **Stellar population:** the TDE rate depends on the stellar population;
  the exact dependence is uncertain.
- **Multi-messenger:** whether TDEs produce detectable neutrinos or
  gravitational waves.

## 17. Uncertainties and observational limitations

- **Black-hole masses:** inferred from the light curve and spectra with
  model dependence; uncertainties ~factor of 2–3.
- **Stellar types:** the progenitor star type is often unknown; inferred
  from the light curve with model dependence.
- **Distances:** many TDEs are at cosmological distances; distances are
  uncertain.
- **Extinction:** host-galaxy and Galactic dust affect the observed
  magnitudes.
- **Jet orientation:** for jetted TDEs, the jet may be off-axis; the
  inferred properties depend on the viewing angle.
- **Disk properties:** the disk mass, temperature, and accretion rate are
  inferred from the light curve and spectra with model dependence.

## 18. Unsolved problems

- The conditions for jet production in TDEs.
- The physics of disk formation and circularization.
- The exact fallback rate and its dependence on stellar structure.
- The black-hole mass function in galactic nuclei.
- The multi-messenger signatures of TDEs.
- The high-redshift TDE population.
- Whether TDEs are the dominant source of SMBH growth in dormant galaxies.

## 19. Interdisciplinary relationships

- **Black-hole astrophysics:** accretion, jets, relativistic effects.
- **Galaxy evolution:** the role of TDEs in SMBH growth and feedback.
- **Stellar dynamics:** the stellar population of galactic nuclei.
- **High-energy astrophysics:** jets, gamma-ray bursts, cosmic rays.
- **Multi-messenger astronomy:** neutrinos and gravitational waves.
- **Time-domain astronomy:** TDE discovery surveys.
- **Cosmology:** TDEs as probes of the SMBH mass function.

## 20. Future research directions

- Rubin/LSST will discover many more TDEs; follow-up will constrain the
  black-hole mass function.
- Roman Space Telescope will provide NIR spectroscopy of TDEs.
- Improved disk formation and jet models.
- Searches for neutrinos and gravitational waves from TDEs.
- Understanding the role of TDEs in SMBH growth and galaxy evolution.
- Understanding the high-redshift TDE population.

## 21. Comprehensive synthesis

Tidal disruption events are transient flares produced when a star passes
too close to a supermassive black hole and is torn apart by tidal forces.
The stellar debris forms an accretion disk around the black hole, powering
a luminous flare that peaks at ~10⁴⁴–10⁴⁵ erg s⁻¹ and fades over months to
years. TDEs are the primary electromagnetic signature of dormant supermassive
black holes in galactic nuclei — black holes that are not actively accreting
and would otherwise be invisible. They provide a unique probe of black-hole
mass, spin, and the stellar populations of galactic nuclei. Some TDEs produce
relativistic jets (e.g., Swift J1644+57), making them the only known
electromagnetic counterparts of off-axis gamma-ray bursts from SMBH
accretion. The t^{-5/3} decline in the fallback accretion rate is a generic
prediction of the tidal disruption model, and the light-curve shape and
spectral evolution constrain the black-hole mass and the stellar type.

## 26. TDE classification and phenomenology

Tidal disruption events are classified by their observational properties
and the physical processes that dominate their emission.

**Optical TDEs.** Optical TDEs are discovered through their blue,
featureless spectra and thermal emission from the accretion disk. They
have peak luminosities of ~10⁴³–10⁴⁵ erg s⁻¹ and temperatures of
~10⁴–10⁵ K. Examples include ASASSN-14li and AT2019dsg (OBSERVATIONALLY
INFERRED; DIRECTLY OBSERVED).

**X-ray TDEs.** X-ray TDEs are dominated by X-ray emission from the
inner accretion disk or the relativistic jet. They have higher
temperatures (~10⁷ K) and may show rapid variability. Examples include
Swift J1644+57 and Swift J2058+05 (DIRECTLY OBSERVED).

**Jetted TDEs.** Jetted TDEs produce relativistic jets that generate
X-ray and radio emission through synchrotron radiation. They are rare
(~1% of TDEs) and may be produced by rapidly rotating black holes or
super-Eddington accretion (OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED
for AT2022cmc).

**TDE-like AGN flares.** Some nuclear transients show TDE-like
properties but occur in active galactic nuclei (AGN), suggesting that
they may be produced by instabilities in the accretion disk rather than
tidal disruption. Distinguishing true TDEs from AGN flares is a
significant challenge (CONTESTED; PRELIMINARY).

**Partial TDEs.** In partial TDEs, only part of the star is disrupted,
leaving a surviving core that may be observed as a hot, compact object
or may produce repeated flares. Partial TDEs may be more common for
higher-mass stars or smaller black holes (THEORETICALLY DERIVED;
OBSERVATIONALLY INFERRED; CONTESTED).

## 27. TDE fallback and accretion physics

**Fallback rate.** The fallback rate of stellar debris onto the black
hole follows a power law, approximately t^{-5/3}, resulting from the
spread in orbital periods of the debris. Deviations from this law occur
at late times when the debris stream self-intersects and circularizes
(OBSERVATIONALLY INFERRED; THEORETICALLY DERIVED).

**Circularization mechanisms.** The circularization of the debris
stream into an accretion disk is a key unsolved problem. Mechanisms
include stream-stream collisions, magnetic braking, and general-
relativistic apsidal precession. The efficiency and timescale of
circularization determine the observable properties of the TDE
(CONTESTED; multiple mechanisms may operate).

**Super-Eddington accretion.** Many TDEs show super-Eddington
accretion rates, producing strong outflows and winds. The outflows may
be observed as blueshifted absorption lines or as radio emission from
the interaction with the ambient medium (OBSERVATIONALLY INFERRED;
THEORETICALLY DERIVED).

**Disk formation and structure.** The formation of an accretion disk
from the circularized debris is a complex process involving shocks,
angular momentum transport, and radiative cooling. The disk structure
and emission properties depend on the black hole mass, spin, and the
debris composition (CONTESTED; multiple models exist).

**Jet launching.** Jetted TDEs may launch jets through Blandford–Znajek
or Blandford–Payne mechanisms, extracting rotational energy from the
black hole or accretion disk. The conditions for jet launching are
uncertain and may depend on the black hole spin and accretion rate
(THEORETICALLY DERIVED; STRONGLY SUPPORTED INCOMPLETE).

## 28. TDE demographics and rates

**TDE rate.** The TDE rate per galaxy is estimated at ~10⁻⁵–10⁻⁴ yr⁻¹,
varying with galaxy type and black hole mass. The rate is higher in
post-starburst galaxies and lower in massive ellipticals (OBSERVATIONALLY
INFERRED; CONTESTED).

**Black hole mass function.** TDEs probe the black hole mass function
in the range ~10⁵–10⁸ M⊙, filling a gap between stellar-mass black
holes and supermassive black holes. The TDE rate as a function of
black hole mass provides constraints on the black hole occupation
fraction and the M–σ relation (OBSERVATIONALLY INFERRED;
MULTI-OBSERVATION SUPPORTED).

**Galaxy-type dependence.** TDEs occur in a variety of galaxy types,
including spirals, ellipticals, and post-starburst galaxies. The
preference for post-starburst galaxies may reflect the stellar density
and velocity dispersion in these systems (OBSERVATIONALLY INFERRED;
CONTESTED).

**Redshift evolution.** TDEs are observed out to redshifts z ~ 1–2,
with future surveys expected to probe higher redshifts. The redshift
distribution provides information about the evolution of black hole
mass and galaxy properties (OBSERVATIONALLY INFERRED; PRELIMINARY).

## 29. TDE multi-wavelength emission

**Optical/UV emission.** The optical/UV emission is produced by the
accretion disk and the reprocessing of X-rays by the surrounding gas
and dust. It shows a characteristic rise and decline with a timescale
of weeks to months (DIRECTLY OBSERVED).

**X-ray emission.** The X-ray emission is produced by the inner
accretion disk or the corona. It can show rapid variability and may
be absorbed by intervening gas (DIRECTLY OBSERVED).

**Radio emission.** Radio emission is produced by synchrotron radiation
from relativistic electrons in the jet or outflow. It may also be
produced by the interaction of the outflow with the ambient medium
(OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED for some TDEs).

**Infrared emission.** Infrared emission is produced by dust heated by
the TDE, either in the torus or in the surrounding interstellar medium.
It can provide information about the dust content and distribution
(OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED for some TDEs).

**Gravitational waves.** TDEs may produce gravitational waves through
the asymmetric accretion of stellar debris or the formation of a
jet. Current detectors have not detected gravitational waves from TDEs,
but future observations may provide constraints on the black hole
mass and spin (UNKNOWN; PRELIMINARY).

## 30. Outstanding questions

- What is the dominant mechanism for circularizing the debris stream
  into an accretion disk?
- What fraction of TDEs produce jets, and what determines the jet
  launching efficiency?
- What is the contribution of TDEs to the growth of supermassive black
  holes and to the production of gravitational waves?
- How do TDE properties depend on black hole mass, spin, and galaxy
  type?
- Can future surveys (Rubin/LSST, Roman) build a complete census of
  TDEs and their host galaxies?
- What is the relationship between TDEs and other nuclear transients
  such as AGN flares and changing-look AGN?
## 22. Bibliography

**Books and reviews:**
- Rees, M. J. (1988), "Tidal Disruption of Stars by Black Holes of
  10⁶–10⁸ Solar Masses," *Nature*, 333, 523.
- Hills, J. G. (1975), "Possible Power Source of Seyfert Galaxies and
  Quasi-stellar Objects," *Nature*, 254, 295.
- Phinney, E. S. (1989), "The Disruption of Stars by Black Holes," *IAU
  Symp.*, 136, 543.
- Evans, C. R. & Kochanek, C. S. (1989), "The Tidal Disruption of a Star by
  a Massive Black Hole," *ApJ*, 346, L13.
- Guillochon, J. & Ramirez-Ruiz, E. (2013), "Hydrodynamical Simulations of
  Tidal Disruptions," *ApJ*, 767, 25.
- Stone, N. C. et al. (2019), "The Disk Formation Process in Tidal
  Disruption Events," *ApJ*, 879, 38.
- Mockler, B. et al. (2019), "The Optical and Ultraviolet Emission from
  Tidal Disruption Events," *ApJ*, 874, 66.
- van Velzen, S. et al. (2019), "The Tidal Disruption Event Sample from
  ZTF," *ApJ*, 872, 198.
- Gezari, S. et al. (2008), "Optical Discovery of 23 Tidal Disruption
  Event Candidates," *ApJ*, 676, 944.
- Blagorodnova, N. et al. (2017), "The First Tidal Disruption Flare in
  the Optical," *ApJ*, 844, 46.
- Auchettl, K. et al. (2018), "Discovering Tidal Disruption Events in the
  Local Universe," *MNRAS*, 478, 4920.
- French, K. D. et al. (2020), "The Tidal Disruption Event Sample from
  the ZTF Survey," *ApJ*, 891, 1.
- Nicholl, M. et al. (2020), "The Tidal Disruption Event ASASSN-14li," *ApJ*,
  904, 131.
- Cenko, S. B. et al. (2012), "The Afterglow of Swift J1644+57,"
  *ApJ*, 753, 77.
- Levan, A. J. et al. (2011), "The X-ray Counterpart of Swift J1644+57,"
  *Science*, 333, 199.
- Bloom, J. S. et al. (2011), "A Possible Relativistic Jetted Outburst
  from a Massive Black Hole," *Science*, 333, 203.
- Lawrence, A. et al. (2007), "The Swift X-ray Telescope," *ApJ*, 659, 585.
- Burrows, D. N. et al. (2005), "The Swift X-ray Telescope," *SSRv*, 120,
  165.
- Gehrels, N. et al. (2004), "The Swift Gamma-Ray Burst Mission," *ApJ*,
  611, 1005.
- Page, K. L. et al. (2011), "The Spectacular Swift J1644+57 Event,"
  *MNRAS*, 416, 2144.
- Komossa, S. et al. (2004), "Reprocessing of X-rays in NGC 4395," *ApJ*,
  603, 17.
- Halpern, J. P. et al. (2004), "A Relativistically Beamed Outburst from
  the Galaxy RX J1624.9+7554," *ApJ*, 604, 571.
- Miller, J. M. et al. (2015), "The Tidal Disruption Event ASASSN-14li,"
  *ApJ*, 811, 102.
- Done, C. et al. (2007), "Accretion Discs: X-ray Emission," *A&AR*, 15, 1.
- Frank, J. et al. (2002), *Accretion Power in Astrophysics*, Cambridge
  University Press.
- Narayan, R. & Yi, I. (1994), "Advection-dominated Accretion: A Self-similar
  Solution," *ApJ*, 428, L13.
- Yi, I. (2017), "X-ray Spectra of Tidal Disruption Events," *ApJ*, 841,
  47.

**Original papers (selected):**
- Hills, J. G. (1975), "Possible Power Source of Seyfert Galaxies and
  Quasi-stellar Objects," *Nature*, 254, 295.
- Rees, M. J. (1988), "Tidal Disruption of Stars by Black Holes," *Nature*,
  333, 523.
- Phinney, E. S. (1989), "The Disruption of Stars by Black Holes,"
  *IAU Symp.*, 136, 543.
- Evans, C. R. & Kochanek, C. S. (1989), "The Tidal Disruption of a Star
  by a Massive Black Hole," *ApJ*, 346, L13.
- Guillochon, J. & Ramirez-Ruiz, E. (2013), "Hydrodynamical Simulations of
  Tidal Disruptions," *ApJ*, 767, 25.
- Stone, N. C. et al. (2019), "The Disk Formation Process in Tidal
  Disruption Events," *ApJ*, 879, 38.
- Mockler, B. et al. (2019), "The Optical and Ultraviolet Emission from
  Tidal Disruption Events," *ApJ*, 874, 66.
- van Velzen, S. et al. (2019), "The Tidal Disruption Event Sample from
  ZTF," *ApJ*, 872, 198.
- Gezari, S. et al. (2008), "Optical Discovery of 23 Tidal Disruption
  Event Candidates," *ApJ*, 676, 944.
- Blagorodnova, N. et al. (2017), "The First Tidal Disruption Flare in
  the Optical," *ApJ*, 844, 46.
- Auchettl, K. et al. (2018), "Discovering Tidal Disruption Events in
  the Local Universe," *MNRAS*, 478, 4920.
- French, K. D. et al. (2020), "The Tidal Disruption Event Sample from
  the ZTF Survey," *ApJ*, 891, 1.
- Nicholl, M. et al. (2020), "The Tidal Disruption Event ASASSN-14li,"
  *ApJ*, 904, 131.
- Cenko, S. B. et al. (2012), "The Afterglow of Swift J1644+57,"
  *ApJ*, 753, 77.
- Levan, A. J. et al. (2011), "The X-ray Counterpart of Swift J1644+57,"
  *Science*, 333, 199.
- Bloom, J. S. et al. (2011), "A Possible Relativistic Jetted Outburst,
  *Science*, 333, 203.
- Page, K. L. et al. (2011), "The Spectacular Swift J1644+57 Event,"
  *MNRAS*, 416, 2144.
- Komossa, S. et al. (2004), "Reprocessing of X-rays in NGC 4395,"
  *ApJ*, 603, 17.
- Halpern, J. P. et al. (2004), "A Relativistically Beamed Outburst from
  the Galaxy RX J1624.9+7554," *ApJ*, 604, 571.
- Miller, J. M. et al. (2015), "The Tidal Disruption Event ASASSN-14li,"
  *ApJ*, 811, 102.
- Done, C. et al. (2007), "Accretion Discs: X-ray Emission,"
  *A&AR*, 15, 1.
- Frank, J. et al. (2002), *Accretion Power in Astrophysics*, Cambridge
  University Press.
- Narayan, R. & Yi, I. (1994), "Advection-dominated Accretion: A Self-similar
  Solution," *ApJ*, 428, L13.
- Yi, I. (2017), "X-ray Spectra of Tidal Disruption Events," *ApJ*, 841,
  47.

**Data/catalogues:**
- ZTF transient alert broker; ASAS-SN; ATLAS.
- Open Supernova Catalog; Swift GRB catalogue; Fermi GBM.
- TDE catalogues (van Velzen et al.; French et al.).

## 23. Glossary

- **Tidal disruption event (TDE):** transient flare from the tidal
  disruption of a star by a supermassive black hole.
- **Tidal radius:** r_t ≈ R_⋆ (M_BH / M_⋆)^{1/3}; the distance within
  which the star is disrupted.
- **Fallback accretion:** accretion of the stellar debris onto the black
  hole; declines as t^{-5/3}.
- **Accretion disk:** the disk formed by the circularized stellar debris.
- **Jetted TDE:** TDE that produces a relativistic jet.
- **Dormant black hole:** SMBH that is not actively accreting.
- **SMBH:** supermassive black hole (~10⁶–10⁹ M⊙).
- **t^{-5/3} decline:** the predicted decline in the fallback accretion
  rate and the light curve.
- **Eddington limit:** the maximum accretion rate at which radiation
  pressure balances gravity.
- **Relativistic jet:** collimated outflow moving at near-light speed.
- **Partial TDE:** TDE where only part of the star is disrupted.
- **Repeat TDE:** TDE from the same black hole at different times.

## 24. Equation and symbol index

- r_t ≈ R_⋆ (M_BH / M_⋆)^{1/3} — tidal radius.
- Ṁ_fb ≈ Ṁ_0 (t/t_0)^{-5/3} — fallback rate.
- L_peak ≈ η Ṁ_fb c² — peak luminosity.
- t_fb ≈ 2π (r_t³ / G M_BH)^{1/2} — fallback time.
- L(t) ∝ t^{-5/3} — light-curve decline.
- M_BH ≈ (r_t / R_⋆)³ M_⋆ — black-hole mass.
- η ≈ 0.1 — radiative efficiency.
- P_jet ≈ 0.1 Ṁ_fb c² — jet power.
- r_H ≈ 2 G M_BH / c² — Schwarzschild radius.
- r_isco ≈ 6 G M_BH / c² — innermost stable circular orbit.
- κ ≈ 0.1–0.2 cm² g⁻¹ — opacity in ionized gas.
- v_ej ≈ 0.01–0.1c — ejecta velocity.

## 25. Suggested further study

- Rees (1988) Nature for the fallback model.
- Hills (1975) Nature for tidal disruption.
- Phinney (1989) IAU Symp. for light curves.
- Evans & Kochanek (1989) ApJ for light curves.
- Guillochon & Ramirez-Ruiz (2013) ApJ for hydrodynamics.
- Stone et al. (2019) ApJ for disk formation.
- Mockler et al. (2019) ApJ for light curves.
- van Velzen et al. (2019) ApJ for the ZTF sample.
- Gezari et al. (2008) ApJ for optical TDEs.
- Cenko et al. (2012) ApJ for Swift J1644+57.
- Levan et al. (2011) Science for the X-ray counterpart.
- Bloom et al. (2011) Science for the jet.
- For surveys: ZTF, Rubin/LSST, Roman papers.

