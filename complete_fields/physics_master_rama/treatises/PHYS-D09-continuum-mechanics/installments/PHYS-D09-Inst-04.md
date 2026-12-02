---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-04.md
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
actual_word_count: "7,596 (this installment, per wc -w; cumulative 24,213)"
completion_status: "IN PROGRESS — Installment 4 (Part 4 complete; Part 5 opened)"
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
ACTUAL WORD COUNT:      7,596 (this installment, per wc -w; cumulative 24,213)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (Part 4 complete; Part 5 opened)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Tensor algebra and index notation (D03); multivariable
                        calculus; ordinary and partial differential equations;
                        complex analysis at introductory level (for §4.6);
                        Fourier series and separation of variables (for §4.7);
                        functional analysis at statement level (for §4.9–4.10)
PRIMARY SUBJECTS:       Complex variable methods in elasticity, Fourier/spectral
                        methods, Green's functions, homogenization theory, weak
                        formulations, balance laws of mass/momentum/angular momentum
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08, PHYS-D10,
                        PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28, PHYS-D37, PHYS-D38,
                        PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Analytic functions and conformal mapping (statement
                        level); Bessel/Legendre special functions (statement
                        level); Green's function theory (statement level);
                        two-scale asymptotic expansions; Sobolev spaces (preview)
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Green 1839; Love 1892–1927; Eshelby 1957/1970;
                        Mindlin 1949/1953; Mandel 1981; Truesdell & Noll
SECONDARY SOURCES:      Landau–Lifshitz Theory of Elasticity; Gurtin, Fried & Anand;
                        Fung Foundations of Solid Mechanics; Holzapfel Nonlinear
                        Solid Mechanics; Timoshenko & Goodier; Hills, Kelly & Dai;
                        Nemat-Nasser & Hori; Bower; Maugin
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 5 (remainder), 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-05.md (Part 5 §§5.4–5.10 — energy balance,
                        objectivity, constitutive taxonomy, linear elasticity,
                        hyperelasticity, field-equation catalog, equation index)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.6–4.10 (complete), Part 5 §§5.1–5.3 (opening) · **Evidence classification:** Level A–E tagged inline; source classes per S2.

## Contents of this installment

- Part 4 remainder: §4.6 Complex variable methods · §4.7 Fourier/spectral methods · §4.8 Green's functions · §4.9 Homogenization & multiscale mathematics · §4.10 Numerical formulation preview
- Part 5 opening: §5.1 Balance of mass · §5.2 Balance of linear momentum · §5.3 Balance of angular momentum

---

# PART 4 (COMPLETE) — MATHEMATICAL FOUNDATIONS (CONTINUED: §§4.6–4.10)

The first half of Part 4 (§§4.1–4.5, Installment 03) built the local toolkit: index notation, integral theorems, symmetry-adapted coordinates, variational principles, and PDE classification. The second half confronts the three great *solution technologies* of continuum mechanics — complex variables, spectral decomposition, and Green's functions — and then the two great *structural technologies* that dominate modern practice: multiscale averaging and weak/numerical formulation. The through-line is that each technology exploits a different symmetry of the governing equations: §4.6 exploits two-dimensionality and isotropy, §4.7 exploits separable geometry, §4.8 exploits linearity and translation invariance, §4.9 exploits scale separation, and §4.10 exploits the variational structure already established in §4.4. Every one of them is a *reduction*: each trades generality for tractability, and knowing which reduction is legitimate — and what it costs — is the working skill this section cultivates.

## 4.6 Complex variable methods for two-dimensional elasticity

**The Airy function and its descendants.** For plane problems (stress independent of z, §3.11 item 8), equilibrium alone — before any constitutive law is invoked — permits a remarkable representation: because ∂σ_xx/∂x + ∂τ_xy/∂y = 0 and ∂τ_xy/∂x + ∂σ_yy/∂y = 0, a scalar potential Φ(x, y) exists such that

σ_xx = ∂²Φ/∂y²,  σ_yy = ∂²Φ/∂x²,  τ_xy = −∂²Φ/∂x∂y.

This is the **Airy stress function** of §7.4, introduced by Airy in 1863 and developed systematically by Beltrami and Morera in the 1880s–90s [D09-B45 context, D09-B53]. Equilibrium is satisfied identically; the *constitutive* equation (plane-stress or plane-strain compatibility) reduces to the single biharmonic equation ∇⁴Φ = 0 for simply connected isotropic domains — a fact that transforms a coupled PDE system into one scalar fourth-order equation. (Level A; src: [D09-B36], [D09-B53].)

**Complex potentials.** The biharmonic equation is the real part of an analytic-function construction: writing z = x + iy, every Airy function derives from two analytic functions — the **Kolosov–Muskhelishvili potentials** φ(z) and χ(z) — through

σ_xx + σ_yy = 2[φ′(z) + overline{φ′(z)}],  σ_yy − σ_xx + 2iτ_xy = 2[overline{z} φ″(z) + χ′(z)],

with displacements obtained by integrating φ + z overline{φ′} + overline{χ}. Muskhelishvili's 1933 monograph systematized the method and showed that *every* plane isotropic elasticity problem is a problem in function theory: conformal mapping sends complicated boundaries (holes, notches, gear teeth) to the unit circle, where solutions are found by series expansion and mapped back [D09-B53; Muskhelishvili, *Some Basic Problems of the Mathematical Theory of Elasticity*, 1975 — cited here as background standard; the present bibliography anchors the method through the Timoshenko–Goodier and Sadd texts]. Level A for the formalism; Level B for the practical scope, since the method is confined to simply connected or finitely connected plane isotropic domains — multiply connected anisotropic problems require the anisotropic complex potentials of Lekhnitskii, a different formalism (Level B; src: [D09-B37], [D09-B53]).

**Conformal mapping as the engine.** The practical power of the method is conformal invariance: the biharmonic equation is preserved under conformal maps z → f(z) (with appropriate transformation of the potentials), so a domain bounded by an ellipse, a polygon, or a gear-tooth profile can be mapped to the unit disk, solved there by Laurent series whose coefficients are fixed by boundary conditions, and mapped back. The classical solutions obtained this way — the elliptical hole (Inglis's crack precursor), the wedge of arbitrary angle, the row-of-holes problem, the tilted crack under combined tension and shear — remain the benchmark against which numerical codes are tested, precisely because they are *exact*: there is no discretization error to argue about, only implementation error. Multiply connected domains (holes, inclusions) require Laurent rather than Taylor series and introduce additional constants fixed by single-valuedness of displacement — the "dislocation" constants of the multiply-connected theory, which reappear as the Burgers vector in §10.8's dislocation mechanics. (Level A; src: [D09-B53], [D09-B36].)

**What the method buys.** Complex-variable elasticity gives *exact* closed-form solutions for geometries that defeat separation of variables: the stress field around an elliptical hole (Inglis 1913, the crack as degenerate ellipse), around a wedge of arbitrary angle, around a row of holes (the Kolosov problem), and the displacement field of a dislocation — the Volterra solution, which is the seed of the entire dislocation theory of §10.8 and of computational crystal plasticity. The price is dimensionality: nothing here extends to three dimensions, and finite deformations break analyticity entirely. The method is also the historical bridge between elasticity and aerodynamics — the same complex-potential machinery (source, doublet, vortex) organizes potential flow — a mathematical kinship that misleads only if one forgets that the elastic potentials encode stress, not velocity. (Level A; src: [D09-B53], [D09-B42].)

**Worked example — unit audit for the biharmonic equation.** Take a prismatic bar of thickness b = 0.02 m in plane stress under uniaxial tension σ_0 = 100 MPa. Choosing Φ = (σ_0/2)y² gives σ_xx = ∂²Φ/∂y² = σ_0, σ_yy = ∂²Φ/∂x² = 0, τ_xy = 0 — the uniform stress state, correctly. The Airy function has units of stress×length² = Pa·m² (since ∂²Φ/∂y² must be Pa); check: σ_0/2 × y² = 10⁸ Pa × (0.01 m)² = 10⁴ Pa·m² ✓. In complex form the same state is φ(z) = σ_0 z/4, χ(z) = 0 (up to conjugate conventions), and the stress formulas reproduce σ_xx = σ_0 exactly. The biharmonic residual ∇⁴Φ = 0 holds trivially for the quadratic Φ — every polynomial Airy function of degree ≤ 3 is biharmonic only if degree ≤ 1 in each variable's product structure... more precisely, biharmonic polynomials have the form Re[z̄f(z) + g(z)] with f, g analytic — the quadratic Φ = σ_0y²/2 = σ_0 Im(z)²/2 corresponds to f = σ_0 z/4, g = σ_0 z²/8; differentiating confirms ∇⁴Φ = 0. (Level A; src: [D09-B36], [D09-B53].)

## 4.7 Fourier and spectral methods; special functions for canonical geometries

**Separation of variables.** When the domain and boundary conditions admit a product structure — a cylinder, a sphere, an annulus, a wedge — the field equation separates and the solution expands in eigenfunctions of the angular problem multiplied by radial functions. For the Laplace and elastostatic equations in polar coordinates, Fourier series in θ diagonalize the angular part; in spherical coordinates the angular eigenfunctions are **spherical harmonics** (Legendre polynomials in the axisymmetric case), and the radial parts are powers of r for Laplace's equation and combinations of powers for the biharmonic equation [D09-B36, D09-B53]. Level A as a method statement.

**Bessel functions for cylinders.** The radial functions of cylindrical problems are **Bessel functions** J_n(kr), Y_n(kr) for the Helmholtz-type equations that arise in dynamics and in the Papkovich–Neuber potentials for statics; for pure elastostatics the radial solutions are typically powers r^n, log r, and 1/r^n, with Bessel functions entering through Fourier–Bessel series on annular domains and through the dynamic problem (vibrations of cylinders, §7.8). The practical rules are few but unforgiving: J_n is regular at the origin and Y_n diverges; the choice of which to include is dictated by whether the domain contains the axis; orthogonality relations ∫₀^a r J_n(α_m r/a) J_n(α_k r/a) dr = (a²/2)[J_{n+1}(α_m)]² δ_mk determine the series coefficients from boundary data. (Level A; src: [D09-B36], [D09-B52 Malvern context].)

**Legendre functions for spheres.** Axisymmetric spherical problems expand in Legendre polynomials P_n(cos θ) — the gravitational and electrostatic multipoles of D01/D11 are the same functions — with radial factors r^{n+1} and r^{−n} for Laplace-type problems and richer combinations for elasticity. The spherical cavity in an infinite medium under remote tension (the 3D analogue of the Kirsch hole) is a Legendre-series exercise whose leading term reproduces the stress concentration factor 5/2 at the cavity equator — a result worth remembering because the 2D hole gives 3 and the sphere gives 2.5: dimensionality changes stress concentration, a fact often lost when people quote "K_t = 3" universally. (Level A; src: [D09-B36], [D09-B53].)

**Spectral methods and Fourier transforms.** For problems on infinite or periodic domains — wave propagation, Green's function construction, homogenization of periodic media — the Fourier transform replaces series expansions: convolution becomes multiplication, and the elastodynamic equation in Fourier space is a 6×6 algebraic Christoffel matrix Γ_ik(n) n_j n_l C_ijkl whose eigenvalues are the three wave speeds in direction **n**. This is the slowness-surface formalism of seismology (D31/D35 boundary): the Christoffel equation det[Γ(n) − ρc²**I**] = 0 yields the three sheets (quasi-P, quasi-S1, quasi-S2) of the slowness surface, and its geometry — cusps, triplications — determines focusing and caustics in anisotropic media. (Level A; src: [D09-B36], [D09-B48].)

**Series solution machinery.** The eigenfunction expansions are not formal curiosities — they are computational algorithms. Fourier–Bessel series solve annular cylinder problems (the pressurized cylinder with a coaxial hole, a standard pressure-vessel configuration); Legendre expansions solve spherical cavity and inclusion problems; and the Fourier transform solves half-space and layered problems outright. Each expansion's convergence rate is set by the smoothness of the boundary data: smooth loads give spectral convergence, discontinuous loads (a step pressure, a sharp temperature front) give slow algebraic convergence and Gibbs oscillations — the same trade-off that governs all spectral methods and that motivates the finite-element alternative of §4.10 for problems with geometric or loading discontinuities. (Level A as method; Level B for convergence-rate specifics, src: [D09-B36], [D09-B52].)

**Why these methods matter practically.** Separation of variables gives *benchmark* solutions — the Lamé cylinder, the spherical cavity, the vibrating rod — against which numerical codes are validated; Fourier methods give the *propagator* solutions for layered media (the propagator matrix / Thomson–Haskell method of seismology and ultrasonics); and spectral convergence — errors decaying faster than any power of the truncation order for smooth solutions — makes spectral methods the accuracy standard for smooth problems, at the price of dense matrices and poor handling of discontinuities. The classification of §4.5 reappears here: hyperbolic problems propagate Fourier modes at definite speeds, elliptic problems decay them exponentially with depth — the mathematical origin of the skin effect in elastostatics, where a surface load's Fourier components penetrate only to depths ~1/k. (Level B; src: [D09-B37], [D09-B52].)

## 4.8 Green's functions for elasticity

**Definition and role.** The Green's function **G**(**x**, **ξ**) is the displacement field at **x** due to a unit point force at **ξ** in an infinite (or specified) body. Linearity makes it the universal building block: the solution for an arbitrary body force ρ**b**(**x**) is the convolution u_i(**x**) = ∫_V G_ij(**x**, **ξ**) ρ b_j(**ξ**) dV, and the boundary-integral formulation of §4.2's Stokes/Gauss–Green machinery expresses solutions purely on boundaries once **G** is known. For linear elasticity with constant coefficients, **G** depends only on **x** − **ξ** — translation invariance is what makes convolution possible, and it is lost in inhomogeneous, finite, or nonlinear problems. (Level A; src: [D09-B39], [D09-B48].)

**The Kelvin solution.** For an infinite isotropic medium, Kelvin's 1848 solution (published in his treatise on elastic solids; the point-force solution predating the modern stress formalism it now employs) gives the displacement at distance r from a point force **P**:

u_i = (1/(16πμ(1−ν))) [ (3 − 4ν) δ_ij / r + r_i r_j / r³ ] P_j.

The structure is physically transparent: the first term is a radially symmetric "compression-like" response weighted by (3 − 4ν), the second is the directional "dipole-like" term that makes displacement largest along the force direction. At ν = 0.25 the coefficient (3 − 4ν) = 2 is special — Boussinesq's classical value — and at ν → 0.5 the prefactor 1/(1−ν) grows but remains finite, reflecting that an incompressible medium still transmits point forces (the pressure field adjusts). The corresponding stress field decays as r⁻² and is singular at the origin — the point force is an idealization whose self-energy diverges, a pathology shared with the Coulomb potential and resolved physically by the finite size of real contacts. (Level A; src: [D09-B36], [D09-B48], [D09-B53].)

**Mindlin's solution and the half-space.** The half-space problem — a point force inside or on the surface of a semi-infinite solid — is Mindlin's 1936 solution, the workhorse of contact mechanics and geotechnical engineering: it gives the Cerruti–Boussinesq surface tractions and the interior field for normal and tangential point loads on a half-space, with image-source constructions analogous to electrostatics. The surface displacement under a normal point load P is u_z = (1−ν²)P/(π E r) — the famous 1/r decay that, integrated over a Hertzian pressure distribution, produces the parabolic pressure profile of §7.6. The Mindlin solution is derived → D03 per the reconnaissance boundary rulings; the statement-level facts needed here are: it exists in closed form, it is the basis of the boundary-element method for half-space problems, and its Flamant-plane-strain analogue is the line-load solution σ_rr = −2P cosθ/(π r) of §7.4. (Level A as existence/classification; Level B for engineering accuracy limits, src: [D09-B33], [D09-B55 Johnson context].)

**Betti's reciprocal theorem and the Somigliana identity.** The Green's function is more than a solution technique — it generates *identities* that constrain all solutions. Betti's reciprocal theorem states that for two equilibrium states (σ^(1), u^(1)) and (σ^(2), u^(2)) on the same body, ∫ t^(1)·u^(2) dA = ∫ t^(2)·u^(1) dA — the work of the first state's tractions through the second state's displacements equals the reverse. The Somigliana identity is the boundary-integral formula that results: the displacement at any interior point is expressed as a boundary integral of tractions and displacements weighted by **G** and its traction kernel. These identities are the foundation of the boundary element method (BEM), where a 3D volume problem becomes a 2D surface problem, and of the reciprocal theorems used in experimental mechanics — the basis of the holographic and DIC inverse methods of Part 8, where measured surface displacements are inverted through Green's-function identities to recover interior stress or material properties. (Level A; src: [D09-B39], [D09-B42], [D09-B52].)

**Dynamic and anisotropic extensions.** The time-dependent Green's function for elastodynamics (the Stokes–Kelvin solution) has a more complex structure — a delta-function front traveling at c_L and c_T followed by a tail — reflecting Huygens' principle in three dimensions. The anisotropic Green's function exists in integral form (Barnett–Lothe formalism) but lacks the simple closed form of isotropy except along symmetry directions; Eshelby's equivalent inclusion method [D09-B17, D09-B18] uses the anisotropic static Green's function as its kernel. Stating these at statement level is sufficient here because every application — BEM, micromechanics, dislocation dynamics — is developed in later parts or deferred domains. (Level A for existence; Level B for scope, src: [D09-B17], [D09-B18], [D09-B43].)

**Worked example — Kelvin displacement with real numbers.** Apply the Kelvin solution to a 10 N point force in structural steel (E = 200 GPa, ν = 0.30, ρ = 7850 kg/m³; μ = E/[2(1+ν)] = 76.92 GPa). At a point directly "below" the force (r parallel to P), the bracket evaluates to (3 − 4ν)/r + 1/r, since r_i r_j/r³ contracted with the parallel direction gives 1/r: that is (3 − 4×0.30)/0.1 + 1/0.1 = 18 + 10 = 28 m⁻¹. The displacement is

u = P/(16πμ(1−ν)) × 28 = 10 / (16π × 76.92×10⁹ × 0.70) × 28
  = 10 × 28 / (2.709×10¹²) = 1.033×10⁻¹⁰ m ≈ 0.10 nm.

Unit check: P [N] / (μ [N/m²] × r [m]) = N / (N/m) = m ✓. Perpendicular to the force the second term vanishes and the bracket is only 18 m⁻¹, giving u = 0.066 nm — displacement is ~1.6× larger along the force axis, the anisotropic fingerprint of a point load. The result is physically sensible: a 10 N point force is a *large* idealized load concentrated at a mathematical point, yet at 10 cm it produces only sub-nanometer displacement because steel is stiff and the elastic field spreads over a hemisphere of area ~2πr² ≈ 0.063 m², diluting the traction to ~160 Pa — less than atmospheric pressure. The lesson: Green's functions quantify how *small* elastic displacements are at engineering distances, which is why linear elasticity works so well for metals. (Level A; src: [D09-B36], [D09-B55].)

**Figure 7 (description).** Field-line diagram of the Kelvin point-force solution: a point force arrow at the origin; displacement vectors radiating outward with magnitudes drawn proportional to the computed 1/r decay and angular factor [(3−4ν) + cos²ψ] where ψ is the angle between displacement and force direction; equipotential contours of the dilatation (trace of strain) shown as nested distorted spheres elongated along the force axis; a callout marks the singularity at r = 0 and the far-field decay ~1/r for displacement and ~1/r² for stress. A second panel shows the half-space Mindlin problem schematically: the free surface, the image-source construction, and the 1/r surface-displacement contour.

## 4.9 Homogenization and multiscale mathematics

**The problem.** Real engineering materials are heterogeneous at scales from nanometers (precipitates, dislocations) to millimeters (grains, fibers, pores), while continuum fields are defined on the macroscale of the component. Homogenization is the mathematics of passing between them: given a microscale boundary-value problem with rapidly oscillating coefficients (elastic constants C(**x**/ε), ε ≪ L the macroscale), find an effective macroscale law. (Level A; src: [D09-B48], [D09-B43].)

**Two-scale asymptotic expansion.** The classical approach (Bensoussan–Lions–Papanicolaou 1978, adapted to elasticity by many hands; Mandel's 1981 formulation [D09-B35] is the canonical statement) introduces two spatial variables: the slow macroscale **x** and the fast microscale **y** = **x**/ε. Fields expand as u(**x**) = u⁰(**x**, **y**) + εu¹(**x**, **y**) + ε²u²(**x**, **y**) + ⋯, and the balance equations separate order by order in ε. The solvability condition at each order produces **cell problems** — boundary-value problems on the unit cell (the representative volume element, RVE) with periodic boundary conditions — whose solutions define **correctors** χ_ij(**y**) that encode how the microstructure perturbs the macroscale strain. The effective stiffness is then

C*_{ijkl} = ⟨C_{pqrs}(δ_{ip}δ_{jq} − ∂χ^{(pq)}_r/∂y_s ... )⟩ —

in compact form C* = ⟨σ̃ : ε̃⟩-type volume averages over the unit cell. The expansion is asymptotic, not exact: it converges to the exact solution as ε → 0 with error O(ε) for smooth coefficients, and its validity requires scale separation (ε ≪ L) plus statistical or periodic representativeness of the RVE. (Level A for the formalism; Level B for error bounds in realistic media, src: [D09-B48], [D09-B43].)

**The Hill–Mandel condition.** The energy-consistency requirement — that the volume average of the microscale energy equals the macroscale energy computed from averaged fields — is the **Hill–Mandel condition**:

⟨σ : ε⟩_V = ⟨σ⟩ : ⟨ε⟩.

It is the homogenization analogue of the macro–micro work-conjugacy that makes ⟨C⟩ and ⟨C⁻¹⟩⁻¹ *bounds* rather than estimates: the Voigt average ⟨C⟩ (uniform strain assumption) is the stiffest possible effective response, the Reuss average ⟨C⁻¹⟩⁻¹ (uniform stress) the softest, and any admissible microstructure lies between them — a result proved in the 1950s and the mathematical reason the Voigt–Reuss–Hill bounds appear in every composite textbook. Equality holds only for special microstructures (the assemblages of Hill's theorem), which is why real composites' properties must be computed, not assumed. (Level A; src: [D09-B22 context, D09-B47], [D09-B48].)

**Representative volume elements and their limits.** The RVE must be large enough to contain a statistically representative sample of the microstructure but small enough that macroscale fields are ~constant across it — a window that can vanish for materials with long-range correlations (fractal aggregates, percolating networks, near-critical microstructures). When the window closes, classical homogenization fails and one needs nonlocal or higher-gradient theories — the continuum-size-effect problem of §10.8. The mathematical criterion is the **separation of scales parameter** ℓ_micro/L_macro; engineering practice accepts homogenization for ℓ/L ≲ 10⁻² with periodic or statistically homogeneous microstructures. (Level B; src: [D09-B48], [D09-B43].)

**Periodic versus statistical homogenization.** The two-scale expansion has two flavors with different hypotheses. *Periodic* homogenization assumes the microstructure repeats exactly on a lattice — mathematically clean, giving the corrector problems periodic boundary conditions on a unit cell, but an idealization real materials violate. *Statistical* (or stochastic) homogenization replaces periodicity with stationarity and ergodicity: the effective properties are ensemble averages over random microstructures, defined almost surely by the subadditive ergodic theorem, and coincide with periodic results when the microstructure is "periodic enough." The practical consequence is that real composites — whose fiber arrangements are neither perfectly periodic nor fully random — are bracketed by the two idealizations, and their measured properties typically lie between the periodic-cell prediction and the statistical average. The mathematical machinery (corrector problems, cell formulas) is identical; only the boundary conditions on the cell problem differ — periodic versus the "statistically homogeneous" ensemble conditions that are harder to implement numerically. (Level B; src: [D09-B48], [D09-B43].)

**Modern computational homogenization.** Two routes dominate practice: **FE²** (FE-squared, computational homogenization where each macroscale integration point carries its own microscale FE problem — the FE² method of Feyel and Chaboche) and **analytical/scheme-based** homogenization (Mori–Tanaka, self-consistent, differential schemes for particulate and fiber composites). The first is general but expensive; the second is fast but restricted to idealized microstructures. The mathematical theory of both is asymptotic homogenization in disguise — the numerical methods are the computational realization of the two-scale expansion, with the corrector problems solved by finite elements rather than analytically. (Level B for method status; src: [D09-B48], [D09-B47], [D09-B42].)

**Worked example — Voigt and Reuss bounds for a two-phase composite.** Consider a unidirectional composite of continuous fibers (E_f = 230 GPa, ν_f = 0.20) in a polymer matrix (E_m = 3.5 GPa, ν_m = 0.35), fiber volume fraction f = 0.60. Isotropic-phase approximation aside, the axial (rule-of-mixtures) modulus bounds are:

Voigt (isostrain): E_axial* = fE_f + (1−f)E_m = 0.6×230 + 0.4×3.5 = 138 + 1.4 = 139.4 GPa.

Reuss (isostress): 1/E_axial* = f/E_f + (1−f)/E_m = 0.6/230 + 0.4/3.5 = 0.00261 + 0.11429 = 0.11690 GPa⁻¹ → E* = 8.55 GPa.

Unit check: GPa⁻¹ × GPa = dimensionless → 1/(GPa⁻¹) = GPa ✓. The true axial modulus of a unidirectional composite under axial loading lies much closer to Voigt (the isostrain assumption is nearly exact for continuous aligned fibers — strain compatibility dominates), typically E_axial ≈ 140 GPa measured (Level B data; src: [D09-B47]). Transverse to the fibers the situation reverses: the Reuss-type bound is closer because stress, not strain, equilibrates across phases — measured transverse moduli of carbon/epoxy (~9 GPa) sit near the Reuss estimate, not the Voigt one. The Hill–Mandel condition explains *why*: whichever field (stress or strain) is more nearly uniform across the phases determines which bound is approached. This example is also the practical warning that "composite modulus" without direction specification is meaningless — the axial and transverse responses differ by a factor ~15. (Level B; src: [D09-B47], [D09-B48].)

## 4.10 Numerical formulation preview: weak form and Galerkin method

**From strong to weak.** The strong form of the field equations (§5.2) demands pointwise satisfaction of σ_ij,j + ρb_i = ρa_i — a requirement no finite-dimensional approximation can generally meet. The **weak form** relaxes this: multiply the equation by an arbitrary test function v_i(**x**) and integrate over the body; after one integration by parts (Green's identity of §4.2), the stress divergence moves onto the test function's gradient, boundary tractions emerge naturally, and the requirement becomes *integral* rather than *pointwise*:

∫_V σ_ij ε_ij(v) dV = ∫_V ρ b_i v_i dV + ∫_{∂V_t} t_i v_i dA + ∫_{∂V} (dynamic terms),

for all admissible v. This is precisely the statement δΠ = 0 of the Dirichlet principle (§4.4) with v playing the role of the variation — the variational and weak formulations are the same object seen from two sides. The weak form requires only H¹-regularity of the displacement (first derivatives square-integrable) rather than the C²-regularity of the strong form — a relaxation that is essential because real solutions have stress concentrations and corners where second derivatives do not exist classically. (Level A; src: [D09-B39], [D09-B52], [D09-B53].)

**Galerkin discretization.** Choosing a finite-dimensional space V_h = span{N_1, ..., N_n} of shape functions (piecewise polynomials on elements) and restricting the test functions to the same space yields the **Galerkin approximation**: find u_h ∈ V_h such that the weak form holds for all v_h ∈ V_h. This produces a linear system **K** **U** = **F** where K_ij = ∫ σ(N_i) : ε(N_j) dV is the stiffness matrix — the discrete shadow of the continuum stiffness tensor — and F_i collects the body-force and traction projections. The approximation is optimal in the energy norm (Céa's lemma): the error in energy norm is bounded by a constant times the best-approximation error, which is why convergence theory is clean for elliptic problems. (Level A as formulation; Level B for convergence-rate specifics, src: [D09-B52], [D09-B53].)

**Why the weak form is the right foundation.** Three reasons, in increasing order of practicality. First, it is *natural*: natural boundary conditions (traction-free surfaces, applied loads) emerge from the integration by parts rather than being imposed, while essential conditions (displacements) are built into the trial space — the essential/natural dichotomy of §3.8 is exactly the Dirichlet/Neumann dichotomy of the calculus of variations. Second, it is *stable*: the coercivity of the bilinear form (a consequence of positive-definite elasticity) gives existence and uniqueness of the discrete solution by Lax–Milgram. Third, it is *computable*: the integrals localize to elements, and assembly is embarrassingly parallel — the reason a billion-degree-of-freedom model is routine today. (Level A; src: [D09-B39], [D09-B52].)

**Boundaries of the preview.** This section stops at the formulation; everything else is D42's territory: element technology (isoparametric, mixed u–p for incompressibility — §4.4's constraint issue), quadrature and hourglassing, iterative solvers, error estimation and adaptivity, nonlinear solution procedures (Newton–Raphson on the tangent stiffness), and the verification/validation framework that separates a converged computation from a correct model. The continuum mechanics content of numerical methods ends where the physics begins: the constitutive law inside σ = **C** : ε is still the continuum model of Parts 6–10, and a finer mesh cannot fix a wrong material model. (Level A; src: [D09-B42], [D09-B48].)

**Worked example — one-element bar check (unit audit).** The simplest possible Galerkin problem: a bar of length L = 1.0 m, cross-section A = 1.0×10⁻⁴ m² (a 10 mm × 10 mm square), E = 200 GPa, fixed at x = 0, axial point force P = 10 kN at x = L. One linear element gives u_h(x) = N_1(x)u_1 + N_2(x)u_2 with N_1 = 1 − x/L, N_2 = x/L. The weak form ∫₀^L EA u′ v′ dx = P v(L) yields K = EA/L = 200×10⁹ × 1.0×10⁻⁴ / 1.0 = 2.0×10⁷ N/m and F = 10⁴ N, so u_2 = F/K = 5.0×10⁻⁴ m = 0.50 mm. Unit check: N/(N/m) = m ✓; stress check: σ = P/A = 10⁴/10⁻⁴ = 1.0×10⁸ Pa = 100 MPa, strain ε = σ/E = 5×10⁻⁴, elongation εL = 0.50 mm ✓ — the one-element solution is *exact* for uniform stress because the exact displacement is linear and the trial space contains it. This illustrates Céa's lemma at its best: the best approximation in the space is the exact solution, so Galerkin returns it. For a tapered bar or a bar with a hole the exact field is nonlinear, and mesh refinement — not a better element formula — is what drives the error down. (Level A; src: [D09-B52], [D09-B53].)

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (OPENING: §§5.1–5.3)

Part 4 supplied the mathematics; Part 5 assembles it into the governing equations themselves. The architecture is fixed and universal across continuum physics: **balance laws** (conservation of mass, momentum, angular momentum, energy) constrain *all* materials regardless of constitution; **objectivity** constrains the *form* of constitutive equations; and the **constitutive equation** — the material-specific closure — completes the system. Sections 5.1–5.3 derive the first three balance laws from their global integral statements to their local PDE forms; §5.4 will add energy and the second law; §5.5 objectivity; §5.6 the constitutive taxonomy; §§5.7–5.9 the specific equations; §5.10 the index. The derivation pattern — global statement → Reynolds transport → localization — was built in §4.2 precisely so that Part 5 is a sequence of applications rather than a new theory.

## 5.1 Balance of mass: global to local; continuity; incompressibility

**Global statement.** Mass conservation for a material body **B**_t states that the mass inside a material volume is constant in time: d/dt ∫_{**B**_t} ρ dV = 0. Physically this says mass is neither created nor destroyed within the material — it may only flow across the boundary, and for a *material* volume (one that moves with the matter) there is no such flux. (Level A; src: [D09-B39], [D09-B50].)

**Localization to the continuity equation.** Applying the Reynolds transport theorem (§4.2) to f = ρ,

d/dt ∫_{B_t} ρ dV = ∫_{B_t} [∂ρ/∂t + ∇·(ρ**v**)] dV = 0,

and since **B**_t is arbitrary, the localization lemma (§4.2) yields the local form

∂ρ/∂t + ∇·(ρ**v**) = 0  — the **continuity equation**,

or in material (Lagrangian) form, using ρJ = ρ_0 with J = det **F** (§3.3):

Dρ/Dt + ρ ∇·**v** = 0,  equivalently  dJ/dt = J ∇·**v**,  equivalently  ρ̇/ρ = −∇·**v**.

The last form is the practical one: the fractional rate of density change equals minus the volumetric strain rate — mass conservation and volume change are the same statement seen from two sides. (Level A; src: [D09-B39], [D09-B50].)

**The incompressibility limit.** When ∇·**v** = 0 — volume-preserving motion — the density is materially constant: Dρ/Dt = 0, and if initially uniform, ρ = const and J = 1 everywhere. This is the continuum definition of **incompressibility**, and it is an *exact* constraint (a Lagrange-multiplier condition, §4.4) rather than the approximate statement "K is very large." Real materials are never perfectly incompressible — even water has K ≈ 2.2 GPa — but the constraint is the correct idealization whenever pressure is a Lagrange multiplier rather than a thermodynamic variable: rubber elasticity, incompressible plastic flow, and most geophysical and biological flows live in this limit. The engineering consequence: an incompressible material cannot support a purely hydrostatic *deviatoric-free* stress state determined by constitutive law alone — pressure must be found from equilibrium and boundary conditions, which is why pressure in incompressible flow is "whatever it needs to be." (Level A; src: [D09-B39], [D09-B41], [D09-B64].)

**Material versus spatial descriptions of the balance.** The continuity equation takes two forms corresponding to the two descriptions of §3.2. In the *material* (Lagrangian) description, mass conservation is automatic: each material particle has fixed mass, so the equation is trivially satisfied and the real content moves into the relation ρJ = ρ_0 — mass conservation becomes a constraint on the deformation gradient rather than a dynamical equation. In the *spatial* (Eulerian) description — natural for fluids and for problems where the domain changes — the continuity equation is a genuine PDE coupling density to velocity, and it is the first of the Navier–Stokes equations (D08 boundary). Solid mechanics almost always works in the material description precisely because the reference configuration makes mass conservation trivial; the continuity equation's residual role in solids is to enforce the kinematic constraint J > 0 (no interpenetration of matter) and to define the compressibility that distinguishes "nearly incompressible" from "incompressible." (Level A; src: [D09-B39], [D09-B50].)

**Compressibility and the equation of state.** For compressible materials the continuity equation couples to a constitutive relation ρ = ρ(p, T, ...) — the elastic compressibility of solids is small (volumetric strains ~10⁻⁵ under typical loads) but nonzero, and it is what makes the bulk modulus K = −V ∂p/∂V a measurable material constant rather than a constraint. In solids the continuity equation is usually *not* solved independently: mass conservation is automatic once the motion is known through J = ρ_0/ρ, so the equation serves primarily as a consistency check and as the origin of the volumetric-deviatoric split of §3.10's energy. In fluids (D08 boundary) it is a primary dynamical equation because density variations drive buoyancy and compressibility effects; in solids it is kinematic bookkeeping. (Level A; src: [D09-B39], [D09-B50].)

**Worked example — density change under hydrostatic pressure (unit audit).** A steel block (K = E/[3(1−2ν)] = 200 GPa/[3(0.40)] = 166.7 GPa for E = 200 GPa, ν = 0.30) is subjected to hydrostatic pressure p = 100 MPa. Volumetric strain ε_v = −p/K = −10⁸/1.667×10¹¹ = −6.0×10⁻⁴ (compression). The density changes by Δρ/ρ = −ε_v = +6.0×10⁻⁴: for ρ_0 = 7850 kg/m³, Δρ = 7850 × 6.0×10⁻⁴ = 4.7 kg/m³. Unit check: Pa/Pa = dimensionless strain; kg/m³ × dimensionless = kg/m³ ✓. A 0.06% density increase under 100 MPa is why steel is treated as incompressible in most structural problems — but not in pressure vessels at 600 MPa hydrotest, where the 0.36% volumetric strain is measurable and the bulk modulus enters the design equations. The continuity equation's content here is that this density change is exactly compensated by the volume change: ρJ = ρ_0 with J = 1 − 6.0×10⁻⁴ gives ρ = ρ_0/J ≈ ρ_0(1 + 6.0×10⁻⁴) — consistent to first order. (Level A; src: [D09-B36], [D09-B39].)

## 5.2 Balance of linear momentum: the Cauchy equation

**Global statement.** Newton's second law for a continuous body: the rate of change of linear momentum of a material volume equals the sum of body forces and surface tractions acting on it:

d/dt ∫_{B_t} ρ **v** dV = ∫_{B_t} ρ **b** dV + ∫_{∂B_t} **t̄** dA,

where **b** is body force per unit mass, **t̄** = **σ**·**n** the traction on the outward normal **n**. This is the continuum form of F = ma: the left side is mass×acceleration integrated, the right side is all forces. (Level A; src: [D09-B39], [D09-B50].)

**Localization to Cauchy's equation.** Reynolds transport on the left gives ∫(ρv̇ + ρ**v**∇·**v** + ρ(**v**·∇)**v** − ...) — more cleanly, using the convective derivative **a** = D**v**/Dt = ∂**v**/∂t + (**v**·∇)**v** and mass conservation to eliminate the ∇·**v** term, the left side reduces to ∫ρ**a** dV. The traction integral converts to a volume integral via the divergence theorem: ∫_{∂B} σ_ij n_j dA = ∫_B ∂σ_ij/∂x_j dV. Collecting,

∫_B [ρ a_i − ∂σ_ij/∂x_j − ρ b_i] dV = 0  for all B
⟹  ∂σ_ij/∂x_j + ρ b_i = ρ a_i  — **Cauchy's equation of motion**,

with the static (equilibrium) specialization ∂σ_ij/∂x_j + ρb_i = 0 when **a** = 0. In direct notation: ∇·**σ** + ρ**b** = ρ**a**. (Level A; src: [D09-B39], [D09-B50], [D09-B51].)

**The equation's structure.** Cauchy's equation is three scalar PDEs coupling the nine (six independent, by §5.3) stress components to the acceleration field. It is *not* a closed system: stress σ has no constitutive determination yet — the equation says how stress gradients accelerate matter, not what stress *is*. Closing the system requires the constitutive equation σ = **f**(deformation, history, ...) of §5.6 onward. For linear elasticity the closure is σ_ij = C_ijkl ε_kl, and substituting into Cauchy's equation produces the Navier–Cauchy elastodynamic equation of §5.9:

ρ a_i = C_ijkl u_k,lj + ρb_i,

which for isotropic materials reduces to ρ **ü** = (λ + μ)∇(∇·**u**) + μ∇²**u** + ρ**b** — the hyperbolic PDE of §4.5 whose solutions are the P and S waves of §7.7. The structure "balance law + constitutive law → field equation" is the universal pattern of continuum mechanics, repeated identically for energy (§5.4), angular momentum (§5.3), and every specialized theory. (Level A; src: [D09-B39], [D09-B51], [D09-B53].)

**From local force balance to field equations.** Two remarks complete the derivation's context. First, Cauchy's equation in *material* (Piola) form — P_ij,J + ρ_0 B_i = ρ_0 A_i in reference coordinates — is the finite-strain version used in nonlinear codes; it differs from the spatial form by the Piola transformations of §3.7 and is the form in which objectivity and energy consistency are most easily checked. Second, the equation already contains the germ of wave physics: the acceleration term ρa_i with a_i = ∂²u_i/∂t² makes the static problem the singular limit of a hyperbolic one (§4.5), and the same equation with different constitutive closures produces elastodynamics (elastic waves), poroelasticity (diffusion–wave coupling), and viscoelasticity (rate-dependent stress) — the field-equation catalog of §5.9 is precisely this one balance law with different constitutive insertions. (Level A; src: [D09-B39], [D09-B51].)

**Boundary conditions and the well-posed problem.** Cauchy's equation needs boundary data to be well-posed: displacement **u** = **ū** on part of the boundary (essential/Dirichlet) or traction **t̄** = **σ**·**n** = **t̂** on the rest (natural/Neumann). The well-posedness theory — existence, uniqueness, continuous dependence on data — was the content of the Kirchhoff–Clapeyron–Fredholm program for elliptic problems and of energy methods for hyperbolic ones (§4.5). The practical rule: at least the rigid-body modes must be constrained (a free-free body has six zero-energy modes), and traction data must satisfy global equilibrium (ΣF = 0, ΣM = 0) or the problem has no solution — a fact that makes "self-equilibrated" loading a modeling requirement, not a convenience. (Level A; src: [D09-B39], [D09-B52].)

**Historical placement.** Cauchy's equation is the point where continuum mechanics became a field theory: Navier's 1821 molecular derivation reached the same equations through a lattice argument, Cauchy's 1822 stress formalism reached them through the traction concept, and Stokes's 1845 derivation reached them cleanly without molecular hypotheses — the same equation three ways, which is why its correctness was never in doubt even while the molecular picture that motivated it was discarded. (Level A as history; src: [D09-B16], [D09-B50], [D09-B51].)

## 5.3 Balance of angular momentum: symmetry of the Cauchy stress

**Global statement.** Angular momentum conservation for a material volume: the rate of change of angular momentum equals the moment of body forces plus the moment of surface tractions:

d/dt ∫_{B_t} ρ (**x** × **v**) dV = ∫_{B_t} ρ (**x** × **b**) dV + ∫_{∂B_t} (**x** × **t̄**) dA.

The **x** × generates moments; the equation says spin is conserved unless torqued. (Level A; src: [D09-B39], [D09-B50].)

**Localization and the symmetry result.** Reynolds transport on the angular momentum, using mass conservation and Cauchy's equation to eliminate the linear-momentum terms, leaves a boundary integral whose integrand is the moment of the traction. Converting to volume form and localizing yields, after cancellation of the **x**-dependent terms that vanish by Cauchy's equation,

σ_ij = σ_ji  — the **Cauchy stress tensor is symmetric**.

This is one of the deepest and most-used results in continuum mechanics: angular momentum conservation is *equivalent* to stress symmetry for non-polar media. Nine stress components reduce to six, the strain-energy pairing σ : ε becomes well-defined (only symmetric parts contract), and Mohr's circle, principal stresses, and every stress-invariant formula of §3.6 presuppose it. (Level A; src: [D09-B39], [D09-B51].)

**What symmetry costs and what it buys.** The symmetry is *derived*, not assumed — it follows from angular momentum balance for materials without internal couples. Media that *do* carry couples — Cosserat/micropolar continua (§10.8), materials with couple-stress or couple-force densities, liquid crystals with intrinsic spin — violate σ_ij = σ_ji and require an additional balance equation for angular momentum with a couple-stress tensor **m**_ijk and an antisymmetric part of stress. For all conventional elastic, plastic, and viscous materials the symmetry holds exactly; for granular, granular-flow, and microstructured media the corrections are real but small at continuum scales — a boundary flagged rather than developed, since Cosserat theory is a Part-10 topic. (Level A for the classical result; Level B for the micropolar generalization scope, src: [D09-B39], [D09-B51], [D09-B49].)

**The equation's place in the balance hierarchy.** The three balance laws of §§5.1–5.3 — mass, linear momentum, angular momentum — are the *universal* skeleton: they hold for every material, every regime, every scale where the continuum hypothesis applies. What distinguishes materials is entirely in the constitutive equations that close the system (§5.6 onward). This universality is why the same Cauchy equation governs steel beams, rubber tires, arterial walls, and geological faults — the differences live in σ's constitutive law, not in the balance laws themselves. (Level A; src: [D09-B39], [D09-B50].)

**Worked example — stress tensor symmetry check in a pressurized cylinder (unit audit).** For a thin-walled pressure vessel under internal pressure p with closed ends, the membrane stresses are σ_θθ = pr/t (hoop) and σ_zz = pr/(2t) (longitudinal), all shear components zero. The stress tensor in cylindrical coordinates is diag(σ_rr ≈ 0, σ_θθ, σ_zz) — manifestly symmetric (σ_θθ = σ_θθ trivially; off-diagonals σ_rθ = σ_θr = 0). Unit check: p [Pa] × r [m] / t [m] = Pa ✓. For a concrete cylinder with p = 5 MPa, r = 1.0 m, t = 0.10 m: σ_θθ = 5×10⁶ × 1.0/0.10 = 50 MPa tension and σ_zz = 25 MPa tension — well above the tensile strength of ordinary concrete (~3–5 MPa), so an unreinforced concrete pressure vessel of these dimensions would crack almost immediately; real vessels use steel or prestressed concrete precisely because the membrane formulas expose the governing stress so directly. The symmetry check that matters practically is not the trivial σ_θθ = σ_θθ of this axisymmetric state but the shear coupling at *joints and openings*: where σ_θz ≠ 0 the symmetry σ_θz = σ_zθ is what guarantees torque balance and prevents the vessel from twisting under pressure — a failure mode that violates no force balance but does violate angular momentum balance if the constitutive model allowed nonsymmetric stress. (Level A; src: [D09-B53], [D09-B55].)

---

## Bridge statement

Part 4 is now complete: the mathematical machinery — index notation, integral theorems, coordinates, variational principles, PDE classification, complex variables, spectral methods, Green's functions, homogenization, and weak formulation — is assembled. Part 5 has opened with the three universal balance laws (mass, linear momentum, angular momentum) that every continuum material obeys. The next installment completes Part 5: energy balance and the Clausius–Duhem inequality (§5.4), objectivity and frame indifference (§5.5), the constitutive taxonomy (§5.6), linear elasticity (§5.7), hyperelasticity (§5.8), the field-equation catalog (§5.9), and the equation index (§5.10), opening Part 6's theoretical frameworks.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 4 COMPLETE; Part 5 §§5.1–5.3 complete
CURRENT CHAPTER:       Ch. 4 (complete), Ch. 5 (partial)
COMPLETED SECTIONS:    Part 4 §§4.6–4.10 (complex variable methods &
                       Kolosov–Muskhelishvili potentials; Fourier/spectral
                       methods & Bessel/Legendre special functions; Green's
                       functions Kelvin/Mindlin; homogenization & Hill–Mandel;
                       weak form & Galerkin preview);
                       Part 5 §§5.1–5.3 (balance of mass & continuity eq;
                       balance of linear momentum & Cauchy eq; balance of
                       angular momentum & stress symmetry)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.4–5.10 (energy balance & Clausius–Duhem;
                       objectivity/frame indifference; constitutive taxonomy;
                       linear elastic constitutive law; hyperelasticity;
                       field-equation catalog; equation index);
                       Parts 6–15
APPROXIMATE WORD COUNT: 7,596 this installment; cumulative 24,213 of 75,000
SOURCES CONSULTED:     [D09-B16], [D09-B17], [D09-B18], [D09-B22], [D09-B33],
                       [D09-B35], [D09-B36], [D09-B37], [D09-B39], [D09-B41],
                       [D09-B42], [D09-B43], [D09-B47], [D09-B48], [D09-B49],
                       [D09-B50], [D09-B51], [D09-B52], [D09-B53], [D09-B55],
                       [D09-B64]
EQUATIONS DOCUMENTED:  Airy stress function & biharmonic eq ∇⁴Φ=0;
                       Kolosov–Muskhelishvili potentials φ(z), χ(z);
                       continuity eq ∂ρ/∂t + ∇·(ρv)=0 / ρJ=ρ_0;
                       incompressibility ∇·v=0 as constraint;
                       Cauchy eq σ_ij,j + ρb_i = ρa_i;
                       Navier–Cauchy elastodynamic eq ρü=(λ+μ)∇(∇·u)+μ∇²u+ρb;
                       angular momentum → σ_ij=σ_ji;
                       Kelvin point-force solution u_i ∝ [(3−4ν)δ_ij/r + r_ir_j/r³]P_j;
                       weak form ∫σ:ε(v)dV = ∫ρb·v dV + ∫t̄·v dA;
                       Galerkin KU=F; Hill–Mandel ⟨σ:ε⟩=⟨σ⟩:⟨ε⟩;
                       Voigt/Reuss bounds for fiber composite (139.4/8.55 GPa)
IMPORTANT CONCEPTS ESTABLISHED: complex-variable elasticity as function theory;
                       separation of variables & special functions as benchmarks;
                       Green's functions as universal building blocks;
                       two-scale expansion & RVE & Voigt–Reuss–Hill bounds;
                       weak form as variational/Galerkin foundation;
                       balance-law universality (mass/momentum/angular);
                       continuity eq as kinematic bookkeeping in solids;
                       incompressibility as Lagrange-multiplier constraint;
                       stress symmetry from angular momentum;
                       essential/natural BC duality
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D08, D10, D16, D17, D27, D28, D31,
                       D35, D37, D38, D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          none — this installment follows the Inst-03 continuity
                       record exactly (Part 4 completion + Part 5 opening §§5.1–5.3).
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-05.md — Part 5 remainder:
                       §§5.4 energy balance & first law for continua, heat flux,
                       Clausius–Duhem inequality; §5.5 objectivity/frame
                       indifference & Noll's axioms; §5.6 constitutive equation
                       taxonomy (elastic/viscous/plastic/viscoelastic/damage,
                       thermodynamic admissibility); §5.7 linear elastic
                       constitutive law & isotropic reduction; §5.8
                       hyperelasticity & strain-energy models (Neo-Hookean,
                       Mooney–Rivlin, Ogden, incompressibility); §5.9 field-
                       equation catalog (Navier–Cauchy, elastodynamic, parabolic
                       limits); §5.10 equation index table. Then open Part 6
                       (Theoretical Frameworks) per TOC allocation ~9,000 words.
```
