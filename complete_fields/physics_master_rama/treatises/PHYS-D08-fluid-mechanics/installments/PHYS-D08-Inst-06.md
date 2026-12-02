---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-06.md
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
actual_word_count: "~7,700 (this installment; cumulative tracked in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 9 planned"
academic_level: "Postgraduate/monograph level; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, complex analysis, continuum mechanics,"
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
ACTUAL WORD COUNT:      ~7,700 (this installment; cumulative tracked in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 planned
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, complex analysis, continuum mechanics,
                       thermodynamics (PHYS-D06), Parts 1–6 of this treatise (kinematics,
                       governing equations, constitutive closures, and the nested
                       theoretical frameworks of §6.1–6.14)
PRIMARY SUBJECTS:       Kinematic descriptions (streamlines, pathlines, stagnation
                       topology, recirculation); hydrostatics and flotation stability;
                       exact classical solutions; Bernoulli phenomena (Venturi, Pitot,
                       efflux, cavitation inception); drag and lift mechanisms;
                       vortex shedding, vortex streets, tip vortices, starting
                       vortex, vortex leapfrogging; Part 7 Part A
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D09, PHYS-D10,
                       PHYS-D16, PHYS-D29, PHYS-D31–D37, PHYS-D38, PHYS-D42,
                       PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Streamline/pathline integration, hydrostatic balance,
                       similarity solutions, dispersion relations, circulation
                       theorems, Biot–Savart law, dimensional analysis
EXPERIMENTAL REQUIREMENTS: Phenomenology grounded in classical experiments
                       (Torricelli 1644, Reynolds 1883, von Kármán 1911, King 1914)
PRIMARY SOURCES:        Archimedes ~250 BCE; Torricelli 1644; Pascal 1663;
                       Bernoulli 1738; d'Alembert 1752; Euler 1757/1771;
                       Clairaut 1743; Lagrange 1788; Green 1838; Stokes 1845;
                       Helmholtz 1858; Kelvin 1869; Couette 1890; von Kármán 1911;
                       Kutta 1910; Strouhal 1878
SECONDARY SOURCES:      Lamb 1932; Batchelor 1953/1967; Landau–Lifshitz 1987;
                       Schlichting–Gersten 2000; Kundu–Cohen 2001; Acheson 1990;
                       Pope 2000; Majda–Bertozzi 2002; Whitham 1974; Darrigol 2005;
                       Van Dyke 1982; Merzkirch 1987; Smits 2000; Ottino 1989
KNOWN LIMITATIONS:      Installments 7–9 pending; Parts 7 (§§7.7–7.17), 8–15
                       incomplete. Carried bibliography flags: the Hiemenz 1911 /
                       Homann 1936 stagnation-flow solutions invoked in §7.3 still
                       lack plan/BIBLIOGRAPHY.md keys and are carried to the
                       Part-15 gap-fill; no new uncited historical attributions.
NEXT INSTALLMENT:       PHYS-D08-Inst-07.md (Part 7 Part B §§7.7–7.10)
```

**Installment:** 06 · **Parts covered:** Part 7 Part A (§§7.1–7.6) · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer to `plan/BIBLIOGRAPHY.md`. Parts 1–6 established the kinematics, governing equations, and theoretical frameworks; Part 7 now turns those equations into observable phenomena, beginning with the kinematic skeleton of flow fields (§7.1) and ending with coherent vortical structures (§7.6).

## Contents of this installment

- §7.1 Kinematic phenomena: streamlines, pathlines, streaklines; stagnation points; recirculation zones.
- §7.2 Hydrostatics: pressure variation with depth, manometry, buoyancy and Archimedes' principle, metacentric stability.
- §7.3 Exact solutions: Couette flow, plane Poiseuille flow, stagnation-point flow, solid-body rotation and the Rankine vortex, linear free-surface waves.
- §7.4 Bernoulli phenomena: Venturi effect, Pitot tube, Torricelli efflux, cavitation inception.
- §7.5 Drag and lift: skin friction versus pressure drag, d'Alembert's paradox, the Kutta–Joukowski law and circulation around airfoils.
- §7.6 Vortex phenomena: vortex shedding and the Strouhal number, the Bénard–von Kármán street, wingtip vortices, the starting vortex, vortex leapfrogging.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part A)

## 7.1 Kinematic phenomena: streamlines, pathlines, and stagnation topology

### 7.1.1 Three curves that are not the same

The kinematics of §3.3 distinguishes three families of curves that coincide only in steady flow, and conflating them is one of the most common sources of error in reading flow visualizations (Level A; [D08-B40], [D08-B45]).

- **Streamlines** are the integral curves of the instantaneous velocity field: d**x**/ds = **u**(**x**,t)/|**u**| at fixed t. They are defined at each instant and have no memory; in unsteady flow the streamline pattern changes from instant to instant.
- **Pathlines** are the trajectories of individual fluid particles: d**x**/dt = **u**(**x**,t). A pathline is the time-integrated history of one particle and is what a dye blob or a particle-tracking velocimetry measurement actually records (Level A; [D08-B71]).
- **Streaklines** are the loci of all particles that have passed through a fixed point in space — the pattern seen in a wind tunnel when dye is continuously injected at a fixed nozzle. In steady flow all three families coincide; in unsteady flow they differ, and the distinction is experimentally decisive: a smoke wire in a turbulent jet shows a streakline, a particle image shows pathlines.

**Streamtubes** are the material envelopes of streamlines: because ∇·**u** = 0 for incompressible flow, the volume flux ∫**u**·d**A** is constant along a streamtube (§5.1, §3.x). This is the kinematic origin of every continuity-based measurement device in §7.4. In two-dimensional incompressible flow the streamline pattern can be generated from a single scalar **stream function** ψ(x,y,t) with u = ∂ψ/∂y, v = −∂ψ/∂x, so that streamlines are level curves ψ = const; the vorticity is then ω_z = −∇²ψ — the stream-function/vorticity formulation that underlies much of the exact-solution machinery of §7.3 and the numerical methods of §6.13 (Level A; [D08-B45], [D08-B77]).

The kinematic field also obeys the **material derivative** bookkeeping of §3.x: a fluid particle's acceleration is Du/Dt = ∂u/∂t + u·∇u, so the streamline slope dx/ds = u/|u| is a spatial statement at fixed time, while the pathline slope dx/dt = u is a material statement. In steady flow ∂u/∂t = 0 and the two coincide — which is why most textbook streamline diagrams are drawn for steady problems, and why unsteady phenomena (flutter, vortex shedding, gust response) require pathline or time-resolved visualization (Level A; [D08-B40]).

### 7.1.2 Stagnation points and flow topology

A **stagnation point** is a point where **u** = 0. The local structure of the velocity field is classified by the eigenvalues of the gradient tensor ∂u_i/∂x_j evaluated at the point (Level A; [D08-B45], [D08-B77]):

- **Saddles** (real eigenvalues of opposite sign) have incoming and outgoing separatrices; fluid approaches along one direction and leaves along another. The front and rear stagnation points of flow past a cylinder are saddles.
- **Nodes/spirals** (complex or same-sign real eigenvalues) have fluid spiraling into or out of the point; recirculation centers inside separation bubbles are typically elliptic stagnation points.
- **Degenerate points** where eigenvalues vanish (higher-order zeros) mark bifurcations of the streamline topology.

The **stagnation pressure** p₀ = p + ½ρu² + ρgz at a stagnation point equals the total pressure of §5.4 (the Bernoulli constant evaluated at the point) only along a streamline in steady, inviscid, barotropic flow; in viscous flow total pressure is not conserved (§5.4 caveat), which is why a Pitot tube reads total pressure only where viscous losses upstream are negligible.

In separated flows the stagnation-point set is richer than in potential flow: the dividing streamline that separates fluid going over versus under a bluff body terminates at the front stagnation point, and every separation or reattachment point is a stagnation point on the wall. The number and arrangement of stagnation points on an airfoil change with angle of attack — a topological signature that can be tracked experimentally (Level B; [D08-B69], [D08-B73]).

### 7.1.3 Recirculation zones

**Recirculation zones** are closed streamlines or streamtubes in which fluid circulates against the mean flow: separation bubbles behind steps, the wake behind a bluff body, corner eddies in duct bends, and the vortex streets of §7.6. Their kinematic signature is the existence of closed streamlines enclosing a stagnation point; their dynamic signature is adverse pressure gradient near the wall (Level A kinematics; Level B dynamics; [D08-B42], [D08-B44]).

Recirculation is not merely a visualization curiosity: it controls mixing, heat and mass transfer, and aerodynamic drag. In a wake, recirculating fluid traps momentum deficit; in a combustion chamber, recirculation zones anchor flames by returning hot products to the ignition region; in microfluidics they dominate transport at low Reynolds number (Level B; [D08-B72], [D08-B38]).

**Lagrangian coherent structures** provide the modern quantitative framework: hyperbolic material surfaces organize transport into repelling and attracting manifolds that can be computed from finite-time Lyapunov exponents of the flow map (§6.7; [D08-B74]). The recirculation bubble is bounded by such a structure — fluid parcels may enter the bubble region and leave again, but the transport barrier persists in a frame moving with the coherent structure (Level B; [D08-B74]).

A further kinematic diagnostic deserves mention because it converts streamline pictures into measurable quantities. The **Q-criterion** and the λ₂-criterion identify vortex cores as regions where rotation dominates strain; the **λ₂** method defines a vortex as a connected region where the second eigenvalue of the symmetric tensor S² + Ω² is negative — a definition now standard in PIV and LES post-processing (Level B; [D08-B46], [D08-B71]). In unsteady flow, recirculation is diagnosed not by closed instantaneous streamlines (which need not exist) but by negative mean or instantaneous wall-normal velocity integrated over a region; the distinction matters in turbulent wakes, where instantaneous streamlines are tangled yet the mean recirculation length is well defined (Level B; [D08-B73]).

For a viscous flow the recirculation bubble has a definite length that scales with the body size and weakly with Reynolds number in the separated regime — typically 1–2 body lengths for a sphere in the subcritical regime and longer for streamlined bodies near stall — because the bubble is sustained by the shear-layer entrainment balance, not by inviscid kinematics (Level B; [D08-B42], [D08-B53]). The laminar separation bubble on an airfoil at moderate angle of attack is thin and reattaches; the turbulent separation bubble on a stalled airfoil is thick, three-dimensional, and unsteady — the same topology with different dynamics, a distinction the kinematic description alone cannot make (Level B; [D08-B42]).

**Figure 7.1 — Streamline topology of separated flow past a bluff body (description).** A schematic steady-flow picture in the body-fixed frame: uniform stream approaches from the left; streamlines converge toward the front stagnation point at the body's nose; attached streamlines follow the body surface until a separation point on the rear flank, beyond which streamlines peel away into a free shear layer; inside the wake a closed recirculation bubble encloses an elliptic stagnation point; far downstream the wake closes and streamlines straighten to uniform flow. Annotated points label the front stagnation point (saddle), separation point (wall stagnation point), recirculation center, and reattachment region. This figure condenses the topological content of §7.1.2–7.1.3 and the boundary-layer separation mechanism detailed in §7.7.

## 7.2 Hydrostatics: pressure, manometry, and flotation stability

### 7.2.1 Pressure variation and manometry

In a fluid at rest under gravity, the momentum equation reduces to ∇p = ρ**g**_body, giving the hydrostatic balance dp/dz = −ρg for a uniform fluid over depth z measured upward, hence

p(z₂) − p(z₁) = ρg(z₁ − z₂),

with ρ [kg/m³], g [m/s²], and pressure in Pa (Level A; [D08-B3], [D08-B40]). The pressure at depth h below a free surface is p = p_atm + ρgh — the law that makes dams thicker at the base and that Torricelli (1644) exploited in the barometer [D08-B2]. For a compressible isothermal atmosphere the same balance integrates to the barometric formula p = p₀ exp(−gz/RT), with scale height RT/g ≈ 8.4 km for air at 288 K (Level A; worked check below).

**Hydrostatic force on a curved surface** deserves explicit statement because it underlies dam and tank design. The pressure on every surface element acts normal to the surface; integrating over a curved boundary, the vertical component equals the weight of the fluid column above the surface projection while the horizontal component equals the pressure at the centroid of the vertical projection times its area (Level A; [D08-B40], [D08-B44]). For a dam of height H and unit width retaining water, the resultant hydrostatic force is F = ½ρgH² acting at H/3 above the base — the triangular pressure distribution being the linear p = ρgh profile — and the overturning moment about the base is ρgH³/6 per unit width (Level A; worked numerically in many texts; [D08-B44]). The same integration gives the buoyancy result of §7.2.2 as a corollary: summing vertical pressure forces over a closed body returns exactly the displaced weight.

**Manometry** converts pressure differences into height differences of a manometric fluid. For an incompressible manometer fluid of density ρ_m connected between two pressure taps,

p₁ − p₂ = ρ_m g h,

so the measured head h [m] maps to pressure [Pa] through ρ_m g [N/m³ = Pa/m]. An **inclined manometer** amplifies sensitivity: the vertical rise is h·sinθ for tube angle θ, giving effective sensitivity ρ_m g sinθ per unit of fluid-column length along the tube — used when small pressure differences must be read precisely (Level A; [D08-B44], [D08-B73]). U-tube manometers, Bourdon gauges, and diaphragm transducers are all manifestations of this balance (Level A metrology; [D08-B73]).

### 7.2.2 Buoyancy and Archimedes' principle

The resultant of hydrostatic pressure on a submerged body is purely vertical and equal to the weight of displaced fluid: **F**_B = ρ_f V_disp **g**, directed upward through the centroid of the displaced volume, the **center of buoyancy** B (§4.x; Archimedes ~250 BCE [D08-B1]; Level A). Equilibrium of a floating body requires weight W = F_B and collinearity of weight (through center of gravity G) and buoyancy (through B) in still water.

### 7.2.3 Metacentric stability

When a floating body is displaced by a small roll angle φ about its longitudinal axis, the center of buoyancy moves sideways as the waterplane shape changes. The line of action of the buoyancy force intersects the body's vertical centerline at a point M, the **metacenter**, located a distance BM above B; the distance GM between G and M is the **metacentric height**. For small φ the restoring righting arm is

GZ ≈ GM·sinφ ≈ GM·φ,

so GM > 0 gives a restoring moment and positive stability; GM < 0 gives capsize tendency (Level A statics; [D08-B38], [D08-B40]). The metacentric radius BM = I_waterplane/V_disp, where I_waterplane is the second moment of the waterplane area about the roll axis — a purely geometric quantity that explains why wide, flat vessels are stable even with high centers of gravity (Level A; [D08-B38]).

This is hydrostatics in its fullest engineering sense: the same pressure field that supports a ship also determines the pitch/roll response of offshore structures and the flotation of icebergs (Level B application; [D08-B38], [D08-B40]). Dynamic stability — response to waves, parametric rolling — lies beyond hydrostatics and belongs to seakeeping theory (Level C boundary; cross-ref D37).

**Stability of fully submerged bodies** is the limiting case: a submarine has no waterplane, so I_waterplane = 0 and BM = 0; stability then requires G below B (GM = KB − KG > 0). Submarines achieve this with heavy ballast low in the hull, which is why their metacentric analysis is a hydrostatics problem even though their operating regime is fully dynamic (Level B; [D08-B40]). **Free-surface effects inside tanks** add a further wrinkle: liquid sloshing in a partially filled tank shifts the effective center of gravity and can destabilize vehicles (the "liquid slosh" problem of aircraft and tankers); the hydrostatic criterion GM > 0 is necessary but not sufficient once the free surface moves (Level B; [D08-B40]).

**Worked Example 7.2 — metacentric height of a floating vessel, with unit checks.**

*Given:* a vessel displacing V = 4,000 m³ of seawater (ρ = 1,025 kg/m³), with center of buoyancy at KB = 2.10 m above the keel, center of gravity at KG = 2.50 m, and waterplane second moment about the roll axis I = 4.0×10³ m⁴. Find BM, GM, and the initial righting arm at φ = 5°.

*Solution.* BM = I/V = (4.0×10³ m⁴)/(4.0×10³ m³) = 1.00 m. Then GM = KB + BM − KG = 2.10 + 1.00 − 2.50 = +0.60 m: positive, so the vessel is initially stable. The righting arm at φ = 5° is GZ ≈ GM·sinφ = 0.60·0.0872 ≈ 0.052 m = 5.2 cm.

*Unit checks:* I [m⁴]/V [m³] = m, so BM = 1.00 m; KG, KB, GM all in m; GZ in m. For comparison, raising cargo so KG = 3.40 m would give GM = −0.30 m and capsize tendency — showing how sensitive stability is to vertical mass distribution, the physical reason "stability letter" requirements exist for merchant ships (Level A algebra; Level B design practice; [D08-B38], [D08-B40]).

## 7.3 Exact solutions of the governing equations

Exact solutions of the Navier–Stokes or Euler equations are rare; each one below is a complete solution of the continuum equations within stated assumptions and serves as a test case for numerical schemes and a calibration point for asymptotic theories (Level A; [D08-B40], [D08-B41], [D08-B77]).

### 7.3.1 Couette flow

Steady, fully developed flow between infinite parallel plates separated by h, the lower plate at rest and the upper moving at speed U. The continuity equation is trivially satisfied; the streamwise momentum equation reduces to μ d²u/dy² = 0, and the boundary conditions u(0) = 0, u(h) = U give the linear profile

u(y) = (U/h)y,

with constant shear du/dy = U/h, shear stress τ = μU/h throughout, and zero pressure gradient (Level A; [D08-B40], [D08-B44]). Couette's own apparatus (1890) — coaxial cylinders with the inner rotating — is the annular version of this solution and remains the standard viscometer for Newtonian calibration [D08-B102]. The flow is linearly stable for all Reynolds numbers in the idealized infinite-plate setting (a classic result of linear stability theory; Level A mathematics, restricted-domain validity; [D08-B57], [D08-B76]).

### 7.3.2 Plane Poiseuille flow

Steady pressure-driven flow between the same plates (or, equivalently, in a circular pipe) gives a parabolic profile. For pipe radius R, length L, pressure drop Δp:

u(r) = (Δp/4μL)(R² − r²),   u_max = ΔpR²/(4μL),   ū = ΔpR²/(8μL),

and the **Hagen–Poiseuille law** for volume flux

Q = πR⁴Δp/(8μL).

The discharge varies as the fourth power of radius — the reason small changes in vessel caliber produce large changes in flow, and the reason arteriolar resistance dominates the circulatory system (Level A; [D08-B41], [D08-B44]). Validity requires fully developed laminar flow: entrance lengths of order 0.05·Re·D, and Re = ρūD/μ below ≈ 2300 for the laminar solution to be realized (the critical value is empirically ≈ 2000–2300; Level B; [D08-B22], [D08-B44]). Deviations at higher Re produce turbulence (§7.9) and the Blasius friction scaling (§7.7). The pressure drop for fixed Q is Δp = 8μLQ/(πR⁴) — linear in viscosity, linear in length, inverse fourth power in radius — which makes Poiseuille flow the calibration standard for capillary viscometry, microfluidic channel design, and the interpretation of pore-scale flow in porous media (Level B applications; [D08-B72], [D08-B44]).

**Worked Example 7.2 — Poiseuille pressure drop in a capillary, with unit checks.**

*Given:* water (μ = 1.0×10⁻³ Pa·s) flowing laminarly in a circular tube of radius R = 0.25 mm and length L = 0.50 m, driven by a measured flow rate Q = 2.0×10⁻⁹ m³/s (2 µL/s). Find the mean velocity, the required pressure drop Δp, and the Reynolds number.

*Solution.* Cross-sectional area A = πR² = π(2.5×10⁻⁴ m)² = 1.963×10⁻⁷ m². Mean velocity ū = Q/A = 2.0×10⁻⁹/1.963×10⁻⁷ ≈ 1.02×10⁻² m/s = 1.02 cm/s. From Q = πR⁴Δp/(8μL), Δp = 8μLQ/(πR⁴). With R⁴ = (2.5×10⁻⁴)⁴ = 3.906×10⁻¹⁵ m⁴: Δp = 8(1.0×10⁻³)(0.50)(2.0×10⁻⁹)/(π·3.906×10⁻¹⁵) = 8.0×10⁻¹²/(1.227×10⁻¹⁴) ≈ 652 Pa. Reynolds number Re = ρūD/μ = (1000)(0.0102)(5.0×10⁻⁴)/(1.0×10⁻³) ≈ 5.1 — deeply laminar, as required for the solution's validity. The pressure gradient is Δp/L ≈ 1.3 kPa/m, gentle but measurable with a low-range differential transducer (Level B metrology; [D08-B73]).

*Unit checks:* (Pa·s)·m·(m³/s)/m⁴ = Pa·(s·m·m³)/(s·m⁴) = Pa — correct. Re is dimensionless; ū in m/s; Δp in Pa. The fourth-power radius dependence is why the same Q in a 0.5 mm tube would need only ~1/16 the pressure drop — a factor of sixteen for a factor of two in diameter, the dominant design lever in microfluidics (Level A; [D08-B72]).

### 7.3.3 Stagnation-point (Hiemenz–Homann) flow — flagged citation

The two-dimensional stagnation-point flow against a flat plate — uniform stream U_∞ decelerating to zero at the wall — admits a similarity solution in which the normal velocity is linear and the tangential profile is a function of η = y√(U_∞/ν). This is the classical Hiemenz (1911) / Homann (1936) solution; it provides the canonical near-wall scaling for boundary-layer theory and for flows impinging on walls, airfoils at the nose, and turbine blades (Level A mathematics). **Bibliography flag (carried from Inst-04 §4.9):** Hiemenz 1911 and Homann 1936 are standard-textbook provenance results not present in `plan/BIBLIOGRAPHY.md`; they remain uncited by key and are candidates for Part-15 gap-fill, exactly as recorded in the Inst-04/05 continuity records.

### 7.3.4 Solid-body rotation and the Rankine vortex

**Solid-body rotation** u_θ = Ωr (with u_r = u_z = 0) has vorticity ω_z = 2Ω uniform — the fluid rotates as a rigid body. It solves the Euler equations exactly (the centrifugal pressure gradient balances the pressure field p = ½ρΩ²r² + const) and is the relevant solution inside stirred tanks and inside the core of a Rankine vortex (Level A; [D08-B40], [D08-B41]).

The **Rankine vortex** combines solid-body rotation inside radius a with an irrotational free vortex outside:

u_θ(r) = Γr/(2πa²)  for r < a;    u_θ(r) = Γ/(2πr)  for r > a,

where Γ is the total circulation. Outside, the flow is potential (∇×**u** = 0) with velocity falling as 1/r; inside, vorticity is uniform 2Ω = Γ/(πa²). The maximum velocity occurs at r = a and equals Γ/(2πa). The Rankine vortex is the standard idealization of a line vortex with finite core: it regularizes the 1/r singularity of the point vortex of §4.6 while preserving Kelvin's conservation of circulation (Level A; [D08-B17], [D08-B38], [D08-B48]). Real vortex cores are smoother — Gaussian or algebraic profiles fitted to experiments — but share the same two-regime structure (Level B; [D08-B69]).

### 7.3.5 Linear free-surface waves

For a fluid layer of depth h under gravity with a free surface at z = 0 (mean level), small-amplitude disturbances obey the linearized equations of §3.x and admit traveling-wave solutions with dispersion relation

ω² = gk·tanh(kh),

where k is wavenumber [m⁻¹], ω angular frequency [s⁻¹], g gravity [m/s²] (Level A; Green 1838 [D08-B15]; Lamb 1932 [D08-B38]; Whitham 1974 [D08-B80]). Two limits organize all water-wave physics:

- **Deep water** (kh ≫ 1): ω² = gk, phase speed c = ω/k = √(g/k) = g/ω. Short waves travel faster; longer waves slower — the origin of wave dispersion and of the fact that ocean swell arrives as long-period, long-wavelength packets.
- **Shallow water** (kh ≪ 1): tanh(kh) ≈ kh gives ω² = ghk², i.e., ω = k√(gh); the waves are **non-dispersive** with celerity c = √(gh) independent of wavelength. This is the shallow-water wave speed that sets tsunami propagation (~200 m/s in 4000 m depth) and the speed of long gravity waves in channels (Level A; [D08-B38], [D08-B80]).

The **group velocity** c_g = dω/dk differs from phase speed in the dispersive regime; energy propagates at c_g = c/2·(1 + 2kh/sinh(2kh)), reducing to c/2 in deep water and c in shallow water (Level A; [D08-B80]). Surface tension adds the capillary term σk³/ρ to ω² — the full capillary-gravity dispersion already documented in §5.12 — so short waves on water become capillary waves with c → √(σk/ρ) (Level A; [D08-B62]; detailed interfacial phenomenology in §7.13 of Part 7 Part C).

The particle kinematics beneath a linear wave are themselves instructive: fluid particles trace closed elliptical orbits whose semi-axes are a·cosh[k(z+h)]/sinh(kh) horizontally and a·sinh[k(z+h)]/sinh(kh) vertically for surface amplitude a — circles in deep water, flattening to horizontal ellipses near the bottom (Level A; [D08-B38], [D08-B80]). There is therefore no net mass transport in a pure linear wave; the familiar "waves carry water to shore" picture is a nonlinear, second-order effect (Stokes drift) that belongs to finite-amplitude theory (Level B; [D08-B80]). Wave energy is equipartitioned between kinetic and potential at every depth in the linear theory, and the energy flux is ρg⟨η²⟩c_g — which is why the group velocity, not the phase velocity, governs how wave energy arrives at a beach (Level A; [D08-B80]).

**Worked Example 7.1 (revisited in §7.4) — Pitot-tube airspeed with unit checks.** See §7.4.2; the same dimensional-analysis discipline applies to every result in this installment: every reported quantity carries SI units, and every dimensionless number (Re, St, Fr, σ_cavitation) is verified dimensionless.

## 7.4 Bernoulli phenomena

The Bernoulli equation of Part 2/5 — p + ½ρu² + ρgz = const along a streamline in steady, inviscid, barotropic flow with conservative body forces (§5.4) — is the most applied single result in fluid mechanics, and its domain of validity is correspondingly narrow. Each phenomenon below is the Bernoulli principle realized as a measurement or an engineering device; each inherits the same caveats: losses invalidate it where viscosity acts, unsteadiness adds the ∫∂u/∂t term, and compressibility requires the compressible form (§5.10) (Level A mathematics; Level B engineering accuracy; [D08-B4], [D08-B41], [D08-B44]).

### 7.4.1 The Venturi effect

A converging–diverging duct accelerates then decelerates the flow; by continuity the velocity rises in the throat, and by Bernoulli the static pressure falls there. A pressure tap at the throat reads the local static pressure p_t; combined with the upstream pressure p₁ and the known areas, the volume flow is

Q = A_t·√[2(p₁ − p_t)/(ρ(1 − (A_t/A₁)²))],

obtained by eliminating velocity through the Bernoulli and continuity equations (Level A algebra; [D08-B44], [D08-B73]). The Venturi meter is preferred to an orifice plate where pressure recovery matters — the diffuser downstream recovers most of the throat pressure drop, giving losses of order a few percent of the measured head versus much larger permanent losses across an orifice. The effect is also the operating principle of carburetors, atomizers, and the suction of aspirators (Level B engineering; [D08-B44]).

The Venturi relation has a useful engineering corollary: because Q ∝ √Δp, the meter's sensitivity is highest at low flow and the calibration is nonlinear in the pressure reading — a square-root characteristic that instruments compensate electronically (Level B; [D08-B73]). The same mathematics governs the **flow nozzle** and the **critical-flow venturi**, where the throat reaches sonic velocity and the meter becomes a choked-flow standard — the compressible extension treated in §7.11 (Level C bridge; [D08-B52]).

### 7.4.2 The Pitot tube and the worked example

The Pitot tube measures stagnation (total) pressure p₀ through a small axial port, while static pressure p is measured at the side ports or separately; the dynamic pressure q = p₀ − p = ½ρu² gives the velocity

u = √[2(p₀ − p)/ρ] = √(2q/ρ),

for incompressible flow (Level A; [D08-B44], [D08-B78]). At higher Mach numbers the compressible Pitot formula must be used (§5.10; [D08-B52]).

**Worked Example 7.1 — Pitot-tube airspeed measurement, with unit checks.**

*Given:* air at sea level with density ρ = 1.225 kg/m³ and the measured pressure difference between stagnation and static ports Δp = p₀ − p = 800 Pa. Find the flow speed u and the dynamic pressure q.

*Solution.* q = Δp = 800 Pa by definition (stagnation minus static pressure is the dynamic pressure). Then

u = √(2Δp/ρ) = √(2·800 Pa/(1.225 kg/m³)) = √(1600/1.225) = √1306.1 ≈ 36.1 m/s.

*Unit checks:* 2Δp/ρ has units Pa/(kg/m³) = (kg/(m·s²))·(m³/kg) = m²/s², so the square root is m/s — correct. Δp = 800 Pa is a plausible dynamic pressure: at u = 36.1 m/s, q = ½ρu² = ½(1.225)(36.1)² ≈ 800 Pa, confirming self-consistency. The corresponding Mach number at T ≈ 288 K (a ≈ 340 m/s) is M ≈ 0.11 — comfortably incompressible, so the incompressible formula is adequate (Level A algebra; measurement uncertainty dominated by pressure transducer accuracy and flow angularity, Level B–C).

### 7.4.3 Efflux and Torricelli's law

For a tank with free surface at height H above a small orifice of area A_o discharging to atmosphere, Bernoulli applied between the free surface (u ≈ 0, p = p_atm) and the vena contracta gives the **Torricelli efflux velocity**

u = √(2gH),

and discharge Q = C_d A_o √(2gH), where C_d ≈ 0.6–0.65 accounts for vena contracta and friction (Level A ideal; Level B empirical coefficient; Torricelli 1644 [D08-B2]; [D08-B44]). The same result describes draining tanks, dam spillways, and the velocity of a liquid leaving a pressurized vessel. Torricelli's insight — that the barometer and the efflux problem are the same physics — founded both hydrodynamics and atmospheric science (Level A history; [D08-B2], [D08-B55]).

The orifice problem has a second layer worth stating: the measured discharge coefficient C_d lumps together the **vena contracta** (the jet contracts to ~0.61–0.64 of the orifice area for a sharp-edged orifice) and the velocity coefficient C_v ≈ 0.98 (Level B; [D08-B44]). The Bernoulli prediction √(2gH) is the ideal velocity at the contracted section; real jets lose a few percent to friction in the converging flow upstream of the vena contracta. For a Venturi meter the analogous coefficient is ≈ 0.95–0.98 because the gradual convergence avoids separation — the quantitative reason Venturi meters are preferred where accuracy matters (Level B; [D08-B73]).

### 7.4.4 Cavitation inception

When local pressure falls to the vapor pressure p_v, the liquid flashes to vapor and a cavity forms — the incipient stage of §7.14's full cavitation phenomenology. The cavitation number

σ = (p_∞ − p_v)/(½ρU²)

measures how close the flow is to cavitation: smaller σ means more aggressive cavitation. For a Pitot-type stagnation flow the minimum pressure occurs at the point of maximum velocity, and σ_crit depends on nuclei (dissolved gas, particles) — real cavitation inception is a statistical, nucleation-controlled phenomenon rather than a sharp threshold (Level B; [D08-B44], [D08-B53]). Propellers, pumps, and hydraulic turbines are designed against σ margins; cavitation erosion is one of the leading failure modes of turbomachinery (Level B engineering; [D08-B44]).

## 7.5 Drag and lift: the resolution of d'Alembert's paradox

### 7.5.1 Skin friction and pressure drag

The force on a body moving through a fluid decomposes into components parallel and normal to the freestream. The drag splits physically into:

- **Skin-friction drag** D_f from viscous shear on the wetted surface, D_f = ∫_S τ_w·(component along flow) dS, scaling as ½ρU²·Cf·A_wet with Cf the skin-friction coefficient.
- **Pressure (form) drag** D_p from the streamwise component of pressure forces, equivalently D_p = ∮ p·n_x dS. For bluff bodies pressure drag dominates; for streamlined bodies skin friction dominates (Level A decomposition; [D08-B42], [D08-B53]).

The dimensionless drag coefficient C_D = D/(½ρU²A) collapses data across scales when Re similarity holds (§4.x similitude; Froude number B98 [D08-B98] for free-surface flows; [D08-B53], [D08-B78]). For a flat plate of length L in laminar boundary-layer flow, Cf = 0.664/√Re_L (Blasius, B108) and the total skin-friction drag is D_f = 0.664·½ρU²·L·b/√Re_L per unit span b — a result that follows directly from the Blasius similarity solution of §7.7 rather than being an independent law (Level B; [D08-B42], [D08-B108]). For turbulent flat-plate flow the scaling changes to Cf ≈ 0.0592/Re_L^{1/5} (the one-fifth power law), making turbulent drag only weakly dependent on Re — the practical reason large ships and aircraft cannot simply be scaled up from model tests without accounting for the laminar–turbulent transition position (Level B; [D08-B42]).

A further regime phenomenon is the **drag crisis**: for a sphere or circular cylinder, C_D drops sharply near Re ≈ 2–3×10⁵ when the boundary layer transitions to turbulence, because turbulent mixing re-energizes the near-wall flow and delays separation, shrinking the wake (Level B; [D08-B42], [D08-B53]). The effect is exploited deliberately — golf-ball dimples trip the boundary layer early — and is a reminder that drag coefficients are not universal constants but functions of Re regime (Level B; [D08-B53]).

### 7.5.2 d'Alembert's paradox

In 1752 d'Alembert showed that the drag on a closed body in steady, inviscid, irrotational flow is exactly zero: the fore-aft pressure symmetry of potential flow integrates to no net force [D08-B5]. This **d'Alembert paradox** stood for 150 years as a profound embarrassment — every real body experiences drag. The resolution has two parts (Level A history; Level B physics):

1. **Viscosity creates drag even without separation.** No-slip boundary layers generate vorticity at the wall; the resulting skin friction is a purely viscous force absent from potential theory (§5.8, §6.4).
2. **Separation destroys the pressure symmetry.** Real boundary layers separate in adverse pressure gradients, producing a wake of reduced pressure on the rear face; the pressure deficit is the pressure drag. For bluff bodies this dominates (Level A mechanism; Level B magnitude; [D08-B42], [D08-B53]).

The paradox is thus not an error but a precise statement of what inviscid irrotational theory omits — and it is the reason every drag coefficient quoted in engineering is a viscous-flow result, not a potential-flow one (Level A; [D08-B5], [D08-B42]).

### 7.5.3 The Kutta–Joukowski law and circulation

For a two-dimensional airfoil at angle of attack α in a uniform stream U, the Kutta condition (§4.10, [D08-B109]) forces the rear stagnation point to the trailing edge, fixing a unique circulation Γ around the airfoil. The resulting lift per unit span is

L′ = ρUΓ,

the **Kutta–Joukowski theorem** (Level A inviscid result; Level B real-airfoil accuracy with corrections; [D08-B109], [D08-B78], [D08-B53]). The lift coefficient is C_L = L′/(½ρU²c) with c the chord; for thin airfoils C_L ≈ 2πα at small α before stall (Level B; [D08-B53], [D08-B78]).

The circulation is not arbitrary: it is set by the **starting vortex** mechanism of §7.6.4 — when motion begins, a vortex of opposite circulation is shed into the wake so that total circulation remains zero (Kelvin's theorem, [D08-B18]). The bound vortex on the airfoil and the shed wake vortex form a vortex pair whose mutual induction produces the downwash that tilts the lift vector and creates **induced drag**

D_i′ = L′²/(πρUb²)  = ½ρU²c·C_L²/(π·AR),

for span b and aspect ratio AR = b²/S — the inviscid price of lift, distinct from skin-friction drag and independent of viscosity in the idealization (Level A; [D08-B38], [D08-B53]). The lift curve is approximately linear in α only until **stall**: beyond a critical angle (typically 10°–15° for a cambered airfoil, less for symmetric sections) the adverse pressure gradient on the upper surface triggers massive separation, C_L drops abruptly, and the section enters a separated-flow regime with degraded L/D (Level B; [D08-B42], [D08-B53]). Lift therefore has two distinct physical regimes — attached circulation-dominated lift below stall and separated bluff-body lift above it — bridged by the boundary-layer separation physics of §7.7.

For a three-dimensional wing the circulation is not uniform along the span: it peaks near the root and tapers toward the tips, producing the vortex sheet whose roll-up gives the tip vortices of §7.6.3. The Kutta–Joukowski law applies locally to each spanwise section with the local bound circulation, and integrating the sectional lift over the span recovers the total lift; the requirement that Γ vanish at the tips is precisely what forces the trailing vortex sheet to exist (Level A; [D08-B38], [D08-B53]).

## 7.6 Vortex phenomena

### 7.6.1 Vortex shedding and the Strouhal number

When flow passes a bluff body at sufficient Reynolds number, the boundary layers separate alternately from opposite sides, and the shear layers roll up into a periodic train of vortices — **vortex shedding**. The shedding frequency f is set by the dimensionless **Strouhal number**

St = fD/U,

where D is a body length scale (diameter for a cylinder). For a circular cylinder St ≈ 0.20 over the subcritical range Re ≈ 47 to ~2×10⁵, where Re = UD/ν (Level B; von Kármán 1911 [D08-B30]; Strouhal 1878 [D08-B99]; [D08-B42], [D08-B53]). Below Re ≈ 47 the wake is steady (two symmetric separation bubbles); above ~2×10⁵ the boundary layer transitions and St rises toward ~0.3–0.4 in the supercritical regime before becoming irregular (Level B; [D08-B42]).

The alternating vortices exert an oscillating transverse force on the body — the mechanism of aeolian tones (Strouhal's original 1878 problem, wires singing in wind [D08-B99]), of bridge-deck vibration, and of vortex-induced vibration of risers, stacks, and heat-exchanger tubes. The response is controlled by the ratio of shedding frequency to structural natural frequency; lock-in occurs when they coincide, producing large-amplitude oscillation (Level B engineering; [D08-B53], [D08-B73]). For a circular cylinder the fluctuating lift coefficient has rms value C_L′ ≈ 0.1–0.3 depending on Re regime, and the mean drag coefficient C_D ≈ 1.0–1.2 in the subcritical range — the price of maintaining the alternating vortex street against viscous dissipation (Level B; [D08-B42], [D08-B53]).

### 7.6.2 The Bénard–von Kármán vortex street

The shed vortices arrange into two staggered rows of opposite-signed vortices convecting downstream — the **Bénard–von Kármán vortex street** (Bénard's 1900 cells were a different, thermal phenomenon [D08-B103]; the street proper is von Kármán's 1911 stability analysis of alternating vortex rows [D08-B30]). Von Kármán showed the staggered configuration is the only stable arrangement of two infinite vortex rows; the symmetric in-line arrangement is unstable. The street is the wake signature of every bluff body — cylinders, buildings, islands — and its spacing and convection speed are measurable by PIV and used to infer wake velocity defects (Level A stability result; Level B ubiquity; [D08-B30], [D08-B71]).

### 7.6.3 Wingtip vortices

On a finite wing the bound circulation cannot end at the tips; the vortex sheet leaving the trailing edge rolls up into a pair of **wingtip vortices** that trail downstream, connected by the starting vortex and the shed wake vorticity. Helmholtz's theorem — vortex lines cannot end in the fluid — requires that every trailing vortex line connect around the wing through the starting vortex shed at inception (§6.7; [D08-B17], [D08-B18]). The tip vortices induce downwash over the span, producing the induced drag of §7.5.3, and persist for many wingspans downstream — the hazard that keeps aircraft spaced apart on approach and that winglets are designed to weaken (Level A kinematics; Level B engineering; [D08-B38], [D08-B53]).

### 7.6.4 The starting vortex

When a body or airfoil is impulsively set into motion, viscosity creates vorticity at the surface; the boundary layer cannot remain attached in the rear adverse gradient, and a vortex of circulation opposite to the bound circulation is shed into the wake. Kelvin's circulation theorem requires total circulation to remain zero for fluid initially at rest, so the shed vortex must carry exactly the negative of the bound circulation once steady lift is established (Level A theorem; Level B mechanism; [D08-B17], [D08-B18], [D08-B109]).

This is not a transient curiosity: it is the mechanism that **creates** lift. The bound vortex is the real, physical source of circulation around the airfoil; the Kutta–Joukowski law then follows. The same logic applies to the spinning sphere (Magnus effect) and to propeller blades — every aerodynamic force mediated by circulation traces to a starting vortex (Level B unifying picture; [D08-B38], [D08-B78]).

### 7.6.5 Vortex leapfrogging

Two coaxial vortex rings of the same sign, one behind the other, induce each other into mutual motion: the rear vortex moves through the faster core flow of the front vortex and overtakes it, while the front vortex decelerates and is passed in turn — a periodic **leapfrogging** exchange of positions (Level A ideal-fluid kinematics; Level B real-fluid persistence with core deformation and eventual merger; [D08-B17], [D08-B38]). For thin-core rings the leapfrogging period scales as T ~ 2πR²/Γ·(geometric factor), where R is ring radius and Γ circulation — the same scaling that governs smoke-ring propulsion speed U ~ Γ/(4πR)(log(8R/a) − 1/4) for core radius a (Level A ideal result; Level B experimental confirmation; [D08-B38], [D08-B69]). The phenomenon was analyzed by Helmholtz and Maxwell and is the model for vortex-ring guns, jellyfish propulsion, and the interaction of successive puffs in turbulent jets (Level B; [D08-B38], [D08-B69]). In three-dimensional turbulence, leapfrogging is the elementary event underlying the vortex-reconnection and merger processes of §7.9 (Level C; [D08-B48]).

The broader significance of §7.6 is that vortex dynamics is the **mechanism layer** beneath the drag/lift results of §7.5: bound circulation creates lift, shed circulation creates drag and unsteady forces, and coherent vortices are the structures that turbulence statistics (§7.9) are built from. Every phenomenon in this section is a manifestation of Helmholtz's two theorems — vortex lines move with the fluid and vortex-tube strength is conserved — dressed by viscosity, boundaries, and three-dimensionality (Level A kinematics; Level B synthesis; [D08-B17], [D08-B48]).

Part 7 Part A closes the phenomenological chain begun in Part 6: the continuum equations produce kinematic structure (§7.1), hydrostatic balance (§7.2), exact solutions (§7.3), measurement relations (§7.4), force mechanisms (§7.5), and coherent vortical structures (§7.6). Part 7 Part B now moves from these established phenomena to the boundary-layer, transition, and stability mechanisms that generate them in real viscous flow — the physics that turns the equations of Part 5 into the turbulence of Part 8.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          7 Part A (§§7.1–7.6) complete
CURRENT CHAPTER:       Part 7 Part A — Physical Phenomena & Mechanisms
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16; Part 5 §§5.1–5.14; Part 6 §§6.1–6.14;
                       Part 7 Part A §§7.1–7.6 (COMPLETE)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 Part B §§7.7–7.10; Part 7 Part C §§7.11–7.17;
                       Part 8 §§8.1–8.8; Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,700 this installment; cumulative value verified by
                       wc -w and stored in 00_metadata.json
SOURCES CONSULTED:     [D08-B1] Archimedes ~250 BCE; [D08-B2] Torricelli 1644;
                       [D08-B3] Pascal 1663; [D08-B4] Bernoulli 1738;
                       [D08-B5] d'Alembert 1752; [D08-B15] Green 1838;
                       [D08-B17] Helmholtz 1858; [D08-B18] Kelvin 1869;
                       [D08-B30] von Kármán 1911; [D08-B38] Lamb 1932;
                       [D08-B40] Batchelor 1967; [D08-B41] Landau–Lifshitz;
                       [D08-B42] Schlichting–Gersten 2000; [D08-B44]
                       Kundu–Cohen 2001; [D08-B45] Chorin–Marsden 1993;
                       [D08-B48] Majda–Bertozzi 2002; [D08-B52] Anderson 2003;
                       [D08-B53] Anderson 2016; [D08-B57] Drazin–Reid 1981;
                       [D08-B62] de Gennes 2004; [D08-B69] Van Dyke 1982;
                       [D08-B71] Raffel PIV 2018; [D08-B73] Smits 2000;
                       [D08-B74] Ottino 1989; [D08-B76] Betchov–Criminale;
                       [D08-B77] Milne-Thomson 1968; [D08-B78] Kuethe–Chow;
                       [D08-B80] Whitham 1974; [D08-B98] Froude 1877;
                       [D08-B99] Strouhal 1878; [D08-B102] Couette 1890;
                       [D08-B103] Bénard 1900; [D08-B109] Kutta 1910
EQUATIONS DOCUMENTED:  streamline/pathline/streakline definitions;
                       stagnation-point topology (saddles/nodes); recirculation
                       criteria; hydrostatic dp/dz = −ρg and p = p_atm+ρgh;
                       barometric formula p = p₀exp(−gz/RT); manometer
                       Δp = ρ_mgh and inclined-manometer sensitivity;
                       Archimedes F_B = ρ_fVg; metacentric height GM and
                       GZ ≈ GM·φ, BM = I_waterplane/V_disp; Couette u = Uy/h;
                       Poiseuille u(r) and Q = πR⁴Δp/8μL; Hiemenz–Homann
                       similarity (flagged); Rankine vortex two-regime profile;
                       linear wave dispersion ω² = gk·tanh(kh) and limits
                       ω² = gk (deep), ω = k√(gh) (shallow); group velocity;
                       Venturi Q relation; Pitot u = √(2q/ρ); Torricelli
                       u = √(2gH), Q = C_dA_o√(2gH); cavitation number
                       σ = (p_∞−p_v)/(½ρU²); drag decomposition and C_D;
                       Kutta–Joukowski L′ = ρUΓ; C_L, induced drag
                       D_i′ = L′²/(πρUb²); Strouhal St = fD/U ≈ 0.2 (cylinder);
                       vortex street stability; leapfrogging exchange
IMPORTANT CONCEPTS ESTABLISHED: kinematic vs material curve families;
                       stagnation topology as organizing principle; metacentric
                       stability; exact-solution catalog as validation suite;
                       Bernoulli equation as measurement device with stated
                       validity limits; d'Alembert paradox resolution via
                       viscosity and separation; circulation as the mechanism
                       of lift; Strouhal scaling of vortex shedding; starting
                       vortex as origin of bound circulation
CROSS-REFERENCES CREATED: D03 (PDE/topology), D04 (dimensionless numbers,
                       similitude), D09 (stress/continuum), D37 (geophysical
                       and ocean applications), D38 (biofluid and airway
                       applications), D42 (CFD validation against exact
                       solutions), D49/D50 (turbulence organization)
UNRESOLVED RESEARCH QUESTIONS: transition prediction (§7.8), turbulence
                       intermittency and anomalous scaling (§7.9), nonlinear
                       stability (§7.10), cavitation nucleation statistics
                       (§7.14)
KNOWN ERRORS REQUIRING REVIEW: Carried forward: Hiemenz 1911 / Homann 1936
                       stagnation-flow solutions still lack
                       plan/BIBLIOGRAPHY.md keys (§7.3.3 re-flags them;
                       Part-15 gap-fill candidate); Arnold stability theorem
                       remains uncited (§4.10/§6.5). Inst-02 §2.17 errata
                       remain applied. No new uncited attributions introduced.
EXACT NEXT GENERATION TASK: Write PHYS-D08-Inst-07.md covering Part 7 Part B
                       (§§7.7–7.10): boundary layers (growth, displacement
                       and momentum thickness, separation, turbulent BL);
                       transition to turbulence (Tollmien–Schlichting,
                       bypass, intermittency); turbulence phenomenology
                       (energy cascade, Kolmogorov scales, coherent
                       structures); hydrodynamic stability (Rayleigh–Taylor,
                       Bénard convection, Kelvin–Helmholtz). Confirm boundary
                       against TOC_AND_ALLOCATION.md (Inst-07 = 7b).
```
