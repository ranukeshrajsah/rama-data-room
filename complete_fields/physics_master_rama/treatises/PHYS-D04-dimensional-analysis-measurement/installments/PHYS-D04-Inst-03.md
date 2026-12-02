---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "PENDING — measured at end of session; cumulative ~13,500"
completion_status: "IN PROGRESS — Installment 3 of 8 planned"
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
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      PENDING — measured at end of session; cumulative ~13,500
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 8 planned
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
KNOWN LIMITATIONS:      Installments 4–8 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D04-Inst-04.md (Part 5: Fundamental Laws, Principles & Equations)
```

**Installment:** 03 · **Parts covered:** Part 4 (complete, §§4.1–4.11) · **Evidence classification:** Level A claims (SI defining equations, GUM formulas, constants) marked where relevant.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*This part converts the concepts of Part 3 into working machinery. The through-line is one: physical quantities form a free abelian group under multiplication and division, so every physical law can be written as equations among exponent vectors; every measurement result is a random variable produced by a measurement model; every reportable number obeys disciplined rounding. These three algebraic/probabilistic/statistical structures — dimension lattice, uncertainty calculus, estimation theory — are the mathematical floor of the entire corpus. Each section gives the formal statement, the physical meaning, the worked mathematics, the limitations, and the connections.*

## 4.1 Dimensional bookkeeping: exponent vectors and unit algebra

Let the seven SI base dimensions be represented by symbols L (length), M (mass), T (time), I (electric current), Θ (thermodynamic temperature), N (amount of substance), and J (luminous intensity). A **dimensional monomial** is a product

$$[Q] = L^{a}M^{b}T^{c}I^{d}\Theta^{e}N^{f}J^{g},$$

identified with the exponent vector **d**(Q) = (a, b, c, d, e, f, g) ∈ ℤ⁷. For quantities with non-integer scaling behavior (fractals, anomalous dimensions in critical phenomena — D26/D50) the vector is extended to ℝ⁷; for ordinary SI quantities ℤ⁷ suffices. Two quantities share a dimension iff their vectors are equal.

The algebra is elementary but rigid:

- **Product**: d(Q₁Q₂) = d(Q₁) + d(Q₂); **quotient**: d(Q₁/Q₂) = d(Q₁) − d(Q₂); **power**: d(Qⁿ) = n·d(Q); **function of a dimensionless argument**: unchanged.
- A **dimensionless** quantity has d = 0 — the zero vector. Dimensionless quantities are closed under product, quotient, and powers, and are precisely the quantities that may appear as arguments of transcendental functions without violating homogeneity.
- **Unit rescaling** is a shear on ℤ⁷: metre → centimetre multiplies every L-exponent contribution by 10⁻² in the numerical value while leaving the vector unchanged. A quantity is *well-defined* only if its vector is; the bare number is meaningless without the unit.

**Dimensional homogeneity, matrix form.** An equation Σⱼ Tⱼ = 0 (or f(Q₁,…,Qₙ) = 0) is homogeneous iff all terms share one exponent vector — equivalently, the equation is invariant under arbitrary rescaling of the base units. This is the invariant Maxwell made explicit in his 1875 "Dimensions" article [D04-B4] and Bridgman systematized [D04-B10].

**Worked example — checking a proposed law.** Suppose someone claims the drag force on a sphere is F = k·ρ·v·d² with constant k. Dimensions: [ρvd²] = (M·L⁻³)(L·T⁻¹)(L²) = M·T⁻¹, while [F] = M·L·T⁻². The vectors differ → the law is inconsistent; either k carries dimensions (hiding a quantity) or a controlling variable (viscosity μ, gravity g) is missing. The check costs one vector subtraction and eliminates a large class of error before any measurement — the daily discipline of dimensional bookkeeping, and the instinct whose absence produced the Mars Climate Orbiter failure (§1.8, §9.9): pound-force values entered a newton-expecting pipeline, a coherent-system violation caught by the same homogeneity check.

**Limitations.** Exponent vectors capture only the *power-law skeleton*: two quantities with identical dimensions need not be the same kind (momentum and impulse correctly share theirs; Reynolds and Froude regimes both dimensionless). Dimensional analysis cannot distinguish regimes that differ by a dimensionless ratio — that requires the physical mechanism (Parts 7–9).

## 4.2 Dimensional matrices and the Buckingham π theorem

**The dimensional matrix.** For a problem involving quantities Q₁,…,Qₙ with exponent vectors **d**ᵢ ∈ ℤ⁷, form the 7×n matrix D whose i-th column is **d**(Qᵢ). Row rank r = rank(D) ≤ min(7, n) counts the number of *independent* dimensional constraints.

**Theorem (Buckingham π, 1914/1917 [D04-B8]).** If a physically complete relation f(Q₁,…,Qₙ) = 0 involves n quantities whose dimensional matrix has rank r, then the relation is equivalent to a relation among n − r independent **dimensionless groups** π₁,…,π_{n−r} — monomial products Πᵢ Qᵢ^{pᵢ} satisfying Σᵢ pᵢ **d**(Qᵢ) = 0, i.e., vectors **p** in the right null space of D — and every other dimensionless monomial in the Qᵢ is a product of powers of these.

**Proof sketch.** The physically meaningful content of f is invariant under the group of unit rescalings (G = (ℝ⁺)⁷ acting on the exponent lattice). f therefore descends to a function on the orbit space, whose dimension is n − rank(D) = n − r, coordinatized by monomials annihilated by the scaling action — precisely the null-space vectors **p** ∈ ker(D). Any other dimensionless monomial is a product of powers of these, so n − r groups suffice and are necessary. Rigorous treatments: Bridgman [D04-B10], Sedov [D04-B12], Tolman [D04-B11]; critical assessments: Hunt [D04-B14], Freeman [D04-B15]. Level A as dimensional structure; applicability to a given problem is the empirical completeness assumption argued case by case.

**Choosing π groups.** Algorithmically: (i) list all controlling quantities and their vectors; (ii) build D; (iii) find a basis of ker(D) — dimension n − r; (iv) interpret each basis vector as a dimensionless group; (v) the governing law becomes F(π₁,…,π_{n−r}) = 0 among pure numbers. The theorem fixes the *number* and *form possibilities* of the law but never F itself — constants and shapes require experiment or theory.

**Worked example A — pendulum, revisited with full machinery.** Quantities: T, L, m, g, amplitude θ₀ (dimensionless, [θ₀] = 0). Dimension vectors: T:(0,0,1,0,0,0,0); L:(1,0,−1,0,0,0,0); m:(0,1,0,0,0,0,0); g:(1,0,−2,0,0,0,0); θ₀: zero vector. The matrix has rank 3 (rows M, L, T independent across L, m, g, T); n = 5 counting θ₀, but θ₀ contributes no column rank — effective n = 4 dimensional quantities → π count = 4 − 3 = 1. The single group: seek p = (p_T, p_L, p_m, p_g) with p_T T + p_L L + p_m m + p_g g dimensionless: M: p_m = 0; T: p_T − 2p_g = 0; L: p_L + p_g = 0 → choose p_g = −1: π = T·g^{1/2}·L^{−1/2}·m⁰ = T√(g/L). Hence T = √(L/g)·Φ(θ₀), where Φ is an arbitrary function of the dimensionless amplitude — which the small-angle expansion evaluates as Φ ≈ 2π(1 + θ₀²/16 + …). Dimensional analysis recovers the √(L/g) scaling *and* correctly predicts mass-independence, while the 2π and the amplitude correction come from mechanics (D01). Note the honest bookkeeping: including θ₀ as a fifth quantity but with zero vector gives n − r = 2 superficially; the correct count treats dimensionless quantities as already-reduced variables — a subtlety flagged by Hunt [D04-B14].

**Worked example B — the drag crisis.** Drag D on a smooth sphere of diameter d moving at speed U through fluid of density ρ and viscosity μ. Quantities: D, ρ, U, d, μ — five quantities, matrix rank 3 (M, L, T all present; I, Θ, N, J absent) → n − r = 2 π groups (standard choice):

$$C_D = \frac{D}{\tfrac12\rho U^{2}(\pi d^{2}/4)}, \qquad Re = \frac{\rho U d}{\mu}.$$

The theorem predicts the *entire* drag law collapses onto one curve C_D(Re) — no other combination of these five quantities yields a dimensionless function of them. This is what wind-tunnel data show: C_D ≈ 0.4–0.5 for 10³ ≲ Re ≲ 2×10⁵, then drops near Re ≈ 3–4×10⁵ ("drag crisis," boundary-layer transition) to ≈ 0.1–0.2. The groups organize the phenomenon but do not explain it — the mechanism belongs to D08. Roughness, if relevant, adds a dimensionless ratio or new quantity — the completeness caveat again.

**Worked example C — explosion scaling (Taylor–Sedov self-similarity).** A point explosion of energy E in a uniform fluid of density ρ produces a blast wave whose radius R(t) depends on (E, ρ, t) only (neglecting atmospheric stratification, which introduces g and length scales — the classic limitation). Quantities: R, E, ρ, t — four quantities, rank 3 → one π group. E has [M·L²·T⁻²], ρ [M·L⁻³], t [T], R [L]. Solving p_R R + p_E E + p_ρ ρ + p_t t = dimensionless gives R ∝ (E t²/ρ)^{1/5}. Sedov's similarity solution refines the prefactor: R = ξ₀(E t²/ρ)^{1/5} with ξ₀ ≈ 1.03 for air (γ = 1.4) [D04-B12, D01 cross-ref]. Numerically, for the Trinity test (E ≈ 8.4×10¹³ J for ~20 kt TNT, t = 0.025 s, ρ ≈ 1.2 kg·m⁻³): R ≈ 1.03·(8.4×10¹³·(0.025)²/1.2)^{1/5} ≈ 1.03·(4.38×10¹⁰)^{1/5} ≈ 1.03·134 ≈ 138 m — the same order as the photographed fireball radius at ~25 ms. Dimensional analysis alone could not give ξ₀ or the internal structure; it gave the *exponent* 1/5 — which is why blast scaling (and the famous "cube-root" vs "fifth-root" corrections for finite yield in stratified atmospheres) remains a living application. Level A mathematics; the application is Level B–C depending on regime.

**Figure 1.** *The π-theorem workflow:* physical quantities → exponent vectors → dimensional matrix D (7×n) → rank r → null space ker(D) → n−r independent dimensionless groups πᵢ → dimensionless governing relation F(π₁,…)=0 → compare with data/experiment. (Described; rendered in Part 13 as a vector diagram.)

## 4.3 Dimensional analysis of differential equations and scaling

When the relation f in §4.2 is a differential equation, dimensional analysis becomes **similarity analysis**: seek solutions invariant under rescaling of the independent variables. The classical result (Darwin 1922 [D04-B9]; Buckingham's "physically similar systems" [D04-B8]) is that scale-invariant equations admit **self-similar** solutions u(x,t) = t^α U(x/t^β) — the PDE reduces to an ODE in the similarity variable.

**Buckingham scaling of an ODE.** For du/dt = −k uⁿ, dimensional consistency fixes the relation between k's dimension and u's; rescaling t → λt forces u → λ^{−1/(n−1)}u for invariance, giving u(t) ∝ t^{−1/(n−1)} — the decay exponent is fixed by dimensional consistency alone, the prefactor by initial conditions. This is why power-law decays (and the exponential family when the rate is dimensionless, λt) are the only possibilities the algebra permits.

**Scaling exponents and regime selection.** In systems with multiple dimensionless groups, the magnitudes of the π's select asymptotic regimes: when one group → 0 or ∞, the solution approaches a limiting self-similar form. This is the doorway to **asymptotic matching and intermediate asymptotics** (Barenblatt's school — cross-ref D42/D50 for development). The π theorem tells you *which* dimensionless parameters can matter; perturbation theory tells you what happens when some are extreme.

**Limitations.** Dimensional ODE analysis presumes (i) a complete equation — no hidden dimensional quantity; (ii) exact or asymptotic scale invariance; (iii) self-similar boundary conditions — a finite domain length L introduces a new π = R/L and breaks pure self-similarity. Each is a documented failure mode [D04-B14, B15].

## 4.4 The SI defining equations as an algebraic system

The post-2019 SI [D04-B19, B20] can be read as a closed system of *defining equations* — each base unit fixed by an exact numerical value of a constant or reference phenomenon:

| Quantity | Defining equation (exact values) | Realization route |
|---|---|---|
| Second s | Δν(Cs hyperfine) = 9 192 631 770 Hz | Cs fountain primary frequency standards |
| Metre m | c = 299 792 458 m·s⁻¹ exact; m defined via c·s | interferometry against frequency combs |
| Kilogram kg | h = 6.626 070 15×10⁻³⁴ J·s exact; Kibble balance: mechanical power mgv equals electrical UI with U, I realized via Josephson (K_J = 2e/h) and single-electron devices | Kibble balance; X-ray crystal density (Avogadro) |
| Ampere A | e = 1.602 176 634×10⁻¹⁹ C exact | single-electron transport, Josephson + quantum Hall chains |
| Kelvin K | k_B = 1.380 649×10⁻²³ J·K⁻¹ exact | primary thermometry: acoustic gas, dielectric-constant gas, Doppler broadening |
| Mole mol | N_A = 6.022 140 76×10²³ mol⁻¹ exact | silicon sphere XRCD; electrochemical methods |
| Candela cd | K_cd = 683 lm·W⁻¹ exact for monochromatic radiation at 540 THz | cryogenic radiometry + photometric chain |

Level A. The mathematical structure is notable: the seven equations form a *triangular* system — s defines time; c then defines length; h and e then define mass and current jointly through the Kibble-balance power identity mgv = UI (a dimensional statement that only closes because the electrical realizations supply h and e); k_B defines temperature; N_A defines amount; K_cd defines luminous intensity. Because all constants are *exact*, the units are exact conventions; every *realization* carries uncertainty, which is why "exact kilogram" and "kilogram measured to 2×10⁻⁸" coexist without paradox — the unit is a definition, the realization is a measurement.

**Worked algebra — why the Kibble balance defines mass through h.** The balance equates mechanical power P_mech = mgv to electrical power P_elec = UI. Voltage is realized via the Josephson relation U = n₁f₁/K_J with K_J = 2e/h; current via counting electrons I = n₂e·f₂ (single-electron pump). Substituting: mgv = (n₁f₁h/2e)(n₂e f₂) = n₁n₂ f₁f₂ h/2 — e cancels; the measured mass is m = (n₁n₂ f₁f₂ h)/(2gv), proportional to h. Since h is fixed exactly, the equation *defines* the mass unit in terms of measurable frequencies and velocities: a measurement of a 1-kg artifact against a Kibble balance *is* a comparison against h. This is the deepest sense in which post-2019 units are "quantum": the Planck constant is the mass standard's operational content.

## 4.5 Uncertainty mathematics: propagation, Type A/B, Welch–Satterthwaite, coverage, Monte Carlo

**The law of propagation of uncertainty (LPU), derived.** Let y = f(x₁,…,xₙ) with input estimates xᵢ and standard uncertainties u(xᵢ). First-order Taylor expansion about the estimates gives δy ≈ Σᵢ cᵢ δxᵢ with sensitivity coefficients cᵢ = ∂f/∂xᵢ|ₓ₀. For uncorrelated inputs,

$$u_c^2(y) = \sum_i c_i^2 u^2(x_i) + 2\sum_{i<j} c_i c_j\, u(x_i,x_j),$$

where u(xᵢ,xⱼ) is the covariance; for independent inputs the covariance terms vanish. This is the **law of propagation of uncertainty** (GUM §5 [D04-B22]; NIST TN 1297 [D04-B25]). Sensitivity coefficients cᵢ carry units of output-per-input, which is why the budget is dimensionally consistent — a check worth doing by hand. Level A as a first-order approximation; its validity requires (i) linearity of f over the uncertainty range, (ii) input uncertainties small compared with the scale of nonlinearity, (iii) adequately characterized input distributions.

**Type A and Type B evaluation.** **Type A** [D04-B21, B22]: u from statistical analysis of repeated observations — for N readings, s/√N with ν = N−1. **Type B**: all other means — certificates (take stated u), resolution δx (rectangular → u = δx/(2√3)), specifications, priors. The distinction is *method of evaluation*, not origin; both feed the same u_c.

**Welch–Satterthwaite effective degrees of freedom.** When Type A components with finite νᵢ dominate, the effective degrees of freedom of u_c are

$$\nu_{\mathrm{eff}} = \frac{u_c^4(y)}{\sum_i c_i^4 u^4(x_i)/\nu_i},$$

which determines whether the coverage factor k ≈ 2 (Gaussian limit, ν→∞) or a larger t-value is required for a stated coverage probability. Level A (standard formula, GUM G.4).

**Coverage intervals.** Report y ± U with U = k·u_c. For ν_eff ≳ 30 and approximately Gaussian combined distribution, k = 2 gives ~95.45% coverage; smaller ν_eff demands t-distribution factors (e.g., ν = 4 → k ≈ 2.78 for 95%). The interval is an *assertion about the distribution of plausible values*, not a bound on error — the VIM framing of §3.7.

**Monte Carlo propagation (GUM Supplement 1) [D04-B23].** For strongly nonlinear models or non-Gaussian/asymmetric input distributions, replace the first-order formula by: assign each input a PDF reflecting all knowledge; draw M ≈ 10⁶ samples; propagate through f; take the output mean and standard deviation as estimate and standard uncertainty, and coverage intervals from output quantiles (2.5%/97.5% for ~95%). The supplement specifies convergence checks and when propagation of distributions is required — the gateway to Bayesian uncertainty treatment (boundary with D05/D07, §1.5).

**Worked example.** Reusing §3.11 (T = 2.0061 s, u(T) = 5.01×10⁻⁴ s): the length component is Type A from N = 10 readings (ν_L = 9), the g component Type B from a certificate (ν_g → ∞). Since the L-term dominates u_c², ν_eff ≈ 9 and the correct k for ~95% is t_{0.975}(9) ≈ 2.26, not 2.0: U ≈ 1.13×10⁻³ s. Report T = (2.0061 ± 0.0011) s — the naive k = 2 would understate the interval by ~12%, showing Welch–Satterthwaite is not pedantry.

## 4.6 Statistical foundations of measurement

The measurand result is modeled as a **random variable** Y with a probability distribution encoding all knowledge about it. The needed machinery is elementary:

- **Expectation and variance.** E[Y] is the probability-weighted mean; Var(Y) = E[(Y−E[Y])²] measures dispersion — the best estimate and squared standard uncertainty.
- **Estimators.** A statistic T(x₁,…,xₙ) is an **estimator** of θ. The **sample mean** x̄ is unbiased for μ; **sample variance** s² = Σ(xᵢ−x̄)²/(n−1) is unbiased for σ² (Bessel's correction exists because x̄ is itself estimated from the same data). Estimators trade **bias** against **variance**; MSE = bias² + variance quantifies the tradeoff.
- **Distributions of measurement results.** Repeated indications under stable conditions are often modeled Gaussian; a single reading quantized by instrument resolution is modeled rectangular over ±half-resolution; a certificate's stated uncertainty is typically Gaussian at stated coverage. Choosing the wrong shape misstates u — hence GUM's insistence that Type B evaluation state its assumed distribution.
- **Standard error of the mean.** For N independent repeated observations, s/√N is the standard uncertainty of the mean — the famous √N law. It applies only to *independent random* components; systematic components (§3.7) do not reduce with N — the single most important practical rule of measurement statistics.
- **Confidence intervals.** A (1−α) confidence interval is x̄ ± t_{α/2,ν}·s/√N; its frequentist interpretation — "the construction captures μ in fraction 1−α of repeated samplings" — differs subtly from the Bayesian credible statement given the data. GUM's uncertainty-as-dispersion convention sidesteps the debate operationally, but the distinction is real (Part 11).

**Limitations.** These are first-semester statistics at the edge of validity: correlated data, drift during measurement, and model inadequacy all violate independence/stationarity. Maximum likelihood, robust estimation, and hypothesis testing belong to D07/D41; D04's obligation is only that every reported uncertainty correctly reflect its evaluation method.

## 4.7 Error propagation in products and quotients: logarithmic differentials

For the ubiquitous case y = Πᵢ xᵢ^{aᵢ} (aᵢ real — integer for monomials, fractional for roots), logarithmic differentiation gives the compact rule. Take logs:

$$\ln y = \sum_i a_i \ln x_i \;\Rightarrow\; \frac{dy}{y} = \sum_i a_i\,\frac{dx_i}{x_i}.$$

Interpreting differentials as uncertainty contributions (valid to first order) and assuming independent inputs, the **fractional uncertainties add in quadrature, weighted by exponents**:

$$\frac{u(y)}{|y|} = \sqrt{\sum_i a_i^2\left(\frac{u(x_i)}{x_i}\right)^2}, \qquad u(y,y)\ \text{covariance terms omitted for independence}.$$

This is the workhorse formula of experimental physics: for y = x₁x₂/x₃ with all fractional uncertainties 1%, u(y)/y = √3% ≈ 1.73% — independent errors partially cancel, which is why careful experiments beat naive worst-case estimates. **Worst-case (linear) addition** Σ|aᵢ|uᵢ/|xᵢ| bounds the result under arbitrary correlation and is the conservative bound in safety-critical tolerance analysis; the quadrature rule assumes independence. Correlated inputs (the same thermometer calibrating two temperatures) require covariance terms restored — a standard source of underestimated uncertainty in multi-sensor systems.

**Worked example.** Density ρ = m/V with m = (250.0 ± 0.2) g (u = 0.2 g, rectangular→standard conversion already applied) and V = (100.0 ± 0.5) cm³. u(ρ)/ρ = √[(0.2/250.0)² + (0.5/100.0)²] = √[(8.0×10⁻⁴)² + (5.0×10⁻³)²] = √(6.4×10⁻⁷ + 2.5×10⁻⁵) = √(2.564×10⁻⁵) ≈ 5.06×10⁻³. ρ = 2.500 g·cm⁻³ → u(ρ) ≈ 0.0127 g·cm⁻³ → ρ = (2.500 ± 0.013) g·cm⁻³. The volume uncertainty dominates despite the smaller absolute number — fractional thinking reveals it.

## 4.8 Least squares: Legendre, Gauss, and the birth of error theory

The estimation of quantities from redundant, noisy data was given its modern form by **Adrien-Marie Legendre** (*Nouvelles méthodes*, 1805 [D04-B3]) and **Carl Friedrich Gauss** (*Theoria combinationis observationum erroribus minimis obnoxiae*, 1823 [D04-B2]); the priority dispute between them is a standard case study in the history of science (§2.6). Gauss's justification — that the arithmetic mean is the best linear unbiased estimator under Gaussian errors — was later generalized.

**The method.** Given observations yᵢ with standard uncertainties uᵢ and a model f(xᵢ; θ), the **least-squares estimator** minimizes the weighted residual sum

$$\chi^2(\boldsymbol\theta) = \sum_i \frac{[y_i - f(x_i;\boldsymbol\theta)]^2}{u^2(y_i)}.$$

For a linear model f = Aθ, the **normal equations** AᵀWAθ = AᵀWy (W = diag(1/u²)) give θ̂ = (AᵀWA)⁻¹AᵀWy with parameter covariance (AᵀWA)⁻¹. Equal-uncertainty data reduces to ordinary least squares; χ²_min with ν = n − p degrees of freedom is a goodness-of-fit test — χ²_min ≈ ν indicates consistency of model and stated uncertainties. Level A mathematics; full development (nonlinear fits, maximum likelihood) → D07/D41.

**Why it matters to D04.** Calibration curves (§3.5) are fitted by least squares; interlaboratory comparison data are analyzed by generalized least squares per JCGM 106 [D04-B24]; nearly every precision measurement in Parts 8–9 is a parameter estimation problem in disguise. The two-line summary: least squares is the optimal linear unbiased estimator under Gaussian noise, and its χ² diagnostic tells you whether your uncertainty budget is honest.

## 4.9 Dimensional analysis of constants, nondimensionalization, and the factor-label method

**Dimensions of constants.** A constant's dimension records what combination of base quantities it converts: G is [M⁻¹L³T⁻²], h is [M L² T⁻¹], c is [L T⁻¹], k_B is [M L² T⁻² Θ⁻¹]. Constants fall into classes: (i) **defining constants** — exact by convention post-2019 (h, e, k_B, N_A, c, Δν_Cs); (ii) **measured constants** — dimensionful with CODATA uncertainties (G, electron mass; α dimensionless); (iii) **conversion factors** — pure numbers or dimensioned ratios encoding conventions (1 eV = 1.602176634×10⁻¹⁹ J exact, since e is exact). A dimensionful constant is a *scale setter*: it converts between regimes (Compton wavelength ℏ/mc, Bohr radius a₀) — the first step toward natural units (D16/D21).

**Empirical constants.** In fitted laws (Antoine equation, power-law spectra), dimensional constants carry units set by the fit convention — calibration parameters, not universal constants. Checking their dimensions against the fitted quantity's is a necessary consistency check.

**Nondimensionalization.** Rewrite all variables as ratios to characteristic scales (L₀, U₀, …); the resulting equations contain only dimensionless groups — the π's of §4.2 — making explicit which parameters control which regimes. This is the working technique behind every scaling argument in Parts 7–9.

**The factor-label method, made rigorous.** The practical unit-conversion technique — multiplying by conversion factors written as labeled fractions (e.g., 1 km = 1000 m as "1000 m / 1 km") until unwanted units cancel — is exactly exponent arithmetic in disguise: each factor contributes its exponent vector to the bookkeeping. Its rigorous content is the homomorphism from unit expressions to ℤ⁷; its practical value is error-catching by inspection. The Mars Climate Orbiter failure (§1.8, §9.9) is the canonical counterexample of what happens when the bookkeeping is bypassed: ground software emitted pound-force values into a newton-expecting pipeline — a coherent-system violation that dimensional labels would have caught instantly.

## 4.10 Similitude, dimensionless groups, and model testing

**The three similarities** (concepts introduced §3.10, now with their mathematical basis). For model and prototype to behave identically in dimensionless terms:

- **Geometric similarity**: corresponding lengths share one scale ratio λ_L.
- **Kinematic similarity**: velocities scale as λ_L/λ_T; all kinematic quantities follow.
- **Dynamic similarity**: forces scale consistently — achieved iff *every* independent π group of the problem matches.

**The principal dimensionless groups** (catalog continued in Part 13):

| Group | Definition | Ratio of | Domain |
|---|---|---|---|
| Reynolds Re = ρUL/μ | inertia / viscous | fluids — D08 |
| Froude Fr = U/√(gL) | inertia / gravity | free-surface flows, ship waves — D08 |
| Mach Ma = U/c | inertia / compressibility | gas dynamics; relativistic limit Ma→∞ connects to D16 |
| Weber We = ρU²L/σ | inertia / surface tension | capillary flows, drops |
| Strouhal St = fL/U | unsteadiness / advection | vortex shedding, acoustics |
| Prandtl Pr = ν/α | momentum / thermal diffusion | heat transfer |
| plasma β = p/(B²/2μ₀) | thermal / magnetic pressure | magnetized plasmas — D36 |

Each group is a null-space vector of its problem's dimensional matrix; matching them between model and prototype is precisely the statement that model and prototype occupy the same point in π-space — hence identical dimensionless behavior. **Model testing** (§9.8) exploits this: a 1:50 wind-tunnel model at 50× speed reproduces prototype Re; a 1:100 towing-tank model at matched Fr reproduces wave patterns. Where two groups conflict (Re vs Ma in high-speed wind tunnels; Fr vs Re in free-surface ship models — "Froude–Mach conflict," §10.4), no exact similitude exists and distorted or multi-environment testing is required.

**Cross-references.** The fluid-mechanics consequences (boundary layers, turbulence onset, shock formation at Ma > 1) belong to **D08**; the relativistic extension (c as ultimate velocity scale) to **D16**; plasma parameters (Lundquist number, magnetic Reynolds number, plasma β) to **D36**. D04 owns only the algebraic content: these groups exist, they exhaust the independent dimensionless combinations, and matching them is the definition of dynamic similarity.

**Worked example.** Froude scaling for a ship: prototype L_p = 300 m at U_p = 15 m·s⁻¹; model at λ_L = 1/50 → L_m = 6 m, U_m = U_p√λ_L ≈ 2.12 m·s⁻¹. Then Re_m/Re_p = λ_L·√λ_L ≈ 2.8×10⁻³ — viscous effects are ~350× stronger in the model: Froude scaling reproduces wave-making but not skin friction, which requires separate correction (a standard limitation, §10.4). Three numbers showing both the power and the price of similitude.

## 4.11 Significant figures and rounding rules

The reporting conventions of §3.8 now get their mathematical justification:

- **Counting rule.** All digits from the first nonzero digit through the last *certain* digit are significant; trailing zeros are significant only with an explicit decimal point or scientific notation (1.500 m has four sig figs; 1500 m is ambiguous — write 1.5×10³ m).
- **Rounding rule.** Round at the final retained digit; the standard convention is **round half to even** (banker's rounding). The critical rule is *defer rounding*: carry full precision through all intermediate calculations and round only the final result — premature rounding is the most common numerical error in practice.
- **Uncertainty reporting (GUM/QUAM rule).** State the uncertainty with at most two significant digits; round the value to the same decimal place as the uncertainty's last digit. Examples: (2.0061 ± 0.0011) s; never (2.00610 ± 0.00113) s. The rule enforces honesty: extra digits assert information the measurement does not contain (§3.8).
- **Relative vs absolute.** Absolute uncertainty u applies at the last digit place; relative uncertainty u/|x| is scale-free — the quantity to quote when comparing instruments or methods.
- **Guard bands.** When a specification limit exists, the measured interval must be compared against it with an explicit guard band — treated formally in Part 9 (§9.7).

**Worked example.** Compute T = 2π√(L/g) with L = 1.0000 m (exact for this example), g = 9.80665 m·s⁻²: T = 2π√(1/9.80665) = 2.00607… s. With u(T) = 1.1×10⁻³ s (from §4.5), report T = (2.0061 ± 0.0011) s. Check: uncertainty's last digit is the fourth decimal; value rounded to fourth decimal — consistent. If instead u had been 0.01 s, the report would be (2.01 ± 0.01) s — the value's precision degrades with the uncertainty, never the reverse.

**Limitations.** Significant figures are a *reporting* convention, not an uncertainty method: they encode an approximation to the real uncertainty structure. Modern metrology prefers stating u explicitly; sig figs remain essential for quick estimation and legacy data.

---

## Part 4 synthesis

Part 4 has assembled the three mathematical pillars on which the rest of the treatise stands: **the exponent lattice** (§4.1–4.3) — every physical equation is a statement about vectors in ℤ⁷, and the Buckingham π theorem reduces any complete problem to its independent dimensionless groups; **the SI defining system** (§4.4) — seven exact constants whose algebraic interconnection makes every unit a convention anchored to nature; and **the uncertainty calculus** (§4.5–4.8, 4.11) — first-order propagation, Type A/B evaluation, Welch–Satterthwaite, coverage factors, Monte Carlo fallback, and the estimation theory (least squares) that turns redundant data into parameters with honest uncertainties. §4.9–4.10 supplied the working techniques — constants as scale-setters, nondimensionalization, similitude — and §4.7 the everyday quadrature rule.

**Part 4 complete.**

---

## SESSION CONTINUITY RECORD (Installment 03)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          4 (complete)
CURRENT CHAPTER:       Ch. 4 (Parts 1–4 complete)
COMPLETED SECTIONS:    Part 4 §§4.1–4.11 (exponent vectors ℤ⁷ & homogeneity as linear
                       constraint; dimensional matrix 7×n, rank, ker(D), Buckingham π
                       theorem + proof sketch + worked examples pendulum/drag crisis/
                       Taylor–Sedov explosion; dimensional ODE similarity & self-similar
                       solutions; SI 7 defining equations as triangular algebraic system
                       + Kibble-balance m∝h derivation; LPU from first-order Taylor,
                       Type A/B, Welch–Satterthwaite, coverage intervals, Monte Carlo
                       per GUM-S1; statistical foundations — estimators, bias/variance,
                       Bessel, SEM, CI vs credible; logarithmic-differential quadrature
                       rule; least squares Legendre/Gauss, normal equations, χ²; constant
                       taxonomy, nondimensionalization, factor-label rigor; similitude —
                       three similarities, group catalog Re/Fr/Ma/We/St/Pr/β, Froude ship
                       worked example; sig-fig rules + worked report)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: PENDING (wc -w this file); cumulative ~13,500 of 60,000 (~22.5%)
SOURCES CONSULTED:     SI Brochure 9th ed. [B19]; mise en pratique docs [B20]; VIM [B21];
                       GUM [B22]; GUM-S1 [B23]; JCGM 106 [B24]; NIST TN 1297 [B25];
                       ISO 80000-1 [B27]; Green Book [B28]; Taylor [B29]; Bevington [B30];
                       Hughes & Hase [B31]; Kirkup & Frenkel [B32]; QUAM:2012 [B46];
                       Gauss 1823 [B2]; Legendre 1805 [B3]; Maxwell 1875 [B4];
                       Bridgman [B10]; Tolman [B11]; Sedov [B12]; Langhaar [B13];
                       Hunt [B14]; Freeman [B15]; Darwin 1922 [B9]; Buckingham [B8]
EQUATIONS DOCUMENTED:  d(Q)∈Z⁷; d(Qⁿ)=n·d(Q); D 7×n matrix, rank r; π count n−r;
                       ker(D) basis; F(π₁..π_{n−r})=0; T=√(L/g)·Φ(θ₀);
                       C_D=D/(½ρU²A); Re=ρUd/μ; R=ξ₀(Et²/ρ)^{1/5}, ξ₀≈1.03;
                       SI defining table (7 rows); Kibble balance mgv=n₁n₂f₁f₂h/2;
                       LPU u_c²=Σcᵢ²u²(xᵢ)+2Σcᵢcⱼu(xᵢ,xⱼ); ν_eff=u_c⁴/Σ(cᵢ⁴uᵢ⁴/νᵢ);
                       U=k·u_c; u(y)/y=√Σaᵢ²(uᵢ/xᵢ)²; χ²=Σ[yᵢ−f]²/u²;
                       θ̂=(AᵀWA)⁻¹AᵀWy; Re/Fr/Ma/We/St/Pr/β catalog;
                       Fr scaling U_m=U_p√λ_L
IMPORTANT CONCEPTS ESTABLISHED: exponent lattice ℤ⁷; dimensional matrix null space = π
groups; π theorem + limits; ODE similarity/self-similarity; SI triangular defining system;
                       unit exact vs realization uncertain; Kibble algebra; LPU; Type A/B;
                       Welch–Satterthwaite; coverage factor vs t; Monte Carlo (GUM-S1);
                       estimators, bias/variance, Bessel, SEM, CI vs credible; quadrature
                       rule; least squares & χ²; constant taxonomy; nondimensionalization;
                       factor-label rigor; three similarities; dimensionless-group catalog;
                       Froude–Mach conflict preview; sig-fig rules (half-even, defer rounding)
CROSS-REFERENCES CREATED: D01 (mechanics derivations, blast physics), D03/D07 (CLT,
                       probability depth), D05/D07 (Bayesian uncertainty boundary),
                       D08 (fluid mechanics: Re, boundary layers, Fr ship waves),
                       D16 (relativistic Mach limit, c as scale), D21 (natural units),
                       D26/D50 (anomalous dimensions, critical phenomena),
                       D36 (plasma β, Lundquist, magnetic Re), D41 (deep statistics),
                       D42 (asymptotic matching, numerical error), D44 (SET/Josephson
                       device physics)
UNRESOLVED RESEARCH QUESTIONS: Taylor–Sedov ξ₀ value (≈1.03) quoted from Sedov [B12]/
                       standard blast literature — should be cross-checked against a
                       primary numerical source at Part 13 archive stage; drag-crisis
                       Re range (~3–4×10⁵) is textbook-level (Schlichting) not in
                       BIBLIOGRAPHY — flag for citation or soften wording at audit;
                       candela K_cd=683 lm/W wording verified against SI Brochure §2.3
                       (carried from Inst-02 note)
KNOWN ERRORS REQUIRING REVIEW: none flagged
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-04.md — Part 5 complete (Fundamental
                       Laws, Principles & Equations per TOC: 5.1 SI definitions +
                       defining equations detail incl. mise en pratique; 5.2 coherence
                       principle; 5.3–5.5 LPU/u_c/U as "laws" (consolidate — Part 4
                       already derived them mathematically, Part 5 should present
                       canonical forms + GUM clause references without re-deriving);
                       5.6 homogeneity as meta-law; 5.7 π theorem canonical statement;
                       5.8 traceability master relation; 5.9 equation catalog table —
                       avoid duplicating Part 4 content; elevate to "laws" framing,
                       add GUM clause numbers, add any missing defining-relation detail)
NOTE: Installments running compact: Inst-01 4,299 / TOC-est 9,600; Inst-02 4,597 / 7,200;
       Inst-03 ~5,200 / 5,400. Cumulative ~14,100 of 60,000 (~23.5%). At this rate the
       8-installment plan reaches ~55–57k — a ninth installment or deeper Parts 5–15
       will be needed to hit target. Plan file should be updated at next audit.
```

---

*End of Installment 03. Installment 04 opens Part 5 — the canonical "laws and equations" framing of metrology — without re-deriving what Part 4 established.*
