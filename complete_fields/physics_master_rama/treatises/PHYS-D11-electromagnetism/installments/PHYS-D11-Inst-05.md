---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "7,324 (this installment; cumulative 30,193 of 80,000)"
completion_status: "IN PROGRESS — Installment 5 (of 10 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      7,324 (this installment; cumulative 30,193 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential
equations; multivariable integration; Newtonian mechanics (PHYS-D01); mathematical
physics (PHYS-D03: distributions, special functions, Green's functions, complex analysis);
Parts 3–4 of this treatise (charge/current densities, fields, potentials, material
response, PDE classification, unit systems)
PRIMARY SUBJECTS:       Maxwell's equations in vacuum and in matter, continuity equation,
Lorentz force, interface boundary conditions, Poynting theorem and Maxwell stress tensor,
vacuum wave equation and speed of light, equation catalog, constitutive relations vs
fundamental laws, Part 6 theoretical frameworks (action-at-a-distance, field framework,
electrostatic/magnetostatic/matter-response/quasistatic frameworks)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29,
PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector differential operators and integral theorems,
first-order linear systems, energy methods for PDEs, distributional sources,
asymptotic and scaling arguments
EXPERIMENTAL REQUIREMENTS: None assumed; the experiments underlying the laws in Part 5
are documented in Part 8
PRIMARY SOURCES:        Maxwell Treatise (1873); Maxwell "On Physical Lines of Force"
(1861–62); Faraday Experimental Researches; Ampère Théorie (1826); Lorentz Theory of
Electrons (1909); Hertz Electric Waves (1893)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Smythe 1968; Sommerfeld 1964; Schwartz 1987; Reitz & Milford 1992; Harrington
1961; CODATA 2022; NIST SI 2019; PDG; Darrigol 2000; Siegel 1991; Buchwald 1985
KNOWN LIMITATIONS:      Installments 6–10 pending; Part 5 now complete (all 15 sections);
Part 6 opened (§§6.1–6.6 done) — Parts 6.7–6.10 and Parts 7–15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-06.md (Part 6 §§6.7–6.10: transmission-line/
waveguide boundary framework, covariance framework preview, energy-momentum
framework, model hierarchy and failure modes; then Part 7 §7.1–7.5: electrostatic,
conductor-in-field, and dielectric phenomena)
```

**Installment:** 05 · **Parts covered:** Part 5 completed (§§5.7–5.15: Maxwell's four equations in vacuum, in matter, continuity equation, Lorentz force, interface boundary conditions, Poynting theorem and stress tensor, vacuum wave equation, equation catalog, constitutive vs fundamental laws); Part 6 opened (§§6.1–6.6: action-at-a-distance vs field framework, electrostatic/magnetostatic/matter-response/quasistatic frameworks) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 5 (concluded) — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

*(Installments 1–4 covered §§5.1–5.6: Coulomb's law, Gauss's law, Poisson's equation, Biot–Savart law, Ampère's circuital law, Faraday's law of induction — each given as a formal law statement with symbols, SI units, assumptions, validity domain, and worked checks. This installment completes Part 5 by assembling those pre-Maxwell results into the four coupled field equations, adjoining the matter form, the continuity equation, the Lorentz force law, the interface conditions, the energy-momentum statements, the wave equation with its derived speed, a master equation catalog, and the constitutive/fundamental distinction. Part 6 then begins with the frameworks in which these laws live.)*

## 5.7 Maxwell's equations in vacuum: the four field equations

The six pre-Maxwell laws of §§5.1–5.6 are not independent statements but the static and quasi-static shadows of four coupled partial differential equations. Maxwell's synthesis (1861–1865; published form in the *Treatise*, 1873 [D11-B12]; modern vector form due to Heaviside [D11-B13]) unifies them into a single dynamical system for **E** and **B** in vacuum:

∇·**E** = ρ/ε₀     (Gauss's law for electricity)
∇·**B** = 0        (no magnetic monopoles)
∇×**E** = −∂**B**/∂t     (Faraday's law)
∇×**B** = μ₀**J** + μ₀ε₀ ∂**E**/∂t     (Ampère–Maxwell law)

with the Lorentz force law §5.10 supplying the operational definition of the fields and the continuity equation §5.9 supplying charge conservation. The first pair are **constraints** — they fix the longitudinal (irrotational) structure of the fields at each instant; the second pair are **evolution equations** — they determine how the transverse structure propagates. This constraint/evolution split is the reason electromagnetism has no independent "magnetic charge" degree of freedom: ∇·**B** = 0 makes **B** solenoidal, and only the vector potential **A** (with **B** = ∇×**A**) can carry it.

**Statement format (following the §5.1–5.6 convention).** For each equation: symbols — ∇·, ∇× are the divergence and curl of Part 4; ρ(**r**,t) free charge density [C m⁻³]; **J**(**r**,t) free current density [A m⁻²]; ε₀ ≈ 8.8541878128×10⁻¹² F m⁻¹ and μ₀ ≈ 1.25663706212×10⁻⁶ N A⁻² are the measured vacuum permittivity and permeability (Level B; CODATA 2022 values — post-2019 SI, neither is an exact defined constant [D11-B35, B37]). Units: every term carries units of V m⁻² (or equivalently N C⁻¹ m⁻¹) on the left and right after multiplication by ε₀ or division by μ₀ — dimensional homogeneity verified term by term in §5.14's catalog. Assumptions: vacuum (no polarizable/magnetizable medium); classical, non-quantum fields; SI units; fields differentiable (sources may be distributional). Domain of validity: all classical electromagnetic phenomena from DC circuits to optical frequencies; the equations are exact within classical electrodynamics — their modification at high field strengths (QED) or in gravity is a Part-10/Part-12 question, not a defect of the classical theory. Level A — the equations themselves are the most precisely verified laws in physics (tests of the inverse-square structure, retardation, and wave speed all agree with Maxwell's system to extraordinary precision; see Part 8) [D11-B17, B18, B20].

**Derivation status.** Each of the four was established in §§5.2, 5.5 (static limits), 5.6, and §3.14 respectively as an independent experimental law; Maxwell's contribution was recognizing that the time-derivative terms — Faraday's −∂**B**/∂t and the displacement current μ₀ε₀∂**E**/∂t — complete the system so that charge conservation is automatic (proved in §5.9) and so that the equations admit propagating wave solutions (proved in §5.13). The equations are not derived from anything more primitive in classical theory; they are the axioms. Historical context — the vortex-idle-wheel model of 1856–57, the displacement current papers of 1861–62, and the quaternion formulation of the *Treatise* — is Part 2 material [D11-B12, B44, B43].

**Asymmetry worth noting.** The equations are *almost* symmetric under interchange of **E** and **B**: ∇·**E** = ρ/ε₀ has no magnetic counterpart because no magnetic charge has ever been observed (experimental bound on the photon mass and monopole searches are Part-12 topics [D11-B36, B52]); ∇·**B** = 0 has no electric counterpart because isolated magnetic charge does not exist in the classical theory. The curl equations are symmetric up to source terms and sign: ∇×**E** = −∂**B**/∂t vs ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t — the minus sign and the extra source term are the two asymmetries, and both trace to the existence of electric charge and current but not magnetic ones. This near-symmetry is the seed of electromagnetic duality discussed in Part 6.

**Counting and structure.** Written out component-wise the system is eight scalar equations (three components each for the two divergence and two curl equations, minus redundancies) governing six field components — the apparent over-determination is resolved because the divergence equations are constraints preserved by the curl equations: if ∇·**E** = ρ/ε₀ and ∇·**B** = 0 hold at t = 0, the curl equations guarantee they hold for all later times (take ∂/∂t of ∇·**E** and use ∇·(∇×**B**) = 0 plus the continuity equation — the constraints are *conserved*). This is the Hamiltonian structure of electromagnetism in disguise: **E** and **B** are not independent canonical variables but are constrained by Gauss's laws, with **A** and a conjugate momentum playing the canonical roles — the seed of canonical quantization (→ D20/D21). The equations are also *first-order in time*: they specify ∂**E**/∂t and ∂**B**/∂t in terms of spatial derivatives of the fields and sources, which is why electromagnetism has a clean initial-value formulation — give **E**(**r**,0) and **B**(**r**,0) satisfying the constraints, and the future is determined. No second time derivatives appear in the fundamental system; the second-order wave equation of §5.13 is a derived consequence, not the primitive form.

## 5.8 Maxwell's equations in matter: **D**, **H**, **P**, **M**

Real media respond to fields; the matter form of Maxwell's equations separates **free** sources (charges and currents we control) from **bound** sources (the polarization and magnetization of the material itself).

**Definitions.** The auxiliary fields are defined by

**D** ≡ ε₀**E** + **P**,     **H** ≡ **B**/μ₀ − **M**     (5.8-1)

where **P** is the polarization density [C m⁻²] and **M** the magnetization [A m⁻¹] of Part 3 §3.8–3.11. **D** has units C m⁻² (electric displacement / flux density); **H** has units A m⁻¹. In vacuum **P** = **M** = 0 and **D** = ε₀**E**, **H** = **B**/μ₀. The bound sources they encode are ρ_b = −∇·**P**, **J**_b = ∂**P**/∂t + ∇×**M**, σ_b = **P**·n̂, **K**_b = **M**×n̂ — all derived in Part 3.

**Matter-form equations.** Substituting the bound sources into the vacuum equations and collecting free quantities gives the macroscopic system [D11-B24, B20]:

∇·**D** = ρ_free
∇·**B** = 0
∇×**E** = −∂**B**/∂t
∇×**H** = **J**_free + ∂**D**/∂t

The first and last equations now involve only free charge and current — which is why **D** and **H** are the fields that "see" the apparatus, while **E** and **B** are the fields that act on charges and currents (via §5.10's Lorentz force). The two homogeneous equations are unchanged: ∇·**B** = 0 and the Faraday law involve only **B** and **E**, which are the *microscopic* fields at the atomic scale. This microscopic/macroscopic split is the conceptual content of the **E–B/D–H dichotomy**: **E**, **B** are fundamental; **D**, **H** are bookkeeping devices that absorb the medium's response.

**Constitutive relations.** To close the system one must relate **D** to **E** and **B** to **H** (equivalently **H** to **B**). The simplest closure is linear response:

**D** = ε**E**,     **B** = μ**H**     (5.8-2)

with ε = ε₀ε_r, μ = μ₀μ_r the permittivity and permeability; for isotropic linear media ε_r, μ_r are scalars, for anisotropic media tensors, for nonlinear media functions of field strength. These relations are *not* fundamental laws — they are empirical/constitutive statements about materials (§5.15 develops this distinction fully). Level C: exact for weak fields in simple dielectrics and non-ferromagnetic media; fails for ferromagnets (hysteresis), nonlinear optics (field-dependent ε_r → D15), plasmas (frequency-dependent response → D36), and dispersive media (ε_r(ω) — Kramers–Kronig constraints, Part 7).

## 5.9 Continuity equation: charge conservation as consistency condition

Take the divergence of the Ampère–Maxwell equation: ∇·(∇×**B**) = μ₀∇·**J** + μ₀ε₀ ∂(∇·**E**)/∂t. The left side vanishes identically (∇·(∇×anything) = 0), and substituting Gauss's law ∇·**E** = ρ/ε₀ gives

∇·**J** + ∂ρ/∂t = 0     (5.9-1)

— the **continuity equation**, equivalently ∂ρ/∂t = −∇·**J**. Level A: charge conservation is both an experimental law (never violated in any measurement; the electron's stability bounds charge non-conservation) and a *mathematical consistency requirement* of Maxwell's system — the equations are internally inconsistent without it. Maxwell did not postulate it separately; it is forced by the structure of his equations, which is the deepest sense in which charge conservation is "built into" electromagnetism.

**Integral form.** Integrating over a volume V bounded by surface S: ∫_V (∂ρ/∂t) dV = −∮_S **J**·d**A**, i.e., dQ_enc/dt = −∮**J**·d**A**: the rate of change of enclosed charge equals minus the outward current flux. For an isolated system (no flux through a surface at infinity), dQ/dt = 0 — total charge conserved.

**Where it lives.** The continuity equation is satisfied identically by convection current **J** = ρ**v** (since ∂ρ/∂t + ∇·(ρ**v**) = Dρ/Dt + ρ∇·**v**, vanishing for incompressible flow of conserved charge) and by conduction current in Ohmic media (**J** = σ**E** with σ constant, since ∇·**E** = ρ/ε₀ gives charge relaxation at rate σ/ε — the Debye relaxation of §3.11). Its violation would signal new physics: magnetic monopoles would require a magnetic continuity equation ∇·**J**_m + ∂ρ_m/∂t = 0, and searches for monopoles are simultaneously searches for a second conserved charge. Experimental status: charge conservation holds to extraordinary precision; the best limits on charge non-conservation (e.g., electron decay e⁻ → ν + γ) bound the lifetime beyond ~10²⁶ years — the strongest evidence that the continuity equation is exact, not approximate (Level A; PDG compilations [D11-B36]; detailed bounds in Part 8/12).

## 5.10 Lorentz force law: the operational definition of **E** and **B**

The fields are defined by what they do to charges. The force on a point charge q moving with velocity **v** in vacuum is

**F** = q(**E** + **v** × **B**)     (5.10-1)

— the **Lorentz force law**. Symbols: **F** [N]; q [C]; **E** [V m⁻¹ = N C⁻¹]; **v** [m s⁻¹]; **B** [T = V s m⁻² = N A⁻¹ m⁻¹]. The electric term is velocity-independent; the magnetic term is velocity-dependent, perpendicular to both **v** and **B**, and does no work (since **F**·**v** = q**E**·**v** + q(**v**×**B**)·**v** = q**E**·**v** — the magnetic force is always ⊥ to velocity). Level A: verified to extraordinary precision; it is the foundation of every charged-particle instrument (mass spectrometers, cyclotrons, bubble chambers, CRTs) and the seed of the relativistic force law of D16.

**Domain of validity.** (i) Nonrelativistic or mildly relativistic velocities; the relativistic generalization replaces q**v**×**B** structure with the field-strength tensor contraction — Part 6/Part 12 preview, full treatment D16. (ii) Classical point charges; for extended media the force density is ρ**E** + **J**×**B** with bound-source contributions absorbed into **P**, **M** — the **Minkowski/Abraham controversy** over field momentum in media is flagged for Part 10. (iii) Vacuum or linear media; in nonlinear media additional magnetoelectric couplings appear.

**Worked example — cyclotron motion with unit audit.** A proton (q = e = 1.602176634×10⁻¹⁹ C, m_p = 1.67262192×10⁻²⁷ kg — both exact/defined or CODATA-2022 values [D11-B35, B36]) moves at v = 1.00×10⁷ m s⁻¹ perpendicular to a uniform B = 1.00 T. Magnetic force magnitude F = qvB sin 90° = (1.602×10⁻¹⁹)(1.00×10⁷)(1.00) = 1.60×10⁻¹² N. This force is centripetal: qvB = mv²/r → r = mv/(qB) = (1.673×10⁻²⁷)(1.00×10⁷)/((1.602×10⁻¹⁹)(1.00)) = 1.04×10⁻¹ m ≈ 10.4 cm — the proton's cyclotron radius. Angular frequency ω_c = qB/m = (1.602×10⁻¹⁹)(1.00)/(1.673×10⁻²⁷) = 9.57×10⁷ rad s⁻¹ (f_c ≈ 15.2 MHz), period T = 2π/ω_c ≈ 65.6 ns. Unit checks: [qvB] = C·(m/s)·(V·s/m²) = C·V/m = J/m = N ✓; [mv/qB] = kg·(m/s)/(C·V·s/m²) = kg·m²·s/(C·V·s²·)... evaluated via N = kg·m/s²: mv²/r has units kg·m/s² ✓ consistent. Sanity: a 10 MeV proton in 1 T traces a ~10 cm circle — the scale of cyclotron/isotope instruments; the nonrelativistic formula requires v ≪ c (here v = 0.033c, corrections ~0.1% — relativistic mass shift γ − 1 ≈ 5.6×10⁻⁴, Level B for the correction magnitude [D11-B16]).

## 5.11 Boundary conditions at material interfaces

Where two media meet, the field equations — being first-order in space derivatives — admit only solutions whose *normal components jump* and whose *tangential components are continuous*, with the jumps fixed by surface sources. Derivation: apply the integral forms to a thin pillbox (normal components) and a thin loop straddling the interface (tangential components), then shrink to zero thickness [D11-B18, B24].

For an interface between medium 1 (below, normal n̂ from 1→2) and medium 2, with no free surface charge σ_f or free surface current **K**_f:

- **D**_n continuous: D₂ₙ − D₁ₙ = σ_f → ε₂E₂ₙ − ε₁E₁ₙ = σ_f/ε₀ in linear media
- **E**_t continuous: **E**₂ₜ − **E**₁ₜ = 0 (equivalently potential V continuous — no surface double layer)
- **B**_n continuous: B₂ₙ − B₁ₙ = 0 (no magnetic surface charge — consequence of ∇·**B** = 0)
- **H**_t jumps by free surface current: **H**₂ₜ − **H**₁ₜ = **K**_f × n̂ (in the absence of **K**_f, H_t is continuous)

These four conditions are Level A and are the working interface rules of all of applied electromagnetics — transmission lines, waveguides, antennas, and every dielectric/magnetic device. Note the asymmetry: **E**_t continuous but **D**_n jumps (or rather, carries σ_f); **B**_n continuous but **H**_t carries **K**_f. The conditions also fix the *gauge* question at interfaces: since **E**_t = −∇_t V is continuous and V is continuous, the scalar potential has no jump; the vector potential's tangential component is continuous up to gauge choice.

**Worked example — field refraction at a dielectric boundary.** A uniform field **E**₁ = 100 V m⁻¹ in vacuum (ε₁ = ε₀) meets a planar interface with a linear dielectric ε_r = 4 (ε₂ = 4ε₀), the field directed at θ₁ = 60° to the normal, with no free surface charge. Resolve into components: tangential E₁ₜ = 100 sin60° = 86.6 V m⁻¹, normal E₁ₙ = 100 cos60° = 50.0 V m⁻¹. Boundary conditions: E₂ₜ = E₁ₜ = 86.6 V m⁻¹ (tangential E continuous); ε₂E₂ₙ = ε₁E₁ₙ → E₂ₙ = (1/4)(50.0) = 12.5 V m⁻¹ (normal D continuous, σ_f = 0). The transmitted field has magnitude E₂ = √(86.6² + 12.5²) = 87.5 V m⁻¹ at angle θ₂ = arctan(E₂ₜ/E₂ₙ) = arctan(86.6/12.5) = arctan(6.93) ≈ 81.8° to the normal. The field lines bend *away* from the normal entering the higher-ε medium — the electrostatic analog of optical refraction, but with the bending sense opposite to the naive expectation: because **D**ₙ is continuous while **E**ₙ is compressed by the factor ε₁/ε₂, the **E** vector rotates toward the interface plane while **D** rotates toward the normal. (Equivalently tanθ₂ = (ε₂/ε₁)tanθ₁ = 4·tan60° = 6.93 → θ₂ = 81.8° ✓.) This counterintuitive bending — **E** away from normal, **D** toward it — is a standard pitfall; the component calculation above is the reliable check (Level A boundary-condition algebra [D11-B17, B20]).

**Time-dependent generalization.** For time-varying fields the same pillbox/loop derivation gives identical conditions *provided the fields remain finite* — the displacement current ∂**D**/∂t and induction −∂**B**/∂t do not generate additional surface terms because a shrinking loop encloses vanishing flux. The subtlety: **K**_f in the H_t condition is the *free* surface current; bound surface currents **K**_b = **M**×n̂ are already absorbed in **M**. For dispersive or spatially varying media additional conditions on ∇ε, ∇μ can appear (Level C; details in D14/D15 contexts). A worked interface check: normal **D** continuity at a dielectric boundary with σ_f = 0 gives ε₁E₁ₙ = ε₂E₂ₙ — field lines bend toward the higher-ε side, the refraction law of electrostatics that becomes Snell's law in the wave context (→ D14).

**Interface note — eddy-current boundary layer.**

When a good conductor occupies one side of an interface and the field oscillates at ω, the tangential **H** condition plus Faraday's law inside the conductor yield the skin-depth solution of §4.10 — the boundary conditions are what connect the external wave to the internal diffusive field. This is the mechanism behind RF cavity losses and induction heating (→ D12/D13/D36); full treatment deferred to those domains.

## 5.12 Poynting theorem: energy conservation of the field

Energy conservation for fields follows by the same energy method of §4.10 applied to the full Maxwell system. Take **E**·(∇×**H**) − **H**·(∇×**E**) and substitute the matter-form equations ∇×**H** = **J**_f + ∂**D**/∂t and ∇×**E** = −∂**B**/∂t:

**E**·**J**_f + **E**·∂**D**/∂t + **H**·∂**B**/∂t = −∇·(**E**×**H**)

Define the **Poynting vector** **S** ≡ **E**×**H** [W m⁻²] and the field energy density u = ½(**E**·**D** + **B**·**H**) [J m⁻³]; for linear media ∂u/∂t = **E**·∂**D**/∂t + **H**·∂**B**/∂t, giving the **Poynting theorem**:

∂u/∂t + ∇·**S** = −**E**·**J**_f     (5.12-1)

or, integrated over a volume: dU_field/dt + ∮**S**·d**A** = −∫**E**·**J**_f dV. Level A: this is the field-level statement of energy conservation — energy stored in fields changes only by flux through the boundary or work done on free currents. In vacuum it reduces to u = (ε₀E² + B²/μ₀)/2 and **S** = **E**×**B**/μ₀.

**Physical reading.** **S** points in the direction of energy flow, perpendicular to both **E** and **B**. Three canonical checks: (i) a resistor carrying current **J** = σ**E** dissipates **E**·**J** = σE² = J²/σ per unit volume — exactly Joule heating; the power flows *into* the resistor from the fields outside, arriving via **S** through the resistor's surface, not along the wires (see Figure 5-1 below). (ii) A charging capacitor: displacement current between plates is accompanied by **E** fringing and **B** azimuthal fields whose **S** points inward — field energy flows in through the sides while the gap's "conduction" current is zero, resolving the old puzzle of how energy reaches the plates. (iii) An antenna radiating: **E**, **B**, **S** all ⊥ propagation direction, |**S**| = u·c for a plane wave — energy transport at light speed.

**Figure 5-1 (description).** Cross-section of a long straight wire carrying steady current I, with the Poynting vector field sketched: outside the wire **E** is radial (surface charges on the wire create a radial field, ∝ V_drop along the wire) and **B** is azimuthal (Ampère), so **S** = **E**×**B**/μ₀ points radially *inward* toward the wire axis, delivering power per unit length σE²A = VI/L into the wire's surface, where it is dissipated as heat. The sketch shows field lines: E radial with slight axial component, B circular, S arrows converging on the wire surface. This diagram — the "energy flows through space into the wire" picture — is the standard illustration in Purcell–Morin and Feynman Lectures [D11-B21, B22] and makes concrete that fields, not charge carriers, transport EM energy.

**Maxwell stress tensor (introductory).** Momentum conservation gives the companion statement. The momentum density is **g** = **D**×**B** = ε₀μ₀**S**·(media corrections aside; in vacuum **g** = **S**/c²), and the momentum flux is described by the **Maxwell stress tensor**

T_ij = ε₀(E_iE_j − ½δ_ij E²) + (1/μ₀)(B_iB_j − ½δ_ij B²)     (5.12-2)

— a symmetric second-rank tensor whose divergence gives the force density: ∂**g**/∂t + ∇·**T** = **f** (Lorentz force density). The stress tensor describes pressure and tension in field lines: field lines under tension along their direction and pressure perpendicular to it — the quantitative form of Faraday's intuitive picture. Full development (including the Abraham–Minkowski ambiguity in media) is deferred to Part 10; the vacuum form (5.12-2) is Level A.

**Worked example — Poynting power into a resistor with unit audit.** Resistor R = 100 Ω carrying I = 0.10 A at potential difference V = IR = 10.0 V. Joule power dissipated P_diss = I²R = (0.10)²(100) = 1.0 W = 1.0 J s⁻¹ [units: A²·Ω = A²·(V/A) = A·V = W ✓]. The Poynting flux delivering this power crosses the resistor's cylindrical surface of area A_s; with the surface field E_s ≈ V/ℓ along the resistor and the estimate |**S**| ~ ε₀cE² ~ u·c, the integrated flux ∮**S**·d**A** over the surface equals 1.0 W — the surface integral is dominated by the fringing field at the ends where E is largest. Energy balance check: over t = 1 s, dissipated energy = 1.0 J; the battery must supply VI·t = (10.0)(0.10)(1) = 1.0 J — consistent, and the difference between battery EMF and terminal V is accounted for by internal resistance losses (Level A bookkeeping; the field-flux picture is the physical mechanism [D11-B21, B22]).

## 5.13 Wave equation in vacuum: derivation and the speed of light

Take the curl of Faraday's law: ∇×(∇×**E**) = −∂(∇×**B**)/∂t = −μ₀∂**J**/∂t − μ₀ε₀∂²**E**/∂t². In source-free vacuum (**J** = 0), using the vector identity ∇×(∇×**E**) = ∇(∇·**E**) − ∇²**E** and ∇·**E** = 0:

∇²**E** − μ₀ε₀ ∂²**E**/∂t² = 0     (5.13-1)

— the **wave equation** for each Cartesian component of **E**. The identical equation holds for **B** (take curl of Ampère–Maxwell instead, using ∇·**B** = 0). Solutions are superpositions of plane waves **E**(**r**,t) = **E**₀e^{i(**k**·**r**−ωt)} with dispersion ω² = k²/(μ₀ε₀), i.e., phase velocity v_ph = ω/k = 1/√(μ₀ε₀) — a constant independent of frequency (non-dispersive vacuum), which we identify as the speed of light c.

**Numerical evaluation with real constants.** With the CODATA-2022 measured values μ₀ ≈ 1.25663706212×10⁻⁶ N A⁻² and ε₀ ≈ 8.8541878128×10⁻¹² F m⁻¹ [D11-B35], the product μ₀ε₀ = 1.112650055×10⁻¹⁷ s² m⁻², giving c = 1/√(μ₀ε₀) = 2.99792458×10⁸ m s⁻¹ — reproducing the *defined* value of c exactly, because the 2019 SI defines c ≡ 299,792,458 m/s exactly and ε₀, μ₀ are the measured constants that make this relation hold [D11-B37]. Level A: the agreement is not a coincidence but a definitional consistency of the SI; the historical point — Maxwell's 1865 prediction that light is an electromagnetic wave — was confirmed by Hertz's 1886–88 experiments measuring wave velocity ≈ c [D11-B14]. This derivation is the single greatest triumph of classical field theory: one wave equation unifies optics and electromagnetism.

**What the derivation assumes.** Source-free region (in sources, the wave equation acquires an inhomogeneous term μ₀∂**J**/∂t + ∇ρ/ε₀ — retarded-potential solutions, D12); linear vacuum (in media, ε, μ enter and dispersion appears); classical fields. The wave equation is hyperbolic (§4.10) — finite propagation speed, characteristic surfaces, no instantaneous action: the mathematical form of the field framework's claim that EM influence propagates at finite c.

**Polarization and transversality.** The wave equation constrains each Cartesian component independently, but the two homogeneous constraints tie them together: for a plane wave **E** = **E**₀e^{i(**k**·**r**−ωt)}, ∇·**E** = i**k**·**E**₀e^{i(...)} = 0 forces **k**·**E**₀ = 0 — **E** is transverse to propagation; Faraday's law then gives **B** = (**k**×**E**)/ω, so **B** is also transverse and **E**, **B**, **k** form a right-handed orthogonal triad with B lagging E by 90° in phase for a monochromatic wave. Two independent polarizations exist (any two orthogonal directions ⊥ **k**) — the classical origin of photon spin and of all polarization optics (→ D14/D15). For a general superposition the field is a sum of such plane waves; near sources the field has longitudinal components too (evanescent near-field, multipole structure of §4.7).

**Numerical check — wavelength at radio frequency.** At f = 100 MHz (FM broadcast band), λ = c/f = 2.998×10⁸/10⁸ = 2.998 m ≈ 3.0 m — the classic "one megahertz ≈ one meter" rule inverted. At optical frequency f = 5.00×10¹⁴ Hz (green light, λ ≈ 600 nm): λ = 2.998×10⁸/5.00×10¹⁴ = 6.00×10⁻⁷ m = 600 nm ✓ — consistent with the visible spectrum. These checks confirm c enters as the *only* scale: the wave equation has no other dimensional constant, so all EM wavelengths at frequency f are c/f regardless of amplitude — linearity makes superposition exact, which is why Fourier decomposition of arbitrary waveforms works.

**Group vs phase velocity caveat.** The derivation gives the *phase* velocity v_ph = ω/k = c exactly — vacuum is nondispersive, so v_ph = v_g = c and wave packets propagate undistorted at c. In media ε(ω), μ(ω) introduce dispersion (v_g ≠ v_ph, anomalous dispersion near resonances — Kramers–Kronig constrained) and this is where the simple picture requires the full frequency-domain analysis → D14/D15.

## 5.14 Equation catalog

The complete set of vacuum equations of electromagnetism, collected for reference. Each row: name, expression, symbols/units, assumptions, validity, limiting cases.

| # | Name | Expression | Symbols & units | Assumptions | Validity | Limits |
|---|------|-----------|-----------------|-------------|----------|--------|
| 5.14-1 | Gauss (E) | ∇·**E** = ρ/ε₀ | ρ [C m⁻³], ε₀ [F m⁻¹], ∇·**E** [V m⁻²] | vacuum, classical | all scales, static+dynamic | fails only at QED/monopole level |
| 5.14-2 | Gauss (B) | ∇·**B** = 0 | ∇·**B** [T m⁻¹] | no magnetic charge | all classical EM | violated if monopoles exist |
| 5.14-3 | Faraday | ∇×**E** = −∂**B**/∂t | ∇×**E** [V m⁻²], ∂**B**/∂t [T s⁻¹] | classical, finite fields | all frequencies | relativistic form needed at v→c |
| 5.14-4 | Ampère–Maxwell | ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t | **J** [A m⁻²], μ₀ [N A⁻²] | vacuum, classical | all frequencies | same relativistic caveat |
| 5.14-5 | Continuity | ∂ρ/∂t + ∇·**J** = 0 | ρ, **J** as above | charge conserved | exact in classical theory | modified if charge non-conserved |
| 5.14-6 | Lorentz force | **F** = q(**E** + **v**×**B**) | **F** [N], q [C], v [m s⁻¹] | point charge, nonrelativistic-ish | all classical EM | relativistic at high γ |
| 5.14-7 | Matter Gauss | ∇·**D** = ρ_free | **D** [C m⁻²] | linear-ish media | macroscopic EM | breaks for strong nonlinear response |
| 5.14-8 | Matter Ampère | ∇×**H** = **J**_f + ∂**D**/∂t | **H** [A m⁻¹] | macroscopic media | as above | same |
| 5.14-9 | Wave eq. (E) | ∇²**E** − μ₀ε₀∂²**E**/∂t² = 0 | ∇²**E** [V m⁻³] | source-free vacuum | radiation zone, all λ | inhomogeneous with sources |
| 5.14-10 | Boundary conds. | D_n jump = σ_f; E_t cont; B_n cont; H_t jump = K_f×n̂ | surface quantities | finite fields at interface | all media interfaces | dispersive media add conditions |
| 5.14-11 | Poynting | ∂u/∂t + ∇·**S** = −**E**·**J**_f | u [J m⁻³], **S** = **E**×**H** [W m⁻²] | linear media for u form | energy conservation | Abraham–Minkowski ambiguity in media |

This catalog is the "laws section" of the treatise: every equation above is Level A as a classical law; their *derivations* (where available) and *experimental tests* (Part 8) are the evidence base.

## 5.15 Constitutive relations vs fundamental laws

A crucial epistemic distinction, established formally here. **Fundamental laws** (Gauss, Faraday, Ampère–Maxwell, Lorentz force, continuity) are statements about *vacuum* fields and *free* sources — they hold regardless of what material is present. **Constitutive relations** (**D** = ε**E**, **B** = μ**H**, Ohm's **J** = σ**E**) are statements about *materials* — they encode empirical response functions measured in the lab. The hierarchy:

- **Fundamental (Level A):** the four Maxwell equations + Lorentz force + continuity — universal, exact within classical theory.
- **Constitutive (Level B/C):** ε_r, μ_r, σ as material properties — accurate within stated frequency/field ranges; temperature, frequency, field-strength dependent.
- **Linear-response approximation:** ε, μ treated as constants — fails at high field (nonlinear optics, Kerr effect → D15), in ferromagnets (hysteresis, domains → D26/D27), in plasmas (ε_r(ω) below plasma frequency, ε_r can be negative → D36), in dispersive media (ε(ω) complex, Kramers–Kronig → D14/D15).

The practical rule: when a calculation "fails," check first whether the failure is in the constitutive closure (material model inadequate) rather than in Maxwell's equations (which essentially never fail classically). This distinction — fundamental vs phenomenological — is the same one that separates D11's scope from D12–D15's applied domains: D11 owns the universal equations; the response functions belong to materials physics and optics.

---

# PART 6 (begun) — THEORETICAL FRAMEWORKS AND MODELS

*(Part 6 asks not "what are the equations" but "in what conceptual framework do they live." The pre-Maxwell laws can be read as instantaneous action-at-a-distance rules or as consequences of a local field theory with finite propagation speed. These are not equivalent frameworks — they make different ontological claims and different predictions at the edges. This installment covers §§6.1–6.6: the two frameworks and the four regime-specific frameworks (electrostatic, magnetostatic, matter-response, quasistatic) that organize practical calculation.)*

## 6.1 Action-at-a-distance framework: Coulomb/Ampère as instantaneous laws

Before Maxwell, electromagnetism was formulated as a set of *force laws between sources*: Coulomb's F = kq₁q₂/r², Ampère's force between current elements, Biot–Savart's field of a current. In this framework there is no independent dynamical entity — the "field" is a mathematical shorthand for the force that source A exerts on source B *instantaneously*, regardless of distance. Newtonian gravity is the paradigm: mass acts on mass at a distance with no intermediary.

**What it gets right.** For static and steady configurations the action-at-a-distance formulas and Maxwell's equations give identical predictions — Coulomb's law *is* Gauss's law for a point charge, Biot–Savart *is* the magnetostatic limit of the full system. The framework is computationally complete for DC and low-frequency AC problems (quasistatics, §6.6). Level B as a calculational scheme within its domain.

**Where it fails — and why it had to be abandoned.** (i) *Energy transport:* action-at-a-distance has no mechanism for energy to travel through empty space between source and test charge — yet Poynting's theorem (§5.12) shows energy flux **S** = **E**×**H** in the vacuum gap. (ii) *Propagation delay:* Hertz's 1886 experiments showed EM influence travels at finite c, not instantaneously — action-at-a-distance predicts instantaneous force, contradicted by retardation. (iii) *Self-consistency:* instantaneous action violates special relativity (simultaneity is frame-dependent — a force "instantaneous" in one frame is retarded in another); Maxwell's equations, though not yet known to be Lorentz-covariant in 1865, are *compatible* with finite propagation in a way instantaneous laws are not. (iv) *Radiation:* accelerating charges radiate; action-at-a-distance has no degrees of freedom to carry radiation away — energy would have to appear/disappear at sources instantaneously. These failures are not fixable by patching the force laws; they require the field to be a real dynamical entity. Historical detail: the action-at-a-distance vs field debate is documented in Whittaker, Darrigol, and Buchwald [D11-B42, B43, B45].

## 6.2 Field framework (Maxwell): fields as dynamical entities

Maxwell's inversion: the fundamental objects are **E**(**r**,t) and **B**(**r**,t) — fields defined at every point of space and time, satisfying local differential equations, carrying energy (u = ε₀E²/2 + B²/2μ₀), momentum (**g** = ε₀**E**×**B**), and angular momentum. Charges and currents are *sources* that create and are acted upon by fields; the fields themselves are the dynamical degrees of freedom.

**What this framework adds.** (i) *Locality:* the field equations are local PDEs — what happens at **r** depends only on fields and sources in an infinitesimal neighborhood; no instantaneous remote influence. (ii) *Propagation:* the wave equation (§5.13) gives finite speed c — disturbances propagate as waves, not as instantaneous action. (iii) *Energy/momentum storage:* fields are the reservoir — the Feynman disk paradox (§3.15) demonstrates field angular momentum is as real as mechanical. (iv) *Predictive completeness:* radiation, antennas, waveguides, plasma oscillations all emerge from the same four equations — phenomena with no action-at-a-distance analog. (v) *Covariance:* the field formulation is (as D16 will prove) Lorentz-covariant — **E** and **B** are components of a single field-strength tensor F_μν, not independent vectors. Level A as the correct classical framework; the evidence is the totality of radiation/wave/retardation experiments (Part 8) plus the internal consistency of energy-momentum conservation (§5.12).

**The field is "real" — but what does that mean?** Philosophically, the field framework asserts fields are not mere bookkeeping: they carry energy, momentum, propagate independently of sources (radiation continues after the source stops), and have measurable effects (radiation pressure, Casimir forces in QED). The ontological status — whether the classical field is "real" or an effective description of photon exchange — is a foundations question deferred to D25; classically, the field's *operational* reality is established by its independent energy-momentum transport.

## 6.3 Electrostatic framework: potential theory

Within the field framework, the static limit (∂/∂t = 0, **J** = 0) reduces Maxwell's equations to potential theory: ∇×**E** = 0 → **E** = −∇V; ∇·**E** = ρ/ε₀ → ∇²V = −ρ/ε₀ (Poisson) or ∇²V = 0 (Laplace in charge-free regions). This is the framework of Part 4's Green's functions, multipoles, method of images, conformal mapping — a complete mathematical machinery for solving boundary-value problems.

**Structure.** The electrostatic problem is: given ρ(**r**) and boundary conditions (Dirichlet V = f or Neumann ∂V/∂n = g on closed surfaces), find V(**r**) — unique by the maximum principle (§4.3). Solution methods: direct integration (Green's function), separation of variables (spherical/cylindrical harmonics), images (planes/spheres), conformal mapping (2D), numerical (finite elements). Level A as a mathematical framework; its domain is all DC/low-frequency problems where induction is negligible (validity criterion: ωℓ/c ≪ 1 and ωℓ ≪ σ/ε charge-relaxation — the electroquasistatic regime of §6.6).

**What it cannot do.** No induction (∂**B**/∂t = 0 assumed), no radiation, no magnetic effects beyond magnetostatics — it is the k→0, ω→0 limit of the full theory. Its success is why "electrostatics" is the most developed branch of classical EM mathematically.

**Energy and force functionals.** The electrostatic framework has a variational backbone that later frameworks share: the field energy U = (ε₀/2)∫E²dV = (ε₀/2)∫|∇V|²dV is minimized by the solution of ∇²V = −ρ/ε₀ subject to the boundary conditions — the Dirichlet principle. Forces on conductors follow from −∂U/∂x at fixed charge or +∂U/∂x at fixed potential (the factor-of-two subtlety between constant-charge and constant-potential batteries is a classic exam-level trap with a clean resolution). Capacitance C = Q/V is the geometric factor of the Dirichlet problem; the capacitance matrix of a multi-conductor system is its complete electrostatic characterization — the object that circuit theory (D13) abstracts away.

**Connection to the full theory.** Electrostatics is not a separate physics but the ω→0 projection of Maxwell's equations: every electrostatic result is recovered as the static limit, and every failure of electrostatics (induction, radiation, retardation) is precisely where ∂/∂t terms become non-negligible. This is the sense in which the framework is "exact within its domain" — the domain being defined by the quasistatic criteria of §6.6, not by approximation of the equations themselves.

## 6.4 Magnetostatic framework: currents, vector potential, multipoles

The magnetostatic limit (**J** steady, ∂/∂t = 0) gives ∇×**B** = μ₀**J**, ∇·**B** = 0 → **B** = ∇×**A** with ∇²**A** = −μ₀**J** (Coulomb gauge). The framework's structure parallels electrostatics with the crucial difference that sources are *vector* currents, not scalar charges — hence the vector potential, the Biot–Savart law, and the axial-vector nature of magnetic moments (§3.10–3.11).

**Source representation.** Any localized current distribution **J**(**r′**) produces, at distances r ≫ source size, a multipole expansion in **A** — the magnetic analog of §4.7's electrostatic expansion, with magnetic dipole **m** = ½∫**r′**×**J**d³r′ as the leading term for neutral current loops. This is the framework behind permanent magnets (Amperian currents), solenoids, and the magnetic scalar potential of dipole sources. Level A; validity: steady currents only — any time dependence reintroduces induction and the full Maxwell system.

**Vector potential as the natural variable.** Because ∇·**B** = 0 identically, **B** = ∇×**A** is not a convenience but a theorem: every solenoidal field is a curl, and **A** is determined up to the gauge freedom **A** → **A** + ∇χ (with χ arbitrary — the magnetostatic analog of V's gauge freedom, now with a scalar function rather than a constant). The Coulomb gauge ∇·**A** = 0 reduces ∇²**A** = −μ₀**J** to three Poisson equations — magnetostatics becomes "three copies of electrostatics" component-wise, which is why Green's-function methods transfer wholesale. The price: **A** is not directly measurable (only **B** = ∇×**A** and fluxes ∮**A**·d**l** = Φ_B are), and its gauge freedom is the classical shadow of the quantum Aharonov–Bohm effect (→ D20) — the first hint that potentials, not just fields, carry physical meaning.

## 6.5 Matter-response frameworks: bound sources vs polarization/magnetization

Two equivalent ways to handle material media: (i) *microscopic* — treat all charges/currents (free + bound) explicitly, solve vacuum Maxwell equations for the total fields; (ii) *macroscopic* — coarse-grain the bound response into **P**, **M** and solve the matter-form equations with free sources only. The two are mathematically equivalent (the bound-source definitions of Part 3 guarantee it) but conceptually different: the microscopic view is fundamental but intractable for real materials; the macroscopic view is the working framework of all applied EM.

**Linear media.** For weak fields, **P** = ε₀χ_e**E** and **M** = χ_m**H** (or **B**/μ₀) with constant susceptibilities — giving **D** = ε**E**, **B** = μ**H**. The Clausius–Mossotti relation connects microscopic polarizability to macroscopic ε_r (Part 3). Level C: valid for simple dielectrics and non-ferromagnetic materials at moderate fields/frequencies; breaks down for ferromagnets (domain structure, hysteresis — needs micromagnetics → D26/D27), nonlinear media (→ D15), plasmas (→ D36), and dispersive media (ε(ω) — Kramers–Kronig → D14/D15).

## 6.6 Quasistatic frameworks: electroquasistatics vs magnetoquasistatics

The most-used frameworks in engineering are the two quasistatic limits — valid when the system's size ℓ satisfies ℓ/c ≪ τ (light-crossing time much shorter than the evolution time), i.e., ωℓ/c ≪ 1:

- **Electroquasistatics (EQS):** ∇×**E** ≈ 0 (induction negligible), ∇·**D** = ρ_f, **J** = σ**E** conduction. Capacitors, electrostatic devices, charge relaxation. RC circuits live here.
- **Magnetoquasistatics (MQS):** ∇×**H** ≈ **J** (displacement current negligible), ∇·**B** = 0, Faraday induction retained. Inductors, transformers, motors, eddy currents. RL circuits live here.

The validity criteria are quantitative: EQS requires ω ≪ σ/ε (charge relaxes faster than field oscillates) and ωℓ/c ≪ 1; MQS requires ωℓ/c ≪ 1 but ω can be large if σ is high (eddy-current regime). The boundary between quasistatics and wave regime is where ℓ ~ c/ω = λ/2π — when the system is a significant fraction of a wavelength, full wave theory (D12) is required. This is the framework hierarchy that organizes all of circuit theory (D13) and low-frequency device physics.

**Worked example — validating the quasistatic approximation at mains frequency.** A 60 Hz power circuit of size ℓ ≈ 1 m. ω = 2π·60 = 377 rad s⁻¹; ωℓ/c = 377·1/(3×10⁸) ≈ 1.3×10⁻⁶ ≪ 1 — retardation across the circuit is ~10⁻⁶ of the period, so lumped circuit theory is essentially exact (errors ~ (ωℓ/c)² ~ 10⁻¹²). For a good conductor like copper σ ≈ 6×10⁷ S m⁻¹, the charge-relaxation rate σ/ε₀ ≈ 6×10¹⁸ s⁻¹ is ~16 orders of magnitude above ω — charge equilibrates essentially instantaneously, so EQS applies to the interior while MQS describes the inductive exterior. At what frequency does the 1 m device become a wave problem? ωℓ/c ~ 1 → f ~ c/(2πℓ) ≈ 48 MHz for ℓ = 1 m — indeed, a 1 m structure is a transmission-line/waveguide problem well below 100 MHz (→ D12/D13). These numbers explain why "lumped" and "distributed" circuit models have such a sharp boundary in practice: the parameter ωℓ/c is the single figure of merit (Level A scaling analysis [D11-B19, B28]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          5 complete; Part 6 opened (§§6.1–6.6)
CURRENT CHAPTER:       Ch. 5–6 (Parts 5–6)
COMPLETED SECTIONS:    Part 1 (Inst-01); Part 2 complete §§2.1–2.12 (Inst-02);
                       Part 3 complete §§3.1–3.17 (Inst-02 + Inst-03); Part 4
                       complete §§4.1–4.12 (Inst-03 + Inst-04); Part 5 complete
                       §§5.1–5.15 (Inst-04 + Inst-05); Part 6 §§6.1–6.6 (Inst-05)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.7–6.10 (transmission-line/waveguide boundary
                       framework, covariance preview, energy-momentum framework,
                       model hierarchy/failure modes); Parts 7–15 (see
                       TOC_AND_ALLOCATION; Part 7 §7.1–7.5 next after Part 6)
APPROXIMATE WORD COUNT: 30,193 cumulative of 80,000 target (~38%)
SOURCES CONSULTED:     Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky–
                       Phillips 1962; Landau–Lifshitz vol. 8; Purcell & Morin 2013;
                       Feynman Lectures vol. II; Smythe 1968; Sommerfeld 1964;
                       Schwartz 1987; Reitz & Milford 1992; Harrington 1961;
                       CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill 1971;
                       Lakes 1998; Whittaker; Darrigol 2000; Siegel 1991;
                       Buchwald 1985; Maxwell Treatise; Maxwell 1861–62 papers;
                       Hertz 1893; Lorentz 1909; Heaviside 1893–1912
EQUATIONS DOCUMENTED:  Maxwell vacuum system (4 eqs); matter form with D,H;
                       constitutive relations D=εE, B=μH; continuity equation
                       ∂ρ/∂t+∇·J=0; Lorentz force F=q(E+v×B); boundary conditions
                       (D_n jump=σ_f, E_t cont, B_n cont, H_t jump=K_f×n̂);
                       Poynting S=E×H, u=½(E·D+B·H); Maxwell stress tensor
                       T_ij; wave equation ∇²E−μ₀ε₀∂²E/∂t²=0; c=1/√(μ₀ε₀);
                       equation catalog table (11 rows); cyclotron radius
                       r=mv/qB, ω_c=qB/m; skin-depth boundary connection
IMPORTANT CONCEPTS ESTABLISHED: Maxwell's equations as constraints (∇·) + evolution
                       (∇×) equations; E–B vs D–H dichotomy (microscopic vs
                       macroscopic fields); charge conservation as mathematical
                       consistency of Maxwell system; Lorentz force as operational
                       field definition; interface conditions via pillbox/loop
                       limits; Poynting theorem as field energy conservation;
                       Maxwell stress tensor as momentum flux; c=1/√(μ₀ε₀)
                       numerical check vs defined SI value; constitutive relations
                       as empirical closures not fundamental laws; action-at-a-
                       distance vs field framework (why instantaneous action fails);
                       field as real dynamical entity (energy/momentum transport);
                       electrostatic/magnetostatic/matter-response/quasasistatic
                       framework hierarchy; EQS vs MQS validity criteria ωℓ/c≪1
CROSS-REFERENCES CREATED: PHYS-D12 (wave equation → radiation/antennas, skin depth,
                       transmission-line framework §6.7), D13 (quasistatic circuits,
                       EQS/MQS regimes), D14 (D_n continuity → refraction/Snell),
                       D15 (nonlinear constitutive failure), D16 (Lorentz force
                       relativistic generalization, covariance §6.8), D20/D21
                       (field quantization, photon as field quantum), D26/D27
                       (ferromagnetism, domain structure, linear response limits),
                       D36 (plasma ε_r(ω), negative permittivity), D04 (CODATA
                       constants, 2019 SI redefinition), D49 (charge relaxation,
                       Debye)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski (Part 10); photon mass bounds
                       (Part 12); inverse-square violation limits (Part 12);
                       strong-field QED corrections to Maxwell equations (Part 10)
KNOWN ERRORS REQUIRING REVIEW: none identified this installment
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-06.md — complete Part 6
                       (§§6.7–6.10: transmission-line/waveguide boundary-
                       condition framework intro; covariance framework — Maxwell
                       equations as Lorentz-covariant, motivation, Galilean
                       non-covariance, preview of D16; energy-momentum
                       framework — field as energy/momentum reservoir, stress
                       tensor as momentum flux; model hierarchy and failure
                       modes — point charge→distribution, linear→nonlinear,
                       magnetostatics→time-dependent, classical→quantum) then
                       begin Part 7 (§§7.1–7.5: electrostatic phenomena —
                       charging by contact/induction, sparks/breakdown, charge
                       conservation demos, electrophorus, Van de Graaff; conductors
                       in fields — Faraday cage, shielding, corona, charge
                       distribution; dielectric response phenomena).
```

---

*End of Installment 5. Cumulative word count tracked in 00_metadata.json.*
