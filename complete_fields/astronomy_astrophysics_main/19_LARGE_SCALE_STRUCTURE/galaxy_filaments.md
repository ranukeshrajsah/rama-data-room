---
domain_id: AA-LSS-322
title: "Galaxy Filaments"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["galaxy filaments", "cosmic web", "large-scale structure", "galaxy distribution", "hydrodynamical simulations"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, CONTESTED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/galaxy_filaments.md
document_type: document
last_reviewed: 2026-11-24
---

# Galaxy Filaments

## Abstract

Galaxy filaments are the elongated, roughly cylindrical overdense
structures of the cosmic web that connect galaxy clusters and
superclusters. They are the most visually striking component of
large-scale structure: tens to hundreds of megaparsecs long, a few
megaparsecs thick, and containing a large fraction of all galaxies [OBSERVATIONALLY INFERRED].
This treatise reviews their discovery, physical origin in the anisotropic
collapse predicted by the Zeldovich approximation, their observed
properties (length, width, density, galaxy content, magnetic fields),
the algorithms used to identify them in redshift surveys, and their role
as the primary channels through which matter flows into clusters.

**Keywords:** galaxy filaments, cosmic web, large-scale structure,
clusters, superclusters, Zeldovich approximation, galaxy environment,
magnetic fields, simulations

## 1. Definition and Scope

A galaxy filament is a quasi-one-dimensional overdensity of galaxies (and
underlying dark matter) embedded in the cosmic web. Operationally:

- **Geometry:** approximately cylindrical or sheet-like, with aspect
  ratios typically 10:1 to 100:1 (length ≫ width ≫ thickness).
- **Scale:** lengths from ~10 Mpc (small filaments feeding groups) to
  >500 Mpc (the longest confirmed filaments); widths ~1–10 Mpc;
  lengths often quoted in comoving units.
- **Density:** overdensities δ ~ 1–10 relative to the cosmic mean,
  intermediate between walls (δ ~ 1) and cluster cores (δ ≫ 10).
- **Content:** a mix of spiral and elliptical galaxies, groups, and the
  diffuse intergalactic medium; filaments are the primary accretion
  channels onto clusters.

Filaments are defined on the galaxy distribution in redshift surveys or
on the matter field in simulations and weak-lensing maps. They are one
of the four canonical components of the cosmic web (nodes, filaments,
walls, voids).

## 2. Historical Origins

- **1950s–1970s:** de Vaucouleurs, Abell, and others catalogued clusters
  and noticed alignments suggesting larger structures.
- **1982:** Einasto et al. (Tartu group) mapped the Coma–Virgo region
  and first proposed a cellular/filamentary picture of the local
  supercluster — an early precursor to the cosmic web.
- **1986:** The CfA "slice of the universe" (de Lapparent, Geller &
  Huchra 1986) revealed striking filamentary and wall-like structures,
  including the Great Wall.
- **1989:** Geller & Huchra (Science 246, 897) coined "cosmic web" and
  described the filamentary network connecting clusters.
- **1990s:** 2dFGRS and early SDSS confirmed filaments as generic
  features; N-body simulations showed they arise naturally from
  gravitational instability.
- **2000s:** quantitative filament finders (DisPerSE, NEXUS, Bisous,
  skeleton analyses) enabled statistical studies of filament properties.
- **2010s–present:** weak lensing, spectroscopic surveys (SDSS,
  DESI), and hydrodynamical simulations (IllustrisTNG, EAGLE,
  SIMBA) revealed the internal structure of filaments — gas, magnetic
  fields, galaxy properties, and the cosmic-web/environment connection [THEORETICALLY DERIVED].

## 3. Development of Scientific Understanding

### 3.1 From visual impression to quantitative structure

Early filament detections were visual — striking in redshift "slices"
but hard to quantify. The field matured with:

- **The Zeldovich approximation (1970):** showed that collapse is
  anisotropic; matter first collapses along one axis into pancakes,
  then along a second into filaments. This gave filaments a firm
  theoretical basis before they were widely observed.
- **N-body simulations:** the first simulations large enough
  (e.g., the Virgo Consortium runs, then Millennium) produced
  filamentary networks statistically identical to observations —
  establishing that filaments are a natural outcome of ΛCDM.
- **Filament finders:** algorithms based on topology (Morse theory,
  DisPerSE), multiscale Hessian analysis (NEXUS), marked point
  processes (Bisous), and graph theory (minimum spanning trees) turned
  filaments into measurable objects with well-defined lengths, widths,
  and densities.
- **Multiscale view:** filaments are not isolated cylinders; they are
  part of a continuous density field whose geometry is best described
  by the eigenvalues of the tidal tensor or Hessian of the smoothed
  density field.

### 3.2 The modern picture

Filaments are now understood as:

- The **skeleton** of the cosmic web — the regions where two axes of
  collapse have occurred but the third is still expanding.
- **Channels of matter flow:** gas and galaxies stream along filaments
  toward clusters at velocities of tens to hundreds of km/s.
- **Environments that shape galaxies:** galaxies in filaments show
  intermediate properties between void and cluster galaxies — a smooth
  environmental gradient rather than a sharp transition.
- **Laboratories for diffuse gas and magnetic fields:** filaments host
  the warm-hot intergalactic medium (WHIM), detectable in X-ray,
  UV absorption, and possibly through fast radio bursts and the
  dispersion measure of pulsars/FRBs.

## 4. Fundamental Physical Principles

### 4.1 Anisotropic gravitational collapse

In the Zeldovich approximation, a Lagrangian patch collapses first
along its shortest axis, then the second-shortest, then the longest.
Regions that have collapsed along two axes but not the third are
filaments. This is why filaments are ubiquitous: most initial patches
have three distinct eigenvalues of the tidal tensor, producing a
hierarchy of walls → filaments → clusters.

### 4.2 The tidal tensor and the cosmic web classification

The tidal tensor T_ij = ∂²Φ/∂x_i∂x_j (smoothed on some scale) has
three eigenvalues λ1 ≥ λ2 ≥ λ3. Its eigenvectors define the local
geometry:

- λ1 > λ2 > λ3 > 0: knot (cluster)
- λ1 > λ2 > 0 > λ3: filament
- λ1 > 0 > λ2 > λ3: wall
- 0 > λ1 > λ2 > λ3: void

This classification (Forero-Romero et al. 2009; Hahn et al. 2007) is
the modern quantitative definition of web elements.

### 4.3 Why filaments are cylindrical

The geometry follows from the eigenstructure of the initial tidal
field: collapse along the two directions of strongest compression
produces a structure elongated along the third (weakest) direction.
Over time, the filament cross-section is approximately isothermal in
the transverse direction, giving an approximately cylindrical density
profile.

### 4.4 Matter flow along filaments

Filaments are not static. Gas and galaxies flow along them toward
clusters because the gravitational potential decreases toward the
cluster; the filament acts as a channel focusing the flow. Simulations
show coherent inflow velocities of ~50–300 km/s along filaments,
with vorticity generated by tidal torques and shock heating at
filament boundaries.

## 5. Mathematical Foundations

### 5.1 Filament density profile

Filaments are often modeled with a cylindrical density profile:

  ρ(R) = ρ_0 / [1 + (R/R_c)²]^{p/2},

where R is the cylindrical radius, R_c the core radius (~0.5–1 Mpc),
and p ~ 2–4 the slope. Alternatively, the universal profile of
Hernández-Aguayo et al. (2020) describes filaments in simulations.

### 5.2 Length and width distributions

The filament length function dN/dL and width distribution are
predicted by ΛCDM simulations and measured in surveys. Typical
findings:

- Lengths: log-normal-ish distribution peaking at ~20–50 Mpc, with a
  tail to >300 Mpc (the longest confirmed ~500 Mpc in some analyses) [MULTI-OBSERVATION SUPPORTED].
- Widths: roughly log-normal peaking at ~2–5 Mpc, with a tail to
  ~10 Mpc.
- Volume filling factor: filaments occupy ~10–20% of the volume but
  contain ~40–50% of galaxies.

### 5.3 Filament detection algorithms

- **DisPerSE:** computes the discrete Morse complex of the density
  field; filaments are the 1-skeleton connecting critical points
  (maxima = clusters, saddle points = filament junctions).
- **NEXUS/NEXUS+:** uses the eigenvalues of the Hessian of the
  log-density field smoothed at multiple scales; filaments are regions
  where one eigenvalue is large positive and two are small/negative.
- **Bisous model:** a marked point process of cylinders with a prior
  favoring connected networks; probabilistically identifies filament
  spines.
- **Skeleton / minimum spanning tree:** the MST of the galaxy
  distribution highlights filamentary connections; edge-length
  statistics identify filament membership.
- **T-web / V-web:** classify each grid cell by the sign pattern of
  the tidal or velocity tensor eigenvalues.

### 5.4 Worked numerical example: filament crossing time

Consider a filament of length L = 100 Mpc and radius R = 3 Mpc with
mean overdensity δ ~ 3 (i.e., ρ ≈ 4ρ̄). The enclosed mass within a
cylinder of radius R and length L is

  M ≈ πR²L × ρ̄(1+δ) ≈ π(3)²(100) × ρ̄ × 4.

Using ρ̄_m = Ω_m ρ_crit ≈ 0.3 × 9.2 × 10⁻³⁰ g/cm³ ≈ 2.8 × 10⁻³⁰ g/cm³
(≈ 4 × 10¹⁰ M_sun/Mpc³... more precisely ρ_crit = 3H₀²/8πG ≈
2.775 × 10¹¹ h² M_sun/Mpc³ ≈ 1.26 × 10¹¹ M_sun/Mpc³ for h=0.674,
so ρ̄_m ≈ 0.3 × 1.26 × 10¹¹ ≈ 3.8 × 10¹⁰ M_sun/Mpc³).

  M ≈ π × 9 × 100 × 4 × 3.8 × 10¹⁰ ≈ 1.7 × 10¹⁴ M_sun.

The dynamical (free-fall) time is t_ff ≈ 1/√(Gρ) ≈ 1/√(G × 4ρ̄):
Gρ̄ ≈ 4.3 × 10⁻⁹ × 3.8 × 10¹⁰ / (Mpc³ units → convert) —
more cleanly, t_ff ≈ 0.1/H₀ × (1+δ)^{-1/2} ≈ 1.4 Gyr / 2 ≈ 0.7 Gyr for
δ=3 at z=0. So the filament's internal structure evolves on ~Gyr
timescales, while its connection to clusters persists over several Gyr —
consistent with the observed smooth accretion along filaments.

## 6. Physical Mechanisms

1. **Primordial tidal field:** the initial conditions contain a
   spectrum of tidal eigenvalues; filaments form where two axes
   collapse first.
2. **Gravitational focusing:** matter flows along the filament toward
   its ends (clusters), enhancing the density contrast over time.
3. **Shock heating:** gas falling into filaments is shock-heated to
   T ~ 10⁵–10⁷ K, producing the WHIM — the dominant baryonic component
   of filaments.
4. **Magnetic fields:** primordial or astrophysically seeded fields
   are amplified and aligned along filaments by shear flows; simulations
   predict field strengths ~10⁻⁹–10⁻⁷ G in filaments, ordered along the
   filament axis.
5. **Galaxy formation:** galaxies form in filaments via gas cooling
   along the filament and halo mergers; filament environment produces
   intermediate galaxy properties (see §8).
6. **Feedback and pre-processing:** galaxies in filaments are
   "pre-processed" — star formation is quenched before they reach the
   cluster, likely by tidal interactions, harassment, and gas stripping
   in the filament environment.

## 7. Classification Systems

- **By length:** short (<30 Mpc), intermediate (30–100 Mpc), long
  (>100 Mpc) filaments.
- **By richness:** number of groups/clusters it connects (2-point vs.
  multi-point filaments).
- **By environment:** cluster-cluster filaments (e.g., the Coma–Virgo
  bridge), group filaments, and isolated filaments.
- **By redshift:** low-z filaments (well-mapped by SDSS) vs. high-z
  (detected in photometric surveys and simulations).
- **By tracer:** galaxy filaments (optical/NIR), gas filaments (X-ray,
  21-cm, Lyα), dark-matter filaments (weak lensing).

## 8. Observational Evidence

- **Redshift surveys:** CfA slices, 2dFGRS, SDSS, 6dFGS, 2M++ map
  filaments in 3D. The Coma–Virgo filament, the Leo–Virgo filament,
  and the "Sloan Great Wall" are canonical examples.
- **Photometric surveys:** DES, KiDS, HSC detect filamentary galaxy
  alignments statistically through angular clustering.
- **Weak lensing:** cosmic shear maps (DES Y3, KiDS-1000, HSC Y3)
  reveal the projected matter filaments directly.
- **X-ray:** ROSAT, XMM-Newton, eROSITA detect hot gas in filaments
  (e.g., the Coma–Abell 1367 bridge, the A222/223 system); the WHIM
  is detected in absorption (OVI, OVII) and possibly in emission.
- **Radio:** LOFAR and other arrays detect synchrotron emission and
  polarized sources aligned with filaments; giant radio galaxies trace
  the large-scale structure.
- **21-cm:** ALFALFA, HIPASS detect HI in and near filaments; intensity
  mapping aims to map the high-z filament network.
- **Fast radio bursts:** dispersion measures of FRBs probe the
  ionized gas in filaments and the cosmic web (Macquart relation) [OBSERVATIONALLY INFERRED].
- **Simulations:** IllustrisTNG, EAGLE, SIMBA, and Millennium reproduce
  filament properties quantitatively — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Spectroscopic redshift surveys:** measure 3D positions of galaxies;
  filament finders extract the network.
- **Photometric redshift surveys:** larger samples but radial smearing;
  used for statistical filament detection.
- **Weak gravitational lensing:** projected mass maps trace the matter
  filaments independent of galaxy bias.
- **X-ray and UV spectroscopy:** detect the hot WHIM via emission and
  absorption lines (OVI λλ1032,1038; OVII λ21.6 Å).
- **Radio polarimetry:** Faraday rotation measures probe magnetic
  fields in and near filaments.
- **21-cm intensity mapping:** upcoming SKA experiments will map the
  neutral hydrogen filament network at z > 1.

## 10. Instrumentation and Measurement

Key instruments: SDSS spectrographs, DESI (5000 fibers), 2dF, VLT
instruments, Subaru/HSC, Dark Energy Camera, XMM-Newton, eROSITA,
Chandra, LOFAR, ASKAP, CHIME, future SKA. The main measurement
challenges: redshift-space distortions smear filaments along the line
of sight; survey masks and fiber collisions create artificial gaps;
photometric redshift errors blur radial structure.

## 11. Theoretical Models

- **ΛCDM + gravity:** filaments are a robust prediction; simulations
  match observed lengths, widths, and galaxy content.
- **Hydrodynamical simulations:** IllustrisTNG, EAGLE, SIMBA include
  gas physics, star formation, and feedback — they predict filament
  gas properties, galaxy quenching, and magnetic fields.
- **Analytic models:** the "cosmic web" can be described by the
  statistics of the tidal tensor and the excursion-set formalism;
  filament mass functions can be predicted from the halo mass function
  and the cosmic-web classification.
- **Modified gravity / WDM:** alter filament widths and the survival
  of small filaments; current data are consistent with ΛCDM but do not
  strongly exclude alternatives.

## 12. Important Discoveries

1. **CfA slice filaments (1986):** first clear 3D evidence of
   filamentary structure on ~100 Mpc scales.
2. **Great Wall (1986):** a ~200 Mpc wall/filament complex — the
   largest structure known at the time.
3. **Zeldovich pancake picture (1970):** theoretical prediction of
   anisotropic collapse that explains filaments.
4. **Millennium Simulation (2005):** first simulation to reproduce the
   observed filament network quantitatively.
5. **Coma–Virgo filament (2000s):** detailed mapping of a nearby
   cluster-cluster filament with galaxies and hot gas.
6. **WHIM detection (2000s–present):** X-ray and UV absorption
   confirm the hot gas in filaments predicted by simulations.
7. **Filament magnetic fields (2010s–present):** radio polarimetry and
   simulations reveal ordered μG–nG fields aligned with filaments.
8. **Galaxy quenching in filaments (2010s–present):** galaxies in
   filaments show intermediate properties, establishing a smooth
   environmental gradient from voids to clusters.

## 13. Major Scientific Contributors

- **J. Richard Gott, Margaret Geller, John Huchra** — CfA surveys,
  cosmic web, Great Wall.
- **Yakov Zeldovich** — pancake theory, anisotropic collapse.
- **Jörg Colberg, Rien van de Weygaert, Bernard Jones** — cosmic web
  classification, filament finders.
- **Volker Springel, Carlos Frenk, Simon White** — Millennium and
  successor simulations.
- **Mark Vogelsberger, Dylan Nelson, Annalisa Pillepich** —
  IllustrisTNG filament studies.
- **Rasika Gandhi, Marcus Brüggen, Matthias Hoeft** — magnetic fields
  in filaments.
- **Héctor Hernández-Aguayo, Elena Rasia** — filament density profiles
  and galaxy content in simulations.

## 14. Important Objects and Systems

- **Coma–Virgo filament:** the nearest prominent cluster-cluster
  filament, connecting the Virgo and Coma clusters over ~20–30 Mpc.
- **Leo–Virgo filament:** connects the Leo Group to Virgo.
- **Sloan Great Wall:** a ~1.37 Gly long filamentary complex in SDSS.
- **Hercules–Corona Borealis Great Wall:** one of the largest known
  structures, ~3 Gly across (though its physical coherence is debated) [CONTESTED].
- **A222/223 system:** a pair of clusters connected by a hot gas
  filament detected in X-ray and SZ.
- **ZwCl 2341.1+0000:** a cluster pair connected by a radio bridge.
- **The "cosmic web" filaments in simulations:** the statistical
  ensemble predicted by ΛCDM.

## 15. Representative Case Studies

**Case study 1 — The Coma–Virgo filament.** The nearest well-studied
cluster–cluster filament. Optical spectroscopy shows a bridge of
galaxies between Virgo and Coma; X-ray observations (ROSAT, XMM) reveal
hot gas (T ~ 10⁷ K) along the bridge; simulations reproduce its
properties. It is the archetype of a filament feeding clusters.

**Case study 2 — The A222/223 filament.** A pair of clusters at z ~ 0.2
connected by a hot gas filament detected in X-ray and Sunyaev–Zel'dovich
effect. It demonstrates that filaments contain enough hot gas to be
detected directly, not just through galaxies.

**Case study 3 — Filament magnetic fields.** LOFAR polarimetry of
radio sources behind filaments shows enhanced Faraday rotation,
implying ordered magnetic fields of ~10⁻⁹–10⁻⁷ G aligned with the
filament. Simulations predict such fields are amplified by shear and
compressed by the filament's cylindrical geometry.

**Case study 4 — Galaxy quenching along filaments.** SDSS and GAMA
studies show that galaxy star formation rates and colors vary
smoothly with distance to the filament spine: galaxies near the spine
are redder and less star-forming, while those at the edges are
bluer. This "pre-processing" in filaments is a key environmental
effect on galaxy evolution.

## 16. Current Research

- **DESI and Euclid:** mapping filaments at z ~ 0.5–2 with much larger
  volumes; detecting the cosmic web at high redshift.
- **Weak lensing mass maps:** DES, KiDS, HSC, and future Rubin/LSST
  will map the projected matter filaments statistically.
- **WHIM detection:** eROSITA, Athena, and Lynx will search for the
  hot gas in filaments; FRB dispersion measures probe the ionized
  component.
- **Magnetic fields:** LOFAR, ASKAP, SKA will map filament magnetic
  fields through polarimetry and rotation measures.
- **Galaxy–filament connection:** integral-field spectroscopy and
  deep surveys are mapping how filament environment affects galaxy
  kinematics, gas content, and star formation.
- **Filament finders in simulations:** machine-learning classifiers
  trained on simulations now identify filaments in observations with
  high fidelity.

## 17. Competing Theories

The existence and basic properties of filaments are robustly predicted
by ΛCDM. Active debates concern:

- **The exact definition of a filament:** different algorithms give
  different filament catalogs; there is no unique "true" filament.
- **The role of baryons:** whether feedback significantly alters
  filament structure and galaxy content.
- **The nature of the WHIM:** its temperature, density, and detectability
  remain uncertain; some claimed detections are contested.
- **High-redshift filaments:** whether the same filamentary network
  existed at z > 2 or whether structure was still forming.
- **Magnetic field origin:** primordial vs. astrophysical seeding
  remains debated.

No serious alternative to ΛCDM currently predicts the observed
filamentary network as well.

## 18. Uncertainties and Observational Limitations

- **Redshift-space distortions:** peculiar velocities smear filaments
  along the line of sight, making them appear thicker or fragmented.
- **Survey masks and incompleteness:** fiber collisions, magnitude
  limits, and sky coverage create artificial gaps that filament
  finders may misinterpret.
- **Projection effects:** 2D filament detections in photometric
  surveys may be chance alignments.
- **Filament definition dependence:** different algorithms yield
  different filament populations; results are algorithm-dependent.
- **Baryonic physics:** gas dynamics, feedback, and magnetic fields
  complicate the interpretation of filament observations.
- **Cosmic variance:** the local filament network is one realization;
  statistics on the largest scales are limited.

## 19. Unsolved Problems

- **The WHIM:** where is the missing baryon budget in filaments, and
  how is it distributed?
- **Magnetic field origin and amplification:** are filament fields
  primordial or astrophysical?
- **Galaxy quenching mechanism:** what physical process in filaments
  suppresses star formation — tidal effects, gas stripping, or
  starvation?
- **High-redshift web:** how did filaments evolve from z ~ 6 to today?
- **Filament mass function:** can we predict the abundance of filaments
  of different masses as precisely as we do for haloes?
- **Connection to cosmic reionization:** did filaments play a special
  role in reionizing the intergalactic medium?

## 20. Interdisciplinary Relationships

Galaxy filaments connect to: cosmology (structure formation, dark
matter, dark energy), plasma physics (WHIM, magnetic fields, shocks),
galaxy evolution (environmental quenching, pre-processing), radio
astronomy (synchrotron emission, FRBs), X-ray astronomy (hot gas,
SZ effect), and plasma astrophysics (collisionless shocks, magnetic
reconnection). They are also a testbed for machine-learning
classification of cosmic structure.

## 21. Future Research Directions

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will map the filament
  network at z ~ 0–2 with unprecedented volume.
- **Intensity mapping:** 21-cm surveys (SKA, CHIME, HIRAX) will map
  the high-redshift filament network before galaxy formation.
- **Multi-wavelength filament studies:** combining optical, X-ray,
  radio, and lensing to build complete pictures of filament baryons,
  gas, and magnetic fields.
- **Filament–galaxy co-evolution:** understanding how filament
  environment shapes galaxy properties through cosmic time.
- **Cosmic-web environmental metrics:** developing robust,
  scale-dependent measures of environment that connect to galaxy
  formation models.

## 21a. Filament Physics in Depth

### 21a.1 The formation of a filament

Consider a Lagrangian region of the initial density field with
tidal eigenvalues λ1 > λ2 > 0 > λ3. The Zeldovich approximation
predicts collapse along the two directions of strongest compression
(first λ1, then λ2) while the third direction continues to expand [MULTI-OBSERVATION SUPPORTED].
The result is a structure elongated along the λ3 eigendirection —
a filament. The collapse along the first two axes produces a
cylindrical cross-section; the continuing expansion along the third
axis produces the filament's length. This is why filaments are
generically cylindrical and why they connect clusters (the nodes
where all three axes have collapsed).

The collapse is not instantaneous: the first axis collapses first
(producing a wall), then the second (producing a filament), then
the third (producing a cluster). A filament is therefore a transient
element of the cosmic web — it exists in the intermediate stage
between wall and cluster formation. Over time, filaments feed
matter into clusters and may dissolve as the clusters merge.

### 21a.2 The filament mass function

The abundance of filaments as a function of mass can be predicted
from the statistics of the initial density field. In the excursion-
set formalism, a filament corresponds to a region that has crossed
the collapse threshold in two directions but not the third. The
filament mass function peaks at masses ~10¹³–10¹⁴ M_sun and declines
at both lower and higher masses — most filaments are not massive
enough to host rich clusters at both ends.

The filament mass function is related to the halo mass function
and the cosmic-web classification: filaments are the regions that
have collapsed in two directions but not the third. This makes
them intermediate between walls (one direction collapsed) and
haloes (three directions collapsed).

### 21a.3 Gas in filaments

Hydrodynamical simulations predict that filaments contain a large
fraction of the Universe's baryons in the form of the warm-hot
intergalactic medium (WHIM) — gas at temperatures ~10⁵–10⁷ K that
is too hot to emit in optical/UV but cool enough to emit in X-ray
and far-UV. The WHIM is detected through:

- **X-ray emission:** bremsstrahlung and line emission from hot
  gas — detected in some filaments (e.g., A222/223).
- **UV absorption:** OVI λλ1032,1038 and other lines in the
  spectra of background quasars — the primary WHIM diagnostic.
- **SZ effect:** the thermal Sunyaev–Zel'dovich effect from hot
  gas — detected in stacking analyses.
- **FRB dispersion:** the dispersion measure of fast radio bursts
  probes the ionized gas along the line of sight.

The WHIM is thought to contain ~30–40% of the baryons at z ~ 0 —
the "missing baryons" that are not in galaxies or the hot intracluster
medium. Detecting and characterizing the WHIM in filaments is one
of the major goals of current and future X-ray and UV missions
(eROSITA, Athena, Lynx).

### 21a.4 Magnetic fields in filaments

Simulations predict that magnetic fields are amplified and aligned
along filaments by shear flows and compression. The predicted field
strengths are ~10⁻⁹–10⁷ G — too weak to detect directly but
observable through Faraday rotation of background radio sources.
LOFAR and other arrays have detected enhanced rotation measures
behind filaments, consistent with ordered fields aligned with the
filament axis.

The origin of these fields is debated: they could be primordial
(seeded in the early Universe) or astrophysical (generated by
stars and AGN and transported into filaments). Simulations with
magnetic fields predict that the fields are amplified by a factor
of ~10³–10⁴ during structure formation, reaching ~10⁻⁷ G in
filaments.

### 21a.5 Galaxy evolution in filaments

Galaxies in filaments show intermediate properties between void
and cluster galaxies:

- **Star formation:** intermediate star formation rates — higher
  than cluster galaxies but lower than void galaxies.
- **Colors:** intermediate colors — redder than void galaxies but
  bluer than cluster galaxies.
- **Morphology:** intermediate morphologies — more spirals than
  clusters but more ellipticals than voids.
- **Gas content:** intermediate gas fractions — less than void
  galaxies but more than cluster galaxies.
- **Kinematics:** intermediate velocity dispersions — higher than
  void galaxies but lower than cluster galaxies.

This "pre-processing" in filaments is a key environmental effect
on galaxy evolution — galaxies are transformed before they reach
the cluster. The mechanisms include tidal interactions, harassment,
gas stripping, and starvation (the cutoff of fresh gas supply) [OBSERVATIONALLY INFERRED].

### 21a.6 Filament detection in observations

Filaments are detected in observations using several algorithms:

- **Redshift-space filament finders:** DisPerSE, NEXUS, Bisous,
  skeleton analyses — applied to galaxy catalogs.
- **Photometric filament finders:** applied to photometric surveys
  with photo-z smearing.
- **Weak-lensing filament finders:** applied to cosmic shear maps.
- **Machine-learning filament finders:** neural networks trained on
  simulations identify filaments in observations.

Each algorithm has different strengths and weaknesses: DisPerSE is
sensitive to the topology of the density field; NEXUS is sensitive
to the multiscale structure; Bisous is probabilistic and accounts
for the filament network's connectivity; skeleton analyses are
simple but sensitive to noise. The choice of algorithm affects the
resulting filament catalog — there is no unique "true" filament.

### 21a.7 Filaments at high redshift

Filaments at high redshift (z > 2) are difficult to observe because
galaxies are faint and the filament network is still forming.
Photometric surveys (DES, HSC) and simulations predict that
filaments existed at z ~ 2–3 but were less pronounced than today.
21-cm intensity mapping will map the high-redshift filament network
before galaxy formation was complete — a key goal of SKA.

### 21a.8 The connection to cosmic reionization

Filaments may have played a special role in cosmic reionization —
the process by which the intergalactic medium was ionized. The
first stars and galaxies formed in the densest regions of the
cosmic web — the nodes and filaments — and their UV radiation
ionized the surrounding gas. The geometry of the cosmic web may
have determined the topology of reionization — a key question for
upcoming 21-cm surveys.

## 21b. Filament Surveys and Detection Methods

### 21b.1 Filament finders

No unique definition of a filament exists; the answer depends
on the algorithm, smoothing scale, and tracer. The main
approaches are:

- **DisPerSE** (Sousbie 2011): uses discrete Morse theory and
  persistence to identify filaments as topological ridges in
  the density field; robust to noise but requires a choice of
  persistence threshold.
- **NEXUS** (Cautun et al. 2013): classifies structure using
  the eigenvalues of the Hessian of the smoothed density or
  tidal field; provides a continuous "cosmic web" classification.
- **Bisous** (Tempel et al. 2014): models filaments as a marked
  point process of cylinders via Bayesian inference; produces
  filament catalogs with orientation and uncertainty estimates [DIRECTLY OBSERVED].
- **Skeleton/medial-axis methods**: extract the geometric
  skeleton of the smoothed density field; simple but sensitive
  to smoothing choices.
- **Graph-based methods**: connect groups/clusters via the
  minimum spanning tree of the galaxy distribution.

Each method returns a different filament catalog from the same
data, and the differences are largest for low-density,
short, or highly curved filaments. Comparing catalogs across
methods is an important consistency check.

### 21b.2 Measured filament properties

Observational catalogs from SDSS and 2dFGRS report:

- **Lengths**: typically ~10–50 Mpc, with the longest known
  filaments exceeding 100 Mpc (e.g., the Sloan Great Wall
  filament).
- **Widths**: ~1–5 Mpc, depending on the density threshold and
  smoothing scale used.
- **Galaxy overdensities**: typically δ ~ 1–5 relative to the
  cosmic mean, lower than clusters but higher than walls.
- **Luminosity functions**: filament galaxies have luminosity
  functions intermediate between field and cluster galaxies,
  with a slight deficit of the brightest galaxies compared to
  clusters.
- **Stellar masses**: typical filament galaxies have M* ≈
  10^10–10^11 M☉, similar to field galaxies.

The galaxy content of filaments is consistent with the
pre-processing picture: galaxies in filaments show intermediate
colors and star formation rates between field and cluster
populations, suggesting gradual environmental processing
before cluster infall.

### 21b.3 WHIM and diffuse gas

Filaments are predicted to contain the warm-hot intergalactic
medium (WHIM) — gas at T ~ 10^5–10^7 K that is too hot to emit
in optical/UV lines but cool enough to produce X-ray emission
and UV absorption. Observational searches include:

- **X-ray emission**: stacking analyses of ROSAT, XMM-Newton,
  and eROSITA data around filament axes have detected diffuse
  soft X-ray emission consistent with WHIM predictions.
- **UV absorption**: O VI and O VII absorption lines in quasar
  spectra trace WHIM at lower temperatures; surveys find the
  WHIM contains ~30–40% of the missing baryons.
- **Sunyaev–Zel'dovich effect**: stacking Planck CMB maps
  around known filaments constrains the thermal electron
  content; results are consistent with WHIM models but
  limited by dust contamination.
- **Fast radio bursts**: dispersion measures of FRBs probe
  the ionized baryon content along their sightlines; some FRBs
  intersecting known filaments show excess dispersion
  consistent with WHIM.

### 21b.4 Magnetic fields

Polarized radio sources behind filaments show enhanced Faraday
rotation measures, suggesting ordered magnetic fields of
~10⁻⁹–10⁻⁸ G in filaments — orders of magnitude weaker than in
clusters but stronger than in the void. The origin of these
fields is debated: they could be primordial (from the early
Universe), generated by small-scale dynamos in forming
structure, or amplified by shocks and shear flows during
structure formation. LOFAR and upcoming SKA polarimetry will
map filament magnetic fields in detail.

## 22. Comprehensive Synthesis

Galaxy filaments are the connective tissue of the cosmic web — the
elongated channels along which matter flows from voids and walls into
clusters. They are simultaneously the most visually obvious and the
most theoretically subtle component of large-scale structure: obvious
because they dominate the galaxy distribution on ~10–100 Mpc scales,
subtle because their definition depends on the smoothing scale, the
algorithm, and the tracer. They are the primary sites of the
warm-hot intergalactic medium, the likely locations of ordered
magnetic fields, and the environments where galaxies are "pre-processed"
before cluster infall. Every advance in our understanding of the cosmic
web — from the CfA slices to DESI, from N-body to hydrodynamical
simulations — has deepened our appreciation of filaments as the
backbone of cosmic structure.

## 23. Bibliography

### Books and reviews
- Coles, P., & Lucchin, F. 2002, *Cosmology* (Wiley).
- Mo, H., van den Bosch, F. C., & White, S. D. M. 2010, *Galaxy
  Formation and Evolution* (Cambridge).
- Van de Weygaert, R., & Platen, E. 2011, "Cosmic Web," in *Planets,
  Stars and Stellar Systems*.
- Cautun, M., van de Weygaert, R., & Jones, B. J. T. 2014, MNRAS 441,
  2923 (review of cosmic web classification).

### Original papers
- Zeldovich, Y. B. 1970, A&A 5, 84.
- Einasto, J., et al. 1982, MNRAS 198, 49 (Coma–Virgo supercluster).
- de Lapparent, V., Geller, M. J., & Huchra, J. P. 1986, ApJ 302, L1.
- Geller, M. J., & Huchra, J. P. 1989, Science 246, 897.
- Bond, J. R., Kofman, L., & Pogosyan, D. 1996, Nature 380, 603.
- Forero-Romero, J. E., et al. 2009, MNRAS 396, 1815 (t-web).
- Hahn, O., Porciani, C., Carollo, C. M., & Dekel, A. 2007, MNRAS
  375, 489 (cosmic web classification).
- Springel, V., et al. 2005, Nature 435, 629 (Millennium).
- Vogelsberger, M., et al. 2014, Nature 509, 177 (Illustris).
- Pillepich, A., et al. 2018, MNRAS 475, 648 (IllustrisTNG).
- Schaye, J., et al. 2015, MNRAS 446, 521 (EAGLE).
- Dave, R., et al. 2019, MNRAS 486, 2827 (SIMBA).
- Hernández-Aguayo, H., et al. 2020, MNRAS 491, 3493 (filament
  profiles).
- Bonjean, V., et al. 2020, A&A 638, A35 (Bisous filament finder).
- Planck Collaboration 2015, A&A 581, A14 (magnetic fields).

### Catalogues / data releases
- SDSS DR17; 2dFGRS; DES Y3; KiDS-1000; HSC Y3; eROSITA all-sky.

## 24. Glossary

- **Filament:** elongated overdensity connecting clusters, ~10–500 Mpc
  long, ~1–10 Mpc wide.
- **Wall/sheet:** 2D overdensity, intermediate between filaments and
  voids.
- **Tidal tensor:** T_ij = ∂²Φ/∂x_i∂x_j, defines web geometry.
- **Zeldovich approximation:** Lagrangian linear collapse theory.
- **WHIM:** warm-hot intergalactic medium, T ~ 10⁵–10⁷ K.
- **Pre-processing:** environmental galaxy evolution before cluster
  infall.
- **DisPerSE/NEXUS/Bisous:** filament detection algorithms.
- **T-web/V-web:** cosmic web classification by tensor eigenvalues.
- **Faraday rotation:** probe of magnetic fields via polarized radio
  sources.
- **SZ effect:** Sunyaev–Zel'dovich distortion probing hot gas.

## 25. Equation and Symbol Index

- ρ(R) = ρ₀/[1+(R/R_c)²]^{p/2} — filament density profile.
- T_ij = ∂²Φ/∂x_i∂x_j — tidal tensor.
- λ1 ≥ λ2 ≥ λ3 — eigenvalue classification of web elements.
- M ≈ πR²Lρ̄(1+δ) — filament mass estimate.
- t_ff ≈ 1/√(Gρ̄(1+δ)) — filament dynamical time.
- β = f/b — RSD parameter.
- v_inflow ~ 50–300 km/s — matter flow along filaments.

## 26. Suggested Further Study

- Van de Weygaert & Platen (2011) for the cosmic web review.
- Cautun et al. (2014) for classification schemes.
- Hernán-Caballero et al. (2020) for filament galaxy content.
- IllustrisTNG and EAGLE papers for simulation predictions.
- eROSITA and Athena documentation for WHIM searches.
- LOFAR polarimetry papers for magnetic fields.
