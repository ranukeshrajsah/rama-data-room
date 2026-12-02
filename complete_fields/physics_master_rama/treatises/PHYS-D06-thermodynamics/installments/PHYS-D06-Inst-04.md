---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D06
department: "II — Classical and Continuum Physics"
domain_number: 06
domain_title: Thermodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,439 (this installment, wc -w incl. markup; cumulative ~24,024)"
completion_status: "IN PROGRESS — Installment 4 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 of this treatise; multivariable calculus;"
---
# PHYSICS DOMAIN 06 — THERMODYNAMICS

```
DOCUMENT ID:            PHYS-D06
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          06
DOMAIN TITLE:           Thermodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,439 (this installment, wc -w incl. markup; cumulative ~24,024)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 of this treatise; multivariable calculus;
                        Legendre transforms; exact differentials
PRIMARY SUBJECTS:       Theoretical frameworks of thermodynamics: axiomatic,
                        engineering, chemical, equations-of-state, phase-transition,
                        irreversible, information, relativistic formulations
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D07, PHYS-D08, PHYS-D16,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D34, PHYS-D39, PHYS-D41,
                        PHYS-D46, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Postulational logic, open-system balance equations,
                        order parameters, linear irreversible thermodynamics,
                        information-theoretic entropy bookkeeping
EXPERIMENTAL REQUIREMENTS: None assumed; Part 8 archives the experiments
PRIMARY SOURCES:        Gibbs 1873–78; van der Waals 1873; Carathéodory 1909;
                        Callen 1948/1985; Onsager 1931; Szilard 1929; Landauer
                        1961; Planck 1897; Tolman 1934
SECONDARY SOURCES:      Fermi 1956; Kittel & Kroemer 1988; Kondepudi & Prigogine
                        2014; De Groot & Mazur 1962; Haase 1969; Truesdell 1980;
                        Cardwell 1971; IAPWS formulations
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D06-Inst-05.md (Part 7a: Physical Phenomena &
                        Mechanisms, first half per TOC)
```

**Installment:** 04 · **Parts covered:** Part 6 (Theoretical Frameworks & Models, §§6.1–6.9) — *complete* · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, binding).** *Q* is heat transferred **to** the system; *W* is work done **on** the system; δ*W* = −*p* d*V* for quasi-static pV work. First law: Δ*U* = *Q* + *W*. In Part 6 the open-system extensions (§6.2) preserve this convention: for a control volume, energy crossing the boundary is positive into the volume. Path differentials are δ; state differentials are d.

**Chapter guide.** Parts 3–5 supplied the vocabulary, the mathematics, and the laws. Part 6 asks a different question: *through which frameworks are those laws applied?* Thermodynamics is unusual among physical theories in that several historically distinct frameworks — the axiomatic, the engineering balance-equation, the chemical-equilibrium, and the statistical-mechanical — are not competing theories but different *organization schemes* over the same axioms. The result is a family of models of increasing realism, from the ideal gas to nonlinear nonequilibrium thermodynamics. This installment maps that family section by section and closes with the synthesis of §6.9, which will organize every phenomenological treatment in Part 7.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

## 6.1 Classical axiomatic thermodynamics

### 6.1.1 The postulatory strategy

The postulatory program — most cleanly executed by Herbert Callen in his *Thermodynamics and an Introduction to Thermostatistics* [D06-B22] — treats thermodynamics as a deductive system: a minimal set of postulates, each an empirical assertion about macroscopic systems, from which all theorems (including the second and third laws in their operational forms) are derived without microscopic hypotheses. Callen's formulation rests on four postulates, which we state in modern notation:

1. **Postulate I (states).** Macroscopic systems have equilibrium states completely characterized by a small set of macroscopic variables — for a simple compressible system, the extensive variables (*U*, *V*, *N*₁,…,*N*ₖ) or equivalently any complete set of independent potentials and composition variables. The *state postulate* of §5.5 is thus not an assumption added later but the first postulate itself.
2. **Postulate II (entropy).** There exists a function *S* of the state variables, defined up to an additive constant, that is additive over subsystems and whose differential is δ*Q*_rev/*T*. In Callen's logical ordering, the entropy is introduced as the potential whose extremum characterizes equilibrium: the equilibrium state of an isolated composite system maximizes total *S* subject to the constraints.
3. **Postulate III (third law).** The entropy of a system approaches a constant — conventionally zero — as *T* → 0 for all systems in true equilibrium. This upgrades the Nernst heat theorem to a postulate and licenses the absolute entropy scale used in chemical thermodynamics (§5.8).
4. **Postulate IV (positive temperature).** The temperature *T* = (∂*U*/∂*S*)_{V,N} is positive for systems in stable equilibrium — a convention selecting the branch of solutions, with the exotic exception of inverted populations treated separately (§7.10).

Callen's pedagogical claim — that the entire classical structure follows from these postulates by Legendre duality and extremum principles alone — is essentially correct for *equilibrium* thermodynamics, with one caveat that belongs to the record: Postulates II–IV are not independent of each other or of the second law in the strict logical sense; Callen's derivation of the second law *from* the entropy-maximum postulate is a reformulation, not an elimination of the irreversibility postulate (Level A for the structure; Level B for the claim of logical independence — see discussion in [D06-B25, B27]). The axiomatic program's real achievement is *clarity of foundation*, not new physics.

### 6.1.2 Carathéodory's formulation: inaccessibility as axiom

Constantin Carathéodory's 1909 axiomatic treatment [D06-B15] offers the sharpest alternative foundation. Rather than asserting entropy *exists*, Carathéodory postulates a geometric property of adiabatic processes: **in every neighborhood of any equilibrium state there exist states inaccessible by adiabatic paths** (adiabatic inaccessibility). From this single local property, plus the existence of an integrating factor for δ*Q* (which itself follows from the axioms of reversible work), the existence of entropy as a state function is *proved* — the inaccessibility surfaces are the surfaces of constant entropy, and temperature emerges as their integrating denominator. Carathéodory's formulation is the mathematical ancestor of the contact-geometry treatment of §4.11 [D06-B29, B52] and is the standard rigorous route for mathematicians; it is rarely used in engineering practice because the postulates are less operationally transparent than Callen's.

The two formulations are equivalent for simple systems but differ in emphasis: Callen privileges the *extremum principle* (equilibrium = extremum of a potential), Carathéodory privileges the *topology of adiabats*. Both leave the arrow-of-time content — irreversibility — implicit rather than derived, because equilibrium thermodynamics cannot distinguish past from future without an additional statistical or dynamical input (→ Part 11, open problems).

It is worth pausing on *why* the axiomatic program matters even though it produces no new predictions. First, it makes thermodynamics *portable*: the same postulates apply to gases, magnets, liquid crystals, black holes, and biological membranes, because none of the postulates mention molecules. This universality is the empirical evidence that thermodynamics is a theory of *information-bearing macrostates*, not of any particular microscopic constitution — a point that becomes literal in §6.7. Second, the postulatory structure exposes exactly which empirical facts are being assumed: Callen's four postulates compress the entire classical content into four sentences, and any proposed extension of thermodynamics (relativistic, quantum, cosmological) can be audited by asking which postulates it modifies. Third, the axiomatic route is the only one that gives thermodynamics its characteristic *inequality structure* — the second law emerges as an extremum condition, not a conservation law, which is why thermodynamics has no "equation of motion" in the usual sense.

### 6.1.3 Gibbs's extremum principle

Gibbs's own framework [D06-B11] is the third major axiomatic variant and, historically, the most consequential for chemistry. Gibbs formulates equilibrium as the minimization of the appropriate thermodynamic potential over the space of allowed states: for a system at fixed (*T*, *p*, {*N_i*}) equilibrium minimizes *G*; at fixed (*T*, *V*, {*N_i*}) it minimizes *F*; at fixed (*S*, *V*, {*N_i*}) it minimizes *U*; at fixed (*S*, *p*) it minimizes *H*. The power of the Gibbs formulation is that it converts every equilibrium question — phase coexistence, chemical reaction, membrane equilibrium — into a single variational statement. The Legendre hierarchy of §4.3 is exactly the machinery that moves between these potentials as the controlled variables change. We adopt the Gibbs extremum formulation as the *canonical* framework for all equilibrium questions in Parts 7–9.

## 6.2 Engineering thermodynamics: the control-volume framework

### 6.2.1 From closed systems to open systems

Sections 5.1–5.9 treated closed systems: fixed mass, with *Q* and *W* crossing the boundary. The engineering disciplines — power generation, refrigeration, chemical processing, HVAC — are dominated by *open* systems: control volumes through which matter flows, exchanging mass, energy, and momentum with surroundings. The engineering framework is not a different theory but a different *accounting convention*, and it is worth stating precisely because the mass/momentum terms are the part most often misapplied.

For a control volume (CV) with uniform state inside, the unsteady mass balance is

> d*M*/d*t* = Σ_in ṁ − Σ_out ṁ, [kg/s]

and the unsteady energy balance, with our sign convention generalized so that heat *into* the CV is positive and shaft work *done by* the CV on the surroundings is positive (the opposite of the closed-system *W* convention — a frequent source of sign errors, Level A caution), is

> d*U*cv/d*t* = Σ_in ṁ(*h* + ke + pe) − Σ_out ṁ(*h* + ke + pe) + *Q̇* − *Ẇ*shaft.

Here *h* = *u* + *p*/*ρ* is the specific enthalpy — its appearance is the essential structural result: because flow work *p*·(volume flux) must be included for streams crossing the boundary, the natural energy variable for flowing streams is *h*, not *u*. For a steady-flow device (d*M*/d*t* = 0, negligible ke and pe changes), the balance collapses to

> *Q̇* − *Ẇ*shaft = Σ_out ṁ*h* − Σ_in ṁ*h*,

which for a single inlet and outlet of equal mass flow ṁ gives the work–heat relation

> *q* − *w* = *h*₂ − *h*₁, [*kJ/kg*],

with *q*, *w* per unit mass. This single equation — the **steady-flow energy equation** — is the workhorse of the entire engineering thermodynamics curriculum [D06-B23, B35, B36, B38]. It is exact for steady devices; its inputs (*h*₂, *h*₁) come from equations of state or measured property tables (Part 8).

### 6.2.2 The canonical steady-flow devices

Four device archetypes organize essentially all of Part 9's applications:

- **Adiabatic turbine/compressor:** *q* = 0; work output/input equals the enthalpy drop/rise. For an ideal gas with constant *c_p*, a reversible adiabatic turbine obeys *T*₂/*T*₁ = (*p*₂/*p*₁)^{(γ−1)/γ} and delivers *w* = *c_p*(*T*₁ − *T*₂).
- **Throttling valve (Joule–Thomson):** adiabatic, no work, negligible ke/pe → *h*₁ = *h*₂. The process is *isenthalpic*; its temperature change depends on the Joule–Thomson coefficient μ_JT = (∂*T*/∂*p*)_h, which changes sign across the inversion curve — the physics of gas liquefaction (→ §8.x experiments; Linde, Hampson processes, D41 hardware cross-ref).
- **Heat exchanger:** *w* = 0, negligible Δke/pe → ṁ(*h*₁ − *h*₂) = ṁ'(*h*₃ − *h*₄) — pure energy shuffling between streams.
- **Nozzle/diffuser:** *q* = *w* = 0 → *h* + *V*²/2 = const — kinetic and internal energy interconvert.

Two subtleties deserve explicit flagging. First, the steady-flow equation applies only to *steady* states; startup, shutdown, and storage transients require the full unsteady form or a separate transient analysis. Second, real devices are never reversible: isentropic efficiencies η = (*h*₁ − *h*₂,actual)/(*h*₁ − *h*₂s) quantify the gap between real and ideal, and the irreversibility bookkeeping of §6.6 is what rigorously accounts for it.

**Worked example (steady-flow turbine — unit check).** Steam enters an adiabatic turbine at *h*₁ = 3400 kJ/kg and leaves at *h*₂ = 2400 kJ/kg, with mass flow ṁ = 10 kg/s (Level B representative values; cf. steam tables [D06-B44, B45]). With *q* = 0 and negligible ke/pe changes, the steady-flow balance gives the specific work *w* = *h*₁ − *h*₂ = 1000 kJ/kg and power Ẇ = ṁ·*w* = 10 × 1000 = **10,000 kW = 10 MW**. [Units: kg/s × kJ/kg = kJ/s = kW. ✓] The enthalpy drop of 1000 kJ/kg is the *total* energy converted to shaft work; the first-law bookkeeping is identical in structure to the closed-system Δ*U* = *Q* + *W*, but with *h* replacing *u* because flow work *pv* is implicitly included for each stream. This is the entire calculation — the difficulty in real turbine design lies not in the balance but in predicting *h*₂ from the expansion process and in the losses that make the actual *h*₂ higher than the isentropic value.

### 6.2.3 Control-mass vs. control-volume bookkeeping

The control-mass (Lagrangian) and control-volume (Eulerian) viewpoints are related by Reynolds transport: the rate of change of a property in a CV equals the flux through its boundary plus the local accumulation. Every closed-system result of Parts 4–5 has a CV translation, and Part 7's cyclic processes are most naturally expressed in whichever frame the device occupies: Carnot and Otto cycles in control-mass form (§7.3, §7.5), Rankine and Brayton cycles in steady-flow form (§7.5).

One further engineering concept belongs here because it is the natural endpoint of the balance-equation framework: **exergy** (or availability) — the maximum useful work obtainable as a system comes to equilibrium with the environment at *T*₀, *p*₀. For a steady-flow stream, specific flow exergy is ψ = (*h* − *h*₀) − *T*₀(*s* − *s*₀) + ke + pe [kJ/kg], and the exergy destruction in any device is *T*₀·*s*_gen — irreversibility quantified in work units rather than entropy units (Level A definition; Level B for the engineering optimization methodology, [D06-B36]). Exergy is where the second law stops being a constraint and becomes a *design objective*: minimizing exergy destruction is the rigorous formulation of "reduce waste," and it is the conceptual bridge from classical thermodynamics to second-law optimization of energy systems.

## 6.3 Chemical thermodynamics: the Gibbs heterogeneous framework

### 6.3.1 The formal structure

Gibbs's 1873–1878 memoirs [D06-B11] created the framework that Part 5's §5.8 only previewed. The structural commitments:

- **Chemical potential as the fundamental variable.** For a multicomponent system, the fundamental equation is d*U* = *T*d*S* − *p*d*V* + Σᵢ μᵢ d*nᵢ; the μᵢ are the partial molar Gibbs energies ∂*G*/∂*nᵢ* at constant (*T*, *p*, {*n*_{j≠i}}). Every equilibrium condition in chemistry is a statement about μᵢ's: phase equilibrium (equality of μᵢ in coexisting phases), reaction equilibrium (Σνᵢμᵢ = 0), membrane equilibrium (equality of electrochemical potentials).
- **Standard states and activities.** Practical chemistry requires a reference: the standard chemical potential μᵢ°(*T*) is defined for a chosen standard state (ideal gas at 1 bar, pure liquid, hypothetical 1 molal solution — conventions fixed by IUPAC, Level A). Departures from the standard state are measured by the **activity** *a*ᵢ = γᵢ(*x*ᵢ/*x*°)* (or fugacity *f*ᵢ for nonideal gases): μᵢ = μᵢ° + *RT* ln *a*ᵢ. The activity coefficient γᵢ encodes all nonideality — it is where solution thermodynamics lives.
- **Reaction equilibrium.** For a reaction Σνᵢ*A*ᵢ = 0, equilibrium requires Δ_r*G* = Σνᵢμᵢ = 0, giving *K* = Π*a*ᵢ^{νᵢ} = exp(−Δ_r*G*°/*RT*) — the bridge between measurable equilibrium constants and tabulated standard free energies (NIST/JANAF data, [D06-B47], Level A). The van 't Hoff equation of §5.8 governs *K*(*T*); Nernst's equation governs electrochemical cells.

### 6.3.2 Phase equilibrium as equality of potentials

The Gibbs phase rule *F* = *C* − *P* + 2 (§4.7, §5.5) counts the independent intensive variables at equilibrium, but the *mechanism* is always the same: chemical potentials of each component must be equal in every phase in which it is present. For a pure substance at a first-order transition, the coexistence conditions reduce to the Clapeyron equation dp/d*T* = *L*/(*T*Δ*V*) (§5.8); for multicomponent systems they become systems of equations solved numerically — the domain of Gibbs-energy-minimization software (Level A methodology; the modern computational implementation belongs to chemical engineering thermodynamics, [D06-B34]).

### 6.3.3 Solutions and colligative properties

For dilute solutions the framework yields the colligative properties — vapor-pressure lowering, boiling-point elevation, freezing-point depression, osmotic pressure — all as consequences of the entropy of mixing and the chemical potential of the solvent μ₁ = μ₁°(*T*, *p*) + *RT* ln *a*₁ with *a*₁ ≈ *x*₁ for ideal-dilute solutions. These are the workhorses of physical chemistry and will be treated quantitatively in Part 7 (§7.8).

## 6.4 Equations of state: the model hierarchy for real matter

This section develops the equation-of-state (EOS) framework — the constitutive layer that converts the axioms of Parts 4–5 into numbers. The hierarchy is ordered by increasing realism and decreasing analytic transparency.

### 6.4.1 The ideal gas and its limits

The ideal-gas EOS *pV* = *nRT* (Level A, exact in the dilute limit) is the zeroth-order model: point particles, no interactions, and — critically for thermodynamics — internal energy *U* depending only on *T*. Its thermodynamic content is completely determined: *C_V* is a constant for a given gas, *C_p* − *C_V* = *nR*, adiabatic index γ = *C_p*/*C_V*, and all response functions follow. The ideal gas is never *exactly* correct, but it is exactly correct in a controlled limit: at fixed *T*, as *p* → 0, *Z* ≡ *pV*/*nRT* → 1 for every substance (Level A). Real substances are described by their departure from this limit.

### 6.4.2 Van der Waals and the birth of real-gas theory

Van der Waals's 1873 thesis [D06-B10] introduced the first successful correction for molecular size and attraction:

> (*p* + *a*/*v*²)(*v* − *b*) = *RT* [molar form, *v* = molar volume],

where *a* > 0 parameterizes attractive forces (raising *p* above ideal at given *v*) and *b* > 0 the excluded volume (lowering effective *v*). The equation is cubic in *v*, admitting one or three real roots — the three-root region below the critical point is the mathematical signature of phase coexistence, resolved physically by the **Maxwell equal-area construction** (the isotherm's loop is replaced by a horizontal coexistence line chosen so that ∮*v* dp = 0, equivalently equal chemical potentials in the two phases).

The vdW constants (*a*, *b*) can be related to critical constants: at the critical point (∂*p*/∂*v*)_T = (∂²*p*/∂*v*²)_T = 0, giving *T_c* = 8*a*/(27*R**b*), *p_c* = *a*/(27*b*²), *v_c* = 3*b*. The **law of corresponding states** — that all fluids share a universal reduced EOS *p_r* = *f*(*T_r*, *v_r*) with *p_r* = *p*/*p_c* etc. — is vdW's deepest legacy [D06-B10, Level A as a scaling hypothesis; Level B as an exact statement, since it holds only approximately for real fluids]. It remains the conceptual basis of modern generalized charts and of the acentric factor refinements (Pitzer correlations) used in chemical engineering [D06-B34].

**Worked example (van der Waals critical constants for CO₂ — unit check).** For CO₂ the accepted vdW parameters are *a* = 0.3640 Pa·m⁶·mol⁻² and *b* = 4.29 × 10⁻⁵ m³/mol (Level B — canonical textbook values; cf. [D06-B26, B39]). Then:

- *T_c* = 8*a*/(27*R**b*) = 8(0.3640)/[27(8.31446)(4.29 × 10⁻⁵)] = 2.912/(9.623 × 10⁻³) = **302.5 K**. [Units: (Pa·m⁶/mol²)/(J·mol⁻¹·K⁻¹·m³/mol) = (Pa·m⁶/mol²)·(mol·K/(J·m³)) = Pa·m³·K/J = K, since Pa·m³ = J. ✓]
- *p_c* = *a*/(27*b*²) = 0.3640/[27(4.29 × 10⁻⁵)²] = 0.3640/(4.966 × 10⁻⁸) = **7.33 MPa**. [Units: (Pa·m⁶/mol²)/(m⁶/mol²) = Pa. ✓]
- *v_c* = 3*b* = **1.287 × 10⁻⁴ m³/mol** = 128.7 cm³/mol.

Experimental values for CO₂: *T_c* = 304.13 K, *p_c* = 7.377 MPa, *v_c* ≈ 9.4 × 10⁻⁵ m³/mol (Level A; src: [D06-B44, B45]). The vdW estimates err by ~0.5% in *T_c*, ~0.6% in *p_c*, but ~37% in *v_c* — the expected pattern: vdW captures the energy and pressure scales well but the excluded-volume picture overestimates the critical molar volume. This worked example is the standard demonstration that a two-parameter EOS captures critical *locations* better than critical *densities*, and that modern EOS must go far beyond vdW near the critical region. (The exact *v_c* discrepancy is why modern formulations use density-explicit forms.)

### 6.4.3 Virial expansion: systematic departure from ideality

For moderate pressures the virial EOS is the controlled perturbative expansion:

> *Z* ≡ *pV*/*nRT* = 1 + *B*(*T*)/*v* + *C*(*T*)/*v*² + *D*(*T*)/*v*³ + …

with *v* the molar volume and *B*, *C*, *D* the second, third, fourth virial coefficients — functions of *T* only, measurable by *pV**T* experiments (Part 8). The second virial coefficient *B*(*T*) has direct physical meaning: *B* > 0 at high *T* (repulsive-dominated), *B* < 0 below the Boyle temperature (attractive-dominated), and *B*(*T*_B) = 0 at the Boyle temperature where the gas behaves ideally to first order over a finite pressure range. For N₂, *T*_B ≈ 327 K and for CO₂, *T*_B* ≈ 714 K (Level B; values tabulated in [D06-B44] and standard texts [D06-B23]). The virial form is the rigorous bridge between the microscopic pair potential and macroscopic EOS — its coefficients are integrals over the intermolecular potential (D07 territory) — and it is the form used to fit the low-density data underlying modern EOS.

### 6.4.4 Modern reference equations of state

For engineering and research accuracy, the field abandoned closed-form cubic EOS in favor of *fundamental* formulations — Helmholtz-energy-explicit equations fitted to exhaustive experimental data:

- **IAPWS-IF97 and its research-grade successors** for water/steam [D06-B45, B21], the most accurate EOS anywhere: uncertainties below 0.1% in most of the fluid region, with special formulations near the critical point and in the metastable region.
- **Span–Lemmon-type Helmholtz EOS** for other fluids (the framework of Wagner & Pruß 2002 [D06-B21], Level A methodology): *A*(*τ*, *δ*) expressed as a polynomial in reduced temperature τ = *T_c*/*T* and reduced density δ = *ρ*/*ρ_c*, with *p* and all properties derived analytically.
- **NIST REFPROP** [D06-B44] as the computational implementation for ~100 fluids and mixtures.

The fundamental-EOS architecture is worth noting conceptually: writing the Helmholtz free energy *A*(*T*, *ρ*) as the generating function makes every property a derivative, guarantees thermodynamic consistency by construction (Maxwell relations automatically satisfied), and reduces the fitting problem to a single function of two variables. The cost is that the EOS is no longer analytically invertible — one solves numerically — but modern implementations make this a non-issue.

### 6.4.5 Mixtures and solutions

Between the analytic extremes sit the **cubic EOS** family — Soave–Redlich–Kwong and Peng–Robinson [D06-B34, Level B as engineering tools] — which keep the vdW cubic structure but refit the attraction term with a temperature-dependent α(*T*) and, for mixtures, introduce binary interaction parameters *k*ᵢⱼ in the mixing rules. Cubic EOS dominate petroleum and chemical engineering because they are analytic enough for hand iteration yet accurate to a few percent over wide ranges. Above them, for research-grade work, the Helmholtz formulations of §6.4.4 provide the sub-percent accuracy that cubic EOS cannot.

For mixtures the EOS problem splits: gas-phase mixtures use mixing rules for *a*, *b* or virial coefficients (or direct Helmholtz mixing terms); liquid solutions require activity-coefficient models (Margules, Wilson, NRTL, UNIQUAC — all Gibbs-energy-based excess models) or equation-of-state approaches for near-critical systems. This is the domain where §6.3's chemical framework and §6.4's EOS framework merge — a reminder that the "frameworks" of Part 6 are lenses, not silos.

**Figure notes (archive program):** *Figure 6.1 — The EOS hierarchy.* A staircase diagram from ideal gas (analytic, exact in dilute limit) through vdW (analytic, critical behavior), virial (systematic expansion), cubic EOS (Peng–Robinson, Soave–Redlich–Kwong — Level B reference [D06-B34]), to Helmholtz fundamental formulations (IAPWS-IF97, Span–Lemmon — Level A), annotated with typical uncertainty bands: ideal gas ~1% at 1 bar, ~10% at 100 bar for N₂; modern EOS <0.1% in validated range. *Figure 6.2 — Van der Waals isotherms and Maxwell construction.* *p*–*v* plane showing isotherms above, at, and below *T_c*; the subcritical loop and the horizontal coexistence line drawn by equal-area construction; the critical isotherm with its inflection point marked; axes labeled with the worked-example CO₂ constants.

## 6.5 Phase-transition phenomenology

### 6.5.1 The classification problem

Part 7 will treat phase transitions phenomenologically; Part 6 must fix the *framework* for classifying them. The historical classification is Ehrenfest's (1933): a transition is *n*th order if the *n*th derivative of the appropriate potential is discontinuous while all lower derivatives are continuous — first order: *G* continuous but *S* and *V* jump (latent heat *L* = *T*Δ*S* ≠ 0); second order: *S* and *V* continuous but *C_p*, κ_T diverge or jump (no latent heat). The Ehrenfest scheme is clean but fails for real critical phenomena, where divergences are power-law singularities rather than jumps — the modern classification is in terms of the *order parameter* and symmetry breaking (→ §7.6, D26 cross-ref).

### 6.5.2 Landau theory: order parameter and symmetry breaking

Landau's phenomenological theory [D06-B26, B27 — Level B as framework, Level A as description of its domain] is the conceptual bridge between thermodynamics and the modern theory of critical phenomena (D26). The construction:

- Introduce an **order parameter** *ψ* that is zero in the disordered (high-symmetry) phase and nonzero in the ordered phase: magnetization for ferromagnets, density difference for liquid–gas, superfluid fraction for helium-4.
- Expand the appropriate potential (typically the Landau free energy density) in powers of *ψ* with coefficients analytic in *T*:

> *f*(*ψ*, *T*) = *f*₀(*T*) + *a*(*T*)*ψ*² + *b*(*T*)*ψ*⁴ + *c*(*T*)*ψ*⁶ + …

- Stability requires the expansion terminate at an even power with positive leading coefficient; the transition occurs where *a*(*T*) changes sign. For *b* > 0 the transition is continuous (*ψ* ∝ √(*T_c* − *T*)); for *b* < 0 (with *c* > 0 stabilizing) it is first-order with a discontinuous jump — a single framework covering both Ehrenfest classes.

Landau theory's two deep lessons: (1) phase transitions are *symmetry-breaking* events — the ordered phase has lower symmetry than the disordered; (2) the singularities at the transition are described by universal exponents depending on symmetry and dimensionality, not on microscopic details — the seed of universality that D26 develops fully. Its known limitation (the Ginzburg criterion) marks where fluctuations invalidate mean-field theory — near *T_c* itself, which is why real critical exponents differ from Landau's mean-field values (Level A; this boundary is precisely where D26 takes over).

For orientation, the mean-field (Landau) predictions are specific and falsifiable: order parameter exponent β = 1/2, susceptibility exponent γ = 1, specific-heat exponent α = 0 (a jump, not a divergence). Real three-dimensional Ising systems give β ≈ 0.326, γ ≈ 1.237, α ≈ 0.110 — close enough to mean-field to validate the framework's structure, different enough to prove fluctuations matter (Level A; values from the modern renormalization-group and series-expansion literature, → D26). The liquid–gas critical point belongs to the Ising universality class, which is why the vdW critical exponents (§6.4.2) fail quantitatively even though the critical *location* is well predicted.

### 6.5.3 The lambda transition and beyond

The liquid–helium λ-transition (superfluidity onset, *T_λ* = 2.17 K) and the superconducting transition exemplify second-order (continuous) transitions where *C_p* diverges logarithmically or as a power law — phenomena Ehrenfest's scheme can only describe by saying "second-order" while Landau theory describes quantitatively. Part 7 §7.6 treats these phenomenologically; D26 owns the modern renormalization-group theory.

## 6.6 Irreversible thermodynamics: the Onsager framework

Equilibrium thermodynamics says *where* a system ends up; irreversible thermodynamics says *how fast* it gets there. The framework, due to Onsager [D06-B19] and developed comprehensively by De Groot & Mazur [D06-B28] and Haase [D06-B30], rests on three pillars:

### 6.6.1 Entropy production as the fundamental quantity

For any nonequilibrium system, the second law generalizes to the **entropy balance**: d*S*/d*t* = Ṡ_gen + (entropy flux across boundary), with Ṡ_gen ≥ 0. The entropy production rate can be written as a sum of products of **thermodynamic forces** *X*ᵢ and **fluxes** *J*ᵢ:

> Ṡ_gen = Σᵢ *J*ᵢ *X*ᵢ ≥ 0.

Canonical pairs: heat flux × (1/*T* gradient) [W·K⁻¹·m⁻¹·K⁻¹], diffusion flux × chemical-potential gradient, viscous stress × strain rate, reaction rate × affinity/temperature. Each product has units of W/K — entropy production per unit time.

### 6.6.2 Linear response and Onsager reciprocity

Near equilibrium, fluxes respond linearly to forces:

> *J*ᵢ = Σⱼ *L*ᵢⱼ *X*ⱼ,

with phenomenological coefficients *L*ᵢⱼ. Two exact constraints follow: (1) the entropy-production positivity requires the matrix *L*ᵢⱼ to be positive semi-definite; (2) **Onsager's reciprocal relations** *L*ᵢⱼ = *L*ⱼᵢ — derived by Onsager from microscopic time-reversal symmetry (Level A theorem within linear response; Level B beyond it). The reciprocity is spectacularly nontrivial: it predicts, e.g., that a temperature gradient drives particle diffusion (thermodiffusion/Soret effect) exactly as strongly as a concentration gradient drives heat flow (Dufour effect), with the *same* coefficient.

### 6.6.3 Worked example: entropy production in heat conduction

Consider steady heat conduction through a wall of thickness *L* between reservoirs at *T_h* = 400 K and *T_c* = 300 K, carrying heat flux *Q̇* = 1.0 kW (Level A setup; arithmetic check below). For pure heat conduction the entropy production rate is

> Ṡ_gen = *Q̇*·(1/*T_c* − 1/*T_h*) = 1000 W × (1/300 − 1/400) K⁻¹.

Compute: 1/300 = 3.3333 × 10⁻³ K⁻¹, 1/400 = 2.5000 × 10⁻³ K⁻¹, difference = 8.333 × 10⁻⁴ K⁻¹. Then Ṡ_gen = 1000 × 8.333 × 10⁻⁴ = **0.833 W/K = 0.833 J/(s·K)**. [Units: W·K⁻¹ = J·s⁻¹·K⁻¹ = entropy production rate. ✓] The entropy *leaves* the hot reservoir at rate *Q̇*/*T_h* = 2.500 W/K and enters the cold reservoir at *Q̇*/*T_c* = 3.333 W/K; the difference, 0.833 W/K, is generated irreversibly inside the wall. If the same 1 kW were delivered reversibly (e.g., by a Carnot engine between the same reservoirs producing *W* = *Q̇*(1 − *T_c*/*T_h*) = 250 W of work), the generation would be zero — quantifying exactly what irreversibility costs. This is the master equation of finite-time thermodynamics: every real heat-transfer process pays an entropy toll that grows with the temperature difference driving it.

**Figure notes (archive program):** *Figure 6.3 — Entropy production in heat conduction.* Two panels: (a) temperature profile linear across a slab between 400 K and 300 K reservoirs, with the entropy-generation density σ̇ = *q*·∇(1/*T*) sketched; (b) a thermodynamic-force/flux diagram showing the conjugate pair (∇(1/*T*), **J**_Q) and the Onsager matrix structure for coupled transport.

### 6.6.4 Finite-time thermodynamics

A practical extension worth noting before leaving the section: **finite-time thermodynamics** asks how much work a heat engine can deliver in a *finite* cycle time rather than the ideal reversible limit. The answer introduces a trade-off absent from equilibrium theory: faster cycles mean larger temperature differences driving heat transfer, hence larger entropy production (§6.6.3's 0.833 W/K toll grows with Δ*T*), hence lower efficiency. The field — initiated by Curzon & Ahlborn (1975) and developed extensively since — derives efficiency-at-maximum-power bounds (the Curzon–Ahlborn efficiency η = 1 − √(*T_c*/*T_h*), Level B as an approximate bound within endoreversible models) that are *below* Carnot yet *above* naive irreversible estimates. It is the bridge between the equilibrium framework of Parts 4–5 and the nonequilibrium framework of §6.6, and it is essential for real energy-system design (→ Part 9).

### 6.6.5 Limits of the linear regime

Onsager theory is exact only near equilibrium (small forces, local equilibrium). Far from equilibrium — turbulent flows, shock waves, reacting plasmas — the linear constitutive relations fail, entropy production may not be expressible as a simple force–flux sum, and the reciprocal relations need not hold. Extended thermodynamics [D06-B29, B52] enlarges the state space (including fluxes as independent variables) to restore a variational structure; fully nonlinear nonequilibrium thermodynamics remains an active research frontier (Level D for general claims beyond linear response — see Part 12 open problems; boundary routing to D50).

## 6.7 Information thermodynamics: the Szilard–Landauer framework

The most startling 20th-century development in the conceptual foundations of thermodynamics is the discovery that *information itself* has thermodynamic cost. This section treats it at the macroscopic level (quantum and nanoscale treatments belong to D20/D24 [D06-B53, B54]).

### 6.7.1 The Szilard engine

Szilard's 1929 construction [D06-B18]: a single-molecule gas in a box, in contact with a heat bath at *T*, with a partition inserted and a "demon" who measures which side the molecule occupies, then uses that information to extract work by letting the molecule push a piston on its occupied side. The cycle — measure, insert piston, extract *k_B T* ln 2 of work, remove piston — appears to violate the second law by converting information into work. The resolution (Brillouin, later refined): the *measurement itself* has an entropic cost that exactly compensates the extracted work — the total entropy of gas + demon + memory increases by at least *k_B* ln 2 per bit measured, restoring Δ*S*_total ≥ 0. The framework converts "information" from a metaphor into a quantity with units of entropy: **one bit = *k_B* ln 2 of entropy**.

### 6.7.2 Landauer's principle: erasure is the fundamental cost

Landauer's 1961 theorem [D06-B20] sharpens the picture: any logically irreversible operation — specifically, the erasure of one bit of information — must dissipate at least

> *E*_min = *k_B T* ln 2

of heat into the environment at temperature *T*. The physical reason is information-theoretic: erasing a bit reduces the logical uncertainty of the device's memory by one bit, which must be paid for by increasing the thermodynamic entropy of the environment by *k_B* ln 2. Landauer's limit is not an engineering constraint but a *theorem* within classical stochastic thermodynamics (Level A as theoretical bound; Level B as exact value for finite-time or quantum erasure, which can approach but not beat it).

**Worked example (Landauer energy at room temperature — unit check).** For *T* = 300 K, using the exact SI values *k_B* = 1.380649 × 10⁻²³ J/K and ln 2 = 0.693147:

> *E*_min = (1.380649 × 10⁻²³ J/K)(300 K)(0.693147) = 1.380649 × 300 × 0.693147 × 10⁻²³ J.

Compute stepwise: 1.380649 × 300 = 414.19; × 0.693147 = 287.13; so *E*_min = **2.871 × 10⁻²¹ J per bit** = 2.871 zeptojoules. [Units: J/K × K × dimensionless = J. ✓] At *T* = 300 K this is ~7 orders of magnitude below the ~10⁻¹⁴ J dissipated in a modern CMOS switching event — information erasure is energetically cheap at macroscopic scales, which is precisely why the limit only bites in nanoscale and biological computing (Level A constants; the engineering comparison is Level B).

### 6.7.3 Experimental and biological verification

Landauer's bound has been tested directly in mesoscopic systems: single-particle colloidal experiments (Bérut et al. 2012, Level A result as reported in the literature — the bound was approached within ~4% and the logarithmic scaling with erasure time confirmed) and feedback-cooled nanomechanical resonators have verified *E* ≥ *k_B T* ln 2 for bit erasure, with the dissipation exceeding the bound by amounts consistent with finite-time corrections (Level B for the exact numerical agreement — see [D06-B20, B18] and the modern reviews [D06-B53, B54]). The biological significance is equally real: Landauer's limit sets the minimum energy cost of information processing in cells — a cell performing ~10²⁰ bit-operations per second at *T* ≈ 310 K would dissipate at least ~10⁻²¹ J × 10²⁰ ≈ 0.1 W purely for information erasure, a nontrivial fraction of metabolic power budget in information-dense tissues (Level C — an order-of-magnitude estimate, flagged as such; the point is that the bound is within striking distance of biological energetics, which is why it is taken seriously in biophysics).

### 6.7.4 The modern synthesis

Szilard's engine, Landauer's bound, and fluctuation theorems (Jarzynski, Crooks — modern stochastic thermodynamics, boundary → D07/D20) have merged into **information thermodynamics**: a framework where mutual information, measurement, feedback, and erasure are all bookkeeping variables in the entropy balance alongside heat and work. The macroscopic lesson for Part 6 is modest but permanent: the second law is not violated by intelligence or computation, but it is *enriched* — the entropy ledger has an information column that must balance.

## 6.8 Relativistic thermodynamics

### 6.8.1 The problem

Special relativity and thermodynamics meet awkwardly. The naive question — "does a moving body appear cooler?" — has no consensus answer, and the history is genuinely unsettled: Planck (1907) and Einstein argued for a *T*₀/γ transformation (moving body appears colder by the Lorentz factor); Ott (1963) argued for *T*γ (hotter); Landsberg and others argued temperature is invariant. Tolman's *Relativity, Thermodynamics and Cosmology* (1934) [D06-B42] is the classical reference, and the debate's persistence is itself instructive.

### 6.8.2 The Tolman–Ehrenfest result and its domain

What *is* settled (Level A within general relativity): in a static gravitational field, thermal equilibrium requires a position-dependent temperature — the **Tolman–Ehrenfest relation** *T*√*g*₀₀ = const, i.e., temperature varies with gravitational potential such that *T* is higher where gravity is weaker. The physical reason is that equilibrium in GR is defined by the vanishing of the redshifted temperature gradient, not the coordinate gradient — energy conservation includes gravitational redshift of thermal radiation. For an isothermal ideal gas sphere in hydrostatic equilibrium this produces measurable corrections to stellar structure (Level B — the corrections are small but real).

### 6.8.3 Why the debate persists

The special-relativistic "temperature of a moving body" has no unique answer because temperature itself is a derived concept — there is no Lorentz-covariant definition that reduces to all the classical notions simultaneously (rest-frame temperature, Doppler-shifted radiation temperature, covariant entropy flux). Different choices of which thermodynamic quantities are Lorentz scalars vs. components of tensors lead to Planck's, Ott's, and Landsberg's different answers — all internally consistent, none empirically distinguished at accessible energies (Level B — this is the honest state of the question; the resolution likely requires a fully covariant formulation of nonequilibrium thermodynamics in curved spacetime, an active research area [D06-B42, B52]). For this treatise the practical rule is: **use the rest-frame formulation** — all thermodynamic quantities are defined in the local rest frame of the fluid element, and only energy-momentum transforms covariantly (Level A as a working convention; this is what every relativistic hydrodynamics code does, e.g., in heavy-ion physics and astrophysics).

### 6.8.4 Cosmological and quantum extensions

The Tolman–Ehrenfest relation is the seed of **cosmological thermodynamics**: in an expanding universe the cosmological redshift does work on the photon gas, and the standard result that the cosmic microwave background temperature scales as *T* ∝ 1/*a*(*t*) (with *a* the scale factor) is precisely Tolman–Ehrenfest applied to FLRW geometry (Level A within ΛCDM). Black-hole thermodynamics — Bekenstein's entropy *S* = *k_B* *A*/(4 *l*²_P) proportional to horizon area, Hawking temperature *T* = ℏ*c*³/(8π*G**M**k_B*) — is the deepest extension: it assigns entropy to spacetime itself and motivates the holographic principle (→ D34 [D06-B55]). At finite temperature in quantum field theory, the Matsubara formalism treats temperature as an imaginary-time periodicity — a trick that makes thermal field theory computable and underlies lattice QCD and early-universe calculations (→ D20/D39).

Relativistic thermodynamics proper — black-hole thermodynamics (Bekenstein–Hawking entropy, → D34 [D06-B55]), cosmological thermodynamics (→ D39/D46), and quantum field theory at finite temperature (→ D20) — exceeds the classical scope. The classical takeaway is the *pattern*: whenever a new symmetry or geometry is added to physics, thermodynamics must be reformulated covariantly, and the reformulation reveals which quantities are fundamental (entropy, energy) versus frame-dependent (temperature).

## 6.9 Model hierarchy and synthesis

The frameworks of §§6.1–6.8 are not alternatives but *levels* in a hierarchy of increasing realism and decreasing universality. The synthesis table:

| Framework | State variables | Predictive content | Domain of validity | Primary use |
|-----------|----------------|--------------------|-------------------|-------------|
| Ideal gas | *T*, *p* (or *v*) | Exact analytic properties | Dilute limit, *Z*→1 | Benchmark, dilute gases |
| vdW / cubic EOS | *T*, *p*, *v* (+ *a*, *b*) | Phase coexistence, critical point | Moderate pressures, nonpolar fluids | Chemical engineering estimates |
| Virial EOS | *T*, *v*, {B_n} | Systematic corrections to ideal | Low-to-moderate density | Precision gas properties |
| Helmholtz fundamental EOS | *T*, *ρ* → *A*(*τ*,*δ*) | All properties, <0.1% uncertainty | Validated range of fitted data | Reference thermodynamics (IAPWS, REFPROP) |
| Chemical framework (Gibbs) | *T*, *p*, {*μᵢ*}, {*nᵢ*} | Reaction & phase equilibria | Any system with chemical potentials | Chemistry, materials |
| Engineering CV framework | steady-flow balances | Device performance | Steady open systems | Power, HVAC, processing |
| Irreversible thermodynamics | forces & fluxes near equilibrium | Rates of approach to equilibrium | Linear response regime | Transport, finite-time optimization |
| Information thermodynamics | entropy + information | Cost of measurement/erasure | Classical stochastic systems | Nanoscale, biological, computing |
| Relativistic thermodynamics | rest-frame quantities | Covariant equilibrium | Curved/dynamic spacetimes | Astrophysics, GR, early universe |

The hierarchy is cumulative, not exclusive: a real engineering calculation typically uses a Helmholtz EOS for properties (§6.4), the Gibbs framework for phase splits (§6.3), the control-volume balances for device performance (§6.2), and Onsager theory only if finite-rate irreversibilities matter (§6.6). The ideal gas is the asymptote all models approach; the modern EOS is the asymptote toward which all models are refined.

### 6.9.1 What the frameworks share

Every framework inherits the same axiomatic core — the four laws of Part 5 — and differs only in which *additional* structure is postulated: constitutive relations (EOS), geometric constraints (CV balances), variational principles (Gibbs), linear response (Onsager), information accounting (Szilard–Landauer), or covariance (relativity). This is the deepest lesson of Part 6: **thermodynamics is a single theory with many coordinate systems**, and the apparent proliferation of frameworks is the price of making the theory quantitative in different physical regimes.

### 6.9.2 What remains outside

The frameworks here all assume *local equilibrium* — the system is describable by a small set of state variables at each point. Breakdown of local equilibrium (shock fronts, nanoscale systems, glassy dynamics, turbulent cascades) requires frameworks beyond Part 6's scope: extended thermodynamics [D06-B29], rational thermodynamics [D06-B30], and the statistical-mechanical foundations of D07. The boundary is sharp and important: thermodynamics is a *mesoscopic* theory, exact between the microscopic (D07) and the cosmological (D34/D46) extremes.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          Part 6 COMPLETE (§§6.1–6.9); Parts 3–5 COMPLETE; Part 3
                       close-out done in Inst-03
CURRENT CHAPTER:       Ch. 6
COMPLETED SECTIONS:    Part 6 §§6.1–6.9: axiomatic frameworks (Callen 4 postulates,
                       Carathéodory inaccessibility, Gibbs extremum principle);
                       engineering control-volume framework (steady-flow energy
                       eq, 4 canonical devices, sign-convention warning);
                       chemical thermodynamics (μᵢ hierarchy, activities/fugacity,
                       phase equilibrium as μ-equality, colligative properties);
                       EOS hierarchy (ideal→vdW→virial→cubic→Helmholtz
                       fundamental; IAPWS-IF97, Span–Lemmon, REFPROP);
                       corresponding-states law; phase-transition phenomenology
                       (Ehrenfest classification, Landau order-parameter theory,
                       lambda transition); irreversible thermodynamics (Onsager
                       linear response, reciprocity, entropy production,
                       heat-conduction worked example σ̇ = 0.833 W/K for 1 kW
                       across 400→300 K); information thermodynamics (Szilard
                       engine, Landauer bound E_min = k_BT ln2 = 2.871e-21 J at
                       300 K worked example); relativistic thermodynamics
                       (Tolman–Ehrenfest T√g00 = const, Planck/Ott/Landsberg
                       debate, rest-frame working convention); model-hierarchy
                       synthesis table (9 frameworks).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see TOC_AND_ALLOCATION.md; 5 installments
                       remain after this one: Inst-05 Part 7a; Inst-06 Parts
                       7b+8; Inst-07 Parts 9–10; Inst-08 Parts 11–12;
                       Inst-09 Parts 13–15)
APPROXIMATE WORD COUNT: this installment 7,439 (wc -w, incl. markup/tables);
                       cumulative ~24,024 of 75,000 (~32%)
SOURCES CONSULTED:     Callen 1948/1985 (B22); Carathéodory 1909 (B15); Gibbs
                       1873–78 (B11); van der Waals 1873 (B10); Andrews 1869
                       (B9); Wagner & Pruß 2002 / IAPWS (B21, B45); NIST REFPROP
                       (B44); CODATA 2022 (B46); JANAF (B47); Onsager 1931
                       (B19); De Groot & Mazur 1962 (B28); Haase 1969 (B30);
                       Müller & Ruggeri 1998 (B29); Lebon/Jou/Casas-Vázquez
                       2008 (B52); Szilard 1929 (B18); Landauer 1961 (B20);
                       Tolman 1934 (B42); Planck 1897 (B13); Pauli 1973 (B39);
                       Keenan 1941 (B40); Kubo 1965 (B41); Fermi 1956 (B25);
                       Kittel & Kroemer 1988 (B26); Kondepudi & Prigogine 2014
                       (B27); Zemansky & Dittman 1997 (B23); Cengel & Boles
                       (B38); Moran & Shapiro (B35); Bejan 2006 (B36); Smith/
                       Van Ness/Abbott 2018 (B34); Truesdell 1980 (B48);
                       Cardwell 1971 (B49); boundary: Allahverdyan et al. (B53),
                       Horodecki & Oppenheim (B54), Bekenstein (B55)
EQUATIONS DOCUMENTED:  dM/dt = Σṁ_in − Σṁ_out; unsteady CV energy balance;
                       steady-flow q − w = h₂ − h₁; η_isentropic = Δh/Δh_s;
                       vdW (p + a/v²)(v − b) = RT; vdW critical constants
                       T_c = 8a/27Rb, p_c = a/27b², v_c = 3b; virial Z = 1 +
                       B/v + C/v² + …; Landau f(ψ,T) expansion; Ṡ_gen =
                       ΣJᵢXᵢ; Jᵢ = ΣLᵢⱼXⱼ; Onsager Lᵢⱼ = Lⱼᵢ; Ṡ_gen =
                       Q̇(1/T_c − 1/T_h); Landauer E_min = k_BT ln2;
                       Tolman–Ehrenfest T√g₀₀ = const
IMPORTANT CONCEPTS ESTABLISHED: axiomatic frameworks as organization schemes
                       not competing theories; CV vs control-mass bookkeeping &
                       enthalpy as flow energy variable; steady-flow energy
                       equation as engineering workhorse; chemical potential as
                       universal equilibrium variable; activity/fugacity as
                       nonideality measure; Helmholtz fundamental EOS as
                       generating-function architecture; corresponding states
                       as scaling hypothesis; Ehrenfest vs Landau classification;
                       order parameter & symmetry breaking; entropy production
                       as force–flux bilinear form; Onsager reciprocity;
                       information as entropy ledger column; Tolman–Ehrenfest
                       redshifted temperature; model hierarchy as cumulative
                       lenses on shared axioms
CROSS-REFERENCES CREATED: PHYS-D07 (statistical foundations, microscopic
                       meaning of B(T), fluctuation theorems); PHYS-D20/D24
                       (quantum/nanoscale information thermodynamics, B53/B54);
                       PHYS-D26 (critical phenomena, Landau → RG); PHYS-D34
                       (black-hole thermodynamics, B55); PHYS-D39/D46
                       (cosmological thermodynamics); PHYS-D41 (liquefaction
                       hardware, Joule–Thomson); PHYS-D50 (extended
                       thermodynamics, nonlinear nonequilibrium); SUP-04
                       (IAPWS/NIST reference data)
UNRESOLVED RESEARCH QUESTIONS: special-relativistic temperature definition
                       remains unsettled (Planck/Ott/Landsberg); nonlinear
                       nonequilibrium thermodynamics beyond local equilibrium
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-05.md — Part 7a (Physical
                       Phenomena & Mechanisms, first half per TOC §§7.1–7.5):
                       equilibrium phenomena (thermal/pressure/phase/chemical
                       equilibrium); quasi-static processes (isothermal,
                       isobaric, isochoric, adiabatic, polytropic); heat engine
                       phenomena (Carnot bound, real-engine deviations);
                       refrigeration phenomena (Carnot refrigerator, vapor-
                       compression, heat pumps, COP); power cycles (Otto,
                       Diesel, Brayton, Rankine, Stirling, combined cycles,
                       cogeneration). ~9,000 words allocated; worked p–V and
                       T–s cycle diagrams; keep sign convention verbatim; cite
                       only BIBLIOGRAPHY.md [D06-Bnn].
```

**Figure notes (archive program):** *Figure 6.1 — EOS hierarchy staircase* and *Figure 6.2 — vdW isotherms with Maxwell construction* as described in §6.4; *Figure 6.3 — entropy production in heat conduction* as described in §6.6. Companion numerical table: CO₂ vdW critical constants vs. experimental (worked example §6.4.2).
