---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "8,035 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 4"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "Classical electromagnetism, quantum mechanics (introductory), nuclear decay,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      8,035 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Exponential attenuation and decay laws; Fourier analysis;
                        Poisson statistics; variational optimization; Monte Carlo methods;
                        k-space formalism; cavity theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental and protocol material developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 38, 60; ICRP Publications 60, 103, 116;
                        IAEA TRS-398; AAPM task-group reports
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Haacke; McRobbie; Kremkau; Zagzebski; ter Haar
KNOWN LIMITATIONS:      Installments 5–14 pending; Parts 5–14 incomplete;
                        Part 4 completed in full within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-05.md (Part 5 — fundamental laws, principles, equations)
```

**Installment:** 04 · **Parts covered:** Part 4 (complete — §§4.1–4.11) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–3: Parts 1–3 are complete; Part 3 established the dosimetric and imaging vocabulary; this installment supplies the mathematical machinery — attenuation and decay laws, transport equations, statistics, Monte Carlo, transform methods, optimization, and dose-engine algorithms — that Parts 5–9 will apply to the physical laws and clinical systems developed there.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Part 4 is the mathematical spine of the treatise. Its governing equations are rarely solved exactly — yet every clinical answer rests on the structures developed here. The part has three tiers. Sections 4.1–4.4 treat the *exact* structures — exponential attenuation and decay, transport equations at introductory level, and stochastic counting statistics — which are Level A physics. Sections 4.5–4.7 treat the *algorithmic* structures — Monte Carlo, the MRI k-space formalism, and convolution/deconvolution — Level A mathematics with Level B–C implementation details. Sections 4.8–4.11 treat the *computational* structures — optimization, integral transforms, matrix reconstruction, and dose-engine algorithms — where the mathematics is exact but clinical deployment involves approximations and uncertainties that are flagged throughout. Every equation is given with its domain of validity; every numerical coefficient carries an evidence level; every algorithm its verification status.

## 4.1 Attenuation laws

### 4.1.1 Exponential attenuation I(x) = I₀e^(−μx)

The attenuation of a collimated photon or charged-particle beam through a homogeneous medium is governed by the Beer–Lambert–Bouguer law. For uncharged primary radiation of linear attenuation coefficient μ (units m⁻¹ or cm⁻¹), the uncollided fluence — the fraction of primary particles that have suffered no interaction — falls as

I(x) = I₀ e^(−μx)  [Level A]

where I₀ is the incident intensity and x the path length. The derivation is elementary and exact: the probability of interaction in a thin slab dx is μ dx, independent of the history of prior traversals (memorylessness of Poisson processes — §4.4), so the survival probability S(x) satisfies dS/dx = −μS with S(0) = 1, giving S(x) = e^(−μx). The mass attenuation coefficient μ/ρ (units m² kg⁻¹; conventionally cm² g⁻¹) is the tabulated quantity, because it is independent of the physical state of the medium; the linear coefficient follows as μ = (μ/ρ)·ρ. For mixtures and compounds, mass coefficients are additive by mass fraction: (μ/ρ)_mix = Σ w_i (μ/ρ)_i — the Bragg additivity rule, which holds because interaction probabilities are per-atom and mass fractions weight the atomic inventory [D40-B67, B70, B92, Level A].

Three points of interpretation matter for medical physics. First, μ is an *interaction* coefficient, not an *absorption* coefficient: a Compton-scattered photon still carries most of its energy and continues through the medium, so attenuation overestimates energy deposition. The correct coefficient for energy transfer is μ_tr/ρ and for local energy absorption μ_en/ρ (§3.2.3–3.2.4; full development in Part 5, §5.2) [D40-B67, Level A]. Second, the law is exact only for the *narrow-beam* (good-geometry) condition, in which scattered radiation is excluded from the detector by collimation or distance — which is precisely the geometry of narrow-beam attenuation measurements and the geometry implicitly assumed when attenuation coefficients are tabulated (NIST XCOM, [D40-B111, Level A]). Third, for *charged* particles the situation differs fundamentally: charged particles lose energy continuously via many small Coulomb interactions, so their range is finite and approximately deterministic rather than exponential; the exponential law applies to neutral radiation (photons, neutrons) [Level A].

### 4.1.2 Narrow vs wide beam attenuation

Real beams are not narrow. In a *wide-beam* (broad-beam) geometry, scattered photons produced by interactions upstream of the detector reach the detector and are counted as transmitted. The measured transmission therefore exceeds e^(−μx), and the discrepancy grows with depth and with the scattering-to-primary ratio. The standard treatment introduces the **build-up factor** B(x,E) — the ratio of total dose (primary + scattered) to primary-only dose at depth x for photon energy E — so that the broad-beam transmission is

I_wide(x)/I₀ = B(x,E) · e^(−μx)  [Level A as definition; Level B for tabulated values]

Build-up factors are largest at low photon energies (photoelectric dominance produces abundant low-energy scattered photons that may themselves be absorbed nearby — net effect depends on medium) and at large depths, and are tabulated in shielding and dosimetry references for concrete, lead, and water [D40-B63, B91, Level B]. The practical consequence: penetration curves measured in a water phantom without narrow-beam collimation are broad-beam curves, and percent depth-dose data used clinically are broad-beam quantities. Conversely, narrow-beam coefficients are the correct input when a calculation separately models the scattered component (as in superposition dose algorithms, §4.11.2) — using broad-beam data there double-counts scatter [D40-B67, B68, Level A].

For neutrons the picture generalizes: attenuation coefficients are tabulated per energy group, and the buildup-factor concept is replaced by transport calculations because neutron scattering is far more isotropic and energy-degrading than photon scattering [D40-B91, Level B].

### 4.1.3 Half-value layer (HVL)

The **half-value layer** is the thickness of material that reduces the (narrow-beam) intensity to one-half:

HVL = ln 2 / μ ≈ 0.693/μ  [Level A]

and for n successive layers the transmission is (1/2)^n. The HVL is the standard clinical descriptor of beam penetration: orthovoltage beams are specified by HVL in millimeters of aluminum or copper; megavoltage photon beams by their mean energy proxy (the "MV" label approximates but does not equal the mean energy — see §3.1.3 caveats and Part 5); brachytherapy sources by HVL in lead or concrete; and diagnostic filters by their effect on HVL [D40-B67, B70, Level A for definition; Level B for typical tabulated HVLs]. Because HVL is defined for a specific beam quality and medium, it is not a universal constant of the radiation — two linacs both labeled "6 MV" can have measurably different HVLs, which is why TG-51-style protocols specify beam-quality specification by both nominal energy and measured HVL or %dd(10) [D40-B39, Level A].

### 4.1.4 Tenth-value layer (TVL)

The **tenth-value layer** TVL = ln 10/μ ≈ 3.322·HVL reduces intensity by a factor of ten and is the natural unit for shielding calculations, where attenuation requirements are expressed in orders of magnitude [D40-B63, B91, Level A]. For broad beams the effective TVL increases with thickness because buildup factor grows with depth — a standard complication in NCRP-style shielding design (§5.9, Part 9 §9.8), where conservative practice uses measured or computed broad-beam TVLs for the first few TVLs and asymptotic narrow-beam values beyond [D40-B63, Level B].

### 4.1.5 Build-up factors and charged-particle equilibrium

Two distinct "buildup" phenomena must not be conflated. **Radiation buildup** (§4.1.2) is the accumulation of scattered photons with depth. **Dose buildup** is the rise of absorbed dose from its surface value to a maximum at d_max, caused by finite secondary-electron range: kerma is maximal at the surface (fluence maximal) but dose requires secondary electrons in equilibrium, taking roughly one electron range — for a 6 MV beam, d_max ≈ 1.5 cm in water [Level B]. Under **transient charged-particle equilibrium** (TCPE) — secondary electrons in local equilibrium but not full CPE because the photon-fluence gradient over one electron range is non-negligible — dose equals collision kerma times a small correction; this is the regime of most megavoltage depth-dose calculations [D40-B92, B51, Level A for the concept; Level B for d_max values]. The distinction matters clinically: planning systems compute dose, not kerma, and the buildup region is where pencil-beam and convolution algorithms err most (§4.11).

**Worked Example 4.1 — narrow-beam attenuation and unit check.** A ⁶⁰Co beam (mean photon energies 1.17 and 1.33 MeV) traverses water. Using the NIST XCOM mass attenuation coefficient for water at 1.25 MeV, μ/ρ ≈ 0.063 cm² g⁻¹ [D40-B111, Level A — tabulated constant]. *Step 1 — linear coefficient:* μ = (μ/ρ)·ρ = 0.063 cm² g⁻¹ × 1.00 g cm⁻³ = 0.063 cm⁻¹. *Unit check:* (cm² g⁻¹)(g cm⁻³) = cm⁻¹ ✓. *Step 2 — TVL:* TVL = ln 10/μ = 2.303/0.063 = 36.6 cm. *Step 3 — transmission at 20 cm depth:* T = e^(−μx) = e^(−0.063×20) = e^(−1.26) = 0.284, i.e., 28.4% of primary fluence survives uncollided at 20 cm. *Step 4 — clinical interpretation:* measured percent depth dose at 20 cm for a ⁶⁰Co beam is ~30–35% [Level B — broad-beam measurement exceeds the narrow-beam primary transmission because scattered photons contribute], consistent with the buildup-factor correction of §4.1.2. *Note:* the narrow-beam calculation gives the *primary* transmission only; clinical depth-dose includes buildup and is measured, not computed from μ alone.

## 4.2 Exponential decay

### 4.2.1 N(t) = N₀e^(−λt)

Radioactive decay is a Poisson process: each nucleus decays independently with a constant probability per unit time λ (the decay constant, s⁻¹). For a population N(t) large enough that the stochastic fluctuations of individual decays are negligible, the mean population obeys

N(t) = N₀ e^(−λt),  A(t) = λN(t) = A₀ e^(−λt)  [Level A]

The decay law is *statistical*: it describes ensemble averages, and for small N the actual population fluctuates — this is the origin of counting-statistics noise in nuclear medicine imaging (§4.4) [D40-B91, Level A]. For a pure isotope, λ and the half-life T½ are related by λ = ln 2/T½; mean lifetime τ = 1/λ = T½/ln 2. Decay constants span ~50 orders of magnitude in nature (from ~10⁻¹⁹ s⁻¹ for U-238 to ~10²³ s⁻¹ for prompt resonances), which is why medical radionuclides occupy a narrow, convenient window (minutes to days) [Level A].

### 4.2.2 Half-life T½ = ln2/λ

The half-life is the time for activity to fall by a factor of two and is the practical descriptor of radionuclide identity. Successive half-lives give the fraction remaining (1/2)^n; for non-integer times the exponential must be used — a common clinical error is linear interpolation between half-life points [D40-B69, Level A for the math; Level B for typical T½ values]. For a diagnostic radionuclide such as ⁹⁹ᵐTc (T½ = 6.01 h [Level A — evaluated nuclear data]), decay during a 30-minute uptake interval reduces activity by ~6%, a correction routinely applied in quantitative PET/SPECT [D40-B69, B72, Level B].

### 4.2.3 Activity A = λN

**Activity** A = λN (Bq = s⁻¹; 1 Ci = 3.7×10¹⁰ Bq) is the decay rate — the number of nuclear transformations per second [D40-B91, Level A]. Specific activity (Bq per unit mass of element or compound) determines the specific dose delivered by radiopharmaceuticals and is a key design parameter for therapy isotopes (e.g., ¹⁷⁷Lu, ¹³¹I, ²²⁵Ac) developed in Part 7 §7.9 and Part 9 §9.7 [D40-B99, B65, Level A for definition]. The **cumulated activity** Ã = ∫A(t)dt and the **time-integrated activity coefficient** ã = Ã/A₀ — vocabulary established in §3.5 — follow directly from the decay law when no biological clearance acts: Ã = A₀/λ_eff for effective removal rate λ_eff = λ_phys + λ_bio [D40-B64, B65, Level A].

### 4.2.4 Branching ratios

Real decays branch: a parent may decay to several daughter states, each with its own probability. The **branching ratio** b_i = λ_i/λ_total gives the fraction via channel i, with Σ b_i = 1 [Level A]. Branching matters clinically two ways. First, imaging: only decays producing the detected emission count — ¹²³I decays ~83% by electron capture to ¹²³Te (the useful 159 keV γ-ray) and the rest by β⁺ emission (Level B — evaluated data), so the detected rate is a branching-weighted fraction of activity and quantitative SPECT applies branching corrections. Second, dosimetry: MIRD formalism assigns cumulated activity per source organ per emission [D40-B64, B65, Level A].

### 4.2.5 Secular vs transient equilibrium

When a radioactive parent decays to a radioactive daughter, the daughter activity evolves according to the Bateman equations (full treatment deferred to Part 5, §5.5; here the equilibrium limits). For daughter D with decay constant λ_D produced at rate λ_P·N_P from parent P:

N_D(t) = (λ_P N_P(0))/(λ_D − λ_P) · (e^(−λ_P t) − e^(−λ_D t))  [Level A — Bateman solution, single chain]

Three regimes: **secular equilibrium** (λ_P ≪ λ_D, i.e., parent half-life ≫ daughter half-life) — daughter activity equals parent activity after a brief ingrowth (≈ several daughter half-lives); **transient equilibrium** (λ_P < λ_D but comparable) — daughter activity exceeds parent's by a constant factor λ_D/(λ_D − λ_P); and **no equilibrium** (λ_P > λ_D) — daughter activity peaks early and falls with the parent (Level A for the math). Medical relevance: generator-produced ⁹⁹ᵐTc (from ⁹⁹Mo, T½ = 66 h vs 6 h — transient-to-near-secular ingrowth in the eluate vial), in vivo daughter ingrowth for dosimetry of decay chains (e.g., ²²⁵Ac α-chain, ²²³Ra), and equilibrium considerations in radioactive-source strength specification [D40-B69, B72, Level B].

**Worked Example 4.2 — activity decay and unit check.** A ⁹⁹ᵐTc dose contains A₀ = 740 MBq (20 mCi) at calibration time t = 0. Compute the activity 24 h later and the fraction decayed. *Given:* T½ = 6.01 h [Level A]; λ = ln 2/T½ = 0.6931/6.01 = 0.1153 h⁻¹. *Step 1:* 24 h = 24/6.01 = 3.993 half-lives ≈ 4 half-lives, so the activity has fallen by ~(1/2)^4 ≈ 1/16. *Step 2 (exact):* A(24 h) = 740 MBq × e^(−0.1153 × 24) = 740 × e^(−2.767) = 740 × 0.0628 = 46.5 MBq. *Unit check:* λ has units h⁻¹, t in h, exponent dimensionless; result in MBq ✓. *Clinical note:* this is why ⁹⁹ᵐTc doses must be assayed at administration time and why a "20 mCi" generator eluate cannot be used 24 h later; residual ~6% activity also means residual dose to the patient is negligible but not zero [Level B for clinical practice].

## 4.3 Differential equations of radiation transport

### 4.3.1 The Boltzmann transport equation (introductory)

The fundamental equation governing neutral-particle transport through matter is the **linear Boltzmann transport equation** for the angular flux φ(r⃗, Ω⃗, E, t) — the particle density per unit energy per unit solid angle:

∂φ/∂t + Ω⃗·∇φ + Σ_t(r⃗,E) φ = q_scatter + q_source  [Level A — standard form]

where Σ_t = Σ_s + Σ_a is the macroscopic total (scatter + absorption) cross-section, q_scatter = ∫∫ Σ_s(E→E′, Ω→Ω′) φ(E′,Ω′) dΩ′ dE′ is the scattering source — the gain term coupling all incoming directions and energies — and q_source is the external source term. The equation is *integro-differential*: transport (left side, a streaming operator) coupled to a nonlocal gain integral over the full energy-angle space. No closed-form solution exists for any realistic geometry, which is why the field has developed three solution families: **analytical/approximate** (attenuation laws of §4.1, PDD data), **deterministic numerical** (discrete ordinates S_N, spherical harmonics P_N — condensed-history and diffusion approximations), and **stochastic** (Monte Carlo, §4.5) [D40-B50, B51, Level A for the equation; Level B for solution families].

### 4.3.2 Continuity equation

The left-hand side of the transport equation is a continuity law: ∂φ/∂t is the rate of change of particle density, Ω⃗·∇φ is the net streaming (flux divergence), and Σ_t φ is the rate of loss by interaction. In steady state (∂φ/∂t = 0), which covers essentially all clinical beams (beam pulses are short compared to transport times in tissue), the equation reduces to a balance: streaming in = interaction loss + scattering gain + source. This structure is the mathematical reason depth-dose curves have their observed shape — exponential-like attenuation modulated by buildup from the scattering source term [D40-B67, B68, Level A].

### 4.3.3 Interaction loss terms

The loss term −Σ_t φ removes particles from the beam by *any* interaction, including scattering. This is why the narrow-beam law of §4.1.1 uses μ (total attenuation) while dose calculations must separate Σ_s (scatter out of the beam but energy retained) from Σ_a/Σ_en (energy locally deposited). The distinction is the entire content of the kerma–dose–fluence chain of §3.2: fluence is governed by Σ_t, energy transfer by Σ_en, local absorption by Σ_a [Level A]. For charged particles the transport equation simplifies: because Coulomb interactions are numerous and small-angle, the Boltzmann equation reduces to the **Fokker–Planck / condensed-history** form with continuous slowing-down plus occasional large-angle "hard" collisions (δ-rays) treated stochastically — the conceptual basis of all electron-transport Monte Carlo (EGSnrc, Geant4, MCNP [D40-B107, B50]) and of the CSDA range approximation used in analytical electron dosimetry [D40-B112, Level A for the framework].

### 4.3.4 Gain/scatter source terms

The scattering source q_scatter makes the equation integro-differential and is responsible for the computational difficulty of photon transport. In deterministic methods it is handled by discretizing energy and angle (S_N); in Monte Carlo it is handled by sampling the scattering kernel stochastically. For dose calculation, the crucial simplification is that under conditions where scatter can be treated as a slowly-varying spatial function, the transport problem reduces to a *convolution* of the primary energy-release distribution with a scatter kernel — the mathematical basis of superposition and collapsed-cone dose algorithms (§4.11.2–4.11.3) [D40-B50, B67, Level A]. The failure of this approximation in high-gradient and small-field geometries is precisely the domain of small-field dosimetry (TRS-483 [D40-B52]) and MC verification (§4.11.4, Part 8 §8.5) [Level B].

## 4.4 Stochastic processes

### 4.4.1 Poisson counting statistics

Every radiation measurement is a counting experiment: detector events arrive randomly in time, and the count N in time T follows (to excellent approximation) a Poisson distribution with mean μ = λT: P(N) = e^(−μ) μ^N/N!. The Poisson distribution has the remarkable property that **variance equals mean**: Var(N) = σ² = N, so the standard deviation is σ = √N and the relative uncertainty is σ/N = 1/√N [Level A]. For a count of 10⁶, relative uncertainty is 0.1%; for 100 counts, 10%. This single formula explains why low-count nuclear medicine images are noisy (PET images routinely have ~10⁵–10⁷ true coincidence counts per bed position [Level B]), why long acquisitions improve SNR only as √t (four times the time halves the relative noise), and why dosimetry — which measures charge, not counts — still reduces to the same statistics through the ionization process [D40-B51, Level A for the math; cross-ref D04/D41].

For two independent measurements, uncertainties combine in quadrature; for products and quotients, (σ_f/f)² = (σ_a/a)² + (σ_b/b)² [Level A]. Applied to the correction-factor chain of ionization-chamber dosimetry (P_ion, P_pol, P_tp, P_stem, P_cel, P_wall, P_gr — each with Type A/B uncertainty [D40-B38, B39, Level A]), these rules produce the uncertainty budgets required by modern protocols [D40-B51, Level B].

### 4.4.2 Detector dead time

Real detectors cannot count infinitely fast: after each event there is a **dead time** τ during which subsequent events are lost (non-paralyzable) or extend the dead period (paralyzable). For observed rate m and true rate n: non-paralyzable, m = n/(1 + nτ) ⟹ n = m/(1 − mτ); paralyzable, m = n e^(−nτ) (transcendental) [Level A]. Dead time matters when count rates approach 1/τ — for NaI well counters τ ~ 1 μs limits rates to ~10⁵–10⁶ cps before corrections exceed a few percent; for modern digital PET detectors with ~10–20 ns coincidence windows, pileup and dead-time corrections are central to quantitative accuracy at high activities [D40-B72, Level B]. Medical-physics practice: keep count rates below the specified linear range, or apply manufacturer dead-time corrections validated by decaying-source measurements (the classic two-source or decaying-source method [D40-B51, Level B]).

### 4.4.3 Chi-square statistics

The chi-square statistic χ² = Σ (O_i − E_i)²/σ²_i quantifies goodness-of-fit, with degrees of freedom ν = N − p (N data points, p fitted parameters). For Poisson data with large counts, σ²_i ≈ O_i. The reduced chi-square χ²/ν ≈ 1 indicates a consistent fit; values ≫1 indicate model inadequacy, values ≪1 indicate overestimated uncertainties [Level A]. In medical physics χ² underlies: least-squares fitting of calibration curves (ion-chamber dose vs reading, well-counter efficiency vs energy), goodness-of-fit tests for decay-curve analysis (half-life determination), and — less commonly but increasingly — likelihood-ratio tests in AI-assisted reconstruction validation [Level B].

### 4.4.4 Error propagation in dosimetry

The dosimetric measurement chain — electrometer reading M corrected by factors P_i to yield dose D_w = M·k_Q·P_TP·P_ion·... — propagates uncertainties multiplicatively: (σ_D/D)² = (σ_M/M)² + Σ(σ_Pi/Pi)² + (σ_kQ/kQ)² [Level A — standard propagation]. Dominant contributions are typically k_Q (beam-quality conversion factor, ~0.5–1% [D40-B39, B100, Level B]) and P_ion at high dose-per-pulse (FLASH-relevant; the recombination correction becomes large and model-dependent at ultra-high dose rates [Level D — active research; FLASH mechanism unresolved]). The metrological endpoint is traceability to primary standards: air kerma via free-air chambers (Co-60), absorbed dose to water via calorimetry or graphite/Al chambers, with the calibration chain primary lab → ADCL → clinic documented per BIPM SI conventions [D40-B115, B38, Level A].

**Worked Example 4.3 — Poisson statistics with unit checks.** A SPECT acquisition records N = 250,000 total counts in a projection. (a) What is the 1σ uncertainty on the total counts and on a regional count of 2,500? (b) How long must acquisition be extended to reduce regional relative uncertainty from 2% to 1%? *Step 1:* σ_total = √N = √250,000 = 500 counts; relative = 500/250,000 = 0.2%. *Step 2:* σ_region = √2500 = 50 counts; relative = 50/2500 = 2.0%. *Step 3:* relative uncertainty scales as 1/√N; to halve it, quadruple the counts: need 10,000 regional counts → total 1,000,000 counts → acquisition time ×4 (from the implied base time). *Unit check:* counts are dimensionless; σ has units of counts ✓; time scaling assumes constant count rate [Level A]. *Clinical note:* this √N law is why SPECT acquisitions of 15–30 min are standard and why dose reduction trades directly against noise [D40-B69, Level B].

## 4.5 Monte Carlo method

### 4.5.1 Random sampling and estimators

The Monte Carlo (MC) method estimates integrals and solves transport problems by random sampling: simulate N independent particle histories, each a sequence of random free paths, interaction types, and scattering angles sampled from the relevant cross-section distributions, and average the quantity of interest over histories [Level A]. For a quantity Q estimated as the mean of per-history scores q_i, the estimator Q̂ = (1/N)Σq_i is unbiased, and its variance σ²_Q̂ = Var(q)/N decreases as 1/N — the signature MC convergence rate that distinguishes it from deterministic methods (typically faster than 1/N for smooth problems, but MC handles arbitrary geometry without meshing approximations) [Level A; computational-methods detail deferred to D42]. The statistical uncertainty of an MC result is σ_Q̂ = s/√N where s is the sample standard deviation of the per-history scores — computed from the simulation itself, which is why MC results carry their own error bars [D40-B50, Level A].

### 4.5.2 Variance reduction techniques

Analog MC (simulate every interaction as it would physically occur) is often too slow for rare events — e.g., the probability that a photon reaches a small detector voxel. Variance reduction trades bookkeeping for efficiency:

- **History weighting**: each history carries a statistical weight w (survival probability product); scores are weighted sums rather than counts. Essential for deep-penetration and small-field problems [Level A].
- **Splitting/Russian roulette**: when a particle enters a region of interest, split it into several copies (each with reduced weight); when it leaves, play Russian roulette to kill it probabilistically. Concentrates computing where it matters [Level A].
- **Forced collisions / exponential transformation**: force at least one collision per geometry or transform the free-path sampling to remove exponential tails — standard in condensed-history electron transport [D40-B50, Level B].
- **Correlated sampling**: use the same random seeds for perturbed systems to cancel common-mode variance — used for sensitivity/gradient estimation in optimization (relevant to §4.8 and robust planning) [Level B].

### 4.5.3 Pseudo-random number generators

MC requires uniform random numbers; in practice these are **pseudo-random** — deterministic sequences with statistical properties indistinguishable from true random at the sample sizes used. Modern generators (Mersenne Twister, xorshift128+, PCG) have periods ≫ 10⁶⁰⁰ and pass standard test suites; the concern in medical-physics MC is not randomness quality but *initialization independence* — different seeds must produce statistically independent ensembles. Validation practice: run the same problem with multiple seeds and confirm results agree within quoted σ [D40-B50, Level B; V&V methodology cross-ref D42]. The deeper issue is *reproducibility*: a published MC dose must specify code version, physics list, cross-section library (ENDF/B-VIII, EPDL, XCOM-derived), geometry, number of histories, and seed policy — the V&V framework formalized in the IAEA MC guide [D40-B50, Level A].

### 4.5.4 Convergence diagnostics

MC convergence is assessed by batching histories: split N into K batches, check batch means scatter consistently with their standard errors (batch-means method). Convergence means the quoted σ meets clinical tolerance — typically 1–2% for commissioning, 0.5% or better for benchmarks [Level B]. Diagnostics: the figure of merit FOM = 1/(R²·T) (relative error R, CPU time T) for comparing codes and variance-reduction schemes; and χ² tests on batch means [D40-B50, Level B]. Ultimately, agreement with ion-chamber measurement within combined uncertainties is the validation — MC is a calculation (Part 8 §8.5; k_Q formalism [D40-B100, Level A]).

**Figure 4.1 — schematic description.** A conceptual diagram of an MC photon history in a patient phantom: a primary photon emitted from a source traverses tissue (free path sampled exponentially from Σ_t), undergoes Compton scatter at a sampled interaction point (direction and energy sampled from the Klein–Nishina distribution), produces a recoil electron that itself undergoes multiple Coulomb scattering and ionization losses (condensed history), and the scattered photon continues until absorption or escape. The figure annotates the three variance-reduction hooks — weight w at each collision, Russian-roulette decision at low weight, splitting at detector boundaries — illustrating how analog physics is preserved while computational effort is concentrated. [Figure to be rendered in final document; described per standards.]

## 4.6 k-space formalism (MRI)

### 4.6.1 Fourier encoding principles

MRI's central mathematical object is the spatial encoding of nuclear-magnetization signal into **k-space**, the spatial-frequency domain. After RF excitation tips the net magnetization M_xy into the transverse plane, magnetic-field gradients G_x, G_y, G_z are applied; the precessing transverse magnetization accumulates phase φ = γ∫B_z(t)dt proportional to position, so each voxel's signal is phase-shifted by an amount linear in its coordinates [Level A — Bloch-equation consequence, full derivation Part 5 §5.6]. The measured signal as a function of gradient moment is the **Fourier transform** of the object: S(k) = ∫∫ ρ(x,y) e^(−i2π(k_x x + k_y y)) dx dy, where k = (γ/2π)∫G(t)dt is the spatial-frequency coordinate traversed by the gradient [D40-B81, B82, Level A]. Image reconstruction is then the inverse Fourier transform — this is why MRI is inherently a Fourier-domain modality and why all its artifacts (aliasing, truncation, Gibbs ringing) are Fourier artifacts [Level A].

### 4.6.2 Phase accrual in gradients

The phase accumulated by a spin at position r⃗ during a gradient pulse is φ = γ∫G(t)·r⃗ dt (weak-gradient limit, where precession offset Δω = γG·r⃗ is small). The **k-space coordinate** k⃗ = (γ/2π)∫G⃗(t)dt shows that k-space position is set by the *time integral* of gradient — the area under the waveform — not its instantaneous value. This is why: (a) resolution ∝ k_max, typically Δx ≈ 1/(2k_max); (b) FOV = 1/Δk where Δk is k-space sampling spacing (Nyquist); and (c) waveforms are designed in k-space trajectory space first, then converted to time-domain gradients — the modern trajectory-design paradigm of spiral, radial, and EPI sequences [D40-B81, B83, Level A]. Flow and motion encode as phase errors — the origin of flow artifacts and motion-sensitivity techniques [Level B].

### 4.6.3 Sampling trajectories (Cartesian, radial, spiral, EPI)

The trajectory k⃗(t) is a design choice with trade-offs between speed, robustness, and reconstruction complexity:

- **Cartesian** (raster): fill k-space line by line; simplest reconstruction (2D FFT), slowest for 3D.
- **Radial** (spokes): motion-robust (each spoke contains the center → low frequencies acquired early); needs regridding or non-Cartesian FFT [Level B].
- **Spiral**: efficient coverage, smooth waveforms; good for real-time and flow imaging; needs density compensation [Level B].
- **Echo-planar imaging (EPI)**: traverse all k-space in one echo train after one RF pulse — fastest 2D acquisition (single-shot), enabling fMRI and DWI; suffers susceptibility distortions and Nyquist ghosts (alternating readout creates a phase inconsistency appearing as a ghost displaced by FOV/2 — corrected by phase-correction using k-space symmetry) [D40-B85, Level A].

For each trajectory the acquired samples are non-uniformly spaced in k-space, so reconstruction requires either resampling to a Cartesian grid (gridding, with density compensation) or direct non-uniform FFT evaluation; the formalism connects directly to §4.10 (parallel imaging unfolding) and §4.9 (compressed sensing) [Level A].

**Figure 4.2 — schematic description.** A k-space coverage diagram showing four trajectory families superimposed on a Cartesian grid: (a) full Cartesian raster; (b) radial spokes at uniform angular increments; (c) an Archimedean spiral; (d) an EPI zigzag with alternating readout direction. The figure marks the central k-space region (contrast-determining, low spatial frequencies) versus peripheral k-space (edge information), and annotates the FOV constraint FOV = 1/Δk and resolution constraint Δx = 1/(2k_max). [Figure to be rendered in final document; described per standards.]

## 4.7 Convolution and deconvolution

### 4.7.1 PSF/LSF/MTF relationships

Any linear, shift-invariant imaging system maps an ideal image f(x) to a measured image g(x) by convolution: g = f ⊗ h + n, where h is the **point-spread function** (PSF) in space and n is noise. In the frequency domain this becomes multiplication: G(ν) = F(ν)·H(ν), where H(ν) is the **optical transfer function** (OTF) — the Fourier transform of the PSF. The **modulation transfer function** MTF(f) = |OTF(f)| normalized to 1 at zero frequency quantifies contrast reproduction at spatial frequency f; the **line-spread function** (LSF) is the derivative of the edge-spread function and its FT gives the same MTF. These relationships — defined as vocabulary in §3.7 — are the mathematical basis of all image-quality specification: two systems with the same nominal resolution can have very different MTF curves, which is why acceptance testing uses measured MTF/DQE rather than resolution alone [D40-B70, B73, Level A].

### 4.7.2 Scatter correction algorithms

In radiography and fluoroscopy, scattered radiation adds a low-frequency, slowly-varying background that degrades contrast. Because scatter is approximately shift-invariant at the system level, its spatial distribution can be estimated and subtracted: **scatter estimation** methods include analytical kernels (scatter-to-primary ratio models), convolution-based subtraction (estimate scatter image by convolving the primary estimate with a scatter kernel), and Monte Carlo-derived correction tables. In CT, scatter is handled during reconstruction — either by convolution-subtraction pre-correction or, more commonly, by incorporating scatter kernels into iterative reconstruction (model-based iterative reconstruction explicitly separates primary and scatter components in the forward model) [D40-B70, B105, Level B]. In nuclear medicine, scatter correction uses energy-window (TEW — triple-energy-window) or model-based tail-fitting methods applied to projection data before reconstruction [D40-B69, Level B].

### 4.7.3 Richardson–Lucy deconvolution

When an image g is the convolution of a true image f with a known PSF h plus Poisson noise (the correct noise model for photon-counting imaging), the **Richardson–Lucy (RL) algorithm** provides an iterative maximum-likelihood solution:

f_{n+1}(x) = f_n(x) · [h_rev ⊗ (g / (h ⊗ f_n))](x)  [Level A — standard form]

where h_rev is the spatially reversed PSF (the adjoint operation for convolution). RL preserves positivity (essential for count data) and converges to the ML estimate, but — critically — it amplifies noise with iteration number; regularization (early stopping, total-variation penalties, or Bayesian priors) is required for clinical use [Level A]. Applications in medical physics: restoration of blurred nuclear-medicine images (SPECT/PET resolution recovery), deblurring of motion-corrupted MRI, and improving effective resolution in small-animal imaging — all areas where the PSF is approximately known but the noise model must be respected [Level B].

## 4.8 Optimization theory

### 4.8.1 Inverse planning as constrained optimization

Radiotherapy treatment planning is an **inverse problem**: given a desired dose distribution (clinical goals) and patient anatomy, find beam parameters (MLC leaf positions, gantry angles, weights) that produce it. Mathematically it is formulated as constrained optimization:

minimize  F(x)  subject to  g_i(x) ≤ 0, h_j(x) = 0  [Level A — standard NLP form]

where x is the vector of beam parameters (can be 10³–10⁵ dimensions for IMRT/VMAT), F is the objective function (§4.8.2), and the constraints encode machine limits (leaf speed, max dose rate, MU limits). The forward map x → dose is itself approximate — computed by a dose engine (§4.11) with its own uncertainty — so the "optimization" optimizes an *estimate*, which is why plan QA and robust optimization (accounting for setup/organ-motion uncertainties) matter clinically [D40-B9, B10, Level A for the framework].

### 4.8.2 Cost functions (DVH-based, quadratic, biological)

The objective F encodes clinical intent through several families:

- **Quadratic/penalty functions**: F = Σ_i w_i Σ_voxels (D_v − D_presc)² — penalize deviation from prescription dose; simple, convex, but treats all voxels equally regardless of clinical importance.
- **DVH-based objectives**: F = Σ_i w_i V_i(D_i) where V_i is the differential DVH of structure i at dose level D_i — directly penalizes "volume receiving more than tolerance dose"; closer to clinical endpoints (NTCP models §3.3.2, §9.6) but non-convex [D40-B9, B103, Level B].
- **Biological objectives**: incorporate TCP/NTCP models — maximize tumor control probability while constraining normal-tissue complication probability; more clinical but relies on population-averaged radiobiological parameters (α/β, γ₅₀) with large uncertainties [D40-B27, B102, Level B].
- **Multi-criteria / Pareto**: generate a set of Pareto-optimal plans trading target coverage against OAR sparing; increasingly used to present trade-offs to physicians rather than a single "optimal" plan [Level B].

### 4.8.3 Gradient-based vs stochastic methods

Optimization algorithms divide into:

- **Gradient-based** (steepest descent, quasi-Newton, conjugate gradient): fast convergence for smooth convex problems; require the dose-to-parameter Jacobian (computable analytically for pencil-beam, by finite differences for MC — expensive); can get stuck in local minima for non-convex DVH objectives.
- **Stochastic/evolutionary** (simulated annealing, genetic algorithms, particle swarm): derivative-free, handle non-convex objectives and discrete variables (leaf sequencing); slower convergence but more robust to local minima.
- **Hybrid**: gradient-based fluence optimization followed by leaf-sequencing heuristics — the dominant clinical paradigm for IMRT/VMAT [D40-B9, B10, Level B for algorithm families; Level C for specific vendor implementations].

The computational cost is dominated by repeated dose calculation — each objective evaluation requires a full dose computation — which is why dose-engine speed (§4.11) and GPU/parallel acceleration are central to modern planning [Level B].

## 4.9 Integrals and transforms

### 4.9.1 Radon transform (CT)

CT reconstruction is based on the **Radon transform**: the measured projection p(θ,s) at angle θ and detector position s is the line integral of the attenuation coefficient f(x,y) along the ray:

p(θ,s) = ∫∫ f(x,y) δ(x cosθ + y sinθ − s) dx dy  [Level A — Cormack/Hounsfield formulation, B13–B14]

Each projection is a 1D function encoding all line integrals at one angle. The reconstruction problem is inverting the Radon transform to recover f(x,y) — the mathematical foundation of CT, developed by Cormack (1963–64) and implemented by Hounsfield (1971) [D40-B13, B14, Level A].

### 4.9.2 Projection-slice theorem

The key to practical CT reconstruction is the **projection-slice theorem**: the 1D Fourier transform of a projection at angle θ equals a slice through the origin of the 2D Fourier transform of f at the same angle. That is, P_θ(ω) = F(ω cosθ, ω sinθ) — projections sample the object's Fourier transform along radial lines. This means: acquiring projections over 180° samples the object's Fourier space in polar coordinates; filling Cartesian k-space by interpolation and applying inverse FFT reconstructs the image. The theorem explains both the efficiency of CT (Fourier methods are O(N log N) vs direct inversion O(N²)) and the artifacts of incomplete angular sampling (missing wedges produce streaks — the mathematical origin of limited-angle CT artifacts) [D40-B70, Level A].

### 4.9.3 Fourier-Bessel reconstruction

For parallel-beam geometry, the Radon inversion has a closed form: f(r) = ∫₀^π Q_θ(r cosθ + ...) — the **filtered backprojection** (FBP) algorithm convolves each projection with a ramp filter |ω| (in Fourier space) and backprojects (smears) it across the image at angle θ, summing over all angles. FBP is exact for noiseless parallel-beam data and is the standard analytic reconstruction; for fan-beam and cone-beam geometries, rebinning or dedicated FBP variants are used. The ramp filter amplifies high-frequency noise — which is why clinical CT increasingly uses iterative reconstruction (statistical or model-based) that incorporate noise models and regularization, trading the exact FBP solution for better noise performance at low dose [D40-B70, B105, Level A for FBP; Level B for iterative methods].

### 4.9.4 Wavelet/curvelet denoising

Modern denoising exploits the fact that medical images are sparse in transform domains: wavelets represent edges efficiently (few large coefficients), curvelets represent curved edges even better. **Wavelet denoising** (threshold small coefficients in the wavelet domain) and **curvelet denoising** (sparse representation of anatomical structures) achieve noise reduction with less blurring than spatial-domain filtering — relevant to low-dose CT, sparse-view CT, and accelerated MRI. Compressed sensing (§4.10.2) is the theoretical framework: if an image is sparse in some transform domain, it can be reconstructed from fewer measurements than the Nyquist criterion requires, provided the sampling is incoherent — the mathematical basis of accelerated MRI, sparse-view CT, and low-dose PET [Level A for the theory; Level B for clinical deployment].

## 4.10 Matrix methods

### 4.10.1 Parallel imaging (SENSE/GRAPPA)

Parallel imaging uses multiple receiver coils with distinct spatial sensitivity profiles C_i(r⃗) to undersample k-space — reducing scan time by the acceleration factor R at the cost of reconstruction complexity. Two mathematical frameworks dominate:

**SENSE** (sensitivity encoding, Pruessmann 1999 [D40-B30]): the reduced-FOV image from each coil is an aliased superposition of the true image weighted by coil sensitivity. Unfolding is a per-voxel linear system: for R-fold undersampling, the measured aliased pixel vector s(r) = [s_1,...,s_Nc]ᵀ relates to the true signal vector ρ(r) = [ρ(r), ρ(r+FOV/R), ..., ρ(r+(R−1)FOV/R)]ᵀ by s = C·ρ, where C is the coil-sensitivity matrix at that voxel. Solving ρ = (C^H C)^(−1) C^H s voxel-by-voxel reconstructs the unaliased image; requires accurate sensitivity maps (typically from a low-resolution calibration scan) and degrades gracefully when coil sensitivities are ill-conditioned (deep body regions with uniform sensitivity → noise amplification, quantified by the **geometry factor g** = √[(SNR_full/SNR_acc)²/R] penalty) [Level A].

**GRAPPA** (generalized autocalibrating partially parallel acquisitions, Breuer 2009 [D40-B31]): works in k-space — missing k-space lines are synthesized as linear combinations of acquired neighboring lines using calibration data (ACS lines or autocalibration). The interpolation kernel is estimated from the fully-sampled center of k-space, then applied to fill the undersampled periphery. GRAPPA avoids explicit sensitivity maps and works well for Cartesian and some non-Cartesian trajectories; the kernel size and calibration lines trade reconstruction accuracy against residual aliasing and noise amplification [Level A].

Both methods embody the same principle: **spatial encoding redundancy** — coils provide additional independent measurements of the same object, so k-space can be undersampled and the missing information recovered from coil-geometry constraints [Level A].

### 4.10.2 Compressed sensing prerequisites

Compressed sensing (CS) extends parallel imaging's logic: if an image is **sparse** in some transform domain Ψ (wavelets, total variation, dictionary) — i.e., most coefficients are zero or negligible — it can be recovered from M ≪ N measurements by solving

minimize ‖Ψx‖₁ subject to ‖Ax − y‖₂ ≤ ε  [Level A — standard CS formulation]

where A is the undersampled encoding operator, y the measurements, and ε the noise tolerance. The ℓ₁-norm promotes sparsity; the constraint enforces data consistency. CS requires: (a) sparsity in the chosen basis, (b) incoherent sampling (random or pseudo-random undersampling, not regular skipping), and (c) a nonlinear reconstruction algorithm (iterative soft-thresholding, ADMM, or deep-learning unrolled networks). In MRI, CS enables acceleration factors beyond parallel imaging alone (combined PI+CS routinely achieves R = 8–12 for 2D imaging [Level B]); in CT, sparse-view reconstruction from ~30–60 projections can match full-scan quality for some tasks [Level B]; the theoretical guarantees (restricted isometry property) are satisfied approximately in practice, and clinical validation is ongoing [Level B].

## 4.11 Numerical solution of dose engines

### 4.11.1 Pencil-beam convolution

The earliest fast dose algorithm models the beam as a set of narrow "pencil beams" — each an infinitesimally thin ray with a depth-dose profile (TAR or PDD) and lateral spread. The total dose at a point is the superposition of contributions from all pencils, weighted by fluence: D(r) = ∫∫ Φ(r′) · D_pencil(r − r′, depth) dr′. Pencil-beam convolution is fast (analytic or lookup-table kernels) and accurate in homogeneous water for broad beams, but fails in heterogeneous media (lung, bone) and small fields because it assumes lateral equilibrium and ignores 3D scatter transport — its errors in lung can exceed 5–10% [Level B — documented in TG-53 and literature]. It remains the basis of historical planning systems and simple MU-check algorithms [D40-B41, B75, Level B].

### 4.11.2 Superposition methods

Superposition improves on pencil beams by computing the **dose deposition kernel** — the 3D dose distribution from a point energy-release (TERMA — total energy released per unit mass) — and convolving the primary energy-release distribution with this kernel:

D(r) = ∫ T(r′) · K(r − r′) dr′  [Level A — superposition integral]

where T(r′) = Ψ(r′)·(μ_tr/ρ) is the TERMA (energy transferred to charged particles per unit mass at r′, computed by ray-tracing the primary fluence through the patient geometry) and K is the dose kernel for the local medium (typically computed by MC in water and scaled by density for heterogeneity corrections). Superposition handles heterogeneity and scatter correctly to first order and was the dominant algorithm of the 1990s–2000s; its limitations: kernel scaling approximations in extreme heterogeneity, and computational cost of 3D convolution (O(N²) naive, O(N log N) with FFT for shift-invariant approximations) [D40-B67, B75, Level B].

### 4.11.3 Collapsed-cone algorithms

Collapsed-cone (Ahnesjö's algorithm) is a computationally efficient approximation of superposition: the 3D dose kernel is decomposed into a set of concentric cones along radial directions from each TERMA voxel; energy transport along each cone is computed by 1D integration of precomputed depth-dose profiles, and the cone contributions are summed. The "collapsed" approximation assumes energy deposited at a point depends primarily on the radial distance from the source TERMA voxel, not on the full 3D geometry — accurate for photon beams where scatter is dominated by forward-peaked Compton interactions, less accurate in low-density lung where lateral electron transport matters [Level B — Ahnesjö 1989 onward]. Collapsed-cone achieves near-superposition accuracy at pencil-beam-like speed and remains in clinical use; its known failure mode is lung SBRT, where electron disequilibrium invalidates the kernel assumptions — motivating MC or hybrid algorithms for thoracic cases [Level B].

### 4.11.4 Monte Carlo tallies

The gold-standard dose engine solves the full Boltzmann transport (§4.3) by Monte Carlo (§4.5): simulate millions of photon/electron histories through the patient CT geometry, score energy deposition in voxels. The tallies use efficient estimators — **track-length estimators** (score energy deposition along each particle's step, proportional to step length × stopping power) for charged particles, and **collision/kerma estimators** (score at photon interaction points) for photons. Variance reduction (history weighting, splitting at field edges, Russian roulette in low-dose regions) is essential for clinical turnaround times. Modern MC systems (EGSnrc/BEAMnrc for linac beams, MCNP, Geant4, Topas for general geometry, PRIMO for patient-specific QA [D40-B50, B107]) achieve 1–2% agreement with measurement for benchmark problems and are used for: TPS commissioning verification, small-field dosimetry where analytic algorithms fail (TRS-483 context [D40-B52]), MR-linac dose calculation (where magnetic fields alter electron transport — a current research area [Level C]), and independent MU-check (TG-219 formalism [D40-B48]) [Level B]. The fundamental limit: MC computes dose to *voxel-averaged* geometry from CT numbers converted to material properties — the CT-to-material conversion introduces its own uncertainty, especially in lung and bone [Level B].

**Figure 4.3 — schematic description.** A comparison diagram of dose-engine algorithm families: pencil-beam (1D depth profiles convolved laterally), superposition (3D TERMA × kernel convolution), collapsed-cone (radial cone decomposition of kernels), and Monte Carlo (explicit particle histories through voxel geometry). The figure annotates the computational complexity ordering (pencil-beam ≪ collapsed-cone < superposition < MC) against the heterogeneity-handling accuracy ordering (reverse), with MC marked as the reference standard for validation. [Figure to be rendered in final document; described per standards.]

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          4 (mathematical foundations — COMPLETE)
CURRENT CHAPTER:       Ch. 4 (Part 4 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.6, Inst-01); Part 2 complete
                       (§§2.1–2.11, Inst-01+02); Part 3 complete
                       (§§3.1–3.11, Inst-03); Part 4 complete
                       (§§4.1–4.11: all subsections this installment)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–14 (see TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     8,035 (this installment, wc -w; cumulative ~31,657)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B9–B10, B13–B14,
                       B27, B30–B31, B38–B39, B41, B48, B50–B52,
                       B63, B64–B65, B67–B73, B75, B81–B85, B91–B92,
                       B99–B100, B102–B105, B107, B111–B112, B115]
EQUATIONS DOCUMENTED:  I(x) = I₀e^(−μx); HVL = ln2/μ; TVL = ln10/μ;
                       B(x,E) buildup factor; N(t) = N₀e^(−λt);
                       λ = ln2/T½; A = λN; Ã = A₀/λ_eff;
                       Bateman two-member chain solution;
                       Boltzmann transport equation (steady-state form);
                       Poisson σ = √N; dead-time relations
                       (non-paralyzable/paralyzable); χ² = Σ(O−E)²/σ²;
                       error propagation (σ_f/f)² = Σ(σ_i/x_i)²;
                       MC estimators and σ_Q̂ = s/√N; FOM = 1/(R²T);
                       k-space: S(k) = FT{ρ}, k = (γ/2π)∫G dt,
                       FOV = 1/Δk, Δx = 1/(2k_max);
                       g = x ⊗ h; MTF = |FT{PSF}|; RL iteration;
                       inverse-planning NLP form; DVH/quadratic/biological
                       objectives; Radon transform p(θ,s); projection-slice
                       theorem; filtered backprojection; SENSE s = C·ρ;
                       GRAPPA k-space interpolation; CS min‖Ψx‖₁ s.t.
                       ‖Ax−y‖₂ ≤ ε; dose-engine integrals
                       (pencil-beam, superposition TERMA×K, collapsed-cone)
FIGURES DESCRIBED:     Figure 4.1 — MC photon history schematic with
                       variance-reduction hooks; Figure 4.2 — k-space
                       trajectory families (Cartesian/radial/spiral/EPI);
                       Figure 4.3 — dose-engine algorithm comparison
IMPORTANT CONCEPTS ESTABLISHED: narrow vs wide beam and buildup factors;
                       HVL/TVL as beam-quality descriptors; exponential decay
                       with branching and Bateman equilibrium regimes;
                       Boltzmann transport at introductory level
                       (continuity/loss/gain decomposition); Poisson
                       statistics and dead time; chi-square and error
                       propagation in dosimetry; MC estimators/variance
                       reduction/RNG/convergence; k-space formalism and
                       trajectory trade-offs; PSF/LSF/MTF and RL deconvolution;
                       inverse planning as constrained NLP; cost-function
                       families; gradient vs stochastic optimization;
                       Radon/projection-slice/Fourier-Bessel; wavelet/curvelet
                       and compressed sensing; SENSE/GRAPPA parallel imaging;
                       pencil-beam/superposition/collapsed-cone/MC dose engines
WORKED EXAMPLES:       Example 4.1 — narrow-beam ⁶⁰Co attenuation in water
                       (μ = 0.063 cm⁻¹ → TVL = 36.6 cm → 28.4% primary
                       transmission at 20 cm; unit checks);
                       Example 4.2 — ⁹⁹ᵐTc decay 24 h (740 MBq → 46.5 MBq,
                       3.99 half-lives; unit checks);
                       Example 4.3 — Poisson counting (N = 250,000 → σ = 500;
                       regional 2,500 counts → 2.0% rel. unc.; ×4 time for 1%;
                       unit checks)
CROSS-REFERENCES CREATED: D04 (measurement/uncertainty), D42 (computational
                       methods, V&V), D41 (detectors), Part 5 §5.2 (μ_en/μ_tr),
                       §5.5 (Bateman full), §5.6 (Bloch equations), Part 6
                       §6.4–6.5 (dose algorithms, optimization frameworks),
                       §6.10 (NEQ/DQE), Part 8 §8.5 (MC verification),
                       §8.9 (uncertainty budgets), Part 9 §9.4–9.5
                       (planning/IGRT), Part 10 §10.7 (ML reconstruction)
UNRESOLVED RESEARCH QUESTIONS: MC dose calculation in MR-linac magnetic
                       fields (Level C); CS clinical validation breadth;
                       FLASH recombination-correction validity at ultra-high
                       dose-per-pulse (Level C); AI reconstruction vs CS
                       theoretical guarantees
KNOWN ERRORS REQUIRING REVIEW: none identified; attenuation coefficients
                       flagged Level A (NIST XCOM); typical HVL/d_max/BED
                       values flagged Level B; vendor algorithm details and
                       MR-linac MC flagged Level C where applicable
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-05.md — Part 5
                       (fundamental laws, principles & equations,
                       §§5.1–5.10): interaction cross-sections and μ coefficients,
                       photon attenuation/energy transfer and TCPE, Bragg–Gray
                       cavity theory and k_Q, charged-particle stopping and
                       Bragg curves, Bateman daughter ingrowth, MRI Bloch/
                       signal equations, ultrasound wave equation and Doppler,
                       radiobiology dose-response laws (LQ/BED/EQD2/RBE/OER),
                       protection quantities and ICRP 103 dose limits, and the
                       equation catalog table. Target ~8,000 words per TOC.
                       NOTE: ICRP 140 (2021) occupational revision remains
                       flagged for Part 12 reference archive — do not adopt
                       its values silently; continue citing ICRP 103 unless
                       Part 12 handles the revision explicitly.
```
