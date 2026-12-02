---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "4,749 (wc -w); cumulative ~18,850 of 60,000 (~31%)"
completion_status: "IN PROGRESS — Installment 4 of 8 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, vectors, elementary calculus, linear algebra (vectors,"
---
# PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT

```
DOCUMENT ID:            PHYS-D04
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          04
DOMAIN TITLE:           Dimensional Analysis and Physical Measurement
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      4,749 (wc -w); cumulative ~18,850 of 60,000 (~31%)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 8 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, vectors, elementary calculus, linear algebra (vectors,
                        matrices), basic probability and statistics
PRIMARY SUBJECTS:       Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards
RELATED DOMAINS:        PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,
                        PHYS-D07, PHYS-D08, PHYS-D16, PHYS-D20, PHYS-D24, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Linear algebra over exponent vectors; first-order error propagation;
                        elementary probability distributions; weighted least squares (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; this part develops the mathematics on which all
                        experimental claims in the corpus rest
PRIMARY SOURCES:        SI Brochure 9th ed. (BIPM 2019) [D04-B19]; JCGM 200:2012 (VIM) [D04-B21];
                        JCGM 100:2008 (GUM) [D04-B22]; JCGM 101:2008 (GUM-S1) [D04-B23];
                        Gauss, Theoria combinationis (1823) [D04-B2]; Legendre (1805) [D04-B3];
                        Buckingham (1914/1917) [D04-B8]; Darwin (1922) [D04-B9]; Sedov (1959) [D04-B12]
SECONDARY SOURCES:      Bridgman (1922) [D04-B10]; Langhaar (1951) [D04-B13]; Tolman (1937) [D04-B11];
                        Hunt (1999) [D04-B14]; Freeman (2007) [D04-B15]; Taylor (1997) [D04-B29];
                        Hughes & Hase (2010) [D04-B31]; Kirkup & Frenkel (2018) [D04-B32];
                        Bevington & Robinson (2003) [D04-B30]; NIST TN 1297 [D04-B25]; QUAM:2012 [D04-B46]
KNOWN LIMITATIONS:      Installments 5–8 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D04-Inst-05.md (Parts 6–7: Theoretical Frameworks & Phenomena/Mechanisms)
```

**Installment:** 04 · **Parts covered:** Part 5 (complete, §§5.1–5.9) · **Evidence classification:** Level A claims (SI defining equations, GUM formulas, constants) marked where relevant; Level B–C for illustrative realization data.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*This part performs a deliberate act of consolidation. The mathematics of Part 4 established how dimensional bookkeeping, uncertainty propagation, and similitude work; this part elevates the operative statements to the status of **laws of metrology** — canonical, numbered, clause-referenced formulations that govern every measurement reported anywhere in the corpus. The governing principle of organization is no duplication: where Part 4 *derived* a result, Part 5 *states* it as law with its institutional grounding (GUM clause, VIM term, SI Brochure section), its domain of validity, and its failure modes. A law in metrology is not a law of nature — it is a rule about how nature may be reported; its force is conventional and normative, and its truth is operational.*

## 5.1 The SI defining equations (canonical statement)

The post-2019 International System of Units is a **conventional system with physical realization**: the unit of every base quantity is fixed by an *exact* numerical value of a constant of nature or a defining phenomenon. The seven defining relations, stated in their canonical form [D04-B19], are:

| Base quantity | Symbol | Defining equation (exact value) | Defining constant |
|---|---|---|---|
| Time | s | Δν(¹³³Cs hyperfine, F=4,m_F=0 → F=3,m_F=0) = 9 192 631 770 Hz | Δν_Cs |
| Length | m | c = 299 792 458 m·s⁻¹ | c |
| Mass | kg | h = 6.626 070 15×10⁻³⁴ J·s | h |
| Electric current | A | e = 1.602 176 634×10⁻¹⁹ C | e |
| Thermodynamic temperature | K | k_B = 1.380 649×10⁻²³ J·K⁻¹ | k_B |
| Amount of substance | mol | N_A = 6.022 140 76×10²³ mol⁻¹ | N_A |
| Luminous intensity | cd | K_cd = 683 lm·W⁻¹ at 540 THz | K_cd |

Level A — these are definitions, not measurements; the exactness is stipulated by the 26th CGPM (2018) Resolution 1, effective 20 May 2019 [D04-B19, D04-B39].

Three structural features deserve emphasis as *laws*, not bookkeeping:

1. **The system is triangular.** The second fixes time. The metre is then fixed through c. The kilogram is fixed through h — but the algebraic content of "h in joule-seconds" only closes because the joule is kg·m²·s⁻² and the electrical units supply h through the Josephson and quantum Hall realizations (§4.4 derived this: the Kibble balance reduces to m ∝ h·(frequency products)/(gv)). Temperature enters through k_B, which is expressed in J·K⁻¹ — again requiring the mass and energy units already fixed. The dependence order s → m → kg → A → K → mol → cd is not arbitrary; it is the minimal triangularization of a coupled system.

2. **Defining vs. measured.** The defining constants are exact *by convention*; every *realization* of a unit carries uncertainty. The kilogram artifact of 1889 was replaced not because the artifact changed, but because a definition anchored to h can be realized independently by any laboratory with a Kibble balance — the mass standard became a *property of nature* rather than a *possession of a vault* [D04-B35, D04-B36, D04-B37]. This is the deepest sense in which the 2019 revision was continuous in practice and revolutionary in principle.

3. **Operational completeness.** Each defining relation is accompanied by a *mise en pratique* — a BIPM-published document specifying at least one acceptable realization route [D04-B20]. For the kilogram: the Kibble balance and X-ray crystal density (XRCD) silicon-sphere methods are the two primary realizations; for the kelvin: primary thermometry via acoustic gas thermometry, dielectric-constant gas thermometry, and Doppler-broadening thermometry; for the candela: cryogenic radiometry chained to the spectral radiant intensity of a 540 THz monochromatic source. The mise en pratique is where definition meets laboratory — and where all the uncertainty of §5.3–5.5 enters.

## 5.2 The coherence principle

**Statement.** A system of units is **coherent** if the unit of every derived quantity is the product or quotient of powers of the base units with numerical factor one — i.e., no numerical prefactors (other than powers of ten for prefixes) appear in derived-unit expressions [D04-B19, D04-B27].

Coherence is what makes the SI algebraic rather than merely conventional. In a coherent system:

- 1 N ≡ 1 kg·m·s⁻²; 1 J ≡ 1 kg·m²·s⁻²; 1 Pa ≡ 1 kg·m⁻¹·s⁻²; 1 W ≡ 1 kg·m²·s⁻³; 1 C ≡ 1 A·s; 1 V ≡ 1 kg·m²·s⁻³·A⁻¹.
- Every derived-unit equation is obtained by *pure substitution* — no conversion factors. This is precisely the exponent-vector homomorphism of §4.9: coherence means the map from quantity algebra to unit algebra preserves products and quotients exactly.
- Incoherence is the root of the classic unit traps: the **gram-force**, the **kilogram-force**, the **horsepower**, the **electron-volt as energy unit** (an accepted non-SI unit retained for convenience). The Mars Climate Orbiter failure (§1.8, §9.9) was an incoherence event: pound-force·second values entered a pipeline expecting newton·second — a coherent-system violation that one dimensional check would have caught.

**The convention law.** Since 2019, *coherence extends to the constants*: because h, e, k_B, N_A, c, and Δν_Cs are exact, derived constants expressible in terms of them are also exact — the Josephson constant K_J = 2e/h = 483 597.8484… GHz·V⁻¹ and the von Klitzing constant R_K = h/e² = 25 812.80745… Ω are exact numbers [D04-B19; discovery physics: Josephson 1962 [D04-B43], von Klitzing 1986 [D04-B44]]. This makes the electrical units *quantum-realizable*: a voltage can be synthesized as n·f/K_J to parts in 10¹⁰, and a resistance as R_K/i — the most accurate realizations in all of metrology.

**Worked example — coherence check.** Is the combination kg·m·s⁻²·A a coherent unit? Its exponent vector is (1,1,−2,1,0,0,0) = [force]·[current] — dimensionally it is force×current = N·A = W·V⁻¹... checking: N·A = kg·m·s⁻²·A; also equals W·V⁻¹·... the vector is consistent and equals the coherent derived unit of "force per unit... " — more usefully, verify energy: J = N·m = (kg·m·s⁻²)(m) = kg·m²·s⁻² ✓. And verify the watt-hour trap: 1 W·h = 3600 J exactly — a coherent conversion (pure number times prefix-free unit), whereas 1 hp = 745.699 871 582 270 22 W is *not* a pure power-of-ten relation; horsepower survives as a non-coherent convenience unit [D04-B19 §2.3 non-SI units]. Level A.

## 5.3 The law of propagation of uncertainty (canonical statement)

**Law (GUM clause 5 [D04-B22]; NIST TN 1297 §5 [D04-B25]).** Let y = f(x₁,…,x_N) be a measurement model, with input estimates xᵢ and standard uncertainties u(xᵢ), and let cᵢ = ∂f/∂xᵢ evaluated at the input estimates. Then, to first order,

$$u_c^2(y) = \sum_{i=1}^{N} c_i^2\, u^2(x_i) + 2\sum_{i<j}^{N} c_i c_j\, u(x_i, x_j),$$

where u(xᵢ,xⱼ) is the covariance of the input estimates; for uncorrelated inputs the second sum vanishes and u_c²(y) = Σcᵢ²u²(xᵢ).

This is the **law of propagation of uncertainty (LPU)** — Part 4 §4.5 derived it from the first-order Taylor expansion; here it is stated in its normative form. Its domain of validity is precisely stated in the GUM: the model must be adequately characterized, the input distributions adequately known, and the first-order approximation adequate — quantified by GUM Supplement 1's criterion that the nonlinearity contribution to u(y) be small compared with the propagated first-order contribution [D04-B23]. When that criterion fails, the law is *superseded*, not violated: Monte Carlo propagation of the full input distributions replaces it [D04-B23; QUAM:2012 §7.5 analog for analytical chemistry [D04-B46]].

**Sensitivity coefficients as the law's carriers.** cᵢ has units of output-per-input-unit; its magnitude ranks each input's contribution. The budget identity u_c² = Σ(contributionᵢ)² is the *only* legitimate way to combine uncertainties — simple addition (worst case) and root-sum-square of *uncertainties without sensitivity coefficients* are both errors. The dimensional consistency of each term (cᵢ²u²(xᵢ) has units of y²) is a built-in check.

**Type A / Type B (VIM-aligned, GUM clause 4 [D04-B22]).** Standard uncertainties are evaluated either by statistical analysis of repeated observations (Type A, ν = N−1) or by other means — certificates, resolution, specifications, priors (Type B). The VIM frames the output as *standard measurement uncertainty* u(y): "parameter characterizing the dispersion of the values that could reasonably be attributed to the measurand" [D04-B21]. Both evaluation types enter u_c identically; the distinction records method of knowledge, not kind of knowledge.

## 5.4 Combined standard uncertainty

**Definition (GUM clause 5.1–5.2 [D04-B22]).** The **combined standard uncertainty** u_c(y) is the standard uncertainty of the output estimate y obtained by applying the LPU law to all input standard uncertainties and covariances:

$$u_c^2(y) = \sum_i c_i^2 u^2(x_i) + 2\sum_{i<j} c_i c_j\, u(x_i,x_j).$$

The covariance terms are not optional decoration: whenever two inputs are estimated from the *same* instrument, the *same* calibration certificate, or a shared reference, u(xᵢ,xⱼ) ≠ 0 and omission understates u_c. The standard covariance estimators are the sample covariance s(xᵢ,xⱼ) = Σ(xᵢ−x̄ᵢ)(xⱼ−x̄ⱼ)/(N−1) for Type A pairs, and stated or modeled covariances for Type B pairs. Correlation coefficient r(xᵢ,xⱼ) = u(xᵢ,xⱼ)/(u(xᵢ)u(xⱼ)) ∈ [−1,1] is the diagnostic: |r| near 1 signals that inputs should perhaps have been modeled as one input with a joint distribution.

**Correlated-input simplification.** If xᵢ and xⱼ are perfectly correlated (r = 1), their contributions add *linearly*: cᵢu(xᵢ) + cⱼu(xⱼ) rather than in quadrature — the conservative worst-case emerges as the correlation limit, not as a separate rule. This resolves the apparent paradox of §4.7: quadrature is the uncorrelated case; linear addition is the perfectly-correlated case; real budgets live between.

**Levels of evidence.** The LPU and u_c definition are Level A — standard formulas with published derivations. Their *inputs* (certificates, assumed distributions) carry the Level B–C character of every Type B evaluation, which is why two laboratories can report the same quantity with different u_c from identical data: they hold different knowledge.

## 5.5 Expanded uncertainty and the coverage factor

**Statement (GUM clause 6 [D04-B22]; VIM [D04-B21]).** The **expanded uncertainty** is U = k·u_c(y), where k is the **coverage factor** chosen for a desired level of confidence. The reported result is y ± U, and U is intended to define an *interval* having a specified probability of containing the true value — the **coverage probability**.

Canonical choices:

- For an approximately Gaussian output distribution with effective degrees of freedom ν_eff large (≳ 30): k = 2 gives ~95.45% coverage (often quoted "approximately 95%").
- For small ν_eff, k = t_{(1+p)/2,ν_eff} from the Student t-distribution with Welch–Satterthwaite ν_eff (§4.5): e.g., ν_eff = 4 → k ≈ 2.78 for 95%; ν_eff = 9 → k ≈ 2.26.
- For non-Gaussian or strongly asymmetric output distributions, the symmetric ±U form is inadequate; GUM-S1 prescribes asymmetric or quantile-based intervals from the Monte Carlo output distribution [D04-B23].

**The honest-reporting law.** The interval y ± U is a statement about the *distribution of plausible values*, not a bound on error — errors exceeding U occur with probability 1 − coverage by construction. The metrological phrase "95% confidence" must never be paraphrased as "95% of measurements fall within U of the true value" in a way that implies per-measurement frequency; the GUM convention is distributional, and the distinction is the subject of Part 11's philosophical comparison.

**Reporting rules** (consolidated from §4.11, Level A): state U with at most two significant digits; round the value to the same decimal place as U's last digit; quote relative uncertainty u/|y| when comparing methods. Example: (2.0061 ± 0.0011) s — never (2.00610 ± 0.00113) s.

## 5.6 Dimensional homogeneity as meta-law

**Statement.** Every physically meaningful equation must be invariant under arbitrary rescaling of the base units — equivalently, every additive term in an equation must carry the same exponent vector **d** ∈ ℤ⁷, and every transcendental function must act only on dimensionless arguments. In modern language: physical equations express relations among dimensionless quantities.

This is the **meta-law** of the domain — it constrains not any particular physical law but the *form* of all of them. Its pedigree is the subject of Part 2 (§2.5): Fourier exercised it implicitly in the *Analytical Theory of Heat* (1822) [D04-B1]; Maxwell made it explicit in his 1875 "Dimensions" article [D04-B4]; Bridgman [D04-B10] and Tolman [D04-B11] systematized it; Buckingham [D04-B8] converted it into the π theorem; Sedov [D04-B12] and Langhaar [D04-B13] carried it into engineering. Level A as a consistency requirement; its *completeness* assumption (that the listed quantities are all that matter) is Level B per application — the documented failure mode is a hidden dimensional quantity (a missing viscosity, a missing gravity) that restores homogeneity only when added, as in the drag-law repair of §4.1.

**Consequences worth stating as separate mini-laws:**

- **No addition of unlike quantities.** x + y is meaningful only if d(x) = d(y). This single rule eliminates entire classes of malformed equations and unit-mixing bugs.
- **Constants carry dimensions or are dimensionless.** A dimensional constant (G, h, c, k_B) sets a scale converting between regimes; a dimensionless constant (α, the fine-structure constant) is a pure ratio of scales. The taxonomy of §4.9 is a corollary.
- **Scaling group invariance.** The homogeneity group is (ℝ⁺)⁷ acting on exponent vectors; Buckingham's theorem (§5.7) is the orbit-space theorem of this group action.
- **Nondimensionalization as law-obedience.** Any equation can be rewritten purely in π's; doing so exposes which dimensionless parameters control which regimes (§4.9–4.10).

## 5.7 The Buckingham π theorem (canonical statement)

**Theorem [D04-B8; rigorous treatments: Bridgman [D04-B10], Tolman [D04-B11], Sedov [D04-B12]; modern critical review: Hunt [D04-B14], Freeman [D04-B15]].** Let a physically complete relation f(Q₁,…,Qₙ) = 0 involve n quantities whose 7×n dimensional matrix D has rank r. Then:

1. There exist exactly **n − r** independent dimensionless groups π₁,…,π_{n−r}, each a monomial ΠᵢQᵢ^{pᵢ} with exponent vector **p** ∈ ker(D) ⊂ ℤⁿ.
2. The relation is equivalent to a relation F(π₁,…,π_{n−r}) = 0 among pure numbers.
3. Every other dimensionless monomial in the Qᵢ is a product of powers of the πⱼ — the n − r groups are *complete and minimal*.

Part 4 §4.2 gave the proof sketch (orbit-space dimension count) and three worked examples (pendulum, drag crisis, Taylor–Sedov explosion). What belongs to the *law* statement here is the theorem's precise scope: it prescribes the **number and monomial form** of the governing relation, never the function F — constants, coefficients, and functional shapes require experiment or first-principles theory. Its completeness hypothesis is the standing caveat: if a controlling quantity is omitted, the theorem faithfully reduces the *wrong* problem. Hunt's modern assessment [D04-B14] and Freeman's ASME review [D04-B15] document both the theorem's continuing productivity (turbulence, blast scaling, astrophysical similarity) and the limits of its naive application.

**Canonical example restated in law form.** Drag on a sphere: D = f(ρ, U, d, μ) reduces to C_D = F(Re) — one curve governs all smooth-sphere drag data at fixed roughness, which is why wind-tunnel results transfer to full scale only along lines of constant Re (and why the drag crisis at Re ≈ 3–4×10⁵ is a *feature* of the single curve, not a violation of the theorem) [D04-B7 Reynolds 1883; §4.2].

## 5.8 The traceability master relation

**Statement (conceptual master relation; VIM traceability definition [D04-B21]; GUM calibration clauses [D04-B22]).** A reported measurement result is a point in a *chain*:

$$y_{\text{reported}} = f\big(x_1,\dots,x_N\big),\qquad x_i \xrightarrow{\text{calibration}} \text{standard}_i \xrightarrow{\text{comparison}} \cdots \xrightarrow{\text{realization}} \text{SI definition}.$$

**Traceability** is the property that the result is related to a reference — ultimately an SI realization — through an unbroken, documented chain of comparisons, each with a stated uncertainty. The VIM defines it as "property of a measurement result whereby the result can be related to a reference through a documented unbroken chain of calibrations, each contributing to the measurement uncertainty" [D04-B21]. Operationally:

| Quantity | Primary realization | Typical chain depth | Typical end-user u (Level B–C typical values) |
|---|---|---|---|
| Mass | Kibble balance / XRCD silicon sphere [D04-B20, B35–B37] | primary → reference weight set → working weight → user balance | 10⁻⁵–10⁻⁷ relative for precision balances |
| Length | frequency comb ↔ c ↔ interferometry; iodine-stabilized lasers | primary → gauge-block/interferometer calibration → CMM → user | 10⁻⁷–10⁻⁹ relative for gauge blocks |
| Time/frequency | Cs fountain / optical lattice clocks [D04-B41, B42] | primary → GNSS/broadcast → user clock | 10⁻¹⁰–10⁻¹⁵ relative for disciplined oscillators |
| Voltage | Josephson array (K_J exact) [D04-B43] | primary → Zener/semiconductor transfer → user DMM | 10⁻⁷–10⁻⁸ relative |
| Resistance | quantum Hall bar (R_K exact) [D04-B44] | primary → transfer standard → user | 10⁻⁸–10⁻⁹ relative |
| Temperature | primary thermometry (acoustic, dielectric-constant gas) | ITS-90 fixed points → SPRT → user | millikelvin at fixed points; ~10⁻²–10⁻¹ K industrial |

The "unbroken chain" requirement is why **calibration certificates** (VIM [D04-B21]) must state the measurand, method, result, expanded uncertainty U with coverage factor k, and traceability path — an incomplete certificate breaks the chain at the first undocumented hop. Laboratory competence to maintain such chains is governed by ISO/IEC 17025 accreditation [D04-B26]; interlaboratory equivalence is verified through CIPM key comparisons analyzed per JCGM 106 [D04-B24].

**Figure 2 (described).** *Traceability chain:* SI definition → primary realization → primary standard → secondary/working standard → user measurement → reported result y ± U. Each arrow is a documented comparison carrying its own uncertainty contribution; u_c accumulates along the chain, which is why end-user uncertainties are always larger than primary-realization uncertainties.

**Worked example — a length-calibration budget with real numbers.** A 1-m steel gauge block is calibrated by optical interferometry against a frequency-stabilized HeNe laser. Inputs and uncertainties:

- Vacuum wavelength λ_vac = 632.991 354 nm; the air-refractive-index correction dominates its uncertainty: u(λ)/λ ≈ 3×10⁻⁸ (Type B, Edlén-formula parameter uncertainty) → u(λ) ≈ 1.9×10⁻⁸ m.
- Fringe counting: the block length gives N = 2L/λ ≈ 3.1616×10⁶ fringes; interpolation uncertainty u(N) = 0.05 fringe → u_L(fringe) = 0.05·λ/2 ≈ 1.6×10⁻⁸ m.
- Thermal expansion: α = 11.5×10⁻⁶ K⁻¹ for the block steel; temperature known to u(T) = 0.058 K (rectangular ±0.1 K) → u_L(temp) = α·L·u(T) = 11.5×10⁻⁶·1·0.058 ≈ 6.7×10⁻⁷ m — **the dominant term by ~30×**.
- Combined: u_c = √[(1.9e-8)² + (1.6e-8)² + (6.7e-7)²] ≈ 6.7×10⁻⁷ m.
- ν_eff large (all Type B with conservative infinite-df treatment; the temp component is a certificate-type B) → k = 2 → U ≈ 1.3×10⁻⁶ m.

Report: L = 1.000 000 0 ± 0.000 001 3 m. The lesson is the §5.4 lesson in miniature: the interferometer's exquisite optical precision (10⁻⁸ m terms) is irrelevant next to thermal-expansion ignorance (10⁻⁷ m) — a budget, not the instrument's resolution, sets the result. Level B for the input values (representative of real calibration practice); Level A for the propagation law.

## 5.9 Equation catalog

The canonical relations of the domain, in one table. Validity/level noted; full derivations live in Parts 3–4.

| # | Name | Statement | Symbols/units | Level |
|---|---|---|---|---|
| E1 | Dimension monomial | [Q] = L^aM^bT^cI^dΘ^eN^fJ^g ↔ **d**(Q) ∈ ℤ⁷ | exponent vector | A |
| E2 | Product/quotient/power rules | d(Q₁Q₂)=d(Q₁)+d(Q₂); d(Q₁/Q₂)=d(Q₁)−d(Q₂); d(Qⁿ)=n·d(Q) | — | A |
| E3 | Dimensional homogeneity | every term of a physical equation shares one **d**; transcendental args dimensionless | — | A (meta-law) |
| E4 | Dimensional matrix | D ∈ ℤ^{7×n}, columns **d**(Qᵢ); rank r | r ≤ min(7,n) | A |
| E5 | π count | n − r independent dimensionless groups | ker(D) ⊂ ℤⁿ | A |
| E6 | Buckingham π theorem | f(Q₁..Qₙ)=0 ⟺ F(π₁..π_{n−r})=0 | monomial groups | A (structure); B (completeness) |
| E7 | SI defining equations | 7 exact constants (§5.1 table) | h, e, k_B, N_A, c, Δν_Cs, K_cd | A |
| E8 | Josephson relation | f = K_J·U/n, K_J = 2e/h = 483 597.8484… GHz·V⁻¹ | f Hz, U V | A |
| E9 | Quantum Hall relation | R_H = R_K/i, R_K = h/e² = 25 812.80745… Ω | i integer | A |
| E10 | Kibble balance identity | mgv = U·I = (n₁n₂f₁f₂/2)·h → m = n₁n₂f₁f₂h/(2gv) | mechanical = electrical power | A |
| E11 | Coherence | derived units = products/quotients of base units, factor 1 | e.g., N = kg·m·s⁻² | A |
| E12 | LPU (uncorrelated) | u_c²(y) = Σᵢ cᵢ²u²(xᵢ) | cᵢ = ∂f/∂xᵢ | A (first-order) |
| E13 | LPU (general) | u_c²(y) = Σᵢ cᵢ²u²(xᵢ) + 2Σ_{i<j} cᵢcⱼu(xᵢ,xⱼ) | covariances | A |
| E14 | Type A standard uncertainty | u(x̄) = s/√N, s² = Σ(xᵢ−x̄)²/(N−1) | ν = N−1 | A |
| E15 | Type B resolution | u = δx/(2√3) (rectangular half-width) | δx = resolution | A |
| E16 | Welch–Satterthwaite | ν_eff = u_c⁴ / Σᵢ cᵢ⁴u⁴(xᵢ)/νᵢ | df | A |
| E17 | Expanded uncertainty | U = k·u_c; k=2 ≈95% for large ν_eff, else t-value | coverage probability p | A |
| E18 | Logarithmic-differential rule | u(y)/|y| = √Σᵢ aᵢ²[u(xᵢ)/xᵢ]² for y = Πxᵢ^{aᵢ} | fractional form | A |
| E19 | Least-squares normal equations | θ̂ = (AᵀWA)⁻¹AᵀWy, W = diag(1/u²); χ² = Σ[yᵢ−f]²/u² | fit parameters | A |
| E20 | Traceability chain | y = f(x₁..x_N); each xᵢ linked to SI via documented comparisons | VIM traceability | A (concept); B (real chains) |
| E21 | Key dimensionless groups | Re = ρUL/μ; Fr = U/√(gL); Ma = U/c; We = ρU²L/σ; St = fL/U; Pr = ν/α; β = p/(B²/2μ₀) | pure numbers | A (definitions); domain physics → D08/D36 |
| E22 | Standard error of mean | u(x̄) = s/√N; systematic components do not reduce with N | repeated obs. | A |
| E23 | Monte Carlo propagation | u(y) from output distribution of f over input PDFs; quantile intervals | GUM-S1 [D04-B23] | A |

## Part 5 synthesis

Part 5 has stated the laws of metrology in canonical form: **the seven SI defining equations** (§5.1) fix units as exact conventions with operational realizations; **coherence** (§5.2) makes the system algebraic and forbids the incoherent-unit class of error; **the LPU and u_c** (§5.3–5.4) are the normative uncertainty-calculus laws with their GUM clause grounding and covariance completeness; **U = k·u_c** (§5.5) converts standard uncertainty into reportable intervals; **dimensional homogeneity** (§5.6) is the meta-law constraining the form of all physical equations; **the π theorem** (§5.7) is its orbit-space consequence; and **the traceability master relation** (§5.8) encodes how every reported number hangs from an SI realization through a documented uncertainty-bearing chain. §5.9 catalogues the operative equations. Nothing here re-derives Part 4's mathematics; Part 5's contribution is the *normative layer* — clause numbers, validity domains, evidence levels, and the institutional structure (mise en pratique, VIM, GUM, ISO 17025, JCGM 106) that makes these formulas binding rather than merely correct.

**Part 5 complete.**

---

## SESSION CONTINUITY RECORD (Installment 04)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          5 (complete)
CURRENT CHAPTER:       Ch. 4 (Parts 1–5 complete)
COMPLETED SECTIONS:    Part 5 §§5.1–5.9 (SI 7 defining equations canonical table +
                       triangular-system & exact-vs-realization remarks + mise en
                       pratique routes; coherence principle + non-coherent unit traps +
                       Mars Climate Orbiter callback + exact K_J/R_K; LPU canonical
                       statement w/ GUM clause 5, Type A/B per GUM cl.4 + VIM; u_c
                       definition + covariance law r=±1 linear-addition limit; U=k·u_c
                       + t-correction + honest-coverage statement + reporting rules;
                       homogeneity as meta-law + 4 mini-law corollaries + pedigree;
                       Buckingham π canonical statement w/ scope/caveats + Hunt/
                       Freeman assessments; traceability master relation + chain table
                       (mass/length/time/V/R/T) + ISO 17025 + JCGM 106 + Figure 2 +
                       worked 1-m gauge-block budget (temp-dominated 6.7e-7 m →
                       U≈1.3 µm); equation catalog E1–E23)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md): Part 6 Theoretical
                       Frameworks (~4,200w) + Part 7 Phenomena & Mechanisms (~4,800w)
                       share Inst-05; Part 8 Experimental Foundations + Part 9
                       Applications share Inst-06; Parts 10–15 in Inst-07–08
APPROXIMATE WORD COUNT: 4,749 (wc -w); cumulative ~18,850 of 60,000 (~31%)
SOURCES CONSULTED:     SI Brochure 9th ed. [B19]; mise en pratique docs [B20]; VIM [B21];
                       GUM [B22]; GUM-S1 [B23]; JCGM 106 [B24]; NIST TN 1297 [B25];
                       ISO 80000-1 [B27]; Green Book [B28]; Taylor [B29];
                       Hughes & Hase [B31]; Kirkup & Frenkel [B32]; QUAM:2012 [B46];
                       Maxwell "Dimensions" [B4]; Fourier [B1]; Bridgman [B10];
                       Tolman [B11]; Sedov [B12]; Langhaar [B13]; Hunt [B14];
                       Freeman [B15]; Brand [B16]; Reynolds [B7]; Buckingham [B8];
                       Darwin [B9]; Stock [B39]; Quinn [B40]; Kibble–Robinson [B35];
                       Newell et al. [B36]; Andreas et al. [B37]; Josephson [B43];
                       von Klitzing [B44]; Ludlow et al. [B41]; Steiner [B42];
                       ISO/IEC 17025 [B26]
EQUATIONS DOCUMENTED:  SI defining table (7); K_J=2e/h=483597.8484…GHz/V;
                       R_K=h/e²=25812.80745…Ω; Kibble m=n₁n₂f₁f₂h/(2gv);
                       LPU u_c²=Σcᵢ²u²(xᵢ)+2Σcᵢcⱼu(xᵢ,xⱼ); Type A s/√N;
                       rectangular u=δx/(2√3); ν_eff=u_c⁴/Σcᵢ⁴uᵢ⁴/νᵢ;
                       U=k·u_c (k=2 ~95%, t-correction); homogeneity group (R⁺)⁷;
                       π count n−r; traceability chain relation; catalog E1–E23
IMPORTANT CONCEPTS ESTABLISHED: laws-of-metrology framing (normative vs descriptive);
                       definition-vs-realization distinction; coherence + exact derived
                       constants; covariance completeness of u_c; r=±1 → linear addition;
                       coverage factor as distributional statement; homogeneity as
                       meta-law constraining equation FORM; π theorem scope limits;
                       traceability as documented uncertainty-bearing chain;
                       calibration-certificate completeness; ISO 17025/JCGM 106 roles
CROSS-REFERENCES CREATED: D08 (Re, drag crisis physics), D16 (relativistic c limit),
                       D24/D44 (Josephson/Hall device physics, optical clocks),
                       D36 (plasma β), D42 (Monte Carlo/numerical), D05/D07 (coverage-
                       interval interpretation, Bayesian uncertainty), D31/D45 (units
                       in aerospace), SUP-03 boundary (legal metrology, accreditation)
UNRESOLVED RESEARCH QUESTIONS: drag-crisis Re range still textbook-level not in
                       BIBLIOGRAPHY — flagged at Inst-03, still pending citation fix;
                       gauge-block worked-example input values are representative
                       (Level B) not from a single primary source — acceptable for
                       illustration, note at audit; VIM traceability clause number
                       deliberately not cited (definition paraphrased)
KNOWN ERRORS REQUIRING REVIEW: none flagged
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-05.md — Parts 6 AND 7 complete per
                       TOC (~9,000w est.): Part 6 Theoretical Frameworks — 6.1
                       quantity–unit–dimension triad + SI as conventional system;
                       6.2 GUM measurement model y=f(x₁..x_N) + corrections; 6.3
                       GUM vs GUM-S1 vs Bayesian intro (→D05/D07); 6.4 dimensional
                       frameworks (π, ODE similarity, self-similar, asymptotic);
                       6.5 similitude frameworks (fluid/structural/EM model testing);
                       6.6 international metrological system (BIPM/CGPM/CIPM/CCs,
                       VIM/GUM/ISO 80000); 6.7 quantum realization frameworks
                       (Josephson, QHE, atomic clocks physics); 6.8 framework
                       comparison table. Part 7 Phenomena & Mechanisms — 7.1
                       instrument chain (comparison/transduction/detection/
                       indication/recording); 7.2 noise phenomenology (Johnson–Nyquist
                       4kTR, shot 2eI, 1/f — constants k_B,e; depth →D20/D11);
                       7.3 quantum phenomena underpinning standards (Josephson,
                       QHE, hyperfine, photoelectric→photometry); 7.4 drift/aging/
                       hysteresis; 7.5 thermal phenomena (expansion, triple point,
                       blackbody Stefan–Boltzmann/Wien); 7.6 scaling/self-similarity/
                       critical phenomena intro (→D26/D50); 7.7 dimensionless-group
                       phenomena (Re turbulence, Fr ship waves, We drops, Ma
                       compressibility); 7.8 interference/diffraction in length
                       metrology; 7.9 resonance in time/frequency metrology; 7.10
                       single-photon/single-electron extremes (→D30).
NOTE: Installments running compact: Inst-01 4,299/9,600; Inst-02 4,597/7,200;
       Inst-03 ~5,200/5,400; Inst-04 4,749/5,400. Cumulative ~18,850 of 60,000
       (~31%). At this rate 8 installments reach ~57–59k — acceptable; Part 13
       archive may need the +3% boost noted in TOC. Plan file update still pending
       at next audit.
```

---

*End of Installment 04. Installment 05 opens the framework layer — Parts 6 and 7 — moving from the laws of metrology to the structures and phenomena that instantiate them.*
