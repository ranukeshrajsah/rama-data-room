---
domain_id: AA-15-257
title: Black Hole Formation
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-compact15
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/15_COMPACT_OBJECTS/black_hole_formation.md
document_type: document
last_reviewed: 2026-11-24
---

# Black Hole Formation

## Abstract

Black holes form through at least four physically distinct channels whose
relative contributions differ across the stellar, intermediate, and
supermassive mass regimes. Stellar-mass black holes are the end products of
failed supernovae: the iron core of a massive star collapses, and if the
dynamics cannot launch a successful explosion (or the explosion energy is
insufficient to unbind the envelope), the core collapses to a compact object
above the maximum neutron-star mass. Intermediate-mass black holes (IMBHs,
~10²–10⁵ M⊙) may form by stellar collisions in dense clusters or as the
direct-collapse seeds of early quasars. Supermassive black holes grow from
seeds — either light (~10–100 M⊙) stellar remnants accreting near or above
the Eddington limit, or heavy (~10⁴–10⁶ M⊙) direct-collapse black holes
(DCBHs) born in metal-free gas halos — through accretion and mergers. This
treatise covers the collapse dynamics that produce the seed, the progenitor
mass ranges (from the well-measured stellar-mass channel to the inferred
SMBH channel), the role of metallicity, rotation, and binarity, the
observational evidence from gravitational-wave events (GW150914,
GW170817-neutron-star constraints), disappearing-star surveys, and the
theoretical frontiers of IMBH and DCBH formation.

**Keywords:** black hole formation, stellar-mass black hole, failed
supernova, direct collapse, intermediate-mass black hole, gravitational-wave
progenitors, metallicity, core collapse

## 1. Definition and scope

Black-hole formation here means the irreversible collapse of a self-gravitating
configuration into a region bounded by an event horizon, in contrast to
neutron-star formation (equation-of-state-supported remnant). The scope is the
*formation event* — the collapse, the conditions that decide between
successful supernova explosion and failed collapse, and the seeds of larger
black holes. It does not cover steady accretion growth (AA-15-258) or the
thermodynamics of the resulting hole (AA-15-260). Companion treatises:
core-collapse supernovae (AA-14-231), gravitational collapse (AA-15-262),
compact binaries (AA-15-263), gravitational waves (department 24).

## 2. Historical origins

The concept has three roots. (i) General relativity: Schwarzschild (1916)
showed the vacuum field equations admit an event-horizon solution;
Oppenheimer & Snyder (1939) demonstrated that a pressureless spherical dust
ball collapses through its Schwarzschild radius in finite comoving time,
forming a black hole — the first rigorous collapse solution. Oppenheimer &
Volkoff (1939) shortly after showed neutron stars as an alternative endpoint.
(ii) Stellar evolution theory: the Chandrasekhar (1931) mass limit and
Burbidge, Burbidge, Fowler & Hoyle (1957) nucleosynthesis established the
burning sequence leading to iron cores; Colgate & White (1966) and Arnett
(1966) developed the collapse–bounce–shock picture. (iii) Observation:
Baade & Zwicky (1934) proposed supernovae leave neutron stars; the 1970s–80s
established that X-ray binaries and AGN required compact accretors; the
first dynamical black-hole mass measurement came from Cygnus X-1 (Webster &
Murdin 1972; Bolton 1972). Gravitational-wave astronomy (GW150914, 2015)
provided the first direct detection of merging black holes and hence
direct evidence of stellar-mass BH formation; LIGO/Virgo/KAGRA now catalog
hundreds of mergers.

## 3. Development of scientific understanding

The field matured along several axes. The stellar-mass channel was framed by
the "failed supernova" or "direct collapse to black hole" literature: Woosley
& Weaver (1995) and Fryer (1999, 2004) showed that the mass of the iron core
and the explosion energy determine whether the shock unbinds the envelope —
producing a neutron star — or fails, leaving a black hole with fallback
growth. Heger, Woosley, & Spruit and later Limongi & Chieffi mapped
progenitor mass, metallicity, and rotation onto remnant type. Observational
support grew: the mass gap between ~2–5 M⊙ neutron stars and ~5–6 M⊙
stellar black holes suggested a bimodal remnant distribution; disappearing-
star searches (e.g., in M81, N6946-BH1 — though that case is CONTESTED and
later attributed to a luminous blue variable eruption or a low-luminosity
transient; treat as PRELIMINARY) attempted to catch failed SNe. LIGO's
GWTC catalog established the merging-BH mass distribution directly (peak
near ~10 M⊙ with a tail to ~50–80 M⊙), constraining formation via the
pair-instability and pulsational-pair-instability mass gaps. The IMBH and
DCBH channels remain largely theoretical, constrained indirectly by
dynamical friction, cluster evolution, and high-redshift quasar demographics.

## 4. Fundamental physical principles

- **Chandrasekhar limit and core growth.** The degenerate iron core approaches
  ~1.4 M⊙ (modified by temperature, electron fraction, and rotation); when
  electron capture and photodisintegration remove pressure support, collapse
  proceeds. The final remnant mass depends on the core's entropy structure
  and the explosion's success.
- **Explosion energy vs. binding energy.** The shock is revived by neutrino
  heating (the delayed mechanism); whether the explosion ejects the envelope
  is decided by comparing the diagnostic explosion energy (~10⁵¹ erg) with
  the binding energy of the H/He envelope. If the envelope is too massive or
  too tightly bound (high metallicity increases wind loss paradoxically
  *reducing* fallback; low metallicity retains massive H envelopes —
  O'Connor & Ott 2011; Ertl et al. 2016), the outcome is a black hole.
- **Fallback and direct collapse.** Material that fails to escape returns on
  a free-fall timescale and accretes onto the proto-compact object, growing
  the remnant and potentially pushing it above the maximum neutron-star mass.
- **Compactness parameter.** ξ_M = (M/M⊙)/(R(M_bary= M)/1000 km) characterizes
  how steeply the core's density profile declines; higher compactness favors
  black-hole formation and failed explosions (O'Connor & Ott 2011).
- **Pulsational and pair-instability limits.** Stars with helium-core masses
  ~30–60 M⊙ undergo pair-instability supernovae that leave no remnant; very
  massive stars (~60–130 M⊙ He core) may collapse directly to IMBHs of
  ~50–500 M⊙ without a visible SN; these thresholds are model-dependent
  (CONTESTED, metallicity-sensitive).
- **General-relativistic collapse.** Whether the collapsed core exceeds the
  maximum stable neutron-star mass (~2–3 M⊙, equation-of-state dependent) is
  the deciding criterion for black-hole formation (AA-15-262).

## 5. Mathematical foundations

**5.1 The Chandrasekhar mass.** For a completely degenerate electron gas,

    M_Ch = ω³⁰⁰⁰ (ħc/G)^{3/2} (1/μ_e m_H)² ≈ 1.44 M⊙  (μ_e = 2 for fully
    ionized iron-group matter),

where the numerical factor ω depends on composition/rotation. Dimensional
check: (ħc/G)^{3/2} has units of mass. This is an exact relativistic result
for the idealized model; real collapsing cores deviate (temperature,
neutronization) — labeled THEORETICALLY DERIVED.

**5.2 Maximum neutron-star mass.** Stability requires dM/dρ_c > 0 along the
TOV sequence; the maximum mass depends on the unknown high-density equation
of state. Observations constrain it: PSR J0740+6620 ≈ 2.08 ± 0.07 M⊙
(May 2020, Cromartie et al.); GW170817 tidal deformability bounds it to
≲2.3 M⊙ (90% credible, preliminary). Range ~2.0–3.0 M⊙ is THEORETICALLY
DERIVED and EOS-dependent.

**5.3 Fallback growth estimate.** If a fraction f_fb of the progenitor's mass
at collapse (envelope + core) falls back within the explosion timescale,

    M_BH ≈ M_core + f_fb M_env,

with f_fb determined by explosion energy E_exp vs. binding energy
E_bind = ∫GM(r)/r dm. For typical parameters, f_fb ranges 0 (successful
explosion) to ~1 (failed SN / direct collapse). Empirically, the observed
stellar-BH mass function peaks ~10 M⊙ and extends to ~40–80 M⊙
(OBSERVATIONALLY INFERRED from GWTC).

**5.4 Pair-instability threshold.** When central temperature and density
reach ~10⁹ K and ~10⁶ g cm⁻³, γ-ray photodisintegration reduces Γ₁ below
the stability value 4/3, triggering explosive oxygen burning. The condition
for pair-instability occurs when the core's adiabatic index dips:

    Γ₁ < 4/3  when  e⁺e⁻ pairs form in thermal equilibrium.

The helium-core-mass window for PISN disruption is roughly
30 ≲ M_He/M⊙ ≲ 60–80 (model-dependent); above it, the collapse may proceed
to an IMBH (~10²–10³ M⊙) — SPECULATIVE/CONTESTED.

**5.5 Dynamical-friction timescale for seed growth by mergers.** For a seed
of mass M embedded in a stellar background of density ρ and velocity
dispersion σ,

    t_df ≈ (v³ / (4π G² M ρ ln Λ)) × f(e)

giving ~10⁷–10⁸ yr for M ~ 10² M⊙ seeds in dense cluster cores (10⁵–10⁶
M⊙ pc⁻³) — relevant to IMBH formation via runaway collisions (Portegies
Zwart & McMillan 2002).

## 6. Physical mechanisms

**6.1 The delayed neutrino mechanism.** Collapse → bounce → shock launch →
stall → neutrino heating revives the shock over ~100–500 ms → explosion if
the energy deposited exceeds the binding energy. Failure modes: low
neutrino luminosity (low accretion rate), high accretion ram pressure
(steep density profiles / high compactness), or rapid rotation altering the
geometry.

**6.2 Fallback.** Material inside the shock that fails to reach escape
velocity returns to the proto-neutron star within seconds to days;
accretion at super-Eddington rates can drive a transient then leave a
more massive remnant.

**6.3 Direct collapse / failed supernova.** For sufficiently massive cores
(≳40–50 M⊙ zero-age mass at low Z, or with high compactness), no successful
explosion occurs: the core collapses, neutrinos carry off binding energy,
the envelope accretes for days–months, and the whole star effectively
becomes a black hole with little or no optical transient (a "failed SN";
theoretical, STRONGLY SUPPORTED INCOMPLETE observationally).

**6.4 Runaway collisions in clusters.** In dense young clusters
(10⁵–10⁶ M⊙ pc⁻³), mass segregation brings massive stars to the core;
physical collisions build a supermassive star (~10³–10⁴ M⊙) that collapses
to an IMBH (Portegies Zwart & McMillan 2002; Giersz et al.).

**6.5 Direct-collapse black holes (DCBHs).** In metal-free gas within
atomic-cooling halos (virial T ≳ 10⁴ K, M_halo ~ 10⁷–10⁸ M⊙) at z ~ 15–20,
if H₂ cooling is suppressed (by Lyman–Werner radiation or a strong UV
background), the gas collapses monolithically to ~10⁴–10⁶ M⊙ without
fragmenting into stars — a heavy seed for SMBHs (Bromm & Loeb 2003;
THEORETICALLY DERIVED; observational confirmation PRELIMINARY).

**6.6 Pair-instability collapse.** Stars in the PISN mass window explode
completely (no remnant); just above the window, collapse can produce IMBHs
~10²–10³ M⊙ without a successful explosion — a proposed channel for
IMBH seeds (e.g., R136a1 discussions; CONTESTED).

**6.7 Metallicity and stellar winds.** Metallicity strongly affects
black-hole formation: at low Z, stellar winds are weaker, so massive
stars retain more mass and produce heavier black holes; at high Z,
strong winds strip the envelope, reducing the final BH mass. This
explains the observed preference for LIGO events in low-metallicity
environments and the higher BH masses in early-universe analogs.
The metallicity dependence is a key input to population-synthesis
models and is constrained by GW observations (MULTI-OBSERVATION
SUPPORTED).

**6.8 Binarity and mass transfer.** Most massive stars are in binaries;
mass transfer can strip the envelope, alter the core structure, and
change the collapse outcome. The "ultra-stripped" channel produces
low-mass cores that explode as weak SNe with small kicks — the
progenitors of merging NS–NS binaries (Tauris et al. 2013).
Binarity also enables the formation of close BH–BH binaries that
merge within a Hubble time.

## 7. Classification systems

- **By mass:** stellar-mass (≲10² M⊙), intermediate-mass (10²–10⁵ M⊙),
  supermassive (≳10⁵ M⊙). Boundaries are conventional.
- **By formation channel:** failed-SN/fallback (stellar), runaway cluster
  collisions (IMBH), pair-instability/direct-collapse (IMBH/heavy seed),
  DCBH (heavy seed), merger-grown SMBH.
- **By progenitor:** single vs. binary evolution; isolated vs. cluster vs.
  galactic-center environment; metallicity Z/Z⊙.
- **By observational signature:** GW chirp mass, X-ray binary companion,
  TDE host (AA-15-264), or none (isolated, invisible).

## 8. Observational evidence

- **Gravitational waves (DIRECTLY OBSERVED):** GW150914 (Sept 14, 2015)
  — first detection, component masses ~36 + 29 M⊙ merging to ~62 M⊙,
  establishing stellar-mass black holes exist and merge; GWTC-1 through
  GWTC-4 catalogs now include ~90 confident events with a mass distribution
  peaked ~10 M⊙, tail to ~50–80 M⊙ (e.g., GW190521: components ~66 + 85 M⊙,
  final ~142 M⊙ — the most massive confirmed merger, PRELIMINARY until
  population inference). The "mass gap" between ~2–5 M⊙ NS and ~5–6 M⊙ BH
  is becoming statistically established (PRELIMINARY).
- **X-ray binaries (DIRECTLY OBSERVED):** dynamical mass functions establish
  stellar BHs in systems like Cygnus X-1 (~21 M⊙), LMC X-1, M33 X-7, and the
  "ultraluminous" candidates (e.g., M82 X-1 candidate IMBH ~4×10²–10³ M⊙ —
  model-dependent, CONTESTED).
- **Failed-SN candidates (OBSERVATIONALLY INFERRED/PRELIMINARY):**
  N6946-BH1 (disappeared star 2009; later explained as a luminous blue
  variable — CONTESTED); searches for disappearing red supergiants in M31,
  M33, and the Local Group continue (e.g., work of Kochanek, Adams).
- **IMBH candidates:** globular-cluster kinematics (47 Tuc, ω Cen, G1) —
  several claims are CONTESTED by mass–segregation and pulsar analyses;
  HLX-1 in ESO 243-49 (peak L ~10⁴² erg s⁻¹, requires M ≳ 10⁴ M⊙ if
  isotropic Eddington) — OBSERVATIONALLY INFERRED but accretion-rate
  assumptions debated.
- **High-redshift quasars (OBSERVATIONALLY INFERRED):** z > 6 quasars imply
  seeds must exist by z ~ 15–20; J1342+0928 at z = 7.54 hosts a ~8×10⁸ M⊙
  BH ~690 Myr after the Big Bang — constraining formation models
  (PRELIMINARY).

## 9. Instrumentation and measurement

- **LIGO/Virgo/KAGRA interferometers:** directly measure chirp masses and
  component masses of merging compact objects; ~10–100 Hz band.
- **X-ray observatories:** Chandra, XMM-Newton, NuSTAR, Swift for XRB
  spectroscopy and timing (QPOs as mass diagnostics — model-dependent).
- **Optical/NIR surveys:** ZTF, ATLAS, LSST for disappearing-star and
  transient searches; JWST for high-z quasar hosts and proto-galaxies.
- **Adaptive optics + integral-field spectroscopy:** dynamical masses in
  globular clusters and dwarf galaxies (e.g., NGC 6397, M15, M31 nucleus
  candidates).
- **Radio pulsar timing:** pulsar accelerations in clusters constrain
  central masses (e.g., pulsars in 47 Tuc and Terzan 5; NANOGrav for SMBH
  binaries).
- **Numerical simulations:** core-collapse (FLASH, FORNAX, CHIMERA, GR1D),
  stellar evolution (MESA, KEPLER), cluster dynamics (NBODY6++,
  CMC/GPU), and cosmological zoom-ins (AREPO, RAMSES, ENZO, GADGET).

## 10. Theoretical models

- **Core-collapse simulations:** multi-D neutrino-radiation-hydrodynamics
  (e.g., Janka; Burrows; Müller; Vartanyan; Summa) determine explosion vs.
  failure; outcome sensitive to progenitor compactness and explosion energy.
- **Stellar evolution grids:** MESA and KEPLER provide progenitor → remnant
  maps as a function of M_ZAMS, Z, and rotation (e.g., Limongi & Chieffi
  2018; Sukhbold et al. 2016 — the latter predicts a black-hole mass
  distribution; note Sukhbold et al. 2018 found non-monotonic remnant masses
  due to shell burning, a debated result).
- **Cluster formation models:** NBODY + stellar-evolution coupled codes
  (CMC; MOCCA) track runaway collisions and IMBH formation; results depend
  on initial mass segregation, binary fraction, and metallicity.
- **Direct-collapse models:** 3D cosmological zoom-ins (Latif, Schleicher,
  Regan) show whether Lyman–Werner irradiation and halo mass permit
  monolithic collapse vs. fragmentation; requires fine-tuned conditions —
  DCBH formation efficiency is CONTESTED.
- **Super-Eddington seed growth:** slim-disk models allow Ṁ ≫ Ṁ_Edd for
  stellar seeds to reach 10⁹ M⊙ by z ~ 7; whether sustained supercritical
  accretion is viable is STRONGLY SUPPORTED INCOMPLETE.

## 11. Important objects and systems

- **GW150914:** first detected BH merger; component masses ~36 + 29 M⊙;
  final ~62 M⊙; established that such heavy BHs form.
- **GW190521:** heaviest confirmed merger (~142 M⊙ final); components in
  the ~50–90 M⊙ range suggest formation above the classical PISN gap —
  PRELIMINARY.
- **GW170817:** neutron-star merger (not a BH, but constrains the maximum
  NS mass and thus the BH formation threshold; also produced the kilonova
  AT2017gfo and confirmed r-process nucleosynthesis).
- **Cygnus X-1:** first dynamically confirmed stellar BH; M ≈ ~21 M⊙
  (Orosz et al. 2011; later ~19–21 M⊙) — one of the most massive known.
- **M82 X-1:** ULX candidate IMBH; if Eddington-limited, M ~ 4×10²–10³ M⊙ —
  CONTESTED.
- **HLX-1 (ESO 243-49):** hyperluminous X-ray source; L_peak ~10⁴² erg s⁻¹
  implies M ≳ 10⁴ M⊙ if isotropic — a leading IMBH candidate but with
  beaming/IMBH-accretion-model uncertainties.
- **47 Tucanae:** globular cluster with a claimed IMBH ~2×10³ M⊙ —
  CONTESTED by pulsar-timing analyses that found no evidence for a central
  mass.
- **R136a1:** most massive known star (~200–300 M⊙, model-dependent);
  relevant to the upper stellar-mass limit and possible IMBH precursors.
- **Sgr A* progenitors:** the Milky Way's SMBH presumably grew from an
  early seed; no direct progenitor identified.

## 12. Representative case studies

**12.1 GW150914 formation channel.** Component masses are consistent with
isolated binary evolution of two ~40 M⊙ stars at moderate-to-low metallicity
with weak winds, or with dynamical assembly in a dense cluster. The event
demonstrated that black-hole binaries merge within a Hubble time and that
heavy stellar BHs exist.

**12.2 Failed-SN search in nearby galaxies.** Surveys of M31 and M33
(NGC 300) monitor red supergiants for disappearance; candidate events are
rare and often reclassified as eruptive variables — the channel remains
OBSERVATIONALLY INFERRED with few confirmed cases.

**12.3 HLX-1 as an IMBH probe.** If the source's luminosity is truly
isotropic and Eddington-limited, its mass is ~10⁴ M⊙; alternative models
invoke super-Eddington stellar-mass accretion or beaming — illustrating the
degeneracy that makes IMBH confirmation difficult.

**12.4 Pair-instability supernovae.** Candidate events (e.g., SN 2007bi —
a hydrogen-free superluminous SN interpreted as a PISN; later analyses
debate the classification — CONTESTED) probe the mass range where complete
disruption leaves no remnant.

## 13. Current research

- LIGO/Virgo/KAGRA O4 and future observing runs will roughly double the
  catalog, sharpening the mass function and testing the low/high-mass gaps.
- Disappearing-star searches with ZTF, ATLAS, and LSST aim to detect failed
  SNe in real time.
- JWST spectroscopy of z > 6 quasar hosts constrains seed masses and
  accretion rates (JADES, CEERS programs).
- Gravitational-wave memory and eccentric-merger searches probe
  dynamical-formation channels in clusters.
- Pulsar timing in globular clusters continues to test IMBH claims;
  NANOGrav 15-yr results (2023) detected the nanohertz stochastic
  background plausibly from SMBH binaries.
- Population-synthesis models (COMPAS, COSMIC, POSYDON) increasingly
  predict which channels dominate GW source production.

## 14. Competing theories

- **Stellar-BH mass function:** does the observed peak at ~10 M⊙ reflect
  the maximum NS mass plus a mass-gap, or a smooth distribution? GWTC data
  support a bimodal gap (PRELIMINARY, CONTESTED).
- **IMBH existence:** are the claimed IMBHs (HLX-1, globular clusters)
  real, or explained by super-Eddington accretion/beaming? CONTESTED.
- **DCBH efficiency:** can the required fine-tuning of Lyman–Werner flux
  and halo mass produce enough seeds for the observed quasar population?
  PRELIMINARY.
- **Failed-SN fraction:** what fraction of massive stars produce visible
  SNe vs. disappear? Estimates range ~10–30% for the most massive
  progenitors — STRONGLY SUPPORTED INCOMPLETE.
- **Upper mass limit of stars:** whether stars can form above ~150–300 M⊙
  (set by radiation pressure) is debated; R136a1 challenges the limit.

## 15. Uncertainties and observational limitations

- The maximum neutron-star mass (and hence the BH threshold) is uncertain
  at ~10–20% because the high-density EOS is unknown.
- GW chirp-mass measurements assume GR waveform templates; systematic
  uncertainties in the source-frame mass are ~few %.
- Failed-SNe are by definition optically faint and may be missed;
  selection effects are large.
- IMBH masses from kinematics depend on mass segregation and binary
  population assumptions.
- High-z quasar masses are model-dependent (virial calibrations,
  super-Eddington corrections).
- Metallicity effects on winds and thus BH mass are strong but uncertain.

## 16. Unsolved problems

- The exact fraction and mass distribution of failed supernovae.
- Whether IMBHs exist as a distinct population and how they form.
- The seed mechanism and growth history of the first SMBHs.
- The role of metallicity, rotation, and binarity in setting the stellar BH
  mass function.
- Whether pair-instability and pulsational-pair-instability gaps appear in
  the observed GW mass distribution.
- The connection between cluster dynamics and GW source production.

## 17. Interdisciplinary relationships

- Stellar evolution (departments 13–14): progenitor physics determines the
  collapse outcome.
- General relativity (department 21): collapse dynamics, horizons.
- Gravitational waves (department 24): the observational channel that
  established stellar-BH formation.
- Compact objects (AA-15-258/260): accretion and thermodynamics of the
  formed holes.
- Cosmology (departments 19–20): SMBH seeds and high-z growth.
- Nuclear astrophysics: r-process sites (kilonovae), nucleosynthesis in
  collapsars.

## 18. Future research directions

- Next-generation GW detectors (Cosmic Explorer, Einstein Telescope) will
  detect IMBH mergers and higher-redshift stellar mergers.
- LISA will probe SMBH seeds at z ≳ 5 and IMBH formation channels.
- Time-domain surveys will increase failed-SN and PISN discoveries.
- 3D core-collapse simulations with full neutrino transport and rotation
  are converging on predictive explosion-failure criteria.
- JWST and ELTs will directly probe DCBH candidates and high-z quasar seeds.

## 19. Comprehensive synthesis

Black-hole formation is a multi-channel process. The stellar-mass channel
is now anchored by gravitational-wave observations: heavy progenitors
undergo core collapse, and whether a successful supernova explodes
determines whether the remnant is a neutron star or black hole, with
fallback accretion setting the final mass. Intermediate-mass black holes
remain theoretically plausible through cluster collisions or
pair-instability collapse but lack unambiguous detection. Supermassive
black holes require seeds — either light stellar remnants grown by
super-Eddington accretion or heavy direct-collapse objects — and then
accretion and mergers. The frontier is connecting the seed mechanism to the
observed population of z > 6 quasars and determining whether failed
supernovae and IMBHs are common or rare.

## 24. Formation Channels: Transients, Progenitors, and Population Constraints

### Core-collapse channels and their transients

Black-hole formation in massive stars proceeds through several channels
with distinct observational signatures:

- **Successful supernova with fallback**: the explosion launches a shock
  that fails to unbind the outer layers; a fraction f_fb of the
  progenitor mass falls back onto the proto-neutron star, pushing it
  over the maximum mass and forming a black hole (Fryer 1999; Fryer &
  Kalogera 2001). The transient is a normal or subluminous Type II/Ic
  supernova with a relatively low ⁵⁶Ni yield. The amount of fallback
  correlates with progenitor compactness ξ_M (O'Connor & Ott 2011).
- **Failed supernova**: for very massive or compact progenitors the
  shock stalls entirely, producing no optical transient — only a
  neutrino burst and a faint infrared echo from shock breakout in the
  surrounding wind. The disappearance of the red supergiant
  N6946-BH1 (Adams et al. 2017, ApJ 839, 2) is the leading candidate
  for a failed SN, though the interpretation is debated.
- **Direct collapse**: in extremely metal-poor or rapidly rotating
  stars, the entire star collapses without a supernova transient,
  producing a black hole with essentially the full progenitor mass.
  This channel is invoked for pair-instability-avoiding stars and for
  producing the most massive GW merger components (see stellar_mass_
  black_holes.md).
- **Electron-capture supernovae**: in the narrow mass range where
  electron captures on ²⁴Mg and ²⁰Ne trigger collapse, the outcome is
  typically a neutron star, but borderline cases may produce low-mass
  black holes or unusually massive neutron stars (Nomoto 1984, 1987).

### Pair-instability and pulsational pair-instability limits

Stars with helium-core masses ~64–133 M☉ undergo pair-instability
supernovae (PISNe): γ-rays convert to e⁺e⁻ pairs, reducing pressure and
triggering explosive oxygen burning that completely disrupts the star
(Heger & Woosley 2002; Heger et al. 2003). This carves out the
~60–120 M☉ black-hole mass gap seen in GW mergers. Stars in the range
~40–64 M☉ experience pulsational pair instability (PPI; Woosley 2017;
Leung et al. 2019), which ejects shells and reduces the final black
hole mass, smoothing the lower edge of the gap. The observed gap
between ~45–60 M☉ in GWTC-3 is consistent with these limits but its
exact boundaries remain model-dependent on metallicity and rotation.

### Dynamical and environmental channels

- **Dynamical mergers in dense clusters**: repeated mergers in globular
  clusters or nuclear star clusters can build intermediate-mass black
  holes through hierarchical growth (see
  intermediate_mass_black_holes.md; Kremer et al. 2020).
- **AGN disk migration**: black holes embedded in active galactic
  nucleus accretion disks can migrate and merge efficiently, producing
  the high-mass, high-spin outliers in the GW catalog (McKernan et al.
  2018; Yang et al. 2019).
- **Population III remnants**: the first stars (M ~ 100–300 M☉,
  essentially metal-free) may leave behind massive black holes that
  serve as seeds for supermassive black holes; whether their masses
  fall in the stellar-mass or IMBH range depends on rotation and
  fallback (Hirano et al. 2014; Hartwig et al. 2016).

### Natal kicks and spatial distribution

Black holes receive natal kicks from asymmetric supernova ejecta and
neutrino emission, but the kicks are systematically smaller than those
of neutron stars. Population-synthesis studies (Repetto et al. 2012;
Klencki et al. 2020) find typical BH kicks of ~40–100 km/s versus
~400 km/s for NSs, because fallback accretion damps the asymmetry
(Fryer et al. 2012). This explains why XRB black holes remain in the
disk while many neutron-star binaries are ejected to high Galactic
latitudes. The kick distribution directly affects the spatial
clustering of black-hole binaries and the retention fraction in
globular clusters — critical inputs for predicting the IMBH merger
rate.

(Evidence status: channel taxonomy is MULTI-OBSERVATION SUPPORTED;
N6946-BH1 as failed SN is CONTESTED; PISN gap boundaries are
THEORETICALLY DERIVED; kick velocities are
OBSERVATIONALLY INFERRED; AGN-disk channel is PRELIMINARY.)
## 20. Bibliography

**Original papers:**
- Schwarzschild, K. (1916). "Über das Gravitationsfeld eines
  Massenpunktes..." Sitzungsberichte der Königlich Preussischen Akademie
  der Wissenschaften.
- Oppenheimer, J. R. & Snyder, H. (1939). "On Continued Gravitational
  Contraction." Phys. Rev. 56, 455–459.
- Oppenheimer, J. R. & Volkoff, G. M. (1939). "On Massive Neutron Cores."
  Phys. Rev. 55, 374–381.
- Baade, W. & Zwicky, F. (1934). "On Super-Novae." PNAS 20, 259–263.
- Chandrasekhar, S. (1931). "The Maximum Mass of Ideal White Dwarfs."
  ApJ 74, 81–82.
- Colgate, S. A. & White, R. H. (1966). "The Hydrodynamic Behavior of
  Supernovae Explosions." ApJ 143, 626–681.
- Arnett, W. D. (1966). "Gravitational collapse and weak interactions."
  Can. J. Phys. 44, 2553–2595.
- Woosley, S. E. & Weaver, T. A. (1995). "The Evolution and Explosion of
  Massive Stars. II." ApJS 101, 181.
- Fryer, C. L. (1999). "Mass Limits for Black Hole Formation." ApJ 522,
  413–418.
- Fryer, C. L. et al. (2012). "Compact Remnant Mass Function: Dependence
  on the Explosion Mechanism and Metallicity." ApJ 749, 91.
- Sukhbold, T. et al. (2016). "What Is the True Multiplicity of Massive
  Stars?" ApJ 821, 38.
- Ertl, T. et al. (2016). "A Two-Parameter Criterion for Classifying the
  Explodability of Massive Stars by the Neutrino-Driven Mechanism."
  ApJ 818, 96.
- O'Connor, E. & Ott, C. D. (2011). "Black Hole Formation in Failing
  Core-Collapse Supernovae." ApJ 730, 70.
- Bromm, V. & Loeb, A. (2003). "Formation of the First Supermassive Black
  Holes." ApJ 596, 34–46.
- Portegies Zwart, S. F. & McMillan, S. L. W. (2002). "The Runaway Growth
  of Intermediate-Mass Black Holes in Dense Star Clusters." ApJ 576,
  899–904.
- Fryer, C. L. & Kalogera, V. (2001). "The Maximum Mass of a Neutron Star."
  ApJ 554, 548–554 [UNVERIFIED details].

**Reviews:**
- Janka, H.-T. (2012). "Explosion Mechanisms of Core-Collapse Supernovae."
  Annu. Rev. Nucl. Part. Sci. 62, 407–451.
- Smartt, S. J. (2009). "Progenitors of Core-Collapse Supernovae."
  ARA&A 47, 63–106.
- Belczynski, K. et al. (2020). "Evolutionary roads leading to low
  compact object masses." A&A 636, A104.
- Inayoshi, K., Visbal, E. & Haiman, Z. (2020). "The Assembly of the First
  Massive Black Holes." ARA&A 58, 27–96.

**Data/catalogues:**
- GWTC-1/2/3/4 (LIGO–Virgo–KAGRA collaborations; GWOSC public releases).
- 10 M⊙-peak mass-function analyses (e.g., Abbott et al. 2023, PRX).
- ATLAS of u/v/i-bright transients; ZTF Bright Transient Survey.

**Web resources:**
- GWOSC (gwosc.org); Gravitational Wave Open Science Center.
- Compas/COSMIC population-synthesis documentation.

## 21. Glossary

- **Failed supernova:** core collapse that produces a black hole without a
  successful explosion.
- **Fallback:** material that fails to escape the explosion and accretes
  onto the proto-compact object.
- **Compactness parameter:** ξ_M measures core density-profile steepness;
  high ξ favors failed explosions.
- **IMBH:** intermediate-mass black hole, ~10²–10⁵ M⊙.
- **DCBH:** direct-collapse black hole — heavy seed formed by monolithic
  metal-free gas collapse.
- **PISN:** pair-instability supernova — complete disruption of a very
  massive star, leaving no remnant.
- **PPISN:** pulsational pair-instability supernova — repeated mass
  ejection before final collapse.
- **Chirp mass:** M_chirp = (m₁m₂)^{3/5}/(m₁+m₂)^{1/5}, the mass parameter
  best measured by GW inspiral.
- **TOV:** Tolman–Oppenheimer–Volkoff — hydrostatic equilibrium in GR.

## 22. Equation and symbol index

| Symbol | Meaning | Units |
|--------|---------|-------|
| M_Ch ≈ 1.44 M⊙ | Chandrasekhar mass | M⊙ |
| ξ_M | compactness parameter | dimensionless |
| f_fb | fallback fraction | — |
| M_He | helium-core mass | M⊙ |
| Γ₁ | adiabatic index | — |
| t_df | dynamical friction timescale | yr |
| M_chirp | chirp mass | M⊙ |
| M_max,NS | maximum neutron-star mass | M⊙ |

## 23. Suggested further study

- Janka (2012) ARA&A for the explosion mechanism.
- Inayoshi, Visbal & Haiman (2020) for SMBH seeds.
- GWTC papers and population-inference studies (e.g., Talbot & Thrane
  2018) for the BH mass function.
- Related: AA-14-231 (core-collapse SNe), AA-15-262 (gravitational
  collapse), AA-15-263 (compact binaries), AA-15-256 (SMBHs).

## 24. Observational constraints on the stellar-mass black-hole mass spectrum

The mass distribution of stellar-mass black holes — the endpoint of
single- and binary-star evolution — is now measured directly through
gravitational-wave observations of compact-binary mergers, providing a
population-level complement to the electromagnetic mass function derived
from X-ray binaries. The gravitational-wave transient catalog (GWTC)
releases from LIGO–Virgo–KAGRA constrain the merging black-hole mass
function, which rises steeply toward lower masses, shows a notable decline
or gap around roughly 45–50 M⊙ (interpreted as the pair-instability
supernova mass gap, though its sharpness remains debated), and extends to
primary masses of at least 80–90 M⊙ with declining rate. The inferred
merger-rate density at redshift zero is approximately tens of events per
cubic gigaparsec per year [MULTI-OBSERVATION SUPPORTED].

Electromagnetic measurements of black-hole masses in X-ray binaries give a
partially complementary picture. Dynamical masses measured through radial
velocities of companion stars, disk-line spectroscopy, and ellipsoidal
variations cluster around roughly 5–15 M⊙ for transient black-hole
binaries, with the most massive well-measured systems near 15–20 M⊙. The
apparent absence of black holes below about 5 M⊙ in X-ray binaries — the
"mass gap" between the heaviest neutron stars (~2.3 M⊙) and the lightest
black holes — is now challenged by gravitational-wave events such as
GW190814 (secondary component ~2.6 M⊙, nature ambiguous) and several
low-mass compact mergers whose components lie within or near the gap
[CONTESTED]. Whether the gap is physical — reflecting the supernova
explosion mechanism and the maximum neutron-star mass — or an
observational selection effect remains unresolved.

Several systematic uncertainties limit these inferences. Gravitational-wave
population analyses must model selection effects (heavier systems are
detectable to larger distances), the uncertain redshift evolution of the
merger rate, and possible contamination from neutron-star–black-hole and
ambiguous low-mass events. X-ray binary mass measurements carry their own
systematics: distance uncertainties, inclination-angle degeneracies, and
the possibility that some "black hole" candidates are actually heavy
neutron stars or black-hole mimics. Joint electromagnetic–gravitational
population synthesis — forward-modeling both merger catalogs and X-ray
binary populations from common star-formation and binary-evolution
assumptions — is an active frontier, with the goal of reconciling the two
mass functions, explaining the dearth of black holes in globular clusters
relative to field populations, and determining whether hierarchical
mergers in dense environments contribute significantly to the observed
mass spectrum.

A further consideration is the role of metallicity. Low-metallicity
stars have weaker line-driven winds, retain more mass, and produce
more massive compact remnants; this metallicity dependence is now
invoked to explain both the preference of long-duration gamma-ray
bursts for low-metallicity hosts and the apparent overabundance of
massive black holes in low-metallicity environments. As next-generation
surveys map the metallicity dependence of compact-object formation
across cosmic time, population-synthesis models will need to incorporate
these environmental effects to predict merger rates in the early
universe, where most gravitational-wave sources are expected to
originate.

