---
domain_id: AA-25-440
title: Tidal Disruption Transients
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/tidal_disruption_transients.md
document_type: document
last_reviewed: 2026-11-24
---

# Tidal Disruption Transients

## Abstract

Tidal disruption events (TDEs) are luminous flares
produced when a star passes close enough to a supermassive
black hole to be torn apart by tidal forces. The stellar
debris forms an accretion disk around the black hole,
producing a months-long flare that peaks at ~10^43–10^45
erg/s — comparable to or exceeding the host galaxy's
luminosity. TDEs are unique probes of quiescent supermassive
black holes: they reveal the black-hole mass, the stellar
population near the black hole, and the physics of
super-Eddington accretion and relativistic jets. This
treatise covers the physics of tidal disruption (the
Roche limit, fallback accretion, disk formation), the
observed properties (light curves, spectra, multi-wavelength
emission), the classification (optical, X-ray, radio, jetted
TDEs), the theoretical models (fallback rate, disk
formation, outflows), the observational programs (ZTF,
ASAS-SN, Pan-STARRS, LSST, Swift, radio monitoring), and
the role of TDEs in black-hole demographics and galaxy
evolution.

**Keywords:** tidal disruption events, TDEs, supermassive
black holes, fallback accretion, tidal forces, Roche limit,
jetted TDEs, ASASSN-14li, ZTF, ASAS-SN, black-hole
demographics, super-Eddington accretion

## 1. Definition and Scope

A tidal disruption event is the flare produced when a
star passes within the tidal disruption radius of a
supermassive black hole and is torn apart by tidal forces.
The stellar debris forms an accretion disk around the
black hole, producing a luminous flare that lasts
months to years. TDEs are characterized by:

- **Luminous flare:** peak luminosity ~10^43–10^45 erg/s;
  comparable to or exceeding the host galaxy.
- **Blue, thermal spectrum:** optical/UV emission from
  the accretion disk (T ~ 10^4–10^5 K).
- **Months-long duration:** rise in weeks, decline over
  months to years.
- **Location:** in the nucleus of a quiescent galaxy
  (no prior AGN activity).
- **Multi-wavelength emission:** optical/UV, X-ray,
  radio, and occasionally γ-ray and neutrino emission.

This treatise covers TDEs from supermassive black holes;
it does not cover stellar-mass black hole tidal
disruptions (rare, but possible in globular clusters)
or partial TDEs (see §20).

## 2. Historical Origins

- **1975:** Hills proposed that stars passing near
  supermassive black holes would be tidally disrupted;
  predicted the resulting flare.
- **1988:** Rees proposed the "fallback" model: the
  disrupted star's debris returns to pericenter and
  forms an accretion disk, producing a luminous flare.
- **1990s:** theoretical work refined the fallback
  rate, disk formation, and emission mechanisms.
- **2004:** the first convincing TDE candidate was
  reported (SDSS J1311?); subsequent candidates were
  debated.
- **2011:** van Velzen et al. reported a TDE candidate
  in NGC 3599; the event was confirmed as a TDE.
- **2014:** ASASSN-14li was discovered by ASAS-SN —
  the best-studied TDE; established the class.
- **2018–present:** ZTF, Pan-STARRS, and other surveys
  have discovered hundreds of TDEs; the population is
  being mapped.
- **2019:** the first jetted TDE (AT 2019dsg) was
  discovered; associated with a neutrino (IceCube-
  191001A).

## 3. Development of Scientific Understanding

The understanding evolved from theory to observation.
Hills (1975) and Rees (1988) established the basic
physics: tidal forces disrupt the star, the debris
returns on Keplerian orbits, and the fallback accretion
produces a luminous flare. The fallback rate follows a
power law Ṁ ∝ t^(-5/3) for full disruptions.

The observed properties were established by ASASSN-14li
(2014) and subsequent events: blue, thermal optical/UV
emission, X-ray emission from the inner disk, and
months-long light curves. The diversity of TDEs —
some X-ray bright, some optical bright, some jetted —
is being mapped.

The role of TDEs in black-hole demographics is a major
topic: TDEs reveal quiescent supermassive black holes
that are otherwise invisible, enabling mass estimates
and occupation-fraction studies.

## 4. Fundamental Physical Principles

- **Tidal disruption:** a star is disrupted when the
  tidal force from the black hole exceeds the star's
  self-gravity; the disruption radius is R_t ≈ R_* (M_BH/
  M_*)^(1/3).
- **Fallback accretion:** the disrupted debris returns
  to pericenter on Keplerian orbits; the fallback rate
  follows Ṁ ∝ t^(-5/3) for full disruptions.
- **Disk formation:** the debris circularizes and forms
  an accretion disk; the disk's emission peaks in the
  optical/UV (thermal) and X-ray (inner disk).
- **Super-Eddington accretion:** the fallback rate can
  exceed the Eddington limit; the excess is expelled in
  outflows/winds.
- **Jet launching:** some TDEs launch relativistic jets
  (like AGN); the jet produces radio and γ-ray emission.
- **Relativistic effects:** for high-mass black holes
  or close approaches, relativistic effects (spaghettification,
  horizon swallowing) become important.

## 5. Mathematical Foundations

### 5.1 Tidal disruption radius

The tidal disruption radius is

R_t ≈ R_* (M_BH / M_*)^(1/3),

where R_* and M_* are the star's radius and mass, and
M_BH is the black-hole mass. For a Sun-like star
(R_* = R_☉, M_* = M_☉) and M_BH = 10^6 M_☉,
R_t ≈ R_☉ (10^6)^(1/3) ≈ R_☉ × 100 ≈ 7×10^12 cm.

The tidal force at R_t equals the star's self-gravity:
F_tidal ≈ 2 G M_BH R_* / R_t³ ≈ G M_* / R_*².

### 5.2 Fallback rate

For a full disruption, the fallback rate follows

Ṁ_fb(t) ≈ Ṁ_0 (t/t_0)^(-5/3),

where t_0 ≈ (R_t³/GM_BH)^(1/2) is the orbital timescale
at R_t, and Ṁ_0 is the peak fallback rate. The t^(-5/3)
dependence comes from the spread of orbital periods of
the debris.

Worked example: for M_BH = 10^6 M_☉, R_t = 7×10^12 cm,
t_0 ≈ (7×10^12)³/(6.67×10^-8×2×10^39))^(1/2) ≈
(3.4×10^38/1.3×10^32)^(1/2) ≈ (2.6×10^6)^(1/2) ≈
1.6×10^3 s ~ 0.5 hours. The peak fallback rate is
Ṁ_0 ≈ M_*/t_0 ≈ 2×10^33/1.6×10^3 ≈ 1.2×10^30 g/s ≈
0.02 M_☉/yr — super-Eddington for a 10^6 M_☉ black
hole (Ṁ_Edd ≈ 10^24 g/s for η = 0.1).

### 5.3 Eddington luminosity

The Eddington luminosity is L_Edd = 4π G M_BH m_p c / σ_T
≈ 1.3×10^38 (M_BH/M_☉) erg/s. For M_BH = 10^6 M_☉,
L_Edd ≈ 1.3×10^44 erg/s — comparable to observed TDE
peak luminosities.

## 6. Governing Equations

The tidal force on a star of mass M_* and radius R_* at
distance r from a black hole of mass M_BH is

F_tidal ≈ 2 G M_BH M_* R_* / r³.

Setting F_tidal = G M_*²/R_*² gives the disruption
radius R_t = R_* (2 M_BH/M_*)^(1/3) ≈ R_* (M_BH/M_*)^(1/3).

The fallback rate for a full disruption is

Ṁ_fb(t) ≈ (M_*/t_0) (t/t_0)^(-5/3),  t_0 = (R_t³/GM_BH)^(1/2).

The peak fallback rate is Ṁ_0 ≈ M_*/t_0; the peak
accretion rate can exceed the Eddington rate by factors
of ~10–100 for low-mass black holes.

The observed luminosity is L ≈ η Ṁ_fb c², where η is
the radiative efficiency (~0.1 for thin disks, lower
for super-Eddington flows). For Ṁ_0 ~ 10^30 g/s and
η = 0.1, L ~ 10^44 erg/s — consistent with observations.

## 7. Physical Mechanisms

- **Tidal disruption:** the star is stretched and torn
  apart by tidal forces; the disruption radius is where
  the tidal force equals self-gravity.
- **Fallback:** the debris returns to pericenter on
  Keplerian orbits; the fallback rate follows t^(-5/3)
  for full disruptions.
- **Disk formation:** the debris circularizes and forms
  an accretion disk; the circularization timescale is
  debated (weeks to months).
- **Accretion and emission:** the disk accretes at
  super-Eddington rates; the excess is expelled in
  outflows/winds; the disk emits thermal optical/UV
  and X-ray emission.
- **Jet launching:** some TDEs launch relativistic jets
  (like AGN); the jet produces radio and γ-ray emission.
- **Outflows and winds:** super-Eddington accretion
  drives powerful outflows; the outflows may produce
  the observed X-ray and radio emission.

## 8. Classification Systems

- **By emission band:** optical/UV-bright TDEs (thermal
  disk emission), X-ray-bright TDEs (inner disk),
  radio-bright TDEs (jet or outflow), jetted TDEs
  (relativistic jet).
- **By black-hole mass:** low-mass (10^5–10^6 M_☉),
  intermediate (10^6–10^7 M_☉), high-mass (>10^7 M_☉).
- **By stellar type:** solar-type, giant, white dwarf;
  the fallback rate and emission depend on the stellar
  properties.
- **By disruption type:** full disruption, partial
  disruption, repeated partial disruption.

## 9. Observational Evidence

- **Optical/UV flares:** ZTF, ASAS-SN, Pan-STARRS
  have discovered hundreds of TDEs; blue, thermal
  spectra; months-long light curves. Evidence: DIRECTLY
  OBSERVED.
- **X-ray emission:** Swift/XRT and XMM-Newton detect
  X-ray emission from the inner disk; some TDEs are
  X-ray bright, others optical bright. Evidence: DIRECTLY
  OBSERVED.
- **Radio emission:** VLA, ATCA, and other radio
  telescopes detect radio emission from jets and
  outflows; jetted TDEs show relativistic radio
  emission. Evidence: DIRECTLY OBSERVED.
- **Fallback rate:** the t^(-5/3) decline is observed
  in many TDEs; deviations indicate partial disruptions
  or disk effects. Evidence: MULTI-OBSERVATION SUPPORTED.
- **Black-hole masses:** TDE rates and properties
  constrain the black-hole mass function; TDEs reveal
  quiescent black holes. Evidence: MULTI-OBSERVATION
  SUPPORTED.
- **Jetted TDEs:** AT 2019dsg and other events show
  relativistic jets; associated with γ-ray and neutrino
  emission. Evidence: DIRECTLY OBSERVED.
- **Host galaxies:** TDEs occur in quiescent galaxies;
  the host properties constrain the black-hole occupation
  fraction. Evidence: MULTI-OBSERVATION SUPPORTED.

## 10. Experimental Methods

- **Wide-field surveys:** ZTF, ASAS-SN, Pan-STARRS,
  ATLAS, LSST/Rubin discover TDEs by their nuclear
  location and blue, luminous flares.
- **Spectroscopy:** ground-based and space-based
  spectroscopy for classification and black-hole mass
  estimation.
- **X-ray monitoring:** Swift/XRT, XMM-Newton, NICER
  for X-ray light curves and spectra.
- **Radio monitoring:** VLA, ATCA, MeerKAT for jet
  and outflow emission.
- **Multi-wavelength campaigns:** coordinated optical,
  UV, X-ray, radio, and γ-ray observations.
- **Host-galaxy studies:** photometry and spectroscopy
  of the host galaxy for black-hole mass and stellar
  population.

## 11. Instrumentation and Measurement

- **ZTF:** Palomar 48-inch, g/r bands, ~3-day cadence;
  discovers ~50–100 TDEs/year.
- **ASAS-SN:** 14-cm telescopes, V/g bands, ~1-day
  cadence; discovers ~10–20 TDEs/year.
- **Pan-STARRS1:** 1.8-m, grizy, ~3-day cadence; 3π
  survey.
- **LSST/Rubin:** 8.4-m, ugrizy, ~3-day cadence,
  starting 2025; expected ~10^3–10^4 TDEs/year.
- **Swift/XRT:** 0.3–10 keV X-ray imaging.
- **XMM-Newton:** 0.2–12 keV X-ray spectroscopy.
- **VLA/ATCA/MeerKAT:** radio interferometers for jet
  and outflow emission.
- **Fermi-LAT:** γ-ray monitoring for jetted TDEs.
- **IceCube:** neutrino detection for jetted TDEs.

## 12. Theoretical Models

- **Fallback models:** the t^(-5/3) fallback rate for
  full disruptions; partial disruptions give different
  rates.
- **Disk formation models:** circularization via
  stream-stream collisions or magnetic stresses;
  timescale weeks to months.
- **Accretion models:** thin disk, slim disk,
  super-Eddington flow with outflows; the emission
  depends on the accretion state.
- **Jet models:** Blandford–Znajek or Blandford–Payne
  jet launching; the jet power depends on black-hole
  spin and magnetic flux.
- **Outflow models:** super-Eddington accretion drives
  winds; the outflows may produce the observed X-ray
  and radio emission.
- **Partial disruption models:** the star loses only
  its outer layers; the fallback rate and emission
  differ from full disruptions.

## 13. Important Discoveries

- **ASASSN-14li** (2014): the best-studied TDE;
  established the class; showed optical/UV/X-ray
  emission and the t^(-5/3) decline.
- **AT 2019dsg** (2019): the first jetted TDE;
  associated with IceCube-191001A neutrino; showed
  relativistic jet emission.
- **ZTF TDE sample** (2018–present): hundreds of TDEs
  discovered; the population is being mapped; revealed
  diversity in emission properties.
- **TDE rate measurements:** the TDE rate constrains
  the black-hole occupation fraction and the stellar
  density near black holes.
- **Black-hole mass estimates:** TDE properties
  constrain black-hole masses; revealed a population
  of low-mass black holes (10^5–10^6 M_☉).
- **Partial TDEs:** some events show evidence of
  partial disruption (repeated flares, unusual
  light curves).

## 14. Major Scientific Contributors

- **J. G. Hills** (1975): proposed tidal disruption.
- **M. J. Rees** (1988): fallback model.
- **S. van Velzen, E. M. Wevers**: TDE discovery and
  characterization.
- **T. Wevers, S. van Velzen**: ZTF TDE sample.
- **J. L. Guillochon, E. Ramirez-Ruiz**: TDE theory.
- **D. R. Pasham, K. D. Alexander**: X-ray TDEs.
- **S. Komossa**: TDE theory and observation.
- **Y. Cendes, E. Berger**: jetted TDEs and radio
  emission.

## 15. Important Objects and Systems

- **ASASSN-14li:** the best-studied TDE; in a galaxy
  at z = 0.0206; optical/UV/X-ray emission.
- **AT 2019dsg:** the first jetted TDE; associated
  with IceCube-191001A neutrino.
- **AT 2019qiz:** a TDE with a well-measured fallback
  rate; showed the t^(-5/3) decline.
- **ZTF19aailpdl:** a TDE candidate with unusual
  properties.
- **NGC 3599:** a galaxy with a TDE candidate
  reported in 2011.
- **TDE host galaxies:** quiescent galaxies with
  low-mass black holes; the host properties constrain
  the black-hole occupation fraction.

## 16. Representative Case Studies

### 16.1 ASASSN-14li — the TDE template

ASASSN-14li was discovered by ASAS-SN in 2014 in a
galaxy at z = 0.0206 (distance ~90 Mpc). The flare
rose in ~weeks, peaked at M_g ~ −20 mag, and declined
over ~months. The spectrum showed a blue, thermal
continuum (T ~ 3×10^4 K) consistent with an accretion
disk. X-ray observations (Swift/XRT) showed a soft
X-ray component from the inner disk and a late-time
hard X-ray component from a forming corona. The
fallback rate followed the predicted t^(-5/3) decline.
The host galaxy was a quiescent, low-mass galaxy —
the first TDE in a well-characterized host. ASASSN-14li
is the template for TDE interpretation.

### 16.2 AT 2019dsg — the jetted TDE

AT 2019dsg was discovered in 2019 as a TDE candidate
with a relativistic jet. Radio observations (VLA)
showed a bright, compact source consistent with a
jet; γ-ray observations (Fermi-LAT) showed γ-ray
emission; and IceCube-191001A — a high-energy
neutrino — was spatially and temporally coincident.
The event established that TDEs can launch relativistic
jets and accelerate particles to produce neutrinos —
linking TDEs to multi-messenger astronomy.

### 16.4 TDE rates and black-hole demographics

The cumulative TDE rate is one of the key
observational constraints on quiescent black-hole
populations. Each TDE requires a star to pass
within the tidal radius of a black hole that is
not already shining as an AGN; the rate therefore
probes both the black-hole occupation fraction
(fraction of galaxies hosting supermassive black
holes) and the stellar density in the nuclear
region. Early estimates from ROSAT and GALEX
suggested rates of ~10^-5–10^-4 per galaxy per
year for black holes of ~10^6–10^7 M_☉, but the
sample was small and biased toward X-ray-bright
events. The ZTF sample — now several hundred
optical TDEs — indicates rates roughly an order of
magnitude higher for the optical-selected
population, of order 10^-4–10^-3 per galaxy per
year in the mass range ~10^6–10^7 M_☉ (exact values
remain PRELIMINARY and model-dependent, since the
selection function couples survey depth, cadence,
and the TDE luminosity function). A striking
result is that TDE hosts are preferentially
post-starburst ("E+A") galaxies — systems that
recently underwent a burst of star formation —
suggesting that TDE rates are enhanced where
nuclear stellar densities are high, either from
recent star formation or from galaxy mergers
funneling stars toward the black hole. LSST is
expected to deliver thousands of TDEs per year,
turning TDE demographics from a small-number
statistic into a precision measurement of the
quiescent black-hole population.

### 16.5 Swift J1644+57 — the first jetted TDE

Swift J1644+57, discovered in 2011, was the first
TDE with a relativistic jet pointed close enough to
the line of sight to produce luminous, variable
emission across the spectrum. The event showed bright
X-ray emission (Swift/XRT), radio emission (EVLA),
and a thermal optical/UV component — the signature
of a TDE viewed down the jet axis. The jet's Lorentz
factor was constrained to Γ ≳ 10 by the rapid X-ray
variability, and the isotropic-equivalent luminosity
reached ~10^48 erg/s, briefly outshining its host
galaxy by orders of magnitude. Swift J1644+57
established the "jetted TDE" class and demonstrated
that TDEs can probe jet physics at stellar-mass
equivalent scales — the jet-launching mechanism
(BZ vs BP) in TDEs remains debated. Follow-up
monitoring showed the jet decaying over months as
the fallback rate declined, providing a rare
time-resolved view of jet evolution in a transient
accretion event.

### 16.6 The ZTF TDE sample — population demographics

The ZTF survey has discovered hundreds of TDEs since
2018. The sample shows a range of properties: some
are X-ray bright, some optical bright, some radio
bright; some show the t^(-5/3) decline, others deviate.
The rates constrain the black-hole occupation fraction
and the stellar density near black holes. The host
galaxies are predominantly quiescent, low-mass
galaxies — suggesting that TDEs are a major channel
for revealing otherwise invisible supermassive black
holes.

## 17. Current Research

- **LSST/Rubin:** will discover ~10^3–10^4 TDEs/year;
  enabling demographic studies of the TDE population.
- **Jetted TDEs:** the discovery of AT 2019dsg and
  other jetted TDEs is opening a new window; the
  rates and properties are being mapped.
- **Neutrino associations:** IceCube has detected
  neutrinos coincident with TDEs; the hadronic
  processes are being studied.
- **Partial TDEs:** events with repeated flares or
  unusual light curves may be partial disruptions;
  the rates and properties are being characterized.
- **Black-hole demographics:** TDE rates constrain
  the black-hole occupation fraction and mass function;
  revealing a population of low-mass black holes.
- **Disk formation:** the circularization timescale
  and disk structure are being studied; the emission
  depends on the accretion state.
- **Outflows and winds:** super-Eddington accretion
  drives powerful outflows; the outflows may produce
  the observed X-ray and radio emission.

## 18. Competing Theories

- **Disk formation mechanism:** circularization via
  stream-stream collisions vs magnetic stresses; the
  timescale and efficiency are debated.
- **Emission mechanism:** thermal disk emission vs
  reprocessed emission vs jet emission; the dominant
  mechanism varies among TDEs.
- **Jet launching:** whether TDE jets are powered by
  the Blandford–Znajek or Blandford–Payne mechanism;
  the jet power depends on black-hole spin and
  magnetic flux.
- **Partial vs full disruption:** whether some TDEs
  are partial disruptions (only outer layers lost)
  or full disruptions; the fallback rate differs.
- **Outflow origin:** whether the outflows are driven
  by super-Eddington accretion, radiation pressure,
  or magnetic fields.

## 19. Uncertainties and Observational Limitations

- **Black-hole mass estimates** are model-dependent;
  the fallback rate and emission depend on the mass.
- **Stellar type** is often unknown; the fallback
  rate depends on the stellar properties.
- **Distance measurements** depend on the host-galaxy
  redshift; some TDEs are in galaxies with uncertain
  distances.
- **Classification** can be ambiguous; some TDEs
  resemble AGN or supernovae.
- **X-ray absorption** can hide the inner disk
  emission; the observed X-ray spectrum is model-
  dependent.
- **Radio emission** may be from jets, outflows, or
  CSM interaction; the origin is often unclear.

## 20. Unsolved Problems

- What is the disk formation mechanism — how does the
  debris circularize, and on what timescale?
- What determines whether a TDE launches a jet —
  black-hole spin, magnetic flux, or accretion state?
- What is the rate of partial TDEs — how often does
  a star lose only part of its mass?
- How do TDEs contribute to black-hole growth — are
  they a major accretion channel?
- What is the role of TDEs in galaxy evolution — do
  they trigger or suppress star formation?
- Can TDEs probe black-hole spin — do jetted TDEs
  preferentially occur around high-spin black holes?
- What is the full diversity of TDEs — are there
  distinct classes (optical, X-ray, radio, jetted)?

## 21. Interdisciplinary Relationships

TDEs connect to: supermassive black hole physics (mass,
spin, accretion); stellar dynamics (tidal forces,
relaxation); galaxy evolution (black-hole occupation
fraction, feedback); high-energy astrophysics (jets,
particle acceleration, neutrinos); and time-domain
astronomy (surveys, brokers, alerts). TDEs are unique
probes of quiescent black holes — they reveal the
black-hole population that is otherwise invisible.

## 22. Future Research Directions

- **LSST/Rubin:** will discover ~10^3–10^4 TDEs/year;
  enabling demographic studies of the population.
- **Multi-messenger:** coordinated optical, X-ray,
  radio, γ-ray, and neutrino campaigns on TDEs.
- **Jetted TDE census:** systematic searches for jetted
  TDEs; the rates and properties are being mapped.
- **Partial TDE searches:** systematic searches for
  repeated flares or unusual light curves.
- **Black-hole spin:** using jetted TDEs to constrain
  black-hole spin; testing whether jets require high
  spin.
- **Disk formation:** numerical simulations of the
  circularization process; testing stream-stream vs
  magnetic mechanisms.
- **Host-galaxy studies:** characterizing the host
  galaxies of TDEs; constraining the black-hole
  occupation fraction.

## 23. Comprehensive Synthesis

Tidal disruption events are the flares produced when a
star is torn apart by a supermassive black hole. They
are unique probes of quiescent black holes — they
reveal the black-hole mass, the stellar population
near the black hole, and the physics of super-Eddington
accretion and relativistic jets. The observed properties
— blue, thermal optical/UV emission, X-ray emission
from the inner disk, months-long light curves with
the t^(-5/3) fallback decline — match theoretical
predictions. The diversity of TDEs (optical, X-ray,
radio, jetted) is being mapped; some launch relativistic
jets and produce neutrinos. TDEs are a major channel
for revealing otherwise invisible supermassive black
holes — they constrain the black-hole occupation
fraction and mass function. LSST will transform TDE
science by discovering ~10^3–10^4 per year, enabling
demographic studies of the full population.

## Appendix A — Observed TDE Demographics and Rates

Directly measured TDE rates remain uncertain because the
selection function is strongly biased. Current estimates
(MULTI-OBSERVATION SUPPORTED, order-of-magnitude):

- Per-galaxy TDE rate: roughly 10^-5 to 10^-4 per year for
  black holes in the ~10^6–10^7 M_sun range, i.e. a few
  events per 10^4–10^5 galaxies per year.
- The rate is expected to peak around M_BH ~ 10^6–10^7
  M_sun: below ~10^5 M_sun the tidal radius lies inside
  the Schwarzschild radius for solar-type stars (direct
  capture rather than disruption), and above ~10^8 M_sun
  the tidal radius exceeds the stellar radius only for
giant stars, suppressing the rate for main-sequence
  disruptions.
- Optical surveys (ASAS-SN, ZTF, ATLAS) now find TDEs at
a rate of several per year to ~a few tens per year across
  the full sky, depending on depth and cadence; the
  volumetric rate is of order 10^-7 to 10^-6 per Mpc^3
  per year (PRELIMINARY — still being converged by
  larger samples).

## Appendix B — Canonical TDE Case Studies

### B.1 ASASSN-14li (2014)

The first optically discovered TDE with a comprehensive
multi-wavelength follow-up campaign. Host: a post-starburst
galaxy at z ≈ 0.0206 (D ≈ 90 Mpc), with a weak AGN or
LINER-like nucleus. The optical/UV light curve rose over
~weeks and declined over ~months, consistent with fallback
of stellar debris onto a ~10^6 M_sun black hole. X-ray
emission (Swift, Chandra) showed thermal emission from a
compact accretion flow plus evidence for reprocessing.
Radio observations (EVLA, AMI) detected a delayed radio
flare months after disruption, interpreted as an
outflow-driven shock or a weak relativistic jet — one of
the first clear cases of late-time radio emission from a
non-jetted TDE (MULTI-OBSERVATION SUPPORTED).

### B.2 Swift J1644+57 (2011)

The archetypal jetted TDE. Detected by Swift-BAT as a
long gamma-ray trigger, then followed by Chandra and
radio observatories. At z ≈ 0.354 (D ≈ 1.9 Gpc), it
showed highly variable X-ray emission with a hard
spectrum and bright, compact radio emission indicating a
relativistic jet pointed close to our line of sight.
Swift J1644+57 demonstrated that TDEs can launch jets
with energies rivaling short GRBs, and that the TDE
population is heterogeneous: some events are
thermal/optical, some are X-ray dominated, and a small
fraction are jetted (MULTI-OBSERVATION SUPPORTED).

### B.3 AT2019dsg (2019)

A TDE in a star-forming galaxy at z ≈ 0.051. It was
identified as the likely counterpart of the high-energy
neutrino IC191001A by IceCube, making it one of the first
TDEs with a claimed multi-messenger association
(PRELIMINARY — the association is statistically suggestive
but not definitive). The event showed a bright optical
peak and a declining X-ray light curve, and its host
galaxy's star-formation history was used to argue for a
jetted or mildly relativistic outflow as the neutrino
production site (CONTESTED — alternative explanations
exist).

### B.4 ASASSN-15oi (2015)

A TDE in a quiescent galaxy at z ≈ 0.048. Its light
curve showed a fast rise and a prolonged decline with a
late-time flattening, interpreted as a transition from
fallback-powered to disk-powered emission. X-ray
observations revealed a delayed onset of soft X-rays,
consistent with the formation of an accretion disk after
an initial stream-circularization phase (OBSERVATIONALLY
INFERRED).

### B.5 iPTF16fnl (2016)

One of the fastest-evolving optical TDEs, with a rise
time of only ~days and a rapid decline. Its low
luminosity and short duration suggested disruption of a
lower-mass star or a smaller black hole (~10^5–10^6
M_sun). The event demonstrated that the TDE luminosity
function extends well below the canonical ~10^44 erg/s,
into the regime of "faint and fast" transients that are
easier to confuse with supernovae (MULTI-OBSERVATION
SUPPORTED).

## Appendix C — TDE Light-Curve Fitting in Practice

A typical TDE light-curve fit uses a parametric model with
three stages:

1. **Fallback phase.** L(t) ∝ t^{-5/3} after peak, with
   the peak time set by the circularization radius. The
   normalization depends on the disrupted star's mass and
   the black hole's mass and spin.
2. **Disk formation / reprocessing.** UV/optical emission
   may be reprocessed disk emission rather than direct
   fallback luminosity; the light curve can be flatter than
   t^{-5/3} at late times.
3. **Jet contribution.** For jetted events, a power-law
   component from the jet dominates early and fades as the
   jet decelerates.

In practice, fits are done in multiple bands simultaneously
with a blackbody or multi-temperature disk model, because
the temperature evolution (cooling from ~10^5 K to ~10^4 K)
is as diagnostic as the flux evolution. The MOSFiT and
TDEFit codes are commonly used for this purpose; both are
open-source and implement the fallback + reprocessing
formalism with MCMC parameter estimation.

## Appendix D — Open Questions in TDE Physics

- **What sets the circularization timescale?** Stream
  collisions, disk winds, and magnetic stresses all play
  roles; the observed diversity of rise times suggests a
  wide range of circularization efficiencies.
- **Why do some TDEs launch jets and others do not?** The
  conditions for jet production (black hole spin, magnetic
  flux, accretion rate) are not yet constrained by the
  observed population.
- **What is the role of the host galaxy?** TDE rates and
  properties correlate with galaxy type, bulge mass, and
  star-formation history in ways that are not fully
  understood.
- **Can TDEs be used as standard candles?** The fallback
  rate and peak luminosity depend on M_BH and stellar
  properties, but the scatter is large; TDEs are not yet
  precision distance indicators.

## Appendix E — TDE Demographics and Host Galaxies

TDEs are found preferentially in certain galaxy types:
post-starburst (E+A) galaxies are over-represented
relative to their space density, suggesting that recent
star formation may enhance TDE rates (possibly through
increased black hole feeding or stellar density in the
nucleus). Star-forming galaxies also host TDEs, while
quiescent ellipticals show lower rates. The host-galaxy
properties correlate with the TDE luminosity and
spectral evolution, providing clues about the disrupted
star's properties and the accretion flow geometry.

The black hole mass distribution of TDE hosts peaks
around ~10^6–10^7 M_sun, consistent with the theoretical
expectation that this is the range where tidal disruption
of main-sequence stars is most efficient. Lower-mass
black holes produce fainter, faster-evolving events;
higher-mass black holes produce brighter, longer-lived
events but are rarer.
## 24. Bibliography

### Review articles and books

- Stone, N. C., & Metzger, B. D. 2016, "Hydrodynamic
  simulations of tidal disruption events," MNRAS,
  455, 859.
- Alexander, K. D. 2020, "Tidal disruption events: a
  review of observations and theory," Frontiers in
  Astronomy and Space Sciences, 7, 15.
- van Velzen, S. 2020, "Tidal disruption events: a
  review," A&ARv, 28, 7.
- Guillochon, J. 2016, "Tidal disruption events," in
  'Tidal Disruption Events in Galaxies', Springer.
- Komossa, S. 2015, "Tidal disruption of stars by
  supermassive black holes: observable manifestations
  and physical implications," J. High Energy Astrophys.,
  7, 148.
- Saxton, C. J., et al. 2021, "Tidal disruption events:
  the Swift view," A&ARv, 29, 3.

### Original papers

- Hills, J. G. 1975, "Possible power source for
  Seyfert galaxies and QSOs," Nature, 254, 295.
- Rees, M. J. 1988, "Tidal disruption of stars by
  black holes of 10^6–10^8 solar masses in nearby
  galaxies," Nature, 333, 523.
- van Velzen, S., et al. 2011, "Flares from the tidal
  disruption of stars by supermassive black holes,"
  ApJ, 741, 73.
- Holoien, T. W.-S., et al. 2016, "The tidal disruption
  event ASASSN-14li," MNRAS, 455, 2918.
- Gezari, S., et al. 2012, "An ultraviolet-to-optical
  flare from the tidal disruption of a star by a massive
  black hole," Nature, 485, 217.
- Cenko, S. B., et al. 2012, "Swift J1644+57: multi-
  wavelength observations of a relativistic tidal
  disruption flare," ApJ, 753, 77.
- Cendes, Y., et al. 2021, "The radio properties of a
  jetted tidal disruption event candidate, AT 2019dsg,"
  ApJ, 908, 43.
- Stein, R., et al. 2020, "Tidal disruption events
  sample from ZTF," ApJ, 904, 66.
- Yao, Y., et al. 2023, "A population of X-ray
  selected TDE candidates," ApJ, 942, 88.

### Catalogues and data releases

- ZTF transient alert stream.
- ASAS-SN supernova and transient catalog.
- Pan-STARRS1 transient catalog.
- LSST/Rubin transient alert stream (starting 2025).
- Swift XRT light curves (https://www.swift.ac.uk).

## 25. Glossary

- **Tidal disruption event (TDE):** flare from a star
  tidally disrupted by a supermassive black hole.
- **Fallback accretion:** return of stellar debris to
  pericenter on Keplerian orbits.
- **Roche limit:** distance within which tidal forces
  exceed self-gravity.
- **Super-Eddington accretion:** accretion rate
  exceeding the Eddington limit.
- **Jetted TDE:** TDE with a relativistic jet.
- **Partial disruption:** only part of the star is
  tidally disrupted.
- **Spaghettification:** stretching of an object by
  tidal forces.
- **Eddington luminosity:** maximum luminosity for
  spherically symmetric accretion.
- **t^(-5/3) decline:** characteristic fallback-rate
  power law for full disruptions.
- **Black-hole occupation fraction:** fraction of
  galaxies hosting supermassive black holes.

## 26. Equation and Symbol Index

- R_t ≈ R_* (M_BH/M_*)^(1/3) — tidal disruption radius.
- F_tidal ≈ 2 G M_BH M_* R_* / r³ — tidal force.
- Ṁ_fb(t) ≈ (M_*/t_0) (t/t_0)^(-5/3) — fallback rate.
- t_0 = (R_t³/GM_BH)^(1/2) — orbital timescale at R_t.
- L_Edd = 4π G M_BH m_p c / σ_T — Eddington luminosity.
- L ≈ η Ṁ_fb c² — accretion luminosity.

## 27. Suggested Further Study

- Read van Velzen (2020, A&ARv) for a comprehensive
  review.
- Study Alexander (2020, Frontiers) for observations
  and theory.
- Analyze ZTF/ASAS-SN light curves of TDEs.
- Compare with `supernova_transients.md` for supernova
  physics and `agn_variability.md` for AGN variability.
- Cross-reference with `optical_transient_surveys.md`
  for survey methods and `real_time_alert_systems.md`
  for alert brokers.

## 28. Open problems and the path forward

Several questions about TDEs remain unresolved. The most basic is
the demographics of the disrupted stars: current samples are biased
toward main-sequence stars because their disruption produces the
brightest, most easily detected flares, while disruptions of white
dwarfs, giants, and stripped stars may be underrepresented or
misclassified. Whether the observed TDE rate is consistent with
theoretical predictions depends sensitively on the occupation
fraction of black holes in low-mass galaxies, the efficiency of
loss-cone repopulation, and the fraction of disruptions that
produce observable emission rather than failing to circularize.

A second open problem is the diversity of TDE emission properties.
The canonical picture — a thermal flare peaking in the UV/optical
and declining as t^(-5/3) — describes only a subset of events.
A growing population of TDEs shows X-ray emission without strong
optical counterparts ("X-ray bright" TDEs), optical emission
without X-rays ("optically bright" TDEs), and intermediate cases.
This diversity likely reflects differences in viewing angle,
black-hole spin, stellar type, and the physics of circularization
and outflow, but the mapping between these parameters and the
observed phenomenology is not yet established [CONTESTED].

The role of TDEs in black-hole growth and galaxy evolution is
another frontier. If TDEs contribute significantly to the growth
of low-mass black holes, they may be the dominant channel for
building the seeds of supermassive black holes in dwarf galaxies.
The metal enrichment of galactic nuclei by TDE outflows may also
contribute to the observed chemical abundances. The next generation
of surveys — LSST, which will detect hundreds to thousands of TDEs
per year, and next-generation X-ray and radio facilities — will
transform TDEs from rare events into a statistical population,
enabling precise measurements of the black-hole occupation fraction,
the disruption rate, and the demographics of emission properties
that will resolve these questions.

