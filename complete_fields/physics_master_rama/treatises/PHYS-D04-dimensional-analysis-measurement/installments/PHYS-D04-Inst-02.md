---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "8,896 cumulative (4,597 this installment by wc -w; prior 4,299)"
completion_status: "IN PROGRESS — Installment 2 of 8 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, vectors, elementary calculus, basic probability and statistics"
primary_subjects: "Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards"
related_domains: "PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,"
---
# PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT

```
DOCUMENT ID:            PHYS-D04
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          04
DOMAIN TITLE:           Dimensional Analysis and Physical Measurement
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      8,896 cumulative (4,597 this installment by wc -w; prior 4,299)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 8 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, vectors, elementary calculus, basic probability and statistics
PRIMARY SUBJECTS:       Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards
RELATED DOMAINS:        PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,
                        PHYS-D07, PHYS-D08, PHYS-D16, PHYS-D20, PHYS-D24, PHYS-D41, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Dimensional bookkeeping (exponent vectors), error propagation, least squares (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; the experiment *of metrology* is the subject of Parts 8–9
PRIMARY SOURCES:        SI Brochure 9th ed. (BIPM 2019); JCGM 200:2012 (VIM); JCGM 100:2008 (GUM);
                        CODATA 2018/2022 (Mohr et al., Rev. Mod. Phys. 93, 2021); Delambre & Méchain, Base du
                        système métrique décimal (1806–10); Maxwell, "Dimensions," Encyclopædia Britannica 9th ed.
SECONDARY SOURCES:      Bridgman, Dimensional Analysis (1922); Langhaar (1951); Sedov (1959); Taylor (1997);
                        Robinson & Schlamminger, Rev. Mod. Phys. 89 (2017); Stock, Metrologia 54 (2017);
                        Alder, The Measure of All Things (2004)
KNOWN LIMITATIONS:      Installments 3–8 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D04-Inst-03.md (Part 4: Mathematical Foundations)
```

**Installment:** 02 · **Parts covered:** Part 3 (complete, §§3.1–3.11) · **Evidence classification:** Level A claims (SI definitions, VIM/GUM terminology, CODATA values) marked where relevant.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*This part builds the vocabulary on which the entire corpus's measurement claims rest. All definitions follow JCGM 200:2012 (VIM) [D04-B21] and the SI Brochure 9th ed. [D04-B19] unless noted; ambiguity between everyday and technical usage is flagged deliberately.*


![PHYS-D04 Dimensional Analysis and Physical Measurement: Sphere drag crisis C_D(Re)](assets/plots/dimensional_scaling.png) <!-- asset:PHYS-D04-dimensional_scaling.png -->
## 3.1 Physical quantity: the atom of the discipline

A **physical quantity** (VIM 1.1) is a property of a phenomenon, body, or substance that can be expressed quantitatively — that is, as a number multiplied by a reference quantity of the same kind. Three inseparable elements form the discipline's atom:

- **Quantity** — *what* is being described (length, mass, force, temperature…).
- **Unit** — *against what* it is expressed (metre, kilogram, newton, kelvin…); a quantity of the same kind chosen by convention as the reference.
- **Dimension** — *how* the quantity scales relative to the base quantities under change of units; a structural property, not a number.

The formal statement of quantity is **Q = q · Q_ref** (a number times a reference); in the corpus convention the unit is written in brackets: Q = q·[Q], with q the *numerical value in the chosen unit*. The same physical quantity has different numerical values in different units — length 1 m = 100 cm — and the *quantity value* Q is the pair (number, unit), not the bare number. Level A.

**Scalar vs vector quantities.** A **scalar quantity** has magnitude only (mass, temperature, energy); a **vector quantity** has magnitude and direction (displacement, velocity, force); higher-rank quantities (stress tensor, moment of inertia tensor) belong to the tensor hierarchy of D03/D09. Dimensional analysis treats their common dimension.

**Extensive vs intensive quantities.** An **extensive quantity** scales with system size — mass, volume, energy, entropy — and is additive for subsystems; an **intensive quantity** is size-independent — temperature, pressure, density, chemical potential — and equalizes across equilibrium boundaries (zeroth and first laws of thermodynamics, D06). The distinction is operationally vital: only intensive quantities can serve as equilibrium criteria, and only extensive quantities can be "totaled." Mixing them is a classic error (see §3.11).

**State variables.** A **state variable** specifies a system's thermodynamic state (p, V, T, S…) independently of how the state was reached; path-dependent quantities (work, heat, most "efforts") are not state variables. The choice of the minimal complete set of state variables defines the thermodynamic description — machinery of D06 assumed here.

**Conditions of application.** The quantity concept presupposes that the property is *quantifiable* — that a meaningful numerical assignment exists and is reproducible under the measurement model of §3.4. Properties that resist quantification ("beauty," "stability" in colloquial use) fall outside physics proper or must first be operationalized (D05).

**Common misunderstanding.** "A quantity is a number with units attached" reverses the logic: the *quantity* is the physical property; the number–unit pair is a *representation* of it. Two measurements in different units report the same quantity.

## 3.2 Dimension, dimensional monomial, and dimensional homogeneity

The **dimension** of a quantity is the set of exponents with which the chosen **base quantities** enter it — formally a **dimensional monomial** in the base-dimension symbols. With the SI base quantities (length L, mass M, time T, electric current I, thermodynamic temperature Θ, amount of substance N, luminous intensity J), examples: [length] = L¹, [velocity] = L·T⁻¹, [force] = M·L·T⁻², [energy] = M·L²·T⁻². A **dimensionless** quantity has all exponents zero (reynolds number, refractive index, fine-structure constant).

**Derived vs base dimensions.** The seven SI base dimensions generate all others by products and powers; there is no dimensional content beyond the exponent vector. The choice of base set is *conventional* — Maxwell's 1875 treatment [D04-B4] already discussed alternative bases; different choices (e.g., charge instead of current, D11) reorganize the algebra without changing physics. Level A.

**Dimensional homogeneity** is the discipline's master constraint: in any physically meaningful equation relating quantities, every term must have the same dimension — the equation must be *homogeneous* in dimensions. Equivalently, the equation must be invariant under an arbitrary rescaling of the base units. Violations signal either an error, a missing quantity, or a domain outside the equation's validity. The systematic machinery (exponent vectors, dimensional matrices, the null-space theorem) is Part 4.

**Conditions.** Homogeneity applies to equations *claimed to be physically complete*. Empirical fits (e.g., the Antoine vapor-pressure equation with dimensional constants whose units depend on the fit) are exempt by construction — their constants carry units that encode the convention, a point pursued in §3.3 and Part 4.

**Mathematical representation.** Assign to each quantity X the vector **d**(X) ∈ ℤ⁷ (exponents of L,M,T,I,Θ,N,J; extended to ℝ for non-integer powers in scaling analysis). Equation homogeneity ⇔ all terms share one vector. This linear-algebraic formulation is developed in §4.1.

**Worked illustration: dimension of a "new" quantity.** Suppose a quantity σ is introduced operationally as *force per unit length acting along a line on a surface* — the definition of surface tension, but obtained here purely by dimensional construction. Force has [F] = M·L·T⁻²; per unit length contributes L⁻¹, so [σ] = M·T⁻². An independent route: surface energy per unit area gives [E/A] = (M·L²·T⁻²)/L² = M·T⁻² — the same exponent vector, so the two definitions are dimensionally compatible and may be equated. The check is not decorative: had the second route yielded M·L⁻¹·T⁻², the definitions could not describe the same physical object and one would be an error. This is the daily use of dimensional homogeneity — a grammar check that costs one line and catches a large class of mistakes before any computation begins.

## 3.3 Unit systems: coherent, SI, cgs, engineering, natural

A **system of units** is a chosen set of base units together with rules for forming derived units. A system is **coherent** when derived units are formed purely as products and powers of base units *with no numerical factor* — so that every equation written in base units holds numerically unchanged when quantities are expressed in derived units. SI is coherent: 1 N = 1 kg·m·s⁻² exactly; 1 J = 1 N·m exactly. The **cgs** system (centimetre–gram–second) is also coherent but yields different derived-unit names (dyne, erg) and, in electromagnetism, the infamous esu/emu split (D11/D12). The **engineering (technical) unit system** mixes force and mass bases — the kilogram-force (kp, "kilopond") as a force unit alongside the kilogram as mass — and is **non-coherent**: equations acquire g_c factors (≈9.80665 m·s⁻² in SI expression), the root of most unit-mismatch engineering failures including the Mars Climate Orbiter (§9.9). **Natural units** (ℏ = c = k_B = 1) set fundamental constants to unity — coherent but non-commensurable with everyday measurement; treated fully in D16/D21 with a preview in §4.8.

**The SI base units, post-2019.** Since 20 May 2019 all seven base units are defined by fixing exact values of constants or reference phenomena — Level A, SI Brochure [D04-B19]:

| Base quantity | Unit | Symbol | Defining relation / exact constant |
|---|---|---|---|
| Length | metre | m | c = 299 792 458 m·s⁻¹ exact; 1 m = distance light travels in vacuum in 1/299 792 458 s (17th CGPM, 1983) |
| Mass | kilogram | kg | h = 6.626 070 15×10⁻³⁴ J·s exact; realized via Kibble balance and X-ray crystal density |
| Time | second | s | Δν_Cs = 9 192 631 770 Hz exact (hyperfine transition of ¹³³Cs) |
| Electric current | ampere | A | e = 1.602 176 634×10⁻¹⁹ C exact; realized via single-electron transport and Josephson+quantum-Hall chains |
| Thermodynamic temperature | kelvin | K | k_B = 1.380 649×10⁻²³ J·K⁻¹ exact; realized via acoustic gas thermometry, dielectric-constant gas thermometry, Doppler broadening |
| Amount of substance | mole | mol | N_A = 6.022 140 76×10²³ mol⁻¹ exact |
| Luminous intensity | candela | cd | Δν_m-90 = 540×10¹² Hz exact for monochromatic radiation at 540 THz (photometric K_cd ≈ 683 lm/W) |

**Derived units** are formed from base units by the coherent rules; 22 carry special names (newton, pascal, joule, watt, coulomb, volt, ohm, farad, henry, tesla, weber, siemens, becquerel, gray, sievert, hertz, lumen, lux, katal, degree Celsius, steradian, radian). Their definitions are products of powers of base units — e.g., [N] = M·L·T⁻², [Ω] = M·L²·T⁻³·I⁻². The full catalog with CODATA status appears in Part 13.

**Unit conversion** is exponent arithmetic: converting X from unit u₁ to u₂ multiplies by (u₁/u₂)^(dimensional factors); in vector form it is a shear in the exponent lattice — formalized in §4.10 as the factor-label method.

## 3.4 Measurement, measurand, and the result of measurement

A **measurement** (VIM 2.1) is the process of experimentally obtaining one or more **quantity values** that can reasonably be attributed to a **measurand** — the particular quantity intended to be measured, specified by its definition and the relevant quantity values of influence quantities. Level A.

**Direct vs indirect measurement.** A **direct measurement** obtains the quantity value by comparison with a reference of the same kind (weighing against a standard mass; length comparison against gauge blocks). An **indirect measurement** determines the measurand through a **measurement model** — a functional relationship involving other measured quantities. Nearly all precision measurements are indirect: temperature via resistance, mass via Kibble balance, length via interferometric fringe counting. The **comparison principle** — that measurement reduces to *comparison against a reference* — is the deepest operational fact of metrology; even "absolute" realizations (a Cs fountain) are comparisons against a defined transition frequency.

**Measurement model.** Symbolically, a measurement result is the output of a model

  Y = f(X₁, X₂, …, X_N, θ₁, θ₂, …),

where the X_i are input estimates with standard uncertainties u(X_i), and the θ_j collect influence quantities (corrections, bias terms, environmental parameters) evaluated through the model. The model need not be linear; its first-order propagation is the **law of propagation of uncertainty** (Part 5).

**Conditions of application.** VIM requires the measurand to be *specified* — quantity, definition, and relevant conditions — before measurement begins; an underspecified measurand produces formally valid but meaningless results. Measurement presupposes the existence of a stable comparison hierarchy (§3.5); "measuring" against a private, uncalibrated reference yields a number, not a metrological result.

## 3.5 Standards, realization, calibration, traceability

**Measurement standard** (VIM 5.1): a reference used as the basis for measurement of a quantity — a *realization* of the unit, a measuring instrument, a reference material, or a reference set of values. The hierarchy runs:

- **Primary standard**: establishes the unit at the highest metrological quality, typically a **realization** of the SI definition itself (a primary Cs fountain for the second; a primary Kibble balance for the kilogram; a primary thermometer for the kelvin). Post-2019 the primary standard *is* the realization of the defining constant — Level A [D04-B19, B20].
- **Secondary / working / transfer standards**: calibrated against the primary (or against another standard of stated quality) and used for dissemination — gauge blocks, mass standards (E₂ class), platinum resistance thermometers, Josephson arrays, quantum Hall devices.
- **Reference standard**: the specific standard designated for a given use, chosen for stability and low uncertainty.
- **Conventional value**: a value assigned by agreement rather than by SI definition — historically K_J = 2e/h and R_K = h/e² fixed at conventional values in 1990 to bridge pre-2019 electrical realizations; today all SI values are exact conventions, and "conventional" now marks non-SI agreed values (e.g., T90 scale values before 2019, retained scale names).

**Realization** (mise en pratique): the physical procedure that reproduces the unit defined by a constant — a primary realization must itself carry an uncertainty; the *unit* is exact, the *realization* is not. This distinction, central since 2019, resolves the apparent paradox of an "exact kilogram" that can still be measured with uncertainty.

**Calibration** is the operation that establishes, under specified conditions, the relation between the values indicated by a measuring instrument and the reference values realized by standards. A **calibration curve** is the functional (often fitted linear or polynomial) relation between instrument indication and reference value, used to correct indications and to interpolate between calibration points. **Adjustment** is the deliberate modification of an instrument to bring it into specification; **verification** is the check that an instrument meets a stated requirement — three operations routinely conflated (§3.10).

**Traceability** (VIM 2.41): the property of a measurement result whereby the result can be related to a reference through a documented, unbroken chain of comparisons, each with stated uncertainties. The chain terminates at the SI definition (the exact constant). Metrological traceability is the infrastructure that makes "1.000 kg" in two different countries the *same* quantity value — see §3.9 for the institutions that enforce it.

**Example traceability chain (mass).** A pharmaceutical balance reads 100.00 mg. The chain runs: (i) a national metrology institute realizes the kilogram via a primary Kibble balance against fixed h and electrical quantum standards; (ii) it calibrates a transfer standard (a platinum–iridium or stainless-steel weight of class E₂) by comparison; (iii) an accredited calibration laboratory compares the user's balance against traceable E₂-class weights by substitution weighing (Borda's method or its modern variants); (iv) the calibration certificate states the balance's indication–mass relation with an expanded uncertainty, e.g., U = 0.02 mg, k = 2. Every link carries its own uncertainty, and the result's combined uncertainty is the propagated sum. The practical test of traceability is that any competent laboratory could *reconstruct* this chain and obtain a consistent result — which is exactly what §3.9's key comparisons verify.

## 3.6 Uncertainty vocabulary: standard, combined, expanded

**Measurement uncertainty** (VIM 2.26): a non-negative parameter characterizing the dispersion of the quantity values that could reasonably be attributed to the measurand. It is not an error (§3.7) and not a bound on error — it is the *dispersion of possible values* consistent with the information available.

- **Standard uncertainty** u(xᵢ): the uncertainty expressed as a standard deviation — either evaluated **Type A** (statistical analysis of repeated observations) or **Type B** (other means: calibration certificates, resolution limits, prior knowledge).
- **Sensitivity coefficient** cᵢ = ∂f/∂xᵢ: the partial derivative of the measurement model with respect to input i, converting u(xᵢ) into the output's contribution. Units carry through: cᵢ has units of output per unit input.
- **Combined standard uncertainty**: u_c²(y) = Σᵢ cᵢ²u²(xᵢ) + 2Σᵢ<ⱼ cᵢcⱼu(xᵢ,xⱼ) — the first-order propagation formula (law of propagation of uncertainty), exact for linear models and adequate for mildly nonlinear ones.
- **Expanded uncertainty** U = k·u_c: an interval y ± U intended to contain the measurand's plausible values with a stated coverage probability; **coverage factor** k ≈ 2 corresponds to ~95% under an approximately Gaussian combined distribution.
- **Accuracy, precision, trueness**: VIM distinguishes *accuracy of measurement* (closeness of agreement between a measured quantity value and a true quantity value — a property of the result, conceptually unmeasurable because the true value is unknowable), *measurement precision* (closeness of agreement among indications — a property of the instrument/procedure), and *measurement trueness* (closeness of the mean of indications to the true value). In everyday use "accurate" conflates all three — flagged in §3.10.

**Conditions.** GUM first-order propagation assumes the model is adequately linear over the uncertainty range and input uncertainties are small relative to the scale of nonlinearity; GUM Supplement 1 [D04-B23] handles violations via Monte Carlo propagation.

## 3.7 Error taxonomy: random, systematic, gratuitous — and the VIM reframing

Historical usage (Chauvenet [D04-B17]; Taylor [D04-B29]) classified **error** as the difference between a measured value and the (unknowable) true value, split into:

- **Random error**: fluctuates unpredictably between repetitions; averages down as 1/√N; quantified by standard deviation of the mean.
- **Systematic error**: persists across repetitions in a fixed direction (calibration bias, zero offset, temperature effect); does not average away; reduced only by correction or better technique.
- **Gratuitous error** (blunder): an outlying mistake — misrecorded digit, wrong unit — that corrupts results; detected by replication and consistency checks, not by statistics.

**The VIM reframing** [D04-B21] is decisive: since the *true value* (VIM's "true quantity value," itself a conceptual ideal) cannot be known, modern metrology treats error as a theoretical construct and reports *uncertainty* instead — the dispersion of values consistent with the evidence. Systematic effects enter the uncertainty budget as corrections with associated uncertainties rather than as "errors." The random/systematic dichotomy remains useful pedagogy but the rigorous object is the uncertainty budget.

## 3.8 Significant figures and reporting

**Significant figures** are the digits of a reported value that carry information about the measurement; trailing zeros after a decimal are significant, those without a decimal are ambiguous (resolved by scientific notation). The reporting convention couples value and uncertainty: the uncertainty is stated with at most **two significant digits**, and the value is rounded to the same decimal place as the uncertainty's last digit. Example: L = (1.0234 ± 0.0012) m, not 1.02340 ± 0.00120 m — extra digits assert information the measurement does not contain. Rounding follows the round-half-even convention at the final digit; intermediate rounding must be deferred until the end of the calculation (a top source of student error).

## 3.9 Comparability institutions: reference materials, comparisons, KCDB

**Reference material** (RM): a material sufficiently homogeneous and stable with respect to one or more specified properties, established for use in measurement — a certified reference material (CRM) carries certified values with uncertainties for metrological traceability. RMs anchor chemical, biological, and physical measurements where a physical constant cannot serve (amount-of-substance, clinical chemistry).

**Interlaboratory comparison**: an organization, performance, or measurement comparison in which participating laboratories measure the same artifact or measurand under stipulated conditions, used to demonstrate competence and comparability. **Key comparisons** are the formal subset registered under the CIPM Mutual Recognition Arrangement (MRA, 1999): **CIPM key comparisons (KC)** for national metrology institutes and **supplementary comparisons (KCDB)** for other institutes. Results are published in the **KCDB** with degrees of equivalence — the quantitative evidence that "traceable" means *demonstrably equivalent*, not merely *claimed* traceable. Accreditation of laboratories to ISO/IEC 17025 [D04-B26] is the complementary institutional mechanism. Level A.

## 3.10 Similarity and similitude (concepts)

**Geometric similarity**: corresponding lengths in model and prototype share a constant scale ratio. **Kinematic similarity**: velocities (and derived quantities like acceleration, frequency) scale consistently — velocities scale as length/time. **Dynamic similarity**: forces scale consistently — pressure, stress, and all dimensionless groups (Reynolds, Froude, Weber, Mach) match between model and prototype. Similitude is the engineering payoff of dimensional analysis: a correctly scaled wind-tunnel or towing-tank model reproduces the prototype's dimensionless behavior. Formal development → Part 4 (π theorem) and Part 7 (phenomena); model testing surveyed in §9.8.

## 3.11 Worked example: uncertainty propagation for a pendulum period

Let T = 2π√(L/g), with L = (1.0000 ± 0.0005) m (u = 5×10⁻⁴ m, rectangular) and g = (9.80665 ± 0.00001) m·s⁻² (u = 1×10⁻⁵ m·s⁻², taken as standard). Sensitivity coefficients: c_L = ∂T/∂L = π/(√(gL)) = T/(2L); c_g = ∂T/∂g = −T/(2g). With T = 2π√(1.0000/9.80665) = 2.0061 s:

u²(T) = (T/2L)²u²(L) + (T/2g)²u²(g)
      = (2.0061/(2·1.0000))²(5×10⁻⁴)² + (2.0061/(2·9.80665))²(1×10⁻⁵)²
      ≈ (1.0031)²(2.5×10⁻⁷) + (0.10227)²(1×10⁻¹⁰)
      ≈ 2.515×10⁻⁷ + 1.05×10⁻¹² ≈ 2.515×10⁻⁷ s²

u(T) ≈ 5.01×10⁻⁴ s; U = 2u_c ≈ 1.0×10⁻³ s. Report: T = (2.0061 ± 0.0010) s (U, k = 2, ~95%). The length uncertainty dominates by five orders of magnitude — the budget makes visible which measurement to improve next. Dimensional check: c_L has units s·m⁻¹ (T per L), consistent — sensitivity coefficients carry the model's dimensional structure.

## 3.12 Terminology distinctions (critical pairs)

| Pair | Distinction |
|---|---|
| Quantity vs unit vs dimension | Quantity = physical property; unit = chosen reference magnitude; dimension = exponent structure under unit rescaling. Number+unit represents quantity; dimension is structural. |
| Base vs derived unit | Base units are defined independently (the seven of §3.3); derived units are coherent products/powers of base units. "Derived" describes formation, not importance. |
| Coherent vs non-coherent system | Coherent: derived units need no numerical factor (SI, cgs, natural); non-coherent: conversion factors enter equations (engineering kgf system, some mixed systems). |
| Measurement vs result of measurement | Measurement is the *process*; result of measurement is the *set of quantity values* it yields (typically estimate + uncertainty). Process vs outcome. |
| Measurand vs measured quantity | Measurand is the *intended* quantity, specified beforehand; measured quantity is what the model actually estimates. Specification vs realization. |
| Error vs uncertainty | Error = (unknowable) difference from true value; uncertainty = dispersion of plausible values given the evidence. Historical vs VIM framing. |
| Accuracy vs precision vs trueness | Accuracy = agreement with true value (result-level, ideal); precision = agreement among indications (procedure-level); trueness = mean agreement with true value. Colloquially fused; VIM separates. |
| Calibration vs adjustment vs verification | Calibration establishes the indication–reference relation (may produce a certificate); adjustment modifies the instrument to meet spec; verification checks conformity without modification. |
| Type A vs Type B uncertainty | Type A: evaluated by statistical analysis of repeated observations; Type B: by all other means (certificates, resolution, priors). Method of evaluation, not of origin. |
| Primary vs working standard | Primary realizes the SI definition directly; working standards are calibrated against primaries and used routinely. Definition-level vs dissemination-level. |
| Extensive vs intensive quantity | Extensive scales with size and adds (mass, energy); intensive is size-independent and equalizes (T, p, density). |
| Reference material vs standard | RM is a *material* with certified property values; a standard may be a realization, instrument, or material — RM is one member of the standard family. |
| Calibration curve vs calibration certificate | Curve = the functional relation indication↔reference used for correction; certificate = the document recording calibration results and uncertainty. Data vs record. |
| Key comparison vs interlaboratory comparison | Key comparisons are CIPM-MRA-registered comparisons of national metrology institutes; interlaboratory comparisons is the general category (proficiency tests, supplementary comparisons included). |

## 3.13 Common misconceptions catalog

- "The true value of a measurement exists and we approach it" — VIM's true quantity value is a conceptual ideal; the reportable object is estimate ± uncertainty.
- "Uncertainty is the possible error" — uncertainty is dispersion of plausible values; it does not bound the (unknowable) error in any strict sense, though it is interpreted probabilistically.
- "More digits = more accuracy" — digits beyond the uncertainty's last decimal assert nothing; the GUM reporting rule (§3.8) exists to enforce honesty.
- "Kilogram is a weight" — the kilogram is mass; weight is force (newton). The everyday conflation produced the kgf system.
- "Calibration makes an instrument accurate" — calibration characterizes the relation to reference; accuracy depends on the whole uncertainty budget and on fitness for purpose.
- "The SI defines nature" — the SI is a *convention* anchored to constants; nature supplies the constants' values, the system supplies their assignment to units. Post-2019 the direction is explicit: constants exact, units realized.
- "cgs and SI are the same system with different prefixes" — coherent systems differ in their derived-unit structure and, in electromagnetism, in the very definition of current-related quantities.
- "Traceable means calibrated once" — traceability is a *chain* with stated uncertainties at every link; a broken or undocumented link destroys it.
- "Systematic errors can be averaged away" — only random components average down; systematic components require correction or redesign.
- "Dimensionless means unitless in the trivial sense" — dimensionless quantities (Re, α) are among the most physically informative objects in the discipline; "no units" is not "no content."

**Part 3 complete.**

---

## SESSION CONTINUITY RECORD (Installment 02)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          3 (complete)
CURRENT CHAPTER:       Ch. 3 (Part 3 complete; Parts 1–2 complete)
COMPLETED SECTIONS:    Part 3 §§3.1–3.13 (quantity/unit/dimension triad incl. extensive/intensive &
                       state variables; dimensional monomials & homogeneity; coherent systems + SI
                       7-base-unit table post-2019; measurement/measurand/model; standards hierarchy,
                       realization, calibration, calibration curve, traceability; uncertainty vocabulary,
                       sensitivity coefficients, coverage factor; error taxonomy & VIM reframing; sig figs;
                       similitude concepts; CRM/ILC/key-comparison/KCDB; worked uncertainty example;
                       distinctions table; misconceptions catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 4,597 this installment (wc -w, whole file); 8,896 cumulative of 60,000 (~14.8%)
SOURCES CONSULTED:     SI Brochure 9th ed. [B19]; VIM JCGM 200:2012 [B21]; GUM JCGM 100:2008 [B22];
                       GUM Suppl. 1 [B23]; JCGM 106:2012 [B24]; NIST TN 1297 [B25]; ISO/IEC 17025 [B26];
                       ISO 80000-1 [B27]; Green Book [B28]; Taylor [B29]; Hughes & Hase [B31];
                       Kirkup & Frenkel [B32]; Chauvenet [B17]; Bridgman [B10]; Buckingham [B8];
                       Maxwell "Dimensions" [B4]; Stock Metrologia 54 [B39]; Robinson & Schlamminger [B35]
EQUATIONS DOCUMENTED:  Q = q·[Q]; u_c²(y) = Σcᵢ²u²(xᵢ) + 2Σcᵢcⱼu(xᵢ,xⱼ); U = k·u_c;
                       pendulum worked example T=(2.0061±0.0010) s
IMPORTANT CONCEPTS ESTABLISHED: quantity–unit–dimension triad; dimensional monomial/exponent vector;
                       dimensional homogeneity; coherent vs non-coherent systems; SI 7 base units post-2019
                       (exact constants h,e,k_B,N_A,c,Δν_Cs); derived units; realization/mise en pratique;
                       conventional value; measurand vs measured quantity; measurement model Y=f(X,θ);
                       primary/secondary/working/transfer standards; calibration vs adjustment vs
                       verification; traceability chain; standard/combined/expanded uncertainty;
                       sensitivity coefficient cᵢ = ∂f/∂xᵢ; Type A/Type B; coverage factor k≈2; error vs
                       uncertainty (VIM reframing); random/systematic/gratuitous; sig-figs reporting rule;
                       CRM, ILC, CIPM key comparisons, KCDB, MRA; geometric/kinematic/dynamic similarity
CROSS-REFERENCES CREATED: D03 (tensors/probability), D05 (operationalism), D06 (thermodynamic state vars),
                       D07/D41 (statistics/least squares), D11/D12 (EMU units), D16/D21 (natural units),
                       D24/D44 (quantum metrology), D30 (quantum Hall physics), D42 (numerical error),
                       SUP-03 (legal metrology)
UNRESOLVED RESEARCH QUESTIONS: candela definition wording verified against SI Brochure §2.3 (K_cd = 683 lm/W
                       exact for 540 THz monochromatic); CCEM/CCEMW committee-list still pending Part 13 audit
KNOWN ERRORS REQUIRING REVIEW: none flagged
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-03.md — Part 4 complete (Mathematical Foundations:
                       exponent-vector bookkeeping and dimensional matrix null-space; Buckingham π theorem
                       statement & proof sketch; dimensional ODE similarity; scaling laws; LPU derivation
                       from first-order Taylor; weighted least squares & chi-square intro; probability
                       essentials; dimensions of constants; nondimensionalization; factor-label method)
NOTE: Installment 1 realized 4,299 words vs TOC estimate 9,600 for Parts 1–2; Installment 2 realizes
       ~5,300 words for Part 3 (TOC estimate 7,200). Installments are running compact; if the pattern
       holds the 8-installment plan covers ~50–55k words — short of 60k target. Recommend at next audit
       either deepening later installments toward TOC estimates or adding a ninth installment for
       Part 15 bibliography expansion. Plan file should be updated accordingly.
```
