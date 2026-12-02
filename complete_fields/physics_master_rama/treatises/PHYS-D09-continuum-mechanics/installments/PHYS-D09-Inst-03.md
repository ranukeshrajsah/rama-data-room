---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-03.md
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
actual_word_count: "7,086 (this installment, per wc -w; cumulative ~16,617)"
completion_status: "IN PROGRESS — Installment 3 (Part 3 complete; Part 4 opened)"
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
ACTUAL WORD COUNT:      7,086 (this installment, per wc -w; cumulative ~16,617)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (Part 3 complete; Part 4 opened)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Tensor algebra and index notation (D03); multivariable
                        calculus; ordinary and partial differential equations;
                        calculus of variations at introductory level (D02)
PRIMARY SUBJECTS:       Continuum kinematics, stress theory, balance laws,
                        constitutive equations, elasticity, plasticity, viscoelasticity,
                        fracture mechanics, plates and shells, contact, micromechanics
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08, PHYS-D10,
                        PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28, PHYS-D37, PHYS-D38,
                        PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor analysis, index notation, divergence theorem,
                        Reynolds transport theorem, variational calculus of fields,
                        PDE classification, complex variables (preview, §4.6 next)
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Green 1839; Cauchy 1822; Love 1892–1927; Kirchhoff 1850;
                        Eshelby 1957/1970; Griffith 1921; Irwin 1957; Rice 1968
SECONDARY SOURCES:      Landau–Lifshitz Theory of Elasticity; Gurtin, Fried & Anand;
                        Fung Foundations of Solid Mechanics; Holzapfel Nonlinear
                        Solid Mechanics; Truesdell & Noll; Maugin; Bower;
                        Hills, Kelly & Dai (composites); Nemat-Nasser & Hori
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-04.md (Part 4 remainder §§4.6–4.10 +
                        Part 5 opening)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.9–3.12 (complete), Part 4 §§4.1–4.5 (opening) · **Evidence classification:** Level A–E tagged inline; source classes per S2.

---

# PART 3 (COMPLETE) — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (CONTINUED)

## 3.9 Material symmetry classes and crystal systems

The constitutive response of a material is not arbitrary: it is constrained by the material's **symmetry group** — the set of orthogonal transformations **Q** under which the strain-energy function W is unchanged (W(**Q****F**) = W(**F**), equivalently σ transforms accordingly). Material symmetry is the bridge between the abstract tensor formalism of Part 3 and the measurable constants of engineering: the number of independent elastic constants equals the number of degrees of freedom in the symmetry-adapted stiffness matrix, and symmetry classes are what make tabulated engineering constants (E, ν, G for isotropy; E_x, E_y, ν_xy, G_xy for orthotropy) sufficient to characterize a real material. (Level A; src: [D09-B39], [D09-B47], [D09-B48].)

**The isotropic group.** Full rotational symmetry — every rotation **R** ∈ SO(3) leaves W invariant — reduces the fourth-order stiffness tensor to two independent constants. In the compliance form, the isotropic stiffness is

C_ijkl = λ δ_ij δ_kl + μ (δ_ik δ_jl + δ_il δ_jk),

with λ and μ the Lamé constants; equivalently the engineering constants E (Young's modulus), ν (Poisson's ratio), G = μ (shear modulus), and K = λ + 2μ/3 (bulk modulus) are related by

E = μ(3λ + 2μ)/(λ + μ),  ν = λ/[2(λ + μ)],  K = E/[3(1 − 2ν)].

Level A; src: [D09-B36], [D09-B39]. The bounds −1 < ν < 1/2 (with ν = −1 the auxetic stability boundary and ν = 1/2 the incompressible limit) follow from positive-definiteness of the strain-energy function; at ν = 1/2 the material cannot support a hydrostatic *deviatoric* energy cost and is treated by a constrained Lagrange-multiplier formulation rather than by plugging 0.5 into E and ν independently.

**Transverse isotropy** (hexagonal, fibrous composites, rolled sheet with planar isotropy) admits five independent constants: in Voigt form the compliance matrix has E_1 (axial), E_2 = E_3, ν_12, ν_23, and G_12 (G_23 derived). **Orthotropy** admits nine: three Young's moduli, three Poisson's ratios, three shear moduli — the standard model for unidirectional fiber composites and many woods. **Monoclinic** admits thirteen; **triclinic** admits the full twenty-one. The special classes between isotropy and orthotropy include cubic (three constants), hexagonal (five), tetragonal and trigonal (six or seven depending on class), and rhombohedral/orthorhombic reductions [D09-B47, D09-B48].

**Crystallography connection.** A perfect single crystal's elastic constants inherit the crystal's point-group symmetry; the 32 crystallographic point groups reduce to **11 Laue classes** for second-rank (and elastic, fourth-rank) tensor properties, because tensors of even rank are insensitive to inversion. This is why quartz and calcite share elastic symmetry despite different point groups. Polycrystalline aggregates — metals, ceramics — are elastically isotropic to excellent approximation when grains are randomly oriented, a result proved by Voigt–Reuss averaging bounds and confirmed experimentally (Level B; src: [D09-B48], [D09-B79 context]).

**The compliance/stiffness duality.** For anisotropic materials one works either with the stiffness **C** (stress = **C** : strain) or the compliance **S** = **C**⁻¹ (strain = **S** : stress); engineering data are almost always compliances (measured moduli), while analysis software prefers stiffnesses. The transformation between material axes and specimen axes is a rotation of the fourth-order tensor: C′_ijkl = a_ip a_jq a_kr a_ls C_pqrs, where **a** is the direction-cosine matrix — the same tensor transformation rule as for stress, applied four times (Level A; src: [D09-B47], [D09-B53]).

**Worked example — transverse isotropy of unidirectional carbon fiber.** Take a unidirectional CFRP lamina with axial modulus E_1 = 150 GPa, transverse modulus E_2 = 9.0 GPa, axial Poisson ratio ν_12 = 0.30, transverse Poisson ratio ν_23 = 0.40, and axial shear modulus G_12 = 5.0 GPa (typical published values for high-strength carbon/epoxy; Level B order-of-magnitude data — exact values vary by fiber/resin, src: [D09-B47]). Under an axial stress σ_11 = 100 MPa with all other stress components zero, the axial strain is ε_11 = σ_11/E_1 = 100×10⁶ / 150×10⁹ = 6.67×10⁻⁴ (unit check: Pa/Pa dimensionless). The transverse strain is ε_22 = −ν_12 σ_11/E_1 = −0.30 × 6.67×10⁻⁴ = −2.0×10⁻⁴ — note the Poisson contraction uses ν_12/E_1, not ν_12/E_2; reciprocity requires ν_12/E_1 = ν_21/E_2, a symmetry of the compliance matrix that is easy to violate when tabulating data. The shear modulus G_23 = E_2/[2(1 + ν_23)] = 9.0 GPa/[2(1.40)] = 3.21 GPa — an *in-plane* transverse shear modulus that is not tabulated but derivable. The lesson: anisotropic elasticity is a bookkeeping discipline as much as a physics one; reciprocity relations (Maxwell–Betti) constrain which constants may be chosen independently.

**Where do 21 constants come from?** A general fourth-order stiffness tensor in three dimensions has 3⁴ = 81 components. The minor symmetries C_ijkl = C_jikl = C_ijlk (required because stress and strain are symmetric) reduce this to 6×6 = 36; the major symmetry C_ijkl = C_klij (required for the existence of a strain-energy potential, i.e., hyperelasticity) reduces it further to 21 independent constants — the number quoted for triclinic crystals. Materials that dissipate energy need not possess a strain-energy potential; for them the elastic stiffness can lack major symmetry and effectively carry more constants, which is one formal route to understanding why real "elastic" response is never perfectly conservative. The count 21 is thus not arbitrary bookkeeping: it is the dimension of the space of hyperelastic anisotropic response laws. (Level A; src: [D09-B39], [D09-B48].)

**Voigt notation and the compliance matrix.** For computation, pair indices are compressed: 11→1, 22→2, 33→3, 23→4, 13→5, 12→6, turning fourth-order tensors into 6×6 matrices **C** and **S**. The ordering convention must be stated — (11, 22, 33, 23, 13, 12) is standard in solid mechanics but differs from the engineering (11, 22, 33, 12, 13, 23) convention used in some composite texts; mixing them silently scrambles shear coupling terms. In Voigt form the orthotropic stiffness matrix has nine nonzero diagonal-and-coupling entries and the transversely isotropic matrix five; the worked example above is exactly the bookkeeping this notation organizes.

**Determining the symmetry experimentally.** In practice the symmetry class is inferred, not assumed: acoustic methods (ultrasonic wave speeds in different directions measure combinations of C_ijkl), resonant ultrasound spectroscopy determines up to 21 constants from elastic resonance spectra, and neutron or synchrotron diffraction measures lattice strains directly. The cubic crystals (steel, aluminum, copper) are elastically *nearly* isotropic — their anisotropy ratio 2C_44/(C_11 − C_12) is typically 0.7–1.3, close to the isotropic value 1 — which is why isotropic models work so well for polycrystalline metals, but not for single-crystal turbine blades or textured sheet, where the anisotropy is the design variable. (Level B; src: [D09-B48], [D09-B68 context].)

**Figure 5 (description).** Hierarchy of material symmetry classes: a tree diagram rooted at "truly anisotropic" (21 constants) branching through monoclinic (13), orthotropic (9), tetragonal/trigonal/rhombohedral (6–7), transversely isotropic (5), cubic (3), isotropic (2), and finally the isotropic incompressible limit (μ only). Alongside the tree, a small Voigt compliance matrix is drawn for the orthotropic case with the 9×9 symmetric banded structure shaded, off-band zeros marked, and the three shear blocks identified; arrows show how increasing symmetry zeroes more entries and collapses independent values.

## 3.10 Energy concepts: strain energy, complementary energy, dissipation

The elastic energy framework converts the stress-strain relation into a scalar potential, and it is the deepest organizing principle in continuum mechanics.

**Strain energy density.** For a hyperelastic material the stress derives from a stored-energy function W per unit reference volume: **S** = ∂W/∂**E** (second Piola, §3.7). For linear isotropic elasticity, integration of σ = **C** : ε gives

W = ½ σ_ij ε_ij = ½ λ (tr ε)² + μ ε_ij ε_ij
  = ½ K (tr ε)² + μ ε′_ij ε′_ij,

which separates cleanly into a **volumetric** part (governed by K) and a **distortional** part (governed by μ). This decomposition is why metals fail in shear and why hydrostatic pressure alone does not yield them (Level A; src: [D09-B39], [D09-B53]).

**Complementary energy.** The Legendre dual, the complementary energy density W*(σ) = σ : ε − W, has compliance as its Hessian: ε_ij = ∂W*/∂σ_ij. Castigliano's theorems — displacement equals the partial derivative of complementary energy with respect to load — are the engineering workhorses for computing deflections of trusses, beams, and frames from energy rather than equilibrium alone (Level A; src: [D09-B53], [D09-B59 Reddy context]).

**Dissipation and the second law.** For non-conservative processes the local energy balance (§5.4) yields the **Clausius–Duhem inequality**: the internal dissipation D = σ : D − ρ ṡT ≥ 0 (D here is the rate-of-deformation tensor of §3.5 — notation collision flagged in §3.11). Dissipation is what separates elastic (reversible, D = 0) from plastic, viscous, and damage processes (D > 0). Ziegler's formalization [D09-B28] recasts plastic dissipation as a generalized force–flux pairing; the Coleman–Noll procedure derives thermodynamically admissible constitutive laws by requiring the dissipation inequality to hold for all processes (Level A as formalism; src: [D09-B39], [D09-B51]).

**Worked example — strain energy in a loaded bar (unit check).** A steel bar of cross-section A = 500 mm² = 5×10⁻⁴ m² and length L = 2.0 m is loaded in tension to σ = 150 MPa = 1.5×10⁸ Pa (E = 200 GPa, ν = 0.30, so ε = σ/E = 7.5×10⁻⁴). The stored elastic energy per unit volume is

W = ½ σ ε = ½ (1.5×10⁸)(7.5×10⁻⁴) = 5.625×10⁴ J/m³.

For the whole bar, U = W·A·L = 5.625×10⁴ × 5×10⁻⁴ × 2.0 = 56.25 J. Unit check: J/m³ × m² × m = J. ✓ Sanity check via load–displacement: F = σA = 75 kN, extension δ = εL = 1.5 mm, U = ½Fδ = ½(7.5×10⁴)(1.5×10⁻³) = 56.25 J. ✓ Identical — the factor of ½ reflects linear loading; had the bar been loaded to σ through a *constant* stress (no ramp), the work would be σ ε A L = 112.5 J, double the stored energy, the remainder being dissipated or stored differently. If the bar were suddenly unloaded, this 56.25 J would return as kinetic energy — the seed of the elastic-wave problems of §7.7.

**Free energy and internal variables.** At finite temperature the appropriate potential is not W but a Helmholtz free energy ψ = u − Ts (u internal energy, s entropy, T temperature), and dissipation is measured against ψ rather than W. For isothermal problems W and ψ coincide to leading order; for adiabatic problems the elastic constants themselves become adiabatic rather than isothermal — a correction of order the Grüneisen parameter that matters in seismology and high-rate impact (Level A; src: [D09-B36], [D09-B39]). Internal state variables — plastic strain, damage, orientation tensors — extend the state space: W becomes W(ε, ξ_α) and each internal variable ξ_α carries its own evolution equation and dissipation contribution. This is the thermodynamically consistent route to plasticity, damage, and phase-field models of Parts 7 and 10, and it is why modern constitutive theory is formulated in the language of free energies and dissipation potentials rather than ad hoc yield functions alone.

**Rayleigh dissipation and damping.** For rate-dependent but still linear processes — viscoelasticity, damped waves — the dissipation can be written as a quadratic Rayleigh potential 𝒟 = ½ η ε̇:ε̇, giving linear damping forces η ε̇ proportional to strain rate. This is the mathematical ancestor of the Maxwell/Kelvin–Voigt models of §7.11 and of structural damping in engineering: one scalar (or tensor) η replaces a spectrum of relaxation times only when a single timescale suffices; real polymers require a distribution of relaxation modes, which is why the simple models are Level-C descriptions of broad-relaxation materials.

## 3.11 Terminology distinctions (the precision catalog)

Part 3's terminology exists because continuum mechanics borrows vocabulary across communities. The distinctions below are binding conventions for this treatise:

1. **Stress vs. strain vs. stiffness vs. compliance.** Stress σ [Pa] is a force intensity; strain ε is dimensionless; stiffness **C** maps strain→stress [Pa]; compliance **S** maps stress→strain [1/Pa]. "Stiffness" colloquially means any of these — always specify.
2. **Engineering shear strain γ vs. tensorial shear strain ε_xy.** γ_xy = 2ε_xy; the factor of two appears in every transformation law and is the single most common unit-conversion error in experimental data.
3. **Cauchy σ vs. first Piola P vs. second Piola S.** σ is true (current-area) stress; P is nominal (reference-area) stress, unsymmetric; S is the symmetric material stress, work-conjugate to **E**. In small strain all three coincide — which is exactly why finite-strain codes are error-prone at the interface with linear codes.
4. **G the energy release rate vs. G the shear modulus.** Fracture mechanics' G [J/m²] collides with elasticity's G = μ [Pa]. This treatise writes the modulus as μ or "shear modulus G_μ" where ambiguity threatens; fracture G is always qualified "energy release rate."
5. **Stress concentration vs. stress intensity factor.** A concentration (Kirsch hole: σ_max = 3σ_∞) is a finite elastic field multiplier; K_I [Pa·√m] characterizes the *singular* crack-tip field and is a fracture parameter, not a peak stress.
6. **Yield vs. failure.** Yield is the onset of inelastic deformation (a constitutive criterion); failure is loss of load-carrying capacity (a structural event). Materials yield without failing (ductile metals); they can fail without yielding (brittle ceramics — via fracture, not plasticity).
7. **Elastic strain vs. plastic strain vs. creep strain.** The additive decomposition ε = ε^e + ε^p + ε^c assumes specific flow rules; it is a modeling choice, not an identity.
8. **Plane stress vs. plane strain.** "Plane" in plate theory means stress resultants through thickness; in elasticity it means σ_zz = τ_xz = τ_yz = 0 (plane stress) versus ε_zz = γ_xz = γ_yz = 0 (plane strain) — different problems with different solutions.
9. **D the rate-of-deformation tensor vs. D the dissipation vs. D the damage variable.** Three D's live in this field; context and typography must disambiguate (flagged here to enforce the discipline).
10. **Small strain vs. small rotation vs. small displacement.** Small-strain theory tolerates arbitrary rigid rotation only in the nonlinear-strain formulations; the linear ε = ½(∇u + ∇uᵀ) is *not* rotation-invariant — another reason Green strain exists.

## 3.12 Misconceptions catalog

The following errors recur in the literature, in engineering practice, and in cross-disciplinary borrowing; each is corrected here with the Level-A statement.

- **"ν = 0.5 means incompressible, so you can't compute anything."** ν = 0.5 is a *limit* in which K → ∞ and the material is mechanically incompressible; volumetric strain vanishes but deviatoric deformation is unconstrained and is exactly what rubber elasticity and plastic flow exploit. Numerically one uses penalty methods or mixed u–p formulations; conceptually one does not "disable" compressibility. (Level A; src: [D09-B41], [D09-B64]).
- **"Negative Poisson's ratio is impossible."** Thermodynamic stability requires only ν > −1 for isotropic materials (with the full bounds −1 ≤ ν ≤ 0.5 under positive-definiteness). Auxetic materials (ν < 0) are real, though uncommon; foams and certain crystals exhibit them. (Level A; src: [D09-B36]).
- **"Stress concentration factor equals stress intensity."** See §3.11 item 5; conflating them misplaces both the elastic solution and the fracture criterion.
- **"Hooke's law is a law of nature."** It is the *linear* truncation of a constitutive relation — excellent for |ε| ≲ 10⁻³ in metals, useless for rubber (which obeys hyperelasticity at 100% strain), soils, or biological tissue at physiological strain. (Level A as domain statement; src: [D09-B41], [D09-B64]).
- **"Fluids and solids differ only in viscosity."** In continuum mechanics the difference is constitutive: solids have a stress-free *reference configuration* and memory of it; fluids do not. The kinematic objects (F, E, σ) exist for both, but the constitutive equations and the very notion of "undeformed state" diverge. (Level A; src: [D09-B39], [D09-B50]).
- **"The Navier equation is exact for all elasticity."** It is the small-strain, linear, isotropic (or constant-coefficient anisotropic) reduction of the general balance + constitutive system. Finite rotations, large stretches, and material nonlinearity invalidate it in ways that matter — rubber at 50% strain, elastomers at necking, geomaterials at fault slip. (Level A; src: [D09-B51]).
- **"Saint-Venant's principle is a theorem."** It is a rigorous result only in specific senses (Saint-Venant's 1855 memoir gave the torsion statement; the general "end effects decay" claim is an approximation whose decay length is ~one cross-sectional dimension — adequate for beams, unsafe for short stocky members). (Level B; src: [D09-B14], [D09-B53]).
- **"Shear modulus = Young's modulus / 2(1 + ν) for all materials."** True only for isotropy; anisotropic materials have up to three distinct shear moduli and the isotropic relation fails structurally, not just numerically.
- **"A material's elastic constants are fixed."** They depend on temperature, pressure, strain rate, microstructure (cold work, texture, precipitation), and even measurement direction. Tabulated "constants" are effective properties at specified conditions; Level-B data with stated provenance only.
- **"Yield criteria predict failure."** Yield criteria (von Mises, Tresca) predict the *onset of inelastic flow*, which for ductile metals precedes failure by large plastic strains; for brittle materials they have no domain of validity at all — fracture, not plasticity, governs. (Level A; src: [D09-B22], [D09-B45]).
- **"Energy methods are approximate by nature."** The Dirichlet and complementary-energy principles provide *bounds* (upper/lower) on the exact solution, converging to it; they are the basis of the finite-element method, not a fallback for lack of exact solutions. (Level A; src: [D09-B53], [D09-B75].)
- **"Symmetry classes are a crystallography topic, not a mechanics one."** Material symmetry is a property of the *mechanical response law*, not the lattice per se: composites, soft tissues, and architected metamaterials have symmetry groups with no crystal analog, and single crystals can be elastically isotropic-looking while remaining optically anisotropic. The correct statement is that elastic symmetry is determined by whichever transformations leave the strain-energy function invariant — crystal point groups are the most common *source* of such symmetry, not its definition. (Level A; src: [D09-B47], [D09-B48].)
- **"Stress and strain are always proportional, so modulus is a material constant."** The proportionality σ = E ε holds only in the linear range of a uniaxial test. Real stress-strain curves are nonlinear from the origin for polymers and biological tissue, bilinear-with-hardening for metals, and have no proportional regime at all for soils and foams. Engineering "constants" are secant or tangent values at a stated strain level, not intrinsic constants. (Level B; src: [D09-B62], [D09-B65].)
- **"The continuum hypothesis is an approximation we can always patch with finer meshes."** Mesh refinement in a numerical method cannot recover physics the model omitted: when the deformation gradient varies on the scale of grains, dislocations, or molecular chains, the continuum fields themselves lose meaning — no amount of spatial resolution fixes a constitutive law built on the wrong state variables. This is the multiscale problem of §4.9 and Part 10, not a numerical-resolution issue. (Level B; src: [D09-B43], [D09-B48].)

---

# PART 4 — MATHEMATICAL FOUNDATIONS (OPENING: §§4.1–4.5)

Part 3 established *what* the fields and tensors are; Part 4 establishes the *mathematical machinery* on which the field equations of Part 5 rest. The treatment here is the working toolkit of the continuum mechanician: index notation as the universal shorthand, the integral theorems that localize balance laws, the coordinate systems adapted to symmetry, the variational principles that generate weak forms, and the PDE classification that determines which solution methods apply. The organizing thread is *symmetry and structure*: every simplification in this part — tensor notation, curvilinear coordinates, energy principles, PDE type — is ultimately a consequence of some invariance (rotation, translation, time-translation) or of the balance-law structure itself. That is why the same mathematical objects recur across physics: the divergence theorem is the local form of conservation, the variational principle is the local form of stationarity, and the PDE classification is the local form of causality. Proofs of the deeper results (Green's functions, special-function theory, homogenization theorems) are deferred to D03 and later sections per the reconnaissance boundary rulings.

## 4.1 Tensor algebra and index notation

**Dyads and direct notation.** A second-order tensor **T** is a linear map on vectors; in direct notation it acts as **T**·**v**. The dyadic product **a**⊗**b** (or **a****b**) is the tensor mapping **v** → (**b**·**v**)**a**. Any second-order tensor expands as **T** = T_ij **e**_i⊗**e**_j in an orthonormal basis; the nine components T_ij are what index notation manipulates.

**Index notation and Einstein summation.** Repeated indices are summed: σ_ij,j ≡ ∂σ_ij/∂x_j = ∂σ_11/∂x_1 + ∂σ_12/∂x_2 + ∂σ_13/∂x_3 for fixed i. The **Kronecker delta** δ_ij (1 if i = j, else 0) replaces the identity tensor **I**: I_ij = δ_ij. The **permutation symbol** ε_ijk (Levi-Civita) generates cross products: (**a**×**b**)_i = ε_ijk a_j b_k, and the scalar triple product a·(b×c) = ε_ijk a_i b_j c_k. Fourth-order tensors — the stiffness **C**_ijkl, the Eshelby **S**_ijkl — carry four indices and obey the same rules with four slots.

**Contraction identities.** The double contraction **A**:**B** = A_ij B_ij (Frobenius inner product) measures tensor alignment; for symmetric tensors it is the natural energy pairing σ:ε. The determinant and cofactor identities — Jacobi's formula d(det **A**) = det(**A**) tr(**A**⁻¹ d**A**), and the derivative ∂J/∂**F** = *J* **F**⁻ᵀ — are the computational engine of finite-strain elasticity, since every Piola transformation passes through them. The **Cayley–Hamilton theorem** (**A**³ − I_1 **A**² + I_2 **A** − I_3 **I** = 0 for a 3×3 tensor) lets any analytic function of a tensor (logarithm, exponential, inverse square root) be expressed polynomially — essential for Hencky strain and for the matrix-logarithm algorithms used in nonlinear codes (Level A; src: [D09-B39], [D09-B52], [D09-B53]).

**Objectivity in index form.** Under a superposed rigid rotation **Q**, a spatial tensor transforms as T′_ij = Q_ip Q_jq T_pq; the constitutive requirement of frame indifference (§5.5) is that stress computed from rotated inputs equals rotated stress — which is why only objective combinations of **L**, **D**, σ enter rate laws. Index notation makes the bookkeeping of these transformation laws mechanical rather than conceptual — its enduring appeal since the 1950s.

**Fourth-order tensor symmetries.** The stiffness tensor's minor symmetries C_ijkl = C_jikl = C_ijlk follow from the symmetry of stress and strain; the major symmetry C_ijkl = C_klij follows from hyperelasticity (existence of W). Together they reduce 81 components to at most 21 (§3.9). The Eshelby tensor **S** and the elastic Green's function share this structure, which is why anisotropic versions of classical isotropic results — the Eshelby inclusion field, the Kelvin point-force solution — require genuinely new fourth-order tensor machinery rather than scalar generalizations. For isotropic materials **C** has the closed form C_ijkl = λδ_ijδ_kl + μ(δ_ikδ_jl + δ_ilδ_jk), and every fourth-order isotropic tensor can be expanded in the three basis tensors δ_ijδ_kl, δ_ikδ_jl, δ_ilδ_jk — a completeness result that makes isotropic problems tractable by inspection. (Level A; src: [D09-B39], [D09-B48].)

## 4.2 Multivariable calculus in continuum form

The balance laws of Part 5 are local statements extracted from global integral statements by three workhorse theorems.

**Divergence theorem.** ∫_V ∂f_i/∂x_i dV = ∫_{∂V} f_i n_i dA — flux out of a volume equals the boundary flux. Applied to momentum with f_i = σ_ij v_j and to energy with the heat flux, it converts surface tractions into volume stress divergences. In curvilinear coordinates the same theorem holds with the appropriate metric factors — which is why cylindrical and spherical problems require their own divergence expressions (§4.3).

**Reynolds transport theorem.** For a material volume **B**_t moving with the body,

d/dt ∫_{**B**_t} f dV = ∫_{**B**_t} (∂f/∂t + ∇·(f**v**)) dV,

which is the calculus bridge between Lagrangian (material) and Eulerian (spatial) descriptions. Every conservation law in Part 5 begins as a Reynolds-transported integral statement and ends as a local PDE after localization — the step that justifies writing "mass is conserved" as ∂ρ/∂t + ∇·(ρ**v**) = 0 rather than as an integral constraint.

**Localization lemma.** If ∫_V g dV = 0 for *every* subvolume V of an arbitrary body and g is continuous, then g ≡ 0 pointwise. This is what converts "the integral of the imbalance vanishes for all volumes" into the local balance equation — the logical engine behind Cauchy's equation σ_ij,j + ρb_i = ρa_i. (Level A; src: [D09-B39], [D09-B50].)

**Green's identities and the weak form.** The divergence theorem applied twice yields Green's first identity ∫_V (φ ∇²ψ + ∇φ·∇ψ) dV = ∫_{∂V} φ ∂ψ/∂n dA — the template for every energy principle: multiply the field equation by a test function, integrate by parts once, and the highest derivative moves from the trial field to the test function. This is the entire mechanics of the weak/Galerkin formulation previewed in §4.10 and implemented in D42.

**Stokes' and Gauss–Green theorems.** Two siblings of the divergence theorem complete the calculus toolkit. Stokes' theorem ∮_∂S **T**·d**S** = ∫_S (∇×**T**)·d**S** converts line integrals of vector fields to surface integrals of their curl — the continuum form of circulation, used in dislocation theory (the Burgers vector is a line integral of the elastic distortion) and in the definition of vorticity ω = ∇×**v** = −ε_ijk v_k,j. Gauss–Green (divergence applied twice with a scalar potential) underlies the representation of solutions by single- and double-layer potentials — the basis of boundary-integral methods for elastostatics, where a 3D volume problem becomes a 2D surface problem. These theorems are stated here at the level needed for Parts 5–7; their proofs and the machinery of Sobolev spaces needed to make "weak solution" rigorous belong to D03 and the numerical-analysis literature.

**Worked example — Reynolds transport applied to mass.** For a material volume **B**_t containing mass m = ∫ρ dV, conservation requires dm/dt = 0. Applying Reynolds transport to f = ρ:

d/dt ∫_{B_t} ρ dV = ∫_{B_t} (∂ρ/∂t + ∇·(ρ**v**)) dV = 0.

Since this holds for every material volume, localization (§4.2) gives the continuity equation ∂ρ/∂t + ∇·(ρ**v**) = 0 — the exact local form of "mass is neither created nor destroyed." For a compressible solid this couples density to deformation through ρJ = ρ_0 (J = det F), so mass conservation is really a statement about volume change; for an incompressible material ρ = const and J = 1 identically, which is the continuum definition of incompressibility used throughout plasticity and rubber elasticity. (Level A; src: [D09-B39], [D09-B50].)

**Tensor-calculus caveat.** In curvilinear coordinates the divergence theorem acquires metric (scale-factor) corrections: ∇·**T** in cylindrical coordinates is not simply ∂T_rr/∂r + (1/r)∂T_rθ/∂θ + ... but includes terms like T_θθ/r arising from the curvature of the coordinate basis. Writing the divergence as "sum of partial derivatives" is the Cartesian shortcut; in cylindrical or spherical problems the full expression must be used, which is why the Lamé cylinder solution of §4.3 looks the way it does.

## 4.3 Curvilinear coordinates for continua

Many canonical problems — pressurized cylinders, spherical cavities, torsion of shafts, wave propagation in rods — have cylindrical or spherical symmetry, and solving them in Cartesian coordinates is an exercise in frustration. The transformation is systematic:

- **Cylindrical** (r, θ, z): displacement u_r, u_θ, u_z; strain-displacement relations acquire 1/r terms — ε_θθ = (1/r)∂u_θ/∂θ + u_r/r, γ_rθ = ∂u_θ/∂r − u_θ/r + (1/r)∂u_r/∂θ — and equilibrium includes hoop-stress resultants N_θ = ∫σ_θθ dz for shells.
- **Spherical** (r, θ, φ): analogous relations with 1/(r sin θ) factors; the Lamé thick-cylinder solution σ_r = A − B/r², σ_θ = A + B/r² emerges as the axisymmetric radial solution of the equilibrium equation alone (equilibrium in spherical symmetry determines the stress field without constitutive input — a remarkable shortcut specific to radial problems).
- **Curvilinear strain basis.** The physical components of strain in orthogonal curvilinear coordinates differ from tensor components by scale factors h_i: ε_(ii) = (1/h_i)∂u_i/∂x_i + curvature terms. Getting the scale factors right is the difference between the correct Lamé solution and a plausible-looking wrong one — the errors hide in terms that vanish in Cartesian coordinates.

The statement-level treatment here suffices for Parts 5–7; the full tensor calculus of curvilinear coordinates (Christoffel symbols, covariant differentiation) is a D03 topic and is only invoked when shells on curved surfaces or general relativity-style formulations require it.

**Why curvilinear coordinates matter physically.** The coordinate choice is not cosmetic — it encodes the symmetry of the problem into the equations themselves. A pressurized thick cylinder has a one-dimensional radial solution *only* in cylindrical coordinates; attempted in Cartesian coordinates the same problem is a coupled three-dimensional PDE with no simplification. Spherical cavities in infinite media (the Kirsch/Mindlin problems of §7.5), torsion of circular shafts (§7.2), and the spherical-wave solutions of elastodynamics all exploit this: symmetry-adapted coordinates reduce the PDE dimension and often make it integrable in closed form. The cost is the scale-factor bookkeeping of §4.2 — a trade every working mechanician makes repeatedly.

**Worked example — cylindrical strain-displacement check (unit audit).** For axisymmetric radial displacement u_r(r) in a cylinder, the hoop strain is ε_θθ = u_r/r (from ε_θθ = (1/r)∂u_θ/∂θ + u_r/r with u_θ = 0 and ∂/∂θ = 0). Dimension check: u_r [m] / r [m] = dimensionless ✓. If a thick-walled cylinder with inner radius a = 0.05 m, outer b = 0.10 m has radial displacement u_r(a) = 10 μm at the inner surface under internal pressure, the hoop strain there is 10×10⁻⁶/0.05 = 2×10⁻⁴ — a small strain, comfortably in the linear regime, which is precisely why the Lamé solution (an exact *elasticity* result, not a small-strain approximation of a nonlinear one) applies so widely in pressure-vessel design. The lesson: curvilinear kinematics + linear elasticity is a matched pair for axisymmetric problems — the geometry's symmetry is fully exploited and the strain stays small.

## 4.4 Variational calculus of fields

Continuum mechanics is unusually variational: its field equations can almost all be generated as Euler–Lagrange equations of scalar functionals.

**The Dirichlet principle.** Among all kinematically admissible displacement fields satisfying the essential boundary conditions, the true equilibrium minimizes the **total potential energy**

Π(**u**) = ∫_V W(ε(**u**)) dV − ∫_V ρ**b**·**u** dV − ∫_{∂V_t} **t̄**·**u** dA.

Setting δΠ = 0 for arbitrary δ**u** yields, after integration by parts, the Navier equation of equilibrium — the field equation is literally the stationarity condition of an energy. This is Level A for linear elasticity and extends to finite elasticity through the dead-load potential (with caveats about conservative vs. follower loads).

**The complementary (force) principle.** Dually, the true stress field maximizes complementary energy among statically admissible stress fields — the basis of limit analysis and of the force method in structural mechanics. The two principles bracket the exact solution: Π_min ≤ Π_exact ≤ Π*_max relations that make energy methods *bounds*, not approximations (§3.12).

**Rayleigh–Ritz and Galerkin preview.** Restricting Π to a finite-dimensional trial space (u = Σ a_k N_k(**x**)) turns the field problem into a quadratic algebra problem — the ancestor of the finite-element method. The Galerkin method is the weighted-residual generalization: require the PDE residual to be orthogonal to the same trial space. Both are stated here at formulation level; convergence theory, element design, and solver architecture belong to D42.

**Hamilton's principle for dynamics.** For time-dependent problems the action ∫(T − V)d t is stationary, yielding the elastodynamic equations — the same machinery that gives Newton's equations in analytical mechanics (D02) lifted to fields. Level A; src: [D09-B39], [D09-B52], [D09-B53].

**Constraints and Lagrange multipliers.** Incompressibility (J = 1, tr D = 0), incompressible plastic flow, and contact constraints are handled by Lagrange multipliers: constrained minimization of Π produces the multiplier field, identified with the pressure p for incompressibility. This is why rubber elasticity and incompressible plasticity introduce pressure as an independent field rather than deriving it from a bulk modulus — there is no finite K to compute it from. The mixed u–p formulation (displacement + pressure as independent variables) is the standard numerical realization, and its stability depends on the inf-sup condition — a subtlety deferred to D42 but flagged here because it explains why naive displacement-only elements fail for nearly incompressible materials.

**Historical note.** The variational formulation of elasticity is older than the differential one: Green's 1839 memoir (the same paper that introduced strain energy) essentially contained the Dirichlet principle in energy form, and Kirchhoff's 1850 plate theory was derived variationally. The differential-equation tradition of Navier–Cauchy and the energy tradition of Green–Clapeyron–Rayleigh ran in parallel for a century before the finite-element era unified them — a historiographical point that explains why "energy methods" and "equilibrium methods" are taught as separate subjects even though they are two faces of one variational structure.

## 4.5 PDE classification in elasticity

The field equations of continuum mechanics are partial differential equations, and their *type* — elliptic, hyperbolic, or parabolic — determines which solution methods, which boundary conditions, and which physical behavior apply. This classification is one of the deepest structural facts in the subject.

**The three canonical types.** A second-order PDE in two variables is elliptic (Laplace/Poisson: steady-state diffusion, elasticity equilibrium), hyperbolic (wave equation: propagation), or parabolic (heat equation: diffusion). In three dimensions the classification is by the signature of the principal symbol. The physical signatures are unmistakable:

- **Elliptic (elastostatics):** solutions are *smooth*, disturbances propagate *instantly* in the mathematical sense (a point load's effect is felt everywhere, decaying with distance), and the problem is well-posed with displacement *or* traction data on the whole boundary. The Navier equilibrium equation (λ + μ)∇(∇·**u**) + μ∇²**u** + ρ**b** = 0 is elliptic.
- **Hyperbolic (elastodynamics):** solutions are *wavelike*, information propagates at finite speeds (the P and S wave speeds c_L = √((λ + 2μ)/ρ), c_T = √(μ/ρ) of §7.7), and the Cauchy problem with initial displacement and velocity is well-posed.
- **Parabolic (diffusion-like limits):** creep, consolidation, and certain viscoelastic limits produce parabolic equations where disturbances diffuse rather than propagate.

**The elasticity-specific subtlety.** The Navier *dynamic* equation ρü = (λ + μ)∇(∇·**u**) + μ∇²**u** + ρ**b** is hyperbolic; dropping the inertia term ρü leaves the elliptic equilibrium equation — a *singular* perturbation: the static problem is not the dynamic problem with v = 0 in any naive sense, because boundary layers and wave reflections are lost. This is why "quasi-static" analysis is an approximation valid when loading timescales vastly exceed wave transit times — a condition quantified by the ratio of elastic wave speed to loading rate, standard in impact and seismic applications.

**Well-posedness and uniqueness.** For the elliptic elastostatic problem, uniqueness theorems (Kirchhoff–Clapeyron program, completed by Fredholm and refined through the twentieth century) guarantee a unique solution for positive-definite elastic constants under Dirichlet or sufficiently restrained traction conditions — except for the rigid-body modes that must be constrained. For the hyperbolic dynamic problem, existence and uniqueness follow from energy methods (the same Π that gives statics gives a conserved energy for dynamics). Failure of uniqueness signals bifurcation — buckling, localization — which is the mathematical doorway to the stability theory of Part 7 and 10 (Koiter, Level B; src: [D09-B29]).

**Worked example — wave speeds from elastic constants (unit audit).** For structural steel (E = 200 GPa, ν = 0.30, ρ = 7850 kg/m³), the isotropic relations give μ = G = E/[2(1+ν)] = 200/2.6 = 76.9 GPa and λ = Eν/[(1+ν)(1−2ν)] = 200×0.30/(1.30×0.40) = 115.4 GPa. The shear (S) wave speed is c_T = √(μ/ρ) = √(76.9×10⁹/7850) = √(9.80×10⁶) = 3130 m/s; the longitudinal (P) wave speed is c_L = √((λ+2μ)/ρ) = √((115.4 + 153.8)×10⁹/7850) = √(3.43×10⁷) = 5857 m/s. Unit check: Pa/(kg/m³) = (kg/(m·s²))/(kg/m³) = m²/s², square root → m/s ✓. The ratio c_L/c_T = 5857/3130 = 1.87 ≈ √(2(1−ν)/(1−2ν)) = √(2×0.70/0.40) = √3.5 = 1.87 ✓ — a consistency check that catches most algebraic slips. These are the speeds of §7.7's bulk waves; the Rayleigh surface wave travels slightly slower than c_T (~0.93c_T ≈ 2900 m/s), and the measured values in steel are in exactly this range (Level A for the formulas; Level B for the material constants).

**Why classification matters practically.** Elliptic problems are solved by boundary-integral and finite-element methods with global coupling; hyperbolic problems demand time-stepping and care with CFL-type stability conditions; parabolic problems need implicit time integration. Choosing the wrong formulation — e.g., treating a wave problem as static — produces answers that are not merely inaccurate but *meaningless*: the static solution has no wave content at all.

**The eigenvalue connection.** The same PDE machinery classifies the *vibration* problems of §7.8: separation of variables on the elastodynamic equation yields eigenvalue problems whose eigenvalues are the squared natural frequencies and whose eigenfunctions are the mode shapes. For a free-free elastic body the lowest six eigenvalues are zero — the rigid-body modes — and their exclusion is the continuum analogue of constraining rigid motion in the static problem. The classification of boundary conditions (which combinations yield self-adjoint, positive-definite eigenvalue problems) is precisely what guarantees real, non-negative squared frequencies; lossy or non-conservative boundary conditions break self-adjointness and produce complex frequencies — the mathematical origin of damping in structural vibrations.

**Singular perturbation and the quasi-static limit.** The limit ρü → 0 that sends hyperbolic dynamics to elliptic statics is singular in the precise asymptotic sense: the dynamic solution develops *boundary layers* of thickness ~c_L·τ (wave speed × loading time) near rapidly changing boundaries, and these layers carry the wave physics that the static solution simply lacks. When the loading time τ is much longer than the elastic transit time L/c_L across the body, the boundary layers are thin and the static solution is recovered in the interior — this is the quantitative content of "quasi-static," and it is the reason impact problems, blast loading, and seismic wave propagation cannot be treated by statics no matter how slowly the *average* load varies.

**Mixed and coupled types.** Real problems are rarely pure type: thermoelasticity couples the elliptic momentum equation to a parabolic heat equation; poroelasticity couples elasticity to a diffusion equation for pore pressure; viscoelasticity interpolates between elastic (hyperbolic in dynamics, elliptic in statics) and viscous (parabolic) behavior depending on the timescale. The classification therefore applies to the *principal part* of the coupled system, and the coupling terms determine whether the combined system is well-posed — a subtlety that becomes central in poroelasticity (geomechanics) and in the viscoelastic correspondence principle of §7.11.

**Figure 6 (description).** A classification table rendered as a figure: three columns (elliptic / hyperbolic / parabolic) against rows (prototype equation, solution character, information propagation, well-posed data, continuum-mechanics exemplar, numerical method family). The elastostatic Navier equation sits in the elliptic column, the elastodynamic equation in the hyperbolic column, and a creep/diffusion equation in the parabolic column; arrows annotate the singular limit ρü → 0 connecting hyperbolic to elliptic and the "information speed" contrast (finite vs. infinite in the mathematical model).

---

## Bridge statement

Part 3 is now complete: the conceptual vocabulary (fields, measures, symmetries, energies, and the precision catalog of §§3.11–3.12) is fixed. Part 4 has opened with the mathematical substrate — index notation, integral theorems, curvilinear coordinates, variational principles, and PDE classification — sufficient to state the governing equations rigorously. The next installment completes Part 4 (complex-variable methods, Fourier/spectral methods, Green's functions, homogenization mathematics, and the numerical-formulation preview) and opens Part 5, the systematic archive of balance laws and constitutive equations.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 3 COMPLETE; Part 4 §§4.1–4.5 complete
CURRENT CHAPTER:       Ch. 3 (complete), Ch. 4 (partial)
COMPLETED SECTIONS:    Part 3 §§3.9–3.12 (material symmetry classes & crystal
                       systems; energy concepts & dissipation; terminology
                       distinctions; misconceptions catalog);
                       Part 4 §§4.1–4.5 (tensor algebra & index notation;
                       multivariable calculus in continuum form; curvilinear
                       coordinates; variational calculus of fields; PDE
                       classification in elasticity)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.6–4.10 (complex variable methods; Fourier/
                       spectral methods; Green's functions; homogenization
                       math; numerical formulation preview); Part 5 all;
                       Parts 6–15
APPROXIMATE WORD COUNT: 7,086 this installment; cumulative ~16,617 of 75,000 (~22%)
SOURCES CONSULTED:     [D09-B14], [D09-B16], [D09-B22], [D09-B28], [D09-B29],
                       [D09-B36], [D09-B39], [D09-B41], [D09-B45], [D09-B47],
                       [D09-B48], [D09-B50], [D09-B51], [D09-B52], [D09-B53],
                       [D09-B59], [D09-B64], [D09-B71], [D09-B75]
EQUATIONS DOCUMENTED:  C_ijkl = λδ_ijδ_kl + μ(δ_ikδ_jl + δ_ilδ_jk);
                       E = μ(3λ+2μ)/(λ+μ), ν = λ/[2(λ+μ)], K = E/[3(1−2ν)];
                       W = ½λ(tr ε)² + μ ε:ε = ½K(tr ε)² + με′:ε′;
                       ε_ij = S_ijkl σ_kl (compliance); C′ = a⁴C transformation;
                       d(det A) = det A · tr(A⁻¹ dA); ∂J/∂F = JF⁻ᵀ;
                       Reynolds transport theorem; divergence theorem;
                       Π(u) = ∫W dV − ∫ρb·u dV − ∫t̄·u dA;
                       c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ);
                       orthotropic CFRP worked example (E_1=150 GPa etc.);
                       steel-bar strain-energy worked example (56.25 J)
IMPORTANT CONCEPTS ESTABLISHED: material symmetry group & Voigt matrices;
                       Laue classes; isotropic bounds −1≤ν≤0.5; strain energy
                       vs complementary energy; Clausius–Duhem dissipation;
                       10-item terminology precision catalog; 11-item
                       misconceptions catalog; elliptic/hyperbolic/parabolic
                       classification of elasticity equations; variational
                       principles as bounds; weak/Galerkin form origin
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D08, D10, D16, D17, D27, D28, D37,
                       D38, D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          none — this installment follows the Inst-02 continuity
                       record exactly (Part 3 completion + Part 4 opening).
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-04.md — Part 4 remainder:
                       §§4.6 complex variable methods for 2D elasticity
                       (Muskhelishvili potentials, Kolosov–Muskhelishvili,
                       Airy function preview), §4.7 Fourier/spectral methods
                       & special functions (Bessel, Legendre) for cylinders/
                       spheres, §4.8 Green's functions for elasticity
                       (Kelvin, Mindlin — statement level, derivation → D03),
                       §4.9 homogenization & multiscale mathematics
                       (two-scale expansion, RVE, Hill–Mandel condition),
                       §4.10 numerical formulation preview (weak form,
                       Galerkin, statement level — implementation → D42);
                       then open Part 5 (balance laws and constitutive
                       equations) per TOC §§5.1–5.3.
```
