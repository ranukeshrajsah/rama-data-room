---
title: "PHYSICS DOMAIN 08 — FLUID MECHANICS & HYDRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-Inst-09.md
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
actual_word_count: "12,722 (this installment by wc -w; Part 13 archive"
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
ACTUAL WORD COUNT:      12,722 (this installment by wc -w; Part 13 archive
                       tables inflate the raw count; cumulative tracked in
                       continuity record)
COMPLETION STATUS:      COMPLETE — Prose installments 1–9 written; audit pending
ACADEMIC LEVEL:         Postgraduate/monograph level; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Entire Parts 1–8 of this treatise: conservation laws
                       (§§5.1–5.5), constitutive relations (§5.9), dimensionless
                       numbers (§3.12), exact solutions (§4.9), stability theory
                       (§4.10), turbulence statistics (§4.11), compressible-flow
                       math (§4.12), phenomena catalog (§7), measurement
                       foundations (§8)
PRIMARY SUBJECTS:       Applications across aerodynamics, hydraulics, marine
                       systems, energy, environment, biomedicine, microfluidics,
                       meteorology, astrophysics; advanced topics (non-Newtonian
                       and multiphase flows, transonic/hypersonic regimes,
                       turbulence and vortex dynamics, flow control, aeroacoustics,
                       MHD, relativistic and quantum hydrodynamics, data-driven
                       modeling); comparative analysis across physics; open
                       problems; reference archive; synthesis; bibliography
RELATED DOMAINS:        PHYS-D01, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D09,
                       PHYS-D10, PHYS-D16, PHYS-D17, PHYS-D29, PHYS-D31–D38,
                       PHYS-D41, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: All equations of the treatise catalog (§5.14,
                       §13.2): conservation laws, constitutive closures,
                       similarity parameters, dispersion relations
EXPERIMENTAL REQUIREMENTS: Benchmark and validation datasets (ERCOFTAC,
                       QNET-CFD, NTRS); CODATA 2022 constants; IERS
                       conventions
PRIMARY SOURCES:        As installed in Parts 2, 7–8: Bernoulli 1738, Euler
                       1757, Navier 1823, Cauchy 1828, Stokes 1845,
                       Helmholtz 1858, Kelvin 1869, Rayleigh 1878–1916,
                       Reynolds 1883, Prandtl 1904–1907, Taylor 1915–1948,
                       von Kármán 1911, Kolmogorov 1941, Onsager 1949,
                       Lighthill 1952, Smagorinsky 1963, Taub 1948, Rankine
                       1870, Hugoniot 1887–89, Prandtl 1907, Meyer 1908,
                       de Laval 1888–89, Rossby 1940, Charney 1948, Eady
                       1949, Couette 1890, King 1914, Jurin 1718, Young 1805,
                       Blasius 1908, Orr 1907, Sommerfeld 1908, Bénard 1900,
                       Obukhov 1941, Richardson 1922, Isett 2018, Chorin
                       1968, De Lellis–Székelyhidi 2013, Buckmaster 2019
SECONDARY SOURCES:      Lamb 1932; Batchelor 1953/1967; Landau–Lifshitz
                       1987; Schlichting–Gersten 2000; White 2006; Kundu–
                       Cohen 2001; Chorin–Marsden 1993; Pope 2000;
                       Acheson 1990; Majda–Bertozzi 2002; Davidson 2015;
                       Anderson 2003/2016; Liepmann–Roshko 1957;
                       Darrigol 2005; Drazin–Reid 1981; Chandrasekhar 1961;
                       Pedlosky 1987; Vallis 2017; de Gennes 2004;
                       Rezzolla–Zanotti 2013; Lichnerowicz 1967; Boyd–
                       Sanderson 2003; Ferziger–Perić 2012; Versteeg–
                       Malalasekera 2007; Tannehill et al. 1997; Van Dyke
                       1982; Merzkirch 1987; Raffel et al. 2018; Bruus
                       2008; Smits 2000; Ottino 1989; Bejan 2004; Kuethe–
                       Chow 1986; Saad 1985; Whitham 1974; Monin–Yaglom
                       1971–75; Milne-Thomson 1968; Lighthill 2006
KNOWN LIMITATIONS:      Carried bibliography flags persist: Hiemenz 1911 /
                       Homann 1936 stagnation-flow solutions and the Arnold
                       stability theorem remain uncited primary sources;
                       Rayleigh 1917 collapse-time paper remains uncited —
                       all three are flagged for Part-15 gap-fill but cannot
                       be cited without bibliography keys. Level B/C tags on
                       engineering correlations retained; relativistic,
                       plasma, quantum-fluid, and data-driven sections are
                       previews with detail delegated to D29/D31–D37/D42/D49.
NEXT INSTALLMENT:       NONE — prose-complete; next step is independent audit
                       per STANDARDS_ADDENDUM §S4 (AUDIT_PROMPT.md →
                       audit/PHYS-D08_AUDIT.md)
```

**Installment:** 09 · **Parts covered:** Parts 9–15 (§§9.1–15.6) — applications and technological implementations, advanced topics, comparative analysis, open problems, reference archive, critical synthesis, and bibliography consolidation · **Evidence classification:** Epistemic levels A–E applied inline per STANDARDS_ADDENDUM §S2; citation keys [D08-Bnn] refer exclusively to `plan/BIBLIOGRAPHY.md`. This is the final prose installment: Parts 1–8 built the theoretical and experimental foundations of the treatise; Part 9 applies that physics to engineered and natural systems; Part 10 extends it to regimes where the constitutive or dynamical assumptions break down; Parts 11–12 situate fluid mechanics among its neighbor disciplines and at its research frontier; Parts 13–15 consolidate the reference apparatus and assess the field's intellectual standing. Where a topic belongs to a domain treatise owned by another discipline (biomedical detail → D38, plasma → D36, relativity → D16/D17, turbulence chaos → D49/D50), this installment states the fluid-mechanical contribution and delegates the rest.

## Contents of this installment

- §9.1–9.10 Applications: aerodynamics, hydraulics, marine hydrodynamics, energy systems, environmental and geophysical applications, biomedical flows, microfluidics, meteorology, astrophysical flows, sports and biomechanics.
- §10.1–10.12 Advanced topics: non-Newtonian and multiphase flows, transonic/hypersonic regimes, turbulence and vortex dynamics advanced topics, flow control, aeroacoustics, MHD, relativistic hydrodynamics, interfacial advanced topics, quantum fluids, data-driven modeling.
- §11.1–11.10 Comparative analysis across D01, D04, D06, D07, D09, D10, D16/D17, D36, D37, D42, D49/D50 and mathematical analogies.
- §12.1–12.10 Open problems: turbulence closure, Navier–Stokes well-posedness, transition, intermittency, wall turbulence, multiphase closures, rarefied flow, relativistic/quantum frontiers, data-driven modeling, geophysical parameterization.
- §13.1–13.10 Reference archive: glossary, equation index, symbol index, constants, units, dimensionless numbers, timeline, scientists, facilities, textbooks.
- §14.1–14.6 Critical synthesis.
- §15.1–15.6 Bibliography consolidation and citation-traceability notes.

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

## 9.1 Aerodynamics

External aerodynamics is the oldest and most commercially consequential application of Parts 4–8. The working quantity is the lift-to-drag ratio L/D: for a cambered airfoil at moderate angle of attack, lift arises from circulation (Kutta condition, Part 7.B) and the drag decomposes into skin friction plus pressure (form) drag, with the latter minimized by slenderness and the former by keeping the boundary layer laminar or reducing its turbulent skin friction. High-lift devices — flaps, slats, leading-edge extensions — trade increased maximum lift coefficient for drag and are sized by the same viscous–inviscid interaction physics as §7.11.4's shock–boundary-layer problem, at lower Mach number (Level A physics; Level B design correlations; [D08-B42], [D08-B44], [D08-B53]). Drag-reduction technology — riblets, compliant surfaces, vortex generators, superhydrophobic coatings — operates directly on the near-wall structure of §7.9.4; riblet grooves of order 10–100 μm can reduce turbulent skin friction by roughly 5–8% at cruise conditions, a gain that is the single largest passive fuel-saving measure in commercial aviation (Level B; [D08-B46], [D08-B53]). Rotorcraft add the problem of unsteady aerodynamics: advancing/retreating blade asymmetry, dynamic stall, and the tip-vortex wake of Part 7.A, all requiring time-accurate or free-wake methods rather than steady-state correlations (Level B; [D08-B53]).

## 9.2 Hydraulics

Internal-flow hydraulics is the engineering counterpart of the pipe-flow and open-channel results of Parts 4–7: the Darcy–Weisbach friction factor f_D multiplies ρu²/8 into a head loss Δh_f = f_D(L/D)u²/(2g) along a pipe, with f_D = 64/Re for laminar flow (Poiseuille result, Level A) and the Colebrook/Swamee–Jain-type implicit relations for turbulent flow (Level B engineering correlations; [D08-B44], [D08-B78]). Pumps and turbines are machines that exchange work with the fluid through the Euler turbomachinery equation — work per unit mass equals the change in angular momentum r×u across the runner — with efficiency losses dominated by boundary-layer separation on adverse-pressure-gradient blades and tip leakage (Level A principle; Level B performance maps; [D08-B44], [D08-B53]). Open-channel flow adds the Froude number as the second controlling parameter: subcritical flow (Fr < 1) is controlled downstream, supercritical flow (Fr > 1) upstream, and hydraulic jumps are the open-channel analogue of shocks — a discontinuity in depth across which the specific-energy and momentum-flux integrals conserve (Level A; [D08-B97] Boussinesq open-channel theory, [D08-B44]). Dams, spillways, and stilling basins are designed by applying these jump relations to dissipate the kinetic energy of high-speed flow safely.

## 9.3 Marine hydrodynamics

Ship hydrodynamics combines resistance, propulsion, and seakeeping. Total resistance decomposes into frictional resistance (boundary-layer drag on the wetted surface), wave resistance (energy radiated into the free surface — Froude's 1877 scaling [D08-B98] makes this the dominant term at high Froude number), and appendage/roughness drag. Propeller design is the actuator-disk/Blade-Element problem: each blade element sees an induced velocity from the actuator disk plus a rotational component, and the pitch distribution is chosen so each element operates near its best lift-to-drag angle (Level B; [D08-B53]). Cavitation erosion (§7.14) is a first-order concern for propellers and rudders: the cavitation number σ = (p_∞ − p_v)/(½ρu²) determines whether vapor bubbles form on low-pressure suction faces, and collapse-driven pitting limits blade life (Level A physics; Level B engineering limits; [D08-B41], [D08-B44]). Hull form optimization — bulbous bows, wake-adapted sterns, air lubrication — is now largely computational, validated against towing-tank and sea-trial data per the Part 8 measurement hierarchy (Level B; [D08-B71], [D08-B73]).

## 9.4 Energy systems

Energy conversion through fluid machinery is the largest single consumer of fluid mechanics in the modern economy. Gas turbines and compressors operate through the turbomachinery stages of §9.2 with the additional complication of compressibility: at blade Mach numbers approaching unity, shock losses in the blade passages dominate efficiency, and the isentropic relations of §7.11 set the thermodynamic ceiling on stage performance (Level A theory; Level B component maps; [D08-B52], [D08-B79]). Wind turbines are the low-speed, high-Re counterpart: lift-driven rotors with tip-speed ratios optimized against Betz's actuator-disk limit of 16/27 ≈ 0.593 on extracted power (Level A ideal limit; Level B real-rotor performance; [D08-B53]). Hydroelectric and nuclear installations are governed by pump/turbine hydraulics plus the thermal-hydraulics of coolant flow: forced convection in channels (Reynolds–Colburn-type correlations, Level B) and natural-convection limits in decay-heat scenarios (Grashof–Rayleigh numbers, §3.12) bound safe operation (Level A criteria; Level B codes; [D08-B75]). Combustion chambers add reacting multiphase flow (§10.2) and are previewed here only; combustion detail belongs to the chemical-physics domains.

## 9.5 Environmental and geophysical applications

River and estuarine hydraulics uses the open-channel framework of §9.2 at field scale: stage–discharge rating curves, backwater profiles computed from the gradually-varied-flow equation, and flood-wave propagation at celerity set by the Fr number (Level B; [D08-B44], [D08-B97]). Sediment transport couples the flow to a second phase — bedload, suspended load, and wash load governed by the Shields parameter and suspension criteria (Level B; [D08-B44]). Storm surge and coastal flooding are shallow-water problems with bottom friction and Coriolis effects (§7.12): the governing equations are the linearized or nonlinear shallow-water system with wind stress and pressure-jump forcing, solved numerically on coastal grids (Level A equations; Level B operational models; [D08-B60], [D08-B61]). Ocean currents and mesoscale eddies are the oceanic GFD of §7.12 at Ro ~ O(1) to O(0.1); upwelling links wind-driven Ekman transport to nutrient supply and is the canonical example of boundary-layer physics at planetary scale (Level A mechanism; Level B prediction; [D08-B60], [D08-B61]). Detailed geophysical application belongs to D37; here the fluid mechanics is the contribution.

## 9.6 Biomedical flows

Biofluid mechanics applies the full hierarchy of this treatise to systems at small scale and low-to-moderate Reynolds number. Blood flow in arteries is pulsatile and compliant: the Womersley number α = R√(ω/ν) (introduced in §7.15.1) decides whether the velocity profile is quasi-steady parabolic (α ≪ 1) or plug-like with a Stokes layer near the wall (α ≫ 1), with physiological α ~ 10–20 in large arteries (Level A theory; Level B physiological ranges; [D08-B44], [D08-B72]). Airway flow, interstitial transport, and cerebrospinal-fluid circulation sit at lower Re and often lower Mach of interest is irrelevant — the relevant regimes are viscous-dominated with compliance and active regulation; detailed physiology belongs to D38. Dialysis and drug-delivery systems are engineered microfluidic/biofluid devices where the transport is diffusion-plus-advection at Pe ~ O(1–10³) (Level B; [D08-B72]).

## 9.7 Microfluidics and lab-on-chip

Microfluidics is the regime where the dimensionless numbers of §3.12 reorganize the physics entirely. At channel dimensions ~10–500 μm, Reynolds numbers are Re ≪ 1: inertia is negligible, flows are reversible (low-Reynolds-number hydrodynamics, Level A), and transport is dominated by diffusion across the channel (transit time L²/D ~ seconds–minutes). Surface tension dominates pressure at small scale — the capillary length of §7.13.1 sets the droplet size below which gravity is irrelevant — so droplet microfluidics, capillary pumping (§7.13.4), and digital microfluidics operate on interfacial rather than inertial forces (Level A; [D08-B62], [D08-B72]). Electrokinetic effects (electro-osmosis, electrophoresis) dominate when Debye-layer thickness is comparable to channel size; these are electrochemical rather than purely fluid phenomena but are designed using the same control-volume and transport-equation machinery (Level B; [D08-B72]). Lab-on-chip devices for diagnostics and organ-on-chip models are a major growth area, validated against the same Part 8 measurement problems at micrometer scale (Level B; [D08-B71]).

## 9.8 Meteorology and climatology foundations

Operational weather prediction is GFD at scale: the primitive equations (§5.13) — hydrostatic, rotating, compressible — integrated on a spherical grid with subgrid parameterizations for convection, clouds, and boundary-layer turbulence (Level A equations; Level B parameterizations; [D08-B35] Smagorinsky, [D08-B60], [D08-B61], [D08-B114]). The atmospheric boundary layer (§7.12.3–7.12.4) sets surface fluxes of momentum, heat, and moisture; its parameterization remains a major source of forecast error (Level B; [D08-B61]). Climate models add radiation, chemistry, and ocean coupling; the fluid-mechanical core is unchanged, and the predictability limit — exponential error growth at rate set by the largest Lyapunov exponent — is a theorem-level constraint on forecast horizon (Level A chaos theory; Level B operational skill; [D08-B114], [D08-B61]). Numerical weather prediction was born with Richardson's 1922 *Weather Prediction by Numerical Process* [D08-B112] and Charney–Fjörtoft–von Neumann's 1950 barotropic integration [D08-B114] — the lineage from Part 2's history to present supercomputing is continuous.

## 9.9 Astrophysical fluid flows

Astrophysical fluids are the extreme parameter regime of this treatise: enormous Reynolds numbers (Re ~ 10¹⁰–10²⁰), strong stratification, rotation, magnetic fields, and sometimes relativity. Stellar winds and coronal mass ejections are magnetized outflows where the MHD framework of §10.8 governs; accretion disks are Keplerian rotating shear flows where angular-momentum transport — still not fully understood — is the central open problem of the field (Level A equations; Level D for transport mechanism; [D08-B63], [D08-B65]); relativistic jets from active galactic nuclei require the relativistic hydrodynamics previewed in §7.16; supernova remnants and the interstellar medium are compressible, radiative, magnetized turbulence at extreme scale (Level B phenomenology; Level C detailed models; [D08-B63], [D08-B65]). This treatise supplies the fluid-mechanical core; the astrophysical detail belongs to D31–D35.

## 9.10 Sports and biomechanics fluids

Sports fluid mechanics is the applied version of Part 7's phenomena at human scale. Swimming and rowing are unsteady propulsion problems: thrust from added-mass and circulatory forces on flippers/blades, drag dominated by pressure drag on the body, and propulsive efficiency limited by the Kármán-vortex-street-like wake (Level B; [D08-B69], [D08-B73]). Cycling and running aerodynamics reduce to drag-area product CD·A, where the boundary-layer and wake physics of §7.7–7.9 determine the achievable reduction (Level A physics; Level B measured values; [D08-B53]). Ball flight (golf, tennis, baseball) combines Magnus lift (rotating-cylinder circulation), drag crisis at Re ~ 3×10⁵ (§7.6), and seam-driven transition — all textbook applications of the drag/lift framework with measured data (Level A theory; Level B aerodynamic coefficients; [D08-B53], [D08-B98] Froude scaling analogues). Biofluid aspects (cardiovascular response to exercise) belong to D38; the fluid mechanics here is external aerodynamics/hydrodynamics.

**Worked Example 9.4 — pipe sizing for a target pressure drop (unit-checked).**

*Given:* water (ρ = 1000 kg/m³, ν = 1.0×10⁻⁶ m²/s at 20 °C) flows through a 50 m long commercial steel pipe (D = 0.10 m, ε ≈ 0.046 mm) at Q = 0.02 m³/s. Determine the head loss and required pumping power at η_pump = 0.70.

*Solution.* (i) Velocity: u = Q/A = 0.02/(π(0.05)²) = 0.02/7.854e-3 = 2.55 m/s. (ii) Reynolds: Re = uD/ν = 2.55×0.10/1.0e-6 = 2.55×10⁵ — turbulent. (iii) Relative roughness ε/D = 4.6e-4; Colebrook–White iteration (Swamee–Jain explicit estimate) gives f_D ≈ 0.0168 (fully rough asymptote f_D ≈ [−2log(ε/3.7D)]^{−2} ≈ 0.0158; the actual value is between). (iv) Head loss: Δh_f = f_D(L/D)u²/(2g) = 0.0168×(50/0.10)×(2.55²/19.62) = 0.0168×500×0.3315 = 2.78 m of water column ≈ 27.3 kPa. (v) Pump power: hydraulic power ρgQΔh = 1000×9.81×0.02×2.78 = 545 W; shaft power = 545/0.70 = 779 W ≈ 0.78 kW.

*Unit checks:* u in m/s; Re dimensionless; Δh in m of water (multiply by ρg for Pa); power in W = J/s. Interpretation: a 10 cm pipe delivering 20 L/s over 50 m needs ~0.8 kW pumping — the formula is the daily tool of hydraulic engineering, with f_D the only empirical input (Level A physics; Level B correlation accuracy ±10–15%; [D08-B44], [D08-B78]).

**Figure 9.1 — Application regime map (description).** A log–log chart with Reynolds number on the horizontal axis (10⁻² to 10¹²) and characteristic length on the vertical axis (10⁻⁶ m to 10⁶ m). Regions are labeled: microfluidics (Re < 1, L < 1 mm); pipe flow (Re 10³–10⁵, L ~ 0.01–1 m); aerodynamics (Re 10⁶–10⁸, L ~ 1–100 m); geophysical flows (Re > 10¹⁰, L > 10⁵ m); blood flow (Re 10–10³, L ~ 0.001–0.1 m); ship hydrodynamics (Re 10⁷–10⁹, L ~ 10–300 m). Iso-lines of constant Froude number and Mach number overlay the map. The figure is the visual summary of §3.12's dimensionless-number regime map applied to the applications of §9.1–9.10: every engineering problem lives at a point in this plane, and the appropriate theoretical framework is determined by which region it occupies.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

## 10.1 Non-Newtonian fluids

The Newtonian constitutive law τ = μ(∂u/∂y + ∂v/∂x) of §5.9 fails for most complex fluids. Shear-thinning (pseudoplastic) fluids — polymer solutions, blood at high shear, ketchup — have viscosity decreasing with shear rate, modeled by the Carreau or power-law constitutive equations; shear-thickening (dilatant) fluids — dense suspensions, some cornstarch-water mixtures — show the opposite; viscoelastic fluids store elastic energy in addition to dissipating viscously, producing normal-stress differences, rod-climbing, and time-dependent responses that the Navier–Stokes framework cannot represent without a memory kernel (Level A classification; Level B constitutive models; [D08-B40], [D08-B44]). Bingham plastics — drilling muds, toothpastes — have a yield stress below which they behave as solids and above which flow as viscous fluids; the plug-flow region in a pipe is the engineering consequence. These fluids require generalized Newtonian or viscoelastic constitutive equations coupled to the same conservation laws — the Cauchy stress framework of §4.3 absorbs them naturally, but the closure problem becomes far harder (Level B; [D08-B56] Truesdell–Bharatha continuum foundations). Microfluidic and biological applications make non-Newtonian behavior a first-order concern rather than a curiosity (Level B; [D08-B72]).

## 10.2 Multiphase flows

Multiphase flow — gas–liquid, liquid–liquid, gas–solid, liquid–solid — is the regime of most practical fluid systems: oil–gas pipelines, boilers, spray combustion, sediment-laden rivers, blood (cells in plasma), and pneumatically conveyed particles. The governing equations are the same conservation laws applied to each phase, coupled through interfacial conditions (mass/momentum/energy jump conditions across the interface, Level A; [D08-B56]) and closure models for interfacial area, relative velocity (drift-flux), and coalescence/breakup (Level B; [D08-B44], [D08-B66]). The homogeneous-equilibrium model treats the mixture as a single compressible fluid with effective properties; the separated-flow model tracks each phase with its own velocity and pressure; drift-flux adds a relative-velocity closure. Polydisperse systems (bubbles/drops of a distribution of sizes) add population-balance equations — a further closure layer (Level B; [D08-B66]). Validation against experiments remains difficult because interfacial area concentration is rarely measurable directly; the ERCOFTAC/QNET databases cover mostly single-phase benchmarks (Level B; [D08-B84], [D08-B85]). This is one of the least mature areas of the field (§12.6).

## 10.3 Compressible-flow advanced topics

Transonic flow (0.8 ≲ M ≲ 1.2) is the regime where shock–boundary-layer interaction (§7.11.4) becomes dominant: a shock forming on an airfoil can separate the boundary layer, changing the effective camber and potentially causing shock-induced separation that limits transonic cruise Mach number to ~0.85 for transport aircraft (Level A physics; Level B design limit; [D08-B52], [D08-B53]). Hypersonic flow (M ≳ 5) enters the real-gas regime where the perfect-gas assumption fails: vibrational excitation, dissociation, and ionization behind strong shocks require thermally perfect or reacting-gas models, and the shock layer thickness becomes comparable to the mean free path so continuum Navier–Stokes itself is only marginally valid (Level B; [D08-B52], [D08-B79]). Shock–boundary-layer interaction remains an active research problem with no universally reliable predictive model — RANS with specialized turbulence models, LES, and experiment are all required (Level B; [D08-B42], [D08-B52]).

## 10.4 Turbulence advanced topics

Beyond the K41 phenomenology of §7.9, modern turbulence research addresses intermittency (the non-Gaussian, bursty nature of energy dissipation that modifies the K41 scaling exponents at high order — Level B experimentally established, Level C theoretically understood; [D08-B46], [D08-B50]), coherent structures (hairpin vortices, streaks, and sweeps/ejections in wall-bounded turbulence that organize the near-wall dynamics — Level B phenomenology; [D08-B46]), Lagrangian turbulence (single-particle statistics revealing non-Gaussian acceleration and the role of vortex filaments — Level B; [D08-B51]), and turbulent combustion (the coupling of turbulence to chemical reaction that makes flame speed, extinction, and emissions depend on the turbulent field — Level B; detail to chemical-physics domains). These are the active frontiers of §12.4–12.5; the closures needed to predict them are the §12.1 problem.

## 10.5 Vortex dynamics advanced

Vortex dynamics extends the vortex concepts of §4.7 and §7.6 to regimes where topology matters. Vortex reconnection — the breaking and rejoining of vortex tubes — is the mechanism by which turbulent cascades transfer energy to small scales and by which quantum vortices in superfluids reconnect; in classical fluids it occurs through viscous diffusion at the reconnection scale (Level A mechanism; Level B quantitative details; [D08-B48] Majda–Bertozzi). Thin vortex filaments — the Biot–Savart approximation of §4.7.3 — are the basis of vortex-method CFD (Level B numerical technique; [D08-B45], [D08-B66]). Spiral vortices and vortex sheets roll up through Kelvin–Helmholtz instability (§7.10) into coherent structures that dominate mixing and entrainment (Level A mechanism; [D08-B48]).

## 10.6 Flow control

Flow control — the active manipulation of a flow to achieve a desired outcome — ranges from passive (riblets, vortex generators, compliant surfaces) to active (synthetic jets, plasma actuators, oscillating surfaces, suction/blowing). The physical basis is always the same: modify the boundary-layer state (keep it laminar longer, energize it against separation, or manipulate the vortex shedding of §7.6), reduce the skin friction of §7.7.4, or control the pressure field of §7.5. Success is measured by the same dimensionless numbers: lift-to-drag changes of 5–20% are typical for effective control (Level B; [D08-B42], [D08-B53]). Plasma actuators — dielectric-barrier-discharge devices that ionize air and impart momentum without moving parts — are a modern active-control technology with applications in separation delay and noise reduction (Level B; [D08-B65] for plasma physics foundation). Flow control is an engineering optimization problem built on the theoretical foundations of Parts 4–7; it does not introduce new physics.

## 10.7 Aeroacoustics preview

Aeroacoustics — sound generated by flow — was founded by Lighthill's 1952 analogy [D08-B34], which recasts the Navier–Stokes equations as an inhomogeneous wave equation with the Reynolds stress ∇·(ρuu) as the quadrupole source term. The result: subsonic jet noise scales as u⁸ (the famous Lighthill eighth-power law), and the acoustic field is determined by the turbulent stress distribution rather than the mean flow alone (Level A theory; Level B validation; [D08-B34], [D08-B82]). Modern aeroacoustics extends to supersonic jets (Mach-wave radiation), trailing-edge noise, and airframe noise — all treated by the same analogy plus boundary-layer scattering. The acoustics domain (D10) owns the wave-propagation detail; the fluid-mechanical contribution is the source-term physics.

## 10.8 Magnetohydrodynamics preview

Magnetohydrodynamics (MHD) treats an electrically conducting fluid (plasma, liquid metal) coupled to the magnetic field through the induction equation ∂B/∂t = ∇×(u×B) + η∇²B — magnetic flux frozen into the fluid at high magnetic Reynolds number (Level A; [D08-B65]). The Alfvén speed v_A = B/√(μ₀ρ) sets the timescale for magnetic disturbances; Alfvén waves propagate along field lines at this speed, and magnetosonic waves combine magnetic and pressure effects (Level A; [D08-B65]). Ideal MHD is the incompressible Euler equations plus the induction equation and the Lorentz force in the momentum equation — the same conservation-law structure with an additional field (Level A; [D08-B64] Lichnerowicz relativistic MHD). Dynamo action — the self-sustaining generation of magnetic field by fluid motion — is the open problem connecting MHD to astrophysics (§12.8). Plasma physics (D36) owns the kinetic and two-fluid detail; the fluid-mechanical contribution is the single-fluid MHD limit.

## 10.9 Relativistic hydrodynamics advanced

Relativistic hydrodynamics — the extension of the Euler equations to velocities comparable to c — replaces the mass density with the enthalpy density w = ρc² + ε + p as the inertia, and the conservation laws become ∂_μ T^{μν} = 0 with the stress-energy tensor of §5.11 (Level A; [D08-B63], [D08-B64]). The Taub adiabat replaces the Bernoulli relation; relativistic shock jump conditions (Taub 1948 [D08-B37]) differ from Rankine–Hugoniot by factors of the Lorentz factor. Applications include relativistic blast waves (gamma-ray bursts, supernova remnants), accretion onto compact objects, and the quark-gluon plasma created in heavy-ion collisions — where the fluid approximation itself is an open question (§12.8). This is a preview; the general-relativistic detail belongs to D16/D17/D34.

## 10.10 Interfacial advanced topics

Thin-film and lubrication theory treats flows where one dimension is much smaller than the others — the Reynolds-number and aspect-ratio limits reduce the Navier–Stokes equations to a parabolic equation for the film thickness h(x,y,t) driven by capillary, disjoining, and body forces (Level A asymptotics; [D08-B62]). The capillary number Ca = μU/σ and the lubrication approximation's validity require Ca ≪ 1 and slope ≪ 1 — conditions met in coating flows, tear films, and microfluidic channels (Level B; [D08-B62], [D08-B72]). Marangoni instabilities — surface-tension-driven convection (§7.13.5) — have applications in crystal growth, welding, and coating uniformity (Level B; [D08-B62]). Wetting dynamics — the spreading of drops on surfaces — is governed by the contact-line physics of §7.13.2 and remains an active research area at the continuum limit (§12.7).

## 10.11 Quantum fluids preview

Quantum fluids — superfluid helium, ultracold atomic gases, and the quark-gluon plasma — are fluids whose behavior is governed by quantum mechanics at macroscopic scale. Superfluid hydrodynamics replaces the Navier–Stokes equations with the two-fluid model of Landau: a viscous normal component and an inviscid superfluid component coupled by mutual friction (Level A theory; [D08-B63] for relativistic context, D29 for detail). Quantum turbulence — the chaotic tangle of quantized vortex lines — shares the energy-cascade phenomenology of §7.9 but with quantized circulation Γ = h/m and reconnection as the primary decay mechanism (Level B; [D08-B48]). This is a preview; the quantum-fluid detail belongs to D29.

## 10.12 Stochastic and data-driven turbulence modeling

The turbulence closure problem (§12.1) has motivated two modern approaches. Stochastic methods — probability-density-function (PDF) methods that evolve the joint distribution of velocity and scalar fluctuations rather than just their means — offer a path to closing the hierarchy by modeling the PDF transport equation directly (Level B; [D08-B66]). Data-driven methods — machine-learned closures trained on DNS or experimental data — promise to bypass the need for explicit physical modeling of subgrid stresses, but face validation and interpretability challenges: a neural network trained on one flow configuration may fail catastrophically on another, and the learned closure may not respect conservation laws or Galilean invariance unless explicitly constrained (Level B current research; [D08-B66], [D08-B88]). This is an emerging field with no settled methodology; the audit should treat all data-driven claims as Level C until independently validated (Level C; flag for D42).

---

# PART 11 — COMPARATIVE ANALYSIS & SCIENTIFIC RELATIONSHIPS

## 11.1 Fluid mechanics vs continuum mechanics (D09)

Fluid mechanics is a special case of continuum mechanics (D09) in which the material cannot sustain shear stress at rest — the defining property that produces flow. Both share the Cauchy stress tensor σ, the rate-of-strain tensor D, and the conservation-law framework of §4.3–4.6; the difference is the constitutive closure: solids have an elastic energy and a reference configuration, fluids have only dissipation and memoryless response. This is why fluid mechanics requires boundary conditions on velocity (no-slip) while elasticity requires displacement; why fluids have no preferred shape; and why the Navier–Stokes equations are parabolic while elasticity equations are hyperbolic (Level A; [D08-B56]).

## 11.2 Fluid mechanics vs acoustics (D10)

Acoustics is the small-amplitude limit of compressible fluid mechanics: sound waves are isentropic pressure perturbations propagating at the speed of sound a = √(∂p/∂ρ)_s of §7.11.1, and the wave equation is the linearized compressible Euler equations. The boundary between "flow" and "sound" is the Mach number and the amplitude: M ≪ 1 and small amplitude → acoustics; M ~ 1 or large amplitude → nonlinear flow with shocks. Aeroacoustics (§10.7) is the coupling regime where flow generates sound. The acoustics domain (D10) owns wave propagation, resonance, and hearing; the fluid-mechanical contribution is the source physics and the nonlinear limit (Level A; [D08-B80] Whitham wave theory).

## 11.3 Fluid mechanics vs thermodynamics (D06) and statistical mechanics (D07)

The continuum equations of this treatise are the macroscopic limit of statistical mechanics: the transport coefficients μ, k, D that appear in the constitutive relations (§5.9) are computed from molecular collisions in D07, and the equations of state p = p(ρ,T) come from D06. The continuum approximation itself — the assumption that the fluid can be treated as a continuous medium — is valid when the Knudsen number Kn = λ/L ≪ 1, where λ is the mean free path (§1.4, §12.7). The Navier–Stokes equations are thus the hydrodynamic limit of the Boltzmann equation, a connection made rigorous by the Chapman–Enskog expansion (Level A; kinetic-theory detail → D07). The fluid-mechanical contribution is the continuum framework; the microscopic foundation belongs to D07.

## 11.4 Fluid mechanics vs classical mechanics (D01)

Fluid mechanics is classical mechanics applied to a continuum: Newton's second law for each fluid particle, integrated over the continuum, gives the Euler and Navier–Stokes equations. The Lagrangian description (§3.2) is D01's framework; the Eulerian field description is fluid mechanics' computational necessity. The key fluid-specific additions are the constitutive law (stress depends on rate of strain, not strain), the vorticity/circulation concepts of §4.7 (absent in particle mechanics), and the boundary conditions (no-slip, free surface) that encode the continuum's interaction with solids (Level A; [D08-B40], [D08-B56]).

## 11.5 Fluid mechanics vs geophysics (D37)

Geophysics (D37) applies the fluid mechanics of Parts 5–7 to Earth's atmosphere, oceans, mantle, and core. The governing equations are the same — the primitive equations of §5.13 for atmosphere/ocean, the Navier–Stokes equations for mantle convection — but the applications, boundary conditions, and parameter regimes differ: planetary rotation (§7.12), stratification (§7.10.1), spherical geometry, and the vast scale separation between resolved and unresolved processes (Level A; [D08-B60], [D08-B61]). The fluid-mechanical contribution is the equation set and the non-dimensional analysis; the geophysical detail belongs to D37.

## 11.6 Fluid mechanics vs plasma physics (D36)

Plasma physics (D36) extends fluid mechanics to ionized gases where the magnetic field is a dynamical variable. MHD (§10.8) is the single-fluid limit where the plasma is treated as a conducting fluid; the full two-fluid or kinetic description belongs to D36. The fluid-mechanical contribution is the MHD equations and the Alfvén-wave physics; the plasma-specific phenomena (instabilities, waves, confinement) belong to D36 (Level A; [D08-B65]).

## 11.7 Fluid mechanics vs relativity (D16/D17)

Newtonian fluid mechanics assumes Galilean invariance and instantaneous action at a distance; relativistic hydrodynamics (§10.9) replaces these with Lorentz invariance and finite signal speed c. The conservation-law structure is preserved — ∂_μ T^{μν} = 0 is the relativistic form of ∂(ρu)/∂t + ∇·(ρuu) = −∇p — but the constitutive relations, the definition of energy, and the shock conditions all change (Level A; [D08-B63], [D08-B64]). The fluid-mechanical contribution is the Newtonian limit and the formal structure; the relativistic detail belongs to D16/D17.

## 11.8 Fluid mechanics vs computational physics (D42)

Computational fluid dynamics (D42) is the numerical solution of the equations derived in this treatise. The governing equations are identical; the difference is the discretization (finite difference/volume/element), the time integration, the turbulence closure (RANS/LES/DNS), and the validation methodology. The fluid-mechanical contribution is the equation set and the physical benchmarks (ERCOFTAC, QNET-CFD); the numerical methods belong to D42 (Level A; [D08-B66], [D08-B67], [D08-B68], [D08-B84], [D08-B85]).

## 11.9 Fluid mechanics vs nonlinear dynamics/chaos (D49/D50)

Turbulence is the canonical example of high-dimensional chaos: the Navier–Stokes equations are deterministic but exhibit sensitive dependence on initial conditions, and the energy cascade of §7.9 is a strange-attractor phenomenon. The fluid-mechanical contribution is the governing equations and the statistical phenomenology; the chaos-theory framework (Lyapunov exponents, fractal dimensions, strange attractors) belongs to D49/D50 (Level A; [D08-B74] Ottino for chaotic advection, [D08-B49] for turbulence-as-chaos connections).

## 11.10 Mathematical analogies and their limits

Fluid mechanics shares mathematical structures with other physics domains, and the analogies are both powerful and dangerous:

- **Potential flow ↔ electrostatics:** ∇²φ = 0 in both; the velocity field of irrotational flow maps to the electric field of a charge distribution. Useful for solving potential-flow problems; fails when vorticity or viscosity matters (Level A; [D08-B45]).
- **Shallow-water ↔ 2D Euler:** the shallow-water equations (§5.13) are mathematically analogous to the 2D compressible Euler equations with a specific equation of state; the analogy breaks when rotation, stratification, or bottom topography are included (Level A; [D08-B60]).
- **Acoustic analogy ↔ wave equation:** Lighthill's analogy (§10.7) maps flow noise to a wave equation with a source term; it fails at high Mach number where the source is not compact and at high amplitude where nonlinear acoustics dominates (Level B; [D08-B34]).
- **MHD ↔ MHD in plasmas:** the same equations describe conducting fluids and plasmas; the analogy fails when two-fluid effects, Hall physics, or kinetic effects become important (Level A; [D08-B65]).

These analogies are tools, not identities; each has a domain of validity that must be checked against the physics.

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS

## 12.1 Turbulence closure problem

The central unsolved problem of fluid mechanics: the Reynolds-averaged Navier–Stokes (RANS) equations contain the Reynolds stress ⟨u′u′⟩ which is not determined by the mean flow — the hierarchy does not close. Every turbulence model (mixing-length, k–ε, k–ω, Reynolds-stress models) is an *ad hoc* closure that works for some flows and fails for others. No closure derived from first principles exists; the problem is equivalent to solving the full Navier–Stokes equations, which is the Millennium Prize problem (§12.2) (Level A problem statement; Level C for all current closures; [D08-B46], [D08-B66]).

## 12.2 Existence and smoothness of Navier–Stokes solutions

The Clay Mathematics Institute's Millennium Prize problem asks whether smooth solutions of the 3D Navier–Stokes equations exist for all time or whether they can blow up. The equations are known to have smooth solutions for short time; whether singularities form in finite time is unknown. Partial results: Leray–Hopf weak solutions exist globally (but may not be unique or smooth); the De Lellis–Székelyhidi convex-integration program [D08-B118] has constructed continuous dissipative weak solutions of the Euler equations, and Buckmaster et al. [D08-B119] completed the Onsager program for admissible weak solutions — but these are *weak* solutions that may not correspond to physical fluids. The smoothness question for Navier–Stokes remains open (Level A problem; Level C current state; [D08-B118], [D08-B119]).

## 12.3 Transition to turbulence

How a laminar flow becomes turbulent is still not fully predictable. Two mechanisms are known: modal (Tollmien–Schlichting waves growing via the Orr–Sommerfeld equation of §4.10) and bypass (finite-amplitude disturbances bypassing the linear stage). The transition Reynolds number depends on pressure gradient, surface roughness, free-stream turbulence, and initial conditions in ways that no single criterion captures. Transition prediction remains an engineering art rather than a science — the e^N method (amplification-factor integration) is the standard tool but is empirical (Level B; [D08-B42], [D08-B43]).

## 12.4 Intermittency and anomalous scaling

K41 theory predicts self-similar scaling of structure functions; experiments show anomalous exponents at high order — the signature of intermittency, the bursty, spatially localized nature of energy dissipation. The physical origin (vortex filaments? multifractal cascade?) is understood qualitatively but not quantitatively; no theory predicts the anomalous exponents from first principles (Level B experimental fact; Level C theory; [D08-B46], [D08-B50], [D08-B51]).

## 12.5 Wall-bounded turbulence

Near-wall turbulence — the streaks, bursts, and quasi-streamwise vortices of §10.4 — dominates drag in pipes, channels, and boundary layers. The near-wall cycle (streak instability → burst → regeneration) is the self-sustaining mechanism that maintains turbulence at high Re; controlling it is the key to drag reduction. Riblets, compliant surfaces, and active control all target this cycle with limited success — the fundamental limit on drag reduction is unknown (Level B phenomenology; Level C control limits; [D08-B46], [D08-B53]).

## 12.6 Multiphase and reacting flows

Closure for polydisperse multiphase systems — the prediction of bubble/droplet/particle size distributions, coalescence, breakup, and interfacial area — is unsolved. Population-balance equations require kernels that are not known from first principles; DNS of multiphase flow is prohibitively expensive; and experiments cannot measure the needed interfacial statistics directly. This is the least mature area of practical fluid mechanics (Level A problem; Level C state; [D08-B66]).

## 12.7 Microfluidic and rarefied-flow regimes

At small scales (Kn ~ 0.01–1) and low pressures, the continuum assumption itself fails: the Navier–Stokes equations must be replaced by the Boltzmann equation or its moment approximations (Burnett, Grad). The Knudsen layer near walls, thermal creep, and velocity slip are the leading corrections; microfluidic devices operating at these regimes cannot be designed with continuum methods alone (Level A problem; Level B current methods; kinetic theory → D07, microfluidics [D08-B72]). The transition from continuum to free-molecular flow is the frontier of rarefied gas dynamics.

## 12.8 Relativistic and quantum hydrodynamics frontiers

Relativistic hydrodynamics (§10.9) faces open questions at extreme conditions: the applicability of the fluid approximation to quark-gluon plasma (does it thermalize fast enough?), the structure of relativistic shocks at high Lorentz factors, and the coupling to general relativity for astrophysical flows. Quantum hydrodynamics (§10.11) faces the question of how classical turbulence emerges from quantized vortex dynamics. Both are active research areas with no settled answers (Level B current research; [D08-B63], [D08-B64]; quantum-fluid detail → D29).

## 12.9 Data-driven and ML-based turbulence modeling

Machine-learned closures (§10.12) are promising but unproven: they may violate conservation laws, fail outside their training distribution, and lack interpretability. The research frontier is physics-informed ML that respects symmetries and conservation laws, with rigorous validation against DNS and experiment. No consensus methodology exists (Level C; [D08-B66], [D08-B88]).

## 12.10 Geophysical fluid dynamics: parameterization and predictability

GFD faces the parameterization problem — the need to represent unresolved scales (convection, clouds, boundary-layer turbulence) in terms of resolved variables — and the predictability problem — the exponential growth of forecast error that limits weather prediction to ~10–14 days regardless of model resolution. Both are fundamental limitations, not engineering challenges; progress requires better understanding of the scale interactions, not just more computing power (Level A problem; Level B current state; [D08-B35], [D08-B61], [D08-B114]).

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

## 13.1 Glossary (condensed; full listing in domain index)

**Core kinematics:** fluid particle, fluid parcel, material derivative D/Dt = ∂/∂t + u·∇, streamlines, pathlines, streaklines, stagnation point, recirculation zone, vorticity ω = ∇×u, circulation Γ = ∮u·dl, vortex tube/filament, Biot–Savart law, vortex stretching ω·∇u, vortex reconnection.

**Dynamics:** pressure p, stress tensor σ, traction t = σ·n, rate-of-strain D, spin tensor W, Newtonian viscosity μ, kinematic viscosity ν = μ/ρ, shear stress τ = μ(∂u/∂y + ∂v/∂x), bulk viscosity ζ, surface tension σ, contact angle θ, capillary length ℓ_c = √(σ/ρg), Young–Laplace Δp = σ(1/R₁ + 1/R₂), disjoining pressure, Marangoni stress.

**Conservation:** continuity ∂ρ/∂t + ∇·(ρu) = 0, momentum ρDu/Dt = ∇·σ + ρg, energy equation, Euler equations (inviscid), Navier–Stokes equations, Reynolds decomposition u = Ū + u′, Reynolds stress ⟨u′u′⟩, viscous dissipation Φ, enthalpy h = e + p/ρ.

**Dimensionless numbers:** Reynolds Re = UL/ν, Mach M = U/a, Froude Fr = U/√(gL), Euler Eu = Δp/(ρU²), Weber We = ρU²L/σ, Strouhal St = fL/U, Prandtl Pr = ν/α, Grashof Gr = gβΔTL³/ν², Rayleigh Ra = Gr·Pr, Schmidt Sc = ν/D, Knudsen Kn = λ/L, Rossby Ro = U/(fL), Ekman Ek = √(ν/2ΩL²), Womersley α = R√(ω/ν), cavitation number σ_cav = (p_∞ − p_v)/(½ρU²), capillary number Ca = μU/σ, Bond Bo = ρgL²/σ, Alfvén Mach M_A = U/v_A.

**Flow regimes:** laminar, turbulent, transitional, boundary layer, displacement thickness δ*, momentum thickness θ, skin-friction coefficient C_f, pressure gradient, adverse/favorable gradient, separation, reattachment, transition, bypass transition, Tollmien–Schlichting wave.

**Compressible:** speed of sound a = √(γRT), Mach regimes (subsonic/transonic/supersonic/hypersonic), isentropic relations, area–Mach relation, choking, Rankine–Hugoniot conditions, Prandtl–Meyer function, oblique shock, shock polar, shock–boundary-layer interaction, real-gas effects, dissociation, ionization.

**Geophysical:** Coriolis parameter f = 2Ω sin φ, geostrophic balance, Rossby wave, beta-plane, Ekman layer, potential vorticity q = (ζ + f)/h, shallow-water equations, primitive equations, quasi-geostrophic equations, baroclinic instability, upwelling, tide-generating potential.

**Interfacial:** capillary wave, gravity wave, capillary–gravity wave, meniscus, contact line, contact-angle hysteresis, wetting, dewetting, thin film, lubrication approximation, droplet, bubble, coalescence, breakup.

**Multiphase:** gas–liquid, liquid–liquid, gas–solid, liquid–solid, slurry, drift-flux, homogeneous equilibrium, separated flow, population balance, interfacial area concentration.

**Non-Newtonian:** shear-thinning, shear-thickening, viscoelastic, Bingham plastic, yield stress, Carreau model, power-law model, normal-stress difference, rod-climbing.

**Turbulence:** energy cascade, Kolmogorov scale η = (ν³/ε)^{1/4}, Kolmogorov time τ_η = (ν/ε)^{1/2}, inertial subrange, dissipation range, energy spectrum E(k), structure function, intermittency, coherent structure, hairpin vortex, streak, burst, sweep, ejection, Lagrangian turbulence, PDF method.

**Stability:** Rayleigh criterion, inflection-point criterion, Orr–Sommerfeld equation, Rayleigh equation, normal mode, temporal/spatial stability, energy method, Kelvin–Helmholtz instability, Rayleigh–Taylor instability, Rayleigh–Bénard convection, Taylor–Couette instability, Eady model.

**Experimental:** manometer, Pitot tube, hot-wire anemometer, LDV, PIV, PTV, schlieren, shadowgraph, interferometry, oil-film interferometry, Preston tube, skin-friction balance, pressure-sensitive paint, wind tunnel, water tunnel, shock tube, rotating-cylinder apparatus, microgravity facility.

**Computational:** finite difference, finite volume, finite element, projection method, RANS, LES, DNS, subgrid-scale model, Smagorinsky model, vortex method, lattice Boltzmann, immersed boundary, cut-cell, overset grid.

**Advanced:** MHD, ideal MHD, Alfvén wave, frozen-in flux, dynamo, magnetosonic wave, relativistic hydrodynamics, Taub adiabat, blast wave, superfluid, two-fluid model, quantum vortex, quantized circulation, superfluid hydrodynamics.

**Applications:** airfoil, wing, high-lift device, flap, slat, riblet, vortex generator, drag crisis, Kutta–Joukowski, Kármán vortex street, pipe flow, pump, turbine, compressor, open-channel flow, hydraulic jump, spillway, dam, ship resistance, propeller, cavitation erosion, wind turbine, hydroelectric, nuclear coolant, storm surge, sediment transport, blood flow, airway flow, dialysis, microfluidics, lab-on-chip, droplet microfluidics, electrokinetics, weather prediction, climate model, stellar wind, accretion disk, relativistic jet, supernova remnant, swimming, cycling, ball flight, Magnus effect.

## 13.2 Equation index (condensed catalog)

The full equation catalog is in §5.14 and the `equations` field of `00_metadata.json`. Key equations by number:

- **E1.** Continuity: ∂ρ/∂t + ∇·(ρu) = 0
- **E2.** Momentum (Cauchy): ρ(∂u/∂t + u·∇u) = ∇·σ + ρg
- **E3.** Navier–Stokes (incompressible): ∇·u = 0; ρDu/Dt = −∇p + μ∇²u + ρg
- **E4.** Navier–Stokes (compressible): ∂(ρu)/∂t + ∇·(ρuu + pI − σ′) = ρg
- **E5.** Energy: ∂(ρE)/∂t + ∇·[(ρE + p)u − σ′·u + q] = ρg·u
- **E6.** Euler equations: inviscid limit of E3–E5
- **E7.** Bernoulli (steady, incompressible): p + ½ρu² + ρgz = const
- **E8.** Vorticity equation: ∂ω/∂t + u·∇ω = ω·∇u + ν∇²ω
- **E9.** Circulation theorem: DΓ/Dt = ∮(ν∇²u)·dl (Kelvin for ν = 0)
- **E10.** Biot–Savart: u(x) = (1/4π)∫ ω(x′)×(x−x′)/|x−x′|³ dV
- **E11.** Laplace equation: ∇²φ = 0, ∇²ψ = 0 (potential flow)
- **E12.** Cauchy–Riemann: ∂φ/∂x = ∂ψ/∂y, ∂φ/∂y = −∂ψ/∂x
- **E13.** Complex potential: w(z) = φ + iψ
- **E14.** Rayleigh equation: (U − c)(φ″ − k²φ) − U″φ = 0
- **E15.** Orr–Sommerfeld: (U − c)(φ″ − k²φ) − U″φ = (1/iαRe)(φ⁗ − 2k²φ″ + k⁴φ)
- **E16.** Reynolds stress: ⟨u′u′⟩ = (1/T)∫₀^T u′(t)u′(t) dt
- **E17.** Energy spectrum: E(k) = ∫_{|k|=k} |û(k)|² dS
- **E18.** Kolmogorov scale: η = (ν³/ε)^{1/4}
- **E19.** Speed of sound: a² = (∂p/∂ρ)_s = γRT (ideal gas)
- **E20.** Isentropic relations: T/T₀ = (p/p₀)^{(γ−1)/γ} = (ρ/ρ₀)^{γ−1}
- **E21.** Area–Mach relation: A/A* = (1/M)[(2/(γ+1))(1 + (γ−1)M²/2)]^{(γ+1)/(2(γ−1))}
- **E22.** Choked mass flux: ṁ/A* = p₀√(γ/(RT₀))(2/(γ+1))^{(γ+1)/(2(γ−1))}
- **E23.** Rankine–Hugoniot (normal shock): p₂/p₁ = 1 + 2γ/(γ+1)(M_s² − 1)
- **E24.** Prandtl–Meyer function: ν(M) = √((γ+1)/(γ−1))arctan√((γ−1)(M²−1)/(γ+1)) − arctan√(M²−1)
- **E25.** Coriolis parameter: f = 2Ω sin φ
- **E26.** Rossby number: Ro = U/(fL)
- **E27.** Geostrophic balance: f k̂×u = −(1/ρ)∇_h p
- **E28.** Ekman layer depth: δ_E = √(2ν/f)
- **E29.** Shallow-water equations: ∂h/∂t + ∇·(hu) = 0; ∂u/∂t + u·∇u + g∇h = 0
- **E30.** Quasi-geostrophic PV: q = ∇²ψ + βy (on β-plane)
- **E31.** Young–Laplace: Δp = σ(1/R₁ + 1/R₂)
- **E32.** Capillary length: ℓ_c = √(σ/(ρg))
- **E33.** Capillary–gravity dispersion: ω² = gk + (σ/ρ)k³
- **E34.** Cavitation number: σ_cav = (p_∞ − p_v)/(½ρU²)
- **E35.** Rayleigh collapse time: t_c = 0.915 R₀√(ρ/Δp) (cited to textbooks B38/B40/B44; primary Rayleigh 1917 uncited)
- **E36.** Womersley number: α = R√(ω/ρν)
- **E37.** Taub adiabat: (ε + p)/(n) = const along isentrope (relativistic)
- **E38.** Relativistic shock: Taub 1948 jump conditions [D08-B37]
- **E39.** Alfvén speed: v_A = B/√(μ₀ρ)
- **E40.** Ideal MHD induction: ∂B/∂t = ∇×(u×B)
- **E41.** Lighthill analogy: (∂²/∂t² − a₀²∇²)ρ′ = ∂²T_{ij}/∂x_i∂x_j
- **E42.** Darcy–Weisbach: Δh_f = f_D(L/D)u²/(2g)
- **E43.** Euler turbomachinery: w = U₂V_{θ2} − U₁V_{θ1}
- **E44.** Froude number: Fr = U/√(gL)
- **E45.** Strouhal number: St = fL/U
- **E46.** Kutta–Joukowski: L′ = ρUΓ
- **E47.** Blasius solution: f″″ + ½ff″″ = 0 (similarity ODE)
- **E48.** Hagen–Poiseuille: u(r) = (Δp/4μL)(R² − r²); Q = πΔpR⁴/(8μL)
- **E49.** Couette flow: u(y) = Uy/h; τ = μU/h
- **E50.** Airy wave dispersion: ω² = gk tanh(kh)

## 13.3 Symbol index (condensed)

- **u, v, w** — velocity components (m/s); **U** — characteristic/free-stream velocity
- **ρ** — density (kg/m³); **p** — pressure (Pa); **T** — temperature (K); **e** — internal energy per mass (J/kg); **h** — enthalpy per mass (J/kg)
- **μ** — dynamic viscosity (Pa·s); **ν** — kinematic viscosity (m²/s); **σ** — surface tension (N/m); **ζ** — bulk viscosity (Pa·s)
- **ω** — vorticity vector (1/s); **Γ** — circulation (m²/s); **ψ** — stream function (m²/s); **φ** — velocity potential (m²/s)
- **σ** — stress tensor (Pa); **D** — rate-of-strain tensor (1/s); **W** — spin tensor (1/s)
- **Re, M, Fr, Eu, We, St, Pr, Gr, Ra, Sc, Kn, Ro, Ek, α, Ca, Bo, M_A** — dimensionless numbers (see §13.6)
- **a** — speed of sound (m/s); **c** — wave speed or phase speed (m/s); **v_A** — Alfvén speed (m/s)
- **ε** — turbulent dissipation rate (m²/s³); **η** — Kolmogorov length scale (m); **k** — wavenumber (1/m); **E(k)** — energy spectrum (m³/s²)
- **δ** — boundary-layer thickness (m); **δ*** — displacement thickness (m); **θ** — momentum thickness (m); **C_f** — skin-friction coefficient (dimensionless)
- **f** — Coriolis parameter (1/s); **Ω** — angular velocity (rad/s); **β** — meridional gradient of f (1/(m·s))
- **h** — shallow-water depth or film thickness (m); **H** — specific enthalpy or total head (m or J/kg)
- **L, D** — characteristic length and pipe diameter (m); **A** — area (m²); **Q** — volume flow rate (m³/s); **ṁ** — mass flow rate (kg/s)
- **R** — gas constant (J/(kg·K)); **γ** — specific heat ratio (dimensionless); **c_p, c_v** — specific heats (J/(kg·K))
- **B** — magnetic field (T); **μ₀** — vacuum permeability (N/A²); **η_m** — magnetic diffusivity (m²/s)
- **Pe** — Péclet number; **Da** — Damköhler number; **Bi** — Biot number; **Fo** — Fourier number

## 13.4 Physical constants used

All numerical constants are from CODATA 2022 [D08-B83] unless otherwise noted:

- Speed of light c = 299,792,458 m/s (exact)
- Gravitational constant G = 6.67430×10⁻¹¹ m³/(kg·s²)
- Boltzmann constant k_B = 1.380649×10⁻²³ J/K (exact)
- Avogadro constant N_A = 6.02214076×10²³ mol⁻¹ (exact)
- Gas constant R = 8.314462618 J/(mol·K); for air R_specific = 287.05 J/(kg·K)
- Standard atmosphere: p₀ = 101,325 Pa; T₀ = 288.15 K; ρ₀ = 1.225 kg/m³
- Water at 20 °C: ρ = 998.2 kg/m³; ν = 1.004×10⁻⁶ m²/s; σ = 0.0728 N/m; c_p = 4182 J/(kg·K)
- Air at 20 °C: ν = 1.516×10⁻⁵ m²/s; σ negligible; γ = 1.4
- Earth's rotation: Ω = 7.2921159×10⁻⁵ rad/s [D08-B87]; sidereal day = 86164 s
- Planck constant h = 6.62607015×10⁻³⁴ J·s (exact); ħ = h/2π
- Elementary charge e = 1.602176634×10⁻¹⁹ C (exact); electron mass m_e = 9.1093837×10⁻³¹ kg
- Vacuum permeability μ₀ = 1.25663706212×10⁻⁶ N/A² (post-2019 SI)
- Stefan–Boltzmann constant σ_SB = 5.670374419×10⁻⁸ W/(m²·K⁴)

## 13.5 SI unit tables and conversions

**Base units:** length m, mass kg, time s, temperature K, amount mol, current A, luminous intensity cd.

**Derived fluid units:**

| Quantity | SI unit | Symbol | Conversion |
|----------|---------|--------|------------|
| Pressure | pascal | Pa | 1 Pa = 1 N/m² = 10⁻⁵ bar = 7.5006×10⁻³ mmHg = 1.4504×10⁻⁴ psi |
| Dynamic viscosity | pascal-second | Pa·s | 1 Pa·s = 10 poise = 1000 cP |
| Kinematic viscosity | m²/s | m²/s | 1 m²/s = 10⁴ stokes = 10⁶ cSt |
| Surface tension | N/m | N/m | 1 N/m = 1000 dyn/cm = 1000 mN/m |
| Volume flow | m³/s | m³/s | 1 m³/s = 1000 L/s = 35.31 ft³/s = 15850 gpm |
| Mass flow | kg/s | kg/s | 1 kg/s = 3600 kg/h |
| Power | watt | W | 1 W = 1 J/s = 0.001341 hp |
| Energy | joule | J | 1 J = 1 N·m = 0.239 cal |
| Head | m | m | 1 m water = 9.80665 kPa |
| Specific energy | J/kg | J/kg | 1 J/kg = 0.102 m water head |

**Common non-SI:**

- bar: 1 bar = 10⁵ Pa (atmospheric pressure ≈ 1.013 bar)
- psi: 1 psi = 6894.76 Pa
- atm: 1 atm = 101,325 Pa
- mmHg (torr): 1 mmHg = 133.322 Pa
- knot: 1 kn = 0.514444 m/s
- gallon (US): 1 gal = 3.78541 L
- cfm: cubic feet per minute = 4.71947×10⁻⁴ m³/s

## 13.6 Dimensionless-number reference table

| Number | Definition | Physical meaning | Typical range |
|--------|------------|------------------|---------------|
| Re | UL/ν | Inertia/viscosity | 10⁻²–10¹⁰ |
| M | U/a | Flow speed/sound speed | 0–30 |
| Fr | U/√(gL) | Inertia/gravity | 0–10 |
| Eu | Δp/(ρU²) | Pressure/inertia | 0–10 |
| We | ρU²L/σ | Inertia/surface tension | 10⁻³–10⁶ |
| St | fL/U | Oscillation/advection | 0.1–0.3 (vortex shedding) |
| Pr | ν/α | Momentum/thermal diffusion | 0.7 (air), 7 (water) |
| Gr | gβΔTL³/ν² | Buoyancy/viscous | 10³–10¹² |
| Ra | Gr·Pr | Buoyancy/diffusion | 10³–10¹² |
| Sc | ν/D | Momentum/mass diffusion | 0.2–10⁴ |
| Kn | λ/L | Mean free path/length | 10⁻³–10¹ |
| Ro | U/(fL) | Inertia/Coriolis | 10⁻²–10² |
| Ek | √(ν/2ΩL²) | Viscous/Coriolis | 10⁻³–10¹ |
| α (Womersley) | R√(ω/ν) | Oscillation/viscous | 1–30 (arteries) |
| σ_cav | (p_∞−p_v)/(½ρU²) | Pressure deficit/cavitation | 0.1–3 |
| Ca | μU/σ | Viscous/surface tension | 10⁻⁴–10 |
| Bo | ρgL²/σ | Gravity/surface tension | 10⁻²–10⁶ |
| Pe | UL/D | Advection/diffusion | 10⁻¹–10⁶ |
| M_A | U/v_A | Flow speed/Alfvén speed | 0–10 |
| S (Stanton) | h/(ρc_pUΔT) | Heat transfer | 0.001–0.1 |
| Nu | hL/k | Convective/conductive heat | 1–10⁶ |

## 13.7 Historical timeline of fluid mechanics

| Year | Event | Key figure | Reference |
|------|-------|------------|-----------|
| ~250 BCE | On Floating Bodies | Archimedes | [D08-B1] |
| ~60 CE | Pneumatics (aeolipile) | Hero | [D08-B91] |
| 1638 | Two New Sciences | Galileo | [D08-B92] |
| 1643 | Barometer | Torricelli | [D08-B2] |
| 1647–52 | Pressure experiments | Pascal | [D08-B3] |
| 1687 | Principia (fluid statics) | Newton | (D01) |
| 1718 | Capillary rise | Jurin | [D08-B93] |
| 1732/1743 | Hydraulica | J. I. Bernoulli | [D08-B94] |
| 1738 | Hydrodynamica | D. Bernoulli | [D08-B4] |
| 1743 | Figure of the Earth | Clairaut | [D08-B8] |
| 1752 | d'Alembert's paradox | d'Alembert | [D08-B5] |
| 1757 | Euler equations | Euler | [D08-B6] |
| 1771 | Uniform flow theory | Euler | [D08-B7] |
| 1788 | Analytical Mechanics | Lagrange | [D08-B9] |
| 1798–1825 | Celestial Mechanics (tides) | Laplace | [D08-B10] |
| 1805 | Cohesion of fluids | Young | [D08-B95] |
| 1823 | Viscous flow equations | Navier | [D08-B11] |
| 1828 | Stress principle | Cauchy | [D08-B12] |
| 1829/1831 | Viscous formulation | Poisson | [D08-B13] |
| 1838 | Channel waves | Green | [D08-B15] |
| 1843/1846 | Adhesion conditions | Saint-Venant | [D08-B14] |
| 1845 | Modern NS; Stokes drag | Stokes | [D08-B16] |
| 1858 | Vortex theorems | Helmholtz | [D08-B17] |
| 1869 | Circulation theorem | Kelvin | [D08-B18] |
| 1870 | Shock theory | Rankine | [D08-B96] |
| 1877 | Ship resistance | Froude | [D08-B98] |
| 1877 | Open-channel theory | Boussinesq | [D08-B97] |
| 1878/1880 | Stability criteria | Rayleigh | [D08-B19], [D08-B20] |
| 1883 | Transition to turbulence | Reynolds | [D08-B22] |
| 1887–89 | Shock conditions | Hugoniot | [D08-B100] |
| 1888–89 | Convergent–divergent nozzle | de Laval | [D08-B101] |
| 1890 | Couette viscometer | Couette | [D08-B102] |
| 1900 | Convection cells | Bénard | [D08-B103] |
| 1904 | Boundary-layer theory | Prandtl | [D08-B23] |
| 1907 | Oblique shocks | Prandtl | [D08-B104] |
| 1907 | Stability equation | Orr | [D08-B107] |
| 1908 | Blasius solution | Blasius | [D08-B108] |
| 1908 | Prandtl–Meyer expansion | Meyer | [D08-B105] |
| 1908 | Sommerfeld companion | Sommerfeld | [D08-B106] |
| 1910 | Kutta condition | Kutta | [D08-B109] |
| 1911 | Vortex street | von Kármán | [D08-B30] |
| 1914 | Hot-wire anemometry | King | [D08-B110] |
| 1915 | Turbulent diffusion | Taylor | [D08-B111] |
| 1916 | Convection criterion | Rayleigh | [D08-B21] |
| 1922 | Numerical weather prediction | Richardson | [D08-B112] |
| 1923 | Taylor–Couette stability | Taylor | [D08-B25] |
| 1925 | Mixing-length model | Prandtl | [D08-B24] |
| 1931–51 | Turbulence diffusion series | Taylor | [D08-B26]–[D08-B29] |
| 1932 | Hydrodynamics | Lamb | [D08-B38] |
| 1935–48 | Turbulence statistics | Taylor | [D08-B27], [D08-B28], [D08-B29] |
| 1938 | Turbulence spectrum | Taylor | [D08-B28] |
| 1940 | Rossby waves | Rossby | [D08-B113] |
| 1941 | K41 theory | Kolmogorov | [D08-B31], [D08-B32] |
| 1941 | −5/3 spectrum | Obukhov | [D08-B116] |
| 1948 | Relativistic shocks | Taub | [D08-B37] |
| 1948 | QG scaling | Charney | [D08-B114] |
| 1949 | Onsager conjecture | Onsager | [D08-B33] |
| 1949 | Cyclone waves | Eady | [D08-B115] |
| 1950 | NWP barotropic integration | Charney–Fjörtoft–von Neumann | [D08-B114] |
| 1952 | Aeroacoustics | Lighthill | [D08-B34] |
| 1953 | Homogeneous turbulence | Batchelor | [D08-B39] |
| 1963 | LES | Smagorinsky | [D08-B35] |
| 1967 | Mathematical fluid mechanics | Chorin–Marsden | [D08-B45] |
| 1968 | Projection method | Chorin | [D08-B117] |
| 1982 | Album of fluid motion | Van Dyke | [D08-B69] |
| 1987 | Relativistic hydrodynamics | Lichnerowicz | [D08-B64] |
| 1987 | Flow visualization | Merzkirch | [D08-B70] |
| 1987 | Geophysical fluid dynamics | Pedlosky | [D08-B60] |
| 1989 | Chaotic advection | Ottino | [D08-B74] |
| 1990 | Elementary fluid dynamics | Acheson | [D08-B47] |
| 1993 | Mathematical introduction | Chorin–Marsden | [D08-B45] |
| 1997 | CFD methods | Tannehill–Anderson–Pletcher | [D08-B68] |
| 2000 | Boundary-layer theory | Schlichting–Gersten | [D08-B42] |
| 2000 | Turbulent flows | Pope | [D08-B46] |
| 2001 | Fluid mechanics | Kundu–Cohen | [D08-B44] |
| 2002 | Vorticity and incompressible flow | Majda–Bertozzi | [D08-B48] |
| 2003 | Compressible flow | Anderson | [D08-B52] |
| 2004 | Capillarity and wetting | de Gennes et al. | [D08-B62] |
| 2005 | Worlds of flow | Darrigol | [D08-B55] |
| 2006 | Viscous fluid flow | White | [D08-B43] |
| 2007 | CFD finite volume | Versteeg–Malalasekera | [D08-B67] |
| 2008 | Theoretical microfluidics | Bruus | [D08-B72] |
| 2012 | Computational methods | Ferziger–Perić | [D08-B66] |
| 2013 | Dissipative Euler flows | De Lellis–Székelyhidi | [D08-B118] |
| 2015 | Turbulence introduction | Davidson | [D08-B51] |
| 2016 | Fundamentals of aerodynamics | Anderson | [D08-B53] |
| 2017 | Atmospheric and oceanic FD | Vallis | [D08-B61] |
| 2018 | Onsager conjecture proof | Isett | [D08-B36] |
| 2018 | PIV practical guide | Raffel et al. | [D08-B71] |
| 2019 | Onsager program completion | Buckmaster et al. | [D08-B119] |
| 2022 | CODATA constants | NIST | [D08-B83] |

## 13.8 Key scientists table (condensed)

| Scientist | Contribution | Period |
|-----------|-------------|--------|
| Archimedes | Buoyancy | ~250 BCE |
| Torricelli | Barometer, efflux | 1643–44 |
| Pascal | Hydrostatics | 1647–63 |
| Galileo | Vacua, Two New Sciences | 1638 |
| Jurin | Capillary rise | 1718 |
| J. I. Bernoulli | Hydraulica | 1732/1743 |
| D. Bernoulli | Hydrodynamica | 1738 |
| Euler | Euler equations, potential flow | 1734–71 |
| Clairaut | Rotating figures | 1743 |
| Lagrange | Analytical fluid dynamics | 1788 |
| Laplace | Tidal theory | 1798–1825 |
| Navier | Viscous equations | 1822 |
| Cauchy | Stress principle | 1828 |
| Poisson | Viscous formulation | 1829 |
| Saint-Venant | Boundary conditions | 1843 |
| Stokes | Modern NS, Stokes drag | 1845 |
| Helmholtz | Vortex theorems | 1858 |
| Kelvin | Circulation theorem | 1869 |
| Rankine | Shock theory | 1870 |
| Froude | Ship resistance scaling | 1877 |
| Boussinesq | Open-channel theory | 1877 |
| Strouhal | Aeolian tones | 1878 |
| Rayleigh | Stability criteria | 1878–1916 |
| Reynolds | Transition to turbulence | 1883 |
| Hugoniot | Shock conditions | 1887–89 |
| de Laval | Nozzle patent | 1888–89 |
| Couette | Couette viscometer | 1890 |
| Bénard | Convection cells | 1900 |
| Prandtl | Boundary layer, shocks | 1904–25 |
| Meyer | Prandtl–Meyer expansion | 1908 |
| Blasius | Boundary-layer solution | 1908 |
| Orr | Orr–Sommerfeld equation | 1907 |
| Sommerfeld | Companion paper | 1908 |
| Kutta | Kutta condition | 1910 |
| von Kármán | Vortex street | 1911 |
| King | Hot-wire anemometry | 1914 |
| Taylor | Turbulence theory series | 1915–48 |
| Richardson | NWP precursor | 1922 |
| Rossby | Rossby waves | 1940 |
| Kolmogorov | K41 theory | 1941 |
| Obukhov | −5/3 spectrum | 1941 |
| Charney | QG scaling, NWP | 1948–50 |
| Taub | Relativistic shocks | 1948 |
| Eady | Cyclone waves | 1949 |
| Onsager | Onsager conjecture | 1949 |
| Lighthill | Aeroacoustics | 1952 |
| Batchelor | Homogeneous turbulence | 1953 |
| Smagorinsky | LES | 1963 |
| Chorin | Projection method | 1968 |
| Isett | Onsager proof | 2018 |
| De Lellis–Székelyhidi | Dissipative Euler | 2013 |
| Buckmaster et al. | Onsager completion | 2019 |

## 13.9 Experimental facility and database reference list

| Facility/Database | Type | Reference |
|-------------------|------|-----------|
| ERCOFTAC | CFD validation database | [D08-B84] |
| QNET-CFD | CFD knowledge base | [D08-B85] |
| NASA NTRS | Historical reports | [D08-B86] |
| IERS Conventions | Reference ellipsoid | [D08-B87] |
| Annual Review of Fluid Mechanics | Journal | [D08-B88] |
| Journal of Fluid Mechanics | Journal | [D08-B89] |
| Physics of Fluids | Journal | [D08-B90] |
| Standard wind tunnels | Aerodynamic testing | [D08-B73] Smits |
| Water tunnels | Hydrodynamic testing | [D08-B73] |
| Shock tubes | Compressible flow | [D08-B52] Anderson |
| Rotating-cylinder apparatus | Taylor–Couette | [D08-B25] Taylor |
| Microgravity facilities | Drop towers, ISS | [D08-B72] Bruus |
| DNS databases | Turbulence data | [D08-B46] Pope |

## 13.10 Recommended textbooks (annotated by level)

**Foundational/graduate:**
- Landau–Lifshitz, *Fluid Mechanics* [D08-B41] — concise theoretical treatment, compressible flow.
- Batchelor, *An Introduction to Fluid Dynamics* [D08-B40] — broad coverage, clear physical insight.
- Acheson, *Elementary Fluid Dynamics* [D08-B47] — accessible, good for self-study.
- Kundu–Cohen, *Fluid Mechanics* [D08-B44] — standard engineering text, broad coverage.

**Advanced/specialized:**
- Schlichting–Gersten, *Boundary-Layer Theory* [D08-B42] — definitive boundary-layer reference.
- White, *Viscous Fluid Flow* [D08-B43] — viscous flow and boundary layers.
- Pope, *Turbulent Flows* [D08-B46] — definitive turbulence reference.
- Davidson, *Turbulence* [D08-B51] — modern turbulence text.
- Monin–Yaglom, *Statistical Fluid Mechanics* [D08-B50] — comprehensive turbulence statistics.
- Majda–Bertozzi, *Vorticity and Incompressible Flow* [D08-B48] — vorticity dynamics.
- Chorin–Marsden, *Mathematical Introduction to Fluid Mechanics* [D08-B45] — rigorous mathematics.
- Drazin–Reid, *Hydrodynamic Stability* [D08-B57] — stability theory.
- Chandrasekhar, *Hydrodynamic and Hydromagnetic Stability* [D08-B58] — stability classic.
- Pedlosky, *Geophysical Fluid Dynamics* [D08-B60] — GFD theory.
- Vallis, *Atmospheric and Oceanic Fluid Dynamics* [D08-B61] — modern GFD.
- de Gennes et al., *Capillarity and Wetting Phenomena* [D08-B62] — interfacial phenomena.
- Rezzolla–Zanotti, *Relativistic Hydrodynamics* [D08-B63] — relativistic fluids.
- Lichnerowicz, *Relativistic Hydrodynamics and MHD* [D08-B64] — relativistic MHD.
- Boyd–Sanderson, *Physics of Plasmas* [D08-B65] — plasma physics.
- Anderson, *Modern Compressible Flow* [D08-B52] — compressible flow.
- Liepmann–Roshko, *Elements of Gasdynamics* [D08-B54] — classical gas dynamics.
- Saad, *Compressible Fluid Flow* [D08-B79] — compressible flow.
- Whitham, *Linear and Nonlinear Waves* [D08-B80] — wave theory.
- Bruus, *Theoretical Microfluidics* [D08-B72] — microfluidics.
- Ferziger–Perić, *Computational Methods* [D08-B66] — CFD methods.
- Versteeg–Malalasekera, *CFD Finite Volume* [D08-B67] — CFD methods.
- Tannehill–Anderson–Pletcher, *Computational Fluid Mechanics* [D08-B68] — CFD methods.
- Van Dyke, *An Album of Fluid Motion* [D08-B69] — flow visualization.
- Merzkirch, *Flow Visualization* [D08-B70] — visualization methods.
- Raffel et al., *PIV* [D08-B71] — PIV methods.
- Smits, *Physical Introduction to Fluid Mechanics* [D08-B73] — experimental methods.
- Ottino, *The Kinematics of Mixing* [D08-B74] — chaotic advection.
- Bejan, *Convection Heat Transfer* [D08-B75] — convection.
- Kuethe–Chow, *Foundations of Aerodynamics* [D08-B78] — aerodynamics.
- Milne-Thomson, *Theoretical Hydrodynamics* [D08-B77] — classical hydrodynamics.
- Lamb, *Hydrodynamics* [D08-B38] — classical hydrodynamics.
- Batchelor, *The Theory of Homogeneous Turbulence* [D08-B39] — turbulence classic.
- Tennekes–Lumley, *A First Course in Turbulence* [D08-B49] — turbulence statistics.
- Betchov–Criminale, *Stability of Parallel Flows* [D08-B76] — stability.
- Joseph, *Stability of Fluid Motions* [D08-B59] — stability.
- Darrigol, *Worlds of Flow* [D08-B55] — history of hydrodynamics.
- Coutanceau–Maurel, *Historical Bibliography* [D08-B81] — bibliographic history.
- Lighthill, *An Informal Introduction* [D08-B82] — accessible treatment.
- Truesdell–Bharatha, *Concepts and Theories of Modern Continuum Mechanics* [D08-B56] — continuum mechanics.

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

## 14.1 Intellectual achievements of fluid mechanics

Fluid mechanics has produced some of the most powerful ideas in all of physics: the conservation-law framework that reduces the description of any continuous medium to a handful of PDEs; the dimensionless-number method that collapses the parameter space of every flow problem to a few governing ratios; the boundary-layer concept that resolved d'Alembert's paradox and founded modern aerodynamics; the vortex dynamics that explains lift, drag, and mixing; the stability theory that predicts when laminar flow becomes turbulent; the turbulence phenomenology that describes the energy cascade from the largest eddies to the smallest; the compressible-flow theory that describes shocks and supersonic flight; and the geophysical framework that underpins weather prediction and ocean circulation. Each achievement is a case study in how physics progresses: from experimental observation (Torricelli, Reynolds, Bénard) through mathematical formulation (Euler, Navier–Stokes, Prandtl) to predictive theory (boundary layer, stability, turbulence statistics) and finally to engineering application (aerodynamics, hydraulics, weather forecasting). The field's intellectual structure is unusually complete: the governing equations are known, the conservation laws are exact, the dimensionless analysis is rigorous, and the experimental validation is extensive — yet the field remains unsolved at its core (§12).

## 14.2 Most powerful explanatory principles

Four principles do most of the explanatory work:

1. **Conservation laws.** Mass, momentum, and energy conservation (§5.1–5.3) are exact and universal; every fluid-mechanical result follows from them plus constitutive relations and boundary conditions. They are the field's axioms.
2. **Dimensional analysis.** The Buckingham π theorem (§4.15) collapses the parameter space and reveals the governing dimensionless numbers; similitude (§8) allows model testing; and the regime map (Figure 9.1) organizes the entire field by Re, M, Fr, and the other ratios of §13.6.
3. **Asymptotic theory.** Boundary-layer theory (§6.4), lubrication theory (§10.10), and the shallow-water approximation (§5.13) are singular-perturbation results that extract tractable equations from the full Navier–Stokes system in the limits Re → ∞, aspect ratio → 0, and depth → 0. They are the field's most powerful approximation method.
4. **Stability and bifurcation theory.** The transition from laminar to turbulent flow, the onset of convection, and the formation of vortices are all bifurcation phenomena analyzed by linear stability theory (§4.10) and energy methods (§6.5). They predict *when* flows change regime, though not always *how*.

## 14.3 Strongest experimentally verified results

The most robust results are those that combine simple theory with extensive experimental validation:

- **Poiseuille flow** (§4.9): exact solution, verified to high precision in capillary tubes.
- **Boundary-layer theory** (§7.7): Blasius solution verified to within a few percent for flat-plate laminar flow.
- **K41 turbulence theory** (§7.9): energy spectrum verified over decades of experiments; the −5/3 exponent is among the most confirmed results in physics.
- **Shock jump conditions** (§7.11.1): Rankine–Hugoniot conditions verified to high precision in shock tubes.
- **Geostrophic balance** (§7.12.2): verified by weather observations and ocean measurements.
- **Capillary phenomena** (§7.13): Young–Laplace, Jurin's law, and capillary waves verified to high precision.
- **Onsager conjecture** (§7.9.5): proven mathematically in 2018–2019 [D08-B36], [D08-B119] — a rare case where a turbulence conjecture has been settled.

## 14.4 Conceptual and mathematical limitations

The field's limitations are fundamental, not merely technical:

- **The closure problem** (§12.1): the Reynolds-averaged equations do not close; every turbulence model is approximate.
- **The existence problem** (§12.2): whether smooth Navier–Stokes solutions exist for all time is unknown — a Millennium Prize problem.
- **The transition problem** (§12.3): no universally reliable method predicts when laminar flow becomes turbulent.
- **The intermittency problem** (§12.4): the anomalous scaling exponents of turbulence are measured but not understood.
- **The multiphase problem** (§12.6): closures for polydisperse systems are largely empirical.
- **The rarefied-flow problem** (§12.7): the continuum assumption fails at small scales and low pressures.
- **The data-driven problem** (§12.9): ML closures lack validation and interpretability.

## 14.5 Relationship to unresolved questions

The open problems of §12 are not isolated puzzles but manifestations of a deeper issue: fluid mechanics is a *nonlinear, multiscale, nonequilibrium* field theory, and the tools of equilibrium statistical mechanics and linear perturbation theory that work so well elsewhere are insufficient here. The turbulence problem is the archetype: it is a problem of far-from-equilibrium statistical mechanics, of singular perturbation theory, and of high-dimensional chaos simultaneously. The Navier–Stokes existence problem is a problem of mathematical analysis at the frontier of PDE theory. The transition problem is a problem of bifurcation theory in a system with continuous spectrum. The multiphase problem is a problem of multiscale coupling. Each open problem points to a deeper mathematical or physical structure that is not yet understood.

## 14.6 Future directions of the field

The most promising directions are:

- **First-principles turbulence theory:** deriving closures from the Navier–Stokes equations rather than fitting them to data; the De Lellis–Székelyhidi convex-integration program [D08-B118] and the Onsager completion [D08-B119] suggest that weak-solution theory may eventually inform physical turbulence.
- **Physics-informed machine learning:** ML closures that respect conservation laws, symmetries, and Galilean invariance, with rigorous validation against DNS and experiment.
- **Multiscale modeling:** coupling continuum, kinetic, and molecular descriptions in the rarefied-flow and multiphase regimes where the continuum approximation breaks down.
- **Relativistic and quantum frontiers:** extending the fluid framework to quark-gluon plasma, superfluid turbulence, and the early universe.
- **Geophysical prediction:** improving the parameterization of unresolved scales and extending the predictability horizon through better understanding of scale interactions.
- **Interfacial and biological frontiers:** understanding contact-line dynamics, wetting, and biofluid transport at the continuum limit.

---

# PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE

## 15.1 Primary sources

The primary sources of fluid mechanics span 2,500 years, from Archimedes' *On Floating Bodies* [D08-B1] to the modern mathematical results of De Lellis–Székelyhidi [D08-B118] and Buckmaster et al. [D08-B119]. The foundational sequence is:

- **Ancient–Renaissance:** Archimedes [D08-B1], Hero [D08-B91], Galileo [D08-B92], Torricelli [D08-B2], Pascal [D08-B3].
- **18th-century rational mechanics:** J. I. Bernoulli [D08-B94], D. Bernoulli [D08-B4], Euler [D08-B6], [D08-B7], Clairaut [D08-B8], Lagrange [D08-B9], Laplace [D08-B10], d'Alembert [D08-B5].
- **19th-century continuum mechanics:** Navier [D08-B11], Cauchy [D08-B12], Poisson [D08-B13], Saint-Venant [D08-B14], Green [D08-B15], Stokes [D08-B16], Helmholtz [D08-B17], Kelvin [D08-B18].
- **19th-century applied:** Rankine [D08-B96], Froude [D08-B98], Boussinesq [D08-B97], Strouhal [D08-B99], Rayleigh [D08-B19]–[D08-B21].
- **19th-century interfacial:** Jurin [D08-B93], Young [D08-B95].
- **20th-century experimental:** Reynolds [D08-B22], Couette [D08-B102], Bénard [D08-B103], King [D08-B110].
- **20th-century theoretical:** Prandtl [D08-B23], [D08-B24], [D08-B104], Taylor [D08-B25]–[D08-B29], von Kármán [D08-B30], Kolmogorov [D08-B31], [D08-B32], Onsager [D08-B33], Lighthill [D08-B34], Smagorinsky [D08-B35].
- **20th-century compressible:** Hugoniot [D08-B100], de Laval [D08-B101], Prandtl [D08-B104], Meyer [D08-B105], Taub [D08-B37].
- **20th-century geophysical:** Rossby [D08-B113], Charney [D08-B114], Eady [D08-B115], Richardson [D08-B112].
- **20th-century stability:** Orr [D08-B107], Sommerfeld [D08-B106], Blasius [D08-B108], Kutta [D08-B109], Rayleigh [D08-B21].
- **21st-century mathematical:** Isett [D08-B36], De Lellis–Székelyhidi [D08-B118], Buckmaster et al. [D08-B119].

## 15.2 Authoritative textbooks

See §13.10 for the annotated textbook list. The core graduate texts are Landau–Lifshitz [D08-B41], Batchelor [D08-B40], Acheson [D08-B47], and Kundu–Cohen [D08-B44]. Specialized references include Schlichting–Gersten [D08-B42] (boundary layers), Pope [D08-B46] (turbulence), Davidson [D08-B51] (modern turbulence), Majda–Bertozzi [D08-B48] (vorticity), Pedlosky [D08-B60] and Vallis [D08-B61] (GFD), de Gennes et al. [D08-B62] (interfacial), Rezzolla–Zanotti [D08-B63] and Lichnerowicz [D08-B64] (relativistic), Boyd–Sanderson [D08-B65] (plasma), Anderson [D08-B52] and Liepmann–Roshko [D08-B54] (compressible), Bruus [D08-B72] (microfluidics), and Ferziger–Perić [D08-B66] (CFD).

## 15.3 Review articles and monographs

The Annual Review of Fluid Mechanics [D08-B88] publishes annual reviews of all major subfields; the Journal of Fluid Mechanics [D08-B89] and Physics of Fluids [D08-B90] are the primary research journals. Monographs that serve as comprehensive references include Pope [D08-B46], Monin–Yaglom [D08-B50], Schlichting–Gersten [D08-B42], and Vallis [D08-B61].

## 15.4 Historical and biographical sources

Darrigol's *Worlds of Flow* [D08-B55] is the definitive history of hydrodynamics from the Bernoullis to Prandtl. Coutanceau–Maurel's *Historical Bibliography of Hydrodynamics* [D08-B81] catalogs the primary sources. The original papers cited throughout this treatise are the primary historical record; secondary historical analysis is in Darrigol and Coutanceau–Maurel.

## 15.5 Experimental data sources and databases

ERCOFTAC [D08-B84] and QNET-CFD [D08-B85] are the primary CFD validation databases; NASA NTRS [D08-B86] archives historical NACA/NASA reports; IERS Conventions [D08-B87] provides geophysical reference parameters; CODATA 2022 [D08-B83] is the authoritative source for physical constants. The experimental data underlying the validation cases in Part 8 and Part 9 is drawn from these databases and from the primary experimental papers cited in Part 2 and Part 8.

## 15.6 Citation conventions and traceability notes

**Citation format:** All citations in this treatise use the key format [D08-Bnn], where nn is the entry number in `plan/BIBLIOGRAPHY.md`. The bibliography has 119 entries (B01–B119); entries B91–B119 were added in the Stage-3 gap-fill audit (2026-11-24) to close named-but-uncited works flagged in the Installment 01/02 continuity records.

**Evidence levels:** Each claim carries an epistemic level tag (A–E) per STANDARDS_ADDENDUM §S2:
- **A** — established law, verified by experiment and/or rigorous proof
- **B** — well-supported theory or engineering correlation with known accuracy limits
- **C** — current research, partially validated, or model-dependent
- **D** — speculative or extrapolated beyond verified range
- **E** — conjecture or unconfirmed hypothesis

**Uncited primary sources:** Three primary sources are flagged but remain uncited because they are not in `plan/BIBLIOGRAPHY.md`:
1. **Hiemenz 1911 / Homann 1936** — stagnation-flow similarity solutions cited at Level B in Inst-04 §4.9; provenance is standard textbooks [D08-B42], [D08-B43], [D08-B44]. Gap-fill candidate for a future bibliography revision.
2. **Arnold stability theorem** — invoked at Level B in Inst-04 §4.10 and Inst-07 §7.10.1; no bibliography key exists. Gap-fill candidate.
3. **Rayleigh 1917** — collapse-time formula cited at Level B in Inst-08 §7.14.2 to textbooks [D08-B38], [D08-B40], [D08-B44]; the primary source "On the pressure developed in a liquid during the collapse of a spherical cavity" (Philosophical Magazine 34, 94–98) is not in the bibliography. Gap-fill candidate.

These flags are carried forward in `00_metadata.json` `known_limitations` for the audit stage to resolve — either by adding bibliography entries or by confirming the textbook citations are sufficient.

**Cross-domain citations:** References to other physics domains (D01, D04, D06, D07, D09, D10, D16, D17, D29, D31–D38, D41, D42, D49, D50) appear as plain domain codes in the text (e.g., "detail → D38", "→ D07"); they are pointers to the authoritative treatises for those domains, not bibliography keys, and carry no [D08-Bnn] citation.

**Errata:** Inst-02 §2.17 errata remain applied: J.I. Bernoulli's *Hydraulica* is cited as 1743 [D08-B94] (not 1732 as sometimes misdated); Kirchhoff 1868 claim is unverified and not cited; Hugoniot's work is cited as 1887–89 [D08-B100]; Richardson's *Weather Prediction by Numerical Process* is 1922 [D08-B112].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        08 — Fluid Mechanics and Hydrodynamics
CURRENT DOCUMENT ID:   PHYS-D08
CURRENT PART:          15 (§15.6) — Bibliography consolidation; PROSE COMPLETE
CURRENT CHAPTER:       Parts 9–15 — Applications, Advanced Topics, Comparative
                       Analysis, Open Problems, Reference Archive, Synthesis,
                       Bibliography
COMPLETED SECTIONS:    Part 1 §§1.1–1.8; Part 2 §§2.1–2.17; Part 3 §§3.1–3.16;
                       Part 4 §§4.1–4.16; Part 5 §§5.1–5.14; Part 6 §§6.1–6.14;
                       Part 7 §§7.1–7.17; Part 8 §§8.1–8.8; Part 9 §§9.1–9.10;
                       Part 10 §§10.1–10.12; Part 11 §§11.1–11.10; Part 12
                       §§12.1–12.10; Part 13 §§13.1–13.10; Part 14 §§14.1–14.6;
                       Part 15 §§15.1–15.6 — ALL 15 PARTS PROSE-COMPLETE
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    none — prose-complete; audit stage is next
APPROXIMATE WORD COUNT: 12,722 this installment (wc -w; inflated by Part 13
                       reference tables); cumulative 73,685 verified by
                       wc -w across all 9 installments and stored in
                       00_metadata.json
SOURCES CONSULTED:     [D08-B1] Archimedes; [D08-B2] Torricelli;
                       [D08-B3] Pascal; [D08-B4] D. Bernoulli;
                       [D08-B5] d'Alembert; [D08-B6] Euler 1757;
                       [D08-B7] Euler 1771; [D08-B8] Clairaut;
                       [D08-B9] Lagrange; [D08-B10] Laplace;
                       [D08-B11] Navier; [D08-B12] Cauchy; [D08-B13]
                       Poisson; [D08-B14] Saint-Venant; [D08-B15] Green;
                       [D08-B16] Stokes; [D08-B17] Helmholtz;
                       [D08-B18] Kelvin; [D08-B19]–[D08-B21] Rayleigh;
                       [D08-B22] Reynolds; [D08-B23]–[D08-B24] Prandtl;
                       [D08-B25]–[D08-B29] Taylor; [D08-B30] von Kármán;
                       [D08-B31]–[D08-B32] Kolmogorov; [D08-B33] Onsager;
                       [D08-B34] Lighthill; [D08-B35] Smagorinsky;
                       [D08-B36] Isett; [D08-B37] Taub; [D08-B38] Lamb;
                       [D08-B39] Batchelor 1953; [D08-B40] Batchelor 1967;
                       [D08-B41] Landau–Lifshitz; [D08-B42]
                       Schlichting–Gersten; [D08-B43] White;
                       [D08-B44] Kundu–Cohen; [D08-B45] Chorin–Marsden;
                       [D08-B46] Pope; [D08-B47] Acheson; [D08-B48]
                       Majda–Bertozzi; [D08-B49] Tennekes–Lumley;
                       [D08-B50] Monin–Yaglom; [D08-B51] Davidson;
                       [D08-B52] Anderson 2003; [D08-B53] Anderson 2016;
                       [D08-B54] Liepmann–Roshko; [D08-B55] Darrigol;
                       [D08-B56] Truesdell–Bharatha; [D08-B57]
                       Drazin–Reid; [D08-B58] Chandrasekhar; [D08-B59]
                       Joseph; [D08-B60] Pedlosky; [D08-B61] Vallis;
                       [D08-B62] de Gennes et al.; [D08-B63]
                       Rezzolla–Zanotti; [D08-B64] Lichnerowicz;
                       [D08-B65] Boyd–Sanderson; [D08-B66] Ferziger–Perić;
                       [D08-B67] Versteeg–Malalasekera; [D08-B68]
                       Tannehill–Anderson–Pletcher; [D08-B69] Van Dyke;
                       [D08-B70] Merzkirch; [D08-B71] Raffel et al.;
                       [D08-B72] Bruus; [D08-B73] Smits; [D08-B74] Ottino;
                       [D08-B75] Bejan; [D08-B76] Betchov–Criminale;
                       [D08-B77] Milne-Thomson; [D08-B78] Kuethe–Chow;
                       [D08-B79] Saad; [D08-B80] Whitham; [D08-B81]
                       Coutanceau–Maurel; [D08-B82] Lighthill 2006;
                       [D08-B83] CODATA 2022; [D08-B84] ERCOFTAC;
                       [D08-B85] QNET-CFD; [D08-B86] NASA NTRS;
                       [D08-B87] IERS 2010; [D08-B88]–[D08-B90] journals;
                       [D08-B91] Hero; [D08-B92] Galileo; [D08-B93] Jurin;
                       [D08-B94] J. I. Bernoulli; [D08-B95] Young;
                       [D08-B96] Rankine; [D08-B97] Boussinesq;
                       [D08-B98] Froude; [D08-B99] Strouhal;
                       [D08-B100] Hugoniot; [D08-B101] de Laval;
                       [D08-B102] Couette; [D08-B103] Bénard;
                       [D08-B104] Prandtl 1907; [D08-B105] Meyer;
                       [D08-B106] Sommerfeld; [D08-B107] Orr;
                       [D08-B108] Blasius; [D08-B109] Kutta;
                       [D08-B110] King; [D08-B111] Taylor 1915;
                       [D08-B112] Richardson; [D08-B113] Rossby;
                       [D08-B114] Charney; [D08-B115] Eady;
                       [D08-B116] Obukhov; [D08-B117] Chorin 1968;
                       [D08-B118] De Lellis–Székelyhidi; [D08-B119]
                       Buckmaster et al.
NEW WORK:                  Parts 9–15 in full; glossary, equation index,
                       symbol index, constants table, SI conversions,
                       dimensionless-number table, timeline, scientists
                       table, facility list, textbook annotations,
                       synthesis, bibliography consolidation
PROSE STATUS:              PROSE-COMPLETE — all 15 parts written across 9
                       installments; no further prose installments planned
CROSS-REFERENCES CREATED:  D01 (classical mechanics), D04 (dimensional
                       analysis, measurement), D06 (thermodynamics), D07
                       (statistical mechanics), D09 (continuum mechanics),
                       D10 (acoustics), D16/D17 (relativity), D29
                       (superfluid hydrodynamics), D31–D35 (astrophysical
                       fluids), D36 (plasma physics), D37 (geophysics),
                       D38 (biomedical flows), D41 (metrology), D42 (CFD),
                       D49/D50 (chaos, nonlinear dynamics)
UNRESOLVED RESEARCH QUESTIONS: turbulence closure (§12.1); Navier–Stokes
                       existence and smoothness (§12.2); transition prediction
                       (§12.3); intermittency and anomalous scaling (§12.4);
                       wall-bounded turbulence control limits (§12.5);
                       multiphase closures (§12.6); rarefied-flow continuum
                       breakdown (§12.7); relativistic/quantum hydrodynamic
                       frontiers (§12.8); data-driven turbulence modeling
                       validation (§12.9); geophysical parameterization and
                       predictability (§12.10)
KNOWN ERRORS REQUIRING REVIEW: Carried forward: Hiemenz 1911 / Homann 1936
                       stagnation-flow solutions, Arnold stability theorem,
                       and Rayleigh 1917 collapse-time paper remain uncited
                       primary sources — flagged in §15.6 for Part-15
                       gap-fill but not resolvable without bibliography
                       keys. All citations in this installment use verified
                       plan/BIBLIOGRAPHY.md keys; no new uncited attributions
                       introduced. Level B/C tags on engineering correlations
                       retained; relativistic, plasma, quantum-fluid, and
                       data-driven sections are explicitly previews. Inst-02
                       §2.17 errata remain applied.
EXACT NEXT GENERATION TASK: Run independent audit per STANDARDS_ADDENDUM
                       §S4: execute standards/AUDIT_PROMPT.md against
                       PHYS-D08 (all 9 installments + plan/ + 00_metadata.json)
                       and write audit/PHYS-D08_AUDIT.md with severity
                       classifications CRITICAL/MAJOR/MODERATE/MINOR and
                       sections A–G. Specifically verify: (1) all [D08-Bnn]
                       citation keys resolve to plan/BIBLIOGRAPHY.md entries;
                       (2) no fabricated references or values; (3) evidence
                       levels applied consistently; (4) the three uncited
                       primaries (Hiemenz/Homann, Arnold, Rayleigh 1917) are
                       correctly flagged; (5) word counts in 00_metadata.json
                       match wc -w output; (6) TOC coverage of Parts 1–15
                       complete with no drift. After audit, apply corrections
                       as new installments or errata files per §S4 — never
                       silent edits.
```
