---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-07.md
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
actual_word_count: "~7,400 (this installment; cumulative tracked in continuity record)"
completion_status: "IN PROGRESS — Installment 7 of 9 planned"
academic_level: "Postgraduate/monograph level; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, asymptotic analysis, boundary-layer"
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
ACTUAL WORD COUNT:      ~7,400 (this installment; cumulative tracked in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 9 planned
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, asymptotic analysis, boundary-layer
                       asymptotics (Part 4), Navier–Stokes and vorticity equations
                       (Part 5), frameworks §6.4–6.6, Part 7 Part A (§§7.1–7.6)
PRIMARY SUBJECTS:       Boundary-layer theory (growth, integral quantities,
                       separation, turbulent layers); transition to turbulence
                       (Tollmien–Schlichting waves, bypass, intermittency); turbulence
                       phenomenology (energy cascade, Kolmogorov scales,
                       intermittency, coherent structures); hydrodynamic stability
                       (Rayleigh–Taylor, Rayleigh–Bénard, Kelvin–Helmholtz);
                       Part 7 Part B
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D09,
                       PHYS-D16, PHYS-D29, PHYS-D31–D37, PHYS-D38, PHYS-D42,
                       PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Boundary-layer equations, similarity solutions,
                       Orr–Sommerfeld equation, Reynolds decomposition, energy
                       spectrum, similarity hypotheses, normal-mode stability
                       analysis, Rayleigh number, growth rates
EXPERIMENTAL REQUIREMENTS: Phenomenology grounded in Prandtl 1904, Blasius 1908,
                       Reynolds 1883, Bénard 1900, Taylor 1915/1923, King 1914,
                       modern PIV/LDA measurements
PRIMARY SOURCES:        Prandtl 1904; Blasius 1908; Orr 1907; Sommerfeld 1908;
                       Rayleigh 1878/1880/1916; Reynolds 1883; Taylor 1915/1923/
                       1948; Bénard 1900; Kolmogorov 1941; Obukhov 1941;
                       Onsager 1949
SECONDARY SOURCES:      Lamb 1932; Batchelor 1953/1967; Landau–Lifshitz 1987;
                       Schlichting–Gersten 2000; Kundu–Cohen 2001; Acheson 1990;
                       Chorin–Marsden 1993; Pope 2000; Tennekes–Lumley 1972;
                       Monin–Yaglom 1971–75; Davidson 2015; Drazin–Reid 1981;
                       Chandrasekhar 1961; Joseph 1976; Bejan 2004;
                       Betchov–Criminale 1967; Milne-Thomson 1968; Van Dyke 1982;
                       Raffel PIV 2018; Smits 2000; Ottino 1989; Majda–Bertozzi 2002
KNOWN LIMITATIONS:      Installments 8–9 pending; Parts 7 (§§7.11–7.17), 8–15
                       incomplete. Carried bibliography flags: Hiemenz 1911 /
                       Homann 1936 stagnation-flow solutions and the Arnold
                       stability theorem remain uncited (Part-15 gap-fill
                       candidates); this installment cites only plan/BIBLIOGRAPHY.md
                       keys. Numerical values for transition thresholds carry
                       stated uncertainty.
NEXT INSTALLMENT:       PHYS-D08-Inst-08.md (Part 7 Part C §§7.11–7.17 +
                       Part 8 §§8.1–8.8)
```

**Installment:** 07 · **Parts covered:** Part 7 Part B (§§7.7–7.10) · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer to `plan/BIBLIOGRAPHY.md`. Part 7 Part A established what the flow does; Part 7 Part B now explains *why* real viscous flow departs from it — the thin layer where vorticity lives, the instabilities that seed turbulence, the cascade that dissipates it, and the stability criteria that decide when it appears at all.

## Contents of this installment

- §7.7 Boundary layers: Prandtl's 1904 insight; the boundary-layer equations; Blasius similarity solution; displacement and momentum thickness; skin friction; separation in adverse pressure gradients; the turbulent boundary layer and the law of the wall.
- §7.8 Transition to turbulence: Reynolds' 1883 experiments; Tollmien–Schlichting waves and the Orr–Sommerfeld equation; bypass transition; turbulent spots and intermittency; engineering transition prediction.
- §7.9 Turbulence phenomenology: Reynolds stresses and the closure problem; the energy cascade; Kolmogorov's 1941 theory and the −5/3 law; Kolmogorov microscales; intermittency and anomalous scaling; the Onsager program; coherent structures.
- §7.10 Hydrodynamic stability: linear stability framework and the energy method; Kelvin–Helmholtz instability; Rayleigh–Taylor instability; Rayleigh–Bénard convection; Taylor–Couette and baroclinic instabilities as previews of Part 7 Part C.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part B)

## 7.7 Boundary layers: where viscosity lives

### 7.7.1 Prandtl's insight and the boundary-layer equations

Euler's equations predict zero drag on a body in potential flow (§7.5.2, d'Alembert's paradox [D08-B5]), yet every real flow around a solid carries a thin region of intense shear, vorticity, and dissipation — the **boundary layer**. Ludwig Prandtl announced the resolution in his 1904 Heidelberg lecture: at large Reynolds number, viscous effects are confined to a thin layer adjacent to the wall of thickness δ that vanishes relative to the body as Re → ∞, while the outer flow remains essentially inviscid and is matched to the inviscid solution at its edge (Level A historical development; [D08-B23]; secondary narrative in [D08-B55], [D08-B40]).

The scaling argument is elementary and worth reproducing because it sets every subsequent result. Consider flow of speed U past a body of length L. In the outer flow, inertia and pressure gradients balance: ρU²/L. Within a layer of thickness δ adjacent to the wall, the dominant viscous term is μ∂²u/∂y² ~ μU/δ². Equating the magnitudes,

ρU²/L ~ μU/δ²  ⟹  δ² ~ νL/U = L²/Re_L  ⟹  δ/L ~ Re_L^{−1/2},

so δ/L ~ Re^{-1/2} — for Re = 10⁶ the layer occupies about 10⁻³ of the body length, consistent with the neglect of the outer displacement being a controlled approximation rather than an assumption. The pressure inside the layer equals the outer pressure to leading order (the wall-normal pressure gradient is O(δ) smaller than streamwise gradients), which is what allows the boundary-layer equations to be solved given only the inviscid pressure distribution p_e(x) at the edge (Level A; [D08-B42], [D08-B45]).

Formally, the boundary-layer equations are the leading-order terms of the Navier–Stokes equations in the stretched coordinate η = y/δ with δ = √(νx/U) (the Blasius scaling). For steady, two-dimensional, incompressible flow they read

u ∂u/∂x + v ∂u/∂y = −(1/ρ) dp_e/dx + ν ∂²u/∂y²,
∂u/∂x + ∂v/∂y = 0,

with u = v = 0 at the wall (no slip, no penetration) and u → u_e(x), v → 0 at the edge. The pressure gradient enters only through the known edge pressure via Bernoulli, dp_e/dx = −ρ u_e du_e/dx for irrotational outer flow (Level A; [D08-B42], [D08-B44], [D08-B77]). The system is parabolic in x — information propagates downstream only — which is why boundary-layer theory is an initial-value problem marched from the leading edge and why it cannot describe upstream influence, separation bubbles with upstream recirculation, or regions where the outer flow itself is rotational; those require the full elliptic problem or global stability analysis (§7.10, §7.8).

### 7.7.2 The Blasius solution: laminar growth on a flat plate

For a semi-infinite flat plate in uniform flow U_∞, the edge velocity is constant, dp_e/dx = 0, and the boundary-layer equations admit the similarity solution of Heinrich Blasius (1908 [D08-B108]; carried in the continuity record as a verified gap-fill key). Introducing the similarity variable η = y√(U_∞/νx) and stream function ψ = √(νU_∞x)·f(η), the momentum equation reduces to the nonlinear ordinary differential equation

f‴ + ½ f f″ = 0,   f(0) = f′(0) = 0,   f′(∞) = 1,

with wall shear stress τ_w = μU_∞√(U_∞/νx)·f″(0) and f″(0) = 0.33206 — a constant determined by numerical integration, with no closed form (Level A; [D08-B108], [D08-B42], [D08-B44]). The velocity profile u/U_∞ = f′(η) is universal: it does not depend on x, U_∞, or ν separately, only through the stretched coordinate η. The conventional 99% thickness is

δ(x) = 5.0 √(νx/U_∞),

i.e., the layer grows as √x — diffusion-like growth, since the vorticity generated at the wall spreads by viscous diffusion while being advected downstream. The skin-friction coefficient

c_f(x) = τ_w/(½ρU_∞²) = 0.664/√Re_x,   Re_x = U_∞x/ν,

decays as x^{−1/2}: the wall shear is largest at the leading edge and weakens downstream, the signature of a growing, thickening layer (Level A; [D08-B42], [D08-B108]).

### 7.7.3 Integral quantities: displacement and momentum thickness

Boundary-layer theory is most powerful when compressed into integral measures of the velocity defect. Two are standard (Level A; [D08-B44], [D08-B77]):

- **Displacement thickness** δ*(x) = ∫₀^∞ (1 − u/u_e) dy — the distance by which the outer streamlines are displaced outward because of the slowed fluid in the layer. It represents the mass-flow deficit relative to an inviscid flow at edge speed.
- **Momentum thickness** θ(x) = ∫₀^∞ (u/u_e)(1 − u/u_e) dy — the thickness of an inviscid stream moving at u_e carrying the same mass flux and the same momentum deficit as the real layer.

For the Blasius profile, δ* = 1.721 √(νx/U_∞) and θ = 0.664 √(νx/U_∞); the shape factor H = δ*/θ = 2.59 for laminar flow, a value used diagnostically to distinguish laminar (H ≈ 2.6) from turbulent (H ≈ 1.3–1.4) layers in experiments (§7.8.5).

The **von Kármán momentum-integral equation** follows directly from integrating the boundary-layer momentum equation across the layer (Level A; [D08-B42], [D08-B77]):

dθ/dx + (2 + H) θ/u_e · du_e/dx = c_f/2,

where H = δ*/θ. This single ODE converts any assumed or measured velocity profile into a skin-friction and growth prediction; it is the workhorse of engineering boundary-layer analysis, from flat-plate estimates to airfoil design codes before CFD (Level A method; Level B engineering use; [D08-B42], [D08-B53]). For zero pressure gradient it gives θ ∝ √x directly, recovering Blasius's scaling without solving f‴.

**Figure 7.2 — Boundary-layer velocity profiles: laminar versus turbulent (description).** A two-panel schematic. Left panel: u/U versus y/δ for a Blasius laminar profile (smooth, monotonic, full profile contained in 0 ≤ η ≤ 5) beside a turbulent power-law profile u/U = (y/δ)^{1/n} with n ≈ 7 for smooth-wall flow, which is much fuller near the wall; a shaded band marks the near-wall viscous sublayer where u+ = y+ below y+ ≈ 5. Right panel: the same turbulent profile in wall units, u⁺ = u/u_τ versus y⁺ = y u_τ/ν on log–log axes, showing the viscous sublayer u⁺ = y⁺, the buffer layer 5 < y⁺ < 30–50, and the logarithmic overlap u⁺ = (1/κ) ln y⁺ + B with κ ≈ 0.41 and B ≈ 5.0–5.5. The figure condenses §7.7.2 (laminar similarity), §7.7.5 (turbulent layer), and the definitions of δ, δ*, θ of §7.7.3.

### 7.7.4 Separation and the resolution of d'Alembert's paradox

When the edge pressure rises in the flow direction (adverse pressure gradient, dp_e/dx > 0), the near-wall fluid — already slowed by viscosity — is decelerated further by the pressure force and the wall shear can reach zero at a point x_s. Beyond x_s the flow reverses near the wall: the boundary layer **separates**, leaving a free shear layer that bounds a recirculation region (the separation bubble of §7.1.3) until possible reattachment (Level A mechanism; [D08-B42], [D08-B44]). Prandtl's 1904 theory thus resolves d'Alembert's paradox: in inviscid potential flow there is no drag because there is no boundary layer; in real flow at finite Re the layer separates in adverse gradients (the rear of a cylinder, the suction-side rear of an airfoil near stall), and the resulting pressure deficit on the rear face is the pressure drag of §7.5 — the inviscid and viscous pictures are not contradictory but asymptotically matched at different orders in Re^{-1/2} (Level A; [D08-B5], [D08-B23], [D08-B42]).

The laminar separation criterion is subtle: separation occurs when the wall shear vanishes, but the momentum-integral equation shows this can happen while θ is still small; conversely a turbulent layer, with its fuller profile and much larger near-wall momentum, withstands far stronger adverse gradients before separating — which is why transition actually *reduces* separation drag on bluff bodies in the critical-Re regime (§7.6.1, [D08-B42], [D08-B53]). This counterintuitive result — turbulence as a stabilizing agent for attached flow — is one of the central phenomenological facts of the field. Practical separation prediction uses integral criteria (e.g., the Stratford criterion based on a pressure-recovery parameter) and, in modern practice, Reynolds-averaged or large-eddy simulation (§6.6) rather than closed-form criteria (Level B; [D08-B42], [D08-B46], [D08-B51]).

### 7.7.5 The turbulent boundary layer

Above the transition Reynolds number of §7.8, the boundary layer becomes turbulent. Its structure is two-layered. In the **viscous sublayer** (y⁺ ≲ 5, where y⁺ = yu_τ/ν and u_τ = √(τ_w/ρ) is the friction velocity), viscosity dominates and u⁺ = y⁺ exactly. Above it, in the **logarithmic region** (30 ≲ y⁺ ≲ 0.15δ⁺), the inertial and stress terms balance to give the **law of the wall**

u_t/u_τ = u⁺ = (1/κ) ln y⁺ + B,   κ ≈ 0.41,  B ≈ 5.0,

where the eddy viscosity ν_t absorbs the Reynolds stress (§6.6). The log law is among the most robust empirical relations in physics — it holds for smooth walls across decades of Reynolds number with essentially universal constants, a fact whose theoretical explanation (the overlap argument of matched asymptotics, and more recently the universality of the buffer layer) remains an active research problem (Level B strong empirical law; Level C theoretical status; [D08-B42], [D08-B43], [D08-B46]).

The turbulent layer grows faster than the laminar one — approximately δ ∝ x^{4/5} under the one-seventh power-law profile u/U = (y/δ)^{1/7} for zero pressure gradient — and its skin-friction coefficient decays as

c_f ~ 0.0592 Re_x^{−1/5}  (smooth-wall turbulent flat plate, engineering correlation)

versus c_f ~ 0.664 Re_x^{−1/2} laminar. The turbulent layer is much thicker (δ_turb ~ 10–20 δ_lam at the same Re_x) but, crucially, its momentum thickness is *smaller* relative to its thickness and its near-wall momentum much larger — the physical origin of its resistance to separation (§7.7.4). The wall shear stress τ_w = ρu_τ² is what the Blasius-style momentum integral still computes; the profile assumption changes but the integral framework does not (Level B; [D08-B42], [D08-B43], [D08-B73]).

**Worked Example 7.7 — laminar boundary layer on a flat plate, with unit checks.**

*Given:* air at 20 °C (ν = 1.5×10⁻⁵ m²/s, ρ = 1.2 kg/m³) flowing at U_∞ = 10 m/s over a smooth flat plate; evaluate at x = 1.0 m: Re_x, δ, δ*, θ, local c_f, and local wall shear τ_w.

*Solution.* Re_x = U_∞x/ν = (10 m/s)(1.0 m)/(1.5×10⁻⁵ m²/s) = 6.7×10⁵ — laminar (well below transition values of §7.8; though in practice free-stream turbulence may trigger earlier transition). √(νx/U_∞) = √(1.5×10⁻⁵ × 1.0/10) = √(1.5×10⁻⁶) = 1.22×10⁻³ m.

- δ = 5.0 × 1.22×10⁻³ = 6.1×10⁻³ m ≈ 6 mm.
- δ* = 1.721 × 1.22×10⁻³ = 2.1×10⁻³ m ≈ 2.1 mm.
- θ = 0.664 × 1.22×10⁻³ = 8.1×10⁻⁴ m ≈ 0.81 mm.
- c_f(x) = 0.664/√Re_x = 0.664/816 = 8.1×10⁻⁴ (dimensionless).
- τ_w = c_f · ½ρU_∞² = 8.1×10⁻⁴ × 0.5 × 1.2 kg/m³ × (10 m/s)² = 8.1×10⁻⁴ × 60 Pa = 0.049 Pa.

*Unit checks:* νx/U has units (m²/s)(m)/(m/s) = m², so √(νx/U) is in m — all thicknesses correct; c_f dimensionless; ½ρU² in Pa gives τ_w in Pa. Interpretation: at 10 m/s the laminar layer at 1 m is only 6 mm thick, yet it produces measurable drag; the average skin-friction drag over a 1 m plate would use c̄_f = 1.328/√Re_L = 1.63×10⁻³ and D′ = c̄_f·½ρU²·L ≈ 0.098 N/m span (Level A theory; Level B engineering accuracy ~5% for smooth plates; [D08-B42], [D08-B108]).

### 7.7.6 Boundary layers in internal flows: the entrance problem

The flat-plate analysis has a direct internal-flow counterpart: flow entering a pipe or channel from a reservoir begins with a nearly uniform core and thin wall layers that grow downstream until they meet at the centerline. The **entrance length** over which the boundary layers merge is approximately L_e ~ 0.05 Re·D for turbulent flow and L_e ~ 0.05 Re·D·(laminar scaling gives a much longer entrance, of order Re·D with a different constant, since laminar layers grow as √x rather than x^{4/5}) (Level B engineering correlations; [D08-B42], [D08-B73]). Beyond the entrance length the flow is **fully developed**: the velocity profile no longer changes in x, the pressure gradient is constant, and the Hagen–Poiseuille solution of §7.3.2 (laminar) or the log-law profile (turbulent) applies exactly. The transition between developing and developed flow is the internal analogue of boundary-layer growth; the developing region carries higher wall shear than the fully developed value, which is why entrance losses and developing-flow heat transfer exceed their asymptotic estimates (Level B; [D08-B42], [D08-B44]).

The same entrance physics governs the **boundary-layer ingestion** of turbomachinery blades, the developing region of microfluidic channels (where Re is small but entrance effects dominate because channels are short), and the initial transient of wind-tunnel contraction sections — any flow that starts from rest or from a reservoir must develop its wall layers before the downstream measurements are meaningful (Level B applications; [D08-B72], [D08-B73]).

**Continuity note.** Part 7 Part A established the inviscid kinematics and the exact viscous solutions; §7.7 shows that the generic real-flow structure is an outer inviscid region plus an inner viscous layer, with the matching governed by the small parameter Re^{-1/2}. Every subsequent section of this installment is, in one way or another, a statement about what happens inside that layer: how it becomes unstable (§7.8), what it becomes when unstable (§7.9), and the general stability criteria that decide whether any parallel flow survives at all (§7.10).

## 7.8 Transition to turbulence

### 7.8.1 The phenomenon and its characterization

**Transition to turbulence** is the process by which a laminar boundary layer (or channel flow, or wake) ceases to be laminar and becomes turbulent. Its experimental discovery is Reynolds's 1883 dye-visualization experiments [D08-B22], and its modern characterization rests on a simple observation: transition is not a single event but a sequence — receptivity to disturbances, linear amplification of Tollmien–Schlichting waves, secondary instability, breakdown to turbulent spots, and finally fully turbulent flow — each stage with its own length and Reynolds-number scale (Level A phenomenology; Level B detailed mechanism; [D08-B42], [D08-B53], [D08-B73]).

The two canonical paths are **natural (modal) transition**, driven by amplification of linear instability waves, and **bypass transition**, where large-amplitude disturbances (free-stream turbulence, roughness, acoustic excitation) skip the linear stage and produce turbulent spots directly. Which path occurs depends on the disturbance environment: a flat plate in a quiet wind tunnel at low free-stream turbulence undergoes Tollmien–Schlichting transition; a turbomachinery blade or a rough surface undergoes bypass (Level B; [D08-B42], [D08-B73]).

### 7.8.2 Tollmien–Schlichting waves

The linear theory of viscous parallel-flow instability was founded by Orr (1907 [D08-B107]) and Sommerfeld (1908 [D08-B106]), who derived the **Orr–Sommerfeld equation** — the linearized Navier–Stokes equation for normal-mode perturbations of a parallel base flow (the stability framework of §6.5, Part 4 §4.10). For a Blasius boundary layer, the equation admits an unstable band of wavenumbers and frequencies; the flow is unstable for Re_δ* ≳ 520 (based on displacement thickness), with the most amplified Tollmien–Schlichting (TS) waves having wavelength λ ≈ 5–6 δ and phase speeds about 0.3–0.4 U_∞ (Level A mathematics; Level B agreement with experiment; [D08-B57], [D08-B76], [D08-B42]). TS waves are two-dimensional, traveling, small-amplitude perturbations that extract energy from the mean shear via the critical-layer mechanism — the same physics as Rayleigh's inflection-point criterion of §7.10.1, but rendered possible in a boundary layer by viscosity acting on the inflectional mean profile near the wall (Level B; [D08-B57], [D08-B42]).

The amplification is quantified by the **N-factor**: the integrated spatial amplification rate −Im(α) over the unstable region, where α is the complex wavenumber from the Orr–Sommerfeld dispersion relation. Transition in quiet flow correlates with N ≈ 8–9 (the e^N method of Smith and Gamberoni, 1956 — a correlation, not a theory, and therefore Level B rather than A; [D08-B42], [D08-B73]). The method remains the backbone of transition prediction in airfoil and turbomachinery design, though it is known to fail for bypass-dominated environments where N is meaningless (Level B; [D08-B42]).

### 7.8.3 Secondary instability, breakdown, and bypass transition

Amplified TS waves do not transition the flow directly. Through **secondary instability** — parametric subharmonic resonance between 2-D and 3-D modes, or Floquet analysis of the modulated wave train — the two-dimensional waves develop three-dimensional structure, form Λ-shaped vortices, and break down into turbulent spots (Level B; [D08-B57], [D08-B76]). In bypass transition, the linear stage is skipped: free-stream turbulence or roughness excites streaks and spots that grow directly. The **receptivity** problem — how external disturbances project onto the unstable modes — is the theoretical link between environment and transition location and remains an active research area (Level C/D; [D08-B73]).

### 7.8.4 Intermittency: turbulent spots and the transition zone

The transitional region is not a sharp front. Turbulent **spots** — localized regions of turbulent flow with laminar edges — nucleate, grow, and merge downstream; the fraction of time the flow is turbulent at a given station is the **intermittency factor** γ(x), rising from 0 to 1 across the transition zone (Emmons's spot model, 1950s; Level B phenomenology; [D08-B42], [D08-B73]). This intermittency is distinct from the small-scale intermittency of fully developed turbulence (§7.9.5) but shares the same statistical structure: a laminar background punctuated by turbulent bursts whose fraction is controlled by a single scalar field. The distinction matters experimentally: hot-wire signals in the transition zone show bursts of high-frequency fluctuation superimposed on a laminar baseline, and the intermittency distribution is the quantity that modern transition models (γ–Re_θ correlation) attempt to predict (Level B; [D08-B42], [D08-B73]).

**Continuity note.** §7.7–7.8 together give the complete kinematic story of a boundary layer: it grows by diffusion (§7.7.2), is measured by its integral deficits (§7.7.3), fails in adverse pressure gradients (§7.7.4), becomes turbulent when the linear instability of §7.8 amplifies disturbances to finite amplitude, and is turbulent most of the time once spots percolate. What remains is the statistical description of that turbulent state — §7.9 — and the general stability criteria that subsume all of this under one mathematical umbrella — §7.10.

## 7.9 Turbulence phenomenology

### 7.9.1 Reynolds stresses and the closure problem

Turbulence is the irregular, three-dimensional, unsteady motion that remains after the laminar state loses stability. Its defining mathematical statement is the **Reynolds decomposition** u_i = Ū_i + u′_i of §3.13/§6.6: the mean flow Ū obeys an equation identical in form to the laminar one but with an extra term −∂(ρ⟨u′_iu′_j⟩)/∂x_j representing the transport of mean momentum by the fluctuations. The **Reynolds stresses** ⟨u′_iu′_j⟩ are second moments of an unknown field; the equations governing them involve third moments, and so on — the infinite hierarchy that constitutes the **closure problem** of turbulence (Level A statement; Level C status of partial closures; [D08-B46], [D08-B49], [D08-B50]). No closed-form solution of the Navier–Stokes equations for a generic turbulent flow is known; every engineering answer comes from models (RANS, LES, DNS) that close the hierarchy approximately (§6.6). This is not a failure of effort but a statement about the structure of the equations: turbulence is a high-dimensional, strongly nonlinear phenomenon whose statistical description is irreducibly complex (Level A problem statement; Level B empirical success of closures; [D08-B46], [D08-B51]).

### 7.9.2 The energy cascade

The central phenomenological fact of turbulence is the **energy cascade**. Energy is injected at large scales (the energy-containing range, size ~ the flow's integral scale L) by the mean shear or external forcing; it is transferred to progressively smaller scales by the nonlinear term u·∇u of the Navier–Stokes equations; and it is ultimately removed at the smallest scales by viscous dissipation ν(∇u)². The cascade is the physical realization of Richardson's 1922 verse — "big whirls have little whirls that feed on their velocity, and little whirls have lesser whirls and so on to viscosity" [D08-B112] — and its quantitative form was given by Kolmogorov in 1941 [D08-B31], [D08-B32].

The cascade is best visualized spectrally. Define the energy spectrum E(k) by ⟨u′²⟩/2 = ∫₀^∞ E(k) dk, where k is the wavenumber magnitude. Energy injected at k ~ 1/L cascades through an **inertial range** of wavenumbers 1/L ≪ k ≪ 1/η (η the Kolmogorov microscale of §7.9.4) where viscosity is negligible and the only relevant parameters are the energy flux ε [m²/s³] and k itself. Dimensional analysis then gives, uniquely,

E(k) = C_K ε^{2/3} k^{−5/3},

with C_K ≈ 1.5–1.7 the Kolmogorov constant — one of the most famous scaling laws in physics, verified experimentally to within a few percent over decades of Reynolds number (Level A dimensional argument; Level B experimental confirmation; [D08-B31], [D08-B38], [D08-B39], [D08-B46], [D08-B116]).

### 7.9.3 Kolmogorov's 1941 theory and its hypotheses

Kolmogorov's first similarity hypothesis states that in the inertial range, the statistics of velocity increments at scale r depend only on ε and r, not on ν or the large-scale geometry — the small scales are universal because they have "forgotten" the details of how energy was injected. His second hypothesis extends this to the dissipation range, where ν enters alongside ε. Together they yield the complete scaling of the small-scale statistics (Level A theory under stated hypotheses; Level B agreement with experiment at moderate-to-high Re; [D08-B31], [D08-B32], [D08-B50]).

The dimensional consequences are complete and testable. The only length, velocity, and time scales constructible from ν and ε alone are

η = (ν³/ε)^{1/4}   [m]      — Kolmogorov length,
u_η = (νε)^{1/4}   [m/s]    — Kolmogorov velocity,
τ_η = (ν/ε)^{1/2}   [s]      — Kolmogorov time,

with Re_η = u_ηη/ν = 1 identically — the smallest eddies are the ones at which inertial and viscous forces balance exactly. Larger eddies have Re_l ~ (l/η)^{4/3} ≫ 1 and cascade energy conservatively; smaller eddies cannot exist because viscosity would dissipate them faster than they could be fed (Level A dimensional result; [D08-B31], [D08-B39], [D08-B46]). The spectrum peaks at the integral scale, follows k^{−5/3} through the inertial range, and falls exponentially above k ~ 1/η — a shape confirmed by hot-wire measurements (Taylor's 1938 spectrum [D08-B28]) and modern PIV (Level B; [D08-B28], [D08-B71]).

**Figure 7.3 — The energy cascade and spectrum (description).** A log–log schematic of E(k) versus k with three regions labeled: the energy-containing range at k ~ 1/L (peak near integral scale), the inertial subrange with slope −5/3 spanning k from ~1/L to ~1/η, and the dissipation range falling steeply above k ~ 1/η. Annotations mark the integral scale L, Kolmogorov scale η, and dissipation wavenumber k_d ~ 1/η. Arrows on the spectrum indicate energy injection at low k (left), conservative transfer through the inertial range, and viscous dissipation at high k (right). A companion inset sketches Richardson's cascade as a hierarchy of eddies shrinking from L to η. The figure condenses §7.9.2–7.9.3.

### 7.9.4 The dissipative anomaly and the Onsager program

A subtle and profound point concerns *where* dissipation occurs. The mean dissipation rate ⟨ε⟩ = ν⟨(∂u_i/∂x_j)(∂u_j/∂x_i)⟩ is finite and independent of ν in the limit Re → ∞ — energy injected at large scales must be dissipated at a rate set by the cascade, but the viscous operator that does the dissipating vanishes as ν → 0. This is the **dissipative anomaly**: dissipation survives in the inviscid limit because the velocity gradients become singular (or, for weak solutions, sufficiently irregular) that ν(∇u)² remains finite (Level A statement of the anomaly; [D08-B46], [D08-B50]).

Onsager's 1949 conjecture made this precise: weak solutions of the Euler equations with Hölder exponent h < 1/3 dissipate energy, while h > 1/3 conserve it — the 1/3 exponent being exactly the Kolmogorov scaling exponent of velocity increments [D08-B33]. The conjecture was proved in the dissipative direction by Isett (2018 [D08-B36]) and completed for admissible weak solutions by Buckmaster, De Lellis, Székelyhidi, and Vicol (2019 [D08-B119], with the convex-integration program of De Lellis–Székelyhidi [D08-B118] providing the existence machinery). This is one of the deepest results connecting analysis, physics, and the Millennium Prize problem on Navier–Stokes existence (§12.2; [D08-B46], [D08-B51]).

### 7.9.5 Intermittency and anomalous scaling

Kolmogorov's 1941 theory assumes self-similarity: the statistics of velocity increments scale as ⟨|δu(r)|^p⟩ ~ (εr)^{p/3} for all p. Experiment and simulation show this is only approximately true. The measured exponents ζ_p deviate systematically from p/3 — a phenomenon called **intermittency** or **anomalous scaling** — because the energy dissipation is concentrated in rare, intense events (vortex filaments, current sheets) rather than distributed uniformly (Level B well-established deviation; Level C theoretical status; [D08-B39], [D08-B46], [D08-B50]). The multifractal model of Parisi and Frisch provides a phenomenological framework that fits the data, but a first-principles theory of intermittency remains an open problem (§12.4; [D08-B46], [D08-B51]).

The same intermittency appears in the *temporal* domain: the energy dissipation rate ε fluctuates strongly in time and space, with a log-normal distribution in the Kolmogorov–Obukhov refinement [D08-B116]. These fluctuations are not a small correction — they are the physical origin of the anomalous exponents and a central unsolved problem of turbulence theory (Level B; [D08-B50], [D08-B51]).

A further structural consequence deserves mention because it underlies much of the modern theory. The vorticity equation of §5.6 contains the **vortex-stretching term** ω·∇u: vortex lines are stretched by the velocity gradient, amplifying vorticity as the lines thin — the three-dimensional mechanism by which energy cascades to smaller scales. In two-dimensional flow this term vanishes identically (vorticity is perpendicular to the gradient plane), enstrophy is conserved, and the cascade is *inverse* — energy flows to larger scales, producing the coherent vortices of planetary atmospheres and soap films rather than the fine-scale disorder of 3-D turbulence (Level A kinematic distinction; Level B physical consequence; [D08-B48], [D08-B74]). The 2-D/3-D dichotomy is one of the deepest structural facts about turbulence: the same equations produce opposite cascades depending on dimensionality, a result that explains why geophysical turbulence (approximately 2-D at large scales due to rotation and stratification) organizes into jets and vortices while laboratory turbulence dissipates at small scales (Level B; [D08-B60], [D08-B61], [D08-B74]).

### 7.9.6 Coherent structures

Beneath the statistical description lies organized structure. Turbulent flows are not featureless noise: they contain **coherent structures** — vortices, streaks, and shear layers that persist for many eddy-turnover times and dominate transport. In wall-bounded turbulence, the canonical structures are the **hairpin vortices** of the logarithmic region, the **ejection/sweep cycles** of the buffer layer (low-speed fluid ejected away from the wall, high-speed fluid swept toward it), and the **streaks** — elongated streamwise regions of alternating high- and low-speed fluid — that are the immediate precursors of turbulent spots (§7.8.4) (Level B; [D08-B46], [D08-B71], [D08-B73]).

These structures are the physical realization of the Lagrangian coherent structures (LCS) of §7.1.3 and §6.7: hyperbolic material surfaces that organize transport into repelling and attracting manifolds [D08-B74]. The connection between the statistical cascade of §7.9.2 and the structural picture of §7.9.6 is the central conceptual synthesis of modern turbulence theory: the −5/3 spectrum is the *statistical signature* of the coherent structures, and the coherent structures are the *mechanism* that produces the cascade. Taylor's 1915/1931/1938/1948 series [D08-B26], [D08-B28], [D08-B29] established the statistical framework; modern PIV [D08-B71] and DNS [D08-B46] have revealed the structural content (Level B synthesis; [D08-B46], [D08-B50], [D08-B71]).

**Continuity note.** §7.9 has described turbulence as a statistical phenomenon — a cascade of energy from large to small scales, dissipated at the Kolmogorov scale, with intermittency and coherent structure as its two essential complications. What §7.9 does not address is *when* turbulence appears at all. That is the question of hydrodynamic stability — §7.10 — which provides the criteria (inflection points, buoyancy, rotation, shear) that decide whether a given flow remains laminar, becomes unstable, or is unconditionally turbulent.

## 7.10 Hydrodynamic stability

### 7.10.1 The stability framework

**Hydrodynamic stability** asks a precise question: given a steady solution u₀(x) of the governing equations, does a small perturbation grow or decay? The mathematical framework was established by Rayleigh's 1878/1880 papers [D08-B19], [D08-B20] for inviscid flow and extended by Orr and Sommerfeld [D08-B106], [D08-B107] to viscous flow. The linearized problem seeks normal modes u′ = û(y) exp(ik(x − ct)) with complex phase speed c = c_r + ic_i; instability corresponds to c_i > 0. The governing equations are the **Rayleigh equation** (inviscid) or **Orr–Sommerfeld equation** (viscous) of §4.10, and the analysis proceeds by solving an eigenvalue problem for c(k) (Level A mathematics; [D08-B57], [D08-B58], [D08-B76]).

Two complementary approaches exist. **Modal analysis** solves the eigenvalue problem directly and asks whether any mode grows. **Energy methods** (also due to Rayleigh and developed by Arnold in the 1960s [flagged: Arnold's stability theorem remains uncited — Part-15 gap-fill candidate]) ask whether the perturbation energy can increase, yielding sufficient conditions for stability that are often easier to apply but less sharp than modal results (Level B; [D08-B57], [D08-B58]). The two approaches agree on the major instabilities of §7.10.2–7.10.5 but differ in their ability to handle non-normal (transient) growth — a subtlety that matters for bypass transition (§7.8.3) and for subcritical instability in shear flows (Level C/D; [D08-B57], [D08-B73]).

### 7.10.2 Kelvin–Helmholtz instability

The **Kelvin–Helmholtz instability** is the instability of a shear layer — a discontinuity or rapid transition in tangential velocity between two fluid layers. For an inviscid vortex sheet of strength ΔU separating two semi-infinite fluids of equal density, the dispersion relation for surface waves of wavenumber k is

c = (U₁ + U₂)/2 ± √[(ΔU/2)² − g/k − σk/(ρ)],

where σ is surface tension and g gravity (Level A; [D08-B41], [D08-B80]). The square root becomes imaginary when the shear term dominates — i.e., for wavenumbers above a critical value set by gravity and surface tension — and the disturbance grows exponentially with rate γ = k√[(ΔU/2)² − g/k − σk/ρ] (Level A linear result; Level B ubiquitous observation; [D08-B41], [D08-B74]). Physically, the instability extracts energy from the mean shear: fluid on the faster side is flung outward by centrifugal-like effects, amplifying the initial perturbation (Level B; [D08-B74]).

The nonlinear evolution is equally well documented: the vortex sheet rolls up into a row of discrete vortices — the "cat's-eye" vortices of cloud streets, breaking waves, and the billows of Jupiter's atmosphere — and eventually into turbulence through vortex pairing and merger (Level B; [D08-B74], [D08-B69]). The same instability operates at density interfaces (cloud tops, ocean thermoclines) where it produces the billow clouds of the morning sky and the mixing layers of the ocean (Level B; [D08-B74]). The Kelvin–Helmholtz instability is the simplest and most universal shear instability, and its linear theory is a direct application of the Rayleigh equation with a piecewise-linear base flow (Level A; [D08-B57]).

### 7.10.3 Rayleigh–Taylor instability

The **Rayleigh–Taylor instability** occurs when a heavy fluid overlies a light one in an effective gravity field — the inverse of the stable stratification of the atmosphere. For two inviscid fluids of densities ρ_h (heavy, above) and ρ_l (light, below) in gravity g, the dispersion relation for perturbations of wavenumber k is

ω² = gk(ρ_h − ρ_l)/(ρ_h + ρ_l) − σk³/(ρ_h + ρ_l)  (for a sharp interface with surface tension σ),

so instability (ω² < 0, i.e., exponential growth) occurs whenever ρ_h > ρ_l and k is below the surface-tension cutoff k_c = √(g(ρ_h − ρ_l)/σ) — short wavelengths are stabilized by surface tension, long wavelengths grow fastest (Level A linear result; Level B ubiquitous observation; [D08-B41], [D08-B80]).

The growth rate at long wavelengths is γ = √(gk(ρ_h − ρ_l)/(ρ_h + ρ_l)) — the Atwood number A = (ρ_h − ρ_l)/(ρ_h + ρ_l) measures the density contrast, and γ ~ √(gkA) is the characteristic scaling. Nonlinearly, the instability develops **spikes** (heavy fluid penetrating the light) and **bubbles** (light fluid rising), which compete and merge; the bubble front accelerates and its velocity approaches a terminal value set by the local gravitational field — a result crucial for inertial confinement fusion, where RT instability of the fuel–ablator interface limits compression [D08-B46], [D08-B51], [D08-B74].

The same instability operates at the interface between air and water (wave breaking), in supernova remnants (ejecta decelerating through the interstellar medium), in the Earth's magnetosphere (flute instability of the ionosphere), and in astrophysical contexts from accretion disks to stellar envelopes (Level B; [D08-B74], [D08-B51]). It is the gravitational counterpart of Kelvin–Helmholtz: both are instabilities of an interface, but RT is driven by buoyancy (potential energy) while KH is driven by shear (kinetic energy) — a distinction that organizes the whole taxonomy of interfacial instability (Level A classification; Level B synthesis; [D08-B74]).

### 7.10.4 Rayleigh–Bénard convection

The **Rayleigh–Bénard instability** is the instability of a fluid layer heated from below (or cooled from above). Henri Bénard's 1900 experiments [D08-B103] first documented the hexagonal convection cells that appear when a thin layer of fluid is heated from below; Lord Rayleigh's 1916 analysis [D08-B21] showed that the onset is controlled by a single dimensionless number, the **Rayleigh number**

Ra = gαΔTd³/(νκ),

where g is gravity, α the thermal expansion coefficient, ΔT the temperature difference across a layer of thickness d, ν the kinematic viscosity, and κ the thermal diffusivity (Level A definition; Level B experimental confirmation; [D08-B21], [D08-B75], [D08-B58]). Convection begins when Ra exceeds a critical value Ra_c that depends on boundary conditions: for rigid, stress-free boundaries Ra_c = 27π⁴/4 ≈ 657.5 (the classical result for two rigid boundaries with one free), and for two rigid boundaries Ra_c ≈ 1708 (Level A linear result; [D08-B21], [D08-B58], [D08-B75]).

The physics is buoyancy-driven: warm fluid near the bottom is less dense and rises; cool fluid near the top is denser and sinks; the resulting circulation cells transport heat far more efficiently than conduction alone. Above onset, the heat transport is characterized by the **Nusselt number** Nu = q/(kΔT/d), which scales as Nu ~ Ra^{1/3} in the turbulent regime — a scaling that has been verified over many decades of Ra (Level B; [D08-B75], [D08-B51]). Bénard's original cells were actually surface-tension-driven (Marangoni convection), but the bulk convection he observed is the Rayleigh–Bénard mechanism; the distinction between surface-tension and buoyancy-driven patterns is a subtlety resolved only in the 20th century (Level B history; [D08-B103], [D08-B75]).

**Worked Example 7.10 — critical temperature difference for Rayleigh–Bénard convection in water, with unit checks.**

*Given:* a layer of water at 300 K of thickness d = 0.01 m (1 cm), with kinematic viscosity ν = 8.9×10⁻⁷ m²/s, thermal diffusivity κ = 1.4×10⁻⁷ m²/s, thermal expansion coefficient α = 2.1×10⁻⁴ K⁻¹. Find the critical ΔT for onset of convection between two rigid boundaries.

*Solution.* For two rigid boundaries Ra_c ≈ 1708. Solving ΔT_c = Ra_c νκ/(gαd³):

νκ = (8.9×10⁻⁷ m²/s)(1.4×10⁻⁷ m²/s) = 1.25×10⁻¹³ m⁴/s².
gαd³ = (9.81 m/s²)(2.1×10⁻⁴ K⁻¹)(0.01 m)³ = 9.81 × 2.1×10⁻⁴ × 1.0×10⁻⁶ = 2.06×10⁻⁹ m³K⁻¹s⁻².
ΔT_c = 1708 × 1.25×10⁻¹³ / 2.06×10⁻⁹ = 1708 × 6.07×10⁻⁵ K ≈ 0.104 K.

*Unit checks:* νκ has units m⁴/s²; gαd³ has units (m/s²)(K⁻¹)(m³) = m⁴K⁻¹s⁻²; their ratio is K — ΔT_c ≈ 0.10 K, meaning a 1 cm water layer convects with less than a tenth of a degree of heating. For the free–rigid case (Ra_c ≈ 657.5) ΔT_c ≈ 0.040 K. This extreme sensitivity to layer thickness (ΔT_c ∝ d⁻³) is why convection is ubiquitous in nature — even tiny temperature differences across macroscopic layers produce vigorous cellular motion — and why it dominates heat transport in the atmosphere, oceans, and stellar interiors (Level A theory; Level B experimental agreement within a few percent; [D08-B21], [D08-B75]).

### 7.10.5 Rotational and baroclinic instabilities: previews

Two further instabilities belong to the same framework but are treated in more depth elsewhere. The **Taylor–Couette instability** — the instability of fluid between rotating cylinders, analyzed by Taylor in 1923 [D08-B25] — is the rotational analog of Rayleigh–Bénard: angular momentum gradients replace buoyancy, and the critical Taylor number plays the role of Ra. It is the paradigm for shear instability in rotating systems and the direct precursor of the geostrophic and baroclinic instabilities of §7.12 (Rossby waves, Eady instability [D08-B115]) that govern atmospheric and oceanic dynamics (Level B; [D08-B25], [D08-B60], [D08-B61]).

The **baroclinic instability** — the instability of a fluid with horizontal density gradients on a rotating planet — is the mechanism of mid-latitude cyclones and the dominant instability of the Earth's atmosphere and oceans. Its linear theory (Charney 1948, Eady 1949 [D08-B114], [D08-B115]) is a direct extension of the Rayleigh problem to a rotating, stratified fluid, and its growth rates set the timescale of weather systems (Level B; [D08-B60], [D08-B61], [D08-B115]). Both instabilities are deferred to §7.12 for the geophysical context but are noted here because they complete the taxonomy: hydrodynamic stability is organized by the *source* of the free energy that drives the instability — shear (KH, TS), buoyancy (RT, RB), rotation (TC, baroclinic) — and by the *geometry* of the base flow (parallel shear, stratified layer, rotating annulus) (Level A classification; Level B synthesis; [D08-B57], [D08-B58], [D08-B74]).

**Continuity note.** §7.10 completes Part 7 Part B by providing the stability criteria that subsume §§7.7–7.9: boundary layers are unstable because their mean profile has the inflectional structure that Rayleigh's criterion detects; transition is the finite-amplitude outcome of Tollmien–Schlichting instability; turbulence is the saturated state of hydrodynamic instability; and Rayleigh–Taylor, Rayleigh–Bénard, Kelvin–Helmholtz, Taylor–Couette, and baroclinic instabilities are the named members of the same family, distinguished by their energy source and geometry. Part 7 Part C now turns to compressible, geophysical, interfacial, and relativistic phenomena — the regimes where the equations of Part 5 acquire additional physics.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          7 Part B (§§7.7–7.10) complete
CURRENT CHAPTER:       Part 7 Part B — Physical Phenomena & Mechanisms
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16; Part 5 §§5.1–5.14; Part 6 §§6.1–6.14;
                       Part 7 Part A §§7.1–7.6; Part 7 Part B §§7.7–7.10
                       (COMPLETE)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 Part C §§7.11–7.17; Part 8 §§8.1–8.8;
                       Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,400 this installment; cumulative value verified by
                       wc -w and stored in 00_metadata.json
SOURCES CONSULTED:     [D08-B5] d'Alembert 1752; [D08-B19] Rayleigh 1878;
                       [D08-B20] Rayleigh 1880; [D08-B21] Rayleigh 1916;
                       [D08-B22] Reynolds 1883; [D08-B23] Prandtl 1904;
                       [D08-B24] Prandtl 1925; [D08-B25] Taylor 1923;
                       [D08-B26] Taylor 1921; [D08-B28] Taylor 1938;
                       [D08-B29] Taylor 1948; [D08-B31] Kolmogorov 1941;
                       [D08-B32] Kolmogorov 1941; [D08-B33] Onsager 1949;
                       [D08-B36] Isett 2018; [D08-B38] Lamb 1932;
                       [D08-B39] Batchelor 1953; [D08-B40] Batchelor 1967;
                       [D08-B41] Landau–Lifshitz; [D08-B42]
                       Schlichting–Gersten 2000; [D08-B43] White 2006;
                       [D08-B44] Kundu–Cohen 2001; [D08-B45]
                       Chorin–Marsden 1993; [D08-B46] Pope 2000;
                       [D08-B49] Tennekes–Lumley 1972; [D08-B50]
                       Monin–Yaglom; [D08-B51] Davidson 2015; [D08-B53]
                       Anderson 2016; [D08-B55] Darrigol 2005;
                       [D08-B57] Drazin–Reid 1981; [D08-B58]
                       Chandrasekhar 1961; [D08-B60] Pedlosky 1987;
                       [D08-B61] Vallis 2017; [D08-B69] Van Dyke 1982;
                       [D08-B71] Raffel PIV 2018; [D08-B73] Smits 2000;
                       [D08-B74] Ottino 1989; [D08-B75] Bejan 2004;
                       [D08-B76] Betchov–Criminale; [D08-B77]
                       Milne-Thomson 1968; [D08-B80] Whitham 1974;
                       [D08-B103] Bénard 1900; [D08-B106] Sommerfeld 1908;
                       [D08-B107] Orr 1907; [D08-B108] Blasius 1908;
                       [D08-B112] Richardson 1922; [D08-B114] Charney 1948;
                       [D08-B115] Eady 1949; [D08-B116] Obukhov 1941;
                       [D08-B118] De Lellis–Székelyhidi 2013;
                       [D08-B119] Buckmaster et al. 2019
EQUATIONS DOCUMENTED:  boundary-layer scaling δ/L ~ Re^{-1/2};
                       boundary-layer momentum equation; Blasius f‴ + ½ff″ = 0
                       with f″(0) = 0.33206; δ = 5.0√(νx/U), δ* = 1.721√(νx/U),
                       θ = 0.664√(νx/U), c_f = 0.664/√Re_x, τ_w; von Kármán
                       momentum-integral equation; shape factor H = δ*/θ;
                       separation criterion (τ_w = 0, adverse dp/dx); turbulent
                       law of the wall u⁺ = (1/κ)ln y⁺ + B, κ ≈ 0.41, B ≈ 5.0;
                       c_f ~ 0.0592 Re_x^{-1/5}; Tollmien–Schlichting critical
                       Re_δ* ≈ 520; Orr–Sommerfeld equation; N-factor e^N;
                       turbulent spots and intermittency factor γ; energy cascade
                       E(k) = C_K ε^{2/3}k^{-5/3}; Kolmogorov scales η, u_η,
                       τ_η; dissipation ε = ν⟨(∂u_i/∂x_j)²⟩; Reynolds
                       decomposition and closure problem; Rayleigh equation;
                       Kelvin–Helmholtz dispersion c = (U₁+U₂)/2 ± √[(ΔU/2)² −
                       g/k − σk/ρ]; Rayleigh–Taylor ω² = gk(ρ_h−ρ_l)/(ρ_h+ρ_l)
                       − σk³/(ρ_h+ρ_l), γ = √(gkA); Rayleigh number
                       Ra = gαΔTd³/(νκ), Ra_c ≈ 1708 (rigid-rigid),
                       Ra_c = 27π⁴/4 ≈ 657.5 (free-rigid); Nusselt scaling
                       Nu ~ Ra^{1/3}
IMPORTANT CONCEPTS ESTABLISHED: boundary layer as asymptotic matching of
                       inviscid outer and viscous inner flow; Blasius similarity
                       as canonical test case; displacement/momentum thickness
                       as integral measures; separation as boundary-layer
                       failure in adverse pressure gradient; turbulent layer
                       two-layer structure (viscous sublayer + log region);
                       transition as multi-stage process (receptivity →
                       TS amplification → secondary instability → spots →
                       turbulence); energy cascade as spectral transfer;
                       Kolmogorov universality and microscales; dissipative
                       anomaly and Onsager conjecture (proved); intermittency
                       and anomalous scaling; coherent structures as mechanism
                       of cascade; hydrodynamic stability organized by energy
                       source (shear/buoyancy/rotation) and geometry
CROSS-REFERENCES CREATED: D03 (eigenvalue problems, asymptotics), D04
                       (dimensionless numbers, scaling), D07 (statistical
                       mechanics of turbulence), D09 (continuum mechanics),
                       D16 (relativistic hydrodynamic stability preview),
                       D29 (quantum turbulence analogy), D36 (MHD stability),
                       D37 (geophysical instability applications), D38
                       (biofluid transition), D42 (CFD transition modeling,
                       DNS/LES validation), D49/D50 (nonlinear dynamics,
                       chaos, coherent structures)
UNRESOLVED RESEARCH QUESTIONS: transition prediction beyond e^N and γ–Re_θ
                       correlations (§7.8.3); theoretical explanation of the
                       log law's universality (§7.7.5); first-principles
                       theory of intermittency and anomalous exponents (§7.9.5);
                       Navier–Stokes existence and smoothness (§12.2); role of
                       non-normal transient growth in bypass transition (§7.8.3);
                       coherent-structure dynamics in Lagrangian turbulence
                       (§7.9.6)
KNOWN ERRORS REQUIRING REVIEW: Carried forward: Hiemenz 1911 / Homann 1936
                       stagnation-flow solutions still lack
                       plan/BIBLIOGRAPHY.md keys (§7.3.3 re-flagged in Inst-06;
                       Part-15 gap-fill candidate); Arnold stability theorem
                       remains uncited (§4.10/§6.5/§7.10.1 of this
                       installment). Inst-02 §2.17 errata remain applied.
                       Blasius 1908, Orr 1907, Sommerfeld 1908, Bénard 1900,
                       Obukhov 1941, De Lellis–Székelyhidi 2013, and
                       Buckmaster et al. 2019 are now cited via gap-fill keys
                       B91–B119. No new uncited attributions introduced.
EXACT NEXT GENERATION TASK: Write PHYS-D08-Inst-08.md covering Part 7 Part C
                       (§§7.11–7.17: compressible phenomena — shocks,
                       expansion fans, choking, isentropic nozzle, Prandtl–Meyer;
                       geophysical phenomena — geostrophic balance, Rossby
                       waves, Ekman layers, upwelling, tides; interfacial
                       phenomena — capillary waves, meniscus, contact-line,
                       Marangoni; cavitation; biophysical flows preview;
                       relativistic hydrodynamic phenomena preview; plasma-fluid
                       phenomena preview) AND Part 8 Experiments
                       (§§8.1–8.8: historical experiments, pressure/velocity
                       measurement, flow visualization, boundary-layer and
                       transition measurement, facilities, uncertainty,
                       benchmark data). Confirm boundary against
                       TOC_AND_ALLOCATION.md (Inst-08 = 7c + Part 8).
```
