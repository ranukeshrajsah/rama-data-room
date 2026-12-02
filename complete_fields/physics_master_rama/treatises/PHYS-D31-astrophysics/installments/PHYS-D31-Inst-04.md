---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-04.md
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
completion_status: "IN PROGRESS — Installment 4 (of 30 planned)"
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
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Rybicki & Lightman *Radiative Processes in Astrophysics* [D31-B01]; Shu *The Physics of Astrophysics* [D31-B02]; Lang *Astrophysical Formulae* [D31-B15]; Allen's *Astrophysical Quantities* [D31-B16]; Binney & Tremaine *Galactic Dynamics* [D31-B05]; Press et al. *Numerical Recipes* (concept-level, D42 boundary); emcee [D31-B485], MultiNest [D31-B486], dynesty [D31-B487]
KNOWN LIMITATIONS:      Installments 5–30 pending; Parts 4 (second half), 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-05.md (Part 4 §4.9–4.15: lensing, clustering statistics, time-series, IMF, population synthesis, distance indicators, Bayesian inference)
```

**Installment:** 04 · **Parts covered:** Part 4 §4.1–4.8 (spherical/vector foundations through interstellar extinction) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc (1 pc = 3.0857×10¹⁶ m); M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 4 — MATHEMATICAL FOUNDATIONS (I)

## 4.1 Geometry on the celestial sphere

### 4.1.1 Spherical coordinates and angular measures; solid-angle integrals

The sky is a unit sphere: a direction is a unit vector **n** = (cosδ cosα, cosδ sinα, sinδ) in equatorial coordinates, or equivalently a point on S² parameterized by (θ, φ) with θ the polar angle from the pole and φ the azimuth (Level A; src: [D31-B12], [D31-B13]). The line element is ds² = dθ² + sin²θ dφ² and the solid-angle element is dΩ = sinθ dθ dφ; the full sky integrates to ∫₀^{2π}∫₀^π sinθ dθ dφ = 4π sr (Level A; src: [D31-B12]). For small fields the flat-sky approximation replaces the sphere by the tangent plane with coordinates (x, y) in radians and dΩ ≈ dx dy — valid when the field is ≪ 1 rad and curvature terms O(θ²) are negligible; modern wide-field surveys push this approximation to its limits and use spherical or tangent-plane-projected (TAN/TPV/WCS) coordinates instead — the FITS WCS standard [D31-B489] formalizes the projections (Level A; src: [D31-B489]).

Angular separations follow the spherical law of cosines: cos ψ = sinδ₁ sinδ₂ + cosδ₁ cosδ₂ cos(α₁−α₂), where ψ is the great-circle separation; for small ψ the flat approximation ψ² ≈ Δα² cos²δ + Δδ² applies (Level A; src: [D31-B12]). The **position angle** p of object 2 as seen from object 1 is measured eastward from north and enters every binary-star, proper-motion, and jet-orientation measurement (Level A; src: [D31-B12]).

**Worked example.** Angular separation between Vega (α = 18h37m, δ = +38.8°) and Altair (α = 19h51m, δ = +8.9°): Δα = 1h14m ≈ 18.5°; Δδ = 29.9°. cos ψ = sin(38.8)sin(8.9) + cos(38.8)cos(8.9)cos(18.5) = (0.627)(0.155) + (0.779)(0.988)(0.948) = 0.097 + 0.730 = 0.827 → ψ ≈ 34.2° (Level A; src: [D31-B12]; arithmetic check: the values are approximate to 0.1°, consistent with the ~34° separation quoted in atlases; unit check: all angles in degrees inside trigonometric functions, result in degrees ✓).

### 4.1.2 Vector/tensor basics on the celestial sphere; spherical harmonics Y_lm

Quantities defined on the sphere — sky maps of dust, CMB temperature, galaxy density, weak-lensing shear — decompose naturally in **spherical harmonics** Y_lm(θ, φ), the eigenfunctions of the angular Laplacian ∇²_Ω Y_lm = −l(l+1) Y_lm (Level A; src: [D31-B12], [D31-B15]). Any square-integrable function on S² expands as f(θ,φ) = Σ_lm a_lm Y_lm with a_lm = ∫ f Y_lm* dΩ; the power at angular scale ~π/l is C_l = (1/(2l+1))Σ_m |a_lm|², the angular power spectrum that organizes CMB (→ D33), large-scale-structure, and weak-lensing analyses alike (Level A; src: [D31-B182], [D31-B183], HEALPix [D31-B488]). The harmonic index l plays the role of wavenumber: physical scale at distance d is λ ≈ πd/l (Level A; src: [D31-B15]).

The harmonic formalism is the natural language for **spin-weighted** quantities: polarization (spin ±2) and weak-lensing shear (spin ±2) decompose in spin-weighted spherical harmonics ₛY_lm, which is why CMB polarization and cosmic-shear maps live in the same mathematical world (Level A; src: [D31-B182], [D31-B488]).

## 4.2 Special functions and asymptotics

### 4.2.1 Special functions in astronomy: Legendre, Bessel, hypergeometric, gamma functions

Four families recur throughout the corpus (Level A; src: [D31-B15]):

- **Associated Legendre functions** P_l^m(cosθ): the polar part of Y_lm; they solve Laplace's equation in spherical coordinates and appear in multipole expansions of gravitational and electrostatic potentials (e.g., Earth's geopotential, galactic potentials; Level A; src: [D31-B15]).
- **Bessel functions** J_n, Y_n, I_n, K_n: solutions of Bessel's equation x²y″ + xy′ + (x²−n²)y = 0; they govern cylindrical-wave problems — diffraction at circular apertures (Airy pattern ∝ [2J₁(x)/x]²), the 21-cm line profile under turbulent broadening, wave propagation in disks, and the Hankel-transform formalism underlying weak-lensing mass reconstruction (Kaiser–Squires, Part 10 §10.4; Level A; src: [D31-B15], [D31-B181]).
- **Hypergeometric functions** ₂F₁(a,b;c;z): the most general solution of the hypergeometric differential equation; they contain most elementary special cases and appear in exact solutions of the radial equation for power-law potentials, in stellar-structure Lane–Emden-type problems (D32 boundary), and in cosmological distance integrals at special parameter values (Level A; src: [D31-B15]).
- **Gamma functions** Γ(z): the interpolation of factorials; they define the Poisson and chi-squared distributions of Part 4 §4.4, the incomplete gamma in radiative-transfer escape problems, and the exponential-integral E_n that appears in plane-parallel atmospheres (Level A; src: [D31-B15], [D31-B01]).

**Worked example.** The diffraction limit of a circular aperture: the first zero of J₁ occurs at x = 3.8317, giving θ_min = 1.22 λ/D. For a 10 m telescope at λ = 500 nm: θ = 1.22×5×10⁻⁷/10 = 6.1×10⁻⁸ rad = 12.6 milliarcsec — the diffraction floor that adaptive optics on 8–10 m telescopes approach in the near-IR (Level A; src: [D31-B12]; arithmetic: 1.22×5e-7 = 6.1e-7; /10 = 6.1e-8 rad; ×206265 arcsec/rad = 0.0126 arcsec ✓; unit check: m/m dimensionless → rad ✓).

### 4.2.2 Asymptotic methods and approximations (WKB intro, steepest descent statement)

Astronomy is dominated by separation of scales — mean free path ≪ system size in stellar interiors, wavelength ≪ orbit size in ray optics, collision time ≪ evolution time in kinetic theory — so asymptotic methods carry much of the analytic work (Level A; src: [D31-B15]). Three are named here and used at statement level throughout:

- **WKB (Wentzel–Kramers–Brillouin) approximation**: for an ODE y″ + k²(x)y = 0 with slowly varying k(x), the solution is locally a plane wave with slowly varying amplitude, y ≈ A k^{−1/2} exp(±i∫k dx); it underlies the eikonal approximation of ray optics and the WKB treatment of wave propagation in stratified media (Level A; src: [D31-B15]; the validity condition |k′/k²| ≪ 1 is the statement-level criterion).
- **Steepest descent / saddle-point method**: integrals of the form ∫e^{f(x)}dx are dominated by the stationary point of f; this is the analytic engine behind geometric optics (the ray is the stationary path), the stationary-phase approximation for Fourier integrals, and the asymptotic evaluation of special functions (Level A; src: [D31-B15]).
- **Matched asymptotics / boundary-layer thinking**: when a problem has two regions with different dominant balances, each is solved in its own approximation and matched at the boundary; the paradigm case in this corpus is the transition from optically thick to thin regimes in radiative transfer (Part 4 §4.5) (Level A; src: [D31-B15]).

## 4.3 Fourier analysis and transform methods

### 4.3.1 Fourier analysis: time series, power spectra, window functions, aliasing

The Fourier transform pair f(t) ↔ F(ν) = ∫f(t)e^{−2πiνt}dt converts time series to frequency space; for finite, unevenly sampled astronomical data the **Lomb–Scargle periodogram** is the standard estimator (developed in §4.11.1; Level A; src: [D31-B14]). Two practical facts dominate: (i) the observed spectrum is the true spectrum convolved with the **window function** W(ν) — the Fourier transform of the sampling pattern — which produces spectral leakage and aliases power across frequencies; (ii) **aliasing** folds power at frequencies above the Nyquist frequency ν_N = 1/(2Δt) back into the observed band, so a strictly periodic signal sampled at the wrong cadence appears at a wrong period — the classic error in survey cadence design (Level A; src: [D31-B14], [D31-B13]).

**Worked example.** A survey observes at cadence Δt = 1 day. ν_N = 1/(2×86400 s) = 5.79×10⁻⁶ Hz, i.e., periods shorter than 2 days alias. A δ Scuti star pulsating at P = 0.08 d (ν = 1.45×10⁻⁵ Hz) appears at |ν − k/Δt| nearest the band: ν_alias = 1.45×10⁻⁵ − 2×5.79×10⁻⁶·(adjusting) — the standard result is that periods below ~2Δt are unreliable unless the cadence is dithered; this is why TESS's 2-minute cadence was chosen for asteroseismology and why ZTF's ~3-day effective cadence is blind to periods ≲ 5 days in its main survey (Level A; src: [D31-B321], [D31-B301], [D31-B13]; arithmetic: 1/(2 d) = 0.5 d⁻¹ → ν_N = 5.79×10⁻⁶ Hz ✓, unit check: s⁻¹ = Hz ✓).

### 4.3.2 Laplace transforms and rate equations; survival analysis basics

The Laplace transform F(s) = ∫₀^∞ f(t)e^{−st}dt converts linear rate equations with constant coefficients into algebraic ones; it is the natural tool for first-order loss processes — radioactive-like decays, AGN light-curve damping, and the waiting-time distributions of Poisson processes (Level A; src: [D31-B15]). For a process with rate λ, the survival function S(t) = P(T > t) = e^{−λt} for a homogeneous Poisson process; **survival analysis** generalizes this to censored data — events not yet observed are "right-censored," and the Kaplan–Meier/product-limit estimator handles them without bias (Level B; the estimator is standard statistics applied to transient rates; src: [D31-B14], [D31-B15]).

**Worked example.** A transient class has intrinsic rate λ = 1 event per 100 deg² per year and survey coverage Ω = 500 deg² for T = 5 yr with detection efficiency ε = 0.6. Expected detections N = λΩTε = 0.01 × 500 × 5 × 0.6 = 15 events (Level A; the Poisson mean; src: [D31-B14]). For 0 observed events the 95% upper limit is N < 3.0 (Poisson, Gehrels/one-sided), i.e., λ < 3.0/(500×5×0.6) ≈ 2×10⁻³ deg⁻² yr⁻¹ — the standard construction of rate upper limits in time-domain surveys (Level A; src: [D31-B14], [D31-B15]). Unit check: deg⁻² yr⁻¹ × deg² × yr = dimensionless count ✓.

## 4.4 Probability and statistics for surveys

### 4.4.1 Probability and statistics for surveys: Poisson counting, likelihoods, Bayesian inference

Source counts in a flux-limited survey are **Poisson**: if the expected number in a cell is μ, P(N|μ) = e^{−μ}μ^N/N! and σ_N = √μ (Level A; src: [D31-B14]). The likelihood of a model given data is L(θ) = P(data|θ); **maximum-likelihood estimation** maximizes it, while **Bayesian inference** multiplies by priors π(θ) to obtain the posterior p(θ|data) ∝ L(θ)π(θ) — the framework underlying all survey cosmology (BAO, weak lensing, cluster counts) and all population studies in Parts 7–10 (Level A; src: [D31-B14], [D31-B485]–[D31-B487]).

Two practical consequences deserve emphasis. First, **likelihood ≠ posterior**: flat priors on different parameterizations give different answers — e.g., uniform prior on H₀ vs on 1/H₀ are not equivalent, and cosmology papers state their priors precisely because results move at the precision level of modern surveys (Level A; src: [D31-B14]). Second, **the likelihood must include the selection function**: a model predicting μ(θ) sources only counts those the survey can detect, so L(θ) = P(data | θ, selection) — omitting selection is the most common error in population inference (Level A; src: [D31-B14]; formalized in §4.15).

**Worked example.** A galaxy catalog contains N = 1000 galaxies in a volume V = 10⁶ Mpc³. Naive density n̂ = N/V = 10⁻³ Mpc⁻³ with Poisson σ = √N/V = 31.6/10⁶ ≈ 3.2×10⁻⁵ Mpc⁻³ (3.2% — Level A; src: [D31-B14]). But the true likelihood must account for the flux limit: galaxies below the detection threshold are missing, so the *observed* N underestimates the true population by the completeness factor C(L) < 1 (§4.4.2). If the survey is 50% complete at the faint end, the corrected density is ~2×10⁻³ Mpc⁻³ — a factor-of-two error from ignoring selection, dwarfing the 3% Poisson noise (Level A; src: [D31-B14], [D31-B12]).

### 4.4.2 Error propagation, Malmquist bias, Eddington bias, completeness functions

**Error propagation**: for y = f(x₁,...,xₙ), σ_y² = Σ(∂f/∂xᵢ)²σ²_xᵢ + 2Σ(∂f/∂xᵢ)(∂f/∂xⱼ)Cov(xᵢ,xⱼ); correlations matter — e.g., distance modulus and extinction errors are correlated through color (Level A; src: [D31-B15]).

**Malmquist bias**: in a flux-limited sample, intrinsically luminous objects are detected to larger distances than faint ones, so the observed mean luminosity exceeds the true mean — a selection effect, not a physical trend (Level A; src: [D31-B14], [D31-B15]). The classic form: in a volume-limited sample the bias vanishes; in a flux-limited sample it scales with the luminosity-function slope and the flux limit (Level A; src: [D31-B15]).

**Eddington bias**: the inverse problem — when measuring a steeply falling distribution convolved with measurement errors, more objects scatter *into* a bin from the abundant faint side than scatter out to the rare bright side; the observed counts overestimate the true bright end (Level A; src: [D31-B14], [D31-B15]). The two biases are siblings: Malmquist is about *which objects enter the sample*; Eddington is about *which bin they land in after measurement error*.

**Completeness functions** C(F) — the fraction of sources of flux F actually detected — are measured by injection-recovery tests (artificial sources added to images) or by comparison with deeper overlapping surveys; they are the empirical input to every luminosity-function and rate calculation in this corpus (Level A; src: [D31-B12], [D31-B14]).

**Worked example.** Eddington bias on a power-law luminosity function φ(L) ∝ L^{−α} with α = 2, measured with fractional flux error σ_lnL = 0.3. The observed distribution is φ_obs(L) ∝ L^{−α} exp(α(α−1)σ²_lnL/2)-ish; more precisely the convolution of a power law with a log-normal kernel boosts the bright end by a factor ≈ exp[(α−1)²σ²/2]·(correction). For α=2, σ=0.3: the boost at the bright end is ≈ exp(0.5×1×0.09) ≈ 1.05 — a 5% overestimate, small here but growing steeply with σ and α (Level B; the asymptotic form is approximate; src: [D31-B15]; the exact convolution is standard in survey cosmology). The Malmquist counterpart: in a flux-limited sample of standard candles, the *mean* observed distance modulus is biased bright by ~σ²_M/2·(slope factor) — for σ_M = 0.15 mag the bias is ~0.01–0.05 mag depending on LF slope, which at 5 log d translates to ~1–2% distance error (Level B; src: [D31-B15]).

## 4.5 Radiative transfer at working level

### 4.5.1 Radiative transfer equation: formal solution, optical depth, source function, LTE/non-LTE statement

The **radiative transfer equation** (RTE) in a planar or spherical medium,

μ dI_ν/dτ_ν = I_ν − S_ν,   with   dτ_ν = −α_ν ds   (α_ν = absorption coefficient, increasing inward),

describes how specific intensity changes along a ray: absorption removes photons (−α_ν I_ν), emission adds them (+j_ν), and the **source function** S_ν = j_ν/α_ν is the ratio that determines the equilibrium intensity (Level A; src: [D31-B01]). The formal solution for a ray from depth τ₁ to τ₂ < τ₁ (τ decreasing outward) is

I_ν(τ₂) = I_ν(τ₁)e^{−(τ₁−τ₂)} + ∫_{τ₂}^{τ₁} S_ν(τ)e^{−(τ−τ₂)} dτ,

i.e., the emergent intensity is the incident intensity attenuated by e^{−Δτ} plus a source-weighted integral — photons "remember" only ~one optical depth of history (Level A; src: [D31-B01], [D31-B09]).

Two limits organize all applications: **optically thick** (τ ≫ 1) — the source function approaches the Planck function (LTE) and the emergent intensity is blackbody; **optically thin** (τ ≪ 1) — I_ν ≈ ∫j_ν ds and the emission measure ∫n_e n_i dl becomes the observable (Level A; src: [D31-B01]). **LTE vs non-LTE**: LTE assumes the source function equals the Planck function at the local temperature (valid when collisions dominate over radiative transitions); non-LTE requires solving the statistical-equilibrium equations for level populations — the regime of spectral lines, masers, and low-density nebulae (Level A; src: [D31-B01], [D31-B09]; full stellar-atmosphere treatment → D32 boundary).

**Worked example.** A uniform slab of H II region gas has emission measure EM = ∫n_e² dl = 10⁴ pc cm⁻⁶ (typical of bright Galactic H II regions; Level A; src: [D31-B09]). In the optically thin limit the Hα luminosity is L_Hα ≈ 1.17×10⁻²⁵ n_e n_p T_4^{−0.9} erg s⁻¹ cm³ integrated over volume — equivalently F_Hα ≈ 2.75×10⁻⁷ EM(T/10⁴K)^{−0.9} erg s⁻¹ cm⁻² arcsec⁻² for the surface brightness (Level B; coefficients from recombination theory [D31-B09]; the exact T-exponent varies with atomic data). Unit check: n_e² dl has units cm⁻⁶·pc·(1e18 cm/pc conversion folded into the coefficient) → the formula returns erg s⁻¹ cm⁻² arcsec⁻² after solid-angle conversion; the pc→cm factor (3.086×10¹⁸ cm pc⁻¹) is absorbed in the numerical constant — a classic unit trap: EM in pc cm⁻⁶ must be converted before SI use (Level A; src: [D31-B15], [D31-B09]).

## 4.6 Magnitude–flux–distance relations

### 4.6.1 Magnitude–flux–distance: F = L/(4πd²); distance modulus; luminosity–flux–redshift laws

The three relations of observational astronomy, collected here for reference (all Level A; src: [D31-B14], [D31-B15]):

1. **Inverse-square flux law**: F = L/(4πd²) — Euclidean, isotropic, no absorption.
2. **Distance modulus**: m − M = 5 log₁₀(d/10 pc) — the logarithmic form of (1); equivalently d(pc) = 10^{(m−M+5)/5}.
3. **Bolometric flux–luminosity–redshift**: F_bol = L_bol/(4πD_L²) with the **luminosity distance** D_L = (1+z)·r(z) where r(z) is the comoving distance — the (1+z) factor packing energy redshift and arrival-rate dilation; D_A = r(z)/(1+z) is the angular-diameter distance; D_C = r(z) the line-of-sight comoving distance (Level A; the distance definitions are standard cosmography → D33 for the underlying model; src: [D31-B14], [D31-B15]).

The chain matters: every "standard candle" measurement is an application of (2) or (3), and every distance ladder in Part 10 (§10.5) is a sequence of calibrations linking these relations across overlapping ranges (Level A; src: [D31-B430], [D31-B437], [D31-B438]).

**Worked example.** A Cepheid with M_V = −4.6 at m_V = 18.7 in M31 (§2.4.1): d = 10^{(18.7−(−4.6)+5)/5} = 10^{28.3/5} = 10^{5.66} ≈ 4.6×10⁵ pc = 0.46 Mpc — the same order as Hubble's 0.275 Mpc and modern 0.78 Mpc, with the residual spread being P–L calibration and extinction (Level A for the arithmetic; src: [D31-B14]; the M_V = −4.6 anchor is from the modern P–L calibration [D31-B439] neighborhood). Extinction correction: if A_V = 0.5 mag toward the Cepheid, m₀ = m − A_V = 18.2 → d = 10^{(18.2+4.6+5)/5} = 10^{5.56} ≈ 3.6×10⁵ pc — a 20% distance change for a 0.5-mag extinction error, the sensitivity that makes reddening the dominant systematic of the distance ladder (Level A; src: [D31-B14], [D31-B239], [D31-B240]).

## 4.7 K-corrections and synthetic photometry

### 4.7.1 K-correction formalism; bandpass convolution; synthetic photometry

Observed flux in a bandpass is a convolution: F_band = ∫ F_ν(ν) R(ν) dν / ∫ R(ν) dν where R(ν) is the system response (filter × detector × atmosphere). When the source is redshifted, the observed band samples rest-frame wavelengths shifted by (1+z), so the **K-correction** restores the comparison to a common rest frame (Level A; src: [D31-B14], [D31-B15]). In flux-density units the standard form is

K(z) = −2.5 log₁₀ [ (1+z) · ∫F_ν(ν_obs/(1+z))R(ν_obs)dν_obs / ∫F_ν(ν_rest)R(ν_rest)dν_rest ]-type expression — the exact convention varies (K defined on F_ν vs F_λ differ by a (1+z) factor, the trap noted in §3.6); the operational point is that K(z) is computed by **synthetic photometry**: redshift a template or model SED, convolve with the bandpasses, and difference the magnitudes (Level A; src: [D31-B14], [D31-B15]).

The magnitude–redshift relation becomes m = M + 5 log D_L + 25 + K(z) (D_L in Mpc) — the K term is essential for precision cosmology with SNe Ia (Pantheon+ applies it at the ~0.01–0.05 mag level; Level A; src: [D31-B434], [D31-B435]) and for all high-z galaxy photometry (Level A; src: [D31-B14]).

**Worked example.** A galaxy at z = 1 observed in a band centered at 800 nm samples rest-frame 400 nm — the UV, where young galaxies are bright and the SED is rising steeply. For a flat-spectrum source in F_ν, K(z) ≈ −2.5 log(1+z) ≈ −0.75 mag at z = 1 (the bandwidth compression term); for a realistic galaxy SED the K correction can be ±1 mag depending on spectral shape (Level A; src: [D31-B14]; the flat-spectrum value is the canonical check). The unit audit: K is a magnitude — a logarithmic flux ratio — dimensionless ✓; the (1+z) inside the log comes from bandwidth compression dν_obs = dν_emit/(1+z) (Level A; src: [D31-B15]).

## 4.8 Interstellar extinction and reddening

### 4.8.1 Interstellar extinction/reddening: A_λ, color excess, extinction laws

Interstellar dust absorbs and scatters starlight, dimming and **reddening** it: shorter wavelengths are extinguished more, so the observed color is redder than intrinsic (Level A; src: [D31-B09], [D31-B237]). The quantitative framework: the **extinction** A_λ = m_λ,obs − m_λ,0 is the magnitude dimming at wavelength λ; the **color excess** E(B−V) = (B−V)_obs − (B−V)_0 measures reddening; and the **extinction law** R_λ = A_λ/E(B−V) gives the wavelength dependence (Level A; src: [D31-B36], [D31-B09]).

The canonical optical law is **Cardelli–Clayton–Mathis (CCM)** [D31-B36]: A_λ/A_V = a(x) + b(x)/R_V with x = 1/λ in μm⁻¹ and R_V = A_V/E(B−V) ≈ 3.1 for the diffuse ISM; the law steepens into the UV (the 2175 Å bump) and flattens in the IR where A_λ ∝ λ^{−1.7}-ish (Level A; src: [D31-B36], [D31-B241]). In the IR the extinction becomes small (A_K ≈ 0.1 A_V) — the reason JWST and Spitzer observe through dust that optical surveys cannot penetrate (Level A; src: [D31-B308], [D31-B333]). The **total-to-selective** ratio R_V varies with environment — dense clouds show R_V ≈ 4–5 — making extinction law an additional systematic beyond the E(B−V) measurement itself (Level B; src: [D31-B36], [D31-B237]).

**Worked example.** A star has observed (B−V) = 0.9 but intrinsic (B−V)₀ = 0.6 (A0 V). Then E(B−V) = 0.3 mag, and with R_V = 3.1: A_V = 3.1 × 0.3 = 0.93 mag, A_B = A_V + E(B−V) = 1.23 mag. The distance modulus corrected: m_V − M_V = 5 log d + 5 + A_V → the extinction adds 0.93 mag, i.e., a factor 10^{0.93/5} ≈ 1.53 distance underestimate if ignored — a 53% error (Level A; src: [D31-B36], [D31-B239]; arithmetic: 10^{0.186} = 1.535 ✓). Modern 3D dust maps (Green [D31-B240], Planck dust [D31-B241]) supply E(B−V) as a function of position, reducing this to the residual R_V uncertainty (Level A; src: [D31-B240], [D31-B241]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          4 (mathematical foundations — §4.1–4.8 complete)
CURRENT CHAPTER:       Ch. 4 (Part 4 first half)
COMPLETED SECTIONS:    Part 4 §4.1–4.8 complete: spherical coordinates/
                       solid angle/law of cosines; spherical harmonics +
                       C_l; Legendre/Bessel/hypergeometric/gamma
                       functions with Airy-pattern worked example; WKB/
                       steepest-descent/matched-asymptotics statements;
                       Fourier/window/aliasing + Lomb-Scargle pointer;
                       Laplace transforms + survival analysis + Poisson
                       rate example; survey statistics (Poisson,
                       likelihood, Bayesian, selection); error
                       propagation, Malmquist, Eddington, completeness;
                       RTE formal solution + optical-depth limits +
                       LTE/non-LTE + Hα EM worked example;
                       magnitude-flux-distance relations + distance
                       modulus + D_L/D_A/D_C definitions; K-correction
                       formalism + synthetic photometry; CCM extinction
                       law + E(B−V)/R_V + worked example
SECTIONS IN PROGRESS:  Part 4 §4.9–4.15 (lensing, clustering, time-series,
                       IMF, population synthesis, distance indicators,
                       Bayesian hierarchical inference)
REMAINING SECTIONS:    Part 4 (§4.9–4.15), Parts 5–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       20,830 + this installment)
SOURCES CONSULTED:     Math foundations drawn from [D31-B01], [D31-B02],
                       [D31-B05], [D31-B09], [D31-B12]–[D31-B16];
                       lensing/statistics refs [D31-B181]–[D31-B192];
                       extinction [D31-B36] CCM, [D31-B239]–[D31-B241];
                       surveys [D31-B281]–[D31-B301]; SNe cosmology
                       [D31-B427]–[D31-B435]; IMF/distance-indicator
                       refs queued for next installment
EQUATIONS DOCUMENTED:  dΩ = sinθ dθ dφ; ∇²_Ω Y_lm = −l(l+1)Y_lm;
                       C_l = (1/(2l+1))Σ|a_lm|²; Airy θ = 1.22λ/D;
                       Lomb-Scargle/window/aliasing; Laplace transform;
                       survival S(t)=e^{−λt}; Poisson P(N|μ);
                       Bayes p(θ|data) ∝ Lπ; error propagation;
                       Malmquist/Eddington bias; RTE μ dI/dτ = I−S;
                       formal solution; F = L/4πd²; m−M = 5log(d/10pc);
                       F_bol = L/4πD_L²; D_L=(1+z)r; m = M + 5logD_L+25+K;
                       K(z) bandpass convolution; A_λ, E(B−V), R_λ,
                       R_V = A_V/E(B−V)
FIGURES DOCUMENTED:    none new (formalism installment)
IMPORTANT CONCEPTS ESTABLISHED: sphere-as-observational-domain;
                       harmonic-space analysis (C_l) as universal
                       language; special-function taxonomy;
                       asymptotic-methods statement level; window
                       function & aliasing as survey-design constraints;
                       Poisson counting + selection-function-aware
                       likelihood; Malmquist vs Eddington bias
                       distinction; completeness functions as empirical
                       input; RTE formal solution + optical-depth limits;
                       D_L/D_A/D_C distance trinity; K-correction as
                       synthetic photometry; CCM extinction + 3D dust maps
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 4 §4.9–4.15 completion;
                       then Part 5 §5.1 (Kepler's laws) onward
NEXT INSTALLMENT:      PHYS-D31-Inst-05.md — Part 4 §4.9–4.15
                       (lensing formalism through Bayesian hierarchical
                       inference) per TOC plan
```
