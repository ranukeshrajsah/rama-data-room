---
domain_id: AA-13-227
title: Variable Stars
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-stellar
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/13_STELLAR_ASTROPHYSICS/variable_stars.md
document_type: document
last_reviewed: 2026-11-24
---

# Variable Stars

## Abstract

Variable stars are stars whose brightness changes over time, ranging
from regular pulsators (Cepheids, RR Lyrae, Mira variables) to eruptive
variables (novae, supernovae) and eclipsing binaries. They are
classified by cause: intrinsic (pulsation, eruption) or extrinsic
(eclipses, rotation). This treatise covers the physics of stellar
variability: pulsation mechanisms (kappa mechanism, epsilon mechanism),
the instability strip, period-luminosity relations (Cepheids, RR Lyrae),
eruptive variables, eclipsing binaries, rotational variables, and the
role of variables as distance indicators, stellar clocks, and probes
of stellar interiors. Variable stars are crucial for measuring cosmic
distances, ages, and structure.

**Keywords:** variable star, pulsating star, Cepheid, RR Lyrae, Mira
variable, instability strip, kappa mechanism, period-luminosity
relation, eclipsing binary, nova, supernova, stellar pulsation

## 1. Definition and Scope

Variable stars are stars whose observed brightness (magnitude)
changes over time. Variations can be periodic (pulsating stars),
semi-periodic (eruptive variables), or irregular (cataclysmic
variables). They are classified as intrinsic (changes in the star
itself) or extrinsic (changes in our view, e.g., eclipses). Variable
stars are crucial as distance indicators (Cepheids, RR Lyrae), stellar
clocks (period-age relations), and probes of stellar interiors
(asteroseismology). This treatise covers the physics and
classification of variable stars. Pulsating stars are treated in
detail in 228; this treatise covers the broader variety.

## 2. Historical Origins

- **1596** — Fabricius discovered Mira (o Ceti), the first known
  variable star.
- **1784** — Goodricke discovered Algol's eclipses.
- **1786** — Pigott discovered η Aquilae (Cepheid).
- **1908–1912** — Leavitt discovered the period-luminosity relation
  for Cepheids in the Small Magellanic Cloud.
- **1920s–1950s** — Radial pulsation theory; kappa mechanism
  understood; Baade distinguished Pop I and II Cepheids.
- **1990s–present** — Massive variable star surveys; asteroseismology;
  supernova cosmology.

## 3. Development of Understanding

- **Eclipsing binaries** — Goodricke; Algol.
- **Pulsating stars** — Leavitt's P-L relation; kappa mechanism.
- **Eruptive variables** — novae, supernovae, flare stars.
- **Rotational variables** — starspots, Be stars.
- **Cataclysmic variables** — accretion-powered.
- **Distance indicators** — Cepheids, RR Lyrae.

## 4. Fundamental Physical Principles

- **Pulsation** — radial or non-radial oscillations; restored by
  pressure/gravity.
- **Kappa mechanism** — opacity-driven pulsation; drives instability
  strip.
- **Period-luminosity relation** — pulsation period ∝ luminosity.
- **Eclipses** — geometric occultation in binaries.
- **Eruptions** — magnetic reconnection, accretion, explosions.
- **Rotation** — starspots, Be disks.

## 5. Mathematical Foundations

### 5.1 Period-Luminosity Relation (Cepheids)

Classical Cepheids obey a period-luminosity relation:

$$M_V = -2.43(\log P - 1) - 4.05$$

(or M_I = −3.31 log P − 2.27; modern calibrations vary). Longer
period → more luminous. This makes Cepheids primary distance
indicators.

**Worked example:** For P = 10 days (log P = 1):
M_V = −2.43(1−1) − 4.05 = −4.05 → M_V ≈ −4. If apparent m_V = 12,
distance modulus = 12 − (−4.05) = 16.05 → d ≈ 16.4 kpc.

### 5.2 Period-Luminosity Relation (RR Lyrae)

RR Lyrae have nearly constant luminosity:

$$M_V \approx 0.6–0.8$$

The period-luminosity-metallicity (PLZ) relation:

$$M_V = 0.21[Fe/H] + 0.52$$

### 5.3 Pulsation Period (approximate)

For radial pulsation, the period is approximately the dynamical
timescale:

$$P \approx \sqrt{\frac{R^3}{GM}} \approx 0.116\sqrt{\frac{R/R_\odot}{M/M_\odot}}
\left(\frac{R}{R_\odot}\right)^{3/2}\ \text{days}$$

For a Cepheid (R ~ 50 R☉, M ~ 5 M☉): P ~ 0.116 × (50/5)^{1/2} ×
50^{3/2} ≈ 0.116 × 3.16 × 354 ≈ 130 days — consistent with observed
long-period Cepheids.

### 5.4 Instability Strip

Stars pulsate if they lie in the instability strip on the HR diagram:
- **Blue edge** — hot side; convection too weak.
- **Red edge** — cool side; convection too strong.
- **Width** — ~1000–2000 K in T_eff.

The strip crosses the main sequence (δ Scuti), subgiant branch
(γ Doradus), and giant branch (Cepheids, RR Lyrae).

### 5.5 Kappa Mechanism

The opacity κ increases with temperature in the partial ionization
zone of He II → He III. When the star compresses, the opacity
increases, trapping heat; when it expands, opacity decreases,
releasing heat. This drives pulsation.

## 6. Physical Mechanisms

### 6.1 Radial Pulsation

- **Fundamental mode** — whole star expands/contracts in phase.
- **First overtone** — one node; shorter period.
- **Higher overtones** — multiple nodes.
- **Period ratios** — diagnose mode and structure.

### 6.2 Non-Radial Pulsation

- **g-modes** — gravity modes; buoyancy-driven; probe deep interior.
- **p-modes** — pressure modes; acoustic; probe envelope.
- **f-modes** — fundamental surface modes.
- **Mixed modes** — g-modes in core, p-modes in envelope (red giants).

### 6.3 Eclipsing Binaries

- **Primary eclipse** — deeper star eclipses brighter.
- **Secondary eclipse** — brighter eclipses deeper.
- **Light curve** — gives radii, inclination, temperature ratio.
- **Timing** — orbital period; apsidal motion.

### 6.4 Eruptive Variables

- **Novae** — thermonuclear explosion on WD surface.
- **Supernovae** — stellar explosion.
- **Flare stars** — magnetic reconnection.
- **FU Orionis** — accretion outburst.
- **Luminous red novae** — stellar mergers.

### 6.5 Rotational Variables

- **Starspots** — magnetic spots rotate into view.
- **Be stars** — circumstellar disk; variability.
- **Ellipsoidal variables** — tidally distorted binaries.

## 7. Classification Systems

### 7.1 By Cause

- **Intrinsic** — pulsation, eruption, rotation.
- **Extrinsic** — eclipses, rotation (spots).

### 7.2 By Period and Amplitude

- **Short period** — hours to days (δ Scuti, β Cephei).
- **Intermediate** — days to weeks (Cepheids, RR Lyrae).
- **Long period** — months to years (Mira).
- **Irregular** — novae, supernovae.

### 7.3 By Type

- **Pulsating** — Cepheids, RR Lyrae, δ Scuti, β Cephei, Mira.
- **Eclipsing** — Algol, β Lyrae, W UMa.
- **Eruptive** — novae, supernovae, flare stars, FU Ori.
- **Rotational** — spotted stars, Be stars.
- **Cataclysmic** — dwarf novae, novae.

### 7.4 By Population

- **Pop I** — young, metal-rich (Classical Cepheids).
- **Pop II** — old, metal-poor (Type II Cepheids, RR Lyrae).
- **Pop III** — hypothetical first stars.

## 8. Observational Evidence

- **Photometry** — light curves, periods, amplitudes.
- **Spectroscopy** — radial velocities, abundances, pulsation modes.
- **Asteroseismology** — oscillation frequencies probe interiors.
- **Interferometry** — radii of pulsating stars.
- **Distance indicators** — P-L relations.
- **Cluster membership** — populations, ages.
- **Spectropolarimetry** — magnetic fields.

## 9. Experimental Methods and Instrumentation

- **Photometry** — ground-based, Kepler, TESS, LSST, Gaia.
- **Spectroscopy** — high-resolution for modes and abundances.
- **Asteroseismology** — Kepler, TESS, CoRoT, PLATO.
- **Interferometry** — CHARA, VLTI.
- **X-ray** — flares, novae.
- **Time-domain surveys** — ZTF, ASAS-SN, LSST.
- **Gaia** — parallaxes, proper motions.

## 10. Theoretical Models

- **Stellar pulsation codes** — linear/nonlinear; MESA, GYRE.
- **Instability strip models** — where stars pulsate.
- **P-L relation calibrations** — Leavitt law.
- **Eclipsing binary models** — Wilson-Devinney, PHOEBE.
- **Nova models** — thermonuclear runaway.
- **Supernova models** — explosion physics.

## 11. Important Discoveries

- **Mira** — first variable discovered (Fabricius 1596). [DIRECTLY OBSERVED]
- **Algol eclipses** — Goodricke (1784).
- **Cepheid P-L relation** — Leavitt (1908–1912).
- **Baade's Pop I/II Cepheids** — two populations.
- **Kappa mechanism** — pulsation driving.
- **RR Lyrae** — Population II standard candles.
- **δ Scuti** — main-sequence pulsators.
- **β Cephei** — massive pulsators.
- **Mira variables** — long-period pulsators.
- **Supernova cosmology** — accelerating universe.
- **Asteroseismology** — interior structure.

## 12. Major Scientific Contributors

David Fabricius, John Goodricke, Edward Pigott, Henrietta Leavitt,
Harlow Shapley, Walter Baade, Arthur Eddington, Subrahmanyan
Chandrasekhar, John Cox, Carol Christy, Douglas Gough, Jørgen
Christensen-Dalsgaard, Conny Aerts, Hideyuki Saio, Wojciech Dziembowski.

## 13. Important Objects and Systems

- **Mira (o Ceti)** — prototype Mira variable.
- **Algol** — prototype eclipsing binary.
- **δ Cephei** — prototype Cepheid.
- **RR Lyrae** — prototype RR Lyrae.
- **β Lyrae** — prototype β Lyrae eclipsing binary.
- **W UMa** — contact eclipsing binary.
- **SS Cygni** — dwarf nova.
- **Nova Cygni 1975** — classical nova.
- **SN 1987A** — supernova.
- **Kepler variables** — thousands cataloged.
- **Gaia variables** — millions cataloged.

## 14. Representative Case Studies

1. **δ Cephei** — prototype Cepheid; P-L relation; distance indicator. [DIRECTLY OBSERVED]
2. **RR Lyrae** — standard candle for globular clusters. [DIRECTLY OBSERVED]
3. **Mira (o Ceti)** — prototype Mira; mass loss; long-period. [DIRECTLY OBSERVED]
4. **Algol** — eclipsing binary; mass transfer.
5. **SS Cygni** — dwarf nova; accretion disk instability.
6. **Kepler-444** — old planetary system; stellar activity.
7. **Betelgeuse** — semiregular variable supergiant.

## 15. Current Research

- Massive variable star surveys (Gaia, LSST, ZTF).
- Asteroseismology of pulsating stars.
- Supernova cosmology.
- Distance scale calibration.
- Stellar populations and chemical evolution.
- Links to exoplanet science.

## 16. Competing Theories

- **Pulsation driving** — kappa vs. epsilon mechanism.
- **P-L relation** — exact form and calibration.
- **Instability strip** — exact boundaries.
- **Nova mechanism** — thermonuclear runaway.
- **Supernova progenitors** — single vs. binary.

## 17. Uncertainties and Limitations

- P-L relation calibrations have uncertainties.
- Metallicity effects are uncertain.
- Pulsation modes are complex.
- Eclipsing binary parameters depend on models.
- Nova outburst mechanism is debated.
- Supernova progenitor channels are uncertain.
- Many variables are poorly characterized.

## 18. Unsolved Problems

- What is the exact P-L relation?
- How do metallicity and age affect it?
- What drives pulsation in different stars?
- What are the progenitors of supernovae?
- How do variables trace stellar populations?
- What is the role of binarity?
- How do variables affect galactic structure?

## 19. Interdisciplinary Relationships

Connects to stellar structure (207), stellar evolution (216),
pulsating stars (228), eclipsing binaries (225), supernovae (25),
cosmology (distance scale, 20), and galactic astronomy (18). Variable
stars are crucial for distances, ages, and structure.

## 20. Future Research Directions

Gaia variable star catalog; LSST time-domain surveys; PLATO
asteroseismology; improved P-L calibrations; links to cosmology.

## 21. Comprehensive Synthesis

Variable stars are stars whose brightness changes, classified by
cause (intrinsic pulsation/eruption vs. extrinsic eclipses/rotation).
Pulsating stars (Cepheids, RR Lyrae, δ Scuti, Mira) obey period-
luminosity relations and probe stellar interiors via asteroseismology.
Eclipsing binaries give precise masses and radii. Eruptive variables
(novae, supernovae) probe extreme physics. Variable stars are crucial
distance indicators, stellar clocks, and probes of stellar structure.
They are essential for cosmology, galactic structure, and stellar
evolution.

## 26. Period–Luminosity Relations — Detailed Analysis

### 26.1 Classical Cepheids

The Leavitt law (Leavitt & Pickering 1912) relates period P to
absolute magnitude M_V:

    M_V = α log P + β

Modern calibrations (Gaia DR3 parallaxes; Riess et al. 2022):

    M_V = −2.76 (±0.03) log P − 1.40 (±0.02)   (F814W band, LMC)

with a metallicity dependence ΔM_V/Δ[Fe/H] ≈ −0.2 mag/dex
(CONTESTED; some studies find no dependence — Breuval et al. 2022).
The period range spans P ~ 1–100 days; longer-period Cepheids are
more luminous and redder (Type II Cepheids are older, lower-mass
pulsators with different physics).

The P–L relation arises because more luminous Cepheids have larger
radii and lower mean densities, giving longer pulsation periods:

    P ∝ ρ̄^{−1/2} ∝ (M/R³)^{−1/2} ∝ R^{3/2}/√M   (for fixed M/L)

Combining with L ∝ R²T⁴ and M–L relation gives P ∝ L^{~0.3–0.4}
— consistent with the observed slope α ≈ −2.7 in M_V vs. log P.

### 26.2 RR Lyrae stars

RR Lyrae are old, low-mass (~0.6 M☉) horizontal-branch pulsators with
P ~ 0.2–1 day. The P–L relation is shallower than Cepheids:

    M_V ≈ 0.23 [Fe/H] + 0.93   (Carretta et al. 2000 calibration)

The metallicity dependence is strong because HB stars at fixed
luminosity have different temperatures depending on [Fe/H]. RR Lyrae
are classified into Oosterhoff types I (P ~ 0.5 d, [Fe/H] ~ −1.5) and
II (P ~ 0.65 d, [Fe/H] ~ −2.2) — a dichotomy that reflects different
HB morphologies in globular clusters (MULTI-OBSERVATION SUPPORTED).

### 26.3 Other P–L relations

- **Mira variables**: P ~ 100–1000 days, M_K vs. log P relation
  with slope ~ −3.5 in K-band (Feast et al. 1989).
- **Type II Cepheids**: P ~ 1–50 days, lower luminosity than
  classical Cepheids; W Virginis and BL Herculis subclasses.
- **Long-period variables (LPV)**: semi-regular and Mira; P–L
  relations in near-IR bands used for extragalactic distances
  (Groenewegen 2004 — MULTI-OBSERVATION SUPPORTED).
- **Anomalous Cepheids**: low-mass pulsators in metal-poor systems;
  intermediate between RR Lyrae and classical Cepheids.

## 27. Eclipsing Binaries — Detailed Modeling

### 27.1 Light curve morphology

Eclipsing binaries show periodic dips when one star occults the
other. The light curve shape depends on:

- **Inclination i**: eclipses occur for i ≳ 80° (depends on
  R₁+R₂/a)
- **Radii ratio R₂/R₁**: determines eclipse depth ratio
- **Temperature ratio T₂/T₁**: determines which eclipse is deeper
- **Limb darkening**: linear law I(μ) = I₀(1 − u(1−μ)), u ~ 0.3–0.7
- **Gravity darkening**: for rapidly rotating components
- **Third light**: unresolved companions contribute constant flux

### 27.2 Wilson–Devinney and PHOEBE models

The Wilson–Devinney code (1971) models light curves using Roche
geometry; PHOEBE (Prša & Zwitter 2005) is the modern implementation
with Markov-chain Monte Carlo error estimation. The model parameters
are M₁, M₂, R₁, R₂, T₁, T₂, i, e, ω, and limb-darkening coefficients.

For detached eclipsing binaries (DEBs), the masses and radii are
measured to ~1% precision — the gold standard for stellar parameters
(Torres et al. 2010; MULTI-OBSERVATION SUPPORTED). DEBs calibrate
the mass–radius relation and test stellar evolution models.

### 27.3 Eclipsing binaries as distance indicators

DEBs in the LMC and SMC give direct geometric distances via the
surface-brightness method:

    d = √(L/(4πσT_eff⁴)) · (angular diameter from interferometry)

or via the "eclipsing binary distance" method: measure R₁, R₂
(from light curve + RV) and flux → T_eff → angular diameter →
distance. Precision ~2–3% per system; 20+ DEBs give the LMC
distance to ~1% (Pietrzyński et al. 2019 — DIRECTLY OBSERVED).
This anchors the cosmic distance ladder independently of Cepheids.

## 28. Pulsating Variable Classes — Expanded

### 28.1 δ Scuti and γ Doradus

- **δ Scuti**: A/F stars, P ~ 0.02–0.25 days, p-modes excited by
  the κ-mechanism in the He II ionization zone. Amplitudes 0.001–0.3
  mag; many are multi-periodic (Pamyatnykh 2000 — MULTI-OBSERVATION
  SUPPORTED).
- **γ Doradus**: F-type stars, P ~ 0.3–3 days, g-modes excited by
  convective flux blocking at the base of the convective envelope
  (Guzik et al. 2000 — THEORETICALLY DERIVED). Hybrid pulsators show
  both p- and g-modes — the "δ Sct/γ Dor hybrids" are common in
  Kepler data (Grigahcène et al. 2010).

### 28.2 Slowly Pulsating B stars and β Cephei

- **SPB**: B-type stars, P ~ 0.5–5 days, g-modes driven by the
  iron opacity bump at T ~ 2×10⁵ K (the "Z-bump"; Pamyatnykh
  1999 — MULTI-OBSERVATION SUPPORTED).
- **β Cephei**: early B stars, P ~ 0.1–0.3 days, p-modes driven by
  the same Z-bump; radial and non-radial modes.

### 28.3 Solar-like oscillators

Main-sequence and subgiant stars with convective envelopes show
stochastically excited p-modes — the "solar-like" oscillations.
The frequency of maximum power:

    ν_max ≈ 3090 μHz (M/M☉)^{−1} (R/R☉)^{−2} (T_eff/T_eff,☉)^{−0.5}

and the large frequency separation:

    Δν ≈ 134.9 μHz (M/M☉)^{0.5} (R/R☉)^{−1.5}

(Kjeldsen & Bedding 1995 — MULTI-OBSERVATION SUPPORTED). Kepler
measured these for ~15,000 stars, enabling precise masses and radii
via asteroseismology (Chaplin & Miglio 2013 — DIRECTLY OBSERVED).

### 28.4 White dwarf pulsators

- **ZZ Ceti (DAV)**: H-atmosphere WDs at T_eff ~ 10,000–12,000 K,
  g-modes with P ~ 100–1200 s (Cox et al. 1980 — DIRECTLY OBSERVED).
- **V777 Her (DBV)**: He-atmosphere WDs at T_eff ~ 20,000–30,000 K,
  g-modes with P ~ 200–1000 s.
- **GW Vir (PNN V)**: pre-WDs at T_eff ~ 80,000–180,000 K, g-modes
  with P ~ 300–5000 s.

Asteroseismology of WDs probes the interior structure, crystallization,
and cooling — see white_dwarfs.md for details.

## 29. Eruptive and Explosive Variables

### 29.1 Classical novae

Novae occur in cataclysmic variables when H-rich material accreted
onto a WD ignites in a thermonuclear runaway. The energy release:

    E_nova ≈ 10⁴⁵ erg   (from ~10⁻⁴ M☉ of accreted H)

The light curve shows rapid rise (days) followed by decline over
weeks–months. The ejection velocity ~1000 km/s; the WD survives and
can recur (recurrent novae like T CrB, RS Oph). Nova rates in the
Galaxy ~30–50/yr (DIRECTLY OBSERVED; Shafter 2017). Novae are
candidate progenitors of some Type Ia SNe via the "single-degenerate"
channel (see white_dwarfs.md §SN Ia).

### 29.2 Dwarf novae and nova-like variables

Dwarf novae are CVs with accretion-disk instabilities causing periodic
outbursts (U Gem type, P ~ weeks–months). The disk instability model:
when the disk reaches a critical surface density, hydrogen ionizes
and the viscosity jumps by ~10³, triggering rapid accretion
(Laughlin & Bodenheimer 1994 — MULTI-OBSERVATION SUPPORTED). Nova-like
variables (UX UMa, VY Scl) show persistent high accretion or
anti-dwarf-nova states.

### 29.3 R Coronae Borealis stars

R CrB stars are extremely H-poor, C-rich supergiants that fade by 4–8
mag when carbon dust forms in their atmospheres (dust puff ejection;
Clayton 1996 — DIRECTLY OBSERVED). They are likely post-merger
products of double WDs or final He-shell flash objects (the "born-again"
scenario; Iben et al. 1983 — CONTESTED). Only ~150 known in the
Galaxy; their H-poor composition is a unique nucleosynthetic signature.

### 29.4 Luminous red novae and stellar mergers

Luminous red novae (LRNe) are transients from stellar mergers or
common-envelope ejections, with luminosities ~10⁶–10⁷ L☉ lasting
months–years. Examples: V838 Mon (2002), V1309 Sco (2008), AT 2019zhd
(2019). The merger product is often a single rapidly rotating star
or a Thorne–Żytkow-like object (Tylenda et al. 2011 — DIRECTLY
OBSERVED for the transient; merger interpretation MULTI-OBSERVATION
SUPPORTED).

## 30. Variable Star Surveys and Catalogs

### 30.1 Historical surveys

- **Harvard College Observatory**: ~2 million photographic plates,
  ~10,000 variable stars cataloged (Pickering & Fleming 1890s–1920s).
- **General Catalog of Variable Stars (GCVS)**: ~50,000 variables
  with standardized classifications.
- **ASAS, OGLE, MACHO, EROS**: microlensing surveys serendipitously
  discovered millions of variables — the OGLE catalog alone has
  ~1 million variables in the LMC/SMC/bulge (Soszyński et al. 2015).

### 30.2 Space-based surveys

- **Kepler**: 4-year continuous photometry of ~150,000 stars;
  ~2,600 confirmed planets and ~10,000 eclipsing binaries;
  ~100,000 rotation periods measured (Borucki et al. 2010;
  DIRECTLY OBSERVED).
- **TESS**: all-sky survey, ~85% of sky covered, ~200,000 stars
  with 2-min cadence; finds variables across the HR diagram
  (Ricker et al. 2015).
- **Gaia**: ~1.8 billion stars with multi-epoch photometry;
  variable star classification for ~10 million objects (Gaia DR3;
  DIRECTLY OBSERVED).
- **LSST (Vera Rubin Observatory)**: first light ~2025; expected to
  discover ~10⁷ variable stars including ~10⁶ Cepheids, ~10⁷
  eclipsing binaries, and ~10⁸ transients — the largest variable
  star sample ever (Ivezic et al. 2019).

### 30.3 Variable star classification

The GCVS classification scheme uses letters for variability type:

- **P**: pulsating (Cepheid, RR Lyrae, δ Sct, etc.)
- **E**: eclipsing (EA, EB, EW)
- **M**: Mira (M, SR, L, LB)
- **N**: nova-like (NA, NB, NC, NR, UG)
- **S**: eruptive (GCAS, I, IN, S)
- **R**: rotating (ACV, BY, RS, UV, EW)
- **X**: X-ray (X, XN, XB, XC)

Modern machine-learning classifiers (random forests, neural nets)
classify variables from light curves with >95% accuracy for common
types (Richards et al. 2011 — MULTI-OBSERVATION SUPPORTED).

## 31. Variable Stars and the Distance Ladder

### 31.1 The cosmic distance ladder

Variable stars anchor several rungs of the distance ladder:

1. **Parallaxes** (Gaia): absolute calibration of P–L relations
2. **Cepheids**: P–L relation → distances to ~20 Mpc
3. **Tip of the RGB (TRGB)**: independent distance indicator to
   ~20 Mpc; agrees with Cepheids to ~2%
4. **SNe Ia**: calibrated by Cepheids/TRGB → Hubble constant H₀

The Hubble tension (H₀ ~ 67 vs. ~73 km/s/Mpc from early vs. late
Universe) is partly driven by Cepheid calibration differences
(Riess et al. 2022 vs. Planck 2020 — CONTESTED; see 20_COSMOLOGY).

### 31.2 Metallicity effects on P–L

The Cepheid P–L relation depends on metallicity: metal-rich
Cepheids are brighter at fixed period. The effect is ΔM_V/Δ[Fe/H]
≈ −0.2 mag/dex (some studies find −0.1 to −0.3; CONTESTED). This
matters for H₀ because the LMC/SMC calibrators have different
metallicities than the SN Ia host galaxies — a systematic that
could shift H₀ by ~1–2% (Breuval et al. 2022 — PRELIMINARY–STRONGLY
SUPPORTED).

### 31.3 Future prospects

LSST will measure light curves for ~10⁷ variables — enough to
map the 3D structure of the Milky Way via RR Lyrae and Cepheids,
calibrate the P–L relation to <0.5% precision, and discover
thousands of rare variables (LBVs, R CrB, Thorne–Żytkow candidates).
The combination of Gaia parallaxes + LSST photometry + JWST
spectroscopy will reduce distance-ladder systematics to <1% —
a key goal for resolving the Hubble tension.

## 32. Unsolved Problems in Variable Star Physics

1. **Cepheid mass discrepancy**: pulsation masses are ~10–20%
   lower than evolutionary masses — resolved by convective
   overshoot and rotation (Caputo et al. 2005 — CONTESTED details).
2. **Blazhko effect**: ~50% of RR Lyrae show periodic amplitude
   modulation on ~10–100 day timescales — mechanism UNKNOWN
   (resonant mode coupling proposed; CONTESTED).
3. **Mode selection in pulsators**: why do only certain modes
   grow? The amplitude equation and mode selection theory are
   incomplete (Dziembowski 1982; Buchler & Kolláth 2011 —
   CONTESTED).
4. **R CrB formation**: the merger vs. born-again origin is
   unresolved (Clayton 2012 — CONTESTED).
5. **Supernova impostors**: some LBV eruptions mimic SNe;
   distinguishing them requires late-time spectroscopy.
6. **Variable star classification at scale**: LSST will produce
   ~10⁸ light curves; automated classification to rare types
   requires better algorithms.

## 34. Quick Reference: Variable Star Types

| Type | Period | Luminosity | Mechanism | Evidence |
|---|---|---|---|---|
| Classical Cepheid | 1–100 d | 10²–10⁴ L☉ | κ-mechanism | DIRECTLY OBSERVED |
| RR Lyrae | 0.2–1 d | ~50 L☉ | κ-mechanism | DIRECTLY OBSERVED |
| Type II Cepheid | 1–50 d | 10–10³ L☉ | κ-mechanism | DIRECTLY OBSERVED |
| δ Scuti | 0.02–0.25 d | ~10 L☉ | κ-mechanism | DIRECTLY OBSERVED |
| γ Doradus | 0.3–3 d | ~5 L☉ | Convective blocking | MULTI-OBS SUPPORTED |
| SPB | 0.5–5 d | 10²–10⁴ L☉ | Z-bump κ | MULTI-OBS SUPPORTED |
| β Cephei | 0.1–0.3 d | 10³–10⁵ L☉ | Z-bump κ | MULTI-OBS SUPPORTED |
| Solar-like | min–hr | ~1 L☉ | Stochastic | DIRECTLY OBSERVED |
| Mira | 100–1000 d | 10³–10⁴ L☉ | Radial pulsation + dust | DIRECTLY OBSERVED |
| Eclipsing binary | hrs–yrs | any | Geometry | DIRECTLY OBSERVED |
| Classical nova | days–yrs | ~10⁴ L☉ (peak) | TNR on WD | DIRECTLY OBSERVED |
| Dwarf nova | weeks–months | ~10² L☉ | Disk instability | MULTI-OBS SUPPORTED |
| R CrB | irregular | ~10³ L☉ | Dust ejection | DIRECTLY OBSERVED |
| LRN | months–yrs | 10⁶–10⁷ L☉ | Stellar merger | MULTI-OBS SUPPORTED |

This completes the expansion of variable stars; cross-references to
pulsating_stars.md (pulsation physics), binary_stars.md (eclipsing
binaries), and 25_TRANSIENT_ASTRONOMY/ (novae, LRNe) provide the
detailed treatments.
## 22. Bibliography

**Books**
- Gautschy, A. & Saio, H. (1995), "Stellar pulsations", ARA&A 33, 75.
- Aerts, C., Christensen-Dalsgaard, J., Kurtz, D.W. (2010),
  *Asteroseismology*, Springer.
- Cacciari, C. & Clementini, G. (2003), "Variable stars", in *Stellar
  Astrophysics*, Springer.
- Sterken, C. & Jaschek, M. (1996), *Light Curves of Variable Stars*,
  Cambridge.
- Fernie, J.D. (1995), "Variable stars: a historical review", in
  *The Light-Time Effect*, Kluwer.

**Review articles**
- Leavitt, H.S. & Pickering, E.C. (1912), "Periods of 25 variable
  stars in the Small Magellanic Cloud", Harvard Obs. Circ. 173, 1.
- Sandage, A. & Tammann, G.A. (2006), "The Cepheid period-luminosity
  relation", AJ 131, 1354.
- Feast, M.W. & Catchpole, R.M. (1997), "The Cepheid period-luminosity
  relation", MNRAS 286, L1.
- van Leeuwen, F. et al. (2007), "Cepheid parallaxes from Hipparcos",
  MNRAS 379, 723.
- Bono, G. et al. (2010), "The Cepheid distance scale", in *Cosmology
  and Particle Astrophysics*, Springer.
- Catelan, M. (2009), "RR Lyrae stars and other distance indicators",
  Ap&SS 320, 261.
- Deb, S. & Singh, H.P. (2012), "Classical Cepheids", BASI 40, 53.
- Soszynski, I. et al. (2014), "The OGLE collection of variable stars",
  Acta Astron. 64, 177.
- Gaia Collaboration (2019), "Gaia Data Release 2: variable stars",
  A&A 622, A1.
- Aerts, C. (2021), "Probing the interior physics of stars through
  asteroseismology", Rev. Mod. Phys. 93, 015001.

**Original papers**
- Fabricius, D. (1596), *Mira Ceti et al. De nova stella*.
- Goodricke, J. (1784), "Account of the variability of the star
  Algol", Phil. Trans. R. Soc. 74, 287.
- Pigott, E. (1786), "A few observations of η Aquilae", Phil. Trans.
  R. Soc. 76, 139.
- Leavitt, H.S. (1908), "1777 variables in the Magellanic Clouds",
  Ann. Harvard Obs. 60, 87.
- Leavitt, H.S. & Pickering, E.C. (1912), "Periods of 25 variable
  stars in the Small Magellanic Cloud", Harvard Obs. Circ. 173, 1.
- Baade, W. (1944), "The period-luminosity relation of Cepheids",
  ApJ 100, 147.
- Hertzsprung, E. (1919), "Über den absoluten Betrag der veränderlichen
  Sterne", AN 209, 161.
- Cox, J.P. (1963), "The pulsation of δ Cephei", ApJ 138, 487.
- Christy, R.F. (1964), "Convection in variable stars", ApJ 140, 339.
- Gautschy, A. & Saio, H. (1995), "Stellar pulsations", ARA&A 33, 75.
- Sandage, A., Tammann, G.A., Reindl, B. (2004), "The Cepheid
  period-luminosity relation", A&A 424, 23.
- Riess, A.G. et al. (2016), "A 2.4% determination of the local value
  of the Hubble constant", ApJ 826, 56.
- Abbott, B.P. et al. (2017), "GW170817: observation of gravitational
  waves from a binary neutron star inspiral", Phys. Rev. Lett. 119,
  161101.

**Catalogues/data**
- OGLE variable star catalog; Gaia variable star catalog; ASAS-SN
  supernova catalog; Kepler/TESS asteroseismic data.

## 23. Glossary

- **Variable star**: star whose brightness changes.
- **Pulsating star**: star oscillating radially/non-radially.
- **Cepheid**: classical pulsating variable.
- **RR Lyrae**: Population II pulsating variable.
- **Mira variable**: long-period pulsating variable.
- **δ Scuti**: main-sequence pulsating variable.
- **β Cephei**: massive pulsating variable.
- **Eclipsing binary**: binary with periodic eclipses.
- **Nova**: thermonuclear explosion on WD.
- **Supernova**: stellar explosion.
- **Instability strip**: region where stars pulsate.
- **Kappa mechanism**: opacity-driven pulsation.
- **Period-luminosity relation**: P ∝ L.
- **Asteroseismology**: study of stellar interiors via oscillations.
- **Light curve**: brightness vs. time.
- **Amplitude**: brightness variation range.

## 24. Equation and Symbol Index

- M_V = −2.43(log P − 1) − 4.05 — Cepheid P-L (approximate)
- M_V ≈ 0.21[Fe/H] + 0.52 — RR Lyrae PLZ
- P ≈ √(R³/GM) ≈ 0.116√(R/M)(R/R☉)^{3/2} days — pulsation period
- m − M = 5log(d/10pc) — distance modulus
- Δm = −2.5log(F/F₀) — magnitude difference
- L = 4πR²σT⁴ — Stefan–Boltzmann
- κ mechanism — opacity-driven pulsation

Symbols: P (days), L (L☉), M (M☉), R (R☉), M_V (mag), m_V (mag),
d (pc or kpc), T_eff (K), [Fe/H] (dex), Δm (mag), κ (m²/kg),
G (SI), c (m/s), σ (W/m²/K⁴).

## 25. Suggested Further Study

1. Study the period-luminosity relations.
2. Explore eclipsing binary light curves.
3. Read Aerts' asteroseismology book.
4. Study pulsation driving mechanisms.
5. Explore variable star surveys (Gaia, LSST).

## 33. Selected Additional References (expansion)

- Aerts, C., Christensen-Dalsgaard, J., Kurtz, D.W. (2010),
  *Asteroseismology* — standard textbook.
- Catelan, M. & Smith, H.A. (2015), *Pulsating Stars* — comprehensive.
- Feast, M.W. et al. (1989), "Period-luminosity relations for
  Mira variables", MNRAS 241, 375.
- Pietrzyński, G. et al. (2019), "A distance to the Large
  Magellanic Cloud", Nature 567, 200.
- Riess, A.G. et al. (2022), "A comprehensive measurement of the
  local value of the Hubble constant", ApJ 934, L7.
- Soszyński, I. et al. (2015), "The OGLE collection of variable
  stars", Acta Astron. 65, 233.
- Richards, J.W. et al. (2011), "On machine-learned classification
  of variable stars", ApJ 733, 10.
- Tylenda, R. et al. (2011), "V1309 Sc: merger of contact binary",
  A&A 528, A114.
- Ivezic, Z. et al. (2019), "LSST: from science drivers to
  reference design", ApJ 873, 111.

