---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "7,052 (this installment; cumulative 22,869 of 80,000)"
completion_status: "IN PROGRESS — Installment 4 (of 10 planned; see continuity record)"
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
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      7,052 (this installment; cumulative 22,869 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential
equations; multivariable integration; Newtonian mechanics (PHYS-D01); mathematical
physics (PHYS-D03: distributions, special functions, Green's functions, complex analysis)
PRIMARY SUBJECTS:       Electromagnetic multipole expansion, distribution theory,
quasistatic circuit equations, PDE classification, conformal mapping, unit systems;
Coulomb's law, Gauss's law, Poisson's equation, Biot–Savart law, Ampère's circuital
law, Faraday's law of induction
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29, PHYS-D36,
PHYS-D40, PHYS-D41, PHYS-D49
MATHEMATICAL REQUIREMENTS: Spherical harmonics and addition theorems, distributions and
test functions, linear ODEs and damped oscillators, elliptic/parabolic/hyperbolic PDE
theory and energy estimates, analytic functions and conformal maps, dimensional
analysis (Buckingham π)
EXPERIMENTAL REQUIREMENTS: None assumed; the experiments underlying the laws in Part 5
are documented in Part 8
PRIMARY SOURCES:        Coulomb Mémoires (1785–1791); Biot–Savart (1820); Ampère
Théorie (1826); Faraday Experimental Researches (1831–1851); Maxwell Treatise (1873);
Jackson 1999; Zangwill 2013
SECONDARY SOURCES:      Griffiths 2013; Panofsky & Phillips 1962; Landau & Lifshitz
vol. 8; Purcell & Morin 2013; Feynman Lectures vol. II; Smythe 1968; Sommerfeld
1964; Schwartz 1987; CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill 1971;
Whittaker; Darrigol 2000; Siegel 1991
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 4 (complete after this
installment) and 5 (opened, §§5.1–5.6 done) — Parts 5.7 onward through 15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-05.md (Part 5 §§5.7–5.15: Maxwell's equations in
vacuum and in matter, continuity equation, Lorentz force, boundary conditions,
Poynting theorem and stress tensor, wave equation, equation catalog, constitutive
relations vs fundamental laws)
```

**Installment:** 04 · **Parts covered:** Part 4 completed (§§4.7–4.12: multipole expansion mathematics, distribution theory, circuit ODEs, PDE classification and energy methods, 2D complex analysis and conformal mapping, SI vs Gaussian units and dimensional analysis); Part 5 opened (§§5.1–5.6: the six pre-Maxwell laws — Coulomb, Gauss, Poisson, Biot–Savart, Ampère, Faraday — each given as a formal statement with symbols, units, assumptions, validity domain, and worked checks) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 4 (concluded) — MATHEMATICAL FOUNDATIONS

*(Installment 3 covered §§4.1–4.6: vector calculus, integral theorems, Poisson/Laplace theory, Green's functions, separation of variables, and special functions. This installment completes the mathematical toolkit: the multipole expansion as a convergent series, distributions as the rigorous home of point charges, lumped-circuit ODEs as the quasistatic reduction, the PDE trichotomy that organizes all of electromagnetism, conformal mapping for 2D problems, and the unit systems that carry every numerical result.)*

## 4.7 Multipole expansion mathematics: convergent series and addition theorems

The conceptual multipole hierarchy of §3.6a becomes a theorem here. The generating function is the expansion of the Coulomb kernel in spherical coordinates. For two points with r > r′,

1/|**r** − **r′**| = Σ_{l=0}^∞ Σ_{m=−l}^{l} (4π/(2l+1)) (r′^l / r^{l+1}) Y*_{lm}(θ′,φ′) Y_{lm}(θ,φ)     (4.7-1)

— the **addition theorem** form of the multipole expansion. Equivalently, in Legendre form for azimuthally symmetric problems, 1/|**r**−**r′**| = Σ_l (r′^l/r^{l+1}) P_l(cos γ) with γ the angle between the two radius vectors. The series converges for r > r′ (Level A — standard potential theory [D11-B18, B21]); on the sphere r = r′ it converges only distributionally, which is exactly why distributions (§4.8) are needed for self-energy and coincident-source problems.

**Structure of the expansion.** Inserting (4.7-1) into V(**r**) = (1/4πε₀)∫ρ(**r′**)/|**r**−**r′**|d³r′ separates the radial dependence r^{−(l+1)} from the angular Y_{lm}: each (l,m) term is an independent solution of Laplace's equation in the exterior region, so the multipole moments

q_{lm} = ∫ ρ(**r′**) r′^l Y*_{lm}(Ω′) d³r′     (4.7-2)

are the projection coefficients of the source distribution onto the spherical-harmonic basis. Monopole l=0, dipole l=1 (q_{1,0} ∝ p_z, q_{1,±1} ∝ p_x ± ip_y), quadrupole l=2, etc. This is the same decomposition as Fourier analysis: the multipole series *is* a spherical Fourier series of the source [D11-B17, B19].

**Translation and superposition.** The **addition theorem** proper — Σ_m Y_{lm}(Ω)Y*_{lm}(Ω′) = (2l+1)/4π P_l(cosγ) — converts an expansion about one origin into an expansion about a displaced origin: it is how one computes the potential of a translated charge distribution, how crystal-lattice sums are organized, and how antenna-array far fields combine element patterns (→ D12). A second operational rule: the moments of a composite distribution are sums of moments only about a common origin — the earlier caveat that dipole moment depends on origin choice unless Q = 0 is now transparent, since shifting origin mixes q_{lm} across l.

**Cartesian multipoles and convergence.** The spherical-harmonic basis is complete but not unique in practice: for low-order work the Cartesian tensors Q_ij, O_ijk are often more transparent, and the two representations are related by linear transformation (the spherical q_{lm} are linear combinations of Cartesian moments of the same rank). Convergence is governed by the source's smallest enclosing sphere: the series converges absolutely for field points outside that sphere; inside it, the "internal" expansion (interior multipoles, regular at the origin) is the relevant one — the two expansions meet on the source boundary where neither converges pointwise, a reflection of the charge sheet's discontinuity. For extended sources the moments grow as ⟨r^l⟩ so high-l terms probe the source's fine structure — the multipole series is a microscope with l as magnification.

**Worked example — recovering the point-charge potential.** Take ρ = qδ³(**r′**) and put the field point on the z-axis at r ≫ a, where a bounds the source region. Only l = 0 survives the angular integral: q_{00} = q/√(4π), and (4.7-1) reduces to V(r) = (1/4πε₀)q/r — the monopole term *is* Coulomb's law. For two displaced charges ±q at ±**d**/2 the l = 1 coefficient gives V = (1/4πε₀)(**p**·**r̂**)/r² with **p** = q**d** — the dipole potential re-derived as the first correction to spherical symmetry. This is the sense in which "Coulomb's law plus superposition" *generates* the entire multipole hierarchy: each l is the leading angular structure invisible to all lower orders.

**Validity limits.** The far-field series is asymptotic in practice: truncation at l_max ≈ ka (k the wavenumber, a the source size) captures all propagating multipoles; higher l are evanescent near-field terms. In the static limit k→0 the whole infinite hierarchy survives — electrostatics has no natural cutoff. The same formalism carries over verbatim to magnetostatics by replacing ρ with current distribution and 1/|r−r′| kernel with the vector-potential kernel **A**(**r**) = (μ₀/4π)∫**J**(**r′**)/|**r**−**r′**|d³r′, with magnetic moments defined by the axial-vector (pseudovector) structure of **m** = ½∫**r′**×**J**d³r′ (Level A; the factor ½ and pseudovector nature were established in §3.10a).

## 4.8 Distribution theory: point charges as generalized functions

Point charges are the atomic idealization of electromagnetism, and distribution theory is the language that makes them rigorous (Level A mathematics; standard treatment in Gelfand–Shilov and in mathematical-physics texts [D11-B18, B21]).

**The Dirac delta.** δ³(**r**−**r**₀) is defined not as a function but as a linear functional on test functions φ(**r**): ⟨δ³(**r**−**r**₀), φ⟩ = φ(**r**₀). It satisfies ∫δ³(**r**−**r**₀)φ(**r**)d³r = φ(**r**₀), vanishes for **r** ≠ **r**₀, and has unit integral — properties no ordinary function can possess simultaneously. Its derivatives δ′, δ″ are defined by integration by parts: ⟨δ′, φ⟩ = −φ′(**r**₀), which is why a point dipole is −**p**·∇δ³: differentiating the delta under the integral sign reproduces p·∇(1/4πε₀r) — the dipole potential. A point quadrupole is a second derivative, and so on: the multipole hierarchy of §4.7 is literally the Taylor expansion of a delta-distribution source.

**Surface and line distributions.** A surface charge σ on a surface S contributes ρ = σδ_S where δ_S is the surface delta supported on S — in local coordinates, σ(x,y)δ(z−z₀) for a plane. Surface currents and magnetization bound currents are the same construction for **J** and **M**. The discontinuity of E_n across a charged surface, E_n^+ − E_n^− = σ/ε₀, is the distributional form of ∇·**E** = ρ/ε₀: the normal derivative jump *is* the delta layer.

**Test functions and rigor.** A distribution acts only on smooth, compactly supported test functions φ — the space 𝒟 of infinitely differentiable functions vanishing outside a bounded region. This is what licenses the formal manipulations: ∫δ′(x)φ(x)dx = −φ′(0) is *defined* by integration by parts, and "differentiating under the integral" is justified because test functions absorb boundary terms. The physically relevant distributions — δ, δ′, layer deltas — are all of **finite order**, meaning they involve only finitely many derivatives of φ, which is why charge densities built from them remain tractable.

**Layer potentials.** The single- and double-layer potentials — V(**r**) = ∫σ(**r′**)/|**r**−**r′**|dS′ and its normal-derivative counterpart — are the boundary-integral forms of Green's representation: they reduce a volume Poisson problem to an integral equation on the boundary alone. This is the mathematical engine of modern boundary-element methods, and it explains why surface charge σ — not volume ρ — is the natural unknown on conductors: on a conductor the volume charge vanishes identically and all physics lives in the layer.

**Why it matters practically.** (i) Point-charge potentials V = kq/r are locally integrable but not differentiable at the origin; the distributional Laplacian ∇²(1/r) = −4πδ³(r) is the precise statement underlying Poisson's equation for a point charge — the 1/r singularity is integrable, so the theory is well-defined. (ii) Self-energy: the field energy of a point charge ∫ε₀E²/2 dV diverges as 1/a at radius a — the classical divergence that signals the breakdown of point-particle classical electrodynamics and motivates renormalization in QED (→ D21). (iii) Green's functions are distributional inverse operators: G satisfying ∇²G = −δ³/ε₀ is precisely 1/(4πε₀r), and the whole Green's-function machinery of §4.4 is distribution theory in action [D11-B18, B21].

## 4.9 Circuit ODEs: RC, RL, RLC as quasistatic reductions

The lumped-element equations — treated fully in PHYS-D13 — are here derived as field-level reductions, because their domain of validity is a statement about electromagnetism, not about circuits.

**RC circuit.** A capacitor C charging through resistor R: Kirchhoff gives RC dV_C/dt + V_C = V₀, solution V_C(t) = V₀(1 − e^{−t/τ}), τ = RC; discharge is V₀e^{−t/τ}. The field content: the capacitor's E field decays as charge leaks through R; the magnetic field is negligible throughout because currents are tiny and slowly varying — the **electroquasistatic** regime (§6.6). Energy check: initial stored energy U = ½CV₀² is entirely dissipated in R (∫i²R dt = ½CV₀² exactly — Level A integral identity).

**RL circuit.** Analogous: L dI/dt + RI = V₀, I(t) = (V₀/R)(1 − e^{−t/τ}), τ = L/R; energy ½LI² supplied by the source, half dissipated in R during current rise — the same ½ factor as RC. Here the magnetostatic field of the inductor dominates and electric induction is the mechanism: **magnetoquasistatic** regime.

**RLC circuit.** Series RLC driven by DC source or AC: the homogeneous equation Lq̈ + Rq̇ + q/C = 0 is a damped harmonic oscillator with ω₀ = 1/√(LC), damping rate γ = R/2L, quality factor Q = ω₀L/R = (1/R)√(L/C). Three regimes: overdamped (Q < ½), critically damped (Q = ½), underdamped (Q > ½) with ringing at ω_d = √(ω₀² − γ²). Driven response peaks near ω₀ — this is the resonance that makes RLC circuits band-pass filters and the basis of antenna tuning (→ D12/D13). The wave-physics connection: a transmission line is a continuum of coupled LC sections whose dispersion relation ω(k) emerges from the same L and C per unit length — the circuit ODEs are the k→0 shadow of Maxwell's hyperbolic equations (§4.10).

**Worked example — RC discharge with unit audit.** R = 1.0 kΩ, C = 1.0 µF, charged to V₀ = 12.0 V then disconnected from the source and discharged through R. τ = RC = (10³ Ω)(10⁻⁶ F) = 10⁻³ s = 1.0 ms (units: Ω·F = s, since F = C/V = A·s/V and Ω = V/A). After t = 5 ms = 5τ: V_C = 12.0 e^{−5} ≈ 0.0809 V — the capacitor is effectively discharged; residual charge Q = CV ≈ 8.1×10⁻⁸ C. Energy dissipated in R = initial ½CV₀² = ½(10⁻⁶)(144) = 7.2×10⁻⁵ J = 72 µJ, all converted to heat regardless of R's value (only the timescale changes). Sanity: if R were 100 Ω the same energy dissipates in τ = 0.1 ms — R controls rate, not total. These are textbook results [D11-B21, B28]; the field-theoretic justification appears in §6.6.

**Worked example — underdamped RLC ringing.** Series RLC: L = 10 mH, C = 1.0 µF, R = 10 Ω, driven by a 12 V DC step. ω₀ = 1/√(LC) = 1/√(10⁻²·10⁻⁶) = 10⁴ rad s⁻¹ (f₀ ≈ 1.59 kHz); γ = R/2L = 500 s⁻¹; Q = ω₀L/R = 10 ≫ ½ → underdamped. Ring frequency ω_d = √(ω₀² − γ²) ≈ 9.987×10³ rad s⁻¹ — barely shifted because Q is high. The current oscillates for ~Q/π ≈ 3 cycles before decaying, and the capacitor voltage overshoots above the 12 V drive during the first half-cycle (the overshoot factor for a step input is e^{−γt_p} evaluated at the first current maximum, t_p ≈ π/ω_d — giving a peak of order 11–12 V *above* the final value; the exact figure requires solving the driven ODE). Unit checks throughout: LC has units H·F = s² so 1/√(LC) is s⁻¹ ✓ (radians dimensionless); γ = R/L has units Ω/H = s⁻¹ ✓.

**Quasistatic justification.** The lumped approximation requires the circuit's physical size ℓ satisfy ℓ/c ≪ τ — fields establish the lumped state faster than the circuit evolves. For the RC example, ℓ ~ 0.1 m gives light-crossing time ~0.3 ns ≪ τ = 1 ms by six orders of magnitude; the approximation is spectacularly good at power frequencies and degrades only at microwave frequencies where transmission-line effects (→ D12/D13) take over.

## 4.10 PDE classification: elliptic, parabolic, hyperbolic — and energy methods

Maxwell's equations are not one PDE but a coupled system whose character changes with regime. The classification (Level A; standard in PDE theory and in Zangwill §1.4, Jackson Ch. 6 [D11-B18, B19]) organizes the entire phenomenology of the treatise.

- **Elliptic** — Laplace/Poisson ∇²V = −ρ/ε₀. Boundary-value problem: solution at every interior point depends on boundary data everywhere (infinite propagation speed in the elliptic idealization); no time variable. The maximum principle holds: extrema of V occur on the boundary. Well-posed with Dirichlet *or* Neumann data. Domain: all electrostatics, magnetostatics (via ∇²**A** = −μ₀**J**), DC conduction.
- **Parabolic** — diffusion ∂ψ/∂t = D∇²ψ. Initial-value problem: information propagates infinitely fast in the idealized equation but with exponentially damped influence; smoothing is immediate. In electromagnetism this is the **eddy-current/skin-effect equation**: ∇²**B** = μσ∂**B**/∂t for a conductor of conductivity σ, giving skin depth δ = √(2/ωμσ) → D12/D13. Also heat conduction and charge relaxation in conductors (∂ρ/∂t = (σ/ε)∇²ρ → D49).
- **Hyperbolic** — wave equation ∇²ψ − (1/c²)∂²ψ/∂t² = 0. Finite propagation speed c; characteristics carry information; initial-value problem well-posed; solutions do not smooth. This is the radiation regime — the entire content of Part 7's induction-to-radiation arc and of PHYS-D12.

**Energy methods.** Multiply a PDE by the appropriate conjugate variable and integrate: for the wave equation, ∂/∂t(energy density) + ∇·(flux) = sources — the Poynting theorem of §5.12 is precisely this computation. For diffusion, the same procedure yields monotone decay of ∫ψ²dV (the Dirichlet integral dissipates) — the analytic origin of Lenz's-law damping and of the arrow of time in irreversible processes. For elliptic equations, the Dirichlet energy ∫|∇V|²dV is minimized by the solution — the variational principle behind finite-element methods. These energy identities are not bookkeeping: they are how one proves uniqueness, stability, and conservation without solving anything.

**Worked example — skin depth from the parabolic equation.** In a good conductor (σ large) at angular frequency ω, neglect displacement current: ∇×**B** = μσ**E** combined with Faraday's law gives, for harmonic fields, ∇²**B** = iωμσ**B** (Level A derivation; [D11-B19, B20]). Seeking solutions ∝ e^{ikz} transverse to a surface gives k² = iωμσ, i.e., k = (1+i)/δ with δ = √(2/ωμσ). The field amplitude falls as e^{−z/δ} while accumulating phase e^{iz/δ}: penetration depth δ and phase lag are locked together — a direct fingerprint of the parabolic (diffusive) character. Numerical check: copper σ = 5.96×10⁷ S m⁻¹, μ ≈ μ₀ at 60 Hz: δ = √(2/(2π·60·1.2566×10⁻⁶·5.96×10⁷)) = √(2/(2.81×10⁴)) ≈ 8.4×10⁻³ m ≈ 8.4 mm — matching the measured ~8–9 mm skin depth of mains-frequency copper [D11-B19]. At 1 GHz, δ ≈ 2.1 µm: microwave fields live entirely in a micron-scale sheath — the reason RF cavities are hollow and superconducting.

**Characteristics and well-posedness.** The trichotomy also fixes what "well-posed" means. Hyperbolic equations propagate data along characteristic surfaces at finite speed — disturbances cannot precede their cause, and the domain of dependence is compact. Parabolic equations have infinite signal speed but exponential damping: initial data influence the whole future instantly yet negligibly beyond the diffusion length √(Dt). Elliptic equations have no time at all — the solution is a global compromise among all boundary data simultaneously. These are not pedantic distinctions: they explain why electrostatic problems have unique answers with no "initial conditions," why eddy currents in a suddenly energized magnet respond on the magnetic diffusion time μσℓ², and why radiation calculations must respect retarded (not instantaneous) Green's functions.

**Coupling.** Real Maxwell systems mix types: in a conductor, E obeys a diffusion-like equation while the wave equation holds in vacuum regions; at interfaces the matching conditions of §5.11 couple them. The quasistatic regimes (§6.6) are controlled approximations in which one of the two time-derivative terms in Maxwell's equations is dropped, reducing hyperbolic to elliptic (electroquasistatics: neglect displacement current → ∇×**H** = **J**; magnetoquasistatics: neglect ∂**E**/∂t in Faraday's law → ∇×**E** ≈ 0). Understanding *which* term may be dropped under which ωL/c criterion is the central skill of applied electromagnetics [D11-B19, B20].

## 4.11 Complex analysis and conformal mapping in 2D electrostatics

Two-dimensional electrostatics has a powerful special structure: if V(x,y) is harmonic, its harmonic conjugate U(x,y) (defined by Cauchy–Riemann ∂V/∂x = ∂U/∂y, ∂V/∂y = −∂U/∂x) makes w = U + iV an analytic function of z = x + iy. Analytic functions preserve angles — hence the name **conformal mapping** — and preserve the flux integral ∮**E**·d**l** structure, so boundary-value problems map onto simpler geometries (Level A; standard texts [D11-B18, B21, B26]).

**Method.** Given a 2D domain with boundary conditions, find an analytic map w = f(z) taking it to a domain where Laplace's equation is trivially solved (half-plane, strip, annulus, polygon). Since f analytic ⇒ Re f and Im f both harmonic, V = Im f (or Re f) solves the problem in z-plane iff the boundary conditions are preserved — which holds when boundary segments map to equipotentials or flux lines, i.e., when the physical boundary is a coordinate line of the map. Capacitance is preserved as a conformal invariant up to the map's normalization — this is why conformal mapping gave the first exact capacitances of cylinders near planes and of irregular electrodes.

**Canonical maps.** w = z² opens a half-plane to a quadrant; w = log z unwraps annuli to strips; the Joukowski map w = z + a²/z produces airfoil-like shapes and, applied to the cylinder, the exact field of a conducting cylinder in a uniform field. Schwarz–Christoffel maps handle polygons (the capacitor fringing problem: parallel plates of finite width are a polygon in the w-plane). Each map trades geometric complexity for analytic simplicity.

**Worked example — conducting cylinder in a uniform field.** A conducting cylinder of radius a in a uniform applied field **E**₀ = E₀x̂. In polar coordinates the exterior potential is V(r,θ) = −E₀(r + a²/r)cosθ: the r-term is the applied potential, the a²/r term is the induced dipole term required by V = const on r = a. The induced surface charge σ(θ) = −ε₀E₀·2cosθ peaks at θ = 0, π (the "poles" of the cylinder) — the 2D analogue of charge concentration at a conductor's extremities (§3.7a). Field lines crowd around the cylinder and detach smoothly; far away V → −E₀r cosθ, recovering the uniform field. The dipole moment per unit length p/L = 2πε₀a²E₀ — exactly what the multipole expansion (§4.7) predicts as the l = 1 term of a circular boundary [D11-B18, B21].

**The complex potential.** Packaging V and its conjugate U into w(z) = U + iV does more than solve Laplace's equation: field lines are Im w = const and equipotentials are Re w = const, so a single analytic function encodes the entire field geometry — magnitude via |dw/dz| and direction via arg(dw/dz). Singularities of w (logarithms for line charges, poles for point sources) mark the sources. This complex-potential method is the ancestor of the analytic-signal and Hilbert-transform techniques used throughout signal processing and of the complex-variable methods of PHYS-D03's mathematical toolkit.

**Limitations.** Strictly 2D (or translationally invariant 3D — the "2.5D" of transmission lines, → D12/D13); requires the boundary to coincide with field lines or equipotentials of the map; nonlinear media break analyticity. Modern finite-element solvers have displaced conformal mapping for engineering, but mapping remains the source of exact benchmark solutions and the cleanest illustration of potential theory's conformal invariance in 2D.

## 4.12 Dimensional analysis and the two unit systems

**Dimensional analysis.** Buckingham's π theorem (PHYS-D04): any physically meaningful relation among n variables with k independent dimensions reduces to n − k dimensionless groups. In electromagnetism it yields e.g. the skin depth δ ~ √(1/ωμσ) up to a numerical factor of √2, the plasma frequency ω_p = √(ne²/mε₀), and the fine-structure constant α = e²/(4πε₀ℏc) — the single dimensionless coupling of classical EM to quantum theory (α ≈ 1/137.036; Level A, CODATA 2022). Dimensional analysis also *derives* the 1/r² of Coulomb's law up to a dimensionless constant: the only dimensionally consistent force between two charges in vacuum is F ∝ q₁q₂/(ε₀r²) — inverse-square is forced by dimensional homogeneity plus the assumption of isotropy, not by experiment alone [D11-B37].

**SI vs. Gaussian units.** Two self-consistent systems divide the literature. SI (post-2019): ε₀ is a *measured* quantity with relative uncertainty ~1.5×10⁻¹¹, μ₀ is no longer exact — it is determined experimentally through the fine-structure constant; c is exact. Gaussian (cgs): ε₀ = μ₀ = 1, c appears explicitly in Coulomb's law F = q₁q₂/r² and in ∇×**B** = (4π/c)**J** + (1/c)∂**E**/∂t. The two systems differ by factors of 4πε₀ and c on every field quantity; conversion tables are deferred to §13.5 (Part 13). The practical rules used throughout this treatise: SI everywhere; Gaussian formulas quoted only in historical contexts; mixed-unit errors are the most common computational failure in EM — always track units through every line. A caution recorded as Level A: since 2019, writing μ₀ = 4π×10⁻⁷ H/m exactly is an approximation good to ~10⁻¹⁰ — adequate for all engineering, flagged for precision work [D11-B37, B36].

**Worked conversion example.** A Gaussian-unit formula E[G] = 4πσ (field of an infinite sheet with surface charge σ in esu/cm²) is often misquoted as an SI formula. Converting properly: σ_SI [C m⁻²] = σ_esu × (conversion); the clean route is to rederive — infinite sheet in SI gives E = σ/(2ε₀) on each side (§5.2). For σ = 1.0×10⁻⁶ C m⁻²: E = 10⁻⁶/(2·8.854×10⁻¹²) ≈ 5.65×10⁴ V m⁻¹ — a modest surface charge produces a field comparable to a thunderstorm gradient. The lesson generalizes: when in doubt, derive from SI definitions; never paste Gaussian coefficients into SI equations.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (opened)

*(Installment 2 previewed the concept vocabulary; this installment states the six foundational laws of pre-Maxwell electromagnetism in formal form — each with statement, symbols, units, assumptions, and domain of validity — before the Maxwell synthesis of §§5.7–5.13.)*

## 5.1 Coulomb's law

**Statement.** The force between two point charges at rest in vacuum is central, along the line joining them, and

**F** = (1/4πε₀) q₁q₂/r² r̂,    F = k_e q₁q₂/r²,    k_e = 8.9875517923×10⁹ N m² C⁻² (CODATA 2022)     (5.1-1)

**Symbols and units.** q in coulombs (C); r in metres; F in newtons; ε₀ = 8.8541878128×10⁻¹² F m⁻¹ is the vacuum permittivity — post-2019 a measured constant, not defined (Level A; [D11-B37]). Like charges repel, unlike attract; the force obeys Newton's third law exactly for the pair.

**Assumptions and validity.** (i) Charges at rest — magnetostatic corrections enter through relativistic electrodynamics (→ D16); (ii) point charges or spherically symmetric distributions (shell theorem: a uniform spherical shell acts as a point charge at its center for exterior points); (iii) vacuum — matter modifies via ε_r (§5.3); (iv) classical regime — quantum electrodynamics modifies at short distances/strong fields (→ D21). The inverse-square form is verified to extraordinary precision: deviations are parametrized by a photon mass (Yukawa correction) and bounded at the level m_γ < 10⁻¹⁸ eV/c² by laboratory, planetary, and solar-wind tests — equivalently, any inverse-square violation is below ~10⁻¹⁶ fractional over laboratory scales (Level A; [D11-B38, B40, B52]). Historical note: Cavendish performed null inverse-square tests in the 1770s, unpublished; Coulomb's 1785 torsion-balance measurement established the law quantitatively [D11-B3, B42].

**Superposition.** Forces add vectorially — an independent postulate confirmed by all precision tests. Combined with Newton's second law it makes electrostatics a well-defined mechanics of charges. Two structural remarks belong here. First, Coulomb's law plus superposition is *equivalent* to Poisson's equation (§5.3): the field of an arbitrary charge distribution follows by integrating the point-charge field, and the differential form is what makes boundary-value problems tractable. Second, the law's domain quietly excludes radiation: two charges in relative acceleration do not interact instantaneously by (5.1-1) — the retarded interaction is electrodynamics proper (→ §10.7, D12). The static law is the ω→0 shadow of the full theory, exactly as circuit theory is the quasistatic shadow (§6.6).

**Worked example — two charges, force and field.** q₁ = +3.0 nC and q₂ = −2.0 nC separated by r = 4.0 cm in vacuum. F = k_e|q₁q₂|/r² = (8.988×10⁹)(6.0×10⁻¹⁸)/(1.6×10⁻³) = (5.393×10⁻⁸)/(1.6×10⁻³) ≈ 3.37×10⁻⁵ N = 33.7 µN, attractive. Field at q₂'s location due to q₁ alone: E = k_e q₁/r² = (8.988×10⁹)(3.0×10⁻⁹)/(1.6×10⁻³) = 26.96/1.6×10⁻³ ≈ 1.685×10⁴ V m⁻¹ toward q₂ — unit check: N C⁻¹ = V m⁻¹ ✓. The force on q₂ = |q₂|E = (2×10⁻⁹)(1.685×10⁴) = 3.37×10⁻⁵ N, matching. Cross-check via k_e directly — consistent.

## 5.2 Gauss's law

**Statement.** The electric flux through any closed surface equals the enclosed charge divided by ε₀:

∮_S **E**·d**A** = Q_enc/ε₀     (5.2-1)

**Symbols and units.** **E** in V m⁻¹; d**A** vector area element in m²; Q_enc in C; flux in V·m = N·m²·C⁻¹. ε₀ carries the unit conversion; in Gaussian units the RHS is 4πQ_enc.

**Derivation.** For a point charge at the center of a sphere, |**E**| = k_eq/r² is constant over the sphere and ∮ = 4πr²·k_eq/r² = q/ε₀. Off-center placement changes only the angular distribution, not the integral — the solid-angle argument: each surface element subtends dΩ and **E**·d**A** = (k_eq/r²)(r²dΩ cosα) integrates the projection to give k_e q·4π = q/ε₀. Linearity extends the result to arbitrary charge distributions; external charges contribute zero net flux through a closed surface because their field lines enter and leave equally (Level A; [D11-B17, B18]).

**Assumptions and validity.** Exact in vacuum for *any* closed surface, static or time-dependent — it is the integral form of ∇·**E** = ρ/ε₀, one of Maxwell's equations (§5.7). In matter, apply it to **D** for free charge only (§5.8); applied to **E** it correctly includes bound charge. Practical limitation: it yields **E** only when symmetry fixes |**E**| on the Gaussian surface — sphere for point/spherical sources, cylinder for line sources, pillbox for planar sources.

**Figure 4 — Gaussian surfaces and symmetry.** (Archival figure description.) Panel (a): concentric spherical Gaussian surfaces around an off-center point charge inside a sphere — field lines are radial from the charge, nonuniform over each surface, yet the flux integral is identical for every radius because each line crosses every sphere once. Panel (b): coaxial cylinders around an infinite line charge — **E** is radial and constant in magnitude on each cylinder, so ∮ = E·2πrL = λL/ε₀ gives E = λ/(2πε₀r). Panel (c): a pillbox straddling a charged plane — only the two flat faces contribute (edge flux vanishes as the pillbox thins), giving E = σ/2ε₀ on each side. The figure illustrates the three symmetry classes that make Gauss's law calculational rather than merely constraining.

**Worked example — uniformly charged sphere.** Total charge Q spread uniformly through a sphere of radius R, volume charge density ρ = 3Q/4πR³. For a Gaussian sphere of radius r < R: Q_enc = ρ·(4/3)πr³ = Qr³/R³, so E(r)·4πr² = Qr³/(ε₀R³) → E = (1/4πε₀)Qr/R³ — linear in r, vanishing at the center. For r > R: E = (1/4πε₀)Q/r² — the sphere is externally indistinguishable from a point charge at its center (the shell theorem in field form). Unit audit: Q/(ε₀R³)·r has units C/(F m⁻¹·m³)·m = C·N·m²·C⁻¹·m⁻³·m·... cleaner: E = Q_enc/(4πε₀r²) is the master form — Q/(ε₀r²) ~ C/(C²N⁻¹m²·m²) = N/C = V/m ✓. At r = R both branches give E = Q/(4πε₀R²) — continuous, as required since no surface charge exists here. Potential follows by integration: V(r) = (Q/8πε₀R)(3 − r²/R²) inside, V = Q/(4πε₀r) outside; V(R) = Q/(4πε₀R) matches on both sides — the boundary-condition consistency that the uniqueness theorem of §4.4 demands.

## 5.3 Poisson's equation and constitutive relations

**Statement.** Taking the divergence of **E** = −∇V in vacuum gives

∇²V = −ρ/ε₀     (5.3-1)

with Laplace's equation ∇²V = 0 in charge-free regions. **Symbols/units:** V in volts, ρ in C m⁻³, ∇² in m⁻² — dimensional check: ∇²V ~ V/m² = (J/C)/m² = (N·m/C)/m² = N/(C·m) = ρ/ε₀ since ρ/ε₀ ~ (C/m³)/(C²/(N·m²)) = N/(C·m) ✓.

**Conditions.** Requires V single-valued (electrostatic, ∇×**E** = 0) and ρ the *total* charge density including bound polarization charge — in matter the working equation is ∇²φ = −ρ_free/ε for linear dielectrics, where φ is the potential and ρ_free excludes bound charge (Level A; [D11-B20, B24]). Boundary conditions: Dirichlet (V specified), Neumann (∂V/∂n specified), or mixed — uniqueness guaranteed (§4.4).

**Constitutive relations.** Poisson's equation is not closed: it needs ρ, and in matter the response of the medium enters through **D** = ε₀**E** + **P** = ε**E** for a linear isotropic dielectric with ε = ε₀ε_r. The constitutive relation ε_r is an empirical material property — *not* a fundamental law — valid when polarization responds linearly and instantaneously to **E**; it fails for ferroelectrics near transitions, nonlinear optics (→ D15), and frequency-dependent response (Debye relaxation → D49). This distinction — fundamental law vs. constitutive model — is the central structural lesson of Part 5 (full catalog in §5.15).

**Worked example — dielectric slab in a capacitor.** Parallel plates (area A, separation d) filled with linear dielectric ε_r, maintained at potential difference V₀. With no free volume charge, ∇²φ = 0 in each region; symmetry makes φ linear: φ(z) = V₀z/d, E = V₀/d uniform. The displacement **D** = ε₀ε_r**E** is uniform, so ∇·**D** = 0 is consistent with zero free charge. Boundary check at the plates: the free surface charge σ_free = **D**·n̂ = ε₀ε_rV₀/d — the dielectric *increases* the charge the battery must supply by exactly ε_r. Capacitance C = Q/V₀ = ε₀ε_rA/d — the standard result, derived here entirely from Poisson + constitutive law. If instead the slab were electret-like with frozen polarization **P**₀, the equations would acquire a bound-charge source term — the worked contrast between linear response and permanent polarization that returns in §5.8.

## 5.4 Biot–Savart law

**Statement.** The magnetic field of a steady current distribution is

**B**(**r**) = (μ₀/4π) ∫ **J**(**r′**) × (**r** − **r′**) / |**r** − **r′**|³ d³r′     (5.4-1)

with the line-current form **B** = (μ₀/4π) ∫ I d**l′** × (**r**−**r′**)/|**r**−**r′**|³.

**Symbols and units.** μ₀ = 1.25663706212×10⁻⁶ N A⁻² (measured post-2019, relative uncertainty ~1.5×10⁻¹⁰); **J** in A m⁻²; **B** in tesla = N A⁻¹ m⁻¹ = V s m⁻². The kernel has dimensions of 1/length² times μ₀J — giving T per (A/m) source ✓.

**Assumptions and validity.** Strictly magnetostatic: steady currents (∂ρ/∂t = 0, ∇·**J** = 0). The law was distilled from Ørsted's deflection experiments and Biot–Savart's 1820 force measurements between current elements and magnetic poles [D11-B6, B7]; Ampère's 1826 treatise gave the force-between-current-elements formulation — the two are equivalent under steady conditions (the equivalence was historically contested; the modern resolution is in terms of the vector potential → §10.8). **Failure mode:** for time-dependent currents the law omits the displacement-current contribution — the correct general law is the Ampère–Maxwell equation (§5.5, §5.7), and Biot–Savart must be replaced by retarded potentials (→ §10.7, D12). Superposition holds exactly.

**Worked example — field of a long straight wire.** Infinite wire carrying I = 10.0 A. By cylindrical symmetry **B** is azimuthal and constant on circles about the wire; applying the Biot–Savart integral (or Ampère's law, §5.5) gives B = μ₀I/(2πr). At r = 5.0 cm: B = (1.2566×10⁻⁶)(10.0)/(2π·0.050) = (1.2566×10⁻⁵)/(0.31416) ≈ 4.00×10⁻⁵ T = 40.0 µT. Unit audit: μ₀I has units N A⁻¹ = T·m; divided by r (m) gives T ✓. Compare Earth's field ~25–65 µT — a 10 A wire at 5 cm produces a field comparable to Earth's; this is why power-line magnetic fields are measurable at tens of metres (a 100 A line at 20 m gives ~1 µT). Sanity on direction: right-hand rule — thumb along I, fingers curl along **B** (counterclockwise viewed along current direction).

**Worked example — circular loop as magnetic dipole.** A circular loop of radius a carrying steady current I has magnetic moment m = I·(πa²) (direction by right-hand rule). On the axis at distance z the exact Biot–Savart result is B_z = μ₀Ia²/[2(z² + a²)^{3/2}]; for z ≫ a this becomes B_z = μ₀Ia²/(2z³) = μ₀m/(2πz³), the standard on-axis dipole field (the equatorial value is half this; the (3cos²θ − 1) angular structure applies to field components, not a scalar magnitude). Numeric check: I = 1.0 A, a = 1.0 cm, z = 10.0 cm. Exact: B = (1.2566×10⁻⁶)(10⁻⁴)/[2(0.0101)^{3/2}] ≈ 6.2×10⁻⁸ T = 62 nT. Dipole form: μ₀m/(2πz³) = (1.2566×10⁻⁶)(π×10⁻⁴)/(2π×10⁻³) = 6.3×10⁻⁸ T — agreement to ~2%, the residual being the a²/z² correction. This nanotesla-scale field is why loop moments are measured by torque or SQUID magnetometry rather than distant field probes (§8.7).

## 5.5 Ampère's circuital law

**Statement.** The circulation of **B** around a closed loop equals μ₀ times the enclosed conduction current:

∮_C **B**·d**l** = μ₀ I_enc     (5.5-1)

**Symbols and units.** **B**·d**l** in T·m = V·s m⁻¹; I_enc in amperes; μ₀I_enc in T·m ✓.

**Assumptions and validity.** Magnetostatic only — steady currents, ∇·**J** = 0. Like Gauss's law, it is calculational only with symmetry (infinite wire, solenoid, toroid). Its deep significance is what it *lacks*: a time-dependent generalization fails for charging capacitors — the magnetic field around a capacitor gap is nonzero even with no conduction current crossing the gap surface. Maxwell's fix, ∮**B**·d**l** = μ₀(I_enc + ε₀ dΦ_E/dt), introduces the **displacement current** and converts magnetostatics into full electrodynamics (§5.7, §5.14) [D11-B11, B12]. The displacement term is not a small correction: it is the term that makes radiation possible (§7.7).

**Worked example — solenoid field.** A long solenoid with n = 2000 turns per metre carrying I = 2.0 A. Ideal result (nL ≫ radius): B = μ₀nI inside, ≈ 0 outside. B = (1.2566×10⁻⁶)(2000)(2.0) = 5.03×10⁻³ T ≈ 5.0 mT. Unit check: μ₀ [N A⁻²] × n [m⁻¹] × I [A] = N A⁻¹ m⁻¹ = T ✓. This is ~80× Earth's field — strong enough for demonstrations, weak compared to laboratory magnets (NdFeB ~1 T). Derivation path: Amperian rectangle straddling the winding — outside leg contributes zero (B ≈ 0), end faces contribute zero (**B** axial), so B·L = μ₀nLI.

**Consistency check — wire field two ways.** The infinite-wire result B = μ₀I/(2πr) obtained in §5.4 via Biot–Savart must agree with Ampère's law: choose an Amperian circle of radius r coaxial with the wire; by symmetry B is tangential and constant on the circle, so ∮**B**·d**l** = B·2πr = μ₀I → B = μ₀I/(2πr) — identical. This is not coincidence: in magnetostatics the Biot–Savart law and Ampère's law are two faces of one theorem (both follow from ∇×**B** = μ₀**J** with ∇·**B** = 0 via the vector potential, §10.8). Where they disagree — time-dependent circuits — is precisely where magnetostatics ends.

## 5.6 Faraday's law of induction

**Statement.** The electromotive force around any closed loop equals minus the rate of change of magnetic flux through any surface bounded by that loop:

∮_C **E**·d**l** = −dΦ_B/dt,    Φ_B = ∫_S **B**·d**A**     (5.6-1)

**Symbols and units.** EMF in volts (V = Wb s⁻¹ = J C⁻¹); **E**·d**l** in V; Φ_B in webers = T·m² = V·s. The minus sign is Lenz's law — the induced current opposes the flux change, guaranteeing energy conservation (detailed in §3.13a; the deeper justification is that a self-accelerating induction would violate energy conservation — Level A).

**Motional vs. transformer EMF.** Two physically distinct mechanisms share the formula (§3.13a): motional EMF from **v**×**B** acting on charges in a moving conductor (∮(**v**×**B**)·d**l**), and transformer EMF from ∂**B**/∂t acting on stationary charges (∮(−∂**A**/∂t)·d**l** in potential language). The flux rule unifies them but the partition is frame-dependent — a subtlety resolved properly only in relativistic terms (→ D16).

**Worked example — motional EMF of a sliding rod.** A conducting rod of length ℓ = 0.50 m slides at v = 2.0 m s⁻¹ along frictionless rails in a uniform **B** = 0.40 T perpendicular to the rail plane. Charges in the rod feel **v**×**B** = vB = 0.80 V m⁻¹ along the rod; integrating over ℓ gives EMF = vBℓ = 0.80×0.50 = 0.40 V. Unit audit: (m s⁻¹)(T)(m) = T·m²·s⁻¹ = Wb s⁻¹ = V ✓. If the rails are shorted through R = 5.0 Ω, current I = EMF/R = 0.080 A, and the magnetic braking force F = BIL = 0.40×0.080×0.50 = 0.016 N opposes the motion — the mechanical power Fv = 0.032 W equals the electrical dissipation I²R = 0.032 W exactly: Lenz's law as energy conservation made quantitative (Level A identity) [D11-B10].

**Assumptions and validity.** Faraday's law is the most robust of the six: it holds for arbitrary time dependence, in matter (with appropriate **E** being the total field), and survives into relativity essentially unchanged — ∇×**E** = −∂**B**/∂t is one of Maxwell's equations in all regimes (§5.7). The only caveat: for a loop moving through a *non-conservative* field configuration the "flux through the loop" must be defined with care (the proper relativistic statement involves the loop's spacetime history → D16). Experimental basis: Faraday's 1831 ring experiment and the quantitative series of the Experimental Researches [D11-B10, B48].

**Worked example — transformer EMF.** A coil of N = 500 turns, each of area A = 0.020 m², is placed perpendicular to a magnetic field rising uniformly at dB/dt = 0.50 T s⁻¹. Flux linkage λ = NBA; EMF magnitude = N A dB/dt = (500)(0.020)(0.50) = 5.0 V. Unit audit: T·m²·s⁻¹ = Wb s⁻¹ = V ✓. If the coil has total resistance R = 10 Ω, induced current I = EMF/R = 0.50 A, dissipating P = EMF²/R = 25/10 = 2.5 W — supplied mechanically by whatever drives B upward (Lenz's law bookkeeping). This is the operating equation of every transformer and generator (§9.1–9.2).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          4 complete; Part 5 opened (§§5.1–5.6)
CURRENT CHAPTER:       Ch. 4–5 (Parts 4–5)
COMPLETED SECTIONS:    Part 1 (Inst-01); Part 2 complete §§2.1–2.12 (Inst-02);
                       Part 3 complete §§3.1–3.17 (Inst-02 compressed + Inst-03
                       depth pass); Part 4 complete §§4.1–4.12 (Inst-03 +
                       Inst-04); Part 5 §§5.1–5.6 (Inst-04)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.7–5.15 (Maxwell in vacuum, in matter,
                       continuity equation, Lorentz force, boundary conditions,
                       Poynting theorem/stress tensor, wave equation, equation
                       catalog, constitutive vs fundamental); Parts 6–15
                       (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: 22,869 cumulative of 80,000 target (~29%)
SOURCES CONSULTED:     Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky–
                       Phillips 1962; Landau–Lifshitz vol. 8; Purcell & Morin 2013;
                       Feynman Lectures vol. II; Smythe 1968; Sommerfeld 1964;
                       Schwartz 1987; Reitz & Milford 1991; CODATA 2022; NIST SI
                       2019; PDG; Williams–Faller–Hill 1971; Lakes 1998;
                       Whittaker; Darrigol 2000; Siegel 1991; Buchwald 1985
EQUATIONS DOCUMENTED:  Multipole kernel expansion (4π/(2l+1))(r′^l/r^{l+1})
                       Y*Y; addition theorem Σ_m Y_lm Y*_lm = (2l+1)/4π P_l;
                       multipole moments q_lm = ∫ρr′^lY*_lm d³r′; Dirac delta as
                       functional ⟨δ,φ⟩ = φ(0); point dipole = −p·∇δ³;
                       ∇²(1/r) = −4πδ³; surface delta σδ_S; RC/RL/RLC solutions,
                       τ = RC, τ = L/R, ω₀ = 1/√(LC), Q = ω₀L/R; skin depth
                       δ = √(2/ωμσ); Coulomb F = k_e q₁q₂/r² (k_e = 8.9875517923e9);
                       Gauss ∮E·dA = Q_enc/ε₀; Poisson ∇²V = −ρ/ε₀; Biot–Savart
                       B = (μ₀/4π)∫J×(r−r′)/|r−r′|³dV′; wire field μ₀I/2πr;
                       Faraday ∮E·dl = −dΦ_B/dt; Ampère ∮B·dl = μ₀I_enc;
                       solenoid B = μ₀nI
IMPORTANT CONCEPTS ESTABLISHED: multipole series as spherical Fourier analysis;
                       addition theorem for translating sources; distribution theory
                       as rigorous foundation of point charges/surface charges;
                       self-energy divergence as classical breakdown signal;
                       circuit ODEs as quasistatic field reductions (RC energy
                       audit ½CV₀²); PDE trichotomy elliptic/parabolic/hyperbolic
                       mapped to electrostatics/skin-effect/radiation; energy
                       methods as proof machinery; conformal mapping for 2D
                       boundary values; dimensional analysis forcing inverse-
                       square form; SI post-2019 ε₀, μ₀ as measured constants;
                       formal law-statement format (statement/symbols/units/
                       assumptions/validity) adopted for Part 5
CROSS-REFERENCES CREATED: PHYS-D12 (skin depth, solenoid, transmission-line LC
                       ladder, retarded potentials), D13 (circuit ODEs, quasistatic
                       reduction, conformal line capacitance), D14 (conformal
                       invariance of 2D problems), D15 (nonlinear media breaking
                       constitutive linearity), D16 (frame dependence of motional
                       vs transformer EMF, relativistic flux rule), D18/D20
                       (spherical harmonics eigenfunctions), D21 (self-energy
                       divergence → renormalization), D26/D27 (constitutive
                       response, Debye relaxation), D36 (plasma frequency),
                       D49 (charge relaxation diffusion), D04 (Buckingham π,
                       α)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski (Part 10 §10.10); photon mass
                       bounds (Part 12); inverse-square violation limits tighten
                       with each metrology cycle — flag as living constraint
KNOWN ERRORS REQUIRING REVIEW: none identified this installment
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-05.md — complete Part 5
                       (§§5.7–5.15: Maxwell's four equations in vacuum with
                       statement/symbols/units/assumptions/validity for each;
                       equations in matter with D, H and free-charge form;
                       continuity equation; Lorentz force law; boundary
                       conditions at interfaces incl. time-dependent
                       generalization; Poynting theorem and Maxwell stress
                       tensor; wave equation and c = 1/√(μ₀ε₀); equation
                       catalog table; constitutive relations vs fundamental
                       laws) then begin Part 6 (§§6.1–6.10: theoretical
                       frameworks — action-at-a-distance, field framework,
                       electrostatic/magnetostatic/quasistatic frameworks,
                       covariance preview, energy-momentum framework, model
                       hierarchy and failure modes).
```

---

*End of Installment 4. Cumulative word count tracked in 00_metadata.json.*
