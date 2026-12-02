---
title: "Instrumentation Archive — Balances, Volumetric Glassware, and Electrodes (Part 1)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/10_INSTRUMENTATION/instruments_balance_volumetric_ph.md
document_type: document
last_reviewed: 2026-11-24
---
# Instrumentation Archive — Balances, Volumetric Glassware, and Electrodes (Part 1)
- Archive ID: INST-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: analytical balances, volumetric glassware, pH/conductivity meters,
  and related measurement instruments
- Companion files: `instruments_spectrometers_chromatographs.md`,
  `instruments_ms_nmr_xray_microscopes.md`,
  `instruments_electrochem_thermal_vacuum.md`,
  `instruments_automation_lims.md`
- Vendor-specific specifications vary widely; typical values given are
  educational estimates and marked `(unverified)` where they depend on
  instrument model.

<!-- APPEND -->

### INST-000001 — Analytical Balance

- **Category:** mass measurement
- **Principle:** electromagnetic force compensation — a coil in magnetic
  field generates force balancing sample weight; current proportional to
  mass is measured; modern balances achieve 0.01 mg readability.
- **Components:** weighing pan, draft shield, calibration weight, display,
  RS-232/USB output, internal calibration motor (many models), anti-static
  ioniser port, level indicator.
- **Measurement capability:** mass range typically 80–220 g capacity,
  readability 0.01–0.1 mg `(unverified)`; repeatability ~±0.02–0.05 mg;
  linearity ~±0.1–0.2 mg.
- **Operating variables:** temperature (15–30 °C typical), humidity
  (40–70 % RH), vibration, air currents, electrostatic charge, warm-up
  time (30–60 min typical).
- **Calibration:** internal motorised calibration with certified weight
  or external calibration; calibration frequency per manufacturer
  (daily check weight, full calibration monthly/annually); verification
  per ISO 17025 requirements.
- **Accuracy / precision / resolution:** resolution = readability
  (0.01 mg typical); accuracy depends on calibration; precision =
  repeatability under controlled conditions.
- **Detection limits:** minimum measurable mass increment = readability;
  practical detection ~10× readability for reliable measurement.
- **Uncertainty sources:** calibration uncertainty, linearity, repeatability,
  air buoyancy, temperature effects, draft, vibration, electrostatic,
  sample hygroscopicity, balance drift.
- **Maintenance:** daily cleaning of pan, weekly calibration check,
  annual service, keep draft shield closed, avoid overloading, store
  with pan unloaded.
- **Safety considerations:** electrical safety, avoid spills on balance,
  corrosive samples need containment, heavy objects may damage pan.
- **Applications:** all quantitative chemistry; formulation; reference
  standard preparation; gravimetric analysis.
- **Limitations:** requires stable environment; microbalances more
  sensitive to drafts; cannot measure very large masses; sample must
  be stable (non-hygroscopic, non-volatile) for accurate result.

### INST-000002 — Microbalance

- **Category:** mass measurement (high precision)
- **Principle:** same electromagnetic force compensation as analytical
  balance but with higher resolution (0.001 mg or better) and smaller
  capacity (typically 5–50 g).
- **Components:** smaller draft shield, anti-vibration table requirement,
  specialised weighing vessels, ioniser, temperature/humidity control.
- **Measurement capability:** capacity 2–50 g, readability 0.001–0.01 mg
  `(unverified)`; repeatability ~±0.002–0.01 mg.
- **Operating variables:** requires dedicated anti-vibration table,
  temperature stability ±1 °C, humidity 40–60 % RH, minimal air currents,
  extended warm-up (1–2 hours typical).
- **Calibration:** more frequent calibration required; internal or
  external calibration with smaller certified weights; environmental
  monitoring essential.
- **Accuracy / precision / resolution:** resolution 0.001 mg typical;
  accuracy ~±0.005–0.01 mg under optimal conditions `(unverified)`.
- **Detection limits:** minimum reliable mass ~0.01 mg.
- **Uncertainty sources:** all analytical balance sources plus vibration,
  temperature gradients, longer-term drift; buoyancy correction more
  critical for small masses.
- **Maintenance:** daily use only after warm-up; clean pan with soft
  brush; annual service; store in stable environment.
- **Safety considerations:** extremely sensitive to disturbance; samples
  must be in closed vessels to prevent drift; avoid static-generating
  operations near balance.
- **Applications:** trace analysis, protein quantitation (Lowry/BCA
  requires µg amounts), reference material preparation, single-crystal
  X-ray diffraction sample weighing.
- **Limitations:** requires dedicated space and environment; not suitable
  for routine high-throughput work; sample must be completely stable.

### INST-000003 — Volumetric Glassware (Flasks, Pipettes, Burettes)

- **Category:** volume measurement
- **Principle:** calibrated glassware delivers or contains specified
  volume at reference temperature (20 °C); Class A tolerance tighter
  than Class B; borosilicate glass (low thermal expansion) or soda-lime
  glass.
- **Components:** volumetric flasks (various sizes 10–2000 mL),
  volumetric pipettes (1–100 mL), graduated pipettes, burettes
  (10–100 mL), dispensing pumps for burettes.
- **Measurement capability:** volumetric flask tolerance ~±0.02–0.1 mL
  per 100 mL (Class A); pipette ~±0.006–0.03 mL for 25 mL `(unverified)`;
  burette ~±0.05 mL reading precision.
- **Operating variables:** temperature (calibrated at 20 °C; thermal
  expansion ~0.000025/°C for borosilicate — approximate); drainage
  time (pipettes: 5–30 s depending on size); meniscus reading technique.
- **Calibration:** Class A glassware comes with calibration certificate;
  periodic recalibration by accredited lab or gravimetric verification;
  check for chips/cracks before use.
- **Accuracy / precision / resolution:** Class A volumetric flask
  accuracy ~±0.02–0.05 % relative; pipette ~±0.02–0.1 %; burette
  ~±0.05–0.1 % `(unverified)`.
- **Detection limits:** minimum pipette size ~0.5–1 mL for reasonable
  accuracy; smaller volumes need micropipettes.
- **Uncertainty sources:** meniscus reading (parallax, ±0.02 mL typical),
  temperature deviation, drainage time variation, glassware tolerance,
  contamination on walls.
- **Maintenance:** inspect for chips/cracks; clean with appropriate
  solvent; store in dust-free environment; periodic recalibration.
- **Safety considerations:** glass breakage hazard; use of corrosive
  liquids requires appropriate PPE; pipette fillers prevent mouth
  pipetting (safety requirement).
- **Applications:** all solution preparation, titrations, standard
  preparation, volumetric analysis.
- **Limitations:** requires careful technique; temperature must be
  controlled; viscous or volatile liquids need special handling;
  Class B glassware less accurate than Class A.

### INST-000004 — Micropipettes

- **Category:** volume measurement (small volumes)
- **Principle:** air-displacement pipette — piston creates vacuum/pressure
  to aspirate and dispense precise volume; positive-displacement for
  viscous samples; electronic pipettes for reproducibility.
- **Components:** pipette body, tip cone, piston, display, calibration
  weights, tips (filter tips for sterile/trace work), stands.
- **Measurement capability:** volume range 0.1 µL–10 mL depending on
  model; accuracy ~±0.5–1 %; precision ~±0.2–0.5 % `(unverified)`;
  single-channel, multi-channel (8/12), electronic, repeat pipettes.
- **Operating variables:** temperature (15–25 °C), humidity (40–70 % RH),
  tip quality, sample viscosity, pipetting technique (pre-wetting,
  consistent speed).
- **Calibration:** gravimetric calibration with distilled water;
  ISO 8655 or manufacturer procedure; calibration frequency per
  manufacturer (monthly/quarterly); adjustment if out of tolerance.
- **Accuracy / precision / resolution:** resolution = smallest volume
  increment (e.g., 0.01 µL for P20); accuracy depends on calibration.
- **Detection limits:** minimum reliable volume ~0.1–0.5 µL depending
  on model; smaller volumes require specialised pipettes.
- **Uncertainty sources:** tip variation, temperature/humidity effects,
  user technique, sample viscosity, pipette wear, calibration drift.
- **Maintenance:** regular calibration check; clean exterior; store
  upright; replace worn piston seals; use compatible tips only.
- **Safety considerations:** biological samples require filter tips;
  corrosive samples need appropriate pipette material; avoid mouth
  pipetting always.
- **Applications:** molecular biology, biochemistry, clinical
  diagnostics, analytical chemistry sample preparation, PCR setup.
- **Limitations:** not suitable for volatile or very viscous samples
  (use positive-displacement); requires good technique for accuracy;
  tip quality affects reproducibility.

### INST-000005 — pH Meter

- **Category:** electrochemical measurement
- **Principle:** glass electrode potential vs reference electrode
  follows Nernst equation; pH = (E_sample − E_ref)/slope + offset;
  modern meters perform automatic calibration with standard buffers.
- **Components:** glass pH electrode, reference electrode (combined
  or separate), meter body, buffer solutions (pH 4, 7, 10 typical),
  temperature probe, stirrer, beakers.
- **Measurement capability:** pH range 0–14; resolution 0.001–0.01 pH;
  accuracy ~±0.02–0.05 pH units `(unverified)`; temperature range
  0–100 °C depending on electrode.
- **Operating variables:** temperature (auto-compensation), electrode
  slope (59.16 mV/pH at 25 °C), buffer pH selection (bracketing sample),
  stirring rate, sample conductivity.
- **Calibration:** two-point calibration with standard buffers
  (pH 4 and 7 for acidic samples; pH 7 and 10 for basic samples);
  three-point for wide range; calibration frequency daily or per
  manufacturer.
- **Accuracy / precision / resolution:** resolution 0.001 pH typical;
  accuracy ~±0.02–0.05 pH units; precision ~±0.01 pH `(unverified)`.
- **Detection limits:** practical pH range 0–14; extreme pH (>13 or <1)
  requires special electrodes; very dilute/low-ionic-strength samples
  problematic.
- **Uncertainty sources:** electrode slope deviation, junction potential,
  temperature effects, buffer uncertainty, sample matrix effects,
  electrode ageing, CO₂ absorption in unbuffered samples.
- **Maintenance:** store electrode in storage solution (3 M KCl or
  manufacturer solution); rinse between samples; check slope daily;
  replace electrode when slope <95 % or response slow.
- **Safety considerations:** glass electrode breakage hazard; reference
  electrode contains KCl (irritant); buffer solutions may be corrosive.
- **Applications:** water quality, food/beverage, pharmaceutical QC,
  environmental monitoring, chemical manufacturing, teaching labs.
- **Limitations:** measures activity not concentration; high-ionic-
  strength samples may affect junction potential; very dilute samples
  slow/drift; electrode requires maintenance.

### INST-000006 — Conductivity Meter

- **Category:** electrochemical measurement
- **Principle:** measure electrical conductivity of solution using
  alternating current between two electrodes; conductivity κ =
  Λ·c (molar conductivity × concentration); temperature compensation
  required (κ increases ~2 %/°C).
- **Components:** conductivity cell (2 or 4 electrode), meter, standard
  solutions (e.g., 1413 µS/cm KCl), temperature probe, beakers.
- **Measurement capability:** conductivity range 0.01 µS/cm to 200 mS/cm
  typical; resolution 0.01 µS/cm; accuracy ~±1 % of reading
  `(unverified)`; cell constant 0.1–10 cm⁻¹.
- **Operating variables:** temperature (compensated to 25 °C reference),
  cell constant (geometry), frequency (AC to avoid polarization), sample
  ionic strength.
- **Calibration:** standard KCl solutions of known conductivity;
  cell constant determination; calibration frequency per manufacturer.
- **Accuracy / precision / resolution:** resolution 0.01 µS/cm typical;
  accuracy ~±1 %; precision ~±0.5 % `(unverified)`.
- **Detection limits:** ultra-pure water ~0.055 µS/cm at 25 °C;
  practical detection ~0.01 µS/cm for high-purity measurements.
- **Uncertainty sources:** temperature effects, cell constant drift,
  electrode fouling, sample temperature gradients, dissolved CO₂ in
  pure water.
- **Maintenance:** clean cell electrodes; store in clean dry state;
  periodic recalibration; check cell constant regularly.
- **Safety considerations:** electrical safety; samples may be
  corrosive; cell contains electrodes that can be damaged by
  scratching.
- **Applications:** water purity (ultrapure water monitoring),
  wastewater treatment, chemical concentration monitoring, TDS
  measurement, environmental monitoring.
- **Limitations:** measures total ionic content, not specific ions;
  temperature compensation critical; high-conductivity samples may
  require different cell constant.

### INST-000007 — Refractometer

- **Category:** optical measurement
- **Principle:** measure refractive index of sample; refractive index
  relates to concentration/dissolved solids for many solutions;
  Abbe refractometer uses critical angle method.
- **Components:** refractometer body, prism, light source, scale or
  digital readout, temperature control (Peltier or water jacket),
  sample applicator.
- **Measurement capability:** refractive index range 1.3000–1.7000
  typical; resolution 0.0001–0.00001 nD `(unverified)`; accuracy
  ~±0.0001 nD.
- **Operating variables:** temperature (calibrated at 20 °C typically),
  prism cleanliness, sample application technique, light source.
- **Calibration:** distilled water (nD = 1.33299 at 20 °C) or certified
  refractive index standard; calibration frequency per manufacturer.
- **Accuracy / precision / resolution:** resolution 0.0001 nD typical;
  accuracy ~±0.0001 nD; precision ~±0.00002 nD `(unverified)`.
- **Detection limits:** refractive index difference detectable ~0.0001
  nD; concentration measurement depends on calibration curve.
- **Uncertainty sources:** temperature effects (~0.0001 nD/°C for water —
  approximate), prism contamination, sample application errors,
  calibration drift.
- **Maintenance:** clean prism after each use; store dry; periodic
  recalibration; check light source.
- **Safety considerations:** glass prism breakage hazard; some
  samples may be corrosive; light source may be bright.
- **Applications:** sugar concentration (syrups, juices), ethanol
  content, polymer concentration, pharmaceutical solutions,
  petroleum products.
- **Limitations:** requires optically clear sample; temperature
  control critical; concentration relationship must be established
  by calibration.

### INST-000008 — Melting Point Apparatus

- **Category:** thermal measurement
- **Principle:** determine melting point by observing phase transition
  as sample is heated at controlled rate; melting point indicates
  purity (sharp melting = pure; depressed/wide = impure).
- **Components:** heating block or oil bath, thermometer or thermocouple,
  sample capillary tubes, magnifier/loupe, optional automated systems
  with camera and software.
- **Measurement capability:** temperature range room temperature to
  ~400 °C typical; resolution 0.1–1 °C `(unverified)`; accuracy
  ~±1–2 °C.
- **Operating variables:** heating rate (1–2 °C/min typical for
  accuracy), sample amount (~1–2 mm column in capillary), atmosphere
  (air or inert gas).
- **Calibration:** certified melting point standards (e.g., benzoic
  acid 122.3 °C, caffeine 236 °C); calibration frequency per
  manufacturer.
- **Accuracy / precision / resolution:** resolution 0.1 °C typical;
  accuracy ~±1–2 °C; precision ~±1 °C `(unverified)`.
- **Detection limits:** detects melting point depression ~0.5–1 °C
  for impurities; cannot quantify below ~1 % impurity typically.
- **Uncertainty sources:** heating rate effects, thermometer
  calibration, sample packing, observation subjectivity, atmospheric
  effects.
- **Maintenance:** clean heating block; check thermometer
  calibration; replace worn capillaries; oil bath maintenance if
  applicable.
- **Safety considerations:** high temperatures; hot oil burn hazard;
  capillary glass breakage; some samples decompose or release toxic
  vapours — use fume extraction.
- **Applications:** purity check, polymorph identification,
  pharmaceutical QC, organic compound identification, teaching labs.
- **Limitations:** subjective observation; requires crystalline
  sample; decomposing samples problematic; not quantitative for
  complex mixtures.
