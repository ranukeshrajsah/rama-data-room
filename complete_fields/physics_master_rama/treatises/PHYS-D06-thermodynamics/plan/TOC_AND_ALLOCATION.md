---
title: "PHYS-D06 THERMODYNAMICS — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24"
part_percentages: "standard BLUEPRINT §13 allocation; minor adjustments noted below."
---
# PHYS-D06 THERMODYNAMICS — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24
**Part percentages:** standard BLUEPRINT §13 allocation; minor adjustments noted below.

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D06-Inst-01.md | Front matter, metadata, Part 1 (Introduction/Scope), Part 2 Part A (ancient heat engines → Carnot, Mayer, Joule) | 1, 2a | ~9,000 |
| 02 | PHYS-D06-Inst-02.md | Part 2 Part B (Clausius/Kelvin → Gibbs → Planck → Carathéodory/Callen → modern), Part 3 Concepts | 2b, 3 | ~11,000 |
| 03 | PHYS-D06-Inst-03.md | Part 4 Math Foundations + Part 5 Laws & Equations | 4, 5 | ~12,000 |
| 04 | PHYS-D06-Inst-04.md | Part 6 Theoretical Frameworks | 6 | ~8,500 |
| 05 | PHYS-D06-Inst-05.md | Part 7 Phenomena/Mechanisms (state spaces, processes, phase transitions intro, cycles) | 7a | ~9,000 |
| 06 | PHYS-D06-Inst-06.md | Part 7 cont. (cycles, refrigeration, phase diagrams, chemical thermodynamics) + Part 8 Experiments | 7b, 8 | ~9,500 |
| 07 | PHYS-D06-Inst-07.md | Part 9 Applications, Part 10 Advanced Topics | 9, 10 | ~8,000 |
| 08 | PHYS-D06-Inst-08.md | Parts 11–12 (comparative, open problems) | 11, 12 | ~5,000 |
| 09 | PHYS-D06-Inst-09.md | Parts 13–15 (reference archive, synthesis, bibliography) | 13–15 | ~5,500 |
| | | **Total** | | **~77,500** → trim to 75,000 in practice |

Note: Part 2 is heavy (10% allocation) and Parts 4–5 together carry the formal core; Parts 13–15 compressed per standard template.

### Actual word counts (wc -w, incl. markup; as of prose completion 2026-11-24)

| Inst | File | Actual words | Parts covered (actual) |
|------|------|--------------|------------------------|
| 01 | PHYS-D06-Inst-01.md | 4,199 | 1, 2a |
| 02 | PHYS-D06-Inst-02.md | 6,716 | 2b, 3 |
| 03 | PHYS-D06-Inst-03.md | 5,670 | 4, 5 |
| 04 | PHYS-D06-Inst-04.md | 7,439 | 6 |
| 05 | PHYS-D06-Inst-05.md | 7,315 | 7a |
| 06 | PHYS-D06-Inst-06.md | 7,138 | 7b, 8 |
| 07 | PHYS-D06-Inst-07.md | 7,023 | 9, 10a (§10.1–10.5) |
| 08 | PHYS-D06-Inst-08.md | 5,390 | 10b (§10.6–10.11) |
| 09 | PHYS-D06-Inst-09.md | 2,918 | 11, 12 |
| 10 | PHYS-D06-Inst-10.md | 7,524 | 13, 14, 15 |
| ERR | PHYS-D06-ERRATA-01.md | 874 | Audit corrections (post-audit S4) |
| | **Total** | **62,206** | **Parts 1–15 all covered; status complete_audited** |

Plan adjustment: the original 9-installment plan was executed as 10 installments; Part 10 split across Inst-07/08, Parts 11–12 in Inst-09, Parts 13–15 in Inst-10. Total actual (61,401) is ~82% of the 75,000-word target — within the ~50k–100k acceptance band; Parts 11–12 and 13–15 ran leaner than estimated because Part 13 is table-dense rather than prose-dense.

## Hierarchical topic tree (domain → part → chapter → section → subtopic)

### Part 1 — Introduction, Scope & Definition (~4,500 w)
- 1.1 Formal definition; etymology ("thermo-" + "-dynamics"; dynamical theory of heat); discipline identity as macroscopic/axiomatic
- 1.2 Objects of study: macroscopic systems, equilibrium states, processes, reservoirs, cycles
- 1.3 Central questions: What transformations of energy are possible? What limits efficiency? What is temperature? What is entropy?
- 1.4 Scope boundaries (per RECON §2); relationship to D07 (microscopic foundations), D08 (transport), D26 (critical phenomena)
- 1.5 Why thermodynamics is the most general physical theory: independence from microscopic constitution
- 1.6 Branches: equilibrium thermodynamics, irreversible thermodynamics, statistical thermodynamics (→D07), engineering thermodynamics, relativistic thermodynamics, quantum thermodynamics (preview)
- 1.7 Contemporary relevance: energy systems, climate, information physics, materials

### Part 2 — Historical Development (~7,500 w)
- 2.1 Pre-scientific heat concepts: caloric theory, phlogiston; engine precursors (Newcomen, Watt)
- 2.2 Sadi Carnot (1824): Réflexions; reversible cycle; maximum motive power; caloric assumption vs correct conclusions
- 2.3 Mayer (1842/1845) and Joule (1843–50): energy conservation, mechanical equivalent of heat
- 2.4 Clausius (1850, 1854, 1865): mechanical theory of heat; first law formalization; entropy coined; Clausius inequality; Clapeyron equation
- 2.5 Thomson/Kelvin (1848–52): absolute temperature; Kelvin–Clausius second-law statement; Carnot theorem restated
- 2.6 Helmholtz (1847): conservation of force; free energy precursor
- 2.7 Gibbs (1873–78): Equilibrium of Heterogeneous Substances; phase rule; chemical potential; free energy; delayed recognition via Ostwald
- 2.8 Planck (1887–97): absolute thermodynamic scale; third law; classical treatise
- 2.9 Nernst heat theorem (1906–07); Giauque low-T verification
- 2.10 Carathéodory (1909): axiomatic second law via inaccessibility
- 2.11 Callen (1948/1960/1985): postulatory formulation; modern pedagogy
- 2.12 20th–21st century: Onsager (1931) irreversible thermodynamics; information thermodynamics (Szilard 1929, Landauer 1961); extended thermodynamics (Müller–Ruggeri); quantum thermodynamics frontiers
- 2.13 Historical controversies: caloric vs kinetic; Mayer–Joule priority; Clausius vs Kelvin formulations; third-law statements; relativistic temperature debates; historical myths corrected

### Part 3 — Fundamental Concepts & Terminology (~9,000 w)
- 3.1 System, surroundings, boundary; open/closed/isolated; simple/composite systems
- 3.2 Equilibrium: mechanical, thermal, chemical, phase equilibrium; the state of equilibrium
- 3.3 State variables: extensive vs intensive; state functions vs path functions
- 3.4 Pressure, volume, temperature: definitions and operational meanings
- 3.5 Heat vs temperature vs internal energy (critical distinctions)
- 3.6 Work: boundary work, PdV work, shaft/other work, non-PV work; quasi-static processes
- 3.7 Entropy as state function (definition deferred to Part 5; concept introduced)
- 3.8 Reservoirs, heat sources/sinks, the environment
- 3.9 Homogeneous vs heterogeneous systems; phases; components
- 3.10 Pure substances vs mixtures; solutions
- 3.11 Termination table: heat vs temperature; work vs energy; enthalpy vs heat; entropy vs disorder; intensive vs extensive; chemical potential vs energy per mole
- 3.12 Common misconceptions catalog

### Part 4 — Mathematical Foundations (~9,000 w)
- 4.1 Multivariable calculus for thermodynamics: partial derivatives, chain rule, exact vs inexact differentials
- 4.2 State space geometry: thermodynamic surfaces, Pfaffian forms, the fundamental equation
- 4.3 Legendre transformations: mathematical structure, convex functions, duality (U↔H↔F↔G)
- 4.4 Maxwell relations: derivation via exact differentials and Jacobian identities
- 4.5 Thermodynamic identities: Gibbs–Duhem, Euler homogeneity, response-function interrelations
- 4.6 Stability mathematics: convexity criteria, Hessian conditions, Le Chatelier's principle formalization
- 4.7 Phase-equilibrium mathematics: coexistence conditions, Clapeyron derivation, phase-rule counting
- 4.8 Cycles as closed paths; efficiency as area integrals
- 4.9 Chemical thermodynamics mathematics: partial molar quantities, activity coefficients, solution models
- 4.10 Dimensional analysis of thermodynamic relations (cross-ref D04); error propagation in calorimetry
- 4.11 Differential geometry intro: contact geometry of thermodynamic state space (Gibbs surface, metric structures — bridge to information geometry → D24/D50)

### Part 5 — Fundamental Laws, Principles & Equations (~9,000 w)
- 5.1 Zeroth law: thermal equilibrium equivalence; operational definition of temperature
- 5.2 First law: energy conservation; ΔU = Q + W (sign convention); enthalpy; heat capacities
- 5.3 Second law: Kelvin–Planck and Clausius statements; equivalence; entropy; Clausius inequality; entropy generation
- 5.4 Third law: Nernst heat theorem; unattainability principle; residual entropy
- 5.5 Postulate of state; equations of state (ideal gas, van der Waals, virial, real-gas EOS; liquid/solid EOS preview)
- 5.6 Fundamental thermodynamic relations: dU = TdS − pdV (+ Σμᵢdnᵢ); Gibbs fundamental equation
- 5.7 Response functions: compressibility, expansivity, heat capacities and their interrelations
- 5.8 Chemical potential and reaction thermodynamics: ΔG°, van 't Hoff equation, Nernst equation
- 5.9 Equation catalog table: every governing equation with symbols, units, assumptions, validity domain

### Part 6 — Theoretical Frameworks & Models (~8,500 w)
- 6.1 Classical axiomatic thermodynamics: postulatory approach (Callen); Carathéodory formulation
- 6.2 Engineering thermodynamics framework: control-volume analysis, steady-flow devices
- 6.3 Chemical thermodynamics framework: Gibbs's heterogeneous-substance formalism
- 6.4 Equations-of-state frameworks: ideal gas → van der Waals → virial → modern EOS (Span–Lemmon reference EOS); corresponding states
- 6.5 Phase-transition phenomenology: Ehrenfest classification; Landau theory intro (order parameter, symmetry breaking); modern classification preview → D26
- 6.6 Irreversible thermodynamics framework: Onsager theory (linear response, reciprocity); entropy production formalism
- 6.7 Information thermodynamics framework: Szilard/Landauer at macroscopic level
- 6.8 Relativistic thermodynamics: Tolman–Ehrenfest, Planck/Tolman formulations, unresolved issues (preview)
- 6.9 Model hierarchy: ideal → real gas → mixture → solution → phase coexistence → nonequilibrium

### Part 7 — Physical Phenomena & Mechanisms (~9,000 w, two installments)
- 7.1 Equilibrium phenomena: thermal equilibrium, pressure equilibrium, phase equilibrium, chemical equilibrium
- 7.2 Quasi-static processes: isothermal, isobaric, isochoric, adiabatic; polytropic processes; reversibility
- 7.3 Heat engine phenomena: Carnot cycle and efficiency bound; real engine deviations
- 7.4 Refrigeration phenomena: Carnot refrigerator, vapor-compression cycle, heat pumps; COP
- 7.5 Power cycles: Otto, Diesel, Brayton, Rankine, Stirling; combined cycles; cogeneration
- 7.6 Phase-transition phenomena: first-order (melting, boiling, sublimation), second-order (lambda transitions, superconducting/superfluid preview), critical opalescence preview
- 7.7 Phase-diagram phenomena: water anomalies, CO₂ supercritical fluid, helium II, binary mixtures, azeotropes, eutectics
- 7.8 Chemical phenomena: reaction spontaneity, equilibrium shifts (Le Chatelier), solution colligative properties, electrochemical cells
- 7.9 Irreversible phenomena: entropy generation in throttling, mixing, heat transfer, chemical reaction
- 7.10 Exotic phenomena: negative absolute temperature (spin systems — flag statistical-mechanical origin → D07), black-hole thermodynamics preview → D34

### Part 8 — Experimental Foundations & Measurement (~6,000 w)
- 8.1 Historical experiments: Joule paddle-wheel, Regnault calorimetry, Andrews's CO₂ isotherms, Cailletet liquefactions
- 8.2 Calorimetry: bomb, solution, differential scanning; latent/specific heat measurement
- 8.3 Thermometry: gas thermometry, resistance thermometry, radiation thermometry; ITS-90; absolute thermodynamic temperature
- 8.4 PVT measurement: gas thermometry, dilatometry, high-pressure techniques; equation-of-state determination
- 8.5 Phase-diagram measurement: visual, calorimetric, diffraction methods
- 8.6 Electrochemical measurement: potentiometry, cell EMF precision
- 8.7 Low-temperature techniques: liquefaction, adiabatic demagnetization, dilution refrigeration (D41 cross-ref for hardware)
- 8.8 Modern reference data: IAPWS formulations, NIST REFPROP, CODATA constants (cross-ref SUP-04)

### Part 9 — Applications & Technology (~5,250 w)
- 9.1 Power generation: steam Rankine cycles, gas turbines, combined-cycle plants, nuclear thermal hydraulics preview
- 9.2 Refrigeration and heat pumps: vapor-compression, absorption, magnetic/electrocaloric (preview → D26/D28)
- 9.3 Internal combustion and aero engines: Otto/Diesel/Brayton cycles, real-cycle effects
- 9.4 Energy systems: exergy analysis, cogeneration, district heating, industrial process heat
- 9.5 Chemical industry: reaction engineering thermodynamics, separation processes, distillation
- 9.6 Electrochemistry: batteries, fuel cells, corrosion, electrolysis
- 9.7 Materials processing: heat treatment, welding, casting; phase diagrams in metallurgy
- 9.8 Environmental/climate: greenhouse effect thermodynamics, heat engines in nature
- 9.9 Future: thermophotovoltaics, thermoelectric materials (cross-ref D26/D28), quantum thermodynamic devices (preview)

### Part 10 — Advanced & Specialized Topics (~6,000 w)
- 10.1 Extended irreversible thermodynamics (Müller–Ruggeri rational ET) — statement level, depth → D50
- 10.2 Onsager–Machlup / fluctuation theorems intro (statistical depth → D07)
- 10.3 Information thermodynamics: Szilard engine analysis, Landauer limit k_BT ln 2, Maxwell's demon resolution
- 10.4 Relativistic thermodynamics debates: moving-body temperature, Tolman–Ehrenfest effect
- 10.5 Black-hole thermodynamics preview: Bekenstein–Hawking entropy, Unruh temperature, information paradox pointer → D34/D46
- 10.6 Thermodynamics of small systems: finite-size corrections, stochastic thermodynamics preview → D07/D24
- 10.7 Negative temperatures and population inversion (statistical mechanics origin → D07)
- 10.8 Thermodynamic geometry and information geometry intro → D24/D50
- 10.9 Quantum thermodynamics preview: quantum heat engines, resource theories → D20/D24
- 10.10 Metastability and nucleation: classical nucleation theory intro → D26/D39
- 10.11 Non-equilibrium steady states intro → D49/D50

### Part 11 — Comparative Analysis (~2,250 w)
- 11.1 vs D07: what equilibrium thermodynamics says vs what statistical mechanics explains
- 11.2 vs D08: thermodynamics as constitutive input to fluid dynamics
- 11.3 vs D26: phenomenological phase transitions vs critical-phenomena theory
- 11.4 vs D16/D34/D46: relativistic and gravitational thermodynamics boundaries
- 11.5 vs D24/D50: information and extended thermodynamics boundaries

### Part 12 — Open Problems & Frontiers (~2,250 w)
- 12.1 Toward a general nonequilibrium thermodynamics (Level D/E)
- 12.2 Quantum thermodynamics: resource theories, quantum engines (active research)
- 12.3 Black-hole information paradox (pointer to D34/D46)
- 12.4 Thermodynamics of computation and information (active)
- 12.5 Relativistic thermodynamics consensus status
- 12.6 Critical phenomena and universality (pointer to D26)
- 12.7 Thermodynamic limits of computation and engines

### Part 13 — Reference & Technical Archive (~3,000 w)
- 13.1 Glossary (~250 terms)
- 13.2 Equation index (~120 equations)
- 13.3 Symbol index; SI units table for thermodynamic quantities
- 13.4 Constants table (k_B, R, N_A, T_tp water, critical constants of common substances)
- 13.5 Property tables: ideal gases, common substances (steam tables pointer to SUP-04)
- 13.6 Historical timeline (1600–2026)
- 13.7 Scientist table (~40 entries)
- 13.8 Conversion tables (calorie, BTU, eV, atm/bar)
- 13.9 Phase-diagram atlas descriptions (water, CO₂, helium, common mixtures)

### Part 14 — Critical Synthesis (~1,500 w)
- 14.1 Intellectual achievements: universality, axiomatic power, engineering reach
- 14.2 Strongest verified results; conceptual limitations (macroscopic only, no fluctuations)
- 14.3 Relationship to microscopic physics; emergence of thermodynamics
- 14.4 Future directions; likely development of the field

### Part 15 — Bibliography (~2,250 w)
- 15.1 Annotated bibliography in tiered form (primary / authoritative texts / reviews / historical), mapped from plan/BIBLIOGRAPHY.md

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 4,500 |
| 2 | 7,500 |
| 3 | 9,000 |
| 4 | 9,000 |
| 5 | 9,000 |
| 6 | 8,500 |
| 7 | 9,000 |
| 8 | 6,000 |
| 9 | 5,250 |
| 10 | 6,000 |
| 11 | 2,250 |
| 12 | 2,250 |
| 13 | 3,000 |
| 14 | 1,500 |
| 15 | 2,250 |
| **Total** | **75,000** |

Deviations from blueprint defaults: Part 6 raised 7,500→8,500 (thermodynamic formalism is unusually rich in D06); Part 10 raised 6,000→6,000 (unchanged); Parts 8–9–13–14–15 kept at defaults; differences absorbed within Parts 2–7 tolerance.
