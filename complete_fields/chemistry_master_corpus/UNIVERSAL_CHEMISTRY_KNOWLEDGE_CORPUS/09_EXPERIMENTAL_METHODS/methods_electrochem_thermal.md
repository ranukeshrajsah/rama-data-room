---
title: "Experimental Methods Archive — Electrochemical and Thermal Analysis (Part 4)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/09_EXPERIMENTAL_METHODS/methods_electrochem_thermal.md
document_type: document
last_reviewed: 2026-11-24
---
# Experimental Methods Archive — Electrochemical and Thermal Analysis (Part 4)
- Archive ID: METHOD-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: electrochemical methods (potentiometry, amperometry, coulometry,
  voltammetry) and thermal analysis (TGA, DSC, TMA)
- Companion files: `methods_titration_gravimetric.md`,
  `methods_chromatography_electrophoresis.md`,
  `methods_spectroscopy_sample_prep.md`, `methods_general_practice_qa.md`
- Safety note: electrochemical methods involve low-voltage DC circuits and
  standard laboratory electrodes — safe at teaching levels. Thermal analysis
  involves high temperatures; samples may decompose to toxic gases (e.g.,
  halogenated polymers, nitrates) — run under extraction and consult safety
  data. No hazardous operational detail is given.

<!-- APPEND -->

### METHOD-000028 — Potentiometry and Potentiometric Titration

- **Category:** electrochemical / titration
- **Principle:** measure electrode potential vs a reference electrode;
  Nernst equation E = E° − (RT/zF)·ln(a_red/a_ox). In titration, potential
  jumps sharply at equivalence; plot E vs V and find inflection or use first/
  second derivative. Direct potentiometry measures ion activity (pH, pF⁻,
  pAg⁺, pCu²⁺).
- **Reagents & samples:** ion-selective electrode (glass pH, fluoride,
  Ag⁺/S²⁻, Cu²⁺/Pb²⁺/Cd²⁺ ISEs), double-junction reference electrode
  (Ag/AgCl or calomel), supporting electrolyte, analyte.
- **Procedure outline:** immerse ISE + reference in stirred analyte;
  read potential (mV) after stabilisation; for titration, add titrant in
  small increments recording E vs V; find equivalence from derivative plot.
- **Measurements:** potential (mV), pX = −log a_X, titration curve shape,
  response slope (Nernstian ~59/z mV per decade at 25 °C).
- **Controls:** calibration with standard solutions (bracketing), blank,
  check junction potential drift, temperature compensation.
- **Error analysis:** junction potential drift, interfering ions (selectivity
  coefficient K), electrode ageing/drift, incomplete equilibration, CO₂
  absorption in unbuffered base solutions.
- **Uncertainty:** pH measurement ~±0.02–0.05 pH units typical `(unverified)`;
  ISE accuracy depends on calibration matrix matching.
- **Limitations:** measures activity not concentration; strong interferents
  required masking; very dilute solutions have slow/drifting response.
- **Applications:** pH monitoring, fluoride in water, chloride by Ag
  electrode, acid–base and precipitation titrations, clinical electrolytes
  (Na⁺/K⁺/Ca²⁺ ISEs).

### METHOD-000029 — Amperometry and Amperometric Titration

- **Category:** electrochemical
- **Principle:** measure current at fixed applied potential vs reference;
  current ∝ concentration of electroactive species (diffusion-controlled
  Cottrell-type response i = nFAD^½C/(πt)^½). In titration, current changes
  at equivalence when titrant consumes electroactive species; biamperometry
  uses two polarized electrodes and measures current appearance/disappearance
  of reversible couple.
- **Reagents & samples:** working electrode (dropping mercury, Pt, glassy
  carbon), supporting electrolyte (high ionic strength, inert), applied
  potential beyond analyte E°, titrant for amperometric titration.
- **Procedure outline:** deaerate solution (N₂ purge) if O₂ interferes;
  apply potential; record current vs titrant volume or time; find endpoint
  from current break/jump.
- **Measurements:** current (µA–mA), potential (mV), titration curve.
- **Controls:** blank, supporting electrolyte blank, temperature control,
  electrode conditioning.
- **Error analysis:** residual O₂, electrode fouling, convection, temperature
  drift, side reactions at applied potential.
- **Uncertainty:** ~0.2–1 % relative typical `(unverified)`.
- **Limitations:** requires electroactive analyte/titrant system; applied
  potential may drive side reactions; trace-level detection limited by
  background current.
- **Applications:** Karl Fischer detection, redox titrations (e.g., Ce⁴⁺ with
  Fe²⁺), trace metal analysis, dissolved oxygen probes.

### METHOD-000030 — Controlled-Potential Coulometry

- **Category:** electrochemical
- **Principle:** electrolyse analyte at fixed potential until completion;
  measure total charge Q; `n = Q/(zF)`. Faradaic efficiency must approach
  100 %; residual current endpoint detection or timed electrolysis used.
- **Reagents & samples:** electrolysis cell (H-cell or beaker), working
  electrode (Hg pool, Pt gauze), counter electrode isolated or compatible,
  supporting electrolyte, coulometer/integrator.
- **Procedure outline:** prepare analyte in electrolyte; set working
  potential beyond analyte wave; electrolyse; monitor current decay; integrate
  Q; compute moles.
- **Measurements:** charge Q (C), current decay profile, time, temperature.
- **Controls:** blank electrolysis, coulometric efficiency check, replicate
  runs, electrode area consistency.
- **Error analysis:** side reactions (oxygen evolution, solvent breakdown)
  reducing efficiency, incomplete electrolysis, residual current, temperature
  effects on F.
- **Uncertainty:** among the most accurate absolute methods; ~0.01–0.1 %
  achievable under ideal conditions `(unverified)`.
- **Limitations:** needs clean single-product electrolysis; slow for large
  samples; cell design critical; side reactions must be excluded.
- **Applications:** primary assay of pure compounds (e.g., Fe²⁺, hydroquinone),
  generation of titrants (METHOD-000006), electrochemical synthesis at
  preparative scale.

### METHOD-000031 — Cyclic Voltammetry (CV)

- **Category:** electrochemical / voltammetry
- **Principle:** sweep working-electrode potential linearly back and forth
  across analyte redox potential; plot current vs potential (cyclic
  voltammogram); peak positions give E°′, peak currents give diffusion
  coefficient via Randles–Ševčík equation i_p = 0.4463·nF·A·C·(nFvD/RT)^½.
- **Reagents & samples:** working electrode (Pt, GC, Hg), reference
  electrode, counter electrode, supporting electrolyte (~0.1 M), analyte
  ~1 mM, deaerated solution.
- **Procedure outline:** assemble three-electrode cell; deaerate;
  run CV at scan rate 20–200 mV/s over appropriate window; record forward/
  reverse sweeps; repeat at several scan rates.
- **Measurements:** peak potentials (E_pa, E_pc), peak currents (i_pa, i_pc),
  ΔE_p (reversibility diagnostic ~59/n mV), E°′ = (E_pa+E_pc)/2.
- **Controls:** blank CV, ferrocene or known redox couple as internal
  standard, scan-rate series, temperature control.
- **Error analysis:** uncompensated resistance distorting peaks, slow
  electron transfer broadening ΔE_p, adsorption, convection, electrode
  fouling.
- **Uncertainty:** qualitative mechanism info strong; quantitative diffusion
  coefficients ~10–20 % `(unverified)`.
- **Limitations:** qualitative/semi-quantitative mainly; mechanism inference
  requires care; not suited for routine assay.
- **Applications:** mechanism elucidation, catalyst screening, electroactive
  polymer characterisation, corrosion studies, teaching electrochemistry.

### METHOD-000032 — Thermogravimetric Analysis (TGA)

- **Category:** thermal analysis
- **Principle:** measure sample mass vs temperature (or time) under
  controlled atmosphere; mass loss steps correspond to dehydration,
  decomposition, oxidation, volatilisation; derivative curve (DTG) shows
  rate. Often coupled to MS for evolved gas identification (TGA–MS).
- **Reagents & samples:** sample (~5–20 mg typical), crucible (alumina or
  platinum), purge gases (N₂ for inert pyrolysis, air/O₂ for oxidation),
  reference for buoyancy correction (optional).
- **Procedure outline:** tare crucible; load sample; run programmed
  temperature ramp under specified atmosphere; record mass % vs T; compute
  mass-loss steps and residue.
- **Measurements:** mass % vs temperature; onset/decomposition temperatures;
  mass-loss percentages per step; residue %.
- **Controls:** empty-crucible baseline, replicate runs, CRM (e.g., calcium
  oxalate monohydrate), balance calibration check.
- **Error analysis:** buoyancy drift with gas flow, sample crucible
  interaction, self-heating in oxidation, mass-transfer limitations in
  crucible, temperature calibration offset.
- **Uncertainty:** temperature ±1–5 °C typical; mass loss ±0.1–0.5 %
  `(unverified)`.
- **Limitations:** destructive; atmosphere-sensitive results; overlapping
  decomposition steps need MS or slower ramps; small sample sizes.
- **Applications:** polymer thermal stability, hydrate water content,
  pharmaceutical polymorph/purity, catalyst decomposition, composition of
  mixtures.

### METHOD-000033 — Differential Scanning Calorimetry (DSC) / Differential Thermal Analysis (DTA)

- **Category:** thermal analysis
- **Principle:** DSC measures heat flow difference between sample and inert
  reference vs temperature — endothermic/exothermic transitions (melting,
  crystallisation, glass transition, cure, decomposition) appear as peaks/
  steps; enthalpy ΔH = ∫(dH/dt)dt. DTA measures temperature difference;
  qualitative version of DSC.
- **Reagents & samples:** sample (~5–15 mg in sealed or crimped pan),
  reference (empty pan or inert), purge gas (N₂ typical), calibration
  standards (indium, zinc for temperature; sapphire for heat capacity).
- **Procedure outline:** load sample and reference pans; equilibrate;
  run temperature programme; record heat flow vs T; identify transitions;
  integrate peaks for ΔH.
- **Measurements:** transition temperatures (T_m, T_g, T_c), enthalpy ΔH
  (J/g), heat capacity Cp, peak shape.
- **Controls:** indium/zinc calibration, empty-pan baseline, replicate,
  hermetic sealing check for volatile samples.
- **Error analysis:** pan mismatch, purge gas flow inconsistency, sample
  mass error, baseline drift, thermal lag at high scan rates.
- **Uncertainty:** temperature ±1 °C; ΔH ~5–10 % relative typical
  `(unverified)`.
- **Limitations:** small sample sizes; overlapping transitions hard to
  resolve; pressure build-up in sealed pans for volatiles.
- **Applications:** polymer Tg/melting, drug polymorph screening, food
  fat crystallisation, battery materials thermal stability, metal alloy
  phase transitions.

### METHOD-000034 — Thermomechanical Analysis (TMA) / Dynamic Mechanical Analysis (DMA)

- **Category:** thermal / mechanical analysis
- **Principle:** TMA measures dimensional change (expansion, shrinkage,
  softening) of sample under small constant load vs temperature; DMA
  measures viscoelastic response (storage/loss modulus) under oscillatory
  stress vs temperature or frequency.
- **Reagents & samples:** solid specimen of defined geometry, quartz or
  film clamps, measurement probe, purge gas.
- **Procedure outline:** mount sample; apply small static force (TMA) or
  oscillatory strain (DMA); ramp temperature; record displacement or
  modulus vs T.
- **Measurements:** coefficient of thermal expansion, softening temperature,
  Tg (DMA peak in loss modulus or tan δ), storage/loss modulus.
- **Controls:** calibration with standard material (e.g., fused silica for
  CTE), blank probe run, replicate.
- **Error analysis:** sample slippage in clamps, probe contact issues,
  moisture plasticisation, scan-rate dependence of Tg.
- **Uncertainty:** CTE ~5–10 % relative; Tg ~±2 °C `(unverified)`.
- **Limitations:** specimen geometry critical; small samples only; DMA
  interpretation requires polymer knowledge.
- **Applications:** polymer Tg and CTE, coating adhesion, solder joint
  reliability, composite materials, shape-memory alloys.

### METHOD-000035 — Isothermal Titration Calorimetry (ITC)

- **Category:** thermal / binding assay
- **Principle:** measure heat absorbed or released on each injection of
  ligand into macromolecule solution in adiabatic cell; heat per injection
  q_i = Q_i / Δn; plot q vs molar ratio; fit to binding model to extract
  ΔH, ΔS, K_a, n.
- **Reagents & samples:** ITC instrument (MicroCal/TA Instruments type),
  cell (~200 µL), syringe (~40 µL), protein in cell (~10–50 µM), ligand in
  syringe (~10× concentration), matched buffer.
- **Procedure outline:** degas solutions; load cell and syringe; equilibrate
  to temperature; inject ligand in ~20–30 steps; measure heat per injection;
  subtract blank (ligand into buffer); fit binding isotherm.
- **Measurements:** heat per injection (µJ or µcal), binding constant K_a
  (M⁻¹), ΔH (kJ/mol), ΔS, stoichiometry n.
- **Controls:** buffer-matched blank titration, c-value check (c = n·K_a·[M]),
  replicate at different temperatures.
- **Error analysis:** buffer mismatch (protonation heat dominates),
  c-value outside optimal range (~1–1000), aggregation, slow kinetics
  smearing peaks, cell fouling.
- **Uncertainty:** K_a ~10–30 %; ΔH ~5–15 % typical `(unverified)`.
- **Limitations:** requires soluble, non-aggregating samples; c-value
  constraint; cannot resolve multi-site binding easily.
- **Applications:** protein–ligand binding, enzyme kinetics, antibody–
  antigen affinity, drug screening, membrane protein–detergent
  interactions.

### METHOD-000036 — Simultaneous Thermal Analysis (STA: TGA–DSC, TGA–MS)

- **Category:** thermal analysis (hyphenated)
- **Principle:** TGA and DSC (or MS) signals recorded simultaneously on
  same sample; correlates mass loss with heat flow or evolved gas
  composition; identifies decomposition mechanism and product.
- **Reagents & samples:** STA instrument with combined TGA–DSC or TGA–MS
  interface, sample, crucible, purge gas, MS tune standard (e.g.,
  perfluorotributylamine for EI-MS — PFTBA, standard tune compound).
- **Procedure outline:** load sample in combined pan; run temperature
  programme; record TGA (mass), DSC (heat flow), MS (ion current vs m/z)
  simultaneously; correlate transitions with evolved gases.
- **Measurements:** mass loss %, DSC peak temperature/enthalpy, MS ion
  chromatograms (m/z vs temperature).
- **Controls:** calibration standards for each channel, blank run, tune
  check for MS, replicate.
- **Error analysis:** crucible interaction, gas transfer delay between TGA
  and MS, MS ion suppression, DSC baseline drift.
- **Uncertainty:** combined uncertainty of each channel; MS identification
  qualitative `(unverified)`.
- **Limitations:** complex instrumentation; crucible must survive both
  techniques; MS adds cost and maintenance.
- **Applications:** polymer degradation mechanism, pharmaceutical impurity
  profiling, forensic fire debris, battery electrolyte decomposition,
  catalyst coking studies.

### METHOD-000037 — Thermogravimetric Analysis of Polymers (TGA for Polymer Characterisation)

- **Category:** thermal analysis (application-specific)
- **Principle:** same TGA principle (METHOD-000032) applied specifically to
  polymer degradation; multi-step mass loss reveals composition
  (polymer + filler + additive + moisture); char yield indicates
  aromaticity/flame retardants.
- **Reagents & samples:** polymer sample (~5–10 mg), alumina crucible,
  N₂ for pyrolysis step, air for oxidative step.
- **Procedure outline:** run under N₂ to ~800 °C (pyrolysis); then switch
  to air/O₂ and continue to ~800–900 °C (oxidation of char); record mass
  loss per step; compute polymer %, filler %, additive %, moisture %.
- **Measurements:** mass loss per step, decomposition onset, char yield,
  residue %.
- **Controls:** known polymer standard (e.g., pure polystyrene), replicate,
  blank crucible.
- **Error analysis:** sample inhomogeneity (filler distribution), gas
  switching artifacts, crucible contamination, temperature calibration.
- **Uncertainty:** ~1–3 % absolute per component typical `(unverified)`.
- **Limitations:** cannot distinguish polymer types in blends without
  additional methods; small sample may not represent batch.
- **Applications:** polymer composition QC, recycled polymer
  characterisation, composite analysis, flame-retardant loading check.
