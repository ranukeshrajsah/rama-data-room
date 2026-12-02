---
domain_id: AA-15-264
title: Relativistic Tidal Disruption
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-compact15
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/15_COMPACT_OBJECTS/relativistic_tidal_disruption.md
document_type: document
last_reviewed: 2026-11-24
---

# Relativistic Tidal Disruption

## Abstract

A tidal disruption event (TDE) occurs when a star passes close enough
to a black hole that the tidal force exceeds the star's self-gravity,
spaghettifying it into an accretion stream that circularizes and
produces a luminous flare. The tidal radius r_t = R_⋆ (M_BH/m_⋆)^{1/3}
sets the characteristic scale; for relativistic encounters — when
r_t is comparable to the gravitational radius r_g = GM_BH/c² — the
encounter is "relativistic" and the disruption dynamics require
general-relativistic treatment. TDEs probe otherwise dormant supermassive
black holes, reveal the nuclear stellar population, and occasionally
launch relativistic jets (e.g., Swift J1644+57). This treatise covers
the tidal physics (r_t, the Hills mass, partial vs. full disruption),
the relativistic corrections (ISCO, plunging orbits, capture), the
observed TDE population (optical, X-ray, UV, radio), the accretion
disk formation and emission, jetted TDEs, and the use of TDEs as
black-hole mass and spin probes.

**Keywords:** tidal disruption event, TDE, tidal radius, Hills mass,
relativistic tidal disruption, ASASSN-14li, Swift J1644+57, jetted
TDE, black hole mass function

## 1. Definition and scope

A tidal disruption event is the tidal destruction of a star by a black
hole when the star passes within the tidal radius
r_t = R_⋆ (M_BH/m_⋆)^{1/3}. The encounter is "relativistic" when r_t
approaches the gravitational radius r_g = GM_BH/c², requiring GR
treatment of the encounter dynamics; this occurs for the most massive
black holes (M_BH ≳ 10⁸ M⊙) or for high-impact-parameter encounters
where the star is captured rather than disrupted. Scope includes: the
tidal physics, the disruption and circularization dynamics, the
resulting accretion disk and flare emission, jetted TDEs, partial
disruption, and the use of TDEs as probes of black-hole demographics.
Companion treatises: SMBHs (AA-15-256), accretion disks (AA-15-258),
relativistic jets (AA-15-259), compact binaries (AA-15-263).

## 2. Historical origins

The idea that stars can be tidally disrupted by black holes was
proposed by Hills (1975) and developed by Lacy, Townes & Hollenbach
(1982) and Rees (1988). The first candidate TDEs were identified in the
1990s–2000s: ROSAT detected X-ray flares from galactic nuclei
(e.g., RX J1242-1119, Komossa & Greiner 1999); the first optical TDE
candidate was found in the SDSS Stripe 82 (van Velzen et al. 2011);
and ASASSN-14li (2014) became the benchmark multi-wavelength TDE.
The theoretical framework was developed by Phinney (1989), Rees
(1988), and later by many authors; relativistic effects were first
treated by Laguna et al. (1993) and refined by Sari, Kobayashi &
Mészáros (2010) and others. The discovery of jetted TDEs (Swift
J1644+57, Bloom et al. 2011) added a new class. Modern surveys
(ZTF, ASAS-SN, eROSITA, LSST) have built a statistical sample of
hundreds of TDEs, making them a key probe of SMBH demographics.

## 3. Development of scientific understanding

TDE physics developed through several stages. (i) Newtonian theory:
the tidal radius r_t, the fallback rate Ṁ_fb ∝ t^{-5/3}, and the
expected luminosity ~10⁴³–10⁴⁵ erg s⁻¹. (ii) Relativistic corrections:
the encounter dynamics require GR when r_t ~ r_g; the ISCO and
plunging orbits modify the disruption; the Hills mass sets the
maximum SMBH mass for tidal disruption. (iii) Disk formation:
the disrupted debris circularizes into an accretion disk; the
emission peaks in UV/optical/X-ray with a characteristic t^{-5/3}
decay. (iv) Jetted TDEs: a small fraction (~1%) produce relativistic
jets, detected as hard X-ray/γ-ray transients. (v) Partial
disruption: stars on grazing encounters lose only their outer layers,
producing weaker, recurring flares. Modern understanding integrates
these into a framework connecting the stellar population, black-hole
demographics, and accretion physics.

## 4. Fundamental physical principles

- **Tidal radius.** The distance at which the tidal force across a
  star equals its self-gravity:

    r_t = R_⋆ (M_BH/m_⋆)^{1/3} = R_⋆ (M_BH/m_⋆)^{1/3}.

  Dimensional check: R_⋆ [m] × (M_BH/m_⋆)^{1/3} [dimensionless] = m.
  For a solar-type star (R_⋆ = R_⊙, m_⋆ = M_⊙) and M_BH = 10⁶ M_⊙,
  r_t ≈ 47 R_⊙ ≈ 0.22 AU. For M_BH = 10⁸ M_⊙, r_t ≈ 215 R_⊙ ≈ 1 AU.

- **Hills mass.** The maximum black-hole mass for which a solar-type
  star can be tidally disrupted before being captured is set by
  r_t = r_g (the gravitational radius) or r_t = r_ISCO. For a
  non-spinning black hole, the Hills mass is

    M_Hills ≈ 10⁸ M_⊙ × (R_⋆/R_⊙)^{3/2} (M_⊙/m_⋆)^{1/2} (for r_t = r_g),

  modified by spin (prograde encounters have larger r_ISCO, allowing
  disruption at higher mass). This is the "relativistic" regime —
  for M_BH ≳ M_Hills, stars are captured whole rather than disrupted.

- **Fallback rate.** The most bound debris returns to pericenter on
  the most-bound orbital timescale; the fallback rate declines as

    Ṁ_fb(t) ≈ Ṁ_peak (t/t_min)^{-5/3},

  where Ṁ_peak ~ m_⋆/t_min and t_min ~ months for typical parameters.
  This is the characteristic TDE light-curve decay — a robust
  prediction confirmed by observations.

- **Circularization."
  The debris stream intersects itself near pericenter, dissipating
  orbital energy and circularizing into an accretion disk. The
  efficiency of circularization is uncertain — some models predict
  prompt circularization, others predict stream-stream collisions
  and delayed disk formation (STRONGLY SUPPORTED INCOMPLETE).

- **Relativistic effects.** When r_t ~ r_g, the encounter is
  relativistic: the star's orbit is strongly curved, tidal forces
  are enhanced by GR, and the debris may be captured directly into
  the horizon or on plunging orbits. The ISCO radius modifies the
  effective tidal radius for spinning black holes.

- **Partial disruption.** For grazing encounters (impact parameter
  β = r_t/r_p ~ 1–2), only the outer layers are stripped; the
  surviving core may produce recurring flares or be ejected —
  "partial TDEs" or "repeated partial disruptions."

## 5. Mathematical foundations

**5.1 Tidal radius.** The Newtonian tidal radius is

    r_t = R_⋆ (M_BH/m_⋆)^{1/3}.

Dimensional check: as above. For relativistic encounters, GR
corrections modify this; the effective tidal radius is closer for
spinning black holes (prograde) and farther for retrograde.

**5.2 Hills mass.** Setting r_t = r_g = GM_BH/c²:

    M_Hills = (c²/G)³ R_⋆³ m_⋆ / 1 ... — more precisely,

    M_Hills = (R_⋆³ m_⋆ c⁶ / G³)^{1/2} × (1/...) — the standard result is

    M_Hills ≈ 10⁸ M_⊙ (R_⋆/R_⊙)^{3/2} (M_⊙/m_⋆)^{1/2}

    for r_t = r_g (non-spinning); for r_t = r_ISCO, the coefficient
    differs by the ISCO factor (6 GM/c² for Schwarzschild → M_Hills
    ~3×10⁷ M_⊙; for extremal prograde ISCO = GM/c² → higher).

Dimensional check: M⊙. Worked example: for a solar-type star and a
Schwarzschild BH, M_Hills ~ 3×10⁷ M_⊙ — black holes more massive than
this capture stars whole rather than disrupting them (unless the
star's orbit is retrograde, which increases the effective tidal
radius).

**5.3 Fallback rate.** The most-bound debris has specific orbital
energy ε ~ −GM_BH/r_t × (R_⋆/r_t)² ... — the standard result is

    t_min ~ (r_t³/(2GM_BH))^{1/2} × (R_⋆/r_t)^{3/2} ~ months,

    Ṁ_fb(t) = Ṁ_peak (t/t_min)^{-5/3},

    with Ṁ_peak ~ 0.1–1 M_⊙ yr⁻¹ for typical parameters.

Dimensional check: t_min ~ √(r³/GM) → s; Ṁ → M⊙ yr⁻¹.

**5.4 Peak luminosity.** The fallback accretion rate peaks at

    L_peak ~ η Ṁ_peak c² ~ 10⁴³–10⁴⁵ erg s⁻¹,

depending on the circularization efficiency and radiative efficiency.
For ASASSN-14li, L_peak ~ 10⁴⁴ erg s⁻¹ in the UV/optical — consistent
with ~0.1–1 M⊙ yr⁻¹ fallback at η ~ 0.1.

**5.5 Relativistic tidal radius.** For a Kerr black hole, the ISCO
radius is

    r_ISCO = (GM/c²){3 + Z₂ ∓ √[(3−Z₁)(3+Z₁+2Z₂)]},

and the effective tidal radius for prograde encounters is enhanced
because the star can approach closer before being captured. The
relativistic correction factor is order unity for r_t ~ r_g.

**5.6 Impact parameter and disruption fraction.** The impact
parameter β = r_t/r_p (ratio of tidal radius to pericenter) controls
the disruption: β > 1 → full disruption; β ~ 0.5–1 → partial
disruption; β < 0.5 → no disruption. The spread in β produces a range
of TDE properties.

## 6. Physical mechanisms

**6.1 Tidal stretching and spaghettification.** As the star approaches
the black hole, the tidal force stretches it along the radial direction
and compresses it in the transverse directions; the star is
spaghettified into a stream of debris.

**6.2 Stream formation and self-intersection.** The debris leaves the
star on nearly radial orbits with a spread in specific energy and
angular momentum; the most-bound material returns first, the least-
bound last, producing the t^{-5/3} fallback rate. The stream
self-intersects near pericenter, dissipating energy and circularizing.

**6.3 Disk formation.** The circularized debris forms an accretion
disk; the emission peaks in UV/optical/X-ray depending on the disk
structure and the black-hole mass. Super-Eddington accretion may
produce outflows and jets.

**6.4 Jet launching.** In a small fraction of TDEs, a relativistic jet
is launched — possibly via the Blandford–Znajek mechanism (spin-powered)
or via the disk's magnetic fields. Jetted TDEs are detected as hard
X-ray/γ-ray transients with radio afterglows (e.g., Swift J1644+57,
Swift J2058.4+0516, AT2022cmc).

**6.5 Partial disruption.** Grazing encounters strip only the outer
layers; the surviving core may be ejected or produce recurring flares
— "partial TDEs" with lower peak luminosities and longer durations.

**6.6 Relativistic capture.** For M_BH > M_Hills or retrograde orbits,
the star may be captured whole without disruption; the star plunges
through the horizon with little electromagnetic signature — a
"dark" TDE.

**6.7 TDE rate and loss cone.** The TDE rate is set by the rate at
which stars are scattered into the loss cone — the region of phase
space where orbits intersect the tidal sphere. Two-body relaxation
drives the loss-cone flux; the rate is ~10⁻⁵–10⁻⁴ per galaxy per year
(observationally inferred; model-dependent). In triaxial or
non-axisymmetric nuclei, resonant relaxation and chaotic orbits can
enhance the rate; in axisymmetric systems, the loss cone may be
depleted, suppressing TDEs. The nuclear stellar mass function —
whether it is a relaxed power law or a core-depleted profile —
strongly affects the predicted rate.

**6.8 Relativistic corrections to the encounter.** When r_t ~ r_g,
the Newtonian tidal approximation breaks down. General-relativistic
simulations show that: (i) the tidal force is enhanced for prograde
orbits (the star can approach closer before capture); (ii) the
star may be captured on a plunging orbit without full disruption;
(iii) the debris stream's energy and angular momentum distribution
differs from the Newtonian case, affecting the fallback rate and
disk formation. For the most massive black holes (M_BH ≳ 10⁸ M⊙),
the Hills mass sets a hard upper limit — stars are captured whole
unless the encounter is retrograde or the black hole is rapidly
spinning.

**6.9 TDEs as black-hole spin probes.** The spin of the black hole
affects the TDE outcome: prograde encounters have smaller effective
ISCO and larger tidal radius, allowing disruption at higher black-
hole mass; retrograde encounters have larger ISCO and smaller tidal
radius. The distribution of TDE properties vs. black-hole mass may
therefore encode the spin distribution — a PRELIMINARY probe.

**6.10 TDEs in AGN and the "TDE suppression" problem.** In galaxies
with pre-existing accretion disks (AGNs), TDEs may be suppressed
because the star's orbit is perturbed by the disk or the debris is
swallowed by the existing flow. Observationally, TDE rates in AGN
hosts appear lower than in quiescent galaxies — consistent with
suppression but also with selection effects (CONTESTED).

## 7. Classification systems

- **By wavelength:** optical/UV TDEs (thermal disk emission), X-ray
  TDEs (inner disk or corona), radio TDEs (jets or outflows),
  γ-ray TDEs (jetted, e.g., Swift J1644+57).
- **By black-hole mass:** low-mass (M_BH ~ 10⁵–10⁶ M⊙, UV/optical
  peak), intermediate (10⁶–10⁷ M⊙, X-ray), high-mass (>10⁷ M⊙,
  capture-dominated, rare).
- **By outcome:** full disruption (single flare), partial disruption
  (weaker, recurring), jetted (hard X-ray/γ-ray + radio), dark
  (capture without disruption).
- **By spectral type:** thermal (blackbody-like) vs. non-thermal
  (power-law, jet-dominated).
- **By host galaxy:** quiescent vs. AGN hosts; the TDE rate may be
  suppressed in AGN due to the existing accretion disk.

## 8. Observational evidence

- **Optical/UV TDEs (DIRECTLY OBSERVED):** ASAS-SN, ZTF, ATLAS, and
  LSST have discovered hundreds of TDE candidates; the light curves
  show the characteristic t^{-5/3} decline and blackbody temperatures
  ~10⁴–10⁵ K.
- **X-ray TDEs (DIRECTLY OBSERVED):** ROSAT, Swift, Chandra, XMM-
  Newton detected X-ray flares from galactic nuclei; ASASSN-14li
  showed simultaneous UV/optical/X-ray emission peaking ~10⁴⁴ erg s⁻¹.
- **Radio TDEs (DIRECTLY OBSERVED):** VLA, ATCA, and VLBI detected
  radio emission from TDEs, interpreted as jets or outflows (e.g.,
  ASASSN-14li's radio flare).
- **Jetted TDEs (DIRECTLY OBSERVED):** Swift J1644+57 (2011) produced
  a hard X-ray/γ-ray transient with a relativistic jet; Swift
  J2058.4+0516 and AT2022cmc are similar events — only ~a dozen
  jetted TDEs known.
- **Partial TDEs (OBSERVATIONALLY INFERRED):** some TDE candidates
  show repeated flares or lower peak luminosities, consistent with
  partial disruption — PRELIMINARY.
- **TDE rate (OBSERVATIONALLY INFERRED):** the observed rate is
  ~10⁻⁵–10⁻⁴ per galaxy per year; the intrinsic rate is uncertain
  due to selection effects.
- **Black-hole mass function (OBSERVATIONALLY INFERRED):** TDEs
  probe otherwise dormant SMBHs; the TDE rate vs. galaxy properties
  constrains the SMBH occupation fraction and mass function.

## 9. Instrumentation and measurement

- **Optical/NIR surveys:** ASAS-SN, ZTF, ATLAS, LSST/Rubin, Pan-STARRS
  for discovery; follow-up spectroscopy for classification.
- **UV:** Swift-UVOT, HST/COS for UV spectra and light curves.
- **X-ray:** Swift-XRT, Chandra, XMM-Newton, NuSTAR, eROSITA for X-ray
  flares and spectra.
- **Radio:** VLA, ATCA, MeerKAT, VLBI for jet/outflow emission.
- **Gamma-ray:** Swift-BAT, Fermi-LAT for jetted TDEs.
- **Time-domain:** the Zwicky Transient Facility and LSST are building
  the statistical TDE sample.
- **Numerical simulations:** relativistic hydrodynamics and GRMHD
  for the encounter, circularization, and disk formation.

## 10. Theoretical models

- **Newtonian tidal theory:** the baseline model for r_t, fallback
  rate, and peak luminosity.
- **Relativistic encounter models:** GR simulations of the star's
  approach and disruption; the ISCO and capture modify the dynamics.
- **Circularization models:** stream-stream collisions, shocks, and
  disk formation; the efficiency and timescale are uncertain.
- **Accretion disk models:** thin disk, slim disk, ADAF for the
  fallback accretion; super-Eddington accretion may produce outflows.
- **Jet models:** Blandford–Znajek or Blandford–Payne for jetted
  TDEs; the conditions for jet launching are debated.
- **Partial disruption models:** grazing encounters produce a
  surviving core and recurring flares.
- **Population models:** the TDE rate as a function of black-hole
  mass, galaxy type, and nuclear stellar population.

## 11. Important objects and systems

- **ASASSN-14li:** the benchmark TDE; discovered by ASAS-SN in 2014;
  showed simultaneous UV/optical/X-ray emission peaking ~10⁴⁴ erg s⁻¹;
  the host galaxy is a post-starburst galaxy at ~90 Mpc.
- **Swift J1644+57:** the first jetted TDE; a hard X-ray/γ-ray
  transient with a relativistic jet; showed that TDEs can launch
  jets.
- **Swift J2058.4+0516:** another jetted TDE; similar to J1644+57.
- **AT2022cmc:** a jetted TDE discovered by ZTF; showed that jetted
  TDEs can be found at high redshift.
- **RX J1242-1119:** an early X-ray TDE candidate from ROSAT.
- **ASASSN-15oi:** a TDE in a galaxy with an AGN — tests the
  suppression of TDEs in active nuclei.
- **iPTF16fnl:** a low-luminosity TDE; constrains the low-mass end.
- **Sgr A* TDE candidates:** the Milky Way's SMBH has not had a
  confirmed TDE but the rate is being constrained.

## 12. Representative case studies

**12.1 ASASSN-14li: the benchmark TDE.** Discovered in November 2014
by ASAS-SN; showed a UV/optical flare peaking at ~10⁴⁴ erg s⁻¹ with
a blackbody temperature ~3×10⁴ K, declining as t^{-5/3}. X-ray
observations revealed a thermal component and a power-law tail;
radio observations detected a delayed flare interpreted as an
outflow or jet. The event confirmed the basic TDE picture and
provided the first detailed multi-wavelength dataset.

**12.2 Swift J1644+57: the first jetted TDE.** Detected by Swift-BAT
in March 2011; produced a hard X-ray/γ-ray transient with a
relativistic jet (Lorentz factor ~10–20); the radio afterglow
showed superluminal motion. The event demonstrated that TDEs can
launch jets and that the jet power can exceed the Eddington limit
of the disrupted star's mass — pointing to black-hole spin or
super-Eddington accretion as the power source.

**12.3 Partial TDE candidates.** Some TDE candidates show repeated
flares or lower peak luminosities, consistent with partial disruption
where only the outer layers are stripped — a predicted but
observationally rare class.

**12.4 TDE rate and SMBH demographics.** The observed TDE rate as
a function of galaxy properties constrains the SMBH occupation
fraction and the low-mass end of the SMBH mass function — an
emerging probe of black-hole demographics in the local universe.

**12.5 AT2022cmc: a high-redshift jetted TDE.** Discovered by ZTF
in 2022 at z ≈ 1.19, AT2022cmc showed a relativistic jet with
Lorentz factor Γ ≳ 10 and a peak luminosity ~10⁴⁷ erg s⁻¹ — the
most luminous TDE observed. The event demonstrated that jetted
TDEs can be detected at cosmological distances and that the jet
power can exceed the Eddington limit of the disrupted star —
pointing to black-hole spin or super-Eddington accretion as the
power source.

**12.6 The "missing" high-mass TDEs.** Theory predicts that TDEs
should be rare for M_BH ≳ 10⁸ M⊙ because stars are captured whole
rather than disrupted (the Hills mass). The observed TDE sample
indeed shows a decline at high black-hole masses — consistent
with the Hills mass cutoff. However, a few candidate high-mass
TDEs exist, possibly probing rapidly spinning black holes or
retrograde encounters — PRELIMINARY.

**12.7 TDEs and the nuclear stellar population.** The TDE rate
is sensitive to the nuclear stellar mass function; galaxies with
core-depleted profiles (e.g., core-Sérsic ellipticals) may have
lower TDE rates. Observations are beginning to constrain the
nuclear stellar population via TDE rates — a new probe of
galactic nuclei.

## 13. Current research

- LSST/Rubin will discover thousands of TDEs, building the
  statistical sample needed for demographics.
- eROSITA is performing an all-sky X-ray survey that will find
  X-ray TDEs in quiescent galaxies.
- JWST and ELTs are studying TDE hosts and the late-time emission.
- GRMHD simulations are modeling the jet-launching conditions.
- The TDE rate vs. black-hole mass is being mapped to constrain
  the SMBH mass function and occupation fraction.
- Partial TDEs and repeating TDEs are being identified.
- The connection between TDEs and AGN activity is being explored.

## 14. Competing theories

- **Circularization efficiency:** prompt vs. delayed disk formation —
  the efficiency and timescale are CONTESTED; some models predict
  super-Eddington outflows suppressing the flare.
- **Jet launching:** Blandford–Znajek (spin) vs. Blandford–Payne
  (disk) vs. accretion-powered — the mechanism for jetted TDEs is
  debated.
- **TDE rate:** the intrinsic rate is uncertain due to selection
  effects; the loss-cone physics is model-dependent.
- **Partial vs. full disruption:** the fraction of partial TDEs is
  unknown; the survival of the core is debated.
- **Hills mass and high-mass TDEs:** whether TDEs probe black holes
  above the Hills mass (via retrograde orbits or spin) is
  PRELIMINARY.
- **TDEs in AGN:** whether the presence of an accretion disk
  suppresses or enhances TDE rates is CONTESTED.

## 15. Uncertainties and observational limitations

- The circularization efficiency and disk formation timescale are
  uncertain.
- The jet-launching mechanism for jetted TDEs is not established.
- The intrinsic TDE rate has large uncertainties due to selection
  effects.
- The black-hole mass inference from TDE light curves is
  model-dependent.
- Partial TDEs are hard to distinguish from other transients.
- The role of the nuclear stellar population (mass function, binarity)
  in setting the TDE rate is uncertain.
- The connection between TDEs and SMBH spin is not well established.

## 16. Unsolved problems

- The circularization mechanism and efficiency.
- The jet-launching mechanism for jetted TDEs.
- The intrinsic TDE rate and loss-cone physics.
- The black-hole mass function probed by TDEs.
- The role of SMBH spin in TDE outcomes.
- The fraction and properties of partial TDEs.
- The connection between TDEs and AGN feedback.
- Whether TDEs can probe black holes above the Hills mass.

## 17. Interdisciplinary relationships

- SMBHs (AA-15-256): the engine and demographics.
- Accretion disks (AA-15-258): the disk formation and emission.
- Relativistic jets (AA-15-259): jetted TDEs.
- Compact binaries (AA-15-263): the stellar population context.
- Time-domain astronomy (department 25): TDE discovery.
- Galaxy evolution: the nuclear stellar population and loss cone.

## 18. Future research directions

- LSST/Rubin will discover thousands of TDEs, enabling statistical
  demographics.
- eROSITA will find X-ray TDEs in quiescent galaxies.
- JWST and ELTs will study TDE hosts and late-time emission.
- GRMHD simulations will model jet launching.
- Multi-wavelength campaigns will characterize the full TDE
  evolution.
- The TDE rate vs. black-hole mass will constrain the SMBH mass
  function.
- Partial TDEs and repeating TDEs will be identified.

## 19. Comprehensive synthesis

Relativistic tidal disruption events are the tidal destruction of
stars by supermassive black holes, producing luminous flares that
probe otherwise dormant black holes. The tidal radius sets the
characteristic scale; for the most massive black holes or certain
orbits, the encounter is relativistic and requires GR treatment. The
debris circularizes into an accretion disk that emits in UV/optical/
X-ray with a characteristic t^{-5/3} decline; a small fraction launch
relativistic jets. TDEs are being used as probes of SMBH demographics,
the nuclear stellar population, and accretion physics. The main
unsolved problems are the circularization efficiency, the jet-
launching mechanism, and the intrinsic TDE rate. With LSST and
eROSITA, TDEs will become a precision tool for black-hole astrophysics.

## 24. Partial disruptions and repeating TDEs

The full-disruption picture assumes the star is destroyed when its
pericenter r_p ≲ r_t. For impact parameters β = r_t/r_p modestly above
unity, only the star's loosely bound outer layers are stripped; the
dense core survives and can be disrupted on a subsequent orbit if its
orbit remains bound to the black hole (Guillochon & Ramirez-Ruiz 2013;
MULTI-OBSERVATION SUPPORTED as a theoretical possibility, PRELIMINARY
as an explanation of data). Partial disruptions produce weaker,
shorter flares with fallback rates steeper than t^{-5/3}, and the
surviving core may be spun up or spun down depending on angular-
momentum deposition.

The clearest candidate for a repeating partial TDE is ASASSN-14ko
(Payne et al. 2021): flares recur every ~114 days with high regularity
(DIRECTLY OBSERVED periodicity), interpreted either as a star on a
highly eccentric bound orbit returning to pericenter or as a limit
cycle of disk instabilities (CONTESTED). Other claimed repeaters
(e.g., in the ZTF nuclear-transient sample) remain ambiguous because
host-galaxy variability and dust echoes can mimic repetition.

## 25. Jet production in tidal disruptions

A small fraction of TDEs launch relativistic jets pointed near our
line of sight. The prototype is Swift J1644+57 (Burrows et al. 2011;
Levan et al. 2011): a jetted TDE at z ≈ 0.35 whose X-ray and radio
emission require bulk Lorentz factors Γ ≳ 10 and isotropic-equivalent
energies ≳ 10⁵³ erg. The event showed rapid X-ray variability on
~100 s timescales and a late-time radio afterglow consistent with an
off-axis relativistic outflow decelerating into the circumnuclear
medium. Only ~1–10% of optically selected TDEs appear to produce
jets (PRELIMINARY rate estimate; jetted TDEs may be undercounted due
to beaming and to dust obscuration).

Jet production in TDEs plausibly requires high black-hole spin plus
strong magnetic flux threading the horizon — the same ingredients as
AGN jets — combined with super-Eddington fallback accretion that can
compress and amplify the field (Tchekhovskoy et al. 2014; the
Blandford–Znajek scaling P_jet ∝ a_*² Φ_H² Ω_H²/c applies, see
relativistic_jets.md). The preference of jetted TDEs for lower-mass
black holes may reflect a threshold in M_BH above which fallback
accretion is too sub-Eddington or too slowly feeding to build a MAD
(PRELIMINARY).

## 26. The circularization problem and disk formation

The fallback stream returns to pericenter on near-parabolic orbits
and must dissipate enough orbital energy to circularize before an
accretion disk forms. Two competing pictures exist:

**Rapid circularization.** Stream self-intersections, driven by
relativistic apsidal precession of

    Δω_orbit = 6π GM_BH / [c² r_p (1 + e)]

per orbit (≈ tens of degrees for r_p ~ few r_g), cause the outgoing
and returning streams to collide; shocks thermalize orbital energy
within a few fallback times (Bonnerot et al. 2016; Sądowski et al.
2016). This picture predicts prompt disk formation and X-ray emission
within weeks–months.

**Slow circularization.** If dissipation is inefficient, the stream
forms an eccentric disk or circularizes over many orbits, delaying
peak emission and producing extended optical/UV emission from a large
photosphere at r_ph ~ 10¹⁴–10¹⁵ cm before the inner disk is revealed
in X-rays (Guillochon et al. 2014; Piran et al. 2015). The relative
fractions of prompt- vs delayed-X-ray TDEs, and their dependence on
M_BH and β, are currently being mapped by ZTF and eROSITA
(PRELIMINARY); the truth likely involves both regimes depending on
impact parameter and black-hole mass.

## 27. Rates, selection, and multi-messenger prospects

TDE rates are ~10⁻⁵–10⁻⁴ per galaxy per year in optical surveys
(STRONGLY SUPPORTED INCOMPLETE; rates depend on galaxy type, SMBH
mass function, and dust). Multi-wavelength selection is strongly
biased: optical surveys miss X-ray–bright or dust-obscured events,
while X-ray surveys miss the peak of the optical/UV light curve.
Theoretical rates from loss-cone refilling scale as
Ṁ_TDE ∝ σ_*³/(G M_BH) × (stellar density) — steeper in galaxy
properties than the observed luminosity function suggests, leaving
open questions about loss-cone depletion and secular processes.

GWs from TDEs are a speculative but possible channel: the plunging
stellar core or a surviving compact remnant emits in the
millihertz–hertz band, far below LIGO sensitivity for typical SMBHs
but potentially detectable by LISA for the most massive, closest
events (SPECULATIVE; rates too low to be guaranteed). Neutrino
emission is predicted only for jetted, super-Eddington events with
hadronic acceleration — IceCube has placed limits on TDE neutrino
fluences (PRELIMINARY). Future wide-field surveys (LSST, ULTRASAT,
eROSITA all-sky) should increase the confirmed TDE sample by an
order of magnitude, resolving the demographics questions above.
## 20. Bibliography

**Original papers:**
- Hills, J. G. (1975). "Possible power source of Seyfert galaxies and
  QSOs." Nature 254, 295–298.
- Rees, M. J. (1988). "Tidal disruption of stars by black holes of
  10⁶–10⁸ solar masses in nearby galaxies." Nature 333, 523–528.
- Phinney, E. S. (1989). "Manifestations of a massive black hole in the
  Galactic Center." in *The Center of the Galaxy*, IAU Symp. 136.
- Laguna, P., Miller, W. A., Zurek, W. H. & Davies, M. B. (1993).
  "Tidal disruption of a star by a supermassive black hole: Relativistic
  compression and nuclear ignition." ApJ 410, L83–L86.
- Komossa, S. & Greiner, J. (1999). "Discovery of a giant and rapid
  X-ray outburst from the nucleus of the galaxy RX J1242-1119."
  A&A 349, L45–L48.
- van Velzen, S. et al. (2011). "Optical discovery of 16 tidal
  disruption events." ApJ 741, 73.
- Bloom, J. S. et al. (2011). "A Relativistic Jet of Material from a
  Star Disrupted by a Black Hole." Science 333, 203–206.
- Holoien, T. W.-S. et al. (2016). "ASASSN-14li: A Tidal Disruption
  Event at 90 Mpc." MNRAS 455, 2918–2935.
- Sari, R., Kobayashi, S. & Mészáros, P. (2010). "Dust Echoes from the
  Tidal Disruption of Stars." ApJ 708, 605–611.
- Guillochon, J. & Ramirez-Ruiz, E. (2013). "Hydrodynamical Simulations
  to Determine the Feeding Rate of Black Holes by the Tidal Disruption
  of Stars." ApJ 767, 25.
- Stone, N. C., Sari, R. & Loeb, A. (2013). "Mass fallback rates and
  energy injection in tidal disruption events." MNRAS 435, 1809–1817.
- Piran, T., Svirski, G., Krolik, J. & Cheng, R. M. (2015). "Relativistic
  Tidal Disruption Events." ApJ 806, 164.

**Reviews:**
- Alexander, T. (2017). "Tidal Disruption of Stars by Supermassive
  Black Holes." ARA&A 55, 17–52.
- Gezari, S. (2021). "Tidal Disruption Events." ARA&A 59, 21–58.
- Arcavi, I. (2018). "Tidal Disruption Events: Observational and
  Theoretical Developments." Contemporary Physics 59, 53–70.

**Data/catalogues:**
- ZTF transient catalogues; ASAS-SN transient database; TNS.
- eROSITA all-sky survey; Swift-BAT transient list.

**Web resources:**
- TNS (Transient Name Server); ALeRCE broker for ZTF alerts.

## 21. Glossary

- **Tidal disruption event (TDE):** the tidal destruction of a star by
  a black hole.
- **Tidal radius (r_t):** the distance at which tidal forces exceed
  the star's self-gravity.
- **Hills mass:** the maximum black-hole mass for which a star can be
  tidally disrupted before capture.
- **Fallback rate:** the rate at which disrupted debris returns to
  pericenter; declines as t^{-5/3}.
- **Circularization:** the process by which the debris stream forms
  an accretion disk.
- **Partial disruption:** a grazing encounter that strips only the
  outer layers of the star.
- **Jetted TDE:** a TDE that launches a relativistic jet.
- **Dark TDE:** a disruption that produces little electromagnetic
  emission (e.g., direct capture).
- **Loss cone:** the region of phase space where stellar orbits
  intersect the tidal sphere.
- **Impact parameter (β):** r_t/r_p; controls the disruption
  completeness.

## 22. Equation and symbol index

| Symbol | Meaning | Units |
|--------|---------|-------|
| r_t = R_⋆(M_BH/m_⋆)^{1/3} | tidal radius | m |
| r_g = GM_BH/c² | gravitational radius | m |
| r_ISCO | innermost stable circular orbit | m |
| M_Hills ≈ 10⁸ M⊙(R_⋆/R_⊙)^{3/2}(M_⊙/m_⋆)^{1/2} | Hills mass | M⊙ |
| Ṁ_fb(t) = Ṁ_peak(t/t_min)^{-5/3} | fallback rate | M⊙ yr⁻¹ |
| t_min ~ √(r_t³/2GM_BH)(R_⋆/r_t)^{3/2} | minimum fallback time | s |
| L_peak ~ ηṀ_peak c² | peak luminosity | erg s⁻¹ |
| β = r_t/r_p | impact parameter | — |
| a_* | Kerr spin parameter | — |

## 23. Suggested further study

- Alexander (2017) ARA&A review.
- Gezari (2021) ARA&A review.
- Arcavi (2018) Contemporary Physics review.
- Stone, Sari & Loeb (2013) for fallback dynamics.
- Piran et al. (2015) for relativistic TDEs.
- Companion treatises: AA-15-256 (SMBHs), AA-15-258 (accretion),
  AA-15-259 (jets), department 25 (transients).

## 24. Observational demographics and the nuclear connection

Tidal disruption events are now established as a routine outcome of
stellar dynamics in galactic nuclei, with the Zwicky Transient Facility
(ZTF) and other wide-field surveys detecting dozens of optical/UV TDE
candidates per year [MULTI-OBSERVATION SUPPORTED]. The observed rate —
roughly 10⁻⁵–10⁻⁴ events per galaxy per year for black holes in the
~10⁶–10⁸ M⊙ range — is consistent with theoretical expectations from
loss-cone repopulation by two-body relaxation and resonant relaxation
in galactic nuclei. The peak luminosities, ~10⁴³–10⁴⁴ erg s⁻¹, and
the characteristic t^(-5/3) fallback decline are broadly consistent
with the theoretical framework, though a substantial fraction of events
show deviations: some peak earlier and decline faster (suggesting stream
self-intersection shocks dominate the early emission), some show repeated
flares or plateaus (suggesting circularization delays or stream
precession), and a subset are underluminous relative to the canonical
prediction (suggesting either lower accretion efficiency or significant
reprocessing).

The nuclear connection — whether TDEs contribute to the growth of
supermassive black holes and to the chemical enrichment of galactic
nuclei — is an active area of research. The total mass accreted in TDEs
over cosmic time depends on the black-hole occupation fraction in
low-mass galaxies (where TDE rates are highest because the Hills mass
exceeds typical SMBH masses), the duty cycle of quiescent versus active
nuclei, and the fraction of the fallback mass that is ultimately accreted
versus expelled in outflows. Current estimates suggest TDEs contribute
non-negligibly to SMBH growth in dwarf and low-mass galaxies, where
ordinary accretion is inefficient, but are subdominant for the most
massive black holes that grow primarily through gas accretion during
quasar phases [STRONGLY SUPPORTED INCOMPLETE]. The metal enrichment of
tidal debris — stellar material processed through an accretion disk and
partially ejected in winds — may also contribute to the chemical
abundances observed in galactic nuclei, though the magnitude of this
effect relative to stellar populations and AGN-driven outflows is
uncertain.

Future surveys — the Vera C. Rubin Observatory's Legacy Survey of Space
and Time (LSST), which is expected to detect hundreds to thousands of
TDEs per year, and next-generation X-ray and radio facilities — will
transform TDEs from rare curiosities into a statistical population,
enabling precise measurements of the SMBH mass function in low-mass
galaxies, the occupation fraction of black holes in dwarf galaxies, and
the demographics of relativistic versus thermal TDEs. These measurements
will directly test models of black-hole seed formation and the role of
TDEs in early black-hole growth, connecting this phenomenon to the
formation of the first supermassive black holes.

