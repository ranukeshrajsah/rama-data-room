---
title: "Instrumentation Archive — Electrochemical, Thermal, and Vacuum Instruments (Part 4)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/10_INSTRUMENTATION/instruments_electrochem_thermal_vacuum.md
document_type: document
last_reviewed: 2026-11-24
---
# Instrumentation Archive — Electrochemical, Thermal, and Vacuum Instruments (Part 4)
- Archive ID: INST-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: potentiostats, pH electrodes, TGA/DSC/DMA, vacuum systems
  (rotary evaporator, vacuum oven, freeze dryer, vacuum line)
- Companion files: `instruments_balance_volumetric_ph.md`,
  `instruments_spectrometers_chromatographs.md`,
  `instruments_ms_nmr_xray_microscopes.md`, `instruments_automation_lims.md`
- Vacuum equipment can involve cryogenic fluids and high vacuum —
  no hazardous operational detail is provided; refer to manufacturer
  manuals and institutional safety procedures. Specifications are
  typical educational estimates marked `(unverified)`.

<!-- APPEND -->

### INST-000029 — Potentiostat / Galvanostat

- **Category:** electrochemical instrumentation
- **Principle:** control and measure potential (or current) of working
  electrode vs reference; measure current response; three-electrode
  configuration (working, reference, counter) isolates reference from
  current flow.
- **Components:** potentiostat/galvanostat module, cell connector,
  electrodes (working: Pt, GC, Hg; reference: Ag/AgCl or calomel;
  counter: Pt or graphite), Faraday cage (optional), computer interface.
- **Measurement capability:** potential range ±10–20 V typical;
  current range ~1 µA–1 A (depends on model); resolution ~1 µV–1 nA;
  scan rates µV/s to V/s `(unverified)`; modes: CV, chronoamperometry,
  chronopotentiometry, EIS, DPV, SWV.
- **Operating variables:** applied potential/current programme, scan
  rate, electrode area, temperature, solution stirring, uncompensated
  resistance compensation.
- **Calibration:** check with known redox couple (e.g., ferrocene
  or ferri/ferrocyanide); verify current measurement with shunt
  resistor; potential accuracy check.
- **Accuracy / precision / resolution:** potential accuracy ~±1 mV;
  current accuracy ~±0.5 % of reading; resolution depends on range
  `(unverified)`.
- **Detection limits:** current detection ~nA–µA depending on
  instrument; potential resolution ~µV `(unverified)`.
- **Uncertainty sources:** uncompensated resistance, electrode
  fouling, temperature effects, reference electrode drift,
  capacitance background.
- **Maintenance:** clean cell connector, check electrode contacts,
  calibrate regularly, service annually.
- **Safety considerations:** low-voltage DC (safe at typical levels);
  some solvents may be flammable; electrodes may contain mercury
  (Hg reference) — handle carefully.
- **Applications:** corrosion studies, battery testing, electrocatalysis,
  electroanalysis, teaching electrochemistry.
- **Limitations:** requires three-electrode cell; reference electrode
  maintenance; not for routine high-throughput analysis without
  automation.

### INST-000030 — pH Electrode (Glass)

- **Category:** electrochemical sensor
- **Principle:** glass membrane selective to H⁺ ions; potential
  difference vs reference follows Nernst equation; thin glass bulb
  (~0.01–0.1 mm) allows H⁺ exchange.
- **Components:** glass bulb (sensitive membrane), internal Ag/AgCl
  electrode, reference electrode (Ag/AgCl or calomel in KCl
  filling solution), junction (single or double), cable, connector.
- **Measurement capability:** pH range 0–14 typical (some extend
  beyond); response time ~5–30 s; slope ~59 mV/pH at 25 °C;
  temperature range 0–100 °C depending on type `(unverified)`.
- **Operating variables:** temperature (auto-compensation), sample
  ionic strength, stirring rate, buffer selection for calibration.
- **Calibration:** two-point calibration with standard buffers
  (pH 4 and 7 or 7 and 10); slope check; calibration frequency daily
  or per use.
- **Accuracy / precision / resolution:** accuracy ~±0.02–0.05 pH;
  precision ~±0.01 pH; resolution ~0.001 pH `(unverified)`.
- **Detection limits:** practical pH 0–14; extreme pH requires
  special electrodes; very dilute samples slow/drift.
- **Uncertainty sources:** junction potential, slope deviation,
  temperature effects, buffer uncertainty, sample matrix effects,
  electrode ageing.
- **Maintenance:** store in storage solution (3 M KCl or
  manufacturer solution); rinse between samples; check slope
  daily; replace when slope <95 % or response slow.
- **Safety considerations:** glass breakage hazard; reference
  electrode contains KCl (irritant); some electrodes contain
  mercury.
- **Applications:** water quality, food/beverage, pharmaceutical QC,
  environmental monitoring, chemical manufacturing, teaching labs.
- **Limitations:** measures activity not concentration; requires
  maintenance; high-ionic-strength samples may affect junction
  potential.

### INST-000031 — Ion-Selective Electrodes (ISE)

- **Category:** electrochemical sensor
- **Principle:** membrane selective to specific ion (F⁻, Cl⁻, Ag⁺,
  S²⁻, Cu²⁺, Pb²⁺, Cd²⁺, NH₄⁺, NO₃⁻, K⁺, Na⁺, Ca²⁺); potential
  follows Nernst equation for that ion; selectivity coefficient K
  quantifies interference.
- **Components:** ion-selective membrane (glass, crystalline, or
  PVC-based), internal reference electrode, external reference
  electrode, filling solution, cable.
- **Measurement capability:** detection range depends on ion
  (~10⁻⁶ to 1 M typical); slope ~59/z mV per decade; response time
  ~10–60 s `(unverified)`.
- **Operating variables:** temperature, ionic strength (adjusting
  solution/ISA), interfering ions, sample matrix.
- **Calibration:** calibration with standard solutions in matched
  matrix; ISA (ionic strength adjuster) addition; calibration
  frequency per use.
- **Accuracy / precision / resolution:** accuracy ~±5–10 % of
  reading typical; precision ~±2–5 %; resolution depends on slope
  `(unverified)`.
- **Detection limits:** ~10⁻⁶ M for good ISEs; depends on ion and
  membrane quality `(unverified)`.
- **Uncertainty sources:** interfering ions (K coefficient), junction
  potential, temperature effects, calibration matrix mismatch,
  electrode ageing.
- **Maintenance:** store in appropriate solution; rinse between
  samples; check slope regularly; replace when degraded.
- **Safety considerations:** some membranes contain toxic materials
  (e.g., Ag₂S for sulfide); reference electrode may contain
  mercury.
- **Applications:** water analysis (fluoride, chloride), clinical
  electrolytes (Na⁺, K⁺, Ca²⁺), environmental monitoring, food
  analysis.
- **Limitations:** measures activity not concentration; interfering
  ions limit selectivity; requires careful calibration; maintenance
  needed.

### INST-000032 — Thermogravimetric Analyzer (TGA)

- **Category:** thermal analysis
- **Principle:** measure sample mass vs temperature/time under
  controlled atmosphere; mass loss steps correspond to dehydration,
  decomposition, oxidation, volatilisation.
- **Components:** microbalance (sensitivity ~0.1 µg typical),
  furnace (ambient to ~1000 °C typical), sample pan/crucible, gas
  flow controllers (purge gas), temperature controller, data
  system, optional evolved gas analysis (MS, FTIR, GC).
- **Measurement capability:** mass range ~0–5 g typical; mass
  resolution ~0.1 µg; temperature range ambient–1000 °C; heating
  rate 0.1–100 °C/min; atmosphere control (N₂, air, O₂, Ar)
  `(unverified)`.
- **Operating variables:** heating rate, atmosphere composition/
  flow, sample mass (~5–20 mg typical), crucible type, temperature
  programme.
- **Calibration:** temperature calibration with magnetic standards
  (Ni, Fe, or Curie-point standards); mass calibration with
  certified weights; blank run for buoyancy correction.
- **Accuracy / precision / resolution:** temperature accuracy
  ±1–5 °C; mass accuracy ~±0.1 %; mass resolution ~0.1 µg
  `(unverified)`.
- **Detection limits:** mass loss detection ~0.1 µg; temperature
  detection ~1 °C `(unverified)`.
- **Uncertainty sources:** buoyancy drift with gas flow, temperature
  calibration, sample crucible interaction, self-heating, mass-
  transfer limitations.
- **Maintenance:** clean furnace, check balance calibration,
  replace crucibles, service annually.
- **Safety considerations:** high temperatures; samples may
  decompose to toxic gases — use extraction; crucible hot after
  run; compressed gas cylinders.
- **Applications:** polymer thermal stability, hydrate water
  content, pharmaceutical polymorph/purity, catalyst
  decomposition, composition of mixtures.
- **Limitations:** destructive; atmosphere-sensitive; overlapping
  decomposition steps need MS or slower ramps; small sample sizes.

### INST-000033 — Differential Scanning Calorimeter (DSC)

- **Category:** thermal analysis
- **Principle:** measure heat flow difference between sample and
  inert reference vs temperature; endothermic/exothermic
  transitions appear as peaks/steps; enthalpy ΔH = ∫(dH/dt)dt.
- **Components:** DSC cell (sample + reference pans on heat-flux
  or power-compensation sensor), furnace, gas flow controller,
  temperature controller, data system.
- **Measurement capability:** temperature range ~ambient–700 °C
  typical; heat flow sensitivity ~µW–mW; temperature resolution
  ~0.01 °C; enthalpy resolution ~µJ `(unverified)`.
- **Operating variables:** heating/cooling rate (0.1–100 °C/min),
  atmosphere (N₂, air, O₂), sample mass (~5–15 mg typical), pan
  type (aluminium, platinum, hermetic).
- **Calibration:** temperature/enthalpy calibration with indium
  (156.6 °C, 28.71 J/g) or zinc (419.5 °C); heat capacity
  calibration with sapphire; baseline check.
- **Accuracy / precision / resolution:** temperature accuracy
  ±1 °C; enthalpy accuracy ~±5–10 %; heat flow sensitivity ~µW
  `(unverified)`.
- **Detection limits:** enthalpy detection ~µJ; temperature
  detection ~0.1 °C `(unverified)`.
- **Uncertainty sources:** pan mismatch, purge gas flow
  inconsistency, sample mass error, baseline drift, thermal lag.
- **Maintenance:** clean cell, check calibration regularly,
  replace pans, service annually.
- **Safety considerations:** high temperatures; samples may
  decompose to toxic gases; pan pressure build-up for volatiles;
  compressed gas cylinders.
- **Applications:** polymer Tg/melting, drug polymorph screening,
  food fat crystallisation, battery materials thermal stability,
  metal alloy phase transitions.
- **Limitations:** small sample sizes; overlapping transitions
  hard to resolve; pressure build-up in sealed pans.

### INST-000034 — Dynamic Mechanical Analyzer (DMA)

- **Category:** mechanical/thermal analysis
- **Principle:** measure viscoelastic response (storage/loss
  modulus) of sample under oscillatory stress vs temperature or
  frequency; Tg appears as peak in loss modulus or tan δ.
- **Components:** mechanical testing frame, oscillatory drive
  (motor or electromagnetic), force/position sensors, temperature
  chamber/furnace, sample clamps (tension, compression, bending,
  shear), data system.
- **Measurement capability:** temperature range ~−150 to 600 °C
  typical; frequency range 0.01–200 Hz; force resolution ~mN;
  modulus range ~MPa–GPa `(unverified)`.
- **Operating variables:** temperature programme, frequency,
  strain amplitude, clamp type, atmosphere.
- **Calibration:** force/position calibration; temperature
  calibration; modulus check with standard material.
- **Accuracy / precision / resolution:** temperature accuracy
  ±1–2 °C; modulus accuracy ~±5–10 %; frequency accuracy ~±1 %
  `(unverified)`.
- **Detection limits:** Tg detection ~1 °C; modulus changes
  detectable at ~1 % `(unverified)`.
- **Uncertainty sources:** sample slippage in clamps, temperature
  gradients, frequency effects, sample geometry measurement.
- **Maintenance:** clean clamps, check calibration, service
  annually.
- **Safety considerations:** high temperatures; moving mechanical
  parts; sample preparation hazards.
- **Applications:** polymer Tg and CTE, coating adhesion, solder
  joint reliability, composite materials, shape-memory alloys.
- **Limitations:** specimen geometry critical; small samples
  only; interpretation requires polymer knowledge.

### INST-000035 — Rotary Evaporator

- **Category:** vacuum / sample preparation
- **Principle:** evaporate solvent under reduced pressure and
  controlled temperature; rotating flask increases surface area;
  condenser cools vapour for recovery; vacuum lowers boiling
  point.
- **Components:** rotating flask (round-bottom), rotary drive,
  heating bath, condenser (vertical or diagonal), receiving flask,
  vacuum pump, vacuum controller, bump trap.
- **Measurement capability:** flask sizes 50 mL–5 L typical;
  vacuum range ~1–760 mmHg; bath temperature ~ambient–180 °C
  typical; rotation speed ~10–200 rpm `(unverified)`.
- **Operating variables:** vacuum level, bath temperature, rotation
  speed, condenser coolant temperature/flow.
- **Calibration:** vacuum gauge calibration; temperature calibration
  of bath; rotation speed check.
- **Accuracy / precision / resolution:** temperature accuracy ±1 °C;
  vacuum accuracy ±1 mmHg typical; rotation speed ±5 rpm
  `(unverified)`.
- **Detection limits:** not applicable — solvent removal tool.
- **Uncertainty sources:** temperature calibration, vacuum gauge
  accuracy, solvent bumping, condenser efficiency, sample loss.
- **Maintenance:** check seals and gaskets, clean condenser,
  check vacuum pump oil, service annually.
- **Safety considerations:** vacuum implosion hazard — use
  appropriate glassware; bumping can cause sample loss; hot
  bath burn hazard; solvent vapours flammable/toxic — use fume
  extraction.
- **Applications:** solvent removal after extraction/reaction,
  concentration of solutions, drying wet samples, solvent
  recycling.
- **Limitations:** not for heat-sensitive samples at high
  temperature; bumping risk with foaming samples; requires
  compatible solvent vapours.

### INST-000036 — Vacuum Oven / Vacuum Drying Oven

- **Category:** thermal/vacuum
- **Principle:** remove moisture/solvents under reduced pressure and
  controlled temperature; lower boiling point allows drying at
  lower temperature than atmospheric oven.
- **Components:** vacuum chamber, heating elements, vacuum pump,
  vacuum gauge/controller, door with gasket, shelves, temperature
  controller.
- **Measurement capability:** temperature range ~ambient–250 °C
  typical; vacuum range ~1–760 mmHg; chamber sizes vary
  `(unverified)`.
- **Operating variables:** temperature, vacuum level, hold time,
  sample arrangement.
- **Calibration:** temperature calibration with thermocouple or
  calibrated thermometer; vacuum gauge calibration.
- **Accuracy / precision / resolution:** temperature accuracy ±2 °C;
  vacuum accuracy ±1 mmHg typical `(unverified)`.
- **Detection limits:** not applicable — drying tool.
- **Uncertainty sources:** temperature uniformity, vacuum level
  consistency, sample arrangement affecting drying rate.
- **Maintenance:** check door gasket, clean chamber, check vacuum
  pump, service annually.
- **Safety considerations:** vacuum implosion hazard; hot
  surfaces; samples may release toxic vapours — use extraction;
  check for incompatible materials.
- **Applications:** drying hygroscopic samples, removing residual
  solvents, preparing samples for analysis, drying glassware.
- **Limitations:** slow for large samples; cannot dry samples that
  decompose at required temperature; vacuum level limited by pump.

### INST-000037 — Freeze Dryer (Lyophilizer)

- **Category:** thermal/vacuum
- **Principle:** freeze sample, then reduce pressure to sublime
  ice directly to vapour; preserves heat-sensitive materials;
  two-stage process: freezing then primary/secondary drying.
- **Components:** freezing chamber, condenser (cold trap), vacuum
  pump, temperature controller, shelves, vacuum gauge.
- **Measurement capability:** shelf temperature ~−50 to +50 °C
  typical; condenser temperature ~−50 to −90 °C; vacuum ~1–100
  mTorr; capacity varies `(unverified)`.
- **Operating variables:** freezing rate, shelf temperature
  programme, vacuum level, hold times, condenser temperature.
- **Calibration:** temperature calibration of shelves and
  condenser; vacuum gauge calibration.
- **Accuracy / precision / resolution:** temperature accuracy
  ±2 °C; vacuum accuracy ±10 %; condenser temperature ±5 °C
  `(unverified)`.
- **Detection limits:** not applicable — drying tool.
- **Uncertainty sources:** temperature uniformity, vacuum level,
  sample container effects, condenser efficiency.
- **Maintenance:** defrost condenser regularly, check vacuum
  pump, clean chamber, service annually.
- **Safety considerations:** cryogenic temperatures; vacuum
  implosion hazard; samples may release toxic vapours — check
  compatibility; moving parts in vacuum pumps.
- **Applications:** preserving biological samples, pharmaceuticals,
  food products, preparing samples for analysis, long-term
  storage.
- **Limitations:** slow process (hours to days); requires
  freeze-compatible samples; energy intensive; not for all
  materials.

### INST-000038 — Vacuum Line / Schlenk Line

- **Category:** vacuum / inert atmosphere
- **Principle:** dual-manifold vacuum/inert gas line for handling
  air/moisture-sensitive chemicals; vacuum manifold for evacuation,
  gas manifold for inert atmosphere (N₂/Ar); Schlenk techniques
  for air-free manipulation.
- **Components:** vacuum pump, vacuum gauge, gas supply (N₂/Ar),
  gas purification (oxygen/moisture traps), manifold with valves,
  Schlenk ware (flasks, tubes, adapters), cold trap, oil bubbler.
- **Measurement capability:** vacuum range ~10⁻³–10⁻¹ mbar typical
  (depends on pump); gas purity depends on traps; flow control via
  needle valves `(unverified)`.
- **Operating variables:** vacuum level, gas flow rate, trap
  temperatures, manipulation technique.
- **Calibration:** vacuum gauge calibration; gas purity check
  (oxygen/moisture analyzers if available).
- **Accuracy / precision / resolution:** vacuum accuracy ±10 %
  typical; gas purity depends on trap maintenance `(unverified)`.
- **Detection limits:** not applicable — atmosphere control tool.
- **Uncertainty sources:** vacuum leaks, trap saturation, pump
  efficiency, gas purity degradation.
- **Maintenance:** change trap materials regularly, check vacuum
  pump oil, inspect for leaks, service annually.
- **Safety considerations:** vacuum implosion hazard — use
  appropriate glassware; flammable solvents under vacuum —
  explosion risk; gas asphyxiation hazard (N₂/Ar); oil bubbler
  prevents backflow; check for incompatible materials.
- **Applications:** air-sensitive chemistry (organometallics,
  pyrophoric compounds), solvent purification, glovebox
  alternative, teaching advanced techniques.
- **Limitations:** requires training and proper technique; glass
  breakage hazard; not suitable for all solvents; vacuum level
  limited by pump.






