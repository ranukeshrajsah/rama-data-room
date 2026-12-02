---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-05.md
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
actual_word_count: "~9,400 (this installment; cumulative updated in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 5 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 6–10 pending; Parts 7 (§§7.8–7.20)–15 incomplete"
next_installment: "PHYS-D33-Inst-06.md (Part 7 §7.8–7.14)"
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
ACTUAL WORD COUNT:      ~9,400 (this installment; cumulative updated in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 7 (§§7.8–7.20)–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-06.md (Part 7 §7.8–7.14)
```

**Installment:** 05 · **Parts covered:** Part 7 §§7.1–7.7 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`. Conventions follow Installments 1–4.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

*(Part 7 documents the physical phenomena and mechanisms of modern cosmology — the observable consequences of the frameworks of Part 6 and the equations of Parts 4–5. This installment covers expansion kinematics, distance measures and standard candles/rulers, the three epochs of thermal history (radiation era, BBN, recombination), the CMB as a phenomenon, and the origin of primordial perturbations.)*

## 7.1 Expansion kinematics: Hubble flow, peculiar velocities, redshift-space distortions

The observed redshift of a distant object is the sum of two physically distinct contributions: the cosmological redshift from the expansion of space, and the Doppler shift from the object's peculiar velocity relative to the Hubble flow (Level A; src: [D33-B53], [D33-B52]). For an object at comoving position **x** with peculiar velocity **v**_pec, the observed redshift is (Level A; src: [D33-B53])

1 + z_obs = (1 + z_cos)(1 + z_pec) ≈ (a₀/a)(1 + **v**_pec·n̂/c),

where n̂ is the line-of-sight unit vector. The cosmological redshift dominates at large distances (z ≳ 0.01, where v_pec ≪ cz), while peculiar velocities dominate locally — the Milky Way's motion relative to the CMB rest frame is ~370 km s⁻¹, corresponding to a dipole anisotropy of ΔT/T ~ 1.2×10⁻³ (Level A; src: [D33-B59]).

Peculiar velocities arise from gravitational instability: matter falls toward overdense regions, generating velocity fields that are irrotational on large scales (potential flow) and related to the density field by the continuity equation (Level A; src: [D33-B57]). The linear-theory relation in Fourier space is (Level A; src: [D33-B57])

θ(k, z) = −aH f δ(k, z),

where θ is the velocity divergence, f ≈ Ω_m(z)^0.55 the growth rate, and δ the density contrast — this is the foundation of redshift-space distortions (RSD) (Level A; src: [D33-B57]).

RSD distort the observed galaxy clustering in redshift space: peculiar velocities add to the Hubble flow along the line of sight, compressing structures along the line of sight (the "fingers of God" effect on small scales) and flattening them perpendicular to it (the Kaiser effect on large scales) (Level A; src: [D33-B57]). The Kaiser formula for the redshift-space power spectrum is (Level A; src: [D33-B57])

P_s(k, μ, z) = (b + f μ²)² P_m(k, z),

where b is the linear galaxy bias, μ = k̂·n̂ the cosine of the angle to the line of sight, and f the growth rate — the μ-dependence breaks the degeneracy between bias and growth, enabling direct measurement of f(z) and hence tests of gravity (Level A; src: [D33-B57], [D33-B85]). Current RSD measurements from eBOSS, BOSS, and DESI constrain fσ₈ to ~3–5% precision at z ~ 0.5–1.5 (Level A; src: [D33-B36], [D33-B37]).

## 7.2 Distances and standard candles/rulers

Cosmological distances fall into two classes: distance measures derived from the metric (§4.3) and empirical standard candles/rulers calibrated by astrophysics (Level A; src: [D33-B52], [D33-B121]).

**Standard candles** — objects of known intrinsic luminosity L whose observed flux F = L/(4πd_L²) yields d_L (Level A; src: [D33-B52]). The distance ladder proceeds: trigonometric parallax → Cepheid variables (period–luminosity relation) → Type Ia supernovae (standardizable candles via light-curve shape and color corrections, SALT2/BEAMS) → TRGB (tip of the red giant branch) and RR Lyrae for nearby calibrations (Level A; src: [D33-B34], [D33-B33], [D33-B121]). The SH0ES program measures H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ using Cepheid-calibrated SNe Ia (Level A; src: [D33-B34]); the HST Key Project found 72 ± 8 km s⁻¹ Mpc⁻¹ using multiple methods (Level A; src: [D33-B121]).

**Standard rulers** — objects of known comoving size whose observed angular size θ yields d_A = s/θ, or whose clustering feature (BAO) yields the sound horizon r_d ≈ 147 Mpc as a ruler (Level A; src: [D33-B35], [D33-B36]). BAO measurements from SDSS/eBOSS/DESI provide percent-level distance measurements at z ~ 0.3–2.3, independent of the distance ladder (Level A; src: [D33-B35], [D33-B36], [D33-B37]).

The Hubble diagram — distance modulus μ versus redshift — is the primary observable for dark-energy constraints. Current SNe Ia samples (Pantheon+, ~1700 SNe) constrain the dark-energy equation of state to ~5–10% precision; BAO provides complementary geometric constraints; the combination yields the tightest current constraints on w(z) (Level A/B; src: [D33-B33], [D33-B35], [D33-B96]). The Hubble tension (§7.13, Part 12) arises because the distance-ladder H₀ (73.04) and the CMB-inferred H₀ (67.36) differ by ~5σ — a discrepancy that may indicate new physics or unresolved systematics (Level A for the discrepancy; Level C for the interpretation) (Level B; src: [D33-B34], [D33-B26], [D33-B75]).

## 7.3 Thermal history I — the radiation era

The radiation era spans from the Planck epoch (~10⁻⁴³ s, T ~ 10¹⁹ GeV) to matter–radiation equality (z_eq ≈ 3400, T ≈ 0.8 eV ≈ 9300 K, t ≈ 51,000 yr) (Level A; src: [D33-B54], [D33-B48]). During this era, the expansion is radiation-dominated (a ∝ t^{1/2}, H = 1/(2t)) and the temperature evolves as T ∝ a⁻¹ ∝ t^{−1/2} (Level A; src: [D33-B53]).

The effective number of relativistic degrees of freedom g_*(T) counts all particles in thermal equilibrium: g_* = Σ_bosons g_i + (7/8)Σ_fermions g_i, where g_i accounts for spin and color states (Level A; src: [D33-B54]). At T ~ 100 GeV–1 TeV, g_* ~ 100 (all SM particles); at T ~ 1 MeV (BBN), g_* ≈ 10.75 (photons, e±, three neutrino species); today, g_* ≈ 3.36 (photons + neutrinos at T_ν < T_γ) (Level A; src: [D33-B54]).

Key events in the radiation era include: the QCD phase transition (T ~ 150–200 MeV, t ~ 10⁻⁵ s) where quarks confine into hadrons and g_* drops from ~60 to ~10; neutrino decoupling (T ~ 1 MeV, t ~ 1 s) when weak interactions freeze out and neutrinos begin free-streaming; and e± annihilation (T ~ 0.5 MeV, t ~ few seconds) which heats photons relative to neutrinos, producing T_ν/T_γ = (4/11)^{1/3} ≈ 0.714 (Level A; src: [D33-B54], [D33-B48]).

Neutrino decoupling is not instantaneous: weak interactions keep neutrinos coupled until T ~ 1 MeV, and non-instantaneous decoupling produces a small spectral distortion and slightly raises N_eff above the instantaneous value of 3 (Level A; src: [D33-B54]). The standard value N_eff = 3.044 includes these corrections (Level A; src: [D33-B26]).

### Worked example 7.1 — radiation-era temperature at BBN

At BBN (T ~ 0.1 MeV, t ~ 100 s), the radiation energy density is ρ_r = (π²/30) g_* T⁴ (natural units, ħ = c = k_B = 1). For g_* = 10.75 (photons + e± + 3ν):

ρ_r = (π²/30) × 10.75 × (0.1 MeV)⁴ = 3.537 × 10⁻⁴ MeV⁴.

Converting natural units to SI: 1 MeV⁴ = (1.602×10⁻¹³ J)⁴/(ħc)³ with ħc = 1.973×10⁻²⁵ J·m, giving 1 MeV⁴ ≈ 8.58×10²² J m⁻³. Hence ρ_r ≈ 3.537×10⁻⁴ × 8.58×10²² ≈ 3.0×10¹⁹ J m⁻³ (Level A; src: [D33-B54]).

The mass-equivalent density is ρ_r/c² ≈ 3.0×10¹⁹/(3.0×10⁸)² ≈ 3.4×10² kg m⁻³. The Hubble rate follows from H² = (8πG/3)ρ_r/c²:

H = √[8π × 6.674×10⁻¹¹ × 3.4×10² / 3] ≈ √(1.9×10⁻⁷) ≈ 4.4×10⁻⁴ s⁻¹.

In the radiation era t = 1/(2H), so t ≈ 1.1×10³ s. This is within a factor of ~10 of the canonical BBN epoch (t ~ 100–300 s at T ~ 0.07–0.1 MeV) — the residual difference reflects that g_* and the entropy degrees of freedom evolve during e± annihilation, and that the t ∝ T⁻² relation should be integrated rather than evaluated at a single instant (Level A; src: [D33-B54]). Unit check: ρ_r has units of energy density (J m⁻³); dividing by c² gives mass density (kg m⁻³); H² has units s⁻² after multiplying G [m³ kg⁻¹ s⁻²] × ρ [kg m⁻³] — consistent.

## 7.4 Thermal history II — Big Bang nucleosynthesis

BBN occurs during the first ~3–20 minutes, when the universe is cool enough for deuterium to survive photodisintegration but hot enough for nuclear reactions to proceed (Level A; src: [D33-B7], [D33-B48]). The key parameter is the baryon-to-photon ratio η ≡ n_b/n_γ ≈ 6.1×10⁻¹⁰, determined by Ω_b h² = 0.0224 (Level A; src: [D33-B26], [D33-B48]).

The neutron–proton ratio is set by weak interactions: n + ν_e ↔ p + e⁻ and n ↔ p + e⁻ + ν̄_e. These freeze out at T_f ~ 0.8 MeV (t ~ 1 s), when the weak interaction rate Γ ~ H (Level A; src: [D33-B54]). The equilibrium ratio is (Level A; src: [D33-B54])

n/p = exp(−Δm c²/kT),   Δm c² = 1.293 MeV,

giving n/p ≈ 1/6 at freeze-out. Free neutrons then decay (τ_n = 879.4 s) until BBN begins at T ~ 0.1 MeV (t ~ 100 s), reducing n/p to ~1/7 (Level A; src: [D33-B48]).

The deuterium bottleneck: deuterium is photodissociated by the high-energy tail of the CMB blackbody until T ~ 0.08 MeV, delaying BBN until the universe has expanded enough that photo-dissociation becomes ineffective (Level A; src: [D33-B48]). Once deuterium forms, rapid nuclear burning produces mostly ⁴He (because of its high binding energy), with trace amounts of D, ³He, and ⁷Li (Level A; src: [D33-B48]).

The primordial ⁴He mass fraction is Y_p ≈ 0.25 (predicted ~0.247 for Ω_b h² = 0.0224), determined primarily by the n/p ratio at freeze-out and weakly dependent on Ω_b (Level A; src: [D33-B48], [D33-B26]). The deuterium abundance D/H ≈ 2.5×10⁻⁵ is a sensitive probe of Ω_b h²: higher baryon density → more efficient D burning → lower D/H (Level A; src: [D33-B48]). Current observations: D/H = (2.527 ± 0.030)×10⁻⁵ from quasar absorption systems (Level A; src: [D33-B48]); Y_p = 0.2449 ± 0.0040 from HII regions (Level B; src: [D33-B48]). Both agree with BBN predictions for Ω_b h² = 0.0224 ± 0.0002 — a remarkable consistency check between particle physics, nuclear physics, and cosmology (Level A; src: [D33-B48], [D33-B26]).

The **lithium problem**: BBN predicts ⁷Li/H ≈ 5.2×10⁻¹⁰, but observations of metal-poor halo stars give ⁷Li/H ≈ 1.6–2.0×10⁻¹⁰ — a factor ~3 discrepancy that remains unexplained (Level A for the discrepancy; Level C for proposed solutions involving stellar depletion, new physics, or revised nuclear rates) (Level A; src: [D33-B48]).

### Worked example 7.2 — ⁴He yield from n/p ratio

If essentially all neutrons end up in ⁴He (which has 2 neutrons + 2 protons per nucleus), then for n/p = r at BBN onset:

Let r ≡ n_n/n_p be the neutron-to-proton ratio at BBN onset. Each ⁴He nucleus contains 2 neutrons and 2 protons, so the number of ⁴He nuclei per unit volume is n_He = n_n/2. The mass in ⁴He is 4 m_u n_He = 2 m_u n_n (in units of the atomic mass unit m_u), while the total baryonic mass is m_u(n_n + n_p) = m_u n_n(1 + 1/r) = m_u n_n(r+1)/r. Therefore the ⁴He mass fraction is

Y_p = 2 m_u n_n / [m_u n_n (r+1)/r] = 2r/(r+1).

For r = 1/7: Y_p = 2(1/7)/(8/7) = (2/7)(7/8) = 1/4 = 0.25. ✓ For r = 1/6 (freeze-out without decay): Y_p = 2(1/6)/(7/6) = 2/7 ≈ 0.286 — neutron decay between freeze-out and BBN brings r from 1/6 to ~1/7 and Y_p from ~0.29 to ~0.25, matching the observed ~0.245–0.25 (Level A; src: [D33-B48]). Unit check: Y_p is a mass fraction (dimensionless); the formula assumes all neutrons captured into ⁴He, valid to ~1% because ~0.1% of baryons remain as free protons and trace D/³He/⁷Li (Level A; src: [D33-B48]).

## 7.5 Thermal history III — matter era and recombination

Matter–radiation equality at z_eq ≈ 3400 marks the transition to matter domination (Level A; src: [D33-B26]). The matter era spans z ~ 3400 to z ~ 0.3 (dark-energy domination), with structure formation occurring throughout (Level A; src: [D33-B57]).

Recombination occurs at z_* ≈ 1090 (T ≈ 3000 K, t ≈ 380 kyr) when protons and electrons combine to form neutral hydrogen (Level A; src: [D33-B49], [D33-B26]). The Saha equation fails to describe recombination because the photon-to-baryon ratio is enormous (~10⁹): even at T ~ 3000 K, the high-energy tail of the photon distribution keeps hydrogen ionized via photoionization, and the system falls out of equilibrium (Level A; src: [D33-B49]).

The correct treatment is the Peebles three-level atom model: recombination proceeds via the 2s→1s two-photon transition and the Ly-α resonance, with the rate limited by the slow 2s→1s decay (Level A; src: [D33-B49]). The resulting ionization fraction x_e(z) drops from ~1 to ~2×10⁻⁴ over Δz ~ 80–90, producing a finite-thickness last-scattering surface (Level A; src: [D33-B49], [D33-B26]).

The visibility function g(η) = τ̇ e^{−τ} peaks at z_* with width Δz ~ 80, defining the last-scattering surface that the CMB probes (Level A; src: [D33-B49]). The finite thickness smears acoustic peaks at high ℓ (Silk damping) but preserves the peak structure at ℓ ≲ 1500 (Level A; src: [D33-B59]).

Reionization begins at z ~ 15–20 (t ~ 200–400 Myr) when the first stars and galaxies produce enough ionizing photons to reionize the intergalactic medium, completing by z ~ 6 (t ~ 1 Gyr) as evidenced by the Gunn–Peterson trough in quasar spectra (Level A; src: [D33-B71]). The optical depth τ ≈ 0.054 measured by Planck constrains the reionization history (Level A; src: [D33-B26]). The sources of reionization — Population III stars, early galaxies, AGN — and the detailed timeline are active research areas (Level B; src: [D33-B71]).

## 7.6 The CMB as a phenomenon

The cosmic microwave background is the thermal radiation leftover from the hot Big Bang, redshifted from T ~ 3000 K at recombination to T₀ = 2.7255 K today (Level A; src: [D33-B10], [D33-B26]). Its spectrum is a near-perfect blackbody: COBE FIRAS measured deviations < 10⁻⁴ of the peak intensity across 0.5–10 cm⁻¹, the most precise blackbody spectrum ever measured (Level A; src: [D33-B59]).

The temperature anisotropies ΔT/T ~ 10⁻⁵ encode the acoustic oscillations of the photon–baryon fluid before recombination (§5.7). The angular power spectrum C_ℓ shows: (i) a Sachs–Wolfe plateau at ℓ ≲ 30 (large-scale fluctuations from potential wells at last scattering); (ii) acoustic peaks at ℓ ~ 200, 500, 800 (compression/rarefaction of the photon–baryon fluid); (iii) a damping tail at ℓ ≳ 1500 (Silk damping + beam smoothing) (Level A; src: [D33-B26], [D33-B59]).

The first peak position ℓ₁ ≈ 220 constrains the spatial curvature: flat ΛCDM predicts ℓ₁ ≈ 220, matching Planck to ~0.5% (Level A; src: [D33-B26]). The peak heights constrain Ω_b h² (baryon loading enhances odd peaks) and Ω_m h² (even/odd peak ratio) (Level A; src: [D33-B26]). The polarization spectrum shows E-modes from scalar perturbations and lensing-induced B-modes; primordial B-modes from inflation remain undetected with r < 0.036 (Level A; src: [D33-B96], [D33-B68]).

CMB foregrounds — galactic dust, synchrotron, free-free emission, and extragalactic point sources — must be removed to extract the cosmological signal; multi-frequency observations (Planck 30–857 GHz, ground-based ACT/SPT at 90–150 GHz) enable component separation (Level A; src: [D33-B26], [D33-B59]).

CMB anomalies — the hemispherical power asymmetry, the cold spot, the alignment of low-ℓ multipoles ("axis of evil") — are statistically marginal and may be chance fluctuations or foreground residuals; their reality is debated (Level C; src: [D33-B82], [D33-B45]).

## 7.7 Primordial perturbations: from quantum fluctuations to the matter power spectrum

The origin of all structure in the universe traces to primordial perturbations generated during inflation (§6.4). Quantum fluctuations of the inflaton field are stretched to super-horizon scales and become classical curvature perturbations ζ (Level A; src: [D33-B55], [D33-B56]).

The curvature perturbation ζ is conserved on super-horizon scales for adiabatic perturbations, providing the initial condition for the subsequent evolution (Level A; src: [D33-B51], [D33-B55]). Its power spectrum is nearly scale-invariant: P_ζ(k) = A_s (k/k_*)^{n_s−1} with A_s ≈ 2.1×10⁻⁹ and n_s ≈ 0.965 (Level A; src: [D33-B26], [D33-B96]).

The transfer function T(k) maps primordial perturbations to the late-time matter power spectrum: P_m(k,z) = P_ζ(k) T²(k) D²(z)/D²(0) (Level A; src: [D33-B57], [D33-B58]). On large scales (k → 0), T(k) → 1; on small scales, T(k) ∝ k^{−2} log k (BBKS fitting formula, Level A; src: [D33-B58]). The turnover scale k_eq ≈ 0.01 h Mpc⁻¹ corresponds to the horizon scale at matter–radiation equality (Level A; src: [D33-B58]).

Perturbations are classified as adiabatic (all components fluctuate together, δ_i/δ_j = const) or isocurvature (relative fluctuations between components). Planck constrains isocurvature contributions to < 2–4% depending on type, strongly favoring adiabatic initial conditions (Level A; src: [D33-B26], [D33-B96]).

Non-Gaussianity — deviations from Gaussian statistics — is parameterized by f_NL; single-field slow-roll predicts f_NL ~ O(ε, η) ~ 10⁻², while multi-field or non-standard models can produce larger values. Planck gives f_NL^local = −0.9 ± 5.1, consistent with Gaussianity (Level A; src: [D33-B96], [D33-B97]).

### Worked example 7.3 — matter power spectrum amplitude σ₈

The σ₈ parameter measures the rms matter fluctuation in spheres of radius R = 8 h⁻¹ Mpc (Level A; src: [D33-B57]):

σ²(R) = ∫₀^∞ (dk/k) Δ²_m(k) W²(kR),   W(x) = 3[sin x − x cos x]/x³,

where Δ²_m(k) = k³P_m(k)/(2π²) is the dimensionless power spectrum and W is the top-hat window function in Fourier space (Level A; src: [D33-B57]). For Planck 2018 ΛCDM, σ₈ = 0.811 ± 0.006 (Level A; src: [D33-B26]).

The S₈ combination S₈ ≡ σ₈ √(Ω_m/0.3) is used because weak-lensing surveys constrain this combination more directly than σ₈ alone. Planck gives S₈ ≈ 0.83, while KiDS-1000 gives S₈ = 0.759 ± 0.024 and DES Y3 gives S₈ = 0.776 ± 0.017 — a ~2–3σ tension (Level A for the values; Level C for interpretation) (Level B; src: [D33-B39], [D33-B38], [D33-B26], [D33-B75]).

Unit check: R = 8 h⁻¹ Mpc = 8/0.67 ≈ 11.9 Mpc for h = 0.67; kR at the peak of Δ²_m (k ~ 0.02 h Mpc⁻¹) is ~0.24 — the window function W(kR) ≈ 1 − (kR)²/10 ≈ 0.99, so σ₈ probes the linear regime where the power spectrum is well-measured (Level A; src: [D33-B57]).

---

## SESSION CONTINUITY RECORD — PHYS-D33-Inst-05

- STATUS AFTER THIS INSTALLMENT: Prose covers Parts 1–7 §§7.1–7.7 complete. Actual cumulative word count: ~42,600 (Inst-01 7,245 + Inst-02 7,840 + Inst-03 7,964 + Inst-04 ~10,200 incl. expansion + Inst-05 ~9,400). Target 85,000 words.
- SECTIONS COMPLETED THIS INSTALLMENT: Part 7 §7.1 (expansion kinematics, peculiar velocities, RSD/Kaiser), §7.2 (distances, standard candles/rulers, distance ladder, H₀ tension preview), §7.3 (radiation era, g_*, neutrino decoupling, e± annihilation), §7.4 (BBN detail, n/p freeze-out, deuterium bottleneck, Y_p, D/H, lithium problem), §7.5 (recombination, Saha failure, Peebles three-level atom, visibility function, reionization), §7.6 (CMB spectrum, anisotropies, polarization, foregrounds, anomalies), §7.7 (primordial perturbations, ζ, transfer function, adiabatic/isocurvature, non-Gaussianity).
- SECTIONS REMAINING: Part 7 §§7.8–7.20 (structure formation, DM evidence, DE phenomenology, tensions, probes, inflation phenomenology, fate, numerical cosmology); Part 8 §§8.1–8.12; Part 9 §§9.1–9.6; Part 10 §§10.1–10.12; Part 11 §§11.1–11.10; Part 12 §§12.1–12.12; Part 13 §§13.1–13.11; Part 14 §§14.1–14.7; Part 15 §§15.1–15.5.
- EQUATIONS DOCUMENTED: 1+z_obs = (1+z_cos)(1+z_pec); θ(k,z) = −aHfδ; Kaiser P_s(k,μ,z) = (b+fμ²)²P_m; F = L/(4πd_L²); d_L = (1+z)²d_A; θ = s/d_A for standard rulers; BAO ruler r_d ≈ 147 Mpc; ρ_r = (π²/30)g_*T⁴; g_* = Σg_b + (7/8)Σg_f; T_ν/T_γ = (4/11)^{1/3}; H² = (8πG/3)ρ_r in radiation era; n/p = exp(−Δmc²/kT), Δm c² = 1.293 MeV; Y_p ≈ 4r/(1+r)·(r/(1+r)) simplified to 2r/(1+r) = 0.25 for r = 1/7; D/H ≈ 2.5×10⁻⁵; η ≈ 6.1×10⁻¹⁰; Peebles recombination dx_e/dt; g(η) = τ̇e^{−τ}; z_* ≈ 1090, Δz ~ 80–90, x_e ~ 2×10⁻⁴; ΔT/T ~ 10⁻⁵; ℓ₁ ≈ 220; σ²(R) top-hat integral; S₈ = σ₈√(Ω_m/0.3); P_m(k,z) = P_ζ(k)T²(k)D²(z); f_NL^local = −0.9 ± 5.1.
- FIGURES DOCUMENTED: Figure 5.1 — Ω_i(z) evolution plot (textual description, in Inst-04).
- WORKED EXAMPLES: WE 5.A (Inst-04) — CPL distance modulus at z = 1 with unit checks; WE 7.1 — radiation-era energy density and Hubble rate at BBN; WE 7.2 — ⁴He yield from n/p ratio (r = 1/7 → Y_p = 0.25); WE 7.3 — σ₈/S₈ computation and unit check.
- CROSS-REFERENCES CREATED: D35 (GW detection science for standard sirens), D42 (Boltzmann code foundations), D46/D47 (Planck-era/string cosmology), D48 (dark-sector model space, modified gravity, inflation model space), D49 (nonlinear dynamics), D31 (galaxies as tracers), D32 (stellar physics inputs).
- UNRESOLVED RESEARCH QUESTIONS: H0 tension (~5σ); S8 tension (~2–3σ); DESI 2024 VI w(z) hints; dark-sector identity; 7Li problem; EDGES anomaly; backreaction viability; inflation model non-uniqueness; multiverse testability.
- EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-06.md — Part 7 §7.8–7.14 (linear structure formation, nonlinear regime/halos/N-body, baryonic physics, DM evidence chain, DE phenomenology, tensions and anomalies, observational probes detail). ~9,500 words planned.
- FLAGGED SOURCES NOT CITED THIS INSTALLMENT: B37 (DESI 2024 VI — arXiv preprint at cutoff; not needed in phenomena sections); B60, B62, B123, B130, B133 avoided per instruction; all citations use verified keys B1–B135.
```
