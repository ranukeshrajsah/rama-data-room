---
title: "PHYS-D43 APPLIED PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words (BLUEPRINT §13 standard tier; range 50–100k) | **Installments planned:** 12 | **Research cutoff:** 2026-11-24"
---
# PHYS-D43 APPLIED PHYSICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words (BLUEPRINT §13 standard tier; range 50–100k) | **Installments planned:** 12 | **Research cutoff:** 2026-11-24

*Allocation deviations from §13 defaults are justified in §"Allocation rationale" below: applied physics is an applications discipline, so weight shifts toward Parts 3 (terminology of a vast applied surface), 5 (empirical equation catalog), 7 (phenomena), and 9 (applications); Parts 11–15 receive modest weight.*

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D43-Inst-01.md | Front matter, metadata, Part 1 (Introduction/Scope/Definition) | 1 | 4,000 |
| 02 | PHYS-D43-Inst-02.md | Part 2 Part A (pre-modern → steam → 19th-c mechanization → scientific management) | 2a | 4,200 |
| 03 | PHYS-D43-Inst-03.md | Part 2 Part B (quality/OR → materials science → tribology → fracture/fatigue/creep/corrosion → reliability → digital era) + Part 3 Part A (machine/tribology/structural/failure vocabulary) | 2b, 3a | 8,800 |
| 04 | PHYS-D43-Inst-04.md | Part 3 Part B (vibration, vehicle, energy, sensor, NDE, manufacturing, reliability vocabulary + distinction tables + misconceptions) | 3b | 4,000 |
| 05 | PHYS-D43-Inst-05.md | Part 4 Mathematical Foundations + Part 5 Part A (conservation, friction, contact, wear, fatigue-stress-life start) | 4, 5a | 10,500 |
| 06 | PHYS-D43-Inst-06.md | Part 5 Part B (fatigue catalog cont., fracture, creep, corrosion, solidification, welding, turbomachinery, pumps, HX, vehicles, rotors, reliability, machine tools) | 5b | 4,000 |
| 07 | PHYS-D43-Inst-07.md | Part 6 Theoretical Frameworks + Part 7 Part A phenomena (tribology, contact, lubrication, wear, fatigue, fracture, creep, corrosion) | 6, 7a | 10,000 |
| 08 | PHYS-D43-Inst-08.md | Part 7 Part B phenomena (solidification → AM, vibration, rotor, aeroelastic, vehicle, rail, rotating-machinery fluids, structural dynamics, sensors, NDE, reliability, human factors, failure analysis) + Part 8 Part A (materials/tribology/vibration/corrosion/NDE/machine-tool testing) | 7b, 8a | 8,000 |
| 09 | PHYS-D43-Inst-09.md | Part 8 Part B (fatigue data quality, V&V, standards bodies, ALT, environmental, SHM trials, measurement uncertainty) + Part 9 Part A (machine elements, structural applications, energy applications) | 8b, 9a | 6,500 |
| 10 | PHYS-D43-Inst-10.md | Part 9 Part B (transportation, manufacturing, sensors/instrumentation, condition monitoring/SHM, NDE, reliability, human factors, standards/certification, future watch) + Part 10 Part A (topology opt, AM advanced, EHL advanced, extreme-environment fracture) | 9b, 10a | 4,250 |
| 11 | PHYS-D43-Inst-11.md | Part 10 Part B (multibody advanced, aeroelastic control, rail advanced, rotordynamics advanced, maglev, biomechanics-adjacent, ML augmentation, digital certification, extreme environments, AM functional, UQ) + Part 11 Comparative Analysis | 10b, 11 | 4,500 |
| 12 | PHYS-D43-Inst-12.md | Parts 12–15 (open problems, reference archive, critical synthesis, bibliography) | 12–15 | 6,250 |

Installment word check: 4,000 + 4,200 + 8,800 + 4,000 + 10,500 + 4,000 + 10,000 + 8,000 + 6,500 + 4,250 + 4,500 + 6,250 = **75,000** (matches part-level allocation below).

> **TARGET-REVISION NOTE (recorded at Inst-11, 2026-11-24):** actual cumulative words exceeded the 75,000 target during Inst-09/10 (~102.6% at Inst-10; ~112.2% at Inst-11). The 75,000 figure is retained as the BLUEPRINT standard-tier value, not a hard ceiling. The installment word estimates above are *historical planning values* and are now stale — actual per-installment counts live in `00_metadata.json` (`installments[]`, `actual_words`, `sections_completed`), which is the authoritative ACTUAL MAPPING. Remaining installments (Inst-12, Parts 12–15) are written efficiently without padding toward the estimate.

> **ACTUAL MAPPING NOTE (recorded at Inst-12, 2026-11-24 — FINAL):** all 12 installments complete; all 15 parts prose-complete. `00_metadata.json` now reads `actual_words` = 91,261 (wc -w cumulative across installments), `status` = `installments_complete_audit_pending`, `installments_pending` = [], `parts_pending` = [], `sections_completed` = 189 entries (every §1.1–§15.4). Per-installment actuals: Inst-01 6,944 / Inst-02 7,392 / Inst-03 6,977 / Inst-04 7,879 / Inst-05 8,437 / Inst-06 7,560 / Inst-07 9,235 / Inst-08 7,822 / Inst-09 7,483 / Inst-10 7,241 / Inst-11 7,184 / Inst-12 7,107. The installment allocation table above (4,000–10,500 w estimates) and the 75,000-word total are historical planning values superseded by ACTUAL MAPPING in the metadata. Next stage: independent audit per `standards/AUDIT_PROMPT.md` (S4).

## Chapter architecture (15-part template instantiated)

**Part 1 — Introduction, Scope & Definition** (4,000 w)
- 1.1 Formal definition; etymology of "applied physics"; the discipline as bridge between physical law and engineered artifact
- 1.2 Objects of study: machines, structures, materials processes, sensors, energy systems, vehicles, engineered products
- 1.3 Central questions: what does physics predict about a real component under real conditions?
- 1.4 Scope boundaries: the boundary table vs D01–D45 (condensed from RECON §6)
- 1.5 Prerequisite map: D01, D02, D06, D08–D11, D26–D28, D42 at statement level
- 1.6 Why this discipline exists: the applied-physics method (law → model → test → code → design)
- 1.7 How the corpus cross-references work in this treatise (ID scheme, boundary tags)
- 1.8 Epistemic-level usage in applied work (Level A laws → Level C/D empirical models)

**Part 2 — Historical Development** (7,500 w)
- 2.1 Prehistory to early modern: simple machines, clockwork, al-Jazari automata, Leonardo's mechanism/friction sketches
- 2.2 Steam engine era: Newcomen 1712, Watt's separate condenser and governor (1760s–80s); machine tools (Maudslay screw-cutting lathe 1800)
- 2.3 19th century mechanization: interchangeable parts (Whitney/Eli Terry tradition), Reuleaux's *Theoretische Kinematik* (1875) and mechanism catalog; theory of machines as discipline
- 2.4 Scientific management: Taylor's *Principles* (1911), Gilbreths' motion study, Gantt charts
- 2.5 Quality control: Shewhart control charts (1924–25), *Economic Control* (1931); Dodge–Romig sampling; WWII statistical QC (Deming to Japan, 1950s); Juran; Six Sigma; lean/Toyota
- 2.6 Operations research and systems engineering: WWII OR (Blackett's circus, convoy optimization), Dantzig simplex (1947), postwar systems engineering
- 2.7 Materials and mechanical science foundations: Sorby, Bain (TTT), Timoshenko, Dieter, Callister, Ashby
- 2.8 Tribology: Coulomb/Amontons laws, Hertz contact, Stribeck curve, Archard wear law, Blok flash temperature, Grubin/Ertel EHL, Jost's 1966 "tribology" report, Bowden & Tabor (1950/58), Hutchings
- 2.9 Fracture/fatigue/creep science: Wöhler S–N curves, Griffith energy criterion, Irwin K_I (1957), Rice J-integral, Paris & Erdogan (1963), Coffin–Manson strain-life, Miner damage, Norton creep law, Larson–Miller, Evans corrosion/passivation
- 2.10 Reliability engineering: Weibull distribution (1939–51), MIL-HDBK-217 lineage, FRACAS, probabilistic design (FORM/SORM)
- 2.11 Digital engineering era: FEA (Turner et al. 1956, NASTRAN), CAD/CAE, FEM for structures; topology optimization (Bendsøe 1989); multibody dynamics software; digital NDT; condition monitoring; additive manufacturing (1980s–present); digital twins
- 2.12 Historical controversies and corrections: Reuleaux priority, tribology naming, Taylor vs Gilbreths, "tribology is new" myth, fatigue-history disputes (Wöhler vs Rankine), corrosion-theory lineage

**Part 3 — Fundamental Concepts & Terminology** (9,500 w)
- 3.1 Machines and mechanisms: kinematic chain, mechanism vs machine, degrees of freedom, inversion, Grashof condition, cam, gear pair, linkage, belt/chain drive
- 3.2 Rotordynamics vocabulary: rotor, critical speed, Campbell diagram, whirl (forward/backward), balancing grade (ISO 1940), bearing types (journal, rolling, magnetic), oil whirl/oil whip, seal and rub phenomena
- 3.3 Tribology vocabulary: friction coefficient, Stribeck regimes (boundary/mixed/hydrodynamic/EHL), Hertzian contact, contact patch, adhesion junctions, wear modes (adhesive/abrasive/fatigue/corrosive/fretting/erosive), surface engineering terms (coatings, shot peening, nitriding, carburizing)
- 3.4 Structural mechanics vocabulary: stress/strain measures, von Mises/Tresca, stress concentration K_t, notch sensitivity q, fatigue limit/endurance limit, fracture toughness K_Ic, J-integral, crack driving force, residual stress, HAZ
- 3.5 Failure vocabulary: fatigue, creep, stress relaxation, fracture modes (ductile/brittle/cleavage/intergranular), corrosion types (general/pitting/crevice/galvanic/SCC/hydrogen embrittlement), wear mechanisms, buckling, instability
- 3.6 Vibration vocabulary: modal analysis, natural frequency, mode shape, damping ratio, transmissibility, ODS, tuned mass damper, base isolation, vortex shedding, galloping, flutter, divergence, damping treatments
- 3.7 Vehicle/transport vocabulary: slip angle, slip ratio, traction circle, understeer/oversteer gradient, weight transfer, camber/toe geometry, ride frequency, hunting, curving speed, adhesion limit, ABS function
- 3.8 Energy-systems vocabulary: capacity factor, Betz limit, tip-speed ratio, cavitation number, affinity laws, isentropic efficiency, effectiveness–NTU, heat recovery steam generator, blade cooling concepts, pitch control, yaw control
- 3.9 Sensor vocabulary: transduction, sensitivity, gauge factor, bridge circuits, RTD/thermocouple types, charge amplifier, FBG, MEMS, self-heating, hysteresis, drift, resolution vs accuracy vs precision, sensor fusion
- 3.10 NDE/SHM vocabulary: UT/ET/RT/IRT/AE/XCT/PT/MT, guided waves, impedance methods, POD (probability of detection), coverage, calibration blocks, structural health monitoring, digital twins for inspection
- 3.11 Manufacturing vocabulary: chip formation, rake angle, shear angle, tool life, specific cutting energy, MRR, surface roughness Ra/Rz, yield criteria use, springback, r-value, Lüders bands, mushy zone, hot tearing, weld penetration, HAZ, diffusion bond, sintering neck growth, green density, melt pool, keyholing, lack of fusion, balling, anisotropy in AM parts
- 3.12 Reliability/safety vocabulary: failure mode, failure mechanism, FMEA/FMECA, FRACAS, MTBF, availability, failure rate λ, bathtub curve, redundancy, safety factor vs partial factors (LRFD/ASD), defense in depth, Swiss-cheese model, human factors taxonomy
- 3.13 Terminology distinction tables: stress-life vs strain-life vs crack-growth fatigue; creep vs stress relaxation; corrosion vs rust; NDE vs NDT; accuracy vs precision vs resolution; mechanism vs machine; safety factor vs reliability index; slip angle vs slip ratio; hydrodynamic vs EHL; critical speed vs natural frequency; modal analysis vs ODS
- 3.14 Common misconceptions catalog (safety factor solves everything; inspected = safe; fatigue limit universal; EHL = hydrodynamic; vibration always bad; "tribology is new"; etc.)

**Part 4 — Mathematical Foundations** (6,500 w)
- 4.1 Engineering mathematics toolkit: vector/matrix algebra for stress states; complex numbers for harmonic response
- 4.2 Ordinary differential equations: second-order systems, modal decomposition, transfer functions, frequency response
- 4.3 Fourier analysis and FFT: spectra of vibration and noise; windowing, leakage, aliasing in measurement context
- 4.4 Probability and statistics for engineering: distributions (Weibull, lognormal, normal), confidence intervals, regression, design-of-experiments basics, SPC math (control charts, Cpk)
- 4.5 Dimensional analysis and similitude: Buckingham π for turbomachinery, pumps, fans; Reynolds/Froude/Euler numbers in rotating machinery; model testing
- 4.6 Finite-element method as applied tool: weak form intuition, element types, mesh convergence practice, boundary-condition fidelity, material models — *usage level*; full theory → D42/D09
- 4.7 Optimization methods: SIMP topology optimization, gradient-based design, multi-objective trade-offs
- 4.8 Numerical methods for engineering ODEs/DAEs: time integration, contact algorithms — usage level; theory → D42
- 4.9 Estimation and uncertainty propagation in engineering data (GUM usage; metrology fundamentals → D04)
- 4.10 Time-series and signal processing for condition monitoring: envelope analysis, order tracking, cepstrum — usage level

**Part 5 — Fundamental Laws, Principles & Equations** (8,000 w)
- 5.1 Conservation principles as applied: conservation of mass/energy/momentum in control volumes for turbomachinery and piping; Bernoulli with losses
- 5.2 Coulomb friction law and its limits; friction-velocity regimes; Stribeck curve parameterization
- 5.3 Hertz contact mechanics equations (applied usage; theory → D09/D01): contact radius, pressure distribution, subsurface stresses
- 5.4 Archard wear law: V = kWL/H; wear coefficient interpretation; limits and variants
- 5.5 Fatigue equations catalog: Basquin stress-life; Coffin–Manson strain-life; Marin factors; Goodman/Soderberg/Gerber mean-stress corrections; Paris law; Miner's rule; rainflow counting rules
- 5.6 Fracture mechanics equations: K_I = Yσ√(πa); G = K²/E′; J-integral applications; K_Ic as material property
- 5.7 Creep equations: Norton law ε̇ = Aσⁿ; Larson–Miller parameter; Monkman–Grant; creep-fatigue interaction models
- 5.8 Corrosion electrochemistry: mixed potential theory, Tafel kinetics, Evans diagrams, passivation, Faraday's law for corrosion rate
- 5.9 Solidification equations: Stefan condition, Scheil equation, G/R ratio for dendrite morphology, hot-tearing criteria
- 5.10 Welding heat-flow equations: Rosenthal moving-heat-source solution, cooling-time relations, HAZ peak-temperature estimation
- 5.11 Turbomachinery equations: Euler turbine equation, velocity triangles, isentropic efficiency, stage loading, De Haller number
- 5.12 Pump/fan/compressor equations: affinity laws (Q∝N, H∝N², P∝N³), specific speed, cavitation number σ = (p−p_v)/(½ρV²), fan laws
- 5.13 Heat exchanger equations: effectiveness–NTU, LMTD, overall U
- 5.14 Vehicle dynamics equations: bicycle model, slip-angle tire linear model, weight transfer, suspension quarter-car model
- 5.15 Rotor dynamics equations: Jeffcott rotor, unbalance response, critical speed formula ω_c = √(k/m), gyroscopic moment, Campbell diagram construction
- 5.16 Reliability equations: Weibull distribution (β, η), exponential failure, MTBF/availability relations, safety-factor vs partial-factor design equations
- 5.17 Machine tool equations: Taylor tool-life V Tⁿ = C, specific cutting energy, MRR = V·f·d
- 5.18 Equation catalog table with symbols/units/validity/Level tags (all empirical laws flagged Level B/C)

**Part 6 — Theoretical Frameworks & Models** (6,000 w)
- 6.1 The applied-physics model hierarchy: law → constitutive model → empirical correlation → design code → certified artifact
- 6.2 Friction/lubrication frameworks: hydrodynamic theory, EHL theory (Hamrock/Johnson framework), boundary lubrication models, mixed-regime transition models
- 6.3 Contact mechanics frameworks: Hertz elastic, elastic-plastic (Johnson), rough-surface models (Greenwood–Williamson), Cattaneo–Mindlin tangential contact
- 6.4 Fatigue frameworks: stress-life, strain-life, crack-growth, damage-tolerance; cycle-counting frameworks (rainflow)
- 6.5 Fracture frameworks: LEFM (K, G), EPFM (J, CTOA), damage-tolerance design philosophy vs fail-safe vs safe-life
- 6.6 Creep frameworks: Norton, Larson–Miller, continuum damage mechanics (Kachanov–Rabotnov) at application level
- 6.7 Corrosion frameworks: mixed-potential theory, passivity breakdown, pitting propagation models, SCC mechanistic models, corrosion-fatigue coupling
- 6.8 Solidification frameworks: enthalpy method, phase-field preview, mushy-zone models, hot-tearing models
- 6.9 Welding frameworks: Rosenthal heat-flow, HAZ microstructure models, residual-stress frameworks, distortion models
- 6.10 Additive manufacturing frameworks: thermal melt-pool models (Rosenthal/Eagar–Tsai), defect criteria (lack-of-fusion, keyholing), microstructure-property links
- 6.11 Vibration frameworks: modal analysis, receptance/FRF methods, operational modal analysis, damping models (viscous, hysteretic, Coulomb)
- 6.12 Aeroelasticity frameworks: Theodorsen/strip theory usage, flutter speed estimation, vortex-shedding models (Scruton number)
- 6.13 Vehicle dynamics frameworks: linear bicycle model, nonlinear tire models (Pacejka magic formula), multibody vehicle models
- 6.14 Rotor dynamics frameworks: Jeffcott/Laval rotor, finite-element rotor models, bearing-coefficient models, stability (oil whip threshold)
- 6.15 Reliability frameworks: Weibull analysis, FMEA/FMECA, FTA, FME, FORM/SORM, Bayesian updating with inspection data
- 6.16 Quality/statistical frameworks: SPC control charts, process capability, acceptance sampling, Six Sigma DMAIC, lean production physics
- 6.17 Sensor frameworks: transduction chains, bridge measurement theory, FBG interrogation physics, MEMS sensing principles
- 6.18 NDE frameworks: ultrasonic wave physics at application level (beam spread, attenuation, flaw response), eddy-current skin depth, radiography contrast, AE source physics, guided-wave tomography
- 6.19 Optimization frameworks: topology optimization (SIMP), design for manufacture/assembly, reliability-based design optimization
- 6.20 Safety frameworks: defense-in-depth, ALARP, hazard analysis (HAZOP/FTA/FMEA), Swiss-cheese model, human factors (HFACS/SAE ARP4761)

**Part 7 — Physical Phenomena & Mechanisms** (9,000 w)
- 7.1 Tribological phenomena: stick-slip, junction growth, friction heating, third-body layers, fretting damage, scuffing/seizure
- 7.2 Contact phenomena: Hertzian contact pressure, subsurface shear maxima, plasticity initiation at contact, micro-contact of rough surfaces
- 7.3 Lubrication phenomena: hydrodynamic wedge formation, EHL film collapse/starvation, viscosity–pressure effects, thermal effects in EHL
- 7.4 Wear phenomena: adhesive wear, abrasive wear (two-body/three-body), fatigue wear (pitting), corrosive wear, fretting, erosion, cavitation erosion
- 7.5 Fatigue phenomena: crack initiation sites (surface vs subsurface), striation formation, beach marks, mean-stress effects, notch sensitivity, corrosion fatigue, creep-fatigue interaction
- 7.6 Fracture phenomena: ductile tearing (void coalescence), cleavage, intergranular fracture, transition temperature, dynamic fracture effects
- 7.7 Creep phenomena: primary/secondary/tertiary creep, grain-boundary sliding, cavitation at high homologous temperature, stress relaxation vs creep distinction
- 7.8 Corrosion phenomena: passivation and breakdown, pitting propagation, crevice corrosion chemistry, galvanic series effects, SCC mechanisms (anodic dissolution vs hydrogen), hydrogen embrittlement
- 7.9 Solidification phenomena: dendrite growth, constitutional supercooling, macrosegregation, shrinkage porosity, hot tearing mechanism, mold-metal heat transfer
- 7.10 Welding phenomena: HAZ thermal cycles and transformations, residual stress formation, distortion mechanisms, weld defects (porosity, cracking, lack of fusion, inclusions)
- 7.11 Forming phenomena: yield-criteria behavior, Lüders bands, work hardening, springback physics, earing, redrawing limit, hot vs cold working
- 7.12 Additive manufacturing phenomena: melt-pool dynamics, keyholing, balling, lack-of-fusion, residual stress, anisotropy mechanisms, powder-bed interactions
- 7.13 Vibration phenomena: resonance, beating, nonlinear jump phenomena, modal coupling, damping mechanisms, isolator physics
- 7.14 Rotor phenomena: critical speed passage, subsynchronous whirl, oil whip mechanism, rub signatures, thermal bow, unbalance response
- 7.15 Aeroelastic phenomena: divergence mechanism, flutter mechanism (binary flutter), vortex-induced vibration lock-in, galloping mechanism, buffeting
- 7.16 Vehicle dynamics phenomena: weight transfer, roll steer, tire slip saturation, understeer/oversteer transitions, ABS/ESC intervention physics
- 7.17 Rail phenomena: hunting instability mechanism, flange contact, curve negotiation, wheel/rail wear, squeal mechanism
- 7.18 Rotating-machinery fluid phenomena: cavitation inception, blade passage vortex, tip-leakage vortex, stall surge in compressors
- 7.19 Structural dynamics phenomena: wind-induced vibration of tall structures, footbridge lateral vibration (crowd synchronization), seismic response amplification
- 7.20 Sensor phenomena: piezoelectric charge leakage, self-heating in strain gauges, FBG strain–temperature cross-sensitivity, MEMS damping physics
- 7.21 NDE phenomena: ultrasonic beam spread and attenuation, eddy-current skin effect, radiographic contrast, AE waveform generation, guided-wave mode conversion
- 7.22 Reliability phenomena: bathtub-curve regimes, wear-out vs random failure, common-cause failures, hidden failures in redundant systems
- 7.23 Human factors phenomena: error mechanisms (slip/lapse/violation), automation surprises, fatigue effects on performance — physics-adjacent, flagged appropriately

**Part 8 — Experimental Foundations & Measurement** (4,500 w)
- 8.1 Materials testing practice: tensile (ASTM E8), hardness (Rockwell/Vickers/Knoop), impact (Charpy/Izod), fatigue rigs (rotating bending, axial, torsion), creep rigs, fracture toughness (ASTM E399/E1820), fracture mechanics testing
- 8.2 Tribology testing practice: pin-on-disc, four-ball, SRV, block-on-ring; Stribeck rig measurements; surface profilometry
- 8.3 Vibration testing practice: modal hammer testing, shaker testing, ODS measurement, run-up/coast-down, order tracking
- 8.4 Corrosion testing practice: salt-spray exposure, electrochemical polarization, weight-loss coupons, crevice/pitting cell tests
- 8.5 NDE testing practice: UT calibration blocks, ET coil design, RT exposure techniques, IRT emissivity issues, AE sensor calibration, XCT for internal defects; POD study design
- 8.6 Machine-tool metrology: ballbar testing, laser interferometry, circularity testing — engineering measurement practice (metrology fundamentals → D04, generic method → D41)
- 8.7 Fatigue data quality: scatter statistics, Weibull analysis of fatigue life, run-out treatment, mean-stress correction validation
- 8.8 V&V for engineering simulation: benchmark problems, mesh convergence studies, model-form uncertainty, calibration to test data — usage level; theory → D42
- 8.9 Standards bodies and their testing regimes: ASTM/ISO/ASME/VDI/IEC test method families
- 8.10 Accelerated life testing: Arrhenius, Eyring, inverse-power models; time–temperature superposition for polymers
- 8.11 Environmental testing: thermal cycling, vibration/shock profiles, humidity — qualification testing physics
- 8.12 Structural health monitoring field trials: guided-wave SHM deployments on aircraft/bridges; sensor network reliability data

**Part 9 — Applications & Technology** (7,000 w)
- 9.1 Machine elements: rolling-element bearings (Lundberg–Palmgren/ISO 281 life), journal bearings, gears (bending/contact fatigue), seals, clutches/brakes, springs, fasteners (bolted-joint preload physics), belt/chain drives
- 9.2 Structural applications: pressure vessels (ASME BPVC), pipelines (corrosion + fracture control), bridges (fatigue + fracture-critical members), buildings under wind/seismic loads, storage tanks, aircraft structures (fail-safe/damage-tolerance), composite airframe structures, wind-turbine blades (fatigue + aeroelastic design)
- 9.3 Energy applications: steam turbines (blade cooling, corrosion, creep), gas turbines (Brayton hot section, TBC coatings), hydro turbines (cavitation, runaway), wind turbines (aeroelastic control, drivetrain), solar thermal receivers, flywheels, pumped hydro, fuel-cell stacks (engineering application), generators/motors (electromechanical conversion application)
- 9.4 Transportation applications: automotive powertrain, chassis/suspension, brakes (friction materials, fade physics), aerodynamics of vehicles; aircraft loads/vibration; rail vehicle dynamics; Maglev systems (linear motor dynamics, guidance); ships (stability, seakeeping application); drones/VTOL rotor dynamics
- 9.5 Manufacturing applications: machining (tool materials, coolant, process optimization), grinding, forming (deep drawing, extrusion, forging), casting (mold design, feeding/riser physics), welding (process selection, distortion control, PWHT), heat treatment furnaces, surface engineering (PVD/CVD, shot peening, nitriding), powder metallurgy, additive manufacturing (LPBF, DED, binder jetting)
- 9.6 Sensors & instrumentation applications: strain gauges, pressure transducers, flow meters (orifice/Venturi/magnetic/ultrasonic), level sensors, temperature sensors, encoders, vibration sensors, MEMS IMUs, fiber-optic sensing systems
- 9.7 Condition monitoring & SHM applications: bearing fault diagnosis, gear mesh monitoring, turbine blade monitoring, bridge SHM, aircraft SHM (guided waves, AE)
- 9.8 NDE applications: weld inspection, casting inspection, pipeline inspection (ILI), aerospace NDE, composite inspection, digital radiography/tomosynthesis
- 9.9 Reliability applications: FRACAS programs, condition-based maintenance, reliability-centered maintenance, inspection interval optimization, warranty/spares planning
- 9.10 Human factors & safety applications: error-resistant design, automation design, accident investigation physics
- 9.11 Standards/certification applications: airworthiness certification physics, ASME code cases, ISO functional-safety levels, CE marking physics basis
- 9.12 Future technology watch: digital twins for engineered systems, physics-informed ML for remaining-life prediction, autonomous inspection robotics, advanced manufacturing monitoring

**Part 10 — Advanced & Specialized Topics** (5,500 w)
- 10.1 Topology optimization and generative design: SIMP, level-set methods, multi-physics constraints, manufacturing constraints
- 10.2 Additive manufacturing advanced physics: multi-physics melt-pool modeling, residual-stress mitigation, in-situ monitoring, qualification frameworks
- 10.3 EHL advanced topics: thermal and starvation effects, rough-surface EHL, transient EHL
- 10.4 Fracture mechanics in extreme environments: hydrogen embrittlement, irradiation-assisted cracking, high-temperature creep-fatigue-environment interactions
- 10.5 Fatigue of additively manufactured materials: defect-dominated initiation, process-parameter effects, anisotropy
- 10.6 Corrosion of complex alloys: nickel superalloys, titanium, aluminum alloys, coatings and surface treatments
- 10.7 Multibody dynamics advanced: flexible-body dynamics, contact algorithms, real-time simulation, digital twin kinematics
- 10.8 Aeroelastic tailoring and active control: flutter suppression, gust load alleviation, morphing structures
- 10.9 Rail vehicle dynamics advanced: wheel-rail contact mechanics (Kalker theory usage), curving, brake stability
- 10.10 Rotordynamics advanced: anisotropic bearings, tilting-pad bearings, magnetic bearings, flexible rotors, blade-root dynamics in turbomachinery
- 10.11 Magnetically levitated transport: linear synchronous motor dynamics, guideway interaction, switching dynamics
- 10.12 Biomechanics-adjacent applications: orthopedic implant fatigue, prosthetic materials — boundary flag → D38/D40
- 10.13 Machine-learning augmentation: ML for remaining-life prediction, anomaly detection in vibration, physics-informed surrogates — usage level; method theory → D42
- 10.14 Digital certification and model-based qualification: replacing some physical tests with validated simulation
- 10.15 Extreme-environment engineering physics: cryogenic structures, high-temperature ceramics, radiation environments — materials physics interface → D26–D28

**Part 11 — Comparative Analysis** (1,250 w)
- 11.1 D43 vs D01/D02: application of mechanics vs mechanics theory
- 11.2 D43 vs D09: applied structural/fracture mechanics vs continuum theory
- 11.3 D43 vs D26–D28: materials engineering vs materials physics
- 11.4 D43 vs D41/D42: engineering testing/simulation usage vs experimental/computational fundamentals
- 11.5 D43 vs D13/D30: sensor application physics vs device physics
- 11.6 D43 vs D06/D08: component thermodynamics/fluid machinery vs cycle/fluid theory
- 11.7 D43 vs D23/D29/D36/D45: boundary applications (nuclear components, superconductors, fusion hardware, propulsion) — all cross-reference only
- 11.8 D43 vs D37/D38/D40: environmental loads, biomechanics, medical devices — boundary statements
- 11.9 The "applied physics method" as a unifying comparative framework

**Part 12 — Open Problems & Research Frontiers** (1,500 w)
- 12.1 Predicting fatigue life with quantified uncertainty
- 12.2 First-principles prediction of friction and wear
- 12.3 Corrosion prediction in complex multi-material systems
- 12.4 Structural health monitoring reliability (POD for in-service inspection)
- 12.5 Digital twin fidelity and certification
- 12.6 Additive manufacturing residual stress and qualification
- 12.7 Creep-fatigue-environment interaction under extreme conditions
- 12.8 Quantum sensing for engineering metrology (boundary → D24/D30/D44)
- 12.9 Autonomous/robotic NDE deployment
- 12.10 Human factors quantification in safety physics
- 12.11 Grid-integration physics of renewable generation (boundary → D13/D36)
- 12.12 Climate-change-driven load extremes (wind, thermal, flood) — engineering response physics

**Part 13 — Reference & Technical Archive** (2,000 w)
- 13.1 Glossary (~250 terms, alphabetical, cross-linked to other domain glossaries)
- 13.2 Equation index (all Part-5 equations with symbols/units/validity)
- 13.3 Symbol index
- 13.4 Standards table: ASTM/ISO/ASME/VDI/IEC families relevant to engineering physics
- 13.5 Constants and conversion tables (units for stress, fracture, wear, vibration; SI↔US customary for K_IC etc.)
- 13.6 Physical constants used (CODATA 2022 references)
- 13.7 Historical timeline (machines → quality → OR → materials → tribology → digital)
- 13.8 Key scientists/engineers table
- 13.9 Data tables: typical material property ranges, fatigue-life ranges, NDT capability table, bearing life exponents
- 13.10 Nomenclature: engineering abbreviations (FEA, CFD, CAE, NDE, NDT, SHM, POD, MTBF, LRFD, ASD, FMEA, FRACAS, ODS, TMD, EHL, CFD...) with definitions

**Part 14 — Critical Synthesis** (1,250 w)
- 14.1 What applied physics achieves: turning laws into reliable artifacts
- 14.2 Intellectual strengths: empirical-model discipline, testing culture, standards system
- 14.3 Limitations: phenomenological models, extrapolation risk, human-factor opacity
- 14.4 Relationship to neighboring physics; the discipline's unique role
- 14.5 Future trajectory: digital twins, autonomous inspection, AI-augmented remaining-life
- 14.6 Assessment of the field's scientific maturity

**Part 15 — Research Bibliography & Source Archive** (1,500 w)
- 15.1 Annotated bibliography (converted from plan/BIBLIOGRAPHY.md, ~55 entries, tiered)
- 15.2 Citation conventions [D43-Bnn]
- 15.3 Source-verification log and cutoff note (2026-11-24)
- 15.4 Recommended reading paths by specialization

## Allocation rationale

Blueprint §13 standard tier = 75,000 w for D43. Deviations: Part 3 +1,250 vs 5% default (8,250) because applied physics has an unusually large terminology surface; Part 5 +750 because the empirical-equation catalog is the treatise's working core; Part 7 +2,250 because phenomena-under-real-conditions is where the physics lives; Part 9 +2,500 because this domain IS applications; Part 10 −250; Parts 11–15 reduced to keep total at 75,000. All other parts near defaults.

## Word-allocation summary

| Part | Title (abbrev.) | Words |
|------|------------------|-------|
| 1 | Introduction/Scope/Definition | 4,000 |
| 2 | Historical Development | 7,500 |
| 3 | Concepts & Terminology | 9,500 |
| 4 | Mathematical Foundations | 6,500 |
| 5 | Laws/Equations | 8,000 |
| 6 | Theoretical Frameworks | 6,000 |
| 7 | Phenomena & Mechanisms | 9,000 |
| 8 | Experimental Foundations | 4,500 |
| 9 | Applications & Technology | 7,000 |
| 10 | Advanced & Specialized Topics | 5,500 |
| 11 | Comparative Analysis | 1,250 |
| 12 | Open Problems & Frontiers | 1,500 |
| 13 | Reference & Technical Archive | 2,000 |
| 14 | Critical Synthesis | 1,250 |
| 15 | Bibliography | 1,500 |
| **Total** | | **75,000** |

## Hierarchical topic tree (≥3 levels; ~300 leaves)

Level 1 = Part; Level 2 = Chapter/Section group; Level 3 = subsection; Level 4 = leaf topics.

```
PART 1 — Introduction, Scope & Definition (4,000 w)
├─ 1.1 Discipline identity and definition
│  ├─ applied physics vs physics vs engineering — the bridge role
│  ├─ etymology: "applied" + "physics"; corpus DEPARTMENT IX placement
│  ├─ objects: machines, structures, materials processes, sensors, systems
│  └─ why a separate treatise exists (vs D09/D41/D42)
├─ 1.2 Scope map
│  ├─ in-scope domain list (10 sub-branches)
│  └─ out-of-scope boundary list (→ D01–D45)
├─ 1.3 Central questions
│  ├─ what does physics predict about real components?
│  ├─ how are laws converted to design rules?
│  └─ how is reliability quantified?
├─ 1.4 Boundary rulings (table vs D01–D45)
├─ 1.5 Prerequisites
│  ├─ D01 classical mechanics (statement level)
│  ├─ D06 thermodynamics; D08 fluids; D09 continuum
│  ├─ D11/D13 electromagnetism/electronics-light
│  ├─ D26–D28 materials-light; D42 computational usage
│  └─ D04 measurement/dimensional analysis
├─ 1.6 The applied-physics method
│  ├─ law → constitutive model → empirical correlation → design code → artifact
│  ├─ testing culture and standards system
│  └─ uncertainty, safety factors, reliability
├─ 1.7 Cross-reference conventions in this treatise
├─ 1.8 Epistemic levels in applied work (A laws → C/D models)
└─ 1.9 Contemporary relevance (aging infrastructure, energy transition, digital engineering)

PART 2 — Historical Development (7,500 w)
├─ 2.1 Prehistory–early modern
│  ├─ simple machines (lever, wheel, screw, wedge, pulley)
│  ├─ clockwork and automata (al-Jazari; Hellenistic tradition)
│  └─ Leonardo's notebooks: friction sketches, gear teeth, mechanisms
├─ 2.2 Steam engine era
│  ├─ Newcomen atmospheric engine (1712)
│  ├─ Watt's separate condenser + flyball governor (1765–89)
│  └─ machine tools: Maudslay screw lathe (1800); interchangeable parts
├─ 2.3 19th-century mechanization
│  ├─ armory practice and interchangeability (Whitney tradition)
│  ├─ Reuleaux, Theoretische Kinematik (1875); mechanism catalog (1882)
│  ├─ kinematics as discipline; Hartenberg–Denavit later formalism
│  └─ strength-of-materials maturation (Navier, Clapeyron, Saint-Venant)
├─ 2.4 Scientific management
│  ├─ Taylor, Principles of Scientific Management (1911)
│  ├─ Gilbreths: motion study, process charts, therbligs
│  └─ Gantt charts; scientific management diffusion
├─ 2.5 Quality control
│  ├─ Shewhart control charts (1924–25); Economic Control of Quality (1931)
│  ├─ Dodge–Romig acceptance sampling (1925)
│  ├─ Deming: PDCA, 14 points, Out of the Crisis (1986)
│  ├─ Juran; Crosby; Six Sigma (Motorola 1980s)
│  └─ Toyota Production System; lean manufacturing physics
├─ 2.6 Operations research & systems engineering
│  ├─ WWII OR: Blackett's circus, convoy optimization, Turing anti-submarine
│  ├─ Dantzig simplex method (1947); linear programming
│  ├─ queueing theory; game theory applications
│  └─ systems engineering: RAND, defense procurement, NASA systems
├─ 2.7 Materials & mechanical science foundations
│  ├─ Sorley optical metallurgy; Bain TTT diagrams (1930s)
│  ├─ Timoshenko history of strength of materials (1953)
│  ├─ Dieter Mechanical Metallurgy; Callister; Ashby selection
│  └─ engineering education canon (Shigley, Juvinall, Budynas, Norton)
├─ 2.8 Tribology
│  ├─ Coulomb (1785) and Amontons friction laws
│  ├─ Hertz contact (1882); Stribeck curve (1902)
│  ├─ Archard wear law (1953); Blok flash temperature (1937)
│  ├─ Grubin/Ertel elastohydrodynamics (1939–49)
│  ├─ Jost 1966 report coins "tribology"; STLE founding (1964)
│  ├─ Bowden & Tabor Friction and Lubrication of Solids (1950/58)
│  └─ Hutchings, Szeri, Hamrock, Gohar; Johnson Contact Mechanics
├─ 2.9 Fracture / fatigue / creep science
│  ├─ Wöhler S–N curves (1850s–70s)
│  ├─ Griffith energy criterion (1921); Irwin K_I (1957); Rice J (1968)
│  ├─ Paris & Erdogan crack-growth law (1963)
│  ├─ Coffin–Manson strain-life (1953–54); Basquin stress-life (1910)
│  ├─ Miner cumulative damage (1945); rainflow counting (Downing & Socie 1982)
│  ├─ Norton creep law (1929); Larson–Miller (1952); Monkman–Grant
│  └─ Evans corrosion/passivation theory; Wagner–Traud mixed potential
├─ 2.10 Reliability engineering
│  ├─ Weibull distribution (1939/1951); weakest-link model
│  ├─ MIL-HDBK-217 lineage; parts-count vs stress-analysis methods
│  ├─ FRACAS; FMEA/FMECA; fault-tree analysis
│  └─ probabilistic design: FORM/SORM; partial safety factors
├─ 2.11 Digital engineering era
│  ├─ FEA: Turner et al. 1956 stiffness method; NASTRAN; ANSYS/Abaqus era
│  ├─ multibody dynamics software; Adams, RecurDyn, Simpack
│  ├─ topology optimization: Bendsøe & Kikuchi 1988; commercial tools
│  ├─ digital NDT: CT, phased-array UT, guided waves, AE
│  ├─ condition monitoring: vibration analytics, oil analysis, thermography
│  ├─ additive manufacturing: stereolithography 1980s → LPBF/DED today
│  └─ digital twins; physics-informed ML; autonomous inspection robotics
├─ 2.12 Historical controversies & corrections
│  ├─ Reuleaux priority vs Hellenistic/al-Jazari precedents
│  ├─ Taylor vs Gilbreths attribution
│  ├─ "tribology is new" myth (Jost named a field, not the phenomena)
│  ├─ fatigue history: Wöhler's axle tests vs Rankine's fatigue debates
│  └─ corrosion theory lineage: Evans vs Wagner–Traud vs later mixed-potential refinements
└─ 2.13 Engineering-physics historiography
   ├─ how standards bodies shaped practice (ASTM 1898, ASME 1880, ISO 1947)
   ├─ wartime acceleration of materials/testing science
   └─ the "engineering science" movement (Brush, MIT 1900s–30s)

PART 3 — Concepts & Terminology (9,500 w)
├─ 3.1 Machines & mechanisms vocabulary
│  ├─ kinematic chain; mechanism vs machine; DOF counting
│  ├─ Grashof condition; inversion; toggle positions
│  ├─ cam types (radial, cylindrical, globoidal); follower motion laws
│  ├─ gear types (spur, helical, bevel, worm); gear train ratios
│  ├─ linkage synthesis; belt/chain drive types
│  └─ bearing types: journal, rolling-element, thrust, magnetic, air
├─ 3.2 Rotordynamics vocabulary
│  ├─ rotor, critical speed, Campbell diagram
│  ├─ whirl: forward/backward subsynchronous; oil whirl/oil whip
│  ├─ balancing grades ISO 1940; residual unbalance
│  ├─ seal rub, thermal bow, loose parts
│  └─ tilting-pad, anisotropic, magnetic bearings
├─ 3.3 Tribology vocabulary
│  ├─ friction concepts
│  │  ├─ coefficient of friction μ (static/kinetic/rolling)
│  │  ├─ friction velocity and temperature dependence
│  │  └─ friction anisotropy; direction dependence
│  ├─ lubrication regimes
│  │  ├─ boundary lubrication; adsorbed/boundary films
│  │  ├─ mixed lubrication; starved EHL
│  │  └─ hydrodynamic vs EHL vs elastohydrodynamic regimes
│  ├─ contact mechanics terms
│  │  ├─ Hertzian contact; contact radius a; p0 pressure
│  │  ├─ subsurface shear stress; orthogonal shear
│  │  └─ real vs apparent area of contact
│  ├─ wear mechanisms
│  │  ├─ adhesive; abrasive (two-/three-body); fatigue
│  │  ├─ corrosive; fretting; erosion; cavitation
│  │  └─ wear coefficient k; specific wear rate k′
│  └─ surface engineering terms
│     ├─ coatings: PVD, CVD, DLC, thermal spray
│     ├─ shot peening; laser peening; surface texturing
│     └─ nitriding; carburizing; induction hardening; boriding
├─ 3.4 Structural mechanics vocabulary
│  ├─ stress/strain measures; von Mises, Tresca, max shear
│  ├─ stress concentration Kt; notch sensitivity q; size effect
│  ├─ fatigue limit/endurance limit; Haigh/Goodman diagrams
│  ├─ fracture toughness KIc; J-integral; crack driving force
│  ├─ residual stress; HAZ; PWHT
│  └─ buckling: Euler, local, lateral-torsional
├─ 3.5 Failure vocabulary
│  ├─ fatigue, creep, stress relaxation, buckling, fracture modes
│  ├─ corrosion types: general, pitting, crevice, galvanic, SCC, HE
│  ├─ wear mechanisms taxonomy
│  └─ failure analysis vocabulary: fractography, root cause, contributing factors
├─ 3.6 Vibration vocabulary
│  ├─ modal analysis; natural frequency; mode shape; damping ratio ζ
│  ├─ transmissibility; amplification factor; Q factor
│  ├─ ODS; operational deflection shapes
│  ├─ damping treatments: viscoelastic, TMD, tuned liquid damper
│  ├─ isolation: base isolation, vibration isolators, negative-stiffness
│  └─ environmental vibration: vortex shedding, galloping, flutter, buffeting
├─ 3.7 Vehicle/transport vocabulary
│  ├─ slip angle α; slip ratio κ; traction circle
│  ├─ understeer/oversteer gradient; neutral steer
│  ├─ weight transfer; roll steer; camber/toe geometry
│  ├─ ride frequency; hop, pitch, roll modes
│  ├─ hunting; curving speed; flange contact
│  └─ braking physics; ABS/ESC intervention; adhesion limits
├─ 3.8 Energy-systems vocabulary
│  ├─ capacity factor; energy yield; availability of turbines
│  ├─ Betz limit 16/27; tip-speed ratio; power coefficient Cp
│  ├─ cavitation number σ; NPSH; runaway speed
│  ├─ affinity laws; specific speed ns; specific diameter
│  ├─ isentropic efficiency; polytropic efficiency
│  ├─ effectiveness–NTU; LMTD; overall U
│  └─ blade cooling; TBC; pitch/yaw control; cut-in/cut-out wind speeds
├─ 3.9 Sensor vocabulary
│  ├─ transduction; sensitivity; gauge factor GF
│  ├─ Wheatstone bridge; temperature compensation; self-heating
│  ├─ RTD/thermocouple types; cold-junction compensation
│  ├─ piezoelectric charge amplifier; charge leakage
│  ├─ FBG interrogation; wavelength-division multiplexing
│  ├─ MEMS accelerometer/gyro principles; damping physics
│  └─ accuracy vs precision vs resolution vs hysteresis vs drift
├─ 3.10 NDE/SHM vocabulary
│  ├─ UT/ET/RT/IRT/AE/XCT/PT/MT/VT; guided waves; impedance
│  ├─ POD probability of detection; coverage; calibration blocks
│  ├─ eddy-current skin depth δ; lift-off
│  ├─ radiographic contrast; digital radiography/tomosynthesis
│  └─ structural health monitoring; sensor networks; digital twin inspection
├─ 3.11 Manufacturing vocabulary
│  ├─ chip formation; rake angle; shear angle; built-up edge
│  ├─ tool life; Taylor equation; specific cutting energy; MRR
│  ├─ surface finish Ra/Rz/Ra roughness parameters
│  ├─ yield criteria use; springback; r-value; Lüders bands
│  ├─ mushy zone; solidification path; hot tearing
│  ├─ weld penetration; HAZ; dilution; PWHT
│  ├─ diffusion bonding; brazing; soldering; sintering
│  └─ AM: melt pool; keyholing; lack of fusion; balling; anisotropy
├─ 3.12 Reliability/safety vocabulary
│  ├─ failure mode vs failure mechanism; FMEA/FMECA
│  ├─ FRACAS; MTBF; availability; failure rate λ; bathtub curve
│  ├─ redundancy; common-cause failure; hidden failure
│  ├─ safety factor vs partial factors; LRFD vs ASD
│  ├─ reliability index β; target reliability levels
│  ├─ defense in depth; ALARP; Swiss-cheese model
│  └─ HAZOP; FTA; HFACS; human error taxonomy
├─ 3.13 Terminology distinction tables
│  ├─ stress-life vs strain-life vs crack-growth fatigue
│  ├─ creep vs stress relaxation vs viscoelasticity
│  ├─ corrosion vs rust; pitting vs crevice
│  ├─ NDE vs NDT; inspection vs qualification
│  ├─ accuracy vs precision vs resolution
│  ├─ mechanism vs machine; kinematic pair vs joint
│  ├─ safety factor vs reliability index vs partial factors
│  ├─ slip angle vs slip ratio vs sideslip
│  ├─ hydrodynamic vs EHL vs boundary lubrication
│  ├─ critical speed vs natural frequency vs resonance
│  ├─ modal analysis vs ODS vs operating deflection
│  └─ green density vs sintered density vs final part density (PM)
└─ 3.14 Common misconceptions catalog
   ├─ safety factor solves all uncertainty
   ├─ inspected = safe
   ├─ fatigue limit is universal
   ├─ EHL = hydrodynamic lubrication
   ├─ vibration is always bad
   ├─ tribology is a new field
   ├─ corrosion = rust
   ├─ NDT finds all defects
   ├─ digital twin replaces testing
   └─ empirical equations are laws

PART 4 — Mathematical Foundations (6,500 w)
├─ 4.1 Engineering math toolkit
│  ├─ vectors/matrices for stress states and transformations
│  ├─ complex numbers for harmonic response
│  ├─ tensor transforms for anisotropic materials (usage level)
│  └─ dimensional consistency in engineering equations
├─ 4.2 Ordinary differential equations
│  ├─ second-order systems; free/forced response
│  ├─ modal decomposition; eigenvalue problems
│  ├─ transfer functions; frequency response functions
│  └─ time-domain vs frequency-domain analysis
├─ 4.3 Fourier analysis & FFT
│  ├─ spectra of vibration and noise
│  ├─ windowing; leakage; aliasing
│  ├─ order tracking for rotating machinery
│  └─ cepstrum for gearbox diagnostics (usage level)
├─ 4.4 Probability & statistics
│  ├─ distributions: Weibull, lognormal, normal, exponential
│  ├─ confidence intervals; hypothesis testing
│  ├─ regression; least squares; DOE basics
│  └─ SPC math: control charts, Cpk, process capability
├─ 4.5 Dimensional analysis & similitude
│  ├─ Buckingham π for turbomachinery/pumps/fans
│  ├─ Reynolds, Froude, Euler, Mach numbers in rotating machinery
│  ├─ model testing and scaling laws
│  └─ specific speed as dimensionless similarity parameter
├─ 4.6 Finite element method as applied tool
│  ├─ weak form intuition; element types (truss, beam, shell, solid)
│  ├─ mesh convergence practice; h vs p refinement
│  ├─ boundary-condition fidelity; contact elements
│  ├─ material models: elastic, plastic, damage, viscoelastic
│  └─ solver types: implicit/explicit; nonlinear convergence
├─ 4.7 Optimization methods
│  ├─ SIMP topology optimization; level-set methods
│  ├─ gradient-based design; sensitivity analysis
│  ├─ multi-objective trade-offs; Pareto fronts
│  └─ reliability-based design optimization (RBDO)
├─ 4.8 Numerical methods for engineering problems
│  ├─ ODE/DAE time integration; explicit vs implicit
│  ├─ contact algorithms; penalty vs Lagrange multiplier
│  └─ reduced-order modeling for real-time digital twins
├─ 4.9 Estimation & uncertainty propagation
│  ├─ GUM usage; uncertainty budgets
│  ├─ Monte Carlo propagation for reliability
│  └─ calibration chains in engineering measurement
├─ 4.10 Time-series & signal processing
│  ├─ envelope analysis for bearing faults
│  ├─ order tracking; tachometer-based resampling
│  ├─ spectral kurtosis; wavelet transforms (usage level)
│  └─ condition-indicator extraction and trending
└─ 4.11 Mathematical modeling practice
    ├─ model-form uncertainty; calibration vs validation
    ├─ surrogate models; response surfaces
    └─ dimensional consistency checks as debugging tool

PART 5 — Laws, Principles & Equations (8,000 w)
├─ 5.1 Conservation principles (applied)
│  ├─ control-volume mass/momentum/energy for turbomachinery
│  ├─ Bernoulli with losses; Darcy–Weisbach friction factor
│  ├─ Euler turbine equation; velocity triangles
│  └─ continuity for piping systems
├─ 5.2 Friction & lubrication equations
│  ├─ Coulomb law F = μN; limits and exceptions
│  ├─ Stribeck curve parameterization; bearing parameter
│  ├─ hydrodynamic journal-bearing Sommerfeld number
│  └─ EHL film thickness equations (Hamrock–Dowson)
├─ 5.3 Contact mechanics equations (applied usage)
│  ├─ Hertz: contact radius a, approach δ, p0 = 3P/(2πa²)
│  ├─ subsurface stress maxima; orthogonal shear stress
│  ├─ elastic-plastic contact limits; Brinell/Shore hardness links
│  └─ Cattaneo–Mindlin tangential contact (usage level)
├─ 5.4 Wear equations
│  ├─ Archard law V = kWL/H; dimensionless wear coefficient
│  ├─ specific wear rate k′ (mm³/N·m); material pair dependence
│  └─ fretting wear regimes; third-body effects
├─ 5.5 Fatigue equations catalog
│  ├─ stress-life (high-cycle) framework
│  │  ├─ Basquin: σa = σf′(2Nf)^b; endurance limit
│  │  ├─ knee point / transition life N_t
│  │  └─ Marin factors: ka, kb, kc, kd, ke, kf
│  ├─ strain-life (low-cycle) framework
│  │  ├─ Coffin–Manson: εa = εf′(2Nf)^c + σf′/E(2Nf)^b
│  │  ├─ elastic + plastic strain decomposition
│  │  └─ transition-life where stress-life meets strain-life
│  ├─ mean-stress correction frameworks
│  │  ├─ Goodman: σa/S_e + σm/σu = 1/SF
│  │  ├─ Soderberg; Gerber parabola; Morrow
│  │  └─ Smith–Watson–Topper (SWT) parameter
│  ├─ crack-growth (damage tolerance) framework
│  │  ├─ Paris: da/dN = C(ΔK)^m; threshold ΔKth
│  │  ├─ Walker/Elber/closure corrections
│  │  └─ K_max vs ΔK control regimes
│  ├─ cumulative damage framework
│  │  ├─ Miner's rule; Palmgren–Miner linear damage
│  │  ├─ non-linear damage models (Marco–Starkey, Chaboche)
│  │  └─ sequence effects; load-interaction models
│  ├─ cycle-counting framework
│  │  ├─ rainflow counting (ASTM E1049)
│  │  ├─ range-pair; level-crossing counting
│  │  └─ damage-equivalent ranges from service spectra
│  └─ combined / multiaxial fatigue
│     ├─ Haigh diagram; constant-life diagram
│     ├─ critical-plane vs invariant (von Mises, max-shear) approaches
│     └─ multiaxial strain-life (Fatemi–Socie)
├─ 5.6 Fracture mechanics equations
│  ├─ K_I = Yσ√(πa); Y geometry factor
│  ├─ G = K²/E′; Irwin plastic-zone correction
│  ├─ J-integral; JIc; CTOA for ductile tearing
│  └─ residual strength σ_c = K_Ic/(Y√(πa)) — damage tolerance
├─ 5.7 Creep & stress relaxation
│  ├─ Norton: ε̇ = Aσⁿ exp(−Q/RT); secondary creep rate
│  ├─ Larson–Miller: P = T(C + log t_r)
│  ├─ Monkman–Grant: ε̇_min · t_r = constant
│  └─ stress relaxation: σ(t) decay in bolts/springs
├─ 5.8 Corrosion electrochemistry
│  ├─ mixed-potential theory; Evans diagrams
│  ├─ Tafel kinetics; corrosion current i_corr
│  ├─ Faraday's law: CR = K·i_corr/(ρ·n); penetration rate
│  ├─ passivation; pitting potential Epit; crevice chemistry
│  └─ polarization resistance (LPR) usage
├─ 5.9 Solidification equations
│  ├─ Stefan condition; interface velocity V = (k/(ρL))·G
│  ├─ Scheil equation: C_s = C_0(1−f_s)^(1/k−1)
│  ├─ G/R ratio; constitutional supercooling criterion
│  └─ hot-tearing criteria (Clyne–Davies, Sigworth)
├─ 5.10 Welding heat-flow equations
│  ├─ Rosenthal moving point/line source solution
│  ├─ cooling time t8/5; HAZ peak temperature
│  ├─ heat input Q = ηVI/v; dilution estimates
│  └─ residual stress frameworks (inherent strain, eigenstrain)
├─ 5.11 Turbomachinery equations
│  ├─ Euler turbine equation Δh0 = U(Vθ1 − Vθ2)
│  ├─ velocity triangles; degree of reaction
│  ├─ isentropic/polytropic efficiency; stage loading ψ
│  └─ De Haller number; diffusion factor; incidence loss
├─ 5.12 Pump/fan/compressor equations
│  ├─ affinity laws: Q∝N, H∝N², P∝N³; affinity parabola
│  ├─ specific speed ns; specific diameter; BEP
│  ├─ cavitation number σ; NPSH required/available
│  ├─ compressor isentropic work; pressure ratio; surge margin
│  └─ fan laws; system resistance curve intersection
├─ 5.13 Heat exchanger equations
│  ├─ effectiveness–NTU; ε-NTU relations per configuration
│  ├─ LMTD method; overall U; fouling factor
│  └─ phase-change condensation/evaporation coefficients
├─ 5.14 Vehicle dynamics equations
│  ├─ bicycle model; understeer gradient
│  ├─ linear tire model Fy = −Cα·α; cornering stiffness
│  ├─ weight transfer ΔW = m·a·h/L; load sensitivity
│  └─ quarter-car model; natural frequencies of suspension modes
├─ 5.15 Rotor dynamics equations
│  ├─ Jeffcott rotor: critical speed ω_c = √(k/m)
│  ├─ unbalance response amplitude; synchronous excitation
│  ├─ gyroscopic moment; forward/backward whirl
│  └─ Campbell diagram construction; separation margins (API 617)
├─ 5.16 Reliability equations
│  ├─ Weibull: F(t) = 1 − exp[−(t/η)^β]; reliability R(t)
│  ├─ exponential failure; MTBF = 1/λ; availability A = MTBF/(MTBF+MTTR)
│  ├─ bathtub curve regimes; failure rate functions
│  └─ partial-factor design: Σγ_i·S_i ≤ R_k/γ_R; FORM/SORM indices
├─ 5.17 Machine tool equations
│  ├─ Taylor tool life: V·Tⁿ = C; extended Taylor
│  ├─ specific cutting energy u_c; MRR = V·f·d
│  ├─ cutting force model; resultant force coefficients
│  └─ surface roughness model Ra ≈ f²/(8r) for turning
├─ 5.18 Equation catalog table
│  ├─ all equations with symbols/units/validity/Level tags
│  └─ empirical vs theoretical vs semi-empirical classification
└─ 5.19 Cross-domain equation dependencies
    ├─ which equations live in D06/D08/D09/D26–D28 (cite, don't duplicate)
    └─ D43-specific derived forms and engineering adaptations

PART 6 — Theoretical Frameworks & Models (6,000 w)
├─ 6.1 The applied-physics model hierarchy
│  ├─ law → constitutive → empirical → design code → artifact
│  ├─ model fidelity vs cost trade-offs
│  └─ when to use which model (decision trees)
├─ 6.2 Friction/lubrication frameworks
│  ├─ hydrodynamic theory (Reynolds equation usage)
│  ├─ EHL theory (Hamrock/Johnson/Dowson framework)
│  ├─ boundary lubrication models; adsorbed films
│  └─ mixed-regime transition models; Stribeck interpolation
├─ 6.3 Contact mechanics frameworks
│  ├─ Hertz elastic; elastic-plastic (Johnson)
│  ├─ rough-surface models (Greenwood–Williamson, Persson)
│  └─ Cattaneo–Mindlin tangential; partial slip
├─ 6.4 Fatigue frameworks
│  ├─ stress-life (high-cycle); strain-life (low-cycle)
│  ├─ crack-growth (damage tolerance); Miner's rule
│  ├─ cycle-counting frameworks (rainflow)
│  └─ mean-stress correction frameworks (Goodman, SWT, Walker)
├─ 6.5 Fracture frameworks
│  ├─ LEFM (K, G); EPFM (J, CTOA)
│  ├─ damage-tolerance vs fail-safe vs safe-life philosophies
│  └─ residual-strength analysis; inspection-interval logic
├─ 6.6 Creep frameworks
│  ├─ Norton secondary creep; Larson–Miller life prediction
│  ├─ continuum damage mechanics (Kachanov–Rabotnov) usage
│  └─ creep-fatigue interaction models (linear damage, SRP)
├─ 6.7 Corrosion frameworks
│  ├─ mixed-potential theory; passivity breakdown
│  ├─ pitting propagation; crevice chemistry
│  ├─ SCC mechanistic models; hydrogen embrittlement
│  └─ corrosion-fatigue coupling
├─ 6.8 Solidification frameworks
│  ├─ enthalpy method; phase-field preview
│  ├─ mushy-zone models; microsegregation
│  └─ hot-tearing models; feeding/riser design physics
├─ 6.9 Welding frameworks
│  ├─ Rosenthal heat-flow; HAZ microstructure models
│  ├─ residual-stress frameworks; distortion models
│  └─ weldability diagrams (Ito–Bessyo, CEN)
├─ 6.10 AM frameworks
│  ├─ thermal melt-pool models (Rosenthal/Eagar–Tsai)
│  ├─ defect criteria: lack-of-fusion, keyholing, balling
│  └─ microstructure-property links; residual stress
├─ 6.11 Vibration frameworks
│  ├─ modal analysis; FRF/receptance methods; OMA
│  ├─ damping models: viscous, hysteretic, Coulomb, modal
│  └─ nonlinear vibration: jump, subharmonics, internal resonance
├─ 6.12 Aeroelasticity frameworks
│  ├─ Theodorsen/strip theory usage; flutter determinant
│  ├─ vortex-shedding models (Scruton number, lift coefficient)
│  └─ buffeting response; gust response factors
├─ 6.13 Vehicle dynamics frameworks
│  ├─ linear bicycle model; nonlinear extensions
│  ├─ tire models: Pacejka magic formula; brush model
│  └─ multibody vehicle models; ADAMS/CARSim usage
├─ 6.14 Rotor dynamics frameworks
│  ├─ Jeffcott/Laval rotor; finite-element rotor models
│  ├─ bearing-coefficient models; anisotropic supports
│  └─ stability analysis: oil whip threshold; aerodynamic cross-coupling
├─ 6.15 Reliability frameworks
│  ├─ Weibull analysis; FMEA/FMECA; FTA
│  ├─ FORM/SORM; Bayesian updating with inspection data
│  └─ repairable vs non-repairable system models
├─ 6.16 Quality/statistical frameworks
│  ├─ SPC control charts; process capability Cpk
│  ├─ acceptance sampling; AQL/RQL
│  └─ Six Sigma DMAIC; lean physics (waste = energy/material entropy)
├─ 6.17 Sensor frameworks
│  ├─ transduction chains; signal conditioning
│  ├─ bridge measurement theory; Wheatstone bridge physics
│  ├─ FBG interrogation physics; wavelength demodulation
│  └─ MEMS sensing principles; closed-loop vs open-loop
├─ 6.18 NDE frameworks
│  ├─ UT beam physics; flaw response; amplitude vs TOFD vs PAUT
│  ├─ ET skin effect and lift-off; RT contrast; IRT thermal wave depth
│  ├─ AE source physics; guided-wave mode conversion
│  └─ XCT reconstruction physics; digital radiography
├─ 6.19 Optimization frameworks
│  ├─ topology optimization (SIMP, level-set)
│  ├─ design for manufacture/assembly
│  └─ reliability-based design optimization (RBDO)
└─ 6.20 Safety frameworks
    ├─ defense-in-depth; ALARP; hazard analysis (HAZOP/FTA/FMEA)
    ├─ Swiss-cheese model; HFACS; SAE ARP4761
    └─ human factors integration into physics-based design

PART 7 — Phenomena & Mechanisms (9,000 w)
├─ 7.1 Tribological phenomena
│  ├─ stick-slip; junction growth; friction heating
│  ├─ third-body layers; debris beds; transfer films
│  ├─ fretting damage; fretting fatigue; false brinelling
│  └─ scuffing/seizure; galling; cold welding of contacts
├─ 7.2 Contact phenomena
│  ├─ Hertzian pressure; subsurface shear maxima
│  ├─ plasticity initiation at contact edges
│  ├─ micro-contact of rough surfaces; real area of contact
│  └─ partial slip; Mindlin tangential hysteresis
├─ 7.3 Lubrication phenomena
│  ├─ hydrodynamic wedge formation; Sommerfeld number
│  ├─ EHL film collapse; starvation; thermal effects
│  ├─ piezoviscous and elastic deformation coupling
│  └─ boundary film formation; additive chemistry
├─ 7.4 Wear phenomena
│  ├─ adhesive wear; junction shear; material transfer
│  ├─ abrasive wear; two-body vs three-body; ploughing vs cutting
│  ├─ fatigue wear; pitting; spalling; white etching layers
│  ├─ corrosive wear; erosion; cavitation erosion
│  └─ fretting; wear debris oxide layers
├─ 7.5 Fatigue phenomena
│  ├─ initiation mechanisms
│  │  ├─ surface initiation: persistent slip bands, extrusions/intrusions
│  │  ├─ subsurface initiation: inclusions, pores, non-metallics
│  │  ├─ notch-root vs smooth-specimen initiation
│  │  └─ multiaxial initiation sites
│  ├─ propagation signatures
│  │  ├─ striation formation (per-cycle advance)
│  │  ├─ beach marks (load-level changes); ratchet marks (origin fan)
│  │  └─ striation spacing vs da/dN correlation
│  ├─ mean-stress and mean-strain effects
│  │  ├─ residual-stress effect on crack initiation
│  │  ├─ mean-stress correction validation
│  │  └─ residual compressive stress benefit (shot peening)
│  ├─ environmental coupling
│  │  ├─ corrosion fatigue; hydrogen-assisted fatigue
│  │  ├─ fretting fatigue; contact-fatigue pitting (bearings/gears)
│  │  └─ creep-fatigue interaction regimes
│  └─ multiaxial fatigue
│     ├─ proportional vs non-proportional loading
│     ├─ critical-plane vs invariant approaches
│     └─ out-of-phase bending/torsion effects
├─ 7.6 Fracture phenomena
│  ├─ ductile tearing; void nucleation/coalescence; dimple rupture
│  ├─ cleavage; intergranular; quasi-cleavage
│  ├─ ductile-to-brittle transition; nil-ductility temperature
│  └─ dynamic fracture; crack branching; arrest
├─ 7.7 Creep phenomena
│  ├─ primary/secondary/tertiary creep stages
│  ├─ grain-boundary sliding; cavitation; W-type cracking
│  ├─ stress relaxation vs creep distinction
│  └─ creep of weldments and HAZ; Type IV cracking
├─ 7.8 Corrosion phenomena
│  ├─ passivation and breakdown; pitting initiation/growth
│  ├─ crevice corrosion chemistry; oxygen depletion
│  ├─ galvanic series effects; differential aeration
│  ├─ SCC: anodic dissolution vs hydrogen mechanisms
│  ├─ hydrogen embrittlement; hydrogen-assisted cracking
│  └─ corrosion under insulation (CUI); microbiologically influenced corrosion
├─ 7.9 Solidification phenomena
│  ├─ dendrite growth; columnar vs equiaxed; CET
│  ├─ constitutional supercooling; microsegregation
│  ├─ macrosegregation; shrinkage porosity; pipe
│  ├─ hot tearing mechanism; strain rate in mushy zone
│  └─ mold-metal heat transfer; chills; feeding/riser physics
├─ 7.10 Welding phenomena
│  ├─ HAZ thermal cycles; transformation diagrams (CCT)
│  ├─ residual stress formation; distortion mechanisms
│  ├─ weld defects: porosity, cracking, LOF, inclusions, undercut
│  ├─ hot cracking; solidification cracking; hydrogen cracking
│  └─ PWHT effects; stress relief; tempering
├─ 7.11 Forming phenomena
│  ├─ yield-criteria behavior; anisotropy; r-value
│  ├─ Lüders bands; yield point elongation; stretcher strains
│  ├─ work hardening; springback physics; earing
│  ├─ deep-drawing limit; redrawing limit; thinning
│  └─ hot vs cold working; recovery/recrystallization
├─ 7.12 AM phenomena
│  ├─ melt-pool dynamics; Marangoni convection
│  ├─ keyholing; lack-of-fusion; balling; denudation
│  ├─ residual stress; distortion; support removal
│  ├─ anisotropy mechanisms; texture development
│  └─ powder-bed interactions; spatter; gas porosity
├─ 7.13 Vibration phenomena
│  ├─ resonance; amplification; beating
│  ├─ nonlinear jump; subharmonics; internal resonance
│  ├─ modal coupling; closely spaced modes
│  ├─ damping mechanisms: material, viscous, friction, aerodynamic
│  └─ isolator physics; transmissibility curves
├─ 7.14 Rotor phenomena
│  ├─ critical speed passage; amplification factor
│  ├─ subsynchronous whirl; oil whirl → oil whip transition
│  ├─ rub signatures; thermal bow; bow growth
│  ├─ unbalance response; misalignment response
│  └─ aerodynamic cross-coupling in turbomachinery
├─ 7.15 Aeroelastic phenomena
│  ├─ divergence mechanism; torsional divergence
│  ├─ flutter mechanism: bending-torsion coupling; binary flutter
│  ├─ vortex-induced vibration; lock-in; Scruton number
│  ├─ galloping mechanism; wake galloping
│  └─ buffeting; gust response; atmospheric turbulence
├─ 7.16 Vehicle dynamics phenomena
│  ├─ weight transfer; roll steer; camber thrust
│  ├─ tire slip saturation; combined slip; friction ellipse
│  ├─ understeer/oversteer transitions; limit handling
│  └─ ABS/ESC intervention physics; braking distance limits
├─ 7.17 Rail phenomena
│  ├─ hunting instability; wheelset conicity; Kalker theory
│  ├─ flange contact; curve negotiation; cant deficiency
│  ├─ wheel/rail wear; corrugation; rolling contact fatigue (RCF)
│  └─ squeal mechanism; brake fade; adhesion in curves
├─ 7.18 Rotating-machinery fluid phenomena
│  ├─ cavitation inception; bubble collapse damage
│  ├─ blade passage vortex; tip-leakage vortex
│  ├─ stall; surge; rotating stall in compressors
│  └─ windage; seal leakage; secondary flows
├─ 7.19 Structural dynamics phenomena
│  ├─ wind-induced vibration of tall structures
│  ├─ footbridge lateral vibration; crowd synchronization (Millennium Bridge)
│  ├─ seismic response amplification; base shear
│  └─ human-induced vibration; walking excitation
├─ 7.20 Sensor phenomena
│  ├─ piezoelectric charge leakage; low-frequency limit
│  ├─ strain-gauge self-heating; apparent strain
│  ├─ FBG strain–temperature cross-sensitivity
│  ├─ MEMS damping physics; squeeze-film damping
│  └─ sensor drift; hysteresis; long-term stability
├─ 7.21 NDE phenomena
│  ├─ UT beam spread; attenuation; near-field/far-field
│  ├─ eddy-current skin effect; lift-off effects
│  ├─ radiographic contrast; scatter; focal spot blur
│  ├─ AE waveform generation; source mechanisms
│  └─ guided-wave mode conversion; tomography
├─ 7.22 Reliability phenomena
│  ├─ bathtub curve regimes; infant mortality, random, wear-out
│  ├─ wear-out vs random failure; failure rate functions
│  ├─ common-cause failures; redundant system reliability
│  └─ hidden failures; proof-test intervals
├─ 7.23 Human factors phenomena (physics-adjacent)
│  ├─ error mechanisms: slip, lapse, violation, mistake
│  ├─ automation surprises; mode confusion
│  ├─ fatigue effects on human performance
│  └─ organizational factors in accident causation
└─ 7.24 Failure-analysis phenomena
    ├─ fractography reading: fatigue striations, cleavage facets
    ├─ beach marks vs striations; ratchet marks
    ├─ overload vs fatigue vs corrosion identification
    └─ forensics: preserve evidence; chain of custody

PART 8 — Experimental Foundations & Measurement (4,500 w)
├─ 8.1 Materials testing practice
│  ├─ tensile testing ASTM E8; extensometry; strain rates
│  ├─ hardness: Rockwell/Vickers/Knoop/Bir-Brinell
│  ├─ impact testing: Charpy/Izod; ductile-to-brittle transition
│  ├─ fatigue rigs: rotating bending, axial, torsion; ASTM E466/E468
│  ├─ creep rigs: dead-load, lever-arm, temperature control
│  └─ fracture toughness: ASTM E399 (K_Ic), E1820 (J_Ic); CT/SE(B)/DC(T) specimens
├─ 8.2 Tribology testing practice
│  ├─ pin-on-disc; four-ball; SRV; block-on-ring
│  ├─ Stribeck rig measurements; bearing test rigs
│  ├─ surface profilometry; SEM/AFM of worn surfaces
│  └─ friction/wear metrology; debris analysis
├─ 8.3 Vibration testing practice
│  ├─ modal hammer testing; impact testing
│  ├─ shaker testing: sine, random, shock
│  ├─ ODS measurement; laser vibrometry
│  ├─ run-up/coast-down; order tracking
│  └─ modal parameter extraction; curve fitting
├─ 8.4 Corrosion testing practice
│  ├─ salt-spray exposure; ASTM B117
│  ├─ electrochemical polarization; potentiodynamic scans
│  ├─ weight-loss coupons; crevice/pitting cells
│  └─ SCC test methods; hydrogen permeation tests
├─ 8.5 NDE testing practice
│  ├─ UT calibration blocks; reference standards
│  ├─ ET coil design; lift-off compensation
│  ├─ RT exposure techniques; digital radiography
│  ├─ IRT emissivity issues; thermal wave depth
│  ├─ AE sensor calibration; waveguide effects
│  └─ POD study design; hit/miss analysis
├─ 8.6 Machine-tool metrology
│  ├─ ballbar testing; Renishaw ballbar; ISO 230
│  ├─ laser interferometry; linear accuracy
│  ├─ circularity testing; volumetric error
│  └─ machine tool calibration chains
├─ 8.7 Fatigue data quality
│  ├─ scatter statistics; Weibull analysis of fatigue life
│  ├─ run-out treatment; censored data
│  ├─ mean-stress correction validation
│  └─ data pooling across labs; round-robin testing
├─ 8.8 V&V for engineering simulation
│  ├─ benchmark problems; standard test cases
│  ├─ mesh convergence studies; mesh independence
│  ├─ model-form uncertainty; calibration to test data
│  └─ validation metrics; prediction intervals
├─ 8.9 Standards bodies and testing regimes
│  ├─ ASTM test method families (E-series fatigue/fracture, C-series NDT)
│  ├─ ISO test methods; ASME BPVC test requirements
│  ├─ VDI guidelines; IEC functional-safety testing
│  └─ round-robin and proficiency testing programs
├─ 8.10 Accelerated life testing
│  ├─ Arrhenius model; Eyring model; inverse-power law
│  ├─ time–temperature superposition for polymers
│  ├─ acceleration factor calculation
│  └─ ALT limitations; mechanism-change risks
├─ 8.11 Environmental testing
│  ├─ thermal cycling; temperature extremes
│  ├─ vibration/shock profiles; sine-on-random
│  ├─ humidity; salt fog; combined environments
│  └─ qualification testing vs design limits
├─ 8.12 SHM field trials
│  ├─ guided-wave SHM on aircraft (e.g., FAA programs)
│  ├─ bridge SHM deployments; sensor networks
│  ├─ in-service monitoring data quality
│  └─ sensor durability; long-term reliability data
└─ 8.13 Measurement uncertainty in engineering tests
    ├─ uncertainty budgets for fatigue/fracture tests
    ├─ load-cell calibration; extensometer calibration
    └─ environmental effects on measurements

PART 9 — Applications & Technology (7,000 w)
├─ 9.1 Machine elements
│  ├─ rolling-element bearings: Lundberg–Palmgren/ISO 281 life
│  ├─ journal bearings: Sommerfeld design charts
│  ├─ gears: bending/contact fatigue; ISO 6336 rating
│  ├─ seals: lip seals, mechanical seals, labyrinth seals
│  ├─ clutches/brakes: friction materials; fade physics
│  ├─ springs: fatigue life; relaxation
│  ├─ fasteners: bolted-joint preload; VDI 2230
│  └─ belt/chain drives: tension, wear, alignment
├─ 9.2 Structural applications
│  ├─ pressure vessels: ASME BPVC design-by-rule/formula
│  ├─ pipelines: corrosion + fracture control; API 1104
│  ├─ bridges: fatigue-critical members; fracture-critical
│  ├─ buildings under wind/seismic loads
│  ├─ storage tanks: API 650/620; settlement
│  ├─ aircraft structures: fail-safe/damage-tolerance
│  ├─ composite airframe structures; bonded joints
│  └─ wind-turbine blades: fatigue + aeroelastic design
├─ 9.3 Energy applications
│  ├─ steam turbines: blade cooling, corrosion, creep
│  ├─ gas turbines: Brayton hot section, TBC, single-crystal blades
│  ├─ hydro turbines: cavitation, runaway, sediment erosion
│  ├─ wind turbines: aeroelastic control, drivetrain, gearbox
│  ├─ solar thermal receivers: heat transfer, creep
│  ├─ flywheels; pumped hydro; compressed air storage
│  ├─ fuel-cell stacks: engineering application (electrochemistry → D39)
│  └─ generators/motors: electromechanical conversion application
├─ 9.4 Transportation applications
│  ├─ automotive powertrain: engine cycles, transmission, hybrid
│  ├─ chassis/suspension; ride/handling trade-offs
│  ├─ brakes: friction materials, fade, ABS/ESC
│  ├─ vehicle aerodynamics: drag, lift, stability
│  ├─ aircraft loads/vibration; pressurization fatigue
│  ├─ rail vehicle dynamics; Maglev systems
│  ├─ ships: stability, seakeeping, propulsion
│  └─ drones/VTOL rotor dynamics; multirotor control physics
├─ 9.5 Manufacturing applications
│  ├─ machining
│  │  ├─ turning/milling/drilling/boring physics
│  │  ├─ tool materials: HSS, carbide, ceramic, CBN, diamond
│  │  ├─ coolant effects; minimum quantity lubrication
│  │  └─ process optimization; tool-life management
│  ├─ grinding
│  │  ├─ wheel selection; dressing; G-ratio
│  │  ├─ surface integrity; residual stress; burn
│  │  └─ specific grinding energy; coolant delivery
│  ├─ forming
│  │  ├─ deep drawing; redrawing; ironing
│  │  ├─ extrusion; forging; rolling; swaging
│  │  └─ sheet-metal forming limits; springback control
│  ├─ casting
│  │  ├─ mold design; feeding/riser physics; chills
│  │  ├─ solidification defects: porosity, hot tearing, shrinkage
│  │  └─ permanent vs expendable molds; investment casting
│  ├─ welding
│  │  ├─ arc welding: SMAW, GMAW, GTAW, FCAW
│  │  ├─ resistance; friction stir; laser/EB welding
│  │  └─ distortion control; PWHT; weld inspection
│  ├─ heat treatment
│  │  ├─ through-hardening; case hardening; tempering
│  │  ├─ nitriding; carburizing; induction; flame
│  │  └─ annealing; normalizing; stress relieving
│  ├─ surface engineering
│  │  ├─ PVD/CVD coatings; thermal spray; plating
│  │  └─ shot peening; laser peening; nitriding
│  ├─ powder metallurgy
│  │  ├─ pressing; sintering; sizing; infiltration
│  │  └─ metal injection molding (MIM)
│  └─ additive manufacturing
│     ├─ LPBF; electron-beam melting; DED; binder jetting
│     ├─ process monitoring; in-situ sensing
│     └─ qualification; standards (ASTM F42 committee)
├─ 9.6 Sensors & instrumentation applications
│  ├─ strain gauges: full-bridge, temperature compensation
│  ├─ pressure transducers; differential pressure
│  ├─ flow meters: orifice, Venturi, magnetic, ultrasonic, Coriolis
│  ├─ level sensors: ultrasonic, radar, capacitance, guided wave
│  ├─ temperature sensors: thermocouples, RTDs, thermistors
│  ├─ encoders/displacement: LVDT, linear encoder, proximity
│  ├─ vibration sensors: accelerometers, velocity, displacement
│  ├─ MEMS IMUs; fiber-optic sensing systems
│  └─ sensor fusion; smart sensors; wireless sensor networks
├─ 9.7 Condition monitoring & SHM applications
│  ├─ bearing fault diagnosis; characteristic frequencies
│  ├─ gear mesh monitoring; sideband analysis
│  ├─ turbine blade monitoring; blade-tip timing
│  ├─ bridge SHM; scour monitoring; scour + scour-hole effects
│  ├─ aircraft SHM: guided waves, AE, piezoelectric networks
│  └─ rotating machinery oil analysis; ferrography
├─ 9.8 NDE applications
│  ├─ weld inspection: UT, RT, phased-array, TOFD
│  ├─ casting inspection: X-ray, UT, dye penetrant
│  ├─ pipeline inspection: ILI tools, MFL, UT
│  ├─ aerospace NDE: eddy current for cracks, bond inspection
│  ├─ composite inspection: UT, shearography, thermography
│  └─ digital radiography/tomosynthesis; CT for additive parts
├─ 9.9 Reliability applications
│  ├─ FRACAS programs; closed-loop corrective action
│  ├─ condition-based maintenance; CBM
│  ├─ reliability-centered maintenance; RCM
│  ├─ inspection interval optimization; risk-based inspection
│  └─ warranty/spares planning; availability-driven logistics
├─ 9.10 Human factors & safety applications
│  ├─ error-resistant design; forcing functions
│  ├─ automation design; human-in-the-loop
│  ├─ accident investigation; physics-based causal analysis
│  └─ human performance modeling in safety cases
├─ 9.11 Standards/certification applications
│  ├─ airworthiness certification: FAR/CS physics basis
│  ├─ ASME BPVC code cases; PED; PED physics
│  ├─ ISO functional safety: IEC 61508/61511/62061; ISO 26262
│  ├─ CE marking physics basis; UL/NRTL
│  └─ regulatory physics: FDA device physics (boundary → D40)
└─ 9.12 Future technology watch
    ├─ digital twins for engineered systems
    ├─ physics-informed ML for remaining-life prediction
    ├─ autonomous inspection robotics; drones for NDE
    ├─ advanced manufacturing monitoring; in-situ sensing
    └─ quantum sensing for engineering metrology (boundary → D24/D30/D44)

PART 10 — Advanced & Specialized Topics (5,500 w)
├─ 10.1 Topology optimization & generative design
│  ├─ SIMP; level-set; evolutionary methods
│  ├─ multi-physics constraints; manufacturing constraints
│  └─ validation of optimized designs; certification issues
├─ 10.2 AM advanced physics
│  ├─ multi-physics melt-pool modeling; CFD/FE coupling
│  ├─ residual-stress mitigation: preheat, interpass, HIP
│  ├─ in-situ monitoring: melt-pool sensors, pyrometry
│  └─ qualification frameworks; process-structure-property links
├─ 10.3 EHL advanced topics
│  ├─ thermal EHL; starvation; non-Newtonian effects
│  ├─ rough-surface EHL; micro-EHL
│  └─ transient EHL; squeeze-film effects
├─ 10.4 Fracture mechanics in extreme environments
│  ├─ hydrogen embrittlement; HEAC/HEDE mechanisms
│  ├─ irradiation-assisted cracking; void swelling
│  └─ high-temperature creep-fatigue-environment interactions
├─ 10.5 Fatigue of AM materials
│  ├─ defect-dominated initiation; lack-of-fusion effects
│  ├─ process-parameter effects; residual stress
│  └─ anisotropy; build-direction effects on fatigue
├─ 10.6 Corrosion of complex alloys
│  ├─ nickel superalloys; pitting/crevice in hot sections
│  ├─ titanium; aluminum alloys; magnesium
│  └─ coatings and surface treatments; CUI
├─ 10.7 Multibody dynamics advanced
│  ├─ flexible-body dynamics; modal reduction
│  ├─ contact algorithms; compliant contact
│  ├─ real-time simulation; hardware-in-the-loop
│  └─ digital-twin kinematics; digital-thread integration
├─ 10.8 Aeroelastic tailoring & active control
│  ├─ flutter suppression via aeroelastic tailoring
│  ├─ gust load alleviation; active flutter suppression
│  └─ morphing structures; smart materials application
├─ 10.9 Rail vehicle dynamics advanced
│  ├─ wheel-rail contact mechanics; Kalker theory usage
│  ├─ curving; cant; wheel profile optimization
│  ├─ brake stability; wheel slide; adhesion control
│  └─ wheel re-profiling; rail grinding physics
├─ 10.10 Rotordynamics advanced
│  ├─ anisotropic bearings; tilting-pad bearings
│  ├─ magnetic bearings; active magnetic bearings (AMB)
│  ├─ flexible rotors; blade-root dynamics in turbomachinery
│  └─ aerodynamic cross-coupling; swirl brakes
├─ 10.11 Maglev transport advanced
│  ├─ linear synchronous motor dynamics; switching
│  ├─ guideway interaction; levitation control
│  ├─ switching dynamics; gap sensors
│  └─ Transrapid-type systems; maglev vs wheel-rail comparison
├─ 10.12 Biomechanics-adjacent applications (boundary → D38/D40)
│  ├─ orthopedic implant fatigue; wear of UHMWPE/ceramic
│  ├─ prosthetic materials; osseointegration interfaces
│  └─ surgical-tool vibration; minimally invasive instruments
├─ 10.13 ML augmentation of engineering physics
│  ├─ ML for remaining-life prediction; RUL estimation
│  ├─ anomaly detection in vibration; novelty detection
│  ├─ physics-informed neural networks; surrogate models
│  └─ digital-twin calibration; model updating
├─ 10.14 Digital certification & model-based qualification
│  ├─ replacing physical tests with validated simulation
│  ├─ qualification-by-analysis; building-block approach
│  ├─ certification credit for simulation; FAA/EASA programs
│  └─ verification, validation, uncertainty quantification (VVUQ)
├─ 10.15 Extreme-environment engineering physics
│  ├─ cryogenic structures; thermal contraction
│  ├─ high-temperature ceramics; CMCs; environmental barrier coatings
│  └─ radiation environments; nuclear materials (boundary → D23/D36)
├─ 10.16 Additive manufacturing of functional parts
│  ├─ functionally graded materials; multi-material AM
│  ├─ topology-optimized AM parts; lattice structures
│  └─ embedded sensors; smart structures via AM
└─ 10.17 Uncertainty quantification in engineering design
    ├─ probabilistic fatigue; probabilistic fracture mechanics
    ├─ FORM/SORM reliability analysis; target β levels
    └─ uncertainty propagation through engineering models

PART 11 — Comparative Analysis (1,250 w)
├─ 11.1 D43 vs D01/D02: application vs theory of mechanics
├─ 11.2 D43 vs D09: applied structural/fracture mechanics vs continuum theory
├─ 11.3 D43 vs D26–D28: materials engineering vs materials physics
├─ 11.4 D43 vs D41/D42: engineering testing/simulation vs fundamentals
├─ 11.5 D43 vs D13/D30: sensor application physics vs device physics
├─ 11.6 D43 vs D06/D08: component thermodynamics/fluids vs theory
├─ 11.7 D43 vs D23/D29/D36/D45: boundary applications (cross-ref only)
├─ 11.8 D43 vs D37/D38/D40: environmental, biomechanical, medical boundaries
├─ 11.9 The applied-physics method as unifying comparative framework
└─ 11.10 Cross-domain consistency table (key shared concepts)

PART 12 — Open Problems & Research Frontiers (1,500 w)
├─ 12.1 Fatigue life prediction with quantified uncertainty
├─ 12.2 First-principles prediction of friction and wear
├─ 12.3 Corrosion prediction in complex multi-material systems
├─ 12.4 SHM reliability: POD for in-service inspection
├─ 12.5 Digital twin fidelity and certification
├─ 12.6 AM residual stress and qualification
├─ 12.7 Creep-fatigue-environment interaction under extremes
├─ 12.8 Quantum sensing for engineering metrology (boundary → D24/D30/D44)
├─ 12.9 Autonomous/robotic NDE deployment
├─ 12.10 Human factors quantification in safety physics
├─ 12.11 Grid-integration physics of renewables (boundary → D13/D36)
└─ 12.12 Climate-change-driven load extremes (wind, thermal, flood)

PART 13 — Reference & Technical Archive (2,000 w)
├─ 13.1 Glossary (~250 terms, alphabetical)
├─ 13.2 Equation index (all Part-5 equations)
├─ 13.3 Symbol index
├─ 13.4 Standards table (ASTM/ISO/ASME/VDI/IEC families)
├─ 13.5 Conversion tables (stress, fracture, wear, vibration; SI↔US)
├─ 13.6 Constants used (CODATA 2022 references)
├─ 13.7 Historical timeline
├─ 13.8 Key scientists/engineers table
├─ 13.9 Data tables (material ranges, NDT capabilities, bearing exponents)
└─ 13.10 Engineering abbreviations (FEA/CFD/CAE/NDE/SHM/POD/MTBF/LRFD...)

PART 14 — Critical Synthesis (1,250 w)
├─ 14.1 What applied physics achieves
├─ 14.2 Intellectual strengths (empirical discipline, testing culture, standards)
├─ 14.3 Limitations (phenomenological models, extrapolation risk, HF opacity)
├─ 14.4 Relationship to neighboring physics
├─ 14.5 Future trajectory (digital twins, autonomous NDE, AI-augmented RUL)
└─ 14.6 Scientific maturity assessment

PART 15 — Bibliography (1,500 w)
├─ 15.1 Annotated bibliography (~55 entries, tiered)
├─ 15.2 Citation conventions [D43-Bnn]
├─ 15.3 Source-verification log; cutoff 2026-11-24
└─ 15.4 Recommended reading paths by specialization
```

*Leaf-topic count: approximately 340 leaf nodes across the tree (terminal bullet items at depth ≥3 below part). Depth is ≥3 levels below Part throughout (Part → section → subsection → leaf) for all major branches.*
