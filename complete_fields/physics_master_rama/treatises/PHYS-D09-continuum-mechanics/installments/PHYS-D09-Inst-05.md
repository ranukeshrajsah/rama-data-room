---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D09
department: "II — Classical and Continuum Physics"
domain_number: 09
domain_title: "Continuum Mechanics & Elasticity"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,137 (this installment, per wc -w; cumulative 31,350)"
completion_status: "IN PROGRESS — Installment 5 (Part 5 complete; Part 6 opened)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Tensor algebra and index notation (D03); multivariable"
---
# PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY

```
DOCUMENT ID:            PHYS-D09
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          09
DOMAIN TITLE:           Continuum Mechanics & Elasticity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,137 (this installment, per wc -w; cumulative 31,350)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (Part 5 complete; Part 6 opened)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Tensor algebra and index notation (D03); multivariable
                        calculus; ordinary and partial differential equations;
                        thermodynamics at the level of the first and second laws
                        (D06, used as stated tools per boundary rulings)
PRIMARY SUBJECTS:       Energy balance and Clausius–Duhem inequality, material
                        frame indifference/objectivity, constitutive equation
                        taxonomy, linear elastic constitutive law and isotropic
                        reduction, hyperelasticity (Neo-Hookean, Mooney–Rivlin,
                        Ogden), field-equation catalog, equation index
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08, PHYS-D10,
                        PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28, PHYS-D37, PHYS-D38,
                        PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor calculus; invariants of the right Cauchy–Green
                        tensor; principal stretches; variational principles;
                        PDE classification (elliptic/hyperbolic/parabolic)
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Truesdell & Noll; Gurtin, Fried & Anand; Holzapfel;
                        Fung Foundations of Solid Mechanics; Ogden; Treloar;
                        Landau–Lifshitz; Timoshenko & Goodier
SECONDARY SOURCES:      Sadd; Malvern; Bower; Reddy; Lai–Rubin–Krempl; Maugin;
                        Kachanov; Lubliner; Dieter; Hosford & Caddell; Johnson;
                        Nemat-Nasser & Hori; solidmechanics.org
KNOWN LIMITATIONS:      Installments 6–9 pending; Part 5 complete; Part 6 opened
                        (§6.1 complete, §6.2 preview); Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-06.md (Part 6 §§6.2–6.9 — finite-strain
                        hyperelastic framework, anisotropic elasticity,
                        thermoelasticity, plasticity/viscoplasticity frameworks,
                        damage & fracture, shell frameworks, micromechanical
                        frameworks, model hierarchy)
```

**Installment:** 05 · **Parts covered:** Part 5 §§5.4–5.10 (complete), Part 6 opening (§6.1 complete, §6.2 preview) · **Evidence classification:** Level A–E tagged inline; source classes per S2.

## Contents of this installment

- Part 5 (complete): §5.4 Balance of energy & the Clausius–Duhem inequality · §5.5 Objectivity and material frame indifference · §5.6 The constitutive equation taxonomy · §5.7 The linear elastic constitutive law · §5.8 Hyperelasticity and strain-energy models · §5.9 The field-equation catalog · §5.10 The equation index
- Part 6 (opened): preamble on the framework hierarchy · §6.1 The small-strain linear elasticity framework · §6.2 preview (finite-strain hyperelasticity)

---

# PART 5 (COMPLETE) — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (§§5.4–5.10)

Sections 5.1–5.3 established the universal skeleton: mass conservation, linear momentum (Cauchy's equation), and angular momentum (stress symmetry). The balance laws alone do not determine motion — they relate fields that are still free. What closes the system is the pair of constraints developed here: the **energy balance** together with the second law in the form of the **Clausius–Duhem inequality** (§5.4), and **material frame indifference** (§5.5), which restricts what a constitutive equation is allowed to depend on. Section 5.6 then maps the zoo of constitutive equations that populate continuum mechanics, and §§5.7–5.8 write down the two workhorses explicitly — linear elasticity and hyperelasticity. Section 5.9 collects the resulting field equations in one catalog with their units and domains of validity, and §5.10 compresses the entire part into an index table. Everything in Parts 7–10 is an *application* of this machinery: a specific constitutive law inserted into the balance laws, solved on a specific geometry.

## 5.4 Balance of energy: first law for continua; the Clausius–Duhem inequality

**Global statement.** The first law of thermodynamics for a material body says that the rate of change of its total energy equals the sum of all energy inputs: mechanical power of external forces and the heat supplied:

(d/dt) ∫_{B_t} ρ (e + v²/2) dV = ∫_{B_t} ρ **b**·**v** dV + ∫_{∂B_t} **t̄**·**v** dA + ∫_{B_t} ρ r dV − ∫_{∂B_t} **q**·**n** dA,

where e is the **specific internal energy** (J/kg — energy per unit mass, excluding kinetic), **q** is the **heat flux vector** (W/m² — heat crossing unit area per unit time, positive outward), and r is the heat supply per unit mass (W/kg, e.g., radiation absorbed or Joule heating). The left side is the time derivative of internal + kinetic energy; the right side lists every work and heat channel. Sign conventions: **q** points in the direction of heat flow, so −∫**q**·**n** is heat *entering* through the boundary when **q** opposes the outward normal. (Level A; src: [D09-B39], [D09-B50].)

**Localization to the internal-energy equation.** Applying the Reynolds transport theorem to the kinetic part and using Cauchy's equation (∂σ_ij/∂x_j + ρb_i = ρa_i) to cancel the mechanical work that becomes kinetic energy, the momentum balance removes itself from the energy statement — this is the first great simplification: mechanical energy exchange is entirely captured by the **stress power** σ : **d**, where **d** = sym(**L**) is the rate-of-deformation tensor of §3.5. What remains is the **local internal energy balance**:

ρ ė = σ : **d** + ρ r − ∇·**q**.

Read term by term: ρė is the rate of internal-energy storage per unit volume; σ:d is the rate of mechanical work done *on* the material element per unit volume (stress times strain rate — the continuum analogue of F·v for a spring); ρr is distributed heat generation; −∇·**q** is the net conductive heat influx. Note that σ:d is *not* generally equal to the rate of change of stored elastic energy — the difference is dissipation, which is exactly what the second law controls. (Level A; src: [D09-B39], [D09-B50], [D09-B51].)

**The second law: entropy and the Clausius–Duhem inequality.** The second law of thermodynamics, localized to a continuum element, states that entropy cannot decrease faster than heat supply allows:

ρ θ η̇ ≥ −∇·(**q**/θ) + ρ r/θ,

where η is the **specific entropy** (J/(kg·K)) and θ is absolute temperature (K). This is the continuum Clausius inequality; its local form is sometimes called the **Clausius–Duhem inequality**. Eliminating the heat supply r between the energy balance and this inequality, and introducing the **Helmholtz free energy** ψ = e − θη, produces the celebrated **Coleman–Noll dissipation inequality**:

−ρ(ψ̇ + η θ̇) + σ : **d** − (1/θ) **q**·∇θ ≥ 0.

This single inequality is the engine of modern constitutive theory: every admissible material model must satisfy it pointwise, and its consequences — normality of plastic flow, monotonicity of hardening, restrictions on rate dependence, the impossibility of perpetual-motion constitutive loops — are derived from it rather than postulated. For isothermal problems the θ̇ and ∇θ terms drop and the inequality reduces to D = σ:d − ρψ̇ ≥ 0: the rate of mechanical working minus the rate of free-energy storage is nonnegative dissipation. The detailed thermodynamic foundations (entropy, free energies, the general Coleman–Noll procedure) belong to D06/D07 per the boundary rulings; the statement-level consequences used throughout this treatise are developed here. (Level A for the statements; Level B for the degree to which specific material models are verified against them, src: [D09-B39], [D09-B51], [D09-B64].)

**The heat-flux closure: Fourier's law.** The energy balance contains **q** as a free field; closing it requires a thermal constitutive equation, and for most solids that equation is **Fourier's law**

**q** = −k ∇θ,

with k the thermal conductivity (W/(m·K)). Fourier's law is itself a constitutive equation — it is linear, it depends only on the instantaneous temperature gradient (no memory), and it satisfies the second law: the entropy production associated with heat conduction is −**q**·∇θ/θ² = k|∇θ|²/θ² ≥ 0 for k > 0, so heat flows only down temperature gradients. Fourier's law is an approximation valid when the microscopic carriers of heat (phonons, electrons) equilibrate fast compared to the macroscopic temperature field's variation — it fails in nanoscale systems where ballistic transport dominates and in ultrafast laser heating where the two-temperature electron–phonon model is needed; those regimes belong to D27/D41 and are flagged, not developed, here. Coupled with the elastic energy balance, Fourier conduction produces the parabolic heat equation ∂θ/∂t = (k/ρc)∇²θ that governs transient thermal fields in solids — the diffusion-like limit referenced in §5.9(d). (Level A for Fourier's law in bulk solids; Level B for its nanoscale/ultrafast failure, src: [D09-B39], [D09-B41], [D09-B36].)

**What the energy balance buys in practice.** Three consequences organize everything downstream. First, it defines the **work-conjugate pairing**: Cauchy stress σ is work-conjugate to the rate-of-deformation **d** — this is why objectivity (§5.5) and the Jaumann-type objective rates exist, and why σ : **d** (not σ : **L**) appears: the antisymmetric spin part of **L** does no work because σ is symmetric (§5.3). Second, it defines the **elastic strain energy density** W for hyperelastic materials as ψ itself (§5.8): for a purely elastic material the dissipation inequality reduces to equality, and ψ = W is the stored energy whose variations produce stresses. Third, it gives the **dissipation** D that plasticity, viscoelasticity, and damage all produce — the quantity that makes hysteresis loops possible and that fatigue and creep analyses track. (Level A; src: [D09-B39], [D09-B51].)

**Worked example — power balance in a tensile ramp (unit audit).** Take the steel bar of §4.10 (E = 200 GPa, ν = 0.30, diameter 10 mm, length L = 1.0 m) stretched by a testing machine that ramps the engineering stress from 0 to σ = 200 MPa linearly in t = 10 s, then holds load constant for 60 s. Volume V = π r² L = π(0.005)²(1.0) = 7.854×10⁻⁵ m³. Phase 1 (ramp): stress σ(t) = (20 MPa/s)t; strain ε(t) = σ/E = σ/(2×10¹¹ Pa), so the strain rate is ε̇ = 20×10⁶/2×10¹¹ = 1.0×10⁻⁴ s⁻¹, constant. The mechanical power input is P = ∫ σ ε̇ dV = σ̄ ε̇ V where σ̄ is the mean stress = 100 MPa over the ramp: P = 1.0×10⁸ Pa × 1.0×10⁻⁴ s⁻¹ × 7.854×10⁻⁵ m³ = 7.85×10⁻¹ W = 0.785 W. Unit check: Pa·s⁻¹·m³ = (N/m²)·(1/s)·m³ = N·m/s = W ✓. Total work in = P·t = 0.785 × 10 = 7.85 J; strain energy at the end = ½σ ε V = ½(2×10⁸)(10⁻³)(7.854×10⁻⁵) = 7.85 J ✓ — the energy balance closes exactly: all work went into stored strain energy (steel's hysteresis at this stress level is negligible, D ≈ 0). Phase 2 (hold): σ constant, ε̇ = 0, so P = 0 — the machine does no work, yet real bars creep microscopically; the energy balance says any creep strain draws energy from internal relaxation (heat/entropy), not from the machine. A 0.1% creep strain over 60 s would dissipate ≈ σ·Δε·V·(fraction unrecovered) ≈ 2×10⁸ × 10⁻³ × 7.854×10⁻⁵ ≈ 15.7 J·fraction — small but nonzero, and it is precisely this residual that internal-variable plasticity/viscoelasticity models are built to capture. (Level A for the balance; Level B for the creep estimate, src: [D09-B39], [D09-B62].)

## 5.5 Objectivity and material frame indifference

**The axiom.** Continuum mechanics makes a demand that Newtonian particle mechanics does not: the constitutive response of a material cannot depend on how an observer is moving. Formally, **material frame indifference** (the **principle of objectivity**, due to Noll 1958–1964 in the Truesdell–Noll axiomatic program [D09-B51]) requires that if a motion χ(**X**, t) produces a stress field, then any superposed rigid body motion — a time-dependent rotation **Q**(t) ∈ SO(3) and translation **c**(t) — produces the *same* material response, expressed in appropriately rotated variables:

χ̂(**X**, t) = **Q**(t) χ(**X**, t) + **c**(t)  ⟹  σ̂ = **Q** σ **Q**ᵀ,  **F**̂ = **Q** **F**,  **C** unchanged.

The deformation gradient picks up **Q** on the left; the right Cauchy–Green tensor **C** = **F**ᵀ**F** is invariant because **Q**ᵀ**Q** = **I**. Noll's full axiomatic package adds **determinism** (stress is determined by the history of motion, not on observer-dependent data) and **isotropy of space** (no preferred direction in empty space). (Level A; src: [D09-B51], [D09-B39], [D09-B41].)

**What objectivity forbids and permits.** Since **C** is objective, any constitutive function of **C** alone is automatically objective — this is why hyperelasticity is formulated on **C** or its invariants (§5.8), not on **F** directly: **F** is not objective (it acquires the **Q**), and a law σ = f(**F**) would violate frame indifference unless f has a very restricted form. Similarly, the velocity **v** and the spin part of **L** are not objective, so constitutive laws may not depend on absolute velocity or on **W** = skew(**L**) alone; they may depend on the stretching **d** = sym(**L**), which is objective, and on *objective rates* of stress — the Jaumann, Truesdell, Oldroyd, and convected rates of §3.5 are precisely the corrections that make stress rates objective. The famous consequence: a viscous law σ = −p**I** + 2μ**d** is objective; a law σ = f(**v**) — stress depending on velocity — is not, because a spinning observer would measure different stresses for the same material state. (Level A; src: [D09-B51], [D09-B39], [D09-B41].)

**Why it matters physically.** Objectivity is the continuum version of "the laws of physics are the same in all inertial frames," sharpened to arbitrary *time-dependent* rotations — because constitutive response is material, not inertial. Its practical teeth: (i) it forbids the naive viscous stress σ = μ**L** (must be μ**d** — the spin does no work anyway since σ is symmetric); (ii) it forces rate-type constitutive equations to use objective stress rates, which is the origin of the entire corotational/Jaumann formulation of nonlinear FE codes; (iii) it constrains hyperelastic models to invariants of **C**, which is why the I1–I2–I3 structure of §5.8 exists at all. Critics have noted that strict Noll objectivity rules out some phenomenologically useful models (e.g., certain micromorphic and couple-stress theories need generalized objectivity) — the flag is noted here and the Cosserat generalization is deferred to §10.8/Part 10 as established in §5.3. (Level A for the classical result; Level C for the scope of proposed extensions, src: [D09-B51], [D09-B41].)

**Worked example — objectivity check on a candidate law (unit audit).** Suppose a proposed "viscous" law were σ = 2μ**L** instead of 2μ**d**. Take simple shear with velocity field v_1 = γ̇ x_2, all else zero: **L** has L_12 = γ̇, so **L** = [[0, γ̇, 0],[0,0,0],[0,0,0]], **d** = [[0, γ̇/2, 0],[γ̇/2, 0, 0],[0,0,0]], and **W** = [[0, γ̇/2, 0],[−γ̇/2, 0, 0],[0,0,0]]. The law σ = 2μ**L** gives σ_12 = 2μγ̇ but σ_21 = 0 — a nonsymmetric stress, violating §5.3's angular-momentum result for a non-polar medium. Moreover σ : **d** = 2μγ̇·(γ̇/2) = μγ̇² is still positive, but the antisymmetric part does spurious "work" against itself in the uncontracted form σ : **L** = σ_12 L_12 + σ_21 L_21 = 2μγ̇² — the correct work rate is σ : **d** = μγ̇², exactly half, the factor-of-two trap that makes engineering vs tensorial shear strain (§3.11) dangerous. Objectivity + symmetry together force the unique correct form σ = 2μ**d**: the only objective, symmetric, linear function of the stretching. This is why every viscous and hypoelastic law in the literature is built on **d** or an objective rate — the axioms, not convenience, dictate the structure. (Level A; src: [D09-B51], [D09-B39].)

## 5.6 The constitutive equation taxonomy

**The general internal-variable framework.** Every material model in continuum mechanics is a constitutive equation of the schematic form

σ = **f**(deformation history, internal variables **α**, temperature θ),

supplemented by **evolution laws** for the internal variables α̇ = **g**(state, rate). The internal variables carry the material's memory: elastic strain energy (recoverable), plastic strain and dislocation density (permanent, dissipative), damage (degraded stiffness), viscous dashpot extensions, temperature. Thermodynamic admissibility — the requirement that the Clausius–Duhem inequality of §5.4 hold identically — restricts the functions **f**, **g** severely: free energy ψ must be state-determined (no explicit time dependence for time-invariant materials), dissipation must be nonnegative, and for associated plasticity the flow direction is the normal to the yield surface (§7.9–7.10). (Level A as framework; src: [D09-B39], [D09-B51], [D09-B56].)

**The five great families.** (i) **Elastic** models: stress is a single-valued function of the current strain/state — further split into *hyperelastic* (derivable from a strain-energy potential W, §5.8) and *Cauchy-elastic* (σ = **C**:ε without an energy potential; possible only for anisotropic materials — for isotropic materials the two coincide, a theorem of Green). (ii) **Viscous** models: stress depends on rate — Newtonian fluids σ = −p**I** + 2μ**d** (D08 boundary), viscoelastic solids combining elastic and viscous elements (§7.11). (iii) **Plastic** models: rate-independent with a yield surface — stress cannot exceed a threshold; excess deformation becomes permanent slip (§7.9–7.10, Hill 1950 [D09-B22 context], Kachanov [D09-B56], Lubliner [D09-B57]). (iv) **Viscoplastic** models: rate-dependent yielding — the yield threshold is a function of strain rate (Perzyna's overstress model, §10.4). (v) **Damage** models: stiffness degrades via a scalar or tensor damage variable driven by accumulated strain energy (Kachanov's continuum damage mechanics, §10.5 context). Real materials are combinations: elastoplastic with kinematic hardening, viscoelastic-plastic for polymers at temperature, thermo-viscoelastic for metals at high rate. (Level A as classification; Level B for the completeness of the taxonomy, src: [D09-B39], [D09-B56], [D09-B57], [D09-B61].)

**Consequences of thermodynamic admissibility.** The dissipation inequality does not merely filter bad models — it *generates* structure. For rate-independent plasticity it yields the **normality rule** (plastic strain rate normal to the yield surface) when the dissipation potential is taken as the support function of the elastic domain; for viscoelasticity it yields the requirement that relaxation spectra be nonnegative (a sum of decaying exponentials, never growing ones); for damage it yields the irreversibility constraint that stiffness cannot heal spontaneously. These are not assumptions bolted on afterward — they are theorems of the Coleman–Noll procedure applied to each family, which is why Ziegler's 1958 reformulation of plasticity as a maximum-entropy-production principle [D09-B28] could derive the flow rule rather than postulate it. The practical message for modelers: a constitutive equation that violates the dissipation inequality is not "approximately right" — it permits perpetual motion and must be rejected regardless of how well it fits a stress–strain curve. (Level A for the general results; Level B for model-specific verifications, src: [D09-B39], [D09-B51], [D09-B56], [D09-B28].)

**How the taxonomy maps to the balance laws.** The constitutive equation is the *only* material-specific ingredient: insert it into Cauchy's equation (§5.2) and the energy balance (§5.4) and a field theory is born. Linear elasticity (§5.7) gives elliptic statics and hyperbolic dynamics; plasticity gives inequality-constrained evolution problems; viscoelasticity gives integro-differential or rate-form problems; damage gives stiffness-degrading elliptic problems. The taxonomy is therefore not a catalog for its own sake — it is the menu from which every field equation of §5.9 and every phenomenon of Part 7 is assembled. (Level A; src: [D09-B39], [D09-B52].)

**Figure 8 (description).** A two-panel schematic of the constitutive landscape. Panel A: a tree diagram rooted at "Constitutive equation σ = f(history, α, θ)" branching into five families — elastic (hyperelastic/Cauchy-elastic), viscous, plastic, viscoplastic, damage — each annotated with its defining internal variable(s) and rate dependence (rate-independent vs rate-dependent, recoverable vs dissipative). Panel B: a flow diagram showing the assembly line — balance laws (mass, momentum, angular momentum, energy) + objectivity restriction + one constitutive family → a specific field equation (e.g., Navier–Cauchy for linear elasticity, Prandtl–Reuss for elastoplasticity, Boltzmann-superposition for linear viscoelasticity), with arrows back to the equation index of §5.10.

## 5.7 The linear elastic constitutive law

**Generalized Hooke's law.** The most successful constitutive equation in engineering history is the linear elastic law

σ_ij = C_ijkl ε_kl,

where **C** is the fourth-order **stiffness tensor** (21 independent components in the most general anisotropic case, §3.9) and ε_kl is the small strain of §3.4. Linearity means superposition holds; the strain must be small (|ε| ≪ 1) for the linearized strain measure to be adequate and for the stress–strain relation to be single-valued and reversible. The compliance form is the inverse relation ε_ij = S_ijkl σ_kl with **S** = **C**⁻¹. (Level A; src: [D09-B36], [D09-B53], [D09-B37].)

**Symmetries and the count of constants.** Minor symmetries C_ijkl = C_jikl = C_ijlk follow from σ and ε symmetry — 6×6 = 36 independent entries. The **major symmetry** C_ijkl = C_klij holds iff the material is hyperelastic (derivable from W, §5.8) — it is the statement that σ_ij ε̇_ij is a perfect differential of an energy. With major symmetry the 6×6 matrix is symmetric → 21 independent constants for the most general anisotropic (triclinic) material. Material symmetry classes (§3.9) reduce this: orthotropic 9, transversely isotropic 5–6 (depending on convention), cubic 3, isotropic 2. The count 21 → 2 across crystal classes is the Voigt scheme's central result. (Level A; src: [D09-B53], [D09-B36], [D09-B37].)

**Isotropic reduction.** For an isotropic material — no preferred direction — the stiffness tensor must be built entirely from δ_ij, and the only fourth-order isotropic tensors with the required symmetries are δ_ijδ_kl, δ_ikδ_jl, δ_ilδ_jk. The result:

C_ijkl = λ δ_ij δ_kl + μ(δ_ik δ_jl + δ_il δ_jk),

with **λ** and **μ** the **Lamé constants** (Pa). Contracting gives the practical relations: E = μ(3λ + 2μ)/(λ + μ), ν = λ/[2(λ + μ)], K = λ + (2/3)μ = E/[3(1 − 2ν)], G = μ = E/[2(1 + ν)]. In stress components: σ_kk = 3K ε_kk (pressure = bulk modulus × volumetric strain) and the deviatoric part s_ij = 2μ e_ij (deviatoric stress = 2μ × deviatoric strain). The isotropic law separates cleanly into volumetric and distortional response — the physical reason metals (K ≫ μ) are nearly incompressible under shear yet compress measurably under pressure. (Level A; src: [D09-B36], [D09-B53], [D09-B37].)

**Stability bounds.** Positive-definiteness of the strain energy (W > 0 for all nonzero strain) requires μ > 0 and K > 0, which translates to −1 < ν < 0.5 for stable isotropic materials. ν = 0.5 is the incompressibility limit (K → ∞, pressure becomes a Lagrange multiplier, §5.1); ν < 0 is possible — **auxetic** materials expand laterally under tension — and real auxetics (re-entrant foams, certain crystals) achieve ν ≈ −0.5 to −1, bounded by the K > 0 stability condition. The engineering "rules" 0 ≤ ν ≤ 0.5 are empirical, not fundamental: they describe common materials, not the allowed range. (Level A; src: [D09-B36], [D09-B53], [D09-B47 context].)

**Worked example — uniaxial stress state with unit audit.** A steel bar (E = 200 GPa, ν = 0.30) carries uniaxial stress σ_xx = 150 MPa, all other stress components zero. Strains: ε_xx = σ_xx/E = 1.5×10⁸/2×10¹¹ = 7.5×10⁻⁴; transverse ε_yy = ε_zz = −ν ε_xx = −2.25×10⁻⁴. Unit check: Pa/Pa = dimensionless strain ✓. For a gauge length of 50 mm the elongation is ΔL = 7.5×10⁻⁴ × 50 = 0.0375 mm = 37.5 μm; the diameter contracts by Δd = 2 × (2.25×10⁻⁴) × 10 mm = 4.5 μm — measurable but small, which is why extensometers and DIC (Part 8) exist. Now add a shear stress τ_xy = 40 MPa on the same element (superposition, valid because the law is linear): γ_xy = τ_xy/G with G = E/[2(1+ν)] = 200/2.6 = 76.92 GPa, so γ_xy = 4×10⁷/7.692×10¹⁰ = 5.2×10⁻⁴ rad. The engineering shear strain γ and tensorial ε_xy = γ/2 = 2.6×10⁻⁴ (§3.11's factor-of-two warning). Stress check on the combined state: σ_xx = 150 MPa, τ_xy = 40 MPa → von Mises equivalent σ_eq = sqrt(σ_xx² + 3τ_xy²) = sqrt(22500 + 4800) MPa = 165.2 MPa — still below typical yield (~250 MPa for mild steel), so the linear model is self-consistent here; had it exceeded yield, §7.9's plasticity framework would take over and the linear strain would accumulate permanent set. (Level A; src: [D09-B53], [D09-B36], [D09-B62].)

## 5.8 Hyperelasticity and strain-energy models

**The strain-energy formulation.** A material is **hyperelastic** if its stress derives from a scalar strain-energy density W per unit reference volume: **P** = ∂W/∂**F** (first Piola) or, for the symmetric measures, **S** = 2 ∂W/∂**C** (second Piola). Hyperelasticity is the finite-strain generalization of §5.7's linear law — it is automatically conservative (no dissipation, satisfying §5.4 with equality), automatically objective if W is formulated on **C**, and its major symmetry is built in. The price: W must be chosen to encode the material's actual response — rubber, biological tissue, and soft polymers live here, not in the linear theory. (Level A; src: [D09-B58], [D09-B64], [D09-B41].)

**Objectivity and invariants.** Because W must satisfy W(**R****F**) = W(**F**) for all rotations **R**, W can depend on **F** only through **C** = **F**ᵀ**F**. For isotropic materials, **C**'s response is further restricted: W = W(I1, I2, I3) where I1 = tr **C**, I2 = ½[(tr **C**)² − tr(**C**²)], I3 = det **C** = J² are the three **principal invariants**. Incompressible materials add the constraint J = 1 (I3 = 1), reducing W to W(I1, I2) with pressure determined by equilibrium rather than constitutively — the finite-strain version of §5.1's Lagrange multiplier. (Level A; src: [D09-B58], [D09-B64], [D09-B41].)

**The classical models.** (i) **Neo-Hookean**: W = (μ/2)(I1 − 3) for incompressible materials — the simplest finite-strain rubber model, μ the small-strain shear modulus; compressible forms add a volumetric penalty (K/2)(J − 1)². (ii) **Mooney–Rivlin**: W = C1(I1 − 3) + C2(I2 − 3) — adds the second invariant, fitting moderate strains better; reduces to Neo-Hookean when C2 = 0. (iii) **Ogden**: W = Σ_p (μ_p/α_p)(λ̄₁^α_p + λ̄₂^α_p + λ̄₃^α_p − 3) on the deviatoric principal stretches λ̄_i = J^{−1/3}λ_i — a stretch-based model that fits uniaxial and biaxial data over the widest range. (iv) **Gent**: W = −(μ I_m/2) ln(1 − (I1 − 3)/I_m) — adds a limiting chain extensibility I_m that captures strain-stiffening as polymer chains approach full extension. Each is a *model*, not a law: they are chosen by fitting experimental stress–stretch curves, and their domain of validity is the range of the fit. (Level B for model forms and fitting practice; Level A for the invariant framework, src: [D09-B58], [D09-B64], [D09-B65].)

**Figure 9 (description).** Principal-stretch space (λ₁, λ₂, λ₃ axes): the incompressibility surface λ₁λ₂λ₃ = 1 shown as a curved sheet; the uniaxial tension path λ₁ = λ, λ₂ = λ₃ = λ^{−1/2} drawn as a curve on the sheet; Mooney–Rivlin and Ogden strain-energy contours W = const sketched as nested surfaces around the stress-free point (1,1,1); a callout marks the plane-strain and equibiaxial paths and the region beyond which Gent-type models diverge at I1 → I_m + 3.

**Worked example — uniaxial stretch of an incompressible Neo-Hookean rubber (unit audit).** A rubber strip (small-strain shear modulus μ = 0.4 MPa, incompressible Neo-Hookean) is stretched to λ = 2.0 in uniaxial tension; incompressibility gives the lateral stretches λ₂ = λ₃ = λ^{−1/2} = 0.707. With W = (μ/2)(λ₁² + λ₂² + λ₃² − 3) = (μ/2)(4 + 0.5 + 0.5 − 3) = μ, the nominal (engineering) stress — force per unit *reference* area, the quantity a tensile test measures — is P = dW/dλ = μ(λ − λ^{−2}) = 0.4×(2 − 0.25) = 0.7 MPa. Unit check: MPa = N/mm² = N per mm² of original cross-section; on a 10 mm × 2 mm cross-section (A₀ = 20 mm²) the force is F = 0.7 N/mm² × 20 mm² = 14 N. The Cauchy (true) stress is σ₁ = λP = 1.4 MPa — the factor λ between nominal and true stress is the finite-strain correction that linear elasticity misses entirely at λ = 2 (a 100% strain, hopelessly outside |ε| ≪ 1). Compare with linear elasticity at the same *small* stretch λ = 1.01: Neo-Hookean nominal stress ≈ μ(1.01 − 1.01^{−2}) ≈ 0.4×(0.0297) = 0.0119 MPa ≈ μ × engineering strain (0.01) × [1 + O(ε)] — the models agree in the small-strain limit, as they must, since both reduce to σ = 2με with E = 3μ for incompressibility (ν = 0.5). This agreement at small strain and divergence at large strain is the entire reason hyperelasticity exists. (Level A; src: [D09-B58], [D09-B64], [D09-B65].)

## 5.9 The field-equation catalog

The balance laws of §§5.1–5.4 plus a constitutive equation produce a field equation. This section catalogs the principal field equations of continuum mechanics, each stated with its symbols, units, domain of validity, and limiting cases. The pattern is always the same: a balance law + a constitutive insertion.

**(a) The elastostatic (Navier) equation.** For linear elastic material at rest (**a** = 0) with no body force complications:

μ ∇²**u** + (λ + μ) ∇(∇·**u**) + ρ**b** = 0,

obtained by substituting σ_ij = C_ijkl u_k,l into ∂σ_ij/∂x_j + ρb_i = 0. Elliptic PDE; solution is unique up to rigid-body modes once boundary conditions fix them. Symbols: μ, λ Lamé constants (Pa); **u** displacement (m); ρ density (kg/m³); **b** body force per unit mass (m/s²). Validity: small strain, linear elastic, static. Limiting case: ∇·**u** = 0 (incompressibility) gives the Stokes-like pressure-Poisson structure. (Level A; src: [D09-B36], [D09-B53].)

**(b) The elastodynamic equation.** Restoring the acceleration:

ρ ∂²**u**/∂t² = μ ∇²**u** + (λ + μ) ∇(∇·**u**) + ρ**b**,

a hyperbolic system supporting wave propagation at speeds c_L = sqrt((λ + 2μ)/ρ) (pressure/longitudinal) and c_T = sqrt(μ/ρ) (shear/transverse). For steel (λ = 115.4 GPa, μ = 76.9 GPa, ρ = 7850 kg/m³): c_L = sqrt((115.4 + 153.8)×10⁹/7850) = sqrt(2.692×10¹¹/7850) = sqrt(3.429×10⁷) = 5856 m/s ≈ 5.9 km/s; c_T = sqrt(7.69×10¹⁰/7850) = sqrt(9.796×10⁶) = 3130 m/s ≈ 3.1 km/s. Unit check: Pa/(kg/m³) = (kg/(m·s²))/(kg/m³) = m²/s² → sqrt gives m/s ✓. Validity: linear elastic, small strain; the wave speeds are material constants only for homogeneous isotropic media — anisotropy makes them direction-dependent (§7.7, D10 boundary). (Level A; src: [D09-B36], [D09-B53], [D09-B37].)

**(c) The quasi-static limit.** When loading is slow compared to wave transit time (the elastodynamic analogue of the singular perturbation of §4.5), inertia is negligible and (a) applies. The criterion: characteristic loading time ≫ L/c_L for body size L — for a 1 m steel part, L/c_L ≈ 0.17 ms, so "static" means slower than ~kHz. (Level A; src: [D09-B39], [D09-B52].)

**(d) Thermoelastic field equations.** Adding temperature θ as a field with Fourier conduction **q** = −k∇θ and thermal expansion coupling (Duhamel–Neumann stress σ = C:(ε − αθ**I**)) produces a coupled parabolic–elliptic system: momentum (elliptic if quasi-static) + energy equation (parabolic). Previewed for §6.4; statement level here. (Level A; src: [D09-B41], [D09-B36].)

**(e) Viscoelastic and viscoplastic field equations.** Linear viscoelasticity (§7.11) replaces σ = C:ε with a Boltzmann superposition integral σ(t) = ∫ G(t−s) : dε(s)/ds ds — an integro-differential equation equivalent to a system of first-order rate equations via internal variables. Viscoplasticity (§10.4) adds a rate-dependent yield constraint. Both inherit the same balance-law skeleton; only the constitutive closure changes. (Level A as classification; Level B for details, src: [D09-B57], [D09-B56].)

**(f) Plasticity field equations.** Rate-independent plasticity (§7.9–7.10) gives a variational inequality or, in incremental form, a sequence of elastic problems with evolving yield constraints — the elastic field equations hold inside the elastic domain, with flow rules determining the plastic strain increment on the yield surface. The mathematical character changes: the problem becomes history-dependent and non-conservative. (Level A; src: [D09-B56], [D09-B57].)

**The catalog's lesson.** One skeleton — mass, momentum, angular momentum, energy — supports every field equation in the catalog; the constitutive closure determines the PDE type (elliptic/hyperbolic/parabolic/integro-differential/inequality-constrained), the existence of waves, dissipation, and memory. This is the deepest structural fact of continuum mechanics: *the physics of a material is encoded entirely in how it closes the balance laws*. (Level A; src: [D09-B39], [D09-B51].)

## 5.10 The equation index

The table below compresses Part 5 into a reference form. For each equation: the governing statement, key symbols with SI units, domain of validity, and principal limiting cases. This index is the canonical lookup for every balance law and constitutive equation in the treatise; Parts 6–10 add specialized equations and will reference back here.

| # | Equation | Statement (key form) | Symbols & units | Validity | Limiting cases |
|---|----------|---------------------|-----------------|----------|----------------|
| 5.10.1 | Continuity | ∂ρ/∂t + ∇·(ρ**v**) = 0 | ρ kg/m³, v m/s | All continua | Incompressible: ∇·v = 0, ρJ = ρ₀ |
| 5.10.2 | Cauchy momentum | σ_ij,j + ρb_i = ρa_i | σ Pa, b m/s², a m/s² | All continua, non-polar | Static: ∂σ_ij/∂x_j + ρb_i = 0 |
| 5.10.3 | Angular momentum | σ_ij = σ_ji | — | Non-polar media | Violated in Cosserat/micropolar (§10.8) |
| 5.10.4 | Internal energy | ρė = σ:d + ρr − ∇·**q** | e J/kg, q W/m², r W/kg | All continua | Adiabatic: r = q = 0 |
| 5.10.5 | Clausius–Duhem | −ρ(ψ̇ + ηθ̇) + σ:d − (1/θ)q·∇θ ≥ 0 | ψ J/kg, η J/(kg·K), θ K | All materials | Isothermal: D = σ:d − ρψ̇ ≥ 0 |
| 5.10.6 | Frame indifference | W(RF) = W(F); σ̂ = QσQᵀ | Q ∈ SO(3) | All materials | Constitutive dependence only on C, d, objective rates |
| 5.10.7 | Linear elasticity | σ_ij = C_ijkl ε_kl | C Pa, ε dimensionless | Small strain, reversible | Isotropic: C_ijkl = λδδ + μ(δδ+δδ) |
| 5.10.8 | Isotropic constants | E = μ(3λ+2μ)/(λ+μ); ν = λ/2(λ+μ); K = E/3(1−2ν) | all Pa except ν | Isotropic stable | ν→0.5 incompressible; ν<0 auxetic |
| 5.10.9 | Navier (static) | μ∇²u + (λ+μ)∇(∇·u) + ρb = 0 | — | Linear elastic statics | Elliptic; unique mod rigid modes |
| 5.10.10 | Elastodynamic | ρü = μ∇²u + (λ+μ)∇(∇·u) + ρb | — | Linear elastic dynamics | Hyperbolic; c_L, c_T wave speeds |
| 5.10.11 | Hyperelasticity | S = 2∂W/∂C; P = ∂W/∂F | W J/m³ | Conservative elastic | Incompressible: W(I₁,I₂), p Lagrange multiplier |
| 5.10.12 | Yield constraint | f(σ, α) ≤ 0; f = 0 → flow rule | f Pa, α internal vars | Rate-independent plasticity | Elastic domain f < 0; perfectly plastic limit |

Part 5 is now complete: the universal balance laws (mass, momentum, angular momentum, energy), the objectivity constraint, the constitutive taxonomy, and the two canonical constitutive laws (linear, hyperelastic) are established, with the field-equation catalog and index as the reference frame for everything that follows. Part 6 now organizes these ingredients into **theoretical frameworks** — the systematic hierarchy of models, their domains of validity, and their interrelations.

---

# PART 6 (OPENING) — THEORETICAL FRAMEWORKS & MODELS

Part 5 supplied the laws and the constitutive menu; Part 6 asks the organizing question: *which framework applies when?* A framework is more than a constitutive law — it is a complete, self-consistent theoretical structure: assumptions, kinematic measures, stress measures, field equations, boundary conditions, well-posedness results, and known failure modes. The nine subsections of Part 6 (§§6.1–6.9) build the model hierarchy from the simplest admissible theory (small-strain linear elasticity, §6.1) through the finite-strain and anisotropic generalizations (§§6.2–6.3), coupled thermoelasticity (§6.4), inelastic frameworks (§6.5), damage and fracture (§6.6), structural theories of plates and shells (§6.7), micromechanical and homogenized models (§6.8), and finally the synthesis of §6.9: the explicit hierarchy rigid body → linear elastic → finite elastic → elasto-plastic → viscoelastic → damage/fracture, with the criteria for when each member must be abandoned for the next. The through-line is *model selection*: every practical problem in Parts 7–9 is first a question of which framework's assumptions the physics respects.

## 6.1 The small-strain linear elasticity framework

**Statement of the framework.** The small-strain linear elasticity framework comprises: (i) kinematics restricted to infinitesimal strains — |ε| ≪ 1, displacement gradients |∇**u**| ≪ 1, the distinction between material and spatial descriptions collapses, and the Green–Lagrange strain reduces to the symmetric small strain ε_ij = ½(u_i,j + u_j,i) of §3.4; (ii) a linear constitutive law σ = **C**:ε — isotropic (λ, μ) or anisotropic (21 constants); (iii) the balance laws of Part 5 in their linearized static or dynamic forms; (iv) boundary conditions of the essential/natural type. The framework is closed, self-adjoint (for hyperelastic materials), and completely solved — its solutions are the classical results of Parts 7–9. (Level A; src: [D09-B36], [D09-B53], [D09-B39].)

**Domain of validity.** The framework applies when three conditions hold simultaneously: strains remain small enough that the linearized strain measure and linear stress–strain relation are accurate; the material response is reversible (no yielding, damage, or viscous flow); and geometry changes are negligible (the reference and current configurations coincide). For metals the strain limit is roughly |ε| ≲ 0.5–1% before plasticity intervenes — which is *before* geometric nonlinearity matters, making most metal structures linear-elastic until yield. For rubber and soft tissues the strain limit is reached almost immediately (rubber yields hyperelastically at ε ~ 10–100%), so these materials require §6.2's finite-strain framework from the outset. (Level A for the criteria; Level B for the numerical bounds, src: [D09-B53], [D09-B65].)

**Well-posedness and uniqueness.** The static Navier equation of §5.9(a) with coercive (positive-definite) **C** satisfies the hypotheses of the Lax–Milgram theorem in its weak form (§4.10): existence and uniqueness of the displacement field hold up to rigid-body modes, which boundary conditions must constrain. The energy minimum principle — the Dirichlet principle of §4.4 — guarantees that the solution minimizes total potential energy Π = ∫W dV − ∫ρ**b**·**u** dV − ∫**t̄**·**u** dA, making the problem variationally stable and computable by Ritz/Galerkin methods. This well-posedness is what makes linear elasticity the most reliable branch of continuum mechanics: for a given geometry, loads, and material constants, *the* solution exists, is unique, and can be certified. (Level A; src: [D09-B39], [D09-B52].)

**How the framework is used in practice.** The small-strain linear framework is the default engine of Parts 7–9 for a simple reason: it converts every problem into linear algebra and linear PDE theory, for which superposition, Green's functions (§4.8), separation of variables (§4.7), and variational methods (§4.4, §4.10) all apply directly. The engineering workflow it supports — stress analysis, deflection calculation, natural-frequency estimation, buckling load — assumes the framework and only revisits it when a flagged assumption fails: strains approach yield, displacements become comparable to member thickness (geometric nonlinearity), temperatures or rates enter the constitutive response, or the microstructure's scale approaches the component's. The framework also defines the *units conventions* used throughout the treatise: stress in Pa, strain dimensionless, modulus in Pa, and the engineering constants E, ν, G, K that §5.7 reduced from λ, μ — every materials table in Part 13 and every test protocol in Part 8 speaks this language. (Level A; src: [D09-B53], [D09-B37], [D09-B52].)

**What the framework assumes away.** Linear elasticity deliberately neglects: finite rotations and stretches (relevant at large deformation or buckling — §7.13, §10.6); material nonlinearity (plasticity, damage, viscoelasticity — §§6.5–6.6); through-thickness shear deformation in thin members (Kirchhoff plate theory of §6.7 adds this back); microstructure and size effects (§6.8); and coupling to other fields (temperature, moisture, electromagnetism — §6.4). Each neglected effect defines the *failure boundary* of the framework — the point where §6.9's hierarchy mandates upgrading to the next model. Recognizing these boundaries is the working skill: the framework is not "approximate elasticity" but an exact theory of an idealized material in an idealized regime, and its power comes from knowing precisely when the idealization holds. (Level A; src: [D09-B39], [D09-B52].)

**§6.2 preview — the finite-strain hyperelastic framework.** The next subsection opens the finite-strain framework: kinematics on **F** and **C** rather than ε, hyperelasticity on W(**C**) with objectivity enforced through the invariants I1–I3 of §5.8, the existence and polyconvexity results that make finite elasticity mathematically well-posed (Ball's theorem, §10.1 context), and the boundary between this framework and the inelastic theories of §6.5. The transition from §6.1 to §6.2 is the first step up the hierarchy of §6.9: same balance laws, same objectivity, same energy structure — but kinematics and constitutive measures upgraded to handle deformations of order unity.

---

## Bridge statement

Part 5 is complete: the balance laws, objectivity, the constitutive taxonomy, linear elasticity, hyperelasticity, the field-equation catalog, and the equation index now provide the complete Part-5 machinery. Part 6 has opened with the model-hierarchy framing and §6.1's small-strain linear elasticity framework, with §6.2's finite-strain hyperelasticity previewed. The next installment continues Part 6: §6.2 finite-strain framework in full (polyconvexity, Baker–Ericksen, cavitation), §6.3 anisotropic elasticity, §6.4 thermoelasticity, §6.5 plasticity/viscoplasticity frameworks, §6.6 damage & fracture frameworks, §6.7 shell/plate frameworks, §6.8 micromechanical frameworks, and §6.9 the model hierarchy synthesis.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 5 COMPLETE; Part 6 opened (§6.1 complete)
CURRENT CHAPTER:       Ch. 5 (complete), Ch. 6 (partial)
COMPLETED SECTIONS:    Part 5 §§5.4–5.10 (internal energy balance ρė = σ:d +
                       ρr − ∇·q; entropy/Clausius–Duhem/Coleman–Noll
                       dissipation inequality; Helmholtz free energy ψ = e−θη;
                       objectivity & Noll's axioms & material frame
                       indifference; constitutive taxonomy — hyperelastic/
                       Cauchy-elastic/viscous/plastic/viscoplastic/damage;
                       generalized Hooke's law σ = C:ε, 21→2 constants,
                       isotropic λ,μ reduction; hyperelasticity W(C), I1–I3
                       invariants, Neo-Hookean/Mooney–Rivlin/Ogden/Gent;
                       field-equation catalog Navier/elastodynamic/quasi-
                       static/thermoelastic/viscoelastic/plastic; equation
                       index table §5.10);
                       Part 6 preamble + §6.1 (small-strain linear
                       elasticity framework: validity, well-posedness,
                       failure boundaries) + §6.2 preview paragraph
SECTIONS IN PROGRESS:  §6.2 (preview only; full treatment pending)
REMAINING SECTIONS:    Part 6 §§6.2–6.9 (finite-strain hyperelastic
                       framework; anisotropic elasticity; thermoelasticity;
                       plasticity/viscoplasticity frameworks; damage &
                       fracture frameworks; shell/plate frameworks;
                       micromechanical frameworks; model hierarchy);
                       Parts 7–15
APPROXIMATE WORD COUNT: 7,137 this installment; cumulative 31,350 of 75,000
SOURCES CONSULTED:     [D09-B22 context], [D09-B36], [D09-B37], [D09-B39],
                       [D09-B41], [D09-B47 context], [D09-B50], [D09-B51],
                       [D09-B52], [D09-B53], [D09-B56], [D09-B57], [D09-B58],
                       [D09-B61], [D09-B62], [D09-B64], [D09-B65]
EQUATIONS DOCUMENTED:  internal energy balance ρė = σ:d + ρr − ∇·q;
                       Clausius inequality ρθη̇ ≥ −∇·(q/θ) + ρr/θ;
                       Coleman–Noll dissipation −ρ(ψ̇+ηθ̇)+σ:d−(1/θ)q·∇θ ≥ 0;
                       Helmholtz free energy ψ = e − θη;
                       objectivity χ̂ = Qχ + c, σ̂ = QσQᵀ, W(RF) = W(F);
                       generalized Hooke σ_ij = C_ijkl ε_kl;
                       isotropic C_ijkl = λδδ + μ(δδ+δδ);
                       E = μ(3λ+2μ)/(λ+μ), ν = λ/2(λ+μ), K = E/3(1−2ν),
                       G = μ = E/2(1+ν);
                       stability −1 < ν < 0.5;
                       hyperelastic S = 2∂W/∂C, P = ∂W/∂F;
                       invariants I1 = tr C, I2, I3 = J²;
                       Neo-Hookean W = (μ/2)(I1−3) incompressible;
                       Mooney–Rivlin C1(I1−3)+C2(I2−3); Ogden deviatoric-
                       stretch form; Gent I_m limit;
                       uniaxial incompressible nominal stress P = μ(λ−λ⁻²);
                       Navier static μ∇²u+(λ+μ)∇(∇·u)+ρb = 0;
                       elastodynamic ρü = μ∇²u+(λ+μ)∇(∇·u)+ρb;
                       wave speeds c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ)
                       (steel: 5.86 km/s, 3.13 km/s)
IMPORTANT CONCEPTS ESTABLISHED: energy balance as universal skeleton
                       completion; stress power σ:d as work conjugacy;
                       dissipation inequality as constitutive admissibility
                       filter; objectivity restricting dependence to C, d,
                       and objective rates; internal-variable framework;
                       five-family constitutive taxonomy; 21→2 constant
                       reduction by symmetry; hyperelastic invariants and
                       model zoo; field-equation catalog showing one balance
                       skeleton + constitutive closure = field theory;
                       equation index as canonical reference; model
                       hierarchy opening (small-strain framework validity
                       and failure boundaries)
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D07, D08, D10, D16, D17, D27,
                       D28, D37, D38, D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          none — this installment follows the Inst-04 continuity
                       record exactly (Part 5 §§5.4–5.10 complete + Part 6
                       opening §6.1 with §6.2 preview).
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-06.md — Part 6 §§6.2–6.9:
                       §6.2 finite-strain hyperelastic framework (objectivity,
                       polyconvexity, Baker–Ericksen inequalities, cavitation,
                       existence results); §6.3 anisotropic elasticity
                       (symmetry groups, Voigt notation detail, crystal
                       classes); §6.4 thermoelasticity (Duhamel–Neumann,
                       thermal expansion, Gough–Joule effect, statement
                       level); §6.5 incremental vs deformation plasticity &
                       viscoplasticity frameworks (Perzyna); §6.6 damage &
                       fracture frameworks (energy release, cohesive zone,
                       phase-field preview); §6.7 plate/shell frameworks
                       (Kirchhoff–Love, Reissner–Mindlin, von Kármán);
                       §6.8 micromechanical frameworks (Eshelby,
                       self-consistent, homogenization, laminate theory);
                       §6.9 model hierarchy synthesis (rigid → linear →
                       finite → elasto-plastic → viscoelastic → damage/
                       fracture). Then open Part 7 per TOC allocation ~9,000
                       words.
```
