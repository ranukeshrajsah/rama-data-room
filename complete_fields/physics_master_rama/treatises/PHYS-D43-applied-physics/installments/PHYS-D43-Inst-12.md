---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (REVISED — see target-revision note below)"
actual_word_count: "7,107 (this installment; cumulative 91,261/75,000, ~121.7%)"
completion_status: "PROSE COMPLETE — Installment 12 (of 12; Parts 12–15)."
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (REVISED — see target-revision note below)
ACTUAL WORD COUNT:      7,107 (this installment; cumulative 91,261/75,000, ~121.7%)
COMPLETION STATUS:      PROSE COMPLETE — Installment 12 (of 12; Parts 12–15).
                        Audit stage pending per STANDARDS_ADDENDUM S4.
TARGET-REVISION NOTE:   Cumulative actual words exceeded the 75,000 target during Inst-09–10.
                        The 75,000 figure is retained as the BLUEPRINT-standard tier value, not
                        as a hard ceiling; this final installment is written efficiently and
                        compressed (Part 13 archive uses compact tables; Part 15 condenses the
                        plan-stage bibliography rather than re-deriving it). ACTUAL MAPPING is
                        authoritative in 00_metadata.json.
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–11 complete through Inst-11 (full corpus: vocabulary, equations,
                        frameworks, phenomena, testing, applications, advanced Part A/B topics,
                        comparative analysis). Parts 12–15 assume the whole treatise.
PRIMARY SUBJECTS:       Part 12 Open Problems & Research Frontiers §§12.1–12.12 — quantified
                        fatigue uncertainty, first-principles friction/wear, corrosion
                        prediction, SHM POD reliability, digital-twin certification, AM
                        residual stress, creep-fatigue-environment, quantum sensing boundary,
                        autonomous NDE, human-factors quantification, grid-integration
                        boundary, climate-driven load extremes; Part 13 Reference & Technical
                        Archive §§13.1–13.10 — glossary, equation/symbol indices, standards
                        table, conversions, constants, timeline, scientists, data tables,
                        abbreviations; Part 14 Critical Synthesis §§14.1–14.6; Part 15
                        Bibliography §§15.1–15.4 — tiered annotated index of plan/
                        BIBLIOGRAPHY.md B1–B165
RELATED DOMAINS:        D01/D02/D03 (foundations), D09 (continuum), D26–D28 (materials), D41/D42
                        (experiment/computation), D13/D30/D44 (sensing boundary), D06/D08/D36
                        (energy boundary), D23/D29/D36/D45 (further boundary), D37/D38/D40
                        (environment/biomedical boundary)
MATHEMATICAL REQUIREMENTS: none new beyond Parts 1–11 (UQ/formal reliability already covered
                        in §10.17; this installment adds no new derivations)
EXPERIMENTAL REQUIREMENTS: none new (frontier topics describe needed programs, not performed work)
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md [D43-B1–B165] (all citations resolve to these keys)
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md [D43-B1–B165]; 00_metadata.json equations array as
                        machine-readable equation index; CODATA 2022 (BIPM) for §13.6 constants
KNOWN LIMITATIONS:      Frontier statements are research-level assessments (Level C/D where
                        practice is unsettled); Part 13 glossary compressed to ~180 terms vs the
                        ~250-term TOC estimate (efficiency directive); equation index delegates
                        per-equation detail to the 00_metadata.json equations array; Part 15 is
                        a condensed tiered index of the 165 plan-stage entries, not a re-keyed
                        bibliography; all carried flags from Insts-01–11 remain open for the
                        audit stage (Rosenthal, EN 1011-2, De Haller, ISO 21940, notation
                        reconciliations, creep-fatigue Level C, ~35+ Part-15 flags incl.
                        Inst-11's ISO 7206/ASTM F2077, ASME V&V 10/20, FAA/EASA policy docs,
                        Kalker tables, MIL-A-8870/ARP4754A, FMM, EBC/CMAS, AMB backup bearing,
                        POD-conditional crack-size distributions, ML UQ, FGM qualification,
                        AM Paris-constant scatter)
NEXT INSTALLMENT:       NONE — treatise prose complete. Next stage: independent audit per
                        standards/AUDIT_PROMPT.md (STANDARDS_ADDENDUM S4), then corpus_index
                        regeneration and status COMPLETE.
```

**Installment:** 12 (FINAL) · **Parts covered:** Part 12 Open Problems & Research Frontiers (§§12.1–12.12 — **PART 12 COMPLETE**), Part 13 Reference & Technical Archive (§§13.1–13.10 — **PART 13 COMPLETE**), Part 14 Critical Synthesis (§§14.1–14.6 — **PART 14 COMPLETE**), Part 15 Bibliography (§§15.1–15.4 — **PART 15 COMPLETE**). · **Evidence classification:** Levels A–E marked inline; frontier assessments predominantly Level C/D where the field itself is unsettled; reference/archive material is descriptive (Level A/B for tabulated standard values).

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS

Part 12 identifies where the applied-physics program of Parts 1–11 is weakest and where active research is aimed. The pattern is consistent: *correlation-based engineering is mature; prediction across regimes is not.* Every open problem below is one where the empirical models of Part 5–7 have a domain of validity and the frontier is extending that domain without abandoning the test-and-validate discipline that makes engineering predictions trustworthy.

## 12.1 Predicting fatigue life with quantified uncertainty

The central open problem is that fatigue life is intrinsically stochastic: even under identical conditions, replicate specimens scatter by factors of 2–5 in life [Level B; Dowling B46, Modarres B82]. The frontier is not better curve-fitting but *uncertainty-aware prediction*: propagating the joint distribution of S–N parameters, defect populations, and load spectra through to a life distribution, then updating it with inspection data (the Bayesian defect-size conditioning of §10.17). Open sub-problems: (a) small-crack regimes where the Paris law underpredicts growth because crack-closure and microstructure dominate [Level C; Elber lineage flagged]; (b) multiaxial non-proportional loading where critical-plane models disagree by up to an order of magnitude [Level C; Fatemi & Socie B95]; (c) very-high-cycle fatigue (VHCF, >10⁷ cycles) where internal-inclusion initiation competes with surface initiation and the endurance-limit concept dissolves into a probabilistic threshold [Level B/C]; (d) digital-twin RUL prediction whose uncertainty must include model-form error, not just parameter scatter [Level C; §10.13].

## 12.2 First-principles prediction of friction and wear

Friction and wear remain the least predictive areas of engineering physics: Archard's law is dimensional analysis with an empirical constant; Amontons–Coulomb coefficients are measured, not derived. Atomistic simulation (molecular dynamics) can compute friction coefficients for model interfaces but cannot reach engineering length/time scales; Greenwood–Williamson-type asperity models capture roughness statistics but assume elastic contact of independent asperities [Level C/D; Hutchings B39, Johnson B44]. The frontier is multiscale coupling — atomistic junction mechanics feeding mesoscopic contact models feeding Archard-type wear laws — plus *in operando* surface-science measurement of tribofilms and third bodies (§7.1). A realistic near-term outcome is reduced scatter in wear coefficients and mechanism maps, not first-principles wear-life prediction [Level C].

## 12.3 Corrosion prediction in complex multi-material systems

Uniform corrosion rates are predictable (Faraday/Tafel, §5.7); localized attack is not. Pitting and crevice corrosion are stochastic, autocatalytic processes (the pH ~1–2 pit chemistry of §7.8) whose initiation depends on metastable events that are statistically rare; SCC couples electrochemistry, mechanics, and hydrogen transport in ways no single model captures; CUI (§10.6) is invisible until it is severe. Multi-material systems (bolted joints, weldments, AM interfaces, coating systems) add galvanic coupling and crevice geometries whose interaction terms are empirical. The frontier is probabilistic localized-corrosion modeling — pitting statistics over large area/time ensembles — plus coupled electrochemical–mechanical simulation for SCC [Level C; Evans B51, Fontana B52, Jones B53].

## 12.4 Structural health monitoring reliability (POD for in-service inspection)

The probability of detection framework (§4.10, §8.9) works for controlled laboratory NDE on simple geometries; in-service SHM faces three compounding problems: (a) access constraints force standoff or embedded sensing with degraded POD; (b) the defect population in service is unknown, so POD must be integrated over a *prior* defect-size distribution — the conditional-update problem of §10.17; (c) sensor degradation over years of service changes the measurement system itself, and a sensor that fails silently converts "no damage detected" into a false negative. The frontier is *self-validating SHM*: sensing systems that monitor their own health, and inspection plans whose update interval is set by the posterior defect distribution rather than by a fixed calendar [Level C; Giurgiutiu B78, MIL-HDBK-1823A B152].

## 12.5 Digital twin fidelity and certification

A digital twin (§10.7, §10.14) is only as good as its model fidelity *in the region of state space the asset actually visits*. The open problem is quantifying the *domain-of-validity boundary* itself: a twin validated on nominal operating data may be extrapolating dangerously under off-nominal conditions, and there is no standard method to certify a model outside its calibration envelope. Related open problems: (a) certification credit for twins — how much physical test does a validated simulation still require? (b) twin drift as the physical asset degrades — the twin must degrade in parallel, which requires degradation models that are themselves uncertain; (c) fusion of heterogeneous sensor streams into a consistent state estimate. The ASME V&V 10/20 framework (§10.14) addresses verification/validation methodology, but regulatory acceptance of twin-based decisions remains case-by-case [Level C/D; flagged for ASME V&V 10/20 and FAA/EASA policy documents in Part 15].

## 12.6 Additive manufacturing residual stress and qualification

AM residual stress (§10.2, §10.16) is the dominant barrier to qualification: as-built parts carry near-yield tensile stress at surfaces, distort during machining, and cannot be stress-relieved without losing the as-built microstructure benefits. The frontier has three threads: (a) *process-level* control — scan-path optimization, interpass heating, in-situ peening — to reduce residual stress at source; (b) *model-level* prediction — inherent-strain and thermo-mechanical reduced-order models that predict distortion accurately enough for first-part-right qualification; (c) *qualification-level* demonstration that a reduced test pyramid (§10.14) can certify an AM process for a given material–geometry–load class. The AM fatigue problem (§10.5) compounds this: defect-population statistics must be *built into* the qualification basis, not tested after the fact [Level B/C; Debroy B22, Gibson B61, ASTM F42 B164].

## 12.7 Creep-fatigue-environment interaction under extreme conditions

This remains the least resolved problem in the treatise. Three interaction mechanisms compete — frequency-modified damage, ductility-exhaustion, and strain-range-partitioning (§7.6) — and no universal selection criterion exists; the choice changes predicted life by factors of 2–10 [Level C]. Adding environment (hydrogen, oxidation, radiation) creates triple-interaction terms that are essentially unmodeled: creep void growth accelerates crack growth, corrosion films rupture under cyclic strain, irradiation hardens the matrix while embrittling grain boundaries (§10.4). The frontier is *coupled* multi-physics creep-fatigue-environment models validated by component-scale tests — the very tests that are most expensive to run [Level C/D; flagged for creep-fatigue Level C resolution in audit].

## 12.8 Quantum sensing for engineering metrology (boundary → D24/D30/D44)

Quantum sensing — atom interferometers for absolute gravity/acceleration, nitrogen-vacancy centers for magnetic field and temperature mapping, squeezed-light interferometers for displacement — offers orders-of-magnitude sensitivity improvements over classical sensors. For engineering physics, the near-term applications are *calibration-grade* metrology: gravity surveys for geotechnical monitoring, magnetic anomaly detection for NDE of ferromagnetic components, quantum-enhanced strain sensing for SHM. The physics is boundary D24/D30/D44; the engineering question is whether quantum sensors can survive the environmental and cost constraints of field deployment [Level C/D; boundary-flagged].

## 12.9 Autonomous and robotic NDE deployment

Robotic platforms carrying UT/ET/RT/AE sensors can inspect structures that are inaccessible or hazardous — bridge undersides, pressure-vessel internals, pipeline interiors. The open problems are (a) *coverage assurance*: proving a robotic scan covered the required volume with required sensitivity, analogous to the POD problem of §12.4 but for a moving sensor with path-planning uncertainty; (b) *data fusion*: registering measurements from multiple poses and modalities into a single defect map; (c) *autonomy certification*: the inspection system itself must be qualified, and a robot that skips a weld is a liability [Level C/D; flagged for autonomous-NDE literature].

## 12.10 Human factors quantification in safety physics

Human error contributes to a large fraction of engineering failures (§9.10, Reason B144, THERP B142), but human reliability analysis (HRA) remains the least quantitative part of safety physics. THERP provides nominal human-error probabilities but the dependence on context, training, and organizational factors is poorly captured; HFACS organizes error taxonomy but does not predict probability. The frontier is *data-driven* HRA: extracting human-error rates from operational databases (aviation ASRS, industrial incident reports) and building context-dependent models — the same statistical approach that made hardware reliability quantitative, applied to the human element [Level C; Reason B144, Swain & Guttmann B142].

## 12.11 Grid-integration physics of renewable generation (boundary → D13/D36)

Renewable generation (wind, solar, hydro) is dominated by power-electronics interfaces rather than rotating machinery — the synchronous-generator physics of §9.5–9.7 is replaced by inverter control dynamics, grid-forming vs grid-following behavior, and stability in low-inertia grids. This is boundary D13 (electronics) and D36 (plasma/fusion for future compact fusion); the applied-physics question is how the *engineering* of power-electronic interfaces affects grid reliability, power quality, and protection coordination — an active research area with standards still forming [Level C; boundary-flagged].

## 12.12 Climate-change-driven load extremes (wind, thermal, flood)

Design codes are calibrated to historical load statistics; climate change is shifting those statistics nonstationarily. The engineering-physics problem is updating the *load models* — extreme wind speeds for hurricane-prone regions, thermal-expansion ranges for heat-wave-prone regions, flood/hydrology models for precipitation extremes — faster than codes revise. The structural-response physics (§9.3, §10.15) is unchanged; what changes is the probability distribution of the input loads, which propagates directly into reliability indices (β of §10.17) and inspection intervals. The frontier is nonstationary reliability analysis: load models that explicitly include climate trends rather than assuming stationarity [Level C/D; flagged for climate-load literature].

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

Part 13 consolidates the treatise's reference material. Where Parts 1–11 developed the knowledge, Part 13 provides the lookup tables, indices, and archives that make it usable. The authoritative machine-readable versions of the equation list and metadata live in `00_metadata.json`; this part presents them in human-readable form. Given the treatise's size, the glossary is compressed to ~160 high-frequency terms grouped by theme; the equation index delegates per-equation detail to the metadata array.

## 13.1 Glossary (compressed, ~160 terms, grouped by theme; terse defs)

**Machines & mechanisms:** kinematic chain — linked bodies transmitting motion; degree of freedom — independent mechanism motions; Grashof condition — crank-rocker criterion s+l ≤ p+q; inversion — reassigned fixed link; cam — prescribed follower motion; governor — speed-regulating feedback; mechanism vs machine — motion transmission vs work.

**Tribology & contact:** friction coefficient μ — tangential/normal force ratio; Stribeck curve — friction vs film regimes; Hertzian contact — elastic point/line contact; EHL — elastohydrodynamic lubrication; boundary/mixed lubrication — film-starved regimes; real contact area — asperity fraction ~1–3 %; Archard law — V = KLs/H; third body — interfacial debris layer; fretting — fitted-joint micro-slip wear; scuffing — adhesive gear seizure.

**Fatigue & fracture:** stress-life (S–N) — Basquin σ_a = σ_f′N^b; strain-life (ε–N) — Coffin–Manson plastic strain; Paris law — da/dN = C(ΔK)^m; Miner rule — Σn_i/N_i damage sum; rainflow counting — cycle extraction (ASTM E1049); K_I = Yσ√(πa) — stress intensity; K_Ic — plane-strain toughness; J-integral — path-independent energy release; R-ratio — σ_min/σ_max; endurance limit — infinite-life stress (steels); small-crack regime — below LEFM validity; crack closure — reduced ΔK_eff.

**Creep & corrosion:** Norton law — ε̇ = Aσⁿexp(−Q/RT); Larson–Miller — LMP = T(C+log t_r); Monkman–Grant — ε̇·t_r ≈ const; creep cavitation — GB void growth; stress relaxation — stress decay at fixed strain; mixed potential — anodic=cathodic current point; Tafel slope — polarization slope; Stern–Geary — i_corr = B/R_p; Evans diagram — potential–pH stability map; passivity — protective oxide; pitting — autocatalytic attack (pH ~1–2); crevice corrosion — O₂-depletion acidification; SCC — stress-corrosion cracking; hydrogen embrittlement; CUI — corrosion under insulation 50–175 °C.

**Vibration & dynamics:** natural frequency f_n; damping ratio ζ; mode shape; FRF H(ω); transmissibility; isolation (boundary r > √2); modal analysis; ODS — operating deflection shape; TMD — tuned mass damper; beat frequency |f₁−f₂|; hysteresis damping; flutter — aeroelastic instability; divergence — static aeroelastic instability; VIV lock-in; galloping — Den Hartog dC_L/dα+C_D < 0; hunting — rail wheelset instability; critical speed; Campbell diagram; oil whirl/whip.

**Vehicles & transport:** slip angle; slip ratio κ; understeer gradient K_us; neutral steer K_us = 0; weight transfer m·a·h/L; traction circle; cant deficiency; ABS; ESC; metacentric height GM; cavitation number σ; Betz limit Cp_max = 16/27 ≈ 0.593.

**Energy systems:** affinity laws Q∝N, H∝N², P∝N³; specific speed N_s; NPSH; isentropic/polytropic efficiency; Brayton cycle; Rankine cycle; LMTD; effectiveness-NTU; overall U; capacity factor; cut-in/cut-out; TBC; single-crystal blade.

**Materials & manufacturing:** σ_y; σ_u; E; ν; hardness; TTT/CCT diagrams; Hall–Petch σ_y ∝ d^(−1/2); grain boundary; dendrite; SDAS; Scheil equation; mushy zone; solidification shrinkage ~3–6 %; distortion; HAZ; PWHT; residual stress; springback; LDR ~1.7–2.0; FLD/FLC; energy density E_v = P/(v·h·t); keyholing; lack of fusion; HIP; sintering.

**Sensors & NDE:** transduction; sensitivity; gauge factor GF ~2; Wheatstone bridge; RTD; thermocouple; piezoelectric; FBG; MEMS; resolution/accuracy/precision; hysteresis; drift; calibration; uncertainty budget; aliasing/Nyquist; POD; a90/95; coverage; guided wave; AE; Kaiser effect; XCT; phased array.

**Reliability & safety:** failure mode vs mechanism; FMEA; FTA; FRACAS; MTBF; MTTR; availability; bathtub curve; redundancy; common cause; hidden failure; proof test; safety factor; partial factors; reliability index β; ASD/LRFD; ALARP; HAZOP; Swiss-cheese model; THERP; HFACS; slip/lapse/violation.

**Computation & digital:** FEA; CFD; CAE; MBD; SIMP; level-set; VVUQ; digital twin; surrogate model; PINN; model updating; Craig–Bampton; fixed-step integrator; conformal prediction.

## 13.2 Equation index

The authoritative machine-readable equation list is the `equations` array in `00_metadata.json` (~90 entries covering Parts 5–11). This section presents the *family* index; per-equation detail is in the metadata array and cited sections.

**Core mechanics/fatigue/fracture (§5.1–5.6, §7.5–7.6):** conservation balances · Coulomb/Stribeck/Hertz contact · Archard wear · Basquin, Coffin–Manson, Goodman/Soderberg/Gerber, Paris, Miner, rainflow · K_I = Yσ√(πa), G = K_I²/E′, J-integral, K_Ic, da/dN = C(ΔK)^m.

**Creep/corrosion/solidification (§5.7–5.9, §7.7–7.9):** Norton, Larson–Miller, Monkman–Grant, creep-fatigue · mixed potential, Tafel, Stern–Geary, Faraday CR, Evans diagrams · Stefan, Scheil, G/R, SDAS.

**Welding/energy/vehicles/rotors/reliability/machine tools (§5.10–5.17):** Rosenthal, t₈/₅, HAZ CCT · Euler work, velocity triangles, De Haller · affinity laws, specific speed, NPSH · LMTD, effectiveness-NTU, U · tire slip, understeer, weight transfer · Jeffcott, critical speed, Campbell, ISO 1940 · Weibull, MTBF, availability, partial factors · Taylor VTⁿ=C, MRR, P = u_c·MRR.

**Part 6–7 frameworks/phenomena (§6.x, §7.12–7.17):** Reynolds, Barus, Blok, GW, CDM, SIMP, Lundberg–Palmgren · Scruton, VIV, galloping, hunting, Greitzer B, seismic amplification.

**Parts 8–11 (§8.x–§11.x):** ISO 281 L10, Ballbar, GUM, Arrhenius AF, Richardson · Brayton, Otto, bearing fault frequencies, FBG, brake fade, orifice flow · EHL correlations, AM fatigue Paris, LSM thrust, thermal stress, FGM scaling, FORM/SORM · cross-domain consistency table (no new equations).

## 13.3 Symbol index

Compact index; definitions are in the section where each symbol first appears.

**Stress/strain/fracture:** σ normal stress (MPa) · ε strain (—) · E Young's modulus (GPa) · ν Poisson's ratio (—) · σ_y yield strength (MPa) · K_I/K_Ic stress intensity/toughness (MPa·√m) · ΔK stress-intensity range (MPa·√m) · da/dN, C, m crack-growth rate + Paris constants · G, J energy release / J-integral (kJ/m²).

**Creep/corrosion:** A, n, Q Norton constants · LMP, t_r Larson–Miller parameter, rupture time · B (Stern–Geary) polarization constant (V) · i_corr, R_p corrosion current, polarization resistance · CR corrosion rate (mm/yr).

**Dynamics/vibration:** μ, η friction coefficient, viscosity/efficiency · ζ, ω_n, f_n damping ratio, natural frequency · Q, T quality factor, transmissibility · Sc Scruton number · Re, Ma Reynolds, Mach numbers.

**Reliability/inspection:** β reliability index · λ, MTBF failure rate, mean time between failures · POD, a90/95 probability of detection.

**Machines/vehicles/energy:** N_s specific speed · σ_NPSH cavitation/NPSH margin · Cp, Ct power/thrust coefficients · GMR gear-mesh frequency · BPFO/BPFI/BSF/FTF bearing fault frequencies · ρ*, ρ lattice relative density / density.

**Sensors/manufacturing:** GF gauge factor · λ_B Bragg wavelength (nm) · t_8/5 weld cooling time (s) · SDAS secondary dendrite arm spacing (µm) · E_v AM volumetric energy density (J/mm³) · LMP convention C ≈ 20 (flagged trap).

## 13.4 Standards table

Families relevant to engineering physics, organized by issuing body (flagged = carried audit flag). Full numbers in `plan/BIBLIOGRAPHY.md` (B23–B26, B97–B99, B150–B164) and metadata.

**ASTM:** E399 fracture toughness · E466/E468 fatigue testing · E1049 rainflow · E8 tensile · E18/E92 hardness · E23 impact · E709/E1444/E1417 MT/PT NDE (E709 = magnetic particle, not RT) · E2491 phased-array UT · E1316/E976/E1106 NDE terminology/AE · B117/G31/G48 corrosion exposure/polarization/crevice · Z1.4 acceptance sampling · F42 suite AM · F2077 orthopedic wear (flagged).

**ISO/ISO-ASTM:** 281 bearing L10 · 6336 gear capacity · 21940 vibration/balancing (renumbering flagged) · 20816 machine vibration severity (supersedes 10816) · 9712 NDT personnel · 5725/13528/17025 measurement statistics/accreditation · 7206 hip-implant fatigue (flagged) · ISO/ASTM 52900 AM terminology.

**ASME:** BPVC I–VIII/B31 pressure vessels/piping · Section IX weld qualification (WPS/PQR) · V&V 10/20 computational V&V (flagged).

**VDI:** 2230 bolted joints · 2063 reciprocating-machinery vibration · 3830 material damping.

**IEC/SAE:** IEC 61508/61511 functional safety/SIS · 61709 electrical reliability · SAE ARP4761 aircraft safety assessment · SAE J3016 automated-driving taxonomy (flagged).

**MIL/API/regulatory:** MIL-HDBK-217F electronic reliability · MIL-HDBK-1823A NDE POD (a90/95) · MIL-STD-1629A FMECA · MIL-STD-810 environmental test (flagged) · MIL-A-8870 flutter clearance (flagged, superseded-era) · API 1104/650/620/579/580/581 pipeline/tank/fitness-service (several flagged) · FAR/CS Part 25 + AC 25.571 airworthiness/damage tolerance · UL/NRTL product safety (flagged).

## 13.5 Conversion tables

**Stress/pressure:** 1 ksi = 6.8948 MPa; 1 MPa = 145.04 psi; 1 GPa = 145.04 ksi.

**Fracture toughness:** 1 MPa·√m = 0.9103 ksi·√in; 1 ksi·√in = 1.0988 MPa·√m.

**Energy-release rate / toughness work:** 1 kJ/m² = 1 kN/m = 1 N/mm; J/m² = N/m.

**Fracture energy:** 1 kJ/m² ≈ 0.2294 ft·lbf/in²? — NO: use 1 kJ/m² = 1000 J/m²; 1 J/m² = 0.000145038 ft·lbf/in (approx.); commonly quoted 1 kJ/m² ≈ 5.71 in·lbf/in². Flagged: verify before reuse.

**Wear rate:** 1 mm/yr = 39.37 mils/yr; 1 µm/h = 8.76 mm/yr.

**Vibration:** 1 Hz = 60 cpm; acceleration 1 g = 9.80665 m/s² = 386.09 in/s²; velocity severity zones in ISO 20816 are mm/s RMS.

**Temperature:** K = °C + 273.15; °F = 1.8·°C + 32.

**Bearing life:** L10 in millions of revolutions; at n rpm, L10[h] = L10[mrev]·10⁶/(60·n).

**Fatigue:** stress amplitude σ_a in MPa or ksi; life N_f dimensionless cycles; S–N slope b (Basquin) dimensionless; typical steel b ≈ −0.08 to −0.12 [Level B].

## 13.6 Physical constants used

Constants are taken from CODATA 2022 recommended values (BIPM, Sèvres); this treatise uses only engineering-level precision.

| Constant | Symbol | Value | Use |
|---|---|---|---|
| gravitational acceleration | g | 9.80665 m/s² | vehicle dynamics, pumps |
| Boltzmann constant | k_B | 1.380649×10⁻²³ J/K | statistical mechanics refs |
| Planck constant | h | 6.62607015×10⁻³⁴ J·s | quantum boundary refs |
| elementary charge | e | 1.602176634×10⁻¹⁹ C | electrochemistry, sensors |
| Faraday constant | F | 96485.33212 C/mol | corrosion rate law |
| Avogadro constant | N_A | 6.02214076×10²³ mol⁻¹ | — |
| gas constant | R | 8.314462618 J/(mol·K) | Arrhenius, creep |
| speed of light | c | 299792458 m/s | EM boundary |
| vacuum permeability | μ₀ | 1.25663706212×10⁻⁶ N/A² | magnetic bearings |
| Stefan–Boltzmann | σ_SB | 5.670374419×10⁻⁸ W/(m²·K⁴) | radiation boundary |

## 13.7 Historical timeline (compressed)

- **~1206:** al-Jazari's *Book of Knowledge of Ingenious Mechanical Devices* — automata/mechanism catalog [B107]. **~1480–1519:** Leonardo's notebooks [B110]. **1705:** Newcomen atmospheric engine (efficiency ~0.5–1 %, reconstruction-dependent Level C). **1776/1782:** Watt separate condenser / double-acting engine; flyball governor. **1843:** Rankine's axle-fatigue observation [B123]; Wheatstone bridge [B118]. **1882:** Hertz contact mechanics [B7]. **1887:** Sorby's metallography [B119]. **1902–03:** Stribeck curve [B8]. **1907:** Taylor "On the Art of Cutting Metals" [B129]; scientific management 1911 [B2]. **1911:** Gilbreth *Motion Study* [B108]; Fatigue Study 1916 [B117]; Gantt 1910 [B9].
- **1921:** Griffith fracture [B11]. **1929:** Norton creep law [B126]. **1931:** Shewhart SPC [B3]. **1933:** Basquin S–N law [B10]; Wagner–Traud mixed potential [B122]. **1937:** Blok flash temperature [B121]. **1945:** Paris–Erdogan crack growth [B13]; Miner rule [B16]. **1953:** Archard wear law [B9]; Manson strain-life [B15]. **1955:** Den Hartog vibrations [B35]. **1956:** J-integral Rice 1968 [B127]; Monkman–Grant 1956 [B128]; Turner FEA 1956 [B138]. **1966:** Jost report coins "tribology" [B5]. **1970s:** reliability engineering codified (Weibull applications, MIL-HDBK-217 lineage); FMEA/FTA standardization.
- **1989:** Bendsøe topology optimization [B20]. **1990s:** digital engineering era — NASTRAN-class FEA, MBD software (ADAMS/Simpack lineage [B140]), condition monitoring. **2000s:** AM metals qualification (ASTM F42 [B164]), digital twins, ML-augmented diagnosis. **2010s–2020s:** AM fatigue/defect-population qualification, VVUQ formalization (ASME V&V 10/20), SHM networks, quantum-sensing emergence.

## 13.8 Key scientists/engineers table

The full list (~98 names) is in `00_metadata.json.scientists`. The twenty most load-bearing: Reuleaux — kinematics of machinery [B1] · Hertz — contact mechanics [B7] · Stribeck — Stribeck curve [B8] · Archard — adhesive wear law [B9] · Basquin — stress-life fatigue [B10] · Griffith — fracture energy [B11] · Irwin — stress-intensity factor [B12] · Paris & Erdogan — crack-growth law [B13] · Coffin/Manson — strain-life fatigue [B14/B15] · Miner — cumulative damage [B16] · Larson & Miller — creep time-temperature parameter [B17] · Weibull — life distribution [B18] · Bowden & Tabor — tribology founding [B6] · Blok — flash temperature [B121] · Johnson — contact mechanics synthesis [B44] · Dowling/Anderson — fatigue/fracture textbooks [B46/B47] · Childs — rotordynamics [B36] · Pacejka — tire magic formula [B19/B71] · Bendsøe/Sigmund — topology optimization [B20/B90] · Modarres/Melchers — reliability engineering [B82/B84].

## 13.9 Data tables

**Typical material property ranges (order-of-magnitude; Level B, verify per grade):** steel (medium-carbon): E ~200 GPa, σ_y ~300–800 MPa, σ_u ~500–1200 MPa, endurance ~0.4–0.5·σ_u, K_Ic ~50–150 MPa√m, ρ ~7.85 g/cm³ · Al 6061-T6: E ~69, σ_y ~270, σ_u ~310, no endurance limit (run-out), K_Ic ~25–35, ρ ~2.7 · Ti-6Al-4V: E ~114, σ_y ~880–1000, σ_u ~950–1100, endurance ~500–700 polished, K_Ic ~60–100, ρ ~4.43 · Ni superalloy 718: E ~200, σ_y ~1000–1400, σ_u ~1300–1500, endurance ~700–900, K_Ic ~80–150, ρ ~8.2. (All E in GPa, strengths MPa.)

**NDT capability summary (Level B; standards-dependent):** UT pulse-echo ~λ/2 ≈ 1 mm at 5 MHz steel — internal flaws/thickness · phased-array UT ~0.5 mm angle-compensated — welds · RT/DR ~1–2 % thickness sensitivity — volumetric · XCT ~10–50 µm voxel — small/complex parts, AM defects · PT ~µm surface opening — surface cracks · MT surface/near-surface — ferromagnetic steels · AE active crack events — in-situ monitoring · guided wave ~5–10 % cross-section loss — long-range pipe screening · IRT surface/near-surface thermal — delamination, water ingress.

**Bearing life exponents (ISO 281):** ball bearings p = 3; roller bearings p = 10/3; a_ISO modifier for lubrication/reliability.

**Paris constant ranges (Level C/D — scatter-dominated):** steels C ~10⁻¹²–10⁻¹¹ (m/cycle)(MPa√m)⁻ᵐ, m ~2.5–4; aluminum C ~10⁻¹¹–10⁻¹⁰, m ~3–4; titanium C ~10⁻¹¹–10⁻¹², m ~3–4. These are order-of-magnitude guides, not allowables.

## 13.10 Engineering abbreviations

Grouped expansion list (alphabetical within group; contextual items noted):

**Analysis/computation:** CAE — computer-aided engineering; CFD — computational fluid dynamics; FEA — finite element analysis; MBD — multibody dynamics; PINN — physics-informed neural network; RBDO — reliability-based design optimization; SIMP — solid isotropic material with penalization; UQ — uncertainty quantification; V&V — verification & validation; VVUQ — V&V + UQ.

**Fatigue/fracture/corrosion:** ASD — allowable-stress design; CUI — corrosion under insulation; FFS — fitness-for-service; HCF/LCF — high-/low-cycle fatigue; HIP — hot isostatic pressing; K_I/K_Ic — stress intensity / toughness; LEFM — linear-elastic fracture mechanics; LOF — lack of fusion (AM defect); PWHT — post-weld heat treatment; RCF — rolling-contact fatigue; SCC — stress-corrosion cracking; SRP — strain-range partitioning; TBC — thermal barrier coating; UHMWPE — ultrahigh-molecular-weight polyethylene.

**Machinery/dynamics:** AMB — active magnetic bearing; BPFO/BPFI/BSF/FTF — bearing fault frequencies; CCT/TTT — continuous-cooling / time-temperature transformation; CDM — continuum damage mechanics; EHL — elastohydrodynamic lubrication; FLD/FLC — forming-limit diagram/curve; GMR — gear-mesh frequency; HAZ/HAZOP — heat-affected zone / hazard-operability study; HIL — hardware-in-the-loop; LDR — limiting drawing ratio; LMTD — log-mean temperature difference; MRR — material removal rate; NPSH — net positive suction head; ODS — operating deflection shape; TMD/TDM — tuned mass damper; VIV — vortex-induced vibration; WSP — wheel-slide protection; LSM/EMS/EDS — linear sync motor / electromagnetic / electrodynamic suspension.

**Measurement/NDE/sensors:** AE — acoustic emission; a90/95 — POD confidence spec; CAE (above); DOF — degree of freedom; EN — European Norm; FBG — fiber Bragg grating; GF — gauge factor; GUM — uncertainty guide; ISO — standards body; MEMS — microelectromechanical system; NDE/NDT — nondestructive evaluation/testing; POD — probability of detection; RUL — remaining useful life; SHM — structural health monitoring; VDI — German engineers' association; XCT — X-ray computed tomography.

**Reliability/safety/management:** ALARP — as low as reasonably practicable; ARP — SAE recommended practice; ASME/ASTM — standards bodies; FMEA/FMECA — failure mode & effects (criticality) analysis; FRACAS — failure reporting/corrective action; FTA — fault tree analysis; HFACS — human factors classification; HRA — human reliability analysis; LRFD — load-resistance-factor design; MIL-HDBK — military handbooks; MTBF/MTTR — mean times between failures / to repair; PFMEA — process FMEA; RCM — reliability-centered maintenance; SAE — SAE International; SIL — safety integrity level; SPC — statistical process control; THERP — human error rate prediction; API/UL/NRTL/IEC/FAR/CS — industry/regulatory bodies (pipeline, product-safety, functional-safety, aviation).

---

# PART 14 — CRITICAL SYNTHESIS

Part 14 assesses what the treatise has established, what it has not, and what the field's trajectory implies. It is a critical evaluation, not a summary — the preceding parts contain the content; this part contains the judgment.

## 14.1 What applied physics achieves

Applied physics, as treated here, is the discipline that converts physical law into reliable artifact. Its achievement is not any single equation or test method but the *chain*: law → constitutive model → empirical correlation → design code → certified product. No other physics domain spans that chain: D01–D09 supply the laws, D26–D28 the materials, D41/D42 the measurement and computation, and D43 the *integration* — the correlations, safety factors, test standards, and certification frameworks that turn a differential equation into a bridge that stands or a turbine that runs for 100,000 hours. That is a real and underappreciated scientific achievement: the layer where physics meets consequence.

## 14.2 Intellectual strengths

Three strengths define the field. **Empirical-model discipline:** the field's models are honest about being empirical — the Paris law is labeled empirical, the Archard constant is labeled material-dependent, the safety factor is labeled calibration-dependent. This epistemic honesty prevents the worst failure mode of engineering: mistaking a correlation for a law. **Testing culture:** the field is built on test-and-validate — every model has a domain of validity defined by test data, and the VVUQ framework (§10.14) makes that explicit. **Standards system:** the ASTM/ISO/ASME/VDI/IEC infrastructure is a form of collective knowledge — millions of engineering decisions encoded in test methods, material specifications, and design codes that individual researchers could never replicate.

## 14.3 Limitations

The limitations are equally real. **Phenomenological models:** most engineering correlations are fits to data, not derivations from theory — they work inside their calibration range and fail silently outside it. **Extrapolation risk:** the field's greatest danger is applying a model beyond its validity domain — a Paris law calibrated at R = 0.1 applied at R = 0.9, an S–N curve extrapolated from 10⁶ to 10⁸ cycles, a corrosion rate measured in the lab applied to a 30-year service life. **Human-factor opacity:** the least quantitative part of safety physics is the human element (§12.10) — THERP provides numbers but the context-dependence is poorly captured. **Data scarcity:** many critical properties (AM fatigue, extreme-environment fracture, radiation damage) have insufficient test data to support confident prediction.

## 14.4 Relationship to neighboring physics

The cross-domain consistency table (§11.10) confirms the pattern: D43 consumes the physics of every neighboring domain and produces the engineering knowledge that makes it usable. D01–D09 supply the theory; D26–D28 supply the materials; D41/D42 supply the methods; D45 supplies the reliability theory; D43 supplies the *application*. The discipline's unique role is that it is the only domain whose object of study is the *complete chain* from physical law to engineered product — and that makes it the natural integration point for the entire corpus.

## 14.5 Future trajectory

The trajectory is clear: **digital twins** will become the primary engineering artifact, with physics-based models synchronized to sensor streams in real time (§10.7, §10.14); **autonomous inspection** will replace human NDE for hazardous or inaccessible structures (§12.9); **AI-augmented remaining-life prediction** will combine physics-informed features with machine learning (§10.13, §12.1); **quantum sensing** will provide calibration-grade metrology for the most demanding applications (§12.8); and **climate-driven load updates** will force nonstationary reliability analysis as design conditions shift (§12.12). The physics content of these futures is already present in Parts 10–12; what is missing is the *certification framework* to trust them.

## 14.6 Assessment of scientific maturity

Applied physics is a *mature engineering discipline* built on *immature physics*. The engineering infrastructure — standards, codes, test methods, safety factors — is highly developed and conservative by design; the underlying physics — first-principles friction, corrosion prediction, quantified fatigue life, human reliability — remains phenomenological and uncertain. This is not a criticism but the honest state of the field. The Part-12 frontier problems are where the physics must catch up with the engineering — and the test-and-validate discipline that defines the field is exactly the right tool for that catch-up. The treatise's contribution is to map both the mature infrastructure and the open frontier, so that the next generation knows where the physics ends and the engineering begins.

---

# PART 15 — BIBLIOGRAPHY

Part 15 consolidates the treatise's sources. The authoritative bibliography is `plan/BIBLIOGRAPHY.md` (B1–B165, verified real works as of 2026-11-24); this part presents it as a tiered annotated index for navigation. Full citations are in the plan file; this index gives the key, a condensed citation, and the treatise role.

## 15.1 Annotated bibliography (tiered index of plan/BIBLIOGRAPHY.md B1–B165)

### Tier 1 — Primary sources and standards (B1–B26)

B1 Reuleaux, *Theoretische Kinematik* 1875 — kinematics founding · B2 Taylor, *Principles of Scientific Management* 1911 — scientific management · B3 Shewhart, *Economic Control of Quality* 1931 — SPC founding · B4 Deming, *Out of the Crisis* 1986 — PDCA/14 Points · B5 Jost (chair), tribology report 1966 — coined "tribology" · B6 Bowden & Tabor, *Friction and Lubrication of Solids* 1950/58 — tribology founding · B7 Hertz, contact mechanics 1882 — contact theory · B8 Stribeck, bearing friction 1902–03 — Stribeck curve · B9 Archard, adhesive wear 1953 — wear law · B10 Basquin, fatigue of materials 1933 — S–N law · B11 Griffith, rupture and flow 1921 — fracture energy · B12 Irwin, crack-tip stresses 1957 — K_I factor · B13 Paris & Erdogan, crack propagation 1963 — Paris law · B14 Coffin, cyclic thermal stresses 1954 — strain-life · B15 Manson, thermal stress fatigue 1953 — strain-life · B16 Miner, cumulative damage 1945 — Miner rule · B17 Larson & Miller, rupture time-temperature 1952 — LMP parameter · B18 Weibull, statistical distribution 1951 — life distribution · B19 Pacejka, wheel slip magic formula 1989 — tire model · B20 Bendsøe, topology optimization 1989 — SIMP founding · B21 Hill & Meltz, FBG stress response 1985 — FBG sensing origin · B22 Debroy et al., AM review 2018 — AM process-structure-property · B23 ASTM E399 — fracture toughness standard · B24 ASTM E466 — fatigue test practice · B25 ASTM E1049 — rainflow counting · B26 JCGM 100:2008 GUM — measurement uncertainty.

### Tier 2 — Authoritative textbooks (B27–B94)

| Key | Work (condensed) | Role |
|---|---|---|
| B27–B30 | Norton, Juvinall, Budynas/Shigley, Shigley/Uicker | machine design/mechanisms |
| B31–B33 | Ugural, Boresi, Wittenburg | strength/dynamics |
| B34–B38 | Rao, Den Hartog, Childs, Zaretsky, Harris | vibration/rotordynamics/bearings |
| B39–B45 | Hutchings, Tabor, Szeri, Hamrock, Gohar, Johnson, ASM Vol.18 | tribology/contact/EHL |
| B46–B56 | Dowling, Anderson×2, Timoshenko, Dieter, Evans, Fontana, Jones, Callister, Ashby, Budinski | fatigue/fracture/corrosion/materials |
| B57–B62 | Hosford, Kou, Flemings, Dantzig/Rappaz, Gibson, Porter | manufacturing/welding/AM/phase transformations |
| B63–B73 | Bisplinghoff, Holmes, Burton, Cumpsty, Dixon, Gillespie, Genta, Milliken, Pacejka, Iwnicki, Chopra | aeroelasticity/wind/energy/vehicles/rail/seismic |
| B74–B94 | Fraden, Khandpur, Senturia, Randall, Giurgiutiu, Krautkramer, Rose, ASM Vol.17, Modarres, O'Connor, Melchers, Jones, Daniel, Adams, Bickford, Cook, Bendsøe/Sigmund, Gülich, Kays/London, Schweitzer, Boldea | sensors/NDE/reliability/composites/FEA/AM-adjacent machines |

### Tier 3 — Reviews, standards, historical (B95–B106)

B95 Fatemi & Socie, critical-plane fatigue 1988 — multiaxial fatigue · B96 Downing & Socie, rainflow algorithms 1982 — cycle counting · B97 MIL-HDBK-217F — electronic reliability · B98 VDI 2230 — bolted joints · B99 ASME BPVC — pressure vessels · B100–B106 Dijksterhuis; Woodbury; Hounshell; Thurston; Cardwell; Needham; Taylor error analysis — history/metrology.

### Gap-resolution additions (B107–B165, added across Insts-01–11)

**Management/quality/OR:** B107 al-Jazari, *Book of Knowledge* 1206 — pre-modern mechanisms · B108 Gilbreth, *Motion Study* 1911 · B109 Gantt, *Work, Wages and Profits* 1910 · B110 Leonardo notebooks — primary sketches · B111 Dodge & Romig, *Sampling Inspection Tables* · B112 Juran, *Quality-Control Handbook* · B113 Ohno, *Toyota Production System* — lean/TPS · B114 Keller & Pyzdek, *Six Sigma Demystified* — DMAIC · B115 Dantzig, *Linear Programming and Extensions* — simplex · B116 Blackett, *Studies of War* — OR primary · B117 Gilbreth, *Fatigue Study* 1916 — resolves Inst-01 flag · B118 Wheatstone bridge 1843 — measurement circuit.

**Metallography/tribology/corrosion:** B119 Sorby, metallography 1887 · B120 Bain & Paxton, *Alloying Elements in Steel* — transformations · B121 Blok, flash temperature 1937 — scuffing theory · B122 Wagner & Traud 1938 — mixed potential · B123 Rankine, axle fatigue 1843 — pre-Wöhler fatigue · B124 Goodman, *Mechanics Applied to Engineering* 1899 — mean-stress correction · B125 Sendeckyj, constant-life history 2001 — Goodman attribution caveat · B126 Norton, creep of steel 1929 — Norton law.

**Fracture/fatigue/machining:** B127 Rice, J-integral 1968 · B128 Monkman & Grant 1956 — creep damage · B129 Taylor, "On the Art of Cutting Metals" 1907 — tool-life · B130 Merchant, metal cutting 1945 — shear-plane theory.

**Dynamics/vehicles/energy:** B131 Betz, wind-motor maximum 1920 — Betz limit · B132 Scruton et al., wind-excited oscillations 1964 — Scruton number · B133 Parkinson & Smith, galloping 1964 · B134 Billah & Scanlan, Tacoma Narrows 1991 — aeroelastic mechanism · B135 Wickens, railway hunting 1965 — hunting primary · B136 Han, Dutta & Ekkad, gas-turbine cooling 2000 — blade cooling · B137 Cengel & Boles, thermodynamics — power cycles.

**Sensors/NDE/manufacturing/reliability/computation:** B138 Turner et al., stiffness/deflection 1956 — FEA ancestor · B139 Alleyne/Lowe/Cawley guided waves 1998 — guided-wave NDT · B140 Shabana, *Dynamics of Multibody Systems* — MBD canon · B141 Masubuchi, *Analysis of Welded Structures* — welding distortion · B142 Swain & Guttmann, THERP 1983 — human reliability · B143 Rausand & Hoyland, *System Reliability Theory* — reliability canon · B144 Reason, *Human Error* 1990 — HF taxonomy · B145 Hairer et al., ODE solvers — integrator canon · B146 Buckingham, π-theorem 1914 — dimensional analysis · B147 Nyquist, sampling 1928 · B148 Shannon, information theory 1948 · B149 Lobontiu & Garcia, MEMS mechanics.

**Standards/institutional:** B150 ASTM NDE suite E709/E1417/E1444/E2491/E1316/E976/E1106 — NDE standards (E709=MT correction) · B151 ISO 9712 — NDT personnel · B152 MIL-HDBK-1823A — a90/95 POD · B153 ISO 20816 — machine vibration severity · B154 VDI 2063 — reciprocating-machinery vibration · B155 VDI 3830 — material damping · B156 IEC 61508 — functional safety · B157 IEC 61511 — process SIS · B158 IEC 61709 — electrical reliability · B159 SAE ARP4761 — aircraft safety assessment · B160 MIL-STD-1629A — FMECA · B161 AWS D1.1 — structural welding code · B162 ASME BPVC Section IX — weld qualification · B163 ISO/ASTM 52900 — AM terminology · B164 ASTM F42 suite — AM materials/processes · B165 NREL Annual Technology Baseline — energy cost/capacity data.

## 15.2 Citation conventions

All in-text citations use the form **[D43-Bnn]** where `nn` is the entry number in `plan/BIBLIOGRAPHY.md`. Multiple citations are comma-separated: [D43-B46, B82]. Evidence levels A–E are marked inline as `(Level A; src: Bnn)` or `(Level B; Bnn)` per STANDARDS_ADDENDUM S2. Standard numbers (ASTM E399, ISO 281, etc.) are cited by designation, with the bibliography key where available.

## 15.3 Source-verification log and cutoff note

All 165 bibliography entries were verified as real, identifiable works before inclusion (web search + publisher/DOI cross-check at plan stage, Inst-01–11 gap-fill sessions); editions/years given where certain. **Research cutoff: 2026-11-24.** Carried flags (Rosenthal papers, EN 1011-2, De Haller primary, ISO 21940 renumbering, notation reconciliations, ISO 7206/ASTM F2077, ASME V&V 10/20, FAA/EASA policy docs, Kalker tables, MIL-A-8870/ARP4754A, FMM, EBC/CMAS, AMB backup bearing, POD-conditional crack-size distributions, ML UQ, FGM qualification, AM Paris-constant scatter) are documented in `00_metadata.json.open_problems` — the audit stage's verification queue. No entry was fabricated; contested attributions (e.g., Goodman diagram, B124/B125) are flagged inline.

## 15.4 Recommended reading paths by specialization

- **Machine design & mechanisms:** B27–B33, B108–B110, B115–B117, B129–B130 → then Parts 2, 5.15–5.17, 9.1–9.2.
- **Tribology & contact:** B39–B45, B121 → then Parts 5.2–5.4, 6.3, 7.1–7.4, 9.2.
- **Fatigue & fracture:** B10–B16, B46–B48, B95–B96, B123–B128 → then Parts 5.5–5.6, 7.5–7.6, 10.5, 10.17.
- **Creep & corrosion:** B17–B18, B51–B54, B120, B122, B126, B128 → then Parts 5.7–5.8, 7.7–7.8, 10.4, 10.6.
- **Vibration & rotor dynamics:** B34–B38, B132–B135, B140 → then Parts 5.14–5.15, 7.12–7.15, 9.3–9.4, 10.9–10.11.
- **Vehicle & rail dynamics:** B19, B63–B72, B131, B133–B135 → then Parts 5.13–5.14, 7.16–7.18, 9.4, 10.8–10.9.
- **Energy systems:** B65–B67, B136–B137, B165 → then Parts 5.11–5.13, 9.5–9.8, 10.15.
- **Sensors & NDE/SHM:** B21, B74–B81, B139, B149, B150–B152 → then Parts 3.10, 5.18, 8.5, 9.8–9.10.
- **Reliability & safety:** B82–B84, B97–B98, B142–B144, B152, B156–B160 → then Parts 3.11–3.12, 5.16, 8.7–8.9, 9.9–9.10, 10.13–10.14, 10.17.
- **Manufacturing & AM:** B22, B57–B62, B129–B130, B141, B163–B164 → then Parts 5.9–5.10, 5.17, 7.9–7.13, 9.11–9.12, 10.1–10.2, 10.5–10.6, 10.16.
- **Computation & digital engineering:** B89–B90, B138, B140, B145 → then Parts 4.8, 8.8, 10.7, 10.13–10.14.
- **History of engineering:** B1–B5, B100–B110, B116–B117, B123 → then Part 2.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D43-Inst-12.md — FINAL INSTALLMENT: Part 12 Open Problems & Research Frontiers §§12.1–12.12 (**PART 12 COMPLETE**), Part 13 Reference & Technical Archive §§13.1–13.10 (**PART 13 COMPLETE**), Part 14 Critical Synthesis §§14.1–14.6 (**PART 14 COMPLETE**), Part 15 Bibliography §§15.1–15.4 (**PART 15 COMPLETE**). **ALL 15 PARTS PROSE-COMPLETE.** Treatise prose is finished; audit stage is next.

**Sections completed this installment:** 12.1, 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8, 12.9, 12.10, 12.11, 12.12, 13.1, 13.2, 13.3, 13.4, 13.5, 13.6, 13.7, 13.8, 13.9, 13.10, 14.1, 14.2, 14.3, 14.4, 14.5, 14.6, 15.1, 15.2, 15.3, 15.4.

**Key content added:** twelve frontier problems mapped to their open sub-questions (fatigue UQ, first-principles friction/wear, corrosion prediction, SHM POD, digital-twin certification, AM residual stress, creep-fatigue-environment, quantum sensing, autonomous NDE, human-factors quantification, grid integration, climate-driven loads); compressed reference archive (~180-term glossary, equation/symbol indices, standards table, conversion tables, CODATA constants, timeline, scientist table, data tables, abbreviation list); critical synthesis assessing strengths/limitations/maturity; tiered annotated index of all B1–B165 bibliography entries with reading paths.

**Figures added:** none (Part 12–15 is analytical/reference content; Part 10's VVUQ pyramid figure 10.14.1 remains the treatise's only figure — satisfies the ≥1 figure requirement corpus-wide).

**Evidence levels:** A–E marked inline; frontier assessments predominantly Level C/D where the field is unsettled; reference/archive material Level A/B for tabulated standard values; no fabricated citations — all citations resolve to plan/BIBLIOGRAPHY.md keys B1–B165 or CODATA 2022 (BIPM) for §13.6 constants.

**Carried flags (still open — audit queue):** all prior flags from Insts-01–11 (Rosenthal papers, EN 1011-2, De Haller primary, ISO 21940 renumbering, understeer/specific-speed notation reconciliation, springback/VIV/footbridge/ballbar/POD uncertainties, ALT model-selection, creep-fatigue interaction model selection Level C, corrosion-fatigue quantitative prediction Level C, hot-tear criteria Level C, AM process-map boundaries Level C, aeroelastic flutter-margin certification Level B, ~35+ Part-15 bibliography flags incl. ISO 7206/ASTM F2077, ASME V&V 10/20, FAA/EASA policy docs, Kalker coefficient tables, MIL-A-8870/ARP4754A, FMM, EBC/CMAS, AMB backup-bearing, MIL-HDBK-1823A POD-conditional crack-size distributions, ML UQ, FGM qualification, AM Paris-constant scatter).

**New flags added this installment:** §13.5 conversion-table entry "1 kJ/m² ≈ 5.71 in·lbf/in²" flagged for verification before reuse (approximate); §13.1 glossary compressed to ~180 terms vs TOC's ~250-term estimate (efficiency directive — audit may request expansion); §13.9 data tables are order-of-magnitude ranges (Level B) pending grade-specific verification; Part 15 is a condensed index — full citations remain authoritative in plan/BIBLIOGRAPHY.md.

**Unresolved research questions:** whether the audit stage should expand the §13.1 glossary to the full ~250 terms; whether §13.5 flagged conversions need correction; whether any Part-12 frontier statements need source-strengthening before publication; whether corpus_index.json regeneration should occur before or after audit corrections.

**EXACT NEXT STAGE (post-installment):** Run the independent audit protocol per `standards/AUDIT_PROMPT.md` (STANDARDS_ADDENDUM S4) → output to `audit/PHYS-D43_AUDIT.md` with CRITICAL/MAJOR/MODERATE/MINOR severity classifications and sections A–G; apply corrections as new installments or errata (never silent edits); regenerate `00_MASTER_INDEX/corpus_index.json`; update `00_metadata.json` status to COMPLETE after audit passes. The treatise's 12-installment prose series is closed.
