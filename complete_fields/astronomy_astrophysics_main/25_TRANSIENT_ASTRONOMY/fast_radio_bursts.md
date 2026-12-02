---
domain_id: AA-25-433
title: Fast Radio Bursts
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/fast_radio_bursts.md
document_type: document
last_reviewed: 2026-11-24
---

# Fast Radio Bursts

## Abstract

Fast radio bursts (FRBs) are millisecond-duration pulses of
radio emission with dispersion measures far exceeding the
Galactic contribution, indicating extragalactic origins
at cosmological distances. Since the discovery of the
"Lorimer burst" in 2007, over 1,000 FRBs have been
detected by surveys such as Parkes, Arecibo (PALFA),
CHIME/FRB, ASKAP, FAST, and MeerKAT. A small fraction
(~3–5%) are repeaters, including the prototypical
FRB 121102, localized to a dwarf galaxy at z = 0.193.
The FRB field connects to magnetar bursts (SGR 1935+2154
produced an FRB-like event in 2020), plasma physics,
and cosmology (FRBs probe the missing baryons, IGM
magnetization, and possibly the Hubble constant).
Despite a decade of discovery, the progenitor population
remains unidentified: magnetars, neutron star mergers,litzars, and exotic mechanisms compete. This treatise
covers the observational phenomenology, detection
methods, host galaxies, propagation effects,
energy scales, progenitor models, and the role of FRBs
as cosmological probes.

**Keywords:** fast radio bursts, FRB, dispersion measure,
repeaters, one-offs, magnetars, SGR 1935+2154, CHIME/FRB,
ASKAP, FRB 121102, FRB 180916, host galaxies, IGM,
cosmology, coherent radio emission, plasma lensing

## 1. Definition and Scope

A fast radio burst is a transient radio pulse lasting
~0.1–10 ms (some up to ~100 ms) with flux densities of
~0.01–100 Jy at GHz frequencies, characterized by:

- **Millisecond duration** — intrinsic widths ~0.1–10 ms,
  broadened by scattering.
- **High dispersion measure (DM)** — DM >> Galactic
  contribution, indicating extragalactic origin;
  observed DMs range ~100–3500 pc cm^-3.
- **Broadband radio emission** — detected from ~100 MHz
  (LOFAR, MWA) to ~8 GHz (GBT).
- **High brightness temperature** — ~10^35–10^41 K;
  requires coherent emission.
- **Polarization** — high linear polarization fractions,
  Faraday rotation measures up to ~10^5 rad m^-2 for
  some sources.
- **Repeating vs. one-off** — ~3–5% show repeated bursts;
  the rest appear one-off (may be repeaters below
detection threshold).

FRBs are distinct from pulsars (periodic), giant pulses
(Crab), and radio supernovae (days-weeks); their
duration and DM place them in a unique class.

## 2. Historical Origins

- **1998–2001** — Lorimer et al. discover two bursts
  toward the Magellanic Clouds in archival Parkes data;
  DM suggests extragalactic origin but not confirmed
  as FRBs.
- **2007** — Lorimer et al. discover the "Lorimer burst"
  (FRB 010724): 30-Jy, 5-ms pulse at z ~ 0.3 inferred
  from DM; widely cited as the first FRB but published
  as a conference proceeding (arXiv).
- **2012–2013** — Thornton et al. (Parkes) report four
  new FRBs; establish FRBs as a new class; "High Galactic
  latitude pulsar survey" finds them.
- **2014** — FRB 121102 discovered by Schinzel et al.
  in PALFA data; later shown to repeat.
- **2015** — Spitler et al. show FRB 121102 repeats;
  first repeater; challenges cataclysmic progenitor
  models.
- **2016** — Keane et al. claim FRB 150418 associated
  with an elliptical galaxy at z = 0.492; later shown
  to be coincidental (probable AGN flare).
- **2017** — CHIME/FRB begins operations; discovers
  hundreds of FRBs in first year.
- **2018** — CHIME/FRB catalogs; repeating FRB 180916
  discovered (periodicity ~16.35 days).
- **2019** — ASKAP localizes FRB 180924 to a massive
  spiral galaxy at z = 0.321; first precise host ID
  for a one-off FRB.
- **2020** — CHIME/FRB detects FRB 200428 from SGR
  1935+2154 (galactic magnetar); first FRB-like event
  from a known source.
- **2020–2023** — ASKAP, MeerKAT, FAST, DSA-110
  localize dozens of FRBs to hosts spanning dwarf to
  massive galaxies; repeating and one-off populations
  characterized.

## 3. Development of Understanding

- **Extragalactic origin:** DM excess over Galactic
  models requires extragalactic plasma; cosmological
  distances implied by redshift for localized sources.
- **Energetics:** isotropic-equivalent energies ~10^38–
  10^42 erg; if beamed, lower by ~10^3–10^5; comparable
  to supernovae and GRBs but in ms radio pulses.
- **Coherent emission:** brightness temperatures >10^35 K
  require coherent plasma processes (maser, bunching,
  curvature radiation) — not synchrotron or thermal.
- **Repeating vs. one-off:** repeaters may be a distinct
  population (young magnetars) while one-offs are older
  magnetars or cataclysmic events (mergers); or all are
  repeaters with varying activity cycles.
- **Host galaxies:** repeaters found in dwarf galaxies
  (FRB 121102 host: low-mass, low-metallicity, high
  star formation); one-offs in massive spirals and
  ellipticals; suggests multiple progenitor channels.
- **Propagation effects:** scattering, scintillation,
  plasma lensing, and Faraday rotation probe the IGM,
  host galaxy, and local environment.
- **Magnetar connection:** SGR 1935+2154 produced an
  FRB-like burst (FRB 200428) with similar properties;
  magnetar bursts can power some FRBs, but whether all
  FRBs are magnetars is unresolved.
- **Cosmological probes:** FRB DM–redshift relation
  probes the IGM baryon density, reionization, and
  possibly H0.

## 4. Fundamental Physical Principles

1. **Coherent radio emission** — brightness temperature
   T_B = S_ν c² / (2k ν² Ω) exceeds ~10^35 K for FRBs;
   exceeds the ~10^12 K limit for incoherent synchrotron;
   requires coherent processes: curvature radiation
   bunching, plasma maser, or antenna-like mechanisms.
2. **Dispersion** — cold plasma delays low frequencies:
   Δt = 4.15×10^3 DM (ν_lo^-2 − ν_hi^-2) ms; DM measures
   ∫ n_e dl along the line of sight.
3. **Scattering** — multipath propagation through turbulent
   plasma broadens pulses; τ_sc ∝ DM^α ν^-β with α ~ 2,
   β ~ 4 (Kolmogorov turbulence); can exceed intrinsic
   width.
4. **Scintillation** — diffractive and refractive
   scintillation from plasma turbulence modulate flux;
   used to probe source sizes and ISM.
5. **Faraday rotation** — magnetized plasma rotates
   polarization; RM = 0.81 ∫ n_e B_∥ dl; FRB RMs range
   ~10–10^5 rad m^-2, far exceeding pulsars.
6. **Cosmological distance** — DM_cosmic = DM_obs −
   DM_MW − DM_host − DM_IGM; DM–z relation probes IGM
   baryons and reionization.
7. **Energy budget** — isotropic energy E_iso = 4πd_L²
   F_ν Δν; observed ~10^38–10^42 erg; with beaming
   correction ~10^35–10^39 erg.

## 5. Mathematical Foundations

### 5.1 Dispersion delay

The group velocity of radio waves in cold plasma:

v_g = c √(1 − ν_p²/ν²) ≈ c (1 − ν_p²/(2ν²))

where ν_p = 8980 √(n_e) Hz is the plasma frequency.
The delay relative to infinite frequency:

Δt = (e²/2π m_e c) DM ν^-2 ≈ 4.15×10^3 DM ν_MHz^-2 ms

where DM = ∫ n_e dl in pc cm^-3. **Worked example:**
For DM = 1000 pc cm^-3 at ν = 1.4 GHz (1400 MHz):
Δt = 4.15×10^3 · 1000 · (1400^-2) ≈ 2.1 s — the pulse
at 1.4 GHz arrives ~2 s after the highest frequency.
This requires coherent dedispersion across the band.
[EXPERIMENTALLY ESTABLISHED]

### 5.2 DM–redshift relation

The cosmological contribution to DM:

DM_cosmic = ∫_0^z (1+z') f_IGM(z') (ρ_b(z')/m_p) X_e(z') dl/dz' dz'

where f_IGM ~ 0.8–0.9 is the fraction of baryons in the
IGM, X_e is the ionization fraction, and dl/dz is the
comoving line element. Approximately:

DM_cosmic ≈ 850–1200 z pc cm^-3 (for z < 3, ionized IGM)

**Worked example:** FRB 121102 at z = 0.193 has
DM_obs = 557 pc cm^-3; DM_MW ~ 180; DM_host ~ 100–200;
DM_IGM ~ 100–150 → DM_cosmic ~ 100–150 pc cm^-3,
consistent with z ~ 0.1–0.2. [OBSERVATIONALLY INFERRED;
model-dependent]

### 5.3 Scattering timescale

For Kolmogorov turbulence:

τ_sc ≈ 10^-4 (DM/100)^2 (ν/GHz)^-4.4 s (empirical)

**Worked example:** DM = 1000 at 1 GHz → τ_sc ~
10^-4 · 100 · 10^-4.4 · (corrections) ~ ms scale,
comparable to intrinsic width — scattering can dominate.
[OBSERVATIONALLY INFERRED; empirical relation]

### 5.4 Energy and luminosity

Isotropic-equivalent energy:

E_iso = 4π d_L² ∫ S_ν dν Δt

**Worked example:** FRB 180916 at z = 0.034, d_L ~ 150 Mpc;
fluence ~5 Jy ms at 600 MHz → E_iso ~ 4π(4.6×10^26 cm)²
· 5×10^-3 Jy·s·6×10^8 Hz ~ 10^40 erg. [DIRECTLY
OBSERVED; order-of-magnitude]

### 5.5 Rotation measure

RM = 0.81 ∫ n_e B_∥ dl rad m^-2

where n_e in cm^-3, B_∥ in μG, dl in pc. For FRBs,
RM_obs ~ 10–10^5 rad m^-2; the host + IGM contribution
is RM_host + RM_IGM + RM_MW. Extreme RMs (e.g., FRB
121102 ~ 10^5 rad m^-2 at times) suggest dense,
magnetized local environments (supernova remnants,
H II regions, or magnetar wind nebulae).

## 6. Physical Mechanisms

- **Magnetar giant flares / bursts:** magnetar
  crustal fractures or magnetospheric reconnection
  produce coherent radio pulses; SGR 1935+2154 event
  supports this for at least some FRBs.
- **Neutron star mergers:** BNS/NS-BH mergers could
  produce FRBs via magnetar formation or relativistic
  outflows; no confirmed FRB-GW coincidence yet.
- **Blitzars / supramassive neutron star collapse:**
  delayed collapse to black hole releases magnetic
  energy as coherent radio pulse.
- **Young pulsar giant pulses:** some FRBs may be
  extreme giant pulses from young pulsars.
- **Plasma processes:** maser emission in relativistic
  shocks, two-stream instability, curvature radiation
  bunching.
- **Binary interactions:** neutron star–white dwarf or
  NS–NS interactions.
- **Exotic mechanisms:** cosmic strings, Q-balls,
  axion stars — speculative.

## 7. Classification Systems

### 7.1 By repetition

- **Repeaters** — multiple bursts detected; ~30+
  known; FRB 121102 (~300+ bursts), FRB 180916,
  FRB 190520, FRB 20180916B, FRB 20220912A.
- **One-offs / apparent non-repeaters** — single
  detected burst; ~95% of population; may include
  repeaters below detection threshold or truly
  cataclysmic sources.
- **Periodic repeaters** — FRB 180916 shows 16.35-day
  activity period; FRB 121102 ~157-day periodicity
  (possible orbital modulation).

### 7.2 By host galaxy

- **Dwarf galaxy hosts** — FRB 121102 (z = 0.193,
  low-mass, low-metallicity, high SFR); suggests
  young magnetar progenitors.
- **Massive spiral hosts** — FRB 180924 (z = 0.321),
  FRB 190608 (z = 0.117), FRB 20190520B (z = 0.241).
- **Elliptical / quiescent hosts** — some ASKAP
  localizations; challenges young-progenitor models.
- **Globular cluster candidates** — FRB 20200120E
  localized to M81 globular cluster (z = 0.0008);
  old stellar population.
- **Intergalactic / halo** — FRB 20200120E and some
  ASKAP sources appear offset from hosts; may be
  halo populations.

### 7.3 By spectral properties

- **Broadband vs. band-limited** — some FRBs show
  narrow-band emission; CHIME detects ~400–800 MHz;
  GBT detects up to 8 GHz.
- **High vs. low RM** — RM distribution bimodal?
  Some repeaters have extreme RMs.
- **Scattering-dominated vs. clean** — some show
  multi-path scattering; others are intrinsically
  narrow.

## 8. Observational Evidence

- **CHIME/FRB Catalog 1** — 536 FRBs in first year
  (2021); establishes population properties; ~18
  repeaters.
- **ASKAP CRAFT survey** — arcsecond localization;
  FRB 180924 host ID; FRB 181112 offset from host.
- **DSA-110** — 10-dish array; FRB 20220912A
  localization to ~0.01″ precision.
- **FAST** — high sensitivity; detects faint FRBs;
  repeating FRB populations.
- **Parkes** — original discoveries; FRB 010724,
  Thornton et al.
- **Arecibo PALFA** — FRB 121102 discovery; high-DM
  sensitivity.
- **LOFAR/MWA** — low-frequency FRBs (FRB 121102
  detected at 110–190 MHz; FRB 180916 at ~110 MHz).
- **Host identifications** — ~50+ FRBs with host
  galaxies; redshifts z ~ 0.03–1.0+.
- **Multi-wavelength follow-up** — no confirmed
  optical/X-ray/gamma-ray counterpart except SGR
  1935+2154 (FRB 200428) and possibly FRB 190520
  (persistent radio source).
- **Persistent radio sources** — FRB 121102 has a
  persistent radio source offset ~40 pc; FRB 190520
  has one too; suggests young supernova remnants or
  plerions.

## 9. Experimental Methods and Instrumentation

- **Search pipelines:** incoherent dedispersion +
  matched filtering (HEIMDALL, PRESTO, transient
  detection software); GPU-accelerated for real-time
  (CHIME/FRB, DSA).
- **Interferometric localization:** ASKAP, DSA-110,
  MeerKAT, uGMRT, EVN; arcsecond to milliarcsecond
  positions for host ID.
- **Multi-frequency campaigns:** simultaneous
  observations across radio bands probe spectral
  evolution, scattering, and plasma effects.
- **Polarimetry:** full-Stokes to measure RM, linear
  polarization, circular polarization.
- **Real-time alert systems:** CHIME/FRB VOEvent,
  ASKAP transient detection, DSA triggers; rapid
  follow-up for host ID and multi-wavelength.
- **Statistical analyses:** DM distributions,
  fluence distributions, repeater rates, periodicity
  searches.

## 10. Theoretical Models

- **Magnetar models:** bursts from magnetar
  magnetospheres; giant flares produce coherent
  radio pulses; repeating FRBs = active magnetars;
  one-offs = aged/dormant magnetars.
- **Merger models:** BNS mergers produce FRBs via
  magnetar formation or relativistic ejecta;
  predicts FRB-GW coincidences.
- **Blitzar models:** supramassive NS collapse to BH;
  releases magnetic energy as FRB.
- **Young pulsar giant pulses:** extreme Crab-like
  giant pulses from young pulsars.
- **Binary interaction models:** NS–WD or NS–NS
  interactions.
- **Exotic:** cosmic strings, Q-balls, axion stars,
  dark matter interactions — speculative.
- **Emission mechanisms:** curvature radiation
  bunching, plasma maser, coherent synchrotron,
  antenna mechanisms.

## 11. Important Discoveries

- **FRB 010724 (Lorimer burst, 2007):** first FRB;
  established the class.
- **FRB 121102 (2012/2015):** first repeater;
  host = dwarf galaxy at z = 0.193; persistent
  radio source.
- **CHIME/FRB Catalog 1 (2021):** 536 FRBs;
  population statistics.
- **FRB 180916 (2018):** periodic repeater (16.35
  days); challenges cataclysmic models.
- **FRB 180924 (2019):** ASKAP localization;
  massive spiral host; first precise one-off host.
- **FRB 200428 (2020):** SGR 1935+2154; first
  FRB-like event from known source; magnetar
  connection.
- **FRB 20200120E (2021):** M81 globular cluster;
  old stellar population; challenges young
  progenitor models.
- **FRB 20220912A (2023):** DSA-110; nearby (z =
  0.077) active repeater; extremely active.
- **FRB host diversity:** hosts span dwarf to
  massive ellipticals; no single progenitor class
  fits all.
- **Periodic activity:** FRB 121102 ~157-day
  periodicity; FRB 180916 16.35-day period;
  suggests orbital modulation or precession.

## 12. Major Scientific Contributors

- **Duncan Lorimer** — discovered Lorimer burst;
  co-led FRB field.
- **Maura McLaughlin** — PALFA FRB searches;
  repeaters.
- **Victoria Kaspi** — magnetar–FRB connection;
  SGR 1935+2154.
- **Shri Kulkarni** — FRB science; host IDs.
- **Keith Bannister** — ASKAP CRAFT; FRB 180924
  localization.
- **Kiyoshi Masui** — CHIME/FRB; FRB catalogs.
- **Vishal Gajjar, Cherry Ng** — CHIME/FRB
  discoveries.
- **Bing Zhang** — FRB theory; progenitor models.
- **Evan Keane** — FRB surveys; localization.
- **Jason Hessels** — ASKAP; FRB host IDs;
  persistent sources.

## 13. Important Objects and Systems

- **FRB 121102** — first repeater; host = dwarf
  galaxy (z = 0.193); persistent radio source;
  ~300+ bursts; RM ~10^5 rad m^-2.
- **FRB 180916** — periodic repeater (16.35-day
  activity cycle); host = massive spiral (z = 0.034).
- **FRB 180924** — ASKAP one-off; host = massive
  spiral (z = 0.321).
- **FRB 190520** — repeater; persistent radio
  source; host = dwarf galaxy (z = 0.241).
- **FRB 20190520B** — repeater; dwarf host; high RM.
- **FRB 20200120E** — M81 globular cluster; z =
  0.0008; nearby; old stellar population.
- **FRB 20220912A** — nearby repeater (z = 0.077);
  very active; DSA-110 localization.
- **SGR 1935+2154** — galactic magnetar; produced
  FRB 200428.
- **FRB 131104** — possible FRB–GRB association
  (contested).
- **FRB 150418** — claimed optical counterpart;
  later debunked.

## 14. Representative Case Studies

### 14.1 FRB 121102 (prototypical repeater)

Discovered in PALFA data (2012), shown to repeat
(2015). Host = dwarf galaxy at z = 0.193; offset
~40 pc from host center; persistent radio source
nearby. Bursts show ~157-day periodicity (possible
orbital modulation) and highly variable RM (~10^4–
10^5 rad m^-2), suggesting a magnetized environment
(SNR, plerion, or magnetar wind nebula). Detected at
110 MHz to 8 GHz; scattering varies between bursts;
energy ~10^38–10^40 erg. The source remains the
best-studied FRB and anchors magnetar models.

### 14.2 FRB 200428 / SGR 1935+2154

In April 2020, CHIME/FRB and STARE2 detected an
FRB-like burst from the galactic magnetar SGR
1935+2154 (distance ~10 kpc). The burst had
millisecond duration, high brightness temperature,
and DM consistent with the Galactic contribution.
Simultaneous X-ray burst observed by NICER, INTEGRAL,
HXMT. This is the first FRB-like event from a known
source and strongly supports magnetar progenitors
for at least some FRBs. However, the burst energy
(~10^34 erg isotropic) is ~10^3–10^5× lower than
extragalactic FRBs, raising questions about whether
all FRBs are magnetar bursts or if SGR 1935+2154 is
unusual.

### 14.3 FRB 180916.J0158+65 (periodic repeater)

CHIME/FRB discovered a repeating FRB with bursts
clustered in ~4-day windows every ~16.35 days.
The periodicity suggests orbital modulation (binary
companion) or precession. Host = massive spiral at
z = 0.034; localized by EVN to ~10 mas; offset from
host center. The periodicity challenges pure
magnetar models and suggests a binary or precessing
system.

### 14.4 FRB 20200120E (globular cluster FRB)

Detected by CHIME/FRB; localized to a globular
cluster in M81 (z = 0.0008). The globular cluster
has an old stellar population (~10 Gyr), ruling out
young magnetar progenitors. Suggests FRBs can arise
from old neutron stars, possibly via accretion-
induced collapse or exotic channels; or that the
localization is coincidental (cluster contains a
background galaxy).

## 15. Current Research

- **Progenitor identification:** magnetar vs. merger
  vs. exotic; SGR 1935+2154 supports magnetars for
  some; but host diversity suggests multiple
  channels.
- **Repeater vs. one-off dichotomy:** are they
  distinct populations or the same with varying
  activity? Periodic repeaters suggest binary or
  precession.
- **Host galaxy evolution:** FRB hosts span dwarf
  to elliptical; metallicity, star formation, and
  stellar age distributions constrain progenitors.
- **FRB–GW coincidences:** searching for FRB
  counterparts to BNS mergers; none confirmed yet;
  future LIGO/Virgo/KAGRA + CHIME/ASKAP/DSA
  campaigns.
- **IGM probes:** DM–z relation for baryon census;
  FRBs as cosmological standard candles?
- **Periodic activity:** FRB 121102, 180916;
  searching for more periodic repeaters.
- **Low-frequency FRBs:** LOFAR/MWA detect FRBs at
  <200 MHz; spectral turnover and scattering.
- **Machine learning:** automated FRB classification,
  repeater identification, host matching.

## 16. Competing Theories

- **Magnetar origin:** supported by SGR 1935+2154;
  explains coherent emission and high RM; but host
  diversity and energy range challenge universal
  applicability.
- **Merger origin:** predicts FRB–GW coincidences;
  no confirmed events yet; may explain one-offs.
- **Young pulsar giant pulses:** some FRBs may be
  extreme giant pulses; but energy and repetition
  patterns differ.
- **Blitzar/cataclysmic:** supramassive NS collapse;
  predicts one-offs; but repeaters contradict.
- **Binary interaction:** NS–WD or NS–NS; periodic
  repeaters support this.
- **Exotic:** cosmic strings, dark matter; speculative.
- **Multiple populations:** likely that FRBs have
  multiple progenitor channels; repeaters and
  one-offs may differ.

## 17. Uncertainties and Observational Limitations

- **Progenitor unknown:** no definitive identification;
  magnetars supported but not proven for all.
- **Repeater fraction:** ~3–5% confirmed; true
  fraction unknown; many "one-offs" may repeat below
  detection threshold.
- **Host identification:** ~50/1000+ localized;
  selection biases toward bright, nearby hosts.
- **DM decomposition:** separating DM_MW, DM_host,
  DM_IGM is model-dependent; host DM uncertain.
- **Emission mechanism:** coherent process unidentified.
- **Distance uncertainties:** only ~10% have
  spectroscopic z; photometric z for others.
- **Scattering and scintillation:** propagation
  effects complicate intrinsic property inference.
- **Energy calibration:** fluence measurements
  uncertain; bandwidth and time resolution effects.
- **Polarization calibration:** RM measurements
  depend on instrumental polarization.

## 18. Unsolved Problems

- What is the progenitor of FRBs? Single or multiple
  populations?
- What is the coherent emission mechanism?
- Are repeaters and one-offs the same population?
- What causes the periodic activity in some repeaters?
- How do FRBs probe the IGM and reionization?
- Are there FRB–GW coincidences?
- What is the role of the persistent radio sources
  near some FRBs?
- Do FRBs trace star formation, old stellar
  populations, or both?
- Can FRBs measure H0 independently?
- What is the high-energy (gamma-ray/X-ray)
  counterpart emission?

## 19. Interdisciplinary Relationships

- **Magnetars and neutron stars:** SGR 1935+2154
  connection; magnetar bursts (15_COMPACT_OBJECTS).
- **Gravitational waves:** FRB–GW coincidences for
  BNS mergers (24_GRAVITATIONAL_WAVES).
- **Plasma physics:** coherent emission, propagation
  effects (05_PHYSICAL_FOUNDATIONS).
- **Cosmology:** DM–z as IGM probe; H0 measurement
  (20_COSMOLOGY).
- **Radio astronomy:** FRB detection and localization
  techniques (07_OBSERVATIONAL_ASTRONOMY).
- **Time-domain astronomy:** real-time alerts and
  follow-up (445_real_time_alert_systems).
- **Galaxy evolution:** FRB hosts and stellar
  populations (18_GALAXIES).

## 20. Future Research Directions

- **CHIME/FRB outriggers:** expansion to ~10 km
  baselines; arcsecond localization for hundreds
  of FRBs.
- **DSA-110 and DSA-2000:** high-precision
  localization; host IDs for nearby FRBs.
- **SKA:** will detect ~10^4–10^5 FRBs/year;
  revolutionize statistics; enable population
  studies.
- **FAST:** high sensitivity for faint FRBs;
  repeating population.
- **Multi-messenger:** LIGO/Virgo/KAGRA +
  CHIME/ASKAP/DSA for FRB–GW coincidences.
- **Low-frequency:** LOFAR, MWA, SKA-low for
  spectral turnover and scattering.
- **Host galaxy surveys:** JWST, ELT, Roman for
  host stellar populations.
- **Theoretical:** magnetar burst models,
  coherent emission mechanisms.

## 21. Comprehensive Synthesis

Fast radio bursts are millisecond radio pulses of
extragalactic origin, discovered in 2007 and now
numbering over 1,000. They span a wide range of
hosts, energies, and repetition behaviors, suggesting
either multiple progenitor populations or a single
population with complex activity cycles. The SGR
1935+2154 event provides the first direct link to
magnetars, but whether all FRBs are magnetar bursts
remains unresolved. FRBs serve as probes of the IGM,
reionization, and possibly cosmological parameters.
The field is rapidly evolving with CHIME/FRB, ASKAP,
DSA, and FAST producing hundreds of detections;
the SKA era will transform FRB statistics. The
progenitor question — magnetars, mergers, or exotic
sources — remains one of the most exciting open
problems in time-domain astrophysics.

## Appendix A — The FRB Population in Numbers

As of the CHIME/FRB catalog era, the detected FRB population
numbers in the low thousands, with a few hundred confirmed
repeaters and the rest apparently non-repeating (or repeating
below detection threshold). Key demographic facts
(MULTI-OBSERVATION SUPPORTED, order-of-magnitude):

- **Dispersion measures (DM):** observed DMs range from
  ~100 to ~2600 pc cm^-3, far exceeding the Galactic
  contribution along most lines of sight, implying
  extragalactic origins. The excess DM is interpreted as
  the intergalactic medium plus host-galaxy contribution.
- **Fluences:** typical burst fluences are ~1–100 Jy ms,
  corresponding to isotropic energies of ~10^38–10^42 erg
  at cosmological distances — comparable to or exceeding
  the total radio energy output of the Sun over its
  lifetime, released in milliseconds.
- **Repeater fraction:** roughly 3–5% of detected FRBs are
  confirmed repeaters, but the true fraction is likely
  higher because repeating sources are easier to detect
  and confirm. Some "non-repeaters" may simply have long
  recurrence times.
- **Host galaxies:** localized FRBs are found in a diverse
  range of hosts — star-forming dwarfs, massive spirals,
  elliptical galaxies, and even a globular cluster (FRB
  20200120E in M81). This diversity argues against a
  single progenitor channel tied to a specific galaxy type.

## Appendix B — Canonical FRB Case Studies

### B.1 FRB 121102 (the first repeater)

Detected by Arecibo in 2012, FRB 121102 was the first
FRB found to repeat. It is localized to a dwarf star-
forming galaxy at z ≈ 0.19 (D ≈ 970 Mpc) and shows extreme
Faraday rotation (RM ~ 10^5 rad/m^2), indicating a dense,
magnetized local environment — likely a young magnetar or
a highly magnetized neutron star embedded in a supernova
remnant or H II region. The burst properties (high DM,
complex sub-burst structure, variable RM) make it the best
studied FRB and the strongest evidence for a magnetar
progenitor (MULTI-OBSERVATION SUPPORTED, though other
channels are not excluded).

### B.2 FRB 180916 (the first periodic repeater)

Discovered by CHIME/FRB, FRB 180916 shows a 16.35-day
activity cycle with a ~4-day active window. The periodicity
is stable over years of monitoring and is not obviously
tied to the orbital period of a binary system. Proposed
explanations include precession of a magnetar, orbital
modulation in a binary, or a periodically active emission
region. The source is localized to a spiral galaxy at
z ≈ 0.034 (D ≈ 150 Mpc) (MULTI-OBSERVATION SUPPORTED for
the periodicity; the physical origin is CONTESTED).

### B.3 FRB 180924 (the first localized non-repeater)

The first FRB localized to a host galaxy by interferometric
imaging (ASKAP). It lies in a massive, quiescent galaxy at
z ≈ 0.32 (D ≈ 1.7 Gpc), offset from the nucleus. The host
properties — old stellar population, low star formation —
argue against a young magnetar formed in a recent supernova
and suggest either an older magnetar or a different
progenitor channel entirely (CONTESTED).

### B.4 FRB 200428 / SGR 1935+2154

The first FRB detected from within the Milky Way, associated
with the Galactic magnetar SGR 1935+2154. Detected by
CHIME/FRB and STARE2 in April 2020, it showed a bright
radio burst simultaneous with an X-ray burst from the
magnetar. This event provided the first direct evidence
that at least some FRBs are produced by magnetar giant
flares — though it does not prove that all FRBs share this
origin (DIRECTLY OBSERVED for this event; the
extrapolation to the full population is PRELIMINARY).

### B.5 FRB 20200120E (the globular-cluster repeater)

A repeating FRB localized to a globular cluster in M81 at
distance ~3.6 Mpc — the closest known extragalactic FRB.
The globular-cluster environment implies an old stellar
population, ruling out young magnetars formed in recent
supernovae and pointing instead to either recycled pulsars,
accretion-induced collapse, or another channel that operates
in old stellar systems (CONTESTED — the progenitor is not
identified).

## Appendix C — FRB Detection Pipelines

FRB detection is a real-time signal-processing problem:

1. **Beamforming / incoherent dedispersion.** The raw
   voltage data are dedispersed across trial DMs, producing
   time series for each DM trial.
2. **Single-pulse search.** A matched-filter or boxcar
   search identifies pulses above a threshold S/N.
3. **RFI excision.** Radio frequency interference is the
   dominant contaminant; pipelines use spectral and
   temporal masks, plus machine-learned classifiers.
4. **Clustering and association.** Multiple detections of
   the same source are clustered to build up a burst
   catalog and identify repeaters.
5. **Localization.** Interferometric pipelines (ASKAP,
   DSA-110, MeerTRAP) provide arcsecond positions for
   host-galaxy identification; single-dish pipelines
   (CHIME) rely on statistical or multi-telescope
   localization.

The CHIME/FRB pipeline processes ~400–800 MHz of
bandwidth in real time and produces hundreds of burst
candidates per day; the false-positive rate is dominated
by RFI and requires aggressive filtering.

## Appendix D — Open Questions

- **What is the progenitor?** The diversity of host
  galaxies and the existence of both repeating and
  apparently non-repeating sources suggest either
  multiple progenitor channels or a single channel with
  a wide range of properties.
- **What is the emission mechanism?** Coherent curvature
  radiation, synchrotron maser, and Alfvén-wave mechanisms
  are all viable; the observed brightness temperatures
  (T_b ~ 10^35–10^37 K) require a coherent process.
- **What is the energy source?** The isotropic energies
  (~10^38–10^42 erg) are extreme; beaming reduces the
  true energy requirement but requires fine-tuned
  geometry.
- **Are all FRBs the same phenomenon?** The apparent
  bimodality between repeating and non-repeating sources,
  and the diversity of host properties, leaves open the
  possibility of multiple FRB classes.

## Appendix E — FRB Propagation Effects

FRB signals are modified by propagation through the
interstellar and intergalactic medium:

- **Dispersion:** lower frequencies arrive later; the
  excess DM measures the column density of free electrons
  along the line of sight.
- **Scattering:** multipath propagation broadens the
  pulse, with a characteristic frequency dependence
  (τ ∝ ν^{-4} for a Kolmogorov turbulence spectrum).
- **Faraday rotation:** the plane of polarization rotates
  by RM × λ^2; high RM values indicate strong magnetic
  fields in the host or intervening medium.
- **Scintillation:** diffractive and refractive
  scintillation cause flux variations on timescales of
  minutes to hours.

These effects are both a nuisance (they distort the
intrinsic burst properties) and a diagnostic (they probe
the intervening medium and the host galaxy's magnetic
field).

## 22. Bibliography

### Original papers

- Lorimer, D. R., Bailes, M., McLaughlin, M. A.,
  Narkevic, D. J., & Crawford, F. 2007, "A Bright
  Millisecond Radio Burst of Extragalactic Origin",
  Science, 318, 777.
- Thornton, D. et al. 2013, "A Population of Fast
  Radio Bursts at Cosmological Distances", Science,
  341, 53.
- Spitler, L. G. et al. 2016, "A Repeating Fast Radio
  Burst Source Localized to a Dwarf Galaxy", Nature,
  531, 202.
- Bannister, K. W. et al. 2019, "A Fast Radio Burst
  Localized to a Massive Galaxy at Cosmological
  Distance", Science, 365, 565.
- CHIME/FRB Collaboration 2021, "A CHIME Fast Radio
  Burst Discovery: CHIME/FRB Catalog 1", ApJS, 257,
  59.
- Bochenek, C. D. et al. 2020, "A Fast Radio Burst
  Associated with a Galactic Magnetar", Nature, 587,
  59. (FRB 200428)
- Andersen, B. C. et al. 2020, "A Bright Millisecond
  Radio Burst from the Direction of the Galactic
  Magnetar SGR 1935+2154", Nature, 587, 54.
- Pastor-Marazuela, I. et al. 2020, "Chromatic Periodic
  Activity Down to 120 MHz in a Fast Radio Burst",
  Nature, 583, 177. (FRB 180916)
- Marcote, B. et al. 2020, "A repeating fast radio
  burst source localized to a nearby spiral galaxy",
  Nature, 577, 190.
- Bhandari, S. et al. 2022, "Characterizing the
  Fast Radio Burst Host Galaxy Population", AJ, 163,
  69.

### Reviews

- Petroff, E., Hessels, J. W. T., & Lorimer, D. R.
  2022, "Fast Radio Bursts", A&ARv, 30, 2.
- Cordes, J. M. & Chatterjee, S. 2019, "Fast Radio
  Bursts: An Extragalactic Enigma", ARA&A, 57, 417.
- Zhang, B. 2020, "The Physical Mechanisms of Fast
  Radio Bursts", Nature, 587, 45.
- Keane, E. F. 2018, "The Disperser of Dispersion
  (Measures): Fast Radio Bursts", Nat. Rev. Phys.,
  1, 869.
- Ravi, V. 2019, "The Observational Properties of
  Fast Radio Bursts", Nat. Astron., 3, 928.

### Surveys and catalogs

- CHIME/FRB Collaboration 2021, Catalog 1.
- Bhandari, S. et al. 2022, ASKAP FRB sample.
- Fonseca, E. et al. 2020, CHIME/FRB Catalog 1
  detection statistics.
- Nimmo, K. et al. 2023, "CHIME/FRB Discovery of 25
  Repeating FRB Sources", ApJ, 947, 92.
- Bhardwaj, M. et al. 2023, "The First CHIME/FRB
  Baseband Catalog", ApJS, 267, 32.

[UNVERIFIED]: specific catalog paper citation details
should be verified against ADS before AUDITED status.

## 23. Glossary

- **DM** — dispersion measure; ∫ n_e dl, pc cm^-3.
- **DM_cosmic** — extragalactic DM component.
- **FRB** — fast radio burst.
- **Heights** — brightness temperature; coherent
  emission indicator.
- **One-off** — FRB detected once; may be non-repeater
  or below threshold.
- **Repeater** — FRB with multiple detected bursts.
- **RM** — rotation measure; Faraday rotation integral.
- **Scattering** — multipath propagation broadening.
- **Scintillation** — plasma-induced flux modulation.
- **SGR** — soft gamma repeater; magnetar subclass.

## 24. Equation and Symbol Index

- Δt = 4.15×10^3 DM ν_MHz^-2 ms — dispersion delay.
- DM_cosmic ≈ 850–1200 z pc cm^-3 — cosmological DM.
- τ_sc ∝ DM² ν^-4.4 — scattering timescale (empirical).
- E_iso = 4π d_L² ∫ S_ν dν Δt — isotropic energy.
- T_B = S_ν c²/(2kν²Ω) — brightness temperature.
- RM = 0.81 ∫ n_e B_∥ dl — rotation measure.
- ν_p = 8980 √n_e Hz — plasma frequency.

## 25. Suggested Further Study

- Read Petroff, Hessels & Lorimer (2022) for a
  comprehensive review.
- Explore the CHIME/FRB public data and catalogs.
- Study magnetar burst physics in Kaspi & Beloborodov
  reviews.
- Follow ASKAP CRAFT and DSA-110 publications.
- Read Cordes & Chatterjee (2019) for propagation
  physics.
- Cross-reference 432_pulsar_astronomy for coherent
  emission and 445_real_time_alert_systems for
  detection pipelines.

## 26. Open problems and the path to the FRB origin

Despite the rapid progress in FRB astronomy, several fundamental
questions remain unresolved. The most basic is the progenitor
population: the detection of FRB-like bursts from the Galactic
magnetar SGR 1935+2154 demonstrates that at least some FRBs are
produced by magnetars, but whether all FRBs share this origin, or
whether multiple progenitor channels contribute, is unknown. The
observed differences in burst properties — repetition rate,
fluence distribution, spectral structure, and host-galaxy
demographics — may reflect a diversity of progenitors or a
continuum of properties within a single population [CONTESTED].

The emission mechanism itself is also uncertain. The observed
brightness temperatures (~10³⁵ K) and nanosecond-duration
substructure require coherent emission processes — mechanisms
that amplify radiation through phase-coherent particle motion —
rather than the incoherent synchrotron or inverse-Compton
processes that dominate most other astrophysical transients.
Candidate mechanisms include curvature radiation from charged
particles streaming along magnetic field lines, coherent
gyrosynchrotron emission, and maser-like processes in the
magnetosphere or surrounding plasma. The detection of circular
polarization in some bursts and the frequency-dependent
polarization position angle swings observed in repeating FRBs
provide constraints on the emission geometry and the magnetic
field configuration, but no single mechanism has been definitively
identified [CONTESTED].

The propagation of FRBs through the intergalactic medium and the
host galaxy provides additional clues. The dispersion measures
(DMs) of FRBs exceed the Galactic contribution by factors of 2–10,
implying significant contributions from the intergalactic medium
and the host galaxy. The DM distribution is consistent with a
cosmological population of sources distributed over redshifts
z ~ 0.1–1, and the observed DM–redshift relation (for the small
number of FRBs with measured host redshifts) constrains the
fraction of baryons in the intergalactic medium. Future surveys
— CHIME/FRB's expansion, the Deep Synoptic Array (DSA), and the
Square Kilometre Array (SKA) — will detect thousands to millions
of FRBs, enabling population studies that will determine the
progenitor demographics, the emission mechanism, and the role of
FRBs as probes of the intergalactic medium and cosmic baryon
budget.

