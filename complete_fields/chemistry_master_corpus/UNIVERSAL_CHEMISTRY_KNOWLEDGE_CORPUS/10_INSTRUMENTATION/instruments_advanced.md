---
title: "Instrumentation Archive — Advanced Chromatography, Extraction, Immunoassay, Spectroscopy, Microscopy, and Imaging (Part 4)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/10_INSTRUMENTATION/instruments_advanced.md
document_type: document
last_reviewed: 2026-11-24
---
# Instrumentation Archive — Advanced Chromatography, Extraction, Immunoassay, Spectroscopy, Microscopy, and Imaging (Part 4)
- Archive ID: INST-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: advanced extraction/injection systems, multidimensional
  chromatography, immunoassay analysers, advanced spectrometers,
  super-resolution/light-sheet microscopes, mass-spectrometry imaging,
  surface-analysis instruments, clinical analysers, and spatial/single-cell
  platforms not covered in Parts 1–3
- Companion files: `instruments_balance_volumetric_ph.md`,
  `instruments_spectrometers_chromatographs.md`,
  `instruments_electrochem_thermal_vacuum.md`, `instruments_automation_lims.md`
- Specifications are typical educational estimates marked `(unverified)`.

<!-- APPEND -->

### INST-000047 — Solid-Phase Extraction Workstation

- **Category:** sample preparation / extraction
- **Principle:** automated manifold applying vacuum or positive pressure to
  SPE cartridges; multiple channels process samples in parallel; can
  include solvent delivery for conditioning/washing/elution.
- **Components:** vacuum/positive-pressure manifold, SPE cartridges or
  96-well plates, solvent reservoirs, collection rack, vacuum pump,
  optional liquid handler integration.
- **Measurement capability:** processes 6–96 samples per batch; cartridge
  volumes 1–500 mg sorbent; flow rates controlled per channel
  `(unverified)`.
- **Operating variables:** vacuum/pressure level, flow rate, cartridge
  type, solvent volumes, number of channels.
- **Calibration:** verify flow uniformity across channels, check for
  leaks, confirm solvent delivery volumes.
- **Accuracy / precision / resolution:** recovery depends on method;
  reproducibility ±5–10 % `(unverified)`.
- **Detection limits:** improves effective LOD by concentrating analyte;
  final LOD set by downstream instrument.
- **Uncertainty sources:** channel-to-channel flow differences, cartridge
  lot variability, operator technique in cartridge installation.
- **Maintenance:** clean manifold, replace worn seals, check vacuum
  integrity, flush solvent lines.
- **Safety considerations:** solvent vapours, vacuum hazards, glass
  breakage under pressure.
- **Applications:** high-throughput SPE for environmental, food, clinical
  samples.
- **Limitations:** requires cartridge consumables; not all matrices fit
  cartridge format; throughput limited by manual loading unless fully
  automated.

### INST-000048 — Microwave Extraction/Digestion System

- **Category:** sample preparation / extraction
- **Principle:** microwave cavity delivers controlled microwave power to
  sealed vessels; temperature/pressure sensors per vessel enable safe
  superheated extraction or acid digestion.
- **Components:** microwave cavity, vessel rotor (8–40 positions),
  Teflon vessels with pressure-rated caps, temperature/pressure sensors,
  exhaust system, control software.
- **Measurement capability:** temperature up to ~300 °C, pressure up to
  ~100 bar depending on vessel type `(unverified)`; batch sizes 8–40
  vessels.
- **Operating variables:** microwave power, temperature ramp/hold, vessel
  size, solvent volume, sample mass.
- **Calibration:** temperature verification with reference probe,
  pressure check, vessel integrity testing.
- **Accuracy / precision / resolution:** extraction/digestion
  reproducibility ±5–10 % `(unverified)`.
- **Detection limits:** set by downstream analysis; improves extraction
  efficiency enabling lower LODs.
- **Uncertainty sources:** vessel-to-vessel temperature variation, matrix
  effects on microwave absorption, incomplete digestion of refractory
  samples.
- **Maintenance:** inspect vessels for wear/cracks, clean cavity, replace
  seals, verify sensor calibration.
- **Safety considerations:** high pressure/temperature, acid vapours,
  vessel rupture risk if overloaded — follow manufacturer limits strictly.
- **Applications:** acid digestion for trace metals, MAE for organics,
  essential oil extraction.
- **Limitations:** closed-vessel pressure limits; organic solvent use
  requires specialised systems; vessel consumable cost.

### INST-000049 — Supercritical Fluid Extraction System

- **Category:** sample preparation / extraction
- **Principle:** delivers CO₂ at supercritical conditions (T, p above
  critical point) as extraction solvent; modifier and make-up pumps add
  co-solvent; back-pressure regulator maintains extraction pressure;
  collection via depressurisation.
- **Components:** CO₂ pump, modifier pump, extraction oven, extraction
  vessel(s), restrictor/collection vessel, back-pressure regulator,
  cooling trap, data system.
- **Measurement capability:** pressure up to ~70 MPa, temperature up to
  ~100 °C, extraction vessel volumes 5–400 mL `(unverified)`; flow rates
  mL/min.
- **Operating variables:** pressure (density), temperature, modifier %,
  extraction time, static/dynamic mode.
- **Calibration:** pressure/temperature verification, flow rate check,
  modifier delivery accuracy.
- **Accuracy / precision / resolution:** extraction yields ±2–5 %
  `(unverified)`.
- **Detection limits:** solvent-free extract; LOD set by detector;
  good for trace lipophilic compounds.
- **Uncertainty sources:** channeling in packed bed, restrictor clogging,
  modifier drift, collection losses.
- **Maintenance:** replace seals, clean restrictor, check CO₂ purity,
  verify pressure calibration.
- **Safety considerations:** high-pressure CO₂, asphyxiation risk in
  enclosed space, modifier solvent vapours.
- **Applications:** decaffeination, essential oils, pesticide extraction,
  polymer additives, green chemistry solvent.
- **Limitations:** polar analytes need modifiers; high capital cost;
  scale-up challenges.

### INST-000050 — Accelerated Solvent Extraction (ASE/PFE) System

- **Category:** sample preparation / extraction
- **Principle:** automated sequential extraction cells heated and
  pressurised; solvent pumped through cell at set temperature/pressure;
  extract collected in vials.
- **Components:** solvent pump(s), extraction oven, extraction cells
  (11–100 mL) with frits, collection rack, pressure/temperature control,
  rinse system.
- **Measurement capability:** temperature up to ~200 °C, pressure up to
  ~20 MPa, up to 24 cells per run `(unverified)`.
- **Operating variables:** temperature, pressure, static time, cycles,
  flush volume, solvent type.
- **Calibration:** pressure/temperature verification, solvent delivery
  volume check, cell-to-cell uniformity.
- **Accuracy / precision / resolution:** recovery ±5–10 % `(unverified)`.
- **Detection limits:** concentrates extract; LOD set by detector.
- **Uncertainty sources:** cell temperature variation, incomplete
  extraction of refractory matrices, carryover between cells.
- **Maintenance:** clean cells and frits, replace seals, check solvent
  lines, verify oven temperature.
- **Safety considerations:** high pressure/temperature, solvent vapours.
- **Applications:** environmental solids, food residues, polymer
  additives, bioactives.
- **Limitations:** dedicated instrument; heat-sensitive samples may
  decompose; not for very small samples.

### INST-000051 — Purge-and-Trap Concentrator

- **Category:** sample introduction / preconcentration
- **Principle:** sparges sample with inert gas, traps volatiles on
  sorbent, then thermally desorbs onto GC; combines extraction and
  injection.
- **Components:** purge vessel/bubbler, sparging gas supply (He/N₂),
  trap(s) (Tenax/silica/charcoal), desorption oven, dry purge, transfer
  line to GC, control software.
- **Measurement capability:** purge temperatures up to ~90 °C, desorb
  up to ~350 °C, flow rates mL/min `(unverified)`.
- **Operating variables:** purge time, purge temperature, trap type,
  desorption temperature ramp, dry purge time.
- **Calibration:** trap efficiency check, gas flow verification,
  temperature calibration.
- **Accuracy / precision / resolution:** recovery typically 80–110 %
  `(unverified)`.
- **Detection limits:** ng/L–µg/L in water `(unverified)`.
- **Uncertainty sources:** trap breakthrough, water carryover, trap
  contamination, sample foaming.
- **Maintenance:** replace traps regularly, clean sparging needle,
  check gas purity, verify temperatures.
- **Safety considerations:** volatile organic vapours, gas cylinders.
- **Applications:** VOCs in drinking water, wastewater, soil extracts.
- **Limitations:** aqueous samples primarily; volatile range limited
  by trap; maintenance-intensive.

### INST-000052 — Thermal Desorption Unit

- **Category:** sample introduction / preconcentration
- **Principle:** heats sorbent tubes (or SPME/stir-bar) in inert gas
  stream; desorbed vapours transferred to GC — often with cryogenic
  focusing.
- **Components:** desorption oven(s), sorbent tube loader, cryogenic
  trap, transfer lines, GC interface, control software.
- **Measurement capability:** desorption temperatures up to ~350 °C,
  multiple tubes per autosampler `(unverified)`.
- **Operating variables:** desorption temperature ramp, purge time,
  trap temperature, carrier gas flow.
- **Calibration:** temperature verification, tube loading check,
  desorption efficiency test.
- **Accuracy / precision / resolution:** ±10–20 % `(unverified)`.
- **Detection limits:** trace volatiles; LOD set by GC detector.
- **Uncertainty sources:** incomplete desorption, sorbent degradation,
  water interference.
- **Maintenance:** clean oven, replace transfer lines, check cryogenic
  trap, verify temperature.
- **Safety considerations:** heated sorbent tubes, volatile vapours.
- **Applications:** air monitoring, workplace exposure, forensic vapour
  analysis, SPME/SBSE introduction.
- **Limitations:** requires compatible GC inlet; sorbent selectivity
  limits range; high-boiling compounds need high temps.

### INST-000053 — Large-Volume Injection / PTV Autosampler

- **Category:** sample introduction
- **Principle:** autosampler injects large volumes (50–1000+ µL) into
  LVI or PTV inlet; solvent evaporates while analytes focus for GC
  analysis.
- **Components:** autosampler with large-volume syringe/loop, PTV or
  LVI inlet, deactivated liners, solvent vent, GC.
- **Measurement capability:** injection volumes 10–1000 µL, fast cycle
  times `(unverified)`.
- **Operating variables:** injection volume, injection speed, inlet
  temperature program, vent timing.
- **Calibration:** volume accuracy, vent efficiency, carryover check.
- **Accuracy / precision / resolution:** ±5–10 % `(unverified)`.
- **Detection limits:** improves LOD by 10–100× vs conventional
  injection `(unverified)`.
- **Uncertainty sources:** backflash, liner discrimination, vent
  timing drift.
- **Maintenance:** replace liners, clean syringe, check vent,
  verify temperature program.
- **Safety considerations:** large solvent volumes vapourised,
  flammable vapours.
- **Applications:** trace GC analysis of dilute extracts, pesticide
  residues, environmental screening.
- **Limitations:** clean samples required; solvent choice critical;
  detector solvent load limits.

### INST-000054 — Comprehensive Two-Dimensional Gas Chromatograph
(GC×GC)

- **Category:** chromatography (multidimensional)
- **Principle:** two GC columns coupled by modulator; periodic
  trapping/reinjection creates 2D separation space.
- **Components:** primary column, secondary column, modulator
  (cryogenic or thermal), dual ovens, fast detector (FID or TOF-MS),
  2D data system.
- **Measurement capability:** peak capacity ~10,000–20,000,
  modulation periods 2–8 s `(unverified)`.
- **Operating variables:** primary/secondary oven programs, modulation
  period, carrier gas flow.
- **Calibration:** retention-time standards, column performance
  check, modulator timing.
- **Accuracy / precision / resolution:** peak areas ±5–15 %
  `(unverified)`; identification confidence much higher than 1D.
- **Detection limits:** similar to 1D-GC; structured patterns aid
  identification.
- **Uncertainty sources:** modulation mismatch, secondary-column
  overload, alignment drift.
- **Maintenance:** column trimming, modulator service, detector
  maintenance, software updates.
- **Safety considerations:** high temperatures, helium gas.
- **Applications:** petroleum, essential oils, environmental
  contaminants, flavours, metabolomics.
- **Limitations:** high complexity/cost; specialised software; limited
  targeted quantitation workflows.

### INST-000055 — Two-Dimensional Liquid Chromatograph (2D-LC)

- **Category:** chromatography (multidimensional)
- **Principle:** heart-cutting or comprehensive transfer of LC
  fractions to second column of different selectivity.
- **Components:** two LC systems or single system with multiple
  columns, switching valves, loops, second-dimension column,
  detectors.
- **Measurement capability:** peak capacity product of two
  dimensions; second-dimension cycles 30 s–5 min `(unverified)`.
- **Operating variables:** transfer windows, loop volume, second-
  dimension gradient, flow rates.
- **Calibration:** valve timing, loop volume, pressure limits,
  blanks.
- **Accuracy / precision / resolution:** similar to 1D-LC;
  transfer losses few % `(unverified)`.
- **Detection limits:** dilution in loop may reduce sensitivity;
  manageable with focusing.
- **Uncertainty sources:** transfer timing errors, dilution,
  pressure mismatch.
- **Maintenance:** valve seals, column maintenance, pressure
  checks.
- **Safety considerations:** high-pressure LC, solvent vapours.
- **Applications:** peptide/protein mapping, chiral separations,
  natural products, pharma impurities, proteomics.
- **Limitations:** instrumental complexity; comprehensive LC×LC
  rare; requires method development.

### INST-000056 — Supercritical Fluid Chromatograph (SFC)

- **Category:** chromatography
- **Principle:** supercritical CO₂ mobile phase with modifier;
  packed or capillary columns; high diffusivity, low viscosity.
- **Components:** CO₂ pump, modifier pump, column oven, back-
  pressure regulator, detector (UV/PDA/ELSD/MS), fraction
  collector (prep).
- **Measurement capability:** pressure up to ~60 MPa,
  temperature up to ~90 °C, flow rates mL/min `(unverified)`.
- **Operating variables:** pressure (density), temperature,
  modifier %, gradient.
- **Calibration:** system suitability, pressure/temperature
  verification, modifier accuracy.
- **Accuracy / precision / resolution:** ±2–5 % `(unverified)`.
- **Detection limits:** similar to HPLC; depends on detector.
- **Uncertainty sources:** density drift, modifier percentage
  accuracy, CO₂ purity.
- **Maintenance:** replace seals, clean restrictor, check CO₂
  purity, verify calibration.
- **Safety considerations:** high-pressure CO₂, flammable
  modifiers.
- **Applications:** chiral separations, lipids, carotenoids,
  pesticides, preparative purification.
- **Limitations:** limited to CO₂-soluble analytes; method
  transfer from HPLC non-trivial; restrictor maintenance.

### INST-000057 — ELISA Plate Reader

- **Category:** immunoassay / detection
- **Principle:** measures absorbance, fluorescence, or luminescence
  in microplate wells; used for ELISA and other plate-based assays.
- **Components:** microplate reader, plate handling, temperature
  control, shaking, optional incubation, filter/wavelength
  selection.
- **Measurement capability:** absorbance 190–1000 nm, fluorescence
  excitation/emission scanning, luminescence; 96/384/1536-well
  formats `(unverified)`.
- **Operating variables:** wavelength, temperature, shake speed,
  read timing, gain/PMT settings.
- **Calibration:** optical density verification, wavelength
  accuracy, linearity check, temperature verification.
- **Accuracy / precision / resolution:** OD accuracy ±0.005,
  precision ±0.003 `(unverified)` typical specs.
- **Detection limits:** depends on assay; typically ng/mL for
  ELISA `(unverified)`.
- **Uncertainty sources:** plate positioning, well-to-well
  variation, lamp/PMT drift, condensation.
- **Maintenance:** clean optics, replace lamp, verify
  calibration, software updates.
- **Safety considerations:** UV light exposure, electrical.
- **Applications:** ELISA, cell viability, reporter gene assays,
  protein quantitation.
- **Limitations:** requires compatible plate format; endpoint
  or kinetic reading only; not for continuous monitoring.

### INST-000058 — Chemiluminescent Immunoassay Analyzer

- **Category:** clinical immunoassay
- **Principle:** automated CLIA platform; paramagnetic microparticle
  solid phase, acridinium/ruthenium labels, magnetic separation,
  luminometer detection; processes samples in batch or continuous
  access.
- **Components:** sample carousel, reagent carousel, pipetting
  system, magnetic separation station, luminometer, incubation
  stations, LIS interface.
- **Measurement capability:** throughput 100–400 tests/hour,
  assay menu 50–200+ analytes `(unverified)`.
- **Operating variables:** assay protocols, incubation times,
  wash volumes, trigger timing.
- **Calibration:** calibrator lots, lot-to-lot verification,
  control materials at multiple levels.
- **Accuracy / precision / resolution:** total CV typically
  5–15 % `(unverified)`.
- **Detection limits:** analyte-dependent; pg/mL–ng/mL range
  typical `(unverified)`.
- **Uncertainty sources:** reagent deterioration, pipetting,
  temperature, hook effect at very high analyte.
- **Maintenance:** daily maintenance, weekly deep clean,
  PM schedule, software updates.
- **Safety considerations:** biohazard samples, reagent
  chemicals, sharps.
- **Applications:** clinical chemistry, thyroid, cardiac
  markers, tumour markers, TDM.
- **Limitations:** proprietary reagents; capital cost; menu
  limited to validated assays.

### INST-000059 — Lateral Flow Reader / Fluorescence LFA Reader

- **Category:** point-of-care / immunoassay
- **Principle:** reads lateral flow cassette test/control line
  intensity by reflectance, fluorescence, or imaging; quantifies
  or confirms qualitative results.
- **Components:** optical reader, cassette holder, light source,
  detector, software for line detection and quantitation.
- **Measurement capability:** qualitative (line present/absent)
  or semi-quantitative; some readers do multiplex `(unverified)`.
- **Operating variables:** exposure time, threshold settings,
  line position calibration.
- **Calibration:** calibrator cassettes, line intensity
  verification, reader-to-reader comparison.
- **Accuracy / precision / resolution:** semi-quantitative ±30–50 %
  `(unverified)`; qualitative high reliability.
- **Detection limits:** analyte-dependent; similar to visual LFA.
- **Uncertainty sources:** cassette variability, user technique,
  reader calibration.
- **Maintenance:** clean optics, verify calibration, software
  updates.
- **Safety considerations:** minimal; used with clinical
  specimens.
- **Applications:** rapid test quantification, clinical POCT,
  field testing, food safety screening.
- **Limitations:** semi-quantitative only; not for trace-level
  quantitation; requires compatible cassettes.

### INST-000060 — Microfluidic Assay Platform / Lab-on-a-Chip System

- **Category:** miniaturised analysis
- **Principle:** microfabricated chips manipulate nanolitre volumes
  for rapid mixing, separation, reaction, detection.
- **Components:** microfluidic chip, external pumps/pressure
  sources, detector (optical/electrochemical/fluorescence),
  control software.
- **Measurement capability:** depends on chip design; nanolitre-
  picolitre volumes, rapid kinetics `(unverified)`.
- **Operating variables:** flow rates, pressures, temperatures,
  reagent concentrations.
- **Calibration:** chip-to-chip variability check, on-chip
  reference channels, flow rate verification.
- **Accuracy / precision / resolution:** variable by platform;
  ±10–30 % `(unverified)`.
- **Detection limits:** improved by small volumes and fast
  reactions; depends on detector.
- **Uncertainty sources:** fabrication tolerances, surface
  chemistry, bubbles, clogging.
- **Maintenance:** chip cleaning/replacement, pump
  maintenance, software updates.
- **Safety considerations:** biohazard samples, small-volume
  pipetting.
- **Applications:** POCT, cell analysis, organ-on-chip,
  droplet microfluidics, portable analysis.
- **Limitations:** specialised fabrication; limited throughput;
  complex integration challenges.

### INST-000061 — Point-of-Care Clinical Analyzer

- **Category:** clinical diagnostics
- **Principle:** handheld or benchtop analyser performing blood
  gas, coagulation, chemistry, or immunoassay tests near patient.
- **Components:** analyser, reagent cartridges, sample
  collection devices, display, connectivity (LIS/Bluetooth).
- **Measurement capability:** varies by device; typically 1–50
  tests per cartridge, results in 1–15 min `(unverified)`.
- **Operating variables:** test selection, sample volume,
  incubation time.
- **Calibration:** electronic calibration, lot-specific
  calibration curves, control solutions.
- **Accuracy / precision / resolution:** varies; typically
  comparable to lab methods for many analytes `(unverified)`.
- **Detection limits:** analyte-dependent.
- **Uncertainty sources:** user technique, sample quality,
  reagent lot variability.
- **Maintenance:** daily checks, cartridge storage, software
  updates, battery management.
- **Safety considerations:** biohazard sharps, bloodborne
  pathogens.
- **Applications:** emergency/critical care, anticoagulation
  monitoring, diabetes, infectious disease, remote settings.
- **Limitations:** limited menu vs lab; single-use
  cartridges; regulatory scope (screening vs diagnostic).

### INST-000062 — Blood Gas Analyzer

- **Category:** clinical laboratory
- **Principle:** measures pH, pCO₂, pO₂ in whole blood using
  potentiometric and amperometric electrodes; calculates
  HCO₃⁻, base excess, SaO₂, anion gap.
- **Components:** electrode module (pH glass, Clark O₂,
  Severinghaus CO₂), sample probe, calibrant solutions,
  calculation module, printer/LIS interface.
- **Measurement capability:** pH ±0.005, pCO₂ ±2 mmHg,
  pO₂ ±3 % of reading typical specs `(unverified)`.
- **Operating variables:** electrode maintenance, calibration
  frequency, sample aspiration rate.
- **Calibration:** two-point/three-point calibration each
  run, electrode slope checks.
- **Accuracy / precision / resolution:** as above; calculated
  parameters depend on input accuracy.
- **Detection limits:** not applicable; direct measurement.
- **Uncertainty sources:** electrode drift, sample handling
  (air bubbles, delay), haematocrit effects.
- **Maintenance:** daily electrode maintenance, weekly
  cleaning, monthly calibration verification, electrode
  replacement as needed.
- **Safety considerations:** biohazard blood samples,
  calibration gases.
- **Applications:** critical care, respiratory monitoring,
  metabolic assessment.
- **Limitations:** requires fresh specimens; calculated
  parameters limited by input accuracy; interferences from
  dysproteinaemia.

### INST-000063 — Coagulation Analyzer

- **Category:** clinical laboratory
- **Principle:** measures clotting times (PT/INR, aPTT) and
  factors using optical or mechanical detection of clot
  formation in citrated plasma.
- **Components:** sample carousel, reagent carousel, pipetting
  system, optical/mechanical clot detection, incubation
  stations, LIS interface.
- **Measurement capability:** PT, aPTT, fibrinogen, D-dimer,
  factor assays; throughput 100–300 tests/hour `(unverified)`.
- **Operating variables:** reagent volumes, incubation
  temperatures, detection thresholds.
- **Calibration:** reference plasmas, INR calibration
  against international standard, control materials.
- **Accuracy / precision / resolution:** PT/aPTT ±5–10 %
  `(unverified)`; INR within 0.1–0.2 of reference.
- **Detection limits:** not applicable; clotting time
  measurement.
- **Uncertainty sources:** under-filled citrate tubes, sample
  handling, reagent lot variability, lipaemia/icterus.
- **Maintenance:** daily maintenance, weekly cleaning, PM
  schedule, software updates.
- **Safety considerations:** biohazard plasma samples,
  reagent chemicals.
- **Applications:** anticoagulation monitoring, bleeding
  disorder diagnosis, pre-surgical screening.
- **Limitations:** requires citrated plasma; preanalytical
  errors common; limited to validated assays.

### INST-000064 — Flow Cytometer

- **Category:** cell analysis / bioanalysis
- **Principle:** cells in single-file pass through laser beam;
  scattered light and fluorescence collected by detectors;
  multi-parameter data characterises populations.
- **Components:** flow cell, laser(s) (typically 1–5),
  photomultiplier/avalanche detectors, filter/dichroic
  optics, sheath fluid system, acquisition software.
- **Measurement capability:** 10–50+ parameters, event rates
  up to ~10,000–50,000 events/s `(unverified)`.
- **Operating variables:** laser power, PMT voltages, flow
  rate, threshold settings, compensation matrix.
- **Calibration:** calibration beads (Rainbow), PMT voltage
  optimisation, compensation setup, laser alignment.
- **Accuracy / precision / resolution:** population
  frequencies ±1–5 % absolute `(unverified)`; MFI ±10–20 %.
- **Detection limits:** rare populations <0.1 % need many
  events.
- **Uncertainty sources:** cell clumping, autofluorescence,
  spectral overlap, photobleaching.
- **Maintenance:** daily fluidics check, weekly cleaning,
  laser alignment, PM schedule.
- **Safety considerations:** Class III/IV lasers, biohazard
  samples, sheath fluid.
- **Applications:** immunophenotyping, cell cycle, apoptosis,
  MRD, receptor occupancy.
- **Limitations:** requires single-cell suspension;
  expensive; expert gating needed; no morphology.

### INST-000065 — Cell Sorter (FACS)

- **Category:** cell separation
- **Principle:** flow cytometry with electrostatic droplet
  sorting; target cells charged and deflected into collection
  tubes.
- **Components:** flow cytometer optics, droplet formation
  system, charging electrode, deflection plates, collection
  tubes, sort logic electronics.
- **Measurement capability:** sort rates up to ~10⁵–10⁶ cells/s
  conventional, higher for spectral `(unverified)`.
- **Operating variables:** sort mode (purity/yield/4-way),
  drop delay, sort envelope, flow rate.
- **Calibration:** drop delay calibration, sort precision
  beads, stream stability check.
- **Accuracy / precision / resolution:** purity >95–99 %
  achievable `(unverified)`; recovery lower for rare cells.
- **Detection limits:** rare populations sorted slowly;
  depends on input frequency.
- **Uncertainty sources:** abort rate (coincident events),
  cell loss in tubing, viability loss.
- **Maintenance:** daily fluidics, weekly cleaning, drop
  delay verification, PM schedule.
- **Safety considerations:** Class III/IV lasers, aerosol
  biohazards, biohazard samples.
- **Applications:** cell isolation for culture/sequencing,
  CAR-T manufacturing, rare cell enrichment.
- **Limitations:** cells must survive sorting; rare
  populations slow; requires expertise.

### INST-000066 — Confocal Laser Scanning Microscope

- **Category:** fluorescence microscopy
- **Principle:** focused laser scans point-by-point; pinhole
  rejects out-of-focus light; optical sections stacked for 3D;
  spectral detectors separate fluorophores.
- **Components:** lasers (405–640 nm typical), scanning
  mirrors, objective lenses (up to 100× oil, NA 1.4), pinhole,
  spectral detectors, Z-stage, incubation chamber (live cell).
- **Measurement capability:** resolution ~200 nm lateral,
  ~500 nm axial `(unverified)`; multi-channel; FRAP/FRET/
  photoactivation modules optional.
- **Operating variables:** laser power, pinhole size, scan
  speed/resolution, Z-step, detector gain.
- **Calibration:** bead calibration, laser power
  measurement, spectral unmixing verification.
- **Accuracy / precision / resolution:** intensity semi-
  quantitative ±10–30 % `(unverified)`; morphology robust.
- **Detection limits:** single-molecule possible under
  optimal conditions `(unverified)`.
- **Uncertainty sources:** photobleaching, phototoxicity,
  spectral bleed-through, refractive index mismatch.
- **Maintenance:** laser service, objective cleaning,
  pinhole alignment, software updates.
- **Safety considerations:** Class III/IV lasers, immersion
  oil handling.
- **Applications:** cell biology, neuroscience,
  developmental biology, pathology research, materials.
- **Limitations:** diffraction-limited resolution;
  photobleaching limits long acquisitions; requires
  fluorophores; expensive.

### INST-000067 — Super-Resolution Microscope
(STED/PALM/STORM)

- **Category:** advanced fluorescence microscopy
- **Principle:** beats diffraction limit via stimulated
  emission depletion (STED), photoactivated localisation
  (PALM/STORM), or related techniques; resolution ~20–50 nm.
- **Components:** STED depletion laser (high power),
  photoactivatable dyes/proteins, TIRF or HILO illumination,
  EMCCD/sCMOS camera, reconstruction software.
- **Measurement capability:** lateral resolution ~20–50 nm,
  axial ~50–100 nm `(unverified)`.
- **Operating variables:** laser powers, activation
  intensity, acquisition frames, localisation precision.
- **Calibration:** known-size calibration samples
  (microtubules, nuclear pores), drift correction.
- **Accuracy / precision / resolution:** localisation
  precision ~10–30 nm `(unverified)`.
- **Detection limits:** single-molecule localisation;
  requires sufficient photons per molecule.
- **Uncertainty sources:** localisation errors,
  photobleaching, sample drift, reconstruction artifacts.
- **Maintenance:** laser alignment, dye handling, camera
  cooling, software updates.
- **Safety considerations:** high-power lasers, photo-
  toxic effects on live samples.
- **Applications:** synapse organisation, nuclear
  architecture, membrane protein clustering,
  cytoskeleton ultrastructure.
- **Limitations:** specialised dyes; longer acquisition
  times; thin samples preferred for some techniques;
  complex reconstruction.

### INST-000068 — Light-Sheet / SPIM Microscope

- **Category:** fluorescence microscopy
- **Principle:** thin light sheet illuminates only focal
  plane; perpendicular detection; minimal photobleaching/
  phototoxicity; rapid 3D imaging of living samples.
- **Components:** illumination objective (low NA),
  detection objective (high NA), light-sheet optics,
  sample chamber, multi-view rotation stage, camera,
  deconvolution/fusion software.
- **Measurement capability:** resolution ~300–500 nm
  lateral `(unverified)`; isotropic 3D with multi-view;
  long-term time-lapse.
- **Operating variables:** sheet thickness, laser power,
  z-step, time interval, view angles.
- **Calibration:** sheet alignment, sheet thickness
  measurement, stage drift compensation.
- **Accuracy / precision / resolution:** structural
  measurements robust; intensity semi-quantitative
  `(unverified)`.
- **Detection limits:** similar to widefield/confocal
  depending on NA.
- **Uncertainty sources:** sheet artifacts, shadowing,
  sample drift, clearing distortion.
- **Maintenance:** optical alignment, chamber cleaning,
  stage calibration.
- **Safety considerations:** Class III/IV lasers,
  mounting media.
- **Applications:** developmental biology (embryo
  imaging), cleared tissue, organoids, neuroscience,
  long-term live imaging.
- **Limitations:** requires specialised mounting/
  clearing; lower lateral resolution than confocal;
  limited commercial availability.

### INST-000069 — FLIM / FRET / FRAP Microscope Module

- **Category:** advanced fluorescence microscopy
- **Principle:** FLIM measures fluorescence lifetime;
  FRET measures energy transfer; FRAP measures diffusion —
  all functional/molecular readouts beyond intensity.
- **Components:** TCSPC or frequency-domain lifetime
  attachment, high-speed camera, pulsed laser, FRET
  filter sets, FRAP laser (high power), analysis software.
- **Measurement capability:** lifetime resolution
  ~50–100 ps `(unverified)`; FRET efficiency ±5–10 %;
  FRAP diffusion ±10–20 %.
- **Operating variables:** laser repetition rate,
  detector settings, bleach area/power, acquisition
  time.
- **Calibration:** instrument response function,
  lifetime standards, FRET donor-only controls.
- **Accuracy / precision / resolution:** as above.
- **Detection limits:** requires sufficient photons;
  photon-hungry techniques.
- **Uncertainty sources:** photon statistics, spectral
  bleed-through, bleach consistency, cell movement.
- **Maintenance:** laser service, detector cooling,
  software updates.
- **Safety considerations:** pulsed/high-power lasers.
- **Applications:** protein interactions, conformational
  changes, membrane dynamics, enzyme activity sensors,
  drug binding.
- **Limitations:** requires specialised detectors/
  software; interpretation needs careful controls.

### INST-000070 — MALDI Mass Spectrometry Imaging System

- **Category:** spatially resolved mass spectrometry
- **Principle:** matrix-coated tissue section raster-
  scanned with pulsed laser; mass spectra collected per
  pixel; ion distribution images reconstructed.
- **Components:** MALDI source (UV laser), mass
  spectrometer (TOF typical), sample stage with
  position control, matrix sprayer, imaging software.
- **Measurement capability:** spatial resolution ~20–100
  µm typical `(unverified)`; mass range depends on
  instrument.
- **Operating variables:** laser spot size, shots per
  pixel, laser energy, matrix type, raster speed.
- **Calibration:** mass calibration, spatial
  calibration, matrix homogeneity check.
- **Accuracy / precision / resolution:** relative
  distributions reliable; absolute quantitation needs
  on-tissue standards `(unverified)`.
- **Detection limits:** analyte-dependent; matrix
  effects significant.
- **Uncertainty sources:** matrix inhomogeneity, ion
  suppression, section thickness variation, delocalisation.
- **Maintenance:** laser service, source cleaning,
  stage calibration, software updates.
- **Safety considerations:** UV laser, matrix chemicals,
  tissue biohazards.
- **Applications:** drug distribution, metabolite/lipid
  mapping, cancer biomarkers, neurochemistry.
- **Limitations:** resolution vs sensitivity trade-off;
  matrix effects; complex data analysis.

### INST-000071 — DESI-MS Imaging System

- **Category:** spatially resolved mass spectrometry
- **Principle:** charged solvent spray desorbs/ionises
  analytes from tissue surface at atmospheric pressure;
  stage raster-scans; mass spectra per pixel.
- **Components:** DESI source (spray capillary, solvent
  pump, high voltage), mass spectrometer, sample
  stage, imaging software.
- **Measurement capability:** spatial resolution ~50–200
  µm `(unverified)`; no matrix needed.
- **Operating variables:** solvent composition/flow,
  spray voltage, probe-to-sample distance, stage
  speed.
- **Calibration:** mass calibration, spatial
  calibration, solvent delivery check.
- **Accuracy / precision / resolution:** relative
  distributions reliable; quantitation needs
  standards `(unverified)`.
- **Detection limits:** analyte-dependent; generally
  lower than MALDI for some compounds.
- **Uncertainty sources:** solvent spread/delocalisation,
  ion suppression, surface topography.
- **Maintenance:** spray capillary cleaning/replacement,
  solvent lines, stage calibration.
- **Safety considerations:** solvent vapours, high
  voltage, tissue biohazards.
- **Applications:** drug distribution, metabolomics,
  forensics, direct tissue analysis without matrix.
- **Limitations:** lower spatial resolution than SIMS;
  solvent effects; surface-only analysis.

### INST-000072 — SIMS / NanoSIMS Imaging System

- **Category:** spatially resolved mass spectrometry
- **Principle:** focused primary ion beam sputters sample
  surface; secondary ions collected by mass spectrometer;
  elemental/isotopic imaging at sub-µm to ~50 nm
  resolution.
- **Components:** primary ion source (Cs⁺, O₂⁺, Ga⁺,
  C60⁺), mass spectrometer (TOF or magnetic sector
  for NanoSIMS), sample stage, detector(s), imaging
  software.
- **Measurement capability:** spatial resolution ~50 nm
  (NanoSIMS) to ~200 nm (SIMS) `(unverified)`; isotope
  ratio precision high.
- **Operating variables:** primary ion beam current/
  energy, raster size/speed, mass resolution, detector
  settings.
- **Calibration:** mass calibration, isotope ratio
  standards, beam current measurement.
- **Accuracy / precision / resolution:** isotope ratios
  ±1–5 % `(unverified)`; lateral resolution as above.
- **Detection limits:** ppm–ppb for elements;
  molecular SIMS lower sensitivity.
- **Uncertainty sources:** matrix effects, sputter rate
  variation, detector dead time, sample charging.
- **Maintenance:** ion source service, detector
  maintenance, vacuum system, calibration standards.
- **Safety considerations:** high vacuum, ion beams,
  radioactive sources (some primary ions).
- **Applications:** elemental/isotopic imaging in
  biology (e.g., ¹⁵N/¹³C tracing), materials science,
  semiconductor analysis.
- **Limitations:** surface technique (sputters sample);
  matrix effects; limited molecular information vs
  optical MSI; vacuum required.

### INST-000073 — LA-ICP-MS Imaging System

- **Category:** spatially resolved elemental analysis
- **Principle:** focused laser ablates sample surface;
  aerosol transported to ICP-MS; elemental/isotopic
  signals collected per pixel; distribution images
  reconstructed.
- **Components:** laser ablation cell, ICP-MS, sample
  stage, aerosol transport line, imaging software.
- **Measurement capability:** spatial resolution ~5–100
  µm depending on laser/optics `(unverified)`; elemental
  detection ppb–ppm.
- **Operating variables:** laser fluence/spot size,
  scan speed, gas flow, ICP-MS conditions.
- **Calibration:** NIST glass standards, matrix-matched
  standards, internal standard (e.g., ¹³C).
- **Accuracy / precision / resolution:** quantitative
  with standards; ±10–20 % `(unverified)`.
- **Detection limits:** ppb–ppm for most elements.
- **Uncertainty sources:** matrix effects, ablation
  depth variation, aerosol transport losses, fractionation.
- **Maintenance:** laser service, cones/interface
  cleaning, torch maintenance, calibration.
- **Safety considerations:** laser ablation, metal
  fumes, high-temperature plasma.
- **Applications:** metallomics, toxicology (metal
  distribution), geology, materials science.
- **Limitations:** destructive; surface/depth profiling
  only; matrix effects significant; requires ICP-MS
  infrastructure.

### INST-000074 — X-Ray Photoelectron Spectrometer (XPS)

- **Category:** surface analysis
- **Principle:** irradiate sample with X-rays; emitted
  photoelectrons analysed by kinetic energy; chemical
  state and elemental composition of top ~10 nm.
- **Components:** X-ray source (Al Kα/Mg Kα), electron
  analyser (hemispherical), charge neutraliser,
  sample stage (heating/cooling), vacuum system.
- **Measurement capability:** elements Li–U, detection
  ~0.1–1 at.% `(unverified)`; energy resolution ~0.3–0.5
  eV; spatial resolution ~10–400 µm (standard) or
  ~3 µm (micro-XPS).
- **Operating variables:** X-ray power, analyser
  pass energy, take-off angle, spot size, charge
  neutralisation.
- **Calibration:** energy calibration (Au, Cu, Ag
  references), transmission function, charge referencing.
- **Accuracy / precision / resolution:** binding energy
  ±0.1–0.2 eV; composition ±10–20 % relative
  `(unverified)`.
- **Detection limits:** ~0.1–1 at.% for most elements.
- **Uncertainty sources:** charging of insulating
  samples, surface contamination, peak fitting
  uncertainty, matrix effects.
- **Maintenance:** vacuum maintenance, X-ray tube
  service, analyser cleaning, calibration checks.
- **Safety considerations:** X-ray radiation, high
  vacuum, sample handling.
- **Applications:** surface chemistry, corrosion,
  catalysis, thin films, polymers, biomaterials.
- **Limitations:** surface-sensitive only (top ~10 nm);
  insulating samples need charge neutralisation;
  ultra-high vacuum required.

### INST-000075 — Ultraviolet Photoelectron Spectrometer (UPS)

- **Category:** surface analysis
- **Principle:** irradiate with UV light (He I 21.2 eV or
  He II 40.8 eV); emitted photoelectrons measured;
  probes valence band structure and work function.
- **Components:** UV source (He discharge lamp),
  electron analyser, sample stage, vacuum system.
- **Measurement capability:** valence band energies,
  work function ±0.05–0.1 eV `(unverified)`; elemental
  valence orbitals.
- **Operating variables:** photon energy (He I/II),
  analyser settings, sample bias.
- **Calibration:** energy calibration (Au reference),
  Fermi edge verification.
- **Accuracy / precision / resolution:** energy
  resolution ~50–100 meV `(unverified)`.
- **Detection limits:** surface-sensitive; monolayer-
  sensitive.
- **Uncertainty sources:** surface contamination,
  charging, analyser calibration drift.
- **Maintenance:** vacuum maintenance, lamp service,
  analyser cleaning.
- **Safety considerations:** UV radiation, high vacuum.
- **Applications:** semiconductor band structure,
  catalyst electronic properties, organic electronics,
  surface science.
- **Limitations:** valence band only (no core levels);
  surface-sensitive; requires UHV.

### INST-000076 — Auger Electron Spectrometer (AES)

- **Category:** surface analysis
- **Principle:** electron beam ionises sample; Auger
  electrons emitted during relaxation analysed by
  kinetic energy; elemental and chemical state of top
  few nm.
- **Components:** electron column (SEM-like), Auger
  analyser (CMA or CHA), electron beam, sample
  stage, vacuum system.
- **Measurement capability:** elements Li–U (except H,
  He), detection ~0.1–1 at.% `(unverified)`; spatial
  resolution ~10–100 nm (nanoscale AES) or µm range.
- **Operating variables:** beam energy/current, analyser
  settings, scan mode, sputter for depth profiling.
- **Calibration:** energy calibration (Cu, Ag, Au),
  sensitivity factors, charge referencing.
- **Accuracy / precision / resolution:** energy
  resolution ~0.5–1 eV; composition ±10–20 %
  `(unverified)`.
- **Detection limits:** ~0.1–1 at.% for most elements.
- **Uncertainty sources:** electron beam damage,
  charging, peak overlap, matrix effects.
- **Maintenance:** vacuum maintenance, filament
  service, analyser cleaning, calibration.
- **Safety considerations:** electron beam, X-rays
  generated, high vacuum.
- **Applications:** semiconductor failure analysis,
  thin film composition, corrosion, catalyst surface,
  nanoparticle characterisation.
- **Limitations:** surface-sensitive; electron beam
  can damage beam-sensitive samples; UHV required.

### INST-000077 — Electron Energy-Loss Spectrometer (EELS)

- **Category:** analytical electron microscopy
- **Principle:** in TEM/STEM, transmitted electrons lose
  energy via inelastic scattering; energy-loss spectrum
  provides elemental (core-loss edges) and bonding
  information at nanometre spatial resolution.
- **Components:** TEM/STEM column, electron energy-loss
  spectrometer (GIF or similar), detector, dispersion
  control.
- **Measurement capability:** energy resolution ~0.1–1 eV
  (monochromated ~10 meV possible) `(unverified)`;
  spatial resolution ~nm–Å depending on probe size.
- **Operating variables:** accelerating voltage, probe
  size, energy dispersion, collection angle, acquisition
  time.
- **Calibration:** energy calibration (zero-loss peak),
  dispersion calibration, thickness measurement.
- **Accuracy / precision / resolution:** elemental
  detection ~at.% level; bonding state sensitive;
  spatial resolution nm-scale `(unverified)`.
- **Detection limits:** light elements (Li–Ca) more
  sensitive than heavy; depends on thickness.
- **Uncertainty sources:** sample thickness effects,
  multiple scattering, detector noise, beam damage.
- **Maintenance:** spectrometer alignment, detector
  service, column maintenance.
- **Safety considerations:** high voltage, X-rays,
  electron beam.
- **Applications:** nanomaterials, interfaces, biological
  specimens (with cryo), oxidation states, bandgap
  measurement (low-loss EELS).
- **Limitations:** requires TEM/STEM; thin samples
  needed; beam-sensitive specimens require low dose;
  complex data interpretation.

### INST-000078 — Energy-Dispersive X-Ray Spectrometer (EDS/EDX)

- **Category:** analytical electron microscopy
- **Principle:** electron beam ionises sample; emitted
  characteristic X-rays detected by Si(Li) or SDD
  detector; elemental composition and mapping.
- **Components:** EDS detector (SDD typical), pulse
  processor, spectrum acquisition software, often
  integrated with SEM/TEM.
- **Measurement capability:** elements Be–U, detection
  ~0.1–1 wt.% `(unverified)`; energy resolution ~125 eV
  (Mn Kα); spatial resolution ~nm–µm depending on
  beam/sample.
- **Operating variables:** beam current, acquisition
  time, dead time, pulse processing settings.
- **Calibration:** energy calibration (Cu/Mn reference),
  quantification standards, dead time correction.
- **Accuracy / precision / resolution:** quantification
  ±5–10 % relative `(unverified)`; mapping resolution
  limited by beam interaction volume.
- **Detection limits:** ~0.1–1 wt.% for most elements;
  lower for heavier elements.
- **Uncertainty sources:** peak overlap, matrix
  effects, sample geometry, dead time losses.
- **Maintenance:** detector cooling (LN₂ or Peltier),
  window cleaning, pulse processor calibration.
- **Safety considerations:** X-ray generation, high
  voltage.
- **Applications:** SEM/TEM elemental analysis, materials
  science, geology, biology (with staining), quality
  control.
- **Limitations:** cannot detect light elements well
  (H, He, Li, Be); quantification needs standards;
  surface sensitivity depends on beam interaction volume.

### INST-000079 — Wavelength-Dispersive X-Ray Spectrometer (WDS)

- **Category:** analytical electron microscopy / microprobe
- **Principle:** emitted X-rays dispersed by crystal
  monochromator; wavelength measurement gives higher
  energy resolution and sensitivity than EDS; used for
  trace elements and light elements.
- **Components:** crystal spectrometers (multiple
  crystals for different elements), detectors (gas flow
  proportional, scintillation), electron beam.
- **Measurement capability:** elements Be–U, detection
  ~10–100 ppm `(unverified)`; energy resolution ~10 eV
  (much better than EDS).
- **Operating variables:** crystal selection, detector
  settings, beam current, acquisition time.
- **Calibration:** wavelength calibration (known
  standards), peak/background measurement.
- **Accuracy / precision / resolution:** quantification
  ±1–5 % relative `(unverified)`; better than EDS for
  light elements and traces.
- **Detection limits:** ~10–100 ppm for many elements.
- **Uncertainty sources:** crystal focusing, peak
  overlap (less than EDS), sample geometry.
- **Maintenance:** crystal service, detector gas
  replenishment, vacuum maintenance.
- **Safety considerations:** X-ray generation, high
  voltage, toxic detector gases (P-10).
- **Applications:** geological microprobe (EPMA), trace
  element analysis, light element quantification,
  high-precision materials analysis.
- **Limitations:** slower than EDS (sequential element
  measurement); complex instrumentation; requires
  standards for quantification.

### INST-000080 — Electron Probe Microanalyzer (EPMA)

- **Category:** analytical electron microscopy / microanalysis
- **Principle:** SEM with WDS (and often EDS) for
  quantitative elemental analysis at micrometre spatial
  resolution; used for geological and materials
  microanalysis.
- **Components:** electron column, WDS spectrometers
  (4–5 crystals), EDS detector, sample stage (large,
  tilting), standards library, quantification software.
- **Measurement capability:** elements Be–U, detection
  ~50–100 ppm `(unverified)`; spatial resolution ~1–5 µm.
- **Operating variables:** accelerating voltage, beam
  current, beam diameter, crystal/detector settings.
- **Calibration:** primary standards, secondary
  standards, ZAF correction verification.
- **Accuracy / precision / resolution:** quantification
  ±1–3 % relative for major elements `(unverified)`;
  trace elements ±5–10 %.
- **Detection limits:** ~50–100 ppm for many elements.
- **Uncertainty sources:** matrix effects (ZAF), beam
  damage, standard quality, peak overlap.
- **Maintenance:** filament service, crystal/detector
  maintenance, vacuum system, standard library
  updates.
- **Safety considerations:** high voltage, X-rays,
  toxic gases.
- **Applications:** geology (mineral analysis),
  materials science (alloys, ceramics), archaeology,
  forensics.
- **Limitations:** requires polished conductive samples;
  standard-dependent quantification; slower than EDS-
  only SEM.

### INST-000081 — Time-of-Flight Secondary Ion Mass Spectrometer
(TOF-SIMS)

- **Category:** surface analysis / mass spectrometry
- **Principle:** primary ion beam sputters sample surface;
  secondary ions accelerated into TOF analyser; mass
  spectra and images at high spatial resolution.
- **Components:** primary ion source (Bi, C60, Ga, Ar
  cluster), TOF mass analyser, sample stage, detector,
  imaging software.
- **Measurement capability:** spatial resolution ~50–200
  nm `(unverified)`; mass resolution high (isobaric
  separation); depth profiling possible.
- **Operating variables:** primary ion beam current/
  energy, raster parameters, polarity mode, mass
  range.
- **Calibration:** mass calibration, spatial
  calibration, ion yield standards.
- **Accuracy / precision / resolution:** qualitative
  imaging strong; quantitative needs standards
  `(unverified)`.
- **Detection limits:** ppm–ppb for elements; molecular
  SIMS lower.
- **Uncertainty sources:** matrix effects, sputter rate
  variation, charging, ion yield variability.
- **Maintenance:** ion source service, vacuum system,
  detector maintenance, calibration.
- **Safety considerations:** high vacuum, ion beams,
  possible radioactive sources.
- **Applications:** semiconductor analysis, surface
  chemistry, biology (lipid/protein imaging),
  materials science.
- **Limitations:** surface technique; matrix effects;
  limited molecular identification vs other MS;
  vacuum required.

### INST-000082 — Atom Probe Tomography (APT)

- **Category:** materials characterisation
- **Principle:** field-evaporate atoms from needle-shaped
  specimen tip under high electric field; ions accelerated
  to detector; position-sensitive detector gives 3D
  atomic reconstruction.
- **Components:** ultra-high vacuum chamber, laser or
  voltage pulsing, detector (multi-channel plate +
  delay-line), specimen preparation (FIB lift-out),
  reconstruction software.
- **Measurement capability:** spatial resolution ~0.1–0.3
  nm lateral, ~0.1–0.2 nm depth `(unverified)`; detects
  all elements including isotopes.
- **Operating variables:** base temperature (~20–80 K),
  pulsing (voltage or laser), detection rate (~0.5–2 %
  per pulse), reconstruction parameters.
- **Calibration:** mass calibration, detector efficiency,
  reconstruction parameters.
- **Accuracy / precision / resolution:** atomic-scale
  resolution; composition quantification ±few %
  `(unverified)`.
- **Detection limits:** single-atom detection; trace
  elements at ppm level possible.
- **Uncertainty sources:** detection efficiency (~50–80 %),
  reconstruction artifacts, specimen preparation
  effects, trajectory aberrations.
- **Maintenance:** vacuum system, detector service,
  laser maintenance, specimen handling.
- **Safety considerations:** high voltage (kV–10s kV),
  cryogenic temperatures, laser, sharp specimens.
- **Applications:** metallurgy (precipitate analysis),
  semiconductors (dopant distribution), battery
  materials, nuclear materials.
- **Limitations:** extremely specialised; small
  analysed volume (~100 nm diameter × µm length);
  requires FIB specimen preparation; data analysis
  complex.

### INST-000083 — Focused Ion Beam / Dual-Beam FIB-SEM

- **Category:** materials characterisation / sample preparation
- **Principle:** FIB column (Ga⁺ or Xe⁺ ions) mills
  sample with nanometre precision; SEM column images;
  dual-beam allows site-specific cross-sectioning,
  TEM lamella preparation, 3D serial sectioning,
  circuit editing.
- **Components:** SEM column, FIB column, gas injection
  system (GIS) for deposition, micromanipulator,
  multiple detectors (SE, BSE, EDS), slice-and-view
  software.
- **Measurement capability:** milling resolution ~5–10 nm,
  imaging resolution ~1 nm `(unverified)`; 3D
  reconstruction volumes µm³ scale.
- **Operating variables:** ion beam current/voltage,
  scan parameters, gas precursor, slice thickness,
  detector settings.
- **Calibration:** beam alignment, current measurement,
  milling rate calibration, EDS calibration.
- **Accuracy / precision / resolution:** milling
  precision ~nm; EDS quantification ±5–10 %
  `(unverified)`.
- **Detection limits:** depends on detector/method.
- **Uncertainty sources:** redeposition, curtaining,
  beam damage, charging, GIS chemistry.
- **Maintenance:** filament/ion source service, vacuum
  system, detector maintenance, GIS precursor
  replacement.
- **Safety considerations:** ion beams, X-rays,
  toxic precursors (W, Pt), high voltage.
- **Applications:** failure analysis, TEM sample prep,
  3D materials characterisation, semiconductor
  editing, biological volume imaging.
- **Limitations:** gallium implantation can alter
  sample; curtaining artifacts; small analysed volume;
  expensive.

### INST-000084 — Helium Ion Microscope (HIM)

- **Category:** microscopy / surface analysis
- **Principle:** helium ion beam provides sub-nm
  resolution imaging with less sample damage than
  electron beam; also enables He⁺ milling and
  secondary electron imaging.
- **Components:** He⁺ ion source, focusing column,
  detectors (SE, backscattered), sample stage,
  image processing software.
- **Measurement capability:** resolution ~0.5 nm
  `(unverified)`; surface-sensitive imaging; depth of
  field large.
- **Operating variables:** beam current, acceleration
  voltage, scan parameters, detector settings.
- **Calibration:** resolution verification, beam
  current measurement, magnification calibration.
- **Accuracy / precision / resolution:** imaging
  resolution ~0.5–1 nm `(unverified)`.
- **Detection limits:** not applicable; imaging
  instrument.
- **Uncertainty sources:** beam damage (less than
  electrons but present), charging, contamination.
- **Maintenance:** ion source service, vacuum system,
  detector maintenance.
- **Safety considerations:** ion beam, high vacuum,
  possible X-ray generation.
- **Applications:** surface imaging of beam-sensitive
  materials, nanostructures, biological samples,
  lithography mask inspection.
- **Limitations:** limited availability; He source
  lifetime; surface technique only; cannot do EDS
  (X-ray yield low).

### INST-000085 — Cryo-Transmission Electron Microscope (cryo-TEM)

- **Category:** analytical electron microscopy
- **Principle:** flash-freeze sample in vitreous ice;
  image at cryogenic temperature (~-180 °C) preserving
  native structure; enables near-atomic resolution
  structure determination of proteins, complexes,
  cells.
- **Components:** field-emission gun (FEG), cryo-
  stage/holder, liquid nitrogen/helium cooling,
  direct electron detector, image processing software.
- **Measurement capability:** resolution ~1.5–3 Å for
  single particles `(unverified)`; tomography for cells/
  tissues.
- **Operating variables:** accelerating voltage
  (200–300 kV), dose rate, defocus, detector settings.
- **Calibration:** CTF estimation, magnification
  calibration, detector calibration.
- **Accuracy / precision / resolution:** atomic
  resolution for well-behaved samples; lower for
  heterogeneous/dynamic.
- **Detection limits:** not applicable; structural
  biology instrument.
- **Uncertainty sources:** radiation damage (mitigated
  by low dose), sample heterogeneity, preferred
  orientation, ice contamination.
- **Maintenance:** gun service, detector cooling,
  vacuum system, cryogen management.
- **Safety considerations:** high voltage, cryogens
  (LN₂/LHe), vacuum.
- **Applications:** protein structure determination,
  cryo-ET of cells, vaccine design, drug discovery.
- **Limitations:** requires specialised sample prep;
  radiation damage limits dose; data processing
  complex; expensive.

### INST-000086 — Serial Block-Face Scanning Electron Microscope
(SBF-SEM) / Array Tomography

- **Category:** 3D microscopy / volume imaging
- **Principle:** SBF-SEM images block face, then mills
  thin slice with diamond knife or ion beam, images
  next face — automated serial sectioning for 3D
  reconstruction. Array tomography cuts ribbons of
  serial sections collected on tape for imaging in
  SEM or TEM.
- **Components:** SEM column, ultramicrotome with
  diamond knife (SBF) or ATUM tape collector (array
  tomography), backscatter/secondary electron
  detectors, 3D reconstruction software.
- **Measurement capability:** section thickness ~25–100
  nm; volumes ~100 µm × 100 µm × 100 µm typical
  `(unverified)`; isotropic or near-isotropic voxels.
- **Operating variables:** section thickness, imaging
  parameters, acceleration voltage, detector settings.
- **Calibration:** section thickness measurement,
  magnification calibration, alignment verification.
- **Accuracy / precision / resolution:** lateral
  resolution ~5–10 nm (SEM) `(unverified)`; axial =
  section thickness.
- **Detection limits:** not applicable; imaging
  instrument.
- **Uncertainty sources:** section thickness
  variation, alignment errors, compression artifacts,
  missing sections.
- **Maintenance:** knife replacement, vacuum system,
  detector maintenance, software updates.
- **Safety considerations:** electron beam, diamond
  knives, epoxy resins.
- **Applications:** connectomics (neural circuit
  mapping), tissue architecture, cell biology 3D,
  materials science.
- **Limitations:** destructive technique; requires
  heavy metal staining for contrast; data size
  enormous; time-consuming.
