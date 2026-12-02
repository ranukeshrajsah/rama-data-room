---
title: "PHYS-D09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-07.md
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
actual_word_count: "5,770 (this installment, per wc -w; cumulative 46,488)"
completion_status: "IN PROGRESS — Installment 7 (Part 7 continued)"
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
ACTUAL WORD COUNT:      5,770 (this installment, per wc -w; cumulative 46,488)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (Part 7 continued)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Tensor algebra and index notation (D03); multivariable
                        calculus; ODEs/PDEs; the Part 5 balance laws and Part 6
                        framework hierarchy
PRIMARY SUBJECTS:       Euler–Bernoulli and Timoshenko beam bending, plane
                        elasticity (Airy stress function, Flamant solution,
                        Kirsch hole), axisymmetric elasticity (Lamé cylinder,
                        spherical cavity), Hertz contact mechanics, elastodynamic
                        waves (P/SV/SH, Rayleigh/Love waves), resonance and
                        vibration of continua, quality factor
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08,
                        PHYS-D10, PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28,
                        PHYS-D30, PHYS-D37, PHYS-D38, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Airy stress function and biharmonic equation;
                        Fourier/Bessel separation of variables; eigenvalue
                        problems for rods/beams/plates; contact mechanics
                        integral formulations
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Timoshenko & Goodier; Timoshenko & Woinowsky-Krieger;
                        Landau–Lifshitz; Sadd; Johnson (Contact Mechanics);
                        Love; Saint-Venant; Cagniard lineage via Maugin
SECONDARY SOURCES:      Bower; Reddy; Lai–Rubin–Krempl; Malvern; solidmechanics.org;
                        Nemat-Nasser & Hori; Bigoni
KNOWN LIMITATIONS:      Installments 8–9 pending; Part 7 §§7.9–7.15 incomplete;
                        Parts 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-08.md (Part 7 continuation — §7.9 plasticity
                        phenomena onward)
```

**Installment:** 07 · **Parts covered:** Part 7 §§7.3–7.8 · **Evidence classification:** Level A–E tagged inline; source classes per S2.

## Contents of this installment

- §7.3 Bending of beams: Euler–Bernoulli, Timoshenko correction
- §7.4 Plane problems: Airy stress function; Flamant solution; wedge problems; Kirsch hole
- §7.5 Axisymmetric problems: Lamé thick cylinder; spherical cavity; pressurized shells
- §7.6 Contact mechanics: Hertz theory; adhesion preview; rough contact
- §7.7 Elastodynamic waves: P/SV/SH; Rayleigh and Love waves
- §7.8 Resonance and vibration of continua

---

# PART 7 (CONTINUED) — PHYSICAL PHENOMENA & MECHANISMS (§§7.3–7.8)

## 7.3 Bending of beams

**Euler–Bernoulli beam theory.** The beam is the workhorse of structural mechanics: a member with one dimension (length L) much greater than the other two, loaded transversely. Euler–Bernoulli theory makes two kinematic assumptions: (i) plane sections remain plane and perpendicular to the neutral axis (Kirchhoff hypothesis, the beam analogue of §6.7's plate assumption); (ii) shear deformation is neglected. The axial displacement is u_x = −y·w'(x) where w(x) is the transverse deflection and y measured from the neutral axis; the axial strain is ε_x = −y w''(x), giving bending stress σ_x = −E y w''(x). Equilibrium of a beam element yields the **moment–curvature relation** M(x) = −EI w''(x) and the governing equation

EI w''''(x) = q(x),

with E Young's modulus, I the second moment of area about the neutral axis, and q the distributed transverse load. The fourth-order ODE — versus the second-order of a string — reflects that bending stiffness involves *curvature* (second derivative of deflection) rather than slope. Boundary conditions: at a free end M = EI w'' = 0 and shear V = −EI w''' = 0; at a clamped end w = 0 and w' = 0; at a simple support w = 0 only. (Level A; src: [D09-B53], [D09-B37], [D09-B54].)

**Stress distribution and section properties.** The bending stress σ_x = M y/I is linear in y, zero at the neutral axis, maximum at the extreme fiber: σ_max = M c/I where c is the distance to the outermost fiber — for a rectangular section b×h, I = bh³/12 and σ_max = 6M/(bh²); for a circular section I = πR⁴/4 and σ_max = 4M/(πR³) (same form as the torsion result of §7.2 with M replacing T — the deep duality between bending and torsion of circular sections). The shear stress distribution τ_xy = VQ/(Ib) is parabolic for a rectangle — maximum at the neutral axis, zero at the surfaces — the *opposite* pattern to bending stress, a fact that governs where beams fail in shear vs bending. The **section modulus** Z = I/c converts moment directly to stress: σ_max = M/Z — the engineering design quantity. (Level A; src: [D09-B53], [D09-B37].)

**Deflections and the integration constants.** Integrating EI w'''' = q four times gives w(x) with four constants fixed by the boundary conditions — two geometric (deflection, slope) and two force (moment, shear) at the ends. The standard results: simply supported beam, central point load P, span L: w_max = PL³/(48EI), σ_max = PL/(4Z)·(midspan moment PL/4); cantilever, end load P, length L: w_tip = PL³/(3EI), σ_max = PL/Z at the fixed end. The cubic scaling w ∝ L³ is the signature of bending: doubling span increases deflection eightfold — the reason long beams need depth or stiffeners. The strain energy U = ∫M²/(2EI)dx and Castigliano's theorem (∂U/∂P = deflection at load point) provide the energy-method route for indeterminate and combined loading. (Level A; src: [D09-B53], [D09-B37], [D09-B52].)

**Timoshenko correction: shear deformation.** Euler–Bernoulli fails when the beam is *deep* relative to its span (h/L ≳ 1/10) or made of low-shear-modulus material (composites, sandwich cores). Timoshenko theory adds an independent rotation ψ(x) of the cross-section (sections remain plane but need not stay perpendicular to the axis), giving two coupled equations: bending moment M = −EIψ' and shear force V = kGA(w' − ψ) where k ≈ 5/6 is the shear correction factor for rectangles. The additional shear deflection w_s = V/(kGA) adds to the bending deflection; for a simply supported beam the total center deflection becomes w = w_bending + w_shear with w_shear = PL/(4kGA) for central point load — independent of L³, so shear matters most for short, deep beams. The ratio of shear to bending deflection ~ (E/kG)(h/L)²·(shape factor) quantifies when the correction is needed: for steel h/L = 0.2 gives a few percent correction; for a composite sandwich beam the low core shear modulus can make shear deflection *dominant*. (Level A; src: [D09-B53], [D09-B54], [D09-B37].)

**Worked example — beam sizing with unit audit.** A simply supported steel beam (E = 200 GPa, σ_allow = 160 MPa) spans L = 4 m carrying uniform load q = 20 kN/m. Max moment M = qL²/8 = 20000×16/8 = 40,000 N·m = 40 kN·m. Required section modulus Z ≥ M/σ = 40,000/160×10⁶ = 2.5×10⁻⁴ m³ = 250 cm³. A W-shape with Z ≈ 250 cm³ (e.g., W310×39 or similar) suffices for strength. Deflection check: I ≈ Z·c ≈ 250×10⁻⁶×0.155 ≈ 3.9×10⁻⁵ m⁴ (approximate). w_max = 5qL⁴/(384EI) = 5×20000×256/(384×2×10¹¹×3.9×10⁻⁵) = 2.56×10⁷/(384×7.8×10⁶) = 2.56×10⁷/3.0×10⁹ = 8.5×10⁻³ m = 8.5 mm. Allowable deflection typically L/360 = 11.1 mm — passes but close; L/250 = 16 mm would be comfortable. Unit check: qL² = N/m·m² = N·m ✓; 5qL⁴/384EI = (N/m·m⁴)/(Pa·m⁴) = N·m³/(N·m²) = m ✓. Note the two criteria give different sections — strength picked Z, serviceability picked I — and for this beam deflection nearly governs, a classic design lesson (long-span beams are deflection-critical, short beams strength-critical). (Level A for formulas; Level B for section approximations, src: [D09-B53], [D09-B37], [D09-B54].)

**Beyond statics: beam vibrations preview.** The same beam equation with inertia gives the dynamic form ρA ẅ + EI w'''' = q — an Euler–Bernoulli beam supports traveling waves and standing modes (§7.8 develops); the static results above are the ω → 0 limit. This preview matters because §7.8's resonance analysis reuses the same I and A — the static section properties are the dynamic ones. (Level A; src: [D09-B53], [D09-B10 context].)

## 7.4 Plane problems

**The Airy stress function.** Two-dimensional problems — long prismatic bodies loaded uniformly along the third dimension (plane strain) or thin plates loaded in-plane (plane stress) — admit a scalar potential that satisfies the biharmonic equation. With body force zero, equilibrium ∂σ_ij/∂x_j = 0 is identically satisfied by

σ_xx = ∂²Φ/∂y²,  σ_yy = ∂²Φ/∂x²,  σ_xy = −∂²Φ/∂x∂y,

provided compatibility requires ∇⁴Φ = ∂⁴Φ/∂x⁴ + 2∂⁴Φ/∂x²∂y² + ∂⁴Φ/∂y⁴ = 0 — the **biharmonic equation**, the 2D signature of isotropic elasticity (the same operator as the plate equation of §6.7 and the torsion function of §7.2, a recurring structural theme). Any biharmonic Φ generates an equilibrium stress field satisfying compatibility; finding the right Φ for a boundary condition is the art of the Airy method, historically the main tool of 19th-century elasticity (Beltrami, Morera functions are special cases). (Level A; src: [D09-B53], [D09-B37], [D09-B12], [D09-B13].)

**The Flamant solution: line load on a half-space.** The canonical plane problem: a concentrated normal force P per unit length applied at the surface of an elastic half-space ( Flamant 1891). In polar coordinates centered at the load: σ_r = −(2P/π)(cosθ)/r, σ_θ = σ_rθ = 0 — a purely radial stress field decaying as 1/r. The stress trajectories are a fan of radial lines; isostress contours are circles through the load point. Physically: the load spreads radially into the half-space, and at depth the stress magnitude falls as 1/r — slow decay, which is why surface loads affect deep material and why foundation design is hard. The Flamant solution is the 2D analogue of the Boussinesq point-load solution (3D, decaying as 1/r²) — the pair of "fundamental solutions" for half-space problems, and the building blocks of boundary-element methods. (Level A; src: [D09-B53], [D09-B37].)

**Kirsch hole: stress concentration.** A circular hole of radius a in an infinite plate under remote uniaxial tension σ_∞ perpendicular to... — the Kirsch solution (1898) gives the stress around the hole: at the hole edge (r = a), the tangential stress σ_θθ = σ_∞(1 − 2cos2θ), so at θ = 0 (the point where the hole edge is perpendicular to the load... at the sides of the hole aligned with loading): σ_θθ = −σ_∞ (compression at the "equator" relative to load axis — actually at θ=0,±π the hoop stress is σ_∞(1−2) = −σ_∞; at θ = ±π/2, σ_θθ = 3σ_∞). The maximum tensile hoop stress is **3σ_∞** at the hole's "poles" — the **stress concentration factor K_t = 3** for a circular hole in tension, independent of hole size. This is the quantitative origin of the rule "holes triple the local stress" and the reason drilled holes nucleate fatigue cracks at their edges — the first quantitative failure analysis in the treatise, and the direct ancestor of §7.12's crack-tip singularity (the crack is the a → notch limit). (Level A; src: [D09-B53], [D09-B37], [D09-B21 context].)

**Worked example — Kirsch concentration with unit audit.** A 10 mm thick steel plate (E = 200 GPa, σ_y = 250 MPa) has a 20 mm diameter hole and carries remote tension σ_∞ = 100 MPa. Hoop stress at the hole edge at the critical point: σ_θθ = 3σ_∞ = 300 MPa > σ_y = 250 MPa — the hole-edge material yields locally even though the nominal stress is only 40% of yield. This is *local* yielding: a small plastic zone forms at the hole edge while the rest of the plate remains elastic — the basis of elastic-plastic fracture mechanics (§7.12, §10.5) and the reason net-section yielding, not nominal stress, often governs hole design. If the hole were an elliptical notch with aspect ratio a/b = 10 (semi-axes), Inglis's result gives K_t ≈ 1 + 2√(a/ρ) where ρ = b²/a is the tip radius of curvature: for a = 10 mm, ρ = 0.1 mm, K_t ≈ 1 + 2√(100) = 21 — a stress concentration of 21×, enough to crack steel at σ_∞ = 12 MPa. The Inglis crack (a → sharp notch, ρ → 0) predicts *infinite* stress — the singularity that Griffith's energy argument and Irwin's K-field (§7.12) resolved. Unit check: K_t dimensionless; σ_θθ in MPa = σ_∞ × dimensionless ✓. (Level A for Kirsch/Inglis; Level B for the specific geometry values, src: [D09-B53], [D09-B37], [D09-B45].)

**Wedge and corner problems.** The Flamant solution generalizes to wedges (angular sectors with various opening angles and edge conditions) — the stress field near a sharp corner depends on the wedge angle and boundary conditions, with singularities for reentrant corners (the mathematical origin of stress concentrations at notches, holes, and cracks). The Kolosov–Muskhelishvili complex potentials (statement level, §4.6) provide the unified complex-variable framework for all these 2D solutions: φ(z), χ(z) analytic functions generating stress and displacement — the Airy function is their real-part shadow. The plane-problem toolkit (Airy, complex potentials, Fourier series for finite geometries) solved essentially all tractable 2D elasticity problems of the 19th–20th centuries — and remains the fastest route to closed-form stress fields for novel geometries. (Level A; src: [D09-B53], [D09-B37], [D09-B12], [D09-B13].)

## 7.5 Axisymmetric problems

**The Lamé thick-cylinder solution.** For a hollow cylinder (inner radius a, outer radius b) under internal pressure p_i and external pressure p_o, axisymmetry reduces the problem to radial equilibrium dσ_r/dr + (σ_r − σ_θ)/r = 0 with σ_θ = σ_r + r dσ_r/dr. The general solution — the **Lamé equations** — is

σ_r(r) = A − B/r²,  σ_θ(r) = A + B/r²,

with A, B fixed by boundary conditions σ_r(a) = −p_i, σ_r(b) = −p_o (compression negative). The stresses are *not* uniform through the wall: σ_θ is maximum at the inner surface — the reason pressure vessels fail at the bore first. For a thick cylinder with p_o = 0: σ_θ(a) = p_i(b² + a²)/(b² − a²) — always greater than p_i, diverging as b/a → 1 (thin wall → membrane hoop stress σ_θ ≈ p_i a/t recovered in the limit). The radial stress σ_r is compressive throughout, maximum magnitude p_i at r = a, zero at r = b. (Level A; src: [D09-B53], [D09-B37], [D09-B11].)

**Worked example — pressure vessel with unit audit.** A steel pressure vessel: inner radius a = 0.5 m, wall thickness t = 25 mm → b = 0.525 m, internal pressure p_i = 10 MPa, external atmospheric (p_o ≈ 0). Thin-wall check: t/a = 0.05 — marginal; use Lamé exactly. b²/a² = 0.2756/0.25 = 1.1025. σ_θ(a) = p_i(b²+a²)/(b²−a²) = 10×(0.2756+0.25)/(0.2756−0.25) = 10×0.5256/0.0256 = 205.3 MPa. Thin-wall approximation σ_θ = p_i a/t = 10×0.5/0.025 = 200 MPa — 2.6% low, acceptable here but the Lamé value is exact. σ_θ(b) = p_i·2a²/(b²−a²)·(b²/(a²+b²))... simpler: σ_θ(b) = A + B/b² with A = p_i a²/(b²−a²) = 10×0.25/0.0256 = 97.7 MPa, B = p_i a²b²/(b²−a²) = 97.7×0.2756 = 26.9 MPa·m²... units: B has units Pa·m². σ_θ(b) = 97.7 + 26.9/0.2756 = 97.7 + 97.6 = 195.3 MPa — hoop stress varies only 10 MPa through this thin wall, consistent with the membrane approximation. Radial stress σ_r(a) = −p_i = −10 MPa, σ_r(b) = 0. Yield check: von Mises at inner surface ≈ σ_θ − σ_r = 205.3 − (−10) = 215 MPa (plane stress approx) < σ_y = 250 MPa — safe but close; the inner surface is indeed the critical location, validating the design rule. Unit check: p_i·(m²)/(m²) = Pa ✓; B/r² = Pa·m²/m² = Pa ✓. (Level A; src: [D09-B53], [D09-B37], [D09-B11].)

**Spherical cavity and pressurized shells.** The spherical analogue — a thick spherical shell under internal pressure — gives σ_r = A − 2B/r³, σ_θ = σ_φ = A + B/r³, with the tangential stress again maximum at the inner surface but with a different geometric factor: for a thin spherical shell σ_θ ≈ p_i a/(2t) — *half* the cylindrical hoop stress for the same p_i a/t, because the sphere's curvature supports pressure in two directions instead of one. This factor-of-two is why spherical pressure vessels are more efficient than cylindrical ones — the same wall carries twice the pressure. The general axisymmetric framework also covers: pressurized holes (Kirsch analogue in 3D — the spherical cavity in an infinite body has a stress concentration of 3/2 for hydrostatic tension... the precise factor depends on loading), shrink-fit problems (thermal interference fits — §6.4 coupling), and rotating disks (the spinning-disk problem where σ_r, σ_θ grow as ρω²r² — the basis of turbine design and of Earth's equatorial bulge). (Level A; src: [D09-B53], [D09-B37], [D09-B36].)

**Where axisymmetric solutions matter.** Pressure vessels, pipes, shafts under pressure, bolted joints (the axisymmetric stress field around a hole in a plate under pin loading), shrink fits, flywheels, and geophysical problems (Earth's interior stresses, glacier flow → D37) all reduce to these solutions. The Lamé solution is also the *verification test* for every axisymmetric finite-element code — the benchmark against which numerical solutions are certified. (Level A; src: [D09-B53], [D09-B42], [D09-B37].)

## 7.6 Contact mechanics

**Statement of the problem.** When two elastic bodies touch, the contact area, pressure distribution, and approach (mutual indentation) are determined by elasticity — the bodies deform locally, and the pressure distribution depends on both geometry and material properties. The problem is inherently nonlinear (the contact area itself is unknown a priori) and local (stresses decay rapidly away from contact), which is why Hertz's 1881–82 theory [D09-B33] — the first rigorous solution — remains the foundation. (Level A; src: [D09-B55], [D09-B33].)

**Hertz theory: sphere on flat.** Two elastic bodies with radii R_1, R_2 and moduli E_1, E_2, Poisson ratios ν_1, ν_2 pressed together by normal force P. The contact is circular with radius

a³ = (3P/4) · R* / E*,   where 1/R* = 1/R_1 + 1/R_2,  1/E* = (1−ν_1²)/E_1 + (1−ν_2²)/E_2,

the maximum pressure at center p_0 = 3P/(2πa²), and the pressure distribution p(r) = p_0√(1 − r²/a²) — hemispherical, zero at the contact edge r = a. The approach (approach distance) δ = a²/R*. Key scalings: a ∝ P^(1/3) — contact area grows sublinearly with load; p_0 ∝ P^(1/3) — pressure grows slowly. The stress field outside contact has the familiar Boussinesq/Flamant character (§7.4) — subsurface shear stresses peak at depth ~0.5a below the contact center, which is where rolling-contact fatigue cracks nucleate in bearings and rails. (Level A; src: [D09-B55], [D09-B33], [D09-B34].)

**Worked example — steel ball on steel plate with unit audit.** A steel ball R = 10 mm pressed into a flat steel plate (same material, so E* = E/[2(1−ν²)] = 200e9/[2(0.91)] = 1.099×10¹¹ Pa = 109.9 GPa; R* = R/2 = 5 mm for sphere-on-flat of same radius... careful: 1/R* = 1/R_1 + 1/R_2 with R_2 = ∞ (flat) → R* = R_1 = 10 mm). Load P = 100 N. a³ = (3×100/4)×0.010/1.099×10¹¹ = 75×0.010/1.099×10¹¹ = 0.75/1.099×10¹¹ = 6.82×10⁻¹² m³ → a = (6.82×10⁻¹²)^(1/3) = 1.897×10⁻⁴ m = 0.19 mm. p_0 = 3×100/(2π(1.897×10⁻⁴)²) = 300/(2π×3.60×10⁻⁸) = 300/2.262×10⁻⁷ = 1.33×10⁹ Pa = 1.33 GPa. Unit check: P/E*·R* = N/(Pa·m) = N/(N/m²·m) = m — times dimensionless 3/4 → m³ under cube root ✓; p_0 = N/m² = Pa ✓. The 1.33 GPa peak pressure — six times steel's yield — means the contact zone is fully plastic for this load; Hertz theory's *elastic* assumption fails (real contact is elastic-plastic, handled by extending Hertz with plasticity corrections or finite element). This is the classic Hertz limitation: it assumes elastic half-space behavior, valid only while p_0 < ~1.1σ_y (the Tabor/Johnson criterion for incipient plasticity — actually the commonly cited limit is p_0 ≈ 1.1Y for fully plastic transition). At p_0 = 1.33 GPa vs σ_y = 250 MPa–1 GPa depending on steel, the elastic Hertz solution is marginal — a real demonstration that even the canonical contact theory has a framework boundary (§6.9). (Level A for Hertz formulas; Level B for the plasticity criterion, src: [D09-B55], [D09-B33], [D09-B34].)

**Adhesion, roughness, and the frontier.** Real contacts add three complications. (i) **Adhesion**: surface forces add an attractive term — the JKR theory (1971) adds surface energy γ to Hertz, increasing contact radius and pull-off force F_ad = 3πγR* (JKR) vs the DMT alternative 2πγR* — the JKR/DMT transition depends on the Tabor parameter μ_T = (R*γ²/E*²z_0³)^(1/3) comparing elastic deformation to interaction range z_0. (ii) **Roughness**: real surfaces are fractal-ish; true contact occurs at asperity summits — the real contact area is ~1% of nominal, pressures at asperities are GPa-scale, and friction emerges from adhesion shearing at these junctions (Bowden–Tabor picture). (iii) **Dynamics**: impact (Hertzian impact duration and coefficient of restitution), fretting, and wear all build on the static solution. Mindlin's extension to tangential loading with slip annuli [D09-B34] gives the Cattaneo–Mindlin solution for partial slip — the basis of contact fatigue and bolted-joint analysis. (Level A for the theories; Level B for the numerical criteria, src: [D09-B55], [D09-B34], [D09-B33].)

**Where contact matters.** Bearings, gears, bolted joints, tire-road interaction, biomechanical joints (articular cartilage contact → D38), nanoindentation (§8.4 — the Oliver–Pharr analysis inverts Hertz-like contact to measure hardness and modulus), and geophysics (fault contact, ice friction) all reduce to contact mechanics. The Hertz solution is the *reference state* — every real contact is a perturbation of it, and the perturbation parameters (adhesion, roughness, plasticity, tangential load) define the research frontier. (Level A; src: [D09-B55], [D09-B48 context].)

## 7.7 Elastodynamic waves

**Wave equation and the three polarizations.** The elastodynamic equation of §5.9 — ρü = μ∇²u + (λ+μ)∇(∇·u) + ρb — supports three wave types in an infinite isotropic solid, decomposed via Helmholtz potentials: **P-waves** (pressure/longitudinal, ∇×u = 0, displacement parallel to propagation, speed c_L = √((λ+2μ)/ρ)) and **S-waves** (shear/transverse, ∇·u = 0, displacement perpendicular, speed c_T = √(μ/ρ)). In bulk, P-waves travel ~√3× faster than S-waves for ν = 0.25 — the basis of seismic wave identification (P arrives first). S-waves further split into **SV** (polarized in the propagation–vertical plane) and **SH** (horizontal polarization) in layered media. The wave speeds are material constants: for steel c_L ≈ 5.9 km/s, c_T ≈ 3.1 km/s (§5.9's worked values); for aluminum c_L ≈ 6.4 km/s, c_T ≈ 3.1 km/s; for rubber c_T ≈ 20–60 m/s — six orders of magnitude variation across materials, the quantitative basis of acoustic/ultrasonic nondestructive testing. (Level A; src: [D09-B53], [D09-B37], [D09-B10 context], [D09-B36].)

**Rayleigh surface waves.** At a free surface, a coupled P–SV wave propagates along the surface with displacement decaying exponentially with depth — the **Rayleigh wave**, speed c_R ≈ 0.92–0.95 c_T (the exact root of the Rayleigh equation depends weakly on ν; for ν = 0.25, c_R ≈ 0.919 c_T). Rayleigh waves carry most of the energy of seismic events and dominate ultrasonic surface inspection; their retrograde elliptical particle motion (surface particles move in ellipses opposite to propagation direction at the top) is the signature used in laser-ultrasonics and seismology. SH waves cannot exist as Rayleigh waves (they need a layer boundary) — the polarization selection rule. (Level A; src: [D09-B53], [D09-B37], [D09-B10 context].)

**Love waves and guided modes.** In a layer over a half-space, SH waves reflect between the free surface and the layer boundary and interfere constructively at discrete speeds — **Love waves**, guided modes with energy trapped in the layer, speed between c_T(layer) and c_T(substrate). Similarly, P-SV waves in layers produce **Rayleigh–Lamb guided modes** in plates — the basis of ultrasonic nondestructive evaluation (measuring thickness and defects via guided-wave dispersion) and of seismic surface-wave tomography. The general result: boundaries convert bulk waves into guided modes with discrete spectra — the wave-mechanical analogue of the normal modes of §7.8, and the reason "wave speed in a plate" is not a single number but a dispersion curve ω(k). (Level A; src: [D09-B53], [D09-B37], [D09-B10 context].)

**Worked example — wave arrival times with unit audit.** In a steel plate (c_L = 5.9 km/s, c_T = 3.1 km/s), a transient source at distance d = 1.0 m produces P-arrival at t_P = d/c_L = 1.0/5900 = 1.69×10⁻⁴ s = 169 μs and S-arrival at t_S = 1.0/3100 = 3.23×10⁻⁴ s = 323 μs. The S−P lag = 154 μs — measurable with MHz ultrasonic transducers (period ~1 μs), which is why ultrasonic flaw detection works: the time-of-flight difference localizes the source. Rayleigh wave at c_R = 0.92×3.1 = 2.85 km/s arrives at 351 μs — *after* the S-wave, slower than bulk shear despite being a surface wave, a classic counterintuitive result. For concrete (c_L ≈ 4.0 km/s, c_T ≈ 2.3 km/s, ρ ≈ 2400 kg/m³) the same geometry gives t_P = 250 μs, t_S = 435 μs — slower and more dispersive due to aggregate scattering, which is why concrete ultrasonic testing has lower resolution than steel. Unit check: distance/speed = m/(m/s) = s ✓. (Level A for wave speeds as typical values; Level B for the concrete figures, src: [D09-B53], [D09-B37], [D09-B62 context].)

**Elastodynamics as the bridge to D10.** The continuum mechanics of waves — potentials, boundary conditions, mode conversion at interfaces, attenuation — is the subject of D10 (wave physics); D09's contribution is the *elastic constitutive foundation*: the wave speeds are determined entirely by λ, μ, ρ (§5.9), and the existence of the three polarizations follows from isotropic symmetry. The boundary between the domains is clean: D09 derives the wave equation and its solutions in infinite media and simple geometries; D10 treats the full wave physics — diffraction, scattering, seismology, acoustoelasticity. (Level A; src: [D09-B53], [D09-B36].)

## 7.8 Resonance and vibration of continua

**Normal modes: the eigenvalue problem.** A finite elastic body with free or constrained boundaries supports discrete standing-wave solutions — **normal modes** — at eigenfrequencies determined by the wave equation plus boundary conditions. For a free–free rod of length L: longitudinal modes at f_n = nc_L/(2L) (n = 1, 2, ...) — the same result as an open-open organ pipe, because both are 1D wave equations with stress-free ends. For a bar fixed at one end: f_n = (2n−1)c_L/(4L) — quarter-wave, like a stopped pipe. These 1D results are exact and form the calibration standard for vibration testing. For beams (§7.3's equation with inertia ρA ẅ + EI w'''' = 0), the mode shapes are not sinusoidal — the dispersion relation ω² = (EI/ρA)k⁴ makes beam waves dispersive (ω ∝ k², unlike non-dispersive rod waves ω = c_L k) — and the eigenfrequencies scale as f_n ∝ (β_n L)²√(EI/ρA)/(2πL²) with β_nL the roots of the characteristic equation (4.730, 7.853, ... for cantilever). For plates (§6.7's ∇⁴ operator), modes are doubly-indexed (m,n) with frequencies scaling as f ∝ (h/L²)√(E/ρ)·(m²+n²) — the thin-plate dispersion. (Level A; src: [D09-B53], [D09-B54], [D09-B37].)

**Quality factor and damping.** Real continua dissipate energy — internal friction (anelasticity), viscoelastic damping (§6.5/§7.11), radiation into surroundings. The **quality factor** Q = 2π·(energy stored)/(energy dissipated per cycle) = f_n/Δf where Δf is the resonance bandwidth at half-power — equivalently Q = ω_n/(2ζω_n) with ζ the damping ratio. Q ranges enormously: ~10⁴–10⁶ for metals (very low damping — rings for seconds), ~10–100 for polymers and soft tissue (high damping — thud rather than ring), ~10⁵+ for sapphire and silicon (the basis of MEMS resonators' frequency stability, → D30). The Q-factor is measurable by the resonance bandwidth or ring-down time τ = Q/(πf_n) — for a 1 kHz mode with Q = 10⁴, τ = 10⁴/(π×1000) = 3.2 s — audible ring-down. Damping mechanisms map onto the framework hierarchy: hysteretic damping → §6.5 viscoelasticity; radiation damping → §7.7 wave escape; nonlinear damping → amplitude-dependent (higher at large amplitude — the signature of joint slip and microplasticity). (Level A for definitions; Level B for typical Q values, src: [D09-B53], [D09-B62], [D09-B65 context].)

**Worked example — beam resonance with unit audit.** A steel cantilever beam: L = 0.5 m, rectangular section b = 20 mm, h = 5 mm (bending about strong axis), E = 200 GPa, ρ = 7850 kg/m³. I = bh³/12 = 0.020×(0.005)³/12 = 0.020×1.25×10⁻⁷/12 = 2.5×10⁻⁹/12 = 2.083×10⁻¹⁰ m⁴. A = bh = 1.0×10⁻⁴ m². First cantilever mode β_1L = 1.875: ω_1 = (β_1L)²√(EI/ρA)/L² = 3.516×√(2×10¹¹×2.083×10⁻¹⁰/(7850×1.0×10⁻⁴))/0.25 = 3.516×√(41.67/0.785)/0.25 = 3.516×√53.08/0.25 = 3.516×7.286/0.25 = 102.4 rad/s → f_1 = 16.3 Hz. Unit check: EI/ρA = (Pa·m⁴)/(kg/m³·m²) = (N·m²)/(kg/m) = N·m³/kg = (kg·m/s²·m³)/kg = m⁴/s² → sqrt = m²/s; ×1/L²(1/m²) = 1/s = rad/s ✓. This 16 Hz fundamental is audible — the "hum" of a flexible steel strip — and matches what a student feels plucking it. If the beam were aluminum (E = 70 GPa, ρ = 2700): ω ∝ √(E/ρ) ratio √(70e9/2700)/√(200e9/7850) = √(2.59×10⁷)/√(2.55×10⁷) = 5084/5050 = 1.007 — nearly identical! The famous result that beam frequency depends on √(E/ρ), and steel and aluminum have nearly equal specific stiffness E/ρ — which is why aluminum beams "feel" as stiff as steel at the same mass... actually at same *geometry* they differ; at same *mass* (thinner section) they're equivalent — the design insight behind material selection charts. (Level A for formulas; Level B for the section values as representative, src: [D09-B53], [D09-B54].)

**Vibration testing as materials characterization.** Resonant ultrasound spectroscopy (RUS) inverts the eigenvalue problem: measure the resonant frequencies of a small parallelepiped specimen, solve the inverse problem for the elastic constants — a complete set of C_ij from a non-destructive test, the method of choice for anisotropic crystals and composites (§8.5 develops). The same principle underlies vibration-based modulus measurement in industry and the seismic normal-mode problem of Earth's free oscillations (spheroidal and toroidal modes — the basis of normal-mode seismology, → D37). The continuum eigenvalue problem is thus simultaneously a design tool (avoiding resonance in structures), a characterization tool (measuring stiffness), and a geophysical probe ( Earth's interior structure). (Level A; src: [D09-B53], [D09-B37], [D09-B48 context].)

**Figure 11 (description).** A three-panel figure on continuum dynamics. Panel A: a steel plate with a transient source showing the expanding P-wavefront (fast, compressional) and trailing S-wavefront (slower, shear) with ray paths, plus a Rayleigh wave skimming the free surface with retrograde elliptical particle motion inset. Panel B: a cantilever beam's first three mode shapes — half-sine-like curves with nodes marked, amplitudes exaggerated — annotated with the β_nL values 1.875, 4.694, 7.855 and the dispersive ω ∝ k² note. Panel C: a resonance curve (amplitude vs frequency) showing the sharp peak, the half-power bandwidth Δf, and Q = f_n/Δf annotated, with a decay envelope showing ring-down time τ = Q/πf_n.

---

## Bridge statement

Part 7 has advanced through §7.8: beam bending (Euler–Bernoulli and Timoshenko), plane problems (Airy function, Flamant, Kirsch hole, Inglis crack), axisymmetric problems (Lamé cylinder, spherical shell), contact mechanics (Hertz theory and its limits), elastodynamic waves (P/SV/SH, Rayleigh, Love), and resonance/vibration (normal modes, quality factor). The remaining phenomena — plasticity (§7.9–7.10), viscoelasticity (§7.11), fracture (§7.12), plates/shells (§7.13), micromechanics (§7.14), and biomechanics (§7.15) — are the inelastic and failure half of the phenomena catalog. The next installment continues with §7.9 plasticity phenomena (yield under multiaxial stress, necking, Lüders bands, Bauschinger effect, strain hardening) and §7.10 slip-line fields.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          Part 7 in progress (§§7.1–7.8 complete)
CURRENT CHAPTER:       Ch. 7 (partial)
COMPLETED SECTIONS:    Part 7 §§7.3–7.8 — beam bending (Euler–Bernoulli
                       EI w'''' = q, σ = My/I, σ_max = Mc/I, Z = I/c,
                       w_max = PL³/48EI simply-supported & PL³/3EI
                       cantilever, strain energy U = ∫M²/2EI, Castigliano;
                       Timoshenko correction M = −EIψ', V = kGA(w'−ψ),
                       k ≈ 5/6, shear deflection PL/4kGA; worked beam
                       sizing example W310-class, strength vs
                       deflection criteria); plane problems (Airy stress
                       function σxx = Φ,yy etc., ∇⁴Φ = 0 biharmonic,
                       Beltrami/Morera lineage; Flamant σ_r = −2P cosθ/πr;
                       Kirsch hole K_t = 3 at r = a, σ_θθ = σ∞(1−2cos2θ);
                       worked hole-yielding example; Inglis K_t ≈ 1+2√(a/ρ)
                       sharp-notch singularity; Kolosov–Muskhelishvili
                       connection; wedge/corner singularities); axisymmetric
                       problems (Lamé σ_r = A − B/r², σ_θ = A + B/r²,
                       σ_θ(a) = p_i(b²+a²)/(b²−a²), thin-wall limit
                       p_i a/t; spherical shell σ_θ ≈ p_i a/2t factor-of-
                       two efficiency; rotating disks preview); contact
                       mechanics (Hertz a³ = 3PR*/4E*, p_0 = 3P/2πa²,
                       p(r) = p_0√(1−r²/a²), δ = a²/R*, subsurface shear
                       max at ~0.5a; worked steel-ball example p_0 = 1.33
                       GPa showing elastic-assumption failure; JKR/DMT
                       adhesion, Tabor parameter, Mindlin tangential slip,
                       rough-contact asperity picture); elastodynamic
                       waves (P/SV/SH decomposition, c_L = √((λ+2μ)/ρ),
                       c_T = √(μ/ρ), Rayleigh c_R ≈ 0.92c_T retrograde
                       motion, Love waves in layered media, Rayleigh–Lamb
                       plate modes, worked arrival-time example); resonance
                       & vibration (rod modes f_n = nc_L/2L free–free,
                       (2n−1)c_L/4L fixed–free; beam ω² = (EI/ρA)k⁴
                       dispersive, f ∝ (βL)²√(EI/ρA)/2πL², β_1L = 1.875
                       cantilever; plate modes f ∝ (m²+n²)h/L²√(E/ρ);
                       Q = 2πE_stored/ΔE = f_n/Δf = ω/2ζω, ring-down
                       τ = Q/πf_n; worked cantilever 16.3 Hz example,
                       steel-vs-aluminum E/ρ equivalence; RUS inverse
                       problem)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.9–7.15 (plasticity phenomena;
                       slip-line fields & limit analysis; viscoelastic
                       phenomena; fracture phenomena; plate/shell
                       phenomena; micromechanical phenomena; biomechanics-
                       adjacent); Part 8 (experiments ~5,250 w);
                       Parts 9–15
APPROXIMATE WORD COUNT: 5,770 this installment; cumulative 46,488 of 75,000
SOURCES CONSULTED:     [D09-B10 context], [D09-B11], [D09-B12], [D09-B13],
                       [D09-B14 context], [D09-B33], [D09-B34], [D09-B36],
                       [D09-B37], [D09-B42], [D09-B45], [D09-B48],
                       [D09-B53], [D09-B54], [D09-B55], [D09-B62],
                       [D09-B65 context]
EQUATIONS DOCUMENTED:  beam EI w'''' = q; M = −EIw''; σx = −Eyw''; σmax = Mc/I;
                       V = −EIw'''; τ = VQ/Ib; w_max = PL³/48EI, PL³/3EI;
                       U = ∫M²/2EI; Timoshenko M = −EIψ', V = kGA(w'−ψ);
                       Airy σxx = Φ,yy, σyy = Φ,xx, σxy = −Φ,xy, ∇⁴Φ = 0;
                       Flamant σ_r = −2P cosθ/(πr); Kirsch σ_θθ = σ∞(1−2cos2θ),
                       K_t = 3; Inglis K_t ≈ 1 + 2√(a/ρ);
                       Lamé σ_r = A − B/r², σ_θ = A + B/r²; σ_θ(a) =
                       p_i(b²+a²)/(b²−a²); thin-wall σ_θ = p_i a/t;
                       spherical σ_θ ≈ p_i a/(2t); Hertz a³ = 3PR*/4E*,
                       p_0 = 3P/2πa², p(r) = p_0√(1−r²/a²), δ = a²/R*;
                       JKR pull-off F_ad = 3πγR* (DMT 2πγR*);
                       c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ), c_R ≈ 0.92c_T;
                       rod f_n = nc_L/2L, (2n−1)c_L/4L; beam ω² = (EI/ρA)k⁴,
                       f_n ∝ (β_nL)²√(EI/ρA)/2πL²; plate f ∝ (m²+n²)(h/L²)√(E/ρ);
                       Q = 2πE_stored/ΔE = f_n/Δf; τ_ringdown = Q/πf_n
IMPORTANT CONCEPTS ESTABLISHED: beam as 1D reduction of 3D elasticity;
                       bending-vs-shear stress distribution duality; section
                       modulus as design quantity; biharmonic operator as
                       recurring 2D elasticity signature; stress
                       concentration as precursor to fracture singularity;
                       Lamé solution as axisymmetric benchmark; Hertz
                       contact as reference state with identifiable failure
                       boundaries (plasticity, adhesion, roughness);
                       elastodynamic wave speeds as elastic-constant
                       functions; guided modes from boundaries; beam
                       dispersion ω ∝ k² vs rod non-dispersion; Q-factor
                       as damping measure spanning 10–10⁶; E/ρ equivalence
                       of steel and aluminum for vibration
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D08, D10, D16, D17, D27,
                       D28, D30, D37, D38, D42, D49 (carried forward)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          none — follows Inst-06 continuity record (Part 7
                       §§7.3–7.8 completed as planned).
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-08.md — Part 7
                       continuation: §7.9 plasticity phenomena (yield
                       under multiaxial stress — von Mises/Tresca/Drucker–
                       Prager criteria; necking & Considère in true
                       stress–strain space; Lüders bands; Bauschinger
                       effect; isotropic vs kinematic hardening; strain-
                       rate sensitivity); §7.10 slip-line fields & limit
                       analysis (Prandtl punch, slip-line theory, lower-
                       bound theorem); §7.11 viscoelastic phenomena
                       (creep, stress relaxation, hysteresis, loss
                       tangent, time–temperature superposition —
                       WLF/Arrhenius); §7.12 fracture phenomena
                       (Griffith energy argument, r^(−1/2) crack-tip
                       fields, K_I/K_II/K_III, stable vs unstable growth,
                       fatigue Paris law); §7.13 plate/shell phenomena
                       (bending stiffness, membrane stretching, wrinkling,
                       column buckling → shell buckling, Koiter
                       imperfection sensitivity); §7.14 micromechanical
                       phenomena (Eshelby stress concentrations, void/
                       inclusion fields, anisotropic effective properties,
                       laminate failure); §7.15 biomechanics-adjacent
                       (soft tissue elasticity, arterial wall, indentation
                       testing, hydrogel mechanics — intro → D38). Then
                       Part 8 experiments (~5,250 w) may open in same or
                       next installment per word budget.
```
