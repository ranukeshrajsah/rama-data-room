---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-06.md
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
actual_word_count: "9,368 (this installment, per wc -w; cumulative 40,718)"
completion_status: "IN PROGRESS — Installment 6 (Part 6 complete; Part 7 opened)"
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
ACTUAL WORD COUNT:      9,368 (this installment, per wc -w; cumulative 40,718)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (Part 6 complete; Part 7 opened)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Tensor algebra and index notation (D03); multivariable
                        calculus; ordinary and partial differential equations;
                        thermodynamics at the level of the first and second laws
                        (D06, used as stated tools per boundary rulings)
PRIMARY SUBJECTS:       Finite-strain hyperelastic framework (polyconvexity,
                        Baker–Ericksen inequalities, cavitation), anisotropic
                        elasticity (symmetry groups, Voigt notation, crystal
                        classes), thermoelasticity (Duhamel–Neumann, Gough–Joule),
                        incremental vs deformation plasticity, Perzyna
                        viscoplasticity, damage & fracture frameworks, cohesive
                        zone models, phase-field fracture preview, plate/shell
                        frameworks (Kirchhoff–Love, Reissner–Mindlin,
                        von Kármán), micromechanical frameworks (Eshelby,
                        homogenization, laminate theory), model hierarchy
                        synthesis; Part 7 opening — uniaxial tension,
                        torsion of shafts
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D07,
                        PHYS-D08, PHYS-D10, PHYS-D16, PHYS-D17, PHYS-D27,
                        PHYS-D28, PHYS-D37, PHYS-D38, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor calculus; principal stretches and invariants;
                        convex analysis (statement level); energy methods;
                        eigenvalue problems for plate equations
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Truesdell & Noll; Gurtin, Fried & Anand; Holzapfel;
                        Ogden; Landau–Lifshitz; Eshelby 1957; Francfort–Marigo;
                        Koiter; Perzyna; Saint-Venant; Prandtl; Timoshenko
SECONDARY SOURCES:      Sadd; Malvern; Bower; Reddy; Lai–Rubin–Krempl; Maugin;
                        Kachanov; Lubliner; Dieter; Hosford & Caddell; Bigoni;
                        Nemat-Nasser & Hori; Timoshenko & Woinowsky-Krieger;
                        Johnson; Treloar; solidmechanics.org
KNOWN LIMITATIONS:      Installments 7–9 pending; Part 6 complete; Part 7 opened
                        (preliminary sections); Parts 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-07.md (Part 7 continuation — §7.3 beam
                        bending onward through §7.15 or per TOC re-allocation)
```

**Installment:** 06 · **Parts covered:** Part 6 §§6.2–6.9 (complete — Part 6 finished), Part 7 opening (preamble + §7.1 + §7.2) · **Evidence classification:** Level A–E tagged inline; source classes per S2.

## Contents of this installment

- Part 6 (complete): §6.2 finite-strain hyperelastic framework · §6.3 anisotropic elasticity framework · §6.4 thermoelasticity framework · §6.5 incremental vs deformation plasticity & viscoplasticity · §6.6 damage & fracture frameworks · §6.7 plate/shell frameworks · §6.8 micromechanical frameworks · §6.9 model hierarchy synthesis
- Part 7 (opened): preamble on phenomena organization · §7.1 uniaxial tension/compression · §7.2 torsion of shafts

---

# PART 6 (COMPLETE) — THEORETICAL FRAMEWORKS & MODELS (§§6.2–6.9)

Section 6.1 established the baseline framework — small-strain linear elasticity — and its failure boundaries. The remaining eight subsections of Part 6 systematically upgrade one assumption at a time: finite kinematics (§6.2), material symmetry (§6.3), thermal coupling (§6.4), irreversibility and rate dependence (§6.5), stiffness degradation and discontinuity (§6.6), dimensional reduction for thin structures (§6.7), and length-scale bridging (§6.8). Section 6.9 then synthesizes the result into the explicit model hierarchy that governs every problem in Parts 7–9: a decision procedure, not merely a list. The organizing principle throughout is *which assumption of §6.1 is being relaxed, and what mathematical machinery the relaxation demands*.

## 6.2 The finite-strain hyperelastic framework

**Statement of the framework.** The finite-strain hyperelastic framework retains the balance laws and objectivity of Part 5 but replaces the small-strain kinematics with the full deformation gradient **F** = ∂**x**/∂**X** and replaces the linear constitutive law with a strain-energy function W(**C**) of the right Cauchy–Green tensor **C** = **F**ᵀ**F**, giving the first Piola–Kirchhoff stress **P** = ∂W/∂**F** and the second Piola–Kirchhoff stress **S** = 2∂W/∂**C**, with Cauchy stress recovered by σ = J⁻¹ **F** **P**ᵀ = J⁻¹ **F** **S** **F**ᵀ (J = det **F**). The framework handles deformations of order unity — rubber stretching to λ ≈ 4 or more, soft-tissue inflation, metal forming — where ε = ½(FᵀF − **I**) is no longer small and the linearized measures of §6.1 are invalid. (Level A; src: [D09-B39], [D09-B41], [D09-B58], [D09-B64].)

**Why objectivity forces the energy formulation.** §5.5 established that **F** itself is not objective — it acquires a left factor **Q** under superposed rotation — while **C** = **F**ᵀ**F** is invariant. A hyperelastic law written as W(**C**) is therefore automatically objective; this is not a convenience but the *reason* the invariant-based models of §5.8 (Neo-Hookean, Mooney–Rivlin, Ogden) take the forms they do. The second Piola stress **S** is the work-conjugate partner of **Ċ**/2, and the dissipation inequality of §5.4 reduces for isothermal hyperelasticity to the statement that W is a state function with nonnegative elastic modulus — the material stores and returns energy exactly, with zero dissipation in a closed loading cycle. (Level A; src: [D09-B39], [D09-B51], [D09-B41].)

**Polyconvexity and the existence theorems.** The central mathematical result of modern finite elasticity is Ball's 1976–77 theorem: if W(**F**) is **polyconvex** — expressible as a convex function of **F**, det **F**, and the cofactor matrix cof **F** — and satisfies appropriate coercivity and growth conditions, then the equilibrium problem of minimizing total potential energy admits a minimizer (existence of weak solutions). Polyconvexity is strictly weaker than convexity in **F** (which would forbid any compression, since W convex in **F** cannot represent realistic rubber elasticity), yet strong enough to guarantee weak lower semicontinuity of the energy functional and hence existence. Every standard rubber model — Neo-Hookean, Mooney–Rivlin, Ogden with positive exponents — is polyconvex; models violating it can exhibit *cavitation* artifacts or non-existence in the mathematical sense. This is the precise sense in which finite elasticity is "well-posed": not that every conceivable W works, but that the admissible class is sharply characterized. (Level A for the theorem and its hypotheses; Level B for model-by-model verification, src: [D09-B41], [D09-B49], [D09-B39].)

**The Baker–Ericksen inequalities.** A second admissibility filter comes from physics rather than analysis: the **Baker–Ericksen inequalities** require that a material element elongate more in the direction of greater principal stress than in the direction of lesser principal stress — greater tension produces greater stretch. Formally, for principal stresses σ_i and principal stretches λ_i ordered oppositely, (σ_i − σ_j)(λ_i − λ_j) > 0 for i ≠ j. The inequalities rule out materials that would elongate more under compression than tension in a principal direction — a small but real constraint that some phenomenological strain-energy forms violate at extreme deformation. Together with polyconvexity, they delimit the class of "physically reasonable" hyperelastic models; Holzapfel's monograph tabulates which standard models satisfy which inequalities. (Level A; src: [D09-B41], [D09-B49], [D09-B58].)

**Cavitation and its interpretation.** A celebrated phenomenon within the framework: for certain stored-energy functions — notably the classical **harmonic-material** model of John (1955) and related forms — a body under sufficient radial tension at its boundary can develop a *cavity at the center*: the material pulls away from the origin, creating a void in a body that was initially solid everywhere. Whether cavitation is a genuine physical prediction or a constitutive artifact has been debated since Ball's analysis; the modern view is that it is a legitimate solution of the equations for certain W, and whether real materials cavitate depends on whether their actual strain-energy function belongs to the cavitating class — a question resolved experimentally by observing whether the predicted critical load matches. The lesson for modelers: finite elasticity admits solution branches with no small-strain analogue, and the existence theorems guarantee *some* minimizer exists, not that it is unique or physically realized. (Level A for the mathematics; Level C for the physical interpretation in specific materials, src: [D09-B41], [D09-B49], [D09-B64].)

**Worked example — Neo-Hookean uniaxial stretch with unit audit.** For an incompressible Neo-Hookean material (§5.8), the nominal (engineering) stress in uniaxial tension is P = μ(λ − λ⁻²), where λ is the stretch ratio and μ the shear modulus. Take a rubber specimen with μ = 0.40 MPa stretched to λ = 2.0: P = 0.40 × (2.0 − 0.25) = 0.40 × 1.75 = 0.70 MPa. Unit check: μ in Pa times dimensionless λ → Pa = N/m² ✓. The true (Cauchy) stress is σ = λP = 1.4 MPa; the strain-energy density W = (μ/2)(λ² + 2λ⁻¹ − 3) = 0.20 × (4.0 + 1.0 − 3.0) = 0.40 MJ/m³ = 400 kJ/m³. Now compare with the small-strain prediction at the same stretch: engineering strain e = λ − 1 = 1.0 (100% strain!) — the linear model σ = Ee would give absurd values and, more importantly, linear elasticity is simply invalid; the finite-strain framework is *mandatory*, not optional, at λ = 2. For a Mooney–Rivlin material the same stretch gives P = 2(C1 + C2/λ)(λ − λ⁻²), showing how the second invariant I2 modifies the response at large stretch — the extra term is why Mooney–Rivlin fits biaxial data better than Neo-Hookean for filled rubbers. (Level A; src: [D09-B58], [D09-B64], [D09-B41].)

**Boundary with inelasticity.** The framework's boundary is precisely §6.5: hyperelasticity describes reversible, path-independent response. If the material yields, damages, or flows viscously, W alone cannot close the problem — internal variables are needed, and the stress is no longer derivable from a single potential evaluated at current **C**. The finite-strain *kinematics* (F, C, J) carry over unchanged into plasticity and viscoelasticity; what changes is the constitutive closure. This reuse of kinematics across frameworks is why **F** and **C** are the universal currency of finite-deformation mechanics. (Level A; src: [D09-B39], [D09-B41].)

## 6.3 The anisotropic elasticity framework

**Statement of the framework.** Anisotropic elasticity retains the small-strain kinematics and linearity of §6.1 but admits the full fourth-order stiffness tensor **C** with up to 21 independent components (§5.7), specialized by the material's symmetry group. The framework covers single crystals (governed by crystallographic point groups — the 32 crystal classes reducing to 11 Laue classes for elasticity), fiber-reinforced and laminated composites (orthotropic or monoclinic), rolled sheet metals (orthotropic with planar isotropy), and biomaterials with collagen fiber architecture (transversely isotropic or general anisotropic). (Level A; src: [D09-B36], [D09-B53], [D09-B79 context — see bibliography note].)

*Bibliography gap note:* the standard crystallographic elasticity reference (e.g., Nye, *Physical Properties of Crystals*, or Musgrave, *Crystal Acoustics*) is not in the current bibliography; crystal-class claims below are stated at the level supported by [D09-B36], [D09-B53], [D09-B76] and flagged Level B pending a dedicated source.

**Voigt notation and the 6×6 representation.** Because stress and strain are symmetric tensors with six independent components, engineering practice compresses them into vectors: σ_i = (σ_11, σ_22, σ_33, σ_23, σ_31, σ_12) and ε_i = (ε_11, ε_22, ε_33, γ_23/1, γ_31/1, γ_12/1) — note the engineering shear strains γ = 2ε appear *unhalved* in the strain vector so that the contraction σ_i ε_i reproduces the work σ:ε exactly (the factor-of-two discipline of §3.11 again). The constitutive law becomes σ_i = C_ij ε_j with C_ij a 6×6 symmetric matrix — symmetric because major symmetry (§5.7) holds for hyperelastic materials. The price of compression is loss of tensor transformation clarity: C_ij does not transform as a tensor under rotation, and rotating an anisotropic stiffness between coordinate systems requires the full Bond transformation (the fourth-order tensor transformation law of §4.1). (Level A; src: [D09-B36], [D09-B53], [D09-B42].)

**Symmetry reduction.** The hierarchy of reductions, with independent constants: triclinic 21 → monoclinic 13 → orthotropic 9 → tetragonal 6–7 → trigonal 6–7 → transversely isotropic 5 (or 6 with the extension convention) → cubic 3 → isotropic 2. The cubic class is the physically important special case: three independent constants C_11, C_12, C_44 with C_11 − C_12 = 2C_44 required for isotropy but not for cubic symmetry — cubic crystals are *elastically anisotropic* even though their lattice looks symmetric, the classic demonstration being that Young's modulus of a cubic crystal varies with direction (for many metals the anisotropy is a few percent; for some crystals, e.g., Zn, it is large). (Level A for the count; Level B for specific crystal values, src: [D09-B36], [D09-B53].)

**Worked example — transversely isotropic stiffness reduction (unit audit).** Consider a unidirectional fiber composite idealized as transversely isotropic, with fiber axis x_1. Its stiffness in Voigt form has five independent constants typically denoted E_1 (axial modulus), E_2 = E_3 (transverse), G_12 = G_13 (axial shear), ν_12 = ν_13, and G_23 (transverse shear) — with the reciprocal relation ν_21 = ν_12 E_2/E_1 coupling them, leaving the count at five. Take representative carbon/epoxy values: E_1 = 150 GPa, E_2 = 10 GPa, ν_12 = 0.30, G_12 = 5 GPa, G_23 = 4 GPa. Under uniaxial stress σ_1 = 100 MPa along the fibers: axial strain ε_1 = σ_1/E_1 = 1.0×10⁸/1.5×10¹¹ = 6.67×10⁻⁴; transverse strain ε_2 = −ν_12 ε_1 = −2.0×10⁻⁴; check: Poisson contraction transverse = 0.30 × 6.67×10⁻⁴ = 2.0×10⁻⁴ dimensionless ✓. The transverse modulus E_2 = 10 GPa implies the *same* transverse stress σ_2 = 100 MPa would produce ε_2 = 0.01 — fifteen times the axial strain — illustrating the extreme directional asymmetry that makes anisotropic analysis mandatory for composites: a model assuming isotropy with E = 150 GPa would underpredict transverse compliance by a factor of 15. (Level B for the material values — representative textbook figures; Level A for the relations, src: [D09-B47], [D09-B42], [D09-B36].)

**Where the framework matters in practice.** Anisotropy is not exotic: rolled steel plate, injection-molded polymers, 3D-printed parts (layered anisotropy), bone and tendon (collagen alignment), and all fiber composites require it. The engineering consequence is directional: allowable stress, stiffness, wave speeds (§7.7), and thermal expansion (§6.4) all become tensors with preferred directions. The framework also feeds §6.8: the Eshelby inclusion problem — the workhorse of micromechanics — is only tractable in closed form because the *anisotropic* Green's function retains enough structure; for general anisotropy the Eshelby tensor must be computed numerically. (Level A; src: [D09-B48], [D09-B47], [D09-B53].)

## 6.4 The thermoelasticity framework

**Statement of the framework.** Thermoelasticity couples the mechanical field equations to heat conduction and thermal expansion. The constitutive law generalizes §5.7's isotropic law to

σ_ij = λ ε_kk δ_ij + 2μ ε_ij − (3λ + 2μ) α θ δ_ij = 2μ ε_ij + λ ε_kk δ_ij − (3K α) θ δ_ij,

where α is the **coefficient of linear thermal expansion** (K⁻¹, defined by ε^T = αθ for free thermal strain) and θ the temperature change from the stress-free reference. The stress has an explicit temperature term: a body constrained against expansion (ε = 0) develops thermal stress σ = −3Kαθ — compression for heating (θ > 0), tension for cooling. The strain splits additively ε = ε^E + ε^T (mechanical + thermal parts), which is exact for isotropic materials to leading order and the standard approximation generally. (Level A; src: [D09-B36], [D09-B39], [D09-B41].)

**The heat equation coupling.** Energy conservation (§5.4) with the mechanical work term expanded gives a heat-conduction equation forced by mechanical heating: ρ c_v θ̇ = ∇·(k∇θ) + mechanical dissipation sources, where c_v is specific heat and k thermal conductivity. For *adiabatic* (no heat exchange) deformation the temperature changes instead — the **Gough–Joule effect** (thermoelastic effect): stretching a rubber band adiabatically warms it; rapid elastic extension of metals produces measurable temperature changes used in thermoelastic stress analysis (photoelasticity's infrared analogue). The coupling is weak for metals at ordinary rates (α ~ 10⁻⁵ K⁻¹) but dominant for polymers and rubbers (α ~ 10⁻⁴–10⁻³ K⁻¹ and large strains). (Level A for the equations; Level B for typical coefficient values, src: [D09-B36], [D09-B64], [D09-B41].)

**Duhamel–Neumann and the free-energy formulation.** The modern formulation derives thermoelasticity from a free energy ψ(ε, θ): stress σ = ∂ψ/∂ε|_θ and entropy η = −∂ψ/∂θ|_ε — the **Duhamel–Neumann relations**. The Helmholtz free energy of §5.4 thus generates both mechanical and thermal response from one potential, guaranteeing thermodynamic consistency automatically. The stress-free thermal strain αθ follows from requiring σ = 0 when ε = αθ**I**·(1/3 convention per isotropy). This potential-based structure is what makes thermoelasticity the cleanest coupled-field theory in the subject — and why it serves as the template for all multiphysics coupling (poromechanics, electroelasticity, chemoelasticity). (Level A; src: [D09-B39], [D09-B51], [D09-B41].)

**Worked example — constrained thermal stress with unit audit.** A steel bar (E = 200 GPa, ν = 0.30 → K = E/[3(1−2ν)] = 200/(3×0.4) = 166.7 GPa; α = 12×10⁻⁶ K⁻¹) is clamped at both ends so total strain ε = 0, then heated uniformly by ΔT = 80 K. Fully constrained: thermal strain is prevented, mechanical strain ε^E = −αΔT = −9.6×10⁻⁴. The axial stress σ_x = E·ε^E/(1−ν) — careful: for uniaxial constraint with free lateral contraction, σ_x = −E α ΔT/(1−ν) = −(2×10¹¹)(12×10⁻⁶)(80)/(0.70) = −(1.92×10⁵)/0.70 = −2.74×10⁸ Pa = −274 MPa (compressive). Unit check: Pa·K⁻¹·K = Pa ✓. If instead the bar were constrained in *all three directions* (ε_kk = 0 fully), σ_hydrostatic = −3KαΔT = −3(1.667×10¹¹)(12×10⁻⁶)(80) = −4.80×10⁸ Pa = −480 MPa — much larger, because full constraint suppresses the volumetric relaxation that uniaxial clamping permits. This factor K/E ≈ 0.83 difference between constraint types is why boundary conditions matter so much in thermoelastic problems — and why the ΔT = 80 K heating of constrained mild steel (yield ~250 MPa) predicts yielding, a real design failure mode in pipelines and rails (thermal buckling, §7.13 context). (Level A; src: [D09-B36], [D09-B37], [D09-B39].)

**Where the framework sits.** Thermoelasticity is a *coupled but still reversible* framework — it sits between §6.1 (isothermal, mechanical only) and §6.5 (irreversible inelasticity): temperature changes the stress state, but no dissipation or internal variables are needed beyond heat conduction. At high rates or high temperatures it hands off to thermo-viscoelasticity or thermo-plasticity (§6.5, §10.4). Its domain: precision instruments (thermal drift), electronic packaging (thermal mismatch between silicon and substrate — a leading failure mechanism in microelectronics), pipelines, and geophysics (thermoelastic stresses in Earth's interior, → D37). (Level A; src: [D09-B36], [D09-B44 context].)

## 6.5 Incremental vs deformation plasticity; viscoplasticity

**Statement of the framework.** Plasticity breaks reversibility: stress is no longer a function of current strain alone but of the *history* of loading, with a yield surface bounding the elastic domain and flow rules governing plastic strain rate. The framework splits into two formulations distinguished by their kinematics. **Deformation (total-strain) theory** — Reuss 1930 [D09-B25], J2 deformation theory — treats plastic strain as a total quantity derived from the current stress state via a nonlinear elastic-like relation (secant moduli): ε = ε^E(σ) + ε^P(σ), with ε^P a function of the stress invariants alone. It is mathematically simple — a nonlinear elasticity problem — but path-independent, and therefore exact only for proportional (radial) loading. **Incremental (flow) theory** — the Prandtl–Reuss–Hill framework — decomposes strain rate ε̇ = ε̇^E + ε̇^P with ε̇^P = λ̇ ∂f/∂σ (associated flow rule, normality to yield function f), a consistency condition f(σ, α) = 0 determining λ̇, and hardening laws for the internal variables α (isotropic: yield surface expands; kinematic: surface translates — the Bauschinger effect). Incremental theory is the exact classical framework for arbitrary loading paths; deformation theory is its proportional-loading special case. Hill's 1934 uniqueness theorem [D09-B26] guarantees that for a given stress path the strain trajectory is uniquely determined — the stress–strain trajectory correspondence that makes incremental plasticity well-posed. (Level A; src: [D09-B22], [D09-B25], [D09-B26], [D09-B56], [D09-B57].)

**Viscoplasticity: rate-dependent yielding.** Real metals and polymers show rate dependence: yield stress rises with strain rate. The **Perzyna model** (1963, 1966 [D09-B27]) generalizes rate-independent plasticity by making the plastic multiplier depend on the *overstress* — the excess of the yield function above zero:

λ̇ = γ̇ · Φ(f/σ_0),  with Φ(x) = 0 for x ≤ 0 and Φ(x) > 0 for x > 0,

so that below yield f < 0 no plastic flow occurs (recovering rate-independent plasticity as the rate-sensitivity parameter γ̇ → ∞ in the appropriate scaling), while above yield flow proceeds at a rate governed by the overstress magnitude. The framework interpolates continuously between elasticity (slow loading) and viscosity (fast loading), and its thermodynamic admissibility was established by Ziegler's formalism [D09-B28]: the dissipation inequality *requires* the flow rule to be derivable from a convex dissipation potential — normality is not optional. Viscoplasticity is the standard model for high-rate metal forming, impact, and creep (the low-stress limit of the same equations produces Norton's creep law ε̇ ∝ σ^n). (Level A; src: [D09-B27], [D09-B28], [D09-B57], [D09-B56].)

**Thermodynamic structure.** All inelastic frameworks fit the internal-variable template of §5.6: elastic energy stored in σ:ε^E, plastic work σ:ε̇^P dissipated as heat (the Taylor–Quinney factor ~0.9 of plastic work becomes heat — the remainder stored in defect structure), hardening variables carrying dislocation density and backstress. The Clausius–Duhem inequality of §5.4 is what *forces* the normality structure and forbids non-physical hardening (e.g., softening laws that would violate dissipation are constrained to satisfy additional conditions). Kachanov's continuum damage mechanics [D09-B56] extends the same template with a degrading stiffness variable — the boundary to §6.6. (Level A; src: [D09-B39], [D09-B51], [D09-B56], [D09-B57].)

**Worked example — overstress check with unit audit (Perzyna scaling).** For a rate-sensitive metal, the overstress model predicts yield stress σ_y(ε̇) ≈ σ_y^0 [1 + C ln(ε̇/ε̇_0)] (the empirical Johnson–Cook-type rate sensitivity). Take mild steel with σ_y^0 = 250 MPa at reference strain rate ε̇_0 = 10⁻³ s⁻¹ and rate-sensitivity constant C ≈ 0.02 (representative; Level B). At ε̇ = 10³ s⁻¹ (impact/ Hopkinson-bar regime): σ_y = 250 × [1 + 0.02 ln(10³/10⁻³)] = 250 × [1 + 0.02 × ln(10⁶)] = 250 × [1 + 0.02 × 13.82] = 250 × 1.276 = 319 MPa. Unit check: ln of dimensionless ratio is dimensionless; σ_y in MPa ✓. The 28% yield-stress increase from a six-decade rate change is modest compared to polymers (where factors of 2–10 occur, → D38/D10 context) but decisive for armor and crashworthiness design — which is why §8.5's dynamic testing exists. Below ε̇_0 the formula breaks down (rate-independent floor at σ_y^0); the Perzyna framework's value is that it reduces to rate-independent plasticity smoothly rather than requiring a piecewise model. (Level B for the constants; Level A for the scaling structure, src: [D09-B27], [D09-B62], [D09-B56].)

## 6.6 Damage & fracture frameworks

**Statement of the framework.** Damage and fracture frameworks describe stiffness degradation and discontinuity — the third major departure from §6.1's reversibility. Three nested levels exist. (i) **Continuum damage mechanics** (Kachanov, Rabotnov): a scalar or tensor internal variable D (0 ≤ D ≤ 1) degrades stiffness, σ = (1−D) **C**:ε or in energy form W = (1−D)W_0; D evolves with accumulated strain energy or equivalent strain, irreversibly (§5.4's dissipation inequality enforces Ḋ ≥ 0). (ii) **Cohesive zone models**: the crack is replaced by a strip of material obeying a traction–separation law σ(δ) — rising to a peak cohesive strength then softening to zero at a critical separation δ_c; the fracture energy G_c = ∫σ dδ is the area under the law. (iii) **Discrete fracture mechanics**: sharp cracks with singular stress fields, analyzed by energy release rate and stress intensity factors (§7.12, Part 10). The frameworks are linked: cohesive zones regularize the crack-tip singularity that discrete theory predicts, and phase-field fracture (§10.5, preview below) regularizes the cohesive zone into a diffused damage band. (Level A; src: [D09-B45], [D09-B46], [D09-B56], [D09-B32].)

**Energy release and the Griffith argument.** The unifying concept is energy: a crack advances when the elastic energy released exceeds the energy required to create new surface. Griffith's 1921 result (B20 [D09-B20]) gives the critical condition G = G_c where G is the **energy release rate** (J/m²) — the decrease in potential energy per unit crack advance — and G_c = 2γ_s the surface energy (for ideally brittle fracture). Irwin's reformulation in terms of stress intensity factors K_I, K_II, K_III (B21 [D09-B21]) gives G = (κ+1)/(8μ)·(K_I² + K_II²) + K_III²/(2μ) for plane strain, connecting the energy and local-field descriptions. Rice's J-integral (B23 [D09-B23]) generalizes G to nonlinear and elastic-plastic materials — path-independent for elastic bodies, the basis of elastic-plastic fracture mechanics. (Level A; src: [D09-B20], [D09-B21], [D09-B23], [D09-B45], [D09-B46].)

**Phase-field fracture: the variational synthesis.** Francfort–Marigo 1998 (B32 [D09-B32]) recast brittle fracture as a pure energy minimization: minimize Π(u, d) = ∫[g(d)W_0(ε) + (G_c/2c_w)(w(d)/ℓ + ℓ|∇d|²)]dV over displacement u and a scalar damage field d ∈ [0,1], where g(d) degrades stiffness, w(d) is the local dissipation density, ℓ a length scale regularizing the crack to a band of width ~ℓ, and c_w a normalization constant. The Euler–Lagrange equations yield a coupled system: elasticity equations with degraded stiffness plus a screened-Poisson equation for d — fracture emerges as an AT1/AT2 damage profile rather than an imposed discontinuity. Γ-convergence results (Bourdin et al.) show the phase-field functional converges to Griffith's sharp-crack energy as ℓ → 0 — the regularization is *controlled*, not ad hoc. Phase-field has become the dominant computational fracture framework because it handles crack nucleation, branching, and complex topology without tracking algorithms — at the cost of the length-scale parameter ℓ requiring calibration. (Level A for the formulation; Level B for the Γ-convergence specifics, src: [D09-B32], [D09-B30 context], [D09-B31].)

**Worked example — Griffith energy balance with unit audit.** A through-thickness crack of length a in a plate of unit thickness under remote stress σ has energy release rate for plane stress G = πσ²a/E (the classic result, derived in §7.12). Take steel (E = 200 GPa, K_Ic ≈ 50 MPa√m → G_c = K_Ic²/E for plane stress = (50×10⁶)²/(2×10¹¹) = 2.5×10¹⁵/2×10¹¹ = 12,500 J/m² = 12.5 kJ/m² — note: for metals this exceeds the ideal surface energy ~1 J/m² by four orders of magnitude, the signature of plastic dissipation at the crack tip). At applied stress σ = 100 MPa: G = π(10⁸)²a/(2×10¹¹) = π×10¹⁶a/2×10¹¹ = 1.571×10⁵·a J/m² (a in meters). Setting G = G_c: a_c = 12,500/1.571×10⁵ = 0.0796 m ≈ 80 mm — a crack shorter than ~8 cm is stable at 100 MPa; beyond it, unstable fracture. Unit check: σ²a/E = Pa²·m/Pa = Pa·m = N/m = J/m² ✓. The Griffith framework thus converts a stress criterion into an *energy* criterion — and its failure to match metals without plasticity corrections (G_c observed ≫ 2γ_s) is precisely what motivated Irwin's K-field and Rice's J-integral extensions. (Level A; src: [D09-B20], [D09-B21], [D09-B23], [D09-B62 context].)

## 6.7 The plate/shell frameworks

**Statement of the framework.** Plates and shells are structures with one dimension (thickness h) much smaller than the other two — the framework reduces the 3D elasticity problem to 2D equations for the mid-surface. Three nested theories exist, in order of kinematic assumption. (i) **Kirchhoff–Love plate theory** (Kirchhoff 1850 [D09-B15], Love's treatise [D09-B16]): normals to the mid-surface remain normal after deformation — zero transverse shear strain — giving the bending equation D∇⁴w = q with flexural rigidity D = Eh³/[12(1−ν²)] for isotropic plates. (ii) **Reissner–Mindlin theory**: normals remain straight but not necessarily normal — transverse shear is included with a shear-correction factor κ ≈ 5/6 — essential for thick plates and sandwich structures where shear deformation dominates. (iii) **von Kármán plate theory**: retains Kirchhoff kinematics but adds the *nonlinear* in-plane stretching term ½(∇w)² to the membrane strain — the mechanism by which large deflections induce membrane tension and geometric stiffening, and by which thin shells buckle (§7.13). Shells add curvature of the reference surface — cylindrical, spherical, general — coupling bending and stretching fundamentally differently from flat plates. (Level A; src: [D09-B15], [D09-B16], [D09-B54], [D09-B53].)

**The Kirchhoff equation and its meaning.** For a thin isotropic plate under transverse load q(x,y): D∇⁴w = q, a fourth-order elliptic equation — note the *biharmonic* operator (the same ∇⁴ as the Airy stress function of §4.6/§7.4 — a deep structural connection: both reflect the two-dimensional elasticity of thin domains). The flexural rigidity D scales as h³, so doubling thickness increases stiffness eightfold — the cubic law that makes thin plates so flexible and why boundary conditions (simply supported vs clamped) matter so much. The stress resultants — bending moments M_x, M_y, M_xy and transverse shear Q_x, Q_y — are stress integrated through thickness; the constitutive relations couple them to curvatures via the plate version of Hooke's law. (Level A; src: [D09-B16], [D09-B54], [D09-B53].)

**Where each theory applies.** Kirchhoff–Love is exact in the limit h/L → 0 for smooth deformations; Reissner–Mindlin is needed when h/L ≳ 1/10 or for sandwich/composite cores where transverse shear modulus is low; von Kármán is needed when deflections w become comparable to h — typically w/h ≳ 1/4 — which for thin structures happens at surprisingly small loads because geometric stiffness (the ∇w-coupling) is destabilizing in compression (buckling) and stiffening in tension. The shell generalization is essential for pressure vessels, aircraft fuselages, domes, and biomechanical structures (heart walls, arteries — → D38): curvature means even pure pressure loading produces membrane stresses that dominate bending by factors of R/h. (Level A for the hierarchy; Level B for the transition thresholds, src: [D09-B54], [D09-B53], [D09-B16].)

**Worked example — plate stiffness scaling with unit audit.** A steel plate h = 2 mm, E = 200 GPa, ν = 0.30: D = Eh³/[12(1−ν²)] = (2×10¹¹)(8×10⁻⁹)/[12(1−0.09)] = 1600/(12×0.91) = 1600/10.92 = 146.5 N·m. Unit check: Pa·m³ = N/m²·m³ = N·m ✓ — D has units of moment (energy), correct for a bending rigidity. A simply supported square plate of side L = 0.5 m under uniform pressure p = 10 kPa has maximum deflection w_max ≈ 0.0443·pL⁴/D = 0.0443×(10⁴)(0.5)⁴/146.5 = 0.0443×10⁴×0.0625/146.5 = 27.7/146.5 = 0.189 m — enormous, 95× the thickness, far beyond Kirchhoff validity (w/h = 94!). The calculation demonstrates the framework's own failure diagnostic: when predicted w/h exceeds ~0.25, von Kármán membrane action must be included — and indeed at w = 0.19 m the membrane tension would dominate completely. The engineer's response is not a better plate equation but a thicker plate or stiffeners — the framework correctly *predicts its own breakdown*. (Level B for the coefficient 0.0443 — standard simply-supported result; Level A for the scaling, src: [D09-B54], [D09-B16].)

## 6.8 The micromechanical frameworks

**Statement of the framework.** Micromechanics bridges the constituent (fiber, particle, grain, void) and continuum scales: given the microstructure's geometry and constituent properties, predict the *effective* homogeneous properties — stiffness, conductivity, failure — and the local fields that drive them. Three levels exist. (i) **Mean-field methods**: Eshelby's equivalent-inclusion result (B17–18 [D09-B17], [D09-B18]) gives the *exact* elastic field inside and around an ellipsoidal inclusion with uniform eigenstrain in an infinite matrix — the foundation of all analytical micromechanics; Mori–Tanaka and self-consistent schemes extend it to interacting inclusions by averaging the Eshelby tensor over orientations and concentrations. (ii) **Computational homogenization**: solve the boundary-value problem on a Representative Volume Element (RVE, §4.9) with periodic boundary conditions and average fields via the Hill–Mandel condition — the numerical workhorse, implemented in FE² and computational homogenization codes. (iii) **Laminate theory**: for layered media (fiber composites, thin films, geological strata), Classical Lamination Theory (CLT) reduces the 3D problem to 2D by assuming plane stress in each ply and integrating through thickness — giving the A-B-D stiffness matrices coupling in-plane and bending response. (Level A; src: [D09-B17], [D09-B18], [D09-B48], [D09-B47], [D09-B43].)

**Eshelby's result and its consequences.** Eshelby showed that for an ellipsoidal inclusion with uniform transformation strain ε* in an infinite isotropic matrix, the *constrained* strain inside the inclusion is uniform: ε^c = **S** ε* where **S** is the Eshelby tensor depending only on inclusion aspect ratio and matrix Poisson ratio — not on inclusion size. The extraordinary consequence: an ellipsoidal inhomogeneity in an infinite body produces an *exterior* field identical to that of a point-force distribution — the disturbance decays and has no simple closed form, but the interior solution is exact and simple. This result explains why spherical voids and particles have uniform internal fields, why cracks (the limiting needle/circular geometry) have the r^(−1/2) singular fields of §7.12, and why the Eshelby tensor is the kernel of every micromechanical estimate — Mori–Tanaka effective stiffness, self-consistent schemes, and the Eshelby–Kröner model of dislocation hardening all derive from it. (Level A; src: [D09-B17], [D09-B18], [D09-B48], [D09-B73 context].)

**Homogenization: from RVE to effective properties.** The Hill–Mandel condition (§4.9) — ⟨σ:ε⟩ = ⟨σ⟩:⟨ε⟩ — states that the volume average of the microscopic work equals the work of the averaged fields; it is the *definition* of a consistent effective medium and the test that validates any homogenization scheme. Two bounding results organize the estimates: the **Voigt bound** (uniform strain — arithmetic mean of stiffnesses) and the **Reuss bound** (uniform stress — harmonic mean of compliances) bracket the true effective properties; for two-phase composites the Hashin–Shtrikman bounds tighten this further. The practical consequence for Part 7–9 problems: effective properties are *not* simple averages — a 50/50 glass/epoxy composite's longitudinal modulus is close to the rule-of-mixtures (Voigt-like along fibers) but its transverse modulus is much closer to Reuss than Voigt, a fact that governs laminate design. (Level A; src: [D09-B48], [D09-B35], [D09-B47].)

**Worked example — rule of mixtures check with unit audit.** A unidirectional carbon-fiber composite: fiber volume fraction V_f = 0.60, fiber modulus E_f = 230 GPa, matrix modulus E_m = 3.5 GPa. Longitudinal modulus (Voigt bound, exact for continuous aligned fibers): E_1 = V_f E_f + (1−V_f)E_m = 0.6×230 + 0.4×3.5 = 138 + 1.4 = 139.4 GPa. Unit check: GPa × dimensionless = GPa ✓. Transverse modulus estimate via inverse rule of mixtures (Reuss bound, appropriate for transverse loading where stress is uniform across phases): 1/E_2 = V_f/E_f + (1−V_f)/E_m = 0.6/230 + 0.4/3.5 = 0.002609 + 0.11429 = 0.11689 GPa⁻¹ → E_2 = 8.55 GPa. The anisotropy ratio E_1/E_2 = 139.4/8.55 = 16.3 — matching the transversely-isotropic example of §6.3 and demonstrating why composite analysis cannot borrow isotropic intuition. For a cross-ply laminate [0/90] the effective in-plane modulus is approximately (E_1+E_2)/2 ≈ 74 GPa — the CLT A-matrix result — showing how layup sequence, not just constituents, determines properties. (Level A for the bounds and CLT structure; Level B for the modulus values as representative, src: [D09-B47], [D09-B48], [D09-B43].)

## 6.9 The model hierarchy synthesis

**The hierarchy as a decision procedure.** Part 6's nine frameworks are not alternatives but a *nested ladder*, each relaxing one assumption of §6.1. The canonical ordering, with the assumption each step relaxes:

- **Rigid body** (D01 boundary): no deformation at all — the limit E → ∞. Fails whenever stress, strain, or deflection is the question.
- **Linear elastic** (§6.1): small strain, reversible, isothermal. Default for metals below yield; fails at large strain, plasticity, damage, or rate/temperature coupling.
- **Finite elastic / hyperelastic** (§6.2): large strain, still reversible. Required for rubber, soft tissue, elastomers; fails when yielding or dissipation appears.
- **Anisotropic elastic** (§6.3): material symmetry — orthogonal to the strain axis, applicable at any scale; combines with each level above (anisotropic hyperelasticity exists).
- **Thermoelastic** (§6.4): temperature coupling; reversible; combines with elastic/finite-elastic/anistropic variants.
- **Elasto-plastic / viscoplastic** (§6.5): irreversibility via internal variables; rate-independent or rate-dependent; required once yield is reached — the *default* for metals in structural and manufacturing problems.
- **Viscoelastic** (§6.5/§7.11): time-dependent reversible + dissipative response; polymers, biological tissue, asphalt.
- **Damage / fracture** (§6.6): stiffness degradation and discontinuity; required when cracks or damage nucleate — the endpoint of most failure analysis.

Each arrow in the ladder is a modeling decision justified by a *physical criterion*, not convenience: strain magnitude vs yield strain, strain rate vs relaxation time, temperature excursion vs α, presence of defects vs Griffith energy, microstructure scale vs component scale (§6.8's RVE criterion: the RVE must be ≪ component but ≫ microstructure — when these conflict, no continuum model is adequate and §12.3's nonlocality questions arise). (Level A for the hierarchy; Level B for the quantitative thresholds, src: [D09-B39], [D09-B52], [D09-B61].)

**Worked example — model selection for a pressurized pipeline (unit audit).** A steel pipeline (E = 200 GPa, ν = 0.3, α = 12×10⁻⁶ K⁻¹, yield 250 MPa) carries oil at 80°C ambient 20°C → ΔT = 60 K, internal pressure giving hoop stress σ_θ = 120 MPa. Check each level: (i) strain: ε ~ σ/E ~ 6×10⁻⁴ — small ✓ linear OK; (ii) thermal stress if fully constrained: σ_T ~ EαΔT/(1−ν) ~ 2×10¹¹×12×10⁻⁶×60/0.7 ~ 206 MPa — *not* negligible vs yield; but a pipeline is free to expand axially (only hoop constraint partial), so the real combined stress σ_θ + σ_thermal,hoop ~ 120 + ~70 ≈ 190 MPa < 250 yield — elasto-**thermo**elastic (§6.4), still below yield; (iii) rate: steady flow → quasi-static OK; (iv) defects: corrosion pits act as stress concentrators (§7.4) — if pit depth a gives K_I = 1.12σ√(πa) exceeding K_Ic ~ 50 MPa√m at a ~ (50e6)²/(1.12²π×190e6²) ≈ 17.7 mm — deep pits fracture before general yield. Conclusion: the correct framework is *linear thermoelasticity with fracture mechanics as a failure check* — a composite of §6.4 + §6.6 applied to §6.1 kinematics. This is the working reality of engineering: the hierarchy is traversed per failure mode, not per component. (Level A for the criteria; Level B for the numbers, src: [D09-B37], [D09-B62], [D09-B21 context].)

**What the hierarchy does not contain.** Notably absent as separate rungs: couple-stress/Cosserat media (§10.8 — needed only when microstructure rotation matters), strain-gradient theories (§10.8 — size effects at micron scale), and fully coupled multiphysics beyond thermoelasticity (poroelasticity, electroelasticity — statement level in §6.4's template). These are Part-10 refinements that sit *between* rungs rather than above them. The hierarchy's deepest claim: every continuum problem in Parts 7–9 is an instance of choosing the lowest rung whose assumptions the physics satisfies — and every phenomenon section that follows can be read as "here is what happens when rung k is the right one." (Level A; src: [D09-B39], [D09-B49], [D09-B51].)

**Figure 9 (description).** A ladder diagram of the model hierarchy: eight horizontal rungs from "Rigid body" at bottom to "Damage/fracture" at top, each labeled with its constitutive framework, the key assumption relaxed relative to the rung below (e.g., "small strain → finite strain", "reversible → irreversible", "isothermal → thermo-coupled", "homogeneous → microstructured"), and a right-hand column listing the diagnostic question that triggers escalation ("does |ε| exceed yield?", "does w/h exceed 0.25?", "does K_I exceed K_Ic?"). Side arrows indicate orthogonal axes: anisotropy (applies at every rung), rate dependence (splits elasto-plastic into rate-independent/viscoplastic), and length scale (micromechanics feeds effective properties upward). A shaded band marks the "Part 7–9 working range": linear elastic through elasto-plastic with fracture checks.

---

# PART 7 (OPENING) — PHYSICAL PHENOMENA & MECHANISMS

Part 7 applies the framework hierarchy of Part 6 to the classical phenomena of solid mechanics — the problems whose solutions constitute the working content of elasticity, plasticity, viscoelasticity, fracture, and structural mechanics. Each subsection treats one phenomenon family: the governing framework, the key analytical results (stress fields, deflections, critical loads), the experimental signatures that validate them, and the failure boundaries where the next framework must take over. The organization follows a practical logic: deformation modes first (§§7.1–7.6 — tension, torsion, bending, plane problems, axisymmetric problems, contact), then dynamics (§§7.7–7.8), then inelastic phenomena (§§7.9–7.11), then failure (§7.12–7.13), then microstructure (§7.14) and biological analogues (§7.15). The phenomena are presented at the level of *established classical results* — the derivations that every engineer memorizes and every researcher extends.

## 7.1 Uniaxial tension and compression

**The stress–strain curve as a framework diagnostic.** Uniaxial tension is the foundational experiment of mechanics: a prismatic specimen gripped in a testing machine is loaded axially while stress σ = F/A_0 (force over *original* cross-section — the engineering stress) and strain ε = ΔL/L_0 are recorded. The resulting curve is not one phenomenon but a sequence of framework transitions made visible: (i) the initial linear region — §6.1's linear elasticity, slope E; (ii) the yield point — §6.5's plasticity threshold; (iii) strain hardening — dislocation accumulation raising the flow stress; (iv) the ultimate tensile strength — §6.6's precursor, where geometric instability (necking) begins; (v) fracture — §6.6's endpoint. The curve is therefore a *phase diagram of the model hierarchy* (§6.9): each segment belongs to a different framework, and reading the curve correctly means identifying which rung of the ladder the material is on at each strain. (Level A; src: [D09-B62], [D09-B37], [D09-B53].)

**Elastic region and the definitions of modulus.** In the linear region σ = Eε exactly, with E the Young's modulus (§5.7). The slope is measured between two strain levels — typically 0.05% and 0.25% strain per ASTM E111 — precisely because real materials deviate microscopically at very low strain (the "toe" of the curve from seating and microplasticity). Poisson's ratio ν = −ε_transverse/ε_axial is measured simultaneously from transverse extensometry; for most metals ν ≈ 0.28–0.33, for rubber ν → 0.5 (incompressibility), for cork ν ≈ 0 (the auxetic-adjacent anomaly that made it useful for bottle stoppers — expanding laterally when compressed axially). Shear modulus G = E/2(1+ν) follows; bulk modulus K = E/3(1−2ν) — for ν → 0.5, K → ∞, the mathematical signature of incompressibility that §5.7 noted requires special handling (Lagrange multiplier or penalty). (Level A for the relations; Level B for typical values, src: [D09-B62], [D09-B36], [D09-B53].)

**Yield and the onset of plasticity.** The proportional limit — where the curve first deviates measurably from linearity — precedes the engineering yield point. For materials with a sharp yield (low-carbon steel shows the Lüders plateau: a region of ~1–4% strain at nearly constant stress where deformation localizes in Lüders bands — visible surface markings propagating along the gauge length), yield is unambiguous. For most materials without a sharp yield, the **0.2% offset yield strength** is the convention: draw a line parallel to the elastic slope offset by ε = 0.002; its intersection with the curve defines σ_y. This is a *convention*, not a material property — the "yield" depends on the chosen offset — a fact that §3.11's terminology catalog warned about and §7.9 develops in full. The physical mechanism is the onset of dislocation slip: below σ_y, dislocations are pinned; above it, they multiply and move, producing permanent strain that does not recover on unloading — the defining signature distinguishing plastic from elastic strain. (Level A; src: [D09-B62], [D09-B56], [D09-B57].)

**Strain hardening and the Considère criterion.** After yield, the stress continues to rise — strain hardening — because dislocation density increases and mutual obstruction (forest hardening) raises the flow stress. The hardening eventually cannot keep pace with the geometric thinning: at the **ultimate tensile strength** (UTS), the specimen begins to neck — deformation localizes in a region that thins faster than it hardens. The condition for necking onset is the **Considère criterion**: dσ_true/dε_true = σ_true, i.e., the true stress equals its own tangent modulus. Derivation: force F = σ_true·A; for uniform deformation, dF = A dσ_true + σ_true dA; with dA/A = −dε_true (volume constancy), dF = 0 gives dσ_true/dε_true = σ_true. At this point the hardening rate exactly balances the area reduction — beyond it, any local thinning reduces load-carrying capacity faster than hardening compensates, and the neck grows unstably until fracture. The engineering stress-strain curve therefore *peaks and declines* after UTS even though the true stress keeps rising — the decline is purely geometric, a distinction §3.11 flagged and §7.9 develops. (Level A; src: [D09-B62], [D09-B56], [D09-B57].)

**Worked example — stress–strain numbers with unit audit.** A low-carbon steel specimen: E = 200 GPa, σ_y = 250 MPa (0.2% offset), UTS = 400 MPa, fracture strain ε_f = 0.18. Elastic strain at yield: ε_y = 250×10⁶/2×10¹¹ = 1.25×10⁻³ = 0.125% — small compared to the plastic strain at fracture (18%), the typical 100:1 ratio for ductile metals. Engineering stress at UTS = 400 MPa corresponds to true stress σ_true = σ_eng(1+e) where e = engineering strain at UTS ≈ 0.10 (typical for this steel): σ_true = 400×1.10 = 440 MPa; true strain ε_true = ln(1+e) = ln(1.10) = 0.0953. Considère check at UTS: dσ_true/dε_true should equal σ_true = 440 MPa — the hardening modulus at that point. For comparison, the elastic modulus E = 200 GPa = 200,000 MPa — the plastic tangent modulus (~440 MPa) is ~450× smaller than elastic, the quantitative signature of how different the two regimes are. Energy absorption to fracture ≈ area under true stress–true strain curve ≈ σ_avg·ε_f ≈ 300 MPa × 0.18 ≈ 54 MJ/m³ — the toughness that makes steel damage-tolerant, vs. a ceramic's ~0.1 MJ/m³ that makes it brittle. Unit check: MPa = N/mm² = MJ/m³ ✓ (stress × strain = energy/volume). (Level A for the relations; Level B for the representative values, src: [D09-B62], [D09-B56].)

**Compression, bending, and the asymmetry.** Compression testing reveals different behavior: no necking (the specimen bulges — barreling — because friction at the platens constrains the ends), and for brittle materials compression is often *stronger* than tension because cracks close rather than open. The tension/compression asymmetry is a §6.5 plasticity phenomenon (pressure-sensitive yielding — the Drucker–Prager vs von Mises distinction) and a §6.6 fracture phenomenon (crack closure). Bending combines tension and compression on opposite faces — the beam of §7.3 is the superposition — and torsion of §7.2 adds shear. The uniaxial test is thus the *reference state* against which all multiaxial behavior is normalized: yield criteria (§7.9), fracture criteria (§7.12), and the Hill–Mandel condition of §6.8 all reduce to uniaxial calibration. (Level A; src: [D09-B62], [D09-B57], [D09-B37].)

## 7.2 Torsion of shafts

**Circular shafts: the elementary solution.** For a prismatic circular shaft of radius R under torque T, the stress state is pure shear: τ(r) = T r/J with J = πR⁴/2 the polar second moment of area, maximum at the surface τ_max = 2T/(πR³). The shear strain γ(r) = τ/G = Tr/(GJ), so the angle of twist per unit length is θ̇ = T/(GJ) — uniform across the section because γ/r = T/(GJ) is constant. The derivation uses only two facts: (i) the shear stress on a cylindrical surface must be τ = T·r/J by equilibrium (the torque T = ∫τ·r dA = ∫(Tr/J)r·2πr dr = T); (ii) the shear stress τ_zθ(r) is the only nonzero component (by symmetry and the traction-free lateral surface). Total twist angle for length L: φ = TL/(GJ). This is the simplest exact solution in elasticity — and the reason circular shafts are used everywhere torque is transmitted. (Level A; src: [D09-B53], [D09-B37], [D09-B14].)

**Worked example — shaft sizing with unit audit.** A steel shaft (G = 76.9 GPa) must transmit T = 2.0 kN·m over L = 1.5 m with allowable shear stress τ_allow = 60 MPa and twist limit φ/L ≤ 0.5°/m = 0.00873 rad/m. Strength: required J = T·R/τ_allow·(2/?) — do it directly: τ_max = 2T/(πR³) ≤ 60×10⁶ → R³ ≥ 2(2000)/(π·60×10⁶) = 4000/1.885×10⁸ = 2.12×10⁻⁵ m³ → R ≥ 0.0277 m → D ≥ 55.4 mm. Stiffness: φ/L = T/(GJ) ≤ 0.00873 → J ≥ T/(G·0.00873) = 2000/(7.69×10¹⁰×0.00873) = 2000/6.71×10⁸ = 2.98×10⁻⁶ m⁴ → R⁴ ≥ 2J/π = 1.90×10⁻⁶ → R ≥ 0.0371 m → D ≥ 74.2 mm. Stiffness governs: choose D = 75 mm (R = 0.0375 m, J = πR⁴/2 = π(1.98×10⁻⁶)/2 = 3.11×10⁻⁶ m⁴). Check: τ_max = 2(2000)/(π·0.0375³) = 4000/(π·5.27×10⁻⁵) = 4000/1.656×10⁻⁴ = 2.42×10⁷ Pa = 24.2 MPa < 60 ✓; φ/L = 2000/(7.69×10¹⁰·3.11×10⁻⁶) = 2000/2.39×10⁵ = 8.37×10⁻³ rad/m = 0.48°/m < 0.5°/m ✓ — both satisfied, stiffness the binding constraint. Unit check: T/(GJ) = N·m/(Pa·m⁴) = N·m/(N/m²·m⁴) = 1/m — wait: Pa·m⁴ = N·m², so T/(GJ) = N·m/(N·m²) = 1/m? That gives twist per *length*... φ/L = T/(GJ) has units (N·m)/(N·m²·m) — let me redo: GJ has units Pa·m⁴ = N/m²·m⁴ = N·m². T/(GJ) = N·m/N·m² = 1/m — but φ/L should be rad/m = 1/m ✓ (radians dimensionless). Correct. (Level A; src: [D09-B53], [D09-B37].)

**Non-circular sections and Saint-Venant torsion.** For non-circular cross-sections the stress state is no longer pure shear — warping occurs: cross-sections do not remain plane, and the stress field requires the **Prandtl stress function** φ satisfying ∇²φ = −2Gθ̇ in the cross-section with φ = 0 on the boundary, giving τ_xz = ∂φ/∂y, τ_yz = −∂φ/∂x. For thin-walled *open* sections (I-beams, channels, angles), the stress concentrates in the thin webs and flanges where the "narrow rectangle" approximation gives τ ≈ Gθ̇·t (t = local thickness) — maximum at the middle of each thin element's thickness, zero at free edges. The **torsion constant J** for an open thin-walled section is J ≈ Σ(b_i t_i³)/3 summed over rectangular elements — drastically smaller than the polar moment I_p for the same area, which is why I-beams twist easily despite their bending efficiency. Saint-Venant's 1855 memoir [D09-B14] established this entire framework — the semi-inverse method that guesses part of the stress field and solves for the rest — which remains the template for all of Part 7's solutions. (Level A; src: [D09-B14], [D09-B53], [D09-B24].)

**Worked example — thin-walled open section with unit audit.** An I-beam approximated as three rectangles: two flanges 100 mm × 10 mm and one web 180 mm × 8 mm (dimensions b × t). J ≈ Σbt³/3 = [2×(0.100)(0.010)³ + (0.180)(0.008)³]/3 = [2×0.100×1.0×10⁻⁶ + 0.180×5.12×10⁻⁷]/3 = [2.0×10⁻⁷ + 9.22×10⁻⁸]/3 = 2.92×10⁻⁷/3 = 9.74×10⁻⁸ m⁴. Compare with polar moment I_p ≈ I_x + I_y ≈ 2×(0.1·0.01³/12 + 0.09·0.1³·0.01...) — order 10⁻⁵ m⁴: J/I_p ≈ 0.01 — the torsion constant is ~1% of the polar moment, the classic result that open sections are ~100× more flexible in torsion than their bending stiffness suggests. For the same T = 2 kN·m and G = 76.9 GPa: φ/L = T/(GJ) = 2000/(7.69×10¹⁰×9.74×10⁻⁸) = 2000/7490 = 0.267 rad/m = 15.3°/m — thirty times the solid shaft's twist per unit torque. Unit check: T/(GJ) = (N·m)/(Pa·m⁴) = (N·m)/(N·m²) = 1/m ✓. This is why I-beams need torsional bracing in real structures — a §7.3/§7.13 coupling between bending and torsion that the elementary circular-shaft formula completely misses. (Level A for the formulas; Level B for the section idealization, src: [D09-B14], [D09-B53], [D09-B24].)

**Thin-walled closed sections and Bredt's formula.** For closed thin-walled tubes (hollow shafts, box girders), the shear flow q = T/(2A_m) is *uniform* around the section (A_m = enclosed area), giving τ = q/t and twist φ/L = T/(4A_m²G)·∮ds/t — the Bredt–Batho formula. The contrast with open sections is stark: a thin-walled tube has J_eff = 4A_m²/∮(ds/t) which for a circular tube of radius R and thickness t gives J_eff ≈ 2πR³t — vastly larger than the open-section result for the same material area, because the closed section carries shear as a *circulating flow* rather than a through-thickness gradient. This is the reason hollow shafts and box beams dominate torque transmission: the same mass carries ~10–100× the torque. The transition open↔closed as the key design variable is a §6.9 hierarchy lesson — same framework (§7.2), different geometry, orders-of-magnitude different response. (Level A; src: [D09-B14], [D09-B53].)

**Figure 10 (description).** A two-panel torsion schematic. Panel A: circular shaft cross-section showing the linear shear-stress distribution τ(r) = Tr/J — zero at center, maximum τ_max = 2T/πR³ at the rim — with a small element showing pure shear traction on cylindrical surfaces. Panel B: three cross-sections side by side for the same torque: (i) solid circular (stress ∝ r, J = πR⁴/2); (ii) thin-walled open I-section showing shear stress concentrated in flanges/webs with the parabolic through-thickness distribution peaking mid-thickness (Prandtl stress function contours); (iii) thin-walled closed tube showing uniform shear flow q circulating around the perimeter with τ = q/t. Below each, the twist-per-unit-torque bar showing the ~100× stiffness contrast between open and closed sections of equal weight.

---

## Bridge statement

Part 6 is now complete: all nine frameworks (§§6.1–6.9) are established, from small-strain linear elasticity through finite-strain hyperelasticity, anisotropy, thermoelasticity, plasticity/viscoplasticity, damage/fracture, plate/shell theory, micromechanics, and the synthesizing model hierarchy. Part 7 has opened with the phenomena organization and two foundational solutions — §7.1 uniaxial tension/compression (the stress–strain curve as a framework phase diagram, Considère necking criterion) and §7.2 torsion (circular shaft exact solution, Saint-Venant torsion for open sections, Bredt's formula for closed sections). The next installment continues Part 7: §7.3 beam bending (Euler–Bernoulli, Timoshenko), §7.4 plane problems (Airy stress function, Flamant, Kirsch hole), §7.5 axisymmetric problems (Lamé cylinder), and §7.6 contact mechanics (Hertz theory) — completing Part 7a.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 6 COMPLETE; Part 7 opened (§7.1–7.2 complete)
CURRENT CHAPTER:       Ch. 6 (complete), Ch. 7 (partial)
COMPLETED SECTIONS:    Part 6 §§6.2–6.9 — finite-strain hyperelastic
                       framework (objectivity via C-invariants,
                       polyconvexity/Ball existence, Baker–Ericksen
                       inequalities, cavitation, Neo-Hookean worked
                       example); anisotropic elasticity (Voigt 6×6,
                       21→2 symmetry reduction, transversely-isotropic
                       worked example, bibliography gap noted for
                       Nye/Musgrave crystallographic elasticity);
                       thermoelasticity (Duhamel–Neumann, thermal
                       stress σ = −3Kαθ, Gough–Joule effect, worked
                       constrained-bar example); plasticity frameworks
                       (incremental Prandtl–Reuss–Hill vs Reuss
                       deformation theory, Hill 1934 uniqueness,
                       Perzyna overstress viscoplasticity, Norton creep
                       limit); damage & fracture (Kachanov damage
                       variable, cohesive zone, Griffith G = πσ²a/E,
                       Irwin K-field, Rice J-integral, Francfort–Marigo
                       phase-field with Γ-convergence); plate/shell
                       frameworks (Kirchhoff–Love D = Eh³/12(1−ν²),
                       Reissner–Mindlin shear correction, von Kármán
                       geometric nonlinearity, worked plate example
                       showing w/h failure diagnostic); micromechanics
                       (Eshelby tensor, Mori–Tanaka, Hill–Mandel,
                       Voigt/Reuss bounds, CLT A-B-D matrices, worked
                       carbon/epoxy example); model hierarchy synthesis
                       (8-rung decision ladder + Figure 9);
                       Part 7 preamble + §7.1 (uniaxial tension:
                       stress–strain curve as framework phase diagram,
                       0.2% offset yield, Lüders plateau, Considère
                       criterion dσ/dε = σ, necking, tension/compression
                       asymmetry) + §7.2 (torsion: τ = Tr/J circular
                       shaft, worked shaft-sizing example, Prandtl
                       stress function, thin-walled open J ≈ Σbt³/3,
                       Bredt closed-section formula, worked I-beam
                       example);
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.3–7.15 (beam bending, plane problems,
                       axisymmetric, contact, elastodynamic waves,
                       resonance/vibration, plasticity phenomena,
                       slip-line fields, viscoelasticity, fracture
                       phenomena, plate/shell phenomena, micromechanical
                       phenomena, biomechanics-adjacent); Part 8
                       (experiments, ~5,250 w); Parts 9–15
APPROXIMATE WORD COUNT: 9,368 this installment; cumulative 40,718 of 75,000
SOURCES CONSULTED:     [D09-B14], [D09-B15], [D09-B16], [D09-B17],
                       [D09-B18], [D09-B20], [D09-B21], [D09-B22],
                       [D09-B23], [D09-B24], [D09-B25], [D09-B26],
                       [D09-B27], [D09-B28], [D09-B30], [D09-B31],
                       [D09-B32], [D09-B35], [D09-B36], [D09-B37],
                       [D09-B39], [D09-B41], [D09-B42], [D09-B43],
                       [D09-B44 context], [D09-B45], [D09-B46],
                       [D09-B47], [D09-B48], [D09-B49], [D09-B51],
                       [D09-B52], [D09-B53], [D09-B54], [D09-B56],
                       [D09-B57], [D09-B58], [D09-B61], [D09-B62],
                       [D09-B64], [D09-B65 context], [D09-B73],
                       [D09-B76], [D09-B79 context]
EQUATIONS DOCUMENTED:  finite hyperelastic P = ∂W/∂F, S = 2∂W/∂C,
                       σ = J⁻¹FSFᵀ; polyconvexity condition; Baker–Ericksen
                       (σi−σj)(λi−λj) > 0; Neo-Hookean uniaxial P = μ(λ−λ⁻²),
                       true σ = λP; Mooney–Rivlin P = 2(C1+C2/λ)(λ−λ⁻²);
                       Voigt σi = Cijεj 6×6 symmetric; orthotropic 9,
                       TI 5 constants; thermoelastic σ = 2με + λε_kk I −
                       3KαθI; thermal stress σ = −3Kαθ; Duhamel–Neumann
                       σ = ∂ψ/∂ε, η = −∂ψ/∂θ; Perzyna λ̇ = γ̇Φ(f/σ0);
                       Johnson–Cook-type rate sensitivity σy = σy0[1+C ln(ε̇/ε̇0)];
                       Norton creep ε̇ ∝ σⁿ; cohesive zone Gc = ∫σdδ;
                       Griffith G = πσ²a/E plane stress; Irwin G–K relation
                       G = (κ+1)(K_I²+K_II²)/8μ + K_III²/2μ;
                       phase-field Π(u,d) = ∫[g(d)W0 + (Gc/2cw)(w(d)/ℓ+ℓ|∇d|²)]dV;
                       Kirchhoff plate D∇⁴w = q, D = Eh³/12(1−ν²);
                       Eshelby εc = Sε* uniform in ellipsoid; Hill–Mandel
                       ⟨σ:ε⟩ = ⟨σ⟩:⟨ε⟩; Voigt/Reuss bounds; CLT A-B-D;
                       uniaxial σ = Eε, G = E/2(1+ν), K = E/3(1−2ν);
                       0.2% offset yield; Considère dσt/dεt = σt;
                       necking condition; engineering vs true stress σt = σe(1+e);
                       circular torsion τ = Tr/J, J = πR⁴/2, φ = TL/GJ;
                       Prandtl stress function ∇²φ = −2Gθ̇;
                       open thin-wall J ≈ Σbiti³/3; Bredt q = T/2Am
IMPORTANT CONCEPTS ESTABLISHED: finite-strain framework objectivity
                       enforced by C-invariants; polyconvexity as the
                       existence-class boundary; Baker–Ericksen physical
                       admissibility; cavitation as legitimate solution
                       branch; Voigt compression preserving work conjugacy;
                       crystal-class → Laue-class reduction to 2 constants;
                       additive strain split ε = εE + εT; thermal stress as
                       constraint problem; incremental vs deformation
                       plasticity distinguished by path dependence;
                       Perzyna overstress as smooth elastic–viscoplastic
                       interpolation; damage variable irreversibility from
                       dissipation inequality; phase-field as Γ-convergent
                       regularization; plate theories as ordered kinematic
                       assumptions; Eshelby tensor as micromechanics kernel;
                       Hill–Mandel as effective-medium definition; model
                       hierarchy as nested assumption-relaxation ladder;
                       stress–strain curve as framework phase diagram;
                       Considère criterion as geometric instability;
                       torsion constant vs polar moment distinction;
                       open vs closed thin-walled torsion ~100× contrast
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D07, D08, D10, D16, D17,
                       D27, D28, D37, D38, D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none — one bibliography gap flagged
                       inline at §6.3 (crystallographic elasticity
                       reference: Nye or Musgrave not in BIBLIOGRAPHY.md;
                       claims stated at Level B pending dedicated source)
DEVIATION NOTE:          none — this installment follows the Inst-05 continuity
                       record exactly (Part 6 §§6.2–6.9 complete + Part 7
                       opened with §7.1–7.2; the Part-7 opening scope was
                       chosen to keep the installment near the ~9,000-word
                       target while completing Part 6 in full).
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-07.md — Part 7
                       continuation: §7.3 beam bending (Euler–Bernoulli
                       theory, stress distribution σ = My/I, deflection
                       equation EI w'''' = q, Timoshenko shear
                       correction); §7.4 plane problems (Airy stress
                       function ∇⁴Φ = 0, Flamant solution for line load,
                       wedge problems, Kirsch hole stress concentration,
                       Inglis crack intro); §7.5 axisymmetric problems
                       (Lamé thick cylinder σ_r, σ_θ, spherical cavity,
                       pressurized shells); §7.6 contact mechanics
                       (Hertz pressure p0 = 3P/2πa², contact radius
                       a³ = 3PR/4E*, pressure distribution, adhesion
                       JKR/DMT preview, rough contact). Then continue
                       Part 7b: §7.7 elastodynamic waves (P/SV/SH,
                       Rayleigh waves, Love waves → D10), §7.8 resonance
                       & vibration (normal modes, quality factor).
```
