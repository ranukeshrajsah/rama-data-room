---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D08
department: "II — Classical and Continuum Physics"
domain_number: 08
domain_title: Fluid Mechanics and Hydrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,350 (this installment; cumulative tracked in metadata)"
completion_status: "IN PROGRESS — Installment 5 of 9 planned"
academic_level: "Postgraduate/monograph level; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, continuum mechanics, PDE classification,"
---
# PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS

```
DOCUMENT ID:            PHYS-D08
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          08
DOMAIN TITLE:           Fluid Mechanics and Hydrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,350 (this installment; cumulative tracked in metadata)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 planned
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, continuum mechanics, PDE classification,
                       thermodynamics (PHYS-D06), statistical mechanics (PHYS-D07),
                       relativity kinematics (PHYS-D16), Parts 1–5A of this treatise
PRIMARY SUBJECTS:       Vorticity and circulation equations, boundary and constitutive
                       conditions, compressible/relativistic/geophysical/interfacial
                       governing laws, equation catalog; theoretical frameworks:
                       continuum, potential, viscous, boundary-layer, stability,
                       RANS/LES/DNS turbulence modeling, vortex methods, GFD,
                       relativistic and multiphase extensions
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D09,
                       PHYS-D10, PHYS-D16, PHYS-D29, PHYS-D31–D37, PHYS-D42,
                       PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Tensor calculus, characteristic analysis, asymptotic
                       matching, spectral methods, conservation-law formalisms,
                       capillary-wave dispersion, rotating-frame dynamics
EXPERIMENTAL REQUIREMENTS: None assumed; experimental foundations deferred to Part 8
PRIMARY SOURCES:        Helmholtz 1858; Kelvin 1869; Stokes 1845; Rayleigh 1878/1880/1916;
                       Reynolds 1883; Prandtl 1904/1907/1925; Taylor 1915/1923;
                       Kolmogorov 1941; Rossby 1940; Charney et al. 1948–50;
                       Smagorinsky 1963; Taub 1948; de Laval 1888/1894
SECONDARY SOURCES:      Lamb 1932; Batchelor 1953/1967; Landau–Lifshitz 1987;
                       Schlichting–Gersten 2000; Kundu–Cohen 2001; Acheson 1990;
                       Pope 2000; Monin–Yaglom 1971–75; Majda–Bertozzi 2002;
                       Drazin–Reid 1981; Anderson 2003; Pedlosky 1987; Vallis 2017;
                       Rezzolla–Zanotti 2013; de Gennes et al. 2004; Bruus 2008;
                       Ferziger–Peric 2012
KNOWN LIMITATIONS:      Installments 6–9 pending; Part 5 now complete (§§5.1–5.14);
                       Part 6 §§6.1–6.14 complete after this installment; Parts 7–15
                       incomplete. Carried bibliography flags: the Hiemenz/Homann
                       stagnation solutions and Arnold stability theorem invoked in
                       Inst-04 §§4.9–4.10 still lack plan/BIBLIOGRAPHY.md keys and are
                       candidates for Part-15 gap-fill; they are not assigned new
                       citation keys here.
NEXT INSTALLMENT:       PHYS-D08-Inst-06.md (Part 7 Part A §§7.1–7.6)
```

**Installment:** 05 · **Parts covered:** Part 5 Part B (§§5.6–5.14) and Part 6 (§§6.1–6.14) · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer to `plan/BIBLIOGRAPHY.md`. Part 5 closes the governing-equation catalog; Part 6 interprets those equations as nested theoretical frameworks rather than as isolated formulas.

## Contents of this installment

- Part 5 Part B: §5.6 vorticity equation; §5.7 circulation theorem; §5.8 boundary conditions; §5.9 constitutive relations; §5.10 compressible-flow equations; §5.11 relativistic hydrodynamics; §5.12 interfacial equations; §5.13 geophysical fluid equations; §5.14 equation catalog.
- Part 6: §6.1 continuum framework; §6.2 potential flow; §6.3 viscous Navier–Stokes theory; §6.4 boundary-layer theory; §6.5 linear stability; §6.6 RANS/LES/DNS hierarchy; §6.7 vortex methods and coherent structures; §6.8 compressible-flow theory; §6.9 geophysical frameworks; §6.10 relativistic hydrodynamics; §6.11 interfacial and lubrication theory; §6.12 multiphase flow; §6.13 model hierarchy; §6.14 comparison and synthesis.

---

# PART 5 (continued) — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (Part B)

## 5.6 The vorticity equation

**Name:** vorticity transport equation. **Expression (incompressible, constant ν = μ/ρ):**

∂**ω**/∂t + **u**·∇**ω** = (**ω**·∇)**u** + ν∇²**ω**.

**Symbols and units:** **ω** = ∇×**u** [s⁻¹]; **u** [m/s]; ∇²**ω** [s⁻¹/m²]; ν [m²/s]; every term has units s⁻². In index notation, Dω_i/Dt = ω_j ∂u_i/∂x_j + ν∇²ω_i.

**Physical meaning:** vorticity is transported by the flow, amplified or reoriented by velocity gradients, and diffused by viscosity. The stretching term (**ω**·∇)**u** is absent in strictly two-dimensional flow because **ω** is then perpendicular to the plane of variation; it is the mechanism by which three-dimensional turbulence transfers energy to smaller scales. The diffusive term is the continuum form of momentum transport by molecular collisions and is responsible for vorticity generation at solid boundaries.

**Derivation:** take the curl of the incompressible Navier–Stokes equation §5.5. The pressure gradient is a gradient and disappears under curl; the convective term is rearranged using the vector identity ∇×(**u**·∇)**u** = **u**·∇**ω** − **ω**·∇**u** + **ω**(∇·**u**) − **u**(∇·**ω**), with ∇·**u** = 0 and ∇·**ω** = 0 identically. What remains is the stated equation (Level A derivation; [D08-B41], [D08-B48]).

**Compressible and baroclinic extension:** for variable density the curl of the momentum equation contains additional terms proportional to ∇ρ×∇p and to gradients of viscosity. The cleanest physical statement is that pressure gradients can generate vorticity only when they are not aligned with density gradients; in a barotropic fluid p = p(ρ), ∇ρ×∇p = 0 and the baroclinic torque vanishes. This distinction matters in stratified, combustion, and astrophysical flows (Level A mathematics; application domain Level B–C; [D08-B41], [D08-B52]).

**Assumptions:** Newtonian fluid; constant transport coefficients for the simple form; incompressibility for the displayed equation. **Validity:** exact as a kinematic consequence of the continuum momentum equation within those assumptions; it does not by itself predict instability — that requires stability analysis (§4.10, §6.5).

**Limiting cases:** ν → 0 gives Helmholtz's inviscid vorticity equation, under which vortex lines move with the fluid and vortex-tube strength is conserved; two-dimensional inviscid flow conserves every material integral of ω; viscous flow permits diffusion across streamlines and the creation of circulation at walls. **Relation:** this is the dynamical equation behind §4.7, the Biot–Savart inversion, and much of Part 7's vortex phenomenology.

## 5.7 The circulation theorem

**Name:** Kelvin circulation theorem and its viscous/compressible corrections. **Expression:**

Γ = ∮_C **u**·d**l** = ∬_S **ω**·d**S**,   DΓ/Dt = ∬_S (∇×**a**)·d**S**,

where C is a material closed curve, S any surface bounded by C, and **a** = D**u**/Dt the fluid acceleration per unit mass. For an inviscid barotropic fluid under conservative body forces, **a** is a gradient, its curl vanishes, and DΓ/Dt = 0 (Level A; Kelvin 1869 [D08-B18]; Helmholtz 1858 [D08-B17]).

**Physical meaning:** circulation measures the net rotation of velocity around a loop. Stokes' theorem makes its equality with the vorticity flux exact for any smooth field. Kelvin's theorem says that, absent viscous diffusion, baroclinic torque, and nonconservative forces, that flux is frozen into the material loop. It is therefore the integrated, finite-loop counterpart of the local vorticity equation.

**Viscous correction:** with Newtonian viscosity, the circulation equation acquires a diffusive contribution proportional to ν and to a line integral of viscous vorticity gradient/flux terms; equivalently, vorticity diffuses across the material curve and changes its enclosed flux. This is the mechanism by which a wall generates lift: no-slip creates vorticity, diffusion transports it into the fluid, and the wake carries circulation whose magnitude is fixed by the Kutta condition in attached-flow idealizations (Level A kinematics; Level B physical interpretation in real separated flows; [D08-B16], [D08-B38], [D08-B44]).

**Compressible and rotating extensions:** baroclinic torque contributes ∬(∇ρ×∇p)/ρ²·d**S** in variable-density flow, while rotation of the coordinate frame contributes the Coriolis and centrifugal terms used in §5.13. Neither correction should be confused with viscosity: one is thermodynamic/inertial and the other diffusive (Level A formalism; [D08-B60], [D08-B61]).

**Assumptions and validity:** the simple conservation law assumes a material loop that remains smooth, an inviscid barotropic flow, and forces derivable from a potential. Real flows violate one or more assumptions; the useful question is not whether Kelvin's theorem holds literally but which correction dominates at a given Reynolds number and stratification. **Relation:** §5.6 is the differential vorticity law; this section is its circulation integral; Part 6 uses both to define vortex methods and stability frameworks.

## 5.8 Boundary conditions as equations

Boundary conditions are not optional appendices to the governing equations; they select the physically relevant solution and determine well-posedness (Level A mathematics; [D08-B45], [D08-B56]). The standard conditions, stated as equations, are:

- **No penetration:** at an impermeable wall, **u**·**n** = 0, where **n** is the outward unit normal. This is purely kinematic and applies even in inviscid flow.
- **No slip:** for a Newtonian continuum at ordinary Knudsen numbers, the tangential velocity also vanishes, **u**_t = 0 or equivalently **u** = **u**_wall. It is an empirical continuum closure justified by molecular accommodation, not a consequence of momentum conservation alone (Level B as a boundary model; [D08-B16], [D08-B41]).
- **Stress-free or symmetry:** the tangential traction vanishes, t_t = (**σ**·**n**)_t = 0; in simple shear this corresponds to ∂u_t/∂n = 0, while symmetry planes impose zero normal derivative for tangential velocity and zero normal velocity.
- **Free surface:** the kinematic condition requires the surface to be material, Dh/Dt = 0 for surface height h(**x**,t); the dynamic condition equates the normal-stress jump across the interface to the capillary pressure plus any viscous normal-stress contribution. In schematic form p_inside − p_outside − σκ − (viscous normal-traction jump) = 0, with the curvature term written through the two principal curvatures in the full Young–Laplace form. In the inviscid static limit it reduces to the Young–Laplace equation of §5.12 (Level A interface mechanics; [D08-B62]).
- **Inflow and outflow:** at a subsonic inlet one may prescribe velocity or mass flux; at an outflow, pressure or zero-gradient conditions are typical. In compressible flow the number of admissible conditions depends on characteristic directions: subsonic boundaries need fewer conditions than supersonic ones, and imposing the wrong count makes the boundary-value problem ill-posed (Level A PDE theory; [D08-B52], [D08-B79]).
- **Far field and initial data:** u(**x**,t) → u_∞(**x**,t) as |**x**| → ∞, or periodic conditions on a computational domain; u(**x**,0) = u_0(**x**) completes the initial-value specification.

**Contact lines and moving contact lines** deserve separate mention: the continuum no-slip condition predicts an infinite stress at a moving three-phase contact line unless a microscopic slip or precursor-film model is introduced. This is a genuine limitation of continuum wetting theory, not merely a numerical inconvenience, and it motivates lubrication and diffuse-interface models in §6.11–§6.12 (Level C; [D08-B62], [D08-B72]).

## 5.9 Constitutive relations

The conservation laws of §§5.1–5.5 are exact only after a **closure** specifies how stress, heat flux, diffusion flux, and pressure depend on the state variables. The standard Newtonian closures are (Level A as phenomenological laws for simple fluids; microscopic derivation → D07):

- **Newtonian viscous stress:** σ_ij = −pδ_ij + 2μS_ij − (2/3)μ(∇·**u**)δ_ij, with S_ij = ½(∂u_i/∂x_j + ∂u_j/∂x_i). For incompressible flow the bulk term drops and τ_ij = 2μS_ij. The linear relation is exact for dilute gases and simple liquids over a finite shear-rate range; it fails for polymers, colloids, granular media, and many biological fluids.
- **Fourier heat conduction:** **q** = −k∇T, where **q** is heat flux [W/m²], k thermal conductivity [W/(m·K)], and the minus sign states that heat flows down a temperature gradient. This is a constitutive approximation, not a conservation law.
- **Fickian diffusion:** **J**_c = −D∇c for a dilute solute concentration c; analogous in form to Fourier conduction but carrying mass rather than energy.
- **Equation of state:** p = p(ρ,T) or p = p(ρ,s). The ideal-gas law p = ρRT is the standard compressible-flow closure; liquids are often treated as weakly compressible with a bulk modulus K = ρ(∂p/∂ρ)_s. Real fluids require departures from these forms near phase boundaries, high pressure, or dissociation.

The coefficients μ, k, D, and the equation of state are functions of temperature, density, composition, and sometimes shear rate. Their tabulation and uncertainty belong to metrology and thermodynamic databases (cross-ref D04, D06; [D08-B83]). Non-Newtonian behavior is introduced only as a named extension here: shear-thinning, shear-thickening, viscoelastic, and yield-stress fluids require stress constitutive laws beyond linear Newtonian form and are treated at research depth in Part 10.

## 5.10 Compressible-flow equations

The compressible system combines the conservation laws of §§5.1–5.3 with an equation of state. In conservation form it reads

∂ρ/∂t + ∇·(ρ**u**) = 0,

ρ(∂**u**/∂t + **u**·∇**u**) = −∇p + ∇·τ + ρ**g** + **f**_body,

ρ(∂e/∂t + **u**·∇e) = −p∇·**u** + Φ − ∇·**q** + ẇ,

p = p(ρ,T),   **q** = −k∇T,   τ_ij = 2μS_ij − (2/3)μ(∇·**u**)δ_ij,

where e is specific internal energy [J/kg], Φ the viscous dissipation function of §5.3, and **q** the conductive heat flux (Level A system; [D08-B41], [D08-B52]).

For a calorically perfect gas, p = ρRT, e = c_vT, h = c_pT, γ = c_p/c_v, and the sound speed is a² = (∂p/∂ρ)_s = γp/ρ = γRT. Smooth isentropic flow obeys p/ρ^γ = const and the area–Mach relation of §4.12; discontinuities obey the Rankine–Hugoniot jump conditions [ρu_n] = 0, [p + ρu_n²] = 0, [h + u_n²/2] = 0, with tangential velocity continuous (Level A algebra; Rankine 1870 [D08-B96], Hugoniot 1887/1889 [D08-B100], Anderson 2003 [D08-B52]). Characteristics propagate at u ± a for acoustic waves and at u for entropy/vorticity contacts, so compressible boundary conditions and shock-capturing schemes must respect wave directions (Level A hyperbolic theory; [D08-B52], [D08-B79]).

The engineering regimes are conventionally classified by Mach number M = U/a: M ≪ 1 nearly incompressible, M ≈ 1 transonic, M > 1 supersonic, and M ≫ 1 hypersonic where real-gas excitation, dissociation, and radiation can invalidate the calorically perfect closure (Level B regime map; [D08-B52], [D08-B53]). Viscous compressible layers obey the same boundary-layer asymptotics as incompressible flow but with variable properties and possible shock–boundary-layer interaction (Level C; §6.4, §6.8).

**Worked Example 5.1 — de Laval nozzle throat-to-exit sizing, with unit checks.**

*Given:* steady adiabatic inviscid flow of air with γ = 1.40, stagnation pressure p₀ = 101.325 kPa, stagnation temperature T₀ = 288.15 K, gas constant R = 287.05 J/(kg·K), throat area A* = 1.00×10⁻² m², design exit Mach number M_e = 2.0. Find the exit area A_e, exit static pressure p_e, density ρ_e, velocity U_e, and mass flow ṁ.

*Solution.* The area–Mach relation gives

(A_e/A*)² = (1/M_e²)[(2/(γ+1))(1 + (γ−1)M_e²/2)]^{(γ+1)/(γ−1)}.

For γ = 1.4 and M_e = 2, the bracket is (2/2.4)(1 + 0.2·4) = (5/6)(1.8) = 1.5, and the exponent is (γ+1)/(γ−1) = 6, so (A_e/A*)² = 1.5⁶/4 = 11.390625/4 = 2.84765625 and A_e/A* = 1.6875. Therefore A_e = 1.6875(0.0100 m²) = 1.69×10⁻² m² (three significant figures).

The isentropic temperature ratio is T_e/T₀ = [1 + (γ−1)M_e²/2]⁻¹ = 1/1.8 = 0.5556, so T_e = 160.1 K. With a₀ = √(γRT₀) = √(1.4·287.05·288.15) ≈ 340.3 m/s, the exit sound speed is a_e = a₀/√1.8 ≈ 253.6 m/s and U_e = M_e a_e ≈ 507 m/s. The pressure ratio is p_e/p₀ = (T_e/T₀)^{γ/(γ−1)} = (1/1.8)^{3.5} ≈ 0.1278, hence p_e ≈ 12.9 kPa. Density follows from the ideal-gas law: ρ_e = p_e/(RT_e) ≈ 1.295×10⁴/(287.05·160.1) ≈ 0.282 kg/m³. Mass conservation is most directly checked at the sonic throat, where M = 1: T* = 2T₀/(γ+1) ≈ 240.1 K, p* = p₀[2/(γ+1)]^{γ/(γ−1)} ≈ 53.5 kPa, ρ* = p*/(RT*) ≈ 0.777 kg/m³, and a* = a₀√(2/(γ+1)) ≈ 310.6 m/s. Therefore ṁ = ρ*a*A* ≈ (0.777)(310.6)(0.0100) ≈ 2.41 kg/s. The exit value is identical: ρ_eU_eA_e ≈ (0.282)(507)(0.016875) ≈ 2.41 kg/s, providing a built-in consistency check on the area ratio and gas properties.

*Unit checks:* A_e/A* is dimensionless; p₀ in Pa gives p_e in Pa; RT has units J/kg = m²/s², so a = √(γRT) has units m/s; ρ = p/(RT) has units Pa/(J/kg) = (kg/(m·s²))/(m²/s²) = kg/m³; ṁ = ρUa has units (kg/m³)(m/s)(m²) = kg/s. The calculation assumes a correctly designed isentropic nozzle; wall friction, heat transfer, shocks, and boundary layers would require correction (Level A algebra; engineering accuracy Level B–C; [D08-B52], [D08-B101]).

## 5.11 Relativistic hydrodynamics

At velocities comparable to c, the Newtonian momentum equation is replaced by conservation of the stress–energy tensor. In a locally inertial frame with metric signature (−,+,+,+) and units c = 1 for compactness, an ideal relativistic fluid has

T^{μν} = (ε + p)u^μu^ν + p g^{μν},   ∇_μT^{μν} = 0,

where ε is total energy density including rest mass, p pressure, and u^μ the four-velocity normalized by u_μu^μ = −1 (Level A relativistic continuum law; Taub 1948 [D08-B37]; Rezzolla–Zanotti 2013 [D08-B63]; Lichnerowicz 1967 [D08-B64]). When a conserved rest-mass or baryon current exists, J^μ = ρu^μ gives ∇_μ(ρu^μ) = 0 with ρ the corresponding rest-frame density; projecting the stress-energy conservation along and perpendicular to u^μ yields the relativistic energy and Euler equations. In the Newtonian limit |**u**| ≪ c and p ≪ ρc², the equations reduce to the familiar continuity and momentum laws of §5.5, which is why they are the correct asymptotic bridge rather than an unrelated theory (Level A limit; [D08-B63]).

Discontinuities satisfy the relativistic Rankine–Hugoniot conditions [T^{μν}n_μ] = 0 across a shock hypersurface; entropy must increase across physically admissible shocks, and the Taub adiabat provides the ideal-gas shock adiabat generalizing the Newtonian Hugoniot relation (Level A jump conditions; Level B detailed solutions in specific EOS; [D08-B37], [D08-B63]). Strong relativistic shocks appear in gamma-ray bursts, supernova remnants, and heavy-ion collision models; detailed applications belong to D31–D35 and D39, while this treatise owns only the continuum formulation and its Newtonian limit (cross-ref; [D08-B63]).

## 5.12 Interfacial equations

For an interface with surface tension σ [N/m], the Young–Laplace equation gives the pressure jump across a curved surface,

Δp = p_inside − p_outside = σ(1/R₁ + 1/R₂),

with principal radii R₁, R₂ measured positive into the higher-pressure side. For a spherical bubble of radius R in liquid, Δp = 2σ/R; for a cylindrical meniscus, Δp = σ/R (Level A capillary statics; de Gennes et al. 2004 [D08-B62]; Young 1805 [D08-B95]). The **capillary length** ℓ_c = √(σ/(Δρg)) separates regimes in which surface tension dominates hydrostatic pressure from regimes in which gravity dominates; for water–air at laboratory temperature σ ≈ 7.3×10⁻² N/m and Δρ ≈ 1.0×10³ kg/m³ give ℓ_c ≈ 2.7 mm, the scale of meniscus rise and droplet distortion (Level B numerical value for clean water; [D08-B62], [D08-B83]).

Jurin's law for capillary rise in a cylindrical tube of radius r and contact angle θ is h = 2σ cosθ/(ρgr), valid when r ≪ ℓ_c and the meniscus remains spherical-cap shaped; it follows by balancing the upward surface-tension force 2πrσ cosθ against the weight of the lifted column ρgπr²h (Level A derivation from Young–Laplace; Jurin 1718 [D08-B93]). Real tubes show contact-angle hysteresis, roughness effects, and finite meniscus corrections, so the law is a leading-order result (Level B).

For small-amplitude waves on a deep inviscid interface, surface tension and gravity modify the dispersion relation to

ω² = gk + σk³/ρ,

with k the wavenumber and ρ the denser fluid density in the usual deep-water limit. The σk³ term dominates at short wavelengths and produces capillary waves; the gk term dominates at long wavelengths and produces gravity waves. Viscosity, finite depth, and the lower fluid's motion add damping and corrections (Level A linear wave theory; Level B for real interfaces; [D08-B62], [D08-B80]).

## 5.13 Geophysical fluid equations

Earth's rotation enters the momentum equation through the Coriolis and centrifugal terms. In a frame rotating with angular velocity **Ω**, the momentum equation is

ρ D**u**/Dt = −∇p + ρ**g** − 2ρ**Ω**×**u** − ρ**Ω**×(**Ω**×**r**) + ∇·τ + **f**_body,

where the centrifugal term is often absorbed into an effective geopotential Φ. Locally, with vertical component f = 2Ω sinφ at latitude φ, the horizontal momentum equation contains the Coriolis term −f **k**×**u** in the usual Northern-Hemisphere sign convention; the deflection is to the right of the velocity in the NH and to the left in the SH (Level A rotating-frame mechanics; sign conventions must be stated explicitly; [D08-B60], [D08-B61], [D08-B87]).

When the Rossby number Ro = U/(fL) ≪ 1 and horizontal pressure gradients balance Coriolis acceleration, the flow is approximately **geostrophic**: f **k**×**u**_g ≈ −(1/ρ)∇_h p, so velocity is along isobars rather than down the pressure gradient. This balance underlies large-scale atmospheric and oceanic flow and is the conceptual origin of weather-map winds (Level B model; [D08-B113], [D08-B114]).

The **shallow-water equations** describe a thin layer of depth H over topography h_b(**x**):

∂η/∂t + ∇·[(H + η − h_b)**u**] = 0,

∂**u**/∂t + (**u**·∇)**u** + f **k**×**u** = −g∇η + **F**/ρ − r**u**,

where η is the free-surface displacement, g gravitational acceleration, **F** body forcing, and r linear friction. They conserve potential vorticity q = (f + ζ)/(H + η − h_b) materially in the inviscid unforced limit, where ζ = **k**·∇×**u** is relative vorticity (Level A shallow-layer theory; [D08-B60], [D08-B61]). Under a rigid lid and weak stratification, the same dynamics reduce to the **quasi-geostrophic** system, whose potential vorticity q = ∇²ψ + βy + stretching/topographic terms obeys Dq/Dt = 0 and supports Rossby waves through the β = df/dy gradient of planetary vorticity (Level B reduced model; Rossby 1940 [D08-B113]; Charney et al. 1950 [D08-B114]; Eady 1949 [D08-B115]). These are introductory GFD frameworks; weather and ocean applications are owned by D37.

## 5.14 Equation catalog

The following table collects the governing laws introduced in Part 5. It is a map, not a replacement for the section-level derivations and assumptions above.

| Name | Governing form | Essential closure or assumption | Evidence level |
|---|---|---|---|
| Continuity | ∂ρ/∂t + ∇·(ρ**u**) = 0 | continuum, no mass source | Level A [D08-B41] |
| Cauchy momentum | ρD**u**/Dt = ∇·σ + ρ**g** + **f** | Cauchy stress principle | Level A [D08-B12] |
| Navier–Stokes | §5.5 incompressible/compressible forms | Newtonian stress, constant μ | Level A [D08-B16] |
| Energy | ρDe/Dt = ∇·(k∇T) + Φ | Fourier conduction, no phase change | Level A [D08-B41] |
| Euler | ρD**u**/Dt = −∇p + ρ**g** | inviscid limit | Level A [D08-B41] |
| Bernoulli | p/ρ + ½u² + gz = const along streamline | steady, incompressible, irrotational | Level A [D08-B4], [D08-B41] |
| Crocco | ∇h₀ = T∇s + **u**×ω | steady flow | Level A [D08-B41] |
| Vorticity | D**ω**/Dt = (**ω**·∇)**u** + ν∇²**ω** | incompressible Newtonian | Level A [D08-B48] |
| Circulation | DΓ/Dt = ∬(∇×**a**)·d**S** | material loop; inviscid barotropic for conservation | Level A [D08-B18] |
| Boundary conditions | no penetration/no slip/free-surface/inflow-outflow | continuum wall model | Level A–B [D08-B16], [D08-B62] |
| Constitutive laws | Newtonian stress, Fourier, Fick, EOS | simple-fluid closures | Level A–B [D08-B41], [D08-B62] |
| Sound and isentropic flow | a² = γp/ρ; p/ρ^γ = const | calorically perfect gas | Level A [D08-B52] |
| Rankine–Hugoniot | [ρu_n] = 0; [p + ρu_n²] = 0; [h + u_n²/2] = 0 | planar steady discontinuity | Level A [D08-B96], [D08-B100] |
| Relativistic conservation | ∇_μT^{μν} = 0 | ideal relativistic continuum | Level A [D08-B37], [D08-B63] |
| Young–Laplace | Δp = σ(1/R₁ + 1/R₂) | clean interface, constant σ | Level A [D08-B62] |
| Shallow water | §5.13 two-equation system | hydrostatic vertical structure | Level A–B [D08-B60], [D08-B61] |
| Quasi-geostrophic PV | Dq/Dt = 0 with q = ∇²ψ + βy + stretching | weak Rossby number, rigid lid | Level B [D08-B113]–[D08-B115] |

Part 5 is therefore complete: the same physical content can be written as conservation laws, as specialized Euler/NS equations, as jump conditions, as interface balances, or as rotating-frame balances, but the underlying objects are always mass, momentum, energy, and entropy fluxes.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 6 interprets the equations of Parts 4–5 as nested models. A **framework** here means a coherent set of assumptions, mathematical objects, solution methods, and physical interpretations; it is not merely a chapter title. The important discipline is to state what each framework conserves exactly, what it approximates, and where the approximation fails.

## 6.1 The continuum field-theoretic framework

The most general framework is the Eulerian continuum theory: conserved densities ρ, ρ**u**, and energy evolve according to local balance laws, while constitutive relations close the system. Its fundamental objects are fields defined at every point of a domain, not trajectories of individual molecules; the fluid parcel is a bookkeeping device rather than a physical atom (Level A conceptual framework; [D08-B40], [D08-B45], [D08-B56]). This framework encompasses Newtonian, compressible, relativistic, and even plasma-fluid descriptions by changing the stress tensor, energy tensor, and conservation laws.

Its strength is universality: mass, momentum, and energy conservation are independent of microscopic details. Its limitation is equally important: conservation laws alone do not determine the motion. Closure — Newtonian viscosity, Fourier conduction, an equation of state, or a kinetic theory — supplies the missing physics. Consequently, every fluid model in this part should be read as conservation laws plus a declared approximation, not as a separate law of nature (Level A epistemology; [D08-B41], [D08-B56]).

## 6.2 Potential-flow theory

Potential-flow theory assumes an inviscid, incompressible, irrotational flow, reducing the velocity field to a harmonic potential φ with **u** = ∇φ and ∇²φ = 0. Complex analysis supplies the machinery of §4.8: sources, sinks, vortices, dipoles, conformal maps, and the Joukowski transformation generate exact solutions for bodies, cascades, and channels (Level A within assumptions; [D08-B38], [D08-B77]).

The framework is extraordinarily powerful for attached, high-Reynolds-number exterior flow: it predicts pressure distributions, added mass, and the kinematic role of circulation. It also has a famous limitation — d'Alembert's paradox predicts zero drag on a body in steady potential flow, whereas real bodies experience pressure drag from separation and skin friction from viscosity. The resolution is not that Bernoulli's theorem is wrong but that real flow is rotational and dissipative in the wake and boundary layers (Level A mathematics; Level B physical interpretation; [D08-B5], [D08-B38], [D08-B44]).

Potential flow is therefore best regarded as the outer inviscid skeleton of a viscous problem, not as a complete theory of drag. Its modern descendants are panel methods, vortex-lattice methods, and boundary-integral formulations, all discussed in §6.7 and Part 10.

## 6.3 Viscous-flow theory: Navier–Stokes as an exact continuum model

The Navier–Stokes equations of §5.5 are not a low-order approximation to be corrected later; for a Newtonian continuum they are the governing field equations, exact up to the constitutive assumptions. Their difficulty is not physical but mathematical and computational: the convective term makes the system nonlinear, the incompressible pressure is determined by an elliptic constraint while compressible variables form a hyperbolic system, and no general closed-form solution exists in three dimensions (Level A governing equations; the Clay smoothness/existence question is an open mathematical problem deferred to Part 12; [D08-B41], [D08-B45]).

Within this framework, exact solutions such as Couette, Poiseuille, stagnation, and rotating-cylinder flows are special cases selected by symmetry (§4.9). Direct numerical simulation (DNS) attempts to solve the full equations without turbulence modeling, resolving scales from the integral length down to the Kolmogorov microscale η = (ν³/ε)^{1/4}; its cost scales steeply with Reynolds number, which is why DNS is a research instrument rather than a routine engineering tool (Level B computational practice; [D08-B46], [D08-B66]).

The framework's strength is fidelity; its limitation is cost and sensitivity. Small changes in boundary conditions, roughness, free-stream turbulence, or numerical resolution can change transition and separation, so "solving Navier–Stokes" is not synonymous with "predicting a real flow" until validation against experiment is performed (Level B engineering epistemology; [D08-B73], [D08-B84]).

## 6.4 Boundary-layer theory

Prandtl's 1904 boundary-layer theory resolved the paradox that inviscid theory failed at walls: viscosity is negligible in the bulk but dominant in a thin layer where velocity changes from free-stream to no-slip. Rescaling the normal coordinate as y* = y/δ with δ ~ L/√Re produces the boundary-layer equations, an asymptotic reduction of Navier–Stokes that is parabolic in the streamwise direction and elliptic only through the pressure field imposed by the outer flow (Level B asymptotic theory; Prandtl 1904 [D08-B23]; Schlichting–Gersten 2000 [D08-B42]).

The framework supplies displacement thickness δ*, momentum thickness θ, shape factor, skin-friction coefficient, and integral energy equations. Laminar layers grow approximately as δ/x ~ Re_x^{−1/2} for a flat plate, while turbulent layers grow more rapidly and have different skin-friction scaling; these are leading-order results, not universal laws for pressure gradients or roughness (Level B; [D08-B42], [D08-B43]). Separation occurs when the near-wall momentum is exhausted by an adverse pressure gradient; the wall shear changes sign and the boundary layer lifts away, creating a wake that dominates pressure drag (Level B; [D08-B42], [D08-B44]).

Boundary-layer theory also explains why potential flow can be useful despite d'Alembert's paradox: the outer pressure field may be approximately inviscid even while the inner layer generates vorticity and displacement effects. Matched asymptotic expansions formalize the inner–outer matching, and the carried Inst-04 note about uncited stagnation-flow solutions remains open as a bibliography task, not a physical objection (Level B; [D08-B42], [D08-B56]).

## 6.5 Linear stability theory

Linear stability theory decomposes a steady base flow into mean plus small perturbation and retains only first-order terms. For shear flows it produces Rayleigh's inviscid equation and the Orr–Sommerfeld viscous eigenvalue problem; neutral curves separate exponentially growing normal modes from decaying ones (Level A mathematics; Level B predictive power; Rayleigh 1878/1880 [D08-B19], [D08-B20]; Orr 1907 [D08-B107]; Sommerfeld 1908 [D08-B106]; Drazin–Reid 1981 [D08-B57]).

The framework's key results include Rayleigh's inflection-point necessary condition, the Tollmien–Schlichting wave mechanism in boundary layers, the Taylor–Couette centrifugal instability, and Rayleigh–Bénard buoyancy instability when the adverse temperature gradient exceeds the critical Rayleigh number (Level B; [D08-B25], [D08-B21], [D08-B58]). It also includes energy and integral methods that can prove stability when eigenvalue calculations are impractical (Level B; Joseph 1976 [D08-B59]; Betchov–Criminale 1967 [D08-B76]).

Its limitation is equally clear: linear theory predicts the onset of instability, not the finite-amplitude state. Secondary instability, transition, turbulence, and hysteresis lie beyond the normal-mode framework, which is why the Arnold-type sufficient-stability program flagged in Inst-04 remains relevant but is not assigned a new citation key here. Stability theory is therefore an onset theory within a larger transition problem (Level B; [D08-B57], [D08-B89]).

## 6.6 Turbulence theory: DNS, LES, and RANS

Turbulence is not a single model but a hierarchy of descriptions trading resolution against closure. **Direct numerical simulation** solves the unaveraged Navier–Stokes equations on a grid fine enough to capture the smallest dissipative scales; it is the reference standard but is limited to moderate Reynolds numbers and canonical geometries (Level B; [D08-B46], [D08-B66]).

**Large-eddy simulation** applies a spatial filter to the equations, resolves energetic large eddies, and models only the unresolved subgrid scales. The filtered momentum equation contains a subgrid stress τ_sgs that must be closed; the Smagorinsky eddy-viscosity model is the historical prototype, while dynamic and structural models improve Galilean invariance and near-wall behavior (Level B model class; Smagorinsky 1963 [D08-B35]; Pope 2000 [D08-B46]). LES still requires resolution of the energy-containing range and becomes expensive near walls.

**Reynolds-averaged Navier–Stokes** decomposes u = Ū + u′ and derives equations for the mean field containing the Reynolds stress −ρ⟨u′_i u′_j⟩. The closure problem — expressing that stress in terms of mean quantities — has no exact solution; eddy-viscosity, Reynolds-stress transport, and nonlinear eddy-viscosity models are competing approximations validated case by case (Level B for mature models; Level C–D for universal closure claims; [D08-B39], [D08-B46], [D08-B50]).

The hierarchy is DNS → wall-resolved LES → wall-modeled LES → RANS in decreasing fidelity and cost. The choice is not a matter of taste but of the question: DNS is for mechanism and benchmark data, LES for high-Re separated flows, RANS for routine design and parameter studies. Validation against experiments and benchmark databases such as ERCOFTAC and QNET-CFD is part of the framework, not an afterthought (Level B engineering practice; [D08-B84], [D08-B85]).

## 6.7 Vortex methods and Lagrangian coherent structures

Vortex methods exploit the Biot–Savart law: evolve vorticity on Lagrangian elements and recover velocity by integration, avoiding the pressure Poisson equation and grid diffusion of Eulerian methods. They are natural for high-Reynolds-number vortex-dominated flows, vortex reconnection studies, and singular or near-singular vortex structures, but require careful treatment of viscous cores, boundaries, and remeshing (Level B method class; [D08-B48], [D08-B74]).

A complementary Lagrangian viewpoint studies material deformation rather than instantaneous velocity: particle trajectories, finite-time Lyapunov exponents, and Lagrangian coherent structures identify transport barriers and mixing regions in turbulent and chaotic advection. These diagnostics are not governing equations; they organize the interpretation of solutions already produced by DNS, LES, or vortex dynamics (Level C conceptual framework; [D08-B48], [D08-B74]). The distinction matters because a Lagrangian structure can reveal where scalar mixing occurs without changing the Eulerian conservation laws.

## 6.8 Compressible-flow theory

Compressible-flow theory organizes the Euler/Navier–Stokes equations by Mach regime and thermodynamic path. The inviscid isentropic theory gives area–Mach relations, Prandtl–Meyer expansion, and normal/oblique shock relations; weak shocks approach acoustic waves and strong shocks approach the strong-shock density limit ρ₂/ρ₁ → (γ+1)/(γ−1) (Level A algebra; Level B real-gas corrections; [D08-B52], [D08-B54]).

The framework distinguishes several nested models: incompressible flow for M ≪ 1; compressible but subsonic flow where pressure adjusts nearly instantaneously; transonic flow where elliptic and hyperbolic regions meet at sonic lines; supersonic flow where characteristics impose upstream/downstream information directions; and hypersonic flow where real-gas effects dominate (Level B regime classification; [D08-B52], [D08-B53]). Viscous effects enter through boundary layers, shock layers, and shock–boundary-layer interaction; nonequilibrium thermochemistry enters when rotational/vibrational excitation, dissociation, or ionization occur (Level C–D depending on regime; [D08-B52], [D08-B79]).

The compressible framework is therefore a family of asymptotic models, not one equation. The Euler equations remain exact in the inviscid limit, but engineering practice selects among isentropic, Fanno (adiabatic duct with friction), Rayleigh (frictionless heat addition), oblique-shock, and real-gas models according to the dominant physics (Level B; [D08-B52], [D08-B54]).

## 6.9 Geophysical fluid-dynamics frameworks

GFD is not a separate fluid theory but a rotating, stratified specialization of the same conservation laws. The hierarchy begins with the full primitive equations — horizontal momentum with Coriolis, hydrostatic or nonhydrostatic vertical momentum, continuity, thermodynamic equation, and equation of state — and then filters out balanced or slow components (Level B model hierarchy; [D08-B60], [D08-B61]).

The **shallow-water** system retains the free surface and is the simplest model supporting gravity waves, geostrophic adjustment, and potential-vorticity conservation. The **quasi-geostrophic** model filters fast gravity waves and retains balanced vorticity dynamics on the beta plane, producing Rossby waves and baroclinic instability when stratification is included. The **primitive equations** retain ageostrophic motions and are the basis of operational weather and ocean models; the **balanced** models further approximate fast modes for data assimilation and climate parameterization (Level B; [D08-B113]–[D08-B115]).

The framework's limitations are scale-dependent: at small scales rotation becomes weak, stratification becomes intermittent, and ageostrophic turbulence dominates; at large scales unresolved convection, clouds, and boundary-layer fluxes require parameterization. This is why D08 owns the equations while D37 owns the applications and parameterization problems (cross-ref; [D08-B60], [D08-B61]).

## 6.10 Relativistic hydrodynamics framework

Relativistic hydrodynamics replaces the separate mass and energy conservation laws with a single conservation law for T^{μν}, coupled in principle to the Einstein equations through the stress–energy tensor. Its framework emphasizes that mass-energy, momentum, and pressure are components of one tensor; shock waves, rarefactions, and blast waves must satisfy the relativistic jump conditions; and causality limits signal speeds to at most c (Level A tensor formalism; Level B astrophysical applications; [D08-B37], [D08-B63]).

The Newtonian limit is essential: for ε ≈ ρc² and |**u**| ≪ c, the relativistic Euler equations reduce to the ordinary Euler equations, and the relativistic sound speed approaches the Newtonian a. The framework is therefore an extension, not a contradiction, of Part 5. Coupling to gravity and magnetic fields belongs to GRMHD and plasma physics, deferred to D34 and D36, while D08 treats the flat-space conservation structure and its Newtonian correspondence (Level B boundary ruling; [D08-B63], [D08-B64], [D08-B65]).

## 6.11 Interfacial and lubrication frameworks

Interfacial hydrodynamics treats capillarity, wetting, thin films, and moving contact lines as modifications of the same continuum equations. The static Young–Laplace equation gives curvature pressure; dynamic problems add surface viscosity, Marangoni stresses from surfactant or temperature gradients, and contact-line dissipation (Level A statics; Level B–C dynamics; [D08-B62], [D08-B72]).

The **lubrication approximation** applies when a film thickness h is much smaller than its lateral length scale L, h/L ≪ 1. Cross-film gradients dominate, pressure becomes uniform across the film, and the depth-integrated equations reduce to a Reynolds-type equation for pressure coupled to interface advection. This framework describes coating, drainage, foam films, droplet spreading, and microfluidic channels (Level B asymptotic model; [D08-B72]). The relevant dimensionless groups include the capillary number Ca = μU/σ, the Bond number Bo = ΔρgL²/σ, and the Ohnesorge number Oh = μ/√(ρσL); their ratios identify whether viscous, capillary, or gravitational forces control the motion (Level A definitions; [D08-B62], [D08-B72]).

## 6.12 Multiphase flow frameworks

Multiphase flow extends the single-fluid equations by tracking interfaces or volume fractions for gas, liquid, and solid phases. Three idealized frameworks are common: the **homogeneous equilibrium model**, which assumes phases move together and share pressure and temperature; the **separated-flow model**, which allows distinct velocities and temperatures; and the **drift-flux model**, which retains a mixture momentum equation plus a relative-motion closure (Level C–D depending on regime; [D08-B40], [D08-B72]).

Interface-capturing numerical methods such as volume-of-fluid and level-set formulations solve a single set of conservation laws with a marker or level-set function; sharp-interface methods instead track the discontinuity explicitly. Both are frameworks for the same underlying jump conditions, not independent physics. Cavitation adds the complication that the liquid pressure can fall below vapor pressure, nucleating bubbles whose collapse is highly localized and damaging (Level B phenomenon; detailed treatment deferred to Part 7 and D39/D43; [D08-B62], [D08-B72]).

## 6.13 Model hierarchy and regime map

The frameworks of this part form a nested hierarchy rather than a list of unrelated models. At the top stands the relativistic or Newtonian continuum conservation law; below it are compressible and incompressible reductions; below those are inviscid potential flow, viscous Navier–Stokes, boundary-layer asymptotics, and rotating/stratified GFD reductions; and at the turbulence end stand DNS, LES, and RANS as descriptions of unresolved scales. Interfacial and multiphase models add phase boundaries or free surfaces to the same hierarchy (Level A logical structure; [D08-B40], [D08-B56]).

**Figure 6.1 (description).** **Nested fluid-mechanical model hierarchy.** A vertical axis labeled "model fidelity / computational cost" runs from kinetic theory and DNS at the top to engineering correlations and reduced balanced models at the bottom. Boxes represent the continuum conservation laws, compressible/incompressible Euler and Navier–Stokes equations, boundary-layer equations, potential flow, RANS/LES/DNS, shallow-water and quasi-geostrophic models, relativistic hydrodynamics, and interfacial/multiphase closures. Arrows indicate asymptotic reductions: continuum → boundary layer → outer inviscid flow; DNS → LES → RANS; primitive equations → quasi-geostrophic; Newtonian → relativistic. Side annotations mark dominant dimensionless parameters (Kn, Re, M, Fr, Ro, Ca) and the typical failure mode of each reduction, such as rarefaction, separation, shock formation, or unresolved turbulence.

The useful reading of the figure is not that one model is "correct" and others are wrong; it is that each model is a controlled approximation whose validity is set by dimensionless numbers and by the quantity being predicted. A model can conserve mass perfectly yet fail to predict drag; another can omit sound waves yet predict lake seiches accurately. The framework choice is therefore part of the physical problem, not merely a computational preference (Level B methodological principle; [D08-B41], [D08-B56]).

## 6.14 Comparison and synthesis of frameworks

| Framework | Conserves exactly | Approximates or models | Primary failure modes | Typical use |
|---|---|---|---|---|
| Relativistic hydrodynamics | T^{μν} conservation | equation of state, no separate mass conservation | requires relativistic regime; couples to gravity/fields | GRMHD, relativistic shocks, blast waves |
| Compressible Euler/NS | mass, momentum, energy | Newtonian stress, continuum | shocks need jump conditions; boundary layers need resolution | nozzles, shocks, high-speed flow |
| Incompressible NS | mass, momentum, energy decoupled | constant density | invalid for strong compressibility | liquids, low-Mach gases, many engineering flows |
| Boundary-layer equations | momentum in asymptotic limit | pressure imposed by outer flow | separation, transition, three-dimensional effects | airfoils, pipes, wall flows |
| Potential flow | mass and irrotational kinematics | inviscid, irrotational, incompressible | no drag without circulation/viscosity; no separation | preliminary design, outer flow, acoustics analogies |
| Linear stability | linearized disturbance dynamics | finite-amplitude and nonlinear effects omitted | predicts onset only; misses transition and turbulence | onset prediction, wave analysis |
| DNS | full NS dynamics | none within resolution | Re cost, numerical resolution, validation | benchmark physics, mechanism studies |
| LES | filtered NS dynamics | subgrid stress | wall resolution, closure, cost | high-Re separated flows |
| RANS | mean-field equations | Reynolds stresses | closure uncertainty, unsteadiness, separation | routine CFD, design correlations |
| Shallow-water/QG | mass and potential vorticity approximately | hydrostatic/rotating balance | ageostrophic and convective scales | weather, ocean, tsunami, planetary flows |
| Interfacial/lubrication | mass and momentum with interface conditions | thin-film asymptotics, contact-line closure | contact-line singularity, Marangoni, rupture | coating, droplets, microfluidics |
| Multiphase mixture/drift-flux | phase mass/momentum with closures | relative motion and interfacial transfer | regime-dependent closures, regime maps | pipes, reactors, cavitating flows |

The common thread is **controlled reduction**. Potential flow removes viscosity; boundary-layer theory keeps it only near walls; RANS removes fluctuations in time; QG removes fast gravity waves; lubrication removes cross-film gradients; drift-flux removes full interface resolution. Each reduction is justified only when the neglected terms are small compared with retained terms *for the observable of interest*. This is why dimensional analysis, asymptotic ordering, and experimental validation are not optional extras but the mechanism by which a framework earns its domain of validity (Level A methodology; Level B practice; [D08-B56], [D08-B73]).

Part 6 therefore closes the theoretical machinery needed before Part 7 turns to phenomena. The next installment moves from equations and frameworks to the physical mechanisms themselves: kinematics, hydrostatics, exact solutions, Bernoulli phenomena, lift and drag, vortices, boundary layers, transition, and turbulence as observable processes.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          5 complete (§§5.1–5.14); Part 6 complete (§§6.1–6.14)
CURRENT CHAPTER:       Part 5 Part B and Part 6
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16; Part 5 §§5.1–5.14 (COMPLETE);
                       Part 6 §§6.1–6.14 (COMPLETE)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.1–7.17; Part 8 §§8.1–8.8;
                       Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,350 this installment; cumulative value verified by
                       wc -w and stored in 00_metadata.json
SOURCES CONSULTED:     [D08-B4] Bernoulli 1738; [D08-B5] d'Alembert 1752;
                       [D08-B12] Cauchy 1828; [D08-B16] Stokes 1845;
                       [D08-B17] Helmholtz 1858; [D08-B18] Kelvin 1869;
                       [D08-B19/B20] Rayleigh 1878/1880; [D08-B21] Rayleigh 1916;
                       [D08-B23] Prandtl 1904; [D08-B24] Prandtl 1925;
                       [D08-B25] Taylor 1923; [D08-B35] Smagorinsky 1963;
                       [D08-B37] Taub 1948; [D08-B38] Lamb 1932;
                       [D08-B39] Batchelor 1953; [D08-B40] Batchelor 1967;
                       [D08-B41] Landau–Lifshitz 1987; [D08-B42]
                       Schlichting–Gersten 2000; [D08-B43] White 2006;
                       [D08-B44] Kundu–Cohen 2001; [D08-B45] Chorin–Marsden 1993;
                       [D08-B46] Pope 2000; [D08-B48] Majda–Bertozzi 2002;
                       [D08-B50] Monin–Yaglom; [D08-B52] Anderson 2003;
                       [D08-B53] Anderson 2016; [D08-B54] Liepmann–Roshko 1957;
                       [D08-B56] Truesdell–Bharatha 1977; [D08-B57]
                       Drazin–Reid 1981; [D08-B58] Chandrasekhar 1961;
                       [D08-B59] Joseph 1976; [D08-B60] Pedlosky 1987;
                       [D08-B61] Vallis 2017; [D08-B62] de Gennes et al. 2004;
                       [D08-B63] Rezzolla–Zanotti 2013; [D08-B64]
                       Lichnerowicz 1967; [D08-B65] Boyd–Sanderson 2003;
                       [D08-B66] Ferziger–Peric 2012; [D08-B72] Bruus 2008;
                       [D08-B73] Smits 2000; [D08-B74] Ottino 1989;
                       [D08-B76] Betchov–Criminale 1967; [D08-B77]
                       Milne-Thomson 1968; [D08-B79] Saad 1985;
                       [D08-B80] Whitham 1974; [D08-B83] CODATA 2022;
                       [D08-B84] ERCOFTAC; [D08-B85] QNET-CFD;
                       [D08-B87] IERS 2010; [D08-B89] Journal of Fluid
                       Mechanics; [D08-B93] Jurin 1718; [D08-B95] Young 1805;
                       [D08-B96] Rankine 1870; [D08-B100] Hugoniot 1887/1889;
                       [D08-B101] de Laval; [D08-B106] Sommerfeld 1908;
                       [D08-B107] Orr 1907; [D08-B113] Rossby 1940;
                       [D08-B114] Charney/Fjortoft/von Neumann 1950;
                       [D08-B115] Eady 1949
EQUATIONS DOCUMENTED:  vorticity equation Dω/Dt = (ω·∇)u + ν∇²ω;
                       compressible vorticity/baroclinic torque noted;
                       Kelvin circulation DΓ/Dt = ∬(∇×a)·dS;
                       boundary-condition set (no penetration/no slip/
                       stress-free/free-surface kinematic+dynamic/inflow-
                       outflow/far-field); Newtonian stress, Fourier heat flux,
                       Fick diffusion, equations of state; compressible
                       conservation system; a² = γp/ρ; isentropic p/ρ^γ;
                       area–Mach relation; Rankine–Hugoniot jump conditions;
                       relativistic T^{μν} = (ε+p)u^μu^ν + pg^{μν} and
                       ∇_μT^{μν}=0; relativistic mass current;
                       Young–Laplace Δp = σ(1/R1+1/R2); capillary length;
                       Jurin h = 2σcosθ/(ρgr); capillary-gravity dispersion
                       ω² = gk + σk³/ρ; rotating-frame momentum with
                       Coriolis/centrifugal; geostrophic balance f k×u_g =
                       −(1/ρ)∇_h p; shallow-water continuity/momentum and PV
                       q = (f+ζ)/(H+η−h_b); quasi-geostrophic PV
                       q = ∇²ψ + βy + stretching; RANS mean-field Reynolds
                       stress −ρ⟨u′_i u′_j⟩; LES subgrid stress; lubrication
                       capillary number Ca = μU/σ
IMPORTANT CONCEPTS ESTABLISHED: boundary conditions as part of well-posedness;
                       constitutive closure vs conservation law; compressible
                       characteristic regimes; relativistic stress-energy
                       unification; capillary length and Jurin regime; rotating
                       geostrophic/QG balances; DNS/LES/RANS hierarchy;
                       boundary-layer matched asymptotics; vortex methods and
                       Lagrangian coherent structures; multiphase closures;
                       nested model hierarchy with dimensionless regime map
CROSS-REFERENCES CREATED: D03 (PDE well-posedness), D04 (dimensionless groups,
                       similitude), D06 (EOS/thermodynamics), D07 (transport
                       coefficients), D09 (stress tensor/continuum), D16
                       (relativistic kinematics), D29 (superfluid extension),
                       D31–D35 (relativistic shocks/GRMHD), D36 (MHD),
                       D37 (GFD applications), D38 (biofluids), D39/D43
                       (multiphase/cavitation), D42 (DNS/LES/RANS numerics),
                       D49/D50 (turbulence chaos/emergence)
UNRESOLVED RESEARCH QUESTIONS: Navier–Stokes existence/smoothness; turbulence
                       closure; transition prediction; intermittency; rarefied-
                       flow breakdown; multiphase closures; relativistic and
                       quantum hydrodynamic frontiers
KNOWN ERRORS REQUIRING REVIEW: Carried forward from Inst-04: Hiemenz 1911 /
                       Homann 1936 stagnation-flow citations and Arnold stability
                       theorem remain without plan/BIBLIOGRAPHY.md keys; no new
                       uncited historical attributions introduced in Inst-05.
                       Inst-02 §2.17 errata remain applied (Bernoulli 1743;
                       Hugoniot 1887/1889; Richardson 1922; Kirchhoff 1868 not
                       cited).
EXACT NEXT GENERATION TASK: Write PHYS-D08-Inst-06.md covering Part 7 Part A
                       (§§7.1–7.6): kinematic phenomena; hydrostatics and
                       Archimedes/buoyancy; exact solutions; Bernoulli
                       phenomena; drag and lift; vortex phenomena. Confirm
                       boundary against TOC_AND_ALLOCATION.md (Inst-06 = 7a;
                       Inst-07 = 7b).
```
