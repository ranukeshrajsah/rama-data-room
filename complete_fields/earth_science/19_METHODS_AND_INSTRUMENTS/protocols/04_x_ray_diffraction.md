---
title: "Protocol: X-Ray Diffraction (XRD) Analysis"
authoring_agent: AG-W2D
date: 2026-11-24
method: x_ray_diffraction
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/protocols/04_x_ray_diffraction.md
document_type: document
last_reviewed: 2026-11-24
---

# Protocol: X-Ray Diffraction (XRD) Analysis





## 1. Purpose

X-ray diffraction identifies crystalline phases in rocks, minerals, soils, sediments, and other materials by measuring the diffraction pattern produced when X-rays interact with a crystalline lattice. XRD is used for mineral identification, quantitative phase analysis, clay mineral characterization, and determination of unit-cell parameters.

## 2. Physical/chemical principle

When monochromatic X-rays strike a crystalline material, they are scattered by electrons in the crystal lattice. Constructive interference occurs when the Bragg condition is satisfied: nλ = 2d sin θ, where λ is the X-ray wavelength, d is the interplanar spacing, and θ is the diffraction angle. Each mineral produces a characteristic diffraction pattern (positions and intensities of peaks) that serves as a fingerprint. The pattern depends on crystal structure, lattice parameters, and atomic arrangement.

## 3. Instrumentation

- X-ray diffractometer (powder or single-crystal)
- X-ray source: Cu Kα (λ = 1.5406 Å) most common; Co Kα for Fe-rich samples; Mo Kα for high-resolution
- Detector: scintillation counter, proportional counter, or area detector (2D)
- Sample holder: powder mount, capillary, or single-crystal mount
- Grinding equipment (mortar and pestle, ball mill, micronizing mill)
- Sieve set for particle size control
- Computer with diffraction software (e.g., Jade, Topas, EVA)
- Reference database (ICDD PDF-4+, ICDD WebPDF+)

## 4. Required materials

Rock/mineral/soil sample; grinding equipment; sieve set; sample holder; mounting medium (e.g., side-loaded holder, zero-background plate); reference standards (e.g., NIST SRM quartz, corundum); XRD consumables; safety equipment (lead apron, dosimeter if required).

## 5. Sampling procedure

1. Collect representative sample (~5–50 g depending on heterogeneity).
2. Air-dry or oven-dry at 60–105°C depending on sample type (clays require lower temperature).
3. Crush and grind to fine powder; sieve to <63 µm (or <10 µm for clay analysis).
4. For clay minerals, separate <2 µm fraction by sedimentation or centrifugation.
5. Pack powder into sample holder; ensure flat, random orientation of crystallites.
6. For preferred orientation-sensitive samples (clays, micas), use spray-dried or capillary mounting.
7. Label holder with sample ID and date; record preparation method.

## 6. Calibration

- Calibrate instrument with standard reference materials (e.g., NIST SRM 660 silicon, NIST SRM 674b zinc oxide).
- Verify 2θ zero-point correction using a known peak position.
- Check peak positions and intensities against reference patterns.
- For quantitative analysis, verify with certified reference materials or synthetic mixtures.
- Record instrument parameters: tube voltage, current, divergence slit, receiving slit, scan range, step size, count time.

## 7. Measurement procedure

- Mount sample in diffractometer; ensure alignment and correct height.
- Set scan parameters: typical range 5–70° 2θ for minerals; step size 0.02–0.05°; count time 0.5–2 s per step.
- For quantitative phase analysis, use longer count times or step scanning.
- For clay analysis, run glycolated and heated (550°C) scans to distinguish clay species.
- For single-crystal work, mount crystal on goniometer head and collect frame data.
- Save raw data file (.raw, .xy, or .cif format) with all metadata.

## 8. Data recording

- Record sample ID, preparation method, instrument parameters, date, and operator.
- Save raw diffraction patterns with complete metadata.
- Note any anomalies: preferred orientation, amorphous hump, peak broadening, fluorescence background.
- For clay analysis, record glycolation and heating conditions.
- Maintain a log of all samples run and their preparation history.

## 9. Data processing

- Identify phases by peak position and intensity matching against reference database.
- Use profile fitting or whole-pattern fitting (Rietveld refinement) for quantitative phase analysis.
- For clay minerals, calculate relative proportions of illite, smectite, kaolinite, chlorite.
- Determine unit-cell parameters from peak positions.
- Subtract background (amorphous hump) if present; note its presence.
- Export results to spreadsheet or database with uncertainty estimates.

## 10. Interpretation

- Identify mineral assemblage; infer rock type, metamorphic grade, or alteration type.
- Quantify phase proportions for geochemical modeling or resource estimation.
- Distinguish detrital vs. authigenic minerals in sediments.
- Identify clay minerals for paleoclimate, diagenesis, or reservoir quality studies.
- Detect secondary minerals (e.g., gypsum, jarosite) indicating weathering or alteration.
- Correlate mineral assemblages with thin-section observations.

## 11. Uncertainty/error analysis

- Preferred orientation: platy minerals (clays, micas) align preferentially, altering peak intensities.
- Amorphous material: produces broad hump, reduces crystalline peak intensity.
- Peak overlap: similar minerals (e.g., feldspars) may have overlapping peaks; profile fitting needed.
- Particle size: too coarse reduces peak intensity and broadens peaks; too fine may cause amorphization.
- Detection limit: minor phases (<1–2 wt%) may be difficult to detect.
- Quantitative accuracy: Rietveld refinement typically ±1–3 wt% for major phases.

## 12. Quality control

- Run certified reference materials alongside unknowns to verify accuracy.
- Include blanks or duplicates to assess precision.
- Monitor instrument drift using internal standards (e.g., silicon spike).
- Verify sample homogeneity by re-grinding and re-running if results are inconsistent.
- Cross-check results with thin-section petrography or SEM-EDS.
- Document all sample preparation steps and deviations.

## 13. Safety requirements

- XRD instruments produce ionizing radiation; follow radiation safety protocols.
- Wear film badges or dosimeters if required by institution.
- Ensure interlocks are functional; never bypass safety interlocks.
- Sample preparation generates dust; use fume hood or dust extraction.
- Some samples may contain asbestos, silica, or radioactive minerals; handle appropriately.
- High-voltage components inside instrument; do not open panels during operation.
- Professional requirement: operation of XRD instruments requires training and radiation safety certification where applicable.

## 14. Limitations

- Only detects crystalline phases; amorphous materials (glass, opal, some gels) are poorly detected.
- Cannot distinguish polymorphs with identical structures (e.g., some feldspars).
- Quantitative accuracy depends on sample preparation, orientation, and model quality.
- Detection limit ~1–2 wt% for minor phases.
- Cannot determine chemical composition directly; only phase proportions.
- Limited to ~50–100 identifiable phases in database.

## 15. Applications

- Mineral identification in rocks, soils, sediments, and ores.
- Quantitative mineralogy for geochemical modeling and resource estimation.
- Clay mineral analysis for paleoclimate, diagenesis, and reservoir characterization.
- Quality control in cement, ceramics, and industrial minerals.
- Identification of secondary minerals in weathering and alteration studies.
- Forensic geology and archaeological provenance.

## 16. Example investigations

- XRD analysis of a metamorphic rock to determine mineral assemblage and metamorphic grade.
- Quantitative clay mineral analysis of sediment cores for paleoclimate reconstruction.
- Identification of ore minerals in a mineralized sample for exploration.
- XRD of soil samples for contamination assessment (e.g., asbestos, heavy metals).
- Phase analysis of volcanic ash for tephrochronology and correlation.

## Open Questions

- How can machine learning improve automated phase identification from diffraction patterns?
- What is the optimal sample preparation for quantitative clay mineral analysis?
- How should XRD data be integrated with other analytical techniques for comprehensive characterization?

## Further Reading

- Cullity, B.D. & Stock, S.R. (2001). *Elements of X-Ray Diffraction* (3rd ed.). Prentice Hall.
- Bish, D.L. & Howard, S.A. (1988). *Quantitative Phase Analysis Using the Rietveld Method*. NIST Special Publication 846.
- Moore, D.M. & Reynolds, R.C. Jr. (1997). *X-Ray Diffraction and the Identification and Analysis of Clay Minerals* (2nd ed.). Oxford University Press.
- ICDD Powder Diffraction File database.
- Bish, D.L. & Post, J.E. (1993). *Modern Powder Diffraction*. Mineralogical Society of America Reviews in Mineralogy.
