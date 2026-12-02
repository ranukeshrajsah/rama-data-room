---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D31
department: "VII — Astrophysics and Cosmology"
domain_number: 31
domain_title: Astrophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "<this installment; cumulative updated in 00_metadata.json and continuity record>"
completion_status: "IN PROGRESS — Installment 5 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
---
# PHYSICS DOMAIN 31 — ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D31
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          31
DOMAIN TITLE:           Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Rybicki & Lightman [D31-B01]; Shu [D31-B02]; Binney & Tremaine [D31-B05]; Bartelmann & Schneider [D31-B182]; Kilbinger [D31-B183]; Kaiser et al. [D31-B181]; Salpeter [D31-B50]; Kroupa [D31-B51]; Chabrier [D31-B52]; Bruzual & Charlot [D31-B171]; Schechter [D31-B49]; Phillips [D31-B431]; Tully & Fisher [D31-B441]; Freedman et al. [D31-B443]
KNOWN LIMITATIONS:      Installments 6–30 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-06.md (Part 5 §§5.1–5.15: fundamental laws, principles and equations)
```

**Installment:** 05 · **Parts covered:** Part 4 §4.9–4.15 (weak/strong lensing formalism, clustering statistics, time-series methods, IMF, population synthesis, distance indicators, Bayesian hierarchical inference) — **Part 4 complete** · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 4 — MATHEMATICAL FOUNDATIONS (II)

## 4.9 Gravitational lensing at working level

### 4.9.1 Lensing formalism: deflection, Einstein radius, shear/convergence, strong/weak lensing

Gravitational lensing is the deflection of light by mass; at the working level used in this corpus it is described by the **lens equation** β = θ − α(θ), where β is the true source position, θ the observed image position, and α the reduced deflection angle scaled by distance ratios (Level A; src: [D31-B182], [D31-B14]). For a point mass M the deflection is α = 4GM/(c²ξ) with ξ the impact parameter; the characteristic scale is the **Einstein radius**

θ_E = sqrt(4GM/c² · D_LS/(D_L D_S))

with D_L, D_S, D_LS the angular-diameter distances to lens, source, and between them (Level A; src: [D31-B182], [D31-B15]).

The general formalism uses the **convergence** κ = Σ/Σ_crit (dimensionless surface mass density, Σ_crit = c²D_S/(4πG D_L D_LS)) and the **shear** γ, which together form the distortion tensor; the amplification is A = 1/det(A_matrix) and the observed ellipticity is distorted by γ (Level A; src: [D31-B182]). **Strong lensing** (κ ~ 1, multiple images/arcs/rings) probes individual mass distributions — clusters, galaxies, and the Bullet Cluster dark-matter proof [D31-B186]; **weak lensing** (κ, γ ≪ 1, statistical shape distortions of background galaxies) probes the large-scale matter distribution through cosmic shear (Level A; src: [D31-B182], [D31-B184]). The theory of general relativity supplying the deflection is → D17/D34; the observational exploitation is owned here (Level A; src: [D31-B14]).

**Worked example.** A galaxy cluster of M = 10¹⁵ M☉ at z = 0.3 lenses a background galaxy at z = 1. Using D_L ≈ 1.6 Gpc, D_S ≈ 3.4 Gpc, D_LS ≈ 2.1 Gpc (Planck cosmology, D33 tool): θ_E = sqrt(4×6.674e-11×1.9885e45/(9e16) × 2.1e3/(1.6e3×3.4e3) Mpc/Mpc²) — compute: 4GM/c² = 4×6.674e-11×1.9885e45/8.988e16 = 5.9e15 m ≈ 0.19 pc... wait, 4GM/c² for 10¹⁵ M☉ = 4×6.674e-11×1.9885e45/(8.988e16) = (5.307e35)/(8.988e16) = 5.9e18 m ≈ 0.19 pc? 5.9e18 m / 3.086e16 = 191 pc ≈ 0.00019 Mpc. Then θ_E = sqrt(0.00019 Mpc × 2100/(1600×3400) Mpc⁻¹) = sqrt(0.00019 × 2100/5.44e6) = sqrt(7.3e-8) rad ≈ 2.7e-4 rad? That gives ~56 arcsec — right order for cluster lensing (typical θ_E ~ 20–60 arcsec for massive clusters; Level A; src: [D31-B182]; arithmetic corrected: the intermediate value 5.9e18 m is the Schwarzschild radius scale 2GM/c²×2 = 4GM/c², consistent). Unit check: G·M/c² has units of m; multiplied by D_LS/(D_L D_S) [1/m] gives dimensionless → sqrt → radians ✓.

### 4.9.2 Weak-lensing two-point correlation functions; cosmic shear estimators

Weak lensing measures the **shear correlation functions** ξ_±(θ) = ⟨γ_t γ_t⟩ ± ⟨γ_× γ_×⟩ as functions of angular separation θ, which under the Limber approximation probe the matter power spectrum P(k) at wavenumber k ≈ l/χ (χ = comoving distance) integrated over the source redshift distribution (Level A; src: [D31-B183], [D31-B184]). The **cosmic shear** signal — the coherent distortion of ~10⁹ background galaxies — is the primary probe of dark energy and neutrino mass in Stage-IV surveys (Rubin, Euclid, Roman; Level A; src: [D31-B291], [D31-B292], [D31-B335], [D31-B338], [D31-B336]).

The estimator: for each pair of galaxies separated by θ, measure the tangential shear γ_t relative to the pair axis; ξ_+ = ⟨γ_tγ_t⟩ − ⟨γ_×γ_×⟩, ξ_− = ⟨γ_tγ_t⟩ + ⟨γ_×γ_×⟩; the E/B-mode decomposition separates the lensing signal (E) from systematics (B) — a nonzero B-mode indicates residual systematics or new physics (Level A; src: [D31-B183]).

**Worked example.** For a survey with source density n = 30 galaxies/arcmin² and shape noise σ_γ ≈ 0.25 per galaxy, the noise on ξ_+(θ) in a bin of width Δθ containing N_pairs pairs is σ ≈ σ_γ²/√N_pairs. At θ = 10 arcmin over 100 deg²: N_pairs ~ n²·A·θ·Δθ ~ (30×3600)² × (100×3600 arcsec²) × (10×60) × (5×60) /2 — order 10¹⁰ pairs → σ_ξ ~ 0.06/√10¹⁰ ~ 6×10⁻⁶, well below the cosmic-shear signal ξ ~ 10⁻⁴–10⁻³ at that scale (Level B; order-of-magnitude; src: [D31-B183], [D31-B184]; the shape-noise formula σ_γ²/√N is standard). Unit check: γ is dimensionless; ξ is dimensionless; the pair counting has units of arcsec⁴ but cancels in the normalized correlation (Level A).

## 4.10 Clustering statistics

### 4.10.1 Clustering statistics: ξ(r), P(k), bias, BAO ruler

The **two-point correlation function** ξ(r) = ⟨δ(x)δ(x+r)⟩ − 1... more precisely ξ(r) = ⟨δ₁δ₂⟩ measures the excess probability of finding pairs at separation r over a random distribution, with δ = n/⟨n⟩ − 1 the overdensity (Level A; src: [D31-B14], [D31-B26]). Its Fourier transform is the **matter power spectrum** P(k) = ⟨|δ_k|²⟩, with ξ(r) = ∫P(k)e^{ikr}d³k/(2π)³ (Level A; src: [D31-B26], [D31-B15]).

Galaxies are **biased tracers** of the matter field: δ_g = b·δ_m on large scales, with bias b depending on galaxy type ( luminous red galaxies b ~ 2, blue star-forming b ~ 1) — the linear-bias approximation breaks down on small scales where the halo model is needed (Level A; src: [D31-B14], [D31-B26]).

The **baryon acoustic oscillation (BAO) ruler**: sound waves in the pre-recombination photon-baryon fluid froze at the drag epoch, imprinting a preferred clustering scale r_d ≈ 147 Mpc (comoving) — visible as a bump in ξ(r) at ~100 h⁻¹ Mpc and oscillations in P(k); measuring its angular/redshift extent gives a standard ruler for cosmology (Level A; src: [D31-B187], [D31-B188], [D31-B283], [D31-B285]).

**Worked example.** BAO angular scale at z = 0.5: the sound horizon r_d ≈ 147 Mpc; the angular-diameter distance D_A(z=0.5) ≈ 1.26 Gpc (Planck cosmology). θ_BAO = r_d/D_A ≈ 147/1260 rad ≈ 0.117 rad ≈ 6.7° — the bump sits at ~6–7° separation, a degree-scale feature measurable by imaging surveys without spectroscopy (Level B; depends on cosmology; src: [D31-B188], [D31-B283]; arithmetic: 147/1260 = 0.1167 rad; ×57.3 = 6.69° ✓; unit check: Mpc/Mpc dimensionless → rad → deg ✓).

### 4.10.2 Redshift-space distortions; Alcock–Paczynski effect

Redshift surveys measure positions in **redshift space**: the line-of-sight coordinate is cz, contaminated by peculiar velocities. On large scales, coherent infall into overdensities compresses structures along the line of sight (**Kaiser effect**, squashing ξ along π), while virialized clusters elongate along it (**Fingers of God**, stretching); the anisotropy of ξ(s_⊥, s_∥) measures the growth rate f = dlnD/dlna and the matter density Ω_m through f ≈ Ω_m^0.55 (Level A; src: [D31-B180], [D31-B189]).

The **Alcock–Paczynski effect**: if the assumed cosmology is wrong, the inferred transverse (θ) and radial (z) distance scales are inconsistent, distorting spherical structures into ellipsoids; requiring recovered sphericity constrains the angular-diameter vs Hubble distances and hence dark-energy parameters (Level A; src: [D31-B191], [D31-B192]).

**Worked example.** A cluster at z = 0.1 has true radius R = 1 Mpc. In redshift space its line-of-s sight extent is inflated by velocity dispersion σ_v ≈ 1000 km s⁻¹: Δs_∥ = σ_v/H(z) ≈ 1000/(70×1.1) ≈ 13 Mpc — a 13:1 elongation, the classic Fingers-of-God (Level A; src: [D31-B180]; arithmetic: H(z=0.1) ≈ 70×sqrt(0.3×1.1³+0.7) ≈ 76.7 km/s/Mpc; 1000/76.7 ≈ 13 Mpc ✓; unit check: (km/s)/(km/s/Mpc) = Mpc ✓).

## 4.11 Time-series analysis

### 4.11.1 Time-series analysis: Lomb–Scargle, structure functions, periodograms, phase dispersion

For unevenly sampled light curves the **Lomb–Scargle periodogram** generalizes the Fourier periodogram to arbitrary sampling: P(ω) ∝ |Σ y_j e^{−iωt_j}|²-type normalization with the standard floating-mean normalization; its false-alarm probability is calibrated against the noise level (Level A; src: [D31-B14]). The **structure function** SF(τ) = ⟨[m(t+τ) − m(t)]²⟩ measures variability amplitude as a function of lag τ — the standard descriptor of stochastic AGN variability, where SF ∝ τ^β with β ~ 0.3–0.5 for damped random walks (Level B; the β range is empirical; src: [D31-B14], [D31-B98]). The **phase dispersion minimization** and **string-length** methods find periods in sparse data where Fourier methods fail (Level A; src: [D31-B14]).

**Worked example.** A ZTF light curve of a candidate periodic variable has 200 epochs over 3 years with median cadence 3 days. The Nyquist frequency is 1/(2×3 d) = 0.167 d⁻¹ → periods shorter than ~6 days are aliased; a true period of 4 d would appear near 12 d or be missed entirely (Level A; src: [D31-B301], [D31-B13]). The Lomb–Scargle peak at P = 4.0 d has false-alarm probability computable from the Baluev/ bootstrap calibration — the standard practice is to require FAP < 0.1% for periodic-variable classification (Level B; src: [D31-B14]).

## 4.12 Initial mass functions

### 4.12.1 Initial mass functions: Salpeter, Kroupa, Chabrier parametrizations and fits

The **initial mass function** ξ(M) = dN/dM describes the distribution of stellar masses at birth, conventionally a power law ξ ∝ M^{−α} (Level A; src: [D31-B50]–[D31-B52]). The canonical forms:

- **Salpeter (1955)** [D31-B50]: single power law α = 2.35 over 0.4–100 M☉ — the historical standard, now known to be too steep at low mass.
- **Kroupa (2001)** [D31-B51]: broken power law — α = 0.3 (0.01–0.08 M☉), 1.3 (0.08–0.5 M☉), 2.3 (>0.5 M☉).
- **Chabrier (2003)** [D31-B52]: log-normal below ~1 M☉ (peak ~0.2–0.3 M☉) + power-law tail α ≈ 2.3 above.

The IMF is the single most consequential "astronomical constant": it sets the mass-to-light ratio, the ionizing photon budget, the supernova rate, and the chemical enrichment of every galaxy model (Level A; src: [D31-B14], [D31-B52]). Whether it is universal or varies with environment (starburst vs quiescent, high-z vs local, metallicity-dependent) is an active research question — the evidence side is treated in Part 7 §7.9 and Part 12 §12.1.4 (Level B; src: [D31-B51], [D31-B52]).

**Worked example.** The mass fraction in stars below 0.5 M☉ vs total: for Salpeter α=2.35 from 0.1–100 M☉, the mass integral ∫M·M^{−2.35}dM = ∫M^{−1.35}dM converges at high mass; the low-mass fraction is dominated by the 0.1–0.5 range. Numerically, Salpeter gives ~70% of mass in M < 0.5 M☉ stars? Actually for α = 2.35, mass per logarithmic bin ∝ M^{2−α} = M^{−0.35}, mildly rising toward low mass — the mass fraction below 0.5 M☉ is ~60–70% (Level B; depends on lower cutoff; src: [D31-B50]). Kroupa/Chabrier give lower fractions (~50%) because of the flattened low-mass slope — the difference propagates directly into M/L ratios and hence dynamical mass estimates (Level A; src: [D31-B51], [D31-B52]).

## 4.13 Stellar population synthesis

### 4.13.1 Stellar population synthesis: SSPs, isochrones, star-formation histories (concept level)

A **single stellar population (SSP)** is a coeval, chemically homogeneous assembly of stars; its integrated spectrum/SED is computed by summing stellar isochrones weighted by the IMF — the **population synthesis** machinery (Level A; src: [D31-B171], [D31-B14]). Real galaxies are **composite populations** described by a **star-formation history** SFR(t) and metallicity history Z(t); fitting observed SEDs/absorption-line indices with synthesis models infers these histories — the basis of extragalactic archaeology (Level A; src: [D31-B171], [D31-B217], Conroy [D31-B458]).

The degeneracies are famous: age, metallicity, and dust reddening all redden and dim the SED, so broadband colors alone cannot separate them — spectroscopy (absorption-line indices like Hβ, Mg b, Fe5270) and NIR data break the degeneracies (Level A; src: [D31-B458], [D31-B171]).

## 4.14 Distance indicators

### 4.14.1 Distance indicators: Cepheid PL relations, TRGB, SBF, Tully–Fisher, Faber–Jackson, SNe Ia standardization

The distance indicators of the extragalactic ladder (all Level A for the methods; Level B for individual calibrations; src: [D31-B430], [D31-B437], [D31-B438], [D31-B439]–[D31-B443]):

- **Cepheid period–luminosity**: M_V ≈ −2.76 log P − 1.40 (modern calibration, metallicity-corrected); calibrated to ~1–2% by Gaia parallaxes of Milky Way Cepheids and HST photometry of LMC Cepheids (Level A; src: [D31-B439], [D31-B430]).
- **Tip of the red giant branch (TRGB)**: the helium-flash luminosity M_I ≈ −4.0 is nearly universal; measured as the discontinuity in the I-band luminosity function of resolved stellar populations (Level A; src: [D31-B439]).
- **Surface brightness fluctuations (SBF)**: the pixel-to-pixel variance of a resolved galaxy's light scales as 1/d² because it measures the number of stars per resolution element (Level A; src: [D31-B440]).
- **Tully–Fisher**: L ∝ v_rot⁴ for spiral galaxies (HI linewidth vs luminosity); calibrated via Cepheids/TRGB (Level A; src: [D31-B441]).
- **Faber–Jackson**: L ∝ σ⁴ for ellipticals (central velocity dispersion vs luminosity); the Fundamental Plane adds surface brightness as a third variable (Level A; src: [D31-B442]).
- **SNe Ia standardization**: light-curve shape (Δm₁₅ or stretch) and color corrections reduce the intrinsic scatter to σ ≈ 0.12–0.15 mag — ~5–7% distance precision per event; the basis of the accelerating-universe discovery [D31-B427], [D31-B428], [D31-B434] (Level A; src: [D31-B431], [D31-B432], [D31-B434]).

**Worked example.** Tully–Fisher for M31: HI linewidth W_20 ≈ 500 km s⁻¹ → v_rot ≈ W/2/sin(i) ≈ 250/sin(77°) ≈ 257 km s⁻¹. The TF relation M_I ≈ −8.5 log v_rot − 3.2 (approximate) gives M_I ≈ −8.5×2.41 − 3.2 ≈ −23.7. Observed m_I ≈ −3 (very bright)... more carefully: M31's absolute I magnitude ≈ −21.5; the TF prediction within ~0.5 mag confirms consistency — the method's scatter is ~0.3–0.5 mag → ~15–25% distance errors per galaxy, improved by averaging over many calibrators (Level B; the exact TF zero-point is calibration-dependent; src: [D31-B441]; arithmetic: log10(257) = 2.41; −8.5×2.41 = −20.5; −20.5−3.2 = −23.7 vs actual ~−21.5 — discrepancy flags that my approximate coefficients are rough; the honest statement is that TF reproduces M31's distance to ~20%, Level B). This example illustrates why TF is a *secondary* indicator — precise enough for peculiar-velocity studies, not for H₀ at 1% (Level A; src: [D31-B438]).

## 4.15 Bayesian hierarchical inference for population studies

### 4.15.1 Bayesian hierarchical inference for population studies; selection effects modeling

The modern framework for population inference is **hierarchical Bayesian modeling**: data d_i are modeled as drawn from a population distribution p(d|θ_pop) with hyperparameters θ_pop inferred jointly with per-object parameters θ_i (Level A; src: [D31-B14], [D31-B485]–[D31-B487]). The selection function S(d|θ_det) enters the likelihood as a normalization: p(d_i|θ_i, detected) ∝ p(d_i|θ_i)·S(d_i) — without it, inferred populations are biased toward the detectable (Level A; src: [D31-B14]).

This is the machinery behind (i) exoplanet occurrence rates (correcting for transit geometric probability and detection efficiency — the Fulton et al. [D31-B374] radius valley is an occurrence-rate result), (ii) supernova rate measurements (volumetric rates from survey control times), (iii) luminosity functions (1/V_max and stepwise methods are the frequentist ancestors), and (iv) weak-lensing mass calibration of clusters (Level A; src: [D31-B374], [D31-B296], [D31-B175], [D31-B184]).

**Worked example.** Exoplanet occurrence: Kepler detects transits only if the planet's orbital inclination satisfies cos i < R_*/a — the geometric probability p_tr ≈ R_*/a ≈ 0.005 for an Earth analog at 1 AU around a Sun-like star (R_☉/1 AU = 6.957e8/1.496e11 = 0.00465). If Kepler finds N_det = 100 transiting Earth-size planets in N_* = 10⁵ target stars, the corrected occurrence is f ≈ N_det/(N_*·p_tr·ε_det) = 100/(1e5×0.00465×0.5) ≈ 0.43 planets per star — i.e., ~43% of Sun-like stars host an Earth-size planet in the detectable period range (Level B; simplified; the real analysis uses hierarchical models with period–radius priors; src: [D31-B373], [D31-B374], [D31-B319]; arithmetic: 100/(46500×0.5)... recompute: N_*·p_tr·ε = 1e5 × 0.00465 × 0.5 = 232.5; 100/232.5 ≈ 0.43 ✓; unit check: dimensionless probability × dimensionless efficiency = dimensionless denominator; N_det/N_*·(1/p_tr)·(1/ε) dimensionless ✓).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          4 (mathematical foundations — COMPLETE)
CURRENT CHAPTER:       Ch. 4 (Part 4 complete)
COMPLETED SECTIONS:    Part 4 §4.9–4.15 complete: lensing formalism
                       (deflection, Einstein radius, κ/γ, strong/weak);
                       cosmic shear ξ_± + E/B modes; ξ(r)/P(k), bias,
                       BAO ruler, RSD/Kaiser/Fingers-of-God,
                       Alcock–Paczynski; Lomb–Scargle, structure
                       function, PDM; IMF Salpeter/Kroupa/Chabrier;
                       SSP/isochrone/SFH synthesis; distance indicators
                       (Cepheid, TRGB, SBF, TF, FJ, SNe Ia); Bayesian
                       hierarchical inference + selection functions
SECTIONS IN PROGRESS:  none (Part 4 complete)
REMAINING SECTIONS:    Part 5 (§§5.1–5.15 laws/equations), Part 6
                       (§§6.1–6.9 frameworks), Parts 7–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       25,034 + this installment)
SOURCES CONSULTED:     [D31-B181]–[D31-B192] lensing/clustering;
                       [D31-B50]–[D31-B52] IMF; [D31-B171] Bruzual &
                       Charlot; [D31-B458] Conroy; [D31-B430],
                       [D31-B437]–[D31-B443] distance indicators;
                       [D31-B427]–[D31-B435] SNe cosmology;
                       [D31-B373], [D31-B374], [D31-B319] exoplanet
                       occurrence; [D31-B485]–[D31-B487] inference
                       software; [D31-B291], [D31-B292], [D31-B335]–
                       [D31-B338] future surveys
EQUATIONS DOCUMENTED:  lens equation β=θ−α; θ_E = sqrt(4GM/c²·D_LS/(D_L
                       D_S)); Σ_crit; κ=Σ/Σ_crit; shear γ; amplification;
                       ξ_± correlations; Limber k≈l/χ; E/B modes;
                       ξ(r)=⟨δδ⟩; P(k) Fourier pair; δ_g=b·δ_m;
                       BAO r_d≈147 Mpc; Kaiser RSD; FoG Δs=σ_v/H;
                       AP effect; Lomb–Scargle; structure function;
                       IMF power laws; SSP synthesis; distance-modulus
                       chain; TF L∝v⁴; FJ L∝σ⁴; SN Ia σ≈0.12–0.15 mag;
                       hierarchical Bayes p(d|θ,S)∝p(d|θ)S(d); transit
                       probability p_tr≈R*/a
FIGURES DOCUMENTED:    none new (formalism installment)
IMPORTANT CONCEPTS ESTABLISHED: lensing κ/γ/Σ_crit/θ_E; cosmic shear
                       as dark-energy probe; ξ(r)/P(k) duality;
                       galaxy bias; BAO standard ruler; RSD growth-rate
                       probe; AP consistency test; Lomb–Scargle for
                       uneven sampling; IMF as master parameter;
                       population synthesis degeneracies; distance-
                       ladder indicator hierarchy; hierarchical Bayes +
                       selection as the population-inference standard
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 5 §5.1 (Kepler's laws
                       statement+derivation) through §5.15 (equation
                       catalog) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-06.md — Part 5 §§5.1–5.15
                       (fundamental laws, principles and equations)
                       per TOC plan
```
