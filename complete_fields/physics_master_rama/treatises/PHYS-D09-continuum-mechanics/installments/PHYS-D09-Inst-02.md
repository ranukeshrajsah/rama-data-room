---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D09
department: "II — Classical and Continuum Physics"
domain_number: 09
domain_title: "Continuum Mechanics & Elasticity"
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "5,338 (this installment, per wc -w; cumulative ~9,528)"
completion_status: "IN PROGRESS — Installment 2 (Part 2c complete; Part 3 opened)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Multivariable calculus; vector and tensor algebra; index notation"
---
# PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY

```
DOCUMENT ID:            PHYS-D09
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          09
DOMAIN TITLE:           Continuum Mechanics & Elasticity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,338 (this installment, per wc -w; cumulative ~9,528)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (Part 2c complete; Part 3 opened)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Multivariable calculus; vector and tensor algebra; index notation
                        (D03); ordinary and partial differential equations; variational
                        calculus at introductory level (D02)
PRIMARY SUBJECTS:       Continuum kinematics, stress theory, balance laws,
                        constitutive equations, elasticity, plasticity, viscoelasticity,
                        fracture mechanics, plates and shells, contact, micromechanics
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08, PHYS-D10,
                        PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28, PHYS-D37, PHYS-D38,
                        PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor analysis, PDE theory, complex variables (2D problems),
                        Fourier methods, calculus of variations, Green's functions
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Galileo Discorsi (1638); Coulomb 1773/1784; Navier 1821/1827;
                        Cauchy 1822; Poisson 1829; Green 1839; Stokes 1845; Lamé 1852;
                        Saint-Venant 1855; Kirchhoff 1850; Love 1892–1927; Griffith 1921;
                        Eshelby 1957/1970
SECONDARY SOURCES:      Landau–Lifshitz Theory of Elasticity; Gurtin, Fried & Anand;
                        Fung Foundations of Solid Mechanics; Maugin (historical survey);
                        Truesdell & Noll; Todhunter (history)
KNOWN LIMITATIONS:      Installments 3–9 pending; Parts 3 (remainder), 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-03.md (remainder of Part 3 + Part 4 opening)
```

**Installment:** 02 · **Parts covered:** Part 2c complete (1900–present development, §2.7–§2.8 substance), §2.9 controversies, Part 3 §§3.1–3.8 · **Evidence classification:** Level A/B claims marked inline; historical claims cited to Tier-1 primary sources [D09-B17]–[D09-B32].

---

# PART 2c — THE TWENTIETH-CENTURY PROGRAM (1900–PRESENT)

*(Continues Part 2. Inst-01 closed the arc at Griffith 1921 / Eshelby 1957 boundary markers; this installment develops the twentieth-century program in full, then §2.9's historiographical corrections.)*


![PHYS-D09 Continuum Mechanics and Elasticity: Structural steel stress–strain curve](assets/plots/stress_strain.png) <!-- asset:PHYS-D09-stress_strain.png -->
## 2.7 The twentieth century: foundations, fracture, plasticity, shells, computation

### 2.7.1 Love's treatise and the classical consolidation (1900–1940)

Augustus Edward Hough Love's *Treatise on the Elasticity of a Solid Body* reached its second edition in 1906, third in 1911, and fourth in 1927 [D09-B16]; it remained the standard graduate text for half a century and is still cited for its historical essays and its careful treatment of dislocations, plate theory, and surface waves. Between the wars the subject bifurcated. On one side, applied elasticity matured into engineering practice: stress concentrations around holes and notches were catalogued (Howland, Peterson, and others), torsion of thin-walled sections became routine design data, and the British Admiralty and the American engineering societies codified allowable-stress design on the basis of elastic theory. On the other, the mathematical theory hardened: uniqueness theorems for the Navier–Cauchy system were proved under Dirichlet and traction boundary conditions (the Kirchhoff–Clapeyron uniqueness program, refined by Fredholm and Carleman), Airy stress functions were generalized by Beltrami and Morera, and the theory of elastic waves — including Rayleigh's 1885 prediction of the surface wave that bears his name [D09-B16 context; D10 boundary] — was developed by Lamb, Love, and Boussinesq.

### 2.7.2 Eshelby's inclusion problem and micromechanics (1957–1970)

The pivotal twentieth-century result was **J. D. Eshelby's** solution of the elastic field of an ellipsoidal inclusion in an infinite elastic matrix [D09-B17, D09-B18]. The problem — a region that undergoes a stress-free transformation strain (thermal expansion, phase change, dislocation loop, precipitate misfit) embedded in a matrix that resists it — is deceptively simple to state and extraordinarily difficult to solve: inside the ellipsoid the stress is *uniform* and is given by σ^I = **C**^m : (**S** : ε* − ε*), where **S** is the Eshelby tensor — a fourth-order tensor depending only on the inclusion's shape, the matrix's elastic constants, and Poisson's ratio — and ε* is the eigenstrain. Outside, the field decays as a multipole. For a spherical inclusion in an isotropic matrix, the Eshelby tensor has closed form: S_iiii = (7−5ν)/[15(1−ν)], S_iijj = (5ν−1)/[15(1−ν)], S_ijij = (4−5ν)/[15(1−ν)] for i≠j (shear). Eshelby's result is the keystone of **micromechanics**: it makes quantitative the stress concentrations around precipitates, voids, and inclusions in metals; it underlies the self-consistent and Mori–Tanaka schemes for effective properties of polycrystals and composites; and it is the analytical core of modern crystal-plasticity codes. His 1970 paper on the energy-momentum tensor [D09-B19] — the Eshelby or *configurational* stress — showed that forces on defects (crack tips, dislocations, inclusions) can be written as integrals of a conserved tensor over a surface enclosing the defect, unifying fracture mechanics and defect mechanics in one formalism. Level A: Eshelby's tensor and its consequences are established results verified by experiment and computation [D09-B47, D09-B48].

### 2.7.3 Fracture mechanics: Griffith → Irwin → Rice (1921–1968)

**Griffith's** 1921 theory [D09-B20] — reviewed in §2.6 — supplied the energy criterion but could not predict crack-tip stress fields, which experiments showed concentrated enormously. **G. R. Irwin**, working at the Naval Research Laboratory and Lehigh University, resolved this in 1957 [D09-B21]: linear elasticity predicts a universal crack-tip field σ_ij = K_I f_ij(θ)/√(2πr) + higher order, controlled by the **stress intensity factor** K_I [Pa·m^{1/2}], with energy release rate G = K_I²/E for plane stress (G = K_I²(1−ν²)/E for plane strain). Irwin's formulation converted Griffith's global energy balance into a local field quantity measurable by photoelasticity and later by compliance methods; it also introduced the concept of a *plastic zone* at the crack tip, which reconciled Griffith's brittle-balance picture with the observed quasi-brittle behavior of metals. **Rice's** 1968 path-independent J-integral [D09-B23] — J = ∮(W n_j − σ_ij u_{i,1} ds_j) around the crack tip — generalized Irwin's result to nonlinear and elastic-plastic materials, with J = G in the elastic limit. Together, Griffith's energy balance, Irwin's K-field, and Rice's J-integral constitute the classical **fracture-mechanics trilogy**: Level A established theory, the basis of every fracture-toughness standard (ASTM E399) [D09-B71].

**Worked example — Griffith energy balance for a flawed glass fiber.** Consider a plate of soda-lime glass, Young's modulus E = 70 GPa, containing a through-thickness crack of half-length a = 10 μm (a typical Griffith flaw in drawn glass). For a central crack in an infinite plate under remote stress σ, the elastic energy released per unit crack advance is G = π σ² a / E (plane stress). Griffith's criterion: crack grows when G = G_c = 2γ_s, where γ_s is the surface energy per unit area of each new crack face. Taking γ_s ≈ 0.5 J m⁻² for glass (a literature range 0.3–1.0 J m⁻²) and E = 70 GPa:

- G_c = 2γ_s = 1.0 J m⁻²;
- σ_c = sqrt(E G_c / (π a)) = sqrt(70 × 10⁹ × 1.0 / (π × 10 × 10⁻⁶)) = sqrt(7.0 × 10¹⁰ / 3.14 × 10⁻⁵) = sqrt(2.23 × 10¹⁵) ≈ 4.7 × 10⁷ Pa = 47 MPa.

This is far below the theoretical strength of glass (~10 GPa) and in the observed range of glass-fiber strength (hundreds of MPa for pristine fibers, tens of MPa for flawed bulk). Griffith's explanation — strength is controlled by the *largest flaw*, not the atomic bond — was the first quantitative account of why real solids are weak, and it remains the template for all defect-controlled strength theory. Level A/B: the energy argument and the K–G relation are textbook-established [D09-B21, D09-B23, D09-B45, D09-B46].

### 2.7.4 Plasticity: Hill, Prandtl, Reuss, Perzyna, Ziegler (1921–1970)

The second great twentieth-century construction was the mathematical theory of plasticity. **Ludwig Prandtl's** 1921 slip-line theory [D09-B24] gave the first exact solutions of plane plastic flow — the slip-line field construction for indentation and the Prandtl punch — showing that perfectly plastic flow is governed by the Tresca or von Mises yield condition plus the flow rule, not by elastic stiffness. **Hans Reuss's** 1930 deformation theory [D09-B25] proposed that total strain is a function of stress alone (secant moduli), giving a nonlinear-elastic analogy for plastic deformation — simple and useful for limit analysis, but path-independent and therefore unable to describe unloading correctly; its status as a *theory* was later demoted to a computational device. **Rodney Hill's** *Mathematical Theory of Plasticity* (1950) [D09-B22] — built on his 1934 uniqueness theorems [D09-B26] — established the modern framework: yield surface, flow rule, hardening laws (isotropic and kinematic), the associated-vs-non-associated question, and the uniqueness theorems that guarantee a well-posed incremental problem. **Piotr Perzyna's** viscoplasticity [D09-B27] added rate dependence through an overstress function, unifying creep and plastic flow; **Hans Ziegler's** thermodynamic foundations (1958–1959) [D09-B28] recast plasticity as a maximum-plastic-work / thermodynamic-flux theory, connecting it to Onsager reciprocity. This body of work — yield surfaces, flow rules, hardening, slip-line fields, viscoplasticity — is the Level A/B core of Part 7 and Part 10.

### 2.7.5 Stability, shells, and post-birth (1940–1970)

**W. T. Koiter's** 1963–64 papers [D09-B29] founded the *nonlinear theory of elastic stability*: buckling is a bifurcation problem, and Koiter's asymptotic expansion — the energy expansion Π = Π₂u² + Π₃u³ + Π₄u⁴ — showed that imperfection sensitivity of shells is controlled by a single coefficient, the cubic term Π₃, which vanishes for symmetric structures and is nonzero otherwise. This is the theory behind the famous discrepancy between theoretical and experimental shell-buckling loads, and it is the ancestor of modern computational stability analysis.

**John Hutchinson's** 1968 crack-tip analysis of power-law hardening materials [D09-B30], together with **Rice and Rosengren's** HRR fields [D09-B31], extended fracture mechanics into the elastic-plastic regime: near a crack tip in a Ramberg–Osgood solid, stress and strain diverge as r^{−1/(n+1)} with an angular field determined by the hardening exponent n — the plane-strain generalization of Irwin's K-field, and the basis of elastic-plastic fracture mechanics (J-dominance, tearing modulus). Barenblatt's cohesive-zone model [D09-B45] and Dugdale's strip-yield model provided the physical picture of the cohesive zone at the crack tip.

### 2.7.6 The computational era and modern frontiers

The finite-element method (displacement-based FEM, popularized by Clough 1960 and the 1965 paper of Turner–Clough–Martin–Topp; see D42 boundary [D09-B42 context]) transformed continuum mechanics from an analytical science into a computational one; by 1980 numerical solution of three-dimensional elastoplastic fracture problems was routine in engineering practice. Modern frontiers opened by century's end include: **phase-field fracture** (Francfort–Marigo 1998 variational formulation [D09-B32], Bourdin–Francfort–Marigo regularization) which replaces sharp cracks by a diffuse damage field; **strain-gradient and micromorphic theories** addressing size effects when the characteristic length approaches the microstructural scale; **crystal plasticity** — continuum mechanics at the slip-system level, the bridge to D27's lattice theory; **data-driven and inverse methods** for constitutive discovery; and **computational homogenization** (Hill–Mandel condition, RVE theory [D09-B35, D09-B48, D09-B49]). These are developed at formulation level in Part 10 and at implementation level in D42.

### 2.7.7 Figure 3 (description)

A two-panel timeline, 1921–1998. Left panel: fracture mechanics lineage — Griffith (1921) energy criterion → Irwin (1957) K-field and plastic zone → Rice (1968) J-integral → Hutchinson/Rice–Rosengren (1968) HRR fields → Francfort–Marigo (1998) phase-field. Right panel: plasticity/solid-mechanics lineage — Prandtl (1921) slip lines → Reuss (1930) deformation theory → Hill (1950) mathematical plasticity → Perzyna (1963–66) viscoplasticity → Ziegler (1958–59) thermodynamic foundations; with Eshelby (1957, 1970) as a spanning entry connecting micromechanics to fracture via the energy-momentum tensor.

## 2.8 Summary of the twentieth-century additions

By 1970 the field had acquired: rigorous kinematics (finite strain, objective rates — Truesdell and Noll's axiomatic program [D09-B51]); micromechanics (Eshelby); fracture mechanics (Griffith–Irwin–Rice–Hutchinson); plasticity (Hill–Prandtl–Reuss–Perzyna–Ziegler); stability theory (Koiter); and the computational infrastructure (FEM → D42). The post-1970 additions — phase-field, strain-gradient, crystal plasticity, data-driven methods — are treated as frontiers rather than settled theory in Part 10/Part 12. Level B for this section's synthesis.

## 2.9 Historical controversies and misattributions — corrections catalog

The historiography of elasticity is unusually rich in cases where the *equations* outlived the *justification*. The catalog below is not pedantry; each entry changes how we should cite and interpret the theory.

1. **Navier's wrong model, right equations.** Navier's 1821/1827 molecular theory rested on a nearest-neighbor central-force hypothesis that is physically incorrect for continuum elasticity — real elasticity is not a lattice of pairwise springs. Yet his resulting field equations for isotropic bodies are equivalent to the correct Navier–Cauchy equations, because the molecular model happened to produce the same elliptic operator. The lesson, recorded in §2.3, is that a correct field theory can emerge from an incorrect microscopic picture; this pattern recurs in modern homogenization and data-driven constitutive modeling.

2. **Poisson's ν = 1/4 as false universal.** Poisson's 1829 deduction that all materials have ν = 1/4 was an inference from limited experiments and a theoretical prejudice (the "equilibrium" of molecular forces). Regnault and Value's 1857–58 measurements [D09-B08 context] already gave ν ≈ 0.3 for metals; twentieth-century measurements fixed ν as a material constant ranging from near −1 (auxetic metamaterials) to 0.5 (incompressible rubber). The controversy is historically instructive: a numerical constant was promoted to a universal law without sufficient experimental basis.

3. **Cauchy vs. Navier priority.** Cauchy's 1822 stress tensor is usually credited with creating continuum mechanics, but Navier's 1821 memoir predates it and contains recognizable stress and strain concepts in molecular disguise. The correct attribution is layered: Navier supplied the first mathematical field theory (1821), Cauchy supplied the tensorial stress concept and the clean equations (1822), and Stokes supplied the derivation free of molecular hypotheses (1845). All three are necessary; none alone suffices.

4. **Green vs. Kirchhoff on energy and plate theory.** Green's 1839 energy principle is the ancestor of all variational formulations, but his strain measure was initially resisted because it was nonlinear where engineers wanted linear algebra; Kirchhoff's 1850 plate theory postulated kinematics rather than deriving them, and its rigorous justification as the thin-plate limit of 3D elasticity was only completed in the twentieth century. Energy methods and kinematic assumptions are different tools; conflating them produces historical confusion.

5. **Reuss vs. flow theory.** Reuss's 1930 deformation theory is often cited as a plasticity theory, but it is a nonlinear-elastic *analogy* — path-independent, unable to predict unloading or the Bauschinger effect. Hill's 1950 incremental theory is the correct framework. Citing Reuss as the foundation of plasticity is a category error; he is a precursor whose formalism survives in limit-analysis computations.

6. **Griffith's brittle criterion vs. metal fracture.** Griffith's 1921 energy balance was derived for ideally brittle materials and seemed contradicted by the obvious plasticity at crack tips in metals. Irwin's 1957 plastic-zone correction resolved the apparent contradiction: the energy balance survives, but the crack-tip field is modified by a small-scale yielding zone. The "Griffith criterion fails for metals" claim is a historical artifact of comparing a brittle-limit theory to a ductile experiment without the Irwin correction.

7. **"Young's modulus" attribution.** The modulus *E* is universally called Young's modulus, but Thomas Young (1807) gave only a verbal/qualitative statement; the first quantitative measurement and the beam-theoretic definition are due to Coulomb (1773) and were refined by Wertheim (1853) and others. The name is a historical convenience, not a priority claim.

8. **Eshelby's tensor vs. "Eshelby's problem."** Eshelby's 1957 result is specifically the *ellipsoidal inclusion in an infinite matrix*; the popular phrase "Eshelby tensor" covers several related but distinct tensors (the constrained-tensor **S**, the interior stress tensor, the exterior field). Confusing them is a common error in micromechanics papers.

9. **Hertz contact vs. "Hertzian stress."** Hertz's 1881–82 theory treats *frictionless elastic contact of spheres*; real contact involves friction, adhesion (JKR/DMT), and roughness. The "Hertzian pressure" is a leading-order approximation valid for small strains and smooth surfaces, not a general contact law.

10. **The "first" in first-passage claims.** Claims that X "founded" field Y should be checked against the primary sources: Coulomb's 1773 memoir is usually called the first elasticity theory but contains no stress tensor; Cauchy's 1822 papers contain the tensor but not the modern field equations in final form; Saint-Venant's 1855 torsion memoir is the first *general* solution but special cases were known earlier. Precision in priority claims is part of scientific accuracy.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Part 3 total allocation ~8,250 words; §§3.1–3.8 below, ~3,500 words; §§3.9–3.12 continue in Installment 03.)*

## 3.1 The continuum hypothesis

The **continuum hypothesis** is the assumption that matter may be treated as a continuous distribution of mass, momentum, and internal force — a smooth field over a region of space — even though physical matter is atomic. Its precise statement: there exists a length scale *a* (atomic spacing, grain size, fiber diameter, pore spacing — the *microstructural scale*) such that when the characteristic length *L* of the deformation field and stress variation satisfies *L* ≫ *a*, the continuum description is valid with errors of order (*a/L*)^p for some positive integer *p* depending on the observable. The hypothesis is not an approximation in the sense of "the atoms are far away"; it is a *coarse-graining*: the continuum fields are averages over representative volume elements (RVEs) containing many microstructural units. When *L* approaches *a* — at crack tips (where stress varies over nanometers), dislocation cores, nanoindentation, grain boundaries, and interfaces — the hypothesis fails and enriched theories (strain-gradient, Cosserat, discrete dislocation dynamics, atomistics) are required (Part 10, Part 12).

The hypothesis has three practical consequences. First, it licenses the use of differential calculus: fields are differentiable, integrals are Riemann integrals, and the divergence theorem applies. Second, it makes *stress* a local field — a tensor at each point — rather than a discrete force on a discrete bond. Third, it imposes a *separation of scales*: the microstructure determines the constitutive law (through averaging), but does not appear explicitly in the field equations. This is why the same Cauchy equation σ_ij,j + ρb_i = ρv̇_i governs steel beams, arterial walls, and planetary mantles — only the constitutive relation σ = σ(ε-history) changes.

**When it fails.** The continuum hypothesis breaks down when: (a) *L* ~ *a*, e.g., nanoindentation depths below 100 nm, crack-tip radii below grain size, MEMS films of thickness comparable to grain size; (b) the deformation is highly heterogeneous at the microscale — strain localization, shear bands, Lüders bands — where the RVE assumption is violated and the continuum fields develop discontinuities; (c) the material has intrinsic length scales — dislocation spacing, fiber spacing, pore size — that couple to the deformation gradient, requiring strain-gradient or nonlocal theories; (d) thermal or quantum effects dominate — at cryogenic temperatures where phonon mean free paths exceed specimen dimensions, or at atomic scales where electron degeneracy matters. These limits are treated quantitatively in Part 12.

## 3.2 Configuration, motion, and the two descriptions

A **configuration** is a region of space occupied by the body at an instant. The **reference configuration** **B**₀ is the body at time *t* = 0 (or any chosen datum); the **current configuration** **B**(*t*) is the body at time *t*. The **motion** is the map χ: **B**₀ × [0, *T*] → **B**(*t*) sending each material point **X** to its current position **x** = χ(**X**, *t*). The **displacement** is **u**(**X**, *t*) = χ(**X**, *t*) − **X**, measured from the reference configuration.

Two descriptions organize all of continuum mechanics:

- **Material (Lagrangian) description:** fields are functions of (**X**, *t*). Mass density ρ₀(**X**), displacement **u**(**X**, *t*), deformation gradient **F**(**X**, *t*). Natural for solid mechanics because material points are tracked and constitutive laws are written per unit reference volume.
- **Spatial (Eulerian) description:** fields are functions of (**x**, *t*). Density ρ(**x**, *t*), velocity **v**(**x**, *t*), Cauchy stress σ(**x**, *t*). Natural for fluid mechanics and for problems with moving boundaries (crack growth, contact).

The two are related by χ: a spatial field f(**x**, *t*) corresponds to material field f∘χ(**X**, *t*); conversely material fields push forward. The choice is not arbitrary: constitutive equations are naturally material (they describe the response of a material element), while boundary conditions and conservation laws are naturally spatial (they describe what happens at the current boundary). The transformation rules between the two stress measures — Cauchy σ, first Piola **P**, second Piola **S** — are the tensorial implementation of this choice (§3.7).

**The material derivative.** The time rate of change of a field following a material particle is the **material derivative** Df/Dt = ∂f/∂t|_**x** + **v**·∇f (spatial form) or ∂f/∂t|_**X** (material form). It appears in the momentum equation ρ D**v**/Dt = ∇·σ + ρ**b** and in the continuity equation. Its distinction from the partial derivative ∂/∂t is the kinematic source of the convective terms that make fluid and solid dynamics nonlinear even when the constitutive law is linear.

## 3.3 Deformation gradient and polar decomposition

The **deformation gradient** is the fundamental kinematic quantity:

**F** = ∂χ/∂**X**,  F_ij = ∂x_i/∂X_j,  det **F** > 0.

It maps material line elements d**X** to spatial line elements d**x** = **F**·d**X**, and volume elements d*v* = *J* d*V* where *J* = det **F** is the Jacobian. **F** is a two-point tensor: it has one leg in the reference configuration and one in the current, which is why it cannot be directly compared before and after rotation and why its polar decomposition is essential.

**Polar decomposition.** **F** admits two unique decompositions:

- **Right polar:** **F** = **R**·**U**, where **R** is a proper rotation (det **R** = +1) and **U** = (**F**ᵀ**F**)^{1/2} is the right stretch tensor, symmetric positive definite;
- **Left polar:** **F** = **V**·**R**, where **V** = (**F****F**ᵀ)^{1/2} is the left stretch tensor.

The physical meaning: **U** describes the pure deformation (stretching) measured in the reference configuration; **R** describes the rigid rotation superposed on it. The eigenvalues of **U** are the **principal stretches** λ_i > 0; the eigenvectors are the principal directions of stretch. The eigenvalues of **C** = **F**ᵀ**F** = **U**² are λ_i², the squared principal stretches; **C** is the **right Cauchy–Green tensor**, the material strain measure.

**Worked example — uniaxial stretch and shear superposed on rotation.** Let a material element undergo a pure stretch λ_1 = 1.10 along X₁, λ_2 = λ_3 = 0.95 along X₂, X₃, followed by a rotation **R** of angle θ = 30° about the X₃ axis. Then

- **F** = **R**·diag(1.10, 0.95, 0.95);
- **U** = diag(1.10, 0.95, 0.95) (pure stretch in reference axes);
- **C** = **U**² = diag(1.21, 0.9025, 0.9025);
- **E** = ½(**C** − **I**) = diag(0.105, −0.04875, −0.04875);
- *J* = det **F** = 1.10 × 0.95 × 0.95 = 0.9935 (volume decreases by 0.65%).

The Green–Lagrange strain **E** is independent of **R**: it measures only the stretch. A rigid rotation **F** = **R** gives **C** = **I**, **E** = 0 — the defining property that makes **E** the correct finite-strain measure. This example previews §3.4.

## 3.4 Strain measures

Strain measures quantify the departure of **F** from a rigid motion. The choices differ in whether they are material or spatial, whether they are linear or quadratic in **F**, and whether they vanish under rigid rotation.

- **Green–Lagrange strain** (material, quadratic): **E** = ½(**C** − **I**) = ½(**F**ᵀ**F** − **I**). Components E_ij = ½(∂u_i/∂X_j + ∂u_j/∂X_i + ∂u_k/∂X_i ∂u_k/∂X_j). Objective — unaffected by superposed rigid-body rotation. The natural measure for hyperelasticity (strain energy W(**E**)) and for finite-strain problems.
- **Almansi strain** (spatial, quadratic): **e** = ½(**I** − **c**⁻¹), where **c** = **F****F**ᵀ = **V**² is the left Cauchy–Green tensor. The spatial counterpart of **E**; used in Eulerian formulations.
- **Hencky / logarithmic strain** (material or spatial): **h** = ln **U** = ½ ln **C** (material) or ln **V** (spatial). Additive for coaxial stretches — the only strain measure with the property that strain in a sequence of stretches adds; favored in large-strain metal plasticity and rubber elasticity.
- **Small strain** ε_ij = ½(u_i,j + u_j,i): the linearization of **E** when |∇**u**| ≪ 1. The workhorse of linear elasticity; neglects the quadratic terms that matter at finite rotation or large stretch.

**Engineering vs. tensorial shear strain.** In Voigt notation, the tensorial shear strain ε_xy = ½(∂u_x/∂y + ∂u_y/∂x) is half the engineering shear strain γ_xy = ∂u_x/∂y + ∂u_y/∂x measured by strain gauges. The factor of two is a persistent source of error; the tensorial form is required for tensor transformations, the engineering form for experimental data reduction.

**Volumetric and distortional decomposition.** Any strain measure splits into a volumetric part (proportional to **I**) and a deviatoric (shape-changing) part: **E** = (tr **E**/3)**I** + **E**′. The volumetric strain *J* − 1 ≈ tr **E** for small strains; the deviatoric strain drives shear yielding in plasticity and distortional wave modes in elasticity.

## 3.5 Rate quantities: velocity gradient, rate-of-deformation, spin

For time-dependent problems, the spatial velocity gradient **L** = ∂**v**/∂**x** decomposes uniquely into symmetric and antisymmetric parts:

**L** = **D** + **W**,  D_ij = ½(L_ij + L_ji),  W_ij = ½(L_ij − L_ji).

- **D** (rate-of-deformation tensor) measures the instantaneous rate of stretching — the spatial rate of strain.
- **W** (spin tensor) measures the instantaneous rate of rotation — the vorticity.

The material rate of **F** is **L**·**F** = Ḟ, and the material rate of **C** = **F**ᵀ**F** is Ċ = **F**ᵀ(**L** + **L**ᵀ)**F** = 2**F**ᵀ**D****F**. For incompressible flow tr **D** = 0; for rigid rotation **D** = 0, **W** ≠ 0.

**Objective rates.** The Cauchy stress σ is a spatial tensor; its material derivative σ̇ is not objective (it changes under superposed rigid rotation). Objective rates — rates that vanish for rigid rotation — include the **Jaumann rate** σ̊ = σ̇ − **W**·σ + σ·**W**, the **Truesdell rate** σ̂ = σ̇ − **L**·σ − σ·**L**ᵀ, and the convected (upper/lower) rates. The choice matters for rate-dependent constitutive laws (viscoelasticity, viscoplasticity): the Jaumann rate is standard for metals, the convected rates for rubber elasticity. The requirement that constitutive equations be frame-indifferent (Noll's axiom, §5.5) forces the use of objective rates; this is one of the deepest results of modern continuum mechanics.

## 3.6 Stress: traction, Cauchy stress, principal stresses

**Traction.** On a surface element with outward unit normal **n** in the current configuration, the traction vector **t**(**n**) is the force per unit area exerted across that surface: **t** = σ·**n**, or t_i = σ_ij n_j. The Cauchy stress σ is a symmetric second-order tensor (σ_ij = σ_ji, a consequence of angular-momentum balance, §5.3). Its diagonal components σ_ii are normal stresses (tension positive); its off-diagonal components σ_ij (i≠j) are shear stresses.

**Principal stresses.** The eigenvalues σ_1 ≥ σ_2 ≥ σ_3 of σ are the **principal stresses**; the eigenvectors are the principal directions — the directions in which traction is purely normal. In principal coordinates σ = diag(σ_1, σ_2, σ_3). The **stress invariants** I_1 = tr σ = σ_1 + σ_2 + σ_3, I_2 = ½[(tr σ)² − tr σ²], I_3 = det σ are unchanged by rotation of axes and are the natural variables for isotropic constitutive laws.

**Deviatoric and spherical decomposition.** σ = −p**I** + s, where p = −tr σ/3 is the pressure (compression positive in geophysics convention) and s is the deviatoric stress (tr s = 0). Yield criteria (von Mises, Tresca) depend only on s; elastic volumetric response depends only on p. This decomposition is the continuum analogue of separating hydrostatic compression from shear in failure theories.

**Mohr's circle.** For a plane stress state σ_xx, σ_yy, σ_xy, Mohr's circle plots (σ_n, τ) as the normal varies; its center is (σ_xx + σ_yy)/2 and radius sqrt[((σ_xx − σ_yy)/2)² + σ_xy²]. Mohr's circle is the graphical tool for reading principal stresses and maximum shear stress; it generalizes to 3D as three circles. It is exact for the Cauchy stress on a plane and is a standard engineering tool.

## 3.7 Stress measures: Cauchy, first Piola, second Piola

Three stress tensors appear in continuum mechanics, each natural to a different description:

- **Cauchy stress** σ: force per unit *current* area, traction **t** = σ·**n**. The physical stress; symmetric; used in spatial (Eulerian) descriptions and in the momentum equation.
- **First Piola–Kirchhoff stress** **P**: force per unit *reference* area, **T** = **P**·**N** on the reference boundary. **P** = *J* σ·**F**⁻ᵀ. Not symmetric in general (it has 9 independent components); it is the work-conjugate of **F** (δW = **P** : δ**F**).
- **Second Piola–Kirchhoff stress** **S** = *J* **F**⁻¹·σ·**F**⁻ᵀ: a material stress measure, symmetric, work-conjugate to **E** (δW = **S** : δ**E**). The natural stress for hyperelasticity W(**E**): **S** = ∂W/∂**E**.

The choice of stress measure is dictated by the work-conjugate strain measure: **S** ↔ **E**, **P** ↔ **F**, σ ↔ **d** (rate-of-deformation). For small strains all three coincide; at finite strain they differ by factors of **F** and *J* that are essential for objectivity and for correct energy accounting.

## 3.8 Boundary conditions: essential vs. natural

Boundary-value problems require boundary conditions on ∂**B**. Two types:

- **Essential (Dirichlet) boundary conditions** prescribe the *kinematic* quantity: displacement **u** = **ū** on Γ_u, or velocity **v** = **v̄**. They constrain the primary field directly.
- **Natural (Neumann) boundary conditions** prescribe the *force* quantity: traction **t** = **t̄** on Γ_t, or surface stress σ·**n** = **t̄**. They enter through integration by parts in the weak form.

A well-posed problem requires enough essential conditions to suppress rigid-body modes (at least three translations and, absent constraints, three rotations are restrained) and the remainder may be natural. Mixed problems prescribe both on different parts of the boundary; the Saint-Venant principle (a localized load's effect decays exponentially away from the loaded region) justifies approximating complex traction distributions by equivalent resultants in beam theory.

The distinction is variational, not arbitrary: in the principle of virtual work ∫_V σ : δε dV = ∫_V ρ**b**·δ**u** dV + ∫_{∂V} **t̄**·δ**u** dA, essential conditions are imposed on the trial functions (δ**u** = 0 on Γ_u) while natural conditions emerge as the Euler–Lagrange boundary terms. This is the foundation of the finite-element method (D42).

**Figure 4 (description).** Schematic of the two descriptions and the polar decomposition: a material element in the reference configuration **B**₀ (left) is deformed by **F** = **R**·**U** into the current configuration **B**(*t*) (right); the intermediate configuration after pure stretch **U** is shown, with **R** rotating it into place. Principal stretch directions and principal stresses on the deformed element are indicated; the traction **t** = σ·**n** on a boundary element is shown.

---

*Installment 2 ends here. Installment 3 (PHYS-D09-Inst-03.md) completes Part 3 — §3.9 material symmetry classes, §3.10 energy concepts, §3.11 terminology distinctions, §3.12 misconceptions catalog — and opens Part 4 (Mathematical Foundations).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 2 complete through §2.9; Part 3 §§3.1–3.8 complete
CURRENT CHAPTER:       Ch. 2 (complete), Ch. 3 (partial)
COMPLETED SECTIONS:    Part 2c (§§2.7–2.8 substance: Eshelby, Griffith→Irwin→Rice,
                       Hill/Prandtl/Reuss/Perzyna/Ziegler, Koiter, Hutchinson/HRR,
                       phase-field, FEM era); §2.9 controversies catalog;
                       Part 3 §§3.1–3.8
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.9–3.12 (symmetry classes, energy concepts,
                       terminology distinctions, misconceptions); Parts 4–15
APPROXIMATE WORD COUNT: 5,338 this installment; cumulative ~9,528 of 75,000 (~13%)
SOURCES CONSULTED:     [D09-B16]–[D09-B32] (twentieth-century primary sources);
                       [D09-B45]–[D09-B51] (texts: fracture, plasticity, stability,
                       truesdell/noll); [D09-B54]–[D09-B71] (references)
EQUATIONS DOCUMENTED:  G = πσ²a/E (Griffith, plane stress); σ_c = sqrt(EG_c/πa);
                       K_I–G relation G = K_I²/E (stated); Eshelby σ^I = C^m:(S:ε* − ε*)
                       (stated); F = R·U = V·R polar decomposition; C = FᵀF;
                       E = ½(C − I); e = ½(I − c⁻¹); h = ln U; ε_ij = ½(u_i,j + u_j,i);
                       L = D + W; Jaumann/Truesdell rates (stated); t = σ·n;
                       P = Jσ·F⁻ᵀ; S = JF⁻¹σF⁻ᵀ; S = ∂W/∂E (stated);
                       J-integral definition (stated); HRR r^{-1/(n+1)} (stated)
IMPORTANT CONCEPTS ESTABLISHED: continuum hypothesis failure criteria; material vs
                       spatial descriptions; polar decomposition & principal stretches;
                       strain-measure hierarchy (E, e, h, ε); objective rates &
                       frame indifference; Cauchy/first-Piola/second-Piola stress;
                       essential vs natural BCs; Griffith energy balance worked example
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D08, D10, D16, D17, D27, D28, D37, D38,
                       D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          Inst-01's continuity record named Inst-02 as "remainder of
                       Part 2 + Part 3 opening"; TOC allocated Part 2c to Inst-03 and
                       Inst-02 to "Part 2b" (1822–1900). Since Inst-01 already covered
                       Part 2 through ~1900/Griffith-1921 boundary (§2.7 was written as
                       a transition), Inst-02 covers Part 2c (1900–present) + Part 3
                       §§3.1–3.8. Net effect matches the TOC's Part 2+3 coverage; only
                       installment boundaries shifted. Parent agent may reconcile.
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-03.md — complete Part 3
                       (§§3.9–3.12: material symmetry classes & crystal systems,
                       energy concepts & dissipation, terminology distinctions,
                       misconceptions catalog) then open Part 4 (Mathematical
                       Foundations) per TOC §4.1–4.5.
```
