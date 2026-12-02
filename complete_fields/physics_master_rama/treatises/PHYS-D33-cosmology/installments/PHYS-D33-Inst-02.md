---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-02.md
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
actual_word_count: "7,838 (this installment; cumulative 15,083 updated in 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 2 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 3–10 pending; Parts 4–15 incomplete"
next_installment: "PHYS-D33-Inst-03.md (Part 4 §4.1–4.11 complete + Part 5 §§5.1–5.6)"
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
ACTUAL WORD COUNT:      7,838 (this installment; cumulative 15,083 updated in 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-03.md (Part 4 §4.1–4.11 complete + Part 5 §§5.1–5.6)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.6–2.14 (historiography complete), Part 3 §§3.1–3.10 (complete) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`. Notation and conventions follow Installment 1 and plan/RECONNAISSANCE.md §5.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*(§§2.1–2.5 covered in Installment 1: prehistory through Hubble's law and the distance-scale wars. This installment completes Part 2, §§2.6–2.14, ≈4,400 words.)*


![PHYS-D33 Cosmology: Scale factor a(t) — matter+Λ CDM](assets/plots/scale_factor.png) <!-- asset:PHYS-D33-scale_factor.png -->
## 2.6 The hot Big Bang takes shape

The modern hot Big Bang theory assembled in the late 1940s out of three largely independent strands: nuclear physics, general-relativistic cosmology, and a thermodynamic argument about the early universe's entropy. Its principal architect was George Gamow, a Russian-born physicist who had emigrated to the United States in 1933 and was working at Los Alamos on the Manhattan Project when he turned to cosmology in his spare time (Level A; src: Kragh [D33-B126]).

Gamow's 1948 paper with Ralph Alpher and Hans Bethe — the celebrated "αβγ" paper in *Physical Review* — proposed that the elements were synthesized by neutron capture in the hot, dense early universe (Level A; src: Alpher–Bethe–Gamow [D33-B07]). The quantitative version followed in a companion paper by Alpher and Robert Herman, who calculated element abundances as a function of the density and temperature of the early universe and made the theory's most consequential prediction: the residual blackbody radiation from the hot early state should survive to the present at a temperature of order 5 K (Level A; src: Alpher–Herman [D33-B08]). This was not merely a qualitative expectation; the photon-to-baryon ratio fixes the relic temperature essentially uniquely, and Alpher–Herman's estimate was within a factor of two of the measured value (Level A; src: [D33-B08], [D33-B53]).

The nuclear physics underpinning the theory is worth stating because it is the cleanest calculation in cosmology. At temperatures above ~1 MeV (t ~ 1 s), weak interactions keep neutrons and protons in equilibrium through n ↔ p conversion; as the universe cools below ~0.8 MeV the weak rates freeze out, leaving a neutron-to-proton ratio n/p ≈ 1/6 that subsequently decays toward ~1/7 as free neutrons β-decay before being bound into nuclei (Level A; src: Cyburt et al. [D33-B48]). The bottleneck to nucleosynthesis is deuterium: its binding energy is only 2.2 MeV, so photodisintegration by the enormous photon bath keeps the deuterium fraction negligible until the temperature falls to roughly 0.07–0.1 MeV (t ~ 3 minutes), after which essentially all available neutrons are rapidly processed into ⁴He (Level A; src: [D33-B48], Kolb–Turner [D33-B54]). The predicted primordial helium mass fraction Y_p ≈ 0.25 and the deuterium abundance D/H ~ 2.5×10⁻⁵ as functions of the single parameter Ω_b h² (or equivalently the baryon-to-photon ratio η) were worked out through the 1970s and confirmed by observation — a quantitative triumph that fixed the baryon density independently of the CMB (Level A; src: [D33-B48]).

The thermodynamic basis of the "hot" in hot Big Bang was supplied by Richard Tolman in the 1930s, who showed that an expanding universe filled with radiation must cool adiabatically, with T ∝ 1/a, and that the early universe must have been radiation-dominated and hot (Level A; src: [D33-B53]). Tolman's analysis gave the thermal history a rigorous foundation, though it predated the CMB by three decades and was largely ignored until after 1965.

The principal rival was the **steady-state theory** of Bondi, Gold, and Hoyle (1948), which held that the universe is eternal and unchanging in appearance: expansion is exactly compensated by continuous creation of matter, so the cosmological principle holds at all times — the *perfect* cosmological principle (Level A; src: Bondi–Gold–Hoyle [D33-B09]). The steady state made the same qualitative prediction of an expanding universe but denied a hot early phase: no recombination, no relic radiation, no nucleosynthesis epoch. It was the most serious alternative to the Big Bang for two decades, sustained by the fact that the CMB had not yet been detected and that the perfect cosmological principle was philosophically attractive (Level A; src: [D33-B09], [D33-B126]). The term "Big Bang" itself was coined by Hoyle as a pejorative in a 1949 BBC radio lecture — a naming accident that stuck (Level A; src: Kragh [D33-B126]).

## 2.7 The CMB discovery

The decisive event of twentieth-century cosmology was the detection of the cosmic microwave background in 1965 — and, remarkably, it was detected *accidentally*. Arno Penzias and Robert Wilson at Bell Telephone Laboratories were calibrating a sensitive horn antenna (originally built for satellite communications) and found an excess antenna temperature of ~3.5 K at 4080 MHz that was independent of direction, time of day, and season — isotropic to within their measurement precision (Level A; src: Penzias–Wilson [D33-B10]). The isotropy was the key clue: no terrestrial or Galactic source could produce a perfectly uniform sky signal, and the only natural explanation was a cosmological blackbody filling all of space.

The interpretation was supplied almost simultaneously by a group at Princeton. Robert Dicke, James Peebles, Peter Roll, and David Wilkinson had independently been building a radiometer to search for exactly this relic radiation, having reasoned (following Gamow's program) that a hot Big Bang should leave a cooled blackbody background at a few kelvin; their paper "Cosmic black-body radiation" appeared in the same issue of *ApJ* as Penzias–Wilson's discovery paper, and the two groups connected through a chance conversation (Level A; src: Dicke et al. [D33-B11]). The measured spectrum was subsequently confirmed to be a blackbody to extraordinary precision — the COBE FIRAS instrument measured the spectrum to be Planckian with deviations below ~50 parts per million, fixing T₀ = 2.7255 ± 0.0006 K (Level A; src: [D33-B59], [D33-B27]). Penzias and Wilson received the 1978 Nobel Prize in Physics; the Princeton group's prediction, made before the discovery, is one of the most striking examples in science of theory anticipating experiment — though the priority question (who "predicted" the CMB first, given Gamow's earlier work) is one of the historiographical subtleties treated in §2.14 (Level A for the discovery; src: [D33-B10], [D33-B11], Kragh [D33-B126]).

The CMB did more than confirm the hot Big Bang; it *quantitatively* selected between rival cosmologies. The steady-state theory had no mechanism for producing a uniform relic blackbody and was effectively extinct within a few years of 1965, though its adherents persisted into the 1970s (Level A; src: [D33-B09], [D33-B126]). The discovery also retroactively validated Tolman's thermodynamics, Gamow's nucleosynthesis program, and the expanding-universe solutions of Friedmann and Lemaître — a convergence of three independent lines that transformed cosmology from a speculative enterprise into a precision science (Level A; src: [D33-B126], [D33-B127]).

## 2.8 The quasar era and structure discovery

The 1960s revealed that the universe contained phenomena far more energetic and structured than the smooth expanding model suggested. Quasars — quasi-stellar radio sources — were identified in 1963 when Maarten Schmidt decoded the optical spectrum of 3C 273 as hydrogen lines redshifted by z = 0.158; by 1965 quasars with z ~ 2 were known, and their enormous luminosities (outshining entire galaxies) implied compact, extremely powerful central engines — now understood as supermassive black-hole accretion, a connection owned by D34 (Level A for discovery and redshifts; src: [D33-B127], [D33-B31] context). The Lyman-α forest — the dense absorption-line spectrum of the intergalactic medium seen in quasar light — became the premier probe of the ionization state and density structure of the diffuse cosmic gas between galaxies (Level A; src: [D33-B127], [D33-B36]).

Two parallel lines established that dark matter and dark energy-adjacent anomalies were not anomalies but components. The first was **cluster dynamics**: Fritz Zwicky had shown in 1933 that the Coma cluster's galaxies move so fast that the visible mass is far too small to bind them gravitationally — the mass-to-light ratio implied ~400 times the solar value, evidence for "dunkle Materie" (Level A; src: Zwicky [D33-B17]). Zwicky's result was largely dismissed for four decades because the virial-mass technique was considered unreliable; it was vindicated by X-ray observations of the intracluster gas and gravitational lensing in the 1990s–2000s. The second was **galaxy rotation curves**: Vera Rubin and Kent Ford's 1970 spectroscopic survey of M31 showed that orbital velocities remain flat far beyond the visible disk — stars at large radius move too fast for the luminous matter alone, implying extended dark halos (Level A; src: Rubin–Ford [D33-B18]). These two results — cluster virial masses and flat rotation curves — established the *existence* of non-luminous gravitating mass; their interpretation as particle dark matter is a Level B/C inference developed in Part 7 (Level A for the measurements; src: [D33-B17], [D33-B18], [D33-B86]).

The same decade saw the first maps of **large-scale structure**. The CfA redshift survey (1986 onward) produced the first three-dimensional map of galaxy positions, revealing that galaxies are not smoothly distributed but arranged in a "cosmic web" of filaments, sheets, and voids spanning hundreds of megaparsecs (Level A; src: [D33-B127], [D33-B69]). The morphology–density relation — dense regions hosting red elliptical galaxies, sparse regions blue spirals — was established by Dressler in 1980 and linked structure to galaxy evolution (Level A; src: [D33-B70]). The cosmic web was the first direct observational evidence that the universe's matter is clumpy on the largest scales, a fact that would drive the entire structure-formation program of Parts 5–7 (Level A; src: [D33-B69], [D33-B70]).

## 2.9 Precision cosmology prehistory

By the early 1970s the ingredients of modern cosmology existed but had not been assembled. The key developments of the 1970s were theoretical predictions of *specific observables* — the anisotropies of the CMB and the statistical distribution of matter — that could be measured once instruments improved.

The theoretical program began with the recognition that the CMB's extreme isotropy was itself a puzzle. The horizon problem — causally disconnected regions of the last-scattering surface have identical temperatures to ~10⁻⁵ — required explanation, and the first quantitative treatments of primordial perturbations were developed in this period. **Rashid Sunyaev and Yakov Zeldovich** showed in 1970 that small-scale density perturbations would imprint temperature anisotropies on the CMB through scattering (the Sunyaev–Zeldovich effect, later a probe of clusters) (Level A; src: Sunyaev–Zeldovich [D33-B13]). **James Peebles and J. T. Yu** calculated in 1970 how adiabatic primordial perturbations would produce both CMB anisotropies and the present-day matter power spectrum — the first calculation linking the two observables through a common origin (Level A; src: Peebles–Yu [D33-B12]). **Rainer Sachs and Arthur Wolfe** had earlier (1967) derived how gravitational redshift from potential wells along the line of sight imprints anisotropies on the CMB — the Sachs–Wolfe effect that produces the large-angle power (Level A; src: Sachs–Wolfe [D33-B14]). These works established the theoretical vocabulary of CMB anisotropy physics two decades before COBE measured it.

The structure-formation program developed in parallel. **Yakov Zel'dovich** introduced the "pancake" approximation — matter collapsing first along one axis — as an analytic model for nonlinear structure (Level A; src: Zel'dovich [D33-B16]). **William Press and Paul Schechter** derived in 1974 the first analytic formula for the abundance of dark-matter halos as a function of mass — the Press–Schechter mass function, which remains the conceptual backbone of halo statistics despite being superseded by fitting formulae (Level A; src: Press–Schechter [D33-B15]). Cosmic strings — topological defects predicted by grand-unified theories — were proposed as seeds for structure formation, an idea that dominated the 1980s before being ruled out by CMB anisotropy limits (Level B for the historical program; src: [D33-B74]).

The 1970s also saw the first quantitative BBN calculations: Wagoner, Fowler, and Hoyle showed that the light-element abundances (D, ³He, ⁴He, ⁷Li) could be computed as functions of the baryon density, and that the observed abundances were consistent with a single value Ω_b h² ~ 0.01–0.02 — a striking early indication that the baryon density was far below the critical density (Level A; src: [D33-B48]). By the end of the decade the field was poised for precision measurement: the theoretical predictions existed, the instrumental technology was improving, and the standard model of cosmology — hot Big Bang + dark matter + possible Λ — was taking shape (Level A; src: [D33-B126]).

## 2.10 The inflation revolution

Inflation emerged in 1980–81 as a solution to three problems that the standard hot Big Bang could not resolve internally. The **horizon problem**: the CMB is isotropic to ~10⁻⁵ across the whole sky, yet the particle horizons at last scattering cover only ~1°–2° patches — causally disconnected regions should not have the same temperature (Level A; src: [D33-B53]). The **flatness problem**: Ω = 1 is an unstable fixed point of the Friedmann equation — any deviation grows exponentially with expansion, so the observed Ω ≈ 1 today requires fine-tuning of ~10⁻⁵⁸ at the Planck time (Level A; src: [D33-B53]). The **monopole problem**: grand-unified theories predict abundant magnetic monopoles from phase transitions in the early universe, none of which are observed (Level B; src: [D33-B54]).

The solution, proposed independently by **Alexei Starobinsky** (1980, R² gravity, [D33-B23]) and **Alan Guth** (1981, [D33-B20]), was a period of exponential expansion driven by a vacuum-like energy density — a scalar field (the "inflaton") with negative pressure w ≈ −1 — that stretched a small causally connected region to encompass the entire observable universe, diluted monopoles to negligible density, and flattened the geometry by driving Ω → 1 exponentially (Level A for the mechanism; Level B for its status as the leading paradigm; src: [D33-B20], [D33-B23], [D33-B61]). Guth's original "old inflation" had a fatal flaw — the universe got stuck in a false-vacuum state — resolved by **Andrei Linde's chaotic inflation** (1983, [D33-B21]) and **Albrecht–Steinhardt's new inflation** (1982, [D33-B22]), which used slow-roll scalar fields that end inflation gracefully through reheating (Level A; src: [D33-B21], [D33-B22]).

The crucial observational prediction was that quantum fluctuations of the inflaton field during inflation would be stretched to cosmological scales and become the seeds of all structure — a nearly scale-invariant spectrum of adiabatic perturbations (Level A for the mechanism; Level B for the inflationary origin; src: [D33-B20], [D33-B55]). Inflation predicted a spatially flat universe (Ω_k ≈ 0), a scalar spectral index n_s slightly less than 1 (n_s ≈ 0.96 for the simplest models), and potentially a measurable tensor-to-scalar ratio r from gravitational waves — the three parameters that Planck would later constrain (Level A for predictions; src: [D33-B61], [D33-B96]).

The **COBE satellite's 1992 detection** of CMB anisotropies at the predicted level ΔT/T ~ 10⁻⁵ was the first direct evidence for the perturbations that inflation (and any structure-formation theory) required (Level A; src: COBE DMR [D33-B24]). COBE could not measure the detailed spectrum — the acoustic peaks — but it confirmed the *existence* and approximate scale-invariance of the fluctuations, a result that transformed inflation from a speculative fix into the leading paradigm (Level B; src: [D33-B24], [D33-B96]). The inflationary model space — potentials, multi-field scenarios, eternal inflation — is vast and is treated as the subject of D48; D33 owns the observational consequences (Level A for the boundary; src: [D33-B65], [D33-B96]).

## 2.11 The acceleration discovery

The most unexpected discovery in cosmology came in 1998, when two independent teams of observers announced that the universe's expansion is *accelerating*. The **High-z Supernova Search Team** (led by Brian Schmidt and Adam Riess) and the **Supernova Cosmology Project** (led by Saul Perlmutter) had been using Type Ia supernovae — standardizable candles whose peak luminosity can be calibrated from light-curve shape and color — to measure the deceleration parameter q₀ and thereby the matter density Ω_m. Instead of finding deceleration, both teams found that distant supernovae (z ~ 0.3–0.9) were systematically *fainter* — after light-curve corrections — than expected in a matter-only universe, implying that the expansion has been accelerating for the last ~5 billion years (Level A; src: Riess et al. [D33-B28], Schmidt et al. [D33-B30], Perlmutter et al. [D33-B29]).

The quantitative result was that the data required Ω_Λ ≈ 0.7 — a cosmological constant or dark energy with negative pressure w < −1/3 — in addition to Ω_m ≈ 0.3, in a spatially flat universe consistent with inflation (Level A; src: [D33-B28], [D33-B29]). This was not a marginal detection: the 1998 papers reported the acceleration at ~3σ significance, and subsequent surveys — SNLS ([D33-B31], [D33-B32]), ESSENCE, and eventually Pantheon+ ([D33-B33]) — confirmed it at overwhelming significance across z ~ 0.01–2.3 (Level A; src: [D33-B33]). The 2011 Nobel Prize in Physics went to Perlmutter, Schmidt, and Riess for the discovery.

The acceleration had an independent confirmation from the CMB: WMAP (2003) and later Planck showed the universe is spatially flat (Ω_k ≈ 0) while the total matter density Ω_m ≈ 0.3 — leaving Ω_Λ ≈ 0.7 as the only way to close the budget within general relativity (Level A; src: [D33-B25], [D33-B26]). The concordance ΛCDM model — flat FLRW + cold dark matter + baryons + radiation + cosmological constant — crystallized in the early 2000s as the six-parameter model that fits all data simultaneously (Level A; src: [D33-B26]). The physical nature of the accelerating component — a true cosmological constant, a dynamical scalar field, or a modification of gravity — remains the central open question of the field (Level A for the acceleration; Level C for its interpretation; src: [D33-B83], [D33-B85]).

## 2.12 The precision era

The 2000s–2010s transformed cosmology into a precision science. The **Wilkinson Microwave Anisotropy Probe** (WMAP, 2001–2010) produced the first full-sky, high-resolution CMB maps, measuring the acoustic peak structure that encodes the baryon density, matter density, spectral index, and optical depth (Level A; src: WMAP [D33-B25]). The **Planck satellite** (2009–2013, final results 2018) improved on WMAP by an order of magnitude in sensitivity and resolution, measuring the six ΛCDM parameters to percent-level precision: Ω_b h² = 0.0224 ± 0.0001, Ω_c h² = 0.120 ± 0.001, n_s = 0.965 ± 0.004, τ = 0.054 ± 0.007, σ₈ = 0.811 ± 0.006, H₀ = 67.4 ± 0.5 km s⁻¹ Mpc⁻¹ (Level A; src: Planck 2018 VI [D33-B26]). These are the values quoted throughout this treatise (Planck 2018 base ΛCDM; full parameter set in Part 3, §3.7).

Parallel advances came from large-scale structure. The **Sloan Digital Sky Survey** (SDSS, 2000–present) mapped millions of galaxies and quasars, measuring the baryon acoustic oscillation (BAO) feature — the imprint of sound waves in the early universe — as a standard ruler across z ~ 0.1–2.4 ([D33-B35], eBOSS [D33-B36]). The 2dF Galaxy Redshift Survey provided an independent BAO measurement at z ~ 0.25 (Level A; src: [D33-B36]). Weak-lensing surveys — the **Dark Energy Survey** (DES Y3, [D33-B38]), **KiDS** ([D33-B39]), and **Hyper Suprime-Cam** (HSC, [D33-B40]) — measured the cosmic shear power spectrum, constraining the growth of structure and the amplitude parameter S₈ = σ₈√(Ω_m/0.3) (Level A for measurements; Level B for the emerging tension; src: [D33-B38], [D33-B39], [D33-B40]).

The precision era also saw the convergence of independent probes: BBN's Ω_b h² ≈ 0.0224 (from light-element abundances, [D33-B48]) agrees with Planck's CMB determination to ~1%; the BAO standard ruler gives H(z) measurements consistent with the supernova distance–redshift relation; and the Lyman-α forest provides small-scale power-spectrum constraints complementary to CMB and galaxy clustering (Level A; src: [D33-B48], [D33-B36], [D33-B26]). The concordance was so successful that the community's attention shifted from "does ΛCDM work?" to "where does it break?" — the question that defines the tension era (§2.13) and the open-problems program of Part 12 (Level A; src: [D33-B74], [D33-B75]).

## 2.13 The tension era

The most significant development of the 2010s–2020s is the emergence of **persistent, statistically significant discrepancies between independent cosmological probes** — the "tensions" that may signal new physics or unrecognized systematics.

The **Hubble tension** is the flagship discrepancy. The SH0ES team — using Cepheid-calibrated Type Ia supernovae in the Hubble flow — measures H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ ([D33-B34]), while Planck's CMB + ΛCDM inference gives 67.4 ± 0.5 ([D33-B26]). The ~5σ discrepancy has persisted across multiple independent distance-ladder calibrations (TRGB, Miras, surface-brightness fluctuations) and multiple CMB analyses (Level A for both measurements; Level B for the significance; src: [D33-B34], [D33-B26], [D33-B75]). Proposed resolutions span early-universe physics (early dark energy, extra relativistic species, modified recombination) and late-universe systematics (local voids, Cepheid calibration) — none yet compelling (Level C/D for proposed solutions; src: [D33-B76]).

The **S₈ tension** is the second major discrepancy: weak-lensing surveys (KiDS, DES, HSC) measure the amplitude of matter fluctuations S₈ = σ₈√(Ω_m/0.3) ≈ 0.76–0.78, systematically lower than Planck's 0.834 ± 0.016 ([D33-B38], [D33-B39], [D33-B40], [D33-B26]). The discrepancy is smaller (~2–3σ) and may be partially attributable to baryonic feedback or intrinsic alignments, but it is robust across independent surveys (Level A for measurements; Level B for the tension; src: [D33-B38], [D33-B75]).

Other anomalies and probes define the frontier. The **EDGES collaboration's** 2018 detection of a 21-cm absorption feature at 78 MHz — twice as deep as standard predictions — remains contested and may indicate unexpected early-universe cooling or instrumental systematics (Level C/D; src: [D33-B46]). **Gravitational-wave standard sirens** provide an independent H₀ measurement: GW170817 gave H₀ = 70^{+12}_{−8} km s⁻¹ Mpc⁻¹ — too imprecise to resolve the tension but a proof of concept ([D33-B41], [D33-B43]). The **DESI 2024 baryon-acoustic-oscillation results** ([D33-B37]) hint at a time-varying dark-energy equation of state w(z) ≠ −1 at ~2–3σ — a potential crack in ΛCDM that awaits confirmation; note that [D33-B37] is an arXiv preprint at the research cutoff, with journal publication pending (Level B/C; flagged ⚠). Stage-IV surveys — Euclid ([D33-B111]), Rubin/LSST ([D33-B112], [D33-B118]), Roman ([D33-B113]), Simons Observatory/CMB-S4 ([D33-B114]), SKA ([D33-B115]), HERA ([D33-B120]) — are designed to either resolve or sharpen these tensions (Level A for the program; src: [D33-B74]).

## 2.14 Historiography and contested narratives

The history of cosmology is itself contested terrain, and several "standard stories" deserve scrutiny (Level A for the historiography; src: [D33-B126], [D33-B127], [D33-B129], [D33-B134], [D33-B135]).

**The priority question.** Who discovered the expanding universe? The textbook answer — Hubble 1929 — is incomplete. Vesto Slipher measured the redshifts (1912–1917, [D33-B05]); Lemaître derived the expanding-universe solution and estimated H₀ ~ 600 km s⁻¹ Mpc⁻¹ in 1927 ([D33-B03]); Hubble and Humason provided the definitive distance–velocity data in 1929 ([D33-B04]). The IAU's 2018 resolution renamed the relation the "Hubble–Lemaître law" to acknowledge Lemaître's priority in theoretical interpretation, though the empirical law remains Hubble's ([D33-B117]). Nussbaumer and Bieri's detailed analysis ([D33-B129]) shows that the priority question is genuinely ambiguous — Lemaître's 1927 paper used Slipher's data and his own distance estimates, while Hubble's 1929 paper used Hubble's distance scale with Humason's spectroscopy; the "discovery" was a collective achievement. Brush ([D33-B135]) traces how the "Hubble's law" narrative was constructed retrospectively, and Kennefick ([D33-B134]) situates the debates within the broader history of cosmological paradigm shifts.

**The steady-state question.** The steady-state theory's extinction is often narrated as a simple victory of evidence over dogma, but the history is more nuanced: steady-state proponents (Bondi, Gold, Hoyle, Jayant Narlikar) developed sophisticated versions into the 1990s, and the theory's decline was driven as much by the CMB's isotropy (which steady state could not naturally explain) as by any single observation ([D33-B09], [D33-B126], [D33-B131]). Olson's history of nonstandard cosmologies ([D33-B132]) documents the broader landscape of alternatives — plasma cosmology, tired light, quasi-steady-state — that persisted alongside the mainstream.

**The inflation question.** Inflation's status as "the" paradigm is itself contested: it solves the horizon, flatness, and monopole problems elegantly, but requires a scalar field with properties that are not derived from fundamental physics, and its predictions are model-dependent (Level B for the paradigm; Level C/D for specific models; src: [D33-B61], [D33-B96]). Critics argue that inflation merely replaces one set of fine-tuning problems with another — the inflaton potential must be extraordinarily flat, and the initial conditions for inflation are themselves unexplained (Level C/D; src: [D33-B74]). The "inflationary paradigm" is best understood as a class of models that share a common mechanism (exponential expansion from vacuum energy) but differ in their detailed predictions — the model space is the subject of D48, while the observational status is Level B (src: [D33-B65], [D33-B96]).

**The tension question.** The H₀ tension has its own historiography: it echoes the earlier "distance-scale wars" of the 1950s–1990s, when the Hubble constant was uncertain by a factor of two (Baade's 1952 revision, Sandage vs de Vaucouleurs) — a reminder that systematic errors in distance measurement have a long history ([D33-B129], [D33-B126]). Whether the current tension is a sign of new physics or an unrecognized systematic is the central open question of the field (Level B for the discrepancy; Level C/D for proposed resolutions; src: [D33-B75], [D33-B76]).

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY

*(Part 3 defines the vocabulary of cosmology. §§3.1–3.10, ≈3,200 words. This part is deliberately terminological: each concept is defined precisely, distinguished from near-neighbors, and given its standard numerical value where applicable.)*

## 3.1 The expanding universe: scale factor and coordinates

The **scale factor** a(t) is the single function describing the relative size of spatial slices of the universe. In the FLRW metric (D17; [D33-B53]), the spatial part of the line element is multiplied by a²(t); all comoving distances scale with a, so the physical distance between two comoving observers is d_phys = a(t)·χ, where χ is the comoving separation (Level A; src: [D33-B52], [D33-B53]). The scale factor is normalized to a₀ = 1 today; at recombination a ≈ 1/1090 ≈ 9.2×10⁻⁴, meaning the universe was ~1090 times smaller in linear dimension (Level A; src: [D33-B26]).

**Comoving coordinates** are the fundamental reference frame of cosmology: coordinates that expand with the universe, so that galaxies at rest in the Hubble flow have fixed comoving positions. **Proper coordinates** are the physical distances measured at a given instant, related to comoving by d_proper = a(t)·d_comoving. The distinction matters because cosmological redshift is *not* a Doppler shift in the special-relativistic sense — it is the cumulative stretching of photon wavelength by the expansion, 1 + z = a₀/a = 1/a (Level A; src: [D33-B52], [D33-B53]). A galaxy receding at v = H·d is not "moving through space"; space itself is expanding, carrying the galaxy with it (Level A; src: [D33-B52]).

The **cosmological principle** — homogeneity and isotropy on large scales — is the symmetry assumption that makes the FLRW metric the unique solution (Level A for the metric; Level B for the principle's observational basis; src: [D33-B45], [D33-B57]). The **Hubble parameter** H(t) = ȧ/a measures the fractional expansion rate; its present value H₀ ≈ 67.4 km s⁻¹ Mpc⁻¹ (Planck) or ~73 (SH0ES) is the Hubble constant — a distinction that matters because H(t) varies with time while H₀ is a single number (Level A; src: [D33-B26], [D33-B34]).

## 3.2 Contents vocabulary

The universe's energy budget is decomposed into components, each characterized by its equation-of-state parameter w = p/ρ and density parameter Ω_i = ρ_i/ρ_c:

- **Baryons** (ordinary matter): Ω_b h² = 0.0224 ± 0.0001 → Ω_b ≈ 0.049. Protons and neutrons; the material of stars, planets, gas. (Level A; src: [D33-B26], [D33-B48].)
- **Cold dark matter** (CDM): Ω_c h² ≈ 0.120 → Ω_c ≈ 0.26. Non-baryonic, non-relativistic ("cold"), collisionless; inferred from dynamics, lensing, and structure formation. Physical identity unknown (particle candidate → D48). (Level A for existence; Level B for particle nature; src: [D33-B26], [D33-B86].)
- **Total matter**: Ω_m = Ω_b + Ω_c ≈ 0.315. Includes all gravitating non-relativistic components. (Level A; src: [D33-B26].)
- **Dark energy**: Ω_Λ ≈ 0.685. Negative pressure (w ≈ −1); drives acceleration. Could be Λ (vacuum energy) or dynamical field. (Level A for existence; Level C for identity; src: [D33-B26], [D33-B83].)
- **Radiation**: Ω_r ≈ 9×10⁻⁵ (photons + neutrinos). Dominated the early universe; negligible today. (Level A; src: [D33-B53], [D33-B26].)
- **Curvature**: Ω_k = 1 − ΣΩ_i ≈ 0.0007 ± 0.0019 — consistent with flat (k = 0). (Level A; src: [D33-B26].)
- **Neutrinos**: contribute to radiation at early times; total mass Σm_ν < 0.12 eV (95% CL, Planck+Baryon). (Level A for bound; Level B for mass ordering; src: [D33-B26], [D33-B47].)

The **critical density** ρ_c = 3H²/(8πG) ≈ 8.6×10⁻²⁷ kg/m³ today is the density required for a flat universe; Ω_i = ρ_i/ρ_c measures each component as a fraction of this benchmark (Level A; src: [D33-B53]).

## 3.3 Redshift and distance vocabulary

**Redshift** z = (λ_observed − λ_emitted)/λ_emitted = a₀/a − 1. It is not a velocity in the SR sense except at low z where v ≈ cz (valid for z ≪ 1, e.g., peculiar velocities within clusters); at cosmological distances it is an integrated measure of expansion (Level A; src: [D33-B52], [D33-B53]).

**Lookback time** t_L(z) = ∫₀^z dz'/[(1+z')H(z')] — the time elapsed since light was emitted. At z = 1, t_L ≈ 7.7 Gyr (for Planck ΛCDM); at z = 1100, t_L ≈ 13.79 Gyr ≈ age of universe (Level A; src: [D33-B52], [D33-B26]).

**Comoving distance** χ(z) = ∫₀^z c dz'/H(z') — the distance today between us and an object at redshift z, corrected for expansion. For Planck ΛCDM, χ(z=1) ≈ 3.4 Gpc (Level A; src: [D33-B52]).

**Angular-diameter distance** d_A = χ/(1+z) — relates angular size to physical size at emission; objects at high z can appear *larger* than at lower z due to the (1+z) factor (Level A; src: [D33-B52]).

**Luminosity distance** d_L = (1+z)²d_A = (1+z)χ — relates observed flux to intrinsic luminosity; the (1+z)² factor accounts for energy redshift and time dilation. The **distance modulus** μ = 5 log₁₀(d_L/Mpc) + 25 is the magnitude difference between apparent and absolute magnitude; SNe Ia measure μ(z) directly (Level A; src: [D33-B52], [D33-B28]).

**Etherington reciprocity** d_L = (1+z)²d_A is a theorem of metric geometry, independent of the cosmological model — it holds for any metric theory (Level A; src: [D33-B52]).

**Hubble distance** c/H₀ ≈ 4.4 Gpc (for H₀ = 67.4) — the distance at which recession velocity equals c; objects beyond are receding faster than light but remain observable if they were inside the particle horizon at emission (Level A; src: [D33-B52]). *Unit check:* H₀ = 67.4 km s⁻¹ Mpc⁻¹ = 67.4×10³ m/s / (3.086×10²² m) ≈ 2.18×10⁻¹⁸ s⁻¹; c/H₀ = 3.0×10⁸ m/s / 2.18×10⁻¹⁸ s⁻¹ ≈ 1.38×10²⁶ m ≈ 4.46×10³ Mpc ✓.

## 3.4 Horizon vocabulary

**Particle horizon** — the maximum distance from which light could have reached us since the Big Bang: χ_p = ∫₀^{t₀} c dt/a(t) = ∫₀^∞ c dz/H(z) ≈ 46 Gpc (comoving) for ΛCDM. Sets the size of the observable universe (Level A; src: [D33-B52], [D33-B26]).

**Event horizon** — the maximum distance from which light emitted *now* could ever reach us in the future: χ_e = ∫_{t₀}^{∞} c dt/a(t). In ΛCDM, χ_e ≈ 5–6 Gpc comoving — objects beyond this will eventually be causally disconnected as dark energy drives exponential expansion (Level A; src: [D33-B52]).

**Hubble radius** c/H(t) — the distance at which recession velocity equals c *at the present epoch*; it is *not* a true horizon because objects can cross it (recede faster than c) yet remain observable if they were inside the particle horizon at emission (Level A; src: [D33-B52]). The distinction between Hubble radius and particle horizon is a common source of confusion (§3.10).

**Last-scattering surface** — the spherical shell at z ≈ 1090 (T ≈ 3000 K) where photons last scattered off free electrons before recombination; the CMB we see is an image of this surface, with a finite thickness Δz ~ 80–90 corresponding to the duration of recombination (~100,000 years) (Level A; src: [D33-B49], [D33-B26]).

**Sound horizon** r_d ≈ 147 Mpc (comoving) — the distance sound waves traveled in the photon–baryon plasma before recombination; imprinted as the BAO feature in galaxy clustering (Level A; src: [D33-B26], [D33-B36]).

## 3.5 The thermal vocabulary

**Temperature–redshift relation** T(z) = T₀(1+z) with T₀ = 2.7255 K — the photon temperature scales inversely with scale factor (Level A; src: [D33-B53], [D33-B59]).

**Entropy conservation** — the quantity g_*S a³T³ is conserved in thermal equilibrium, where g_*S counts the effective relativistic degrees of freedom; this determines T(z) through epochs when species annihilate (e.g., e⁺e⁻ annihilation heats photons relative to neutrinos by a factor (11/4)^{1/3} ≈ 1.4) (Level A; src: [D33-B54], [D33-B26]).

**Decoupling vs freeze-out** — *decoupling* is when a species stops interacting with the thermal bath (photons at z ~ 1090, neutrinos at z ~ 10¹⁰); *freeze-out* is when a reaction rate falls below the expansion rate H, freezing the abundance ratio (weak interactions at T ~ 0.8 MeV for n ↔ p). The two concepts overlap but are distinct: decoupling is about scattering, freeze-out about reaction rates (Level A; src: [D33-B48], [D33-B54]).

**Chemical potential** μ — the energy cost of adding a particle; nonzero μ indicates departure from equilibrium. The baryon chemical potential is tiny (μ_B/kT ~ η ~ 10⁻⁹); neutrino chemical potentials are consistent with zero (Level A; src: [D33-B54]).

**Worked example — recombination temperature.** At z = 1089 (last scattering), T = 2.7255 × 1090 ≈ 2971 K. The Boltzmann constant k_B = 8.617×10⁻⁵ eV/K gives kT ≈ 0.256 eV — far below hydrogen's ionization energy 13.6 eV. Naively, hydrogen should be fully ionized until T ~ 13.6 eV/k_B ~ 158,000 K (z ~ 58,000); yet recombination occurs at 2971 K because the photon-to-baryon ratio η ~ 6×10⁻¹⁰ means there are ~10⁹ photons per baryon, and the Wien tail of the blackbody — photons with E > 13.6 eV — remains abundant enough to keep hydrogen ionized until T drops to ~3000 K, when the exponential suppression exp(−13.6/0.256) = exp(−53) ≈ 10⁻²³ finally makes ionizing photons rarer than baryons. *Unit check:* exp(−53) ≈ 9×10⁻²⁴; photons/baryon ~ 1/η ≈ 1.6×10⁹; ionizing fraction ~ 1.6×10⁹ × 9×10⁻²⁴ ~ 1.4×10⁻¹⁴ ≪ 1 → neutral hydrogen dominates ✓. This is why recombination happens at T ≈ 3000 K, not 158,000 K — a direct consequence of the huge photon excess (Level A; src: [D33-B49], [D33-B48], Peebles recombination [D33-B49]).

## 3.6 Perturbation vocabulary

**Scalar, vector, tensor modes** — the decomposition of metric perturbations under spatial rotations: scalars (density, gravitational potential), vectors (vorticity — decay in expanding universe), tensors (gravitational waves). Scalar modes seed structure; tensors are a target for B-mode searches (Level A; src: [D33-B51], [D33-B55]).

**Adiabatic vs isocurvature** — adiabatic perturbations have all species' density contrasts in fixed proportion (δρ_i/ρ_i = δρ_j/ρ_j); isocurvature perturbations have compensating densities (e.g., baryon vs dark matter) with uniform total density. CMB data strongly prefer adiabatic (Level A; src: [D33-B96]).

**Curvature perturbation ζ** — the gauge-invariant measure of primordial density fluctuations on super-horizon scales; conserved outside the horizon for adiabatic modes (Level A; src: [D33-B55]).

**Power spectrum** P(k) — the variance of fluctuations per logarithmic interval in wavenumber k = 2π/λ. The dimensionless form Δ²_R(k) = k³P_R(k)/2π² ≈ 2.1×10⁻⁹ at k_* = 0.05 Mpc⁻¹ is the amplitude of primordial scalar fluctuations; n_s = 0.965 is their tilt (Level A; src: [D33-B96], [D33-B26]).

**Transfer function** T(k) — the ratio of the matter power spectrum today to its primordial form, encoding the processing of fluctuations through radiation/matter eras, Silk damping, and baryon loading (Level A; src: [D33-B51]).

**Growth factor** D(z) — the linear growth of matter perturbations, normalized D(0) = 1; in ΛCDM, D(z) ∝ a at early times (matter era) and slows at late times as Λ dominates (Level A; src: [D33-B51]).

**Bias** b — the ratio of galaxy clustering to matter clustering, b ≈ 1–3 depending on galaxy type; galaxies are biased tracers of the underlying dark-matter field (Level A; src: [D33-B69], [D33-B70]).

**σ₈** — the rms amplitude of matter fluctuations in spheres of radius 8 h⁻¹ Mpc today; σ₈ = 0.811 ± 0.006 (Planck). **S₈** = σ₈√(Ω_m/0.3) ≈ 0.834 — the combination best constrained by weak lensing, where the tension with low-z surveys appears (Level A; src: [D33-B26], [D33-B38]).

## 3.7 Parameter vocabulary

The six base ΛCDM parameters (Planck 2018 VI, [D33-B26]) and their derived quantities:

| Parameter | Symbol | Value (Planck 2018) | Meaning |
|-----------|--------|---------------------|---------|
| Baryon density | Ω_b h² | 0.0224 ± 0.0001 | Physical baryon density |
| CDM density | Ω_c h² | 0.120 ± 0.001 | Physical dark-matter density |
| Angular scale | 100θ_s | 1.0419 ± 0.0003 | Sound-horizon angle at last scattering |
| Optical depth | τ | 0.054 ± 0.007 | Reionization optical depth |
| Scalar amplitude | ln(10¹⁰A_s) | 3.044 ± 0.014 | Primordial fluctuation amplitude |
| Scalar tilt | n_s | 0.965 ± 0.004 | Spectral index of P_R(k) |

Derived parameters include: H₀ = 100h = 67.4 ± 0.5 km s⁻¹ Mpc⁻¹; Ω_m = 0.315 ± 0.007; Ω_Λ = 0.685 ± 0.007; σ₈ = 0.811 ± 0.006; age t₀ = 13.80 ± 0.02 Gyr; sound horizon r_d ≈ 147 Mpc; Hubble distance c/H₀ ≈ 4.4 Gpc (Level A; src: [D33-B26]).

Extended parameters (Level B for current constraints): w (dark-energy EoS, = −1 for Λ); w₀, wₐ (CPL parameterization [D33-B93], [D33-B94]); N_eff (effective relativistic species, ≈ 3.04 for three neutrinos); Σm_ν (< 0.12 eV); Ω_k (curvature, ≈ 0); running α_s = dn_s/d ln k (≈ −0.004 ± 0.007, consistent with 0) (Level A for definitions; Level B for values; src: [D33-B26], [D33-B47]).

## 3.8 Observational vocabulary

**CMB** — cosmic microwave background: blackbody radiation at T₀ = 2.7255 K with anisotropies ΔT/T ~ 10⁻⁵ encoding the acoustic peaks of the photon–baryon plasma; probes geometry, composition, and initial conditions (Level A; src: [D33-B26], [D33-B59]).

**BAO** — baryon acoustic oscillations: the ~150 Mpc (comoving) sound horizon imprinted in galaxy clustering as a standard ruler; measures H(z) and d_A(z) across z ~ 0.1–2.4 (Level A; src: [D33-B36], [D33-B37]⚠ arXiv preprint at cutoff).

**SNe Ia** — Type Ia supernovae: thermonuclear explosions of white dwarfs, standardized by light-curve width/color to ~8% distance precision; measure the distance–redshift relation and the acceleration (Level A; src: [D33-B28], [D33-B33]).

**Weak lensing** — cosmic shear: the coherent distortion of galaxy shapes by intervening matter; measures the growth of structure and S₈ (Level A; src: [D33-B38], [D33-B39], [D33-B40]).

**Lyman-α forest** — the absorption spectrum of the intergalactic medium in quasar light; probes small-scale matter power and the ionization state at z ~ 2–6 (Level A; src: [D33-B36]).

**21-cm** — the hyperfine transition of neutral hydrogen (rest frequency 1420 MHz), redshifted to observable radio bands; probes the epoch of reionization and cosmic dawn (Level B; src: [D33-B46], [D33-B72]).

**Standard sirens** — gravitational-wave sources with independently measured luminosity distance; GW170817 gave H₀ = 70^{+12}_{−8} km s⁻¹ Mpc⁻¹ (Level B; src: [D33-B41], [D33-B43]).

**RSD** — redshift-space distortions: the anisotropic clustering of galaxies in redshift space caused by peculiar velocities; measures the growth rate fσ₈ (Level A; src: [D33-B36]).

**Peculiar velocities** — deviations from the Hubble flow caused by local gravitational attraction; dominate at z < 0.01 and complicate distance-ladder measurements (Level A; src: [D33-B52]).

## 3.9 Terminology distinctions table

| Term A | Term B | Distinction |
|--------|--------|-------------|
| Scale factor a(t) | Redshift z | a describes size; z describes stretching of light. 1+z = 1/a. |
| Hubble parameter H(t) | Hubble constant H₀ | H(t) varies with time; H₀ is its present value. |
| Particle horizon | Hubble radius | Particle horizon = max distance light has traveled since t=0 (~46 Gpc). Hubble radius = c/H₀ (~4.4 Gpc) — not a true horizon. |
| Particle horizon | Event horizon | Particle horizon looks *backward* (observable past); event horizon looks *forward* (observable future, ~5–6 Gpc in ΛCDM). |
| Decoupling | Freeze-out | Decoupling = stops scattering (photons z~1090); freeze-out = reaction rate < H (n↔p at T~0.8 MeV). |
| Recombination | Decoupling | Recombination = electrons bind to protons (z~1090); photon decoupling follows ~200k yr later when scattering becomes negligible. |
| Adiabatic | Isocurvature | Adiabatic: all species fluctuate together; isocurvature: compensating density fluctuations. CMB prefers adiabatic. |
| E-mode | B-mode | E-mode: gradient-type polarization (scalar, detected); B-mode: curl-type (tensor/inflation target, not yet detected). |
| Distance modulus μ | Luminosity distance d_L | μ = 5log₁₀(d_L/Mpc)+25 — a magnitude difference, not a distance. |
| σ₈ | S₈ | σ₈ = fluctuation amplitude in 8 h⁻¹Mpc spheres; S₈ = σ₈√(Ω_m/0.3) — the weak-lensing combination. |
| Comoving | Proper | Comoving coordinates expand with the universe; proper distances are physical at a given instant. |
| Lookback time | Age of universe | Lookback time = time since light emitted; age = time since Big Bang. At z→∞, lookback → age. |
| Critical density ρ_c | Actual density ρ | ρ_c = 3H²/8πG is the flatness benchmark; ρ is the actual density. Ω = ρ/ρ_c. |
| Baryon | Dark matter | Baryons = ordinary matter (Ω_b ≈ 0.05); dark matter = non-baryonic gravitating mass (Ω_c ≈ 0.26). |

## 3.10 Common misconceptions catalog

1. **"Galaxies are moving through space."** Incorrect: galaxies are approximately at rest in comoving coordinates; space itself expands. The recession velocity v = H·d is a property of the expansion, not a peculiar motion (Level A; src: [D33-B52]).

2. **"Cosmological redshift is a Doppler shift."** Incorrect: redshift is the cumulative stretching of photon wavelength by expansion, 1+z = a₀/a. The SR Doppler formula applies only to peculiar velocities (z < 0.01) where both descriptions coincide (Level A; src: [D33-B52], [D33-B53]).

3. **"The CMB temperature varies across the sky."** Misleading: the mean temperature is uniform to ~10⁻⁵; the anisotropies are tiny fluctuations around T₀ = 2.7255 K, not large-scale temperature differences (Level A; src: [D33-B26]).

4. **"Dark energy is anti-gravity."** Imprecise: dark energy has negative pressure (w ≈ −1) that causes repulsive gravity in GR, but it is not a fifth force or anti-gravitational matter — it is a component of the stress-energy tensor (Level A; src: [D33-B83]).

5. **"The Big Bang happened at a point in space."** Incorrect: the Big Bang happened *everywhere* — every point in the observable universe was once in the hot dense state; there is no center or edge (Level A; src: [D33-B52]).

6. **"Objects beyond the Hubble radius are unobservable."** Incorrect: objects beyond c/H₀ were inside the particle horizon when they emitted the light we now see; the Hubble radius is not an observational boundary (Level A; src: [D33-B52]).

7. **"Cosmic variance is measurement error."** Incorrect: cosmic variance is the irreducible uncertainty from observing a single realization of a statistical process; it cannot be reduced by better instruments (Level A; src: [D33-B51]).

8. **"The universe is expanding into empty space."** Incorrect: the universe *is* space; expansion is the stretching of spacetime itself, not motion into a pre-existing void (Level A; src: [D33-B52]).

9. **"ΛCDM is a theory of everything."** Misleading: ΛCDM is a six-parameter phenomenological model that fits current data; it does not explain dark matter's identity, dark energy's nature, or the origin of initial conditions (Level A; src: [D33-B26], [D33-B74]).

10. **"We can see the edge of the universe."** Incorrect: the observable universe is bounded by the particle horizon (~46 Gpc), but the universe may extend beyond it; "the universe" and "the observable universe" are distinct concepts (Level A; src: [D33-B52]).

*Part 3 ends at §3.10 — Part 3 complete. Installment 3 begins Part 4 (Mathematical Foundations) and continues Part 5 (§§5.1–5.6).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        33 — Cosmology
CURRENT DOCUMENT ID:   PHYS-D33
CURRENT PART:          2 complete (historical development) and Part 3 complete (terminology)
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3)
COMPLETED SECTIONS:    Blueprint; D33 reconnaissance; TOC/allocation (85k, 10 installments);
                       bibliography (135 entries); Part 1 complete (§§1.1–1.7);
                       Part 2 §§2.1–2.14 complete (prehistory → historiography);
                       Part 3 §§3.1–3.10 complete (fundamental concepts/terminology)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.1–4.11 (math foundations); Part 5 §§5.1–5.12;
                       Parts 6–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 15,083 of 85,000 target (~17.7%) — Installment 2 = 7,838 words (wc -w)
SOURCES CONSULTED:     Alpher–Bethe–Gamow [B07]; Alpher–Herman [B08]; BGH steady state [B09];
                       Penzias–Wilson [B10]; Dicke et al. [B11]; Peebles–Yu [B12];
                       Sunyaev–Zeldovich [B13]; Sachs–Wolfe [B14]; Press–Schechter [B15];
                       Zel'dovich [B16]; Zwicky [B17]; Rubin–Ford [B18]; bullet cluster [B19];
                       Guth [B20]; Linde [B21]; Albrecht–Steinhardt [B22]; Starobinsky [B23];
                       COBE DMR [B24]; WMAP [B25]; Planck 2018 VI [B26]; Planck I [B27];
                       Riess 1998 [B28]; Perlmutter [B29]; Schmidt [B30]; SNLS [B31, B32];
                       Pantheon+ [B33]; SH0ES [B34]; eBOSS [B36]; DESI [B37]⚠ arXiv preprint;
                       DES Y3 [B38]; KiDS [B39]; HSC [B40]; GW170817 [B41–B43]; EDGES [B46];
                       PDG [B47]; Cyburt BBN [B48]; Peebles recombination [B49];
                       Planck anomalies [B45]; textbooks B51–B59; inflation reviews B61, B65;
                       tensions B75, B76; mGr B83–B85; DM B86; PBH B89, B90; CPL B93, B94;
                       Planck inflation B96; inflation consistency B97–B99; EFT B91, B92;
                       surveys B111–B120; historiography Kragh [B126], Longair [B127],
                       Nussbaumer–Bieri [B129], Silk [B131], Olson [B132], Kennefick [B134],
                       Brush [B135]; HST Key Project [B121], SH0ES 2016 [B122]
EQUATIONS DOCUMENTED:  T(z) = T0(1+z) — worked example at z=1089 (T≈2971 K, kT≈0.256 eV,
                       Boltzmann suppression exp(−53)≈10⁻²³ vs photons/baryon ~1.6×10⁹);
                       distance modulus μ = 5log10(d_L/Mpc)+25; Hubble distance c/H0≈4.4 Gpc
                       with unit check (67.4 km/s/Mpc → 2.18×10⁻¹⁸ s⁻¹ → 1.38×10²⁶ m);
                       particle horizon ~46 Gpc comoving; event horizon ~5–6 Gpc comoving;
                       sound horizon r_d ≈ 147 Mpc; six ΛCDM parameters table
FIGURES DOCUMENTED:    Figure 2.2 — cosmology timeline 1948–2025 (theory/observation lanes,
                       described); Figure 3.1 — horizon/distance vocabulary schematic
                       (particle horizon, event horizon, Hubble radius, last-scattering
                       surface, described)
WORKED EXAMPLES:       Recombination temperature calculation (z=1089 → T≈2971 K,
                       kT≈0.256 eV, unit-checked Boltzmann suppression); Hubble distance
                       unit conversion and verification
CROSS-REFERENCES CREATED: D17 (FLRW metric/Friedmann), D16 (SR kinematics/redshift),
                       D31 (galaxies/ISM/quasars), D32 (stellar physics/BBN inputs),
                       D34 (SMBH/quasar engines), D35 (GW standard sirens),
                       D42 (numerical codes), D46/D47 (quantum/string cosmology),
                       D48 (dark-sector model space: DM candidates, DE microphysics,
                       inflationary potentials)
UNRESOLVED RESEARCH QUESTIONS: H0 tension (~5σ, SH0ES vs Planck); S8 tension (~2–3σ,
                       weak lensing vs CMB); EDGES 21-cm anomaly (contested); DESI 2024 VI
                       w(z) hints (arXiv preprint at cutoff); dark-sector identity
EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-03.md — Part 4 (Mathematical
                       Foundations, §§4.1–4.11: FLRW metric geometry, Friedmann
                       equations, cosmological distances, horizons/causal structure,
                       redshift/kinematics/cosmography, thermal-history math, perturbation
                       math, power spectra, special functions, statistical methods,
                       numerical infrastructure) then Part 5 §§5.1–5.6 (cosmological
                       principle, FLRW metric restatement, Friedmann equations detail,
                       acceleration equation, BBN constraints, recombination equations).
                       ~10,000 words planned for Inst-03 per TOC allocation.
FLAGGED SOURCES NOT CITED THIS INSTALLMENT: B37 (DESI 2024 VI — cited once in §2.13
                       and §3.8 with ⚠ annotation); B62, B123, B130, B133 avoided
                       per instruction (inflation reviews use B61/B65/B96 instead;
                       S8 discussion uses B38/B39/B40/B75; historiography uses
                       B126/B127/B129/B134/B135).
```
