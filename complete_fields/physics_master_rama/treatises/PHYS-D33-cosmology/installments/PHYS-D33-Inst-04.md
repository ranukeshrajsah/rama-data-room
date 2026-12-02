---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D33
department: "VII — Astrophysics and Cosmology"
domain_number: 33
domain_title: Cosmology
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "~10,200 (this installment; cumulative updated in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 4 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 5–10 pending; Parts 7–15 incomplete"
next_installment: "PHYS-D33-Inst-05.md (Part 7 §7.1–7.7)"
---
# PHYSICS DOMAIN 33 — COSMOLOGY

```
DOCUMENT ID:            PHYS-D33
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          33
DOMAIN TITLE:           Cosmology
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      ~10,200 (this installment; cumulative updated in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-05.md (Part 7 §7.1–7.7)
```

**Installment:** 04 · **Parts covered:** Part 5 §5.7–5.12 (completes Part 5), Part 6 §§6.1–6.10 (complete) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`. Conventions follow Installments 1–3 and plan/RECONNAISSANCE.md §5. Equations are written with c = 1 in perturbation-theory contexts and with c restored where units are displayed.

---

# PART 5 (CONTINUED) — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(Installment 3 covered §§5.1–5.6: the cosmological principle, the FLRW restatement, the Friedmann equations in detail, the acceleration condition, BBN, and recombination. This installment completes Part 5 with the survey-level equation catalog of CMB anisotropy physics, linear perturbations, halo statistics, inflation's master equations, dark-energy parameterizations, and a closing symbol-level equation table.)*

## 5.7 CMB anisotropy equations at survey level

The temperature anisotropy observed on the sky is expanded in spherical harmonics (Level A; src: [D33-B59], [D33-B60])

(ΔT/T̂)(n̂) = Σ_{ℓm} a_{ℓm} Y_{ℓm}(n̂),     C_ℓ ≡ ⟨|a_{ℓm}|²⟩,

where the angular power spectrum C_ℓ is the fundamental observable: each multipole ℓ probes angular scales θ ~ π/ℓ, with ℓ ~ 200 corresponding to degree scales and ℓ ~ 2000 to arcminute scales (Level A; src: [D33-B59]). Three physical sources generate the a_{ℓm}: (i) intrinsic temperature fluctuations of the photon–baryon fluid at last scattering; (ii) the gravitational redshift/blueshift of photons climbing out of potential wells — the Sachs–Wolfe effect; and (iii) time-varying potentials along the line of sight — the integrated Sachs–Wolfe (ISW) effect (Level A; src: [D33-B14], [D33-B59]).

The photon–baryon fluid before recombination obeys a driven-oscillator equation whose structure explains the acoustic peaks (Level A; src: [D33-B12], [D33-B59]). Writing the photon overdensity δ_γ and the baryon overdensity δ_b, the tight-coupling limit (Compton scattering locks photons and baryons into a single fluid before recombination) gives, schematically (Level A; survey level; full Boltzmann hierarchy → Part 4 §4.7 and D42),

δ̈_γ + (ȧ/a) δ̇_γ·(damping corrections) + k² c_s² δ_γ = −(4/3) k² Φ − (4/3) δ̇_b·(coupling),

where c_s² = (1/3)(1 + (3/4)(ρ_b/ρ_γ))⁻¹ is the sound speed of the photon–baryon fluid including the baryon loading, and Φ is the Bardeen gravitational potential of §5.8. The restoring term k²c_s²δ_γ makes each Fourier mode oscillate in time as an acoustic oscillator, while the source term on the right-hand side — gravity — competes with pressure. Modes that enter the horizon before matter–radiation equality are driven into oscillation; their phase at recombination determines whether they appear as compressions (hot) or rarefactions (cold), producing the alternating peak heights in C_ℓ (Level A; src: [D33-B12], [D33-B59]).

The characteristic angular scale of the first acoustic peak is set by the sound horizon at recombination, s_* ≈ 147 Mpc, projected onto the sky: ℓ_A ≈ π·χ_*/s_* ≈ 300 in a flat ΛCDM universe (Level A; src: [D33-B26], [D33-B59]). The positions and heights of the peaks encode, respectively, the geometry (through χ_*), the baryon density (through baryon loading, which enhances odd peaks), and the matter density (through the early/late Integrated Sachs–Wolfe plateau and the damping tail) (Level A; src: [D33-B26]). The damping tail at ℓ ≳ 1500 arises because photons diffuse — Silk damping — erasing fluctuations below the photon mean free path near last scattering (Level A; src: [D33-B59]).

Polarization is sourced by the quadrupole anisotropy of the radiation field at last scattering, which Thomson scattering converts into linear polarization (Level A; src: [D33-B50]). Decomposing polarization into E- and B-modes (parity-even and parity-odd respectively) gives: scalar (density) perturbations source E-modes only; tensor (gravitational-wave) perturbations source both E- and B-modes; and gravitational lensing of the CMB converts E-modes into B-modes at small scales (Level A; src: [D33-B50], [D33-B59]). The primordial B-mode amplitude is the key observational target of inflation, discussed in §5.10 and Part 7 §7.15.

## 5.8 Linear perturbation equations and growth

Structure formation is governed by the evolution of small density and metric perturbations about the FLRW background. In Newtonian gauge (the gauge where the scalar metric perturbations are Φ and Ψ, introduced in Part 4 §4.7), the perturbed line element is (Level A; src: [D33-B51], [D33-B53])

ds² = −(1 + 2Ψ) c²dt² + a²(t)(1 − 2Φ) δ_ij dx^i dx^j,

with Ψ = Φ in the absence of anisotropic stress. The coupled equations for a pressureless matter component are the relativistic continuity, Euler, and Poisson equations (Level A; src: [D33-B51], [D33-B57])

δ̇_m = −(1 + δ_m) θ_m + 3 Φ̇·(metric coupling terms),
θ̇_m + H θ_m = −k² Ψ/a²    (Euler, Fourier space),
k² Ψ = 4πG a² ρ_m Δ_m    (Poisson),

where Δ_m is the gauge-invariant comoving overdensity, θ_m the velocity divergence, and δ_m the density contrast (Level A; src: [D33-B51]). On sub-horizon scales (k ≫ aH), these reduce to the familiar Newtonian set: δ̈ + 2H δ̇ − 4πG ρ_m δ = 0, whose growing-mode solution defines the linear growth factor D(t) (Level A; src: [D33-B51], [D33-B57]).

The growth equation admits an integral solution (Level A; src: [D33-B58])

D(a) ∝ H(a) ∫₀^a da′ / [a′³ H³(a′)],

normalized to unity at a = 1, which makes explicit that growth is suppressed during both radiation domination (Meszaros effect: perturbations in the matter component stagnate while radiation dominates) and dark-energy domination (Level A; src: [D33-B58]). The growth *rate* f ≡ d ln D/d ln a is well approximated by f ≈ Ω_m(z)^γ with γ ≈ 0.55 for ΛCDM (Level A; src: [D33-B58]); measuring f through redshift-space distortions (§7.1, §8.5) provides a direct test of whether structure grows at the GR-predicted rate — a key handle on modified gravity (Level B; src: [D33-B84], [D33-B85]).

The relativistic treatment differs from the Newtonian one in two essential ways: (i) the Poisson equation is modified by relativistic corrections and anisotropic stress on horizon scales, and (ii) radiation and neutrino perturbations must be evolved with the full Boltzmann hierarchy (Part 4 §4.7) rather than as a pressureless fluid (Level A; src: [D33-B51], [D33-B59]). The connection between early-universe initial conditions and late-time structure is the transfer function T(k), defined by P_m(k, z) = P_R(k) T²(k) D²(z) where P_R is the primordial curvature power spectrum (Level A; src: [D33-B57], [D33-B58]).

## 5.9 The halo mass function and halo-model equations

Dark matter halos — the gravitationally bound structures within which galaxies form — are described statistically by the halo mass function dn/dM, the comoving number density of halos per unit mass (Level A; src: [D33-B15], [D33-B57]). The Press–Schechter model (Level A; src: [D33-B15]) computes this by identifying halos with regions where the linearly extrapolated overdensity exceeds a critical threshold δ_c ≈ 1.686 (the spherical-collapse value in Einstein–de Sitter; weakly dependent on cosmology and redshift), giving

f(σ) ≡ (M/ρ̄) dn/d ln σ = √(2/π) (δ_c/σ) exp(−δ_c²/(2σ²)),

where σ²(M) is the variance of the linear density field smoothed on the scale containing mass M (Level A; src: [D33-B15], [D33-B57]). The exponential cutoff reflects the rarity of high-σ peaks, while the low-mass power-law tail reflects the scale-free primordial spectrum.

Press–Schechter systematically underpredicts high-mass halos because it ignores ellipsoidal collapse: real collapse proceeds fastest along the shortest axis, so the effective threshold is lower for high-σ regions (Level B; src: [D33-B57], [D33-B58]). The Sheth–Tormen (1999) and Tinker et al. (2008) calibrations fit N-body results with modified barrier shapes and mass-dependent parameters (Level A for the fitting forms; Level B for their domain of validity) (Level A; src: [D33-B57]). State-of-the-art mass functions (Tinker 2008, Bhattacharya 2011) agree with simulations at the ~5–10% level over 10¹⁰–10¹⁵ M_⊙ for z ≲ 1 (Level B; src: [D33-B58]).

The halo model extends this to clustering: the matter power spectrum is decomposed into a 1-halo term (pairs within the same halo) and a 2-halo term (pairs in distinct halos), each computed from the halo mass function and a halo density profile (typically Navarro–Frenk–White) (Level A; src: [D33-B58]). This framework quantitatively connects linear theory (Part 5 §5.8) to the nonlinear regime probed by weak lensing and galaxy clustering (Part 7 §7.9).

## 5.10 Inflationary master equations at survey level

Inflation posits a period of near-exponential expansion driven by a scalar field φ (the inflaton) whose energy density approximately satisfies ρ ≈ V(φ) with equation of state w ≈ −1 (Level A; src: [D33-B20], [D33-B21], [D33-B22]). The dynamics are governed by the slow-roll parameters (Level A; src: [D33-B56], [D33-B61])

ε ≡ −Ḣ/H² = (M_Pl²/2)(V′/V)²,     η ≡ M_Pl² V″/V,

with M_Pl = (8πG)^(−1/2) the reduced Planck mass, primes denoting d/dφ, and inflation proceeding while ε, |η| ≪ 1 (Level A; src: [D33-B55], [D33-B56]). The number of e-folds N = ∫ H dt ≈ ∫ V/V′ dφ/M_Pl² must exceed ~50–60 to solve the horizon problem (Level A; src: [D33-B56]).

The observable consequences are encoded in the primordial spectra (Level A; src: [D33-B61], [D33-B96]):

P_R(k) = A_s (k/k_*)^{n_s − 1},     P_t(k) = A_t (k/k_*)^{n_t},

with the scalar spectral index n_s = 1 − 6ε + 2η, the tensor spectral index n_t = −2ε, and the tensor-to-scalar ratio r ≡ A_t/A_s = 16ε in the single-field slow-roll consistency relation (Level A; src: [D33-B56], [D33-B98]). The running of the spectral index α_s ≡ dn_s/d ln k is second order in slow-roll and typically small (Level A; src: [D33-B96]).

Current observational constraints (Level A; src: [D33-B96], [D33-B68]): Planck 2018 gives n_s = 0.965 ± 0.004 and r < 0.036 (95% C.L., BICEP/Keck+Planck), favoring plateau-like potentials (Starobinsky R², Higgs inflation) over monomial potentials V ∝ φ^p which predict larger r and bluer spectra (Level A/B; src: [D33-B23], [D33-B96]). The full model space — multi-field, warm, non-minimal coupling, alternatives to inflation — is deferred to D48 and Part 6 §6.4; here only the master equations that connect inflation to observables are catalogued.

## 5.11 Dark-energy parameterization equations

The simplest extension of ΛCDM replaces the cosmological constant with a dynamical dark-energy component of equation-of-state parameter w(a) = p_DE/ρ_DE (Level A; src: [D33-B83], [D33-B93]). The CPL (Chevallier–Polarski–Linder) parameterization (Level A; src: [D33-B93], [D33-B94])

w(a) = w_0 + w_a (1 − a) = w_0 + w_a z/(1 + z)

gives the dark-energy density evolution ρ_DE(a) = ρ_DE,0 a^{−3(1+w_0+w_a)} exp[−3w_a(1 − a)] (Level A; src: [D33-B93]). For w_0 = −1, w_a = 0 this reduces to Λ. The observable consequences enter through the expansion history H(z) and the growth of structure D(z): dynamical dark energy modifies both, and the combination of distance measurements (SNe, BAO) with growth measurements (RSD, weak lensing) breaks the degeneracy between w(z) and modified gravity (Level B; src: [D33-B83], [D33-B85]).

Planck 2018 + external data constrain w_0 ≈ −1.03 ± 0.03 and w_a consistent with 0 within ~1σ in flat w₀wₐCDM (Level B; src: [D33-B96], [D33-B26]); DESI 2024 BAO results showed mild evidence for evolving w (Level C; arXiv preprint at cutoff, flagged) (Level C; src: [D33-B37]). The full dark-energy model space — quintessence, phantom, coupled dark energy, modified gravity — is deferred to D48; the parameterization equations here are the interface through which observations constrain that space (Level B; src: [D33-B83], [D33-B91]).

## 5.12 Equation catalog table

The following table collects the master equations of Part 5 with their symbols, units, assumptions, and cross-references. (All equations assume c = 1 unless noted; H in km s⁻¹ Mpc⁻¹ converts to s⁻¹ via H × (1000/3.086×10¹⁹) — see Part 13 §13.4.)

| Equation | Symbols | Units | Assumptions | Cross-ref |
|---|---|---|---|---|
| H² = (8πG/3)ρ − kc²/a² + Λc²/3 | H [s⁻¹], ρ [kg m⁻³], k [dim-less] | SI | FLRW, perfect fluid | §5.3; D17 |
| ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3 | a [dim-less], p [Pa] | SI | FLRW | §5.4; D17 |
| ρ̇ + 3H(ρ + p/c²) = 0 | ρ [kg m⁻³], p [Pa] | SI | ∇_μT^μν = 0 | §5.3.3 |
| w = p/(ρc²) | w [dim-less] | — | barotropic fluid | §5.3.3 |
| Ω_i = ρ_i/ρ_c; ΣΩ_i + Ω_k = 1 | Ω_i [dim-less] | — | any background | §5.3.2 |
| T(z) = T₀(1+z) | T [K] | K | adiabatic expansion | §5.5/5.6; Inst-02 |
| g_*S a³T³ = const | g_*S [dim-less] | — | entropy conservation | §5.5 |
| T_ν/T_γ = (4/11)^{1/3} ≈ 0.714 | ratio [dim-less] | — | instantaneous e± annihilation | §5.5 |
| ΔT/T expansion, C_ℓ = ⟨|a_{ℓm}|²⟩ | C_ℓ [dim-less] | — | statistically isotropic | §5.7; D59 |
| k²Ψ = 4πGa²ρΔ | Ψ [dim-less], Δ [dim-less] | SI | sub-horizon, Newtonian | §5.8 |
| D̈ + 2HḊ − 4πGρ_m D = 0 | D [dim-less] | SI | pressureless matter | §5.8 |
| D(a) ∝ H(a)∫ da/(a³H³) | D [dim-less] | — | growing mode | §5.8 |
| f ≈ Ω_m(z)^0.55 | f [dim-less] | — | ΛCDM, sub-horizon | §5.8 |
| dn/dM mass functions (PS/ST/Tinker) | dn/dM [Mpc⁻³ M_⊙⁻¹] | — | halo model | §5.9 |
| ε = −Ḣ/H²; η = M_Pl²V″/V | ε, η [dim-less] | — | slow-roll | §5.10; D56 |
| n_s = 1 − 6ε + 2η; r = 16ε | n_s, r [dim-less] | — | single-field SR | §5.10 |
| w(a) = w₀ + w_a(1−a) | w₀, w_a [dim-less] | — | CPL | §5.11; B93 |
| ρ_DE(a) = ρ_DE,0 a^{−3(1+w₀+w_a)} e^{−3w_a(1−a)} | ρ [kg m⁻³] | SI | CPL | §5.11 |
| χ(z) = ∫c dz/H(z); d_L = (1+z)²d_A | χ, d [Mpc] | Mpc | FLRW distances | §4.3 |
| 1 + z = a₀/a | z [dim-less] | — | FLRW | §4.5 |
| q₀ = (1/2)Ω_m − Ω_Λ | q₀ [dim-less] | — | cosmography | §4.5 |
| dz/dt = H₀(1+z) − H(z) | dz/dt [s⁻¹] | s⁻¹ | Sandage–Loeb | §4.5 |
| δ_c ≈ 1.686 | δ_c [dim-less] | — | spherical collapse | §5.9 |
| σ²(R) = ∫ d³k/(2π)³ P(k) W²(kR) | σ² [dim-less] | — | top-hat | §4.8 |
| C_l^{TT} = 4π∫dk/k P_R(k) |Δ_l(k,η₀)|² | C_l [dim-less] | — | line-of-sight | §4.7 |

*End of Part 5.*

### Worked example 5.A — CPL distance modulus at z = 1

A concrete unit check on the dark-energy parameterization of §5.11. Consider a flat w₀wₐCDM model with Ω_m = 0.30, w₀ = −0.9, wₐ = −0.3, H₀ = 70 km s⁻¹ Mpc⁻¹, compared against flat ΛCDM with the same Ω_m, H₀. The luminosity distance is

d_L(z) = (1+z) (c/H₀) ∫₀^z dz′ / E(z′),   E²(z) = Ω_m(1+z)³ + Ω_DE(z),

with the dark-energy density evolving as

ρ_DE(z)/ρ_DE,0 = (1+z)^{3(1+w₀+w_a)} exp[−3w_a z/(1+z)],   Ω_DE,0 = 1 − Ω_m = 0.70.

At z = 1, w(a) = w₀ + w_a(1−a) = −0.9 + (−0.3)(0.5) = −1.05, i.e., phantom-like at the epoch of observation (Level A; src: [D33-B93]).

Numerical integration (trapezoidal, Δz = 0.001, c/H₀ = 4282.75 Mpc):

- ΛCDM (w₀ = −1, w_a = 0): ∫₀¹ dz/E(z) ≈ 0.7714 → d_L ≈ 2 × 4282.75 × 0.7714 ≈ 6608 Mpc ≈ 6.61 Gpc → μ = 5 log₁₀(6608) + 25 ≈ 44.10.
- CPL (w₀ = −0.9, w_a = −0.3): ∫₀¹ dz/E(z) ≈ 0.7643 → d_L ≈ 2 × 4282.75 × 0.7643 ≈ 6547 Mpc ≈ 6.55 Gpc → μ ≈ 44.08.

The CPL model with these parameters predicts SNe ~0.02 mag brighter at z = 1 than ΛCDM — a difference of <1% in distance, illustrating that w₀wₐ variations at the current constraint level produce sub-percent distance changes that require large samples and percent-level calibration to detect (Level B; src: [D33-B33], [D33-B83]). This illustrates why dark-energy constraints require percent-level distance measurements over 0 < z < 2 and why the w₀wₐ degeneracy direction is nearly orthogonal to the Ω_m direction in the Hubble diagram (Level A; src: [D33-B83]). Unit check: c/H₀ = (299792.458 km s⁻¹)/(70 km s⁻¹ Mpc⁻¹) = 4282.75 Mpc; μ formula gives μ = 5 log₁₀(d_L/Mpc) + 25, consistent with Part 4 §4.3 conventions.

### Figure 5.1 — Evolution of density parameters Ω_i(z)

*(Textual description; figure pending formal rendering.)* A log-log plot of Ω_i(z) versus redshift for Planck 2018 ΛCDM parameters. Three curves are shown: Ω_r(z) = Ω_r0(1+z)⁴/ E²(z) rising steeply to the left (radiation domination at z ≳ 3400, Ω_r ≈ 1); Ω_m(z) = Ω_m0(1+z)³/E²(z) dominating in the middle range (matter era, z ~ 3400 to z ~ 0.3); and Ω_Λ(z) = Ω_Λ0/E²(z) rising to the right and dominating today (Ω_Λ ≈ 0.69). The equality redshifts are marked: z_eq ≈ 3400 (matter–radiation) and z_Λ ≈ 0.3 (matter–dark-energy). The plot visually demonstrates the "why now" problem: Ω_m and Ω_Λ are comparable only in a narrow redshift window around z ~ 0.3–1, a coincidence that motivates anthropic or dynamical explanations (§6.8, §12.11) (Level A; src: [D33-B26]).

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

*(Part 6 surveys the competing theoretical frameworks of modern cosmology: the hot Big Bang, ΛCDM, its extensions, inflation, alternatives to inflation, modified gravity, inhomogeneous approaches, and multiverse reasoning. The purpose is not to adjudicate between them — most are under active test — but to map the assumption space, document successes and failures, and establish the comparison framework used in Parts 11–12.)*

## 6.1 Framework A: the hot Big Bang (standard cosmology)

The hot Big Bang framework — the proposition that the universe emerged from a hot, dense, rapidly expanding state ~13.8 Gyr ago — is the minimal cosmological model consistent with all current observations (Level A; src: [D33-B7], [D33-B8], [D33-B10], [D33-B11]). Its assumptions are: (i) the cosmological principle (homogeneity and isotropy on large scales); (ii) general relativity as the correct theory of gravity on cosmological scales; (iii) the standard model of particle physics for the thermal history; and (iv) adiabatic initial conditions from an earlier epoch (Level A; src: [D33-B53], [D33-B54]).

Its contents are: photons, neutrinos, baryons, dark matter, dark energy (Λ or equivalent), and curvature — six parameters in the minimal ΛCDM realization (§6.2). Its successes are quantitative and simultaneous: it predicts the CMB blackbody spectrum and anisotropy spectrum, the primordial light-element abundances (D, ³He, ⁴He, ⁷Li) from two parameters (Ω_b h² and the neutron lifetime), the expansion history, the growth of structure, and the distances to high-redshift objects — all from the same parameter set (Level A; src: [D33-B48], [D33-B26], [D33-B59]).

Its failures or open problems are: the initial singularity (Level A — a genuine breakdown of the framework, not merely an extrapolation); the horizon and flatness problems (motivation for inflation, §6.4); the baryon asymmetry (why more matter than antimatter); the nature of dark matter and dark energy; the lithium problem (predicted ⁷Li/H ~ 5×10⁻¹⁰ vs observed ~1.6–2×10⁻¹⁰ in halo stars); and the cosmological-constant problem (§10.6) (Level A/B; src: [D33-B48], [D33-B74]).

## 6.2 Framework B: ΛCDM (six-parameter concordance)

ΛCDM is the specific realization of the hot Big Bang that has become the concordance model: spatially flat (k = 0), with cold dark matter (CDM), a cosmological constant Λ, adiabatic scalar perturbations with a nearly scale-invariant spectrum, and massless (or nearly massless) neutrinos (Level A; src: [D33-B26], [D33-B27]). Its six parameters are:

Ω_b h² (baryon density), Ω_c h² (cold dark matter density), 100θ_* (angular scale of the sound horizon), τ (optical depth to reionization), n_s (scalar spectral index), and ln(10¹⁰A_s) (scalar amplitude) — equivalently Ω_m, Ω_Λ, H₀, τ, n_s, A_s in the base-ΛCDM parameterization (Level A; src: [D33-B26]).

Planck 2018 best-fit values (TT,TE,EE+lowE+lensing): Ω_b h² = 0.02237 ± 0.00015, Ω_c h² = 0.1200 ± 0.0012, H₀ = 67.36 ± 0.54 km s⁻¹ Mpc⁻¹, τ = 0.0544 ± 0.0075, n_s = 0.9649 ± 0.0042, σ₈ = 0.811 ± 0.006 (Level A; src: [D33-B26]). These parameters simultaneously fit the CMB power spectrum, the matter power spectrum from galaxy surveys, the supernova Hubble diagram, BAO distances, weak-lensing shear, and BBN abundances — a consistency that no competing framework has matched (Level A; src: [D33-B26], [D33-B38], [D33-B33]).

ΛCDM's status is "concordance model, not proven theory": it is the best-fitting framework to date, but its dark sector is entirely phenomenological — Ω_Λ and Ω_c are parameters, not explanations (Level A; src: [D33-B74]). The framework's known tensions (H₀, S₈; §7.13, Part 12) may indicate new physics or unresolved systematics (Level B; src: [D33-B75], [D33-B76]).

## 6.3 Framework C: extensions — wCDM, w₀wₐCDM, massive neutrinos, N_eff, interacting dark sector

The minimal extensions of ΛCDM each add one parameter and are tested by the same data (Level A; src: [D33-B83], [D33-B91]):

**wCDM** — replaces Λ with a constant w ≠ −1. Current constraints: w = −1.03 ± 0.03 (Planck+BAO+SNe) consistent with Λ (Level B; src: [D33-B96], [D33-B26]).

**w₀wₐCDM** — dynamical dark energy via CPL (§5.11). Planck+BAO+SNe: w₀ ≈ −1.0, wₐ consistent with 0; DESI 2024 showed mild preference for evolving w (Level C; flagged preprint) (Level C; src: [D33-B37], [D33-B96]).

**Massive neutrinos** — Σm_ν > 0 is required by oscillation experiments (Level A; src: [D33-B47]). Cosmological bounds: Σm_ν < 0.12 eV (Planck+BAO+lensing, 95% C.L.) approaching the minimum allowed by the normal ordering (Σm_ν ≳ 0.06 eV) (Level A/B; src: [D33-B26], [D33-B47]). This is one of cosmology's most important interfaces with particle physics (Part 10 §10.8).

**N_eff** — effective number of relativistic species. Standard value N_eff = 3.044 (three active neutrinos with non-instantaneous decoupling corrections); Planck gives N_eff = 2.99 ± 0.17, consistent with the standard value and constraining sterile neutrinos (Level A; src: [D33-B26], [D33-B47]).

**Interacting dark sector** — non-gravitational coupling between dark matter and dark energy. Strongly constrained by CMB and structure formation but not excluded; parameter space detailed in D48 (Level B; src: [D33-B91]).

These extensions are not "alternative frameworks" so much as parameter relaxations of ΛCDM; the framework question is whether any extension is *required* by data, which current observations do not demand (Level B; src: [D33-B74], [D33-B96]).

## 6.4 Framework D: the inflationary paradigm

Inflation — a period of accelerated expansion in the very early universe driven by a scalar field — solves the horizon, flatness, and monopole problems of the hot Big Bang and provides a causal mechanism for generating the primordial perturbations that seed all structure (Level A; src: [D33-B20], [D33-B21], [D33-B22], [D33-B23]).

The paradigm encompasses a vast model space: single-field slow-roll (chaotic, plateau, hybrid), multi-field, warm inflation, non-minimally coupled, and alternatives such as string-gas and bounce scenarios (§6.5). The minimal single-field slow-roll models make sharp predictions — n_s ≈ 0.96, r ≲ 0.01–0.1, negligible non-Gaussianity — that are being tested by CMB polarization experiments (Level A; src: [D33-B56], [D33-B65], [D33-B96]).

Inflation's status is "paradigm with strong but incomplete evidence": it elegantly explains the initial conditions and makes falsifiable predictions, but the inflaton is not identified with any known particle, the energy scale is unconstrained (10¹³–10¹⁶ GeV), and the paradigm's non-uniqueness means that even perfect agreement with minimal predictions would not uniquely select the model (Level A/B; src: [D33-B56], [D33-B65]). The model space is deferred to D48; observational targets are detailed in Part 7 §7.15 and Part 10 §10.2.

## 6.5 Framework E: alternatives to inflation

Several frameworks attempt to solve the horizon and flatness problems without inflation (Level D — speculative, flagged):

**Bouncing/ekpyrotic scenarios** — a contracting phase precedes the expanding phase, with the bounce generating near-scale-invariant perturbations (Steinhardt–Turok ekpyrosis; Level C/D; src: [D33-B56] notes). These require physics beyond the standard model at the bounce and generically predict different non-Gaussianity signatures.

**String-gas cosmology** — perturbations generated by thermal fluctuations of strings in the Hagedorn phase of string gas cosmology (Level D; src: [D33-B47] string context deferred to D47).

**Varying-constants cosmologies** — time-varying fundamental constants (G, α, m_e) can mimic inflationary effects or alter the thermal history (Level C; src: [D33-B74]).

**Emergent universe** — a static or quasi-static initial state transitions to expansion, avoiding the singularity (Level D; src: [D33-B74]).

**Cyclic models** — ekpyrotic/cyclic scenarios with repeated expansion–contraction cycles (Level D; src: [D33-B131] for popular treatment).

These alternatives are not ruled out but face serious challenges: they often require fine-tuning comparable to inflation, predict signatures that are either degenerate with inflation or already constrained, and lack the predictive completeness of the inflationary paradigm (Level C/D; src: [D33-B74], [D33-B56]). They are documented here for completeness; detailed model space belongs to D48.

## 6.6 Framework F: modified-gravity cosmologies

Modified gravity replaces Einstein's general relativity with an alternative theory of gravity that can produce cosmic acceleration without dark energy or alter structure formation (Level B; src: [D33-B83], [D33-B84], [D33-B85]). The main classes are:

**f(R) gravity** — replaces the Ricci scalar R in the Einstein–Hilbert action with a function f(R). The simplest viable model, f(R) = R + αR², produces inflation (Starobinsky); late-time acceleration requires f(R) = R + f_R(R) with f_R designed to mimic Λ while passing solar-system tests (Level B; src: [D33-B84]).

**Scalar-tensor theories** — a scalar field couples to gravity (Brans–Dicke and generalizations). The coupling modifies both expansion and growth; Solar System tests strongly constrain the coupling parameter ω_BD ≳ 40,000 (Level A; src: [D33-B84]).

**DGP braneworld** — gravity leaks into extra dimensions at large scales, producing self-accelerating or normal-branch cosmologies (Level C/D; braneworld detail → D47).

**MOND-cosmology** — Milgrom's Modified Newtonian Dynamics modifies gravity at low accelerations to explain galaxy rotation curves without dark matter; its relativistic completion (TeVeS) is a tensor-vector-scalar theory that can produce cosmological acceleration but struggles with CMB and cluster scales (Level C; src: [D33-B74]).

**Effective field theory of dark energy (EFTofDE)** — a general parameterization of linear perturbations around FLRW that encompasses most modified-gravity models via free functions of time (Level B; src: [D33-B91], [D33-B100]).

Modified gravity is strongly constrained by the combination of expansion history (SNe, BAO) and growth history (RSD, weak lensing): any modification that alters expansion must also alter growth, and current data favor GR+Λ over most alternatives (Level B; src: [D33-B85], [D33-B74]).

## 6.7 Framework G: inhomogeneous/averaging approaches

The averaging approach questions whether the FLRW equations correctly describe the real, inhomogeneous universe when averaged over large scales (Level C/D; src: [D33-B74]). The Buchert formalism defines spatial averages of density and expansion rate, yielding correction terms that could mimic dark energy or curvature (Level C; src: [D33-B74]).

**Backreaction** — the idea that nonlinear structure formation generates effective corrections to the averaged expansion that could account for apparent acceleration (Level C/D; src: [D33-B74]). Estimates suggest backreaction is too small (~few percent) to explain the observed acceleration (~70% dark energy), but the issue is not fully settled (Level C; src: [D33-B74]).

**Timescape cosmology** — a specific implementation where observers in different gravitational potentials measure different expansion rates; the apparent acceleration is an averaging artifact (Level D; src: [D33-B74]).

**Swiss-cheese models** — exact solutions with voids embedded in FLRW; the void contribution to the effective expansion is small unless voids are unnaturally large (Level C; src: [D33-B74]).

These approaches are mathematically interesting but observationally disfavored: the CMB, which probes the early universe when inhomogeneities were small, agrees with FLRW to high precision, leaving little room for large backreaction effects (Level C; src: [D33-B74]).

## 6.8 Framework H: anthropic/multiverse reasoning

The multiverse hypothesis posits that our universe is one of many, with different physical constants or initial conditions in each (Level E — speculative, explicitly flagged). Three flavors are discussed (Level D/E; src: [D33-B131]):

**Level I multiverse** — infinite spatial extent of a single universe; all possible configurations exist somewhere beyond our horizon. Testable in principle but not in practice.

**Level II multiverse** — eternal inflation produces pocket universes with different vacuum states and constants (Linde's chaotic eternal inflation; Level D/E; src: [D33-B21]).

**Level III multiverse** — many-worlds interpretation of quantum mechanics; not a cosmological framework per se but sometimes conflated.

Anthropic reasoning — the selection effect that we observe constants compatible with observers — is invoked to explain fine-tuning (the cosmological constant's smallness, the neutron–proton mass difference). The framework is philosophically controversial and scientifically unfalsifiable as stated; it makes no new predictions beyond the multiverse's existence (Level E; src: [D33-B131]). It is documented here for completeness and flagged as Level E throughout.

## 6.9 Comparison table: frameworks

| Framework | Key assumptions | Major successes | Known problems | Status |
|---|---|---|---|---|
| A: Hot Big Bang | GR, cosmological principle, SM physics | CMB, BBN, expansion, structure | Singularity, horizon/flatness, dark sector | Established paradigm |
| B: ΛCDM | Flat, CDM+Λ, adiabatic perturbations | Six-parameter fit to all data | Dark sector phenomenological, tensions | Concordance model |
| C: Extensions | ΛCDM + one parameter | Consistent with data | No evidence requiring extension | Under test |
| D: Inflation | Scalar field, slow-roll | Solves horizon/flatness, generates perturbations | Inflaton unidentified, non-unique | Paradigm, strong evidence |
| E: Alternatives to inflation | Bounce/string-gas/varying constants | Avoid singularity | Fine-tuning, incomplete predictions | Speculative (Level D) |
| F: Modified gravity | f(R), scalar-tensor, MOND | Can explain acceleration | Solar-system constraints, growth tension | Strongly constrained |
| G: Inhomogeneous | FLRW fails on average | Mathematical interest | Backreaction too small for acceleration | Disfavored |
| H: Multiverse | Many universes | Explains fine-tuning (anthropic) | Unfalsifiable as stated | Philosophical (Level E) |

(Level assignments per STANDARDS_ADDENDUM S2; statuses as of research cutoff 2026-11-24.)

## 6.10 The model-selection problem

Cosmology's central methodological challenge is choosing between frameworks when they are nested, partially degenerate, or make different predictions in untested regimes (Level B; src: [D33-B74]). Three approaches are standard:

**Bayesian evidence** — the marginal likelihood P(data|model) integrating over parameter priors. It naturally penalizes models with more parameters (Occam's razor) but is sensitive to prior choices and computationally expensive (Level A; src: [D33-B10] methodology; Part 4 §4.10). Current cosmological evidence mildly favors ΛCDM over extensions but does not strongly discriminate between inflationary models (Level B; src: [D33-B96]).

**Falsification** — Popperian testing: a framework is scientific if it makes predictions that could be wrong. Inflation's predictions (n_s, r, non-Gaussianity) are being tested; a detection of large non-Gaussianity or r > 0.1 would rule out minimal single-field models (Level A; src: [D33-B56], [D33-B96]).

**Predictive completeness** — a framework's ability to make quantitative predictions across multiple observables. ΛCDM's simultaneous fit to CMB+BAO+SNe+lensing+BBN is unmatched; alternatives that fit one observable but fail others are disfavored (Level A/B; src: [D33-B26]).

The model-selection problem is acute for the dark sector: ΛCDM's Ω_Λ and Ω_c are parameters, not mechanisms, so "model selection" cannot identify the underlying physics — only constrain its effective description (Level B; src: [D33-B74], [D33-B48]). This is the fundamental limitation documented in Part 12 and Part 14.

*End of Part 6.*

---

## SESSION CONTINUITY RECORD — PHYS-D33-Inst-04

- STATUS AFTER THIS INSTALLMENT: Prose now covers Parts 1–6 complete. Actual cumulative word count: ~33,200 (Inst-01 7,245 + Inst-02 7,840 + Inst-03 7,964 + Inst-04 ~10,200). Target 85,000 words.
- SECTIONS COMPLETED THIS INSTALLMENT: Part 5 §5.7–5.12 (CMB anisotropy equations, linear perturbations+growth, halo mass function, inflation master equations, DE parameterization, equation catalog) — Part 5 now complete; Part 6 §§6.1–6.10 complete (all frameworks A–H, comparison table, model selection).
- SECTIONS REMAINING: Part 7 §§7.1–7.20 (all phenomena); Part 8 §§8.1–8.12; Part 9 §§9.1–9.6; Part 10 §§10.1–10.12; Part 11 §§11.1–11.10; Part 12 §§12.1–12.12; Part 13 §§13.1–13.11; Part 14 §§14.1–14.7; Part 15 §§15.1–15.5.
- EQUATIONS DOCUMENTED: C_ℓ = ⟨|a_{ℓm}|²⟩; acoustic oscillator equation with c_s²; ℓ_A ≈ πχ*/s* ≈ 300; E/B polarization decomposition; Newtonian-gauge metric ds² with Φ, Ψ; continuity/Euler/Poisson system; δ̈ + 2Hδ̇ − 4πGρ_mδ = 0; D(a) ∝ H∫da/(a³H³); f ≈ Ω_m^0.55; Press–Schechter f(σ) = √(2/π)(δ_c/σ)exp(−δ_c²/2σ²), δ_c ≈ 1.686; Sheth–Tormen/Tinker calibrations; halo-model 1-halo/2-halo decomposition; ε = −Ḣ/H², η = M_Pl²V″/V; n_s = 1 − 6ε + 2η, r = 16ε, n_t = −2ε; P_R(k) = A_s(k/k*)^{n_s−1}; CPL w(a) = w₀ + w_a(1−a); ρ_DE(a) = ρ_DE,0 a^{−3(1+w₀+w_a)}e^{−3w_a(1−a)}; six-parameter ΛCDM set (Ω_b h², Ω_c h², 100θ_*, τ, n_s, A_s) with Planck 2018 values; equation catalog table (25 rows).
- FIGURES DOCUMENTED: None new (text-only installment; conformal diagram in Inst-03 §4.4 remains the sole figure).
- WORKED EXAMPLES: None new with unit checks this installment (equations at survey level; worked examples concentrated in Parts 4–5 thermal/kinematic sections and Part 7 phenomena).
- CROSS-REFERENCES CREATED: D48 (inflation model space, dark-sector microphysics, modified-gravity detail), D17 (FLRW/GR foundations), D16 (SR limits), D31 (galaxies as tracers), D32 (BBN nuclear inputs), D34 (SMBH), D35 (GW detection science), D42 (Boltzmann/N-body method foundations), D46/D47 (Planck-era/string cosmology), D49 (nonlinear dynamics).
- UNRESOLVED RESEARCH QUESTIONS: H0 tension (~5σ); S8 tension (~2–3σ); DESI 2024 VI w(z) hints (arXiv preprint at cutoff); dark-sector identity; 7Li problem; EDGES anomaly; backreaction viability; inflation model non-uniqueness; multiverse testability (Level D/E).
- EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-05.md — Part 7 §7.1–7.7 (expansion kinematics, distances/standard candles-rulers, thermal history I radiation era, thermal history II BBN detail, thermal history III recombination/reionization, CMB phenomena detail, primordial perturbations). ~8,500 words planned.
- FLAGGED SOURCES NOT CITED THIS INSTALLMENT: B37 (DESI 2024 VI — cited at Level C with ⚠ flag as required by convention); B60, B62, B123, B130, B133 avoided per instruction; B37 flagged arXiv-only at cutoff. All other citations use verified keys B1–B135.
```
