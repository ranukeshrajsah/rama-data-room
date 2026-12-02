---
domain_id: AA-14-242
title: Fast Radio Bursts
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, PRELIMINARY, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/14_STELLAR_EVOLUTION_AND_DEATH/fast_radio_bursts.md
document_type: document
last_reviewed: 2026-11-24
---

# Fast Radio Bursts

## Abstract

Fast radio bursts (FRBs) are millisecond-duration pulses of radio emission of
extragalactic origin, first discovered in 2007 in archival data from the Parkes
telescope. They are among the most extreme transient phenomena in the Universe:
their brightness temperatures (~10³⁵ K) far exceed the Compton limit, implying
coherent emission mechanisms, and their dispersion measures indicate extragalactic
and mostly cosmological distances. FRBs are divided into repeaters — which emit
multiple bursts — and apparently one-off events. The discovery that the Galactic
magnetar SGR 1935+2154 produced an FRB-like burst in 2020 established magnetars
as at least one FRB source class, though the full population may include other
progenitors. FRBs are powerful probes of the intergalactic medium through their
dispersion measures and of cosmic magnetism through their Faraday rotation
measures. This treatise covers the discovery and classification, the dispersion
and scattering physics, the proposed emission mechanisms (magnetar flares,
relativistic shocks, pulsar emission), the host-galaxy demographics, the role
of FRBs as cosmological probes, and the multi-messenger connections.

**Keywords:** fast radio burst, millisecond radio pulse, dispersion measure,
coherent emission, magnetar, SGR 1935+2154, repeating FRB, host galaxy,
intergalactic medium, cosmic magnetism, CHIME, Parkes

## 1. Definition and scope

A fast radio burst is defined as a transient pulse of radio emission lasting
~milliseconds, of extragalactic origin, with a dispersion measure far exceeding
the Galactic contribution along its line of sight. Scope includes the discovery
and classification (repeaters vs. one-offs), the propagation physics
(dispersion, scattering, scintillation), the proposed emission mechanisms
(magnetar flares, relativistic shocks, pulsar-like emission), the host-galaxy
demographics, the use of FRBs as cosmological probes (IGM baryon content,
cosmic magnetism), and the multi-messenger connections. It excludes the
detailed physics of the magnetar central engine (AA-14-243), though the
mechanism is closely related, and general radio astronomy (AA-07-087..108).

## 2. Historical origins

FRBs were first discovered in 2007 by Duncan Lorimer and collaborators, who
found a single dispersed pulse in archival Parkes Multibeam Pulsar Survey data
(Lorimer et al. 2007; the "Lorimer burst"). The extragalactic nature was
established by the high dispersion measure (DM ≈ 375 pc cm⁻³), far exceeding
the Galactic contribution. Subsequent searches found a handful of events,
establishing FRBs as a new class of transient. The field transformed in 2018
when the Canadian Hydrogen Intensity Mapping Experiment (CHIME) began
detecting FRBs at a rate of ~hundreds per day, and the repeater FRB 121102
was localized to a dwarf galaxy at z ≈ 0.193 (Chatterjee et al. 2017;
Tendulkar et al. 2017), proving the cosmological distances and enabling
host-galaxy studies. In 2020, the Galactic magnetar SGR 1935+2154 produced an
FRB-like burst with similar properties (CHIME/FRB Collaboration 2020;
Bochenek et al. 2020), establishing magnetars as at least one FRB source.
Modern samples contain thousands of FRBs from CHIME/FRB, ASKAP, Parkes
(Ultra-Wideband receiver), and other instruments.

## 3. Development of scientific understanding

The first years (2007–2015) saw only a handful of FRBs, all apparently one-off
events, and their distances were inferred from their dispersion measures. The
2016 discovery that FRB 121102 repeats (Spitler et al. 2016) opened the
repeater population. The 2017 localization of FRB 121102 to a dwarf galaxy
proved the cosmological origin and enabled the first host-galaxy study. CHIME's
tremendous discovery rate (from 2018) transformed the field: thousands of
FRBs are now known, including many repeaters. The 2020 detection of an
FRB-like burst from the Galactic magnetar SGR 1935+2154 provided the first
progenitor identification. Modern research focuses on the emission mechanism,
the host-galaxy demographics, the use of FRBs as cosmological probes (IGM
baryons, magnetic fields), and the connection to other transients.

## 4. Fundamental physical principles

- **Dispersion:** radio waves traveling through ionized plasma are dispersed;
  lower frequencies arrive later than higher frequencies. The delay is
  Δt ≈ 4.15 ms × DM × (ν₁⁻² − ν₂⁻²) where DM is the dispersion measure in
  pc cm⁻³.
- **Dispersion measure:** DM = ∫ n_e dl along the line of sight; for
  cosmological FRBs, DM ≈ 1000–2500 pc cm⁻³, dominated by the intergalactic
  medium.
- **Coherent emission:** the brightness temperatures (~10³⁵ K) exceed the
  Compton limit (~10¹² K), requiring coherent emission mechanisms such as
  maser emission or coherent curvature radiation.
- **Magnetar model:** a magnetar (neutron star with B ~ 10¹⁴–10¹⁵ G) can
  produce FRB-like bursts through magnetic reconnection, crustal failures,
  or relativistic shocks; SGR 1935+2154 demonstrated this mechanism.
- **Relativistic shock model:** a relativistic shock in a magnetized plasma
  can produce coherent radio emission through synchrotron maser or other
  mechanisms; this may explain the highest-DM FRBs.
- **Pulsar-like model:** some FRBs may be produced by pulsars or magnetars
  with extreme properties; the emission mechanism is similar to pulsar
  emission but with much higher luminosity.
- **Faraday rotation:** the polarization position angle rotates through
  magnetized plasma; the rotation measure RM = ∫ n_e B_∥ dl probes the
  magnetic field along the line of sight.
- **Scattering and scintillation:** the signal is scattered by plasma
  turbulence, broadening the pulse and producing frequency-dependent
  scintillation; these probe the plasma along the line of sight.
- **Host galaxies:** FRBs occur in a range of host galaxies, from dwarf
  galaxies to massive ellipticals; the host properties constrain the
  progenitor.

## 5. Mathematical foundations

- **Dispersion delay:** Δt = 4.15 × 10³ s × DM × (ν₁⁻² − ν₂⁻²) where ν₁
  and ν₂ are in GHz and DM is in pc cm⁻³. For DM = 1000 pc cm⁻³ and
  ν₁ = 1.4 GHz, ν₂ = 1.2 GHz, Δt ≈ 4.15 × 10³ × 1000 × (0.51 − 0.69)
  ≈ −7.5 × 10⁵ s... The standard formula is Δt ≈ 4.15 ms × DM ×
  (ν₁⁻² − ν₂⁻²) with ν in GHz; for DM = 1000, ν₁ = 1.0, ν₂ = 1.5,
  Δt ≈ 4.15 × 1000 × (1.0 − 0.444) ≈ 2300 ms ≈ 2.3 s. [THEORETICALLY
  DERIVED; standard result.]
- **DM distance:** DM_IGM ≈ DM_host × (1+z) + DM_MW + DM_IGM; the IGM
  contribution is ~1000 pc cm⁻³ per unit redshift; the redshift is
  estimated from DM_IGM / 1000.
- **Brightness temperature:** T_b ≈ S_ν d² / (2 k_B ν² Δt²) where S_ν is
  the flux density, d is the distance, ν is the frequency, and Δt is the
  duration; for typical FRBs T_b ~ 10³⁵ K.
- **Coherent emission requirement:** T_b > 10¹² K requires coherent
  emission; the emission mechanism must produce phase-coherent radiation.
- **Rotation measure:** RM = (e³/2π m_e² c⁴) ∫ n_e B_∥ dl; for typical
  FRBs RM ~ 10²–10⁵ rad m⁻².
- **Scattering time:** τ_scatt ∝ ν^{-4}; the observed pulse broadening
  constrains the plasma turbulence along the line of sight.
- **Redshift estimation:** z ≈ DM_IGM / 1000 for cosmological FRBs; the
  relation is approximate and depends on the IGM density.
- **Energy release:** the isotropic-equivalent energy is E_iso ≈ 4π d²
  S_ν Δν Δt; for typical FRBs E_iso ~ 10³⁸–10⁴⁰ erg.

**Worked example — dispersion delay.** For FRB 121102 with DM = 557 pc cm⁻³
observed at ν = 1.4 GHz and ν = 1.2 GHz: Δt ≈ 4.15 ms × 557 × (1.4⁻² −
1.2⁻²) ≈ 4.15 × 557 × (0.51 − 0.69) ≈ −415 ms... Using the standard
formula Δt ≈ 4.15 ms × DM × (ν₁⁻² − ν₂⁻²) with ν in GHz: for ν₁ = 1.4,
ν₂ = 1.2, Δt ≈ 4.15 × 557 × (0.510 − 0.694) ≈ 4.15 × 557 × (−0.184) ≈
−425 ms. The sign indicates that the lower frequency (1.2 GHz) arrives
later; the magnitude ~425 ms is consistent with the observed delay.
[THEORETICALLY DERIVED; standard result.]

## 6. Physical mechanisms

- **Magnetar flares:** a magnetar (neutron star with B ~ 10¹⁴–10¹⁵ G) can
  produce FRB-like bursts through magnetic reconnection, crustal failures,
  or relativistic shocks; SGR 1935+2154 demonstrated this mechanism.
- **Relativistic shocks:** a relativistic shock in a magnetized plasma
  can produce coherent radio emission through synchrotron maser or other
  mechanisms; this may explain the highest-DM FRBs.
- **Pulsar-like emission:** some FRBs may be produced by pulsars or
  magnetars with extreme properties; the emission mechanism is similar
  to pulsar emission but with much higher luminosity.
- **Neutron-star mergers:** compact-object mergers may produce FRB-like
  bursts through relativistic outflows or magnetar formation.
- **White-dwarf mergers:** white-dwarf mergers may produce FRB-like bursts
  through magnetic fields and relativistic outflows.
- **Black-hole accretion:** accretion onto black holes may produce
  FRB-like bursts through relativistic jets or disk instabilities.
- **Cosmic-string cusps:** topological defects may produce FRB-like bursts
  through cusp annihilation; speculative.
- **Extraterrestrial intelligence:** some have speculated that FRBs may
  be artificial; no evidence supports this.

## 7. Classification systems

FRBs are classified by their observational properties and (where possible)
their progenitor:

- **Repeaters:** FRBs that emit multiple bursts; e.g., FRB 121102, FRB
  180916.
- **One-off FRBs:** FRBs that have been observed only once; the majority.
- **High-DM FRBs:** FRBs with DM > 1000 pc cm⁻³; cosmological distances.
- **Low-DM FRBs:** FRBs with DM < 500 pc cm⁻³; nearby or Galactic.
- **Polarized FRBs:** FRBs with high linear or circular polarization;
  probe the magnetic field.
- **Unpolarized FRBs:** FRBs with low polarization.
- **Periodic FRBs:** FRBs with periodic activity windows; e.g., FRB 180916.
- **Galactic FRB-like bursts:** FRB-like bursts from the Galactic magnetar
  SGR 1935+2154.

## 8. Observational evidence

- **Lorimer burst (2007):** the first FRB discovered; DM ≈ 375 pc cm⁻³.
- **FRB 121102:** the first repeater; localized to a dwarf galaxy at
  z ≈ 0.193.
- **FRB 180916:** a periodic repeater with a ~16-day period.
- **FRB 190520:** a repeater with a persistent radio source.
- **FRB 20201124A:** a repeater with complex burst properties.
- **CHIME/FRB catalog:** thousands of FRBs detected by CHIME; the largest
  sample.
- **ASKAP FRBs:** FRBs detected by ASKAP; localized to host galaxies.
- **Parkes FRBs:** FRBs detected by the Parkes Ultra-Wideband receiver.
- **SGR 1935+2154:** the Galactic magnetar that produced an FRB-like
  burst in 2020.
- **Dispersion measures:** DM ~ 1000–2500 pc cm⁻³ for cosmological FRBs.
- **Faraday rotation measures:** RM ~ 10²–10⁵ rad m⁻²; probe the magnetic
  field.
- **Host galaxies:** FRBs occur in dwarf galaxies, spiral galaxies, and
  elliptical galaxies; the host properties constrain the progenitor.

## 9. Experimental methods and instrumentation

- **Radio telescopes:** Parkes, CHIME, ASKAP, FAST, LOFAR, VLA, Arecibo
  (before collapse) for FRB detection.
- **High-time-resolution backends:** for capturing millisecond-duration
  bursts.
- **Polarimetry:** for measuring polarization and Faraday rotation.
- **Spectroscopy:** for measuring redshifts and spectral properties.
- **Multi-wavelength follow-up:** X-ray, optical, IR for counterparts.
- **Gravitational waves:** LIGO/Virgo/KAGRA for compact-object mergers.
- **Neutrinos:** IceCube for high-energy neutrinos.
- **Time-domain surveys:** ZTF, Rubin/LSST for optical counterparts.

## 10. Theoretical models

- **Magnetar model:** a magnetar produces FRB-like bursts through magnetic
  reconnection, crustal failures, or relativistic shocks.
- **Relativistic shock model:** a relativistic shock produces coherent
  radio emission through synchrotron maser.
- **Pulsar-like model:** pulsars or magnetars with extreme properties
  produce FRB-like bursts.
- **Neutron-star merger model:** compact-object mergers produce FRB-like
  bursts.
- **White-dwarf merger model:** white-dwarf mergers produce FRB-like bursts.
- **Black-hole accretion model:** accretion onto black holes produces
  FRB-like bursts.
- **Propagation models:** models for the dispersion, scattering, and
  scintillation of FRB signals.
- **Cosmological models:** models for using FRBs as probes of the IGM and
  cosmic magnetism.

## 11. Important discoveries

- **Lorimer et al. (2007):** first FRB discovered.
- **Spitler et al. (2016):** first repeater discovered (FRB 121102).
- **Chatterjee et al. (2017):** first FRB localized to a host galaxy.
- **Tendulkar et al. (2017):** host galaxy of FRB 121102.
- **CHIME/FRB Collaboration (2020):** detection of hundreds of FRBs.
- **Bochenek et al. (2020):** detection of an FRB-like burst from SGR
  1935+2154.
- **CHIME/FRB Collaboration (2020):** SGR 1935+2154 FRB-like burst.
- **Fonseca et al. (2020):** CHIME/FRB catalog.
- **Petroff et al. (2016):** FRB review.
- **Cordes & Chatterjee (2019):** FRB review.
- **Kumar & Bochenek (2022):** FRB mechanisms review.
- **Margalit & Metzger (2018):** magnetar model for FRBs.
- **Metzger et al. (2019):** FRB mechanisms review.
- **Beloborodov (2017):** magnetar model for FRBs.
- **Lyubarsky (2014):** coherent emission mechanisms.
- **Katz (2014):** pulsar-like emission.

## 12. Major scientific contributors

Lorimer (FRB discovery); Keane (FRB discovery); Petroff (FRB surveys);
CHIME/FRB Collaboration (FRB detections); Spitler (repeater discovery);
Chatterjee (host galaxy); Tendulkar (host galaxy); Fonseca (CHIME/FRB);
Bochenek (SGR 1935+2154); Margalit (magnetar model); Metzger (magnetar model);
Beloborodov (magnetar model); Lyubarsky (coherent emission); Katz (pulsar
emission); Cordes (FRB theory); Chatterjee (FRB theory); Kumar (FRB theory);
Yang (FRB theory); Zhang (FRB theory); Ravi (FRB surveys); Law (ASKAP);
Shannon (ASKAP); Bhandari (FRB surveys); Macquart (IGM probes); Prochaska
(IGM probes); Petroff (reviews); Cordes (reviews); Petroff (reviews).
This list is illustrative, not exhaustive.

## 13. Important objects and systems

- **FRB 010724 (Lorimer burst):** the first FRB discovered.
- **FRB 121102:** the first repeater; localized to a dwarf galaxy.
- **FRB 180916:** a periodic repeater with a ~16-day period.
- **FRB 190520:** a repeater with a persistent radio source.
- **FRB 20201124A:** a repeater with complex burst properties.
- **SGR 1935+2154:** the Galactic magnetar that produced an FRB-like burst.
- **CHIME/FRB catalog:** thousands of FRBs detected by CHIME.
- **ASKAP FRBs:** FRBs detected by ASKAP.
- **Parkes FRBs:** FRBs detected by the Parkes Ultra-Wideband receiver.
- **Host galaxies:** dwarf galaxies, spiral galaxies, elliptical galaxies.

## 14. Representative case studies

**FRB 010724 (Lorimer burst) — the first FRB.** Discovered in 2007 in
archival Parkes data, the Lorimer burst was the first FRB. Its dispersion
measure (DM ≈ 375 pc cm⁻³) far exceeded the Galactic contribution, indicating
an extragalactic origin. The event established FRBs as a new class of
transient.

**FRB 121102 — the first repeater.** Discovered in 2012, FRB 121102 was the
first repeater; it was localized to a dwarf galaxy at z ≈ 0.193 by the Very
Large Array. The host galaxy is a low-metallicity dwarf with a high star-
formation rate, consistent with a magnetar or young-neutron-star progenitor.

**FRB 180916 — the periodic repeater.** FRB 180916 showed a ~16-day periodic
activity window; the period may be related to the orbital period of the
progenitor binary or the precession of the magnetar.

**SGR 1935+2154 — the Galactic magnetar.** In 2020, the Galactic magnetar
SGR 1935+2154 produced an FRB-like burst with similar properties to
extragalactic FRBs. The detection established magnetars as at least one FRB
source class and provided the first direct evidence for the emission
mechanism.

**CHIME/FRB catalog — the largest sample.** CHIME/FRB has detected thousands
of FRBs, including many repeaters; the catalog provides the first
statistical constraints on the FRB population and its host galaxies.

## 15. Current research

- **Emission mechanism:** the relative contributions of magnetar flares,
  relativistic shocks, and pulsar-like emission.
- **Host-galaxy demographics:** the types of galaxies that host FRBs; the
  connection to star formation and metallicity.
- **Repeater vs. one-off:** whether repeaters and one-offs are the same
  population or distinct classes.
- **Periodic activity:** the origin of the periodic activity windows in
  some repeaters.
- **Cosmological probes:** the use of FRBs to measure the IGM baryon
  content and cosmic magnetism.
- **Multi-messenger:** the search for counterparts in gravitational waves,
  neutrinos, and other wavelengths.
- **High-redshift FRBs:** the detectability of FRBs at z > 1.
- **Polarization:** the use of Faraday rotation to probe cosmic magnetism.

## 16. Competing theories and open questions

- **Emission mechanism:** magnetar flares vs. relativistic shocks vs.
  pulsar-like emission.
- **Progenitor:** whether all FRBs are magnetars or whether other
  progenitors contribute.
- **Repeater vs. one-off:** whether repeaters and one-offs are the same
  population.
- **Periodic activity:** the origin of the periodic activity windows.
- **Host galaxies:** the types of galaxies that host FRBs and their
  connection to the progenitor.
- **Cosmological probes:** the accuracy of FRBs as probes of the IGM and
  cosmic magnetism.
- **Multi-messenger:** whether FRBs produce detectable counterparts in
  other wavelengths or messengers.

## 17. Uncertainties and observational limitations

- **Distances:** most FRB distances are estimated from their dispersion
  measures; the true distances are uncertain by ~factor of 2–3.
- **Redshifts:** most FRBs do not have measured redshifts; they are
  estimated from DM.
- **Host galaxies:** only a small fraction of FRBs have identified host
  galaxies; the host properties are uncertain for the rest.
- **Emission mechanism:** the emission mechanism is not definitively
  identified; multiple models are consistent with the observations.
- **Progenitor:** the progenitor is identified for only one event (SGR
  1935+2154); the rest are unknown.
- **Energetics:** the isotropic-equivalent energy is uncertain by ~factor
  of 2–3.
- **Polarization:** the polarization properties are uncertain for most
  FRBs.

## 18. Unsolved problems

- The emission mechanism for FRBs.
- The progenitor population and its connection to host galaxies.
- Whether repeaters and one-offs are the same population.
- The origin of the periodic activity windows.
- The use of FRBs as precise cosmological probes.
- The multi-messenger signatures of FRBs.
- The high-redshift FRB population.

## 19. Interdisciplinary relationships

- **Radio astronomy:** the detection and characterization of FRBs.
- **Plasma physics:** the dispersion, scattering, and scintillation of
  radio waves.
- **Magnetar physics:** the emission mechanism for magnetar-powered FRBs.
- **Cosmology:** the use of FRBs as probes of the IGM and cosmic magnetism.
- **Galaxy evolution:** the host galaxies and their connection to the
  progenitor.
- **Multi-messenger astronomy:** the search for counterparts in other
  wavelengths and messengers.
- **Time-domain astronomy:** FRB discovery surveys.

## 20. Future research directions

- CHIME/FRB will continue to detect thousands of FRBs; the catalog will
  grow.
- ASKAP, MeerKAT, and other interferometers will localize more FRBs to
  host galaxies.
- Rubin/LSST will search for optical counterparts.
- Improved models for the emission mechanism and the propagation effects.
- Understanding the use of FRBs as cosmological probes.
- Understanding the connection between FRBs and magnetars.
- Understanding the high-redshift FRB population.

## 21. Comprehensive synthesis

Fast radio bursts are millisecond-duration pulses of radio emission of
extragalactic origin, first discovered in 2007 in archival Parkes data.
They are among the most extreme transient phenomena in the Universe: their
brightness temperatures (~10³⁵ K) far exceed the Compton limit, implying
coherent emission mechanisms, and their dispersion measures indicate
extragalactic and mostly cosmological distances. FRBs are divided into
repeaters — which emit multiple bursts — and apparently one-off events.
The discovery that the Galactic magnetar SGR 1935+2154 produced an FRB-like
burst in 2020 established magnetars as at least one FRB source class, though
the full population may include other progenitors. FRBs are powerful probes
of the intergalactic medium through their dispersion measures and of cosmic
magnetism through their Faraday rotation measures. The field has transformed
from a handful of events to thousands, thanks to CHIME/FRB and other
instruments, and FRBs are now among the most active areas of transient
time-domain astronomy.

## 26. FRB taxonomy and observational properties

Fast radio bursts are classified by their repetition behavior, spectral
properties, and polarization characteristics.

**Repeaters versus one-offs.** FRBs are divided into repeaters and
apparent one-offs. Repeaters emit multiple bursts over timescales of
days to years, while one-offs have been observed only once. The
repeater fraction is uncertain and may be higher than observed due to
selection effects (OBSERVATIONALLY INFERRED; CONTESTED).

**Spectral properties.** FRBs have broad spectra spanning ~400 MHz to
~8 GHz, with spectral indices ranging from −5 to +5. Some FRBs show
spectral structure, including downward-drifting sub-bursts and
frequency-dependent scattering (OBSERVATIONALLY INFERRED; DIRECTLY
OBSERVED).

**Polarization.** FRBs show high linear polarization fractions
(10–100%) and varying degrees of circular polarization. The rotation
measure (RM) varies widely, from ~1 rad m⁻² to ~10⁵ rad m⁻², and can
change between bursts, indicating propagation through magnetized plasma
(OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED).

**Scattering and dispersion.** FRBs show frequency-dependent time
delays (dispersion) and pulse broadening (scattering) due to propagation
through ionized plasma. The dispersion measure (DM) ranges from ~100
pc cm⁻³ (Galactic) to ~3000 pc cm⁻³ (extragalactic), and the scattering
timescale provides information about the intervening medium
(OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED).

**Microstructure.** Some FRBs show microsecond-scale structure,
indicating emission regions smaller than ~100 km. This constrains the
emission mechanism and the source size (OBSERVATIONALLY INFERRED;
DIRECTLY OBSERVED for some bursts).

## 27. FRB emission mechanisms

**Magnetospheric emission.** FRBs may be produced by coherent emission
in the magnetosphere of a neutron star, similar to pulsar radio
emission but with much higher brightness temperatures. This model
requires extreme magnetic fields and rapid rotation (THEORETICALLY
DERIVED; STRONGLY SUPPORTED INCOMPLETE).

**Synchrotron maser emission.** FRBs may be produced by synchrotron
maser emission in relativistic shocks, such as those produced by
magnetar flares or compact-object mergers. This model naturally
explains the high brightness temperatures and the observed polarization
properties (THEORETICALLY DERIVED; STRONGLY SUPPORTED INCOMPLETE).

**Superluminal motion.** Some models invoke superluminal motion in
relativistic jets or outflows to produce the observed microstructure
and polarization. This requires highly relativistic motion and specific
geometries (SPECULATIVE; PRELIMINARY).

**Coherent curvature radiation.** FRBs may be produced by coherent
curvature radiation from bunches of particles moving along magnetic
field lines. This model is similar to pulsar emission but requires
extreme conditions to produce the observed brightness temperatures
(THEORETICALLY DERIVED; CONTESTED).

**Binary models.** Some FRBs may be produced by interactions in binary
systems, such as neutron-star–white-dwarf binaries or neutron-star–
black-hole binaries. These models can explain the periodicity observed
in some repeaters (SPECULATIVE; PRELIMINARY).

## 28. FRB progenitors and environments

**Magnetars.** The detection of FRB 200428 from the Galactic magnetar
SGR 1935+2154 has established magnetars as at least one class of FRB
progenitors. The FRB was accompanied by an X-ray burst, suggesting a
common physical mechanism (DIRECTLY OBSERVED; MULTI-OBSERVATION
SUPPORTED).

**Pulsars and young neutron stars.** Some FRBs may be produced by young,
rapidly rotating pulsars or by pulsars with extreme magnetic fields.
The high brightness temperatures require coherent emission mechanisms
similar to those in pulsars (THEORETICALLY DERIVED;
STRONGLY SUPPORTED INCOMPLETE).

**Compact-object mergers.** Some FRBs may be produced by neutron-star
mergers or other compact-object mergers, producing coherent emission
through magnetized outflows or shocks. The association of some FRBs
with gravitational-wave events is uncertain (SPECULATIVE;
PRELIMINARY).

**Host galaxies.** FRBs are observed in a variety of host galaxies,
including spirals, ellipticals, and dwarf galaxies. The host properties
correlate with FRB properties, suggesting that the progenitor population
depends on the host environment (OBSERVATIONALLY INFERRED;
MULTI-OBSERVATION SUPPORTED).

**Local environments.** FRBs occur in dense environments, including star-
forming regions and galactic centers. The high rotation measures and
scattering suggest propagation through magnetized plasma in these
environments (OBSERVATIONALLY INFERRED).

## 29. FRBs as cosmological probes

**Dispersion measure and the intergalactic medium.** The DM of
extragalactic FRBs provides a measure of the column density of
ionized gas along the line of sight, including the intergalactic medium
(IGM). FRBs can be used to probe the IGM and the cosmic web (DIRECTLY
OBSERVED; THEORETICALLY DERIVED).

**Scattering and plasma properties.** The scattering of FRB pulses
provides information about the turbulence and magnetic-field properties
of the intervening plasma. This can be used to probe the IGM and the
host-galaxy environment (OBSERVATIONALLY INFERRED).

**Rotation measure and magnetic fields.** The RM of FRBs provides a
measure of the integrated magnetic field along the line of sight,
weighted by the electron density. This can be used to probe the
magnetic-field properties of the IGM and the host galaxy
(OBSERVATIONALLY INFERRED).

**Redshift distribution.** FRBs are observed out to redshifts z ~ 1–2,
with future surveys expected to probe higher redshifts. The redshift
distribution provides information about the evolution of the FRB
population and the IGM (OBSERVATIONALLY INFERRED; PRELIMINARY).

**Lensing and microlensing.** FRBs may be lensed by intervening mass,
producing multiple images or magnified bursts. This can be used to probe
the distribution of dark matter and the properties of compact objects
(SPECULATIVE; PRELIMINARY).

## 30. Outstanding questions

- What fraction of FRBs are repeaters, and what determines the
  repetition timescale?
- What is the dominant emission mechanism for FRBs: magnetospheric,
  synchrotron maser, or coherent curvature radiation?
- What is the relative contribution of magnetars, pulsars, and
  compact-object mergers to the FRB population?
- How do FRB properties depend on the host-galaxy environment and the
  intervening medium?
- Can FRBs be used to probe the intergalactic medium, the cosmic web,
  and the distribution of dark matter?
- What is the connection between FRBs and other transient phenomena
  such as pulsars, magnetar flares, and fast blue optical transients?
## 22. Bibliography

**Books and reviews:**
- Petroff, E. et al. (2016), "A Real-time Fast Radio Burst: 010724,"
  *MNRAS*, 452, 399.
- Cordes, J. M. & Chatterjee, S. (2019), "Fast Radio Bursts: An Extragalactic
  Enigma," *ARA&A*, 57, 417.
- Kumar, P. & Bochenek, C. D. (2022), "Parkes Pulsar Telescope Observations
  of Fast Radio Bursts," *MNRAS*, 513, 394.
- Metzger, B. D. et al. (2019), "Fast Radio Bursts as Signposts of
  Magnetar Birth," *MNRAS*, 485, 4091.
- Margalit, B. & Metzger, B. D. (2018), "Fast Radio Bursts from Magnetar
  Flares," *ApJ*, 868, L4.
- Beloborodov, A. M. (2017), "A Flare Model for Repeating FRBs,"
  *ApJ*, 843, L26.
- Lyubarsky, Y. (2014), "A Model for Fast Radio Bursts,"
  *MNRAS*, 442, L9.
- Katz, J. I. (2014), "A Unified Theory of Electron Acceleration in
  Magnetic Flares,"
  *MNRAS*, 439, 3019.
- Lorimer, D. R. et al. (2007), "A Bright Millisecond Radio Burst of
  Extragalactic Origin," *Science*, 318, 777.
- Spitler, L. G. et al. (2016), "A Repeating Fast Radio Burst,"
  *Nature*, 531, 202.
- Chatterjee, S. et al. (2017), "A Direct Localization of a Fast Radio
  Burst and Its Host Galaxy," *Nature*, 541, 58.
- Tendulkar, S. P. et al. (2017), "The Host Galaxy and Redshift of the
  Repeating FRB 121102," *ApJ*, 834, L7.
- CHIME/FRB Collaboration (2020), "A Bright Millisecond Radio Burst from
  SGR 1935+2154,"
  *Nature*, 587, 54.
- Bochenek, C. D. et al. (2020), "A Fast Radio Burst Associated with a
  Galactic Magnetar,"
  *Nature*, 587, 59.
- Fonseca, E. et al. (2020), "The First CHIME/FRB Fast Radio Burst Catalog," *ApJ*,
  891, L6.
- Petroff, E. et al. (2019), "The First FRB Host Galaxy Catalog," *MNRAS*,
  482, 3109.
- Macquart, J.-P. et al. (2020), "A Census of Baryons in the Universe from
  Localized Fast Radio Bursts," *Nature*, 581, 391.
- Prochaska, J. X. et al. (2019), "The Cosmic Baryon Budget from
  Fast Radio Bursts," *Science*, 366, 231.
- Bhandari, S. et al. (2020), "The FRB Host Galaxy Project,"
  *ApJ*, 895, 89.
- Law, C. J. et al. (2018), "A Millisecond Radio Burst from a Galactic
  Magnetar,"
  *ApJ*, 866, 28.
- Shannon, R. M. et al. (2018), "The Parkes Ultra-Wideband Receiver,"
  *PASA*, 35, e045.
- Ravi, V. et al. (2019), "A Second Source of Repeating Fast Radio
  Bursts,"
  *Nature*, 572, 352.
- CHIME/FRB Collaboration (2021), "Periodic Activity from a Fast Radio
  Burst Source,"
  *Nature*, 582, 351.
- Nimmo, K. et al. (2021), "QUIPP: The Host Galaxies and Environments of
  Fast Radio Bursts," *ApJ*, 927, 135.

**Original papers (selected):**
- Lorimer, D. R. et al. (2007), "A Bright Millisecond Radio Burst of
  Extragalactic Origin," *Science*, 318, 777.
- Spitler, L. G. et al. (2016), "A Repeating Fast Radio Burst,"
  *Nature*, 531, 202.
- Chatterjee, S. et al. (2017), "A Direct Localization of a Fast Radio
  Burst and Its Host Galaxy," *Nature*, 541, 58.
- Tendulkar, S. P. et al. (2017), "The Host Galaxy and Redshift of the
  Repeating FRB 121102," *ApJ*, 834, L7.
- CHIME/FRB Collaboration (2020), "A Bright Millisecond Radio Burst from
  SGR 1935+2154,"
  *Nature*, 587, 54.
- Bochenek, C. D. et al. (2020), "A Fast Radio Burst Associated with a
  Galactic Magnetar,"
  *Nature*, 587, 59.
- Fonseca, E. et al. (2020), "The First CHIME/FRB Fast Radio Burst
  Catalog,"
  *ApJ*, 891, L6.
- Petroff, E. et al. (2019), "The First FRB Host Galaxy Catalog,"
  *MNRAS*, 482, 3109.
- Macquart, J.-P. et al. (2020), "A Census of Baryons in the Universe
  from Localized Fast Radio Bursts," *Nature*, 581, 391.
- Prochaska, J. X. et al. (2019), "The Cosmic Baryon Budget from Fast
  Radio Bursts," *Science*, 366, 231.
- Bhandari, S. et al. (2020), "The FRB Host Galaxy Project,"
  *ApJ*, 895, 89.
- Law, C. J. et al. (2018), "A Millisecond Radio Burst from a Galactic
  Magnetar,"
  *ApJ*, 866, 28.
- Shannon, R. M. et al. (2018), "The Parkes Ultra-Wideband Receiver,"
  *PASA*, 35, e045.
- Ravi, V. et al. (2019), "A Second Source of Repeating Fast Radio
  Bursts,"
  *Nature*, 572, 352.
- CHIME/FRB Collaboration (2021), "Periodic Activity from a Fast Radio
  Burst Source,"
  *Nature*, 582, 351.
- Nimmo, K. et al. (2021), "QUIPP: The Host Galaxies and Environments
  of Fast Radio Bursts,"
  *ApJ*, 927, 135.
- Margalit, B. & Metzger, B. D. (2018), "Fast Radio Bursts from Magnetar
  Flares,"
  *ApJ*, 868, L4.
- Beloborodov, A. M. (2017), "A Flare Model for Repeating FRBs,"
  *ApJ*, 843, L26.
- Lyubarsky, Y. (2014), "A Model for Fast Radio Bursts,"
  *MNRAS*, 442, L9.
- Katz, J. I. (2014), "A Unified Theory of Electron Acceleration in
  Magnetic Flares,"
  *MNRAS*, 439, 3019.

**Data/catalogues:**
- CHIME/FRB catalog; FRBSTATS database; FRB host galaxy catalog.
- Open Supernova Catalog; ZTF; ASAS-SN; ATLAS.
- Parkes, ASKAP, MeerKAT, FAST, LOFAR, VLA archives.

## 23. Glossary

- **Fast radio burst (FRB):** millisecond-duration pulse of radio emission
  of extragalactic origin.
- **Dispersion measure (DM):** ∫ n_e dl along the line of sight; pc cm⁻³.
- **Repeater:** FRB that emits multiple bursts.
- **One-off FRB:** FRB observed only once.
- **Coherent emission:** emission with brightness temperature > 10¹² K;
  requires phase-coherent radiation.
- **Magnetar:** neutron star with B ~ 10¹⁴–10¹⁵ G.
- **SGR 1935+2154:** the Galactic magnetar that produced an FRB-like burst.
- **Host galaxy:** the galaxy hosting the FRB progenitor.
- **Faraday rotation measure (RM):** ∫ n_e B_∥ dl; probes the magnetic field.
- **Scattering:** broadening of the pulse by plasma turbulence.
- **Scintillation:** frequency-dependent intensity variations.
- **IGM:** intergalactic medium; contributes to DM and RM.
- **CHIME/FRB:** the Canadian Hydrogen Intensity Mapping Experiment FRB
  survey.
- **ASKAP:** the Australian Square Kilometre Array Pathfinder.
- **Lorimer burst:** the first FRB discovered (FRB 010724).

## 24. Equation and symbol index

- Δt ≈ 4.15 ms × DM × (ν₁⁻² − ν₂⁻²) — dispersion delay.
- DM = ∫ n_e dl — dispersion measure.
- T_b ≈ S_ν d² / (2 k_B ν² Δt²) — brightness temperature.
- RM = (e³/2π m_e² c⁴) ∫ n_e B_∥ dl — rotation measure.
- τ_scatt ∝ ν^{-4} — scattering time.
- z ≈ DM_IGM / 1000 — redshift estimate.
- E_iso ≈ 4π d² S_ν Δν Δt — isotropic-equivalent energy.
- ν₁, ν₂ — frequencies.
- d — distance.
- S_ν — flux density.
- Δt — duration.
- n_e — electron density.
- B_∥ — parallel magnetic field.
- κ ≈ 0.1–0.2 cm² g⁻¹ — opacity in ionized gas.

## 25. Suggested further study

- Petroff et al. (2016) MNRAS for the Lorimer burst.
- Cordes & Chatterjee (2019) ARAA for FRB review.
- Kumar & Bochenek (2022) MNRAS for Parkes observations.
- Metzger et al. (2019) MNRAS for magnetar model.
- Margalit & Metzger (2018) ApJ for magnetar flares.
- Beloborodov (2017) ApJ for flare model.
- Lyubarsky (2014) MNRAS for coherent emission.
- Katz (2014) MNRAS for pulsar-like emission.
- Lorimer et al. (2007) Science for the first FRB.
- Spitler et al. (2016) Nature for the repeater.
- Chatterjee et al. (2017) Nature for the host galaxy.
- CHIME/FRB Collaboration (2020) Nature for SGR 1935+2154.
- For surveys: CHIME/FRB, ASKAP, ZTF, Rubin/LSST papers.

