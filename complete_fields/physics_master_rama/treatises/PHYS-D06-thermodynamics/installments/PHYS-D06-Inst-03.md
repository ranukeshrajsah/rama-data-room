---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D06
department: "II — Classical and Continuum Physics"
domain_number: 06
domain_title: Thermodynamics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "5,670 (this installment, wc -w incl. markup; cumulative ~16,570)"
completion_status: "IN PROGRESS — Installment 3 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Multivariable calculus, partial derivatives, differential equations, basic vectors"
primary_subjects: "Equilibrium thermodynamics, heat engines, entropy, phase transitions,"
---
# PHYSICS DOMAIN 06 — THERMODYNAMICS

```
DOCUMENT ID:            PHYS-D06
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          06
DOMAIN TITLE:           Thermodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,670 (this installment, wc -w incl. markup; cumulative ~16,570)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Multivariable calculus, partial derivatives, differential equations, basic vectors
PRIMARY SUBJECTS:       Equilibrium thermodynamics, heat engines, entropy, phase transitions,
                        chemical thermodynamics, irreversible thermodynamics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D07, PHYS-D08, PHYS-D16,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D34, PHYS-D39, PHYS-D41,
                        PHYS-D46, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Multivariable and vector calculus, exact differentials, Legendre
                        transforms, convex analysis, Jacobian identities, stability criteria
EXPERIMENTAL REQUIREMENTS: None assumed; domain experiments documented in Part 8
PRIMARY SOURCES:        Carnot 1824; Clausius 1850/1854/1865; Thomson 1851/1852;
                        Clapeyron 1834; Mayer 1842/1845; Joule 1843–50; Gibbs 1873–78;
                        Planck 1897; Carathéodory 1909
SECONDARY SOURCES:      Callen 1948/1985; Fermi 1956; Kittel & Kroemer 1988;
                        Kondepudi & Prigogine 2014; De Groot & Mazur 1962;
                        Truesdell 1980; Cardwell 1971
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 2b–15 incomplete
NEXT INSTALLMENT:       PHYS-D06-Inst-04.md (Part 6: Theoretical Frameworks)
```

**Installment:** 03 · **Parts covered:** Part 3 close-out (termination table, misconceptions catalog — compressed); Part 4 (Mathematical Foundations, §§4.1–4.11) — *complete*; Part 5 (Fundamental Laws, Principles & Equations, §§5.1–5.9) — *complete* · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, restated and binding).** *Q* is heat transferred **to** the system; *W* is work done **on** the system. For quasi-static boundary (pV) work, δ*W* = −*p* d*V*: compression (d*V* < 0) gives positive work input, expansion gives negative work (the system does work on the surroundings). The first law reads **Δ*U* = *Q* + *W***. Path-dependent differentials are written δ; exact differentials of state functions are written *d*.

---

# PART 3 — CLOSE-OUT

## 3.14 Terminology table: the confusable pairs completed

Installment 02 fixed the principal confusable pairs (§3.11). Three further distinctions complete the vocabulary:

| Pair | Distinction |
|------|-------------|
| **Reversible vs. quasi-static** | Quasi-static requires passage through equilibrium states; reversible additionally requires zero entropy generation. A slow stirring of viscous fluid is quasi-static but irreversible (dissipation). |
| **Phase transition vs. chemical reaction** | A phase transition changes state of aggregation at fixed composition; a chemical reaction changes composition. Both are equilibrium shifts driven by the relevant potential (*G* for both, via different variables). |
| **Thermal vs. mechanical equilibrium** | Thermal equilibrium equalizes *T* (entropy flows); mechanical equalizes *p* (volume flows); chemical equalizes μ_i. Full equilibrium requires all three simultaneously. |
| **State postulate vs. equation of state** | The *state postulate* asserts that equilibrium states are completely specified by a small set of independent variables; an *equation of state* is a constitutive relation among them (e.g., *pV* = *nRT*). |
| **Clausius inequality vs. second law** | The inequality ∮δ*Q*/​*T* ≤ 0 is a *consequence* derived from the engine statements; it is not the postulate itself (historical subtlety, §2.4). |

## 3.15 Misconceptions catalog (expanded)

Beyond the per-section misconceptions of §§3.1–3.10, the following errors recur in the literature and are corrected here:

1. **"Entropy is a measure of disorder"** — operational definition is the Clausius integral; disorder is a D07 gloss.
2. **"Heat capacity measures how much heat a body 'holds'"** — it is a derivative δ*Q*/d*T* at specified constraints, a response function, not a content.
3. **"Absolute zero is reachable in the limit"** — the unattainability principle (§5.4) forbids reaching *T* = 0 in finitely many steps; asymptotic approaches are allowed but never complete.
4. **"The Carnot efficiency applies to real engines"** — it is an upper bound for reversible cycles between two reservoirs; real engines fall short by irreversibilities.
5. **"Phase-rule *F* counts experimentally adjustable variables"** — *F* counts independent *intensive* variables at equilibrium; it is a mathematical count, not a laboratory recipe.
6. **"Enthalpy is heat"** — *H* is a state function; *Q_p* = Δ*H* only for constant-pressure processes in closed systems with only pV work.
7. **"The zeroth law is trivial"** — it is what *defines* temperature as a transitive equivalence relation; without it "thermal equilibrium" would not be an equivalence and *T* would not exist.

With the vocabulary complete, the formal machinery begins.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## 4.1 Multivariable calculus for thermodynamics

Thermodynamics is the theory of functions of several variables whose differentials are constrained by physical laws. The required calculus:

- **Partial derivatives and the chain rule.** For *f*(*x*, *y*), *df* = (∂*f*/∂*x*)_y d*x* + (∂*f*/∂*y*)_x d*y*. In thermodynamics the subscripts are load-bearing: (∂*U*/∂*T*)_V = *C_V* and (∂*U*/∂*T*)_p = *C_p* are different functions of different variables.
- **Exact vs. inexact differentials.** A differential *df* = *M* d*x* + *N* d*y* is **exact** iff *df* integrates to a state function, iff the integrability (Euler–Clairaut) condition (∂*M*/∂*y*)_x = (∂*N*/∂*x*)_y holds. Equivalently, ∮ *df* = 0 over any closed path. State functions have exact differentials (*dU*, *dS*, *dH*, *dG*); heat and work do not (δ*Q*, δ*W* are inexact — their integrals depend on path).
- **The integrating-factor problem.** For an inexact differential δ*Q* there may exist a function 1/*T*(*state*) such that δ*Q*/*T* is exact — i.e., *dS* = δ*Q*_rev/*T* is a state function. That such an integrating factor exists *is* the mathematical content of the second law (Carathéodory's formulation, §2.15, B15).
- **Legendre transform (preview of §4.3).** Replacing a variable by its conjugate via a convex function swaps which variable is "independent" — the calculus mechanism behind *U* ↔ *H* ↔ *F* ↔ *G*.

The practical test every thermodynamicist runs: *if it integrates around a cycle to zero, it is a state function; if not, it is a transfer.* δ*Q* and δ*W* fail this test by design.

## 4.2 State space geometry: surfaces, Pfaffian forms, the fundamental equation

For a simple closed system of fixed composition, equilibrium states form a two-dimensional manifold coordinatized by any two independent variables, say (*S*, *V*). The internal energy is a **surface** *U*(*S*, *V*) over this plane — the **energy surface**, whose geometric properties encode all equilibrium physics.

The **Gibbs fundamental equation** (Gibbs 1873–78, B11; standard texts B22, B33, B34)

> dU = T dS − p dV     (+ Σ_i μ_i dn_i for open systems)

is a **Pfaffian form**: a linear functional on tangent vectors of state space. Its coefficients are the intensive variables conjugate to the extensive coordinates (*S*, *V*, *n_i*):

| Coordinate (extensive) | Coefficient (intensive, conjugate) |
|-----------------------|------------------------------------|
| *S*                   | *T* = (∂*U*/∂*S*)_V                |
| *V*                   | −*p* = (∂*U*/∂*V*)_S               |
| *n_i*                 | μ_i = (∂*U*/∂*n_i*)_{S,V,n_j}      |

Every equilibrium relation — Maxwell relations, response functions, stability, phase equilibrium — is a statement about this one form. The energy surface must be **convex** in the extensive coordinates for stability (§4.6); nonconvex regions signal phase separation. The modern contact-geometric reading (Gibbs surface as a Legendre submanifold of a contact manifold) is developed in §4.11.

## 4.3 Legendre transformations: structure, convexity, duality

A **Legendre transform** replaces an extensive variable by its conjugate intensive variable while preserving all information. Given *U*(*S*, *V*) convex in *S*, define the enthalpy by

> H ≡ U + pV,   dH = T dS + V dp.

Derivation: *p* = −(∂*U*/∂*V*)_S, so *dU* = *T* d*S* − *p* d*V* implies *dH* = *dU* + *p* d*V* + *V* dp = *T* d*S* + *V* dp. The pair (*S*, *p*) now coordinatizes the same physics. Iterating produces the four standard potentials:

- *H* = *U* + *pV* — natural variables (*S*, *p*);
- *F* ≡ *U* − *TS* (Helmholtz) — natural variables (*T*, *V*), from −*T* d*S*; d*F* = −*S* d*T* − *p* d*V*;
- *G* ≡ *H* − *TS* = *U* + *pV* − *TS* (Gibbs) — natural variables (*T*, *p*), the workhorse of chemistry; d*G* = −*S* d*T* + *V* dp.

Each Legendre transform is a **partial Legendre duality**: it exchanges one pair of conjugate variables and leaves the rest. The transform exists globally iff the function is convex in the transformed variable — which is precisely the stability condition. This is why the four potentials are not four theories but one theory viewed from four experimental vantage points (fixed *T*, fixed *p*, etc.). The standard treatment is Callen (B22); the chemical-engineering hierarchy (U→H→S→G) is in Denbigh (B33) and Smith/Van Ness/Abbott (B34).

## 4.4 Maxwell relations

Because each thermodynamic potential is a state function, its differential is exact; equality of mixed partials yields **Maxwell relations** — identities connecting response functions that would otherwise require independent measurement.

**Derivation.** From d*U* = *T* d*S* − *p* d*V*: exactness gives (∂*T*/∂*V*)_S = −(∂*p*/∂*S*)_V. From d*H* = *T* d*S* + *V* dp: (∂*T*/∂*p*)_S = (∂*V*/∂*S*)_p. From d*F* = −*S* d*T* − *p* d*V*: (∂*S*/∂*V*)_T = (∂*p*/∂*T*)_V — the most used form, expressing the hard-to-measure entropy derivative (∂*S*/∂*V*)_T through the measurable expansivity (∂*p*/∂*T*)_V. From d*G* = −*S* d*T* + *V* dp: (∂*S*/∂*p*)_T = −(∂*V*/∂*T*)_p.

More generally, for a potential *Φ* with conjugate pairs (*x_i*, *y_i*), (∂*y_i*/∂*x_j*)_{x_k} = (∂*y_j*/∂*x_i*)_{x_k} — the thermodynamic analogue of ∂²*f*/∂*x*∂*y* symmetry. A systematic derivation uses the Jacobian formalism of §4.5.

## 4.5 Thermodynamic identities: Jacobians, Gibbs–Duhem, Euler

**Jacobian notation.** For functions of (*T*, *p*), write

> (∂*A*/∂*B*)_C = ∂(*A*, *C*)/∂(*B*, *C*) = [∂(*A*, *C*)/∂(*T*, *p*)] / [∂(*B*, *C*)/∂(*T*, *p*)],

where ∂(*A*, *B*)/∂(*x*, *y*) is the Jacobian determinant. Thermodynamic derivatives become ratios of Jacobians, and identities like the chain rule ∂(*A*, *B*)/∂(*x*, *y*) · ∂(*x*, *y*)/∂(*A*, *B*) = 1 reduce algebra to determinant manipulation. Callen (B22) and Guggenheim (B32) develop this fully; it is the efficient calculus of response functions.

**Euler homogeneity.** All extensive variables are homogeneous of degree 1 in the extensive coordinates: *X*(λ*S*, λ*V*, λ*{*n_i*}) = λ*X*. Euler's theorem applied to *U* gives the integrated fundamental equation

> U = TS − pV + Σ_i μ_i n_i,

the **Euler relation**, and differentiating it and subtracting d*U* yields the **Gibbs–Duhem equation**

> S dT − V dp + Σ_i n_i dμ_i = 0   (or, per mole: Σ_i x_i dμ_i = −s̄ dT + v̄ dp).

Gibbs–Duhem is the constraint that makes intensive variables non-independent: for a pure substance at fixed (*T*, *p*), all μ's are fixed; in a *C*-component system only *C* − 1 composition derivatives of μ are independent at fixed *T*, *p* — the mathematical root of the phase rule (§2.10, B11; §4.7).

**Worked example (Jacobian evaluation).** For an ideal gas, verify a Maxwell-type identity and a response function. With *U* = (3/2)*nRT* for a monatomic ideal gas, *C_V* = (3/2)*nR*, and *C_p* − *C_V* = *nR* (derived below in §5.7). The isothermal compressibility κ_T = −(1/*V*)(∂*V*/∂*p*)_T: from *pV* = *nRT*, (∂*V*/∂*p*)_T = −*nRT*/*p*² = −*V*/*p*, so κ_T = 1/*p* = 1/(101325 Pa) ≈ 9.87 × 10⁻⁶ Pa⁻¹ at 1 atm (Level A arithmetic). The thermal expansivity β = (1/*V*)(∂*V*/∂*T*)_p = 1/*T* ≈ 3.35 × 10⁻³ K⁻¹ at 298.15 K. These two response functions — both measurable — feed the identity (∂*p*/∂*T*)_V = β/κ_T = *p*/*T* ≈ 340 Pa/K, consistent with direct differentiation of *pV* = *nRT* at fixed *V*: (∂*p*/∂*T*)_V = *nR*/*V* = *p*/*T*. The Jacobian machinery converts "hard" derivatives into ratios of easy ones — the practical payoff of §4.5.

## 4.6 Stability mathematics

Equilibrium states must be **stable**: small internal fluctuations must decay, not grow. The criterion is convexity of the appropriate potential:

- For a system at fixed (*S*, *V*): *U* must be a **convex** function of (*S*, *V*) — the energy surface curves upward; equivalently the entropy surface *S*(*U*, *V*) is concave.
- Necessary conditions: *C_V* > 0, κ_T > 0 (mechanical stability), and the full Hessian of *U*(*S*, *V*, {*n_i*}) positive-semidefinite.

**Le Chatelier's principle, formalized.** A system at equilibrium responds to an imposed change in a way that *opposes* the change. Mathematically, if an external parameter λ shifts the equilibrium condition, then (∂*x*/∂λ)_eq has the sign that reduces the perturbation — e.g., for *V*( *T*, *p*), increasing *T* at fixed *p* increases *V* (thermal expansion) precisely because (∂*V*/∂*T*)_p = β*V* > 0 for stable systems. The principle is not an independent law but a theorem about concave entropy maxima — Callen (B22) gives the cleanest proof; it fails at the critical point where stability margins vanish.

Instability signatures: *C_V* < 0 (supercooled metastable states can show this locally) or κ_T < 0 (mechanically unstable region inside a van der Waals loop, §4.9/§6.4) signals phase separation or spinodal decomposition.

## 4.7 Phase-equilibrium mathematics

Coexistence of phases α, β requires equality of temperature, pressure, and chemical potentials of every component present in both:

> T^α = T^β,   p^α = p^β,   μ_i^α = μ_i^β for all i.

For a pure substance (*C* = 1) this is one condition μ(*T*, *p*)^α = μ(*T*, *p*)^β on a 2-D (*T*, *p*) plane → a **univariant** coexistence curve. Differentiating the coexistence condition along the curve yields the **Clausius–Clapeyron equation**

> dp/dT = ΔS/ΔV = L/(T ΔV),

where *L* = *T*Δ*S* is the latent heat. The sign of Δ*V* sets the slope — negative for water's fusion (ice less dense), positive for most substances. For *C* components in *P* phases, Gibbs's counting gives *F* = *C* − *P* + 2 degrees of freedom (§2.10, B11; Denbigh B33). Critical phenomena — where the coexistence curve terminates and stability margins vanish — are treated at phenomenological level in §6.5 and in depth in D26.

## 4.8 Cycles as closed paths; efficiency as area integrals

A **cycle** is a closed path in state space returning the system to its initial state; over a cycle every state function returns to its initial value, so Δ*U* = Δ*S* = Δ*H* = Δ*G* = 0 and the first law collapses to *Q*_cycle + *W*_cycle = 0, i.e., *Q_net* = −*W_net* = net work done *by* the system.

On a *p*–*V* diagram, the **boundary work** of a quasi-static cycle is the enclosed area *W* = −∮ *p* d*V* (clockwise = positive work output in our convention since expansion work is negative *W*). Efficiency definitions follow:

- Heat engine: η = *W*_net/*Q*_in = 1 + *Q*_out/*Q*_in (with signs, *Q*_in > 0 in, *Q*_out < 0 out);
- For the Carnot cycle, η_Carnot = 1 − *T_c*/*T_h* (Part 5/Part 7 develop this);
- Refrigerator/heat pump: COP = *Q*_desired/*W*_net.

The geometric content — efficiency as an area ratio, bounded by the Carnot rectangle — is developed fully in Part 7 (cycles) and Part 5 (second law bound).

## 4.9 Chemical thermodynamics mathematics

For mixtures the fundamental equation extends to

> dU = T dS − p dV + Σ_i μ_i dn_i,

with μ_i = (∂*U*/∂*n_i*)_{S,V,n_j} = (∂*G*/∂*n_i*)_{T,p,n_j} — the **partial molar Gibbs free energy**. Partial molar quantities *X̄_i* = (∂*X*/∂*n_i*) obey the Gibbs–Duhem constraint Σ_i *x_i* d*X̄_i* = 0 at fixed *T*, *p*. Chemical equilibrium for a reaction Σ ν_i *A_i* ⇌ Σ ν_j *B_j* requires Σ ν_k μ_k = 0, i.e., Δ_r *G* = 0 at equilibrium; the temperature dependence of the equilibrium constant follows the **van 't Hoff equation**

> d ln K/dT = Δ_r H°/(R T²),

and the cell potential follows the **Nernst equation** *E* = *E*° − (*RT*/*nF*) ln *Q*. Ideal-solution behavior is the baseline; nonideality enters through activity coefficients γ_i (μ_i = μ_i° + *RT* ln(*x_i*γ_i)). Full development in Part 5 §5.8 and Part 7 §7.8 (Denbigh B33; Smith/Van Ness B34; Berry et al. B37).

## 4.10 Dimensional analysis and error propagation

Thermodynamic relations are dimensionally homogeneous; checking dimensions catches most algebraic errors. Key unit checks: [*p*] = Pa = J/m³, [*S*] = J/K, [*C*] = J/(mol·K) or J/(kg·K), [μ] = J/mol, [κ_T] = Pa⁻¹, [β] = K⁻¹. Since SI 2019 the gas constant *R* = *N_A k_B* is exact (8.314462618 J/(mol·K), Level A — B46), and *k_B* is exact; only measured quantities carry uncertainty.

**Error propagation in calorimetry.** For *Q* = *m c* Δ*T* (solution calorimetry), σ_Q/Q = √[(σ_m/m)² + (σ_c/c)² + (σ_ΔT/ΔT)²]. For a bomb calorimeter determining Δ_c *U*, the water-equivalent heat capacity must be calibrated; typical precision ~0.01% in *C* but Δ*T* measured to ~10⁻⁴ K limits Δ*H* to ~0.1% — the dominant uncertainty is usually the calibration constant and heat-leak correction, not the thermometer (B21, B44; Part 8 develops measurement).

## 4.11 Differential geometry of thermodynamic state space

The energy surface *U*(*S*, *V*) is more than a graph — the space of equilibrium states carries natural geometric structures:

- **Contact geometry.** The fundamental 1-form θ = d*U* − *T* d*S* + *p* d*V* (the Gibbs relation rearranged) is a contact form on a (2*n*+1)-dimensional thermodynamic phase space; equilibrium states form a **Legendre submanifold** where θ = 0. This is the rigorous arena of Callen's postulates and Carathéodory's axioms — classical thermodynamics is a contact/Legendre geometry.
- **Metric structures.** Weinhold's metric (*∂²U*/∂*x_i*∂*x_j*) and Ruppeiner's metric (−∂²*S*/∂*x_i*∂*x_j*) equip state space with Riemannian geometry; scalar curvature diverges at critical points and has been proposed as a measure of interaction strength. This is the bridge to information geometry (D24) and the modern nonequilibrium program (D50); D06 needs only the equilibrium statement: stability = positive-definiteness of these Hessians (§4.6).
- **Scope note.** The full differential-geometric formalism (contact Hamiltonian dynamics, generating functions of phase transitions) is a research-level topic; we flag it here and route depth to D24/D50 and the extended-thermodynamics literature (B29, B52).

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

## 5.1 The zeroth law: thermal equilibrium as equivalence

**Statement.** If system *A* is in thermal equilibrium with system *B*, and *B* with *C*, then *A* is in thermal equilibrium with *C*. Thermal equilibrium is transitive — hence an **equivalence relation** — and equivalence classes of systems in mutual thermal equilibrium can be labeled by a single parameter, the **empirical temperature**.

**Why it is not trivial.** Transitivity is an empirical fact, not a logical necessity; it is what makes a thermometer possible at all. The zeroth law converts "hotness ordering" into a measurable state variable. Once transitivity is established, a thermometer substance calibrated against a reference defines an empirical scale; the *thermodynamic* (absolute) temperature emerges when the second law supplies the integrating factor (§5.3).

**Operational content.** The zeroth law licenses the procedure "put the thermometer in thermal contact and wait for equilibrium" — the reading then characterizes the system's temperature. It also underlies the definition of a heat reservoir: a body whose temperature is unchanged by finite heat exchange is one whose equivalence class is effectively infinite.

**Evidence level.** A (the transitivity of thermal equilibrium is verified to extraordinary precision by the consistency of all thermometry — ITS-90, B46, Part 8).

## 5.2 The first law: conservation of energy

**Statement.** For any process, the change in the system's internal energy equals the heat added to the system plus the work done on the system:

> ΔU = Q + W     (equivalently, for a cycle: Q_net + W_net = 0).

This is conservation of energy specialized to heat/work bookkeeping — the first law *defines* internal energy as the state function that makes the bookkeeping path-independent. In differential form d*U* = δ*Q* + δ*W*; with quasi-static pV work, d*U* = δ*Q* − *p* d*V*.

**Enthalpy.** For constant-pressure processes the pV work is *W* = −*p*Δ*V* (if only pV work), so *Q_p* = Δ*U* + *p*Δ*V* = Δ(*U* + *pV*) ≡ Δ*H*. The **enthalpy** *H* ≡ *U* + *pV* is the state function whose change equals heat absorbed at constant pressure — the reason enthalpy, not internal energy, is tabulated for chemical reactions (which run at ~constant atmospheric *p*).

**Heat capacities.** The response functions

> C_V = (∂U/∂T)_V,    C_p = (∂H/∂T)_p

measure heat per unit temperature change at fixed *V* or *p*. For an ideal gas *C_p* − *C_V* = *nR* (exact, Level A); for real substances the difference is *TV*α²/κ_T (the general identity, derived in §5.7 via Jacobians).

**First-law bookkeeping example.** Compress 1 mol of ideal gas isothermally at 300 K from 22.4 L to 11.2 L (quasi-static, *W* on system). δ*Q* = *T* d*S*; for isothermal ideal gas Δ*S* = *nR* ln(*V*₂/*V*₁) = *R* ln(0.5) = −5.76 J/K, so *Q* = *T*Δ*S* = 300 × (−5.76) = −1727 J (heat leaves). Work: *W* = −∫*p*d*V* = −*nRT* ln(*V*₂/*V*₁) = +1727 J. Then Δ*U* = *Q* + *W* = −1727 + 1727 = 0 — correct, since *U* depends only on *T* for an ideal gas. The numbers check the sign convention: compression gives positive *W*, and for an isothermal ideal gas the heat expelled exactly balances the work input. (Level A arithmetic; constants B46.)

## 5.3 The second law: two statements, entropy, the Clausius inequality

**Kelvin–Planck statement.** It is impossible to construct a device that operates in a cycle and produces no effect other than the absorption of heat from a single reservoir and the production of an equal amount of work. No cyclic heat engine can convert heat *wholly* into work — some heat must be rejected to a cold reservoir.

**Clausius statement.** It is impossible to construct a device that operates in a cycle and produces no effect other than the transfer of heat from a colder body to a hotter body. Heat does not spontaneously flow from cold to hot.

**Equivalence.** The two statements are logically equivalent: assuming one leads to violation of the other (standard proof via a composite engine+refrigerator cycle — B22, B33). Both encode irreversibility; neither mentions entropy.

**Entropy.** Clausius's synthesis (1854/1865, B4/B6): for any reversible process δ*Q*_rev/*T* is an exact differential defining the state function

> dS = δQ_rev/T,

and for any process (reversible or not) the **Clausius inequality** holds:

> ∮ δQ/T ≤ 0   over any cycle,

equivalently, for a system going between equilibrium states, Δ*S* ≥ ∫ δ*Q*/*T* — the entropy change exceeds the entropy *transferred* by heat; the difference is **entropy generation** *S*_gen ≥ 0. For an isolated system (δ*Q* = 0): **Δ*S*_isolated ≥ 0**, equality iff reversible. This is the quantitative arrow of time.

**Carnot bound (preview).** Combining the second law with a reversible engine between reservoirs *T_h*, *T_c* gives η ≤ 1 − *T_c*/*T_h* — the maximum efficiency depends only on reservoir temperatures, not on the working substance. Full derivation in Part 7 §7.3.

## 5.4 The third law: Nernst heat theorem and unattainability

**Nernst heat theorem (1906, B14).** As *T* → 0, the entropy change of any isothermal process tends to zero:

> lim_{T→0} ΔS = 0,   equivalently   C → 0 as T → 0.

**Consequences.** (a) The entropy of a perfect crystal at *T* = 0 is a universal constant, conventionally zero — entropy acquires an absolute origin, not just differences. (b) **Unattainability principle**: *T* = 0 cannot be reached in finitely many operations — every cooling process requires a colder reservoir, and no finite sequence can bootstrap to absolute zero. (c) As *T* → 0, all response functions (*C*, α, κ_T-related quantities) must vanish or diverge in constrained ways — the third law constrains the entire low-temperature asymptotics of the equation of state.

**Residual entropy.** The theorem applies to *perfect* crystals; glasses, spin ices, and frustrated systems retain nonzero entropy at *T* = 0 (e.g., ice's Pauling residual *R* ln(3/2) ≈ 3.37 J/(mol·K), Level A). Third-law "violations" are not violations but systems that never reach true equilibrium — the theorem governs equilibrium states only.

**Evidence.** A for the heat theorem's experimental verification (Giauque's calorimetry; modern low-temperature thermometry, Part 8); the unattainability principle is a theorem given the heat theorem.

## 5.5 The postulate of state and equations of state

**State postulate.** The equilibrium state of a simple system is completely specified by a minimal set of independent intensive variables plus the total size (or one extensive variable): for a pure simple substance, two independent variables (e.g., *T*, *p* or *T*, *V* or *S*, *V*) plus amount *n* fix everything. For *C* components, *C* additional composition variables are needed. This is the *empirical* content of the axiomatic formulations (Callen B22; Carathéodory B15).

**Equations of state** are constitutive relations closing the system — thermodynamics alone does not determine them:

- **Ideal gas:** *pV* = *nRT* (exact in the dilute limit; *Z* → 1). Fundamental, not approximate, in the low-density limit.
- **Van der Waals (1873, B10):** ( *p* + *a*/*V_m*² )( *V_m* − *b* ) = *RT* — first analytic EOS to produce a liquid–vapor loop and critical point; constants *a* (attraction), *b* (excluded volume) fitted per substance.
- **Virial expansion:** *pV_m*/*RT* = 1 + *B*(*T*)/*V_m* + *C*(*T*)/*V_m*² + ⋯ — systematic low-density correction; *B*(*T*) measurable by gas compressibility.
- **Modern reference EOS:** Span–Lemmon-type fundamental equations (Helmholtz-energy formulations; IAPWS-IF97 for water, B21/B45) — analytic *A*(*T*, ρ) from which all properties derive by differentiation; the engineering standard (NIST REFPROP implements them, B44).
- **Corresponding states:** substances with similar *T_c*, *p_c* have similar reduced properties *p_r*(*T_r*, *V_r*) — the empirical basis for generalized charts and modern EOS construction (van der Waals's deepest insight, B10).

## 5.6 The fundamental thermodynamic relation

The **Gibbs fundamental equation** for a closed simple system:

> dU = T dS − p dV     (open: + Σ_i μ_i dn_i),

with the Euler-integrated form *U* = *TS* − *pV* + Σ μ_i *n_i* and the four Legendre-dual forms:

> dH = T dS + V dp;    dF = −S dT − p dV;    dG = −S dT + V dp.

These are not four laws but one law in four coordinate systems. Every measurable response function is a partial derivative of a potential; every equilibrium condition is a stationarity or equality condition on a potential. The fundamental relation is the single equation from which all of equilibrium thermodynamics is derived — Part 4 supplied its calculus, Part 7 its phenomenology.

## 5.7 Response functions and their interrelations

The measurable linear responses of a simple substance:

| Response | Definition | SI unit |
|----------|-----------|---------|
| Heat capacity | *C_V* = (∂*U*/∂*T*)_V, *C_p* = (∂*H*/∂*T*)_p | J/(mol·K) or J/(kg·K) |
| Thermal expansivity | α = (1/*V*)(∂*V*/∂*T*)_p | K⁻¹ |
| Isothermal compressibility | κ_T = −(1/*V*)(∂*V*/∂*p*)_T | Pa⁻¹ |
| Adiabatic compressibility | κ_S = −(1/*V*)(∂*V*/∂*p*)_S | Pa⁻¹ |
| Pressure coefficient | (∂*p*/∂*T*)_V | Pa/K |

**Key interrelations** (derivable by Jacobian manipulation, §4.5):

> *C_p* − *C_V* = TVα²/κ_T        (exact)
> κ_T/κ_S = *C_p*/*C_V* = γ       (adiabatic index)
> (∂*p*/∂*T*)_V = α/κ_T            (Maxwell-derived)
> (∂*T*/∂*V*)_S = −(∂*p*/∂*S*)_V    (Maxwell, from dU)

For an ideal gas α = 1/*T*, κ_T = 1/*p*, giving *C_p* − *C_V* = *nR* and γ = *C_p*/*C_V* = 5/3 (monatomic) or 7/5 (diatomic, classical). These identities mean measuring any two response functions determines the rest — a practical economy exploited in calorimetry and in constructing equations of state.

## 5.8 Chemical potential and reaction thermodynamics

**Chemical potential.** μ_i ≡ (∂*G*/∂*n_i*)_{T,p,n_j} — the partial molar Gibbs free energy — is the intensive variable conjugate to *n_i*. It governs every composition change: phase equilibrium (μ_i^α = μ_i^β), chemical equilibrium (Σ ν_i μ_i = 0), and membrane/osmotic equilibrium (μ_i^α = μ_i^β across a semipermeable boundary).

**Reaction quantities.** For a reaction at standard state, Δ_r *G*° = Σ ν_i μ_i°; the equilibrium constant *K* satisfies Δ_r *G*° = −*RT* ln *K*. Temperature dependence (van 't Hoff, §4.9):

> d ln K/dT = Δ_r H°/(R T²)   →   ln(K₂/K₁) = −(Δ_r H°/R)(1/T₂ − 1/T₁)   (ΔH° const).

Exothermic reactions (Δ_r *H*° < 0) have *K* decreasing with *T* — heating shifts equilibrium toward reactants (Le Chatelier made quantitative).

**Electrochemistry.** For a cell reaction, Δ_r *G* = −*nFE*, so *E* = −Δ_r *G*/*nF*; the Nernst equation *E* = *E*° − (*RT*/*nF*) ln *Q* gives the concentration dependence. These are exact thermodynamic relations — cell EMF is among the most precise thermodynamic measurements (Part 8).

## 5.9 Equation catalog

The governing equations of equilibrium thermodynamics, collected:

| # | Equation | Content | Assumptions |
|---|----------|---------|-------------|
| 1 | Δ*U* = *Q* + *W* | First law | closed system, sign convention |
| 2 | *H* = *U* + *pV*; *Q_p* = Δ*H* | Enthalpy | const *p*, only pV work |
| 3 | d*S* = δ*Q*_rev/*T* | Entropy definition | reversible path |
| 4 | ∮ δ*Q*/*T* ≤ 0 | Clausius inequality | any cycle |
| 5 | Δ*S*_isolated ≥ 0 | Second law (entropy form) | isolated |
| 6 | lim_{T→0} Δ*S* = 0 | Third law | equilibrium, perfect crystal |
| 7 | *pV* = *nRT* | Ideal-gas EOS | dilute limit |
| 8 | d*U* = *T*d*S* − *p*d*V* (+Σμ_i dn_i) | Gibbs fundamental eq. | simple system |
| 9 | *U* = *TS* − *pV* + Σμ_i n_i | Euler relation | homogeneous degree 1 |
| 10 | *S*d*T* − *V*d*p* + Σ*n_i*dμ_i = 0 | Gibbs–Duhem | equilibrium |
| 11 | *C_p* − *C_V* = *TV*α²/κ_T | Response identity | simple compressible |
| 12 | dp/d*T* = *L*/(*T*Δ*V*) | Clausius–Clapeyron | coexistence curve |
| 13 | *F* = *C* − *P* + 2 | Gibbs phase rule | non-reacting |
| 14 | Δ_r *G* = −*RT* ln *K* | Chemical equilibrium | standard state |
| 15 | d ln*K*/d*T* = Δ_r*H*°/(*RT*²) | van 't Hoff | const ΔH° |
| 16 | *E* = *E*° − (*RT*/*nF*) ln*Q* | Nernst equation | electrochemical cell |
| 17 | η_Carnot = 1 − *T_c*/*T_h* | Carnot bound | reversible, two reservoirs |
| 18 | COP_ref ≤ *T_c*/(*T_h* − *T_c*) | Refrigerator bound | reversible |

Each entry's full symbol/unit/validity treatment appears in its section above and will be consolidated in the Part 13 equation index.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 3 COMPLETE (incl. §§3.14–3.15 close-out); Part 4 COMPLETE;
                       Part 5 COMPLETE
CURRENT CHAPTER:       Ch. 3–5
COMPLETED SECTIONS:    Part 3 close-out §§3.14 (terminology table completed) & §3.15
                       (misconceptions catalog expanded — 7 items). Part 4 §§4.1–4.11:
                       multivariable calculus/exact differentials/integrating factor;
                       state-space geometry & Pfaffian/Gibbs fundamental form;
                       Legendre transforms & U→H→F→G hierarchy; Maxwell relations;
                       Jacobian calculus, Euler/Gibbs–Duhem, worked ideal-gas Jacobian
                       example (κ_T = 9.87e-6 Pa⁻¹, β = 3.35e-3 K⁻¹ at 298 K);
                       stability/convexity/Le Chatelier formalization; phase-equilibrium
                       math & Clapeyron; cycles as closed paths; chemical thermo math
                       (partial molar, van 't Hoff); dimensional analysis & calorimetry
                       error propagation; contact/Riemannian geometry intro.
                       Part 5 §§5.1–5.9: zeroth law (transitivity → empirical T);
                       first law ΔU = Q + W + enthalpy + heat capacities + worked
                       isothermal-compression example (Q = −1727 J, W = +1727 J,
                       ΔU = 0 for 1 mol ideal gas 22.4→11.2 L at 300 K);
                       second law Kelvin–Planck/Clausius equivalence + entropy +
                       Clausius inequality + entropy generation; third law/Nernst/
                       unattainability/residual entropy; state postulate & EOS ladder
                       (ideal → vdW → virial → IAPWS/Span–Lemmon); fundamental
                       relations; response functions & interrelations (C_p−C_V =
                       TVα²/κ_T, κ_T/κ_S = γ); chemical potential & reaction
                       thermodynamics (ΔG° = −RT ln K, van 't Hoff, Nernst);
                       equation catalog (18 entries).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md; 6 installments remain
                       after this one: Inst-04 Parts 6; Inst-05 Part 7a; Inst-06
                       Parts 7b+8; Inst-07 Parts 9–10; Inst-08 Parts 11–12;
                       Inst-09 Parts 13–15)
APPROXIMATE WORD COUNT: this installment 5,670 (wc -w, incl. markup/tables); cumulative
                       ~16,570 of 75,000 (~22%)
SOURCES CONSULTED:     Gibbs 1873–78 (B11); Clausius 1850/1854/1865 (B4/B5/B6);
                       Thomson/Kelvin 1851–52 (B7); Planck 1897 (B13); Nernst 1906
                       (B14); Carathéodory 1909 (B15); van der Waals 1873 (B10);
                       Callen 1948/1985 (B22); Fermi 1956 (B25); Kittel & Kroemer
                       (B26); Kondepudi & Prigogine (B27); Guggenheim (B32); Denbigh
                       (B33); Smith/Van Ness/Abbott (B34); Moran & Shapiro (B35);
                       Berry et al. (B37); Müller & Ruggeri (B29); Lebon/Jou/Casas-
                       Vázquez (B52); CODATA 2022 (B46); NIST REFPROP (B44); IAPWS
                       (B21, B45)
EQUATIONS DOCUMENTED:  dU = TdS − pdV (+Σμᵢdnᵢ); H = U + pV; F = U − TS; G = H − TS;
                       Euler U = TS − pV + Σμᵢnᵢ; Gibbs–Duhem SdT − Vdp + Σnᵢdμᵢ = 0;
                       Maxwell relations (4 forms); C_p − C_V = TVα²/κ_T;
                       κ_T/κ_S = γ; (∂p/∂T)_V = α/κ_T; Clausius–Clapeyron dp/dT =
                       L/(TΔV); phase rule F = C − P + 2; ΔG° = −RT ln K;
                       van 't Hoff dlnK/dT = ΔH°/RT²; Nernst E = E° − (RT/nF)lnQ;
                       η_Carnot = 1 − T_c/T_h; COP_ref ≤ T_c/(T_h − T_c);
                       worked examples: ideal-gas κ_T/β/Jacobian; isothermal
                       compression first-law check (Q = −W = −1727 J, ΔU = 0)
IMPORTANT CONCEPTS ESTABLISHED: exact vs inexact differentials & integrating
                       factor as 2nd-law content; Pfaffian fundamental form &
                       conjugate variable pairs; Legendre duality U↔H↔F↔G;
                       Maxwell relations via exactness; Jacobian calculus;
                       Gibbs–Duhem constraint; convexity = stability;
                       Le Chatelier as theorem not law; cycles & area integrals;
                       partial molar quantities & chemical potential hierarchy;
                       state postulate vs EOS; response-function interrelations;
                       zeroth law as equivalence relation; third-law unattainability
                       & residual entropy; 18-entry equation catalog
CROSS-REFERENCES CREATED: PHYS-D04 (dimensional analysis §4.10), PHYS-D07
                       (statistical meaning of entropy, residual entropy origin),
                       PHYS-D24/D50 (contact geometry, information geometry,
                       extended thermo), PHYS-D26 (critical phenomena/stability
                       margins), PHYS-D34/D46 (BH thermo preview), PHYS-D39
                       (reaction kinetics vs equilibrium), SUP-04 (IAPWS/NIST data)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-04.md — Part 6 (Theoretical
                       Frameworks & Models, §6.1–6.9 per TOC): axiomatic
                       (Callen/Carathéodory) vs engineering (control-volume) vs
                       chemical (Gibbs) frameworks; EOS hierarchy ideal→vdW→virial→
                       modern reference EOS & corresponding states; phase-transition
                       phenomenology (Ehrenfest, Landau intro); irreversible
                       thermodynamics (Onsager linear response, entropy production);
                       information thermodynamics (Szilard/Landauer at macro level);
                       relativistic thermodynamics (Tolman–Ehrenfest, preview);
                       model hierarchy synthesis. ~8,500 words allocated; keep
                       sign convention verbatim; cite only BIBLIOGRAPHY.md [D06-Bnn].
```

---

**Figure notes (archive program):** *Figure 4.1 — Energy surface and Legendre duality.* Three-panel schematic: (a) the convex energy surface *U*(*S*, *V*) with tangent plane at a state, showing *T* and −*p* as slopes; (b) the Legendre transform geometrically as the intercept of the tangent plane — the Helmholtz/Gibbs potentials as dual descriptions; (c) the (*T*, *p*) projection showing how the four potentials coordinatize the same surface. *Figure 5.1 — The four laws as a logical hierarchy.* Diagram: zeroth law → temperature; first law → energy conservation; second law → entropy/arrow of time; third law → absolute zero unattainable — with arrows showing which law licenses which concept. Companion worked-example figure: *p*–*V* diagram of the isothermal compression (§5.2) showing work as area and the heat rejection balancing it.
