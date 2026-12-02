---
title: "Protocol: X-Ray Fluorescence (XRF) and Electron Probe Microanalysis (EPMA)"
authoring_agent: AG-W2D
date: 2026-11-24
method: xrf_epma
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/05_xrf_epma.md
document_type: document
last_reviewed: 2026-11-24
---

# Protocol: X-Ray Fluorescence (XRF) and Electron Probe Microanalysis (EPMA)

## 1. Purpose

XRF and EPMA determine the elemental composition of geological materials. XRF is a bulk analysis technique suitable for rocks, soils, sediments, and ores; EPMA provides micron-scale chemical analysis of individual mineral grains and is used for mineral chemistry, thermobarometry, and trace element mapping. Together they characterize geochemical composition at different scales.

## 2. Physical/chemical principle

**XRF**: A sample is irradiated with primary X-rays, which excite inner-shell electrons in atoms. When outer-shell electrons fill the vacancies, characteristic secondary X-rays are emitted with energies specific to each element. The intensity of each line is proportional to element concentration. Wavelength-dispersive XRF (WD-XRF) uses crystals to separate wavelengths; energy-dispersive XRF (ED-XRF) uses semiconductor detectors.

**EPMA**: A focused electron beam (typically 1–20 µm diameter) excites atoms in a polished sample; emitted characteristic X-rays are measured by wavelength-dispersive spectrometers (WDS) or energy-dispersive spectrometers (EDS). EPMA provides quantitative analysis of elements from Be to U with detection limits of ~0.01–0.1 wt%.

## 3. Instrumentation

**XRF**:
- Wavelength-dispersive XRF (WD-XRF) or energy-dispersive XRF (ED-XRF)
- X-ray tube (Rh, W, or Cr anode)
- Sample changer for automated analysis
- Fusion equipment for pressed-pellet or fused-bead preparation
- Reference materials (e.g., NIST SRM, USGS BHVO-2, BCR-2)

**EPMA**:
- Electron microprobe with tungsten or LaB₆ filament
- Wavelength-dispersive spectrometers (typically 4–5) with analyzing crystals (LiF, PET, TAP, etc.)
- Energy-dispersive spectrometer (optional)
- Optical microscope and reflected-light imaging
- Standard reference materials (minerals and glasses)
- Sample preparation: saw, grinder, polishing equipment

## 4. Required materials

**XRF**: Rock/soil sample; grinding equipment; fusion flux (Li₂B₄O₇ or Li₂B₄O₇–Li₂CO₃); crucibles; pressed-pellet dies; reference standards; consumables.

**EPMA**: Rock sample; diamond saw; grinding/polishing equipment; carbon or gold coating equipment; epoxy; reference mineral standards; polishing cloths and abrasives.

## 5. Sampling procedure

**XRF**:
1. Collect representative sample (~50–500 g depending on heterogeneity).
2. Dry and crush to <75 µm (or fuse for major elements).
3. For trace elements, prepare pressed pellet at 20–30 tons pressure.
4. For major elements, prepare fused bead with flux (typically 1:10 sample:flux ratio).
5. Label and store samples until analysis.

**EPMA**:
1. Cut sample to expose area of interest; mount in epoxy.
2. Polish to 0.25–0.05 µm finish; ensure flat, scratch-free surface.
3. Carbon-coat (for non-conductive samples) or gold-coat thinly.
4. Mark areas of interest with pen or map coordinates.
5. Load into microprobe; verify coating continuity and sample conductivity.

## 6. Calibration

**XRF**:
- Calibrate with certified reference materials covering expected concentration range.
- Use matrix-matched standards when possible (e.g., basalt standards for basalt samples).
- Verify calibration with check standards every 10–20 samples.
- For pressed pellets, account for particle size and mineralogical effects; for fused beads, verify flux purity.

**EPMA**:
- Calibrate each element with appropriate mineral or glass standards.
- Verify standard intensities daily; check for drift.
- Use peak and background measurements; for elements with interferences, apply corrections.
- Verify analytical conditions: accelerating voltage, beam current, beam diameter, counting time.

## 7. Measurement procedure

**XRF**:
1. Place sample in holder; ensure proper positioning.
2. Set instrument parameters: tube voltage, current, filters, counting time.
3. Run calibration standards and unknowns; monitor drift.
4. For major elements, use fused beads; for trace elements, use pressed pellets.
5. Repeat analysis for quality control (typically 10–20% duplicates).

**EPMA**:
1. Select analysis points on polished section using optical or BSE imaging.
2. Set analytical conditions: accelerating voltage (typically 15 kV), beam current (10–100 nA), beam diameter (1–20 µm), counting time (10–60 s per element).
3. Collect X-ray spectra for each element; measure peak and background intensities.
4. Apply matrix corrections (ZAF or PAP) to convert intensities to concentrations.
5. For mapping, raster beam across area collecting EDS or WDS data.

## 8. Data recording

**XRF**: Record sample ID, preparation method, instrument parameters, calibration standards, and results. Export data to spreadsheet with uncertainty estimates.

**EPMA**: Record sample ID, point coordinates, analytical conditions, element concentrations, and detection limits. Save spectra and BSE images. Maintain point analysis log with sample metadata.

## 9. Data processing

**XRF**:
- Apply matrix corrections; convert intensities to concentrations.
- Normalize to 100% for major elements (anhydrous basis) or report as measured.
- Compare with reference materials for accuracy assessment.
- Plot results on geochemical diagrams (TAS, AFM, etc.).

**EPMA**:
- Apply ZAF or PAP corrections to convert k-ratios to concentrations.
- Calculate formula units on standard basis (e.g., 4 oxygens for pyroxene, 6 for garnet).
- Plot mineral chemistry on discrimination diagrams.
- For zoning studies, analyze traverses across grains.

## 10. Interpretation

**XRF**: Determine rock type, magma series, tectonic setting, alteration type, mineralization style. Compare with reference compositions. Identify anomalous concentrations.

**EPMA**: Determine mineral chemistry for thermobarometry, classify minerals, identify exsolution, assess equilibrium, reconstruct P–T conditions, determine provenance.

## 11. Uncertainty/error analysis

**XRF**:
- Matrix effects: heavy elements absorb light-element X-rays; fused beads reduce this.
- Particle size effects in pressed pellets; homogenization critical.
- Detection limits: ~1–10 ppm for trace elements; major elements ~0.1–1 wt%.
- Precision: typically ±1–5% relative for major elements, ±5–10% for trace elements.

**EPMA**:
- Beam damage: alkali migration, volatilization; use defocused beam for sensitive minerals.
- Counting statistics: Poisson noise; longer counting times improve precision.
- Matrix corrections: ZAF/PAP models have uncertainties for complex compositions.
- Detection limits: ~0.01–0.1 wt% depending on element and conditions.
- Precision: typically ±1–3% relative for major elements.

## 12. Quality control

**XRF**:
- Run certified reference materials every 10–20 samples.
- Include duplicates (10–20% of samples) to assess precision.
- Monitor drift with check standards; recalibrate if drift exceeds tolerance.
- Verify sample homogeneity by re-grinding and re-running.

**EPMA**:
- Analyze reference minerals before and after unknowns.
- Verify standard reproducibility; check for contamination.
- Use secondary standards for quality control.
- Document all analytical conditions and corrections applied.

## 13. Safety requirements

**XRF**:
- X-ray radiation hazard; follow radiation safety protocols.
- Wear dosimeters if required; ensure interlocks functional.
- Sample preparation generates dust; use fume hood.
- Fusion flux may contain hazardous components; handle with gloves.

**EPMA**:
- High vacuum and electron beam; ensure sample coating is intact.
- Carbon/gold coating equipment involves high temperature and vacuum; follow procedures.
- Sample preparation involves cutting and polishing; wear safety glasses and dust masks.
- Some samples may contain asbestos, silica, or radioactive minerals; handle appropriately.
- Professional requirement: both instruments require training and radiation safety certification where applicable.

## 14. Limitations

**XRF**:
- Bulk analysis only; cannot determine mineral chemistry or zoning.
- Matrix effects can bias results for heterogeneous samples.
- Cannot analyze light elements (H, He, Li, Be) directly.
- Detection limits higher than ICP-MS for trace elements.

**EPMA**:
- Destructive to sample surface; cannot re-analyze same spot easily.
- Beam damage limits analysis of volatile or beam-sensitive minerals.
- Detection limits higher than ICP-MS for trace elements.
- Requires polished, conductive sample; preparation time-consuming.
- Cannot analyze elements lighter than Be.

## 15. Applications

**XRF**: Whole-rock geochemistry, exploration geochemistry, environmental monitoring, quality control in mining and cement.

**EPMA**: Mineral chemistry, thermobarometry, geothermobarometry, provenance studies, ore mineral characterization, metamorphic petrology.

## 16. Example investigations

**XRF**: Whole-rock analysis of volcanic rocks to determine magma series and tectonic setting. Soil geochemistry survey for mineral exploration. Environmental monitoring of contaminated sediments.

**EPMA**: Clinopyroxene chemistry for thermobarometry of mantle xenoliths. Garnet zoning for P–T path reconstruction. Feldspar chemistry for provenance of sandstones. Ore mineral chemistry for paragenesis.

## Open Questions

- How can micro-XRF and synchrotron XRF bridge the gap between bulk XRF and EPMA?
- What is the optimal analytical protocol for beam-sensitive minerals (e.g., micas, amphiboles)?
- How should EPMA data be integrated with LA-ICP-MS for comprehensive mineral chemistry?

## Further Reading

- Jenkins, R. & X-ray Fluorescence Spectrometry Group (1999). *Quantitative X-ray Fluorescence Spectrometry*. Marcel Dekker.
- Potts, P.J. (1987). *A Handbook of Silicate Rock Analysis*. Chapman & Hall.
- Reed, S.J.B. (2005). *Electron Microprobe Analysis and Scanning Electron Microscopy in Geology*. Cambridge University Press.
- Deer, W.A., Howie, R.A., & Zussman, J. (2013). *Rock-Forming Minerals*. Geological Society of London.
- IUGS classification schemes for igneous rocks.
