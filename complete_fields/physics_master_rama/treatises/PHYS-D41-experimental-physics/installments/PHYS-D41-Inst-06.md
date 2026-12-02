---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,000 (this installment; cumulative ~43,400 in continuity record)"
completion_status: "IN PROGRESS — Installment 6 (of 11 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Beam/vacuum/cryogenic concepts (Part 3 §§3.8–3.9);"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,000 (this installment; cumulative ~43,400 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 11 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Beam/vacuum/cryogenic concepts (Part 3 §§3.8–3.9);
                        statistics catalog content (Part 4 §§4.1–4.14);
                        detector equations (Part 5 §§5.1–5.9)
PRIMARY SUBJECTS:       Beam equations (normalized emittance, Twiss parameters,
                        dispersion/chromaticity, acceptance, brightness); vacuum
                        equations (mean free path, Knudsen regimes, molecular-flow
                        conductance, pumping-speed balance); cryogenics equations
                        (radiative/conductive heat loads, Kapitza resistance,
                        refrigeration power, latent heat/boil-off); statistical
                        equations as Part-5 catalog entries; Part-5 equation
                        catalog table (§5.14) — Part 5 COMPLETE
RELATED DOMAINS:        PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D11, PHYS-D13, PHYS-D16,
                        PHYS-D18, PHYS-D20, PHYS-D23, PHYS-D26, PHYS-D27, PHYS-D29,
                        PHYS-D40, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Hamiltonian phase-space dynamics (D02 level), kinetic
                        theory of gases, radiative heat transfer (Stefan–Boltzmann),
                        statistics of counting experiments
EXPERIMENTAL REQUIREMENTS: This is the experimental-methods treatise; accelerator,
                        vacuum, and cryogenics practice is cited, not re-performed
                        (beam dynamics depth → D45; cryogenic instrumentation → D40/D44)
PRIMARY SOURCES:        Knoll Radiation Detection and Measurement; Grupen & Shwartz
                        Particle Detectors; Green Physics of Particle Detectors;
                        Spieler Introduction to High Energy Physics Detectors;
                        Squires Practical Physics; CODATA 2018; PDG Review
SECONDARY SOURCES:      Leo Techniques for Nuclear and Particle Physics; Tavernier;
                        Fernow; Ferbel; Perkins HEP intro; Bevington & Robinson;
                        Taylor Error Analysis; Cowan Statistical Data Analysis;
                        Feldman & Cousins PRD 57 (1998); JCGM GUM 100:2008;
                        JCGM VIM 200:2012
KNOWN LIMITATIONS:      Installments 7–11 pending; Parts 6–15 incomplete; beam/
                        vacuum/cryogenics parameter values are typical-class
                        Level B/C (no instrument-cited measurements); beam dynamics
                        formalism is stated at D41 level — lattice design and
                        collective effects defer to D45; the Lutz et al. 1988
                        silicon-microstrip source (B24) remains flagged-not-cited
NEXT INSTALLMENT:       PHYS-D41-Inst-07.md (Part 6 Theoretical Frameworks &
                        Models: measurement-as-process, POVM engineering level,
                        calibration theory, detector response models, noise
                        frameworks, frequentist/Bayesian/blind-analysis frameworks,
                        data preservation, experimental program model)
```

**Installment:** 06 · **Parts covered:** Part 5 §§5.10–5.14 (beam equations, vacuum equations, cryogenics equations, statistical equations as catalog entries, and the §5.14 equation catalog table) — Part 5 **COMPLETE** · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Beam-optics formulas (emittance invariance, Twiss relations), kinetic-theory vacuum relations, and the Stefan–Boltzmann law are Level A; numerical parameter values (emittances, conductances, Kapitza conductances, latent heats, outgassing rates) are typical-class Level B/C unless a primary source is cited. The silicon-microstrip primary source [D41-B24] remains deliberately uncited — pagination unverified.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (continued)

Installment 05 completed the detector-response catalog (§§5.4–5.9). This installment closes Part 5: the *environmental* equations — the beam phase-space relations that set what a source can deliver (§5.10), the vacuum relations that set how far particles travel before interacting (§5.11), and the cryogenic relations that set the thermal environment (§5.12) — followed by §5.13, which registers the statistical formulas as Part-5 catalog entries (their derivations live in Part 4, not here), and §5.14, the consolidated equation catalog table for the entire part.

## 5.10 Beam equations: normalized emittance, Twiss parameters, dispersion, acceptance, brightness

The concepts of §3.8 are here expressed as equations. Beam dynamics at the design level — lattice functions, synchrotron motion, collective effects — belongs to D45; this section states only the relations an experimentalist needs to predict beam size, divergence, transport limits, and brightness at the interaction point.

**Normalized emittance.** The geometric (unnormalized) rms emittance in one transverse plane is

ε_x = √(⟨x²⟩⟨p_x²⟩ − ⟨x·p_x⟩²)/p_z,

the covariance determinant of the beam distribution divided by the longitudinal momentum, with units of length × angle (m·rad or mm·mrad). Under acceleration the geometric emittance shrinks as 1/(βγ) while the *normalized* emittance

ε_n = βγ·ε,

(with β = v/c, γ the Lorentz factor) is invariant under ideal acceleration and RF bunching — it is the conserved figure of merit quoted for linac and collider beams. Convention matters: rms emittance, 95%-containment emittance, and "core" emittance differ by distribution-shape factors of order unity (Level B; Green [D41-B36], Fernow [D41-B39], Perkins [D41-B44]). Under Liouville transport ε_n can only grow — via scattering, space charge, or lattice imperfections — never shrink; this monotonicity is the reason injector emittance is a hard budget upstream of every experiment.

**Twiss parameters and beam size.** The Courant–Snyder formalism describes the beam envelope through a focusing lattice with three functions of position s: α(s), β(s), γ(s), constrained by α² + βγ = 1. The transverse rms beam size and divergence at position s are

σ_x(s) = √(ε_x·β_x(s)),      σ_{p_x}/p_z(s) = √(ε_x/β_x(s)),

with the product σ_x·σ_{p_x}/p_z = ε_x fixed — squeezing the beam in position necessarily broadens its angular spread. The β-function has units of length and acts as a "local focal length" for the beam envelope: at a lattice waist β is minimum and the beam is smallest and most parallel; at a focus β → 0 in the ideal limit, σ_x → 0 and divergence → ∞, bounded in practice by the finite emittance. For an ultrarelativistic beam βγ ≈ γ, and the *geometric* emittance entering these formulas is ε = ε_n/γ — the same normalized emittance produces a geometrically smaller phase-space ellipse at higher energy, which is why high-energy colliders achieve micron-scale spots from micron-scale normalized emittances (Level A algebra; parameter values Level B).

**Dispersion and chromaticity.** Particles carry a momentum spread δ = Δp/p around the design momentum. *Dispersion* D(s) = dx/dδ [m] quantifies the position offset of an off-momentum particle; at a dispersion-free interaction point (D = 0 achieved by lattice correction) all momentum classes overlap at the same spot. *Chromaticity* ξ_x = ∂Q_x/∂δ quantifies the momentum dependence of the betatron tune Q_x; nonzero chromaticity makes the beam's focusing strength momentum-dependent and limits the achievable momentum acceptance — it is corrected in rings by sextupole magnets and in transport lines by achromatic lattice design (Level A formalism; design practice → D45, Grupen & Shwartz [D41-B31], Green [D41-B36]).

**Acceptance.** Two senses must be kept distinct (the homonym was flagged in §3.8): *beam acceptance* is the phase-space area a transport line admits — for a simple horizontal acceptance with position limit x_max and angular limit θ_max at a plane with Twiss β, the acceptance A ≈ x_max·θ_max in (m·rad) units, compared against the beam emittance to decide whether the beam is transportable or scraped; *detector acceptance* is the geometric/kinematic coverage of the detector for event selection (§3.3). A beam is transmitted only if its emittance fits inside the line acceptance — the aperture/scraping relation A_line vs ε_beam is the first thing checked in any beamline design (Level A).

**Brightness.** The beam brightness (or normalized brightness)

B_n = I/(ε_{n,x}·ε_{n,y}),

with I the beam current and ε_n the normalized emittances in each plane, measures current density per unit phase-space volume — units A/(mm·mrad)² classically, or A/(μm·rad)² for normalized units. Brightness is the conserved-under-ideal-transport figure of merit for applications needing flux in a small spot: colliders, free-electron lasers, and focused secondary beams. Because Liouville forbids increasing phase-space density, brightness can only be *spent* (by scraping, collimation, or divergence) never created — which is why source brightness is a hard ceiling on everything downstream (Level A; Fernow [D41-B39], Perkins [D41-B44], D45 boundary).

**Worked Example 6.1 — interaction-point beam size for a 7 TeV proton beam.** *Given:* proton beam energy E = 7 TeV (LHC-class), proton rest energy m_p c² = 0.938 GeV/c², normalized emittance ε_n = 3 μm·rad (rms convention, typical-class Level B — actual LHC values vary by run and filling scheme), β-function at the interaction point β* = 0.55 m (typical LHC IP class, Level B illustrative).

*(a) Lorentz factor and geometric emittance.* γ ≈ E/mc² = 7000/0.938 ≈ 7463 (β ≈ 1, βγ ≈ 7463).
ε = ε_n/(βγ) = 3×10⁻⁶ m·rad / 7463 = 4.02×10⁻¹⁰ m·rad.

*(b) Spot size at the IP.* σ_x = √(ε·β*) = √(4.02×10⁻¹⁰ m·rad × 0.55 m) = √(2.21×10⁻¹⁰ m²) = 1.49×10⁻⁵ m ≈ 14.9 μm. ✓ This is the correct order for LHC collision spots (~15 μm class); the famous "micron beams" are normalized emittances divided by γ ≈ 7500.

*(c) Angular spread.* σ_{p_x}/p_z = √(ε/β*) = √(4.02×10⁻¹⁰/0.55) = √(7.31×10⁻¹⁰) = 2.70×10⁻⁵ rad = 27 μrad — the beam divergence at the waist, and the angular acceptance any downstream element must provide. Unit check: ε/β* has units (m·rad)/m = rad (dimensionless) → √ gives dimensionless slope = rad. ✓ σ_x·(σ_p/p) = 14.9 μm × 27 μrad = 4.02×10⁻¹⁰ m·rad = ε. ✓ The product rule reproduces ε exactly — a built-in consistency check.

*(d) Brightness scale.* For I = 0.5 A of stored beam with ε_nx = ε_ny = 3 μm·rad: B_n = 0.5/(3×10⁻³ mm·mrad)² = 0.5/(9×10⁻⁶) ≈ 5.6×10⁴ A/(mm·mrad)² — illustrating that collider brightness values are enormous precisely because emittances are tiny; the physics is that *geometric* brightness B = I/(ε_x ε_y) with ε = ε_n/γ is γ² larger. (Level B illustrative values; algebra Level A.)

**Longitudinal emittance and bunch length.** The transverse treatment above has a longitudinal counterpart: particles also spread in (z, p_z − p_z0) phase space, with a *longitudinal* (or energy) emittance ε_L and an energy spread δ_E = ΔE/E. For a relativistic beam the longitudinal emittance is conventionally quoted in eV·s (bunch energy spread × bunch duration), and the two are related through the RF system: a linac or ring compresses the bunch temporally at the price of increased energy spread, and vice versa — the product is bounded by the same Liouville argument as the transverse case. For fixed-target and collider experiments the longitudinal parameters enter through the *bunch length* σ_z (interaction-vertex spread along the beam axis — the "z-vertex" resolution of collider detectors is ultimately set by σ_z, Level B) and through the *energy spread* δ (which convolves with the cross-section measurement — Part 4 §4.3 error propagation applies). Synchrotron radiation in storage rings adds a *quantum-excited* equilibrium emittance and energy spread that scale with bending radius and beam energy; that floor, not the injector emittance, limits many light-source and collider beams — a concrete example of an environmental equation (synchrotron radiation power P ∝ E⁴/(ρ²m⁴)) constraining experimental design, treated in Part 7 and deferred for depth to D45 (Level B; Green [D41-B36], Perkins [D41-B44]).

**Figure 5.2 — Twiss ellipse transport and the interaction-point waist.** A two-panel schematic. (Left) The (x, p_x/p_z) phase plane at three positions along a beamline: at a lattice point with large β the ellipse is wide in x and narrow in angle; at the interaction-point waist (β* minimum) the ellipse is narrowest in x and widest in angle — same area π·ε throughout (Liouville). Arrows indicate transport through focusing quadrupoles (β oscillates with the betatron wavelength). (Right) A longitudinal view of the IP region showing the β(s) function dipping to β* at s = 0 with the σ_x(s) = √(εβ(s)) envelope drawn around the beam axis; a callout shows a particle with δ = Δp/p ≠ 0 displaced horizontally by D(s)·δ at a dispersive location and coincident with the design orbit at the IP where D = 0. The figure encodes the §5.10 logic: emittance = invariant area (§5.10.1), β-function = position-dependent shape (§5.10.2), dispersion = chromatic offset set to zero at the IP (§5.10.3), brightness = current per unit invariant area (§5.10.5). Cross-references: concepts introduced qualitatively in §3.8; accelerator applications in Part 8 §8.12 and Part 9; lattice design deferred to D45.

## 5.11 Vacuum equations: mean free path, conductance, pumping-speed balance

Experimental physics needs vacuum because the mean free path λ = 1/(nσ) must exceed the apparatus dimensions — particles (and beams) must travel collision-free. The gas-kinetic relations of §3.9 become equations here. Deep vacuum practice — pump selection, gauges, bake-out procedure, RGA diagnosis — is Part 8 §8.14; this section states the governing relations and the steady-state balance that determines achievable pressure.

**Mean free path and number density.** For a gas of number density n [m⁻³] and momentum-transfer/total collision cross-section σ [m²],

λ = 1/(nσ),      n = P/(k_B T),

so λ = k_B T/(P·σ). At T = 300 K and σ ≈ 4×10⁻¹⁹ m² for air (N₂-dominated) — a typical-class Level C value, since σ is energy- and species-dependent — the mean free path is λ ≈ 6.9×10⁻³/P[Pa]·... evaluating: λ = (1.38×10⁻²³ × 300)/(P × 4×10⁻¹⁹) = 1.04×10⁻²/P meters. Check the regimes: atmospheric P ≈ 10⁵ Pa → λ ≈ 10⁻⁷ m (continuum); P = 10⁻¹ Pa (rough vacuum) → λ ≈ 0.1 m; P = 10⁻⁶ Pa (high vacuum) → λ ≈ 10⁴ m; P = 10⁻⁹ Pa (UHV) → λ ≈ 10⁷ m — exceeding any laboratory apparatus, which is the quantitative definition of "collision-free" (Level A given σ; σ itself Level C typical).

**Knudsen regimes.** The Knudsen number Kn = λ/L, with L the apparatus size, partitions gas behavior: Kn ≪ 1 viscous/continuum flow (Navier–Stokes applies — convection and viscosity matter); Kn ~ 1 transition flow; Kn ≫ 1 *molecular flow*, where molecules fly wall-to-wall ballistically and never collide with each other. Below roughly 10⁻¹–10⁻² Pa in meter-scale apparatuses, molecular flow governs — which is why vacuum pumps are rated by *throughput* Q [Pa·m³/s] rather than by mass flow, and why gas transport is set by geometry and molecular speed, not by fluid viscosity (Level A; Squires [D41-B41], Knoll [D41-B29]).

**Molecular-flow conductance.** In molecular flow, the gas throughput through a component of conductance C [m³/s] driven by a pressure difference is

Q = C·ΔP,

and for a thin orifice of area A the conductance is

C_orifice = (1/4)⟨v⟩·A,      ⟨v⟩ = √(8k_B T/(πm)),

with ⟨v⟩ the mean molecular speed and m the molecular mass. Two consequences dominate practice: (a) conductance is *species-dependent* — lighter gases have higher ⟨v⟩ and higher C, so H₂ and He are transported and pumped differently from N₂ or H₂O, which is why residual gas analysis shows species-specific partial pressures behaving independently; (b) for a finite tube of diameter D and length L in molecular flow, C_tube ≈ C_orifice/(1 + (3/8)(L/D)·...) — the standard result scales as C_tube ∝ D³/L for long tubes, i.e., conductance falls steeply with length-to-diameter ratio, so "conductance-limited" components (narrow tubes, small ports) throttle the effective pumping speed at the experiment even when the pump itself is fast (Level A for the orifice formula; tube corrections Level B; Squires [D41-B41], Tavernier [D41-B38]).

**Pumping-speed balance.** The steady-state pressure is set by the balance between gas *load* Q_load [Pa·m³/s] — outgassing/desorption, permeation through walls and seals, real leaks, and (for beam systems) beam-induced desorption — and the *effective* pumping speed S_eff at the chamber, which combines pump speed S_pump and line conductance C in series:

P_base = Q_load/S_eff,      1/S_eff = 1/S_pump + 1/C.

The series formula is the quantitative statement that the *slowest* of pump and conductance dominates: a 1000 L/s pump behind a conductance-limited line delivers only the line's conductance. Total gas load is a sum over species and sources; the outgassing term decays after bake-out roughly as a power law in time (Level B; §3.9 and Part 8 §8.14 for the operational detail). The practical diagnostic: if pressure stalls above target after pumps are maxed, either Q_load is underestimated (a virtual leak or permeation source) or C is overestimated (a partially closed valve, a contaminated gauge) — pressure-versus-pump-speed curves distinguish the two (Level B practice).

**Worked Example 6.2 — pumping balance and collision-free path length.** *Given:* a stainless-steel vacuum chamber with wall area A_w = 2.0 m², baked 48 h at 150 °C. Post-bake outgassing rate q = 5×10⁻¹⁰ Pa·m³·s⁻¹·m⁻² (typical-class Level C for well-baked SS — §3.9 quotes the 10⁻¹²–10⁻¹³ range for *surface-normalized* rates after extended bake; the value used here is deliberately conservative, i.e., higher, to show margin). Pump: S_pump = 0.30 m³/s (300 L/s turbomolecular) behind a line of conductance C = 0.40 m³/s. Gas: N₂-dominated residual, T = 300 K, σ = 4×10⁻¹⁹ m².

*(a) Gas load.* Q_load = q·A_w = 5×10⁻¹⁰ × 2.0 = 1.0×10⁻⁹ Pa·m³/s. (Neglect permeation/leaks — stated assumption; add them linearly if present.)

*(b) Effective pumping speed.* 1/S_eff = 1/0.30 + 1/0.40 = 3.33 + 2.50 = 5.83 s/m³ → S_eff = 0.171 m³/s. The line conductance already costs ~43% of the pump speed.

*(c) Base pressure.* P_base = Q_load/S_eff = 1.0×10⁻⁹/0.171 = 5.8×10⁻⁹ Pa ≈ 4.4×10⁻¹¹ Torr — deep in the UHV regime.

*(d) Collision-free check.* n = P/(k_B T) = 5.8×10⁻⁹/(1.38×10⁻²³×300) = 1.4×10¹² m⁻³. λ = 1/(nσ) = 1/(1.4×10¹² × 4×10⁻¹⁹) = 1.8×10⁶ m. A particle crossing a 10 m apparatus has collision probability ≈ L/λ ≈ 5.6×10⁻⁶ per crossing — collision-free for all practical purposes. ✓ Unit checks: Q_load [Pa·m³/s] ÷ S [m³/s] = Pa ✓; n [Pa/(J/K·K) = Pa·s²/(kg·m²)... = m⁻³] ✓; 1/(nσ) = m ✓.

*Interpretation:* the result is only as good as the outgassing assumption — the dominant uncertainty is q, which is why UHV practice measures pressure *vs* time and *vs* pump speed rather than trusting a single number (Level B/C parameter values; algebra Level A). For beam lines, the analogous loss mechanism is beam–gas scattering: replacing σ by the relevant physics cross-section (~millibarn scale for beam–gas processes) converts λ into a beam-lifetime estimate — the method, not the number, transfers (Level B; D45 boundary).

## 5.12 Cryogenics equations: radiative and conductive heat loads, Kapitza resistance, refrigeration power, latent heat

Cryogenic operation (77 K LN₂ pre-cooling, 4.2 K LHe, λ-point 2.17 K superfluid, dilution-refrigerator mK) is governed by the same heat-transport equations as room-temperature thermal engineering, but in regimes where radiation, conduction through supports, and interfacial resistance dominate and convection is absent (vacuum, §5.11). The vocabulary was set in §3.9; here are the equations.

**Radiative heat load.** Between two blackbody-equivalent surfaces at temperatures T_h (hot) and T_c (cold), the net radiative power is the Stefan–Boltzmann difference

Q̇_rad = ε_eff·σ_SB·A·(T_h⁴ − T_c⁴),

with σ_SB = 5.670374419×10⁻⁸ W·m⁻²·K⁻⁴ (CODATA, Level A — [D41-B48]), A the exchange area, and ε_eff the *effective* emissivity. For T_c ≪ T_h the cold-side term is negligible and Q̇_rad ∝ T_h⁴ — the steep T⁴ law that makes room-temperature radiation the dominant load on any 4 K stage and motivates *radiation shields* at intermediate temperature (77 K shields intercept ~99% of the 300 K load: (77/300)⁴ ≈ 0.0043 of the unshielded load). Real surfaces are not black: polished metals have ε ~ 0.02–0.1, and multilayer insulation (MLI — alternating reflective foils and spacers) achieves effective ε_eff ~ 0.01–0.05 in practice, a factor ~20–100 reduction over a single surface; quoted ε_eff values are typical-class Level C since they depend on layer count, compression, and edge effects (Level A law; Level B/C values; Squires [D41-B41], Knoll [D41-B29]).

**Conductive heat load.** Heat conducted through mechanical supports, wiring, and residual gas (absent in vacuum) is

Q̇_cond = ∫ κ(T)·A/L · dT  →  Q̇_cond ≈ κ̄·(A/L)·(T_h − T_c),

where κ̄ is the temperature-averaged thermal conductivity of the support material over the span, A/L the geometric factor, and the integral form matters because κ(T) for metals and alloys varies by orders of magnitude between 300 K and 4 K (e.g., stainless steel κ drops from ~15 W·m⁻¹·K⁻¹ at 300 K to ~1 W·m⁻¹·K⁻¹ near 4 K — typical-class Level B values). Low-κ materials (austenitic stainless, G-10/FR-4 composites, manganin) and long/thin geometries minimize Q̇_cond; the design trade is mechanical stiffness vs thermal isolation, resolved per-support by the required load (Level A law; Level B/C material values).

**Kapitza resistance.** At the interface between a solid and liquid helium (or between dissimilar solids at low T), the thermal boundary resistance is anomalously large and *temperature-dependent*:

R_K = ΔT/Q̇   [K·m²·W⁻¹],      Q̇ = h_K·A·ΔT,

with h_K the Kapitza conductance typically ~10²–10⁴ W·m⁻²·K⁻¹ for helium interfaces — orders of magnitude below the bulk conductances of the adjoining materials. The microscopic origin is an acoustic-impedance mismatch: phonons in the solid cannot couple efficiently into the liquid's excitations. Kapitza resistance is why a detector must be *metallically bonded* or *sintered* to a cold finger rather than merely touching it, and why the thermal time constant of a bolometer is set as much by interface quality as by the absorber itself (Level B/C typical values; critical for TES/bolometer practice → D44, Irwin [D41-B26]).

**Refrigeration power and cryogen consumption.** A refrigerator removing heat Q̇_c at temperature T_c has a coefficient of performance bounded by the Carnot value COP ≤ T_c/(T_h − T_c) — at 4.2 K against a 300 K sink this bound is ~1.4%, so every milliwatt of cooling power costs ~70 mW of wall-plug power before real losses; real cryocoolers achieve a small fraction of Carnot, which is why cryogenic systems are power-hungry and heat-load budgeting is mandatory (Level A for Carnot; Level B for device performance). For bath cryogens, the steady consumption follows from latent heat:

ṁ = Q̇_load/L_v,      V̇ = ṁ/ρ,

with L_v the latent heat of vaporization (LHe-4: ~20.9 kJ/kg, ρ ≈ 125 kg/m³; LN₂: ~199 kJ/kg, ρ ≈ 808 kg/m³ — Level B typical values) and ρ the liquid density. Every watt of parasitic heat load becomes boil-off gas; for sealed systems the boil-off must be re-liquefied or replenished, and for recovery systems it is the inventory-loss rate. The superfluid phase below 2.17 K (λ-point) changes the transport physics — heat flows by quantum counterflow with effectively infinite thermal conductivity and the fountain effect drives superfluid up surfaces — which is why He-II baths are used for isothermalizing large experimental volumes but require special containment (Level A for the transition and phenomenology; operational detail Level B; Squires [D41-B41]).

**Worked Example 6.3 — liquid-helium boil-off rate.** *Given:* an open liquid-helium-4 bath at 4.2 K with measured parasitic heat load Q̇_load = 0.50 W (radiation + conduction, after MLI shielding and low-κ supports — typical of a well-designed small experiment, Level C). Properties: L_v = 20.9 kJ/kg = 2.09×10⁴ J/kg; ρ = 125 kg/m³.

*(a) Mass boil-off.* ṁ = Q̇/L_v = 0.50/2.09×10⁴ = 2.39×10⁻⁵ kg/s = 24 mg/s.

*(b) Volume boil-off.* V̇ = ṁ/ρ = 2.39×10⁻⁵/125 = 1.91×10⁻⁷ m³/s = 0.191 cm³/s.

*(c) Daily loss.* V̇·86400 s = 1.91×10⁻⁷ × 8.64×10⁴ = 0.0165 m³/day ≈ 16.5 L/day.

*Interpretation:* a 500 L bath loses ~3.3%/day — the correct order for a modestly shielded dewars (real dewars range from <1%/day for well-shielded large volumes to >10%/day for unshielded small ones — Level B/C). Unit checks: W/(J/kg) = kg/s ✓; (kg/s)/(kg/m³) = m³/s ✓. The same formula with LN₂ numbers (L_v = 199 kJ/kg) shows nitrogen boil-off is ~10× lower per watt — which is why LN₂ is the cheap workhorse for 77 K stages and LHe the expensive necessity below ~20 K. If the experiment instead runs a sealed bath with a recovery liquefier, Q̇_load is the *refrigeration capacity* the liquefier must supply, and the COP bound above sets its power draw — the two descriptions are the same physics seen from opposite ends (Level A/B).

*Microwave/Kapitza check (inline):* a bolometer with Kapitza conductance h_K = 500 W·m⁻²·K⁻¹ on a 1 mm² (10⁻⁶ m²) interface gives thermal conductance G_K = h_K·A = 5×10⁻⁴ W/K — a 1 μW signal pulse then produces ΔT = Q̇/G_K = 10⁻⁶/5×10⁻⁴ = 2 mK, easily resolvable above a 100 mK bath — illustrating why interface engineering, not bulk conductivity, often sets bolometer speed (Level C illustrative numbers; the mechanism is Level B).

## 5.13 Statistical equations as Part-5 catalog entries

Part 4 derived the statistical machinery in full — distributions (§4.1), estimators and the Cramér–Rao bound (§4.2), least squares and the χ² statistic (§4.4), maximum likelihood and Wilks' theorem (§4.5), Bayesian updating and credible intervals (§4.6), deadtime-corrected Poisson rates (§4.11), queueing and pileup (§4.12), and rare-event procedures including the trials factor, CLs, and Feldman–Cousins (§4.13). Under the Part-5 protocol every load-bearing formula must appear in the equation catalog; §5.13 therefore registers the canonical statistical equations *as catalog entries* with their symbols, units, validity, and cross-references, rather than re-deriving them. This subsection exists so that the §5.14 catalog table can cite a Part-5 subsection for every formula.

**Catalog entries (summary form):**

- *Poisson counting law* P(n|μ) = μⁿe^(−μ)/n! for counts in fixed intervals; variance = mean = μ. Valid for independent rare events; deadtime-corrected rate r_true = r_obs/(1 − r_obs·τ) (non-paralyzable) and r_o = r_t·e^(−r_t τ) (paralyzable) — Part 4 §4.11, Level A.
- *Gaussian error propagation / GUM law* u²(y) = Σ(∂f/∂xᵢ)²u²(xᵢ) + 2Σ(∂f/∂xᵢ)(∂f/∂xⱼ)u(xᵢ,xⱼ) — first-order propagation with covariance terms; Type A/Type B evaluation — JCGM GUM [D41-B45], VIM [D41-B46], Level A.
- *χ² statistic* χ² = Σᵢ[(yᵢ − f(xᵢ;θ))/σᵢ]²; goodness-of-fit p-value from χ² distribution with ν = N − p degrees of freedom; Δχ² = 1 region for one-parameter 1σ (frequentist) — Bevington & Robinson [D41-B43], Level A.
- *Cramér–Rao bound* Var(θ̂) ≥ 1/I(θ), I(θ) = −E[∂²lnL/∂θ²] — the information-theoretic floor on estimator variance; saturated by maximum-likelihood estimators asymptotically — Level A (derivation Part 4 §4.2).
- *Wilks' theorem* λ = 2ΔlnL asymptotically χ²-distributed with degrees of freedom equal to the number of parameters of interest — basis of likelihood-ratio confidence intervals — Level B (asymptotic conditions; small-sample breakdown documented in Part 4 §4.5).
- *Bayes' theorem* p(θ|x) ∝ p(x|θ)p(θ); posterior ∝ likelihood × prior; marginalization over nuisance parameters; credible intervals — Level A as probability calculus; the *choice* of prior is Level C/D judgment (Cowan [D41-B52], Part 4 §4.6).
- *Neyman–Pearson lemma* — the most powerful test at fixed significance α rejects when the likelihood ratio Λ = L(s+b)/L(b) exceeds a threshold set by the desired α; the α↔threshold mapping is computed from the background-only distribution — Level A as decision theory; its HEP implementation (CLs = p_{s+b}/(1−p_b), look-elsewhere trials factor, Feldman–Cousins unified intervals) is Level B with documented approximations — Part 4 §4.13, Cowan [D41-B52], Feldman & Cousins [D41-B53], PDG statistics review [D41-B54].
- *Fisher information for a Poisson rate* I(r) = T/r for N counts in time T → σ(r̂) = √(r/T) = √N/T — worked as Example 4.1 (Part 4); cataloged here for completeness.
- *Effective trials factor* N_eff for correlated scan regions and the global p-value p_global = 1 − (1 − p_local)^N_eff — Part 4 §4.13, Level B.

None of these is re-derived here; the catalog's function is *indexing*, and each entry names the Part-4 section where the derivation and assumptions live. The one caution repeated from Part 4: all frequentist coverage statements are *procedure* properties, not properties of any single interval — the distinction that generates most published misreadings of confidence intervals (Level A; PDG [D41-B54], Cowan [D41-B52]).

## 5.14 Equation catalog — consolidated Part-5 table

The following table registers every numbered equation family introduced in Part 5 (§§5.1–5.14). Columns: the canonical name/form, the governing symbols with units, the domain of validity and principal assumptions, and the treating subsection. Evidence levels follow the per-claim convention: the *functional form* of each entry is Level A or B (standard results with authoritative sources); numerical coefficients and typical-class parameter ranges are Level B/C as noted in the treating subsections. Cross-domain depth references are given where Part 5 deliberately states only the D41-level relation.

**Table 5.1 — Part-5 equation catalog.**

| # | Equation (canonical form) | Symbols & units | Validity / key assumptions | § |
|---|---------------------------|-----------------|----------------------------|---|
| 1 | F_tot = Πᵢ Fᵢ (noise-figure cascade); T_sys = T₁ + Σ Tᵢ/(G₁…Gᵢ₋₁) | F dimensionless; T in K | Cascaded linear two-ports; Friis formula (named reference lacks bibliography key — Part-15 gap) | 5.1 |
| 2 | SNR_q = 6.02·N + 1.76 dB (quantization SNR); DR = 20·log₁₀(FSR/V_LSB) | N bits; dB | Full-scale sine-wave input, no overload; Bennett Δ²/12 noise model | 5.2 |
| 3 | OSR = f_s/(2f_max); in-band quantization-noise improvement ≈ 10·log₁₀(OSR) dB | OSR dimensionless | Requires subsequent digital filtering to the signal band; noise-shaping variants differ | 5.2 |
| 4 | Bethe–Bloch: −dE/dx = K z²(Z/A)(1/β²)[½ln(2m_ec²β²γ²T_max/W²) − β² − δ/2] | K = 4πN_A r_e² m_e c² ≈ 0.307 MeV·cm²/g; T_max, W material parameters | Heavy charged particles, moderate γ; shell and density corrections at low/high energy | 5.3 |
| 5 | Photoelectric ∝ Z⁴–⁵/E³·⁵; Compton Klein–Nishina dσ/dΩ; pair-production threshold E_γ ≥ 1.022 MeV | cross-sections in barns/electronic units | Regime boundaries energy- and Z-dependent; see §5.3 for worked regime map | 5.3 |
| 6 | Compton edge E' = E_γ/[1 + (E_γ/m_ec²)(1 − cosθ)] | energies in consistent units | 180° backscatter kinematic limit | 5.3 |
| 7 | Bragg curve & range R ∝ E^b (b ≈ 1.5–1.8); straggling → Landau distribution for thin absorbers | R in g/cm² or cm | Stopping-power integration; Landau tail is non-Gaussian — do not fit thin-detector spectra with Gaussians | 5.3 |
| 8 | W = √[2ε_s(V_bi + V_R)/(qN_D)]; V_fd = qN_D d²/(2ε_s) | ε_s F/cm; N_D cm⁻³; V volts | Uniform one-sided abrupt junction; full depletion requires V_R ≥ V_fd | 5.4 |
| 9 | Q_coll = e·Σᵢ ΔVᵢ (Shockley–Ramo); N_eh = E_dep/W_pair; Q ≈ e·N_eh·η_coll | W_pair: Si 3.6 eV, Ge 77 K 2.96 eV, CZT ~4.2 eV | η_coll → 1 only for full depletion + uniform field; trapping reduces effective W_pair | 5.4 |
| 10 | Hecht: Q(d)/Q₀ = (μτE/d)[1 − exp(−d/(μτE))] | μτ cm²/V; d cm; E V/cm | Single-carrier-type trapping approximation; uniform field | 5.4 |
| 11 | v_d = μE (linear regime); σ_x = √(2D_T·t); W_gas ≈ 26–30 eV | D_T, D_L cm²/s; t s | Field-dependent saturation at high E; species/mixture dependent | 5.5 |
| 12 | M = exp(αd) [first Townsend]; M = e^{(α−η)d}/[1 − γ(e^{αd} − 1)] | α, η cm⁻¹; d cm; γ dimensionless | Single-electron avalanche; proportional regime M ≲ 10⁴; Geiger saturation beyond | 5.5 |
| 13 | dL/dx = S·(dE/dx)/[1 + k_B·(dE/dx)] (Birks); σ_E/E ≈ 1/√N_pe, N_pe = E·Y·ε_coll·QE | k_B g/(MeV·cm²); Y ph/MeV | Birks is phenomenological (Level B/C per material); photoelectron limit is a floor, not the total | 5.6 |
| 14 | G_PMT = δⁿ; APD gain with McIntyre excess-noise F(M); SiPM Q = N_fired·M_cell·e; DCR adds false counts | δ per stage; M_cell ~10⁶ | PMT: n ~ 8–14 dynodes; SiPM: Geiger-mode cells, cross-talk/DCR corrections | 5.7 |
| 15 | p_T = 0.3·B·R [GeV/c, T, m]; s = 0.3·B·L²/(8·p_T); θ₀ = (13.6 MeV/βpc)√(x/X₀)[1 + 0.038 ln(x/X₀)] | B tesla; R, L m; p GeV/c; θ₀ rad | Ultrarelativistic tracking; Highland formula — 13.6 MeV constant carried via PDG [D41-B54]; thin-target approximation | 5.8 |
| 16 | σ_E/E = a/√E ⊕ b ⊕ c/E; R_M = X₀·E_s/E_c (E_s = 21.2 MeV); containment ~20–25 X₀ EM | a, c energy units; b, c/E dimensionless | Sampling calorimetry; a stochastic, b constant, c electronics-noise term; e/h compensation for hadronic | 5.9 |
| 17 | ε_n = βγ·ε; σ_x = √(ε_x β_x); σ_{p_x}/p_z = √(ε_x/β_x); D(s) = dx/dδ; ξ = ∂Q/∂δ | ε m·rad; β(s) m; δ dimensionless | Ideal Hamiltonian transport (Liouville); rms vs containment conventions differ by O(1) factors | 5.10 |
| 18 | B_n = I/(ε_{n,x}·ε_{n,y}); A_accept ≈ x_max·θ_max (transport) | I A; ε_n mm·mrad | Brightness conserved under ideal transport; beam vs detector acceptance homonym (§3.8) | 5.10 |
| 19 | λ = 1/(nσ); n = P/(k_BT); Kn = λ/L; C_orifice = ¼⟨v⟩A; ⟨v⟩ = √(8k_BT/πm); Q = C·ΔP | λ m; σ m²; C m³/s; ⟨v⟩ m/s | Molecular flow (Kn ≫ 1); orifice formula exact, tube corrections Level B; σ typical-class | 5.11 |
| 20 | 1/S_eff = 1/S_pump + 1/C; P_base = Q_load/S_eff | S, C m³/s; Q Pa·m³/s | Steady state, single dominant species; Q_load = Σ sources (outgas+perm+leak+beam) | 5.11 |
| 21 | Q̇_rad = ε_eff·σ_SB·A·(T_h⁴ − T_c⁴); σ_SB = 5.670374419×10⁻⁸ W·m⁻²·K⁻⁴ | ε_eff dimensionless; A m²; T K | Gray-body exchange; MLI reduces ε_eff to ~0.01–0.05 (Level C) | 5.12 |
| 22 | Q̇_cond = κ̄·(A/L)·ΔT; Q̇ = h_K·A·ΔT (Kapitza); ṁ = Q̇/L_v; V̇ = ṁ/ρ | κ W·m⁻¹·K⁻¹; h_K W·m⁻²·K⁻¹; L_v J/kg | κ(T) strongly T-dependent — integrate; Kapitza h_K typical-class Level B/C | 5.12 |
| 23 | COP_Carnot = T_c/(T_h − T_c); dilution-fridge Q̇ ∝ T² (simplified) | dimensionless; Q̇ W | Carnot is an upper bound; dilution-fridge scaling approximate (Level C) | 5.12 |
| 24 | P(n|μ) = μⁿe^(−μ)/n!; u²(y) = Σc_i²u_i² + 2Σcov; χ² = Σ[(yᵢ−fᵢ)/σᵢ]² | Poisson counts; u units of y | Independent events, Gaussian propagation; catalog entry — derivations in Part 4 §§4.1–4.4 | 5.13 |
| 25 | Var(θ̂) ≥ 1/I(θ); λ = 2ΔlnL ~ χ²_ν (Wilks); p(θ|x) ∝ L·π(θ); CLs = p_{s+b}/(1−p_b); N_eff trials | θ dimensionless/parameter units | Asymptotic limits; coverage is a procedure property; see Part 4 §§4.2–4.13 | 5.13 |

**Catalog usage notes.** (i) Entries 1–2 involve named references (Friis 1944 noise-figure cascade; IEEE Std 1241 ENOB convention) that remain *named but uncited* — they have no bibliography keys and are flagged on the Part-15 citation-gap list; their formulas are stated here as standard practice at Level B. (ii) Entries 8–16 are the detector-response family treated in Installments 04–05; entries 17–22 are the environmental/beam family of this installment; entries 24–25 are the statistical family whose *derivations* live in Part 4 — the catalog registers, it does not re-derive. (iii) Where a coefficient is quoted without a primary measurement (W_pair, light yields, Birks k_B, Townsend α, h_K, ε_eff, outgassing q), it is a typical-class Level B/C value: correct order of magnitude, not an instrument citation. Pinning these to primary sources is a Part-15 bibliography task. (iv) The catalog is a *living* index: Part 7 phenomena and Part 8 practice will add operational formulas (e.g., trigger logic, DAQ throughput) under the same protocol.

**Part-5 closing statement.** With §5.14 the Part-5 equation catalog is complete: 25 numbered entries spanning signal chain (§5.1), quantization (§5.2), interactions (§5.3), semiconductor (§5.4), gas (§5.5), scintillator (§5.6), photodetector (§5.7), tracking (§5.8), calorimetry (§5.9), beam optics (§5.10), vacuum (§5.11), cryogenics (§5.12), statistics (§5.13), and the catalog itself (§5.14). Every formula is stated with symbols, units, assumptions, validity domain, and cross-references; every numerical coefficient is evidence-tagged. Part 5's role in the treatise is now fulfilled: Parts 6–8 will *use* these equations as the vocabulary of detector phenomenology, theoretical frameworks, and experimental practice.

---

# SESSION CONTINUITY RECORD — Installment 06

```
DOCUMENT:    PHYS-D41 Experimental Physics — Installment 06
STATUS:      COMPLETE (this file)
CUMULATIVE PROSE WORDS: ~43,419 (36,419 through Inst-05 + this
                installment; wc -w count recorded in 00_metadata.json
                and below after verification)

SECTIONS COVERED THIS INSTALLMENT:
  Part 5 §5.10  Beam equations (ε_n = βγ·ε, rms-emittance covariance
              definition, σ_x = √(εβ), σ_p/p = √(ε/β), dispersion
              D = dx/dδ, chromaticity ξ = ∂Q/∂δ, beam acceptance vs
              detector acceptance, brightness B_n = I/(ε_nx·ε_ny))
  Part 5 §5.11  Vacuum equations (λ = 1/(nσ), n = P/k_BT,
              Knudsen regimes, C_orifice = ¼⟨v⟩A, ⟨v⟩ = √(8kT/πm),
              Q = C·ΔP, 1/S_eff = 1/S_pump + 1/C, P_base = Q_load/S_eff)
  Part 5 §5.12  Cryogenics equations (Q̇_rad = εσA(T_h⁴−T_c⁴),
              Q̇_cond = κ̄(A/L)ΔT, Kapitza R_K = ΔT/Q̇ and h_K,
              Carnot COP bound, ṁ = Q̇/L_v, V̇ = ṁ/ρ, He-II superfluid
              transport noted)
  Part 5 §5.13  Statistical equations AS CATALOG ENTRIES (Poisson law,
              GUM propagation, χ², Cramér–Rao, Wilks, Bayes,
              Neyman–Pearson/CLs, trials factor — each pointing to its
              Part-4 derivation; no re-derivation)
  Part 5 §5.14  Equation catalog Table 5.1 — 25 numbered entries covering
              ALL of Part 5 §§5.1–5.14 with symbols/units/validity/
              cross-refs; usage notes flag named-but-uncited references
              and typical-class coefficients

PART 5 STATUS: COMPLETE (§§5.1–5.14 all treated).

WORKED EXAMPLES ADDED: 6.1 IP beam size for 7 TeV proton (γ≈7463,
  ε_n=3 μm·rad → ε=4.02e-10 m·rad, β*=0.55 m → σ_x≈14.9 μm,
  σ_p/p≈27 μrad, product check reproduces ε; B_n≈5.6e4 A/(mm·mrad)²
  at I=0.5 A); 6.2 vacuum pumping balance (q=5e-10 Pa·m³/s/m², A_w=2 m²,
  S_pump=0.30, C=0.40 m³/s → S_eff=0.171, P_base=5.8e-9 Pa, λ=1.8e6 m,
  collision probability ~5.6e-6 per 10 m crossing); 6.3 LHe boil-off
  (Q̇=0.50 W → ṁ=24 mg/s → V̇=0.191 cm³/s → ~16.5 L/day ≈ 3.3%/day of
  500 L; inline Kapitza check: h_K=500 W/m²K on 1 mm² → G_K=5e-4 W/K,
  1 μW → ΔT=2 mK).

FIGURES: Figure 5.2 described — Twiss ellipse transport (three phase-
  plane snapshots showing area-invariant ellipse breathing, IP waist,
  dispersion offset D·δ callout). See §5.10.

IMPORTANT EQUATIONS ADDED (cataloged in Table 5.1, entries 17–23):
  ε = √(⟨x²⟩⟨p_x²⟩−⟨xp_x⟩²)/p_z; ε_n = βγ·ε;
  σ_x = √(ε_xβ_x); σ_{p_x}/p_z = √(ε_x/β_x); α²+βγ=1;
  D(s) = dx/dδ; ξ = ∂Q/∂δ; B_n = I/(ε_nx·ε_ny);
  λ = 1/(nσ); n = P/(k_BT); Kn = λ/L;
  C = ¼⟨v⟩A; ⟨v⟩ = √(8k_BT/πm); Q = C·ΔP;
  1/S_eff = 1/S_pump + 1/C; P_base = Q_load/S_eff;
  Q̇_rad = ε_effσ_SB·A(T_h⁴−T_c⁴); Q̇_cond = κ̄(A/L)ΔT;
  R_K = ΔT/Q̇; Q̇ = h_K·A·ΔT; COP ≤ T_c/(T_h−T_c);
  ṁ = Q̇/L_v; V̇ = ṁ/ρ.

IMPORTANT CONCEPTS ESTABLISHED: rms vs containment emittance
  conventions; geometric vs normalized emittance (βγ scaling);
  β-function as local focal length; product rule σ_x·σ_p/p = ε as
  built-in check; dispersion-free IP requirement; beam vs detector
  acceptance homonym operationalized; brightness as spend-only
  resource; Knudsen-number regime boundaries; species-dependent
  molecular-flow conductance; conductance-limited effective pumping
  speed (series formula); pressure-vs-pump-speed diagnostics;
  T⁴ radiation law and 77 K shield intercept (~0.4% residual);
  κ(T) integration for supports; Kapitza resistance as interface
  bottleneck for bolometers; Carnot bound on cryocooler COP;
  latent-heat boil-off accounting; statistics cataloged not
  re-derived (indexing function of §5.13/§5.14).

CROSS-REFERENCES CREATED: D02 (Liouville/Hamiltonian transport);
  D04/D45 (beam dynamics, lattice design, accelerator practice —
  D41 states IP-level relations only); D06/D07 (heat transport,
  kinetic theory); D13/D27 (κ(T) of alloys, cryogenic detectors);
  D40 (cryogenic instrumentation, dosimetry cryostats);
  D42 (vacuum/cryogenic simulation); D44 (TES/bolometer/SQUID
  thermal interfaces, Kapitza engineering); D11 (blackbody
  radiation formalism); Part 8 §8.14 (vacuum practice), §8.12
  (accelerator context); Part 7 (phenomena using these environments).

UNRESOLVED RESEARCH QUESTIONS / CITATION GAPS (carried forward):
  B24 (Lutz 1988) still flagged-not-cited; Friis 1944 noise-figure
  cascade and IEEE Std 1241 ENOB now appear in catalog Table 5.1
  entry 1–2 as named-but-uncited — added to Part-15 gap list;
  Kendall queueing, SRIM, McIntyre excess-noise theory remain
  named-but-uncited; all beam/vacuum/cryogenics numerical values
  (ε_n = 3 μm·rad, β* = 0.55 m, σ = 4e-19 m², q = 5e-10, h_K =
  500, L_v, ρ, ε_eff = 0.03-class) are typical-class Level B/C —
  no instrument-cited measurements; worked examples 6.1–6.3 use
  illustrative parameters (verified algebra and unit checks);
  dilution-fridge Q̇ ∝ T² scaling flagged Level C approximation;
  gas-tube conductance correction formula stated qualitatively
  (exact form needs verification before formal citation — flagged).

KNOWN ERRORS REQUIRING REVIEW: none flagged; arithmetic double-
  checked (γ = 7000/0.938 ≈ 7463; ε = 4.02e-10 m·rad; σ_x = 14.9 μm;
  σ_p/p = 27 μrad; product = ε; S_eff = 0.171 m³/s; P_base = 5.8e-9 Pa;
  λ = 1.8e6 m; ṁ = 24 mg/s; V̇ = 16.5 L/day ≈ 3.3%/day; MLI shield
  residual (77/300)⁴ ≈ 0.43%).

EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-07.md covering
  Part 6 Theoretical Frameworks & Models per TOC §Part 6 (6.1
  measurement as physical process; 6.2 POVM at engineering level;
  6.3 calibration theory — transfer vs intrinsic standards,
  realization chain; 6.4 detector response models — pulse shapes,
  resolution functions, efficiency curves, simulation-as-model →
  D42; 6.5 noise frameworks — AWGN, flicker, shot-noise-limited,
  quantum-limited/SQL preview → D15; 6.6 frequentist framework —
  coverage, p-values, Neyman–Pearson, CLs; 6.7 Bayesian framework —
  priors, posteriors, marginalization, hierarchical models; 6.8
  blind analysis and registered-report frameworks; 6.9 data
  preservation/reproducibility — DPHEP levels [D41-B56]; 6.10 the
  experimental-program model design→commission→calibrate→operate→
  reduce→publish→preserve). Estimated ~6,000–7,000 words; Part 6
  may need two installments (Inst-07 §§6.1–6.5, Inst-08 §§6.6–6.10)
  depending on length — decide at drafting and record in the
  continuity record. Part 7 begins after Part 6 completes.
  Keep B24 uncited; keep named-but-uncited list current in
  metadata notes; update TOC_AND_ALLOCATION.md installment table
  to reflect the actual Parts-per-installment mapping (it is stale
  from the original plan — Inst-05/06 shifted coverage).
```

---

*End of Installment 06. Part 5 COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
