---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,944 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 12 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Undergraduate mechanics, thermodynamics, and materials science at statement level (D01, D06, D26–D28); vector and ODE fluency; statistics awareness"
related_domains: "PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45"
mathematical_requirements: "ODEs/PDEs at usage level; vector/matrix algebra; Fourier analysis; probability and statistics; dimensional analysis; FEA usage-level literacy (theory → PHYS-D42)"
experimental_requirements: "Testing practice at engineering level (fatigue rigs, material characterization, NDE); foundational experiment → PHYS-D41"
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,944 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Undergraduate mechanics, thermodynamics, and materials science at statement level (D01, D06, D26–D28); vector and ODE fluency; statistics awareness
PRIMARY SUBJECTS:       Machines and mechanisms; tribology; structural mechanics applications; dynamics and vibration; sensors and instrumentation; energy systems; transportation; manufacturing; reliability and safety physics
RELATED DOMAINS:        PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45
MATHEMATICAL REQUIREMENTS: ODEs/PDEs at usage level; vector/matrix algebra; Fourier analysis; probability and statistics; dimensional analysis; FEA usage-level literacy (theory → PHYS-D42)
EXPERIMENTAL REQUIREMENTS: Testing practice at engineering level (fatigue rigs, material characterization, NDE); foundational experiment → PHYS-D41
PRIMARY SOURCES:        Reuleaux Theoretische Kinematik (1875); Taylor Principles (1911); Shewhart Economic Control (1931); Jost report (1966); Hertz (1882); Basquin (1910/1933); Griffith (1921); Irwin (1957); Paris–Erdogan (1963); Weibull (1951); ASTM E399/E466/E1049
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (~110 entries): Norton, Shigley, Budynas, Juvinall, Dowling, Anderson, Dieter, Callister, Ashby, Hutchings, Johnson, Hamrock, Szeri, Gohar, Childs, Harris, Zaretsky, Bisplinghoff, Holmes, Burton, Dixon, Cumpsty, Gillespie, Genta, Pacejka, Iwnicki, Chopra, Fraden, Randall, Giurgiutiu, Krautkramer, Rose, Modarres, O'Connor, Melchers, Cook, Bendsøe & Sigmund, Gülich, Kays & London, Gillespie; historical: Thurston, Cardwell, Dijksterhuis, Hounshell, Woodbury, Needham
KNOWN LIMITATIONS:      Installments 2–12 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D43-Inst-02.md (Part 2 §§2.5–2.12 — remainder of Part 2: quality control through digital engineering era + historical controversies)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete); Part 2 §§2.1–2.4 (opening; Part 2 continues in Installment 02) · **Evidence classification:** Levels A–E marked inline; most of Part 1 is definitional (Level A for definitions, Level B/C for scope and history claims).

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D43 Applied Physics: Solar cell I–V and power curve (diode equation)](assets/plots/solar_cell.png) <!-- asset:PHYS-D43-solar_cell.png -->
## 1.1 Formal definition

**Applied physics** — in the sense fixed for this treatise by the corpus architecture — is the discipline that carries established physical laws, material constitutive behavior, and engineering-scale models into the quantitative description, prediction, testing, and design of *artifacts*: machines, structures, materials processes, sensors, energy systems, vehicles, and engineered products operating under real loads, real environments, and real timescales.

The name repays attention. *Physics* supplies the vocabulary of mechanism: conservation laws, constitutive relations, field equations, transport phenomena. *Applied* names the direction of travel — from law to artifact. Where pure physics asks "what does nature do?", applied physics asks "what will this component do, for how long, under these conditions, and how would we know?". The discipline is therefore defined not by a new set of laws but by a *methodology* — the pipeline law → model → test → code → design examined in §1.6 — and by a characteristic object: the engineered system whose behavior is governed by physics but whose existence is a human decision.

The word *physics* itself derives from the Greek *physis* ("nature"), and *mechanics* from *mēkhanē* ("device, contrivance") — a word that originally meant the very artifacts this treatise studies. The irony is instructive: for most of recorded history, mechanics *was* the physics of machines (see Part 2). The modern separation of "physics" from "engineering" is a nineteenth–twentieth-century institutional artifact; applied physics is precisely the discipline that reunites them at the level of quantitative prediction. This treatise does not re-derive the fundamental laws it uses; it owns their *engineering deployment*: empirical and semi-empirical correlations, design equations, test practice, failure prediction, and the standards that convert predictions into certified artifacts.

A working formal definition, suitable for citation throughout the treatise:

> **Applied physics** is the body of knowledge — equations, correlations, test methods, computational workflows, and standards — that enables quantitative prediction of the physical behavior of engineered systems and their components, using but not re-deriving the fundamental laws of physics, and including the statistical, economic, and organizational frameworks by which such predictions are converted into reliable design decisions.

Two clauses deserve emphasis. First, "using but not re-deriving" fixes the epistemic posture: the constitutive laws, continuum equations, and quantum or statistical foundations are *cited*, not *proved*, in this treatise; their derivation lives in PHYS-D01 through PHYS-D42. Second, "statistical, economic, and organizational frameworks" acknowledges that the discipline's real product is not a formula but a *decision support system* — reliability indices, factor-of-safety conventions, acceptance sampling, and certification rules are as much physics-adjacent knowledge as the stress–strain curve (see Parts 8–10, 15).

## 1.2 Objects of study

The objects of applied physics are the artifacts and processes of engineering, organized here into seven classes:

1. **Machines and mechanisms** — kinematic chains, linkages, cams, gears, belt and chain drives, bearings, rotors; the devices that convert and transmit motion and force. The physics is classical mechanics applied at machine scale: constraint equations, gear-mesh dynamics, rotordynamic critical speeds, bearing contact and lubrication.
2. **Structures and structural systems** — beams, frames, pressure vessels, bridges, buildings, aircraft and ship structures, machine frames; the physics is continuum mechanics applied: stress analysis, fatigue, fracture, creep, buckling, and the finite-element workflows that operationalize them.
3. **Materials processes** — solidification in castings, heat treatment, welding and joining, forming, machining, grinding, additive manufacturing, powder metallurgy, surface engineering. The physics is phase transformations, heat flow, plasticity, and solid-state kinetics at process temperatures and timescales.
4. **Sensors and instrumentation systems** — the devices that make engineering measurement possible: strain gauges, piezoelectric and fiber-optic sensors, MEMS inertial units, pressure and flow transducers, encoders, thermocouples; and the signal-conditioning chains, calibration practice, and data-fusion methods that turn transduction into trustworthy numbers.
5. **Energy systems and components** — turbines (steam, gas, hydro, wind), compressors, pumps, fans, heat exchangers, generators and motors at application level, flywheels, storage and balance-of-plant hardware. The physics is fluid machinery, heat transfer, and electromagnetism deployed at component scale.
6. **Vehicles and transportation systems** — road vehicles, rail systems, aircraft structures, ships, rotorcraft, and (at boundary level) maglev and launch systems. The physics is multibody dynamics, tire and rail contact mechanics, aeroelasticity, and stability applied to moving platforms.
7. **Engineered products at system level** — the integrated assemblies of the above (an engine, a bridge, a production line, a wind farm) together with the reliability, safety, quality-control, and certification frameworks that determine whether the artifact survives its design life.

Explicitly excluded objects — deferred to neighboring domains — are listed in the boundary table of §1.4; the reader should treat that table as the operative definition of "object" for this treatise.

A useful secondary distinction runs through the object list: **product physics** versus **process physics**. Product physics asks how an artifact behaves in service — a bridge under traffic, a bearing under load, a turbine blade under centrifugal and thermal stress. Process physics asks how the artifact came to be — how the weld pool solidified, how the casting shrank, how the gear teeth were cut, how the additive layer bonded. Both are applied physics, and the treatise treats them in parallel because they share machinery: heat-flow equations (Rosenthal-type solutions appear in both welding and AM), phase-transformation kinetics (heat treatment and solidification), plasticity and yield criteria (forming and structural overload). The distinction matters mainly for organization — Parts 5–9 interleave the two wherever the physics couples (e.g., residual stress from welding affects fatigue life; surface finish from machining affects both wear and fatigue initiation).

## 1.3 Central questions

Every section of this treatise is ultimately an answer to one of five recurring questions. Stating them now fixes the treatise's explanatory posture.

1. **What does physics predict about this component under these conditions?** Given geometry, material, loads, environment, and duty cycle, what stress state, wear rate, fatigue life, vibration response, efficiency, or failure probability results? This is the *predictive* question — the domain of Parts 4–7 (mathematical foundations, equations, frameworks, phenomena).
2. **How do we know?** Given that predictions are models, how are they tested, calibrated, and verified? This is the *epistemic* question — the domain of Part 8 (experimental foundations, measurement, V&V, standards) and of the evidence-level tagging used throughout.
3. **How much is enough?** How do safety factors, partial factors, reliability indices, inspection intervals, and acceptance criteria convert a physical prediction into an engineering decision with quantified risk? This is the *design* question — the domain of Parts 9–10 (applications, modern methods).
4. **Why did it fail — or why does it work?** Failure analysis and fractography, root-cause methodology (FRACAS), and the phenomenology of wear, fatigue, fracture, corrosion, and vibration — the *diagnostic* question, distributed through Parts 5–7 and 9.
5. **How was this knowledge built, and what remains uncertain?** The historical development (Part 2), the open problems (Part 12), and the critical synthesis (Part 14) answer the *genealogical* question — applied physics is a young discipline whose empirical correlations carry explicit domains of validity that the treatise must preserve rather than smooth over.

A sixth, meta-level question governs the treatise itself: **what is the correct division of labor between this domain and its neighbors?** Every formula that appears here must be tagged with its derivation home; every result borrowed from D01–D42 must be cited, not re-proved. This discipline exists precisely at the interface where physics becomes engineering, and interface discipline is the price of admission.

## 1.4 Scope boundaries

The boundary rulings below condense the reconnaissance record (plan/RECONNAISSANCE.md §6). They are *binding on this treatise*: a topic belongs here only insofar as it concerns the physics of engineered artifacts at engineering scale. The full boundary table is maintained in the reconnaissance file; this is the operative subset.

| Neighbor | Boundary ruling |
|---|---|
| PHYS-D01 Classical Mechanics | D01 owns Newtonian/Euler mechanics fundamentals, rigid-body theory, and celestial mechanics. D43 *applies* them to machines, linkages, rotors, and vehicle dynamics. No re-derivation of Lagrange/Euler equations or rigid-body kinematics. |
| PHYS-D02 Analytical Mechanics | Canonical formalisms, symplectic structure, integrability → D02. D43 uses multibody-dynamics *application* results (constraint equations for mechanisms) without developing the formalism. |
| PHYS-D03 Mathematical Physics | Variational calculus, PDE theory, Lie groups → D03. D43 uses mathematics as stated tools with citations. |
| PHYS-D04 Dimensional Analysis / Measurement | SI conventions and dimensional consistency only; metrology and GUM fundamentals → D04. D43 cites JCGM 100:2008 [D43-B26] for uncertainty usage. |
| PHYS-D05 Foundations | Interpretive questions → D05. D43's history (§Part 2) is the history of *engineering-physics practice*, not of physics as science (SUP-01). |
| PHYS-D06 Thermodynamics | Cycle thermodynamics → D06. D43 owns component-level thermodynamics: turbine stage efficiency, compressor work, blade cooling, heat-exchanger effectiveness–NTU. |
| PHYS-D07 Statistical Mechanics | Microscopic statistical theory → D07. D43 uses macroscopic statistics (Weibull distributions, SPC) as engineering tools. |
| PHYS-D08 Fluid Mechanics | Navier–Stokes, boundary layers, turbulence theory → D08. D43 owns *fluid machinery physics*: pump affinity laws, compressor isentropic work, cavitation in rotodynamic machines, fan laws. |
| PHYS-D09 Continuum Mechanics | Stress/strain tensors, elasticity and plasticity theory, thin-shell theory, fracture *theory* (K, J derivations), micromechanics → D09. D43 owns *engineering application*: FEA workflows, fatigue-life use, damage-tolerance design, weld residual stress in practice. |
| PHYS-D10–D11 Acoustics / Electromagnetism | Wave theory and field fundamentals → D10/D11. D43 owns *vibration applications* (modal analysis, damping treatments, isolation) and *electromagnetic applications* (motors, generators, sensors at circuit level). |
| PHYS-D13 Electronics | Circuit and device physics → D13. D43 covers sensor signal-conditioning and instrumentation physics (bridges, charge amplifiers, ADC chains) as systems. |
| PHYS-D16–D17 Relativity | Relativistic mechanics/gravity → D16/D17. GPS/relativistic corrections in navigation appear only as application examples. |
| PHYS-D20–D25 Quantum domains | Quantum theory and devices → D20–D25. D43 excludes quantum device physics; MEMS/NEMS covered as components (D30 boundary). |
| PHYS-D26–D28 Materials Physics | Crystal structure, band theory, phase equilibria fundamentals → D26/D27/D28. D43 owns materials *engineering*: heat treatment, welding metallurgy, AM process physics, joining, corrosion engineering, surface treatments, materials *selection* (Ashby methods) [D43-B55]. |
| PHYS-D29 Superconductivity | SC physics (BCS, flux pinning, materials) → D29. D43 covers SC *applications* only: magnetic bearings, motors, induction heating, cables [D43-B93]. |
| PHYS-D30 Nanophysics | NEMS, quantum device physics → D30. D43 covers MEMS engineering applications (accelerometers, gyroscopes as components). |
| PHYS-D36 Plasma Physics | Plasma theory → D36. D43 covers fusion-*engineering* hardware (first-wall materials, divertor heat loads) at application level only. |
| PHYS-D37 Geophysics | Environmental loads fundamentals → D37. D43 covers wind/seismic *engineering application*: isolation, vortex shedding, flutter design practice [D43-B64, B73]. |
| PHYS-D38 Biophysics / D40 Medical Physics | Biomechanics → D38; all medical/clinical physics → D40. D43 treats bio-adjacent engineering only at boundary level (orthopedic implant fatigue, surgical-tool vibration) and never clinical device physics. |
| PHYS-D41 Experimental Physics | Generic experimental method, detector physics, metrology fundamentals → D41. D43 covers *domain-specific* testing practice (fatigue rigs, ballbar, NDE calibration) at engineering level. |
| PHYS-D42 Computational Physics | Numerical methods, FEA/CFD/MD theory, V&V foundations → D42. D43 covers engineering *use*: analysis workflows, mesh-convergence practice, simulation-informed design, digital twins [D43-B89, B90]. |
| PHYS-D44 AMO Experimental | AMO techniques → D44. D43 cites D44 for laser/materials-interaction fundamentals underlying AM process physics [D43-B22, B61]. |
| PHYS-D45 Accelerator Physics | Beams/accelerators → D45. D43 covers general rotating-machinery electromagnetics (motors/generators) at application level; beam physics excluded. |
| PHYS-D46–D50 Frontiers | Quantum gravity, string theory, dark sector, nonlinear dynamics, emergence → respective domains. D43 touches them only where an engineering application exists (e.g., nonlinear vibration at boundary → D49). |

Two boundary patterns recur and deserve statement. First, the **theory/application split**: whenever a result has both a derivation and an engineering usage, the derivation lives in the physics domain and the usage lives here — fracture mechanics theory (K, J derivations, cohesive-zone foundations) is D09's; the fatigue-life equations, damage-tolerance design philosophy, and ASTM test practice built on them are D43's [D43-B47, B48, B23]. Second, the **device/component split**: sensor *physics* (piezoelectricity fundamentals, MEMS fabrication) is D13/D30's; sensor *instrumentation* (bridges, charge amplifiers, drift, calibration chains) is D43's [D43-B74–B76]. These rulings keep this treatise from re-proving what its neighbors establish while ensuring the engineering layer is documented somewhere.

## 1.5 Prerequisite map

This treatise is written for readers who have completed (or are concurrently completing) the foundational physics domains. The required knowledge is stated at *usage* level — the reader should be able to use the results, not re-derive them. The dependency map:

- **PHYS-D01 Classical Mechanics** — Newton's laws, work–energy, momentum, rigid-body rotation, oscillations. Used throughout: machine dynamics, rotor dynamics, vehicle dynamics, vibration. *Essential.*
- **PHYS-D02 Analytical Mechanics** — Lagrangian/Hamiltonian formulations, constraints. Used for multibody mechanism dynamics (advanced sections). *Moderate.*
- **PHYS-D03 Mathematical Physics** — vectors, tensors, ODEs/PDEs, Fourier analysis, variational calculus. The mathematical substrate; used constantly but at usage level. *Essential.*
- **PHYS-D04 Dimensional Analysis & Measurement** — dimensional homogeneity, SI units, measurement uncertainty. Used in every equation check and calibration discussion. *Essential.*
- **PHYS-D06 Thermodynamics** — cycles, enthalpy, entropy, heat transfer basics. Required for turbines, compressors, heat exchangers, welding thermal cycles. *Essential.*
- **PHYS-D07 Statistical Mechanics** — distributions, ensembles. Only statistical distributions (Weibull, lognormal) are used; microscopic theory not required. *Light.*
- **PHYS-D08 Fluid Mechanics** — continuity, Bernoulli, boundary layers, turbulence phenomenology. Required for pumps, fans, compressors, aeroelasticity. *Essential.*
- **PHYS-D09 Continuum Mechanics** — stress/strain tensors, elasticity, plasticity, fracture theory. Required for structural mechanics, fatigue, fracture applications. *Essential.*
- **PHYS-D10 Acoustics** — wave propagation, decibels. Used in noise/vibration and NDE (ultrasonics). *Moderate.*
- **PHYS-D11 Electromagnetism** — fields, circuits, induction. Required for motors, generators, sensors, induction heating. *Essential.*
- **PHYS-D13 Electronics** — circuit fundamentals. Required for sensor signal chains, data acquisition. *Moderate.*
- **PHYS-D26–D28 Materials Physics** — crystal structure, phase diagrams, mechanical metallurgy fundamentals. Required for heat treatment, welding metallurgy, AM, corrosion. *Essential.*
- **PHYS-D29 Superconductivity** — only for SC applications (magnetic bearings, motors). *Optional/sectional.*
- **PHYS-D36 Plasma Physics** — only for fusion engineering hardware sections. *Optional/sectional.*
- **PHYS-D38/D40 Biophysics/Medical** — boundary awareness only. *Light.*
- **PHYS-D41 Experimental Physics** — generic experimental method, metrology. Required for testing practice; fundamentals cited not re-taught. *Essential.*
- **PHYS-D42 Computational Physics** — numerical methods, FEA/CFD theory. Required for simulation usage sections. *Essential.*
- **PHYS-D45 Accelerator Physics** — boundary awareness only (rotating-machinery electromagnetics shared). *Light.*

In addition to domain prerequisites, the reader needs working fluency in: ordinary differential equations (second-order systems, modal decomposition); Fourier analysis and the FFT at usage level; elementary probability and statistics (distributions, confidence intervals, regression); and engineering unit discipline — SI throughout, with MPa·√m, kJ/m², and similar engineering conventions flagged wherever they appear (see RECON §5 notation conventions).

A note on *notation* is in order because applied physics is where physics notation and engineering convention collide most often. Stress σ and strain ε are standard; but the engineer's MPa·√m for stress intensity, the metallurgist's °C for process temperature, the tribologist's dimensionless μ, and the reliability engineer's h⁻¹ failure rate are all domain-local conventions that must be stated and converted explicitly. This treatise adopts SI base units everywhere and flags every engineering convention at first use; dimensional checks accompany worked examples. Where a formula is quoted from a source using different units (e.g., Paris-law C in ksi√in in older US literature), the treatise converts and says so rather than reproducing the inconsistency.

## 1.6 Why this discipline exists: the applied-physics method

Applied physics exists because the chain from physical law to certified artifact is neither short nor automatic. A stress–strain curve measured in a laboratory is not a bridge; a fatigue test on a polished specimen is not a guarantee for a welded joint in salt spray; a Navier–Stokes solution is not a pump selection. Between law and artifact lie: idealization choices, constitutive fits valid only in certain regimes, environmental degradation, manufacturing variability, human factors, economic constraints, and regulatory frameworks. The discipline's content *is* that intervening territory.

The method that organizes the territory is a five-stage pipeline, shown schematically in Figure 1.1:

1. **Law** — start from established physics: conservation laws, constitutive relations, transport equations (Level A results, cited from D01–D42).
2. **Model** — reduce the law to a solvable engineering model: a closed-form correlation (Archard wear law, Basquin stress–life, Euler turbine equation), a reduced-order simulation, or a finite-element model (Levels B–C; validity domains explicit).
3. **Test** — validate the model against experiment: coupon tests, component rigs, field measurement, NDE inspection. Testing supplies the empirical constants and the domain-of-validity evidence that pure theory cannot (Level A/B where standardized, e.g., ASTM E466 fatigue practice [D43-B24]).
4. **Code** — codify the validated model into design rules: ASME BPVC sections, ISO standards, VDI guidelines, manufacturer procedures. Codes are *frozen models* — they lag the physics by years and encode consensus safety margins [D43-B99, B98].
5. **Design** — apply the code (or the model, with justification) to the artifact: sizing, material selection, inspection planning, life prediction, certification.

Every chapter of this treatise can be read as an instance of this pipeline. The pipeline also explains the discipline's characteristic intellectual products: empirical correlations with stated validity windows (the Stribeck curve [D43-B8], the Paris law [D43-B13], the Larson–Miller parameter [D43-B17]), test standards that operationalize them (ASTM E399 fracture toughness [D43-B23], E1049 rainflow counting [D43-B25]), and the design codes that certify the result.

### WORKED EXAMPLE 1 — First-pass fatigue check of a transmission shaft (illustrating the pipeline)

**Given:** A solid steel shaft transmits P = 75 kW at n = 1500 rev/min to a coupling. Shaft diameter d = 30 mm, material normalized steel with ultimate strength σ_u = 600 MPa, fully reversed bending-plus-torsion loading simplified here to a fully reversed equivalent stress. Required: estimate the fatigue life N_f and comment on the design decision. (All values are representative textbook-grade inputs, not a certified design calculation; see caveats below.)

**Stage 1–2 — law → model.** For a solid circular shaft in torsion, the maximum shear stress is τ_max = 16T/(πd³). The shaft speed gives ω = 2πn/60 = 2π(1500)/60 = 157.08 rad/s, so the transmitted torque is T = P/ω = 75,000/157.08 = 477.5 N·m. With d = 0.030 m: τ_max = 16(477.5)/(π(0.030)³) = 7,640/(π × 2.7×10⁻⁵) = 7,640/8.482×10⁻⁵ ≈ 9.01×10⁷ Pa = 90.1 MPa. By the von Mises criterion for proportional loading, an equivalent fully reversed stress amplitude is σ_a ≈ √3 τ_max ≈ 156 MPa (von Mises for pure torsion; Level A mechanics, applied per D09/D43 boundary). For fully reversed fatigue of steel, Basquin's stress–life law σ_a = σ_f′ N_f^b [D43-B10] applies, with fatigue-strength coefficient and exponent from Marin/Shigley estimates [D43-B29]: σ_f′ ≈ 1,000 MPa and b ≈ −0.085 for this class of steel (Level C empirical estimates — real values require test data).

**Stage 3 — test (implicitly).** The constants σ_f′ and b are themselves products of rotating-beam fatigue tests per ASTM E466-type practice [D43-B24]; the example assumes them rather than measuring them — the honest limitation of a first-pass estimate.

**Calculation:** N_f = (σ_a/σ_f′)^(1/b) = (156/1000)^(1/(−0.085)) = (0.156)^(−11.76). log₁₀(0.156) = −0.807; ×(−11.76) = 9.49 → N_f ≈ 10^9.49 ≈ 3.1×10⁹ cycles. At 1,500 rev/min = 25 rev/s, the time to failure is t = N_f/25 ≈ 1.24×10⁸ s ≈ 3,450 h ≈ 144 days of continuous running.

**Stage 4–5 — code → design.** No code check is performed here (that is Part 9's subject), but the pipeline logic is visible: the raw prediction (~3,450 h) would be unacceptable for any real application, so the design response would be to increase d, improve the surface finish (Marin surface factor k_a < 1 reduces the allowable σ_a further — our estimate already ignored it, making the true life *shorter*), or select a higher-strength steel. The unit check confirms consistency: σ_a in MPa, σ_f′ in MPa, ratio dimensionless, N_f dimensionless cycles; τ in Pa converted correctly through T(N·m)·d(m)/d³(m³) → N/m² = Pa.

**Lessons.** (i) The pipeline produced a number in minutes; the number's *trustworthiness* depends entirely on the empirical constants and the idealizations (fully reversed, no stress concentrations, no mean stress, no corrosion). (ii) Every engineering equation in this treatise carries exactly this structure — law + empirical constants + validity window — and the evidence levels flag which parts are Level A and which are Level C/D. (iii) Real design would iterate: change d, recompute, check against code requirements (Parts 5, 9).

**Figure 1.1 (conceptual schematic, to be rendered).** A horizontal five-stage pipeline diagram: [LAW] boxes listing conservation laws/constitutive equations → arrow labeled "idealization" → [MODEL] box with a sample correlation curve (e.g., S–N curve schematic) → arrow labeled "calibrate/validate" → [TEST] box with specimen icon and measurement icon → arrow labeled "codify" → [CODE] box listing ASME/ISO/ASTM → arrow labeled "apply" → [DESIGN] box with an artifact icon. Beneath, a feedback arrow from TEST back to MODEL labeled "empirical constants & validity limits". Caption: "The applied-physics pipeline. Solid arrows are the design flow; the dashed feedback arrow represents the empirical calibration that keeps models honest. The treatise's Parts 4–7 document MODEL and TEST physics; Parts 8–10 document CODE and DESIGN practice." Evidence level: schematic, not to scale.

## 1.7 Cross-reference conventions in this corpus

This treatise is one of fifty domains in the Universal Physics Knowledge Corpus. Three conventions govern how it links outward:

- **Domain IDs.** References to other domains use the form `PHYS-Dnn` (e.g., PHYS-D09 for continuum mechanics). A claim owned by another domain is *cited* to that domain, not re-proved; a claim owned here is tagged as D43 content. Where a result is genuinely shared (e.g., the von Mises criterion — theory in D09, usage in D43), the boundary note in §1.4 states which side does what.
- **Bibliography keys.** Sources are cited inline as `[D43-Bnn]` where nn indexes `plan/BIBLIOGRAPHY.md`. Only keys in that file are used; new sources are added to the bibliography *before* they are cited. No fabricated citations: where a claim rests on scholarship not yet in the bibliography, the evidence level is marked down (Level C/D) and the gap is recorded in the continuity record for resolution.
- **Evidence levels.** Every important claim carries a Level A–E tag per the MASTER_DIRECTIVE convention: Level A for established laws and standards-grade facts; Level B for strongly supported models/theories; Level C for empirical correlations and restricted-domain models (the bulk of engineering equations); Level D for active research hypotheses; Level E for speculation. Combined with a source class where required (primary source, authoritative text, standard, review) per STANDARDS_ADDENDUM §S2. Where evidence is incomplete, the treatise says so explicitly rather than smoothing over the gap.

The conventions serve the corpus's purpose: a reader (human or machine) must be able to trace any claim in this treatise to its evidence level, its source, and its domain of validity without leaving the text.

## 1.8 Epistemic-level usage in applied work

Applied physics is unusual among the corpus domains in that *all five* evidence levels appear in routine engineering practice, often in the same calculation. This section fixes how the levels are used here.

- **Level A** appears as fundamental laws and codified practice: conservation of mass, momentum, and energy; Newtonian statics and dynamics; the definitions of stress, strain, and the yield criterion; SI unit definitions; and the content of mandatory standards (ASME BPVC, ASTM test methods) where the standard itself is the authority. A Level A result needs no re-justification — only correct application.
- **Level B** appears as strongly supported theories and canonical models: Hertz contact theory [D43-B7, B44], the von Mises/Tresca criteria, the Euler turbomachinery equation, modal analysis, the Weibull distribution's empirical success [D43-B18], linear-elastic fracture mechanics [D43-B11, B12]. These carry known but bounded assumptions (elasticity, small strain, ideal geometry) that the engineer must verify case by case.
- **Level C** dominates the applied layer: empirical correlations and design equations — Archard's wear law [D43-B9], Basquin's S–N relation [D43-B10], the Paris crack-growth law [D43-B13], the Larson–Miller parameter [D43-B17], Stribeck-regime friction curves [D43-B8], pump affinity laws, heat-exchanger effectiveness–NTU [D43-B92]. These are *fits to data* with stated or unstated validity windows; their constants come from tests on specific materials and geometries. The treatise flags Level C wherever a number could be mistaken for Level A.
- **Level D** appears at the research frontier of application: digital-twin fidelity limits, ML-augmented remaining-life prediction, additively-manufactured part qualification without full test matrices, probabilistic digital certification. These are active frameworks with partial evidence; the treatise marks them explicitly.
- **Level E** appears only as flagged speculation — e.g., extrapolation of fatigue models beyond validated cycle counts, or predictions for materials/processes with no test heritage. Level E content is quarantined: it is presented as open question, never as design basis.

The practical consequence: a competent applied physicist reads every equation with three questions — *what law does it rest on, over what domain was it validated, and what happens outside that domain?* This treatise is built so that those questions have visible answers in the text. The same discipline is what separates engineering correlation from physical law — a distinction the history in Part 2 shows was hard-won.

---

# PART 2 — HISTORICAL DEVELOPMENT (opening: §§2.1–2.4)

*(Sections 2.1–2.4 in this installment; §§2.5–2.12 — quality control, operations research, materials/mechanical science foundations, tribology, fracture/fatigue/creep/corrosion science, reliability engineering, the digital engineering era, and historical controversies — complete Part 2 in Installment 02.)*

## 2.1 Prehistory to early modern: simple machines, clockwork, and automata

The physics of machines predates physics as a named discipline by millennia. The **simple machines** — lever, wheel and axle, pulley, inclined plane, wedge, screw — were catalogued empirically by Archimedes (c. 287–212 BCE), whose *On the Equilibrium of Planes* gives the lever law as a quantitative statics result and whose *On Floating Bodies* extends the same idealize–axiomatize–prove method to hydrostatics [see also PHYS-D01 Part 2 for the mechanics context]. Archimedes' claim, preserved in Pappus, that "give me a place to stand and I will move the Earth" is the first recorded statement of mechanical advantage — the ratio of output to input force — which remains the organizing concept of machine design. The screw, which Archimedes analyzed as an inclined plane wrapped around a cylinder, is doubly significant: it is a force multiplier and a *kinematic* element (the thread converts rotation to translation), the dual nature that defines every machine element in this treatise.

Between antiquity and the scientific revolution, machine knowledge advanced as *craft* rather than *science*: waterwheels and windmills (documented extensively in Joseph Needham's study of Chinese mechanical engineering [D43-B105]), cam-operated automata in Islamic civilization — the Banū Mūsā brothers' devices and, most remarkably, **al-Jazarī's** *Book of Knowledge of Ingenious Mechanical Devices* (1206), a catalog of ~50 machines with remarkably clear mechanical drawings including crankshafts, segmental gears, and feedback-controlled water clocks [D43-B107]. These devices embody real kinematics — geared trains, escapements, automatic controls — but without the Newtonian framework to express why they work; their engineering is empirical and brilliant, their physics implicit.

**Leonardo da Vinci** (1452–1519) occupies a special place: his notebooks contain the earliest surviving systematic sketches of machine elements — gears with corrected tooth profiles, escapements, automated looms — together with prescient observations on friction, noting that friction depends on the materials in contact and the pressure, and sketching what would later be recognized as bearing and wear problems [D43-B110]. Leonardo's method — observation, idealization, drawing — is recognizably the applied-physics method of §1.6, executed five centuries before its theoretical justification.

The medieval and early-modern **clock** deserves separate mention: the verge-and-foliot escapement (c. 13th century) and later the anchor and deadbeat escapements are precision kinematic devices whose design is pure applied physics — controlling periodic motion by managing energy input and dissipation, a problem that reappears as escapement design, vibration control, and governor dynamics. The longitude problem (solved by Harrison's marine chronometers, 1759) is an early case of physics-driven engineering precision: a timepiece good to seconds per day required advances in materials, machining, and thermal compensation — i.e., applied physics in the literal sense. Water power and wind power, meanwhile, scaled the same physics differently: the overshot and breastshot waterwheel, the cam-driven trip hammer of the forge, and the post mill and tower mill each represent an attempt to match machine duty to the statistics of the driving resource — river flow, wind — which is the ancestor of the capacity-factor and resource-assessment thinking that Part 9 applies to modern energy systems. the verge-and-foliot escapement (c. 13th century) and later the anchor and deadbeat escapements are precision kinematic devices whose design is pure applied physics — controlling periodic motion by managing energy input and dissipation, a problem that reappears as escapement design, vibration control, and governor dynamics. The longitude problem (solved by Harrison's marine chronometers, 1759) is an early case of physics-driven engineering precision: a timepiece good to seconds per day required advances in materials, machining, and thermal compensation — i.e., applied physics in the literal sense.

## 2.2 The steam engine era: Newcomen, Watt, and the birth of machine tools

The atmospheric steam engine marks the moment when physics-based engineering becomes the driver of civilization. **Thomas Newcomen's** engine (commercial operation 1712) converted steam condensation into useful work: steam admitted to a cylinder, condensed by injected cold water, and atmospheric pressure drove the piston down. Newcomen's engine was inefficient — perhaps 1% thermal efficiency by modern reckoning (Level C estimate; precise figures vary by reconstruction) — but it was the first machine to deliver sustained rotary power, and it transformed mining, pumping, and eventually manufacturing [D43-B103]. The physics is elementary thermodynamics plus mechanics: the engine is a heat engine (D06 boundary — cycle theory is theirs) whose engineering success depended on solving the *component* problems that physics alone could not: cylinder sealing, materials surviving thermal cycling, valve timing.

**James Watt** (1736–1819) supplied the decisive improvements in the 1760s–80s: the **separate condenser** (1765–69), which kept the condensing steam out of the working cylinder and multiplied efficiency several-fold; the **double-acting** cylinder; and the **centrifugal flyball governor** (installed 1788), which sensed rotational speed and fed back to the throttle — arguably the first industrial feedback control device, a physical implementation of what would later be formalized as proportional control [D43-B103, B104]. The governor is a foundational applied-physics artifact: a mechanical transducer (speed → centrifugal force → valve position), with stability and hunting behavior that would occupy control theorists for two centuries.

Equally consequential for this treatise is what the steam era did to *machining*. Precision steam-era machinery required precision machine tools, and the machine tool was itself a physics problem: to cut screws accurately one needs a lathe that can generate a true helix — requiring a leadscrew of known pitch, which requires... a lathe. **Henry Maudslay's** screw-cutting lathe (c. 1800) broke the circularity by generating the master screw through careful hand filing and measurement, establishing the physical basis of interchangeable precision [D43-B102]. Maudslay's Table Engine (1807) and the standards of accuracy he introduced — flatness within "the thickness of a thin sheet of paper" — founded precision manufacturing as a discipline. The reciprocal relationship between machine tool and machine is a recurring theme: every generation of artifact demands better tools, and every tool embodies the physics of the artifacts it makes.

The steam era also established the *economic* logic that still governs applied physics: an engineering improvement is adopted when its physical benefit exceeds its cost. Watt's separate condenser succeeded not merely because it saved fuel but because the fuel saving paid for the retrofit — the first clear case of physics-driven engineering economics, and the ancestor of every life-cycle-cost and efficiency-standard argument in Parts 9–10. The thermodynamic framing of the steam engine (the indicator diagram, mean effective pressure, the concept of the "duty" of an engine) created the vocabulary of performance measurement that engineering retains: efficiency, specific consumption, availability, capacity factor.

## 2.3 Nineteenth-century mechanization: interchangeable parts, kinematics, and the theory of machines

The steam engine created demand; the nineteenth century supplied the conceptual apparatus. Two parallel developments define the era.

**Interchangeable parts and mass production.** The American "system of manufactures" — associated with Eli Whitney's musket contracts (1798 onward), though the priority claims are contested and Whitney's actual achievement was more limited than legend suggests — matured through the clock industry (Eli Terry, Seth Thomas) and, decisively, through **Samuel Colt's** pistol plant and the federal armories at Springfield and Harpers Ferry [D43-B102]. The physics content is subtle and often misstated: interchangeability is not merely "making identical parts" but a *tolerance and measurement* discipline — controlling dimensional variation within limits set by function, a problem of statistical tolerance analysis and metrology (D04 boundary; usage here) that became the practical foundation of mass production. Hounshell's account documents how the "American system" combined mechanization, specialized machinery, and gauge-based inspection into a coherent production physics [D43-B102].

**The theory of machines.** The second development is the birth of mechanism science as a discipline. **Robert Willis** published *Principles of Mechanism* (1841), the first English treatise applying mathematical analysis to mechanisms; **Peter Comte's** French *Traité de Mécanique* (1853) systematized the field further. The decisive figure is **Franz Reuleaux** (1829–1905), whose *Theoretische Kinematik: Grundzüge einer Theorie des Maschinenwesens* (1875) founded the modern theory of machines [D43-B1]. Reuleaux's program was to classify mechanisms by their *kinematic chains* — assemblies of links and joints — and to study their *inversions* (the same chain producing different mechanisms with different fixed links). His catalog at the Berlin Gewerbeakademie grew to roughly 800 mechanisms, and his book introduced the analytical vocabulary — lower pairs, higher pairs, kinematic inversion, degrees of freedom — that still structures machine design courses [D43-B1, B100]. Reuleaux's significance for applied physics is methodological: he showed that machines could be treated as *idealized kinematic structures* amenable to classification and calculation rather than as collections of craft tricks — the direct ancestor of mechanism synthesis and, eventually, of the multibody-dynamics software of Part 10.

The two developments are complementary: interchangeable parts made machines *buildable*; kinematic theory made them *thinkable*. Together they define the machine-design discipline that parts of this treatise (Parts 3, 5, 9) inhabit.

## 2.4 Scientific management: Taylor, Gilbreth, and Gantt

The third nineteenth-century development — the one least often recognized as physics — is the attempt to apply systematic measurement to *work itself*. **Frederick Winslow Taylor's** *The Principles of Scientific Management* (1911) argued that labor productivity could be raised by replacing rule-of-thumb craft practice with measured time-and-motion analysis, standardized procedures, and the separation of planning from execution [D43-B2]. Taylor's famous pig-iron and shovel experiments (loading 47 tons/day vs. the then-norm ~12.5 tons/day — figures as reported in his own account and subsequent historiography, Level B for the experiments' reality, Level C for the exact numbers) established *time study* as a quantitative method.

The **Gilbreths** — Frank Bunker Gilbreth and Lillian Moller Gilbreth — refined Taylor's approach into **motion study**: filming work, decomposing it into therbligs (their coined term for basic motion elements), and redesigning tasks to eliminate wasted movement [D43-B108]. Their *Motion Study* (1911) and *Fatigue Study* (1919) founded industrial engineering's human-performance branch — the ancestor of ergonomics and, at boundary level, of the human-factors content in Part 9 of this treatise. **Henry Gantt** contributed the scheduling chart (c. 1910) that made production planning visual — a systems-level tool whose descendants (PERT, critical-path methods) belong to operations research, treated in §2.6 of the next installment [D43-B109].

Scientific management matters to applied physics for two reasons. First, it established the *quantification ethos* that the discipline inherits: if work can be measured and optimized, so can stress, wear, vibration, and reliability — the engineering sciences of this treatise are, in a real sense, the scientific management of physical artifacts. Second, it marks the point where applied physics acquires its organizational dimension: the design codes and reliability methods of Parts 8–9 are descendants of the same conviction that physical reality can be measured, standardized, and improved systematically. The darker side of the Taylorist program — its treatment of workers, its role in labor conflict — is historical record that the treatise acknowledges rather than endorses; the physics content (measurement, standardization, feedback) is what survives into the engineering canon.

It is worth noting what scientific management did *not* do: it did not yet supply the statistical machinery that would later distinguish engineering measurement from mere observation. Taylor's time study produced point estimates and "rules"; the control chart, the sampling plan, and the process-capability index — the tools that turn measurement into a *system* — are the subject of §2.5 in the next installment. The boundary between "measure the work" and "control the process statistically" is precisely the boundary between Taylor (1911) and Shewhart (1924–31), and it is one of the pivotal transitions in the discipline's history.

**Figure 2.1 (timeline schematic, to be rendered).** A horizontal timeline from c. 250 BCE to 1911 CE marking: Archimedes' statics (c. 250 BCE); al-Jazarī's automata catalog (1206); Leonardo's notebooks (c. 1490–1519); Newcomen atmospheric engine (1712); Watt's separate condenser (1765–69) and flyball governor (1788); Maudslay screw-cutting lathe (c. 1800); interchangeable parts / American system (1798–1850s); Willis *Principles of Mechanism* (1841); Reuleaux *Theoretische Kinematik* (1875); Taylor *Principles of Scientific Management* (1911). Caption: "Prehistory of applied physics: the long arc from simple machines to scientific management. The scientific revolutions of the seventeenth century (Galileo, Newton) underwrite all of it but are treated in PHYS-D01; this timeline tracks the *engineering* tradition." Evidence level: schematic.

---

## Boundary note and hand-off

Part 1 is complete. Part 2 opened with §§2.1–2.4 (prehistory through scientific management). **Installment 02 continues with Part 2 §§2.5–2.12**: quality control and statistical process control (Shewhart, Dodge–Romig, Deming, Juran, Six Sigma, lean), operations research and systems engineering, materials and mechanical science foundations, the founding of tribology (Coulomb through Jost and Bowden–Tabor), fracture/fatigue/creep/corrosion science, reliability engineering (Weibull, FRACAS, probabilistic design), the digital engineering era (FEA, CAD/CAE, topology optimization, AM, digital twins), and Part 2's closing controversies and corrections (§2.12). Installment 02 completes Part 2 and will then open Part 3 (§3.1–3.4: machine/tribology/structural/failure vocabulary) per the reallocated TOC recorded in the continuity record.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        43 — Applied Physics
CURRENT DOCUMENT ID:   PHYS-D43
CURRENT PART:          2 (historical development, through §2.4)
CURRENT CHAPTER:       Parts 1–2
COMPLETED SECTIONS:    Blueprint; D43 reconnaissance; TOC/allocation; bibliography (110 entries
                       after adding B107–B110); Part 1 complete (§§1.1–1.8); Part 2 §§2.1–2.4
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.5–2.12; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 6,944 of 75,000 target (~9.3%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md [D43-B1–B110]; Reuleaux 1875; Taylor 1911;
                       Thurston 1874; Cardwell 1971; Dijksterhuis 1961; Hounshell 1984;
                       Needham 1965; al-Jazari/Hill 1974; Gilbreth 1911; Gantt 1910;
                       Richter (Leonardo notebooks)
EQUATIONS DOCUMENTED:  worked example only (torsion τ=16T/πd³, von Mises σ=√3τ,
                       Basquin σ_a=σ_f′N^b) — full equation catalog in Part 5
IMPORTANT CONCEPTS ESTABLISHED: applied-physics method (law→model→test→code→design);
                       evidence levels A–E in engineering practice; boundary table
                       D43↔D01–D50; simple machines; steam engine efficiency problem;
                       flyball governor as first feedback device; machine-tool recursion;
                       kinematic chains/inversion (Reuleaux); interchangeable parts as
                       tolerance discipline; time/motion study as measurement ethos
CROSS-REFERENCES CREATED: D01/D02 (mechanics fundamentals), D04 (metrology/tolerances),
                       D06 (heat-engine cycles), D09 (continuum/fracture theory),
                       D26–D28 (materials engineering), D41 (experiment), D42 (computation),
                       D45 (boundary note only)
UNRESOLVED RESEARCH QUESTIONS: Newcomen engine efficiency figure is reconstruction-dependent
                       (flagged Level C); Whitney interchangeability priority contested
                       (flagged); Gilbreth "Fatigue Study" 1919 citation added to
                       bibliography B108 as combined Gilbreth work — verify exact title
                       before Part 15 bibliography finalization
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D43-Inst-02.md — Part 2 §§2.5–2.12
                       (quality control/SPC through historical controversies) then
                       Part 3 §§3.1–3.4 (machine, rotordynamics, tribology, structural
                       vocabulary). NOTE: original TOC allocated Part 2a to Inst-02;
                       it was pulled forward into Inst-01 per user directive (Part 1 +
                       opening of Part 2, ~7,000 words). Remaining Part-2 scope is
                       therefore §§2.5–2.12 (~4,300 words est.) + Part 3a (~4,000 words);
                       Inst-02 target ~7,000–8,000 words; subsequent installments shift
                       accordingly — TOC installment table to be updated at next
                       metadata revision.
```
