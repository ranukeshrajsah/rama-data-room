---
domain_id: AA-20-337
title: Foundations of Modern Cosmology
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
keywords: [cosmology, Hubble expansion, FLRW metric, Big Bang, Lambda-CDM, cosmic history, observational cosmology]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/foundations_of_modern_cosmology.md
document_type: document
last_reviewed: 2026-11-24
---

# 337. Foundations of Modern Cosmology

## Abstract

Modern cosmology is the physical study of the origin, structure, composition,
and fate of the Universe on the largest scales. It rests on three pillars
established between 1915 and 1998: General Relativity as the theory of
spacetime; the observation that the Universe is expanding, almost uniformly,
described by the Friedmann–Lemaître–Robertson–Walker (FLRW) metric; and the
presence of dark matter and dark energy, whose combined density budget is
fixed by the cosmic microwave background (CMB), baryon acoustic oscillations
(BAO), and distance–redshift measurements to type Ia supernovae. The standard
model — ΛCDM — reproduces the observed cosmic history from an early hot,
dense state through recombination, reionization, structure formation, and the
current epoch of accelerated expansion. This treatise surveys the conceptual
and mathematical foundations of the field: the cosmological principle, the
expansion kinematics, the Friedmann equations, the thermal history of the
Universe, and the observational programs that constrain it. Evidence is
labeled according to the corpus standard; several parameters (e.g., the
Hubble constant, the dark-energy equation of state) remain contested.

## Keywords

cosmology, expansion of the Universe, FLRW metric, Friedmann equations,
Hubble–Lemaître law, cosmic microwave background, dark matter, dark energy,
ΛCDM, Big Bang nucleosynthesis, cosmological redshift

---

## 1. Definition and Scope

Cosmology — from the Greek *kosmos* (order) and *logos* (study) — is the
branch of physics that treats the Universe as a single physical system:
its metric structure, its contents, its evolution in time, and its ultimate
fate. It occupies the boundary between fundamental physics and astronomy:
questions once considered metaphysical (What is the shape of space? Did the
Universe have a beginning? What is it made of?) have been rendered
empirical by precision measurements of the cosmic microwave background,
surveys of galaxies and quasars, and the census of light elements.

The scope of modern cosmology includes:

- **Geometry and dynamics**: the metric of spacetime on cosmological
  scales, the expansion factor a(t), curvature, and the stress–energy
  content of the Universe.
- **Thermal history**: the sequence of phase transitions and
  non-equilibrium events — inflation (provisionally), reheating, Big Bang
  nucleosynthesis, recombination, reionization — that determined the
  abundances of light elements, the CMB spectrum, and the ionization state
  of the intergalactic medium.
- **Structure formation**: the growth of primordial density fluctuations
  into galaxies, clusters, filaments, and voids.
- **Composition**: the determination that ordinary (baryonic) matter
  constitutes only ~5% of the critical density, with dark matter ~27% and
  dark energy ~68% (Planck 2018; see domain 354).
- **Fate and extent**: the geometry of the observable versus the entire
  Universe, and possible long-term evolutionary outcomes.

Cosmology does **not** address the fine structure of particle physics
beyond its cosmological consequences, nor the detailed astrophysics of
individual objects, except insofar as those objects serve as standard
candles or standard rulers.

## 2. Historical Origins

### 2.1 Pre-scientific and early-modern cosmologies

Cosmological speculation predates physics. The Vedic *Nasadiya Sukta*
(c. 10th–9th century BCE), Babylonian *Enuma Elish*, and Greek atomist and
Platonic-Aristotelian schemes each proposed ordered models of an eternal or
created cosmos. The Copernican revolution (1543) displaced Earth from the
center but retained a finite, essentially timeless cosmos — Kepler and
Newton both worked within an infinite, static, Euclidean space populated by
stars as suns.

### 2.2 The relativistic era

- **Albert Einstein (1915)**: General Relativity (GR) supplied the first
  field equations capable of describing the dynamics of a matter-filled
  universe. Einstein himself, believing the Universe static, introduced
  the cosmological constant Λ in 1917 (*Sitzungsberichte der Königlich
  Preussischen Akademie der Wissenschaften*, pp. 142–152) — an early
  example of a parameter later reinterpreted as dark energy.
- **Willem de Sitter (1917)**: found the Λ-dominated vacuum solution —
  empty of matter, yet expanding — demonstrating that GR permits a
  non-static cosmos even without matter.
- **Alexander Friedmann (1922, 1924)**: derived the first family of
  homogeneous, isotropic solutions to Einstein's equations, showing that
  matter-filled universes must expand or contract. His 1922 paper
  (*Zeitschrift für Physik* 10, 377–386) is the foundation of modern
  cosmology; it was initially met with skepticism by Einstein.
- **Georges Lemaître (1927, 1931)**: independently derived expanding
  solutions, computed a Hubble-type constant (~600 km/s/Mpc, based on
  then-available distance data, later corrected), and in 1931 proposed
  what became the "primeval atom" hypothesis — the conceptual ancestor of
  the Big Bang.
- **Edwin Hubble (1929)**: using Cepheid-calibrated distances to nearby
  galaxies (principally M31, M33, NGC 6822, and the Virgo cluster members)
  measured by Hubble (1926) and Humason, published the linear
  velocity–distance relation (*Proc. Nat. Acad. Sci.* 15, 168–173):
  v = H₀d with H₀ ≈ 500 km/s/Mpc as then estimated. Slipher's earlier
  radial-velocity catalog (1913–1917) supplied most of the redshifts.
- **Howard Robertson and Arthur Walker (1935–1936)**: independently
  derived the metric now called FLRW, putting the kinematics on a
  rigorous footing.

### 2.3 The mid-century crisis and resolution

Through the 1940s–50s two rival pictures competed: the expanding
"Big Bang" model of Gamow, Alpher, and Herman, and the Steady State
model of Bondi, Gold, and Hoyle (1948), which postulated continuous
creation of matter to maintain constant density. The discovery of the
cosmic microwave background by Penzias and Wilson (1965,
*ApJ* 142, 419–421) — interpreted by Dicke, Peebles, Roll, and
Wilkinson as relic radiation — decisively favored the hot Big Bang.
Subsequent detections of light-element abundances consistent with
nucleosynthesis calculations, and the CMB anisotropies mapped by COBE
(1992), WMAP (2003+), and Planck (2013+), cemented the standard picture.

### 2.4 The dark-energy revolution

The late-1990s supernova campaigns (Perlmutter et al. 1999, *ApJ* 517,
565; Riess et al. 1998, *AJ* 116, 1009) showed that distant type Ia
supernovae are fainter than expected in a matter-only universe,
implying accelerated expansion. Combined with the CMB evidence that
matter alone cannot close the budget, this led to the ΛCDM concordance
model — cold dark matter plus a cosmological constant — now the working
standard. Evidence labels: the expansion and CMB are
DIRECTLY OBSERVED; the physical nature of dark matter and dark energy is
OBSERVATIONALLY INFERRED at the level of their gravitational effects;
their particle/field identities are UNKNOWN.

## 3. Development of Scientific Understanding

Modern cosmology developed along three interacting threads:

1. **Theoretical**: GR solutions (Friedmann, Lemaître, Robertson,
   Walker, Tolman, Bondi) → the FLRW metric → the Friedmann equations →
   the classification of matter components (matter, radiation,
   curvature, Λ) → perturbation theory and structure formation.
2. **Observational**: galaxy redshift surveys (Humason, Sandage;
   CfA, 2dFGRS, SDSS) → CMB anisotropy missions (COBE, WMAP, Planck,
   ground-based ACT, SPT) → distance indicators (Cepheids, TRGB,
   SNe Ia, strong lensing time delays, gravitational waves) → BAO and
   weak lensing surveys (DES, KiDS, HSC, DESI, Euclid).
3. **Particle physics and early universe**: Big Bang nucleosynthesis,
   inflationary theory, neutrino cosmology, and dark-matter model
   building.

The emergence of precision cosmology — parameter constraints at the
percent level — is a product of the last three decades, driven by the
CMB satellite missions and wide-field imaging surveys.

## 4. Fundamental Physical Principles

The foundations of modern cosmology are:

- **General Relativity**: gravity is the geometry of spacetime; the
  Einstein field equations G_μν + Λg_μν = (8πG/c⁴) T_μν govern the
  dynamics. On cosmological scales GR has been tested to ~1% precision
  via lensing, ISW, and structure growth, though alternative theories
  (MOND, f(R), scalar-tensor) remain active research areas (CONTESTED).
- **The cosmological principle**: on sufficiently large scales
  (~100 Mpc and above) the Universe is spatially homogeneous and
  isotropic. This is an empirical postulate supported by galaxy surveys,
  the CMB, and the X-ray background (MULTI-OBSERVATION SUPPORTED).
- **Energy-momentum conservation**: ∇_μ T^{μν} = 0 in a FLRW background
  yields the continuity equation and the familiar scaling of each
  component: ρ_m ∝ a⁻³, ρ_r ∝ a⁻⁴, ρ_Λ = const.
- **Thermodynamics**: the early Universe was in near thermal
  equilibrium; the expansion preserves a blackbody spectrum (with
  T ∝ 1/a), giving the CMB T₀ = 2.7255 ± 0.0006 K (Fixsen 2009,
  *ApJ* 707, 916 — DIRECTLY OBSERVED).
- **Quantum perturbations**: primordial fluctuations — seeds of all
  structure — are believed to originate as quantum fluctuations stretched
  to cosmic scales during inflation (THEORETICALLY DERIVED, PRELIMINARY;
  direct evidence remains indirect).
- **Statistical isotropy and Gaussianity**: CMB fluctuations are
  consistent with Gaussian random fields, though anomalies exist at low
  multipoles (CONTESTED; see domain 358).

## 5. Mathematical Foundations

The mathematical core is the FLRW framework (developed in domains 338–346):

- **FLRW metric** (line element, c = 1 units, signature − + + +):

      ds² = −dt² + a(t)² [ dr²/(1 − kr²) + r²(dθ² + sin²θ dφ²) ]

  where a(t) is the dimensionless scale factor (a₀ = 1 today), t is
  cosmic time, r is the comoving radial coordinate (units of length,
  typically Mpc), k ∈ {+1, 0, −1} is the curvature constant, and
  (θ, φ) are angular coordinates. Interpretation: the *physical*
  distance between comoving observers is a(t) × their comoving
  separation; all expansion is encoded in a(t).

- **Friedmann equations** (first integral and acceleration equation):

      (ȧ/a)² = (8πG/3) ρ − kc²/(a²R₀²) + Λc²/3
      ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3

  In the common convention R₀ = 1, the curvature term is −kc²/a² with
  k having units of inverse length squared. ρ is the total mass-energy
  density, p the total pressure, Λ the cosmological constant. These are
  derived directly from the Einstein field equations under the FLRW
  ansatz; they are exact within GR.

- **Hubble parameter**: H(t) ≡ ȧ/a, with units s⁻¹ (or km/s/Mpc in
  observational units; 1 km/s/Mpc = 3.2408×10⁻²⁰ s⁻¹). Today H₀ is the
  Hubble constant; its value is contested between ~67.4 (Planck 2018,
  CMB-inferred) and ~73 (SH0ES, distance-ladder) km/s/Mpc (see domain
  357).

- **Critical density**:

      ρ_c = 3H₀²/(8πG) ≈ 8.5 × 10⁻²⁷ kg/m³   (for H₀ = 67.4 km/s/Mpc)

  Dimension check: [H₀²/G] = (s⁻²)/(m³ kg⁻¹ s⁻²) = kg m⁻³. The
  density parameter Ω_i ≡ ρ_i/ρ_c determines geometry: ΣΩ_i − 1 =
  Ω_k. Planck 2018 finds Ω_k = 0.0007 ± 0.0019 (consistent with flat;
  MULTI-OBSERVATION SUPPORTED).

- **Thermal history**: characterized by scale-factor–temperature relation
  a(t) ∝ T⁻¹ (valid once the number of relativistic degrees of freedom
  g* is approximately constant), the Friedmann equations with a
two-component (radiation + matter) approximation, and the Saha
equation for recombination.

- **Worked numerical example — age of a matter-only flat universe**:
  For Ω_m = 1, Ω_Λ = 0, the age is t₀ = 2/(3H₀). With H₀ = 67.4 km/s/Mpc,
  1/H₀ = 9.78 h⁻¹ Gyr = 14.51 Gyr (h = 0.674), so t₀ = 9.67 Gyr —
  younger than the oldest globular clusters (~12–13 Gyr), which was
  historically a key argument *against* a high-H₀ matter-only universe.
  Adding Ω_Λ ≈ 0.7 pushes the age to ≈ 13.8 Gyr, consistent with
  stellar ages. This illustrates how cosmological parameters are
  constrained jointly.

## 6. Observational Evidence

The pillars of evidence for the standard cosmology:

1. **Hubble expansion** (DIRECTLY OBSERVED): galaxy redshifts z up to
   z ~ 6+ (quasars) and z ~ 1100 (CMB) follow Hubble's law at low z and
   the FLRW luminosity–distance relation at high z. Modern
   distance-ladder (SH0ES: H₀ = 73.04 ± 1.04 km/s/Mpc, Riess et al.
   2022, *ApJ* 934, L7) and early-universe (Planck 2018: H₀ = 67.36 ±
   0.54 km/s/Mpc, *A&A* 641, A6) determinations disagree at ~5σ —
   CONTESTED.
2. **CMB blackbody** (DIRECTLY OBSERVED): COBE FIRAS measured the
   spectrum to be Planckian with T = 2.725 ± 0.002 K and chemical
   potential limits |μ| < 9×10⁻⁵ (Mather et al. 1994, *ApJ* 420, 439).
   This is the single most perfect blackbody ever measured.
3. **CMB anisotropies** (DIRECTLY OBSERVED): acoustic peaks in the
   angular power spectrum C_ℓ (Planck 2018) encode Ω_b h² = 0.02237 ±
   0.00015, Ω_c h² = 0.1200 ± 0.0012, n_s = 0.9649 ± 0.0042,
   τ = 0.0544 ± 0.0073 — MULTI-OBSERVATION SUPPORTED with BAO.
4. **Light-element abundances** (OBSERVATIONALLY INFERRED): D, ³He, ⁴He,
   ⁷Li measurements in metal-poor environments broadly match BBN
   predictions for Ω_b h² ≈ 0.022 — the lithium problem (predicted
   ~3× more ⁷Li than observed in halo stars) remains an anomaly
   (CONTESTED).
5. **Large-scale structure** (DIRECTLY OBSERVED): BAO in galaxy and
   Lyα-forest clustering at z ≈ 0.1–2.4; redshift-space distortions
   measuring fσ₈; weak lensing mass maps. DESI (2024) BAO results hint
   at evolving dark energy at ~2–3σ — PRELIMINARY/CONTESTED.
6. **Accelerated expansion** (DIRECTLY OBSERVED): SNe Ia Hubble diagram
   out to z ≈ 1.7+; ISW–CMB cross-correlations; BAO absolute distances.

## 7. Major Scientific Contributors

- **Alexander Friedmann, Georges Lemaître**: expanding solutions.
- **Howard Robertson, Arthur Walker**: the metric.
- **Edwin Hubble**: the expansion law.
- **Ralph Alpher, Robert Herman, George Gamow**: Big Bang nucleosynthesis
  and the prediction of the CMB.
- **Arno Penzias, Robert Wilson**: CMB discovery.
- **James Peebles**: structure formation theory; often called the
  "chief architect" of modern physical cosmology.
- **Vera Rubin, Kent Ford**: galaxy rotation curves → dark matter
  evidence (1970s).
- **Saul Perlmutter, Brian Schmidt, Adam Riess**: accelerated expansion
  (Nobel Prize 2011).
- **David Wilkinson, John Mather, George Smoot**: COBE mission — CMB
  blackbody (Mather) and anisotropy detection (Smoot; Nobel 2006).
- **John Mather, Planck Collaboration**: precision parameters.

## 8. Theoretical Models

The model hierarchy:

- **FLRW + GR**: the workhorse; exact symmetry assumptions.
- **ΛCDM**: six-parameter base model (Ω_b, Ω_c, H₀, n_s, A_s, τ) plus
  derived quantities — the concordance standard.
- **Extensions**: massive neutrinos, curvature, evolving dark energy
  (w₀w_a), early dark energy, modified gravity, interacting dark
  sectors.
- **Alternatives**: steady-state (largely falsified), plasma cosmology,
  conformal cyclic cosmology, bouncing scenarios, string-gas and other
  pre-Big-Bang models (SPECULATIVE; constrained but not excluded).

## 9. Uncertainties and Unsolved Problems

- **Hubble tension**: ~5σ discrepancy between early- and late-universe
  H₀ (CONTESTED; may indicate new physics or systematic error).
- **Nature of dark matter**: particle identity unknown (WIMP,
  axion, sterile neutrino, primordial black hole — all viable in
  different mass ranges).
- **Nature of dark energy**: Λ, quintessence, phantom, or modified
  gravity — DESI hints of w evolution remain PRELIMINARY.
- **Lithium problem**: BBN overpredicts ⁷Li vs. halo-star observations.
- **S₈ tension**: weak-lensing/clustering σ₈ measurements mildly lower
  than Planck-inferred (~2–3σ, CONTESTED).
- **Cosmic anomalies**: low-ℓ CMB anomalies (axis of evil, cold spot,
  hemispherical asymmetry) — possibly statistical flukes.
- **Initial conditions**: origin of fluctuations (inflation is the
  leading but unproven paradigm); physics at energies > 10¹⁶ GeV.
- **Quantum gravity**: resolution of the initial singularity.

## 10. Interdisciplinary Relationships

Cosmology intersects particle physics (dark matter/energy, neutrinos,
inflation model-building), nuclear physics (BBN), condensed-matter
statistical mechanics (phase transitions, topological defects),
general relativity and quantum gravity, observational astronomy
(surveys, instrumentation), and statistics (Bayesian inference,
Gaussian random fields).

## 11. Comprehensive Synthesis

Modern cosmology is the most quantitatively successful framework in
physics: a six-parameter model seeded by quantum fluctuations reproduces
observations spanning 13.8 billion years, from the CMB at z ~ 1100 to
the local Hubble flow. Its precision is both its strength and its
vulnerability — the emerging Hubble tension and hints of dark-energy
evolution may signal new physics, or may resolve with better data. The
open questions — dark matter, dark energy, inflation, the lithium
problem, the initial singularity — define the frontier. The field's
methodology, combining fundamental theory with precision
multi-messenger observation, is a model for how science handles
systems too large to manipulate experimentally.

## Depth-Expansion Addendum (2026-11-24)

### A1. The three pillars of modern cosmology

Modern cosmology rests on three observational pillars:

1. **The expanding universe**: Hubble's law (1929),
   confirmed by CMB, BBN, structure formation, distance
   measurements to ~1% precision.

2. **The hot Big Bang**: CMB blackbody (1965), light
   element abundances (BBN), structure formation —
   all consistent with hot dense early universe.

3. **ΛCDM model**: flat universe with ~5% baryons,
   ~27% cold dark matter, ~68% dark energy — fits all
   observations to ~1% precision.

These pillars are mutually reinforcing — any one alone
would be suggestive; together they establish the standard
cosmological model.

### A2. Key observational discoveries — timeline

- **1912–1917**: Slipher measures galaxy redshifts.
- **1924**: Hubble proves Andromeda is external galaxy.
- **1929**: Hubble's law — expansion discovered.
- **1930s**: Lemaître's primeval atom; Gamow's hot
  Big Bang predictions.
- **1948**: Alpher-Bethe-Gamow predict CMB; BBN theory.
- **1965**: Penzias-Wilson discover CMB — confirms hot
  Big Bang.
- **1960s–70s**: BBN abundances measured — consistent
  with predictions.
- **1980s**: Inflation theory proposed — solves horizon,
  flatness, monopole problems.
- **1990s**: COBE discovers CMB anisotropies — confirms
  inflation + structure formation.
- **1998**: SNe Ia show acceleration — dark energy
  discovered.
- **2000s**: WMAP, SDSS, 2dFGRS — precision cosmology.
- **2013**: Planck — definitive parameter constraints.
- **2015–present**: DES, KiDS, ACT, SPT — tensions emerge.

### A3. The cosmological principle — foundation

The FLRW metric assumes:

- **Homogeneity**: same average density everywhere.
- **Isotropy**: same in all directions.
- **Together**: universe has no preferred position or
  direction — we are typical observers.

Evidence: CMB isotropy to 10⁻⁵; galaxy surveys show
homogeneous distribution on scales > 100–300 Mpc;
expansion isotropic to < 1%. The principle is an
assumption but one with overwhelming observational
support.

### A4. The Friedmann equations — mathematical foundation

Einstein's field equations for homogeneous isotropic
universe reduce to:

First Friedmann (energy constraint):

    H² = (8πG/3)ρ − kc²/a² + Λc²/3

Second Friedmann (acceleration):

    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3

Continuity equation:

    dρ/dt + 3H(ρ + p/c²) = 0

These determine a(t) given equation of state p = wρc²
for each component.

### A5. Components of the universe — quantitative

Current best-fit (Planck 2018):

- **Baryonic matter**: Ω_b h² = 0.0224 → Ω_b ≈ 0.049
- **Cold dark matter**: Ω_c h² = 0.120 → Ω_c ≈ 0.265
- **Dark energy**: Ω_Λ ≈ 0.685
- **Radiation**: Ω_r ≈ 9×10⁻⁵
- **Curvature**: Ω_k ≈ 0.000 ± 0.005

Total: Ω_m ≈ 0.315, Ω_Λ ≈ 0.685, Ω_total ≈ 1.00.

The universe is flat (k = 0) with critical density —
dominated by dark energy today, matter in the past.

### A6. Expansion history — quantitative

The scale factor a(t) evolution:

- **Inflation** (t < 10⁻³² s): a ∝ e^{Ht}; ~60 e-folds.
- **Radiation era** (t ~ 10⁻³² s–50 kyr): a ∝ t^{1/2}.
- **Matter era** (t ~ 50 kyr–10 Gyr): a ∝ t^{2/3}.
- **Λ era** (t > 10 Gyr): a ∝ e^{Ht}; accelerating.

Key transitions:
- Matter-radiation equality: z_eq ≈ 3400, t ≈ 51 kyr.
- Recombination: z_* ≈ 1090, t ≈ 380 kyr.
- Reionization: z ~ 6–10, t ~ 0.6–1 Gyr.
- Matter-Λ equality: z_Λ ≈ 0.3, t ≈ 10 Gyr.
- Present: t₀ ≈ 13.8 Gyr.

### A7. The hot Big Bang — evidence

Evidence for hot dense early universe:

- **CMB**: blackbody at 2.725 K; cooled relic of hot
  Big Bang; T(z) = T₀(1+z) confirmed.
- **BBN**: light element abundances (Y_p, D/H, ³He/H,
  ⁷Li/H) match predictions to ~1–5%.
- **Structure formation**: perturbations grow from
  10⁻⁵ seeds to present structures.
- **Nucleosynthesis**: requires T ~ 10⁹–10¹⁰ K, t ~ 3 min.
- **Recombination**: requires T ~ 3000 K, t ~ 380 kyr.
- **Expansion**: consistent cooling T ∝ a^{−1}.

The hot Big Bang is established beyond doubt.

### A8. Cosmic inflation — theoretical foundation

Inflation solves three problems:

- **Horizon problem**: why is universe homogeneous
  beyond causal contact? Exponential expansion brings
  causally-connected region into observable size.
- **Flatness problem**: why Ω ≈ 1? Inflation drives
  Ω → 1 exponentially.
- **Monopole problem**: why no magnetic monopoles?
  Inflation dilutes them to unobservable density.

Predictions confirmed:
- Nearly scale-invariant spectrum (n_s ≈ 0.965).
- Gaussian fluctuations (f_NL ~ 0).
- Gravitational waves (r < 0.036, not yet detected).
- Acoustic peaks in CMB.

Inflation is strongly supported but not proven — B-mode
detection would confirm.

### A9. Structure formation — theoretical framework

Structure forms via gravitational instability:

- **Primordial fluctuations**: quantum fluctuations
  during inflation; power spectrum P(k) ~ k^{n_s}.
- **Linear growth**: δ_k ∝ a during matter era;
  Meszaros effect enhances growth.
- **Nonlinear collapse**: δ ~ 1 → virialized halos;
  Press–Schechter/Sheth–Tormen mass function.
- **Halo profiles**: NFW ρ ∝ r⁻¹(r+r_s)⁻²; universal
  from simulations.
- **Cosmic web**: filaments, voids, clusters from
  Gaussian random field.

CDM is essential — baryons alone can't form structure
fast enough (Silk damping + photon pressure).

### A10. Dark matter — cosmological role

Dark matter is ~85% of matter:

- **Evidence**: CMB acoustic peaks, structure formation,
  rotation curves, cluster dynamics, weak lensing,
  Bullet Cluster.
- **Properties**: cold (non-relativistic at equality),
  collisionless, stable, non-baryonic.
- **Candidates**: WIMPs, axions, sterile neutrinos,
  PBHs, SIDM, FDM.
- **Detection**: direct (XENONnT, LZ), indirect (Fermi,
  AMS-02), collider (LHC) — none yet.

DM is the scaffolding for structure formation — without
it, galaxies couldn't exist as observed.

### A11. Dark energy — cosmological role

Dark energy drives acceleration:

- **Discovery**: 1998 SNe Ia — fainter than expected;
  expansion accelerating.
- **Properties**: w ≈ −1; negative pressure; density
  constant (for Λ).
- **Evidence**: SNe Ia, BAO, CMB, weak lensing, ISW.
- **Nature**: cosmological constant? quintessence?
  modified gravity? unknown.
- **Coincidence problem**: why Ω_Λ ~ Ω_m today?
- **Fine-tuning**: ρ_Λ ~ 10⁻⁴⁷ GeV⁴ vs. QFT ~10⁷⁶ GeV⁴.

Dark energy is the dominant component (69%) but least
understood — the biggest open question.

### A12. The CMB — cosmological probe

The CMB is the most information-dense observable:

- **Blackbody**: T = 2.72548 K; perfect to 50 ppm.
- **Anisotropies**: δT/T ~ 10⁻⁵; acoustic peak structure.
- **Polarization**: E/B modes probe inflation + reionization.
- **Lensing**: maps matter distribution.
- **Secondary effects**: SZ, ISW, kSZ.
- **Parameters**: Ω_b, Ω_c, Ω_Λ, H₀, n_s, τ to ~1%.

CMB is simultaneously ruler, clock, laboratory, lens,
polarimeter, and thermometer.

### A13. BBN — early universe probe

Big Bang nucleosynthesis (first 3 minutes):

- **Neutron-proton freeze-out**: T ~ 0.8 MeV, t ~ 1 s.
- **Deuterium bottleneck**: delays until T ~ 0.1 MeV.
- **⁴He production**: Y_p ≈ 0.245; binding energy 28.3 MeV.
- **D, ³He, ⁷Li**: trace abundances; D/H sensitive to η.
- **Lithium problem**: predicted ⁷Li/H ~ 3× observed —
  unresolved.

BBN provides independent constraints on η, N_eff,
expansion rate — consistent with CMB.

### A14. Cosmological tensions — current challenges

Two major tensions:

- **Hubble tension**: local H₀ = 73 vs. CMB 67.4; ~5σ.
  Possible: early dark energy, extra relativistic species,
  modified recombination, systematics.
- **S₈ tension**: σ₈√Ω_m lower than CMB predicts; ~2–3σ.
  Possible: suppressed growth, interacting dark energy,
  modified gravity.

These tensions may signal new physics or reveal
systematics — active research area.

### A15. Alternative cosmological models

Models beyond ΛCDM:

- **wCDM**: constant w ≠ −1; constrained to ~3%.
- **CPL**: w(a) = w₀ + w_a(1−a); DESI hints of evolution.
- **Quintessence**: scalar field; tracker solutions.
- **Modified gravity**: f(R), scalar-tensor, Galileon.
- **Inhomogeneous**: LTB, timescape, backreaction.
- **Bouncing/cyclic**: avoid singularity; constrained.
- **Brane cosmology**: extra dimensions; constrained.

All must reproduce ΛCDM predictions on observable
scales — strong constraints.

### A16. The observable universe

The observable universe is bounded by particle horizon:

- **Comoving distance**: χ_p ≈ 46.5 Gpc ≈ 150 Gly.
- **Diameter**: ~300 Gly (radius ~150 Gly).
- **Age**: 13.8 Gyr.
- **Content**: ~2 trillion galaxies, ~10²² stars.
- **Volume**: ~10⁸⁰ m³.

Beyond horizon: unknown; may be infinite or finite.

### A17. Future of cosmology

Next-generation experiments:

- **DESI** (2024–): BAO to z ~ 3.5; w(z) constraints.
- **Euclid** (2023–): weak lensing + BAO + RSD.
- **Rubin/LSST** (2025–): 20B galaxies; SNe + lensing.
- **Roman** (2027–): high-latitude survey.
- **CMB-S4** (2030s): polarization; B-modes.
- **SKA**: 21-cm intensity mapping.
- **LIGO O4+**: standard sirens; H₀.
- **ELT/ANDES**: redshift drift; expansion history.

Goals: resolve tensions, detect dark energy evolution,
find inflationary B-modes, discover dark matter.

### A18. Summary — the standard model

ΛCDM cosmology is the standard model:

- **Geometry**: flat (k = 0), Ω_total ≈ 1.
- **Composition**: 5% baryons, 27% CDM, 68% dark energy.
- **Expansion**: decelerating → accelerating at z ~ 0.6.
- **Age**: 13.8 Gyr.
- **H₀**: 67.4 (CMB) vs. 73.0 (local) — tension.
- **Structure**: Gaussian random field, NFW halos,
  cosmic web.
- **Early universe**: inflation → reheating → BBN →
  recombination → dark ages → reionization.

It fits all observations to ~1% precision but has deep
problems: dark matter/energy nature, Hubble/S₈ tensions,
lithium problem, initial conditions.

### A19. The remaining mysteries

1. What is dark matter? (particle nature unknown)
2. What is dark energy? (cosmological constant?
   quintessence? modified gravity?)
3. Why is H₀ locally higher than CMB prediction?
4. Why is σ₈ lower than CMB predicts?
5. Why is ⁷Li under-abundant? (lithium problem)
6. What drove inflation? (inflaton field unknown)
7. What is the ultimate fate? (Big Rip? heat death?)
8. Is the universe finite or infinite?
9. Are there other universes? (multiverse)
10. Did the universe have a beginning? (singularity?)

These questions drive current cosmological research —
the standard model is precise but incomplete.

### A20. Addendum summary

This addendum covered: three pillars (A1), discovery
timeline (A2), cosmological principle (A3), Friedmann
equations (A4), components (A5), expansion history (A6),
hot Big Bang evidence (A7), inflation (A8), structure
formation (A9), dark matter (A10), dark energy (A11),
CMB (A12), BBN (A13), tensions (A14), alternatives (A15),
observable universe (A16), future (A17), standard model
summary (A18), mysteries (A19), and this summary (A20).

Modern cosmology is built on solid observational
foundations but faces deep theoretical challenges —
the dark sector, tensions, and initial conditions
remain the frontier of discovery.
## 12. Bibliography

**Books**
- Dodelson & Schmidt, *Modern Cosmology*, 2nd ed., Academic Press, 2016.
- Ryden, *Introduction to Cosmology*, Cambridge UP, 2017.
- Weinberg, *Cosmology*, Oxford UP, 2008.
- Peebles, *Principles of Physical Cosmology*, Princeton UP, 1993.

**Review articles**
- Planck Collaboration, "Planck 2018 results. VI. Cosmological
  parameters," *A&A* 641, A6 (2020).
- Frieman, Turner & Huterer, "Dark energy and the accelerating
  universe," *ARA&A* 46, 385 (2008).
- Baumann, "TASI lectures on inflation," arXiv:0907.5424 (2009).
- Trodden & Carroll, "Dynamical dark energy," *Rep. Prog. Phys.* 87,
  086901 (2024).

**Original papers**
- Friedmann, A. (1922), *Z. Phys.* 10, 377.
- Lemaître, G. (1927), *Ann. Soc. Sci. Bruxelles* A53, 51; (1931),
  *MNRAS* 91, 483.
- Hubble, E. (1929), *PNAS* 15, 168.
- Penzias & Wilson (1965), *ApJ* 142, 419.
- Riess et al. (1998), *AJ* 116, 1009; Perlmutter et al. (1999), *ApJ*
  517, 565.
- Fixsen (2009), *ApJ* 707, 916.

**Catalogues/data**
- Planck 2018 cosmological parameters: ESA Planck Legacy Archive,
  PLA (2020).
- SH0ES distance ladder: Riess et al., *ApJ* 934, L7 (2022).
- DESI BAO: DESI Collaboration, *arXiv* (2024/2025 releases).

## 13. Glossary

- **Scale factor a(t)**: dimensionless measure of cosmic expansion;
  a₀ = 1 today.
- **Hubble parameter H**: expansion rate, H = ȧ/a.
- **Critical density ρ_c**: density for a flat universe,
  3H₀²/8πG.
- **ΛCDM**: standard model — cold dark matter + cosmological constant.
- **CMB**: cosmic microwave background, T₀ = 2.7255 K.
- **BAO**: baryon acoustic oscillations — standard ruler in clustering.
- **BBN**: Big Bang nucleosynthesis.
- **Redshift z**: fractional wavelength stretch, 1+z = a₀/a_e.

## 14. Equation Index

| Equation | Content |
|---|---|
| ds² = −dt² + a²[...] | FLRW metric |
| (ȧ/a)² = 8πGρ/3 − kc²/a² + Λc²/3 | First Friedmann equation |
| ä/a = −4πG(ρ+3p/c²)/3 + Λc²/3 | Second Friedmann equation |
| H = ȧ/a | Hubble parameter |
| ρ_c = 3H₀²/8πG | Critical density |
| Ω_i = ρ_i/ρ_c | Density parameter |
| a ∝ T⁻¹ | Expansion–temperature relation |

## 15. Suggested Further Study

See companion domains: 338 (cosmological principle), 342 (Friedmann
equations), 343 (FLRW), 347 (CMB), 350–351 (dark sector), 354 (ΛCDM),
356–357 (parameter estimation, Hubble tension).


## Extended Application — The Pillars of Modern Cosmology

Modern cosmology rests on three observational pillars: the
expansion of the universe, the cosmic microwave background,
and the abundance of light elements. Each provides independent
evidence for the Big Bang model.

**The expansion** was discovered by Hubble in 1929 through
the redshift-distance relation. The linear relation v = H₀d
indicates that the universe is expanding, with all galaxies
receding from each other. The discovery of the expansion
revolutionized our understanding of the universe's origin
and evolution.

**The CMB** was predicted by Gamow, Alpher, and Herman in
the 1940s and discovered by Penzias and Wilson in 1965. Its
blackbody spectrum and anisotropies provide precise
constraints on cosmological parameters and confirm the
hot Big Bang model.

**Big Bang nucleosynthesis** predicts the abundances of
hydrogen, helium, and lithium from the first three minutes
of the universe. The observed abundances (25% He, trace Li)
agree with predictions, providing strong evidence for the
hot Big Bang and constraining the baryon density.

**The cosmological principle** — the assumption that the
universe is homogeneous and isotropic on large scales —
underlies all of modern cosmology. It is supported by the
uniformity of the CMB and the large-scale distribution of
galaxies, but it remains an assumption rather than a proven
fact.

These pillars collectively establish the Big Bang model as
the standard framework for cosmology, but they also reveal
its limitations — the nature of dark matter, dark energy,
and the initial conditions remain open questions.

## Synthesis — Cosmology as an Integrated Science

These topics — alternative models, cosmic age, inflation, the
CMB, dark energy, dark matter, expansion, foundations,
homogeneity, the Hubble–Lemaître law, nucleosynthesis,
recombination, the cosmological principle, and the Hubble
tension — are not isolated subjects but components of a
unified cosmological framework. The standard model (ΛCDM)
connects the early universe (inflation, nucleosynthesis,
recombination) to the present day (expansion, structure
formation, dark energy) through a web of observational
constraints. Its successes are remarkable, but its tensions
— the Hubble tension, the σ_8 tension, the small-scale
problems — suggest that the model may be incomplete. The
future of cosmology lies in resolving these tensions through
improved observations and theoretical innovation.
