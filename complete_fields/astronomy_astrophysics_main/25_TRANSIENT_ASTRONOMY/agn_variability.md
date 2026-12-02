---
domain_id: AA-25-437
title: AGN Variability
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-transients
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/25_TRANSIENT_ASTRONOMY/agn_variability.md
document_type: document
last_reviewed: 2026-11-24
---

# AGN Variability

## Abstract

AGN variability is the temporal fluctuation of the emission
from active galactic nuclei across the electromagnetic
spectrum, from radio to γ-rays, on timescales from minutes
to decades. It is one of the most powerful diagnostics of
the physics of accretion onto supermassive black holes:
the characteristic timescales scale with black-hole mass,
the variability amplitude and coherence constrain the
geometry and dynamics of the accretion disk and corona,
and the spectral evolution during flares probes the
coupling between the disk, corona, jet, and dusty torus.
This treatise covers the observed variability properties
(power spectra, rms-flux relation, structure functions,
time lags), the physical mechanisms (thermal disk
fluctuations, X-ray reverberation, jet shocks, dust echo,
microlensing), the classification of variable AGN
(blazars, Seyferts, changing-look AGN, tidal disruption
events), the observational programs (ZTF, ASAS-SN, Pan-STARRS,
LSST, Swift, Fermi-LAT), and the unsolved problems of what
drives the fastest variability and how the different
emitting regions are coupled.

**Keywords:** AGN variability, blazar variability, Seyfert
galaxies, changing-look AGN, X-ray reverberation, rms-flux
relation, structure function, power spectrum, accretion
disk variability, microlensing, tidal disruption events,
quasi-periodic oscillations

## 1. Definition and Scope

AGN variability is the non-periodic, stochastic change in
flux density (and sometimes spectrum and polarization) of
an active galactic nucleus. It occurs in all wavebands:

- **Optical/UV:** continuum emission from the accretion
  disk; the most extensively monitored band; amplitude
  ~0.1–1 mag on timescales of days to years.
- **X-ray:** emission from the hot corona; fastest
  variability (minutes to hours); amplitude factors of
  2–10 on timescales of ks to days.
- **Radio:** jet emission; slow variability (months to
  years) plus rapid flares in blazars (hours to days).
- **γ-ray:** inverse-Compton emission from the jet;
  extreme flares (factor ~10 in hours) in bright blazars.
- **Infrared:** thermal re-emission from the dusty torus;
  echoes of optical/UV variability with lags of months to
  years (dust reverberation mapping).

The scope includes both the statistical properties of the
variability (power spectra, structure functions) and the
physical interpretation (disk fluctuations, reverberation,
jet shocks, microlensing, TDEs).

## 2. Historical Origins

- **1929–1940s:** early photographic monitoring of Seyfert
  galaxies (e.g., NGC 4151) noted irregular brightness
  changes.
- **1963:** Schmidt's identification of quasar 3C 273 at
  z = 0.158 established the enormous luminosities that made
  variability energetically remarkable.
- **1966–1968:** Mathews & Sandage and others showed that
  quasar optical variability is irregular and large-
  amplitude (up to ~1 mag in years); the short timescales
  implied small emitting regions.
- **1978:** Ulrich, Courvoisier & Wamsteker's review
  established AGN variability as a defining characteristic.
- **1980s–1990s:** X-ray monitoring with EXOSAT, Ginga,
  ROSAT, ASCA, and RXTE revealed rapid X-ray variability
  (minutes) and the rms-flux relation.
- **1990s–2000s:** reverberation mapping (Blandford &
  McKee 1982) used broad-line region lags to measure black-
  hole masses; dust reverberation extended this to the
  torus.
- **2000s–2010s:** Kepler/K2 and TESS provided high-cadence
  optical light curves; Swift and Fermi provided
  multiwavelength monitoring; ZTF and ASAS-SN enabled
  large-sample variability studies.
- **2010s–present:** changing-look AGN (disappearing broad
  lines, state transitions) and TDEs emerged as extreme
  variability phenomena.

## 3. Development of Scientific Understanding

The understanding evolved from phenomenology to physics.
Early work characterized the statistical properties:
variability is stochastic, scale-free (power-law power
spectrum), and follows the rms-flux relation (rms
amplitude proportional to mean flux). The rms-flux
relation is a key clue that the same process produces the
variability at all flux levels — consistent with a
multiplicative process in the accretion disk.

The accretion-disk model (Shakura–Sunyaev; Novikov–
Thorne) predicts thermal emission with characteristic
timescale t_thermal ~ (GM/c³) (R/R_g)^(3/2) α^-1, where
α is the viscosity parameter. For a 10^8 M_☉ black hole
and R ~ 10 R_g, t ~ hours to days — consistent with the
fastest optical variability. However, the observed optical
variability is too fast and too large-amplitude to be
purely thermal; X-ray reverberation shows the optical/UV
is partly reprocessed X-ray emission.

The corona — a hot (kT ~ 100 keV), optically thin plasma
above the disk — produces the X-ray continuum via thermal
Comptonization. Its rapid variability and the observed
time lags (soft lags of ~100–1000 s, hard lags of ~100 s)
probe the corona's geometry and the disk's response.

Jet variability in blazars is produced by shocks,
reconnection, and turbulence in the relativistic jet;
the fastest flares (minutes in TeV) require Γ > 50–100 or
extended emission regions. The multiwavelength correlations
(optical leading radio by months, γ-ray leading optical)
probe the jet's structure and particle-acceleration
mechanism.

## 4. Fundamental Physical Principles

- **Accretion disk physics:** the disk's thermal emission
  varies as mass accretion rate and surface density
  fluctuate; the characteristic timescale is the thermal
  (viscous) timescale t_visc ~ (R/H)² t_dyn/α.
- **X-ray reverberation:** X-ray photons from the corona
  illuminate the disk; the reflected/reprocessed emission
  lags the direct X-rays by the light-travel time across
  the disk-corona system (~10–1000 s for stellar-mass
  black holes, ~hours to days for AGN).
- **Doppler boosting and jet variability:** in blazars,
  the observed variability is amplified by δ^3–δ^4;
  intrinsic variability is much slower.
- **Microlensing:** gravitational lensing by stars in a
  foreground galaxy magnifies different parts of the
  accretion disk at different times, producing achromatic
  variability; the timescale and amplitude constrain the
  disk size and the lens mass function.
- **Dust reverberation:** the dusty torus reprocesses
  optical/UV emission into IR; the IR lag gives the torus
  radius, which scales as R_tor ~ L^0.5 (the "dust
  sublimation radius").
- **Magnetorotational instability (MRI):** the disk's
  viscosity is driven by MHD turbulence; local fluctuations
  propagate inward on the viscous timescale, producing the
  observed power spectrum.

## 5. Mathematical Foundations

### 5.1 Power spectral density

The variability power spectrum P(f) typically follows a
broken power law:

P(f) ∝ f^(-α), with α ~ 1–2 at high frequencies and
α ~ 0–1 at low frequencies, breaking at f_break.

The break timescale scales with black-hole mass and
accretion rate: f_break ∝ M^-1 Ṁ^0.5 (or similar
empirical scalings). For AGN, f_break ~ 10^-6–10^-4 Hz;
for stellar-mass black holes, ~1–10 Hz — the same
physics operating on different timescales.

### 5.2 Structure function

The structure function SF(τ) = ⟨[F(t+τ) − F(t)]²⟩
characterizes variability amplitude vs lag. For a
power-law PSD with slope α, SF(τ) ∝ τ^((α−1)/2) at short
lags, flattening at long lags. The structure function is
robust to uneven sampling and is widely used in optical
surveys.

### 5.3 rms-flux relation

The root-mean-square variability amplitude rms scales
linearly with the mean flux F: rms ∝ F. This is a
universal property of AGN and X-ray binaries, and is
evidence for a multiplicative (log-normal) process in the
disk: F(t) = F_0 ∏ exp(x_i(t)), where x_i are Gaussian
fluctuations at different radii. The linear rms-flux
relation emerges naturally from such multiplicative
models.

### 5.4 Reverberation mapping

The broad-line region (BLR) responds to continuum
variations with a lag τ = R_BLR/c. The black-hole mass is
M_BH = f R_BLR ΔV²/G, where f is a virial factor
(~1–5.5 depending on geometry), R_BLR from the lag, and
ΔV the line width. For NGC 5548, τ ~ 20 light-days,
ΔV ~ 5000 km/s, M_BH ~ 5×10^7 M_☉ (Peterson et al.
2004).

Worked example: a Seyfert with R_BLR = 10 light-days and
ΔV = 3000 km/s gives M = 1.0 × (10×2.59×10^13 cm)
× (3×10^8 cm/s)² / 6.67×10^-8 = ~3×10^7 M_☉ (for f=1).

## 6. Governing Equations

The disk's thermal timescale is

t_th = (R/H)² t_dyn / α,   t_dyn = (R³/GM)^(1/2),

where R is radius, H the scale height, α the viscosity
parameter (~0.01–0.3), and t_dyn the dynamical time. For
a 10^8 M_☉ black hole at R = 10 R_g (R_g = GM/c² ≈
1.5×10^13 cm), t_dyn ≈ (10×1.5×10^13)^(3/2)/(GM)^(1/2)
≈ 4×10^4 s; with (R/H)² ~ 100 and α = 0.1, t_th ~ 4×10^7 s
~ 1.3 yr — too long for the fastest optical variability,
indicating that the fastest variations are reprocessed
X-rays or coronal emission, not thermal disk.

The X-ray reverberation lag is τ ≈ R/c for a lamppost
corona at height h above the disk: τ ≈ 2h/c for face-on
disk. For h ~ 10 R_g and M = 10^8 M_☉, τ ~ 2×10×1.5×10^13
/ 3×10^10 ≈ 10^4 s ~ 3 hours — consistent with observed
soft lags in AGN.

## 7. Physical Mechanisms

- **Disk fluctuations:** local mass-accretion-rate
  fluctuations at different radii propagate inward on the
  viscous timescale; the superposition produces the
  observed power spectrum and rms-flux relation.
  Evidence: STRONGLY SUPPORTED INCOMPLETE (the model
  reproduces the statistics but the physical origin of the
  fluctuations is debated).
- **X-ray reverberation:** the corona's X-rays illuminate
  the disk; the reprocessed emission lags by the light-
  travel time. Soft lags (~100–1000 s in stellar-mass
  BHs, ~hours in AGN) probe the disk-corona geometry.
  Evidence: MULTI-OBSERVATION SUPPORTED.
- **Jet shocks and turbulence:** in blazars, internal
  shocks and magnetic reconnection produce rapid
  multiwavelength flares; the fastest TeV flares require
  Γ > 50–100 or extended emission regions. Evidence:
  STRONGLY SUPPORTED INCOMPLETE.
- **Microlensing:** gravitational lensing by foreground
  stars produces achromatic, symmetric variability; the
  timescale constrains the disk size (e.g., the Einstein
  radius crossing time). Evidence: DIRECTLY OBSERVED in
  several lensed quasars (e.g., Q2237+0305 "Einstein
  Cross").
- **Dust reverberation:** the torus echoes optical/UV
  variability in IR with lags of months to years; the lag
  gives the torus radius, which scales as R ∝ L^0.5.
  Evidence: MULTI-OBSERVATION SUPPORTED.
- **Changing-look transitions:** some AGN transition
  between Type 1 (broad lines) and Type 2 (narrow lines)
  on timescales of months to years, interpreted as changes
  in accretion rate, obscuration, or disk state. Evidence:
  DIRECTLY OBSERVED but mechanism CONTESTED.
- **Tidal disruption events:** a star disrupted by a
  supermassive black hole produces a luminous, months-long
  flare; an extreme form of AGN variability. See
  `tidal_disruption_transients.md`.

## 8. Classification Systems

- **By AGN type:** Seyferts (Type 1 with broad lines, Type 2
  without), quasars (luminous), blazars (jet-dominated),
  radio galaxies (lobe-dominated), LINERs (low-ionization).
- **By variability properties:** stochastic (most AGN),
  quasi-periodic (rare; possible QPOs in some sources),
  changing-look (state transitions), TDE-like (extreme
  flares), microlensing-dominated (lensed quasars).
- **By timescale:** fast (minutes to hours — X-ray corona,
  jet flares), intermediate (days to weeks — disk, BLR),
  slow (months to years — torus, jet, state changes).

## 9. Observational Evidence

- **Optical light curves:** ZTF, ASAS-SN, Pan-STARRS, and
  historical plates show irregular variability of 0.1–2
  mag on timescales of days to decades. Evidence: DIRECTLY
  OBSERVED.
- **X-ray light curves:** RXTE, Swift, XMM-Newton, Chandra,
  NICER show rapid variability (minutes to hours) with
  amplitude factors of 2–100. Evidence: DIRECTLY OBSERVED.
- **Time lags:** X-ray reverberation lags of ~100–1000 s
  (stellar-mass BHs) and ~hours to days (AGN); optical/UV
  lags of ~days (BLR reverberation). Evidence: MULTI-
  OBSERVATION SUPPORTED.
- **Power spectra:** broken power laws with slopes α ~ 1–2;
  break timescales scaling with M and Ṁ. Evidence: MULTI-
  OBSERVATION SUPPORTED.
- **rms-flux relation:** linear rms–flux correlation in
  X-ray and optical; universal across AGN and X-ray
  binaries. Evidence: MULTI-OBSERVATION SUPPORTED.
- **Microlensing events:** symmetric, achromatic brightenings
  in lensed quasars (e.g., Q2237+0305). Evidence: DIRECTLY
  OBSERVED.
- **Changing-look AGN:** broad lines appearing/disappearing
  on months-to-years timescales (e.g., NGC 2617, Mrk 1018).
  Evidence: DIRECTLY OBSERVED.
- **TDE flares:** months-long, blue, luminous flares
  inconsistent with normal AGN variability (e.g., ASASSN-14li,
  AT 2019dsg). Evidence: DIRECTLY OBSERVED.

## 10. Experimental Methods

- **Long-term monitoring:** ZTF, ASAS-SN, Pan-STARRS, ATLAS,
  and LSST provide optical light curves; Swift provides
  UV/optical/X-ray; Fermi-LAT provides γ-ray.
- **X-ray timing:** NICER, Swift/XRT, XMM-Newton, Chandra
  for high-cadence X-ray light curves and time-lag
  measurements.
- **Reverberation mapping:** cross-correlating continuum
  and line (or IR) light curves to measure lags.
- **Structure function / periodogram analysis:** for
  unevenly sampled data, the structure function and
  Lomb–Scargle periodogram are standard tools.
- **Microlensing monitoring:** intensive monitoring of
  lensed quasars to detect and characterize microlensing
  events.
- **Spectroscopic monitoring:** detecting changing-look
  transitions and TDE signatures.

## 11. Instrumentation and Measurement

- **Optical surveys:** ZTF (Palomar, g/r/i bands, ~1-day
  cadence, ~3-day revisit), ASAS-SN (V/g bands, ~1-day
  cadence, whole sky), Pan-STARRS1 (grizy, ~3-day cadence,
  3π survey), LSST/Rubin (ugrizy, ~3-day cadence, starting
  2025).
- **X-ray:** NICER (ISS, soft X-ray timing), Swift/XRT
  (0.3–10 keV), XMM-Newton (0.2–12 keV), Chandra (0.5–8 keV
  imaging), NuSTAR (3–79 keV).
- **γ-ray:** Fermi-LAT (20 MeV–300 GeV, all-sky monitoring),
  Cherenkov telescopes (H.E.S.S., MAGIC, VERITAS) for TeV.
- **IR:** WISE (all-sky mid-IR), Spitzer, JWST for dust
  reverberation.
- **Radio:** VLA, ATCA, GMRT, MeerKAT for jet variability.

## 12. Theoretical Models

- **Accretion disk fluctuation models:** the "propagating
  fluctuations" model (Lyubarskii 1997; Arevalo &
  Uttley 2006) where local mass-accretion-rate fluctuations
  at different radii propagate inward on the viscous
  timescale; reproduces the power spectrum and rms-flux
  relation.
- **X-ray reverberation models:** lamppost corona geometry;
  predicts soft lags from disk reprocessing; constrains
  corona height and disk inclination.
- **Jet models:** internal shocks, magnetic reconnection,
  turbulence; predict multiwavelength variability with
  frequency-dependent time lags (optical leading radio).
- **Microlensing models:** point-mass or extended-source
  lensing; constrain disk size (typically ~10–100 R_g for
  the optical-emitting region).
- **Changing-look models:** accretion-state transitions,
  variable obscuration (dust clouds crossing the line of
  sight), or disk instabilities.
- **TDE models:** fallback accretion of stellar debris;
  predicts months-long, blue, luminous flares with
  characteristic temperature evolution.

## 13. Important Discoveries

- **Irregular variability** (1960s–1970s): established
  AGN as variable; ruled out steady-state models.
- **rms-flux relation** (Uttley & McHardy 2001): linear
  rms–flux correlation; evidence for multiplicative
  processes.
- **X-ray reverberation lags** (Uttley et al. 2014;
  De Marco et al. 2013): soft lags of ~100–1000 s in
  stellar-mass BHs; ~hours in AGN; probe disk-corona
  geometry.
- **Broken power-law PSD** (Markowitz et al. 2003):
  break timescale scales with M and Ṁ; the AGN equivalent
  of the X-ray binary PSD.
- **Changing-look AGN** (LaMassa et al. 2015; MacLeod et
  al. 2016): broad lines appearing/disappearing on
  months-to-years timescales.
- **TDE flares** (van Velzen et al. 2011; Holoien et al.
  2016): months-long, blue, luminous flares from tidal
  disruptions.
- **Quasi-periodic oscillations** (Gierliński et al.
  2008; Pan et al. 2019): possible QPOs in some AGN;
  debated significance.

## 14. Major Scientific Contributors

- **M.-H. Ulrich, L. Courvoisier, D. Wamsteker** (1978):
  early review establishing AGN variability.
- **R. A. Edelson, J. H. Krolik**: reverberation mapping
  theory.
- **B. M. Peterson**: reverberation mapping campaigns
  (e.g., NGC 5548).
- **P. Uttley, I. M. McHardy**: rms-flux relation, power
  spectra, propagating-fluctuation models.
- **A. C. Fabian, L. C. Gallo, A. J. Young**: X-ray
  reverberation and disk-corona geometry.
- **S. Komossa**: changing-look AGN.
- **S. van Velzen, E. M. Wevers**: TDE discovery and
  characterization.
- **D. Stern, C.-W. Yang**: ZTF AGN variability studies.

## 15. Important Objects and Systems

- **NGC 5548:** the archetypal Seyfert 1; the most
  intensively monitored AGN; M_BH ~ 5×10^7 M_☉; BLR lag
  ~20 light-days; changing-look event in 2014.
- **3C 273:** the first quasar; bright, variable blazar;
  superluminal jet.
- **Mrk 421, Mrk 501:** bright TeV blazars; extreme γ-ray
  flares; probes of jet physics.
- **TXS 0506+056:** blazar associated with IceCube-
  170922A neutrino; evidence for hadronic jet processes.
- **ASASSN-14li:** the best-studied TDE; months-long,
  blue, luminous flare; X-ray and UV follow-up.
- **Q2237+0305 (Einstein Cross):** quadruply lensed
  quasar; microlensing events probe the accretion disk.
- **Mrk 1018, NGC 2617:** changing-look AGN with
  broad-line transitions.

## 16. Representative Case Studies

### 16.1 NGC 5548 — the reverberation benchmark

NGC 5548 is the most intensively monitored Seyfert 1,
with decades of optical and X-ray light curves. The BLR
lag (~20 light-days) and line width (~5000 km/s) give
M_BH ~ 5×10^7 M_☉. X-ray reverberation shows soft lags of
~100–1000 s, interpreted as disk reprocessing of coronal
X-rays; the lag amplitude and energy dependence constrain
the corona's height (~10–50 R_g) and the disk's
inclination. The 2014 "changing-look" event — where the
broad lines weakened dramatically — was initially
interpreted as a change in accretion rate but later shown
to be due to variable obscuration by a clumpy wind.
NGC 5548 is the standard calibrator for AGN variability
physics.

### 16.2 ASASSN-14li — the TDE template

ASASSN-14li (z = 0.0206) was discovered by ASAS-SN in
2014 as a blue, luminous flare in a galaxy at 90 Mpc.
The light curve rose in ~weeks, peaked at M_g ~ −20 mag,
and declined over ~months — inconsistent with a normal
SNe or AGN. X-ray and UV follow-up showed a thermal
spectrum (T ~ 3×10^4 K) and a late-time X-ray component
from the forming accretion disk. The fallback rate and
temperature evolution matched TDE models; the event
established TDEs as a class and provided the template for
interpreting the growing sample.

### 16.3 Q2237+0305 — microlensing laboratory

The Einstein Cross is a quadruply lensed quasar at z =
1.695, lensed by a foreground spiral galaxy at z = 0.039.
Its four images show frequent microlensing events —
achromatic brightenings of ~0.5–1 mag lasting ~weeks to
months — caused by stars in the lensing galaxy. The
variability timescale and amplitude constrain the size of
the optical-emitting region to ~10–100 R_g, providing a
direct measurement of the accretion disk size that is
independent of reverberation mapping. The events also
probe the stellar mass function in the lensing galaxy.

## 17. Current Research

- **LSST-era AGN variability:** the Vera C. Rubin
  Observatory will monitor billions of AGN with ~3-day
  cadence; enabling population studies of variability as a
  function of luminosity, redshift, and black-hole mass.
- **Changing-look AGN:** the growing sample (~100+) is
  being characterized; the mechanisms (accretion-state
  change vs obscuration vs disk instability) are debated.
- **TDE demographics:** ZTF and ASAS-SN have discovered
  ~100 TDEs; the rates, host-galaxy properties, and
  luminosity function are being mapped; some events show
  unusual properties (jetted TDEs, repeating partial TDEs).
- **X-ray reverberation at high cadence:** NICER and
  XRISM are providing high-cadence X-ray light curves;
  time-lag measurements are constraining corona geometry.
- **Quasi-periodic oscillations:** possible QPOs in some
  AGN (e.g., RE J1034+396) may probe the innermost stable
  circular orbit and black-hole spin; significance is
  debated.
- **Multi-wavelength campaigns:** coordinated optical,
  X-ray, γ-ray, and radio monitoring of blazars and
  changing-look AGN to probe the disk–corona–jet coupling.

## 18. Competing Theories

- **Origin of optical variability:** thermal disk
  fluctuations vs reprocessed X-ray emission vs jet
  contribution; all three may contribute at different
  wavelengths and timescales.
- **Corona geometry:** lamppost (compact, above the disk)
  vs extended (sandwich or slab) vs outflowing; reverberation
  lags favor compact but the exact geometry is debated.
- **Changing-look mechanism:** accretion-rate change vs
  variable obscuration vs disk instability; different
  events may have different causes.
- **QPO reality:** whether the claimed QPOs are real
  periodicities or red noise; significance is marginal in
  most cases.
- **TDE diversity:** whether all TDEs share the same
  mechanism or whether jetted TDEs, repeating TDEs, and
  TDE–AGN hybrids represent distinct classes.

## 19. Uncertainties and Observational Limitations

- **Black-hole mass estimates** from reverberation mapping
  depend on the virial factor f, which is uncertain by
  factor ~2–5.
- **Corona geometry** is degenerate in reverberation
  modeling; different geometries can fit the same lags.
- **Jet contribution to optical** is uncertain; in blazars
  it dominates, in Seyferts it may be negligible.
- **Changing-look classification** is heterogeneous; some
  events are obscuration, some accretion-state changes,
  some TDEs.
- **Sampling limitations:** most AGN are monitored
  irregularly; the fastest variability is missed; LSST
  will improve this dramatically.
- **Redshift effects:** cosmological time dilation stretches
  observed timescales; K-corrections affect amplitudes.

## 20. Unsolved Problems

- What drives the fastest X-ray variability (minutes to
  hours) — coronal instabilities, magnetic reconnection,
  or disk fluctuations?
- What is the exact geometry of the corona?
- How are the disk, corona, and jet coupled — does the
  corona feed the jet, or vice versa?
- What causes changing-look transitions — accretion-state
  changes, obscuration, or disk instabilities?
- Are the claimed QPOs real, and what do they probe?
- What is the full diversity of TDEs — are jetted TDEs,
  repeating TDEs, and TDE–AGN hybrids distinct classes?
- How does variability depend on black-hole mass, spin,
  and accretion rate across the full AGN population?

## 21. Interdisciplinary Relationships

AGN variability connects to: accretion physics (disk
fluctuations, MRI, corona formation); X-ray astronomy
(reverberation, timing); jet physics (blazar variability);
galaxy evolution (AGN feedback); gravitational lensing
(microlensing); and time-domain astronomy (surveys,
brokers, alert systems). The same variability physics
operates in stellar-mass black holes (X-ray binaries) —
AGNs are the supermassive analogs, and scaling relations
connect the two.

## 22. Future Research Directions

- **LSST/Rubin:** will discover ~10^7 AGN and monitor them
  with ~3-day cadence; enabling population studies of
  variability as a function of luminosity, redshift, and
  mass.
- **XRISM and Athena:** high-resolution X-ray spectroscopy
  and timing will probe the corona and disk in detail.
- **Multi-messenger:** coordinated γ-ray, neutrino, and
  optical monitoring of blazars to identify hadronic
  signatures.
- **Changing-look census:** systematic searches for
  changing-look AGN in ZTF/LSST data; characterizing the
  mechanisms.
- **TDE population:** LSST will discover ~10^3–10^4 TDEs
  per year; enabling demographic studies and the discovery
  of rare classes (jetted TDEs, repeating TDEs).
- **QPO searches:** systematic searches for QPOs in AGN
  light curves; testing the reality and significance.

## 23. Comprehensive Synthesis

AGN variability is the temporal fingerprint of accretion
onto supermassive black holes. It is stochastic, scale-
free, and follows the rms-flux relation — evidence for a
multiplicative process in the disk. The fastest variability
(minutes in X-rays) probes the corona; the intermediate
variability (days in optical) probes the disk and BLR; the
slow variability (months to years) probes the torus, jet,
and state changes. Different physical mechanisms operate
at different wavelengths and timescales: disk fluctuations,
X-ray reverberation, jet shocks, microlensing, dust
echo, changing-look transitions, and tidal disruptions.
The variability is not just noise — it is the primary
diagnostic of the accretion physics, the black-hole mass,
the spin, and the disk–corona–jet coupling. LSST and the
next generation of X-ray telescopes will transform our
understanding by providing high-cadence, multiwavelength
light curves for millions of AGN.

## Appendix A — AGN Variability in Practice

### A.1 The damped random walk model

The optical/UV variability of most AGN is well described
by a damped random walk (DRW) with a characteristic
timescale τ ~ 10–500 days and an amplitude σ ~ 0.1–0.5 mag.
The DRW model has two parameters (τ, σ) and predicts a
structure function that rises as τ^{1/2} at short lags and
flattens at τ ~ τ_DRW. The DRW is not a perfect model —
real AGN show deviations at short timescales (e.g.,
disk instabilities, X-ray reprocessing) — but it is a
useful first approximation for estimating black hole mass
and accretion rate.

### A.2 Multi-wavelength variability

AGN variability is observed across the electromagnetic
spectrum, from radio to gamma rays. The different bands
probe different regions and physical processes:

- **Radio:** jet emission, typically variable on timescales
  of months to years; intraday variability indicates
  compact, beamed emission.
- **Optical/UV:** accretion disk emission, variable on
  timescales of days to years; the DRW model applies.
- **X-ray:** corona emission, variable on timescales of
  hours to days; often shows harder-when-brighter behavior.
- **Gamma-ray:** jet emission (for blazars), variable on
  timescales of minutes to hours; the fastest variability
  implies the smallest emission regions.

The cross-correlations between bands (e.g., optical vs
X-ray) provide information about the geometry and physics
of the accretion flow and jet.

### A.3 Changing-look AGN

A subset of AGN undergo dramatic spectral and photometric
changes on timescales of months to years, transitioning
between Type 1 (broad lines) and Type 1.9/Type 2 (narrow
lines only). These "changing-look" AGN challenge the
standard picture of AGN unification and may represent
changes in accretion rate, disk winds, or obscuration.
Well-studied examples include NGC 2617, Mrk 1018, and
1ES 1927+654 (which showed an extreme X-ray outburst
followed by a spectral transition). The physical mechanism
remains debated (CONTESTED).

### A.4 Blazar variability

Blazars are the most violently variable AGN, with
amplitudes of several magnitudes and timescales of
minutes to days. Their variability is dominated by jet
emission and is often achromatic (the whole spectrum
brightens together) during flares, consistent with a
single synchrotron component. The fastest variability
implies emission regions of size ~10^14–10^15 cm, comparable
to the Schwarzschild radius of a ~10^8 M_sun black hole.

## Appendix B — AGN Variability as a Black Hole Mass Indicator

The characteristic timescale of AGN variability scales
with black hole mass and accretion rate. The empirical
relation τ ∝ M_BH^{1/2} (or similar) is used to estimate
black hole masses for AGN where reverberation mapping or
stellar dynamics are not feasible. The method is calibrated
on AGN with known masses and has an intrinsic scatter of
~0.5 dex. It is most reliable for AGN with high accretion
rates (L/L_Edd > 0.01) and long, well-sampled light curves.

## Appendix C — Practical Analysis of AGN Light Curves

For a typical AGN light curve from ZTF or ASAS-SN:

1. **Quality control:** remove artifacts, bad epochs,
   and saturated points.
2. **Variability characterization:** compute the
   structure function, periodogram, and stochastic
   modeling (e.g., DRW fit).
3. **Multi-band analysis:** check for color evolution
   and inter-band correlations.
4. **Context:** cross-match host galaxy properties,
   redshift, and spectral type.
5. **Classification:** distinguish AGN variability
   from supernovae, TDEs, and stellar variables using
   the combination of variability properties and host
   context.

The key challenge is that AGN variability is stochastic
and non-stationary; there is no single "period" to
measure. The DRW model provides a useful framework, but
real AGN show deviations that require more sophisticated
models (e.g., CARMA, state-space models, or physical
models of disk instabilities).

## Appendix D — AGN Variability and Black Hole Demographics

The variability properties of AGN are correlated with
their black hole mass and accretion rate:

- **More massive black holes** show longer variability
  timescales and lower amplitude variability.
- **Higher accretion rates** (relative to Eddington) show
  shorter timescales and higher amplitude variability.
- **Radio-loud AGN** show more extreme variability than
  radio-quiet AGN, likely due to jet contribution.

These correlations are used to estimate black hole masses
for AGN where other methods are not feasible. The method
has an intrinsic scatter of ~0.5 dex and is most reliable
for AGN with high accretion rates and long, well-sampled
light curves.

## Appendix E — Future Directions in AGN Variability

Future surveys (Rubin/LSST, ULTRASAT, eROSITA) will
provide unprecedented samples of AGN variability,
enabling:

- **Statistical studies of variability properties** as a
  function of black hole mass, accretion rate, and host
  galaxy properties.
- **Discovery of rare events** (changing-look AGN, TDEs,
  unusual flares) in large samples.
- **Multi-messenger studies** combining AGN variability
  with neutrino and gravitational-wave observations.
- **Testing of physical models** (disk instabilities,
  jet physics, magnetic fields) against large samples.

## Appendix F — AGN Variability and Multi-Messenger Astronomy

AGN variability is increasingly important for
multi-messenger astronomy:

- **Neutrinos:** blazars and other AGN are candidate
  sources of high-energy neutrinos; variability studies
  can identify the most promising targets for neutrino
  follow-up.
- **Gravitational waves:** supermassive black hole
  binaries produce both AGN variability and GW emission;
  AGN variability can identify candidate binary systems
  for PTA follow-up.
- **Cosmic rays:** AGN jets are candidate sources of
  ultra-high-energy cosmic rays; variability studies can
  constrain the jet physics and particle acceleration
  mechanisms.

The combination of electromagnetic variability with
multi-messenger observations provides a powerful probe
of the extreme physics in AGN.

## 24. Bibliography

### Review articles and books

- Ulrich, M.-H., Courvoisier, T. J.-L., & Wamsteker, W.
  1997, "Variability of Active Galactic Nuclei," ARA&A,
  35, 445.
- Peterson, B. M. 1997, "An Introduction to Active Galactic
  Nuclei," Cambridge University Press.
- Uttley, P., & Casella, P. 2014, "Exploring X-ray binaries,
  AGN and GRMs with X-ray reverberation," in 'The Innermost
  Regions of Relativistic Jets and Their Magnetic Fields',
  EAS Publ. Ser. 68, 39.
- Arevalo, P., & Uttley, P. 2006, "The origin of flux
  variability in accreting black holes," MNRAS, 367, 801.
- McHardy, I. M. 2013, "Active galactic nuclei: what's
  varying?" MNRAS, 430, L49.
- Lira, P., et al. 2015, "Optical variability of quasars:
  a comprehensive study with CRTS," ApJ, 803, 85.

### Original papers

- Blandford, R. D., & McKee, C. F. 1982, "Reverberation
  mapping of active galactic nuclei," ApJ, 255, 419.
- Markowitz, A., et al. 2003, "An X-ray study of active
  galactic nuclei: the power spectrum of NGC 3516," ApJ,
  593, 96.
- Uttley, P., & McHardy, I. M. 2001, "Investigating
  accretion disk structure in AGN through X-ray variability
  studies," MNRAS, 323, L26.
- LaMassa, S. M., et al. 2015, "Changing-look quasars:
  disc reprocessing in Sloan Digital Sky Survey quasars
  with WISE/NEOWISE light curves," ApJ, 801, 81.
- Holoien, T. W.-S., et al. 2016, "The tidal disruption
  event ASASSN-14li," MNRAS, 455, 2918.
- van Velzen, S., et al. 2011, "Flares from the tidal
  disruption of stars by supermassive black holes," ApJ,
  741, 73.
- IceCube Collaboration, et al. 2018, "Multimessenger
  observations of a flaring blazar coincident with
  high-energy neutrino IceCube-170922A," Science, 361,
  eaat1378.

### Catalogues and data releases

- ZTF Data Release (DR) light curves for AGN variability.
- ASAS-SN light curves (https://asas-sn.osu.edu).
- Pan-STARRS1 3π survey (https://panstarrs.stsci.edu).
- Fermi-LAT 4FGL-DR3 for γ-ray AGN.
- Swift XRT light curves (https://www.swift.ac.uk).

## 25. Glossary

- **AGN variability:** temporal fluctuation of active
  galactic nucleus emission across the electromagnetic
  spectrum.
- **Power spectral density (PSD):** distribution of
  variability power as a function of frequency.
- **Structure function:** measure of variability amplitude
  vs time lag, robust to uneven sampling.
- **rms-flux relation:** linear correlation between
  root-mean-square variability amplitude and mean flux.
- **Reverberation mapping:** measuring black-hole mass and
  disk/BLR/torus sizes from time lags between continuum
  and reprocessed emission.
- **X-ray reverberation:** soft X-ray lags from disk
  reprocessing of coronal X-rays.
- **Microlensing:** gravitational lensing by foreground
  stars producing achromatic AGN variability.
- **Changing-look AGN:** AGN that transition between Type 1
  and Type 2 on months-to-years timescales.
- **Tidal disruption event (TDE):** flare from a star
  tidally disrupted by a supermassive black hole.
- **Quasi-periodic oscillation (QPO):** nearly periodic
  variability, possibly probing the innermost stable
  circular orbit.
- **Dust reverberation:** IR echo of optical/UV
  variability from the dusty torus.

## 26. Equation and Symbol Index

- P(f) ∝ f^(-α) — power spectral density; α ~ 1–2.
- SF(τ) = ⟨[F(t+τ) − F(t)]²⟩ — structure function.
- rms ∝ F — rms-flux relation.
- M_BH = f R_BLR ΔV²/G — reverberation-mapping mass.
- τ = R/c — reverberation lag.
- t_th = (R/H)² t_dyn/α — disk thermal timescale.
- t_dyn = (R³/GM)^(1/2) — dynamical timescale.
- τ ≈ 2h/c — lamppost corona reverberation lag.
- R_tor ∝ L^0.5 — dust sublimation radius scaling.

## 27. Suggested Further Study

- Read Ulrich, Courvoisier & Wamsteker (1997, ARA&A) for
  a classic review.
- Study Uttley & Casella (2014) for X-ray reverberation.
- Analyze ZTF/ASAS-SN light curves of AGN to see the
  variability directly.
- Compare with `relativistic_jets.md` for jet variability
  and `tidal_disruption_transients.md` for TDEs.
- Cross-reference with `time_series_analysis.md` and
  `variability_classification.md` for statistical methods.

