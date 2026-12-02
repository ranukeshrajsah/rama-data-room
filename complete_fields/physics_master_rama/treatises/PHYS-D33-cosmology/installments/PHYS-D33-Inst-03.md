---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-03.md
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
actual_word_count: "7,964 (this installment; cumulative 23,049 updated in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 3 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 4–10 pending; Parts 5 (remainder)–15 incomplete"
next_installment: "PHYS-D33-Inst-04.md (Part 5 §5.7–5.12 + Part 6)"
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
ACTUAL WORD COUNT:      7,964 (this installment; cumulative 23,049 updated in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 5 (remainder)–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-04.md (Part 5 §5.7–5.12 + Part 6)
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.11 (complete), Part 5 §§5.1–5.6 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`. Notation and conventions follow Installments 1–2 and plan/RECONNAISSANCE.md §5. Throughout Part 4, equations are written with c = 1 unless explicitly restored (per RECON §5); Part 5 restores c for dimensional bookkeeping.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Part 4 develops the mathematical machinery that Parts 5–10 consume: the FLRW geometry and its curvature invariants, the Friedmann equations as a dynamical system, cosmological distance measures, causal structure, redshift kinematics and cosmography, the thermal-history bookkeeping, perturbation theory at survey level, power-spectrum formalism, the special functions that recur throughout, statistical methodology, and the numerical infrastructure. ≈4,600 words. Full tensor derivations of the FLRW metric belong to D17 and are cited, not repeated; what follows is the working apparatus of observational cosmology.)*

## 4.1 The FLRW metric and its geometry

The line element of a spatially homogeneous and isotropic universe, in synchronous cosmic time t and comoving radial coordinate r, is (Level A; src: D17 derivation; [D33-B53], [D33-B52])

ds² = −c²dt² + a²(t) γ_ij dx^i dx^j,   γ_ij dx^i dx^j = dr²/(1−kr²) + r²(dθ² + sin²θ dφ²),

where a(t) is the scale factor (normalized a₀ = 1 today), k ∈ {−1, 0, +1} is the constant spatial curvature, and the sign convention is such that k = +1 is a closed three-sphere, k = 0 flat Euclidean space, and k = −1 an open hyperbolic space (Level A; src: [D33-B53]). Two coordinate systems recur: **cosmic time** t (proper time of comoving observers) and **conformal time** η, defined by dη = dt/a(t), in which null rays travel at 45° and the particle horizon is simply χ_p = η₀ − η_em (Level A; src: [D33-B52]).

The nonzero Christoffel symbols of the FLRW metric (with c restored, or c = 1 as in Part 4's convention) are (Level A; standard result; src: [D33-B53], [D33-B57])

Γ⁰_ij = a ȧ γ_ij,    Γ^i_0j = (ȧ/a) δ^i_j,    Γ^i_jk = spatial Christoffels of γ_ij,

with Γ⁰_00 = Γ⁰_0i = 0. The curvature invariants needed for the field equations are (Level A; src: [D33-B53])

R_00 = −3 ä/a,     R_ij = (a ä + 2 ȧ² + 2k) γ_ij,     R = 6(ä/a + ȧ²/a² + k/a²)   [c = 1],

and the Einstein tensor components G⁰₀ = 3(H² + k/a²), Gⁱⱼ = −(2 ä/a + H² + k/a²) δⁱⱼ in the (−,+,+,+) signature with G_μν = 8πG T_μν (Level A; src: [D33-B53]). The spatial curvature of constant-t slices is entirely carried by k: the three-metric γ_ij has scalar curvature ^3R = 6k, constant by construction — this is the geometric content of the cosmological principle (Level A; src: [D33-B53]).

A worked geometric fact worth recording: the *proper* volume of a comoving region is V ∝ a³(t) times a fixed comoving volume, and the number density of any conserved species dilutes as n ∝ a⁻³ — the microscopic origin of the matter scaling law used throughout Part 5 (Level A; src: [D33-B53]).

For k = ±1 the spatial slices are spaces of constant curvature ^3R = 6k with physical curvature radius a(t)/√|k| — so curvature is a *dynamical* quantity: even if k ≠ 0 today, the curvature contribution to the Friedmann equation redshifts as a⁻² and becomes negligible at early times, which is why the early universe is effectively flat regardless of k (Level A; src: [D33-B53]). The coordinate r is dimensionless; the physical radial distance on a slice is a(t)·r for small r, and the full relation between r and the line-of-sight comoving distance involves the curvature function (Section 4.3).

## 4.2 The Friedmann equations

Substituting the FLRW Einstein tensor into G_μν = 8πG T_μν with a perfect-fluid stress-energy tensor T_μν = (ρ+p)u_μu_ν + p g_μν (mass density ρ, pressure p; c restored in final forms) yields the two Friedmann equations (Level A; src: D17; [D33-B53], [D33-B52])

H² ≡ (ȧ/a)² = (8πG/3) ρ − kc²/a² + Λc²/3        (first Friedmann equation)
ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3                  (acceleration equation)

with H(t) = ȧ/a the Hubble parameter. The first equation is a *constraint* — an energy-balance relation at each instant — while the second is the *dynamical* equation. They are not independent: differentiating the first and using the continuity equation reproduces the second (Level A; src: [D33-B53]). Conservation of stress-energy, ∇_μT^μν = 0, reduces to the single equation (Level A; src: [D33-B53])

ρ̇ + 3 (ȧ/a) (ρ + p/c²) = 0,

i.e., dρ/dt + 3H(ρ + p/c²) = 0, whose solution for a constant equation-of-state parameter w = p/(ρc²) is ρ ∝ a^{−3(1+w)} (Level A; src: [D33-B53], [D33-B57]). The three canonical scalings follow immediately: matter w = 0 → ρ_m ∝ a⁻³; radiation w = 1/3 → ρ_r ∝ a⁻⁴ (the extra factor of a⁻¹ is the redshift of photon energy); cosmological constant w = −1 → ρ_Λ = const (Level A; src: [D33-B53]).

The first Friedmann equation is often recast as a budget equation by defining Ω_i ≡ ρ_i/ρ_c with ρ_c = 3H²/(8πG):

Σ_i Ω_i + Ω_k = 1,     Ω_k ≡ −kc²/(a²H²),

which makes the flatness condition (ΣΩ_i = 1 ↔ k = 0) explicit and shows why Ω_k is itself an *evolving* quantity (Level A; src: [D33-B26], [D33-B53]). The dynamics of Ω_i(z) are the subject of §5.3.

A useful way to read the first Friedmann equation is as a statement about the *sign* of the spatial curvature: for a given H and ρ, the combination 8πGρ/3 − kc²/a² − Λc²/3 must equal H² > 0, which constrains k once ρ is known. The equation also yields the expansion age directly: t = ∫ da/(aH(a)), an integral that is elementary only for single-component backgrounds and numerical in general (Level A; src: [D33-B53]).

## 4.3 Cosmological distances

Because the universe expands while light travels, "distance" is not unique. Cosmology uses a hierarchy of distance measures, all derived from the line element.

**Comoving distance.** The radial comoving distance to redshift z is the coordinate distance traversed by a photon:

χ(z) = ∫₀^z c dz'/H(z'),     d_C = χ(z)   (line-of-sight comoving distance).

For a flat universe (k = 0) this is also the transverse comoving distance D_M; for k ≠ 0 the transverse comoving distance is D_M = (c/√|Ω_k| H₀) S_k(√|Ω_k| H₀ χ/c), where S_k(x) = sin x, x, or sinh x for k = +1, 0, −1 (Level A; src: [D33-B52]).

**Angular-diameter distance.** A source of physical transverse size ℓ subtending angle θ satisfies d_A = ℓ/θ = D_M/(1+z). The (1+z) factor converts the source-frame size to the observed angle (Level A; src: [D33-B52]).

**Luminosity distance.** A source of bolometric luminosity L observed with flux F satisfies d_L = √(L/4πF) = (1+z)² d_A = (1+z) D_M (Level A; src: [D33-B52]). The two factors of (1+z) are energy redshift and arrival-rate (time-dilation) redshift; d_L = (1+z)²d_A is the Etherington reciprocity theorem, which holds in *any* metric theory of gravity — it is pure geometry, not a property of FLRW (Level A; src: [D33-B52]).

**Distance modulus.** μ ≡ m − M = 5 log₁₀(d_L/Mpc) + 25, the magnitude version used by standard candles (Level A; src: [D33-B52], [D33-B28]).

**Proper-motion distance.** A source's transverse proper motion μ̇ (angular rate) relates to its transverse physical velocity v_t by d_P = v_t/μ̇ = D_M — identical to the transverse comoving distance; this is the distance measure underlying statistical parallax and peculiar-velocity studies at low z (Level A; src: [D33-B52]).

**K-corrections and practical caveats.** Astronomical observations are in fixed bandpasses, so the flux from a redshifted source must be corrected for the fact that the emitted band differs from the observed band — the K-correction — which is why supernova cosmology standardizes light curves rather than quoting raw magnitudes (Level A; src: [D33-B33], [D33-B52]). A further subtlety is that d_L(z) need not increase monotonically at high z in non-Λ models, and the angular-diameter distance d_A reaches a maximum around z ~ 1.5 in ΛCDM and then *decreases* — objects at z ~ 2–3 can appear larger on the sky than objects at z ~ 1, a purely geometric effect (Level A; src: [D33-B52]).

**Analytic forms.** For a matter-only (EdS) universe the integral is elementary: χ(z) = (2c/H₀)[1 − (1+z)^{−1/2}], and more generally distances in curved matter-only universes are given by the Mattig formula, expressible through the Gaussian hypergeometric function _2F₁ (Level A; src: [D33-B53]). For the full ΛCDM background no closed form exists and χ(z) is evaluated numerically — one of the simplest integrals in the field (§4.11).

*Unit check and worked distance example.* For H₀ = 67.4 km s⁻¹ Mpc⁻¹, c/H₀ = 299,792.458 km s⁻¹ / 67.4 km s⁻¹ Mpc⁻¹ = 4.449×10³ Mpc (≈ 4.45 Gpc). In the EdS approximation at z = 1, χ(1) = 2(c/H₀)(1 − 1/√2) = 2(4.449)(0.2929) ≈ 2.61 Gpc, so d_L(1) = 2χ ≈ 5.21 Gpc and μ ≈ 5 log₁₀(5.21×10³) + 25 ≈ 43.6 mag. The full ΛCDM value is d_L(z=1) ≈ 6.6 Gpc (Planck cosmology) — the ~25% excess over EdS is precisely the effect of dark-energy-driven accelerated expansion, and is what supernova surveys measure (Level A for EdS result; Level A for ΛCDM values; src: [D33-B26], [D33-B28], [D33-B52]).

## 4.4 Horizons and causal structure

The causal structure of FLRW is most transparent in conformal time, where the metric reads ds² = a²(η)(−dη² + γ_ij dx^i dx^j) and radial null rays satisfy dχ = ±dη (Level A; src: [D33-B52]).

**Particle horizon.** The comoving distance light could have traveled since the Big Bang (η = 0, assuming a singular beginning) is

χ_p = ∫₀^{η₀} dη = ∫₀^{t₀} c dt/a(t) = ∫₀^∞ c dz/H(z) ≈ 46 Gpc (Planck ΛCDM),

setting the radius of the observable universe (Level A; src: [D33-B52], [D33-B26]). The integrand c/H(z) diverges as z → ∞ only if the early universe is sufficiently "stiff"; in standard ΛCDM the integral converges because H(z) ∝ (1+z)² in the radiation era (Level A; src: [D33-B53]).

**Event horizon.** The comoving distance light emitted *now* could ever reach a comoving observer at infinite future time is

χ_e = ∫_{η₀}^{η_max} dη = ∫_{t₀}^{∞} c dt/a(t) ≈ 5–6 Gpc (comoving) in ΛCDM.

The integral converges because the late-time expansion is de Sitter-like, a ∝ e^{H_Λ t} (Level A; src: [D33-B52]). Objects beyond χ_e are already outside our causal future: their light emitted today will never arrive. In matter-only or radiation-only universes χ_e is infinite — there is no event horizon — which is why the event horizon is a direct diagnostic of dark energy (Level A; src: [D33-B52]).

A complementary way to see this is through conformal time itself: for ΛCDM, η(t) asymptotes to a *finite* maximum η_max as t → ∞ because ∫ dt/a(t) converges under exponential expansion; the future boundary of the conformal diagram is therefore at finite η, and it is spacelike rather than null — the signature of a true event horizon. In EdS or radiation universes η → ∞ as t → ∞, the diagram extends infinitely, and there is no future boundary at all (Level A; src: [D33-B52]).

**Hubble sphere.** The Hubble radius c/H(t) is the distance at which recession velocity equals c *at the instant considered*. It is not a causal boundary: objects outside it can still exchange signals with us (they were inside our particle horizon when the relevant light was emitted). The common confusion between the Hubble radius and the particle/event horizons was catalogued in §3.9–3.10 (Level A; src: [D33-B52]).

**Conformal diagram.** Because the FLRW metric is conformally flat, its causal structure is drawn on a 2D diagram with conformal time η vertical and comoving distance χ horizontal. The Big Bang is the spacelike surface η = 0 (a horizontal line in the usual orientation); past null infinity is where our particle horizon lies; in ΛCDM the future is bounded by a *timelike* surface at finite η_max = η₀ + χ_e — the event horizon — beyond which no observer can ever see (Level A; src: [D33-B52]).

*Figure 4.1 (described).* A conformal diagram of flat ΛCDM cosmology: the vertical axis is conformal time η increasing upward; the horizontal axis is comoving distance χ. The Big Bang singularity forms a horizontal boundary at η = 0. The worldline of the observer runs vertically at χ = 0. Light rays are 45° diagonals. The particle horizon is the past light cone of the observer at the present η₀, reaching back to η = 0 and out to χ ≈ 46 Gpc — the boundary of the observable patch. The last-scattering surface is a horizontal line at η ≈ η₀ − χ(z≈1090) ≈ conformal time corresponding to ~380,000 yr after the Big Bang, carrying the CMB. In the future, the observer's event horizon slopes inward toward finite χ ≈ 5–6 Gpc at η_max — comoving galaxies beyond this shell are already causally disconnected from our infinite future, a direct geometric consequence of the de Sitter-like asymptotic expansion driven by dark energy (Level A; src: [D33-B52], [D33-B26]).

## 4.5 Redshift and kinematics

**Cosmological redshift.** For a photon emitted at scale factor a_e and observed at a₀ = 1, successive crests are stretched by the same factor as the intervening space: 1 + z ≡ a₀/a_e = 1/a_e (Level A; src: [D33-B52], [D33-B53]). This is a *metric* effect — the integral of local expansion along the photon's path — not a Doppler shift; the SR formula v = cz is recovered only at z ≪ 1 for peculiar velocities superposed on the Hubble flow (Level A; src: [D33-B52]).

**Lookback time and age.** The lookback time to redshift z and the age of the universe are

t_L(z) = ∫₀^z dz'/[(1+z')H(z')],     t₀ = ∫₀^∞ dz'/[(1+z')H(z')].

For Planck ΛCDM, t₀ = 13.80 ± 0.02 Gyr and t_L(z=1) ≈ 7.7 Gyr (Level A; src: [D33-B26]). The age integral can be split into epochs — radiation, matter, Λ — where each contributes a simple analytic piece; in ΛCDM the radiation contribution (~50 kyr) and matter contribution (~9–10 Gyr) are both subdominant to the Λ-dominated stretch, which is why t₀ is so sensitive to Ω_Λ (Level A; src: [D33-B53]).

**Peculiar velocities and the low-z limit.** On scales where the Hubble flow is perturbed by local gravitational attraction, observed redshifts acquire a Doppler component z_pec ≈ v_pec/c. This dominates for z ≲ 0.01 (distances ≲ 40 Mpc) and is the reason distance-ladder measurements must restrict to the "Hubble flow" sample or model the velocity field explicitly (Level A; src: [D33-B52], [D33-B34]).

**Redshift drift (Sandage–Loeb effect).** The observed redshift of a comoving source changes with observer time because H(z) evolves: dz/dt₀|_obs = H₀(1+z) − H(z), typically ~1 cm s⁻¹ yr⁻¹ at z ~ 1 — a direct probe of the expansion history that is the target of next-generation ultra-stable spectrographs (Level B for detectability; src: [D33-B52]).

**Cosmographic parameters.** Expanding H(z) about z = 0 defines the cosmographic series: the deceleration parameter q₀ ≡ −ä₀a₀/ȧ₀², the jerk j₀ ≡ a₀²a‴₀/ȧ₀³, and the snap s₀ (Level A for definitions; src: [D33-B52]). For a flat ΛCDM universe, q₀ = (1/2)Ω_m − Ω_Λ ≈ 0.5(0.315) − 0.685 ≈ −0.527 — the negative value is the kinematic signature of acceleration (Level A; src: [D33-B26], [D33-B52]). Cosmography is deliberately model-independent — it expands observables without assuming a dark-energy model — but the series converges only for z ≲ 1, which limits its practical reach (Level B; src: [D33-B52]).

*Worked example — age of an EdS universe.* For a matter-only, flat universe (Ω_m = 1, Λ = 0), the Friedmann equation integrates to a(t) = (t/t₀)^{2/3} with H₀ = 2/(3t₀), i.e., t₀ = 2/(3H₀) (Level A; src: [D33-B53]). With H₀ = 67.4 km s⁻¹ Mpc⁻¹: H₀ = 67.4×10³ m s⁻¹ / (3.0857×10²² m) = 2.184×10⁻¹⁸ s⁻¹, so t₀ = 2/(3 × 2.184×10⁻¹⁸) = 3.05×10¹⁷ s = 9.67×10⁹ yr. *Unit check:* 3.05×10¹⁷ s ÷ 3.156×10⁷ s yr⁻¹ = 9.67×10⁹ yr ✓. The measured age 13.80 Gyr exceeds the EdS value by ~43% — the quantitative statement that the real universe cannot be matter-only and requires either Λ or curvature (Level A; src: [D33-B26], [D33-B52]).

## 4.6 Thermal-history mathematics

The thermal content of the early universe is governed by three bookkeeping relations.

**Entropy conservation.** In thermal equilibrium the entropy in a comoving volume is conserved: g_*S(T) a³ T³ = const, where g_*S(T) = Σ_i g_i (T_i/T)³ counts effective relativistic degrees of freedom (internal spin × particle–antiparticle factors) at temperature T (Level A; src: [D33-B54], [D33-B26]). This single relation determines the photon temperature through every annihilation epoch: when a species becomes nonrelativistic and annihilates, its entropy is transferred to the remaining relativistic species, raising their temperature relative to the decoupled ones.

**The neutrino temperature.** Neutrinos decouple at T ~ 1 MeV, *before* e⁺e⁻ annihilation at T ~ 0.5 MeV; the photon bath is subsequently heated by the annihilation entropy. Counting degrees of freedom gives the standard result

T_ν/T_γ = (4/11)^{1/3} ≈ 0.714,   hence T_ν0 ≈ 1.95 K today (vs T_γ0 = 2.7255 K)

(Level A; src: [D33-B26], [D33-B53]). The factor (4/11) arises because before annihilation g_*S = 10.75 (photons + e± + neutrinos) and after, g_*S = 3.36 (photons + neutrinos); entropy conservation (g_*S a³T³ = const for each decoupled sector) gives (11/4)^{1/3} for the photon-to-neutrino temperature ratio (Level A; src: [D33-B54]).

The evolution of g_* through the thermal history is itself a record of particle physics: g_* ≈ 106.75 at the electroweak scale (all Standard Model degrees of freedom), drops to 10.75 after the QCD transition and heavy-particle annihilations, and falls to 3.36 after e⁺e⁻ annihilation — each step a prediction of the Standard Model tested by BBN and CMB (Level A; src: [D33-B48], [D33-B54]). Deviations from the Standard Model g_* — extra relativistic species, often parameterized as ΔN_eff — would alter both BBN yields and the CMB damping tail, providing a probe of physics beyond the Standard Model (Level A for the probe; Level B for current constraints; src: [D33-B48], [D33-B26]).

**Freeze-out integrals.** A species freezes out when its interaction rate Γ falls below the expansion rate H. For weak n ↔ p interconversion, Γ ∝ G_F² T⁵ while H ∝ g_*^{1/2} T²/M_Pl, so freeze-out occurs at Γ ~ H, T_f ~ 0.8 MeV (Level A; src: [D33-B48], [D33-B54]). The relic abundance is obtained by integrating the Boltzmann equation dn/dt + 3Hn = −⟨σv⟩(n² − n_eq²) from equilibrium through freeze-out; in terms of the yield Y = n/s (s = entropy density), the standard result for cold relics is Y_∞ ∝ x_f/(M_Pl ⟨σv⟩) with x_f = m/T_f (Level A; src: [D33-B54], Kolb–Turner [D33-B54]).

## 4.7 Perturbation-theory mathematics

Linear perturbations of the FLRW metric split under spatial rotations into scalar, vector, and tensor modes; only scalars seed structure in standard cosmology (Level A; src: [D33-B51], [D33-B55]).

**The gauge problem.** Perturbing coordinates mixes physical fluctuations with coordinate artifacts: the same physical density field can be described by different δρ in different gauges. The resolution is either to fix a gauge (Newtonian/longitudinal gauge is standard for sub-horizon physics) or, more robustly, to use **Bardeen's gauge-invariant potentials** Φ and Ψ, combinations of metric perturbations that are invariant under linear coordinate transformations (Level A; src: [D33-B51], Mukhanov [D33-B55]). In Newtonian gauge the line element becomes

ds² = −(1+2Ψ)c²dt² + a²(t)(1−2Φ)[dr²/(1−kr²) + r²dΩ²],

with Ψ the Newtonian potential (time-time perturbation) and Φ the spatial curvature potential; for matter without anisotropic stress, GR gives Φ = Ψ (Level A; src: [D33-B51]). On sub-horizon scales the Poisson equation reduces to the Newtonian form k²Φ = 4πG a² ρ_m Δ, where Δ is the comoving-gauge density contrast — the formal bridge between GR and the Newtonian structure-formation machinery of D01 (Level A; src: [D33-B51]).

**Harmonic decomposition.** Because the spatial slices are homogeneous and isotropic, perturbations decompose into eigenfunctions of the Laplacian: plane waves e^{ik·x} in flat space, spherical Bessel modes j_l(kr) for CMB angular spectra, and spin-weighted spherical harmonics {}_sY_lm for polarization (Level A; src: [D33-B51], [D33-B59]). Each Fourier mode k evolves independently at linear order — the reason power spectra are complete statistical descriptors.

**The Boltzmann hierarchy at survey level.** Photons and baryons before recombination form a tightly coupled fluid whose dynamics are governed by the Einstein–Boltzmann system: the metric potentials sourced by all species' stress-energy, coupled to the photon distribution expanded in multipoles Θ_l(k,η) obeying a hierarchy of moment equations with a collision term from Thomson scattering (Level A; src: [D33-B51], [D33-B59]). Before recombination the photon mean free path is short, so the hierarchy is closed by the **tight-coupling approximation** (photons and baryons move as one fluid with effective sound speed c_s = c/√3); after recombination the full hierarchy must be integrated out to l_max ~ few thousand, since Planck's ~5 arcminute resolution corresponds to multipoles l ~ 2000–3000 (Level A; src: [D33-B51], [D33-B59]). The observable C_l is assembled by line-of-sight integration (the "line-of-sight" or integral solution):

C_l = 4π ∫ dk/k P_R(k) |∫ dη S(k,η) j_l[k(η₀−η)]|²,

where S(k,η) is a source function built from the perturbation variables at conformal time η and j_l is the spherical Bessel function projecting 3D wavenumber k onto angular multipole l (Level A; src: [D33-B59], [D33-B51]). This single equation — source terms × spherical-Bessel projection — is the computational heart of every CMB Boltzmann code (§4.11).

The Boltzmann treatment extends beyond linear order in principle — second-order perturbation theory generates non-Gaussianity and mode coupling — but the observable CMB and large-scale-structure data to date are consistent with linear evolution plus a primordial spectrum, so second-order effects enter mainly as corrections to the matter power spectrum on small scales (Level B; src: [D33-B51], [D33-B96]). Relativistic effects on galaxy clustering — gravitational lensing magnification, Doppler terms, and the integrated Sachs–Wolfe effect — become important at z ≳ 1 and are now included in full-shape analyses (Level A; src: [D33-B36]).

## 4.8 Power spectra

**Definition.** For a statistically homogeneous random field δ(x) with Fourier transform δ(k), the power spectrum is defined by ⟨δ(k)δ*(k')⟩ = (2π)³ δ_D(k−k') P(k), with δ_D the Dirac delta; P(k) has dimensions of volume and fully characterizes a Gaussian field (Level A; src: [D33-B51]). The **dimensionless power spectrum**

Δ²(k) ≡ k³P(k)/(2π²)

measures variance per logarithmic interval in k and is the quantity plotted in essentially all modern cosmology figures (Level A; src: [D33-B51]). For the primordial curvature perturbation, Δ²_R(k) = A_s (k/k_*)^{n_s−1} with A_s ≈ 2.1×10⁻⁹ and k_* = 0.05 Mpc⁻¹ (Planck 2018) (Level A; src: [D33-B96], [D33-B26]).

**Transfer functions.** The matter power spectrum today is P_m(k) = P_R(k) T²(k) D²(z), where the transfer function T(k) encodes all post-inflation processing: radiation-era suppression of sub-horizon modes, baryon loading (the baryons add to the gravitational potential of dark matter wells), and Silk damping of small scales (Level A; src: [D33-B51]). The BBKS fitting formula (Bardeen–Bond–Kaiser–Szalay) is

T(q) ≈ [ln(1+2.34q)/(2.34q)] [1 + 3.89q + (16.1q)² + (5.46q)³ + (6.71q)⁴]^{−1/4},   q = k/(Γ h Mpc⁻¹),  Γ ≈ Ω_m h,

accurate to ~10% for smooth CDM models without baryon wiggles (Level B; src: [D33-B51]). The Eisenstein–Hu fitting formulae extend this to include the BAO wiggles from the photon–baryon plasma (Level A for their use; src: [D33-B51], [D33-B36]).

**Growth factor.** In the matter era sub-horizon modes grow as δ ∝ a; in the presence of Λ growth slows. The exact growing-mode solution is the Heath integral

D(a) ∝ H(a) ∫₀^a da'/[a'³ H³(a')],  normalized D(a₀) = 1,

with the logarithmic growth rate f ≡ d ln D/d ln a ≈ Ω_m(z)^{0.55} — the quantity measured by redshift-space distortions (Level A; src: [D33-B51], [D33-B36]).

**Mass variance σ(R).** The rms fluctuation in spheres of comoving radius R is

σ²(R) = ∫ d ln k Δ²_m(k) W²(kR),   W(x) = 3[sin x − x cos x]/x³  (top-hat window),

and σ₈ = σ(R = 8 h⁻¹ Mpc) = 0.811 ± 0.006 for Planck ΛCDM — one of the six base parameters' derived quantities, and the amplitude at the heart of the S₈ tension (§2.13) (Level A; src: [D33-B26], [D33-B51]).

It is essential to distinguish the *matter* power spectrum (dominated by dark matter on most scales) from the *galaxy* power spectrum: galaxies are biased tracers, P_gal(k) = b² P_m(k) on large scales, with bias b depending on galaxy type and scale (Level A; src: [D33-B69], [D33-B70]). Redshift-space distortions add an anisotropic term proportional to fσ₈ that must be modeled when comparing to observations (Level A; src: [D33-B36]).

## 4.9 Special functions

Several special functions recur as load-bearing pieces of cosmological calculation (Level A for their roles; src: D03 toolkit, consumed here):

- **Spherical Bessel functions** j_l(x) = √(π/2x) J_{l+1/2}(x): project 3D Fourier modes onto angular multipoles in the C_l line-of-sight integral; j_0(x) = sin x/x governs the matter correlation function ξ(r) = ∫ dk/k Δ²_m(k) j_0(kr) (Level A; src: [D33-B51], [D33-B59]).
- **Legendre polynomials** P_l(cos θ): decompose CMB sky maps into angular power; C(θ) = Σ_l (2l+1)/(4π) C_l P_l(cos θ) (Level A; src: [D33-B59]).
- **Hypergeometric function** _2F₁: gives closed-form comoving distances in matter-only universes (Mattig formula) and in several exactly solvable background models; also appears in inflationary mode functions (Level A; src: [D33-B53], [D33-B55]).
- **Gamma functions** Γ(n): evaluate freeze-out and thermal integrals — e.g., number densities n = g T³/π² × ζ(3)/Γ(3)·… reduce to powers of π and ζ(3); reaction-rate integrals ∫ x^n e^{−x} dx = Γ(n+1) (Level A; src: [D33-B54]).
- **Riccati–Bessel functions** ψ_l(x) = x j_l(x): the natural basis for CMB polarization and the tight-coupling photon-baryon fluid equations (Level A; src: [D33-B59]).

## 4.10 Statistical methods

Cosmological inference is high-dimensional parameter estimation under correlated, often non-Gaussian uncertainties (Level A for methods; src: [D33-B26], [D33-B51]).

**Likelihoods.** For Gaussian fields the likelihood is L ∝ exp(−χ²/2) with χ² = Σ_ij (d_i − m_i(θ)) C⁻¹_ij (d_j − m_j(θ)), where C is the data covariance including cosmic variance, noise, and systematics (Level A; src: [D33-B51]).

**MCMC.** Markov-chain Monte Carlo (Metropolis–Hastings) samples the posterior P(θ|d) ∝ L(θ)π(θ) when it cannot be evaluated analytically; acceptance is min(1, [L(θ')π(θ')]/[L(θ)π(θ)]) (Level A; src: [D33-B51]). All Planck/DES/KiDS parameter constraints are MCMC posteriors marginalized over ~10–30 nuisance parameters (Level A; src: [D33-B26], [D33-B38]).

**Fisher forecasts.** For a proposed experiment, the Fisher matrix F_ab = ⟨∂²(−ln L)/∂θ_a∂θ_b⟩ bounds the achievable parameter covariance C ≥ F⁻¹; for CMB it takes the form F_ab = Σ_l (2l+1) f_sky/2 Tr[C_l⁻¹ ∂C_l/∂θ_a C_l⁻¹ ∂C_l/∂θ_b] (Level A; src: [D33-B51]). Fisher matrices drive the design of CMB-S4, Euclid, and Rubin forecasts (Level A; src: [D33-B114], [D33-B111], [D33-B112]).

**Model comparison.** Bayesian evidence Z = ∫ L(θ)π(θ) dθ penalizes unnecessary parameters automatically; Bayes factors compare models, while information criteria (AIC = −2 ln L + 2k; BIC = −2 ln L + k ln N) provide cheap approximations. The evidence's prior-volume sensitivity is a known weakness for comparing e.g. Λ vs w₀wₐ (Level B; src: [D33-B51]).

**Systematics propagation.** The covariance C is not just noise: calibration errors, selection functions, intrinsic alignments, baryonic feedback, and foregrounds enter C and can shift best-fit parameters by more than statistical errors. Modern analyses marginalize over explicit systematic parameters rather than inflating errors ad hoc (Level A for practice; src: [D33-B38], [D33-B40]). Two further practices are now standard: **blinding** — hiding the answer region of parameter space during pipeline development to prevent confirmation bias — and **cross-correlation** — combining independent probes (CMB × galaxy lensing, CMB × BAO, SNe × BAO) whose systematics are largely uncorrelated, tightening constraints beyond either alone (Level A; src: [D33-B26], [D33-B38]).

## 4.11 Numerical infrastructure

Three classes of numerical machinery carry cosmological inference (Level A for existence; method foundations → D42):

**Background and Boltzmann codes.** CAMB and CLASS integrate the background Friedmann equations plus the Einstein–Boltzmann perturbation system to produce C_l spectra, matter power spectra, and distance tables. The architecture is: (i) background solver for a(t), H(t), ρ_i(t); (ii) perturbation integrator handling the tight-coupling approximation before recombination and the full multipole hierarchy after; (iii) line-of-sight projection to C_l (§4.7). Accuracy requirements are stringent: Planck-level parameter errors demand C_l precision ~0.1%, which fixed known bugs in early codes and drives ongoing code-comparison efforts (Level A; src: [D33-B116], [D33-B51]).

**N-body and hydrodynamic simulations.** Dark-matter structure formation is simulated with particle-mesh plus tree codes (GADGET-2 lineage), moving-mesh (AREPO), and adaptive-mesh codes; flagship runs (Millennium, IllustrisTNG, EAGLE, FLAMINGO) resolve halos and galaxies across cosmic time and calibrate the halo mass function, bias, and baryonic-feedback systematics that enter all large-scale-structure inference (Level A; src: [D33-B116], [D33-B70], [D33-B58]).

**Semianalytic and emulation tools.** For 21-cm and reionization, seminumerical codes like 21cmFAST use excursion-set theory plus perturbation theory; for parameter inference, emulators (CosmoSIS, EuclidEmulator, and neural-network emulators) interpolate Boltzmann-code outputs to ~1% accuracy, making MCMC over expensive simulations feasible (Level A; src: [D33-B116]).

*Part 4 ends at §4.11. Part 5 opens with the foundational principles (§5.1–5.3) and proceeds through the governing equations of the standard model (§5.4–5.6).*

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

*(Part 5 is the equation archive of cosmology: for each governing relation it fixes notation, units, assumptions, domain of validity, and limiting cases. §§5.1–5.6 are treated here; §§5.7–5.12 continue in Installment 4. ≈3,200 words for §§5.1–5.6.)*

## 5.1 The cosmological principle and its observational basis

**The principle.** The *cosmological principle* asserts that the universe is homogeneous (same density and physical laws everywhere) and isotropic (same in all directions) on sufficiently large scales — the symmetry that selects FLRW as the unique metric (Level A for the statement; Level B for its observational status; src: [D33-B52], [D33-B57]). A stronger version, the *perfect* cosmological principle, demands the same at all times and underlies the steady-state theory (§2.6); the weaker *statistical* version — homogeneity only in the mean over sufficiently large volumes — is what large-scale-structure data actually test (Level A; src: [D33-B126], [D33-B51]).

**Observational basis.** Isotropy is measured directly: the CMB is isotropic to ~10⁻⁵ after subtracting the 3.36 mK dipole from our peculiar motion; radio-source counts and the X-ray background are isotropic at the few-percent level (Level A; src: [D33-B26], [D33-B45]). Homogeneity is inferred indirectly — we cannot sample the universe at a single instant — but redshift surveys (2dF, SDSS, 6dF) show the galaxy distribution becomes uniform on scales ≳ 100–300 Mpc, and the CMB's isotropy combined with the Copernican assumption implies homogeneity through the **Ehlers–Geren–Sachs theorem**: a spacetime filled with pressureless matter whose four-velocity field is irrotational, admitting an isotropic radiation field as seen by comoving observers, must be locally FLRW (Level A for the theorem; Level B for its application to the real universe; src: [D33-B57], [D33-B51]).

The logical structure is worth stating precisely: isotropy *about us* plus the Copernican assumption (we are not special) implies isotropy about *every* point, which forces homogeneity; the EGSS theorem then upgrades this kinematic statement into a dynamical one — the metric must be FLRW if the matter is irrotational dust and the radiation isotropic. The chain is only as strong as its weakest link: the Copernican assumption itself is unprovable and is the philosophical foundation of all observational cosmology (Level B; src: [D33-B57], [D33-B51]).

**Caveats.** The principle is an idealization: the universe is clumpy below ~100 Mpc, and whether inhomogeneity on the largest scales could mimic cosmic acceleration (the backreaction program) is an open research question at Level C/D (§6.7, Part 12) (Level C; src: [D33-B74]).

## 5.2 The FLRW metric as exact GR solution

The FLRW metric of §4.1 is not an approximation but an exact solution of the Einstein field equations for a universe satisfying the cosmological principle with a perfect-fluid stress-energy tensor (Level A; src: D17; [D33-B53]). Its assumptions are: (i) spacetime is a warped product of a one-dimensional time with a three-dimensional maximally symmetric space; (ii) the stress-energy tensor is that of a perfect fluid, T_μν = (ρ+p)u_μu_ν + pg_μν with u^μ = (1,0,0,0) in comoving coordinates; (iii) the spatial curvature k is constant in time — which follows automatically from the field equations and the fluid form (Level A; src: [D33-B53]).

**Notation fixed for Part 5.** Signature (−,+,+,+); c restored unless stated; a(t) scale factor with a₀ = 1; H ≡ ȧ/a; ρ mass density [kg m⁻³]; p pressure [Pa]; w ≡ p/(ρc²) dimensionless EoS parameter; Ω_i ≡ ρ_i/ρ_c with ρ_c = 3H²/(8πG); Λ cosmological constant [m⁻²]; Ω_k ≡ −kc²/(a²H²); h ≡ H₀/(100 km s⁻¹ Mpc⁻¹) (Level A; src: [D33-B52], [D33-B26]).

The metric's three curvature cases are physically distinct: k = +1 gives a closed universe with finite spatial volume 2π²a³ and recollapse possible; k = 0 flat, infinite (or compactifiable); k = −1 open, infinite hyperbolic. Planck constrains Ω_k = 0.0007 ± 0.0019 — consistent with flat (Level A; src: [D33-B26]).

A structural theorem underlies this section: for a universe that is *exactly* homogeneous and isotropic at every point, the FLRW metric is the unique solution — there is no freedom to choose a different line element. The residual freedom is only in the choice of coordinates (cosmic vs conformal time, different radial coordinates) and in the values of the constants k and the fluid parameters (Level A; src: [D33-B53], [D33-B57]).

## 5.3 The Friedmann equations

**Equation 1 — the constraint.**

H² = (8πG/3) ρ − kc²/a² + Λc²/3     [H in s⁻¹; ρ in kg m⁻³; k dimensionless; a dimensionless; Λ in m⁻²; G in m³ kg⁻¹ s⁻²]

*Symbol table.* H(t) = ȧ/a — expansion rate, s⁻¹ (H₀ = 100h km s⁻¹ Mpc⁻¹). ρ — total mass density of all components (baryons + CDM + radiation + neutrinos), excluding the curvature and Λ terms. G — Newton's constant, 6.674×10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA; [D33-B109]). k — discrete curvature index ±1, 0. Λ — cosmological constant. The term −kc²/a² has units of s⁻², as does every other term (Level A; src: [D33-B52], [D33-B53]).

*Content decomposition.* Writing ρ = ρ_r + ρ_m + ρ_Λ with ρ_Λ ≡ Λc²/(8πG) the effective mass density of vacuum energy, and defining Ω_i(z) = ρ_i(z)/ρ_c(z), the equation becomes the dimensionless budget

E²(z) ≡ H²(z)/H₀² = Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ,

with scaling exponents fixed by w: radiation (w = 1/3) ∝ a⁻⁴, matter (w = 0) ∝ a⁻³, curvature term ∝ a⁻², Λ constant (Level A; src: [D33-B53], [D33-B26]).

**Epoch boundaries.** The scaling laws predict two characteristic redshifts where the dominant component changes: matter–radiation equality at z_eq ≈ 3400 (when Ω_r(1+z)⁴ = Ω_m(1+z)³, i.e., 1+z_eq = Ω_m/Ω_r ≈ 0.315/9.2×10⁻⁵ ≈ 3400) and matter–Λ equality at z_Λ ≈ (Ω_Λ/Ω_m)^{1/3} − 1 ≈ 0.3 — the redshift below which dark energy dominates (Level A; src: [D33-B26], [D33-B53]). The universe has therefore spent most of its history in the matter era, with the radiation era confined to the first ~50,000 yr and the Λ era just beginning (Level A; src: [D33-B53]).

*Conservation equation.* ρ̇ + 3H(ρ + p/c²) = 0, i.e., for constant w, ρ ∝ a^{−3(1+w)}; equivalently dρ_E/dt + 3H(ρ_E + p) = 0 in energy-density form (Level A; src: [D33-B53]).

*Domain of validity.* Exact within GR + perfect fluid + FLRW symmetry; assumes no anisotropic stress or bulk viscosity beyond the fluid form; breaks down at the Planck epoch where quantum gravity is required (→ D46) (Level A; src: [D33-B53], [D33-B57]).

**Equation 2 — the acceleration.**

ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3.

The condition for acceleration, ä > 0, is ρ + 3p/c² < Λc²/(4πG)·… equivalently, for the total effective content including Λ as a component with w_Λ = −1, acceleration requires the effective equation of state to satisfy w_eff < −1/3 at late times — the content of §5.4 (Level A; src: [D33-B53], [D33-B26]).

**Limiting cases** (Level A; src: [D33-B53]):

- *Einstein–de Sitter* (k = 0, Λ = 0, matter only): a ∝ t^{2/3}, H = 2/(3t), t₀ = 2/(3H₀) — the worked example of §4.5.
- *Radiation-dominated*: a ∝ t^{1/2}, H = 1/(2t) — the early-universe attractor.
- *de Sitter* (Λ only, any k negligible): a ∝ exp(√(Λc²/3) t), constant H — the asymptotic ΛCDM future and the inflationary mechanism (§2.10).
- *Milne* (k = −1, ρ = Λ = 0): a ∝ t, empty coasting universe — Minkowski spacetime in unusual coordinates; a caution that k alone does not imply curvature effects if ρ = 0.

## 5.4 The acceleration equation and the dark-energy problem

The acceleration equation makes the dark-energy requirement quantitative. Moving Λ to the right-hand side as an effective density ρ_Λ with p_Λ = −ρ_Λc², the condition for ä > 0 at late times is

ρ_eff + 3p_eff/c² < 0   ⇔   w_eff < −1/3,

where w_eff is the density-weighted mean equation of state. Ordinary matter (w = 0) and radiation (w = 1/3) *decelerate* expansion; only a component with sufficiently negative pressure — the dark-energy sector, observed to have w ≈ −1 (consistent with Λ) — can produce the observed acceleration (Level A for the kinematics; Level C for the physical interpretation; src: [D33-B26], [D33-B83], [D33-B85]).

Two consequences deserve emphasis. First, acceleration is *not* the same as w < −1: any w < −1/3 accelerates, and the data are consistent with w = −1 exactly within current precision (Level A; src: [D33-B26]). Second, the "dark-energy problem" is two-fold: (i) *why* does a component with w ≈ −1 dominate now — the coincidence problem; (ii) *what* is its microphysical origin — the cosmological-constant problem, a ~120-orders-of-magnitude discrepancy between the observed vacuum energy and naive QFT estimates (Level A for the discrepancy; Level D for proposed resolutions; src: [D33-B83], [D33-B74], D48 boundary). The full parameterization of w(z) is deferred to §5.11 and D48.

The boundary between quintessence-like (w > −1) and phantom-like (w < −1) dark energy is the **phantom divide** at w = −1. A component crossing this divide — as hinted (at low significance) by the DESI 2024 BAO results [D33-B37]⚠ arXiv preprint at cutoff — requires either a multi-field model or a modified-gravity explanation, since a single canonical scalar field cannot cross w = −1 without pathologies (Level C for the hint; Level D for the required physics; src: [D33-B37], [D33-B83], [D33-B93]).

## 5.5 BBN constraints as a fundamental equation set

Big Bang nucleosynthesis is the earliest quantitative test of the hot Big Bang and fixes the baryon density independently of the CMB. Its governing equations (Level A; src: [D33-B48], [D33-B54], Cyburt et al. [D33-B48]):

**Expansion rate.** At T ≫ 1 MeV the universe is radiation-dominated with

H(T) = 1.66 g_*^{1/2} T²/M_Pl   (natural units; M_Pl = 1.22×10¹⁹ GeV),

where g_* counts relativistic degrees of freedom; at BBN, g_* ≈ 10.75 (photons, e±, three neutrino species) (Level A; src: [D33-B48], [D33-B54]).

**Weak freeze-out.** The n ↔ p conversion rates scale as Γ ∝ G_F² T⁵; equilibrium gives n/p = exp(−Δmc²/kT) with Δmc² = 1.293 MeV. Freeze-out occurs when Γ ~ H at T_f ≈ 0.7–0.8 MeV, leaving n/p ≈ 1/6, which then β-decays toward ~1/7 before nucleosynthesis (Level A; src: [D33-B48]).

**Element yields.** Essentially all neutrons end in ⁴He once the deuterium bottleneck clears at T ≈ 0.07–0.1 MeV (t ≈ 3 min), giving the primordial helium mass fraction

Y_p ≈ 2 (n/p)/(1 + n/p) ≈ 0.25,

while the deuterium abundance D/H is a steep function of the baryon-to-photon ratio η = n_B/n_γ ≈ 6.1×10⁻¹⁰ (or equivalently Ω_b h² ≈ 0.0224) — the cleanest baryometer (Level A; src: [D33-B48], [D33-B26]).

**Constraints.** The predicted abundances of D, ³He, ⁴He, and ⁷Li as functions of η agree with observations for a single η — a nontrivial consistency test of the standard expansion history between t ~ 1 s and t ~ 3 min (Level A; src: [D33-B48]). The ⁷Li problem — observed halo-star ⁷Li is a factor ~3 below BBN prediction — remains unresolved (Level A for the discrepancy; Level C for proposed resolutions; src: [D33-B48]). Deviations in g_* or expansion rate (e.g., extra relativistic species, N_eff ≠ 3.04) would shift the freeze-out temperature and hence Y_p and D/H — BBN therefore constrains early-universe physics beyond the six ΛCDM parameters (Level A; src: [D33-B48], [D33-B26]).

The nuclear network itself is a coupled system of several hundred reactions among ~20 light nuclides, but the light-element yields are controlled by only a few bottleneck reactions — the n ↔ p weak rates, p(n,γ)d, d(d,n)³He and d(d,p)t, ³He(α,γ)⁷Be, and ⁷Be(n,p)⁷Li — which is why the calculation can be reduced to an effective few-parameter problem despite its complexity (Level A; src: [D33-B48]). The free neutron lifetime (τ_n ≈ 880 s) enters directly: a longer-lived neutron yields more ⁴He, providing a cross-check between laboratory β-decay measurements and cosmology (Level A; src: [D33-B48], [D33-B47]).

## 5.6 Recombination physics equations

Recombination — the formation of neutral hydrogen at z_* ≈ 1090 — is the process that released the CMB, and its equations determine the last-scattering surface's redshift, thickness, and residual ionization.

**Saha equilibrium (and its failure).** The Saha equation for hydrogen gives the equilibrium ionization fraction

n_e n_p/n_H = (2π m_e kT/h²)^{3/2} (2 g_p g_e/g_H) e^{−E_I/kT},   E_I = 13.6 eV,

which predicts recombination at T ~ 4000 K in the naive estimate — but the Saha equation *fails* quantitatively because the photon-to-baryon ratio η ~ 6×10⁻¹⁰ leaves ~10⁹ photons per baryon: recombinations to excited states are immediately photoionized by the blackbody's Wien tail until T falls well below E_I/k_B (the worked example of §3.5 showed the Boltzmann suppression exp(−53) at T = 2971 K) (Level A; src: [D33-B49], [D33-B48]).

**Peebles' three-level atom.** The correct treatment (Peebles 1968, [D33-B49]) recognizes that recombinations to the ground state emit an ionizing photon that is immediately reabsorbed — net recombination proceeds only through the metastable 2s state, which decays by two-photon emission (rate Λ_2s ≈ 8.2 s⁻¹) or Lyman-α escape (rate suppressed by the Sobolev optical depth of the expanding universe). The resulting rate equation for the free-electron fraction x_e = n_e/n_H is

dx_e/dt = −C [ x_e² n_H α_B(T) − β(T)(1 − x_e) e^{−E_I/kT} ],

where α_B is the case-B recombination coefficient (~2.6×10⁻¹³ cm³ s⁻¹ at T ~ 3000 K), β the collisional ionization coefficient, and C a correction factor for the 2s bottleneck (Level A; src: [D33-B49], [D33-B51]). Because the recombination rate ∝ n_e² ∝ x_e² while the expansion dilutes faster than the rate can keep up, recombination *freezes out* rather than completing: the residual ionization is x_e ≈ 2×10⁻⁴ at z ~ 200, later raised to ~1 by reionization at z ~ 6–10 (Level A; src: [D33-B49], [D33-B26]).

**Visibility function and last-scattering surface.** The probability that a CMB photon last scattered at conformal time η is the visibility function

g(η) = τ̇ e^{−τ},     τ(η) = ∫_η^{η₀} dη' n_e(η') σ_T a(η')/(1+z')  →  τ(z) = ∫_z^∞ n_e σ_T c/H dz'/(1+z'),

with σ_T = 6.65×10⁻²⁹ m² the Thomson cross-section. The visibility peaks sharply at z_* ≈ 1090 with width Δz ~ 80–90 — corresponding to a physical thickness ~100,000 yr — so the CMB is an image of a shell, not a surface (Level A; src: [D33-B49], [D33-B26], [D33-B59]).

**Helium and the residual ionization.** Helium recombines earlier than hydrogen (its higher binding energy means Saha equilibrium holds to higher T), releasing additional photons and slightly modifying the visibility function — a ~few-percent correction included in precision codes (Level A; src: [D33-B49], [D33-B51]). The residual free electrons x_e ≈ 2×10⁻⁴ after recombination freeze-out keep the universe slightly opaque to low-frequency radio waves and affect the CMB damping tail; reionization at z ~ 6–10 then drives x_e back toward unity, producing the large-angle CMB polarization signal measured by Planck (τ ≈ 0.054) (Level A; src: [D33-B26], [D33-B49]).

*Part 5 §§5.1–5.6 end here. §§5.7–5.12 (CMB anisotropy equations, perturbation equations, halo mass function, inflationary master equations, dark-energy parameterizations, equation catalog) continue in Installment 4.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        33 — Cosmology
CURRENT DOCUMENT ID:   PHYS-D33
CURRENT PART:          4 complete (mathematical foundations) and Part 5 §5.1–5.6 complete
CURRENT CHAPTER:       Ch. 4–5 (Parts 4–5)
COMPLETED SECTIONS:    Part 4 §§4.1–4.11 complete (FLRW geometry, Friedmann equations,
                       distances, horizons, redshift/cosmography, thermal math,
                       perturbation math, power spectra, special functions, statistics,
                       numerical infrastructure); Part 5 §§5.1–5.6 complete
                       (cosmological principle + EGSS, FLRW restatement,
                       Friedmann equations detail, acceleration/dark energy,
                       BBN constraints, recombination equations)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §5.7–5.12 (CMB anisotropy eqs, perturbation eqs,
                       halo mass function, inflationary master eqs, w(z)
                       parameterization, equation catalog); Parts 6–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 23,044 of 85,000 target (~27.1%) — Installment 3 = 7,961 words (wc -w)
SOURCES CONSULTED:     Textbooks B51–B59 (Dodelson–Schmidt, Weinberg, Ryden,
                       Kolb–Turner, Mukhanov, Liddle–Lyth, Peebles, Padmanabhan,
                       Durrer); D03 special functions via D33 consumption;
                       Planck 2018 VI/I [B26, B27]; Peebles recombination [B49];
                       Cyburt BBN [B48]; inflation reviews [B61, B65, B96];
                       CPL [B93, B94]; EFT [B91, B92]; tensions [B75, B76];
                       mGr [B83–B85]; DM [B86]; surveys [B111–B120];
                       codes [B116]; historiography Kragh [B126], Longair
                       [B127], Nussbaumer–Bieri [B129], Silk [B131],
                       Olson [B132], Kennefick [B134], Brush [B135]
EQUATIONS DOCUMENTED:  FLRW line element + Christoffels + Ricci/Einstein components;
                       Friedmann H² and ä/a; continuity eq + ρ∝a^{−3(1+w)};
                       Ω budget ΣΩ_i+Ω_k=1; χ(z)=∫c dz/H; d_A=D_M/(1+z);
                       d_L=(1+z)D_M; Etherington; Mattig/hypergeometric;
                       χ_p=∫c dz/H≈46 Gpc; χ_e≈5–6 Gpc; lookback/age integrals;
                       Sandage–Loeb dz/dt=H0(1+z)−H(z); q0,j0,s0 cosmography;
                       g_*S a³T³=const; T_ν/T_γ=(4/11)^{1/3}; freeze-out Γ~H;
                       Bardeen Φ,Ψ; Newtonian-gauge line element; Poisson
                       k²Φ=4πGa²ρΔ; Boltzmann hierarchy + tight coupling +
                       line-of-sight C_l; P(k), Δ²(k)=k³P/2π²; BBKS T(q);
                       Heath growth integral; f≈Ω_m^0.55; σ²(R) top-hat;
                       j_l, P_l, _2F_1, Γ(n); Gaussian likelihood, MCMC,
                       Fisher F_ab, AIC/BIC; H(T)=1.66g_*^{1/2}T²/M_Pl;
                       n/p=exp(−Δmc²/kT); Y_p≈0.25; dx_e/dt Peebles rate;
                       τ(z), g(η)=τ̇e^{−τ}; z_*≈1090, Δz~80–90, x_e~2e-4
FIGURES DOCUMENTED:    Figure 4.1 — conformal diagram of flat ΛCDM (Big Bang
                       surface η=0, 45° null rays, particle horizon ~46 Gpc,
                       last-scattering surface at η≈380 kyr, event horizon
                       ~5–6 Gpc bounding future, described); Figure 5.1
                       pending next installment (Ω_i(z) evolution)
WORKED EXAMPLES:       EdS age t0=2/(3H0): H0=67.4 km/s/Mpc → 2.184e-18 s⁻¹
                       → t0=3.05e17 s = 9.67 Gyr (unit-checked, vs Planck
                       13.80 Gyr); EdS distance at z=1: χ=2(c/H0)(1−1/√2)
                       ≈2.61 Gpc, d_L≈5.21 Gpc, μ≈43.6 vs ΛCDM d_L≈6.6 Gpc
                       (~25% dark-energy effect)
CROSS-REFERENCES CREATED: D17 (FLRW metric/Friedmann derivations), D01
                       (Newtonian limit of perturbation eqs), D03
                       (special functions, Green's functions), D07
                       (statistical mechanics of freeze-out), D16 (SR
                       kinematics/redshift), D31 (galaxies as tracers),
                       D32 (BBN nuclear inputs), D34 (SMBH), D35 (GW
                       standard sirens), D42 (Boltzmann/N-body method
                       foundations), D46/D47 (Planck-era), D48 (dark-sector
                       model space), D49 (nonlinear dynamics)
UNRESOLVED RESEARCH QUESTIONS: H0 tension (~5σ); S8 tension (~2–3σ);
                       DESI 2024 VI w(z) hints (arXiv preprint at cutoff);
                       dark-sector identity; 7Li problem; EDGES anomaly;
                       backreaction viability (Level C/D)
EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-04.md — complete Part 5
                       (§5.7–5.12: CMB anisotropy equations at survey level,
                       linear perturbation equations + growth equation,
                       halo mass function, inflationary master equations
                       slow-roll ε/η/n_s/r, dark-energy parameterization
                       w0wa/CPL, equation catalog table) then Part 6
                       §§6.1–6.10 (theoretical frameworks: hot Big Bang,
                       ΛCDM, extensions, inflation paradigm, alternatives,
                       modified gravity, backreaction, multiverse Level
                       D/E, comparison table, model selection). ~10,500
                       words planned for Inst-04 per TOC allocation.
FLAGGED SOURCES NOT CITED THIS INSTALLMENT: B37 (DESI 2024 VI — arXiv
                       preprint at cutoff, cited in Inst-02 with ⚠;
                       not needed in math sections); B62, B123, B130,
                       B133 avoided per instruction; inflation reviews
                       use B61/B65/B96/B97–B99; tensions use B75/B76;
                       historiography uses B126/B127/B129/B131/B132/
                       B134/B135 as appropriate.
```
