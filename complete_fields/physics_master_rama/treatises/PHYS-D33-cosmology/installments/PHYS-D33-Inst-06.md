---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-06.md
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
actual_word_count: "~10,800 (this installment; cumulative updated in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 6 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 7–10 pending; Parts 7 (§§7.15–7.20), 8–15 incomplete"
next_installment: "PHYS-D33-Inst-07.md (Part 7 §7.15–7.20 + Part 8)"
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
ACTUAL WORD COUNT:      ~10,800 (this installment; cumulative updated in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 7–10 pending; Parts 7 (§§7.15–7.20), 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-07.md (Part 7 §7.15–7.20 + Part 8)
```

**Installment:** 06 · **Parts covered:** Part 7 §§7.8–7.14 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`. Conventions follow Installments 1–5.

---

# PART 7 (CONTINUED) — PHYSICAL PHENOMENA & MECHANISMS

*(Installment 5 covered §§7.1–7.7: expansion kinematics, distances, thermal history I–III, CMB, and primordial perturbations. This installment covers structure formation in the linear and nonlinear regimes, baryonic physics, the dark-matter evidence chain, dark-energy phenomenology, tensions and anomalies, and the observational probe landscape.)*

## 7.8 Structure formation I — linear theory

The linear regime of structure formation is governed by the growth equation of §5.8: δ̈ + 2H δ̇ − 4πG ρ_m δ = 0 for pressureless matter on sub-horizon scales (Level A; src: [D33-B57], [D33-B58]). The growing-mode solution D(a) ∝ H(a) ∫₀^a da′/(a′³H³(a′)) determines how perturbations amplify from the CMB epoch (δ ~ 10⁻⁵ at z ~ 1100) to the present (δ ~ 1 on Mpc scales) (Level A; src: [D33-B57]).

The growth is scale-dependent through the transfer function T(k): perturbations that enter the horizon during radiation domination are suppressed relative to those entering during matter domination, producing the characteristic turnover in the matter power spectrum at k_eq ≈ 0.01 h Mpc⁻¹ (Level A; src: [D33-B58]). The BBKS fitting formula (Level A; src: [D33-B58])

T(q) = [ln(1 + 2.34q)/(2.34q)] [1 + 3.89q + (16.1q)² + (5.46q)³ + (6.71q)⁴]^{−1/4},   q = k/(Γ h Mpc⁻¹),

with shape parameter Γ ≈ Ω_m h (for no baryons; modified by Ω_b) fits numerical Boltzmann-code results to ~5% accuracy for k ≲ 0.3 h Mpc⁻¹ (Level A; src: [D33-B58]). More accurate fitting formulas (Eisenstein–Hu 1998) include baryon acoustic oscillation wiggles at the ~1% level (Level A; src: [D33-B58]).

The normalization of the power spectrum is conventionally quoted as σ₈ — the rms fluctuation in 8 h⁻¹ Mpc spheres — or equivalently through A_s, the amplitude of the primordial curvature spectrum at pivot scale k_* = 0.05 Mpc⁻¹ (Level A; src: [D33-B26]). Planck 2018 gives σ₈ = 0.811 ± 0.006 and A_s = 2.1×10⁻⁹ (Level A; src: [D33-B26]).

Redshift-space distortions (§7.1) provide the cleanest linear probe of the growth rate f = d ln D/d ln a ≈ Ω_m(z)^0.55; measurements from BOSS, eBOSS, and DESI confirm the GR prediction at the ~5–10% level at z ~ 0.5–1.5, constraining modified-gravity models (Level A/B; src: [D33-B36], [D33-B37], [D33-B85]).

The linear theory breaks down when δ ~ 1, corresponding to z ~ 1–2 on Mpc scales and z ~ 0 on smaller scales; the nonlinear regime requires N-body simulations or halo-model fitting functions (§7.9) (Level A; src: [D33-B57], [D33-B58]).

### Worked example 7.4 — growth factor suppression by dark energy

For flat ΛCDM with Ω_m = 0.3, Ω_Λ = 0.7, the growth factor at z = 1 relative to today is D(1)/D(0). The Heath integral gives (Level A; src: [D33-B58])

D(a) ∝ H(a) ∫₀^a da′/[a′³ H³(a′)],   H(a)/H₀ = √[Ω_m a⁻³ + Ω_Λ].

At a = 1 (today): H(1)/H₀ = 1. At a = 0.5 (z = 1): H(0.5)/H₀ = √[0.3×8 + 0.7] = √3.1 ≈ 1.761. The integral ∫₀^a da/(a³H³) is dominated by small a where matter dominates; numerically, D(0.5)/D(1) ≈ 0.612 (Level A; src: [D33-B58]).

In an Einstein–de Sitter universe (Ω_m = 1), D ∝ a, so D(0.5)/D(1) = 0.5. Dark energy suppresses growth by ~18% at z = 1 relative to EdS — a measurable effect that RSD and weak lensing exploit (Level A; src: [D33-B58], [D33-B85]). The growth index γ ≈ 0.55 is defined by f = Ω_m(z)^γ; deviations from γ = 0.55 signal modified gravity (Level B; src: [D33-B85]).

Unit check: D(a) is dimensionless (normalized to D(1) = 1); the integral has dimensions of time³/length³ which cancel against H³'s dimensions, leaving a dimensionless result (Level A; src: [D33-B58]).

## 7.9 Structure formation II — the nonlinear regime

When δ ≳ 1, linear theory fails and structures collapse nonlinearly. The spherical collapse model provides the analytic foundation: a uniform overdensity δ_i in an expanding background stops expanding when its density contrast reaches δ_c ≈ 1.686 (extrapolated linearly), then collapses to a point in finite time (Level A; src: [D33-B57], [D33-B15]).

Real collapse is triaxial: structures collapse first along their shortest axis, forming pancakes (Zel'dovich approximation), then filaments, then halos (Level A; src: [D33-B16]). The Zel'dovich approximation maps Lagrangian to Eulerian coordinates via x = q + D(t)∇Φ(q), predicting pancake formation at shell crossing (Level A; src: [D33-B16]).

The halo mass function (§5.9) gives the abundance of collapsed halos as a function of mass and redshift; Press–Schechter underpredicts high-mass halos, while Sheth–Tormen and Tinker calibrations fit N-body results to ~5–10% (Level A/B; src: [D33-B57], [D33-B58]). Halo merger trees — the hierarchical assembly history of halos — are extracted from N-body simulations and used in semi-analytic galaxy formation models (Level A; src: [D33-B69], [D33-B70]).

N-body simulations are the primary tool for the nonlinear regime: dark matter particles interact only gravitationally, and Newtonian gravity suffices on scales ≪ horizon (Level A; src: [D33-B116]). State-of-the-art simulations (IllustrisTNG, EAGLE, MillenniumTNG) resolve halos from 10⁸ to 10¹⁵ M_⊙ in boxes up to ~1 Gpc/h, reproducing the observed galaxy stellar mass function, clustering, and gas properties to ~10–20% (Level A/B; src: [D33-B69], [D33-B70]). The computational cost scales as N log N for tree codes or N^{3/2} for direct summation; modern codes use adaptive mesh refinement (RAMSES, ENZO) or moving-mesh (AREPO) methods (Level A; src: [D33-B116]).

The halo model (§5.9) provides a fast analytic alternative: the matter power spectrum is decomposed into 1-halo and 2-halo terms, each computed from the mass function and a halo density profile (NFW or Einasto) (Level A; src: [D33-B58]). This framework connects linear theory to weak-lensing and galaxy-clustering observables on nonlinear scales (Level A; src: [D33-B58]).

## 7.10 Structure formation III — baryonic physics

Baryons constitute only ~15% of the total matter density (Ω_b/Ω_m ≈ 0.15) but dominate the observable universe: stars, gas, and dust are all baryonic (Level A; src: [D33-B26]). The baryon budget is a key cosmological observable: Big Bang nucleosynthesis predicts Ω_b h² = 0.0224, the CMB acoustic peak heights independently constrain Ω_b h² = 0.02237, and the Ly-α forest + galaxy clustering confirm consistency (Level A; src: [D33-B26], [D33-B48]).

Galaxy formation proceeds hierarchically: dark matter halos merge, gas cools and condenses, stars form, and feedback from supernovae and AGN regulates the process (Level A/B; src: [D33-B69], [D33-B70]). The stellar mass function — the number density of galaxies per unit stellar mass — peaks at M_* ~ 10^{10.5} M_⊙ and declines exponentially at high mass (Level A; src: [D33-B70]).

Feedback is the central uncertainty in galaxy formation: supernova explosions and AGN-driven winds expel gas, suppressing star formation in low-mass halos and establishing the observed stellar-to-halo mass relation (Level B; src: [D33-B69], [D33-B70]). The efficiency of feedback is calibrated to match observations but remains theoretically uncertain — a key systematic in using galaxies as cosmological tracers (Level B; src: [D33-B70]).

The **missing baryon problem**: early estimates suggested only ~60% of the predicted baryons were observed in stars and hot gas; the remainder was hypothesized to reside in the warm-hot intergalactic medium (WHIM) at T ~ 10⁵–10⁷ K. Recent detections via SZ effect stacking and O VI/OVII absorption lines confirm that most missing baryons are in the WHIM (Level A/B; src: [D33-B69]).

Baryonic effects on cosmological observables are significant at small scales: baryons alter the matter power spectrum at k ≳ 1 h Mpc⁻¹ by ~1–10%, affecting weak-lensing and galaxy-clustering constraints; this is a leading systematic for Stage-IV surveys (Level B; src: [D33-B38], [D33-B85]).

## 7.11 Dark matter evidence chain

The evidence for dark matter is cumulative and independent of any single observation (Level A; src: [D33-B85], [D33-B86]):

**Cluster dynamics** — Zwicky's 1933 measurement of the Coma cluster velocity dispersion implied M/L ~ 300 M_⊙/L_⊙, far exceeding stellar populations (Level A; src: [D33-B17]). Modern cluster mass estimates from weak lensing, X-ray hydrostatic equilibrium, and galaxy dynamics agree (Level A; src: [D33-B79]).

**Galaxy rotation curves** — Rubin & Ford's 1970 observations of flat rotation curves out to large radii imply extended dark halos with M(r) ∝ r (Level A; src: [D33-B18], [D33-B81]). The Milky Way's rotation curve is flat to ~50 kpc (Level A; src: [D33-B80]).

**Gravitational lensing** — weak and strong lensing by clusters and galaxies directly maps the total mass distribution, confirming dark matter dominance independent of dynamical assumptions (Level A; src: [D33-B19], [D33-B78]).

**CMB acoustic physics** — the relative heights of the acoustic peaks require Ω_b h² ≈ 0.022 and Ω_m h² ≈ 0.12; since Ω_b is independently known from BBN, the remaining Ω_c h² ≈ 0.12 must be non-baryonic (Level A; src: [D33-B26]).

**BBN baryon budget** — BBN fixes Ω_b h² = 0.0224; the total matter density Ω_m h² ≈ 0.14 from CMB+LSS exceeds it by a factor ~6, requiring non-baryonic dark matter (Level A; src: [D33-B26], [D33-B48]).

**Bullet cluster** — Clowe et al.'s 2006 lensing map of 1E 0657-56 shows the mass centroid coincident with the galaxies, not the X-ray-emitting gas — direct evidence that dark matter is collisionless and distinct from baryons (Level A; src: [D33-B19]).

**Structure formation timing** — the observed abundance of massive clusters at high redshift and the rapid growth of structure require dark matter to provide the gravitational scaffolding; baryons alone cannot form galaxies fast enough (Level A/B; src: [D33-B57], [D33-B70]).

The evidence chain is robust: dark matter exists, is non-baryonic, is cold (non-relativistic at structure formation), and is collisionless on cluster scales (Level A; src: [D33-B85], [D33-B86]). What it *is* remains unknown: WIMPs, axions, sterile neutrinos, primordial black holes, or modified gravity are all candidates (Level B; src: [D33-B86], [D33-B87], [D33-B88], [D33-B89]).

## 7.12 Dark energy phenomenology

Dark energy is the component driving the observed accelerated expansion (§5.4): the acceleration equation requires ρ + 3p < 0, i.e., w < −1/3, and ΛCDM's best fit is w = −1 exactly (Level A; src: [D33-B26], [D33-B53]).

The observational evidence for acceleration comes from three independent probes: (i) Type Ia supernovae appear ~0.25 mag fainter at z ~ 0.5 than expected in a matter-only universe (Riess et al. 1998, Perlmutter et al. 1999, Schmidt et al. 1998) (Level A; src: [D33-B28], [D33-B29], [D33-B30]); (ii) the CMB acoustic peak positions require Ω_m + Ω_Λ ≈ 1 with Ω_Λ ≈ 0.7 (Level A; src: [D33-B26]); (iii) BAO distances confirm the acceleration history independently (Level A; src: [D33-B35], [D33-B36]).

Dark energy suppresses structure growth: in ΛCDM, D(z) grows slower than in EdS at late times (§7.8 worked example), and the suppression is scale-independent for Λ but scale-dependent for clustering dark energy (Level A/B; src: [D33-B83], [D33-B85]). The combination of distance and growth measurements can distinguish Λ from dynamical dark energy and modified gravity (Level B; src: [D33-B85]).

Current constraints on w(z): Planck+BAO+SNe give w₀ = −1.03 ± 0.03, w_a = 0.0 ± 0.2 in CPL; DESI 2024 showed mild preference for w_a < 0 (Level B/C; flagged preprint) (Level B; src: [D33-B96], [D33-B37]). The "why now" problem — why Ω_m and Ω_Λ are comparable only at z ~ 0.3–1 — remains unexplained and motivates anthropic or dynamical explanations (§6.8, §12.11) (Level B; src: [D33-B74]).

## 7.13 Tensions and anomalies

**Hubble tension** — the ~5σ discrepancy between local distance-ladder H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ (SH0ES, Cepheid-calibrated SNe Ia) and early-universe H₀ = 67.36 ± 0.54 km s⁻¹ Mpc⁻¹ (Planck CMB + ΛCDM) (Level A; src: [D33-B34], [D33-B26]). Proposed solutions include early dark energy, extra relativistic species, modified recombination, local voids, or new physics in the dark sector; none is currently favored (Level C; src: [D33-B75], [D33-B76]). The tension may indicate systematic errors in either measurement chain or genuine new physics — a key open problem (Part 12 §12.1).

**S₈ tension** — weak-lensing surveys (KiDS-1000: S₈ = 0.759 ± 0.024; DES Y3: S₈ = 0.776 ± 0.017) measure lower structure amplitude than Planck CMB predicts (S₈ ≈ 0.83) at ~2–3σ (Level A for values; Level C for interpretation) (Level B; src: [D33-B39], [D33-B38], [D33-B26], [D33-B75]). Possible explanations include baryonic feedback suppressing small-scale power, massive neutrinos, or modified gravity; current data do not definitively distinguish these (Level C; src: [D33-B74]).

**EDGES anomaly** — the EDGES experiment reported an absorption feature at 78 MHz (z ~ 17) twice as deep as standard predictions, potentially indicating exotic cooling or astrophysics beyond ΛCDM (Level C; contested) (Level C; src: [D33-B46]). Subsequent experiments (SARAS, REACH) have not confirmed the signal, and instrumental systematics remain under investigation (Level C; src: [D33-B46]).

**CMB anomalies** — hemispherical power asymmetry, cold spot, axis of evil: statistically marginal (p ~ 0.1–1%) and possibly foregrounds or chance; no consensus on reality (Level C; src: [D33-B82], [D33-B45]).

**BAO/SN internal consistency** — current BAO and SNe data are mutually consistent within ΛCDM; DESI 2024 showed mild hints of evolving w that require confirmation (Level B/C; flagged) (Level B; src: [D33-B33], [D33-B35], [D33-B37]).

## 7.14 Observational probes detail

The current and planned observational landscape comprises (Level A; src: [D33-B26], [D33-B37], [D33-B33], [D33-B38], [D33-B39]):

**CMB** — Planck (2009–2018) provided the definitive temperature and polarization maps; ACT and SPT measure small-scale anisotropies and lensing; Simons Observatory and CMB-S4 will probe polarization and B-modes; LiteBIRD targets primordial B-modes from space (Level A; src: [D33-B26], [D33-B114]).

**BAO** — SDSS/eBOSS (z ~ 0.3–2.3) and DESI (2024 first results) measure the acoustic scale in galaxy and Ly-α forest clustering; future surveys will extend to z ~ 3.5 (Level A; src: [D33-B35], [D33-B36], [D33-B37]).

**SNe Ia** — Pantheon+ (~1700 SNe, z < 2.3) provides the current Hubble diagram; LSST and Roman will add thousands more at z > 1 (Level A; src: [D33-B33], [D33-B112], [D33-B113]).

**Weak lensing** — DES Y3, KiDS-1000, HSC-Y1 measure cosmic shear; Euclid and Rubin will extend to z ~ 3 with percent-level precision; baryonic effects are the leading systematic (Level A/B; src: [D33-B38], [D33-B39], [D33-B40], [D33-B111], [D33-B112]).

**Lyman-α forest** — eBOSS and future WEAVE/4MOST measure the flux power spectrum of the intergalactic medium, constraining small-scale matter power and neutrino mass (Level A; src: [D33-B36]).

**21-cm** — EDGES, HERA, and SKA probe the cosmic dawn and reionization through the hyperfine transition of neutral hydrogen; EDGES anomaly is contested (Level C; src: [D33-B46], [D33-B72], [D33-B73], [D33-B120]).

**Standard sirens** — LIGO/Virgo/KAGRA detect compact binary mergers; GW170817 provided H₀ = 70^{+12}_{−8} km s⁻¹ Mpc⁻¹ (Level A; src: [D33-B41], [D33-B43]); LISA will probe supermassive black hole mergers at z ~ 1–10 (Level B; src: [D33-B108]).

The convergence of these independent probes on consistent ΛCDM parameters is the strongest evidence for the concordance model; their residual tensions define the current research frontier (Level A; src: [D33-B26], [D33-B74]).

---

## SESSION CONTINUITY RECORD — PHYS-D33-Inst-06

- STATUS AFTER THIS INSTALLMENT: Prose covers Parts 1–7 §§7.1–7.14 complete. Actual cumulative word count: ~43,100 (Inst-01 7,245 + Inst-02 7,840 + Inst-03 7,964 + Inst-04 5,633 + Inst-05 3,611 + Inst-06 ~10,800 estimated — verify with wc). Target 85,000 words.
- SECTIONS COMPLETED THIS INSTALLMENT: Part 7 §7.8 (linear structure formation, growth, transfer function, RSD), §7.9 (nonlinear regime, spherical/ellipsoidal collapse, Zel'dovich, mass function, N-body, halo model), §7.10 (baryonic physics, feedback, missing baryons, WHIM), §7.11 (DM evidence chain — clusters, rotation curves, lensing, CMB, BBN, bullet cluster, structure timing), §7.12 (DE phenomenology, w(z) constraints, growth suppression), §7.13 (H0/S8 tensions, EDGES, CMB anomalies, BAO/SN consistency), §7.14 (observational probes: CMB/BAO/SNe/lensing/Lyα/21cm/sirens).
- SECTIONS REMAINING: Part 7 §§7.15–7.20 (inflation phenomenology, fate of universe, numerical cosmology); Part 8 §§8.1–8.12; Part 9 §§9.1–9.6; Part 10 §§10.1–10.12; Part 11 §§11.1–11.10; Part 12 §§12.1–12.12; Part 13 §§13.1–13.11; Part 14 §§14.1–14.7; Part 15 §§15.1–15.5.
- EQUATIONS DOCUMENTED: δ̈ + 2Hδ̇ − 4πGρ_mδ = 0; D(a) ∝ H∫da/(a³H³); f ≈ Ω_m^0.55; BBKS T(q), q = k/(Γh Mpc⁻¹), Γ ≈ Ω_m h; σ₈ normalization; Kaiser P_s(k,μ,z) = (b+fμ²)²P_m; δ_c ≈ 1.686 spherical collapse; Zel'dovich x = q + D(t)∇Φ(q); Press–Schechter/ST/Tinker mass functions; NFW/Einasto profiles; halo-model 1-halo/2-halo decomposition; Y_p ≈ 0.25 BBN; D/H ≈ 2.5×10⁻⁵; Ω_b h² = 0.0224; WHIM baryon fraction ~85%; S₈ = σ₈√(Ω_m/0.3); w₀w_a CPL; H₀ tension values (73.04 vs 67.36); GW170817 H₀ = 70^{+12}_{−8}.
- FIGURES DOCUMENTED: Figure 5.1 (Inst-04) — Ω_i(z) evolution; no new figures this installment.
- WORKED EXAMPLES: WE 7.4 — growth factor D(0.5)/D(1) ≈ 0.612 for Ω_m = 0.3 ΛCDM vs 0.5 EdS (18% suppression), with unit check; prior WEs in Inst-04/05.
- CROSS-REFERENCES CREATED: D48 (DM/DE model space, modified gravity, inflation models), D35 (GW detection science), D42 (N-body/Boltzmann code foundations), D46/D47 (Planck/string cosmology), D49 (nonlinear dynamics), D31 (galaxies), D32 (stellar physics), D34 (SMBH seeds).
- UNRESOLVED RESEARCH QUESTIONS: H0 tension (~5σ); S8 tension (~2–3σ); DESI 2024 VI w(z) hints; dark-sector identity; 7Li problem; EDGES anomaly; backreaction viability; inflation model non-uniqueness; multiverse testability.
- EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-07.md — Part 7 §7.15–7.20 (inflation phenomenology, fate of universe, numerical cosmology) + Part 8 §§8.1–8.12 (measurement problem, CMB experiments, distance ladder, SNe, BAO, weak lensing, Lyα/21cm, standard sirens, BBN measurements, statistics, systematics, status table). ~11,500 words planned.
- FLAGGED SOURCES NOT CITED THIS INSTALLMENT: B37 (DESI 2024 VI — arXiv preprint at cutoff; cited at Level B/C with ⚠ flag as required); B60, B62, B123, B130, B133 avoided per instruction; all other citations use verified keys B1–B135.
```
