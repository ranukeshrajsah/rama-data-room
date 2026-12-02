---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-08.md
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
actual_word_count: "~7,500 (this installment; cumulative tracked in continuity record)"
completion_status: "IN PROGRESS — Installment 8 of 9 planned"
academic_level: "Postgraduate/monograph level; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, thermodynamics of ideal gases,"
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
ACTUAL WORD COUNT:      ~7,500 (this installment; cumulative tracked in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 9 planned
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, thermodynamics of ideal gases,
                       conservation-law form of the Euler/Navier–Stokes equations
                       (Part 5), compressible-flow math (§4.12), hydrodynamic
                       stability and turbulence phenomenology (Part 7 Parts A–B),
                       rotating-frame mechanics and boundary layers (Parts 3–5)
PRIMARY SUBJECTS:       Compressible-flow phenomena (shocks, expansion fans,
                       choking, isentropic nozzles, Prandtl–Meyer); geophysical
                       fluid phenomena (geostrophic balance, Rossby waves, Ekman
                       layers, upwelling, tides); interfacial phenomena (capillary
                       waves, meniscus, contact line, Marangoni); cavitation;
                       biophysical, relativistic, and plasma-fluid previews;
                       Part 8 experimental foundations
RELATED DOMAINS:        PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D10,
                       PHYS-D16, PHYS-D29, PHYS-D31–D37, PHYS-D38, PHYS-D41,
                       PHYS-D42
MATHEMATICAL REQUIREMENTS: Speed of sound, isentropic relations, area–Mach
                       relation, Rankine–Hugoniot jump conditions, Prandtl–Meyer
                       function, Coriolis parameter, Rossby/Ekman numbers,
                       quasi-geostrophic potential vorticity, capillary length,
                       capillary–gravity dispersion, cavitation number, Womersley
                       number, Taub adiabat, Alfvén speed
EXPERIMENTAL REQUIREMENTS: Primary historical experiments (Torricelli, Pascal,
                       Bernoulli, Couette, Reynolds), pressure/velocity
                       measurement (manometers, Pitot, hot-wire, LDV, PIV),
                       flow visualization (dye, smoke-wire, schlieren,
                       interferometry), facilities (wind tunnels, water tunnels,
                       shock tubes), benchmark data (ERCOFTAC, QNET)
PRIMARY SOURCES:        Torricelli 1644; Pascal 1663; Bernoulli 1738; Stokes
                       1845; Couette 1890; Rankine 1870; Reynolds 1883; Prandtl
                       1904/1907; Meyer 1908; de Laval patent 1889; Hugoniot
                       1887–89; Rossby 1940; Charney 1948; Taub 1948; IERS
                       conventions; CODATA 2022
SECONDARY SOURCES:      Landau–Lifshitz 1987; Lamb 1932; Anderson 2003/2016;
                       Liepmann–Roshko 1957; Saad 1985; Whitham 1974;
                       Schlichting–Gersten 2000; Kundu–Cohen 2001;
                       Chorin–Marsden 1993; Pedlosky 1987; Vallis 2017;
                       de Gennes 2004; Bruus 2008; Smits 2000; Merzkirch 1987;
                       Van Dyke 1982; Raffel PIV 2018; Rezzolla–Zanotti 2013;
                       Lichnerowicz 1967; Boyd–Sanderson 2003
KNOWN LIMITATIONS:      Installment 9 pending; Parts 9–15 incomplete. Carried
                       bibliography flags: Hiemenz 1911 / Homann 1936 and the
                       Arnold stability theorem remain uncited (Part-15 gap-fill
                       candidates); this installment cites only
                       plan/BIBLIOGRAPHY.md keys. Correlation results in Part 8
                       carry Level B/C tags; relativistic and plasma sections
                       are explicitly previews.
NEXT INSTALLMENT:       PHYS-D08-Inst-09.md (Parts 9–15: applications,
                       advanced topics, comparative analysis, open problems,
                       reference archive, synthesis, bibliography)
```

**Installment:** 08 · **Parts covered:** Part 7 Part C (§§7.11–7.17) and Part 8 (§§8.1–8.8) — the completion of Part 7 and the transition from theory to measurement · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer to `plan/BIBLIOGRAPHY.md`. Parts 7 Parts A and B established the incompressible, viscous picture of real flow; Part 7 Part C now extends the phenomena catalog to the regimes where additional physics enters — compressibility at Mach number of order unity and above, Earth's rotation at planetary scale, surface tension at small scale, phase change at low pressure, and relativistic or magnetic stresses where the Newtonian stress law itself fails. Part 8 then asks the experimental question that disciplines all of Part 7: what do the instruments actually measure, and how reliable are the numbers?

## Contents of this installment

- §7.11 Compressible phenomena: speed of sound and Mach regimes; isentropic nozzle flow, choking, and the area–Mach relation; normal and oblique shocks; the Prandtl–Meyer expansion; shock–boundary-layer interaction; worked Example 7.11 (de Laval nozzle).
- §7.12 Geophysical phenomena: Coriolis force and the Rossby number; geostrophic balance; the Ekman layer; Rossby waves; upwelling; tides as Laplace's problem.
- §7.13 Interfacial phenomena: the capillary length; Young–Laplace pressure; capillary waves; meniscus rise and the contact angle; Marangoni convection.
- §7.14 Cavitation: inception, the cavitation number, bubble dynamics, and erosion damage.
- §7.15 Biophysical flows preview: pulsatile blood flow and the Womersley number, airway flow, microfluidics.
- §7.16 Relativistic hydrodynamic phenomena preview: the Taub adiabat, relativistic shocks, blast waves.
- §7.17 Plasma-fluid phenomena preview: ideal MHD, frozen-in field lines, Alfvén waves.
- §8.1 Historical experiments: Torricelli, Pascal, Bernoulli, Couette, Reynolds.
- §8.2 Pressure measurement: manometers, transducers, Pitot tubes, pressure-sensitive paint.
- §8.3 Velocity measurement: hot-wire, LDV, PIV, particle tracking.
- §8.4 Flow visualization: dye, smoke-wire, schlieren/shadowgraph, interferometry, oil-film.
- §8.5 Boundary-layer and transition measurement: Preston tubes, hot-film, skin-friction balances; worked Example 8.5.
- §8.6 Modern facilities: wind tunnels, water tunnels, shock tubes, rotating apparatus, microgravity.
- §8.7 Measurement uncertainty and calibration.
- §8.8 Benchmark experiments and validation data: ERCOFTAC, QNET, DNS databases.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part C)

## 7.11 Compressible phenomena: when density is a variable

### 7.11.1 The sound speed and the Mach-number regimes

Every incompressible result of Parts 7.A–7.B rests on ∇·u = 0, which is an approximation valid when the flow speed u is small compared with the speed of sound a. For an ideal gas the speed of sound is

a² = (∂p/∂ρ)_s = γp/ρ = γRT,

evaluated on the isentrope; for air at 20 °C (T = 293 K, R = 287 J/(kg·K), γ = 1.4) a = √(1.4 × 287 × 293) ≈ 343 m/s (Level A; [D08-B41], [D08-B83]). The Mach number M = u/a is the governing parameter of compressible flow: M ≪ 1 recovers the incompressible limit with density variations of order M² (which is why 5% compressibility corrections enter only near M ≈ 0.3); M ~ 1 introduces qualitatively new wave phenomena; M ≫ 1 produces shocks in which the gas is heated, decelerated, and compressed across a thin front whose thickness is of the order of a few mean free paths — thin enough that the continuum approximation, ironically, is only marginally adequate at the shock itself (Level A mechanism; Level B internal structure; [D08-B41], [D08-B52], [D08-B79]).

The compressible Euler equations are the inviscid conservation laws of §5.5 written in terms of conserved variables (ρ, ρu, ρE): mass, momentum, and total energy, closed by an equation of state p = p(ρ, T) and an entropy condition that selects physically admissible discontinuities (Level A; [D08-B41], [D08-B52]). Three mathematical facts organize all of §7.11 (Level A; [D08-B41], [D08-B54], [D08-B80]):

1. The equations are hyperbolic with characteristic speeds u − a, u, u + a. Information propagates at finite speed; disturbances cannot propagate upstream in supersonic regions. This is the mathematical origin of *choking*.
2. Smooth isentropic flow obeys Bernoulli in the compressible form h + u²/2 = const, where h = γRT/(γ−1) is the specific enthalpy; equivalently, for isentropic flow of an ideal gas, T₀/T = 1 + (γ−1)M²/2, so the temperature *falls* as the gas accelerates.
3. Discontinuous solutions exist and are physically real: shocks. The correct jump conditions are the integral conservation laws applied across the discontinuity — mass, momentum, and energy flux conservation — first systematized by Rankine (1870 [D08-B96]) for normal shocks and completed by Hugoniot (1887–89 [D08-B100]) for the general oblique case. The resulting **Rankine–Hugoniot conditions** for a shock moving at speed U_s into stationary gas of state (p₁, ρ₁) are, for a perfect gas,

   p₂/p₁ = 1 + 2γ/(γ+1)·(M_s² − 1),   ρ₂/ρ₁ = (γ+1)M_s²/[(γ−1)M_s² + 2],

   with M_s = U_s/a₁ the shock Mach number; in the strong-shock limit M_s → ∞ these saturate at p₂/p₁ → ∞, ρ₂/ρ₁ → (γ+1)/(γ−1) = 6 for γ = 1.4, T₂/T₁ → ∞ — the famous compression limit of a monatomic ideal gas. The shock is irreversible: entropy increases across it, and the kinetic energy lost to heat is the thermodynamic signature of the dissipation that the continuum equations hide inside the discontinuity (Level A; [D08-B41], [D08-B52], [D08-B96], [D08-B100]).

### 7.11.2 Isentropic nozzle flow: choking and the area–Mach relation

A convergent–divergent nozzle — the device patented by Gustaf de Laval in 1888–89 [D08-B101] and the experimental basis of modern supersonic aerodynamics — accelerates gas by letting it expand isentropically through a variable-area duct. For steady one-dimensional isentropic flow, mass conservation ρuA = const combined with the isentropic relation ρ/ρ₀ = (1 + (γ−1)M²/2)^{−1/(γ−1)} gives the **area–Mach relation**

A/A* = (1/M)·[(2/(γ+1))(1 + (γ−1)M²/2)]^{(γ+1)/(2(γ−1))},

where A* is the throat area at which M = 1. The function has a minimum at M = 1: a convergent section can only decelerate subsonic flow toward M = 1 at the throat, and a supersonic solution requires a divergent section *downstream* of a sonic throat (Level A; [D08-B41], [D08-B52], [D08-B54]). This is the phenomenon of **choking**: once the throat reaches M = 1, the mass flux is fixed at its maximum value and downstream pressure changes cannot propagate upstream — the flow "chokes." The mass flux per unit throat area at choking is

ṁ/A* = p₀√(γ/(R T₀))·(1 + (γ−1)/2)^{−(γ+1)/(2(γ−1))},

which for air (γ = 1.4, R = 287 J/(kg·K)) reduces to the engineering form ṁ/A* ≈ 0.0404·p₀[Pa]/√T₀[K] kg/(s·m²) — a result used daily in turbine and rocket-engine sizing (Level A theory; Level B engineering use; [D08-B41], [D08-B52]). Real nozzles are never perfectly isentropic: boundary layers on the walls reduce the effective throat area, shocks may form inside the divergent section if the back pressure is too high, and at very high Mach numbers the gas stops behaving as a perfect gas (real-gas effects, dissociation, ionization — a boundary into §7.17 and Part 10) (Level B; [D08-B52], [D08-B79]).

### 7.11.3 Oblique shocks and the Prandtl–Meyer expansion

When a supersonic stream meets a wedge or a compression corner, the shock is inclined at an angle β to the upstream flow and deflects the stream through an angle θ. The shock polar — the relation between shock angle, deflection angle, and Mach number — follows from the Rankine–Hugoniot conditions applied to the velocity components normal and tangential to the shock; the tangential velocity is unchanged across the shock while the normal component satisfies the normal-shock jump conditions (Level A; [D08-B41], [D08-B52], [D08-B79]). The shock angle has a maximum-deflection limit: for a given upstream M₁ there is a maximum wedge angle θ_max beyond which no attached shock exists and the shock detaches, standing off the body as a curved bow shock. The detached regime is the normal configuration for blunt bodies in supersonic flight — the reentry capsule, the blunt-nosed projectile — where the standoff distance is set by the balance between shock compression and the body's bluntness (Level A physics; Level B quantitative prediction; [D08-B52], [D08-B79]).

The complementary process is the **Prandtl–Meyer expansion**: where supersonic flow turns around a convex corner, no shock can form (a shock would require compression, and the turning is divergent), and instead a fan of infinitesimal Mach waves emanates from the corner, each wave being an isentropic expansion. The cumulative flow deflection through angle θ is

ν(M₂) − ν(M₁) = θ,   ν(M) = √((γ+1)/(γ−1))·arctan√((γ−1)(M²−1)/(γ+1)) − arctan√(M²−1),

the **Prandtl–Meyer function** ν(M). Its maximum value at M → ∞ is ν_max = π/2·(√((γ+1)/(γ−1)) − 1) ≈ 130.45° for γ = 1.4 — the maximum possible isentropic turning angle (Level A; [D08-B104], [D08-B105], [D08-B41]). Prandtl's 1907 paper [D08-B104] and Meyer’s Göttingen dissertation of 1908 [D08-B105] — both gap-fill keys now in plan/BIBLIOGRAPHY.md — established oblique-shock theory and the expansion fan essentially in their modern form within five years of Prandtl's boundary-layer paper; the three results together (boundary layer, oblique shock, expansion fan) constitute the complete toolbox of classical compressible aerodynamics (Level A historical development; [D08-B52], [D08-B55]).

### 7.11.4 Shock–boundary-layer interaction and real-gas limits

The compressible phenomena of §7.11 meet the viscous phenomena of §7.7 wherever a shock impinges on a wall boundary layer — the dominant aeroelastic and heating problem of transonic and supersonic flight. The adverse pressure jump across an incident shock can separate the turbulent boundary layer, producing a separation bubble that changes the shock position, which changes the pressure field, which changes the separation: a genuinely nonlinear coupled problem that resisted closed-form treatment and now requires RANS/LES computation or transonic wind-tunnel testing (Level B physics; Level C predictive models; [D08-B42], [D08-B52]). Two further limits deserve flagging: at M ≳ 5, air behind a strong shock reaches temperatures where vibrational excitation, dissociation, and ionization make the perfect-gas assumption fail and the shock layer partially decouples from the continuum equations; and above roughly M ≈ 25, even the Navier–Stokes–Fourier model requires kinetic-theory corrections. These are among the open problems of Part 12 (Level B boundaries; [D08-B52], [D08-B79]).

**Figure 7.3 — Compressible-flow wave patterns (description).** A three-panel schematic. Panel (a): subsonic flow around a body with upstream-propagating acoustic signals and smooth pressure field. Panel (b): supersonic flow with attached oblique shocks at the nose and tail, expansion fan at the shoulder, and a slip line bounding the expansion region; Mach cones drawn at half-angle arcsin(1/M) from the apex. Panel (c): blunt body at high Mach number with detached bow shock, subsonic region behind it, sonic line, and the downstream wake; shock standoff distance Δ marked. The figure organizes §7.11.1–7.11.4: the Mach-number regime determines which wave pattern is admissible, and only the supersonic cases admit discontinuous solutions.

**Worked Example 7.11 — de Laval nozzle with unit checks.**

*Given:* air (γ = 1.4, R = 287 J/(kg·K)) stagnates at T₀ = 293 K, p₀ = 101.3 kPa; a convergent–divergent nozzle has throat area A* = 10.0 cm² and exit-to-throat area ratio A_e/A* = 4.0. Design exit Mach number, exit static temperature, exit velocity, and mass flux, assuming isentropic flow.

*Solution.* (i) Exit Mach from the area–Mach relation: for γ = 1.4, A/A* = 4.0 gives two mathematical roots; the supersonic root is M_e ≈ 2.94 (the subsonic root M ≈ 0.30 would require a convergent exit, i.e., a diffuser operating subsonically). (ii) Exit temperature: T_e/T₀ = (1 + (γ−1)M²/2)^{−1} = (1 + 0.2×2.94²)^{−1} = (1 + 1.729)^{−1} = 0.367, so T_e ≈ 107 K (−166 °C) — the gas is very cold at the exit. (iii) Exit velocity: a_e = √(γRT_e) = √(1.4 × 287 × 107) ≈ 207 m/s, and V_e = M_e·a_e ≈ 2.94 × 207 ≈ 609 m/s ≈ Mach 2.9. (iv) Mass flux at the throat: ṁ/A* = p₀√(γ/(RT₀))·(2/(γ+1))^{(γ+1)/(2(γ−1))} = 101300 × √(1.4/(287×293)) × (2/2.4)^{3}. Computing: √(1.4/84091) = √(1.664e-5) = 4.08e-3; (2/2.4)³ = 0.833³ = 0.579; so ṁ/A* = 101300 × 4.08e-3 × 0.579 ≈ 239 kg/(s·m²); with A* = 1.0e-3 m², ṁ ≈ 0.239 kg/s.

*Unit checks:* p₀√(γ/RT₀) has units Pa·√(J/(kg·K)·K·kg/J) = Pa·s/m = (kg/(m·s²))·s/m·... = kg/(m²·s), the correct mass-flux units; T₀ in K makes the isentropic ratios dimensionless; A* in m² converts flux to kg/s. Interpretation: a 10 cm² throat passes ≈ 0.24 kg/s of air at near-atmospheric stagnation — the same formula sizes rocket-engine throat areas, where p₀ can be 10⁷ Pa and ṁ reaches kg/ms scales. The real nozzle would deliver less (boundary-layer blockage, non-isentropic shock losses if p_e mismatched) — typically 95–98% of isentropic prediction (Level A theory; Level B engineering accuracy; [D08-B41], [D08-B52]).

## 7.12 Geophysical phenomena: rotation enters the equations

### 7.12.1 The Coriolis force and the Rossby number

At planetary scale the most important modification of the Navier–Stokes equations is not viscosity or compressibility but **rotation**. In a frame rotating with angular velocity Ω, the momentum equation acquires the Coriolis term −2Ω×u and the centrifugal term −Ω×(Ω×r); the latter is absorbed into an effective gravity g_eff = g − Ω×(Ω×r), which is why measured "gravity" already includes centrifugal reduction (~0.3% at the equator). The Coriolis acceleration is the fictitious force felt by moving fluid parcels: in the Northern Hemisphere it deflects motion to the right, in the Southern Hemisphere to the left (Level A; [D08-B61], [D08-B87]). Its magnitude is 2Ωu sin φ = f u, where f = 2Ω sin φ is the **Coriolis parameter** and φ the latitude; with Ω = 7.292×10⁻⁵ rad/s [D08-B87], f ≈ 1.0×10⁻⁴ s⁻¹ at mid-latitudes (45°) and vanishes at the equator — the reason tropical cyclone dynamics differ qualitatively from mid-latitude dynamics (Level A; [D08-B60], [D08-B61]).

Whether rotation matters is decided by the **Rossby number** Ro = U/(fL), the ratio of inertial to Coriolis acceleration. Ro ≫ 1: rotation negligible (a draining bathtub, a tornado's core). Ro ≪ 1: Coriolis dominates and the flow becomes **geostrophic** — a balance between the pressure-gradient force and the Coriolis force alone (Level A; [D08-B60], [D08-B61], [D08-B113]). For Earth's atmosphere U ~ 10 m/s and L ~ 1000 km give Ro ~ 10/(10⁻⁴ × 10⁶) = 0.1: large-scale atmospheric flow is strongly rotational, which is why weather systems rotate and why the simple unsteady Bernoulli of Part 7.A fails at synoptic scale (Level A; [D08-B61]).

### 7.12.2 Geostrophic balance, Rossby waves, and potential vorticity

In the limit Ro → 0 with small viscosity, horizontal momentum reduces to

f k̂×u = −(1/ρ)∇_h p,

whose solution is the **geostrophic wind**: flow parallel to isobars, with high pressure on the right in the Northern Hemisphere. The vorticity form of this balance — the quasi-geostrophic potential-vorticity equation derived in §5.13 — is the working equation of atmospheric and oceanic dynamics; its conservation along fluid trajectories is the deepest organizing principle of geophysical fluid motion (Level A; [D08-B60], [D08-B61]).

On a β-plane — a local tangent plane where f varies linearly with latitude as f = f₀ + βy, β = 2Ω cos φ/a_E ≈ 1.6×10⁻¹¹ m⁻¹s⁻¹ — the geostrophic equations support **Rossby waves**: slow, large-scale meanders of the flow whose restoring force is the latitudinal variation of planetary vorticity. Their dispersion relation ω = Uk − βk/(k² + l² + L_d⁻²) gives phase speeds of order meters per second — Rossby waves carry weather systems westward and set the timescale of cyclogenesis; the β-effect was first quantified by Carl-Gustaf Rossby in 1940 [D08-B113], and the first successful numerical weather prediction (Charney, Fjörtoft, von Neumann 1950 [D08-B114]) solved the barotropic vorticity equation — the direct descendant of this theory — on ENIAC in 24 hours of computation for 24 hours of forecast (Level A historical development; [D08-B55], [D08-B60], [D08-B61]).

### 7.12.3 The Ekman layer, upwelling, and tides

Where a rotating fluid meets a boundary — the ocean floor, the sea surface under wind, the atmospheric boundary layer — the no-slip condition forces a thin **Ekman layer** in which the Coriolis force turns the velocity vector with depth: in the Northern Hemisphere ocean the surface Ekman transport is 90° to the right of the wind stress, and the return flow beneath produces the classic Ekman spiral profile u(z) ∝ e^{z(1+i)/δ_E} with δ_E = √(2ν/f) ≈ 30–50 m in the ocean (Level B; [D08-B60], [D08-B61]). The divergence of surface Ekman transport drives **upwelling**: where winds drive surface water offshore, deeper, nutrient-rich water rises to replace it — the mechanism that makes coastal upwelling zones among the most productive ecosystems on Earth (Level A mechanism; Level B quantitative detail; [D08-B61], [D08-B37]).

Tides are the oldest solved fluid-mechanics problem after hydrostatics: Laplace's *Mécanique céleste* (1798–1825 [D08-B10]) treated the ocean as a rotating, stratified fluid responding to the tidal potential of the Moon and Sun, deriving the equilibrium tide and the dynamical corrections that make real tides propagate as Kelvin and Poincaré waves in ocean basins — amphidromic systems rotating around nodes of zero amplitude. Modern tidal prediction combines harmonic analysis of these modes with the shallow-water equations of §5.13; the same mathematics, inverted, measures ocean-basin structure from satellite altimetry (Level B; [D08-B10], [D08-B61]).

## 7.13 Interfacial phenomena: where surface tension rules

### 7.13.1 The capillary length and Young–Laplace pressure

When the characteristic length scale L of a flow is small, surface tension σ — the excess energy per unit area of an interface — competes with gravity ρgL² and viscosity μU/L. The **capillary length**

ℓ_c = √(σ/(ρg))

is the scale at which capillary and gravitational pressures balance; for water at 20 °C (σ ≈ 0.0728 N/m, ρ = 998 kg/m³) ℓ_c ≈ 2.7 mm (Level A; [D08-B62], [D08-B83]). Below ~1 mm, water's surface behaves as if gravity were absent: droplets are spherical, menisci are governed by contact-angle geometry rather than hydrostatics, and capillary forces dominate every mechanical balance. The **Young–Laplace equation** Δp = σ(1/R₁ + 1/R₂) — already in the equation catalog of §5.12 — quantifies the pressure jump across a curved interface; its consequences range from the excess pressure inside a soap bubble (4σ/R, since two surfaces) to the Laplace pressure that sets the contact angle through Young's equation σ_SV − σ_SL = σ_LV cos θ [D08-B95] (Level A; [D08-B62]).

### 7.13.2 Capillary waves, meniscus, and the contact line

Disturbances of a free surface obey the capillary–gravity dispersion relation of §5.12: ω² = gk tanh(kh) + (σ/ρ)k³ tanh(kh). In the deep-water capillary limit (kh ≫ 1, σ-dominated) this reduces to ω² = (σ/ρ)k³, so phase speed c = √(σk/ρ) increases with wavenumber — short capillary waves travel *faster* than long gravity waves, the opposite of intuition from ocean swell, and the reason capillary ripples have wavelengths of millimeters while gravity waves have wavelengths of meters at comparable frequencies (Level A; [D08-B62], [D08-B80]). The **meniscus rise** at a vertical wall follows from balancing capillary suction against hydrostatic weight; Jurin's law h = 2σ cos θ/(ρg r) for a capillary tube of radius r (verified experimentally by Jurin 1718 [D08-B93]) is the cylindrical version, with the contact angle θ set by Young's equation — the foundational result linking molecular-scale wetting to continuum capillarity (Level A; [D08-B62], [D08-B93]).

The **contact line** — the triple line where solid, liquid, and vapor meet — is the most subtle problem in interfacial hydrodynamics. The no-slip condition applied naively to a moving contact line produces a non-integrable stress singularity (the Huh–Scriven paradox): the continuum equations with no-slip cannot describe contact-line motion, and resolution requires either slip at molecular scale, diffuse-interface models, or a kinetic-theory cutoff. This is a Level C theoretical situation — the phenomenon is real and measurable (droplet spreading follows Tanner's law V ~ θ³ in the viscous regime), but its continuum description is known to be incomplete at the smallest scales (Level B phenomenology; Level C theory; [D08-B62]).

### 7.13.3 Marangoni convection and thermocapillary flow

When surface tension varies along an interface — because temperature varies (thermocapillary, σ decreases with T for most liquids, dσ/dT ≈ −0.15 mN/(m·K) for water) or because concentration varies (solutal Marangoni) — the resulting surface-stress gradient drives flow along the interface. The **Marangoni number** Ma = |dσ/dT|ΔT·L/(μκ) compares this driving to viscous and thermal diffusion; above a critical Ma (typically O(10²–10³) depending on geometry) the flat interface loses stability and organizes into Bénard–Marangoni convection cells — hexagonal patterns first observed by Bénard in 1900 [D08-B103] in experiments that were long attributed to buoyancy but are now known to have been dominated by surface-tension gradients in thin layers (Level A historical correction; [D08-B103], [D08-B75]). Marangoni flow governs wine-tears (the Marangoni–Buongiorno effect), coating defects in semiconductor fabrication, and microfluidic pumping without moving parts (Level B applications; [D08-B62], [D08-B72]).

## 7.14 Cavitation: when pressure drops below vapor pressure

### 7.14.1 Inception and the cavitation number

When local pressure in a flow falls below the vapor pressure p_v of the liquid (for water at 20 °C, p_v ≈ 2.3 kPa absolute, far below atmospheric), the liquid cannot sustain tension and vapor cavities nucleate — the phenomenon of **cavitation**. Its severity is measured by the **cavitation number** σ_c = (p_∞ − p_v)/(½ρU²), the ratio of the available pressure margin to the dynamic pressure; cavitation appears when σ_c falls below a critical value σ_c,crit that depends on nuclei content, surface roughness, and geometry — typically of order 0.2–2 for engineering flows but highly sensitive to dissolved gas and microbubbles, which is why cavitation inception is notoriously irreproducible between facilities (Level B; [D08-B40], [D08-B44], [D08-B52]).

### 7.14.2 Bubble dynamics and collapse damage

Once nucleated, a cavitation bubble grows in the low-pressure region, is convected downstream, and collapses violently in the pressure-recovery zone — collapsing to a fraction of its maximum radius in microseconds and generating local pressures and jet velocities of order 10³–10⁴ atm and hundreds of m/s (Level B; [D08-B44], [D08-B52]). The collapse is not spherically symmetric near boundaries: the nearby wall shields one side, and a microjet forms that strikes the surface at high velocity — the mechanism of **cavitation erosion**, which pits propellers, turbine blades, and pump impellers and limits the performance of high-speed machinery (Level A mechanism; Level B quantitative detail; [D08-B52], [D08-B53]). The Rayleigh collapse time τ ≈ 0.915 R_max √(ρ/(p_∞ − p_v)) for a bubble of maximum radius R_max gives the timescale; for R_max = 1 mm in water at p_∞ − p_v ≈ 10⁵ Pa, τ ≈ 0.915 × 10⁻³ × √(1000/10⁵) ≈ 91 μs — microseconds to tens of microseconds, consistent with measured collapse times (Level B; [D08-B44]).

Cavitation is not purely a nuisance: controlled cavitation is exploited in ultrasonic cleaning, lithotripsy (shock-wave kidney-stone fragmentation, cross-ref D38), fuel injectors, and sonochemistry; and the study of bubble collapse dynamics fed directly into the theory of sonoluminescence and, via the Rayleigh–Plesset equation, into the mathematical theory of moving boundary problems (Level B applications; [D08-B44], [D08-B52]).

## 7.15 Biophysical flows preview (detail → D38)

Blood flow illustrates how Part 7's machinery reappears at small scale with different dominant physics. In arteries of radius R ≈ 1–10 mm, the **Womersley number** α = R√(ωρ/μ) compares pulsatile frequency ω to viscous diffusion across the vessel; for α ≫ 1 (typical values 5–20 in large arteries at heart rate ~1 Hz) the velocity profile is blunt with a thin oscillatory boundary layer rather than parabolic — qualitatively different from Poiseuille flow and central to understanding wall shear stress on endothelium, which regulates atherosclerosis (Level B; [D08-B44], [D08-B72]). In the microcirculation (R ~ 10–100 μm) Re ≪ 1, inertia is negligible, flows are reversible, and transport is dominated by diffusion and cell-scale mechanics — the regime where §3's continuum hypothesis and §5's equations still apply but with entirely different dominant balances (Level B; [D08-B44], [D08-B72]).

Airway flow in the lungs transitions between laminar and turbulent regimes with the fourth-power branching geometry — a natural experiment in §7.8's transition physics at Re ~ 10³–10⁴ — while microfluidic devices exploit the same equations at Re ~ 10⁻³–10⁻¹ where surface tension, electrokinetic effects, and diffusion dominate (the **Péclet number** Pe = UL/D, not inertia, controls species transport) (Level B; [D08-B72]). The biophysical lesson is general: the same Navier–Stokes equations, read at different dimensionless numbers, produce qualitatively different phenomena — which is why §3.12's dimensionless-number catalog is the discipline's organizing tool (Level A; [D08-B44], [D08-B72]).

## 7.16 Relativistic hydrodynamic phenomena preview (detail → D34/D17)

When flow speeds approach the speed of light c, the Newtonian stress tensor σ = −pI + viscous terms is replaced by the relativistic stress-energy tensor T^{μν} of §5.11, and the phenomena of §7.11 acquire relativistic corrections: the sound speed is bounded by c/√3 for ultra-relativistic gas (γ = 4/3), shocks obey the **Taub adiabat** rather than the Rankine–Hugoniot conditions of §7.11.1, and the maximum compression ratio across a relativistic shock is bounded by thermodynamic consistency rather than diverging (Level B theory; [D08-B37], [D08-B63], [D08-B64]). Taub's 1948 relativistic Rankine–Hugoniot equations [D08-B37] established the jump conditions for shocks in relativistic flow; the modern theory (Rezzolla–Zanotti 2013 [D08-B63]; Lichnerowicz 1967 [D08-B64]) treats ideal relativistic hydrodynamics as conservation of T^{μν} and gives the **relativistic Mach number** and shock-polar structure used in heavy-ion collision physics, gamma-ray-burst afterglows, and numerical-relativity codes (Level B; [D08-B63], [D08-B64]). Astrophysical blast waves — supernova remnants, gamma-ray-burst ejecta — are the observational laboratory: their Sedov–Taylor self-similar solutions, derived from dimensional analysis alone, predict shock radius R ∝ (E t²/ρ)^{1/5} with observable consequences in radio, X-ray, and optical bands (Level B; [D08-B63], [D08-B34]).

## 7.17 Plasma-fluid phenomena preview (detail → D36)

A conducting fluid in a magnetic field obeys the **ideal magnetohydrodynamic (MHD) equations**: the induction equation ∂B/∂t = ∇×(u×B) makes magnetic field lines frozen into the plasma (Alfvén's theorem), the momentum equation acquires the Lorentz force (∇×B)×B/μ₀ = (B·∇)B/μ₀ − ∇(B²/2μ₀), and the system supports three wave modes absent from neutral fluids — Alfvén waves (transverse, field-line tension), fast and slow magnetosonic waves (Level B; [D08-B65]). The **Alfvén speed** v_A = B/√(μ₀ρ) is the characteristic velocity of magnetic tension; for typical interplanetary plasma (B ~ 5 nT, ρ ~ 5×10⁻²¹ kg/m³) v_A ~ 50 km/s, comparable to flow speeds — which is why the solar wind is magnetically structured rather than hydrodynamic (Level B; [D08-B65]). MHD instabilities (§7.10's siblings — kink, sausage, interchange) and dynamo action — the conversion of kinetic energy into magnetic energy that maintains planetary and stellar fields — are among the deepest open problems in plasma physics; the fluid-mechanical content is the frozen-in theorem and the Alfvén-wave dispersion, both of which are direct consequences of the same conservation-law structure as §7.11's compressible flow with an additional conserved quantity (Level B; [D08-B65]).

**Continuity note.** Part 7 is now complete. §§7.11–7.17 showed that the phenomena catalog is organized by *which additional physics enters*: compressibility adds finite propagation speed and shocks; rotation adds the Coriolis force and geostrophic balance; surface tension adds interfacial pressure jumps and Marangoni stresses; low pressure adds phase change and cavitation; pulsatility adds the Womersley regime; relativity adds the Taub adiabat; magnetism adds frozen-in flux and Alfvén waves. Each is a different asymptotic limit of the same conservation laws, and each maps to a different dimensionless number (§3.12) — the unifying lesson of Part 7 that Part 8 will test experimentally.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

## 8.1 Historical experiments: the canon of fluid-mechanics evidence

Part 7's phenomena rest on a remarkably small set of foundational experiments, each of which established a quantitative relation that still organizes the field. **Torricelli's barometer** (1643–44 [D08-B2]): the height of mercury in an inverted tube (~760 mm at sea level) demonstrated that atmospheric pressure supports a finite fluid column — the first quantitative measurement of pressure and the first evidence for vacuum; the efflux law v = √(2gh) for a hole at depth h in a tank is Torricelli's theorem, the special case of Bernoulli that makes §7.4's Bernoulli phenomena experimentally accessible (Level A; [D08-B2], [D08-B40]). **Pascal's pressure experiments** (1647–52 [D08-B3]): the hydraulic press and the demonstration that pressure transmits equally in all directions established Pascal's principle and the operational meaning of pressure as a scalar field — the foundation of all manometry (§8.2) (Level A; [D08-B3]).

**Bernoulli's efflux and pressure–velocity experiments** (1738 [D08-B4]) and **Daniel Bernoulli's kinetic theory** established the pressure–velocity relation that §7.4's Venturi and Pitot phenomena quantify; **Couette's viscometer experiments** (1890 [D08-B102]) — flow between coaxially rotating cylinders — produced the first controlled measurement of viscous shear stress and the laminar velocity profile, the experimental basis of the Newtonian constitutive law of §5.9 (Level A; [D08-B102], [D08-B40]). **Reynolds's dye-visualization experiments** (1883 [D08-B22]) in glass pipes with injected dye established the laminar–turbulent transition, the fourfold increase in resistance at transition, and the dimensionless group Re = UD/ν that bears his name — arguably the most consequential single experiment in fluid mechanics, because it defined the regime map of the entire discipline (Level A; [D08-B22], [D08-B55]).

## 8.2 Pressure measurement

Pressure is the most measured quantity in fluid mechanics because it is the most accessible: **manometers** — U-tubes, inclined tubes, micromanometers — measure pressure differences as height differences Δh = Δp/(ρg), with mercury (ρ = 13,600 kg/m³) giving sensitivity ~13.6× water and inclined-tube designs extending it further; the precision of a good micromanometer reaches 0.001 mm of water, about 0.01 Pa (Level A method; Level B accuracy ~0.1–1%; [D08-B44], [D08-B73]). **Pressure transducers** — strain-gauge, piezoresistive, and capacitive devices bonded to diaphragms — convert pressure to electrical signal with frequency response to tens of kHz and accuracy of order 0.1–0.5% of full scale; they are the workhorse of wind-tunnel and flight instrumentation (Level B; [D08-B73]). **Pitot–static tubes** measure local velocity via Bernoulli: the stagnation pressure p₀ = p + ½ρU² (incompressible form) gives U = √(2(p₀ − p)/ρ); their accuracy is ~1% in careful hands but they measure total pressure at a point, not static pressure distribution, and their use in compressible flow requires the isentropic correction of §7.11.2 (Level B; [D08-B73]). **Pressure-sensitive paint (PSP)** — a luminescent coating whose intensity varies with oxygen quenching by air pressure — provides full-field surface pressure measurement with ~100–500 Pa resolution over an entire model surface, now standard in transonic wind tunnels (Level B; [D08-B73]). All pressure measurement inherits the calibration problem of §8.7: transducers drift, temperature-sensitivity shifts zero, and the pressure tap itself disturbs the flow it measures (Level B; [D08-B73]).

## 8.3 Velocity measurement

Velocity measurement is harder than pressure measurement because it requires seeding the flow with tracers or exploiting thermal or optical interaction with the fluid itself. **Hot-wire and hot-film anemometry** — a heated fine wire or film cooled by the flow at a rate depending on velocity — was developed by King's 1914 experiments [D08-B110] and remains the highest-bandwidth velocity sensor available (up to ~100 kHz), resolving turbulent fluctuations in frequency space; its limitations are fragility, calibration drift, and the need for the flow to be within the wire's thermal boundary layer — accurate only in the linear or King's-law regime U ~ (V² − V₀²)^n with n ≈ 0.4–0.5 (Level A method; Level B accuracy ~1%; [D08-B110], [D08-B73]). **Laser Doppler velocimetry (LDV)** uses the Doppler shift of laser light scattered from particles crossing interference fringes; it is non-intrusive, absolute, and accurate to ~0.1–1% but measures only at a point where the beams cross (Level B; [D08-B71], [D08-B73]).

**Particle image velocimetry (PIV)** — the dominant modern technique — illuminates a seeded flow with a laser sheet, photographs particle positions at two times with a camera, and computes the displacement field by cross-correlation of interrogation windows; modern PIV resolves instantaneous two- and three-component velocity fields over an entire plane with spatial resolution ~1 mm and accuracy ~1–2% of full scale, at frame rates to ~10 kHz for time-resolved systems [D08-B71]. PIV's errors are systematic and well-characterized: peak-locking bias toward integer pixel displacements, out-of-plane loss-of-pairs in 3D, and velocity-gradient bias across interrogation windows — all documented and correctable (Level B; [D08-B71]). **Particle tracking velocimetry (PTV)** follows individual particles for Lagrangian trajectories — essential for studying turbulent dispersion and coherent structures but with lower spatial density than PIV (Level B; [D08-B71]).

## 8.4 Flow visualization

Before quantitative instruments, flow was made visible directly. **Dye injection** — Reynolds's 1883 technique and its modern descendants — reveals streamlines and transition; **smoke-wire visualization** generates thin smoke filaments from heated wires for quantitative near-wall flow studies; **schlieren and shadowgraph** optics detect refractive-index gradients ∇n ∝ ∇ρ, making shock waves, density interfaces, and turbulent mixing visible as bright/dark bands — the technique that first photographed shocks in gases and that still images supersonic flow in wind tunnels (Level A methods; Level B quantitative use; [D08-B52], [D08-B69], [D08-B70]). **Interferometry** — Mach–Zehnder and holographic — measures density fields quantitatively by phase shifts; **oil-film interferometry** measures surface shear stress directly by the rate at which a thin oil film thins under the flow, providing ground-truth skin friction for boundary-layer studies (Level B; [D08-B70], [D08-B73]). Van Dyke's *Album of Fluid Motion* (1982 [D08-B69]) remains the canonical visual archive — its photographs of vortex streets, separation bubbles, and turbulent jets are simultaneously data and pedagogy (Level A historical value; Level B quantitative use; [D08-B69]).

## 8.5 Boundary-layer and transition measurement

The boundary layer is thin, steep, and wall-attached — the hardest region of the flow to measure — and its instrumentation is correspondingly specialized. **Preston tubes** measure wall shear stress by the stagnation pressure of flow brought to rest at a small tube protruding through the wall; calibration against known flows (flat plate, channel) gives τ_w with ~5% accuracy, the standard tool before direct methods matured (Level B; [D08-B42], [D08-B73]). **Hot-film sensors** — micro-scale hot wires flush-mounted in the wall — measure instantaneous wall shear stress at kHz bandwidth and were the primary tool for studying near-wall turbulence and transition spots in the 1970s–90s (Level B; [D08-B42], [D08-B73]). **Skin-friction balances** measure drag on a floating plate section directly; **floating-element balances** and **oil-film interferometry** provide the absolute calibration that other techniques inherit (Level B; [D08-B73]).

Transition experiments — following Reynolds's dye method — use **hot-wire rake arrays** to detect the Tollmien–Schlichting wave packets of §7.8, **conditional-sampling** techniques to extract coherent structures from turbulent signals, and **PIV in the transition region** to image turbulent spots as they nucleate, grow, and merge (Level B; [D08-B42], [D08-B71], [D08-B73]). The canonical flat-plate transition data — the intermittency factor γ vs. Reynolds number of §7.8.4 — were assembled from these measurements and remain the validation target for transition-prediction models (Level B; [D08-B42], [D08-B73]).

**Worked Example 8.5 — Pitot-tube velocity measurement with unit checks.**

*Given:* a Pitot–static tube in a wind-tunnel airstream at 20 °C measures stagnation pressure p₀ = 101,325 Pa and static pressure p = 100,800 Pa. Compute flow velocity and Mach number, and estimate the dynamic-pressure uncertainty if each pressure transducer has ±50 Pa accuracy.

*Solution.* Incompressible Bernoulli (M ≪ 0.3, verify a posteriori): Δp = p₀ − p = 525 Pa. U = √(2Δp/ρ) = √(2 × 525/1.2) = √875 = 29.6 m/s. Mach: M = U/a = 29.6/343 = 0.086 — comfortably incompressible, so the correction is ~M²/4 ~ 0.2%, negligible at this accuracy level. Dynamic pressure q = ½ρU² = 525 Pa (equal to Δp, as required). Uncertainty: σ_Δp = √(50² + 50²) = 70.7 Pa; σ_U/U = ½·σ_Δp/Δp = ½ × 70.7/525 = 6.7% — the velocity uncertainty is ±2.0 m/s. This is the dominant error source in Pitot measurement: the pressure difference is small compared with the transducer accuracy, which is why precision Pitot systems use high-sensitivity differential transducers or micromanometers rather than absolute gauges (Level B method; Level C uncertainty estimate; [D08-B73], [D08-B44]).

## 8.6 Modern facilities

The experimental infrastructure of fluid mechanics spans wind tunnels (closed-return, open-jet, transonic, supersonic, hypersonic — each optimized for a Mach regime), water tunnels (lower Re per unit speed but higher Re per unit cost, with flow visualization easier in water), shock tubes (instantaneous generation of Mach 1–10 flows for milliseconds, the workhorse of compressible-flow and gas-dynamics research since the 1950s), rotating-cylinder apparatus (Taylor–Couette, the original §7.10.5 stability experiment and still the precision instrument for rotating-flow studies), and microgravity facilities (drop towers, parabolic flights, ISS experiments) that isolate buoyancy-driven phenomena like Rayleigh–Bénard convection from gravity (Level B; [D08-B69], [D08-B73]). Each facility imposes its own systematic errors: wind-tunnel wall interference and boundary-layer blockage (~1–3%), water-tunnel free-surface effects, shock-tube driver-gas contamination of the test gas, and facility vibration that limits low-speed measurements — the errors that §8.7's uncertainty budget must include (Level B; [D08-B73]).

## 8.7 Measurement uncertainty and calibration

Fluid-mechanics measurements carry four error classes (Level B; [D08-B73], cross-ref D04/D41): **systematic errors** — calibration offsets, temperature sensitivity, installation effects, facility interference — which bias results consistently and are reduced only by calibration against standards; **random errors** — turbulence-induced fluctuations, electronic noise, vibration — which average down as 1/√N but set the minimum detectable signal; **model errors** — the difference between the measured quantity and the quantity of interest (a Pitot measures total pressure at a point, not the velocity field; a hot-wire measures an integral over its sensing length) — which no amount of averaging removes; and **interpretation errors** — applying an incompressible formula to compressible flow, or a laminar correlation to transitional flow — which are conceptual, not instrumental. Calibration chains run from primary standards (deadweight testers for pressure, laser frequency standards for LDV) through transfer standards to field instruments; the discipline's best practices — redundant measurement, intercomparison between techniques (PIV vs. LDV vs. hot-wire on the same flow), and benchmark cases (§8.8) — exist precisely because no single instrument is trustworthy alone (Level A metrological principle; Level B practice; [D08-B73]).

## 8.8 Benchmark experiments and validation data

The modern validation infrastructure consists of curated experimental databases against which CFD and theoretical models are tested. **ERCOFTAC** [D08-B84] maintains the most widely used database of high-quality turbulent-flow measurements — the backward-facing step, the periodic hill, the axisymmetric transonic bump — with documented uncertainty budgets; **QNET-CFD** [D08-B85] provides an overlapping set of validation cases; and **DNS databases** (direct numerical simulation results at Re up to ~10⁴–10⁵, computed with spectral or high-order methods) provide effectively exact reference solutions for the Navier–Stokes equations at moderate Reynolds numbers, serving as the ground truth against which RANS and LES models are validated (Level B; [D08-B84], [D08-B85], [D08-B66]). The **Q-Net/ERCOFTAC workshop series** has established community standards for what constitutes an acceptable validation: the computational result must be compared against experiment with stated uncertainty, not against an idealized curve; and the experiment itself must be documented with facility, instrumentation, and calibration details sufficient for reproduction (Level B community standard; [D08-B84], [D08-B85]).

The deeper function of benchmark data is epistemological: they are the discipline's defense against the failure mode where a model is "validated" against data it was tuned to reproduce. The strongest validations come from *predictive* comparisons — a model developed on one flow tested on a different geometry or Reynolds number — and from *multi-fidelity* comparisons where experiment, DNS, and RANS are all run on the same case and their differences mapped onto physical mechanisms rather than numerical artifacts (Level B methodology; [D08-B84], [D08-B66], [D08-B51]).

**Continuity note.** Part 8 completes the empirical foundation of the treatise: Part 7's phenomena are now grounded in the experiments that established them — Torricelli's barometer for pressure, Couette's apparatus for viscosity, Reynolds's dye for transition, Prandtl's wind-tunnel measurements for boundary layers — and the modern instrumentation (§8.2–8.5) and facilities (§8.6) that extend these measurements to the regimes where the phenomena of §7.11–7.17 occur. Part 9 will now turn outward from the laboratory to the applications that motivate the entire discipline.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          8 (§§8.1–8.8) complete; Part 7 Part C (§§7.11–7.17) complete
CURRENT CHAPTER:       Part 7 Part C + Part 8 — Physical Phenomena & Mechanisms;
                       Experimental Foundations & Measurement
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16; Part 5 §§5.1–5.14; Part 6 §§6.1–6.14;
                       Part 7 §§7.1–7.17 (COMPLETE); Part 8 §§8.1–8.8 (COMPLETE)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,500 this installment; cumulative value verified by
                       wc -w and stored in 00_metadata.json
SOURCES CONSULTED:     [D08-B2] Torricelli 1644; [D08-B3] Pascal 1663;
                       [D08-B4] Bernoulli 1738; [D08-B10] Laplace;
                       [D08-B22] Reynolds 1883; [D08-B34] Lighthill 1952;
                       [D08-B37] Taub 1948; [D08-B40] Batchelor 1967;
                       [D08-B41] Landau–Lifshitz 1987; [D08-B42]
                       Schlichting–Gersten 2000; [D08-B44] Kundu–Cohen 2001;
                       [D08-B51] Davidson 2015; [D08-B52] Anderson 2003;
                       [D08-B53] Anderson 2016; [D08-B54] Liepmann–Roshko 1957;
                       [D08-B55] Darrigol 2005; [D08-B60] Pedlosky 1987;
                       [D08-B61] Vallis 2017; [D08-B62] de Gennes 2004;
                       [D08-B63] Rezzolla–Zanotti 2013; [D08-B64]
                       Lichnerowicz 1967; [D08-B65] Boyd–Sanderson 2003;
                       [D08-B66] Ferziger–Perić 2012; [D08-B69] Van Dyke 1982;
                       [D08-B70] Merzkirch 1987; [D08-B71] Raffel PIV 2018;
                       [D08-B72] Bruus 2008; [D08-B73] Smits 2000;
                       [D08-B75] Bejan 2004; [D08-B79] Saad 1985;
                       [D08-B80] Whitham 1974; [D08-B83] CODATA 2022;
                       [D08-B84] ERCOFTAC; [D08-B85] QNET-CFD;
                       [D08-B87] IERS 2010; [D08-B93] Jurin 1718;
                       [D08-B95] Young 1805; [D08-B96] Rankine 1870;
                       [D08-B100] Hugoniot 1887–89; [D08-B101] de Laval 1889;
                       [D08-B102] Couette 1890; [D08-B103] Bénard 1900;
                       [D08-B104] Prandtl 1907; [D08-B105] Meyer 1908;
                       [D08-B110] King 1914; [D08-B113] Rossby 1940;
                       [D08-B114] Charney 1948
EQUATIONS DOCUMENTED:  speed of sound a² = γp/ρ; Mach number M = u/a;
                       Rankine–Hugoniot jump conditions (normal shock);
                       area–Mach relation A/A*; choked mass flux ṁ/A*;
                       shock-polar relations; Prandtl–Meyer function ν(M);
                       maximum turning angle ν_max ≈ 130.45°; Coriolis
                       parameter f = 2Ω sin φ; Rossby number Ro = U/(fL);
                       geostrophic balance fk̂×u = −∇p/ρ; Ekman depth
                       δ_E = √(2ν/f); capillary length ℓ_c = √(σ/ρg);
                       Young–Laplace Δp = σ(1/R₁ + 1/R₂); Young's equation;
                       capillary–gravity dispersion ω² = gk tanh(kh) +
                       (σ/ρ)k³ tanh(kh); Jurin's law h = 2σ cos θ/(ρgr);
                       cavitation number σ_c; Rayleigh collapse time;
                       Womersley number α = R√(ωρ/μ); Taub adiabat;
                       relativistic shock jump conditions; Alfvén speed
                       v_A = B/√(μ₀ρ); ideal-MHD induction equation;
                       Pitot relation p₀ = p + ½ρU²
IMPORTANT CONCEPTS ESTABLISHED: compressibility as finite propagation speed
                       and shock formation; choking as maximum mass flux;
                       Rankine–Hugoniot conditions as integral conservation
                       across discontinuities; Prandtl–Meyer expansion as
                       isentropic turning; shock–boundary-layer interaction;
                       Coriolis force and Rossby number as rotation's
                       organizing parameter; geostrophic balance and potential
                       vorticity; Ekman layer and upwelling; Rossby waves as
                       β-effect restoring; tides as Laplace's problem;
                       capillary length as surface-tension/gravity crossover;
                       capillary waves as σ-dominated dispersion; contact-line
                       paradox and Marangoni convection; cavitation inception
                       and collapse damage; Womersley number for pulsatile
                       bioflow; Taub adiabat and relativistic shocks; frozen-in
                       flux and Alfvén waves; experimental canon (Torricelli
                       → Reynolds); pressure/velocity/visualization
                       measurement hierarchy; uncertainty classes
                       (systematic/random/model/interpretation); benchmark
                       validation methodology
CROSS-REFERENCES CREATED: D04 (dimensionless numbers, uncertainty), D06
                       (thermodynamics of shocks and sound), D07 (statistical
                       mechanics of transport), D09 (continuum mechanics),
                       D10 (acoustics — sound as compressible limit),
                       D16/D17 (relativity — relativistic hydrodynamics),
                       D29 (superfluid hydrodynamics), D31–D35 (astrophysical
                       fluid flows), D36 (plasma physics — MHD detail),
                       D37 (geophysical applications), D38 (biomedical flows),
                       D41 (metrology — calibration chains), D42 (CFD
                       validation), D49/D50 (pattern formation, chaos)
UNRESOLVED RESEARCH QUESTIONS: shock-layer structure at M > 5 (real-gas,
                       dissociation, ionization); shock–boundary-layer
                       interaction prediction (§7.11.4); contact-line
                       continuum description (§7.13.2); cavitation inception
                       reproducibility (§7.14.1); relativistic shock
                       structure at extreme Lorentz factors (§7.16);
                       dynamo action and MHD stability (§7.17); transition
                       prediction remains open from Inst-07
KNOWN ERRORS REQUIRING REVIEW: Carried forward unchanged: Hiemenz 1911 /
                       Homann 1936 stagnation-flow solutions and Arnold
                       stability theorem remain uncited (Part-15 gap-fill
                       candidates). All citations in this installment use
                       verified plan/BIBLIOGRAPHY.md keys; no new uncited
                       attributions introduced. Inst-02 §2.17 errata remain
                       applied.
EXACT NEXT GENERATION TASK: Write PHYS-D08-Inst-09.md covering Parts 9–15:
                       Part 9 Applications (§§9.1–9.10: aerodynamics,
                       hydraulics, marine, energy, environmental, biomedical,
                       microfluidics, meteorology, astrophysics, sports);
                       Part 10 Advanced Topics (§§10.1–10.12: non-Newtonian,
                       multiphase, transonic/hypersonic, turbulence advanced,
                       vortex dynamics, flow control, aeroacoustics, MHD,
                       relativistic hydro, interfacial advanced, quantum
                       fluids, data-driven modeling); Part 11 Comparative
                       Analysis (§§11.1–11.10); Part 12 Open Problems
                       (§§12.1–12.10); Part 13 Reference Archive (§§13.1–13.10);
                       Part 14 Critical Synthesis (§§14.1–14.6); Part 15
                       Research Bibliography (§§15.1–15.6). Confirm boundary
                       against TOC_AND_ALLOCATION.md (Inst-09 = Parts 9–15,
                       ~8,000 words). After Inst-09 lands, update
                       00_metadata.json status to COMPLETE pending audit
                       (S4).
```
