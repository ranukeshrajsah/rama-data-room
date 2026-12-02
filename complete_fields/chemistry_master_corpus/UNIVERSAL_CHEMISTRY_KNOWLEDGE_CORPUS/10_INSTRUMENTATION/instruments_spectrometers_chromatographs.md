---
title: "Instrumentation Archive — Spectrometers and Chromatographs (Part 2)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/10_INSTRUMENTATION/instruments_spectrometers_chromatographs.md
document_type: document
last_reviewed: 2026-11-24
---
# Instrumentation Archive — Spectrometers and Chromatographs (Part 2)
- Archive ID: INST-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: UV–Vis, IR, Raman, fluorescence spectrometers; GC, HPLC/UPLC,
  and related detectors; TLC densitometers
- Companion files: `instruments_balance_volumetric_ph.md`,
  `instruments_ms_nmr_xray_microscopes.md`,
  `instruments_electrochem_thermal_vacuum.md`,
  `instruments_automation_lims.md`
- Vendor specifications vary; typical values are educational estimates
  marked `(unverified)`.

<!-- APPEND -->

### INST-000009 — UV–Vis Spectrophotometer

- **Category:** optical spectroscopy
- **Principle:** measure absorbance/transmittance of light through sample
  vs wavelength; Beer–Lambert law A = εbc relates absorbance to
  concentration; double-beam design compensates for source/detector drift.
- **Components:** light source (deuterium for UV, tungsten-halogen for
  visible), monochromator (grating or prism), sample compartment,
  detector (photomultiplier or photodiode), computer interface.
- **Measurement capability:** wavelength range ~190–1100 nm typical;
  spectral bandwidth 0.5–4 nm; photometric range ~0–3 A; scan speed
  variable; wavelength accuracy ±0.3–1 nm `(unverified)`.
- **Operating variables:** wavelength, bandwidth, scan speed, cuvette
  path length, temperature, sample concentration (keep A <1.5 for
  linearity).
- **Calibration:** wavelength check with holmium oxide or didymium
  filter; photometric check with neutral density filters or K₂Cr₂O₇
  solution; stray light check.
- **Accuracy / precision / resolution:** wavelength accuracy ±0.3–1 nm;
  photometric accuracy ±0.003–0.01 A; resolution depends on bandwidth
  `(unverified)`.
- **Detection limits:** ~0.001 A absorbance; concentration detection
  depends on ε (molar absorptivity) and path length.
- **Uncertainty sources:** wavelength accuracy, photometric linearity,
  stray light at high A, cuvette variability, temperature effects on ε,
  sample matrix effects.
- **Maintenance:** replace lamps per schedule (deuterium ~2000 h
  typical `(unverified)`), clean optics, check wavelength calibration
  monthly, purge far-UV with N₂ if needed.
- **Safety considerations:** UV light hazard — never look at beam;
  deuterium lamp contains gas under pressure; electrical safety.
- **Applications:** quantitative assay, kinetics, enzyme assays, water
  quality, pharmaceutical QC, teaching labs.
- **Limitations:** requires chromophore; insensitive for weakly
  absorbing species; matrix interference; cannot identify unknowns
  without standards.

### INST-000010 — FTIR Spectrometer

- **Category:** vibrational spectroscopy
- **Principle:** Fourier-transform infrared — interferometer modulates
  broadband IR source; Fourier transform of interferogram gives
  spectrum; multiplex (Fellgett) and throughput (Jacquinot)
  advantages over dispersive instruments.
- **Components:** IR source (globar), interferometer (Michelson with
  moving mirror), beamsplitter (KBr, CaF₂, or diamond), detector
  (DTGS, MCT, or InSb), sample compartment, ATR accessory, purge
  system.
- **Measurement capability:** wavenumber range 4000–400 cm⁻¹ typical
  (far-IR to ~50 cm⁻¹ with special optics); resolution 0.5–4 cm⁻¹;
  S/N ratio high due to multiplex advantage; scan time seconds to
  minutes `(unverified)`.
- **Operating variables:** resolution, scan number (averaging),
  apodisation function, purge gas (dry air/N₂), ATR contact pressure.
- **Calibration:** polystyrene film for wavenumber calibration;
  100 % line check with background; detector response check.
- **Accuracy / precision / resolution:** wavenumber accuracy ±0.01 cm⁻¹
  typical; resolution down to 0.5 cm⁻¹; S/N depends on scans
  `(unverified)`.
- **Detection limits:** qualitative ID very sensitive; quantitative
  ~5–10 % relative typical `(unverified)`.
- **Uncertainty sources:** atmospheric water/CO₂ interference, KBr
  hygroscopicity, ATR contact variability, particle size effects,
  detector nonlinearity at high absorbance.
- **Maintenance:** purge optics regularly, replace desiccant,
  clean ATR crystal, check interferometer alignment, service
  annually.
- **Safety considerations:** IR radiation hazard (invisible — do not
  look at beam); KBr pellet preparation involves pressure; some
  samples may release toxic vapours when heated.
- **Applications:** polymer ID, organic functional-group analysis,
  coating QC, forensic evidence, reaction monitoring, pharmaceutical
  polymorph ID.
- **Limitations:** water strongly absorbs; KBr hygroscopic; overlapping
  bands in mixtures; cannot detect homonuclear bonds.

### INST-000011 — Raman Spectrometer

- **Category:** vibrational spectroscopy
- **Principle:** inelastic scattering of monochromatic laser light;
  scattered photons shift by vibrational quanta; selection rule:
  polarizability change — complementary to IR.
- **Components:** laser source (532, 633, 785, or 1064 nm typical),
  microscope objective or sampling optics, notch/edge filter,
  spectrograph (grating), CCD detector, confocal optics for imaging.
- **Measurement capability:** Raman shift range ~50–4000 cm⁻¹ typical;
  spectral resolution 1–10 cm⁻¹; spatial resolution ~0.5–1 µm with
  microscope; acquisition time seconds to minutes `(unverified)`.
- **Operating variables:** laser wavelength, laser power (mW),
  acquisition time, grating, confocal aperture, temperature.
- **Calibration:** silicon wafer standard (520.7 cm⁻¹); neon/argon
  lamp for wavelength calibration; laser power measurement.
- **Accuracy / precision / resolution:** wavenumber accuracy ±1 cm⁻¹
  typical; resolution depends on grating; S/N depends on acquisition
  time and laser power `(unverified)`.
- **Detection limits:** trace detection possible with SERS; routine
  ~0.1–1 % `(unverified)`.
- **Uncertainty sources:** fluorescence interference, laser heating,
  cosmic-ray spikes, SERS substrate variability, sample heterogeneity.
- **Maintenance:** clean optics, check laser alignment, replace
  filters as needed, service annually.
- **Safety considerations:** laser hazard — never look at beam;
  Class 3B/4 lasers require interlocked enclosure; samples may
  decompose under laser.
- **Applications:** aqueous/biological samples, polymorph ID, carbon
  materials, pigment/forensic ID, in-process monitoring, SERS
  sensing.
- **Limitations:** weak signal (low cross-section); fluorescence
  interference; sample heating; SERS enhancement non-uniform.

### INST-000012 — Fluorescence Spectrometer

- **Category:** optical spectroscopy (emission)
- **Principle:** measure emission spectrum after excitation at
  selected wavelength; monochromators for excitation and emission;
  sensitivity orders of magnitude higher than absorbance.
- **Components:** excitation source (xenon lamp or LED), excitation
  monochromator, sample compartment, emission monochromator,
  detector (PMT or CCD), optional lifetime module (TCSPC).
- **Measurement capability:** excitation range ~200–900 nm typical;
  emission range ~200–900 nm; spectral bandwidth 1–20 nm; sensitivity
  down to single-molecule level under optimised conditions
  `(unverified)`.
- **Operating variables:** excitation wavelength, emission wavelength,
  bandwidths, scan speed, temperature, cuvette type.
- **Calibration:** Raman scatter of water or solvent for wavelength
  check; intensity calibration with certified fluorescence standard
  (e.g., quinine sulfate); quantum yield standards.
- **Accuracy / precision / resolution:** wavelength accuracy ±1 nm
  typical; intensity accuracy ~±5–10 % without careful calibration
  `(unverified)`.
- **Detection limits:** very low — picomolar concentrations possible
  with strong fluorophores; depends on quantum yield and instrument.
- **Uncertainty sources:** photobleaching, quenching, inner-filter
  effect, temperature sensitivity, Raman/scatter background, lamp
  ageing.
- **Maintenance:** replace xenon lamp per schedule (~2000 h typical
  `(unverified)`), clean optics, check wavelength calibration
  monthly.
- **Safety considerations:** UV/visible light hazard; xenon lamp
  high pressure; electrical safety.
- **Applications:** bioassays, environmental monitoring, materials
  (OLEDs), protein folding, forensic fingerprints, flow cytometry.
- **Limitations:** requires fluorophore; matrix quenching; oxygen
  sensitivity; photobleaching limits repeated measurements.

### INST-000013 — Gas Chromatograph (GC)

- **Category:** chromatography
- **Principle:** separate volatile compounds by partitioning between
  carrier gas (mobile) and stationary phase (liquid film on capillary
  or packed support); detectors respond to mass flux.
- **Components:** injector (split/splitless), oven (programmable
  temperature), column (capillary or packed), detector (FID, TCD, ECD,
  NPD), data system, carrier gas supply.
- **Measurement capability:** temperature range ~ambient to 400 °C
  typical; column flow 0.5–10 mL/min; detector sensitivity depends on
  type (FID ~pg–ng; TCD ~µg; ECD ~fg for halogenated
  `(unverified)`); resolution depends on column and conditions.
- **Operating variables:** oven temperature programme, carrier gas
  type/flow, inlet temperature, detector temperature, injection mode
  (split/splitless), injection volume.
- **Calibration:** retention time and response calibration with
  standards; detector-specific calibration; column bleed check;
  retention-time lock with standard mix.
- **Accuracy / precision / resolution:** retention time precision
  ~±0.01–0.05 min typical; peak area precision ~±1–3 %; resolution
  depends on method `(unverified)`.
- **Detection limits:** FID ~1–10 pg for good respondants; TCD ~µg;
  ECD ~fg for halogenated `(unverified)`.
- **Uncertainty sources:** inlet discrimination, septum leak, column
  bleed, coelution, detector saturation, sample degradation, carrier
  gas purity.
- **Maintenance:** replace septum regularly, trim column inlet,
  replace liner, check for leaks, service annually.
- **Safety considerations:** hydrogen gas (FID flame) flammable;
  high temperatures; toxic samples may decompose; compressed gas
  cylinders require secure storage.
- **Applications:** solvents, fuels, environmental volatiles, food
  flavours, pharmaceutical impurities, forensic toxicology.
- **Limitations:** requires thermal volatility/derivatizability;
  non-volatile and thermally labile compounds excluded; limited
  identification without MS or standards.

### INST-000014 — High-Performance Liquid Chromatograph (HPLC/UPLC)

- **Category:** chromatography
- **Principle:** separate compounds by differential partitioning
  between pumped mobile phase and stationary phase in packed column;
  high pressure enables small particles and fast separations.
- **Components:** solvent reservoir(s), degasser, pump (binary or
  quaternary), autosampler, column oven, column, detector (UV, PDA,
  RI, ELSD, MS), data system.
- **Measurement capability:** pressure up to 400–1000 bar typical
  (UPLC higher); flow rate 0.1–5 mL/min; wavelength range depends on
  detector (UV 190–400 nm typical); resolution depends on column
  and method `(unverified)`.
- **Operating variables:** mobile phase composition (gradient or
  isocratic), flow rate, column temperature, injection volume,
  detector wavelength.
- **Calibration:** system suitability tests (retention time,
  resolution, plate count), calibration standards, column
  equilibration check, carryover test.
- **Accuracy / precision / resolution:** retention time precision
  ~±0.01–0.05 min; peak area precision ~±0.5–2 %; resolution depends
  on method `(unverified)`.
- **Detection limits:** UV ~ng–µg depending on ε; RI ~µg; ELSD ~ng;
  MS ~pg–ng `(unverified)`.
- **Uncertainty sources:** pump pulsation, column fouling, detector
  lamp ageing, temperature fluctuations, gradient dwell volume
  mismatch, injection volume error.
- **Maintenance:** replace guard column regularly, filter/degas
  mobile phase, flush column after use, replace seals per schedule,
  service annually.
- **Safety considerations:** high pressure — never open fittings
  under pressure; solvent flammability/toxicity; UV light hazard;
  proper waste disposal.
- **Applications:** pharmaceuticals, biopharma, food additives,
  environmental contaminants, forensic and clinical analysis.
- **Limitations:** requires UV/RI/MS-detectable or derivatisable
  analytes; complex matrices need sample prep; columns degrade.

### INST-000015 — HPLC Detectors (UV, PDA, RI, ELSD)

- **Category:** chromatography detector
- **Principle:** UV detector measures absorbance at single wavelength;
  PDA measures full spectrum 190–800 nm for peak purity/identification;
  RI measures refractive index change (universal but insensitive);
  ELSD evaporates mobile phase and measures scattered light from
  nonvolatile analyte particles.
- **Components:** flow cell (UV/PDA), light source (deuterium for UV,
  tungsten for visible), grating/monochromator or diode array,
  photodiode/PMT detector, RI cell (dual-cell differential),
  nebuliser/drift tube for ELSD.
- **Measurement capability:** UV wavelength range 190–400 nm typical;
  PDA 190–800 nm; RI detection ~µg/mL; ELSD ~ng/mL `(unverified)`.
- **Operating variables:** wavelength, bandwidth, reference wavelength
  (PDA), temperature control (RI especially), mobile phase composition
  (RI/ELSD sensitive to gradient).
- **Calibration:** wavelength check with holmium oxide; photometric
  check; RI zero with mobile phase; ELSD gain/neb pressure adjustment.
- **Accuracy / precision / resolution:** UV accuracy ±1 nm typical;
  photometric linearity 0.001–2 A; RI precision ~±0.5 % `(unverified)`.
- **Detection limits:** UV ~ng depending on ε; PDA similar; RI ~µg;
  ELSD ~ng `(unverified)`.
- **Uncertainty sources:** lamp ageing, flow cell contamination,
  temperature effects (RI), mobile phase composition changes, stray
  light.
- **Maintenance:** replace lamps per schedule, clean flow cell,
  check wavelength calibration, service annually.
- **Safety considerations:** UV light hazard; high pressure fittings;
  solvent toxicity; compressed gas for ELSD.
- **Applications:** all HPLC applications; PDA for peak purity;
  RI for sugars/lipids; ELSD for non-UV analytes.
- **Limitations:** UV requires chromophore; RI insensitive to small
  changes; ELSD destructive to sample; gradient elution problematic
  for RI.

### INST-000016 — TLC Densitometer / Plate Reader

- **Category:** planar chromatography detection
- **Principle:** scan developed TLC plate with densitometer; measure
  optical density or fluorescence of spots vs position; quantify spot
  intensity proportional to analyte amount.
- **Components:** scanning optics (light source, monochromator or
  filter), detector (photomultiplier or CCD), plate transport
  mechanism, software.
- **Measurement capability:** wavelength range depends on mode
  (UV 254/366 nm, visible); spatial resolution ~0.1–0.5 mm; detection
  ~ng–µg per spot depending on stain `(unverified)`.
- **Operating variables:** wavelength, slit width, scan speed, plate
  orientation.
- **Calibration:** spot of known amount scanned for calibration;
  plate-to-plate variability requires standards on each plate.
- **Accuracy / precision / resolution:** spot quantitation ~10–20 %
  relative typical `(unverified)`; used mainly for semi-quantitative
  work.
- **Detection limits:** depends on visualization method and compound;
  typically ng–µg range `(unverified)`.
- **Uncertainty sources:** spot shape variability, plate activity,
  scan position reproducibility, staining saturation.
- **Maintenance:** clean optics, check light source, calibrate
  regularly.
- **Safety considerations:** UV light hazard; plate handling.
- **Applications:** TLC quantitation, purity check, reaction
  monitoring, teaching labs.
- **Limitations:** lower precision than column chromatography;
  requires good plate quality; spot overlap problematic.

### INST-000017 — Preparative HPLC / Flash Chromatography System

- **Category:** chromatography (preparative scale)
- **Principle:** same separation principle as analytical HPLC but at
  larger scale for compound purification; flash chromatography uses
  lower pressure and larger particles for faster, lower-resolution
  separation.
- **Components:** larger pump, larger columns (10–100 mm i.d.),
  fraction collector, UV detector, larger injection loop or sample
  pump.
- **Measurement capability:** flow rates 5–100 mL/min typical;
  loading capacity grams to kilograms depending on column;
  resolution lower than analytical `(unverified)`.
- **Operating variables:** flow rate, column size, mobile phase,
  loading amount, fraction size.
- **Calibration:** same principles as analytical HPLC; fraction
  analysis by TLC/LC-MS to identify product fractions.
- **Accuracy / precision / resolution:** recovery typically 70–95 %
  depending on separation; purity by analytical methods
  `(unverified)`.
- **Detection limits:** not applicable — preparative scale.
- **Uncertainty sources:** sample loss during loading, fraction
  collection errors, solvent removal losses.
- **Maintenance:** column replacement when resolution degrades,
  pump seal replacement, fraction collector cleaning.
- **Safety considerations:** larger solvent volumes — flammability
  and toxicity; high pressure; proper waste disposal.
- **Applications:** compound purification in synthesis, natural
  product isolation, process development, pharmaceutical
  intermediates.
- **Limitations:** lower resolution than analytical; solvent
  consumption high; requires significant sample amount.

### INST-000018 — Ion Chromatograph

- **Category:** chromatography (ion exchange)
- **Principle:** separate ions by electrostatic interaction with
  charged stationary phase; suppressor reduces background
  conductivity for sensitive detection.
- **Components:** eluent reservoir(s), pump, injector, ion-exchange
  column, suppressor (electrochemical or chemical), conductivity
  detector, data system.
- **Measurement capability:** flow rates 0.2–2 mL/min typical;
  detection by conductivity (suppressed or unsuppressed);
  detection limits ~ppb–ppm for common ions `(unverified)`.
- **Operating variables:** eluent composition (carbonate/bicarbonate
  for anions; acid for cations), flow rate, suppressor current,
  column temperature.
- **Calibration:** multi-level calibration with ion standards;
  system suitability; suppressor efficiency check.
- **Accuracy / precision / resolution:** retention time precision
  ~±0.02 min; peak area precision ~±1–3 % `(unverified)`.
- **Detection limits:** ~1–10 ppb for common anions/cations with
  suppressed conductivity `(unverified)`.
- **Uncertainty sources:** matrix overloading, coelution, suppressor
  exhaustion, eluent purity, sample carryover.
- **Maintenance:** regenerate/replace suppressor per schedule,
  replace column when efficiency degrades, check eluent purity.
- **Safety considerations:** eluent may be corrosive; high pressure;
  suppressor contains ion-exchange resin.
- **Applications:** water anions/cations, environmental monitoring,
  food additive anions, clinical electrolytes.
- **Limitations:** aqueous samples only; organic solvents limited;
  high-salt matrices need dilution.
