---
title: "Instrumentation Archive — Mass Spectrometry, NMR, X-Ray, and Microscopy (Part 3)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/10_INSTRUMENTATION/instruments_ms_nmr_xray_microscopes.md
document_type: document
last_reviewed: 2026-11-24
---
# Instrumentation Archive — Mass Spectrometry, NMR, X-Ray, and Microscopy (Part 3)
- Archive ID: INST-
- Authoring agent: Z
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: mass spectrometers, NMR spectrometers, X-ray diffractometers,
  optical/electron/fluorescence microscopes
- Companion files: `instruments_balance_volumetric_ph.md`,
  `instruments_spectrometers_chromatographs.md`,
  `instruments_electrochem_thermal_vacuum.md`,
  `instruments_automation_lims.md`
- These instruments span very different capital cost and complexity
  ranges. Specifications are typical educational estimates marked
  `(unverified)`.

<!-- APPEND -->

### INST-000019 — Mass Spectrometer (General)

- **Category:** spectrometry / analytical
- **Principle:** ionise analyte, separate ions by mass-to-charge ratio
  (m/z) using analyser (quadrupole, ion trap, TOF, Orbitrap, FT-ICR),
  detect ions; mass spectrum provides molecular weight, formula,
  structure information.
- **Components:** ion source (EI, ESI, APCI, MALDI), mass analyser,
  detector (electron multiplier, MCP, or image current), vacuum
  system (roughing + turbomolecular pumps), data system.
- **Measurement capability:** mass range ~10–4000 m/z typical
  (higher for specialised instruments); mass resolution 0.5–100000
  depending on analyser type; mass accuracy ~1–5 ppm for high-res
  instruments `(unverified)`.
- **Operating variables:** ionisation mode, capillary voltage/temperature
  (ESI), cone voltage, collision energy (MS/MS), scan range, resolution.
- **Calibration:** tune/calibration standard (PFTBA for EI, reserpine or
  leucine-enkephalin for ESI — compound choice per instrument);
  mass accuracy check; sensitivity check.
- **Accuracy / precision / resolution:** mass accuracy ~1–5 ppm
  (high-res); resolution unit mass to >100000 `(unverified)`;
  intensity precision ~±10–20 %.
- **Detection limits:** attomole–femtomole levels possible with
  sensitive instruments and good ionisation `(unverified)`.
- **Uncertainty sources:** ion suppression/enhancement (matrix
  effects), mass calibration drift, ion statistics (low ion counts),
  isotope abundance variation, chromatographic coelution of isobars.
- **Maintenance:** clean ion source regularly, replace consumables
  (capillaries, needles), check vacuum levels, tune instrument
  daily/weekly, service annually.
- **Safety considerations:** high voltage (kV range), vacuum system
  hazards, toxic/volatile samples, laser safety for MALDI, compressed
  gases for some interfaces.
- **Applications:** molecular weight determination, structure
  elucidation, proteomics, metabolomics, environmental contaminants,
  pharmaceutical analysis, forensic toxicology.
- **Limitations:** requires ionisable/volatile analyte; matrix
  effects significant; cannot distinguish isomers without MS/MS;
  high cost and maintenance.

### INST-000020 — Quadrupole Mass Spectrometer (Single/Triple)

- **Category:** mass spectrometry (analyser type)
- **Principle:** four parallel rods with RF+DC voltages create
  stability region; only ions of specific m/z pass through;
  scanning voltages produces mass spectrum; triple quadrupole
  (QqQ) allows MS/MS via collision cell.
- **Components:** ion source, three quadrupole assemblies (for QqQ),
  collision cell (q2), detector, vacuum system, electronics for
  RF/DC control.
- **Measurement capability:** mass range ~10–2000 m/z typical;
  unit resolution (0.7 Da FWHM typical); scan speed fast (ms);
  duty cycle good for quantitation `(unverified)`.
- **Operating variables:** cone/capillary voltage, collision energy,
  dwell time, scan range, resolution setting.
- **Calibration:** tune with standard (e.g., reserpine for ESI);
  mass calibration check; sensitivity optimisation.
- **Accuracy / precision / resolution:** unit mass resolution;
  mass accuracy ~0.1–0.2 Da; intensity precision ~±10 %
  `(unverified)`.
- **Detection limits:** low pg–ng/mL for LC-MS/MS with MRM
  `(unverified)`.
- **Uncertainty sources:** ion statistics, matrix effects,
  chromatographic reproducibility, collision energy optimisation.
- **Maintenance:** clean ion source, replace consumables, check
  vacuum, tune regularly.
- **Safety considerations:** same as general MS; high voltage;
  vacuum; toxic samples.
- **Applications:** routine quantitative analysis (LC-MS/MS),
  environmental monitoring, pharmaceutical QC, clinical assays,
  pesticide residues.
- **Limitations:** unit resolution only; cannot resolve isobars;
  MS/MS requires precursor selection; duty cycle limits sensitivity
  for full-scan work.

### INST-000021 — Time-of-Flight Mass Spectrometer (TOF)

- **Category:** mass spectrometry (analyser type)
- **Principle:** ions accelerated through known voltage; flight
  time through drift tube ∝ √(m/z); high resolution and fast
  acquisition; MALDI-TOF common for proteins/peptides.
- **Components:** ion source (often MALDI laser or ESI), flight tube,
  reflector (for higher resolution), detector (MCP), high-voltage
  supplies, vacuum system.
- **Measurement capability:** mass range ~100–100000+ m/z typical
  (MALDI-TOF); resolution 10000–50000 FWHM typical; mass accuracy
  ~5–20 ppm `(unverified)`; acquisition speed very fast (kHz).
- **Operating variables:** acceleration voltage, reflectron voltage,
  laser energy (MALDI), detector gain.
- **Calibration:** internal calibration with known peptide/standard
  mix; external calibration; mass accuracy verification.
- **Accuracy / precision / resolution:** resolution up to ~50000
  FWHM; mass accuracy ~5–20 ppm `(unverified)`.
- **Detection limits:** femtomole–picomole for MALDI-TOF
  `(unverified)`.
- **Uncertainty sources:** mass calibration drift, laser shot-to-shot
  variability, detector saturation, metastable decay.
- **Maintenance:** clean source, check vacuum, calibrate regularly,
  replace laser if applicable.
- **Safety considerations:** high voltage, vacuum, laser hazard
  (MALDI Class 4), toxic matrix compounds.
- **Applications:** protein/peptide mass fingerprinting, polymer
  analysis, imaging mass spectrometry, metabolomics, forensic
  analysis.
- **Limitations:** mass accuracy lower than Orbitrap/FT-ICR;
  resolution decreases at high mass; MALDI requires matrix
  optimisation.

### INST-000022 — Orbitrap Mass Spectrometer

- **Category:** mass spectrometry (analyser type)
- **Principle:** ions orbit a central electrode in electrostatic
  field; image current detected as ions oscillate; frequency ∝
  √(z/m); Fourier transform gives high-resolution mass spectrum;
  often coupled with quadrupole or linear ion trap front-end.
- **Components:** ion source, front-end (quadrupole/ion trap),
  C-trap (captures and injects ions), Orbitrap mass analyser,
  detector, vacuum system.
- **Measurement capability:** mass range ~50–4000 m/z typical;
  resolution 140000–500000 FWHM at m/z 200 `(unverified)`; mass
  accuracy ~1–3 ppm; MS^n capability with ion trap.
- **Operating variables:** resolution setting, AGC target (ion
  accumulation), maximum injection time, scan mode (full MS,
  MS/MS, MS^n).
- **Calibration:** calibration standard (e.g., caffeine, MRFA, or
  manufacturer mix); mass accuracy check; resolution verification.
- **Accuracy / precision / resolution:** resolution up to ~500000;
  mass accuracy ~1–3 ppm; intensity precision ~±20 % for low
  abundance ions `(unverified)`.
- **Detection limits:** low pg/mL for LC-MS/MS; attomole levels
  possible with good ionisation `(unverified)`.
- **Uncertainty sources:** mass calibration drift, space-charge
  effects at high ion populations, chromatographic reproducibility,
  ion statistics.
- **Maintenance:** clean ion source, check vacuum, calibrate
  regularly, service annually.
- **Safety considerations:** high voltage, vacuum, toxic samples.
- **Applications:** proteomics, metabolomics, lipidomics, natural
  product characterisation, environmental analysis, pharmaceutical
  impurities.
- **Limitations:** high cost; requires skilled operator; space-charge
  limits dynamic range; maintenance complex.

### INST-000023 — Nuclear Magnetic Resonance (NMR) Spectrometer

- **Category:** magnetic resonance spectroscopy
- **Principle:** nuclei with spin in magnetic field absorb RF energy
  at Larmor frequency; chemical shift (ppm) reflects electronic
  environment; coupling constants reveal connectivity; FT-NMR uses
  pulse-acquire-Fourier transform.
- **Components:** superconducting magnet (1.2–23.5 T typical),
  RF probe (solution or solid-state), console (transmitter, receiver,
  gradients), shim system, temperature control, autosampler.
- **Measurement capability:** frequency range depends on field
  (¹H at 400–1000 MHz typical); resolution ~0.5–1 Hz line width;
  sensitivity depends on field and probe `(unverified)`; nuclei
  ¹H, ¹³C, ¹⁵N, ¹⁹F, ³¹P, ²H common.
- **Operating variables:** magnetic field strength, probe type
  (solution/solid-state/cryoprobe), temperature, pulse sequence,
  number of scans, relaxation delay.
- **Calibration:** ¹H/¹³C chemical shift referencing (TMS or solvent
  residual); shimming; 90° pulse calibration; line shape check
  (chloroform or water).
- **Accuracy / precision / resolution:** chemical shift accuracy
  ~±0.01 ppm; line width ~0.5–1 Hz; sensitivity depends on field
  and sample concentration `(unverified)`.
- **Detection limits:** ~µg–mg depending on nucleus and field;
  ¹H most sensitive, ¹³C requires more sample or longer acquisition.
- **Uncertainty sources:** temperature effects, shimming quality,
  relaxation effects, integration errors, solvent impurities.
- **Maintenance:** cryogen refill (liquid He/N₂), check shims,
  probe care, annual service.
- **Safety considerations:** strong magnetic field — keep away
  from pacemakers/metal objects; cryogen hazards (liquid He/N₂);
  high voltage in console.
- **Applications:** structure elucidation, purity assay, kinetics,
  metabolomics, quality control, solid-state materials characterisation.
- **Limitations:** requires soluble/concentrated sample; large
  molecules give broad overlapped signals; paramagnetic/metal
  samples problematic; expensive and requires expertise.

### INST-000024 — X-Ray Diffractometer (XRD)

- **Category:** diffraction / crystallography
- **Principle:** X-rays scatter from periodic atomic planes;
  constructive interference at Bragg angles 2θ satisfies
  nλ = 2d·sinθ; powder diffraction gives fingerprint pattern;
  single-crystal gives full structure.
- **Components:** X-ray source (Cu or Mo Kα typical), goniometer
  (θ–2θ or κ geometry), detector (scintillation, position-sensitive,
  or area detector), sample stage, collimators, beam stop.
- **Measurement capability:** 2θ range ~5–90° typical; angular
  resolution ~0.01–0.02° 2θ; d-spacing resolution ~0.001 Å;
  detection of crystalline phases down to ~1–5 % `(unverified)`.
- **Operating variables:** X-ray wavelength (Cu Kα 1.5418 Å or Mo
  Kα 0.7107 Å), scan range, step size, count time, sample
  preparation (powder, capillary, thin film).
- **Calibration:** NIST SRM 640 silicon or LaB₆ for line position;
  intensity check; background subtraction.
- **Accuracy / precision / resolution:** 2θ accuracy ±0.01–0.02°;
  d-spacing accuracy ~0.001 Å; intensity precision ~±5 %
  `(unverified)`.
- **Detection limits:** ~1–5 % crystalline phase in mixture;
  amorphous content quantitation less reliable `(unverified)`.
- **Uncertainty sources:** sample displacement, specimen transparency,
  preferred orientation, peak overlap, background subtraction,
  instrument zero shift.
- **Maintenance:** check X-ray tube, clean optics, service annually;
  radiation safety survey.
- **Safety considerations:** ionising radiation — interlocked
  enclosure; never operate with interlocks bypassed; X-ray tube
  high voltage; sample may be radioactive (check before analysis).
- **Applications:** phase identification, polymorph screening,
  crystallinity quantitation, lattice parameter determination,
  thin-film analysis, mineral identification.
- **Limitations:** requires crystalline sample; amorphous materials
  give broad humps; preferred orientation affects intensity; cannot
  identify amorphous phases without additional methods.

### INST-000025 — Optical Microscope

- **Category:** microscopy
- **Principle:** visible light through lenses; magnification and
  resolution limited by diffraction (~200 nm lateral with high-NA
  objective); brightfield, darkfield, phase contrast, DIC modes.
- **Components:** light source (LED or halogen), condenser, objective
  lenses (4×–100× oil immersion), eyepieces or camera, stage with
  mechanical movement, optional fluorescence attachment.
- **Measurement capability:** magnification 40×–1000× typical;
  resolution ~200 nm (Abbe limit); depth of field depends on NA;
  field of view depends on objective `(unverified)`.
- **Operating variables:** objective magnification, illumination
  mode, condenser aperture, focus, immersion oil (for high-NA).
- **Calibration:** stage micrometer for magnification check;
  resolution test with known standard.
- **Accuracy / precision / resolution:** magnification accuracy
  ~±5 %; resolution ~200 nm; depth measurement ~µm with
  calibrated focus `(unverified)`.
- **Detection limits:** smallest resolvable feature ~200 nm
  (diffraction limit).
- **Uncertainty sources:** optical aberrations, sample preparation,
  focus reproducibility, measurement software accuracy.
- **Maintenance:** clean lenses regularly, check illumination,
  calibrate stage, service annually.
- **Safety considerations:** bright light sources; immersion oil
  cleanup; biological samples require biosafety precautions.
- **Applications:** general microscopy, cell biology, materials
  science, quality control, teaching, histology.
- **Limitations:** resolution limited by diffraction; requires
  transparent/thin samples for transmission; depth limited by focal
  plane thickness.

### INST-000026 — Fluorescence Microscope

- **Category:** microscopy (fluorescence)
- **Principle:** excite fluorophores with specific wavelength; emit
  at longer wavelength; filter sets separate excitation and
  emission; epi-illumination typical.
- **Components:** excitation light source (LED, mercury arc, or
  laser), excitation filter, dichroic mirror, emission filter,
  objective, camera or eyepieces, optional confocal or multiphoton
  upgrade.
- **Measurement capability:** excitation/emission wavelengths
  depend on fluorophore; resolution ~200 nm typical; sensitivity
  down to single molecules under optimised conditions
  `(unverified)`.
- **Operating variables:** excitation wavelength, emission filter,
  exposure time, gain, objective NA, temperature (for live imaging).
- **Calibration:** fluorescent microsphere standards for resolution;
  intensity calibration with certified standard; wavelength check
  with mercury/argon lamp lines.
- **Accuracy / precision / resolution:** resolution ~200 nm typical;
  intensity measurement ~±10–20 % without careful calibration
  `(unverified)`.
- **Detection limits:** single-molecule detection possible with
  high-NA objective and sensitive camera `(unverified)`.
- **Uncertainty sources:** photobleaching, focus drift, background
  autofluorescence, camera noise, sample movement.
- **Maintenance:** clean filters and objectives, check light source
  output, calibrate camera, service annually.
- **Safety considerations:** UV/blue light hazard; mercury lamp
  contains toxic mercury; laser safety if laser-equipped; biological
  sample precautions.
- **Applications:** cell biology, immunofluorescence, confocal
  microscopy, FRET, live-cell imaging, forensic evidence.
- **Limitations:** requires fluorescent label or intrinsic
  fluorescence; photobleaching; background autofluorescence;
  resolution limited by diffraction.

### INST-000027 — Scanning Electron Microscope (SEM)

- **Category:** microscopy (electron)
- **Principle:** focused electron beam scans sample surface; secondary
  electrons (SE) image topography; backscattered electrons (BSE)
  show composition contrast; X-rays from electron–sample
  interaction give elemental analysis (EDS).
- **Components:** electron gun (field emission or tungsten),
  electromagnetic lenses, scan coils, detectors (SE, BSE, EDS),
  vacuum system, specimen stage, computer interface.
- **Measurement capability:** resolution ~1–10 nm typical (depends
  on beam energy and sample); magnification 10×–100000×; depth of
  field large; EDS elemental detection ~0.1–1 wt% `(unverified)`.
- **Operating variables:** accelerating voltage (1–30 kV typical),
  beam current, working distance, detector selection, vacuum level,
  sample coating (Au/Pt/C for non-conductive).
- **Calibration:** magnification calibration with standard grid;
  EDS energy calibration with known standard; resolution check.
- **Accuracy / precision / resolution:** resolution ~1–10 nm; EDS
  accuracy ~±5–10 % relative for major elements `(unverified)`.
- **Detection limits:** EDS ~0.1–1 wt% elemental; trace elements
  need WDS or longer acquisition `(unverified)`.
- **Uncertainty sources:** charging (non-conductive samples), beam
  damage, EDS spectral overlap, sample preparation artifacts,
  vacuum effects.
- **Maintenance:** filament/emitter replacement, vacuum system
  maintenance, detector service, annual calibration.
- **Safety considerations:** high voltage (kV), vacuum system,
  X-ray emission during operation, sample preparation chemicals.
- **Applications:** materials science, metallurgy, geology, biology
  (with care), failure analysis, quality control.
- **Limitations:** requires vacuum (cannot image wet/volatile
  samples); non-conductive samples need coating; beam damage
  possible; resolution lower than TEM.

### INST-000028 — Transmission Electron Microscope (TEM)

- **Category:** microscopy (electron)
- **Principle:** electron beam transmitted through ultra-thin
  sample (~100 nm); image formed by transmitted electrons;
  resolution limited by electron wavelength (~pm) and lens
  aberrations; can achieve atomic resolution.
- **Components:** electron gun (field emission), condenser lenses,
  objective lens, projector lens, detectors (CCD, direct electron
  detector), specimen holder, vacuum system, optional STEM/EDS.
- **Measurement capability:** resolution ~0.05–0.2 nm typical
  (atomic resolution possible); magnification up to millions;
  electron energy 80–300 kV typical `(unverified)`.
- **Operating variables:** accelerating voltage, beam current,
  condenser aperture, objective aperture, specimen tilt, vacuum.
- **Calibration:** resolution check with known standard (e.g.,
  gold nanoparticles or silicon); magnification calibration;
  EDS energy calibration if equipped.
- **Accuracy / precision / resolution:** resolution ~0.05–0.2 nm;
  magnification accuracy ~±5 %; EDS similar to SEM `(unverified)`.
- **Detection limits:** single atoms visible in high-resolution
  TEM; EDS ~0.1–1 wt% `(unverified)`.
- **Uncertainty sources:** sample thickness, beam damage,
  lens aberrations, specimen preparation artifacts, charging.
- **Maintenance:** vacuum system, filament/emitter replacement,
  detector service, annual calibration.
- **Safety considerations:** high voltage (kV–MV range), vacuum,
  X-ray emission, ionising radiation during operation.
- **Applications:** materials science, nanotechnology, biology
  (cryo-TEM), semiconductor analysis, catalysis.
- **Limitations:** requires ultra-thin sample preparation;
  beam damage for beam-sensitive materials; expensive and complex;
  requires expert operator.






